# pahealthagents.com page updates

Corrections to pages that are already live on pahealthagents.com. Each is an exact find-and-replace on the page's
content. The "find" text is copied from the live page's HTML on December 28, 2026.

Apply them from **Claude Code on Ryan's Mac** with the prompt at the bottom (log in to pahealthagents.com/wp-admin in
Chrome first). Cloud sessions can't edit the site: they have no WordPress login.

## Done December 29, 2026 (applied from the cloud session with the PA login)

Sections 1 and 2 below are live: checked on the public pages after saving. Backups of the previous content are in
the WordPress revisions for pages 107 and 113.


### 1. Highmark group page (page 107, /groups/highmark/)

Jefferson Health and Highmark announced a three-year contract on December 17, 2026, effective January 1, 2027, pending
Pennsylvania Insurance Department approval. Jefferson and Lehigh Valley Health Network stay in network.
Source: [Highmark press release](https://www.highmark.com/newsroom/press-releases/jefferson-health-and-highmark-announce-letter-of-agreement).

**1a. "Watch for in 2027" list**

Find:

```html
<li>Jefferson Health contract talks with Highmark were still open in November 2026 (deadline January 1, 2027)</li>
```

Replace with:

```html
<li>Jefferson Health and Lehigh Valley Health Network stay in network under a new three-year Highmark contract from January 1, 2027 (pending state approval)</li>
```

**1b. Sources line.** Add the Highmark announcement after the Inquirer link.

Find:

```html
<a href="https://www.inquirer.com/health/jefferson-highmark-ibx-insurance-contract-talks-20261106.html" rel="nofollow noopener" target="_blank">Inquirer: Jefferson, Highmark and IBX contract talks</a>.
```

Replace with:

```html
<a href="https://www.inquirer.com/health/jefferson-highmark-ibx-insurance-contract-talks-20261106.html" rel="nofollow noopener" target="_blank">Inquirer: Jefferson, Highmark and IBX contract talks</a>; <a href="https://www.highmark.com/newsroom/press-releases/jefferson-health-and-highmark-announce-letter-of-agreement" rel="nofollow noopener" target="_blank">Highmark: Jefferson letter of agreement</a>.
```

### 2. UPMC group page (page 113, /groups/upmc/)

The "Where It Is Offered" paragraph gives the individual-market footprint ("about 53 of 67 counties ... marketplace
plans"). For employers, the Pennsylvania Insurance Department's 2027 small group map lists UPMC Health Plan in 26
western counties, plus Clearfield and Crawford through UPMC Health Benefits. UPMC's plans for employers with 51 or more
employees reach much further, into central and northeastern PA. The page's own snapshot already says small group is 26
southwestern counties, so the paragraph contradicts it.
Sources: [PID small group coverage areas](https://www.pa.gov/agencies/insurance/posted-filings-reports-company-orders/posted-product-and-rate-filings/aca-health-rate-filings/coverage-areas-small-group-market),
[UPMC Small Business Advantage](https://www.upmchealthplan.com/employers/plans-and-services/medical-plans/small-business-advantage),
[UPMC Total Advantage (51+)](https://www.upmchealthplan.com/employers/plans-and-services/medical-plans/total-advantage).

Find:

```html
<p class="pha-p">UPMC Health Plan sells plans in about 53 of Pennsylvania&#39;s 67 counties, concentrated in western and central PA, with the lowest-cost marketplace plans in many western counties. This is an illustrative regional guide; availability is county-specific.
```

Replace with:

```html
<p class="pha-p">For small employers (2-50 employees), UPMC&#39;s 2027 plans are filed in western Pennsylvania only: 26 counties for UPMC Health Plan, plus Clearfield and Crawford through UPMC Health Benefits. Employers with 51 or more employees can get UPMC plans across much more of western, central and northeastern PA. This is an illustrative regional guide; availability is county-specific.
```

Note: the find text may be stored as `Pennsylvania's` (a plain apostrophe) rather than `&#39;` in the raw content. Match
whichever is there, and use the same form in the replacement.

## Pending: after January 2, 2027

The Jefferson Health contract with Independence Blue Cross ends December 31, 2026, and no deal had been announced as of
December 24. If it lapses, the Insurance Commissioner has said he will suspend the termination for Jefferson
**hospitals** for up to six months, for fully insured commercial plans only. That doesn't cover Jefferson physician
office visits, self-funded or level-funded plans, Medicare Advantage or Medicaid.
Source: [IBX statement](https://news.ibx.com/newsroom/jefferson-health-negotiations/).

Once the outcome is known, these lines need updating:

| Page | Current text |
|---|---|
| Independence (104, /groups/independence/) | "The open question for 2027 is Jefferson Health: its contract with IBX was still unsettled in November." and "Jefferson Health contract with IBX expires January 1, 2027 unless renewed; Jefferson also sued IBX in July 2026" |
| Compare carriers (628, /groups/compare-carriers/) | "Jefferson Health's contracts with Independence and Highmark expire unless renewed; talks were still open in November 2026." |
| Oscar individual (75, /individual/oscar/) | "Jefferson Health's contracts with Independence Blue Cross and Highmark end December 31 unless they reach a deal. Oscar is not part of that dispute." |

Exact replacements will be added here on January 2.

---

## Prompt to apply the changes (Claude Code on the Mac)

```
git pull. Apply the "Ready now" changes in docs/pa-page-updates.md to
pahealthagents.com using the pahealthagents-page-builder skill (Chrome,
logged-in wp-admin, wp.apiFetch).

For each change:
- Fetch the page's content.raw with ?context=edit.
- Confirm the find text occurs exactly once (allow for &#39; vs a plain
  apostrophe, as the doc notes). If it occurs zero or more than once, stop and
  tell me.
- Replace it, save the page, and keep its status (these pages are published).
- Load the live page with a cache-busting query string and confirm the new text
  shows and the old text is gone.

Change nothing else. When done, tell me each page, what changed, and the live link.
```
