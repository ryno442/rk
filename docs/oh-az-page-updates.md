# Ohio and Arizona: live page fixes

Built December 28, 2026 from the live sites' HTML, after the audit (`docs/audit/README.md`). Apply from **Claude Code
on Ryan's Mac**, logged in to each site's wp-admin in Chrome, with the prompts at the bottom. Save a copy of anything
before changing it.

---

## Ohio (ohiohealthagents.com): wrong open enrollment dates

**Status December 28:** done by Ryan in wp-admin: the homepage popup text and end date, the CareSource box and the
first AmeriHealth Caritas Next sentence. The preview page 6639 was set to private from the cloud session. **Still
wrong:** the AmeriHealth "Your final premium" table cell. It comes from a hidden `apr-oh-wrap` block that code adds to
carrier pages (Post Snippets, a custom plugin or the iHealth theme), not from any page or post.

Ohio uses HealthCare.gov. CMS extended open enrollment to **January 31, 2027**, and the December 15 deadline for
January 1 coverage has passed (it was later extended to December 22, which has also passed). Plans chosen now start
February 1, 2027.

### 1. Homepage open enrollment popup (fix first)

Every homepage visitor sees it. It's a Divi Supreme popup (`dsm-popup-6637`), not part of the homepage's own
content (page 1346), so look for it in **Divi > Theme Builder**, the **Divi Library**, or the popup settings of the
Divi Supreme plugin. The test page `/oe-popup-preview/` (page 6639) describes it.

| Find | Replace with |
|---|---|
| `Open Enrollment runs <strong>November 1, 2026 through January 15, 2027</strong>. Enroll by <strong>December 15</strong> for coverage starting January 1. If you enroll between December 16 and January 15, coverage starts February 1.` | `Open Enrollment runs <strong>November 1, 2026 through January 31, 2027</strong>. Plans chosen now start <strong>February 1, 2027</strong>.` |

Keep the "What this means for you" paragraph. If the popup has a display schedule ending January 15, extend it to
January 31, 2027. The preview page 6639 is public and repeats the old dates. Set it to private or draft, unless
Ryan wants it kept.

### 2. CareSource carrier page (`/insurance-carriers/caresource/`)

This is a carrier taxonomy archive (term 22), not a page. The text sits in the "More About This Carrier" box: look
in **the term's edit screen** (its description or a custom field), or in the Theme Builder template for carrier
archives.

| Find | Replace with |
|---|---|
| `To stay covered in 2027 you will need to choose a new carrier during open enrollment, November 1 through December 15, 2026.` | `To stay covered in 2027 you will need to choose a new carrier during open enrollment, which runs through January 31, 2027. Plans chosen now start February 1, 2027.` |

From January 1, also change `Your 2026 CareSource plan stays in effect through December 31, 2026. Nothing changes
for the rest of this plan year.` to `CareSource individual plans ended December 31, 2026.`

### 3. AmeriHealth Caritas Next carrier page (`/insurance-carriers/amerihealth-caritas-next/`)

Carrier taxonomy archive, term 56. Two places:

| Find | Replace with |
|---|---|
| `Open Enrollment runs November 1, 2026 through January 15, 2027. Plans chosen by December 15, 2026 start January 1, 2027. Outside that window you typically need a qualifying Special Enrollment Period.` | `Open Enrollment runs November 1, 2026 through January 31, 2027. Plans chosen now start February 1, 2027. After January 31 you typically need a qualifying Special Enrollment Period.` |
| `Open Enrollment runs November 1, 2026 through January 15, 2027, and plans chosen by December 15, 2026 start January 1, 2027.` | `Open Enrollment runs November 1, 2026 through January 31, 2027, and plans chosen now start February 1, 2027.` |

Then search the other Ohio carrier archives and templates for `January 15` and `December 15` and list any you find.

---

## Arizona (arizonahealthagents.com): 2026 Medicare figures

**Status December 29:** done. The figure swaps on all ten pages were already live (saved December 28). The page 656
cost example was fixed from the cloud session ($1,478 total, $134 savings) and checked on the live page.

Ten pages quote 2026 Medicare figures. 2027 figures (CMS, November 17, 2026):

| | 2026 | 2027 |
|---|---|---|
| Part A deductible | $1,736 | $1,776 |
| Part B deductible | $283 | $292 |
| Hospital days 61-90 | $434/day | $444/day |
| Lifetime reserve days | $868/day | $888/day |
| Skilled nursing days 21-100 | $217/day | $222/day |

