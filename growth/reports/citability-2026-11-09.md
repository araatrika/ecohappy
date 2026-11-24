# Citability Audit — 2026-11-09

## Summary
Mode A (content collections) plus Mode B (live site, all 81 sitemap URLs fetched, all 200) on origin/main d48b831, unchanged since the 5 Nov run. Git is clean: 0 commits ahead or behind origin, no index.lock, and the push dry-run shows no GitHub credentials, so nothing can be pushed from here. The live site still has one real contradiction: the FAQ says "We have sent orders to customers abroad" while the Shipping & Returns policy is India-only. Nothing was auto-fixed or committed because every open item is owner-owned or editorial. Diwali (8 Nov) has passed; Children's Day (14 Nov) is 5 days out and its guide is still not drafted.

## Escalations
1. **Owner fact needed, international shipping (High, live contradiction).** /faq/ FAQPage schema and visible text say "We have sent orders to customers abroad", and Shipping & Returns says India only. Owner to say whether international orders are accepted and at what rate. Proposed FAQ wording (not applied): "Right now we ship within India only. [Owner: confirm, or describe any international option and its rate.]" Keep the JSON-LD text identical. Llms.txt needs the same change.
2. **Mail domain (Medium, Critical once published).** dns.google returns no MX for ecohappy.in (only the Netlify SOA), and no SPF or DMARC. Only contact@happypencils.in is published, so customer mail is not broken today. Owner to add mail records before any ecohappy.in address goes on the site.
3. **Children's Day guide (content gap, 5 days to the 14 Nov window).** Publish-by date 3 Oct is overdue. /blogs/zero-waste-birthday-gifts/ is still 35 words. This needs no owner facts; draft it as an expansion, not a new page, and it can run in the next authority-engine or blog pass.
4. **Owner fact needed, cash on delivery (Medium).** No page says whether COD is offered. The question is still UNANSWERED.
5. **Owner confirmation, GSTIN (Medium).** A GSTIN is printed on live FAQ and policy footers, but the brief still lists it as pending. Confirm it matches the registration certificate.
6. **Owner confirmation, client claim (Medium, open since 25 Oct).** The luxury-resorts guide names Six Senses as a supplier. Needs written confirmation or a reword.
7. **Two Wix colour-pencil URLs still 404 (Medium).** /shop/seed-colour-pencils-set-of-2-boxes/ and /shop/colour-pencils-set-of-2-boxes/. Owner to choose the redirect target. Not auto-fixed.
8. **Operational note.** The device volume holding the repo and growth folder had about 17 MB free at the start of this run, and the synced folder has offloaded files. A full local build was not attempted; the audit used a live mirror. If the volume fills up, the next build and commit will fail.

## Auto-fixed this run
None. No commits made; nothing waiting to push.

## Critical (0) / High (1) / Medium (67) / Low (171)
- **[High, live contradiction]** /faq/ "Do you ship outside India?" disagrees with the India-only policy — owner fact (escalation 1) — 3E / 2G
- **[Medium]** Diwali hamper /shop/ecohappydiwalihamper/: no SKU, one image, no FAQs, 64-word description — owner assigns SKU, photos and copy — Sprint 0 / 2F / 2G
- **[Medium]** Alt text empty on home, about and events images — wording needs owner approval — 2F
- **[Medium]** Products under the 800 px Shopping bar or with 1–2 images (mandala books, seed-rakhi variants, customised seed pencils 50, paddy toran, plantable kites and others) — owner photography list — 2F
- **[Medium]** Guides under 400 words or with no stat (kites, zero-waste birthday gifts, luxury resorts, carbon footprint, labels post, sustainable-gifts post, Christmas, Ecomark, corporate trends 2025) — 3A
- **[Medium, green claims]** Unsubstantiated sentences in guides and terms (7 in the sustainable-gifts post, 3 in the greenwashing post, 2 in the labels post and carbon post, Six Senses line, one FAQ and one terms line) — editorial rewrite needs owner approval — 3A
- **[Medium]** No MX/SPF/DMARC for ecohappy.in — escalation 2 — 3E
- **[Medium]** Home description 108 characters (target 120–160) — editorial — 3A-3E
- **[Low]** Product descriptions outside the 150–300 word target, short answer blocks, 1–2 FAQs on several products (cloth bags set of 5, patchwork fabric), Wix-era phrases ("make a conscious choice", "eco-conscious"), og:image dimensions missing sitewide — 2A–2G

