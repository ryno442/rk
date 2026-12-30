# Publishing prompts

Copy-paste prompts for publishing the drafts in `drafts/` from **Claude Code on Ryan's Mac**, where Chrome is
logged in to each site's wp-admin. Cloud sessions can't publish: they have no WordPress login.

Last updated December 28, 2026, after checking each live site.

## Before every session

1. In your local `ryno442/rk` folder, run `git pull`.
2. Start a **fresh** Claude Code session (long sessions cost more per message).
3. In Chrome, log in to the site's `/wp-admin/`.
4. Turn on **Chrome > View > Developer > Allow JavaScript from Apple Events**. Turn it off again when you're done.

## Status and what's left (checked December 28, 2026)

| Order | Site | Live now | Left to do | Deadline |
|---|---|---|---|---|
| 1 | Pennsylvania | All 7 published Dec 29 (IDs 723, 725-730), full width, Rank Math title and description set | Linked Dec 30 from home (10), /individual/ (15), /pennie/ (16), /medicare/ (17) and /faq/ (23, new FAQ item); header/footer menus are baked into each page, so not added | Open enrollment ends Jan 15 |
| 2 | Florida | All 10 published; open enrollment page refreshed (Jan 31); short-term page published Dec 29 (ID 13038) | Linked Dec 30: the Nov pages were already in the New Main Menu (116). Short-term page 13038 now linked from menu item 13045 (after Short Term Health Plans), the Pivot short-term page 4645 sidebar, short-term FAQ 151, no-subsidy 12858 (link repointed from 4645), Allstate Health Access 12708 and National General 12483; 13038 got a Related line back to those pages | Open enrollment ends Jan 31 (HealthCare.gov, extended) |
| 2 | Texas | All 8 topics | Open enrollment page checked Dec 30: already shows the January 31, 2027 end date and February 1 start; nothing left. No linking pass yet (no Texas login saved in this environment) | Jan 31 (HealthCare.gov, extended) |
| 3 | California | All 6 published Dec 29 (IDs 6127-6132), Yoast set, Kadence title shown (`_kad_post_title` normal; the site hides titles by default); 2027 Medicare article (post 5647) replaced in place | Linked Dec 29: homepage cards, /learn/ (new "Extra protection" column), /individual-health-insurance/, /medicare/, /appointments/life/, and 3 menu items (IDs 6145-6147) | Open enrollment ends Jan 31 |
| 4 | Indiana | 7 published Dec 29 (IDs 10142-10148), full width, Yoast set; ICHRA and short-term drafts skipped (pages already exist at /group-insurance/ichra/ and /short-term-health-insurance/) | Linked Dec 30: visible on /medicare/advantage/ (9747) and /life-insurance-appointment/ (10083). Edits on / (333), /individual-health-insurance/ (14), /medicare/ (336) and /short-term-health-insurance/ (514) are saved but NOT shown: those URLs are served as standalone custom HTML, not from WP content. WP menu items 10155-10160 added and 3494 named Ameritas Dental, but the WP menu is hidden; the visible header nav comes from the server file /iha-nav.js. Both need server file edits (SFTP): web root folders medicare/, individual-health-insurance/, individual-health-insurance/ambetter/ and short-term-health-insurance/ each hold an index.php that overrides WordPress; the nav is /iha-nav.js. Carrier pages linked Dec 30 (visible): CareSource 3580, Anthem 3381, Anthem ACA 9907, Ambetter Gold/Silver/Bronze 3642/3640/3536 ; /united-healthcare/ (4197) corrected Dec 30: it said UHC no longer sells individual plans, now says 36 counties for 2027 and links the guide; WP menu item 4274 repointed to /individual-health-insurance/unitedhealthcare/. That custom page (server file) still says OE ends Jan 15 and Dec 15 for Jan 1: fix with the other server files; phone on the 7 new pages switched Dec 30 from (312) 726-6565 to (855) 847-7020 to match the site; drafts/in updated too | Jan 31 (HealthCare.gov, extended) |
| - | Illinois | All done | Nothing; open enrollment and Medicare pages were refreshed Dec 28 | - |
| 5 | Colorado | All 7 published Dec 29 (IDs 6686-6692), full width, Yoast title and description set | Linked Dec 30 from home (333), /carriers/ (14), /medicare-supplement/ (336), /group/ (3000), /allstate-hospital-expense/ (6438), /colorado-life-insurance/ (125), and 5 menu items (IDs 6703-6707) | Open enrollment ends Jan 15 (Connect for Health Colorado) |
| 6 | Ohio | All 6 published Dec 29 (IDs 6853, 6855-6859), full width, top level | Linked Dec 30 from home (1346), policytype term intros (individual 7, Medicare 13, life 12), /allstate-hospital-expense/ (6625), /faq/ (4603), and 4 menu items (IDs 6869-6872); duplicate Allstate Health Access menu item 6631 removed. Breeze page cache was serving Dec 27 copies: purge it in wp-admin | Jan 31 (HealthCare.gov, extended) |
| 6 | Arizona | All 6 published Dec 29 (IDs 7661-7666), full width, Yoast title and description set | Linked Dec 30 from home (333), /individual-health-insurance/ (14), /medicare/ (336), /short-term-health-insurance/ (514), /life-insurance-appointment/ (7572), and 6 menu items (IDs 7675-7680); menu renumbered to clear duplicate positions | Jan 31 (HealthCare.gov, extended) |
| 6 | Wisconsin | All 7 published Dec 29 (IDs 11086-11092), full width, Yoast set; the REST API works through the BlogVault firewall with a browser User-Agent | Linked Dec 30 from home (7818), /individual-health-insurance/ (14), /medicare/ (336), /short-term-health-insurance/ (514), /group-insurance/ (345, ICHRA card reworded), /allstate-hospital-expense/ (10791), /life-insurance-appointment/ (11026), and 7 menu items (IDs 11103-11109) | Jan 31 (HealthCare.gov, extended) |

