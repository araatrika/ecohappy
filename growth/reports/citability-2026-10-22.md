# Citability Audit — 2026-10-22

## Summary
Mode B (live + build) plus Mode A (content collections). Deploy probe passed: the live sitemap has 79 URLs, identical to a fresh build of origin/main (10e32d5), and the live site is not stale. The git pipeline is clean: no index.lock or HEAD.lock, no commits waiting, but `git push --dry-run` still fails with "could not read Username for 'https://github.com'", so no scheduled run can push. Nothing was auto-fixed or committed, because every mechanical candidate was either a false positive or needs owner wording. The most important live problem is unchanged from yesterday: ecohappy.in still has no MX record, so hi@ecohappy.in cannot receive mail.

Build used a scratch copy at $HOME/ehb (the synced folder's tar copied cleanly this time; npm run build passed, 87 pages, 0 errors). The citability script ran on the copy: 253 findings (0 Critical, 0 High, 78 Medium, 169 Low, 6 Info).

## Escalations
1. **Critical, DNS (owner action):** dns.google returns no MX record for ecohappy.in (22 Oct 2026, 04:2x UTC). hi@ecohappy.in and the site's mailto links cannot receive mail. Owner must add MX, SPF and DMARC in Netlify DNS, or change the published address.
2. **Escalation, git push:** the automation environment has no GitHub credentials. Nothing committed by a scheduled run can reach origin. Owner-run push is needed for any future audit commit.
3. **Owner fact needed, shipping:** product pages say "+ ₹100 shipping" (and Paddy Toran says "ships within 7 days"), while the canonical facts (site.json and the Shipping & Returns page) say ₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500, dispatch 2–3 working days, delivery 5–7 business days. Owner to confirm which is correct so the copy can be aligned.
4. **Owner fact needed, international:** FAQ says "We have sent orders to customers abroad." Owner to confirm it is true and wanted on the page.
5. **Owner fact needed, Six Senses:** guide `sustainable-stationery-for-luxury-resorts-across-the-globe` (live at /blogs/…) names Six Senses Hotels Resorts Spas as a supplier. Named-customer claim: needs written permission or a source, or removal.
6. **Owner decision, Paddy Toran:** availability is InStock with leadTimeDays 7, which contradicts the 2–3 working day dispatch line. Owner to choose one.
7. **Owner check, material claim:** blog `what-indias-draft-ecomark-rules-mean-for-eco-friendly-paper` (live) says newspaper pencils and recycled notebooks are "made from 100% recycled material, with nothing else blended in." No ledger row or certificate on file. Owner to confirm it is provable, or reword.

## Auto-fixed this run
None. No commit was made. Local working tree has one uncommitted change from before this run (`src/content/products/ecohappydiwalihamper.md`: 7 insertions, 2 deletions; related products added, dateModified 2026-10-18). This is owner-side work, not audit work, so it was left alone for owner review.

## Critical (1) / High (4) / Medium (78) / Low (169)
- **[No MX record; contact address cannot receive mail]** — DNS for `ecohappy.in` — owner adds MX, SPF, DMARC (or changes the published address) — 3F/3G deploy
- **[Raw WhatsApp digits in visible text on live hamper page]** — `/shop/EcoHappyDiwaliHamper/` ("Message us on WhatsApp at +91 94220 62333…") — owner rule 19 Sep; proposed edit below — 2A-2C
- **[Unsubstantiated material claim on live blog]** — `blogs/what-indias-draft-ecomark-rules-mean-for-eco-friendly-paper` ("100% recycled material") — owner to prove or reword — 3A
- **[Named-customer claim on live blog without source]** — `blogs/sustainable-stationery-for-luxury-resorts-across-the-globe` (Six Senses) — owner to source or remove — 3A
- **[Live shipping copy differs from canonical tiers]** — ~41 product pages "+ ₹100 shipping"; Paddy Toran "ships within 7 days" — owner decision (fact needed) — 2E
- Medium: Instagram photos on /about/ and /events/ have empty alt (`ig-ganpati-seedballs.jpg`, `ig-sep02.jpg`, `ig-aug26.jpg`) — proposed alt below — 2F
- Medium: `ecohappydiwalihamper` description 116 chars (target 120–160) and no SKU; `for-artists` description 117 chars — editorial, owner/author — 2E
- Medium: Paddy Toran InStock with 7-day lead time vs 2–3-day dispatch line — owner decision — 2E
- Medium: guides thin or without stats: `embracing-sustainability…2025` (342 words, 0 stats), `how-small-businesses…carbon-footprint` (359, 0), `sustainable-stationery-for-luxury-resorts…` (118, 0), `zero-waste-birthday-gifts` (35 words, 0), `plantable-kites-soaring-high` (111), `international-zero-waste-day` (230, 1), `understanding-sustainable-labels…` (287, 0), `truth-about-sustainable-products…` (302) — 3A
- Medium: about 10 guides have no cover image (1200×630 min) — 3A/2F
- Medium: unsubstantiated green-claim sentences in `how-small-businesses…`, `understanding-sustainable-labels…`, `what-are-sustainable-gifts…` (7 sentences), `truth-about-sustainable-products…` (3), and `pages/faq.md` (1: "How is Eco Happy different from a reseller…") — rewrite with named aspect and source — 3A/2G
- Medium: question-bank gaps (see Question coverage) — 3A/2G
- Low (169): mostly product `answer` blocks under 40 words, 1-FAQ products, "Wix-era voice" phrasing ("make a conscious choice", "eco-conscious") on several products, and FAQ/answer word-count nits — 2A-2G
- Info (6): retired-redirect guides, merge-marked guides, 19 partner logos with display permission unconfirmed, no events collection yet.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Dispatch 2–3 working days: site.json, Shipping & Returns, FAQ agree. Paddy Toran (InStock, 7-day lead time) contradicts.
- Delivery 5–7 business days in India: site.json, Shipping & Returns, FAQ, product shipping schema (`transitTime` 5–7) agree.
- Shipping tiers (₹100 ≤ ₹1,000; ₹150 ≤ ₹1,500; free above ₹1,500): Shipping & Returns and site.json agree; FAQ states the same. Product pages show "+ ₹100 shipping" without the order-value qualifier: contradiction by omission, owner decision.
- Returns: no refunds or exchanges on sold products; defective items via support. Shipping & Returns, FAQ, terms agree.
- Payment methods (Razorpay: cards, UPI, net banking): FAQ agrees; checkout is configured (Razorpay keys present).
- International: FAQ says "sent orders abroad, priced by destination; confirm on WhatsApp." Owner fact needed to confirm.
- COD: no page answers. Owner fact needed.
- GST invoice: footer and product pages say "available on request"; no question heading. GSTIN still pending from owner.
- Contact: WhatsApp +91 94220 62333 and hi@/contact@ address consistent across schema and pages; visible raw digits on the hamper page (High above). No MX for the published address (Critical above).
- Product schema: 47 of 47 product pages carry `shippingDetails` and `hasMerchantReturnPolicy` (category/list pages excluded, as they are not products).

## Question coverage (from growth/question-bank.md, re-checked against the 22 Oct build)
No site change since the 21 Oct run (HEAD unchanged at 10e32d5), so statuses carry over. Still UNANSWERED: cash on delivery (owner fact), seed viability window (owner fact), 2027 desk calendars/planners (owner fact), Children's Day plastic-free gifts (content gap; due now, 14 Nov is 23 days out), wedding return gifts (content gap), last order date for Diwali delivery (17 days out; no page gives an order-by date). Still CONTRADICTED or needing an owner decision: shipping cost on product pages (see Escalation 3), Paddy Toran stock/lead-time (Escalation 6).

## Citability scorecard — products (summary)
47 products: 47/47 Product schema with shipping and return fields; 0 price/availability schema mismatches found by the script; the remaining product findings are Low (answer under 40 words, single FAQ, "Wix-era" phrasing) on a handful of products (e.g. upcycled-diary-a5, upcycled-patchwork-fabric, upcycled-cloth-bags-set-of-5) and the Medium items above (hamper SKU, descriptions).

## Citability scorecard — guides (summary)
18 guides: 8 under 400 words or with zero stats (see Medium list); about 10 without cover images; 2 green-claim-heavy guides carry the unsubstantiated sentences above; 2 marked merge (labels post and greenwashing post) remain separate pages.

## Redirect coverage
95 redirect lines in the package; no chains or dead targets reported by the script in the live build.

## Bot and AEO reachability (live)
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot and a generic browser UA all return 200 on /faq/. robots.txt allows all and points to /sitemap-index.xml. /llms.txt returns 200. FAQPage present on /faq/. Live sitemap-0.xml: 79 URLs, identical to the build.

## Content-queue additions
Seasonal windows: Diwali 8 Nov is 17 days out (order-by date still missing; see question bank). Children's Day 14 Nov (23 days out) and Christmas gift guides are inside the 6-week refresh window. Added to growth/content-queue.md as due-now items.

## Changes since yesterday (vs citability-2026-10-21)
- Repo: HEAD still 10e32d5 on both days; origin/main unchanged; no new commits; no commits waiting.
- Live: still matches the build (79 URLs). No deploy since yesterday.
- Uncommitted hamper edit (7+/2-) is still in the Mac working tree, unchanged since 21 Oct.
- Diwali is now 17 days out (18 yesterday). Children's Day is 23 days out.
- Carried over unchanged: no MX (Critical), hamper raw digits, Six Senses claim, 100% recycled claim, shipping copy vs tiers, Paddy Toran stock/lead-time, international fact, COD.
- New: nothing the script or the manual checks found beyond yesterday's list. Confirmed the 47/47 product schema coverage and bot 200s today.

## Proposed edits (owner approval required; NOT applied)
1. Hamper page, visible text. Before: "Message us on WhatsApp at +91 94220 62333 with the quantity you need." After: "Message us on WhatsApp (button below) with the quantity you need."
2. Instagram photos on /about/ and /events/ (`ig-ganpati-seedballs.jpg`, `ig-sep02.jpg`, `ig-aug26.jpg`). Proposed alt text, owner to confirm captions: "Eco Happy seed balls shared on Instagram, Sep 2026" (for Ganpati post); "Eco Happy corporate gifting delivery, shared on Instagram, Aug 2026"; "Eco Happy at a campus exhibition stall, shared on Instagram, Sep 2026."
3. Live blog ("100% recycled material"). Before: "our newspaper pencils and recycled paper notebooks are made from 100% recycled material, with nothing else blended in." After (only if owner cannot provide evidence): "our newspaper pencils and recycled paper notebooks are made from recycled paper; the mix and supplier are [owner to confirm]."
4. Live blog (Six Senses). Before: "We've supplied sustainable stationery to Six Senses Hotels Resorts Spas…" After: remove the sentence unless written permission or a source is supplied.
5. Product pages shipping line. Before: "+ ₹100 shipping" After: "+ shipping from ₹100 (free above ₹1,500, see Shipping & Returns)" — pending owner confirmation of the tiers.

## What's already strong
Deploy in sync with origin; 79/79 sitemap URLs byte-identical to the build; all AI crawlers and llms.txt reachable; FAQPage on /faq/; 47/47 product schema carries shipping and return fields; no price/availability schema mismatches; policy copy (shipping and returns, FAQ) agrees on dispatch, delivery and tier numbers; Wix-era "Happy Pencils" naming now confined to a few entity pages and is covered by the question bank.

## Next-action recommendation
1. Owner: add MX, SPF and DMARC for ecohappy.in in Netlify DNS, or switch the published address. This is the only Critical item and it blocks real enquiries. Tied to 3F/3G.
2. Owner: approve the hamper copy edit and the alt texts, and confirm the shipping tiers and Paddy Toran stock line (Escalations 3 and 6). These unblock the copy alignment and the Diwali order-by answer. Tied to 2E.
3. Owner: review and commit or discard the uncommitted hamper edit, then push once from the Mac (`cd ~/Documents/Araatrika/files/package/astro && git push origin main`). Tied to the daily deploy cadence.

Audit complete. Reply with which report-only items to fix.
