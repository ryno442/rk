# Publishing prompts

Copy-paste prompts for publishing the drafts in `drafts/` from **Claude Code on Ryan's Mac**, where Chrome is
logged in to each site's wp-admin. Cloud sessions can't publish: they have no WordPress login.

Last updated December 28, 2026.

## Before every session

1. In your local `ryno442/rk` folder, run `git pull`.
2. Start a **fresh** Claude Code session (long sessions cost more per message).
3. In Chrome, log in to the site's `/wp-admin/`.
4. Turn on **Chrome > View > Developer > Allow JavaScript from Apple Events**. Turn it off again when you're done.

## Order and deadlines

| Order | Site | Drafts | Deadline that matters |
|---|---|---|---|
| 1 | Florida | 10 (`drafts/fl/`, excluding the Mutual of Omaha files) | Open enrollment ends Jan 15 |
| 2 | Texas | 8 (`drafts/tx/`) | Jan 15 |
| 3 | Illinois | 8 (`drafts/il/`) | Jan 15 |
| 4 | Pennsylvania | 7 (`drafts/pa/`) | Jan 15 |
| 5 | California | 6 (`drafts/ca/`) | Open enrollment ends Jan 31 |
| 6 | Indiana | 9 (`drafts/in/`) | Jan 15 |

In every state, publish `open-enrollment-2027`, `no-subsidy-health-insurance-options` and
`medicare-annual-enrollment` first. The Medicare page covers Medicare Advantage Open Enrollment
(Jan 1 - Mar 31, 2027).

The Medicare page keeps the slug `medicare-annual-enrollment` on every site. The Florida page is already live
at that address, and others may be. **Update an existing page in place; never create a second one.**

The help center article (`drafts/help/medigap-birthday-rule-by-state.html`) goes into Zendesk by hand: paste it
into the article editor's source view. Confirm the cells marked "confirm" first.

---

## Florida

```
Publish the Florida drafts in drafts/fl/ to floridahealthagents.com using the
floridahealthagents-page-builder skill (Chrome, logged-in wp-admin, WP REST API).
Skip mutual-of-omaha.html and mutual-of-omaha-medicare.html; they are handled
separately.

Do open-enrollment-2027, no-subsidy-health-insurance-options and
medicare-annual-enrollment first.

For each file:
- Read the header comment for the page title, slug, suggested parent, SEO title
  and meta description.
- Search the site first (pages, status=any) for an existing page on the same
  topic. For medicare-annual-enrollment, the page already exists: update its
  content in place, keep its slug and status, and show me a preview link before
  saving. For anything else, if a page exists, stop and ask me.
- Create new pages as DRAFTS (never publish), with the body in a Divi Code
  module, page layout et_no_sidebar, and the slug from the header.
- Do not change navigation menus.

When done, give me a table: page title, draft ID, preview link, and the SEO
title and meta description I need to paste into Yoast by hand.
```

## Texas

```
Publish the Texas drafts in drafts/tx/ to texashealthagents.com using the
ihealthagents-page-builder skill (Chrome, logged-in wp-admin, WP REST API).

Do open-enrollment-2027, no-subsidy-health-insurance-options and
medicare-annual-enrollment first.

For each file:
- Read the header comment for the page title, slug, suggested parent, SEO title
  and meta description.
- Search the site first (pages, status=any) for an existing page on the same
  topic. If medicare-annual-enrollment already exists, update its content in
  place and keep its slug and status. For anything else, if a page exists, stop
  and ask me.
- Create new pages as DRAFTS (never publish), with the body in a Divi Code
  module, page layout et_no_sidebar, and the slug from the header.
- Do not change navigation menus.

When done, give me a table: page title, draft ID, preview link, and the SEO
title and meta description I need to paste into Yoast by hand.
```

## Illinois

```
Publish the Illinois drafts in drafts/il/ to ilhealthagents.com using the
ihealthagents-page-builder skill (Chrome, logged-in wp-admin, WP REST API).

Do open-enrollment-2027, no-subsidy-health-insurance-options and
medicare-annual-enrollment first.

For each file:
- Read the header comment for the page title, slug, suggested parent, SEO title
  and meta description.
- Search the site first (pages, status=any) for an existing page on the same
  topic. If medicare-annual-enrollment already exists, update its content in
  place and keep its slug and status. For anything else, if a page exists, stop
  and ask me.
- Create new pages as DRAFTS (never publish), with the body in a Divi Code
  module, page layout et_no_sidebar, and the slug from the header.
- Do not change navigation menus.

When done, give me a table: page title, draft ID, preview link, and the SEO
title and meta description I need to paste into Yoast by hand.
```

Illinois has no short-term page (banned in Illinois since 2025). The birthday rule and Medicare pages use the
Medicare line, 312.800.0751.

## Pennsylvania

