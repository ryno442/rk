"""Build a carrier Medicare Advantage page for ilhealthagents.com from CMS public data.

Usage:
  python3 -I tools/ma_pages/build_ma_page.py CARRIER LANDSCAPE.csv CPSC_ENROLLMENT.csv OUT_DIR

CARRIER is a key of CARRIERS below (e.g. unitedhealthcare, healthspring).
Writes OUT_DIR/<carrier>.payload.json (title, content, Yoast meta: POST it to
/wp-json/wp/v2/pages or /pages/<id>) and OUT_DIR/<carrier>.preview.html (open in a browser).
Nothing here publishes anything. See README.md for where the CMS files come from.

Every number on the page comes from the two CMS files. Nothing is typed in by hand.
ANNUAL UPDATE: YEAR, STARS_DATE. MONTHLY UPDATE: ENROLL_MONTH, LANDSCAPE_DATE.
"""

import collections
import csv
import html
import json
import os
import re
import sys

YEAR = 2027                          # plan year of the landscape file
ENROLL_MONTH = "December 2026"       # month of the CPSC enrollment file
LANDSCAPE_DATE = "December 14, 2026"  # "data last updated" date of the landscape file
STARS_DATE = "October 8, 2026"       # date CMS published the star ratings for YEAR

STATE, ABBR = "Illinois", "IL"
SITE = "https://ilhealthagents.com"
TEL, PHONE = "+13128000751", "312.800.0751"  # Medicare line, always a tel: link
BASE_COLORS = ("#0f3d1e", "#1a6b34", "#2e9b3f")  # colors in template/style.html, swapped per carrier

# name: the carrier as shown on the page, and its "Organization Marketing Name" in the landscape
# file unless org gives a different one. plan_notes: a sourced note shown on one plan's card.
# A carrier with three plans or fewer gets a card for every plan instead of a top three. own_h1: True puts breadcrumb + H1
# in the content (page whose theme title is hidden); False leaves the H1 to the theme.
CARRIERS = {
    "unitedhealthcare": dict(
        name="UnitedHealthcare", colors=("#002677", "#0b4aa2", "#196ecf"),
        logo=("/wp-content/uploads/2025/10/UnitedHealthcare_logo.svg_.png", 170, 54),
        own_h1=True, row_width="92%",
        rank_note=" UnitedHealthcare sells its Illinois Medicare Advantage plans under the AARP Medicare Advantage name.",
        all_note=" UnitedHealthcare also offers Special Needs Plans and plans without drug coverage in Illinois, which are not listed here.",
        provider=('with the provider search on the <a href="https://www.uhc.com/medicare/shop/medicare-advantage-plans.html" '
                  'target="_blank" rel="noopener">UnitedHealthcare Medicare Advantage site</a>'),
        crumbs=[("Carriers", "/carriers/")],
        metadesc="Compare the 3 most popular 2027 UnitedHealthcare Medicare Advantage plans in Illinois: counties, star ratings and costs for every plan. Call 312.800.0751.",
    ),
    "bluecross": dict(
        name="Blue Cross", org="Blue Cross and Blue Shield of IL, NM", colors=("#0a2a4e", "#0d4a8a", "#0a66c2"),
        logo=("/wp-content/uploads/2023/10/BCBS.png", 90, 60),
        own_h1=True, row_width="92%",
        # 2026 figures: CY2026 landscape file (12 MA-PD plans, 100 counties). ANNUAL UPDATE or remove.
        intro=("A Smaller Service Area for {year}",
               "Blue Cross and Blue Shield of Illinois offered 12 Medicare Advantage plans with drug coverage in 100 "
               "Illinois counties for 2026. For {year}, the CMS plan file lists {n_plans} {types} plans in "
               "{county_list} counties. If your 2026 Blue Cross plan is not listed here, call "
               "<a href=\"tel:+13128000751\">312.800.0751</a> and we will go through what is available at your address. "
               "Health Care Service Corporation, the parent company of Blue Cross and Blue Shield of Illinois, also "
               "offers <a href=\"/carriers/healthspring/medicare-advantage/\">HealthSpring Medicare Advantage plans</a> "
               "in Illinois."),
        plan_notes={"H3822-001": "<b>Changed for 2027:</b> this plan was Blue Cross Medicare Advantage Basic (HMO) in 2026 and served 8 counties. For 2027 it is an HMO-POS plan in Cook, DuPage, Kane and Will. The plan ID is the same, but check the 2027 benefits before you decide."},
        provider="in the Blue Cross and Blue Shield of Illinois provider finder",  # no verified Medicare Advantage finder URL yet
        crumbs=[("Carriers", "/carriers/"), ("BlueCross BlueShield of Illinois", "/carriers/bluecross-blueshield-illinois/")],
        metadesc="Compare the 2027 Blue Cross Medicare Advantage plans in Illinois: counties served, star ratings, premiums and out-of-pocket maximums. Call 312.800.0751.",
    ),
    "healthspring": dict(
        name="HealthSpring", colors=("#0a2a4e", "#0d4a8a", "#0a66c2"),
        logo=("/wp-content/uploads/2026/09/healthspring-logo.png", 170, 30),
        own_h1=False, row_width="100%",
        intro=("Formerly Cigna Medicare",
               "HealthSpring is the new brand for Cigna's former Medicare Advantage business, acquired by Health Care "
               "Service Corporation (HCSC) in March 2025 and renamed HealthSpring in mid-2025. For {year} it offers "
               "{types} plans in {county_list} counties. See the <a href=\"/carriers/healthspring/\">HealthSpring "
               "overview</a> for its Medicare Supplement plans."),
        provider="in the HealthSpring provider directory",  # no verified provider-search URL yet
        crumbs=[("Carriers", "/carriers/"), ("HealthSpring", "/carriers/healthspring/")],
        extra_faq=("Is HealthSpring the same as Cigna Medicare?",
                   "Yes. HealthSpring is the new name for Cigna's former Medicare Advantage plans, which Health Care "
                   "Service Corporation (HCSC) acquired in March 2025."),
        metadesc="Compare 2027 HealthSpring (formerly Cigna) Medicare Advantage plans in Illinois: counties, star ratings and costs for every plan. Call 312.800.0751.",
    ),
}

