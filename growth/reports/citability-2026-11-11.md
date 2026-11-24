# Citability Audit — 2026-11-11

## Summary
Mode A covered all 47 products, 20 guides, 14 pages and 108 redirect lines in the staged content. Mode B ran the built-HTML checks against a cloud mirror of the 81 live sitemap URLs (all 200), because no fresh local build was run this morning. Live, origin and the Diwali-week state are unchanged: live = origin/main = d48b831. Local main is 2 commits ahead and unpushed (250be5b Diwali waste guide, a664936 audit fixes), and the owner needs to push them. Nothing was auto-fixed this run: every mechanical item from yesterday is already in a664936, and the remaining items need owner facts or copy approval. The push dry-run again reports no GitHub credentials, so no scheduled run can push. The stale 0-byte .git/HEAD.lock from 10 Nov was removed under the delete permission granted this session.

## Escalations
1. **Owner fact needed: international shipping (High, live contradiction).** /faq/ says "We have sent orders to customers abroad" and gives a destination-priced answer. The policy page and Terms cover India only. llms.txt repeats the claim. Proposed wording, not applied: "We ship within India only. [Owner: confirm, or describe any international option]". Decision needed for /faq/, llms.txt and the FAQPage schema together.
2. **Push decision: 2 local commits waiting (time-sensitive).** 250be5b adds the Diwali waste guide with draft: false. Diwali was 8 Nov, so the guide now publishes after the festival; owner to decide whether it still goes out now. Check its Rs 349 product price against the live product and check its cited figures before pushing. a664936 fixes the two Wix colour-pencil 404s (verified: deployed _redirects lines 121-122 map them to /shop/for-artists/ and both URLs still return 404 live). Push: `cd ~/Documents/Araatrika/files/package/astro && git push origin main`.
3. **Christmas guide refresh due 13 Nov (2 days).** /blogs/5-personalized-gifting-ideas-for-this-christmas/ is still live with the Wix-era copy (see Proposed edits P1–P3). Copy changes need owner approval.
4. **Children's Day, 14 Nov (3 days).** /blogs/zero-waste-birthday-gifts/ still has about 35 words of body copy (count carried from yesterday's report; the cover and alt were fixed in a664936, which is not live yet). Expansion needs an owner-approved draft; no content was written this run.
5. **Mail domain (Medium).** dns.google returns no MX for ecohappy.in, and no SPF or DMARC. Only contact@happypencils.in is published on the site, so mail is not broken today. Critical the moment an ecohappy.in address is published.
6. **Carried owner confirmations.** GSTIN 27BSBPK1519C1Z8 now prints on /faq/, /shipping-and-returns/ and /terms/: confirm it matches the registration certificate. Six Senses line in the luxury-resorts guide. COD answer (still missing). Diwali 2027 order-by date (for the seasonal page).

## Auto-fixed this run
None. No commits made. Local main is unchanged at a664936. The stale .git/HEAD.lock was deleted under the delete permission granted this session; my own leftover test file in growth/ was also removed.

## Critical (0) / High (1) / Medium (about 60) / Low (about 90)
- **[High, live]** /faq/ "Do you ship outside India?" contradicts the India-only policy. Owner fact (escalation 1). 3E / 2G
- **[Medium]** No MX, SPF or DMARC for ecohappy.in (escalation 5). 3E
- **[Medium]** Diwali hamper /shop/ecohappydiwalihamper/: no SKU, one image, no FAQs, 64-word description. Owner assigns SKU, photos and copy. Sprint 0 / 2F / 2G
- **[Medium]** Products under the 800 px Shopping bar or with only 1–2 images (mandala books, seed-rakhi variants, customised seed pencils 50, paddy toran, plantable kites, upcycled cloth bags). Owner photography list. 2F
- **[Medium]** Guides under 400 words or with no stat: kites, zero-waste birthday gifts, luxury resorts, carbon footprint, labels post, sustainable-gifts post, Christmas, Ecomark, corporate trends 2025. 3A
- **[Medium, green claims]** Unsubstantiated sentences on the sustainable-gifts post, the greenwashing post, the labels and carbon posts, the Six Senses line, one FAQ sentence and one Terms line ("natural events"). Editorial rewrite needs owner approval. 3A
- **[Medium]** Empty alt text on home, about and events images. Wording needs owner approval. 2F
- **[Low]** og:image width, height and alt sitewide (owner item 7, deliberately left). Heading skips on several shop pages. Descriptions outside the 150–300 word target on about 20 products. 1–2 FAQs on many products. Wix-era phrases ("make a conscious choice", "eco-conscious"). Partner KNAG name unverified. 2A–2G / 1B / 2E

Note on the High image rows in the raw script output: 146 "image file missing in assets-web" rows are a staging artefact. Only the content and data files were mirrored to the cloud, not public/assets, so they are not real findings and are not counted above.

## Fact consistency (canonical fact → pages)
- Shipping tiers (Rs 100 under Rs 1,000; Rs 150 for Rs 1,000–1,500; free above Rs 1,500): /faq/ and /shipping-and-returns/ AGREE with site.json.
- Delivery (dispatch 2–3 working days; 5–7 business days within India): AGREE.
- Returns (no refunds or exchanges on sold items; defects via support; photo of missing items within 12 hours): AGREE across /faq/, /shipping-and-returns/ and /terms/.
- International shipping: /faq/ CONTRADICTS the policy. Owner fact needed.
- Cash on delivery: MISSING everywhere. Owner fact needed.
- Contact: WhatsApp links use one number. No raw phone digits in visible text on the 81 live pages.

