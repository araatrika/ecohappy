# Citability Audit — 2026-11-21

## Summary
Mode A (content collections) and Mode B (fresh build, 91 pages, 0 errors) both ran on local main 83818b2. The Mac volume still has 0 bytes free, so the build ran in the cloud sandbox from a public clone of origin d48b831 with the 43 unpushed files overlaid (git status matched the 43 files exactly). Deploy probe: live ecohappy.in still equals origin d48b831 (81 sitemap URLs, the two newest blog posts are not live), so nothing is stale, but **7 finished commits are waiting for an owner push**. Result: 0 Critical, 1 High (Paddy Toran dispatch wording, checked by hand), 61 Medium, 76 Low, 6 Info. Every AI crawler tested gets 200 on /faq/, and llms.txt, robots.txt and FAQPage schema are present.

Pipeline notes: device home volume is 0 bytes free (no local build); the audit ran in the cloud copy. The script's own auto-fix mode was not used because it found nothing the skill allows it to fix without owner input. Git push dry-run was not attempted (no GitHub credentials on this machine, escalated on every run since 4 Oct). A 0-byte `.git/objects/maintenance.lock` (created 03:32 UTC today by the fetch) is still present; delete was not permitted and was not retried. It does not block commits.

## Escalations
1. **Push needed (time-sensitive).** Seven commits are waiting on the Mac: 250be5b, a664936, 69a6c61, d5186e3 (Christmas refresh, due 13 Nov, already past), efaab7a, df89d15, 83818b2 (Pune Diwali waste-spike guide, 16 Nov). The live site is missing the Diwali waste guides, the international line on Shipping & Returns, and the refreshed Christmas and Children's Day copy. Command: `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. Review 250be5b and 83818b2 first (both `draft: false`).
2. **Owner fact needed: Paddy Toran dispatch.** `src/content/products/paddy-toran.md` lines 48, 80 and 84 (and the live product page) say "ships within 7 days". Shipping & Returns says dispatch in 2 to 3 working days. Owner to confirm the real dispatch. If it is made to order, the schema becomes MadeToOrder.
3. **Owner facts still open:** cash on delivery (not mentioned anywhere; site is prepaid only); the Six Senses named-client sentence (luxury-resorts guide); Pawfect calendar paper; safety wording in the seed-pencil and Children's Day FAQs; Diwali hamper SKU; seed viability window; Diwali order-by date (2026 has passed; re-score for 2027).
4. **Mail domain (Medium).** ecohappy.in still has no MX, SPF or DMARC (checked today via dns.google). The published address contact@happypencils.in works, so this stays Medium while only that address is shown.
5. **Git housekeeping.** `.git/objects/maintenance.lock` (0 bytes) needs deleting by the owner, or by a run with delete approval. `rzp-key.csv` still sits in the synced Araatrika folder. Not opened.

## Auto-fixed this run
None. Every open item is owner copy, an owner fact, alt text, photography, a SKU or a DNS record, which the skill keeps for the owner. Nothing was committed, so no push is needed from this run.

## Critical (0) / High (1) / Medium (61) / Low (76) / Info (6)
- **[High]** Paddy Toran says dispatch within 7 days (live and local) while Shipping & Returns and the FAQ say 2 to 3 working days — `src/content/products/paddy-toran.md:48,80,84` — owner decides the true dispatch, then Claude aligns copy or schema — Sprint 2C/2E. (The script did not flag this; it came from the manual text check.)
- **[Medium]** Alt text missing or empty on /, /about/ and /events/ (Instagram tiles, partner logos) — alt text needs owner review — Sprint 2F.
- **[Medium]** Diwali hamper: no SKU, 1 image (need 3), 1 FAQ in the product body — owner SKU and photos — Sprint 0 / 2F / 2G.
- **[Medium]** Guides under 400 words or with 0 stats per 100 words: embracing-sustainability (342), how-small-businesses-carbon-footprint (357), plantable-kites-soaring-high (205), sustainable-stationery-for-luxury-resorts (120), international-zero-waste-day (230), the-truth-about-sustainable-products (301), understanding-sustainable-labels (288) — needs sourced facts and owner voice — Sprint 3A.
- **[Medium]** Unsubstantiated green-claim sentences flagged by the script: what-are-sustainable-gifts (4), zero-waste-birthday-gifts (5), luxury-resorts guide (2, includes the Six Senses sentence), the-truth-about-sustainable-products (2), faq (1), terms (1). Most are headings or questions (likely false positives), but the bare "eco-friendly" wording is the same risk — review wording — Sprint 3A.
- **[Medium]** Product image gaps: 9 products with 1–2 images; about 11 products with images under 800 px on the short side — owner photography — Sprint 2F.
- **[Medium]** Product descriptions outside the 150–300 word target (18 products, e.g. plant-me-diary-a5 143, seed-rakhi-pumpkin 148) — owner voice — Sprint 2A–2C.
- **[Medium]** Product schema missing `sku` on the Diwali hamper — owner assigns SKU — Sprint 0.
- **[Medium]** No MX, SPF or DMARC for ecohappy.in — DNS, owner — Sprint 3E.
- **[Low]** Product answers short (14–39 words on most products, target 40–60); 1 FAQ on about 20 products (target 3–5); Wix-era phrase "make a conscious choice" on 3 product pages; H1 not recorded on 6 listing pages; IndexNow key file missing (/indexnow.txt 404); og:image dimensions absent site-wide (deliberate); retired products carry exclusion advisories (noindex and sitemap exclusion confirmed live). Editorial or owner-approved.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Shipping tiers (₹100 to ₹1,000 · ₹150 to ₹1,500 · free above ₹1,500): agree on FAQ, Shipping & Returns, product pages and llms.txt.
- Delivery (dispatch 2–3 working days; delivery 5–7 business days): agree on FAQ and Shipping & Returns. **Contradicted** by Paddy Toran (7 days), see High.
- International: FAQ, Shipping & Returns (local) and llms.txt all say orders go abroad, priced by destination and weight, confirmed on WhatsApp. Live Shipping & Returns still silent until the push.
- Cash on delivery: not mentioned on any page (owner fact needed).
- Returns: agree on FAQ, Shipping & Returns and Terms.
- GST: GSTIN printed on footer and policy pages.
- Pencil material: 100% recycled newspaper body, graphite core, seed capsule at the blunt end. Agrees across FAQ, seed-pencil product and guides.
- Desk calendar paper: tree-free agri-waste paper on both calendar pages. Owner had flagged a two-papers line; not found in today's files, so treat as resolved but confirm.
- Phone digits: no raw phone digits in visible text on the built pages (the matches are wa.me link targets, which are allowed).