NOTE = {
    "PPO": "<b>PPO flexibility:</b> PPO plans let you see providers outside the network at a higher cost share, which can help if you want to keep a doctor who is not in network.",
    "HMO": "<b>Network note:</b> HMO plans use a local network of doctors and hospitals. Confirm that your doctors and hospital are in network before you enroll.",
    "HMO-POS": "<b>Network note:</b> HMO-POS plans use a local network of doctors and hospitals, with a point-of-service option that covers some services outside the network, usually at a higher cost. Confirm that your doctors and hospital are in network before you enroll.",
}

HERE = os.path.dirname(os.path.abspath(__file__))


def dollars(s):
    return float(s.replace("$", "").replace(",", "").strip() or 0)


def money(v):
    return "$" + ("{:,.0f}" if abs(v - round(v)) < 0.005 else "{:,.2f}").format(v)


def esc(s):
    return html.escape(s, quote=False)


def load_enrollment(path, abbr=ABBR):
    """State enrollment per (contract, plan). CMS suppresses counties with 10 or fewer members ('*')."""
    il = collections.Counter()
    with open(path, encoding="latin-1", newline="") as f:
        for x in csv.DictReader(f):
            if x["State"] == abbr and x["Enrollment"].strip() != "*":
                il[(x["Contract Number"], x["Plan ID"].zfill(3))] += int(x["Enrollment"])
    return il


