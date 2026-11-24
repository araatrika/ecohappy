# Citability Audit — 2026-11-22

## Summary
Mode A (content collections) and Mode B (fresh build plus live checks) ran on local main 83818b2. A clean local build passed: 91 pages, 0 errors, run from a scratch copy in the device's /tmp because the synced folder's iCloud-offloaded node_modules could not be read. Deploy probe: the live site matches GitHub origin d48b831 (81 sitemap URLs, all 200), so nothing is stale, but seven finished commits (oldest 10 Nov) are still waiting for an owner push, including the overdue Christmas refresh. Result: 0 Critical, 1 High (Paddy Toran dispatch wording contradicts the shipping policy, live), 61 Medium, 76 Low. No auto-fixes were made this run, because every open item needs owner copy, an owner fact, photography or a push.

## Escalations
1. **Push needed (time-sensitive).** Seven commits are waiting: 250be5b (Diwali waste guide, draft: false), a664936, 69a6c61, d5186e3 (Christmas refresh, due 13 Nov), efaab7a, df89d15, 83818b2 (Diwali waste-spike post, 16 Nov). Command: `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. Review 250be5b first, since the push publishes it. The push also puts the international line on the live Shipping & Returns page.
2. **Push dry-run: no GitHub credentials on this machine** (`could not read Username for 'https://github.com'`). Scheduled runs cannot push, so the owner must push.
3. **Owner fact needed: Paddy Toran dispatch.** The product page and its FAQ say "ships within 7 days" (leadTimeDays 7). The shipping policy says dispatch in 2 to 3 working days. Owner to confirm the real time. If it is made to order, the schema becomes MadeToOrder.
4. **Owner facts still open:** cash on delivery (not mentioned anywhere; checkout is prepaid only); the Six Senses named-client sentence on the luxury-resorts guide; Pawfect calendar paper wording; safety wording in the seed-pencil and Children's Day FAQs; Diwali order-by date (passed, re-score for 2027); Impact Ledger rows (empty, so no germination or measured figures can be published).
5. **Mail domain (Medium).** ecohappy.in still has no MX, SPF or DMARC (dns.google, today). The published address contact@happypencils.in does work, so this is Medium. It becomes Critical the moment an @ecohappy.in address is published.
6. **Device housekeeping.** The device's home volume was full during this run (builds moved to /tmp). Several folders in the repo are iCloud-offloaded (node_modules, parts of .git/index, .cursor, .astro, claude-seo). Reading them returns "Resource deadlock avoided" until they are re-downloaded. A 0-byte `.git/objects/maintenance.lock` from 20 Nov is still present; delete permission was not granted, so it was not removed. It does not block commits. `rzp-key.csv` still sits in the synced folder, unopened.

## Auto-fixed this run
None. Nothing in the repo was edited and nothing was committed. The working tree is clean.

## Critical (0) / High (1) / Medium (61) / Low (76) / Info (6)
- **[High]** Paddy Toran says dispatch within 7 days (`src/content/products/paddy-toran.md:48,80,84`; live: "Ships within 7 days" and FAQ "Within 7 days of your order.") while the Shipping & Returns policy and the FAQ say 2 to 3 working days — owner decides the true dispatch, then Claude aligns copy or schema — Sprint 2C/2E.
- **[Medium]** Customisation rating line still says "Happy Pencils" (`src/pages/customisation/index.astro:142`: "from 157 Google reviews for Happy Pencils (Eco Happy), as of September 2026"). Proposed: "from 157 Google reviews for Eco Happy, as of September 2026" — owner OK, then Claude — Sprint 3B.
- **[Medium]** ecohappy.in has no MX, SPF or DMARC; the published address is on happypencils.in, which works — owner DNS — Sprint 3E.
- **[Medium]** Product pages show "+ ₹100 shipping" (about 41 pages, template-generated from site.json). The tiers are ₹100 up to ₹1,000, ₹150 up to ₹1,500 and free above, so the copy understates the cost for ₹1,000–1,500 orders. Proposed: "Shipping from ₹100 · free above ₹1,500" — owner confirms tiers, then Claude — Sprint 2C.
- **[Medium]** Alt text missing or empty on /, /about/ and /events/ (Instagram tiles, partner logos). Proposed alt is in the 18 Oct report; owner review — Sprint 2F.
- **[Medium]** Diwali hamper: no SKU, 1 image (needs 3), 1 FAQ in the product body — owner SKU and photos; FAQ wording owner — Sprint 0/2F/2G.
- **[Medium]** Guides under 400 words with 0–1 stat signals per 100 words: how-small-businesses-can-reduce-their-carbon-footprint (357), embracing-sustainability-…-2025 (342), plantable-kites-soaring-high (205), sustainable-stationery-for-luxury-resorts (120), the-truth-about-sustainable-products (301), understanding-sustainable-labels (288), international-zero-waste-day (230) — needs sourced facts in Jagruti's voice — Sprint 3A.
- **[Medium]** Unsubstantiated green-claim sentences flagged by the script: guides what-are-sustainable-gifts (4), the-truth-about-sustainable-products (2), zero-waste-birthday-gifts (5), luxury-resorts (2, includes the Six Senses sentence); pages faq and terms (1 each). Many are headings or questions (false positives), but "eco-conscious / natural / planet-friendly" alone is the same risk — review wording — Sprint 3A.
- **[Medium]** Product image gaps: 9 products with 1–2 images; about 14 product images under 800 px on the short side (mandala books, seed-rakhi range, recycled notebook, tricolour flags, customised pencils 50) — owner photography — Sprint 2F.
- **[Medium]** Product descriptions outside the 150–300 word target on 18 products (e.g. plant-me-diary-a5 143 words, reusable-tea-infuser 143, seed-rakhi-pumpkin 148) — owner voice — Sprint 2A–2C.
- **[Medium]** Two Diwali-waste posts are not live yet (see Escalation 1); the live sitemap has 81 URLs and the build has 83.
- **[Low]** 76 groups: short product answers (14–39 words against a 40–60 target, 45 products), 1 FAQ on about 25 products, Wix-era phrase "make a conscious choice" on 3 product pages, retired-product exclusions, H1 missing on 6 listing pages in the template, IndexNow key file missing (/indexnow.txt 404), og:image dimensions absent site-wide (deliberate), one unverified partner name (KNAG). Editorial or owner-approved.

## Deploy and git pipeline probes
- Deploy freshness: live sitemap-0 = 81 URLs, every one 200; build = 83 URLs; difference is exactly the two unpublished Diwali-waste posts. Live = origin d48b831. Not stale in the sense of a broken pipeline; the wait is for an owner push.
- Git: `rev-list --left-right --count HEAD...origin/main` = 7 ahead, 0 behind. No index.lock or HEAD.lock. The 0-byte maintenance.lock noted above. Push dry-run: no credentials (escalated).

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Shipping tiers (₹100 to ₹1,000 · ₹150 to ₹1,500 · free above ₹1,500): agree on FAQ and Shipping & Returns (in build and live); product-page "+ ₹100 shipping" copy is incomplete (Medium above).
- Delivery (dispatch 2–3 working days, delivery 5–7 business days across India): agree on FAQ, policy and the 47 product pages' delivery line. **Contradicted** by Paddy Toran (7 days).
- International: the FAQ says Eco Happy has sent orders abroad, priced by destination and weight, confirmed on WhatsApp. The build's Shipping & Returns page adds the matching line ("International orders on quote"). The live Shipping & Returns page is still silent until the push.
- Returns and refunds (no refunds or exchanges except defects; missing items within 12 hours): agree in build and live.
- Payment (Razorpay, prepaid only): agree. Cash on delivery: not mentioned anywhere; owner fact needed.
- Overclaims ("ships worldwide", "all seven continents"): none found in the build, FAQ, policy or llms.txt.
- Contact: WhatsApp links use one number; no raw phone digits in visible text on any built page; published email contact@happypencils.in.

## Question coverage (partial re-check; 43 tracked questions)
Spot-checked the contradiction-prone and buyer-critical rows against the build. Shipping cost, delivery time, returns, payment methods, seed pencils grow, which seeds, sprouting time, minimum order and logo printing: ANSWERED. Do you ship outside India: ANSWERED on the FAQ (live); PARTIAL on Shipping & Returns until the push. Cash on delivery: UNANSWERED (owner fact). Diwali last order date: UNANSWERED (passed; re-score for 2027). Made to order versus stock: CONTRADICTED on Paddy Toran. Seed viability window: UNANSWERED (owner fact). Full 43-row re-score is due on the next run that has a complete Mac build.

## Citability scorecard — products (Mode A, 47 products)
Answer blocks present on all 47; 45 are below the 40–60 word target (14–39 words). SKU present on 46 of 47 (hamper missing). No bulk item marked InStock. Paddy Toran dispatch is the only availability/shipping contradiction. Products with fewer than three images or with images under 800 px are listed in the Medium findings.

## Citability scorecard — guides (Mode A, 21 guides; 4 are redirects or merges)
Answer blocks present on every guide. Seven under 400 words (listed in the Medium findings). The two Diwali-waste posts pass Mode A with no findings. Covers present; no stock covers flagged.

## AEO and bot checks (live, 22 Nov)
- AI crawlers (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot): /faq/ returns 200 to each.
- robots.txt 200 (71 bytes); llms.txt 200 (3,625 bytes, matches policy); sitemap-index and sitemap-0 200.
- FAQPage present on /faq/ and product FAQs. Product schema on all 47 product pages carries shippingDetails and hasMerchantReturnPolicy (checked page by page in the build).
- Retired products (advanced and beginners mandala books, desk calendar 2024, mandala-books-set) carry noindex.
- DNS: no MX, SPF or DMARC for ecohappy.in; TXT is Google site verification only.
- IndexNow key file: 404 (Low).

## Redirect coverage
Mode A: 108 redirect lines; no chains, duplicate sources or dead targets reported. Live redirect sampling not repeated today.

## Weekly SERP sweep (Sunday, 8 buyer queries, standard search)
Eco Happy did not appear in the top results for any of the eight queries.
- "plantable seed pencils India buy": brownliving.in, ecokaari.org, flourish.shop, zwende.com, IndiaMART sellers, Flipkart. Marketplace and reseller listings dominate. Gap: Eco Happy's own pencil pages are not cited.
- "sustainable corporate gifts India bulk": listicles and brand blogs (optimabags, xoxoday, pluxee, ecokaari, seedballs.in, dwijproducts). Gap: a manufacturer-voice corporate page with named measured facts (the Impact Ledger is still empty).
- "eco friendly return gifts India wedding": chococraft.in, sirohi.org, theaffordableorganicstore, instacuppastore. Gap: no wedding return-gift guide; the question bank lists it as UNANSWERED.
- "eco friendly Diwali gifts for employees India 2026": zaggle.in, xoxoday, vantagecircle, helpusgreen, thezappybox. Gap: the Diwali window has passed; the 2027 window is the real target.
- "plantable rakhi online India": thebetterindia, itokri, fnp, bombaygreens, ugaoo. Gap: Eco Happy's five seed-rakhi pages are not cited; Raksha Bandhan 2027 is the next window.
- "newspaper pencils manufacturer India": Hindustan Pencils, Keen's Pencil Industries, Omax, Goli Soda, Papersmart, Wikipedia. These are manufacturers, and Eco Happy is not in the set. Gap: a clear "who makes Eco Happy's newspaper pencils and where" page with factual process detail (owner facts: workshop, team, process).
- "eco friendly Christmas gifts for colleagues India": thebetterindia, zaggle, pluxee, giftsenda. The Christmas guide refresh (d5186e3) is still unpushed, so it cannot be cited yet.
- "do seed pencils actually grow": MIT Alumni, Gizmodo, Sprout World, Scholastic, Yahoo. Eco Happy's answer lives inside /faq/, not on a page of its own. Gap: a dedicated grow-and-sprout page; the germination figures need owner-measured data in the Impact Ledger before they can be published.

## Content-queue additions
Written to growth/content-queue.md (section dated 2026-11-22): the SERP gaps above; push-first item for the Christmas refresh (window open, overdue); Sankranti guide due 3 Dec 2026 (none exists); Republic Day refresh due 15 Dec 2026; wedding return-gift guide gap; a grow-and-sprout answer page gap pending owner-measured data.

## Changes since yesterday
Yesterday's report (citability-2026-11-20) found 0 Critical, 1 High, 61 Medium, 76 Low, 6 Info. Today: 0 Critical, 1 High (same Paddy Toran finding), 61 Medium, 76 Low, 6 Info. The counts are unchanged because no page or content changed on origin or live since yesterday. New in the repo since then: none (local main still 83818b2). New this run: the first local build since 16 Nov (91 pages, 0 errors), a clean deploy probe, and the Sunday SERP sweep. Bot access unchanged (all 200). Live still equals origin.

## What's already strong
Every live page returns 200 and no AI crawler is blocked. Schema is present and merchant fields are on every product. No raw phone digits in visible text. Shipping tiers agree across the FAQ and policy. The GSTIN is live. The international line is written and built, waiting for the push. Checkout keys are present. The sitemap is clean and retired products are noindex.

## Next-action recommendation
1. **Owner: push the seven commits once** (review 250be5b first, since it is draft: false). This makes the Christmas refresh, the Diwali-waste posts and the international line live. Tie: Sprint 3E/3A.
2. **Owner: confirm Paddy Toran's dispatch time** (7 days vs 2–3 working days). It is the only live contradiction of a canonical fact. Tie: Sprint 2C.
3. **Owner: set up ecohappy.in mail (MX, SPF, DMARC)** before any @ecohappy.in address is published. Tie: Sprint 3E.

Audit complete. Reply with which report-only items to fix.