```
Publish the Pennsylvania drafts in drafts/pa/ to pahealthagents.com using the
pahealthagents-page-builder skill (Chrome, logged-in wp-admin, wp.apiFetch).

Do open-enrollment-2027, no-subsidy-health-insurance-options and
medicare-annual-enrollment first.

PA pages use page-template-blank.php with the header and footer baked into the
page HTML, so for each file:
- Read the header comment for the page title, slug, suggested parent, SEO title
  and meta description.
- Search the site first (pages, status=any) for an existing page on the same
  topic. If medicare-annual-enrollment already exists, update its content in
  place and keep its slug and status. For anything else, if a page exists, stop
  and ask me.
- For new pages, clone the closest live sibling page (same template, baked-in
  header/footer, Divi 5 block format), keep its header, breadcrumb style and
  footer, and replace the main content with the draft body. Set the breadcrumb
  to match the new page.
- Parent: Individual (15) for open enrollment, no-subsidy, hospital indemnity,
  critical illness/cancer, final expense and short-term; Medicare (17) for the
  Medicare page. Ask me if a page doesn't fit.
- Create as a DRAFT (never publish), slug from the header. Keep the contact
  link as /contact/.
- Do not change navigation menus.

When done, give me a table: page title, draft ID, preview link, and the SEO
title and meta description I need to paste into Yoast by hand. Screenshot the
hero, middle and footer of one draft so I can check the layout.
```

Pennsylvania has no ICHRA draft because the site already has an ICHRA page.

## California

```
Publish the California drafts in drafts/ca/ to californiahealthagents.com
using the californiahealthagents-page-builder skill (Chrome, logged-in
wp-admin, REST with the admin-ajax rest-nonce).

The site now runs the Kadence theme (block editor), not Divi. Ignore the skill's
Divi-era notes unless you confirm the front end still uses them.

There are 6 files: open-enrollment-2027, no-subsidy-health-insurance-options,
medicare-annual-enrollment, hospital-indemnity-insurance,
critical-illness-cancer-insurance, final-expense-insurance. Do the first three
first (open enrollment ends January 31).

For each file:
- Read the header comment for the page title, slug, suggested parent, SEO title
  and meta description.
- Search the site first (pages, status=any) for an existing page on the topic. If
  one exists, update it in place only for medicare-annual-enrollment; for anything
  else, stop and ask me.
- Create the page as a DRAFT (never publish). Put the file body (the style block,
  page content and the JSON-LD script) in a single Custom HTML block. Use the
  page title from the header as the WP title, since Kadence renders it as the H1.
  Set the Kadence page layout to no sidebar.
- Keep the phone links and the /contact-us/ link as written. Don't change menus,
  footer or widgets.
- Preview each draft and confirm: one H1, the CSS applies, the FAQ toggles open,
  and the "Birthday Rule guide" link to /medicare/#birthday-rule still lands on
  that section.

When done, give me a table: page title, draft ID, preview link, and the SEO
title and meta description to paste into Yoast. Purge the Breeze cache before
checking live pages.
```

## Indiana

```
Publish the Indiana drafts in drafts/in/ to indianahealthagents.com.
There is no page-builder skill for this site, so first inspect it in my
logged-in Chrome and report back before creating anything:
- WordPress theme and page builder (check the body classes, e.g. Divi vs Kadence)
- whether the REST API works with a nonce from /wp-admin/admin-ajax.php?action=rest-nonce,
  or from wpApiSettings on post-new.php
- whether /contact-us/ exists and the header phone is (312) 726-6565
- the main menu's Medicare and Individual parents, and any existing pages on
  open enrollment, Medicare enrollment, HIP, short-term, ICHRA, hospital
  indemnity, critical illness or final expense

Then, after I confirm, for each of the 9 files (start with open-enrollment-2027,
no-subsidy-health-insurance-options, losing-hip-coverage and
medicare-annual-enrollment, because open enrollment ends January 15):
- Use the page title, slug, parent, SEO title and meta description from the
  file's header comment.
- If a page on the same topic exists, stop and ask me.
- Create it as a DRAFT only. Put the body in one Divi Code module if the site is
  Divi, or one Custom HTML block otherwise. No sidebar. The WP title is the H1,
  so don't add another.
- Don't change menus, footer or widgets.
- Preview and confirm: one H1, the CSS applies, the FAQ toggles open.

When done, give me a table: page title, draft ID, preview link, and the SEO
title and meta description to paste into Yoast. Also write what you learned
about the site into a short new skill, indianahealthagents-page-builder, so
future sessions don't have to rediscover it.
```

Before publishing `losing-hip-coverage`, check the FSSA HIP page for changes to the work requirements, which took
effect January 1, 2027. If Indiana's birthday window runs to 31 days after the birthday rather than 60 days
total, fix the Indiana birthday rule section in `tools/build_drafts.py` first.

---

## Updating a page that's already published

When a draft changes after its page is live (for example, new yearly figures):

```
git pull, then update the <page> page on <site> to match drafts/<state>/<file>.html.
Find the existing page (draft or published) by its slug, replace only the
sections that changed, keep everything else and its current status, and give
me the preview link.
```
