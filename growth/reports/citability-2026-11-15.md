# Citability Audit: 2026-11-15

## Summary
Mode A ran on the Astro repo (local main, 6 commits ahead of origin, clean tree) and found 0 Critical, 0 High, 57 Medium, 76 Low. Mode B ran on a cloud mirror of the 81 live sitemap URLs (all 200), because the Mac volume could not hold a local build. Live is still d48b831, so the six local commits from 10–11 Nov are not live. Today is Children's Day, and the Children's Day and Christmas refreshes need that push. Deploy probe: live matches origin, so the pipeline is not stale. Push dry-run: no GitHub credentials, so no scheduled run can push. Nothing was committed or changed this run.

## Escalations
1. **Push needed (time-sensitive).** Six commits are waiting: 250be5b, a664936, 69a6c61, d5186e3, efaab7a, df89d15. They include the Diwali waste guide (draft: false), the Wix colour-pencil 301s, the expanded zero-waste birthday guide for Children's Day, and the refreshed Christmas guide. Command: `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. Before pushing, the owner should check that the Diwali waste guide is still wanted now that Diwali (8 Nov) has passed.
2. **Git identity.** Commit 69a6c61 carries a personal email as author. The owner decides whether to rewrite it. Not changed.
3. **Credentials file.** `rzp-key.csv` sits in the synced ~/Documents/Araatrika folder. It was not opened. Move it out of the synced folder or delete it.
4. **Owner facts needed:** cash on delivery (missing everywhere); Diwali last-order date; the Six Senses sentence on the luxury-resorts guide; the Pawfect calendar paper line; safety wording in the seed-pencil and Children's Day FAQs; confirmation that GSTIN 27BSBPK1519C1Z8 is correct (it now prints on /faq/, /shipping-and-returns/ and /terms/).
5. **Mail domain.** dns.google returns no MX record for ecohappy.in, and no SPF or DMARC was found. Only contact@happypencils.in is published, so mail works today. This becomes Critical the moment an ecohappy.in address is published.
6. **International shipping.** The FAQ says Eco Happy ships abroad, priced by destination and weight, which matches the owner's 18 Oct answer. The Shipping & Returns page does not mention international shipping. Owner decision: add the international terms to that page or not.

## Auto-fixed this run
None. No mechanical fix was safe to apply. Every remaining Medium and Low item is either an owner-owned copy item (answer lengths, FAQ wording, alt text, guide word counts, Wix-era voice) or needs a fact the owner has not supplied.

## Critical (0) / High (0) / Medium (57 on repo, 11 on live) / Low (76 on repo, 91 on live)
Live Mode B flags below are checked against the mirror and are mostly artifacts of the mirror, not site defects:
- **[Critical, false positive]** `_redirects` reported missing on the mirror. The file is `public/_redirects` in the repo (8 KB, dated 11 Nov). Netlify does not serve it publicly, so a 404 at /_redirects is expected. Fix: none. Sprint 3F.
- **[High, false positive]** Six category pages under /shop/ (client-gift-hampers, corporate-bulk-and-branding, employee-welcome-kits, everyday-desk-essentials, festive-corporate-gifting, for-artists) flagged as product pages without Product schema. They are category pages, so no schema is correct here. Fix: teach the script to skip them. Sprint 2E.
- **[High, false positive]** site.json reported missing. It is a repo file, not a served page. Fix: none.
- **[Medium]** Image missing or empty alt on the homepage (/) and /about/. The script found this on live HTML. Owner or copy task (alt text is never auto-fixed). Sprint 2F.
- **[Medium]** Product pages and the Diwali hamper: no SKU, one image, descriptions under target (from the repo scan). Owner assigns SKU, photos and copy. Sprint 2A–2C.
- **[Medium]** 57 repo findings, mostly: products under the 800 px Shopping bar or with 1–2 images; guides under 400 words with no stat (embracing-sustainability corporate trends 2025 at 342 words; how-small-businesses-carbon-footprint at 357 words; international-zero-waste-day with one number in 230 words). Sprint 3A.
- **[Low]** Product `answer` blocks at 14–36 words on several products (seed-rakhi range, sunshine hamper, sunshine planner, upcycled bedsheet, cloth bags, patchwork fabric). Owner copy; target 40–60.
- **[Low]** Single-FAQ products (upcycled bedsheet, cloth bags sets, patchwork fabric). Target 3–5. Sprint 2G.
- **[Low]** Customisation page still uses "Happy Pencils" five times. The canonical name is Eco Happy (legal name Araatrika). Owner voice call.
- **[Low]** Upcycled diary A5 uses Wix-era phrasing ("make a conscious choice").
- **[Low]** Product page for upcycled bedsheet says "delivery in 5-7 business days across India", while the Shipping & Returns page and FAQ say 5–7 business days from dispatch (dispatch is 2–3 working days). Not a contradiction in the strict sense, but the product copy drops the dispatch step. Owner copy call.
- **[Info]** 19 partner logos with display permission unconfirmed (Sprint 0). No events collection yet (Sprint 3H).

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- **Shipping tiers** (site.json: ₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500): Shipping & Returns and the FAQ agree. Bedsheet product page (₹1,599, free shipping) agrees. Agree on all checked pages.
- **Dispatch 2–3 working days, delivery 5–7 business days:** Shipping & Returns, FAQ and homepage agree. Product copy drops "from dispatch" (see Low above).
- **International shipping:** FAQ says yes, priced by destination and weight. Shipping & Returns is silent. Not a contradiction, but a gap (owner decision).
- **Returns and refunds:** Shipping & Returns and Terms agree (no refunds on sold products; defects handled by contact). FAQ agrees. No contradiction found. Policy text not changed (owner-owned).
- **GST invoice:** footer, FAQ, Shipping & Returns, Terms agree. GSTIN printed (owner to confirm the number).
- **Contact:** no raw phone digits found in visible text on any live page. WhatsApp link present. Contact email is contact@happypencils.in everywhere (no hi@ecohappy.in published, consistent with no MX).
- **Cash on delivery:** not mentioned anywhere. Owner fact needed.
- **Minimum order / bulk MOQ:** pages mention MOQ in customisation, homepage and the plantable kites product. Consistent with each other as far as checked.

