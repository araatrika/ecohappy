# Site audit: 25 Nov 2026

Run: Wed 25 Nov 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited, committed or pushed. No keys, passwords or tokens were read or entered.

Side effect: the checkout probe created one more unpaid live Razorpay order, order_U4TR08AaPG828J (₹299, ₹199 book plus ₹100 shipping). This is the seventh day running. Owner: cancel or ignore the audit orders in the Razorpay dashboard, and decide whether the daily checkout probe should keep running (see High 5).

Method: all 82 sitemap URLs were fetched from the live site and timed, and the HTML was checked in a cloud copy. The redirect file (124 lines) was tested live. Robots, llms.txt, AI crawler user agents, www redirect, 404 page, checkout script and the verify-payment check were probed directly. DNS (MX, TXT, DMARC) was read through Google DNS. The health script was run against the live site with --skip-payments, so it did not create a second order. Git was read on the Mac (read-only). The Mac's home disk is still full, so no local build was run.

## Summary

The site is up and fast: all 82 sitemap pages return 200 (slowest 2.9 s on /shop/for-artists/, most under 0.6 s), checkout works, and the AI crawlers get 200. Today's count is 0 Critical, 5 High (all carried from yesterday) and about 10 Medium groups. Two things changed live since yesterday: the four old colour-pencil links now redirect instead of returning 404, and the sitemap lists 82 pages instead of 81, even though git shows no new push. The owner should check the Netlify deploy history.

## Critical (0)

None. Checkout works: create-order returned 200 with the live key ID and the right amount (₹199 plus ₹100 shipping). verify-payment rejected an invalid signature with 400. The Razorpay checkout script loads with 200. The published contact address (contact@happypencils.in) is on happypencils.in, which has working Zoho mail records, so nothing bounces. The health script's critical list is a false alarm from its out-of-date paths (see Low 6).

## High (5)

1. **Finished work is still not pushed (carried, 8 commits).** Local main is 8 commits ahead of origin/main (d48b831, 26 Oct). The unpushed batch includes the Diwali waste guide, the Black Friday returns guide, the Christmas and Children's Day updates and the Diwali recycled-claim fix. The live site now serves the four old colour-pencil redirects, which are in that batch, so something may have been deployed since yesterday. Fix: check the Netlify deploy log to see what is live. If the batch is still waiting, push it once today under the once-a-day rule. Who: owner.

2. **"Ships within 7 days" contradicts the 2 to 3 working day dispatch policy (carried).** /shop/paddy-toran/ says "ships within 7 days" in the intro and FAQ, and "usually dispatched within 7 working days" in another answer. Its schema says InStock. The same line appears on the seed Rakhi range, plantable kites, plantable tricolour flags, the Diwali hamper, the Maharashtra flower-ban blog, the all-products list and the festive corporate gifting page. Fix: the owner confirms each product's real dispatch time. If the item is made to order, the page says so and the schema becomes MadeToOrder. If it ships from stock, the copy changes to 2 to 3 working days. Who: owner decides, Claude edits.

3. **Impact Calculator figures have no ledger row (carried).** /impact-calculator/ and the home teaser show per-unit factors such as "~2.5 kg CO2e per kg of plastic avoided", "~1.0 kg CO2e/kg for virgin paper" and "~10 g plastic per pen". They come from named third-party factors, so they are sourced, not invented. But growth/impact-ledger.md still has only the team-size row, and the site rule requires a ledger row for every number on the site. Fix: the owner either accepts the calculator as a labelled third-party exception and records that decision in the ledger, or adds one row per factor with its source. Who: owner decides, Claude edits.

4. **Plaintext Razorpay key file sits in the synced Documents folder (carried).** The file rzp-key.csv is still in the Araatrika folder, which iCloud syncs. It is not in the website repo, so it does not deploy. It was not opened by this run. Fix: the owner checks the file, moves it out of the synced folder or deletes it, and rotates the Razorpay key if it was ever shared or synced beyond this Mac. Who: owner.

