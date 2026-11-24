# Citability Audit — 2026-09-16

## Summary

This is the first run of the ecohappy-citability-audit, in Mode A (content collections only), against the Wix migration package: 47 products, 12 guides, 14 pages and 79 `_redirects` lines. There is no deploy target yet, so the deploy-freshness and git probes were skipped. The package is not a git repo, and ecohappy.in is **not registered yet** (see Escalations). The rules check is current: the AI-search block was verified 2026-08-29 and the commerce/compliance block 2026-09-16.

The structural migration is sound. Every product and guide URL has a redirect, and YAML now parses in all 73 files. The citability layer, though, is essentially empty. **0 of 47 products** have an answer block, FAQs or alt text; the median description is 69 words; 27 products lack a SKU; and 42 lack an SEO description. After fixes, the audit has 0 Critical and 2 High findings, 374 Medium, 113 Low and 7 Info.

## Escalations

1. **ecohappy.in is unregistered** (RDAP, 16 Sep 2026: "available for registration"). The whole plan assumes it is owned. Register it this week, before any public mention of the new name.
2. **happypencils.in is registered at GoDaddy to "Araatrika"**, expires 2029-04-21, nameservers on Wix (`ns6/ns7.wixdns.net`). All four `client…Prohibited` locks are on. Cutover needs access to that GoDaddy account to point DNS at Netlify. Confirm who holds the login now; don't leave it until 19 Nov.
3. `pages/home.md` still references the Gemini-generated banner, which must never ship (OS rule 4).

## Auto-fixed this run (69 mechanical changes; backup at `growth/backups/2026-09-16/content/`)

- **Critical fixed:** `pages/contact.md`: the `forms:` list was mis-indented, which is invalid YAML and would have failed the Astro build. It was re-nested to `[[first-name, last-name, email, phone]]`.
- **47 products:** empty `seoTitle` was set to `<name> | Eco Happy`, the pattern Wix used. Names over 50 characters were left without the suffix.
- **11 files, 123 links:** body links to happypencils.in were rewritten to their new paths using the redirects map. Frontmatter `migration.oldUrl` was left untouched. Files: home, shop, shop-home-and-travel, learn, terms, the three gifting pages, and the Christmas, carbon-footprint and sustainable-gifts guides.
- 22 links to Wix `/blog/hashtags/*` pages were left alone. They have no equivalent on the new site, so remove them by hand (kites guide, luxury-resorts guide, learn page).

## High (2)

- **NAP drift.** `pages/contact.md` shows "Gurudatta niwas ,95/791," and "Parvati, Laxmi Nagar, Parvati Paytha", with "Happy Pencils" as the business name. Fix: build `/contact/` from `site.json`'s address block, byte-identical, with the name "Eco Happy (Araatrika)". Sprint 3E.
- **Retired AI image.** `pages/home.md` references `/assets/brand/home-banner-AI-GENERATED-gemini.jpg`. Fix: drop it from the home template and use the real flat-lay hero. Sprint 1D.

## Medium (374), grouped by sprint task

| Sprint task | Count | What it is |
|---|---|---|
| 1C / 2A–2C content batches | 165 | 47 missing answer blocks · 45 descriptions under 150 words · 47 products with 0 alt text · 27 products with 46 vague green-claim sentences |
| 2E schema/meta | 56 | 42 empty SEO descriptions (only 5 products kept their Wix one) · 4 bulk items marked `InStock` (should be `MadeToOrder`/`PreOrder`) · 10 page/guide length issues |
| 2G FAQ | 47 | 47 products with no FAQ · `faq.json`: 6 of 9 answers use the old "Happy Pencils" name and plug products generically |
| 3A guides | 35 | 7 thin guides (39–297 words) · 8 with low stat density · 5 with truncated 499–509-character descriptions · 3 with no cover |
| Sprint 0 (owner) | 27 | SKUs missing on 27 products |
| 2F images | 21 | 10 products with fewer than 3 images · 8 products with images under 800 px (Shopping bar) · **39 web images over 500 KB**, the worst being `upcycled-bedsheet-3.png` at 4.4 MB |
| 3A–3E pages / 3E / 3F | 23 | page title and description lengths · green-claim wording in `terms.md` · `/payment-request-page` has no redirect (probably fine to drop; confirm) |