## Fact consistency (canonical fact → pages)
- Shipping tiers (Rs 100 under Rs 1,000; Rs 150 for Rs 1,000–1,500; free above Rs 1,500): /faq/ and /shipping-and-returns/ AGREE.
- Delivery (dispatch 2–3 working days; 5–7 business days within India): AGREE.
- Returns (no refunds or exchanges on sold items; defects via support): AGREE.
- International shipping: /faq/ CONTRADICTS the policy page. Owner fact needed.
- COD and Diwali last order date: MISSING. Diwali has passed, so the order-by question is now a next-year item.
- Contact: WhatsApp on wa.me links with one number; no raw phone digits in visible text on any of the 81 live pages (checked after stripping script and style blocks).

## Question coverage
Per growth/question-bank.md (last full re-score 11 Oct; statuses carried over, re-checked against the live mirror today). International shipping still CONTRADICTED. COD still UNANSWERED. The Diwali last-order question is now stale for 2026 and should be re-scored for 2027. No status moved on the live site this run.

## Citability scorecard — products (summary, from the script)
Product-level gaps are unchanged from 5 Nov: under-800 px and 1–2 image products, the Diwali hamper with no SKU or FAQs, several descriptions below the word target, and 1–2 FAQ products. No product gained or lost an answer block.

## Citability scorecard — guides (summary)
| Guide | Issue | Verdict |
|---|---|---|
| zero-waste-birthday-gifts | 35 words, no stat | Expand before 14 Nov |
| plantable-kites-soaring-high | 98 words, no stat | Thin |
| sustainable-stationery-for-luxury-resorts | 118 words, Six Senses claim | Owner confirm |
| what-are-sustainable-gifts | 736 words, 7 unsubstantiated green sentences | Editorial rewrite |
| embracing-sustainability (corporate trends 2025) | 342 words, no stat | Thin, retitle or refresh |

## Redirect coverage
- Deployed _redirects: the two Wix colour-pencil URLs still 404 (see escalation 7); the other redirects checked on the 5 Nov run still hold.
- No retired product in the sitemap.

## Bot reachability and llms.txt
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all get 200 on /faq/. robots.txt and llms.txt are both 200. llms.txt still describes the India-only position; update it together with the FAQ once the owner decides.

## Deploy and git probes
- Live sitemap-index.xml and sitemap-0.xml return 200, 81 URLs, all 200. The live mirror is the origin build d48b831. A fresh local build was not run (disk), so byte-level comparison is not repeated this run.
- Git: HEAD = origin/main, 0 ahead and 0 behind, clean tree, no index.lock or HEAD.lock.
- Push dry-run: "could not read Username for 'https://github.com'". No automation credentials; no scheduled run can push. Pushes stay owner-run. Nothing is waiting, so no push is needed now.

## Changes since yesterday (vs citability-2026-11-05.md)
- Site: no change. origin = local = live = d48b831; no commits since 5 Nov.
- Diwali (8 Nov) has now passed (was 3 days out). The Diwali order-by item is closed for 2026.
- Children's Day is 5 days out (was 9). Publish-by was 3 Oct, so it is now 37 days overdue. Still not drafted.
- Christmas refresh: publish-by 13 Nov is 4 days away (was 8). Still open.
- Wedding return-gifts guide (publish-by 31 Oct) is 9 days overdue (was 5). Still open.
- International shipping contradiction, COD gap, Wix 404s, and mail-record gap: unchanged.
- No new findings. Script totals: 0 Critical, 0 High, 67 Medium, 171 Low (the 5 Nov run reported 1 real High; the script still does not check FAQ text against the policy, so that High is carried from the manual check).

## What's already strong
- Shipping, delivery and returns agree across all live policy and FAQ text except international shipping.
- 81 of 81 sitemap URLs return 200; all six AI and search crawler user agents get 200.
- Product schema carries merchant shipping and return fields; no missing merchant fields found.
- No raw phone digits in visible text; WhatsApp links use one number.
- No impact numbers on live pages without a ledger row.

## Next-action recommendation
1. Owner (this week): answer the international-shipping question. It is the one live contradiction, and llms.txt and the FAQ schema depend on it.
2. Content (before 14 Nov): draft the Children's Day guide as an expansion of /blogs/zero-waste-birthday-gifts/. No owner facts needed.
3. Owner: add MX, SPF and DMARC for ecohappy.in before publishing any ecohappy.in address; choose the targets for the two Wix colour-pencil 404s.

Audit complete. Reply with which report-only items to fix.