## Question coverage
Re-checked against the live site (no page changed since 26 Oct). Still CONTRADICTED: "Do you ship outside India?". Still UNANSWERED: cash on delivery. The Diwali order-by question is out of season; re-score for 2027. Full mapping updated in growth/question-bank.md.

## Citability scorecard — products (summary)
No product gained or lost an answer block since yesterday. Gaps are unchanged: image count and 800 px bar, the Diwali hamper (no SKU or FAQs), descriptions below the word target, and 1–2 FAQ products. Product schema on the 43 product pages checked live carries shippingDetails and hasMerchantReturnPolicy; none is missing either field.

## Citability scorecard — guides (summary)
| Guide | Issue | Verdict |
|---|---|---|
| zero-waste-birthday-gifts | about 35 words of body copy, no stat | Expand before 14 Nov (owner-approved draft) |
| plantable-kites-soaring-high | about 98 words, no stat | Thin |
| sustainable-stationery-for-luxury-resorts | about 120 words, Six Senses claim | Owner confirm |
| what-are-sustainable-gifts | about 740 words, unsubstantiated green sentences | Editorial rewrite |
| embracing-sustainability (corporate trends 2025) | about 340 words, no stat | Thin: retitle or refresh |
| 5-personalized-gifting-ideas-for-this-christmas | Wix-era sign-off and link, refresh due 13 Nov | Proposed edits P1–P3 |

## Redirect coverage
Mode A: products, guides and pages all covered in the staged _redirects. Deployed _redirects: 121–122 cover the two Wix colour-pencil URLs (404 live until a664936 is pushed). Live probes: /shop/mandala-book/ and /shop/for-artists/ 301 correctly. No chains found in the staged map.

## Bot reachability and llms.txt
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all get 200 on /faq/. robots.txt allows all and points to sitemap-index.xml. FAQPage schema is present on /faq/ (13 Question/Answer pairs). llms.txt is 200 and still states the outside-India claim; update it with the FAQ once the owner decides.

## Deploy and git probes
- Live: 81 sitemap URLs, all 200. Live = origin/main = d48b831.
- Local main: 2 ahead of origin (250be5b, a664936), 0 behind. Not pushed.
- Lock: stale 0-byte .git/HEAD.lock from 10 Nov 16:39 removed (no git process running). No index.lock.
- Push dry-run: "could not read Username for 'https://github.com'". Automation cannot push (escalated, as before).
- Deploy probe was not a byte comparison against a fresh build this run. Live content matches the last known build.

## Proposed edits (not applied; exact before → after, owner approval needed)
- **P1 (Christmas guide, line 66)**: "reusable [cutlery](/shop/travel-kit/)" → "reusable [cutlery](/shop/cutlery-kit/)". The link points to the travel kit; the cutlery product is /shop/cutlery-kit/ (live, 200).
- **P2 (Christmas guide, line 68)**: "Planting trees through seed balls is another meaningful contribution." → "Seed balls are another option: they can be planted, and [our seed balls](/shop/seed-balls-set-of-10/) are made to grow." Owner to confirm the planting claim and the seed types; "planting trees" is an unsubstantiated impact claim.
- **P3 (Christmas guide, line 82)**: "Lets make this planet a better place one step at a time until then a very Merry Christmas from our team to you and your loved ones!" → "Merry Christmas from the Eco Happy team in Pune." Removes the unsubstantiated sign-off.
- **P4 (FAQ /faq/ and llms.txt)**: "We have sent orders to customers abroad. International shipping is priced by destination and weight…" → "We ship within India only. [Owner: confirm, or describe any international option]". Blocked on the owner fact.

## Content-queue additions
No new entries. Existing items carry: Children's Day expansion (14 Nov), Christmas guide refresh (due 13 Nov), Sankranti refresh (due 3 Dec), Republic Day refresh (due 15 Dec). Weekly competitor scan skipped (Wednesday; Sunday only).

## What's already strong
Shipping tiers, delivery and returns agree across three pages. All 81 live pages return 200. All six AI crawlers get 200. FAQPage, WebSite, Product (shippingDetails and hasMerchantReturnPolicy on all 43 product pages checked), and Person schema are present. No raw phone digits in visible text. The two Wix colour-pencil redirects are already committed locally.

## Changes since yesterday (vs citability-2026-11-10.md)
- Site: no change live (d48b831). Local main unchanged (a664936).
- Lock: stale .git/HEAD.lock removed (was blocking commits); leftover test file in growth/ removed.
- Diwali (8 Nov) has passed: the Diwali waste guide in the unpushed commit now publishes late, so its push is a decision, not a routine push.
- Christmas guide refresh now due in 2 days (was 3); Children's Day 3 days (was 4).
- Live redirect check: /shop/seed-colour-pencils-set-of-2-boxes/ and /shop/colour-pencils-set-of-2-boxes/ still 404 live; fixed in a664936 (unpushed).
- Live FAQ, policy and Terms now print GSTIN 27BSBPK1519C1Z8 (new since yesterday's report, which did not record it): owner to confirm.
- Proposed edits P1–P4 added (not applied).

## Next-action recommendation
1. Owner: decide international shipping (escalation 1) and approve P4 for /faq/ and llms.txt. This is the only High on the live site.
2. Owner: review 250be5b (Diwali waste guide, post-Diwali timing) and push both commits together in one deploy, after Christmas copy is decided so the Christmas edits can ride the same push.
3. Owner or authority-engine: approve P1–P3 before 13 Nov, and an owner-approved expansion of the zero-waste birthday guide before 14 Nov. Then set up MX for the published email address.

Audit complete. Reply with which report-only items to fix.
