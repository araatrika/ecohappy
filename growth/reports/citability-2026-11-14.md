# Citability Audit: 2026-11-14

## Summary
Mode A ran on the Mac content repo (local main, 6 commits ahead of origin) and found 0 Critical, 0 High, 57 Medium, 76 Low. Mode B ran on a cloud mirror of the 81 live sitemap URLs (all 200), because the Mac volume has about 8 MB free and no local build was possible. Live = origin/main = d48b831. Six local commits are unpushed and need the owner to push today, since Children's Day (14 Nov) is today and the Christmas refresh was due 13 Nov.

## Escalations
1. **Push needed today (time-sensitive).** Six commits are waiting: 250be5b (Diwali waste guide), a664936 and 69a6c61 (audit fixes, including the Wix colour-pencil 301s), d5186e3 (expanded zero-waste birthday guide for Children's Day, refreshed Christmas guide), efaab7a and df89d15 (copy fixes). Push command: `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. Push dry-run from this run: no GitHub credentials, so no scheduled run can push. Before pushing, the owner should confirm the Diwali waste guide is wanted now that Diwali (8 Nov) has passed.
2. **Git identity.** Commit 69a6c61 carries a personal email address as its author. The owner decides whether to rewrite it before pushing. Not changed here.
3. **Razorpay key file in the synced folder.** A file named rzp-key.csv sits in ~/Documents/Araatrika/ (outside the repo). It was not opened. Move it out of the synced folder or delete it, because a key file in a cloud-synced folder is a credentials exposure.
4. **Owner facts needed:** cash on delivery (missing everywhere); Diwali last-order date (for the 2027 seasonal page); the Six Senses sentence on the luxury-resorts guide; the Pawfect calendar paper line; safety wording in the seed-pencil and Children's Day FAQs; GSTIN 27BSBPK1519C1Z8 confirmation (it now prints on /faq/, /shipping-and-returns/ and /terms/).
5. **Mail domain (Medium, Critical once an ecohappy.in address is published).** dns.google returns no MX record for ecohappy.in, and no SPF or DMARC was found. Only contact@happypencils.in is published, so mail works today.
6. **International shipping wording (Medium).** The FAQ says Eco Happy has sent orders abroad and prices them by destination and weight, which matches the owner's 18 Oct answer. The Shipping & Returns page does not mention international shipping at all. The owner should decide whether that page should state the international terms.

## Auto-fixed this run
None. No commits were made, and the audit found no mechanical fixes that were safe to apply without owner wording decisions. The earlier lock files are gone, and nothing is blocking git.

## Critical (0) / High (0 on the repo; 1 false positive on live) / Medium (57 on repo, plus live Mode B) / Low (76 on repo, plus live Mode B)
- **[Medium]** Diwali hamper /shop/ecohappydiwalihamper/: no SKU, one image, descriptions under target. Owner assigns SKU, photos and copy. Sprint 0 / 2F / 2G
- **[Medium]** Products under the 800 px Shopping bar or with 1 to 2 images (mandala books, seed-rakhi variants, customised seed pencils 50, paddy toran, plantable kites, upcycled cloth bags, recycled notebooks). Owner photography list. 2F
- **[Medium]** Guides under 400 words or with no stat: kites, zero-waste birthday gifts, luxury resorts, carbon footprint, labels post, sustainable-gifts post, corporate trends 2025, Ecomark. 3A
- **[Medium, green claims]** Unsubstantiated sentences on the sustainable-gifts, greenwashing, labels and carbon posts, the Six Senses line, one FAQ sentence and one Terms line ("natural events"). Editorial rewrite needs owner approval. 3A
- **[Medium]** Empty alt text on the home, about and events images (live). Wording needs owner approval. 2F
- **[Medium]** No MX, SPF or DMARC for ecohappy.in. 3E
- **[Medium]** BreadcrumbList missing on the category pages (/shop/client-gift-hampers/, /shop/corporate-bulk-and-branding/, /shop/employee-welcome-kits/, /shop/everyday-desk-essentials/, /shop/festive-corporate-gifting/, /shop/for-artists/). 2E
- **[High, false positive]** Mode B flagged the six category pages above as "product page without Product schema". They are collection pages (titles and CollectionPage markup), not products. Fix the audit script to exclude /shop/<category>/ pages. Product pages checked live (for example /shop/travel-kit/) carry Product offers with price 440, InStock, shippingDetails and hasMerchantReturnPolicy.
- **[Low]** og:image width, height and alt sitewide (deliberately left, owner item 7). Descriptions outside the 150 to 300 word target on about 20 products. 1 to 2 FAQs on many products. Wix-era phrasing in several posts.

Note: Mode B also reported a Critical "no redirects file" and a High "site.json missing". Both are artifacts of the cloud run (the sandbox had no repo). Live redirects were checked directly instead: /shop/mandala-books-set-with-colour-pencils/ 301s to /shop/mandala-book/, /shop/beginners-mandala-book-with-colour-pencils/ 301s to /shop/mandala-book/, /gifting/bulk-and-custom/ 301s to /gifting/corporate/, and /shop/mandala-book/ returns 200.

## Fact consistency (canonical fact to pages)
- Shipping tiers (Rs 100 up to Rs 1,000; Rs 150 for Rs 1,000 to 1,500; free above Rs 1,500): /faq/ and /shipping-and-returns/ AGREE with src/data/site.json.
- Delivery (dispatch 2 to 3 working days; 5 to 7 business days within India): AGREE across /faq/ and /shipping-and-returns/.
- Returns (no refunds or exchanges on sold items; defects go to support): AGREE across /faq/, /shipping-and-returns/ and /terms/.
- International shipping: /faq/ states the destination-priced answer; /shipping-and-returns/ is silent. Owner fact needed for consistency (see escalation 6).
- Cash on delivery: MISSING everywhere. Owner fact needed.
- Contact: WhatsApp links all use one number (237 wa.me links, one number). No raw phone digits in visible text on the 81 live pages; the digits appear only in JSON-LD telephone fields and wa.me hrefs, which are allowed.

## Question coverage
Not fully re-scored today. The live site is unchanged since the 11 Nov run, so the mapping in growth/question-bank.md stands: "Do you ship outside India?" is now consistent with the owner's decision, while cash on delivery remains unanswered and the Diwali order-by question is out of season.

## Bot reachability and llms.txt
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all receive 200 on /faq/. robots.txt allows all and points to sitemap-index.xml. FAQPage JSON-LD is present on /faq/. llms.txt returns 200.

## Deploy and git probes
- Live: sitemap-index.xml points to sitemap-0.xml with 81 URLs, all 200 in the sandbox mirror. Live matches origin/main d48b831.
- Git: local main is 6 ahead of origin and 0 behind. No index.lock or HEAD.lock. Push dry-run: no credentials (escalated).
- Deploy freshness: pipeline OK (live = origin). Local-only commits are unpublished work, not a stale deploy.

## Citability scorecard, products (summary)
Product answer blocks, FAQs and schema are in place on the live products sampled. Gaps are the same as yesterday: image count and the 800 px bar, the Diwali hamper (no SKU or FAQs), descriptions below target, and products with 1 to 2 FAQs.

## Citability scorecard, guides (summary)
| Guide | Issue | Verdict |
|---|---|---|
| zero-waste-birthday-gifts | expanded in d5186e3 (local), live after push | Push before 14 Nov |
| 5-personalized-gifting-ideas-for-this-christmas | refreshed in d5186e3 (local), overdue 13 Nov | Push today |
| plantable-kites-soaring-high | about 205 words, no stat | Thin (Sankranti 14 Jan) |
| sustainable-stationery-for-luxury-resorts | 120 words, Six Senses claim | Owner confirm |
| what-are-sustainable-gifts | about 740 words, unsubstantiated green sentences | Editorial rewrite |
| embracing-sustainability (corporate trends 2025) | 342 words, no stat | Thin |

## Redirect coverage
Mode A: 108 redirect lines cover all 47 products, 20 guides and 14 pages; no chains found. Live probes passed (see Summary).

## Content-queue additions
Seasonal windows still open: Children's Day (14 Nov, today; expansion is in unpushed d5186e3), Christmas refresh (13 Nov, overdue; in unpushed d5186e3), Sankranti (14 Jan 2027; enters the 6-week look-ahead on 3 Dec; kites guide still thin), Republic Day (26 Jan 2027; tricolour flags). No new rows added today beyond these existing ones.

## Changes since yesterday (vs citability-2026-11-11)
- Live: unchanged (d48b831, 81 URLs).
- Local main: 6 ahead (was 2). New since yesterday: 69a6c61 (was already in the 11 Nov run, now confirmed), d5186e3, efaab7a, df89d15.
- International shipping: the FAQ wording now matches the owner's 18 Oct decision. The 11 Nov run's High finding no longer applies as a contradiction. It remains a Medium decision about the Shipping & Returns page.
- Mode B: new false positive identified (category pages flagged as products). Script should be fixed.
- Device disk: about 8 MB free, so no local build. Sandbox audit used instead.
- Phone digits: none in live visible text (the 11 Nov Medium is closed on the live site).

## Next-action recommendation
1. Owner: push the six local commits today (Children's Day is today; Christmas refresh overdue). Confirm the Diwali guide first.
2. Owner: answer cash-on-delivery and the Shipping & Returns international line, then add them to the FAQ and policy copy.
3. Owner: move rzp-key.csv out of the synced folder, and decide on the 69a6c61 author identity before pushing.

Audit complete. Reply with which report-only items to fix.
