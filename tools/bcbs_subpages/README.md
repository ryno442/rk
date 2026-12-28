# Blue Cross plan sub-page builder

`build_subpages.py` rebuilds the 17 Blue Cross and Blue Shield of Illinois individual-plan
sub-pages on ilhealthagents.com (network overviews and metal-tier pages) from data the site
already publishes:

- the plans page (id 18978, `/carriers/bluecross-blueshield-illinois/2027-plans/`): the
  "Compare all 34 plans" tables and the Silver cost-sharing reduction table
- the carrier hub (id 101): the age-40 premium table

It never invents figures. If the plan count, deductible / out-of-pocket pairs, or the
cost-sharing table disagree between the two source pages and the script, it stops.

## Run

```sh
B=https://ilhealthagents.com/wp-json/wp/v2
IDS="5024 532 3907 4119 18233 11663 10431 687 10414 11676 12137 12146 12142 12666 12833 12874 12860 18978 101"
{ echo '{'; sep=; for id in $IDS; do printf '%s"%s":' "$sep" $id; curl -sS "$B/pages/$id?context=edit"; sep=,; done; echo '}'; } > pages.json
python3 -I build_subpages.py pages.json out/
```

`out/<id>.json` is the REST payload (content plus Yoast title and description) and
`out/<id>.html` is a standalone preview of the generated block. Pages already up to date are
reported as `(no change)`. To save one:

```sh
curl -sS -X POST -H 'Content-Type: application/json' --data-binary @out/532.json "$B/pages/532"
```

Then re-read the page with `context=edit` and compare `content.raw` with the payload.

## What it does to a page

- First run on an old page: keeps the header, ZIP quote tool, breadcrumb and quote/provider
  buttons, and the trailing notice and CTA sections; replaces everything between with one
  code module (`<div class="bc27">`) holding the plan table(s), cost-sharing table for
  Silver, notes, related links and phone CTA.
- Later runs: replaces only that code module.

## For a new plan year

1. Update the plans page and hub first; they are the source.
2. In the script update `YEAR`-specific text, `PLANS_PAGE`, `N_PLANS`, the `NET` network
   descriptions, county lists and tier slugs, the `CSR` table, and the SEO titles.
3. Check `PAGES`: a tier that a network no longer sells needs its own handling (see the
   MyBlue Plus Bronze page, 12833, which has no 2027 plan and now redirects to the overview).

## Page ids

Blue Choice Preferred PPO 5024 (bronze 532, gold 3907, silver 4119, security 18233);
Blue Precision HMO 11663 (bronze 10431, gold 687, silver 10414);
BlueCare Direct with Advocate 11676 (bronze 12137, gold 12146, silver 12142);
MyBlue Plus POS 12666 (bronze 12833, gold 12874, silver 12860).
