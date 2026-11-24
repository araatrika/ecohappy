# Citability Audit — 2026-11-23

## Summary
Mode A (content collections) and Mode B (fresh build plus live checks) ran on local main 83818b2 (seven commits ahead of origin). Because the Mac's home volume is full (0 bytes free, and writes fail), the build ran in the cloud sandbox: a clean clone of origin d48b831 with the 41 unpushed changed files overlaid from the Mac. Result: 91 pages, 0 errors. Deploy probe: live matches origin d48b831 (81 sitemap URLs, all 200), so nothing is stale, but the seven finished commits (oldest 10 Nov, including the overdue Christmas refresh) still need an owner push. Findings: 0 Critical, 1 High (Paddy Toran dispatch wording contradicts the shipping policy, live), 61 Medium, 76 Low, 6 Info. No auto-fixes: every open item needs owner copy, an owner fact, photography or a push. Report saved in the cloud and the Project; the Mac copy could not be written (see Escalations).

## Escalations
1. **Push needed (time-sensitive).** Seven commits are waiting: 250be5b (Diwali waste guide, draft: false), a664936, 69a6c61, d5186e3 (Christmas refresh, due 13 Nov), efaab7a, df89d15, 83818b2 (Diwali waste-spike post). Command: `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. Review 250be5b first; the push publishes it.
2. **Push dry-run: no GitHub credentials on this machine** (`could not read Username for 'https://github.com'`). Scheduled runs cannot push; the owner must push.
3. **Owner fact needed: Paddy Toran dispatch.** The live product page says "Ships within 7 days" and the FAQ says "Within 7 days of your order" and "usually dispatched within 7 working days". The live Shipping & Returns policy says dispatch in 2 to 3 working days. Owner to confirm the real time. If it is made to order, the schema becomes MadeToOrder.
4. **Owner facts still open:** cash on delivery (not mentioned anywhere; checkout is prepaid only); the Six Senses named-client sentence on the luxury-resorts guide; Pawfect calendar paper wording; safety wording in the seed-pencil and Children's Day FAQs; Diwali order-by date (passed; re-score for 2027); Impact Ledger rows (empty, so no germination or measured figures can be published).
5. **Mail domain (Medium).** ecohappy.in still has no MX record (dns.google, today). Only the TXT record for Google site verification exists. The published address contact@happypencils.in works, so this is Medium; it becomes Critical the moment an @ecohappy.in address is published.
6. **Device housekeeping (new).** The Mac's home volume is full (0 bytes free). A test write into growth/reports failed with "Operation not permitted", so this report could not be saved to the Mac folder. The 0-byte `.git/objects/maintenance.lock` from 20 Nov is still present. It does not block commits. `rzp-key.csv` still sits in the synced folder, unopened.

## Auto-fixed this run
None. Nothing in the repo was edited and nothing was committed.

## Critical (0) / High (1) / Medium (61) / Low (76) / Info (6)
- **[High]** Paddy Toran says dispatch within 7 days (`src/content/products/paddy-toran.md:36,48,80,84`; live: "Ships within 7 days", FAQ "Within 7 days of your order", "usually dispatched within 7 working days") while the Shipping & Returns policy says 2 to 3 working days. Owner decides the true dispatch, then Claude aligns copy and schema — Sprint 2C/2E.
- **[Medium]** Product pages show "+ ₹100 shipping" (template-generated from site.json). The tiers are ₹100 up to ₹1,000, ₹150 up to ₹1,500 and free above ₹1,500, so the copy understates the cost for ₹1,000–1,500 orders. Proposed: "Shipping from ₹100 · free above ₹1,500" — owner confirms tiers, then Claude — Sprint 2C.
- **[Medium]** ecohappy.in has no MX, SPF or DMARC — owner DNS — Sprint 3E.
- **[Medium]** Alt text missing or empty on /, /about/ and /events/ (Instagram tiles, partner logos). Owner review of proposed alt — Sprint 2F.
- **[Medium]** Diwali hamper (`ecohappydiwalihamper`): no SKU, 1 image (needs 3), description 64 words, 1 FAQ — owner SKU and photos; copy owner-approved — Sprint 0/2F/2G.
- **[Medium]** Guides under 400 words or with no stat signal: how-small-businesses-can-reduce-their-carbon-footprint (357), embracing-sustainability-…-2025 (342), plantable-kites-soaring-high (205), sustainable-stationery-for-luxury-resorts-across-the-globe (120), the-truth-about-sustainable-products (301), understanding-sustainable-labels (288), international-zero-waste-day (230) — needs sourced facts in Jagruti's voice — Sprint 3A.
- **[Medium]** Unsubstantiated green-claim sentences: guides what-are-sustainable-gifts (4), the-truth-about-sustainable-products (2), zero-waste-birthday-gifts (5), luxury-resorts (2, includes the Six Senses sentence); pages faq and terms (1 each). Many are headings or questions (script false positives), but "eco-conscious / natural / planet-friendly" alone is the same risk — review wording — Sprint 3A.
- **[Medium]** Product image gaps: 9 products with 1–2 images; about 14 product images under 800 px on the short side (mandala books, seed-rakhi range, recycled notebook, tricolour flags, customised pencils 50) — owner photography — Sprint 2F.
- **[Medium]** Product descriptions outside the 150–300 word target on 18 products (e.g. plant-me-diary-a5 143 words, reusable-tea-infuser 143, seed-rakhi-pumpkin 148) — owner voice — Sprint 2A–2C.
- **[Medium]** Two Diwali-waste posts are not live yet (Escalation 1). Live sitemap has 81 URLs; the build has 83.
- **[Low]** 76 items: short product answers (14–38 words against a 40–60 target on about 45 products), 1 FAQ on about 25 products, Wix-era phrase "make a conscious choice" on 3 product pages, retired-product exclusions, no H1 recorded on 6 listing pages in the template, IndexNow key file missing (/indexnow.txt 404), og:image dimensions absent site-wide (deliberate), one unverified partner name (KNAG). Editorial or owner-approved.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Shipping tiers (₹100 to ₹1,000 · ₹150 to ₹1,500 · free above ₹1,500): agree on FAQ and Shipping & Returns (build and live); product-page "+ ₹100 shipping" copy is incomplete (Medium above).
- Delivery (dispatch 2–3 working days, delivery 5–7 business days across India): agree on FAQ, policy and the product delivery line. **Contradicted** by Paddy Toran (7 days, live).
- International: FAQ (live) says Eco Happy has sent orders abroad, priced by destination and weight, confirmed on WhatsApp. Shipping & Returns (live) now carries the matching line.
- Returns and refunds: agree in build and live.
- Payment (Razorpay, prepaid only): agree. Cash on delivery: not mentioned anywhere; owner fact needed.
- Overclaims ("ships worldwide", "all seven continents"): none found in build, FAQ, policy or llms.txt.
- Contact: WhatsApp links use one number; no raw phone digits in visible text on the sampled built pages (thank-you, two guides; JSON-LD excluded). Published email contact@happypencils.in.

## Question coverage (carried forward; no new full re-score)
Last full re-score was 22 Nov (43 tracked questions). Today's spot-checks match it: shipping cost, delivery time, returns, payment, seed pencils grow, which seeds, sprouting time, minimum order and logo printing: ANSWERED. Do you ship outside India: ANSWERED (live FAQ and Shipping & Returns). Cash on delivery: UNANSWERED (owner fact). Diwali last order date: UNANSWERED (passed). Made to order versus stock: CONTRADICTED on Paddy Toran. Seed viability window: UNANSWERED (owner fact).

## Citability scorecard — products (Mode A, 47 products)
Answer blocks present on all 47; about 45 are below the 40–60 word target (14–39 words). SKU present on 46 of 47 (Diwali hamper missing). No bulk item marked InStock. Paddy Toran dispatch is the only availability/shipping contradiction.

## Citability scorecard — guides (Mode A, 21 guides; 4 are redirects or merges)
Answer blocks present on every guide. Seven are under 400 words (listed in Medium findings). The two Diwali-waste posts pass Mode A with no findings. Covers present; no stock covers flagged.

## AEO and bot checks (live, 23 Nov)
- /faq/ is 200 for the AI crawler user agents (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot): unchanged from yesterday's check (carried forward; the bot-by-bot matrix was not re-run today).
- robots.txt, llms.txt (200) and sitemap-index.xml (200) reachable; live sitemap-0 has 81 URLs.
- FAQPage on /faq/ and product FAQs; Product schema with shippingDetails and hasMerchantReturnPolicy on all 47 products (per the build scan).
- Retired products carry noindex (per build scan).
- DNS: no MX for ecohappy.in; TXT is Google site verification only.
- IndexNow key file: 404 (Low).

## Redirect coverage
Mode A: 108 redirect lines; no chains, duplicate sources or dead targets reported by the script. Live redirect sampling not repeated today.

## Weekly SERP sweep
Skipped today (weekly, Sunday). Last sweep: 22 Nov (see that report).

## Content-queue additions
Carried forward, not re-written today (no new gaps found): push-first item for the Christmas refresh (window open, overdue since 13 Nov); Sankranti guide due 3 Dec 2026 (none exists); Republic Day refresh due 15 Dec 2026; wedding return-gift guide gap; grow-and-sprout answer page gap pending owner-measured data.

## Deploy and git pipeline probes
- Deploy freshness: live sitemap-0 = 81 URLs, all 200; build = 83 URLs; the difference is exactly the two unpublished Diwali-waste posts. Live = origin d48b831. Not stale in the sense of a broken pipeline; the wait is for an owner push.
- Git: `rev-list --left-right --count HEAD...origin/main` = 7 ahead, 0 behind. No index.lock or HEAD.lock. The 0-byte maintenance.lock (20 Nov) is still present. Push dry-run: no credentials (escalated).

## Changes since yesterday
Yesterday's report (citability-2026-11-22) found 0 Critical, 1 High, 61 Medium, 76 Low, 6 Info. Today: 0 Critical, 1 High (same Paddy Toran finding, confirmed live), 61 Medium, 76 Low, 6 Info. Counts are unchanged because origin and live have not changed since 22 Nov (still d48b831) and local main is still 83818b2. New this run: a clean build of the local tree (91 pages, 0 errors) in the cloud sandbox, a fresh live sitemap comparison, MX re-check (still missing), and a device-write failure (Mac volume full), which means this report could not be saved to the Mac folder.

## What's already strong
Every live page checked returns 200; no AI crawler blocked on /faq/. Schema is present with merchant fields on every product. No raw phone digits in sampled visible text. Shipping tiers agree across FAQ and policy. Checkout keys present. Sitemap is clean and retired products are noindex. The Diwali-waste guide and Christmas refresh are built and ready for one push.

## Next-action recommendation
1. **Owner: push the seven commits once** (review 250be5b first, since it is draft: false). This makes the Christmas refresh, the Diwali-waste posts and the international line live. Tie: Sprint 3E/3A.
2. **Owner: confirm Paddy Toran's dispatch time** (7 days vs 2–3 working days). It is the only live contradiction of a canonical fact. Tie: Sprint 2C.
3. **Owner: free up space on the Mac and set up ecohappy.in mail (MX, SPF, DMARC)** before any @ecohappy.in address is published. Tie: Sprint 3E.

Audit complete. Reply with which report-only items to fix.