def load_plans(landscape, enrollment, org, abbr=ABBR):
    """MA-PD plans (drug coverage, no Special Needs Plans) one carrier brand offers in the state."""
    il = load_enrollment(enrollment, abbr)
    plans = {}
    with open(landscape, encoding="utf-8-sig", newline="") as f:
        for x in csv.DictReader(f):
            if (x["State Territory Abbreviation"], x["Organization Marketing Name"], x["Contract Category Type"]) != (abbr, org, "MA-PD"):
                continue
            pid = x["Contract Plan ID"].replace("_", "-")
            p = plans.setdefault(pid, dict(id=pid, row=x, counties=set(), variants=set()))
            p["counties"].add(x["County Name"].strip())
            p["variants"].add(tuple(x[k].strip() for k in (
                "Monthly Consolidated Premium (Part C + D)", "Part C Premium", "Annual Part D Deductible Amount",
                "In-Network Maximum Out-of-Pocket (MOOP) Amount", "Overall Star Rating", "Plan Name")))
    out = []
    for pid, p in plans.items():
        # A plan whose costs differ by county cannot be shown as one row: stop rather than guess.
        if len(p["variants"]) != 1:
            sys.exit("%s has %d cost variants across counties; this page shows one row per plan" % (pid, len(p["variants"])))
        x = p["row"]
        if x["Sanctioned Plan"].strip() not in ("", "No", "N"):
            sys.exit("%s is under CMS sanction; decide by hand whether to list it" % pid)
        star = x["Overall Star Rating"].strip()
        out.append(dict(
            id=pid, name=x["Plan Name"].strip(), type=x["Plan Type"].strip(),
            prem=dollars(x["Monthly Consolidated Premium (Part C + D)"]), partc=dollars(x["Part C Premium"]),
            ded=dollars(x["Annual Part D Deductible Amount"]), moop=dollars(x["In-Network Maximum Out-of-Pocket (MOOP) Amount"]),
            star=float(star) if re.fullmatch(r"[\d.]+", star) else None,
            counties=sorted(p["counties"]), enroll=il[(pid[:5], pid[6:])]))
    if not out:
        sys.exit("No %s MA-PD plans found for %s. Check the Organization Marketing Name." % (abbr, org))
    return out


def stars_html(s):
    if s is None:
        return '<span class="ma-q">Too new to be rated</span>', None
    full, half, lab = int(s), (s - int(s)) >= 0.5, "%g" % s
    o = '<span class="ma-stars" role="img" aria-label="%s out of 5 stars">' % lab
    for i in range(5):
        o += '<span class="ma-s%s">&#9733;</span>' % (" on" if i < full else (" half" if (i == full and half) else ""))
    return o + "</span>", lab


