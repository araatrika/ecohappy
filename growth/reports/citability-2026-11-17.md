# Citability Audit: 2026-11-17

## Summary
Mode A and Mode B both ran, but on the public GitHub `origin/main` (d48b831), cloned and built in the cloud sandbox, because the Mac volume had no free space for a local build. Live matches origin: visible text is identical to a fresh build on all 8 pages sampled, and the 81 live sitemap URLs are all in the build. The Mac's local `main` is 7 commits ahead and unpushed, so none of those changes are live yet. The run found 0 Critical and 0 High, 67 Medium and 171 Low. Nothing was auto-fixed, because every remaining item needs owner copy, owner facts, or alt text.

## Escalations
1. **Push needed (time-sensitive).** Seven commits are waiting on the Mac: 250be5b, a664936, 69a6c61, d5186e3, efaab7a, df89d15 and 83818b2. Those include the Christmas refresh (due 13 Nov, overdue), the expanded zero-waste birthday guide, the 'ships worldwide' overclaim removal, and a new Diwali post (83818b2, dated 16 Nov, published after Diwali). Command: `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. Before pushing, the owner should review 83818b2. The push dry-run from this machine fails with "could not read Username for 'https://github.com'", so no scheduled run can push. Escalating.
2. **Mail domain.** dns.google returns an SOA record for ecohappy.in and no MX, SPF or DMARC. Only contact@happypencils.in is published (280 occurrences in the build), so mail works today. Severity stays Medium. It becomes Critical the moment an ecohappy.in address goes on a page.
3. **Owner facts needed (unchanged):** cash on delivery (not mentioned anywhere); Diwali last-order date (2026 window has passed; re-score for 2027); the Six Senses sentence on the luxury-resorts guide; the Pawfect calendar paper line; safety wording in the seed-pencil and Children's Day FAQs; whether Shipping & Returns should add the international terms the FAQ already states; the GSTIN printed on live pages (owner to confirm).
4. **Credentials file.** rzp-key.csv still sits in the synced ~/Documents/Araatrika folder. It was not opened. Move it out of the synced folder or delete it.
5. **Mac storage.** The Mac volume had about 0 free bytes in the device shell during this run, which blocked a local build. Free space or the owner's local build is needed before the next run can audit local `main` directly.

## Auto-fixed this run
None. The repo was not changed. Every remaining item is owner copy, owner facts, alt text, or a SKU to assign.

## Critical (0) / High (0) / Medium (67) / Low (171) / Info (6)
- **[Medium]** Missing or empty alt text on /, /about/ and /events/ — owner or copy task; never auto-fixed — Sprint 2F.
- **[Medium]** /shop/ecohappydiwalihamper/ Product schema has no `sku` — owner assigns SKU — Sprint 0 / 2E.
- **[Medium]** Hamper product has no visible FAQ (need 3–5) and only 1 image (need ≥3) — Sprint 2F/2G.
- **[Medium]** Guides under 400 words with no stat, or with unsubstantiated green-claim sentences: how-small-businesses-can-reduce-their-carbon-footprint, sustainable-stationery-for-luxury-resorts (the Six Senses sentence needs owner confirmation), the-truth-about-sustainable-products (3 sentences, these are about labels and are arguably fine as framing), understanding-sustainable-labels (2 sentences), what-are-sustainable-gifts (7 sentences, mostly the "eco-friendly labels don't meet that bar" framing), zero-waste-birthday-gifts (35 words, stub) — Sprint 3A. Editorial, so not auto-fixed.
- **[Medium]** Product images under the 800 px Shopping bar: advanced and beginners mandala books, mandala-books-set, mandala-book, customised-seed-pencils-50, plantable-tricolour-flags, recycled-paper-notebook-set-of-2, seed-rakhi range (evil-eye, lady-finger, pumpkin, spinach) — Sprint 2F. Image work for the owner.
- **[Medium]** Products with only 1–2 images (need ≥3): ecohappydiwalihamper, mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-festive-kit, seed-rakhi-sunflower, upcycled-cloth-bags sets — Sprint 2F.
- **[Medium]** Product descriptions outside the 150–300 word target (about 20 products) — Sprint 2A–2C, owner voice.
- **[Medium]** pages/home.md description 108 characters (target 120–160) — Sprint 3A–3E. Editorial.
- **[Medium]** pages/faq.md and pages/terms.md each contain one sentence the script reads as an unsubstantiated green claim — review wording.
- **[Low]** Product answer blocks at 14–38 words on about 25 products (target 40–60) — owner copy.
- **[Low]** Single-FAQ products (recycled notebook, tea infuser, scrub pads, bedsheet, cloth bags, patchwork fabric) — Sprint 2G.
- **[Low]** Wix-era voice ("make a conscious choice", "eco-conscious") on seed pens (both) and upcycled diary A5 and patchwork fabric — owner voice call.
- **[Low]** "Happy Pencils" still appears in several older blog posts. The canonical name is Eco Happy (legal name Araatrika) — owner voice call.
- **[Info]** Four retired products (advanced and beginners mandala books, mandala-books-set, desk-calendar-2024) are noindex, out of the sitemap, and 301 to a live page. This is correct.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- **Shipping tiers** (site.json: ₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500): Shipping & Returns, FAQ and the product pages agree.
- **Dispatch 2–3 working days; delivery 5–7 business days from dispatch:** Shipping & Returns and FAQ agree. Product bodies say "dispatch usually within 3 working days", which is consistent with 2–3. The bedsheet copy's "5–7 business days across India" wording was flagged in the 16 Nov run; it was not re-checked line by line this run.
- **International shipping:** the FAQ says Eco Happy has sent orders abroad, priced by destination and weight, which matches the owner's 18 Oct answer. The Shipping & Returns page is silent. Gap, not contradiction, and owner decision.
- **Returns and refunds:** Shipping & Returns and FAQ agree (no refund or exchange on sold products; defective items handled by contact).
- **GST invoice:** GSTIN is printed on the live policy pages; owner to confirm.
- **Contact:** no raw phone digits found in visible text on the build (scripts, styles and tags stripped). The phone appears only in JSON-LD, which is allowed. WhatsApp link present.
- **Plant Me Diary price** (₹329, sale ₹296, InStock, SKU HPT002) matches the 83818b2 post's copy.

## Question coverage
The question bank (last full coverage line, 11 Nov) holds 27 mapped rows: 4 ANSWERED, 14 PARTIAL, 2 CONTRADICTED, 7 UNANSWERED. This run did not re-map every question. Confirmed open items: "Do you ship outside India?" was listed as contradicted, and the FAQ now answers it consistently with the owner's 18 Oct answer, so the row should be re-scored to ANSWERED once the FAQ is live (it already is, on origin). Cash on delivery remains UNANSWERED (owner fact). Diwali order-by question is out of season.

## Deploy and pipeline probes
- **Deploy freshness:** live sitemap has 81 URLs, all in the origin build. Visible text identical to a fresh build on 8 sampled pages (home, shop, FAQ, shipping, hamper, blog index, about, contact). Live = origin = d48b831. PASS.
- **Git pipeline:** local main is 7 ahead of origin (d48b831). No lock files. Push dry-run fails (no GitHub credentials on this machine). Escalated.
- **AI crawler reachability:** /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. PASS.
- **llms.txt:** 200. Lists the FAQ with the correct coverage description; no retired product names found.
- **MX:** no MX record. See escalation 2.
- **FAQPage:** present on /faq/ (types: Organization, LocalBusiness, WebSite, FAQPage).
- **Merchant fields:** all 47 Product offers carry `shippingDetails` and `hasMerchantReturnPolicy`. `aggregateRating` is absent everywhere (correct; no on-site reviews exist).
- **Retired products:** 4 are noindex and out of the sitemap, with 301 redirects in the deployed `_redirects`.

## Citability scorecard — products
Summarised, not a full table. Full per-product detail is in the audit output. The main gaps are: 3 or more images with 800 px or more (about 15 products fail one or the other), answer blocks under 40 words (about 25 products), and single-FAQ products (6). No product has a wrong price, a wrong availability, or a missing answer.

## Citability scorecard — guides
Answer block present in all guides checked. Stat density is the weak point: 7 guides score 0 to 2 number or source signals per 100 words. Thin guides (under 400 words): embracing-sustainability (342), how-small-businesses (359), international-zero-waste-day (230), plantable-kites (98), sustainable-stationery (118), the-truth-about-sustainable (302), understanding-sustainable-labels (287), zero-waste-birthday-gifts (35), and what-are-sustainable-gifts (736 words, low stat density). Fixing these needs sources, which are owner or research work, not mechanical edits.

## Redirect coverage
Scripted check ran over 104 redirect lines and reported no redirect findings. The four retired-product 301s are present in `public/_redirects`, but their live responses were not curled this run. The stale package-level `netlify/_redirects` is not the deployed one; the deployed file is `public/_redirects`.

## Content-queue additions
Seasonal windows opening within about 6 weeks, to add to growth/content-queue.md:
- **Sankranti (14 Jan 2027):** refresh due 3 Dec 2026. No guide exists yet.
- **Republic Day (26 Jan 2027):** refresh due 15 Dec 2026, optional.
- **Christmas (25 Dec):** refresh shipped in d5186e3, still unpushed. Needs the push before 13 Nov's overdue date is fully cleared.

## Changes since yesterday
- Live and origin unchanged at d48b831 (no push since 11 Nov).
- Local main: 7 commits ahead (was 6). New: 83818b2, the Diwali-waste-spike post dated 16 Nov.
- Findings: Critical 0 → 0; High 0 → 0; Medium 67 → 67; Low 167 → 171 (+4, mostly new product description and answer-length counts from the content run's wording changes, and the new Diwali post).
- Lock files: none (yesterday none).
- Sunday SERP sweep: not due today (Tuesday). Next run Sunday 22 Nov.
- Mail-domain status: unchanged (no MX, Medium while only happypencils.in is published).

## What's already strong
- Shipping, returns and FAQ facts agree with each other and with site.json.
- Every product has Product schema with an offer, shipping details and a merchant return policy.
- Retired products are noindex and redirected correctly.
- No unsourced impact numbers on live pages. The impact ledger is still empty, so no impact number may appear anywhere.
- AI crawlers can fetch the FAQ and llms.txt on every bot user agent checked.
- Live matches the committed build exactly, so what the owner pushes is what engines see.

## Next-action recommendation
1. **Owner: review and push the 7 waiting commits** (`git push origin main`), starting with the Christmas refresh and the Diwali post. Owner to confirm 83818b2 first. Ties to Sprint 3A and the content queue.
2. **Owner: give the 7 owner facts** (cash on delivery, the Six Senses sentence, the Pawfect paper line, safety wording, the Diwali order-by date, GSTIN confirmation, international terms on the Shipping & Returns page). Each one unlocks an answer on a live page. Ties to Sprint 0 and 3E.
3. **Owner: decide on an ecohappy.in mail address** before publishing any `@ecohappy.in` address, and add MX, SPF and DMARC first. Ties to Sprint 3E.

Audit complete. Reply with which report-only items to fix.
