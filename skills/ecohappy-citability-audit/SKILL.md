---
name: ecohappy-citability-audit
description: >
  Citability + technical audit for ecohappy.in. Two modes: (A) pre-launch — audits the Astro
  content collections (47 products, 12 guides, 14 pages), data JSON and netlify/_redirects in
  ~/Documents/Araatrika/files/package (or the Astro repo once it exists); (B) post-build —
  audits dist/ HTML + the live site like a classic technical SEO audit. Checks answer blocks,
  stat density, alt text, image dimensions vs the Shopping bar, SEO meta, FAQs, SKUs,
  price/availability sanity, unsubstantiated green claims (CCPA/ASCI), old-domain links, NAP
  drift, redirect coverage and chains. Auto-fixes mechanical gaps only; reports the rest with
  file:line and the project_plan sprint it belongs to. Triggers: "run the citability audit",
  "audit the content", "audit ecohappy", "check the migration package", or the scheduled run.
---

# Eco Happy Citability Audit (Mon + Thu pre-launch → daily once live)

**Read `ecohappy-visibility-os` SKILL.md first** — its autonomy rules, green-claims boundary,
severity rubric and current rules bind this run. Then read `growth/config.md` for
`REPO_PATH`, `CONTENT_ROOT`, `PREVIEW_URL`. Script:
`~/Documents/Araatrika/tools/ecohappy_citability_audit.py` (pure stdlib; uses PyYAML/Pillow
only if present).

## STEP 0 — Pipeline + rules preflight

1. **Which mode?** If `REPO_PATH` is empty → Mode A only (content collections in the
   migration package). If the repo exists → Mode A on `src/content` **and** Mode B on the
   latest `dist/` (run `npm run build` if `dist/` is older than the newest content file).
   If `LIVE_URL` resolves → add the live probes.
2. **Deploy-freshness probe (Mode B / live only):** `curl -s https://ecohappy.in/sitemap-index.xml`
   vs the committed/built sitemap; spot-check one recently changed page is live. Live ≠
   origin → **Critical: deploy pipeline stale. DO NOT PUSH ANYTHING this run.** Also run the
   three git-pipeline probes from OS rule 6. Pre-launch: record "no deploy target yet" and
   skip.
3. If today > 30 days past either `*_LAST_VERIFIED` date in the OS, run the OS self-update
   protocol (check for an unfolded `os-update-*.md` first).

## STEP 1 — Automated checks

```bash
python3 ~/Documents/Araatrika/tools/ecohappy_citability_audit.py \
  --package ~/Documents/Araatrika/files/package            # or --package "$REPO_PATH"
  # add for Mode B:  --dist "$REPO_PATH/dist" --base-url https://ecohappy.in
  # optional:        --json ~/Documents/Araatrika/growth/reports/audit-YYYY-MM-DD.json
```

**Mode A (content collections) covers — products:** `answer` present and 40–60 words · body
≥ 150 words (target 150–300) · ≥ 3 images, every image with non-empty `alt` and
width/height, shortest side ≥ 800 px (Google Shopping bar) · `seoTitle` 30–60 /
`seoDescription` 120–160 (empty flagged) · ≥ 3 `faq` entries · ≥ 2 `related` · `sku` present ·
`salePrice` < `price` · `bulk: true` never `InStock` · `retired: true` has a redirect ·
`dateModified` ≥ `datePublished` · no happypencils.in / wixstatic links · **unsubstantiated
green claims** (a sentence using eco-friendly / green / sustainable / natural /
planet-friendly with no material or number in it) · em dashes (brand kit: none) · `specs`
present · `categoryName` matches `site.json`. **Guides:** answer block in the first 150 words
· stat density (numbers + named sources per 100 words; floor 1 per 200) · description
120–160 and not truncated · cover present, not stock · author, dates · word count ≥ 400
(Sprint 3A target) · old-domain links · green claims · em dashes. **Pages:** title 30–60,
description 120–160, old-domain links, H1. **Data:** `site.json` NAP vs `contact.md` NAP
(byte-identical after whitespace collapse) · `faq.json` legacy "Happy Pencils" naming and
genericness · `partners.json` unverified entries. **Redirects:** every product / guide /
page `migration.oldUrl` has a `_redirects` line · every target resolves to an existing slug ·
no chains · no duplicate sources. **Assets:** `assets-web` files > 500 KB; folder image count
vs frontmatter count.

**Events (once `src/content/events/` exists):** `startDate`/`endDate` present and carrying
`+05:30` · `location` = canonical NAP or a named venue with full address · `online: true`
sessions flagged "no event rich result expected" · `price` + `capacity` present
(owner-owned; flag, never edit) · `image` + alt · description 120–160 · a past `startDate`
still listed as upcoming · `status` cancelled/postponed while `startDate` was removed · no
photo-consent note on a session involving children.

**Mode B (dist/ + live) covers:** title/description lengths, canonical, OG/Twitter
completeness (og:image dims + alt), one H1, heading skips, JSON-LD validity, **Product schema
on every product page with `offers.price` equal to the visible price and `availability`
matching frontmatter**, **Event schema on every `/workshops/<date>-<slug>/` page (name,
startDate, location; offers with price/availability/validFrom/url)**, Article + BreadcrumbList on guides, Organization + LocalBusiness on
home with the canonical NAP, image alt, `rel=noopener`, render-blocking head scripts,
robots.txt AI-bot access (GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot,
Google-Extended never Disallowed), `sitemap-index.xml` present and every `<loc>` returns 200,
`llms.txt` presence.