5. **The daily checkout probe creates live unpaid orders (carried, 7 this week).** Each audit run creates one unpaid order on the live Razorpay account (today order_U4TR08AaPG828J). These are not charges, but they clutter the dashboard and count as live activity. Fix: the owner cancels or ignores the audit orders and decides whether the probe should keep running. Claude can switch it to an invalid body, which checks the function without creating an order. Who: owner decides, Claude edits the probe.

## Medium (about 10 groups)

1. **Old colour-pencil URL returns 404 (new).** /shop/mandala-books-with-colour-pencils/ returns 404 live and is not in public/_redirects. Fix: add a 301 to /shop/mandala-book/ in the unpushed batch. Who: Claude, after owner OK to push.

2. **ecohappy.in has no mail records (carried).** Google DNS shows no MX record for ecohappy.in, and no SPF or DMARC (only a Google site-verification TXT record). The published addresses work because they are on happypencils.in. Any address on ecohappy.in would bounce today. Fix: the owner sets up mail for ecohappy.in (MX, SPF and DMARC in Netlify DNS), then Claude switches the published address. Who: owner, then Claude.

3. **Contact address is on the old domain (carried).** contact@happypencils.in appears in 88 mailto links across the site. It works, but the brand site uses the old domain for mail. Who: owner, then Claude, after item 2.

4. **Diwali copy is out of date (carried).** Diwali has passed. The Diwali hamper at /shop/ecohappydiwalihamper/ is still sold as a Diwali offer (₹899, MadeToOrder, and its schema has no SKU). The blog /blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/ still reads as a pre-Diwali post. Fix: the owner decides whether the hamper stays on sale as a general hamper or is paused until next year, and Claude rewords the dated lines. Who: owner decides, Claude edits.

5. **Retired brand name in visible text on /customisation/ (carried).** The rating line reads "4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)", and two review quotes name Happy Pencils. Fix: change the framing lines to "Eco Happy", and decide whether quoted reviews stay as written. Who: owner OK, then Claude.

6. **Shipping copy on about 40 product pages (carried).** Many product pages say "+ ₹100 shipping". The tiers are ₹100 up to ₹1,000, ₹150 up to ₹1,500, and free above ₹1,500, so the copy is right only for lower-priced items. Fix: the owner confirms the tiers, and Claude aligns the copy so each page shows the correct tier. Who: owner confirms, Claude edits.

7. **"Free shipping" badge is unconditional on one page (carried).** /shop/upcycled-bedsheet/ shows "Free shipping" next to ₹1,599. That is true at this price, but the wording is unconditional. Fix: say "Free shipping on orders above ₹1,500". Who: Claude, after owner OK.

8. **Named clients on the live site (carried).** The homepage partner strip shows Six Senses, Marriott and Infosys, and /about/ uses a Marriott Bonvoy photo. The source and written permission are not recorded. Fix: record the source and written OK for each name, or remove the logos. Who: owner.

9. **IndexNow key file missing (carried).** /indexnow.txt returns 404, so new content is not pushed to Bing, which feeds ChatGPT search. Fix: Claude adds the key file. Who: Claude.

10. **Product photos and answer blocks (carried, not re-measured today).** Eleven products have fewer than three photos, nine main photos are under Google Shopping's 800 px minimum, about 40 product answer blocks are under 40 words, and about 17 products have only one FAQ. Fix: the owner shoots or re-exports the photos, and Claude drafts the answers from facts already on each page for the owner to approve. Who: owner, Claude.

11. **Green-claim wording still loose (carried).** "Eco-friendly" and "sustainable" are used on their own in many guides and in the About and Customisation copy, without a named material or number. Fix: Claude rewrites once the owner agrees the wording, naming the material or number in each sentence. Who: owner, Claude.

12. **Thin pages (new count).** These live pages have fewer than 400 words: /shop/for-artists/ (171), /shop/ (276), /shop/client-gift-hampers/ (259), /gifting/seasonal/ (342), /contact/ (362) and /events/ (386). Most are category or contact pages, so this is a low-value gap rather than an error. Fix: the owner decides whether any need more text. Who: owner decides.

13. **Mac home disk is full (carried).** The Mac's home disk shows 0 bytes free. Local builds fail, which is why audits run on a cloud copy. Fix: the owner frees space on the Mac (the largest items are the old zip archives and duplicate files in the Araatrika folder). Who: owner.

