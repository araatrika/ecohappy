# Citability Audit — 2026-11-10

> Update 2026-11-10: the "Nothing was auto-fixed" statement below was true when this scheduled run started. The fix run the same day applied the fixes listed in fix-run-2026-11-10.md (local commit a664936, not pushed), which supersedes it.

## Summary
Mode A covered all 47 products, 20 guides, 14 pages and 104 redirect lines. Mode B fetched all 81 live sitemap URLs (all 200) and ran the built-HTML checks against them. Origin, local main and live are all d48b831 (26 Oct), so nothing has changed on the site since the 9 Nov run. Git is clean: no lock files, and the push dry-run reports no GitHub credentials, so nothing can be pushed from here and nothing is waiting. No local build was possible because the device volume had about 9 MB free, so Mode B ran on a cloud mirror of the live site with the staged policy and data files. The redirect Highs from that run were artefacts of the stub, not real findings, and are not reported. Nothing was auto-fixed. One new item needs the owner: an untracked draft guide in the repo.

## Escalations
1. **Owner fact needed: international shipping (High, live contradiction).** /faq/ says "We have sent orders to customers abroad" and gives a priced-by-destination answer. The policy page covers India only. Proposed wording, not applied: "Right now we ship within India only. [Owner: confirm, or describe any international option]". llms.txt carries the same claim, so it needs the same decision.
2. **New: untracked draft guide in the repo.** src/content/guides/what-diwalis-waste-count-leaves-out-about-gift-wrap.md (53 lines, dated 9 Nov, draft: false). It is not committed and not live. It cites three Indian city waste reports and mentions the foldable cloth bag at Rs 349 "on sale". Owner to review it: check the Rs 349 price against the live product, and check the cited figures. Commit it only if approved. Note that draft: false means the next push of this file would publish it.
3. **Mail domain (Medium; Critical once an ecohappy.in address is published).** dns.google returns no MX for ecohappy.in, and no SPF or DMARC. Only contact@happypencils.in is published (256 occurrences on the live site), so customer mail is not broken today.
4. **Two Wix colour-pencil URLs still 404 live (Medium, re-verified today).** /shop/seed-colour-pencils-set-of-2-boxes/ and /shop/colour-pencils-set-of-2-boxes/. Owner to choose the redirect target. Not auto-fixed.
5. **Seasonal deadlines.** Children's Day is 14 Nov (4 days). /blogs/zero-waste-birthday-gifts/ is still 35 words with a stock cover. The Christmas guide (/blogs/5-personalized-gifting-ideas-for-this-christmas/) should be refreshed by 13 Nov, six weeks before 25 Dec.
6. **Carried owner confirmations.** Six Senses line in the luxury-resorts guide, COD answer, and that the printed GSTIN matches the registration certificate.

## Auto-fixed this run
None. No commits made. Nothing waiting to push, so no push is needed.

## Critical (0) / High (1) / Medium (about 60) / Low (about 90)
- **[High, live]** /faq/ "Do you ship outside India?" disagrees with the India-only policy. Owner fact (escalation 1). 3E / 2G
- **[Medium]** Diwali hamper /shop/ecohappydiwalihamper/: no SKU (Product schema missing sku), one image, no FAQs, 64-word description. Owner assigns SKU, photos and copy. Sprint 0 / 2F / 2G
- **[Medium]** Empty alt text on home, about and events images. Wording needs owner approval. 2F
- **[Medium]** Products under the 800 px Shopping bar or with only 1–2 images (mandala books, seed-rakhi variants, customised seed pencils 50, paddy toran, plantable kites and others). Owner photography list. 2F
- **[Medium]** Guides under 400 words or with no stat: kites, zero-waste birthday gifts, luxury resorts, carbon footprint, labels post, sustainable-gifts post, Christmas, Ecomark, corporate trends 2025. 3A
- **[Medium, green claims]** Unsubstantiated sentences in the sustainable-gifts post (7), the greenwashing post (3), the labels post and carbon post (2 each), the Six Senses line, one FAQ sentence ("How is Eco Happy different...") and one terms line ("natural events"). Editorial rewrite needs owner approval. 3A
- **[Medium]** No MX, SPF or DMARC for ecohappy.in. Escalation 3. 3E
- **[Medium]** Home meta description is 108 characters (target 120–160). Editorial. 3A-3E
- **[Low]** og:image width, height and alt missing sitewide (owner item 7, deliberately left). Heading skips h1 to h3 on several shop pages. Product descriptions outside the 150–300 word target and short answer blocks on many products. Products with 1–2 FAQs. Wix-era phrases ("make a conscious choice", "eco-conscious"). sitemap has no lastmod entries. Partner KNAG name unverified. 2A–2G / 1B / 2E