## Low (113) and Info (7)

Low: 46 products with no related products · 24 files in the Wix-era voice ("Make a conscious choice…") · 25 files with em dashes · 8 guide descriptions that don't end cleanly · 6 pages with no H1 recorded · the retired desk-calendar-2024 page should be excluded from the build · partner "KNAG" is unverified.
Info: 2 guides marked for redirect and 2 for merge · 19 partner logos with no confirmed display permission · the hello@ecohappy.in address has not been created yet.

## Citability snapshot, products (47)

| Signal | Have it | Gap |
|---|---|---|
| Answer block (40–60 words) | 0 | 47 |
| Description ≥ 150 words | 2 | 45 (median 69) |
| ≥ 3 images | 37 | 10 |
| Any alt text | 0 | 47 (155 images) |
| All images ≥ 800 px | 37 | 10 |
| ≥ 1 FAQ | 0 | 47 |
| SKU | 20 | 27 |
| SEO title | 47 (auto-fixed) | 0 |
| SEO description | 5 | 42 |
| No vague green claims | 20 | 27 |

**Verdict: 47 of 47 "needs work".** The full per-product and per-guide tables are in the appendix below. The raw evidence is in `audit-2026-09-16.raw.txt` and `.json`.

## Citability snapshot, guides (12)

10 guides are kept or merged and 2 redirect. One (the Christmas guide) is close. The others need an answer block, stats and length. The two greenwashing guides, which are due to merge, have 0 stats and 16 vague claims between them. That is the guide the brand's credibility rests on, so fix it first.

## What's already strong

- Redirect coverage is complete for 47 of 47 products and 12 of 12 guides. Host rules for www and the legacy domain are in place, with no chains and no dead targets.
- `site.json` is an excellent entity record: legal name, alternate names, founder, press with URLs, and the GBP kgmid.
- The content schema (`content.config.ts`) already has `answer`, `faq`, `related`, `specs`, `howToUse` and `dateModified` fields. The template is citation-shaped; it just needs filling.
- The brand kit's contrast math is correct. All 13 approved token pairs pass AA (verified with `tools/contrast.py --tokens`).

## Next-action recommendations

1. **Sprint 0 (owner, this week):** register ecohappy.in, confirm the GoDaddy login for happypencils.in, assign the 27 SKUs, and start `growth/impact-ledger.md` with even two real, dated numbers (for example, pencils rolled per day and grams of newsprint per pencil). Every answer block and pitch depends on them.
2. **Sprint 1C:** write the full set for the two reference products, Seed Pencils Set of 4 and Grow Me Kit: answer block, 150–300-word description, alt text, 3–5 FAQs, related products and an SEO description. They become the template for the other 45.
3. **Sprint 2F, cheap and now:** convert the 39 web images over 500 KB (PNG to WebP/JPEG, 1800 px max). This alone likely removes more than 60 MB from the web set.

Audit complete. Reply with which report-only items to fix.

---

