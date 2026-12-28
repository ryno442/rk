# Site audit summary (December 28, 2026)

Read-only crawl of all ten sites (the original six, then Arizona, Colorado, Ohio and Wisconsin) with `tools/site_audit.py`: every page in each Yoast sitemap, and every internal link
on those pages. Full per-site reports are in this folder. External websites couldn't be checked from the audit
environment, so links that leave a site are listed but not tested.

**Good news first:** no site has broken pages in its sitemap, and broken internal links are almost nonexistent.
Pennsylvania and Indiana were clean on links, titles and descriptions.

## Fixed on December 28 (Illinois, from the cloud session)

- Homepage "Medicare" blurb and the "Learn More" button on `/individual-health-insurance/carriers/` pointed at the
  unpublished draft page 11727 (`/?page_id=11727`, 404). Both are Divi dynamic links; they now point at page 1724,
  `/medicare-supplement/`.
- `/carriers/bluecross-blueshield-illinois/medicare-part-d/`: "Compare 2026 Part D Plans" button now says 2027.
- `/carriers/bluecross-blueshield-illinois/2027-plans/` was updated by another session the same morning to the
  extended December 31 deadline (below), so it was left as is.

**Get Covered Illinois extended the deadline for January 1 coverage to December 31, 2026** after a December 10
platform outage ([GCI release](https://getcovered.illinois.gov/latest-news/release-1211202611.html)); open enrollment
still ends January 15. Illinois pages should say so until December 31. Still to do on Illinois:
- `/open-enrollment-2027/` says plans chosen now start February 1; until December 31 it should give the extended date.
- `/carriers/bluecross-blueshield-illinois/medicare-part-d/`: the plan tabs still show 2026 premiums and the $615
  deductible ("For 2026, BCBSIL offers..."). Refresh with BCBSIL's 2027 Part D plans. The tabs are "Whistles" items,
  which the REST API can't edit, so do it from the Mac.
- `/insurance-news/illinois-open-enrollment-deadlines/` reportedly says open enrollment must end by December 31; the
  official end date is January 15, 2027. Check and correct.
- Nine state-based marketplaces were hit by the same outage. Check whether Pennie (Pennsylvania) also extended its
  January 1 deadline before publishing Pennsylvania's open enrollment page.

## Fix first: passed deadlines still on live pages

Open enrollment's January 1 deadline (December 15, or December 31 in California) has passed, but these pages still
tell visitors to act by then. Change them to lead with the final deadline, with coverage starting
February 1.

Final deadlines: **January 31, 2027 for HealthCare.gov states (Texas, Florida, Indiana)**, extended by CMS on
December 15 from January 15; January 15 for Pennie (Pennsylvania) and Get Covered Illinois; January 31 for Covered
California. Texas, Florida and Indiana pages that say open enrollment ends January 15 are now wrong too.

| Site | Pages |
|---|---|
| Texas | `/open-enrollment-2027/`, `/bluecross-blueshield/2027-plans/`, `/individual-health-insurance/2027-plans/`, `/individual-health-insurance/antidote/`, `/individual-health-insurance/oscar/`, `/individual-health-insurance/scott-and-white-health-plans-tx/` |
| Indiana | `/carriers/`, `/individual-health-insurance/ambetter/`, `/individual-health-insurance/amerihealth/`, `/individual-health-insurance/anthem/`, `/individual-health-insurance/caresource/`, `/individual-health-insurance/unitedhealthcare/` |
| Florida | `/open-enrollment-2027/`, `/florida-marketplace-plan-auto-renew-2027/`, `/unitedhealthcare-adventhealth-florida-2027/` |
| Illinois | `/carriers/aetna/medicare-advantage/` (says Aetna's network termination is December 15, 2026: check whether it happened and update) |
| Group quote pages | `/group-insurance/quote/` (Texas) and `/groups/quote/` (Pennsylvania) list December 15, 2026 as an upcoming effective-date deadline. Roll the date list forward. |

## Fix next: 2026 Medicare figures on 2027 pages

Ready to apply: `drafts/ca/2027-medicare-numbers.html` (California's article, updated in place) and
`docs/in-page-updates.md` (exact find-and-replace rules and a Mac prompt for the five Indiana pages).

CMS published the 2027 figures on November 17, 2026: Part A deductible **$1,776** (was $1,736), Part B deductible
**$292** (was $283), Part B premium **$209.40** (was $202.90), Part D out-of-pocket cap **$2,400** (was $2,100).

| Site | Pages |
|---|---|
| California | `/2026-medicare-numbers/` is a 2026 figures article whose excerpt appears in blog listings and post footers across the site (`/learn/articles/`, `/covered-california-open-enrollment-guide/`, `/medi-cal-changes-2027-hr1/` and more). Publish a 2027 version. `/medicare/aetna-medicare-advantage/` cites the $2,100 drug cap. |
| Indiana | `/anthem-bcbs/medicare-supplement-overview/`, `/anthem-bcbs/plana/`, `/medicare/mutual-of-omaha/`, `/medicare/mutual-of-omaha/mutual-of-omaha-plan-a/` ($1,736 and $283), and `/medicare/part-d/` ($2,100 cap) |
| Illinois | `/carriers/bluecross-blueshield-illinois/medicare-part-d/` (see "Still to do on Illinois" above) |

## Fix when convenient

- **Missing H1 headings:** Illinois has 62 pages with no H1 (common on Divi pages where the theme hides the page
  title), Texas 10 and California 5. Each page should have exactly one. The full lists are in the site reports.
  (A ZIP-code widget script on every Illinois page contains an `<h1>` inside JavaScript; browsers ignore it, and the
  audit does too.)
- **Missing meta descriptions:** Texas 3, California 2, Florida 2, Illinois 1. Listed in the site reports.
- **Duplicate titles:** a few per site; listed in the reports.
- **Links that forward to other websites:** Illinois `/carriers/bluecross-blueshield-illinois/blue-extras-discount-program/`
  goes to Blue365, and Texas `/mutualofomaha/medicare-supplement-application.pdf` goes to applyformedsupp.com. Open each
  once in a browser to make sure the destination still works.

## Arizona, Colorado, Ohio and Wisconsin (audited December 28)

Same crawl, run later the same day. Reports: `arizonahealthagents.com.md`, `coloradohealthagents.com.md`,
`ohiohealthagents.com.md`, `wisconsinhealthagents.com.md`. No real broken links or broken sitemap pages on any of the
four.

Exact fixes for the Ohio and Arizona items below, with Mac prompts: `docs/oh-az-page-updates.md`.

**Fix first**
- **Ohio's homepage open enrollment popup** (Divi Supreme popup 6637) still says open enrollment ends January 15 and
  to enroll by December 15. Every homepage visitor sees it.
- **Ohio carrier pages give the wrong deadlines.** Ohio uses HealthCare.gov, where open enrollment now ends
  **January 31, 2027**. `/insurance-carriers/amerihealth-caritas-next/` says it ends January 15 and gives the passed
  December 15 deadline; `/insurance-carriers/caresource/` says open enrollment runs "November 1 through December 15,
  2026". Check Ohio's other carrier pages for "January 15" too.
- **Arizona Medigap pages use 2026 figures** ($1,736 Part A and $283 Part B deductibles) on 9 pages:
  `/medicare/`, the Mutual of Omaha overview and Plan A, F, G and N pages, and the BCBSAZ overview, Plan F, G and N
  pages. 2027 figures: $1,776 and $292. The Mutual of Omaha pages match Indiana's layout, so the rules in
  `docs/in-page-updates.md` cover most of them; the BCBSAZ pages and Plan F's "The Part A deductible for 2026 is
  $1,736" need their own edits. Afterwards, no page should contain `$1,736` or `$283`.

**Check**
- Colorado `/carriers/`: says Cigna won't offer individual plans in Colorado after the 2026 plan year. If that's
  done, reword it ("Cigna no longer offers...") and drop "enroll now to lock in coverage".
- Arizona `/oscar-health/` describes "Oscar's 2026 plans"; Ohio `/antidote-health-ohio/` cites the 2026 directory.
  Update to 2027 if the plan data has been refreshed.
- Arizona `/dentalplans/` and `/dentalplans/humana-dental/` show "2026 rates".
- Wisconsin `/group-insurance/` lists December 15, 2026 in a dates timeline; make sure it doesn't read as an
  upcoming deadline.

**Fix when convenient**
- Missing H1s: Colorado 10 pages (including `/short-term-health-insurance/` and `/colorado-hospital-insurance-guide/`),
  Arizona `/individual-health-insurance/`, Wisconsin `/category/guides/`. Ohio's 7 appointment and contact pages
  have 2 H1s each.
- Colorado: the Mutual of Omaha Plan N page has the title "Mutual of Omaha Plan G".
- Missing meta descriptions: Ohio `/insurance-carriers/anthem-medicare-plans/` and `/subsidy-cliff-calculator/`.

**Not problems**
- Wisconsin's six "403" pages load normally (200). The site's BlogVault firewall blocked the crawler partway through
  for making too many requests. Re-run Wisconsin's audit from the Mac, or more slowly, if a clean report is wanted.
- Colorado `/carriers/rocky-mountain-health/` mentions December 15 only to say that deadline has passed, which is correct.

## Not problems

- Many "2025" findings in the reports are correct history ("launched in 2025", case studies, past rate changes), and
  "$2,100" often appears in rate tables or examples rather than as the old Medicare drug cap. The site reports quote
  the text so each can be judged quickly.
- Illinois `/carriers/delta-dental/` showed an error once during the crawl but loads normally.

## Re-running the audit

```
python3 tools/site_audit.py <site>
```

The machine running it must be able to reach the site. It writes `docs/audit/<site>.md`.
