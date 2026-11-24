# Citability Audit — 2026-11-05

## Summary
Mode A (content collections) plus Mode B (live site, fetched page by page: 81 sitemap URLs, all 200) on origin/main d48b831, the same commit as the 3 Nov run. Origin, local main and the live site agree, the tree is clean, there is no index.lock, and nothing is waiting to push. The local build could not run: the sandbox disk was full, and the synced folder still has iCloud-offloaded files ("Resource deadlock avoided"), so the audit ran against a live mirror in the sandbox. Diwali is three days away (8 Nov). The owner-fact gaps (international shipping, last order date, COD) are unchanged and block the two biggest AEO wins; nothing was auto-fixed or committed.

## Deploy and git probes
- Live sitemap-index.xml points to sitemap-0.xml with 81 URLs, all 200. Deploy: OK. Origin matches the 3 Nov build; a fresh local build comparison was not possible this run.
- Git: HEAD = origin/main = d48b831, 0 ahead, 0 behind, clean tree, no .git/index.lock.
- Push dry-run not repeated (no commits waiting). Last run confirmed no GitHub credentials here; pushes stay owner-run.

## Escalations
1. **Owner fact needed, international shipping (live contradiction, High):** /faq/ FAQPage schema and visible text say "We have sent orders to customers abroad", while Shipping & Returns describes India delivery only. Owner to say whether international orders are accepted and at what rate. Proposed FAQ wording is below. Not auto-edited.
2. **Owner fact needed, Diwali order-by date (Medium, urgent):** no page states the last order date for delivery before 8 Nov. Three days out.
3. **Owner fact needed, cash on delivery (Medium):** no page says whether COD is offered.
4. **Owner fact needed, GSTIN (Medium):** a GSTIN is printed on live FAQ and policy footers, while the brief still lists it as pending. Confirm it matches the registration certificate.
5. **Owner confirmation, client claim (Medium):** the luxury-resorts guide names Six Senses as a supplier. Needs written confirmation or a reword (open since 25 Oct).
6. **Mail domain (Medium, Critical once published):** dns.google still returns no MX for ecohappy.in (only a Netlify DNS SOA), and no SPF or DMARC. The live site publishes only contact@happypencils.in, so customer mail is not broken today. This becomes Critical the moment hello@ecohappy.in is published. Owner to add mail records first.
7. **Children's Day guide (overdue, content gap):** publish-by date was 3 Oct, now 33 days overdue, and still not started. It needs no new owner facts. Recommend drafting before 14 Nov.

## Auto-fixed this run
None. Every candidate fix is either owner-owned (FAQ wording, alt text, SKU, prices), editorial (guide rewrites, green-claim sentences), or a photography gap. Nothing committed.

## Critical (0) / High (1 real: the FAQ contradiction; 2 script false positives from the empty mirror, fixed by fetching robots.txt and sitemap-index.xml) / Medium (67 script) / Low (171 script)
- **[High, live contradiction]** /faq/ "Do you ship outside India?" disagrees with the India-only Shipping & Returns page — owner fact, proposed wording below — 3E / 2G
- **[Medium]** Diwali hamper /shop/ecohappydiwalihamper/: no SKU, one image, no FAQs, 64-word description — owner assigns SKU, photos and copy — Sprint 0 / 2F / 2G
- **[Medium]** Alt text empty on home, about and events images — wording needs owner approval — 2F
- **[Medium]** Products under the 800 px Shopping bar or with 1–2 images (mandala books, seed-rakhi variants, recycled-paper notebook, plantable tricolour flags, multicolour laptop sleeve, paddy toran, plantable kites) — owner photography list — 2F
- **[Medium]** Guides under 400 words or with no stat (kites, zero-waste birthday gifts, luxury resorts, carbon footprint, labels post, sustainable-gifts post, Christmas) — 3A
- **[Medium, green claims]** Unsubstantiated sentences in guides and terms, e.g. "A sustainable gift is one that doesn't end up in a landfill within a month of being opened" (7 sentences in the sustainable-gifts post) and the Six Senses line — editorial rewrite needs owner approval — 3A
- **[Medium]** No MX/SPF/DMARC for ecohappy.in — escalation 6 — 3E
- **[Medium]** Home description 108 characters (target 120–160) — editorial — 3A-3E
- **[Low]** Product descriptions outside the 150–300 word target, short answer blocks, 1–2 FAQs on many products, og:image dimensions missing sitewide, heading skips on shop pages — 2A–2G

