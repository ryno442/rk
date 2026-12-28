# Medicare Advantage carrier pages (ilhealthagents.com)

Builds and refreshes the carrier Medicare Advantage pages from CMS public data.
Every plan, county, premium, deductible, out-of-pocket maximum, star rating and
member count on these pages comes from two CMS files. Nothing is typed in by hand.

| Script | Use it for |
|---|---|
| `build_ma_page.py` | Generate a whole page for a carrier (UnitedHealthcare, HealthSpring, Blue Cross). |
| `refresh_enrollment.py` | Check a hand-edited page (Humana, Aetna, Wellcare, Devoted) against CMS and update its member counts. |

Neither script touches the website. They write files; you post them.

## 1. Get the CMS files

Both are free downloads from cms.gov. Put them outside the repo.

- **Landscape file** (plans, counties, costs, star ratings):
  `https://www.cms.gov/files/zip/cy2027-landscape-202612.zip`
  The file name carries the plan year and the month it was updated.
- **Monthly enrollment by contract/plan/state/county (CPSC)**:
  `https://www.cms.gov/files/zip/monthly-enrollment-cpsc-december-2026.zip`
  Use `CPSC_Enrollment_Info_YYYY_MM.csv` from inside it.

Then set the four dates at the top of `build_ma_page.py`:
`YEAR`, `ENROLL_MONTH`, `LANDSCAPE_DATE` (the "data last updated" date CMS
shows for the landscape file) and `STARS_DATE`.

## 2a. Build a page

```
python3 -I tools/ma_pages/build_ma_page.py healthspring LANDSCAPE.csv CPSC_ENROLLMENT.csv out/
```

Writes `out/healthspring.preview.html` (open it in a browser) and
`out/healthspring.payload.json` (title, content, Yoast title/description/keyphrase).

Post it. New page, as a draft first:

```
curl -X POST -H "Content-Type: application/json" \
  --data-binary @out/healthspring.payload.json \
  "https://ilhealthagents.com/wp-json/wp/v2/pages?status=draft"
```

Existing page: POST the same file to `/wp-json/wp/v2/pages/<id>`.
Page ids: UnitedHealthcare 20027, HealthSpring 18915, Blue Cross 17651.

A carrier with three plans or fewer gets a card for every plan instead of a
"3 most popular" section and a second table.

To add a carrier, add an entry to `CARRIERS`. `name` must be the carrier's
"Organization Marketing Name" exactly as the landscape file spells it.

## 2b. Refresh a hand-edited page

```
curl "https://ilhealthagents.com/wp-json/wp/v2/pages/19336?context=edit" -o humana.json
python3 -I tools/ma_pages/refresh_enrollment.py humana.json "Humana" LANDSCAPE.csv CPSC_ENROLLMENT.csv humana.update.json
curl -X POST -H "Content-Type: application/json" --data-binary @humana.update.json \
  "https://ilhealthagents.com/wp-json/wp/v2/pages/19336"
```

Page ids and names: Humana 19336 `"Humana"`, Aetna 19335 `"Aetna Medicare"`,
Wellcare 18356 `"Wellcare"`, Devoted 18846 `"Devoted Health"`.

It changes only the three member counts and the enrollment month. If the plan
list, the top three, a county list or a cost no longer matches CMS, it prints
what differs and writes nothing.

## What the scripts refuse to do

- A plan whose costs differ between counties stops the build (one row per plan would be wrong).
- A plan under CMS sanction stops the build.
- Special Needs Plans and plans without drug coverage are left out (MA-PD only).

## Notes

- Authentication: the curl commands need a WordPress application password
  (`-u "user:app password"`), or run them in a Claude session where the
  credential is saved on the environment. Never commit one.
- Counties where a plan has 10 or fewer members are hidden by CMS, so state
  totals are slightly low. The page footnote says so.
- Illinois only for now: state, phone and site are constants at the top of
  `build_ma_page.py`.
- Last verified 2026-12-28: both scripts reproduce the live pages exactly from
  the December 2026 files.
