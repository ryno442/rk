# Ambetter of Illinois plan page builder

`build_ambetter.py` rebuilds the plan tables on three ilhealthagents.com pages from
Ambetter's own Summaries of Benefits and Coverage (SBCs):

- Premier Gold (id 13166) and Premier Silver (id 13151): the whole plan section
- Ambetter hub (id 10533): the all-plans comparison table

It never invents figures. Each SBC is read twice (text order and column position) and the
run stops if the readings disagree, if two ids of the same plan name differ, or if a PDF is
not an Ambetter of Illinois HMO summary for the expected year.

## Get the source documents

Plan list (all states; filter `State` = IL):
`https://www.ambetterhealth.com/content/dam/centene/Centene%20Corporate/web-files/Grid/2027-AMB-Grid-Brochure-V3.csv`
(the path is in the page source of `https://www.ambetterhealth.com/en/il/2027-brochures/`).

SBCs: `https://api.centene.com/SBC/2027/<HiosID>.pdf`, e.g. `27833IL0140029-01.pdf`.
Variant `-01` is the standard on-exchange plan; `-04`, `-05`, `-06` are the 73%, 87% and
94% cost-sharing reduction versions of Silver plans.

- `SBC_DIR`: the `-01` PDF for every Illinois plan id in the grid (25 for 2027)
- `CSR_DIR`: the `-04`, `-05`, `-06` PDFs for one id of each Silver plan (15 for 2027)

The environment must allow `www.ambetterhealth.com` and `api.centene.com`.

## Run

```sh
B=https://ilhealthagents.com/wp-json/wp/v2
for id in 13166 13151 10533; do curl -sS "$B/pages/$id?context=edit" -o pages/g$id.json; done
python3 -I build_ambetter.py sbc/ csr/ pages/ out/
curl -sS -X POST -H 'Content-Type: application/json' --data-binary @out/13151.json "$B/pages/13151"
```

`out/<id>.json` is the REST payload, `out/<id>.html` a preview. Pages already current are
reported as `(no change)`.

## Notes

- The pages used a shared Divi library module (15489) for the provider finder and formulary
  links. The site renders that module from the library, not from page content, and the
  library is not reachable over REST, so the script detaches it on these pages and writes
  the links inline.
- For a new year update `YEAR`, the URLs at the top, `COUNTIES`, and the plan-count asserts.
- Not covered: premiums (none are published in the SBCs), the hub's plan rating cards, and
  the hub's rate-filing table.