## Fact consistency (canonical fact → pages)
- Shipping tiers (Rs 100 under Rs 1,000; Rs 150 for Rs 1,000–1,500; free above Rs 1,500): /faq/ and /shipping-and-returns/ AGREE.
- Delivery (dispatch 2–3 working days; 5–7 business days within India): AGREE.
- Returns (no refunds or exchanges on sold items; defects via support): AGREE with /faq/ and /terms/.
- International shipping: /faq/ CONTRADICTS the policy page. Owner fact needed.
- Cash on delivery and the Diwali order-by date: MISSING. Diwali has passed, so the order-by question is a 2027 item.
- Contact: WhatsApp links use one number. No raw phone digits in visible text on the live pages.

## Question coverage
No page has changed since 26 Oct, so the statuses in growth/question-bank.md carry over unchanged (last full re-score 11 Oct). Still CONTRADICTED: international shipping. Still UNANSWERED: cash on delivery. The Diwali last-order question should be re-scored for 2027.

## Citability scorecard — products (summary)
Gaps are unchanged from 9 Nov: products under the 800 px bar or with few images, the Diwali hamper with no SKU or FAQs, several descriptions below the word target, and 1–2 FAQ products. No product gained or lost an answer block. Full per-product table: the Mode A run of today (kept on the device VM, not in growth).

## Citability scorecard — guides (summary)
| Guide | Issue | Verdict |
|---|---|---|
| zero-waste-birthday-gifts | 35 words, stock cover, no stat | Expand before 14 Nov |
| plantable-kites-soaring-high | 98 words, no stat | Thin |
| sustainable-stationery-for-luxury-resorts | 118 words, Six Senses claim | Owner confirm |
| what-are-sustainable-gifts | 736 words, 7 unsubstantiated green sentences | Editorial rewrite |
| embracing-sustainability (corporate trends 2025) | 342 words, no stat | Thin: retitle or refresh |

## Redirect coverage
Mode A: products 45/45 · guides 12/12 · pages 13/13 · 104 redirect lines. Deployed _redirects: the two Wix colour-pencil URLs still 404 (escalation 4). No retired product is in the sitemap.

## Bot reachability and llms.txt
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all get 200 on /faq/. robots.txt allows all and points to sitemap-index.xml. llms.txt is 200 and still describes the India-only position; update it together with the FAQ once the owner decides.

## Deploy and git probes
- Live: all 81 sitemap URLs return 200. Live = origin = local = d48b831.
- Git: 0 commits ahead or behind origin/main. No index.lock or HEAD.lock. One untracked file (escalation 2).
- Push dry-run: "could not read Username for 'https://github.com'". No scheduled run can push from this environment (escalated, as before).
- Deploy probe was not a byte comparison against a fresh build (no local build; device disk full). Live content matches the last known build.

## Content-queue additions
Written to growth/content-queue.md: Children's Day expansion (14 Nov), Christmas guide refresh (due 13 Nov), Sankranti refresh (due 3 Dec), Republic Day refresh (due 15 Dec), and the untracked Diwali waste guide awaiting owner review.

## What's already strong
Shipping tiers, delivery and returns agree across /faq/, /shipping-and-returns/ and /terms/. All 81 live pages return 200. All six AI crawlers get 200. FAQPage, WebSite, Product (with shippingDetails and hasMerchantReturnPolicy on the sampled product) and Person schema are present. Redirect coverage is complete for products, guides and pages. No raw phone digits in visible text.

## Changes since yesterday (vs citability-2026-11-09.md)
- Site: no change (d48b831 since 26 Oct).
- New: untracked draft guide found in the repo (9 Nov). Not in the 9 Nov report.
- Children's Day is now 4 days out (was 5).
- Christmas guide refresh added as due 13 Nov.
- Wix colour-pencil 404s re-verified: still 404.
- New observation: the sitemap has no lastmod entries (Low).

## Next-action recommendation
1. Owner: decide international shipping (escalation 1) and approve the FAQ and llms.txt wording. This is the only High on the live site.
2. Owner: review the untracked Diwali waste guide (escalation 2) and commit it only if approved. If it goes live, check the Rs 349 price first.
3. Owner or authority-engine: expand zero-waste-birthday-gifts before 14 Nov, and refresh the Christmas guide by 13 Nov.

Audit complete. Reply with which report-only items to fix.