Treat output as evidence; apply judgment. The script gathers facts, it does not decide.

## STEP 2 — Manual checks the script can't do

- Read 2 random product bodies and 1 guide: is the `answer` actually self-contained (what /
  material / use / who-for) or a slogan? Does the first sentence answer the buyer's real
  worry ("will it grow?", "can I brand it?")? Is it in Jagruti's plain voice or Wix copy
  ("beacon of sustainability", "Make a conscious choice")?
- Every number in a body: does it exist in `growth/impact-ledger.md` or carry a named source?
  An impact number with no ledger row is **Critical** even pre-launch — it will ship.
- Seasonal check against today's date: any product/guide whose festival window opens within
  6 weeks (Rakhi Aug · Teachers' Day 5 Sep · Diwali Oct/Nov · Children's Day 14 Nov ·
  Christmas · Sankranti 14 Jan · Republic Day 26 Jan · Zero Waste Day 30 Mar · Earth Day
  22 Apr · Environment Day 5 Jun) and not yet refreshed → add to `growth/content-queue.md`
  with a due date.
- Live only: fetch the homepage; diff title/canonical/description/OG vs the build; spot-check
  two random live pages return 200 and match `dist/`; confirm `growth/` and order/lead data
  are not reachable at any URL.

## STEP 3 — Severity rubric

- **Critical** — deploy stale; schema price ≠ visible price; `InStock` on a product the owner
  marked out of stock; malformed JSON-LD; an impact number with no ledger row; customer /
  order / PII data in the repo or at a live URL; a top-10 product's old Wix URL with no
  redirect (post-cutover: any old URL 404).
- **High** — missing title/description/H1/canonical on an indexable page; Product schema
  missing `name`/`image`/`offers`/`price`/`availability`; an AI bot Disallowed; NAP drift
  between schema, footer, contact page, GBP; redirect to a nonexistent target; `salePrice` ≥
  `price`; unsubstantiated green claim on a **live** page.
- **Medium** — length out of range; empty `seoTitle`/`seoDescription`; product with no
  `answer`, or no alt text, or < 3 images, or image < 800 px, or 0 FAQs, or missing SKU;
  guide with no stat and no answer block; thin guide (< 400 words); old-domain link;
  unsubstantiated green claim pre-launch; `bulk` item marked `InStock`; asset > 500 KB;
  legacy brand name in `faq.json`.
- **Low** — heading skip; FAQ schema/visible mismatch; answer present but outside 40–60
  words; 1–2 FAQs; < 2 related; em dashes; unverified partner logo; missing llms.txt entry;
  `dateModified` < `datePublished`.

When torn between severities, pick the lower. Every finding: `file:line` (or field) + exact fix
+ **the project_plan task it belongs to** (1C reference products · 2A/2B/2C content batches ·
2E schema · 2F images · 2G FAQ · 3A guides · 3B about/impact · 3E contact · 3F/3G deploy+GSC).

## STEP 4 — Auto-fix (mechanical only)

Pre-launch: edit the `.md` / JSON / `_redirects` files in place and list every change in the
report. Post-repo: one commit prefixed `audit:`, push only if the deploy probe passed.

May fix: `seoTitle` empty → `<name> | Eco Happy` (the pattern Wix used; drop the suffix if
> 60 chars) · old-domain links → new path via the redirects map (only when a mapping exists)
· missing image width/height from `data/assets-manifest.csv` · `dateModified` <
`datePublished` → equalise · `categoryName` drift → from `site.json` · missing `_redirects`
line for a known `oldUrl → newUrl` pair · Mode B: meta/OG/Twitter tag corrections, canonical,
`rel=noopener`, alt from frontmatter when the template dropped it, llms.txt regeneration.

NEVER auto-fix: `answer`, descriptions, alt text, FAQs, SKUs, `price`/`salePrice`/
`availability`/`stockQuantity`, `seoDescription` (editorial), green-claim wording, NAP in
prose, robots.txt directives, policy/legal pages, anything needing a new fact. These go in
the report.

## STEP 5 — Report

Save to `~/Documents/Araatrika/growth/reports/citability-YYYY-MM-DD.md`:

```
# Citability Audit — YYYY-MM-DD
## Summary (2–3 sentences; mode; deploy-probe result; rules-check note)
## Escalations (or "none")
## Auto-fixed this run (list, or "none")
## Critical (N) / High (N) / Medium (N) / Low (N)
- **[Issue]** — `path:LINE` — [one-line fix] — [sprint task]
## Citability scorecard — products
| Product | Answer | Words | Imgs | Alt | ≥800px | FAQ | SKU | SEO title/desc | Green-claim | Verdict |
## Citability scorecard — guides
| Guide | Answer block | Words | Stats/100w | Desc | Cover | Verdict |
## Redirect coverage (N/N products · N/N guides · N/N pages · chains · dead targets)
## Content-queue additions (seasonal + gaps written to growth/content-queue.md)
## What's already strong
## Next-action recommendation (2–3 items, each tied to a sprint task and an owner)
```

Surface the Summary as the run output/notification. End with:
"Audit complete. Reply with which report-only items to fix."
