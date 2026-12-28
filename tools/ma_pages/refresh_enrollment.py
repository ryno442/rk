"""Check an existing carrier Medicare Advantage page against CMS data and refresh its enrollment figures.

Usage:
  python3 -I tools/ma_pages/refresh_enrollment.py PAGE.json "ORG NAME" LANDSCAPE.csv CPSC_ENROLLMENT.csv OUT.json

PAGE.json is the page as returned by GET /wp-json/wp/v2/pages/<id>?context=edit.
ORG NAME is the carrier's "Organization Marketing Name" in the landscape file
(Humana, Aetna Medicare, Wellcare, Devoted Health, HealthSpring, UnitedHealthcare).

For hand-edited pages (Humana, Aetna, Wellcare, Devoted) that must keep their extra sections.
It verifies that the page's plan list, top-3 order, county lists, deductibles and out-of-pocket
maximums still match CMS, then changes only the three member counts and the enrollment month.
If anything else is out of date it stops and says what, and writes nothing: fix that by hand
or rebuild the page with build_ma_page.py. Writes OUT.json ({"content": ...}) to POST back.
"""

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_ma_page import ENROLL_MONTH, load_plans, money  # noqa: E402


def main(page_json, org, landscape, enrollment, out_json):
    content = json.load(open(page_json))["content"]["raw"]
    plans = {p["id"]: p for p in load_plans(landscape, enrollment, org)}
    rank = sorted(plans, key=lambda k: -plans[k]["enroll"])[:3]
    problems = []

    # 1. the all-plans table lists exactly the plans CMS lists, with the same costs
    start = content.index("All %s Medicare Advantage Plans" % org.replace(" Medicare", ""))
    table = content[start:content.index("</table>", start)]
    on_page = set(re.findall(r"[HR]\d{4}-\d{3}", table))
    if on_page != set(plans):
        problems.append("plan list differs: only on page %s, only in CMS %s" % (sorted(on_page - set(plans)), sorted(set(plans) - on_page)))
    for pid in on_page & set(plans):
        row = table[table.index(pid):table.index(pid) + 260]
        for label, v in (("premium", plans[pid]["prem"]), ("max out-of-pocket", plans[pid]["moop"])):
            if money(v) not in row:
                problems.append("%s %s should be %s" % (pid, label, money(v)))

    # 2. the three plan cards are the top three by enrollment, in order, with current facts
    cards = [(m.start(), m.group(1).upper()) for m in re.finditer(r'id="plan-([hr]\d{4}-\d{3})"', content)]
    if [k for _, k in cards] != rank:
        problems.append("top 3 changed: page %s, CMS %s (rebuild the cards)" % ([k for _, k in cards], rank))
    short = ENROLL_MONTH.split()[0][:3] + " " + ENROLL_MONTH.split()[1]
    new = content
    for n, (pos, pid) in enumerate(cards):
        if pid not in plans:
            continue
        end = cards[n + 1][0] if n + 1 < len(cards) else start
        card, p = content[pos:end], plans[pid]
        if sorted(re.findall(r"<li>([^<]+)</li>", card)) != p["counties"]:
            problems.append("%s county list differs from CMS" % pid)
        for label, need in (("drug deductible", "Annual drug deductible: %s<" % money(p["ded"])),
                            ("max out-of-pocket", money(p["moop"])),
                            ("star rating", None if p["star"] is None else "%g" % p["star"])):
            if need and need not in card and not (label == "star rating" and "%.1f out of 5" % p["star"] in card):
                problems.append("%s %s should be %s" % (pid, label, need.rstrip("<")))
        fixed, hits = re.subn(r"enrollment \([A-Za-z]+ \d{4}\)</td><td>[\d,]+ members",
                              "enrollment (%s)</td><td>%s members" % (short, "{:,}".format(p["enroll"])), card)
        if hits != 1:
            problems.append("%s: expected one enrollment row in its card, found %d" % (pid, hits))
        assert new.count(card) == 1
        new = new.replace(card, fixed)
        print("%s %s: %s members" % (pid, p["name"], "{:,}".format(p["enroll"])))

    new, hits = re.subn(r"monthly enrollment report \([A-Za-z]+ \d{4}\)", "monthly enrollment report (%s)" % ENROLL_MONTH, new)
    if hits != 1:
        problems.append("expected one 'monthly enrollment report (Month YYYY)' sentence, found %d" % hits)

    if problems:
        sys.exit("NOT UPDATED. The page disagrees with CMS:\n  - " + "\n  - ".join(problems))
    if new == content:
        print("Already current for %s. Nothing to save." % ENROLL_MONTH)
        return
    json.dump({"content": new}, open(out_json, "w"))
    print("Wrote %s (%d -> %d characters). Everything else on the page matches CMS." % (out_json, len(content), len(new)))


if __name__ == "__main__":
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    main(*sys.argv[1:6])
