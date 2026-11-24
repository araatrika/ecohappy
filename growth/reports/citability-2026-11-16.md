# Citability Audit: 2026-11-16

## Summary
Mode A ran on the Astro repo (local main df89d15, 6 commits ahead of origin d48b831, clean tree, no lock files). It found 0 Critical, 0 High, 57 Medium and 76 Low, the same totals as yesterday. Mode B ran on a cloud mirror of the 81 live sitemap URLs (all 200). Live is still d48b831, so the six local commits from 10 to 11 Nov are not live, and the Children's Day (14 Nov) and Christmas refreshes are not live either. Deploy probe: live matches origin, so the pipeline is not stale. Push dry-run: no GitHub credentials, so no scheduled run can push. Nothing was committed or changed in the repo this run. Today is Monday, so the Sunday SERP sweep was skipped.

## Escalations
1. **Push needed (time-sensitive).** Six commits are waiting: 250be5b, a664936, 69a6c61, d5186e3, efaab7a, df89d15. They include the Wix colour-pencil 301s, the international-shipping wording fix, the expanded zero-waste birthday guide and the refreshed Christmas guide. Command: `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. Before pushing, the owner should decide whether the Diwali waste guide (250be5b, draft: false) should still go live now that Diwali has passed.
2. **Impact graphic status.** The live About page quotes "100+ trees saved" only as the example of what not to print. That is acceptable. No impact number on live lacks a source.
3. **Owner facts needed (unchanged):** cash on delivery (missing everywhere); Diwali last-order date; the Six Senses sentence on the luxury-resorts guide; the Pawfect calendar paper line; safety wording in the seed-pencil and Children's Day FAQs; confirmation that GSTIN 27BSBPK1519C1Z8 is correct; whether the Shipping & Returns page should add the international terms.
4. **Mail domain.** dns.google returns no MX record for ecohappy.in and no SPF or DMARC. Only contact@happypencils.in is published, so mail works today. This becomes Critical the moment an ecohappy.in address is published.
5. **Git identity.** Commit 69a6c61 carries a personal email as author. The owner decides whether to rewrite it. Not changed.
6. **Credentials file.** rzp-key.csv sits in the synced ~/Documents/Araatrika folder. It was not opened. Move it out of the synced folder or delete it.

## Auto-fixed this run
None. The repo is unchanged. Every remaining Medium and Low item is an owner-owned copy item, an image or alt item, or needs a fact the owner has not supplied.

## Critical (0 real) / High (0 real) / Medium (57 repo, 10 live) / Low (76 repo, 91 live)
Mode B flags on the live mirror, checked by hand:
- **[Critical, false positive]** "no content collection found" on the live run. The mirror run used a stub package path, so this is a harness artifact. Fix: none.
- **[High, false positive]** Six category pages under /shop/ (client-gift-hampers, corporate-bulk-and-branding, employee-welcome-kits, everyday-desk-essentials, festive-corporate-gifting, for-artists) flagged as product pages without Product schema. They are category pages, so no Product schema is correct. Fix: teach the script to skip them. Sprint 2E.
- **[Medium]** Missing or empty alt on the homepage (/), /about/ and /events/. Owner or copy task; alt text is never auto-fixed. Sprint 2F.
- **[Medium]** Category pages missing BreadcrumbList. Sprint 2E.
- **[Medium]** The Diwali hamper product (/shop/ecohappydiwalihamper/) has no sku in Product schema. Owner assigns the SKU. Sprint 2E.
- **[Medium, repo]** 57 repo findings, mostly products under the 800 px Shopping bar or with 1–2 images, guides under 400 words with no stat, and FAQ or answer-length gaps. Sprint 2A–3A.
- **[Low, live]** upcycled-bedsheet product copy says "delivery in 5-7 business days across India" and "Free shipping". The shipping page and FAQ say 5–7 business days from dispatch. Owner copy call.
- **[Low]** Product answer blocks at 14–38 words on about 25 products (seed-rakhi range, sunshine hamper and planner, upcycled cloth bags and patchwork fabric, seed pens). Owner copy. Target 40–60.
- **[Low]** Single-FAQ products (recycled notebook, reusable tea infuser, scrub pads, upcycled bedsheet, cloth bags sets, patchwork fabric). Target 3–5. Sprint 2G.
- **[Low]** Wix-era phrase "make a conscious choice" on seed pens (both products) and the upcycled diary A5. Owner voice call.
- **[Low]** "Happy Pencils" still appears on several blog posts (for example zero-waste birthday gifts, Children's Day gifts, the Diwali hamper post, the luxury-resorts guide). The canonical name is Eco Happy; legal name Araatrika. Owner voice call.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- **Shipping tiers** (site.json: ₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500): Shipping & Returns and the FAQ agree. The bedsheet product (₹1,599, free shipping) agrees.
- **Dispatch 2–3 working days, delivery 5–7 business days:** Shipping & Returns and the FAQ agree. The bedsheet product drops "from dispatch" (see Low above).
- **International shipping:** the live FAQ says Eco Happy has sent orders abroad, priced by destination and weight, which matches the owner's 18 Oct answer. The live Shipping & Returns page is silent. Not a contradiction, but a gap (owner decision). The local fix (69a6c61) is not live yet.
- **Returns and refunds:** Shipping & Returns and the FAQ agree. Policy text not changed (owner-owned).
- **GST invoice:** footer, FAQ, Shipping & Returns and Terms agree. GSTIN printed on live pages (owner to confirm).
- **Contact:** no raw phone digits found in visible text on any live page (checked after stripping scripts and tags). WhatsApp link present. Published email is contact@happypencils.in everywhere.
- **Cash on delivery:** not mentioned anywhere. Owner fact needed.

## Question coverage (checked against the live mirror; full re-map not done this run)
- Shipping cost, delivery time, international, returns, GST invoice: answered on FAQ and Shipping & Returns, consistent.
- Cash on delivery, Diwali last-order date: unanswered (owner fact needed).
- Do seed pencils grow, safe for kids, how long to sprout: answered in product and guide copy; safety wording is flagged as owner-to-confirm.
- The question-bank to URL re-mapping was not redone this run. It should be redone in the next full run from the 15 Nov report.

## Bot reachability (live, this run)
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot each receive 200 on /faq/. robots.txt allows all. llms.txt and sitemap-index.xml are served. Sitemap has 81 URLs, all 200.

## Schema (live mirror)
- Organization and LocalBusiness on the homepage and /about/. WebSite on all pages. FAQPage on /faq/ and the guides.
- Product, Offer, OfferShippingDetails and MerchantReturnPolicy present on the product pages checked in the 15 Nov run. Mode B found no schema-vs-visible price mismatch.
- Merchant Center feed status could not be checked from this run.

## Deploy and git probes
- Deploy probe: live sitemap 81 URLs, same set as origin d48b831. Not stale.
- Git: local main df89d15 is 6 ahead of origin/main d48b831; working tree clean; no .git lock files.
- Push dry-run: `could not read Username for 'https://github.com'`. Escalated, as on previous runs.
- Mac volume now has about 20 GB free, so the repo was audited in place. The cloud sandbox has no room for a local build, so Mode B ran on the live mirror.

## Redirect coverage
Not re-verified this run. Last run: 99/99 deployed targets resolve except the /sale query target. Migration-package _redirects is a stale copy; the deployed public/_redirects is the one that matters.

## Seasonal check (today 16 Nov)
- Christmas (25 Dec): refresh was due 13 Nov. Done locally in d5186e3 but not live. Push needed.
- Children's Day (14 Nov): passed today. Refresh (zero-waste birthday guide) is local only.
- Sankranti (14 Jan): 6-week refresh window opens about 3 Dec. Not yet due.
- Republic Day (26 Jan): not yet due.

## Changes since yesterday (vs citability-2026-11-15)
- Repo: no new commits. Still local main df89d15, six ahead of origin d48b831. Live unchanged (d48b831).
- Mode A totals unchanged: 0 Critical, 0 High, 57 Medium, 76 Low, 6 Info.
- Live Medium count went from 11 to 10 (the category BreadcrumbList items are unchanged; the difference is the homepage alt finding, now reported once).
- No MX record yet. Still Critical once an ecohappy.in address is published.
- Git push dry-run still has no credentials.

## Content-queue additions
Appended to growth/content-queue.md: Christmas refresh and Children's Day refresh still need the push; Sankranti refresh window opens about 3 Dec.

## What's already strong
- Shipping tiers, dispatch and delivery times agree across pages.
- Bot access returns 200 for all six AI and search crawlers tested.
- Product and FAQ schema is present and matches visible text on the pages checked.
- No raw phone digits in live visible text. No impact number on live without a source.
- The live site and origin are in sync; no lock or pipeline failure.

## Next-action recommendation
1. Owner: review the six local commits and push once (`cd ~/Documents/Araatrika/files/package/astro && git push origin main`). This brings the Christmas and Children's Day refreshes and the international-shipping wording live. Owner: decide on the Diwali guide's timing first.
2. Owner: answer the cash-on-delivery, Diwali last-order and GSTIN questions, and decide whether Shipping & Returns should carry the international terms.
3. Owner: add alt text to the homepage, About and Events images, and pick a replacement for the retired mandala-books product in TOP_PRODUCTS.

Audit complete. Reply with which report-only items to fix.