## Question coverage (43 tracked; spot re-check, full re-score due on the next run with a Mac build)
ANSWERED: shipping cost, delivery time, returns, seed pencils grow, which seeds, sprouting time, payment methods (FAQ), GST invoice (footer; no question heading yet).
PARTIAL: international (answered on local main, live after the push), damaged or missing items, how to plant a seed pencil (steps inside the FAQ, no dedicated heading), GST invoice (add a question heading to /faq/).
CONTRADICTED: made to order vs stock on Paddy Toran dispatch.
UNANSWERED (owner fact): cash on delivery, seed viability window, Diwali last order date (passed; re-score for 2027).
Gaps: no new questions added today.

## Citability scorecard — products
Mode A on the 47 product files (scorecard table in the run output): answer blocks present on all; most answers 14–39 words (target 40–60, Low); SKU present on all except the hamper; no bulk item marked InStock; all product images have alt text; retired products are excluded from the sitemap and set noindex.

## Citability scorecard — guides
Answer block present on all 21 guides (three are redirects). Word counts: 7 under 400 (listed above). Covers present on all; no stock covers flagged. Stat density below 1 per 100 words on 5 guides.

## AEO and bot checks (live, 21 Nov)
- AI crawlers GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all get 200 on /faq/.
- robots.txt 200 (no AI crawler disallowed); llms.txt 200 (3,625 bytes, accurate); sitemap-index.xml and sitemap-0.xml 200; live sitemap has 81 URLs, all of which are in the build.
- FAQPage present on /faq/ (live); Product schema present on products; Article and BreadcrumbList on guides (Mode B).
- DNS: no MX, SPF or DMARC for ecohappy.in; TXT is Google site verification only.
- IndexNow key file: 404 (Low).

## Redirect coverage
Products 45/45 · guides 12/12 · pages 13/13 resolve in Mode A; no chains, duplicate sources or dead targets. Live sampling not repeated today.

## Content-queue additions
No new seasonal item falls inside its 6-week lead window today. Sankranti look-ahead (guide due 3 Dec 2026; none exists) and Republic Day refresh (due 15 Dec) stay queued. Christmas refresh and Children's Day copy are shipped locally in d5186e3 and awaiting the push. Thin-guide and stat-density gaps from the Medium list are queued under Sprint 3A.

## Weekly SERP sweep
Not run: today is Saturday; the sweep runs Sundays.

## What's already strong
Every live page checked returns 200; no AI crawler is blocked or non-200; schema present; no raw phone digits in visible text; shipping tiers agree across pages; GSTIN live; no Wix leftovers ("FREE SHIPPING PAN INDIA", "7-10 days"); no "worldwide" or "all seven continents" overclaims in the published tree; the Mode A and Mode B builds pass with 0 errors.

## Changes since yesterday
Yesterday's report (citability-2026-11-20) was Critical 0, High 1 (Paddy Toran), Medium 61, Low 76, Info 6. Today: Critical 0, High 1 (same Paddy Toran item), Medium 61, Low 76, Info 6. Local main is unchanged at 83818b2 (7 ahead of origin d48b831); live is unchanged at d48b831. No new findings and no fixes since 20 Nov. The bot access results and fact-consistency results are unchanged.

## Next-action recommendation
1. **Owner: push the 7 commits once** (review 250be5b and 83818b2 first; both are draft: false). This makes the Diwali waste guides, the Christmas refresh and the international line live. Tie: Sprint 3E/3A.
2. **Owner: confirm Paddy Toran's dispatch time** (7 days vs 2–3 working days). It is the only live contradiction of a canonical fact. Tie: Sprint 2C.
3. **Owner: set up ecohappy.in mail (MX, SPF, DMARC)** before any @ecohappy.in address is published. Tie: Sprint 3E.

Audit complete. Reply with which report-only items to fix.