## Low (about 6 groups)

1. Titles of 61 to 65 characters on about 10 pages (carried). Fix: Claude shortens them after the push.
2. Open Graph image tags have no width, height or alt (deliberate, known). Fix: Claude adds them when an image-size step is added.
3. Three pages still use the Wix-era phrase "make a conscious choice": /shop/seed-pens-100-bulk/, /shop/seed-pens-set-of-10/ and /shop/upcycled-diary-a5/. Fix: Claude rewords on approval.
4. Decorative images use empty alt text on some pages (carried). Empty alt is correct for decorative images, so this is informational only. No live image is missing an alt attribute.
5. The old /sale link redirects to /shop/?sale=1, which returns 200. The health script flagged it because it expects no query string. Informational only.
6. Script false alarms (not site faults): the health script probes /products/, /api/ and /workshops/ paths, which are not the live URLs. It therefore reports 10 critical and 2 high errors that do not exist on the site. Fix: Claude updates the script's product and payment paths.

## Fixed since the last report (24 Nov)

- The four old colour-pencil URLs (/shop/colour-pencils-set-of-2-boxes/ and /shop/seed-colour-pencils-set-of-2-boxes/, with and without trailing slash) now return 301 instead of 404. Yesterday's report said they returned 404. Check the Netlify deploy log to confirm what changed.
- No new Critical items. The redirect file itself is unchanged since yesterday.

## What's healthy

- Up and fast: 82 of 82 sitemap pages return 200. Typical load is about 0.4 s, and the slowest page is 2.9 s. The homepage responds in 0.2 s. The branded 404 page works.
- Domain: www.ecohappy.in redirects to ecohappy.in in one 301 hop.
- Redirects: all rules tested in the health run resolve in one hop or less. No redirect target points at a retired product. The retired desk-calendar-2024 and mandala-book variants all 301 to live products.
- Checkout: create-order returns 200 with correct pricing. verify-payment rejects an invalid signature with 400. checkout.js loads with 200.
- AI search: robots.txt allows all crawlers and names the sitemap. /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. llms.txt returns 200.
- SEO basics: every live page has a title in range, a description in range, one H1 and a canonical tag. No live page is noindexed. Retired products are out of the sitemap.
- Structured data: all 43 Product blocks I checked carry shippingDetails and hasMerchantReturnPolicy, and the schema prices match the visible prices. Availability matches the visible stock status.
- Policy facts: the Shipping & Returns page and the FAQ agree on the 2 to 3 working day dispatch, 5 to 7 business day delivery, the ₹100, ₹150 and free-above-₹1,500 tiers, and the no-refund-except-defect policy. No live page mentions cash on delivery.
- Visible text: no em dashes, no raw phone digits in visible text, and no discontinued colour pencils offered for sale. The WhatsApp link uses the same number throughout.
- Internal links: no broken internal links found across the 82 pages.
- Images: the logo, default Open Graph image, home hero and favicon all return 200.
- Deploy: local main is 8 commits ahead of origin/main, and one stray untracked file ("tsconfig 2.json") sits in the repo.

## Checks skipped or limited

- The Mac's home disk is full, so no local build ran and the citability script was not run.
- Product answer-block word counts and photo sizes were not re-measured today. Yesterday's numbers stand.
- The full question-bank re-score was not run. The last known status stands.
- The HTTPS expiry date could not be verified from the cloud, because the proxy substitutes its own certificate.
- Mail was checked by DNS only. No test message was sent to contact@happypencils.in.

## Top 3 actions for today

1. Owner: check the Netlify deploy log to see what changed live since yesterday, then push the 8 waiting commits once today under the once-a-day rule. This puts the Black Friday and Diwali guides, the Christmas and Children's Day updates, and the redirects live.
2. Owner: decide the real dispatch time for Paddy Toran and the other "within 7 days" products, so the copy and the InStock schema match. Also decide whether the checkout probe should keep creating unpaid orders, and cancel the audit orders in Razorpay.
3. Owner: check rzp-key.csv in the synced Araatrika folder (move or delete it, and rotate the key if it was ever shared), and free space on the Mac so local builds work again.