Open enrollment end dates (confirmed December 28, 2026): **HealthCare.gov (Texas, Florida, Indiana) was extended to
January 31, 2027** by CMS on December 15; Pennie (Pennsylvania) and Get Covered Illinois end January 15; Covered
California ends January 31. The drafts use these dates.

Notes from the check:
- Florida's and Texas's Medicare pages were already updated by hand (annual enrollment closed, 2027 Part B figures).
  Leave them as they are. Texas's lives at `/medicare/medicare-annual-enrollment/`.
- Texas's ICHRA and short-term pages are older pages (`/texas-group-insurance/ichra/`, `/short-term-health-insurance/`),
  not from the drafts. Leave them.
- Never create a second page for a topic that already has one. Update in place, or stop and ask.

The help center article (`drafts/help/medigap-birthday-rule-by-state.html`) goes into Zendesk by hand: paste it
into the article editor's source view. Confirm the cells marked "confirm" first.

---

## Refreshing a live open enrollment page (Florida, Texas)

Use this for any live `open-enrollment-2027` page that still lists December 15. Florida uses the
floridahealthagents-page-builder skill; Texas uses ihealthagents-page-builder.

```
git pull. Using the <skill> skill in my logged-in Chrome, on <site>:
Find the live page with slug open-enrollment-2027. Fetch its content.raw with
?context=edit and keep its existing wrapper (Divi section/code module or block
markup) exactly. Inside it, replace the page's style block, content and JSON-LD
with the ones from drafts/<state>/open-enrollment-2027.html (everything after the
header comment). Keep the slug, title and published status. Set the Yoast meta
description to the one in the file header if Yoast's REST fields accept it;
otherwise give it to me to paste.
Save, then load the live page with a cache-busting query string and confirm it
leads with the January 31 deadline (HealthCare.gov extended open enrollment
from January 15) and no longer mentions December 15 or a January 15 end date.
Give me the live link. Change nothing else.
```

## Florida: add the short-term page

```
git pull. Using the floridahealthagents-page-builder skill in my logged-in
Chrome, create drafts/fl/short-term-health-insurance.html on
floridahealthagents.com as a DRAFT page: title, slug, parent, SEO title and meta
description from the file's header comment; body in a Divi Code module; page
layout et_no_sidebar; menus untouched. Search for an existing short-term page
first (status=any) and stop and ask me if one exists. Preview it (one H1, CSS
applies, FAQ toggles open) and give me the preview link.
```