### Pages

| ID | Page | Replacements |
|---|---|---|
| 656 | `/medicare/mutual-of-omaha/` | 33, plus the cost example below |
| 2301 | `/medicare/mutual-of-omaha/mutual-of-omaha-plan-n/` | 10 |
| 3396 | `/bcbs-arizona/medicare-supplement-overview/` | 9 |
| 3401 | `/bcbs-arizona/bcbsaz-plann/` | 8 |
| 3404 | `/bcbs-arizona/plang/` | 7 |
| 2279 | `/medicare/mutual-of-omaha/mutual-of-omaha-plan-g/` | 6 |
| 2293 | `/medicare/mutual-of-omaha/mutual-of-omaha-plan-f/` | 5 |
| 3400 | `/bcbs-arizona/medicare-supplement-overview/bcbaz-planf/` | 4 |
| 336 | `/medicare/` | 2 |
| 7447 | `/medicare/mutual-of-omaha/mutual-of-omaha-plan-a/` | 2, plus the source note below |

The counts come from testing these rules on each page's live HTML on December 28. Afterwards no page had a 2026 figure
left.

### Rules for all ten pages

Apply in this order, replacing **every** occurrence. The longer phrases go first so their year changes too.

| Find | Replace with |
|---|---|
| `The Part A deductible for 2026 is $1,736` | `The Part A deductible for 2027 is $1,776` |
| `(which is $283 in 2026 )` | `(which is $292 in 2027)` |
| `(which is $283 in 2026)` | `(which is $292 in 2027)` |
| `($1,736 per benefit period in 2026)` | `($1,776 per benefit period in 2027)` |
| `($1,736 in 2026)` | `($1,776 in 2027)` |
| `($283 in 2026)` | `($292 in 2027)` |
| `$1,736` | `$1,776` |
| `$283` | `$292` |
| `$217` | `$222` |
| `$434` | `$444` |
| `$868` | `$888` |

The last five are bare-number swaps. They're safe on these pages because every match is a Medicare figure: checked
on December 28, none is a premium or rate. If a page has changed since, look at any match next to "premium",
"month" or "rate" before replacing it.

### Page 656 only: the Plan F vs Plan G cost example

The example was already wrong ($1,186 + $283 is $1,469, but it showed $1,352). After the rules above, fix the totals:

| Find | Replace with |
|---|---|
| `<strong> $1,352  </strong>` | `<strong> $1,478  </strong>` |
| `-$1,469` | `-$1,478` |
| `<strong>  $143</strong>` | `<strong>  $134</strong>` |

That's $1,186 + $292 = $1,478, and $1,612 - $1,478 = $134. The spaces inside `<strong>` may differ in the raw
content; match the numbers. The paragraph also says "Go through the following cost comparison with your clients",
which reads as written for agents, not consumers. Ryan may want to reword it.

### Page 7447 only: source note

| Find | Replace with |
|---|---|
| `Benefits and 2026 amounts are from Medicare.gov and CMS.` | `Benefits and 2027 amounts are from Medicare.gov and CMS.` |

---

## Prompts (Claude Code on the Mac)

Ohio:

```
git pull. Apply the Ohio section of docs/oh-az-page-updates.md to
ohiohealthagents.com in my logged-in Chrome. First find where each piece of text
lives (the dsm-popup-6637 popup, and the CareSource and AmeriHealth Caritas Next
carrier archive text) and tell me before changing anything. Save a copy of each
before editing. Change only the text in the doc. Afterwards load the homepage and
both carrier pages with a cache-busting query string and confirm January 31
shows and "December 15" and "January 15" are gone. Then list any other Ohio
carrier pages that still say January 15 or December 15.
```

Arizona:

```
git pull. Apply the Arizona section of docs/oh-az-page-updates.md to
arizonahealthagents.com in my logged-in Chrome (WordPress REST API with a nonce
from /wp-admin/admin-ajax.php?action=rest-nonce or wpApiSettings on
post-new.php). For each of the 10 page IDs: fetch content.raw with
?context=edit, save a copy, apply the rules in order (plus the page 656 and 7447
extras), and save, keeping the page's status. The find text was copied from the
rendered page; if raw content differs only in entities or spacing, match the raw
form. Stop and show me anything that doesn't match as expected. Afterwards load
each page with a cache-busting query string and confirm no $1,736, $283, $217,
$434 or $868 remains. Give me a table of page, replacements made, and link.
```