## Fact consistency (canonical fact → pages)
- Shipping tiers (Rs 100 under Rs 1,000; Rs 150 for Rs 1,000–1,500; free above Rs 1,500): /faq/ and /shipping-and-returns/ AGREE.
- Delivery (dispatch 2–3 working days; 5–7 business days within India): /faq/ and /shipping-and-returns/ AGREE. Product pages' dispatch lead times stay consistent.
- Returns (no refunds or exchanges on sold items; defects via support): /faq/ and /shipping-and-returns/ AGREE.
- International shipping: /faq/ CONTRADICTS the policy page (escalation 1). Owner fact needed.
- COD and Diwali order-by date: MISSING (escalations 2–3).
- Contact: the published address is contact@happypencils.in; WhatsApp present on 82 pages (wa.me links only). No raw phone digits in visible text on the mirror (JSON-LD and href attributes only, which is allowed).

Proposed FAQ wording for owner approval (not applied): replace the answer to "Do you ship outside India?" with "Right now we ship within India only. [Owner: confirm, or describe any international option and its rate.]" Keep the FAQPage JSON-LD text identical to the visible text.

## Question coverage
Per growth/question-bank.md (last full re-score 22 Oct; statuses carried over). Today's re-check of the three owner-fact questions: international shipping still CONTRADICTED; COD still UNANSWERED; Diwali last order date still UNANSWERED. Pencil-material question still CONTRADICTED on the desk-calendar page (owner fact). No status moved on the live site this run.

## Bot reachability
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot each get 200 on /faq/. robots.txt allows all and lists sitemap-index.xml. OK.

## FAQPage, Product and merchant fields
FAQPage present on /faq/ (matches visible Q&A). Mirror checks on the 43 product schema blocks from 3 Nov carry shippingDetails and hasMerchantReturnPolicy; the script found no missing merchant fields this run. Only missing field: Diwali hamper SKU (Medium).

## llms.txt
Served 200. Describes the India-only shipping position through the key-pages list; no discontinued products listed. Update after the FAQ owner decision so llms.txt and /faq/ match.

## Redirect coverage
- /learn/ → /blogs/ 301 OK. /gifting/seasonal/ → /gifting/return-gifts/ 301 OK. /shop/mandala-books-set-with-colour-pencils/ → /shop/mandala-book/ 301 OK (retired product, not indexable through the sitemap). /shop/mandala-book/ 200.
- Still 404 live with no deployed 301: /shop/seed-colour-pencils-set-of-2-boxes/ and /shop/colour-pencils-set-of-2-boxes/ (Wix-era URLs). The stale package _redirects maps them to missing slugs; owner to choose the target. Not auto-fixed.
- Retired product in sitemap: none.

## Content-queue additions
- Diwali (8 Nov, 3 days): still blocked on the last-order-date owner fact.
- Children's Day (14 Nov, 9 days; publish-by 3 Oct, 33 days overdue): draft now. Expand /blogs/zero-waste-birthday-gifts/ (35 words today) into a 500+ word guide with the seed-pencil safety answer. No owner facts needed.
- Christmas refresh (by 13 Nov, 8 days) and wedding return-gifts guide (by 31 Oct, 5 days overdue): still open.
- Written to growth/content-queue.md in this run's append.

## Changes since yesterday (vs citability-2026-11-03.md)
- Site: no change. origin = local = live = d48b831 (3 Nov); no commits since.
- Redirects, robots, llms.txt, sitemap: unchanged.
- Diwali now 3 days out (was 5). Children's Day now 33 days past publish-by (was 31). Christmas refresh now 8 days out (was 10).
- Retired-product redirect and both Wix colour-pencil 404s re-verified: unchanged.
- No new findings. The two High script items from the empty mirror were false positives and are cleared.

## What's already strong
- Shipping, delivery and returns facts agree across all live policy and FAQ text except international shipping.
- All 81 sitemap URLs return 200, and the AI crawler user agents all get 200.
- Product schema carries merchant shipping and return fields on every checked product.
- No raw phone digits in visible text; WhatsApp links use one number.
- The Impact Ledger rule holds: no impact numbers appear on live pages.

## Next-action recommendation
1. Owner (today, before 8 Nov): confirm international shipping and the Diwali last order date for logo orders. These fix the one live contradiction and the most urgent unanswered buyer question.
2. Content (this week): draft the Children's Day guide for 14 Nov. No owner facts needed; it is 33 days past its publish-by date.
3. Owner: add MX/SPF/DMARC for ecohappy.in before publishing any ecohappy.in mail address, and pick targets for the two Wix colour-pencil URLs that still 404.

Audit complete. Reply with which report-only items to fix.