## Appendix: full scorecards (from the script)
## Citability scorecard — products
| Product | Answer | Words | Imgs | Alt | ≥800px | FAQ | SKU | SEO T/D | Green | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| advanced-mandala-book-with-colour-pencils | — | 84 | 2 | 0/2 | ✗ | 0 | — | T/– | 0 | needs work |
| bamboo-toothbrush-set-of-2 | — | 24 | 4 | 0/4 | ✓ | 0 | ✓ | T/– | 0 | needs work |
| beginners-mandala-book-with-colour-pencils | — | 86 | 2 | 0/2 | ✗ | 0 | — | T/– | 0 | needs work |
| checkerboard-planner-2026 | — | 91 | 4 | 0/4 | ✓ | 0 | — | T/– | 1 | needs work |
| colour-pencils-set-of-2-boxes | — | 38 | 4 | 0/4 | ✓ | 0 | ✓ | T/– | 1 | needs work |
| customised-seed-pencils-100-bulk | — | 66 | 4 | 0/4 | ✓ | 0 | ✓ | T/– | 2 | needs work |
| customised-seed-pencils-50 | — | 77 | 3 | 0/3 | ✗ | 0 | — | T/– | 2 | needs work |
| cutlery-kit | — | 57 | 3 | 0/3 | ✓ | 0 | ✓ | T/– | 0 | needs work |
| desk-calendar-2024 | — | 54 | 4 | 0/4 | ✓ | 0 | — | T/– | 0 | needs work |
| desk-calendar-2026 | — | 78 | 5 | 0/5 | ✓ | 0 | — | T/D | 2 | needs work |
| diy-animal-keychain-kit | — | 32 | 4 | 0/4 | ✓ | 0 | — | T/– | 0 | needs work |
| foldable-cloth-bag | — | 69 | 3 | 0/3 | ✓ | 0 | — | T/– | 2 | needs work |
| furbaby-premium-gift-box | — | 115 | 3 | 0/3 | ✓ | 0 | ✓ | T/– | 1 | needs work |
| grow-me-kit | — | 101 | 4 | 0/4 | ✓ | 0 | ✓ | T/– | 2 | needs work |
| mandala-books-set-with-colour-pencils | — | 66 | 2 | 0/2 | ✗ | 0 | — | T/– | 2 | needs work |
| multicolour-laptop-sleeve | — | 102 | 2 | 0/2 | ✓ | 0 | — | T/– | 1 | needs work |
| newspaper-pencil-box-set-of-2 | — | 188 | 3 | 0/3 | ✓ | 0 | ✓ | T/– | 2 | needs work |
| newspaper-pencils-100-bulk | — | 58 | 3 | 0/3 | ✓ | 0 | ✓ | T/– | 2 | needs work |
| paddy-toran | — | 100 | 2 | 0/2 | ✓ | 0 | ✓ | T/– | 2 | needs work |
| pawfect-pet-desk-calendar-2026 | — | 130 | 3 | 0/3 | ✓ | 0 | — | T/D | 0 | needs work |
| plant-me-diary-a5 | — | 61 | 4 | 0/4 | ✓ | 0 | ✓ | T/– | 2 | needs work |
| plantable-coasters-30-units | — | 72 | 3 | 0/3 | ✓ | 0 | — | T/– | 2 | needs work |
| plantable-kites-set-of-10 | — | 71 | 2 | 0/2 | ✓ | 0 | — | T/D | 2 | needs work |
| plantable-tricolour-flags-pack-of-30 | — | 19 | 5 | 0/5 | ✗ | 0 | — | T/– | 0 | needs work |
| recycled-paper-notebook-set-of-2 | — | 64 | 3 | 0/3 | ✗ | 0 | ✓ | T/– | 0 | needs work |
| reusable-tea-infuser | — | 88 | 3 | 0/3 | ✓ | 0 | ✓ | T/– | 2 | needs work |
| scrub-pads-set-of-4 | — | 88 | 3 | 0/3 | ✓ | 0 | ✓ | T/– | 1 | needs work |
| seed-balls-set-of-10 | — | 62 | 4 | 0/4 | ✓ | 0 | ✓ | T/– | 0 | needs work |
| seed-colour-pencils-set-of-2-boxes | — | 39 | 8 | 0/8 | ✓ | 0 | ✓ | T/– | 0 | needs work |
| seed-paper-a4-set-of-4 | — | 121 | 3 | 0/3 | ✓ | 0 | — | T/– | 0 | needs work |
| seed-pencils-set-of-4-boxes | — | 37 | 3 | 0/3 | ✓ | 0 | ✓ | T/– | 1 | needs work |
| seed-pens-100-bulk | — | 106 | 3 | 0/3 | ✓ | 0 | ✓ | T/– | 1 | needs work |
| seed-pens-set-of-10 | — | 132 | 4 | 0/4 | ✓ | 0 | ✓ | T/– | 3 | needs work |
| seed-rakhi-evil-eye-band | — | 39 | 4 | 0/4 | ✗ | 0 | — | T/– | 0 | needs work |
| seed-rakhi-festive-kit | — | 0 | 1 | 0/1 | ✓ | 0 | — | T/– | 0 | needs work |
| seed-rakhi-lady-finger | — | 33 | 3 | 0/3 | ✗ | 0 | — | T/– | 0 | needs work |
| seed-rakhi-pumpkin | — | 29 | 3 | 0/3 | ✗ | 0 | — | T/– | 0 | needs work |
| seed-rakhi-spinach-and-bittergourd | — | 30 | 3 | 0/3 | ✗ | 0 | — | T/– | 0 | needs work |
| seed-rakhi-sunflower | — | 29 | 2 | 0/2 | ✓ | 0 | — | T/– | 0 | needs work |
| sunshine-hamper-2026 | — | 56 | 3 | 0/3 | ✓ | 0 | — | T/D | 2 | needs work |
| sunshine-planner-2026 | — | 97 | 4 | 0/4 | ✓ | 0 | — | T/D | 0 | needs work |
| travel-kit | — | 70 | 5 | 0/5 | ✓ | 0 | ✓ | T/– | 0 | needs work |
| upcycled-bedsheet | — | 60 | 4 | 0/4 | ✓ | 0 | — | T/– | 1 | needs work |
| upcycled-cloth-bags-set-of-10 | — | 92 | 1 | 0/1 | ✓ | 0 | — | T/– | 1 | needs work |
| upcycled-cloth-bags-set-of-5 | — | 92 | 1 | 0/1 | ✓ | 0 | — | T/– | 1 | needs work |
| upcycled-diary-a5 | — | 59 | 4 | 0/4 | ✓ | 0 | ✓ | T/– | 1 | needs work |
| upcycled-patchwork-fabric | — | 322 | 5 | 0/5 | ✓ | 0 | — | T/– | 4 | needs work |

