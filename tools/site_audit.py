"""Read-only audit of a WordPress site: broken internal links, stale dates, basic SEO.

Usage: python3 tools/site_audit.py floridahealthagents.com [--max-pages N]
Writes docs/audit/<site>.md. Reads the Yoast sitemap, fetches every listed page
once, and checks every internal link target once. Never logs in or changes anything.
External links are listed but not checked.
"""

import argparse
import collections
import concurrent.futures as cf
import html
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = "Mozilla/5.0 (compatible; IHA-site-audit/1.0; read-only)"
WORKERS = 4
TIMEOUT = 30
SITE_HOSTS = set()  # set in audit(); redirects leaving these hosts are not followed
SKIP_LINK = re.compile(r"/social-login/|wp-login\.php|[?&]replytocom=|/wp-admin/|/feed/?$|/xmlrpc\.php", re.I)

# Phrases that were true earlier but are now in the past (checked against today's date in the report).
STALE = [
    (r"\bDecember 15, 2026\b", "Dec 15, 2026 deadline has passed"),
    (r"\bDecember 7, 2026\b", "Medicare annual enrollment ended Dec 7, 2026"),
    (r"open enrollment (?:for|in) 2026\b|\b2026 open enrollment", "2026 open enrollment wording"),
    (r"\b(?:for|in) 2025\b|\b2025 (?:plans?|rates?|premiums?)\b", "2025 plan-year wording"),
    (r"\b2026 (?:plans?|rates?|premiums?)\b", "2026 plan wording (check it should not say 2027)"),
    (r"(?<!from )(?<!up from )(?:\$202\.90|\$1,736\b|\$2,100\b)(?! in 2026)", "2026 Medicare figures"),
]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.title, self.h1, self.meta_desc, self.canonical, self.noindex = [], None, [], None, None, False
        self._skip = 0
        self._in_title = self._in_h1 = False
        self._buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style", "template", "noscript"):
            self._skip += 1
            return
        if self._skip:
            return
        if tag == "a" and a.get("href"):
            self.links.append(a["href"].strip())
        elif tag == "title" and self.title is None:
            self._in_title, self._buf = True, []
        elif tag == "h1":
            self._in_h1, self._buf = True, []
        elif tag == "meta":
            name = (a.get("name") or "").lower()
            if name == "description" and self.meta_desc is None:
                self.meta_desc = a.get("content", "")
            if name == "robots" and "noindex" in (a.get("content") or "").lower():
                self.noindex = True
        elif tag == "link" and (a.get("rel") or "").lower() == "canonical":
            self.canonical = a.get("href")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "template", "noscript"):
            self._skip = max(0, self._skip - 1)
            return
        if tag == "title" and self._in_title:
            self.title, self._in_title = "".join(self._buf).strip(), False
        elif tag == "h1" and self._in_h1:
            self.h1.append(re.sub(r"\s+", " ", "".join(self._buf)).strip())
            self._in_h1 = False

    def handle_data(self, data):
        if self._skip:
            return
        if self._in_title or self._in_h1:
            self._buf.append(data)


def fetch(url, method="GET", retry=True):
    """Return (status, final_url, body_text, redirect_hops). Never raises.

    A redirect to another website stops there and returns status "external redirect".
    Connection errors are retried once.
    """
    hops, cur = 0, url
    for _ in range(6):
        req = urllib.request.Request(cur, method=method, headers={"User-Agent": UA})
        try:
            opener = urllib.request.build_opener(NoRedirect())
            with opener.open(req, timeout=TIMEOUT) as r:
                body = r.read().decode("utf-8", "ignore") if method == "GET" else ""
                return r.status, cur, body, hops
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308) and e.headers.get("Location"):
                cur = urllib.parse.urljoin(cur, e.headers["Location"])
                hops += 1
                if SITE_HOSTS and urllib.parse.urlparse(cur).netloc.lower() not in SITE_HOSTS:
                    return "external redirect", cur, "", hops
                continue
            if e.code == 405 and method == "HEAD":
                return fetch(url, "GET")
            return e.code, cur, "", hops
        except Exception as e:  # timeouts, resets
            if retry:
                time.sleep(3)
                return fetch(url, method, retry=False)
            return f"ERR {type(e).__name__}", cur, "", hops
    return "ERR too many redirects", cur, "", hops


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def sitemap_urls(site):
    seen, pages = set(), []
    queue = [f"https://{site}/sitemap_index.xml"]
    while queue:
        sm = queue.pop(0)
        if sm in seen:
            continue
        seen.add(sm)
        st, _, body, _ = fetch(sm)
        if st != 200:
            if sm.endswith("sitemap_index.xml"):
                queue.append(f"https://{site}/wp-sitemap.xml")
            continue
        locs = re.findall(r"<loc>\s*(.*?)\s*</loc>", body)
        for loc in locs:
            loc = html.unescape(loc)
            (queue if loc.endswith(".xml") else pages).append(loc)
    return list(dict.fromkeys(pages))


