# Citability Audit — 2026-11-03

## Summary
Mode A (content collections) plus Mode B (live site, fetched page by page: 81 sitemap URLs, all 200) on origin/main d48b831. Origin, local main and the live site are identical, the working tree is clean, there is no index.lock, and nothing is waiting to push. The local build was not run, because the synced folder still cannot build cleanly; the audit ran against the live mirror, which is the same build. No auto-fixes were needed or safe this run, so nothing was committed. Five days before Diwali (8 Nov) and eleven days before Children's Day (14 Nov), the two biggest open gaps are owner facts and an unstarted Children's Day guide.

## Deploy and git probes
- Live sitemap-index.xml is served and points to sitemap-0.xml (81 URLs, all 200). Live matches origin main d48b831 (same as the 30 Oct probe). Deploy: OK.
- Git: HEAD = origin/main = d48b831, 0 ahead, 0 behind, clean tree. No .git/index.lock.
- Push dry-run: `could not read Username for 'https://github.com'`. This automation environment has no GitHub credentials. No scheduled run can push; pushes stay owner-run.

## Escalations
1. **Owner fact needed, international shipping (live contradiction, High):** the live /faq/ answers "Do you ship outside India?" with "We have sent orders to customers abroad", while the Shipping & Returns page describes India delivery only. Owner must say whether international orders are accepted and at what rate. Proposed FAQ wording is in the owner-approval list below. Not auto-edited.
2. **Owner fact needed, Diwali order-by date (Medium):** no page states the last order date for delivery before 8 Nov. Five days out. Needs the cut-off and dispatch lead time.
3. **Owner fact needed, cash on delivery (Medium):** no page mentions COD either way.
4. **Owner fact needed, GSTIN (Medium):** GSTIN is printed on the live FAQ and Shipping & Returns footers while the brief still lists it as pending. Owner to confirm it matches the registration certificate.
5. **Owner confirmation, client claim (Medium):** the luxury-resorts guide names Six Senses as a supplier. Needs written confirmation or a reword (open since 25 Oct).
6. **Mail domain (downgraded from Critical to Medium):** dns.google still returns no MX for ecohappy.in, with no SPF or DMARC. However, the live site publishes only contact@happypencils.in (87 mailto links, no ecohappy.in address), so customer mail is not currently broken. This becomes Critical the moment hello@ecohappy.in is published. Owner to add mail records before that switch.
7. **Children's Day guide (overdue, content gap):** the content queue has the 14 Nov Children's Day guide due 3 Oct and still not started. It needs no new owner facts and should be drafted now.
8. **Source-folder image gaps (High, script):** the mandala-book images and the Diwali hamper img_5194 are missing from the synced assets-web folder, which is consistent with iCloud offloading. The live URLs return 200, so the live site is not affected. Re-stage the folder before the next build.

## Auto-fixed this run
None. The two open 404 redirects (/shop/seed-colour-pencils-set-of-2-boxes/ and /shop/colour-pencils-set-of-2-boxes/) have no known correct target. The stale netlify/_redirects maps them to slugs that do not exist, so the mapping is an owner decision. Nothing committed.

## Critical (0) / High (5 script, 2 real, 3 false or source-only) / Medium (95 script) / Low (171 script)
- **[High, live contradiction]** /faq/ international-shipping answer disagrees with the India-only policy — owner fact, see escalation 1 — 3E / 2G
- **[High, source-only]** Missing mandala-book and Diwali hamper images in the synced folder — re-stage; live is fine — 2F
- **[High, redirects]** `_redirects` lines 15 and 47 point to 404 targets — flagged against the stale package file; deployed targets to be decided by owner — 3F
- **[Medium]** Two Wix-era colour-pencil URLs still 404 live with no deployed 301 — owner to pick the target product — 3F
- **[Medium]** Diwali hamper: no SKU, one image, no FAQs — owner assigns SKU, photos and copy — Sprint 0 / 2F / 2G
- **[Medium]** Alt text empty on home, about and events images — alt wording needs owner approval — 2F
- **[Medium]** Products under the 800 px Shopping bar or with 1–2 images — the owner photography list — 2F
- **[Medium]** Guides under 400 words or with no stat (kites, zero-waste birthday gifts, luxury resorts, the greenwashing pair, carbon footprint, Christmas) — 3A
- **[Medium, script]** Green-claim sentences in guides and terms, e.g. "A sustainable gift is one that doesn't end up in a landfill within a month" and the Six Senses line — rewrite needs owner approval — 3A
- **[Medium]** No MX/SPF/DMARC for ecohappy.in — see escalation 6 — 3E
- **[Low]** Product descriptions outside the 150–300 word target, short answer blocks, 1–2 FAQs on many products, og:image dimensions missing sitewide, heading skip h1→h3 on several shop pages — 2A–2G

