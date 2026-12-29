# Annual figure refresh (tax, HSA, ACA, Medicare)

Scripts used in December 2026 to move blog posts on ilhealthagents.com from 2026 to 2027
federal figures through the WordPress REST API. They are a record of what was changed and a
starting point for next year, not a turnkey tool: the replacement strings are tied to the
wording each post had at the time.

Authentication is supplied by the session's network proxy. No credentials are stored here.

## Files

- `taxlib.py` - helpers. `apply()` makes asserted, whitespace-tolerant replacements, checks tag
  balance, dash rule and SEO lengths, saves, then re-reads to confirm. `S` at the top is the
  working folder holding `q<ID>.json` copies of each post; change it before running.
- `scan_old_figures.py` - finds posts that still quote prior-year figures.
- `ctx.py` - prints the paragraphs of given posts that match a pattern.
- `p14672.py`, `p14693.py`, `p3.py`, `p4.py` - first round: 16 tax, HSA and Medicare posts.
- `p5.py` - second round: 30 more posts and the two HSA calculators. Dry run by default; `--go` saves.
- `chk20.js`, `chk21.js`, `chk22.js`, `calc.js`, `calc2.js` - Playwright live checks.

## 2027 figures used, with sources

| Item | 2027 | Source |
|---|---|---|
| Medicare Part B premium / deductible | $209.40 / $292 | CMS fact sheet, Nov 17, 2026 |
| Medicare Part A deductible | $1,776 | CMS fact sheet |
| IRMAA first threshold (single / joint) | $112,000 / $224,000 | CMS fact sheet |
| HSA limit (self / family) | $4,500 / $9,000 | Rev. Proc. 2026-24 |
| HDHP minimum deductible | $1,750 / $3,500 | Rev. Proc. 2026-24 |
| HDHP out-of-pocket maximum | $8,700 / $17,400 | Rev. Proc. 2026-24 |
| Excepted-benefit HRA | $2,250 | Rev. Proc. 2026-24 |
| Employer penalties | $3,780 / $5,670 | Rev. Proc. 2026-22 |
| Affordability percentage | 10.22% | Rev. Proc. 2026-26 |
| Applicable percentage table | 2.15% to 10.22% | Rev. Proc. 2026-26 |
| Standard deduction (single / joint) | $16,600 / $33,200 | Rev. Proc. 2026-35 |
| Health FSA limit / carryover | $3,500 / $700 | Rev. Proc. 2026-35 |
| QSEHRA (self / family) | $6,700 / $13,550 | Rev. Proc. 2026-35 |
| Social Security wage base | $192,300 | SSA |
| Poverty guideline, 1 / 4 people | $15,960 / $33,000 | HHS 2026 guidelines (used for 2027 coverage) |

Calculated, not read from a published document, and still to be confirmed:

- ACA out-of-pocket maximum $12,000 / $24,000 (statutory formula from the premium adjustment percentage).
- Reduced caps for Silver cost-sharing plans $4,000 and $9,600 (family $8,000 and $19,200).
- Federal poverty line safe harbor $135.92 a month.

Not found: the 2027 Part D national base beneficiary premium. Posts quote the 2026 amount ($38.99) with a note.