def norm(url, base, site):
    if not url or url.startswith(("mailto:", "tel:", "javascript:", "sms:", "#", "data:")) or SKIP_LINK.search(url):
        return None
    u = urllib.parse.urljoin(base, url)
    p = urllib.parse.urlparse(u)
    if p.scheme not in ("http", "https"):
        return None
    host = p.netloc.lower()
    internal = host in (site, "www." + site)
    clean = urllib.parse.urlunparse((p.scheme, p.netloc, p.path or "/", "", p.query, ""))
    return clean, internal


def visible_text(body):
    t = re.sub(r"<(script|style|template|noscript)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t))


def audit(site, max_pages):
    t0 = time.time()
    SITE_HOSTS.update({site, "www." + site})
    pages = sitemap_urls(site)
    if max_pages:
        pages = pages[:max_pages]
    print(f"{site}: {len(pages)} sitemap URLs", file=sys.stderr)

    page_info = {}
    links_from = collections.defaultdict(set)   # target -> source pages
    external = collections.Counter()

    def do_page(url):
        st, final, body, hops = fetch(url)
        info = {"status": st, "final": final, "hops": hops}
        if st == 200 and body:
            p = PageParser()
            try:
                p.feed(body)
            except Exception:
                pass
            info.update(title=p.title, h1=p.h1, desc=p.meta_desc, noindex=p.noindex, canonical=p.canonical)
            txt = visible_text(body)
            hits = []
            for rx, label in STALE:
                m = re.search(rx, txt, re.I)
                if m:
                    a, b = max(0, m.start() - 60), min(len(txt), m.end() + 60)
                    hits.append((label, txt[a:b].strip()))
            info["stale"] = hits
            info["links"] = p.links
        return url, info

    with cf.ThreadPoolExecutor(WORKERS) as ex:
        for i, (url, info) in enumerate(ex.map(do_page, pages), 1):
            page_info[url] = info
            for href in info.get("links", []):
                n = norm(href, url, site)
                if not n:
                    continue
                target, internal = n
                if internal:
                    links_from[target].add(url)
                else:
                    external[urllib.parse.urlparse(target).netloc] += 1
            if i % 25 == 0:
                print(f"  pages {i}/{len(pages)}", file=sys.stderr)

    targets = [t for t in links_from if t not in page_info or page_info[t]["status"] != 200]
    # Sitemap pages already fetched count as checked; check the rest.
    target_status = {t: (page_info[t]["status"], page_info[t]["hops"], page_info[t]["final"])
                     for t in links_from if t in page_info}
    skip_ext = re.compile(r"\.(jpg|jpeg|png|gif|webp|svg|pdf|zip|mp4|ico|css|js)(\?|$)", re.I)

    def do_target(t):
        method = "HEAD" if skip_ext.search(t) else "GET"
        st, final, _, hops = fetch(t, method)
        return t, (st, hops, final)

    todo = [t for t in targets if t not in target_status]
    with cf.ThreadPoolExecutor(WORKERS) as ex:
        for i, (t, res) in enumerate(ex.map(do_target, todo), 1):
            target_status[t] = res
            if i % 50 == 0:
                print(f"  links {i}/{len(todo)}", file=sys.stderr)

    write_report(site, pages, page_info, links_from, target_status, external, time.time() - t0)


def write_report(site, pages, page_info, links_from, target_status, external, secs):
    ext_redirect = {t: s for t, s in target_status.items() if s[0] == "external redirect"}
    broken = {t: s for t, s in target_status.items()
              if t not in ext_redirect and not (isinstance(s[0], int) and s[0] < 400)}
    chains = {t: s for t, s in target_status.items() if s[1] >= 2 and isinstance(s[0], int) and s[0] < 400}
    redirected = {t: s for t, s in target_status.items() if s[1] == 1 and isinstance(s[0], int) and s[0] < 400}
    bad_pages = {u: i for u, i in page_info.items() if i["status"] != 200}
    ok = {u: i for u, i in page_info.items() if i["status"] == 200}
    no_title = [u for u, i in ok.items() if not i.get("title")]
    no_desc = [u for u, i in ok.items() if not (i.get("desc") or "").strip()]
    h1_issue = [(u, len(i.get("h1", []))) for u, i in ok.items() if len(i.get("h1", [])) != 1]
    noindex = [u for u, i in ok.items() if i.get("noindex")]
    stale = [(u, i["stale"]) for u, i in ok.items() if i.get("stale")]
    titles = collections.defaultdict(list)
    for u, i in ok.items():
        if i.get("title"):
            titles[i["title"]].append(u)
    dup_titles = {t: us for t, us in titles.items() if len(us) > 1}

    def path(u):
        p = urllib.parse.urlparse(u)
        return (p.path or "/") + (("?" + p.query) if p.query else "")

    L = [f"# Site audit: {site}", "",
         f"Read-only crawl on {time.strftime('%B %d, %Y')}. {len(pages)} pages from the sitemap, "
         f"{len(target_status)} internal link targets checked, {int(secs)}s. External links were not checked "
         f"(this environment can only reach Ryan's own sites).", "",
         "## Summary", "",
         "| Check | Count |", "|---|---|",
         f"| Broken internal links (4xx/5xx/errors) | {len(broken)} targets |",
         f"| Sitemap pages not returning 200 | {len(bad_pages)} |",
         f"| Internal links through 2+ redirects | {len(chains)} |",
         f"| Internal links that redirect to another website (not checked) | {len(ext_redirect)} |",
         f"| Internal links through 1 redirect | {len(redirected)} |",
         f"| Pages with stale dates or figures | {len(stale)} |",
         f"| Pages without a meta description | {len(no_desc)} |",
         f"| Pages with zero or several H1s | {len(h1_issue)} |",
         f"| Pages without a title | {len(no_title)} |",
         f"| Duplicate titles | {len(dup_titles)} |",
         f"| Pages in the sitemap marked noindex | {len(noindex)} |", ""]

    L += ["## Broken internal links", "",
          "Fix the link on each source page, or add a 301 redirect from the broken address.", ""]
    if broken:
        L += ["| Broken address | Status | Linked from |", "|---|---|---|"]
        for t, s in sorted(broken.items(), key=lambda kv: -len(links_from[kv[0]])):
            src = sorted(links_from[t])
            shown = ", ".join(path(x) for x in src[:5]) + (f" and {len(src) - 5} more" if len(src) > 5 else "")
            L.append(f"| `{path(t)}` | {s[0]} | {shown} |")
    else:
        L.append("None found.")
    L.append("")

    if bad_pages:
        L += ["## Sitemap pages not returning 200", "",
              "These are listed in the sitemap but don't load. Remove them from the sitemap or fix them.", "",
              "| Page | Status |", "|---|---|"]
        L += [f"| `{path(u)}` | {i['status']} |" for u, i in sorted(bad_pages.items())]
        L.append("")

    L += ["## Stale dates and figures", "",
          "Pages whose visible text still contains past deadlines or older plan-year wording. Check each one.", ""]
    if stale:
        L += ["| Page | What was found | Text |", "|---|---|---|"]
        for u, hits in sorted(stale):
            for i, (label, snip) in enumerate(hits):
                snip = snip.replace("|", "/")
                L.append(f"| {'`' + path(u) + '`' if i == 0 else ''} | {label} | ...{snip}... |")
    else:
        L.append("None found.")
    L.append("")

    if ext_redirect:
        L += ["## Links that redirect to another website", "",
              "These addresses on this site forward visitors elsewhere. The destinations could not be checked from "
              "here; open each once in a browser to confirm it still works.", "",
              "| Address | Goes to | Linked from |", "|---|---|---|"]
        for t, s in sorted(ext_redirect.items()):
            src = sorted(links_from[t])
            shown = ", ".join(path(x) for x in src[:3]) + (f" and {len(src) - 3} more" if len(src) > 3 else "")
            L.append(f"| `{path(t)}` | {s[2]} | {shown} |")
        L.append("")
    if chains:
        L += ["## Redirect chains", "", "Point these links straight at the final address.", "",
              "| Link | Hops | Ends at |", "|---|---|---|"]
        L += [f"| `{path(t)}` | {s[1]} | `{path(s[2])}` |" for t, s in sorted(chains.items())]
        L.append("")

    def lst(title, items, note):
        if not items:
            return []
        out = [f"## {title}", "", note, ""]
        out += [f"- `{path(x)}`" for x in sorted(items)[:150]]
        if len(items) > 150:
            out.append(f"- ...and {len(items) - 150} more")
        return out + [""]

    L += lst("Missing meta descriptions", no_desc, "Add a 150-160 character description in Yoast.")
    if h1_issue:
        L += ["## H1 problems", "", "Each page should have exactly one H1.", "", "| Page | H1 count |", "|---|---|"]
        L += [f"| `{path(u)}` | {n} |" for u, n in sorted(h1_issue)]
        L.append("")
    L += lst("Missing titles", no_title, "")
    if dup_titles:
        L += ["## Duplicate titles", ""]
        for t, us in sorted(dup_titles.items()):
            L.append(f"- **{t}**: " + ", ".join(f"`{path(u)}`" for u in us))
        L.append("")
    L += lst("Noindex pages in the sitemap", noindex, "Either allow indexing or drop them from the sitemap.")
    if redirected:
        L += ["## Links through one redirect", "",
              f"{len(redirected)} internal links go through a single redirect. Low priority; worth tidying when "
              "editing those pages.", ""]
    if external:
        L += ["## External sites linked (not checked)", "",
              ", ".join(f"{h} ({n})" for h, n in external.most_common(25)), ""]

    os.makedirs(os.path.join(os.path.dirname(__file__), "..", "docs", "audit"), exist_ok=True)
    out = os.path.join(os.path.dirname(__file__), "..", "docs", "audit", f"{site}.md")
    with open(out, "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"wrote {out}: broken={len(broken)} bad_pages={len(bad_pages)} stale={len(stale)} "
          f"no_desc={len(no_desc)} h1={len(h1_issue)} chains={len(chains)}", file=sys.stderr)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("site")
    ap.add_argument("--max-pages", type=int, default=0)
    a = ap.parse_args()
    audit(a.site.lower(), a.max_pages)
