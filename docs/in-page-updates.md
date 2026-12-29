# indianahealthagents.com: 2027 Medicare figures

Five live Indiana pages still quote 2026 Medicare figures. CMS published the 2027 figures on November 17, 2026, and the
Part D figures in its CY2027 Rate Announcement. These are exact find-and-replace rules, built from the live pages' HTML
on December 28, 2026. Apply them from **Claude Code on Ryan's Mac** with the prompt at the bottom (log in to
indianahealthagents.com/wp-admin in Chrome first).

| 2026 figure | 2027 figure |
|---|---|
| Part A deductible $1,736 | $1,776 |
| Part B deductible $283 | $292 |
| Skilled nursing days 21-100 $217/day | $222/day |
| Part D deductible $615 (maximum) | $700 |
| Part D out-of-pocket cap $2,100 | $2,400 |

## Pages

**Status December 29:** done. The four Medigap pages were already fixed (saved December 28); the Part D page (9748) was
fixed from the cloud session and checked live.

| Page | ID | What it has |
|---|---|---|
| `/anthem-bcbs/medicare-supplement-overview/` | 3396 | Part A and B deductibles in the overview and the plan lists |
| `/anthem-bcbs/plana/` | 10013 | Part A and B deductibles and skilled nursing, in a list and a table |
| `/medicare/mutual-of-omaha/` | 656 | Same as the Anthem overview, plus the Plan G vs. Plan F comparison and the Plan A list |
| `/medicare/mutual-of-omaha/mutual-of-omaha-plan-a/` | 10011 | Same as the Anthem Plan A page |
| `/medicare/part-d/` | 9748 | The Part D deductible and out-of-pocket cap |

## Rules for the four Medigap pages (3396, 10013, 656, 10011)

Replace **every** occurrence, in this order (longest first, so a shorter rule can't break a longer one):

| Find | Replace with |
|---|---|
| `($1,736 per benefit period in 2026)` | `($1,776 per benefit period in 2027)` |
| `($217 a day for days 21 to 100 in 2026)` | `($222 a day for days 21 to 100 in 2027)` |
| `($217 a day in 2026)` | `($222 a day in 2027)` |
| `($1,736 in 2026)` | `($1,776 in 2027)` |
| `($283 in 2026)` | `($292 in 2027)` |
| `Part A hospital deductible ($1,736)` | `Part A hospital deductible ($1,776)` |
| `Part B deductible ($283)` | `Part B deductible ($292)` |

After the rules run, none of these pages should contain `$1,736`, `$283` or `$217`. If any remain, stop and show them
to me rather than guessing.

## Rules for the Part D page (9748)

| Find | Replace with |
|---|---|
| `what it costs under the $2,100 out-of-pocket cap` | `what it costs under the $2,400 out-of-pocket cap` |
| `No plan may charge more than $615 in 2026, rising to $700 in 2027.` | `No plan may charge more than $700 in 2027 (it was $615 in 2026).` |
| `<strong>$2,100 annual out-of-pocket cap.</strong> In 2026, what you pay out of pocket for covered Part D drugs is capped at $2,100 per year, rising to $2,400 in 2027.` | `<strong>$2,400 annual out-of-pocket cap.</strong> In 2027, what you pay out of pocket for covered Part D drugs is capped at $2,400 per year (it was $2,100 in 2026).` |

Each should match exactly once. Afterwards, check the rest of the page for any other 2026-only statements and list them
for me without changing them.

---

## Prompt to apply the changes (Claude Code on the Mac)

```
git pull. Apply docs/in-page-updates.md to indianahealthagents.com in my
logged-in Chrome (WordPress REST API with a nonce from
/wp-admin/admin-ajax.php?action=rest-nonce or wpApiSettings on post-new.php).

For each page ID listed:
- Fetch content.raw with ?context=edit and save a copy before changing anything.
- Apply the doc's rules for that page, in the order given. The find text was
  copied from the rendered page; if raw content differs only in entities or
  quote marks, match the raw form. If a rule that should match doesn't, stop and
  tell me.
- Save, keeping the page's status, then load the live page with a
  cache-busting query string and confirm the 2027 figures show and the 2026
  ones are gone.

Change nothing else. When done, list each page, how many replacements were made,
and the live link.
```

## California

**Done December 29:** post 5647 now has the 2027 title and body (checked live). The `/medicare/` Birthday Rule heading
had lost its `birthday-rule` anchor in the Kadence move; it was added back so `/medicare/#birthday-rule` links land.

California's 2027 Medicare numbers article is a separate draft: `drafts/ca/2027-medicare-numbers.html`. It replaces
the body and title of post 5647 (`/2026-medicare-numbers/`) in place; the post's Yoast title and description already say
2027.
