# Citability Audit: 2026-11-20

## Summary
Mode A (content collections) ran on the Mac repo at local main 83818b2. Mode B ran on a fresh cloud build of local main (91 pages, 0 errors), with the live site mirrored to check what visitors and bots get. Deploy probe: live ecohappy.in matches GitHub origin d48b831 on all 81 sitemap pages (visible text identical, 0 differences), so nothing is stale, but **7 finished commits are still waiting on a push, the oldest from 10 Nov**. Result: 0 Critical, 1 High (Paddy Toran dispatch wording contradicts the shipping policy, live), 61 Medium and 76 Low groups. Every AI crawler tested gets 200, and llms.txt, FAQPage and Product schema are present.

Pipeline notes: the device volume still reports 0 bytes free, so no local build was possible. The build ran in the cloud sandbox from a public clone plus the 43 files that differ in the 7 unpushed commits, which were staged across. Mode B on the live mirror is not comparable: only HTML was mirrored, so image checks report false gaps. Use the local-build numbers.

## Escalations
1. **Push needed (time-sensitive).** Seven commits are waiting on the Mac: 250be5b (10 Nov, Diwali waste guide, draft: false), a664936 (10 Nov), 69a6c61, d5186e3 (Christmas refresh, due 13 Nov), efaab7a, df89d15 (all 11 Nov), and 83818b2 (16 Nov, Diwali waste-spike guide). Command: `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. The push also puts the international-shipping line on the live Shipping & Returns page (it is missing there today).
2. **Push dry-run: no GitHub credentials on this machine.** Scheduled runs cannot push. Owner push required.
3. **Owner fact needed: Paddy Toran dispatch.** Live product page says "Ships within 7 days" and "Within 7 days of your order." The policy page says dispatch in 2 to 3 working days. Owner to confirm the real dispatch time. If it is made to order, the schema becomes MadeToOrder (see High 1).
4. **Owner facts still open:** cash on delivery (not mentioned anywhere; site is prepaid only); the Six Senses named-client sentence on the luxury-resorts guide (live at /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/); the Pawfect calendar paper; safety wording in the seed-pencil and Children's Day FAQs; SKU for the Diwali hamper; the Diwali order-by date (2026 window has passed, re-score for 2027).
5. **Mail domain (Medium).** ecohappy.in still has no MX, SPF or DMARC (checked today via dns.google). The published address contact@happypencils.in works (its domain has MX), so this is Medium. It becomes Critical the moment an @ecohappy.in address is published.
6. **Git housekeeping.** This run's `git fetch` left a 0-byte `.git/objects/maintenance.lock` that could not be removed (delete not permitted). An attempt to rename it aside was refused by the permission system, and the run did not retry or work around that. It does not block commits. Owner (or a run with delete approval) should remove it.
7. **rzp-key.csv** still sits in the synced Araatrika folder. Not opened. Move it out or delete it.

## Auto-fixed this run
None. The repo was not changed and nothing was committed. Every open item is owner copy, an owner fact, alt text, photography or a SKU, which the skill keeps for the owner.

## Critical (0) / High (1) / Medium (61) / Low (76) / Info (6)
- **[High]** Paddy Toran says dispatch within 7 days (live: /shop/paddy-toran/ "Ships within 7 days" and FAQ "Within 7 days of your order.") while the live Shipping & Returns and FAQ say 2 to 3 working days — `src/content/products/paddy-toran.md:48,80,84` — owner decides the true dispatch; then Claude aligns copy or schema — Sprint 2C/2E.
- **[Medium]** ecohappy.in has no MX, SPF or DMARC (published address is on happypencils.in, so it works) — DNS, owner — Sprint 3E.
- **[Medium]** "Happy Pencils" appears in the Customisation rating line (live: "from 157 Google reviews for Happy Pencils (Eco Happy)") — `src/pages/customisation/index.astro:142` — proposed: "from 157 Google reviews for Eco Happy" — owner OK, then Claude — Sprint 3B.
- **[Medium]** Alt text missing or empty on /, /about/, /events/ (Instagram tiles, partner logos) — alt text needs owner review — Sprint 2F.
- **[Medium]** Diwali hamper: no SKU, 1 image (need 3), 1 FAQ in the product body — owner SKU and photos; FAQ wording owner — Sprint 0 / 2F / 2G.
- **[Medium]** Guides under 400 words with 0–2 stats per 100 words: how-small-businesses-can-reduce-their-carbon-footprint (357 words), embracing-sustainability (342), plantable-kites-soaring-high (205), sustainable-stationery-for-luxury-resorts (120), the-truth-about-sustainable-products (301), understanding-sustainable-labels (288), international-zero-waste-day (230) — needs sourced facts (owner voice) — Sprint 3A.
- **[Medium]** Unsubstantiated green-claim sentences flagged by the script: guides what-are-sustainable-gifts (4), the-truth-about-sustainable-products (2), zero-waste-birthday-gifts (5), the luxury-resorts guide (2, includes Six Senses); pages faq and terms (1 each). Most flagged sentences are headings, questions or definitions (false positives), but the "eco-friendly on its own" wording is the same risk. Review wording — Sprint 3A.
- **[Medium]** Product image gaps: 9 products with 1–2 images; about 11 products with 19 images under 800 px on the short side (mandala books, seed-rakhi range, recycled notebook, tricolour flags, customised pencils 50) — owner photography — Sprint 2F.
- **[Medium]** Product descriptions outside the 150–300 word target (18 products flagged, e.g. plant-me-diary-a5 143 words, seed-rakhi-pumpkin 148) — owner voice — Sprint 2A–2C.
- **[Medium]** Home description 108 characters (target 120–160) — `src/content/pages/home.md` — editorial, owner or Claude draft — Sprint 3A–3E.
- **[Medium]** Shipping & Returns on the live site has no international line; FAQ (live and local) says orders go abroad, priced by destination and weight. Fixed locally, not yet live — push — Sprint 3E.
- **[Low]** 76 groups: short product answers (most 14–39 words, target 40–60), 1 FAQ on about 20 products, Wix-era phrase "make a conscious choice" on 3 product pages, retired-product exclusions, H1→H3 heading skips, IndexNow key file missing (/indexnow.txt 404), og:image dimensions absent site-wide (deliberate). Editorial or owner-approved.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Shipping tiers (₹100 to ₹1,000 · ₹150 to ₹1,500 · free above ₹1,500): agree on FAQ, Shipping & Returns, product pages and llms.txt.
- Delivery (dispatch 2–3 working days, delivery 5–7 days): agree on FAQ and Shipping & Returns. **Contradicted** by Paddy Toran (7 days), see High 1.
- Returns and refunds (no refunds or exchanges except defects; missing items within 12 hours): agree on FAQ, Shipping & Returns, Terms.
- Payment (Razorpay, prepaid only): agree. Cash on delivery: not mentioned anywhere (owner fact needed).
- International: FAQ and llms.txt say orders go abroad (priced by destination and weight, confirmed on WhatsApp); live Shipping & Returns is silent (agrees by omission). Local main adds the line; push needed.
- GST: GSTIN printed on live footer and policy pages (owner had asked to confirm).
- Pencil material: 100% recycled newspaper body, graphite core, seed capsule at the blunt end. Agrees across FAQ, seed-pencil product and the Diwali guide.
- Desk calendar paper: tree-free agri-waste paper on desk-calendar-2026 and pawfect-pet-desk-calendar-2026 (both descriptions). Owner had flagged a two-papers line; not found in today's files, so treat as resolved but confirm.
- Contact: WhatsApp +91 94220 62333 on every page via wa.me links; no raw digits in visible text on any of the 91 built pages; contact@happypencils.in published.

## Question coverage (partial re-check this run; 43 tracked questions)
Spot-checked the contradiction-prone and buyer-critical rows, not all 43: shipping cost ANSWERED · delivery time ANSWERED · international ANSWERED on live FAQ (policy page PARTIAL until push) · returns ANSWERED · damaged or missing PARTIAL · seed pencils grow ANSWERED · which seeds ANSWERED · sprouting time ANSWERED · payment methods ANSWERED on FAQ (checkout not re-probed; create-order writes an unpaid order) · cash on delivery UNANSWERED (owner fact) · GST invoice PARTIAL (no question heading) · made to order vs stock CONTRADICTED on Paddy Toran dispatch · Diwali last-order date UNANSWERED (passed; re-score for 2027) · seed viability window UNANSWERED (owner fact). Gaps: 0 new questions added today. Full 43-row re-score is due on the next run that has a Mac build.

## Citability scorecard — products
Mode A on the 47 product files: answer blocks present on all, most 14–39 words (target 40–60, Low); SKU present on all except the hamper; no alt-text findings on product images; no bulk item marked InStock. Retired products are flagged only as build-exclusion advisories (indexing of retired pages was not re-checked this run). Full per-product output: `growth/reports/citability-2026-11-20-modeA-raw.txt`.

## Citability scorecard — guides
Answer blocks present on all 21 guides (three are redirects). Word counts: 7 under 400 (listed above). No description-length findings on guides. Covers present; no stock covers flagged.

## AEO and bot checks (live, 20 Nov)
- AI crawlers (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot): /faq/ returns 200 to each.
- robots.txt 200; llms.txt 200 (3,625 bytes, accurate: no discontinued products, policy line matches); sitemap-index and sitemap-0 200; all 81 sitemap URLs 200.
- FAQPage present on /faq/ and on product pages where an FAQ exists; Product schema present on products (sku missing on the hamper).
- DNS: no MX, SPF or DMARC for ecohappy.in; TXT is Google site verification only.
- IndexNow key file: 404 (Low).

## Redirect coverage
Mode A: 108 redirect lines; no chain, duplicate-source or dead-target findings. Live redirect sampling was not repeated today.

## Content-queue additions
Seasonal, unchanged except where noted: Sankranti look-ahead (guide due 3 Dec 2026, none exists); Republic Day refresh (due 15 Dec); Christmas refresh shipped locally in d5186e3, awaiting the push. Added today as a gap: the thin-guide list above needs sourced stats, and the Paddy Toran dispatch decision is needed before the Christmas-season shipping copy is reused.

## Changes since yesterday
Yesterday's report (citability-2026-11-17) ran on origin d48b831 and found 0 Critical/0 High, 67 Medium, 171 Low. Today's Mode B ran on local main: 0 Critical, 1 High (new: Paddy Toran wording, found by today's live text check), 61 Medium, 76 Low. The Low drop comes mostly from the seven unpushed commits, but origin was not re-scored today, so treat the exact split as an estimate. Live still equals origin (no change since 17 Nov). No new commits since 83818b2 (16 Nov). The 20 Nov site audit reported 0 Critical and 5 High; the 5 High there are carried-forward owner decisions and are consistent with this report's escalations. Bot access unchanged (all 200).

## What's already strong
Every live page returns 200, no bot is blocked, schema present, no raw phone digits in visible text, shipping tiers agree across pages, GSTIN live, no Wix leftovers ("FREE SHIPPING PAN INDIA", "7-10 days"), no "worldwide" or "all seven continents" overclaims, checkout keys present, sitemap clean.

## Next-action recommendation
1. **Owner: push the 7 commits once** (one push; review 250be5b first since it is draft: false). This makes the Christmas refresh, the Diwali waste guides and the international line live. Tie: Sprint 3E/3A.
2. **Owner: confirm Paddy Toran's dispatch time** (7 days vs 2–3 working days). It is the only live contradiction of a canonical fact. Tie: Sprint 2C.
3. **Owner: set up ecohappy.in mail (MX, SPF, DMARC)** before any @ecohappy.in address is published. Tie: Sprint 3E.

Audit complete. Reply with which report-only items to fix.