## Citability scorecard — guides
| Guide | Action | Answer block | Words | Stats | Desc len | Cover | Verdict |
|---|---|---|---|---|---|---|---|
| 5-personalized-gifting-ideas-for-this-christmas | keep | ✓ | 478 | 0.4/100w | 500 | ✓ | close |
| 7-best-ways-to-stay-motivated-as-a-small-busines | redirect | n/a | 649 | n/a | n/a | n/a | redirect |
| embracing-sustainability-top-eco-friendly-corpor | keep | ✓ | 556 | 0.7/100w | 499 | — | needs work |
| how-small-businesses-can-reduce-their-carbon-foo | keep | ✓ | 214 | 0.0/100w | 500 | ✓ | needs work |
| international-zero-waste-day | keep | ✓ | 230 | 0.4/100w | 509 | ✓ | needs work |
| plantable-kites-soaring-high | keep | ✗ | 39 | 2.6/100w | 137 | ✓ | close |
| positive-environmental-news-of-2025 | redirect | n/a | 346 | n/a | n/a | n/a | redirect |
| sustainable-stationery-for-luxury-resorts-across | keep | ✓ | 60 | 0.0/100w | 398 | — | needs work |
| the-truth-about-sustainable-products-what-s-real | merge | ✓ | 297 | 0.0/100w | 500 | ✓ | needs work |
| understanding-sustainable-labels-materials-and-m | merge | ✓ | 256 | 0.0/100w | 500 | ✓ | needs work |
| what-are-sustainable-gifts-why-they-matter-more- | keep | ✓ | 619 | 0.2/100w | 499 | — | needs work |
| zero-waste-birthday-gifts | keep | ✓ | 47 | 0.0/100w | 133 | stock | close |

## Redirect coverage: products 47/47 · guides 12/12 · pages 13/14
Reminder: run the deploy-freshness + git-pipeline probes and the manual checks (skill STEP 0/2).