## Question coverage (checked against the live mirror; full bank not re-mapped this run)
- Shipping cost, delivery time, international shipping, returns, GST invoice: answered on FAQ and Shipping & Returns, consistent.
- Cash on delivery, Diwali last-order date: unanswered (owner fact needed).
- Do seed pencils grow, safe for kids, how long to sprout: answered in product and guide copy; safety wording is flagged as owner-to-confirm.
- Question-bank re-mapping was not updated this run. Next run should re-map from the Nov 14 report.

## Bot reachability (live, this run)
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all receive 200 on /faq/. robots.txt is `User-agent: *  Allow: /` with the sitemap line, so no AI bot is disallowed. llms.txt and sitemap-index.xml are served.

## Schema (live mirror)
- Organization + LocalBusiness present on the homepage and /about/. WebSite present on all pages.
- FAQPage present on /faq/ and all 16 guides.
- Product + Offer + OfferShippingDetails + MerchantReturnPolicy present on every product page checked (about 45 product pages). Mode B found no schema-vs-visible price or availability mismatch.
- Organization, LocalBusiness and Product schema are present, so the entity/merchant layer is in place. The Merchant Center feed status could not be checked from this run.

## Redirect coverage
Repo `public/_redirects` is 8 KB, dated 11 Nov. Mode A counted 108 redirect lines from the migration package file, which is the stale copy noted in config. The deployed `public/_redirects` is the one that matters. Previous run: 99/99 targets resolve except the /sale query target. Not re-verified this run because the deployed file was not diffed.

## Content-queue additions
- Children's Day (14 Nov) is today. Zero-waste birthday guide expansion (d5186e3) and Christmas refresh (13 Nov, overdue) are both committed locally and need the push.
- Christmas: no new content added this run.
- Diwali 2027 seasonal page: needs the owner's last-order date.

## Weekly SERP snapshot (Sunday run, 5 queries of the top 10)
- **"plantable seed pencils India buy":** results are dominated by Brown Living (three listings), Ecokaari, Vibecity, Hunarsetu, Flourish, Sadhguru's Isha Life and Globallinker marketplace listings. Eco Happy does not appear in the top results. Brown Living holds the strongest position and wins on sheer listing count.
- **"sustainable corporate gifts India bulk eco friendly 2026":** winners are Optima Bags, Brown Living B2B, Ecokaari, Dwij, Couplepitara, Chococraft, Xoxoday (listicle), SeedBalls. Eco Happy does not appear. Listicles win on breadth; the gap is a maker's page with real MOQ, lead time, price bands and a named material.
- **"eco friendly return gifts India plantable":** results are mostly regional blogs (Chococraft, Hyderabad sellers, Digirake, Happiffie, Seedballs). Eco Happy's seasonal and informal gifting page is not visible. Gap: a dated, priced return-gift answer with a plantable-seed angle.
- **"do seed pencils actually grow plant them":** results are dominated by US Sprout pencil pages, reviews and a 2015 TV story. No Indian maker answers it directly. This is the clearest citation gap: Eco Happy's grow-me-kit and seed-pencil FAQ should answer it in the first two sentences with a sourced germination note (only if the ledger supports it).
- **"newspaper pencils manufacturer Pune":** IndiaMART and ExportersIndia supplier listings and Brown Living product pages. Eco Happy is not visible. A maker-led Pune page with the workshop address is an obvious gap, and the canonical NAP already exists.

Content gaps added to growth/content-queue.md: (a) "Do seed pencils grow?" answer on the grow-me-kit product and seed-pencil FAQ, sourced; (b) Pune maker page answer block; (c) return-gift answer with prices and MOQ.

## What's already strong
Schema coverage on product, FAQ and guide pages is complete and valid. Every AI crawler tested returns 200. Shipping facts agree across the four pages that state them. No raw phone digits in visible text. Live matches origin.

## Next-action recommendation
1. **Owner: push the six commits today.** Children's Day is today and the Christmas refresh is overdue. Command in Escalation 1.
2. **Owner: confirm cash on delivery, the Diwali last-order date, and the international line on Shipping & Returns.** These unblock the remaining FAQ and policy items.
3. **Owner: set up MX/SPF/DMARC for ecohappy.in before publishing any ecohappy.in address.** Sprint 0, Critical once published.

Audit complete. Reply with which report-only items to fix.