def build(key, landscape, enrollment):
    cfg = CARRIERS[key]
    C = cfg["name"]
    ma = load_plans(landscape, enrollment, cfg.get("org", C))
    counties = sorted(set(c for p in ma for c in p["counties"]))
    NP, NC = len(ma), len(counties)
    top = sorted(ma, key=lambda p: -p["enroll"])[:3]
    few = NP <= 3  # every plan gets a card, so no "top 3" wording and no second table
    enr_short = ENROLL_MONTH.split()[0][:3] + " " + ENROLL_MONTH.split()[1]
    aid = lambda p: "plan-" + p["id"].lower()
    tel = '<a href="tel:%s">%s</a>' % (TEL, PHONE)

    style = open(os.path.join(HERE, "template", "style.html")).read()
    for a, b in zip(BASE_COLORS, cfg["colors"]):
        assert a in style, a
        style = style.replace(a, b)
    zip_script = open(os.path.join(HERE, "template", "zip_script.html")).read()
    logo, lw, lh = cfg["logo"]

    o = ['<div id="ma-wrap">' + style]
    o.append('<div class="ma-band"><div class="ma-bandin"><div class="ma-logo"><img src="%s%s" alt="%s logo" width="%d" height="%d"></div><h2>%s Medicare Advantage Plans in %s</h2><p class="ma-bsub">Enter your ZIP to compare %d Medicare Advantage plans with drug coverage in your county. Takes about a minute, and no contact details are needed.</p><div class="ma-zrow"><input id="maZip" type="text" inputmode="numeric" maxlength="5" placeholder="ZIP code" aria-label="ZIP code"><button id="maZipBtn" type="button">See my plans</button></div><div class="ma-zerr" id="maZipErr">Please enter a valid 5 digit ZIP code.</div><p class="ma-bphone">%s <span>Talk to a licensed %s Medicare agent</span></p><p class="ma-blink"><a href="#ma-plans">or see the %s%s plans</a></p></div></div>' % (SITE, logo, C, lw, lh, C, STATE, YEAR, tel, STATE, "" if few else "3 most popular ", C))
    o.append('<div class="ma-trust"><div><b>%s licensed agents</b>Independent Health Agents</div><div><b>%d %s plans with drug coverage</b>Serving %d %s counties for %d</div><div><b>Free help, no obligation</b>Agents are paid by carriers, not by you</div></div><p class="ma-src" style="margin:8px 0 30px">Not connected with or endorsed by the U.S. government or the federal Medicare program.</p>' % (STATE, NP, C, NC, STATE, YEAR))
    if cfg.get("intro"):
        types = sorted(set(p["type"] for p in ma))
        o.append('<div class="ma-sec"><h2>%s</h2><p>%s</p></div>' % (cfg["intro"][0].format(year=YEAR), cfg["intro"][1].format(
            year=YEAR, n_plans=NP, types=", ".join(types[:-1]) + " and " + types[-1] if len(types) > 1 else types[0],
            county_list=", ".join(counties[:-1]) + " and " + counties[-1])))
    if few:
        lead = '<h2>%s Medicare Advantage Plans in %s for %d</h2><p>%s offers %d plans with drug coverage (MAPD) in %s for %d, listed here by %s enrollment in the latest CMS monthly enrollment report (%s).' % (C, STATE, YEAR, C, NP, STATE, YEAR, STATE, ENROLL_MONTH)
    else:
        lead = '<h2>The 3 Most Popular %s Plans in %s</h2><p>We ranked %s plans with drug coverage (MAPD) by %s enrollment in the latest CMS monthly enrollment report (%s) and kept the three that are still offered for %d.' % (C, STATE, C, STATE, ENROLL_MONTH, YEAR)
    o.append('<div class="ma-sec" id="ma-plans">%s Premiums are the %d monthly plan premium including Part D drug coverage, in addition to your Part B premium.%s</p><div class="ma-tblwrap"><table class="ma-tbl"><thead><tr><th>Plan</th><th>Type</th><th>%d counties</th><th>%d star rating</th><th>Monthly premium</th><th>Max out-of-pocket</th></tr></thead><tbody>' % (lead, YEAR, cfg.get("rank_note", ""), YEAR, YEAR))
    for p in top:
        o.append('<tr><td><a href="#%s">%s</a><br><span class="ma-q">%s</span></td><td>%s</td><td>%d</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (aid(p), esc(p["name"]), p["id"], p["type"], len(p["counties"]), stars_html(p["star"])[0], money(p["prem"]), money(p["moop"])))
    o.append("</tbody></table></div></div>")
    for i, p in enumerate(top, 1):
        st, lab = stars_html(p["star"])
        rated = '<p class="ma-q" style="margin-top:8px">%s out of 5, published by CMS on %s.</p>' % (lab, STARS_DATE) if lab else ""
        o.append('<section class="ma-plan" id="%s"><div class="ma-ph"><div><span class="ma-rank">%s</span><h3>%s</h3></div><span class="ma-pid">Plan ID: %s</span></div>' % (aid(p), "#%d by %s enrollment" % (i, STATE) if p["enroll"] else "No %s enrollment reported yet" % STATE, esc(p["name"]), p["id"]))
        if p["id"] in cfg.get("plan_notes", {}):
            o.append('<div class="ma-note">%s</div>' % cfg["plan_notes"][p["id"]])
        o.append('<div class="ma-boxes"><div class="ma-box"><h4>%d counties served in %d</h4><ul class="ma-cnty">%s</ul></div>' % (len(p["counties"]), YEAR, "".join("<li>%s</li>" % esc(c) for c in p["counties"])))
        o.append('<div class="ma-box"><h4>%d CMS Star Rating</h4>%s%s</div>' % (YEAR, st, rated))
        o.append('<div class="ma-box"><h4>Monthly premium</h4><div class="ma-big">%s</div><p class="ma-q">Plan premium with drug coverage, %d</p></div></div>' % (money(p["prem"]), YEAR))
        o.append('<table class="ma-det"><tbody><tr><td>Plan type</td><td>%s</td></tr><tr><td>Part C (medical) premium</td><td>%s</td></tr><tr><td>Drug coverage (Part D)</td><td>Included. Annual drug deductible: %s</td></tr><tr><td>In-network maximum out-of-pocket</td><td>%s</td></tr><tr><td>%s enrollment (%s)</td><td>%s</td></tr></tbody></table>' % (p["type"], money(p["partc"]), money(p["ded"]), money(p["moop"]), STATE, enr_short, "{:,} members".format(p["enroll"]) if p["enroll"] else "None reported"))
        o.append('<div class="ma-note">%s</div></section>' % NOTE[p["type"]])
    if not few:
        o.append('<div class="ma-sec"><h2>All %s Medicare Advantage Plans in %s for %d</h2><p>%s offers %d plans with drug coverage across %d %s counties. Which plans you can enroll in depends on the county you live in, so use the ZIP tool at the top of the page or call us.%s</p><div class="ma-tblwrap"><table class="ma-tbl"><thead><tr><th>Plan</th><th>Type</th><th>Counties</th><th>Monthly premium</th><th>Max out-of-pocket</th></tr></thead><tbody>' % (C, STATE, YEAR, C, NP, NC, STATE, cfg.get("all_note", "")))
        for p in top + sorted([p for p in ma if p not in top], key=lambda p: (p["name"], p["id"])):
            tag = ' <span class="ma-tag">Popular pick</span>' if p in top else ""
            cn = ", ".join(p["counties"]) if len(p["counties"]) <= 7 else "%d counties" % len(p["counties"])
            o.append('<tr><td>%s%s<br><span class="ma-q">%s</span></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (esc(p["name"]), tag, p["id"], p["type"], esc(cn), money(p["prem"]), money(p["moop"])))
        o.append("</tbody></table></div></div>")
    o.append('<div class="ma-sec"><h2>Check Your Doctors and Hospital Before You Enroll</h2><p>Networks are specific to each plan and county. Look up your primary care doctor, specialists and hospital %s, or call %s and we will check for you. We do not charge for this service, and the plan costs the same through us as it does directly.</p></div>' % (cfg["provider"], tel))
    o.append('<div class="ma-sec"><h2>Get Help Choosing a %s Plan</h2><p>Plan details, networks and county availability change each year. A licensed %s agent can compare these plans with the other Medicare Advantage carriers available where you live.</p><div class="ma-cta"><a class="ma-btn" href="tel:%s">Call %s</a><a class="ma-btn alt" href="/medicare-appointment/">Have an Agent Call Me</a></div></div>' % (C, STATE, TEL, PHONE))
    o.append('<p class="ma-src">We do not offer every plan available in your area. Please contact Medicare.gov, 1-800-MEDICARE, or your local State Health Insurance Assistance Program (SHIP) to get information on all of your options. This page lists %s plans from CMS public data and is not an official plan document. Star ratings are the %d overall ratings published by CMS on %s. Plan year %d benefits and costs are from the CMS landscape file updated %s and are subject to change. Enrollment is from the CMS %s monthly enrollment report, which leaves out counties where a plan has 10 or fewer members.</p></div>' % (C, YEAR, STARS_DATE, YEAR, LANDSCAPE_DATE, ENROLL_MONTH))
    o.append(zip_script)

    crumbs = [("Home", "/")] + cfg["crumbs"]
    items = [{"@type": "ListItem", "position": i, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs, 1)]
    items.append({"@type": "ListItem", "position": len(items) + 1, "name": C + " Medicare Advantage"})
    q = lambda n, t: {"@type": "Question", "name": n, "acceptedAnswer": {"@type": "Answer", "text": t}}
    faq = [q("Which %s Medicare Advantage plans are offered in %s for %d?" % (C, STATE, YEAR),
             "%s offers %d Medicare Advantage plans with drug coverage in %s for %d: %s." % (C, NP, STATE, YEAR, ", ".join("%s (%s)" % (p["name"], p["id"]) for p in top)))
           if few else
           q("What are the most popular %s Medicare Advantage plans in %s?" % (C, STATE),
             "By %s enrollment, the three most popular %s plans with drug coverage that are still offered for %d are %s." % (STATE, C, YEAR, ", ".join("%s (%s)" % (p["name"], p["id"]) for p in top)))]
    if cfg.get("extra_faq"):
        faq.append(q(*cfg["extra_faq"]))
    if NC <= 12:
        faq.append(q("How many %s counties does %s serve for %d?" % (STATE, C, YEAR),
                     "%s offers Medicare Advantage plans with drug coverage in %d %s counties for %d: %s." % (C, NC, STATE, YEAR, ", ".join(counties))))
    else:
        faq.append(q("How many %s counties does %s serve for %d?" % (STATE, C, YEAR),
                     "%s offers Medicare Advantage plans with drug coverage in %d %s counties for %d. Availability depends on the county you live in." % (C, NC, STATE, YEAR)))
        faq.append(q("How do I get a %s Medicare Advantage quote in %s?" % (C, STATE),
                     "Enter your ZIP code in the quote tool on this page to see current plans, or call %s to speak with a licensed %s Medicare agent." % (PHONE, STATE)))
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "BreadcrumbList", "itemListElement": items}, {"@type": "FAQPage", "mainEntity": faq}]}
    o.append('<script type="application/ld+json">' + json.dumps(ld, separators=(",", ":")) + "</script>")
    code = "".join(o)

    title = "%s Medicare Advantage Plans in %s for %d" % (C, STATE, YEAR)
    v, d = '_builder_version="4.27.4" _module_preset="default"', '_builder_version="4.19.4" _module_preset="default"'
    if cfg["own_h1"]:
        head = ('[et_pb_section fb_built="1" %s custom_padding="0px||0px||false|false"][et_pb_row %s custom_padding="10px||0px||false|false"][et_pb_column type="4_4" %s][et_pb_text %s][wpseo_breadcrumb][/et_pb_text][et_pb_text %s header_font="|600|||||||"]<h1>%s</h1>[/et_pb_text][/et_pb_column][/et_pb_row][/et_pb_section]' % (v, v, v, v, v, title))
    else:
        head = '[et_pb_section fb_built="1" %s][et_pb_row %s][et_pb_column type="4_4" %s][et_pb_text %s][wpseo_breadcrumb][/et_pb_text][/et_pb_column][/et_pb_row][/et_pb_section]' % (d, d, d, d)
    head += '[et_pb_section fb_built="1" %s custom_padding="0px||40px||false|false"][et_pb_row %s width="%s" max_width="1180px" make_fullwidth="on"][et_pb_column type="4_4" %s][et_pb_code %s]' % (v, v, cfg["row_width"], v, v)
    content = head + code + "[/et_pb_code][/et_pb_column][/et_pb_row][/et_pb_section]"

    seo_title = "%d %s Medicare Advantage Plans in %s" % (YEAR, C, STATE)
    assert "\u2014" not in content and "\u2013" not in content, "house style: plain hyphens only"
    assert len(seo_title) <= 60, "SEO title over 60 characters"
    if not 150 <= len(cfg["metadesc"]) <= 160:
        print("note: %s meta description is %d characters (target 150-160)" % (key, len(cfg["metadesc"])))
    payload = dict(title=title, content=content, meta={
        "_yoast_wpseo_title": seo_title, "_yoast_wpseo_metadesc": cfg["metadesc"],
        "_yoast_wpseo_focuskw": "%s Medicare Advantage %s" % (C, STATE)})
    if cfg["own_h1"]:
        payload["meta"].update({"_et_pb_use_builder": "on", "_et_gb_content_width": "1280"})  # hides the theme title
    preview = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
               "<style>body{font-family:Arial,sans-serif;margin:20px}</style></head><body>" + code + "</body></html>")
    summary = "%s: %d plans, %d counties, top 3 %s" % (C, NP, NC, [(p["id"], p["enroll"]) for p in top])
    return payload, preview, summary


if __name__ == "__main__":
    if len(sys.argv) != 5 or sys.argv[1] not in CARRIERS:
        sys.exit(__doc__ + "\nCarriers: " + ", ".join(CARRIERS))
    key, landscape, enrollment, out = sys.argv[1:5]
    payload, preview, summary = build(key, landscape, enrollment)
    os.makedirs(out, exist_ok=True)
    json.dump(payload, open(os.path.join(out, key + ".payload.json"), "w"))
    open(os.path.join(out, key + ".preview.html"), "w").write(preview)
    print(summary)