## Illinois

Done. All Illinois pages are live and current as of December 28, 2026. Illinois has no short-term page (banned in
Illinois since 2025), and its ICHRA page is the existing `/group-insurance/ichra/`.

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
  topic (none of these existed on December 28). If one exists, stop and ask me.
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

Then, after I confirm, for each of the 8 files other than
short-term-health-insurance.html (the site already has a short-term page at
/short-term-health-insurance/; leave it alone). Start with open-enrollment-2027,
no-subsidy-health-insurance-options, losing-hip-coverage and
medicare-annual-enrollment, because open enrollment ends January 31:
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

## Arizona, Colorado, Ohio and Wisconsin

Drafts added December 28, 2026, in `drafts/az/`, `drafts/co/`, `drafts/oh/` and `drafts/wi/`. All four sites run
Divi, have `/contact-us/`, and already have a short-term page, so no short-term draft was made. Arizona and Ohio
already have ICHRA pages, so only Colorado and Wisconsin get one. Do **Colorado first**: its open enrollment ends
January 15. Run one site per fresh session, replacing SITE, DOMAIN, FOLDER and PHONE:

| SITE | DOMAIN | FOLDER | PHONE (header) |
|---|---|---|---|
| Colorado | coloradohealthagents.com | drafts/co/ | (855) 847-7020 |
| Arizona | arizonahealthagents.com | drafts/az/ | (855) 847-7020 |
| Ohio | ohiohealthagents.com | drafts/oh/ | (330) 800-5931 |
| Wisconsin | wisconsinhealthagents.com | drafts/wi/ | (855) 847-7020 |

```
Publish the SITE drafts in FOLDER to DOMAIN.
There is no page-builder skill for this site, so first inspect it in my
logged-in Chrome and report back before creating anything:
- confirm the theme is Divi, and whether the REST API works with a nonce from
  /wp-admin/admin-ajax.php?action=rest-nonce, or from wpApiSettings on post-new.php
- confirm /contact-us/ exists and the header phone is PHONE
- the main menu's Medicare, Individual and Group parents, and any existing pages
  on open enrollment, subsidies, Medicare enrollment, ICHRA, hospital indemnity,
  critical illness or final expense (the site already has hospital, short-term
  and carrier pages; list them)

Then, after I confirm, for each file in FOLDER, starting with
open-enrollment-2027, no-subsidy-health-insurance-options and
medicare-annual-enrollment:
- Use the page title, slug, parent, SEO title and meta description from the
  file's header comment.
- If a page on the same topic exists, stop and ask me.
- Create it as a DRAFT only, in one Divi Code module. No sidebar. The WP title
  is the H1, so don't add another.
- Don't change menus, footer or widgets.
- Preview and confirm: one H1, the CSS applies, the FAQ toggles open.

When done, give me a table: page title, draft ID, preview link, and the SEO
title and meta description to paste into Yoast. Also write what you learned
about the site into a short new skill, <site>healthagents-page-builder, so
future sessions don't have to rediscover it.
```

Check before publishing:
- **Colorado and Ohio hospital pages.** Colorado has `/colorado-hospital-insurance-guide/` and Ohio has
  `/faq/hospital-guide/`. If either already covers hospital indemnity, skip the `hospital-indemnity-insurance`
  draft for that site. (Arizona's hospital guide is a network guide, so its draft is still needed.)
- **Ohio short-term terms.** The drafts say only that terms depend on the carrier. If Ohio's short-term page
  states a firm limit, add it to Ohio's `stm_note` in `tools/build_drafts.py` and rebuild.
- **Wisconsin Medigap.** Wisconsin's Medicare page explains that Wisconsin uses a Basic Plan with riders instead
  of lettered plans. Keep that section.

---

## Updating a page that's already published

When a draft changes after its page is live (for example, new yearly figures):

```
git pull, then update the <page> page on <site> to match drafts/<state>/<file>.html.
Find the existing page (draft or published) by its slug, replace only the
sections that changed, keep everything else and its current status, and give
me the preview link.
```