## Fact consistency (canonical fact → pages)
- Shipping tiers (Rs 100 under Rs 1,000; Rs 150 Rs 1,000–1,500; free above Rs 1,500): /faq/ and /shipping-and-returns/ AGREE.
- Delivery (dispatch 2–3 working days; 5–7 business days in India): /faq/ and /shipping-and-returns/ AGREE. Product pages say "ships within 7 days" / "dispatched within 7 working days": consistent.
- Returns (no refunds or exchanges on sold products; defects via support): /faq/ and /shipping-and-returns/ AGREE.
- International shipping: /faq/ CONTRADICTS the policy page (owner fact needed).
- Contact: the published address is contact@happypencils.in on all pages; WhatsApp present. No raw phone digits found in visible text on a fresh scan (earlier hits were in JSON-LD and link attributes only, which is allowed).
- COD and Diwali order-by date: MISSING (owner fact needed).

## Question coverage
Per growth/question-bank.md, the 2026-10-30 state holds. Today's re-check found no change to page answers. Open: international shipping (contradicted), COD (unanswered), Diwali order-by (unanswered), and the "how long to sprout / which seeds" set remains PARTIAL on product pages.

## Bot reachability
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot each get 200 on /faq/. robots.txt allows all. OK.

## FAQPage and merchant fields
FAQPage present on /faq/ (matches visible Q&A). Organization, LocalBusiness and WebSite present on /faq/. 43 Product schema blocks checked: all carry shippingDetails and hasMerchantReturnPolicy. OK.

## Content-queue additions
- Children's Day (14 Nov): still not started; drafted-plan already in content-queue.md. Priority raised to top: draft now (no owner facts needed).
- Christmas (25 Dec): refresh due 13 Nov, open.
- Diwali hamper order-by date: needs owner input before 8 Nov.

## Redirect coverage
Deployed public/_redirects: 2 live 404s from the stale file (the colour-pencil URLs); return-gifts, bulk-and-custom, /learn/ and shop-1 all 301 correctly. Chains: none observed in the sample.

## Changes since yesterday (vs citability-2026-10-30)
- No commits and no deploy change since 30 Oct. Live still equals origin d48b831.
- Critical "no MX" is now downgraded to Medium, because the published address is happypencils.in.
- Still open and unchanged: international-shipping contradiction, GSTIN confirmation, Six Senses confirmation, COD, colour-pencil 404s, Diwali hamper SKU.
- New: Diwali (8 Nov) is five days out with no order-by date on any page.

## Owner-approval list (proposed edits, not applied)
1. /faq/ "Do you ship outside India?" — current: "We have sent orders to customers abroad. International shipping is priced by destination and weight, so message us on WhatsApp before you order…" — proposed (only if India-only is confirmed): "We currently ship within India only. For orders from outside India, please contact us on WhatsApp before ordering." Owner decision.
2. Add a Diwali order-by line on the Seasonal gifting page once the cut-off is supplied.

## Next-action recommendation
1. Owner: answer the international-shipping, Diwali order-by and COD questions this week (Diwali is five days out).
2. Draft the Children's Day guide now (no owner facts needed); it is 11 days from its window.
3. Owner: decide the target for the two Wix colour-pencil URLs and add the 301s to the deployed public/_redirects; add mail records before publishing any ecohappy.in address.

Audit complete. Reply with which report-only items to fix.
