# Site audit: 24 Nov 2026

Run: Tue 24 Nov 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited, committed or pushed. No keys, passwords or tokens were read or entered.

Side effect: the checkout probe created one more unpaid live Razorpay order, order_U3qvsqWIqTWcFQ (₹299, ₹199 book plus ₹100 shipping). This is the sixth day running. Owner: cancel or ignore the audit orders in the Razorpay dashboard, and decide whether the daily checkout probe should keep running.

Method: all 81 sitemap URLs were fetched from the live site and timed. The Mac's home disk is still full (the mirror could not be written there), so the mirror was kept in the cloud sandbox. The citability script was run in Mode B against that mirror. The health script was run against the live site, and its checkout probe was then re-run by hand with the correct paths. The redirect file (108 rules) was tested live. Schema, copy and policy checks were run directly on the mirror. Git was read on the Mac (read-only).

## Summary

The site is up and fast: all 81 pages return 200 (slowest 0.63 s), checkout works, redirects pass, and the AI crawlers get 200. Today's count is 0 Critical, 5 High and about 9 Medium groups. Compared with yesterday there is one new local commit (the Black Friday returns guide, 9a8e402), so nothing has changed live since 26 Oct, and a new contradiction on the Paddy Toran page is now the most visible copy problem.

## Critical (0)

None. Checkout works: create-order returned 200 with the live key ID and the right amount (₹199 plus ₹100 shipping, ₹299 total). verify-payment rejected an invalid signature with 400, and the Razorpay checkout script loads with 200. The published contact address (contact@happypencils.in, on the happypencils.in domain) has working mail records (Zoho MX), so nothing bounces. The health script's "12 critical" count came from its wrong default checkout paths (/api/...) and old /products/ probes, so it is a script false alarm, not a site fault.

## High (5)

1. **Finished work is not live (carried, now 8 commits).** Live and GitHub main are both d48b831 (26 Oct). Local main is 8 commits ahead. Not live yet: the Diwali waste guide (83818b2), the Black Friday returns guide (9a8e402), the zero-waste birthday guide expansion, the Christmas refresh, the Children's Day wording, the Diwali recycled-claim fix, and the four old colour-pencil redirects. The four old colour-pencil URLs (/shop/colour-pencils-set-of-2-boxes/ and /shop/seed-colour-pencils-set-of-2-boxes/, with and without trailing slash) still return 404 live. The Mac's git cannot push from automation ("could not read Username for github.com"), so every push is manual. Fix: the owner reviews the batch and pushes once, under the once-a-day deploy rule. Who: owner.

2. **"Ships within 7 days" contradicts the 2 to 3 working day dispatch policy (carried, now 13 pages, one self-contradictory).** The Paddy Toran page (/shop/paddy-toran/) says "ships within 7 days" in the intro, "Within 7 days of your order" in the FAQ, and "usually dispatched within 7 working days" in another answer. Its schema says InStock. The same line appears on the seed Rakhi range (sunflower, pumpkin, lady finger, spinach and bitter gourd, evil eye band, festive kit), plantable kites, plantable tricolour flags, the Diwali hamper, the Maharashtra flower-ban blog, the all-products list and the festive corporate gifting page. The Pawfect calendar blurb also says it, but that product is marked MadeToOrder, so it may be correct. Fix: the owner confirms each product's real dispatch time. If an item is made to order, the page says so and the schema becomes MadeToOrder. If it ships from stock, the copy changes to 2 to 3 working days. Who: owner decides, Claude edits.

3. **Impact Calculator figures have no ledger row (carried).** /impact-calculator/ and the home teaser show per-unit factors such as "~2.5 kg CO2e per kg of plastic avoided", "~1.0 kg CO2e/kg for virgin paper" and "~10 g plastic per pen". They come from named third-party emission factors, so they are sourced, not invented. But growth/impact-ledger.md still has only the team-size row. The site's own rule requires a ledger row for every number on the site. Fix: the owner either accepts the calculator as a labelled third-party exception and records that decision in the ledger, or adds one ledger row per factor with its source. Who: owner decides, Claude edits.

4. **Plaintext Razorpay key file sits in the synced Documents folder (carried).** The file rzp-key.csv is still in the Araatrika folder, which iCloud syncs. It is not in the website repo, so it does not deploy. It was not opened by this run. Fix: the owner checks the file, moves it out of the synced folder or deletes it, and rotates the Razorpay key if it was ever shared or synced beyond this Mac. Who: owner.

5. **Daily checkout probe creates live unpaid orders (carried).** Each audit run creates one unpaid order on the live Razorpay account (today order_U3qvsqWIqTWcFQ, six in total this week). These are not charges, but they clutter the dashboard and count as live activity. Fix: the owner decides whether the probe should keep running. Claude can switch it to an invalid body, which checks the function without creating an order. Who: owner decides, Claude edits the probe.

## Medium (about 9 groups)

1. **Diwali copy is out of date (carried).** Diwali (8 Nov) has passed. The Diwali hamper at /shop/ecohappydiwalihamper/ is still sold as a Diwali offer (₹899, MadeToOrder, and its schema has no SKU). The blog /blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/ still reads as a pre-Diwali post. The Children's Day guide (14 Nov) is past its date. Fix: the owner decides whether the hamper stays on sale as a general hamper or is paused until next year, and Claude rewords the dated lines. Who: owner decides, Claude edits.

2. **Retired brand name in visible text on /customisation/ (carried).** The rating line reads "4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)", and the page also says "Happy Pencils have built something genuine" and "Happy Pencils (Araatrika)". Fix: change these to "Eco Happy". Who: owner OK, then Claude.

3. **Contact address is on the old domain (new framing, not broken).** The live site shows contact@happypencils.in in 87 mailto links across the site. It works today, but the brand site uses the old domain for mail. The ecohappy.in domain itself has no MX, SPF or DMARC records (only a Google site-verification TXT record). Fix: the owner sets up mail for ecohappy.in (MX, SPF and DMARC in Netlify DNS), then Claude switches the address. Who: owner, then Claude.

4. **Shipping copy on about 40 product pages (carried).** Many product pages say "+ ₹100 shipping". The tiers are ₹100 up to ₹1,000, ₹150 up to ₹1,500, and free above ₹1,500, so the copy is right only for lower-priced items. Fix: the owner confirms the tiers, and Claude aligns the copy so each page shows the correct tier. Who: owner confirms, Claude edits.

5. **"Free shipping" badge is unconditional on one page (carried).** /shop/upcycled-bedsheet/ shows "Free shipping · delivery in 5-7 business days across India" next to ₹1,599. That is true at this price, but the wording is unconditional. Fix: say "Free shipping on orders above ₹1,500". Who: Claude, after owner OK.

6. **Named clients on the live site (carried).** The homepage partner strip shows Six Senses, Marriott and Infosys, /about/ uses a Marriott Bonvoy photo, and a luxury resorts guide names Six Senses. The owner said "keep as written" on 18 Oct, but the source and permission are not recorded. Fix: record the source and written OK for each name, or remove the logos. Who: owner.

7. **IndexNow key file missing (carried).** /indexnow.txt returns 404, so new content is not pushed to Bing, which feeds ChatGPT search. Fix: Claude adds the key file. Who: Claude.

8. **Image alt text and heading order (carried).** The decorative images on the home page, /about/ and /events/ have empty alt text, and about ten listing pages skip from H1 to H3. Fix: the owner confirms the alt text, then Claude fixes the heading order. Who: owner, Claude.

9. **Product photos and answer blocks (carried).** Eleven products have fewer than three photos. Nine main photos are under Google Shopping's 800 px minimum. About 40 product answer blocks are under 40 words, and about 17 products have only one FAQ. Fix: the owner shoots or re-exports the photos, and Claude drafts the answers from facts already on each page for the owner to approve. Who: owner, Claude.

10. **Green-claim wording still loose (carried).** "Eco-friendly" and "sustainable" are used on their own in many guides and in the About and Customisation copy, without a named material or number. The "Diwali gifts: why eco-friendly matters" guide uses "Eco-Friendly" eleven times. Fix: Claude rewrites once the owner agrees the wording, naming the material or number in each sentence. Who: owner, Claude.

11. **Mac home disk is full (carried).** Local builds and some growth-folder writes fail, which is why every audit runs on a cloud mirror. Fix: the owner frees space on the Mac (the largest items are the old zip archives and duplicate files in the Araatrika folder). Who: owner.

## Low (about 6 groups)

1. Titles of 61 to 65 characters on 10 pages (the live copy is a little longer than the repo build). Fix: Claude shortens them after the push.
2. Open Graph image tags have no width, height or alt (deliberate, known). Fix: Claude adds them when an image-size step is added.
3. Three pages still use the Wix-era phrase "make a conscious choice": /shop/seed-pens-100-bulk/, /shop/seed-pens-set-of-10/ and /shop/upcycled-diary-a5/. Fix: Claude rewords on approval.
4. /admin/ returns 200 publicly (the Decap login). It is noindexed and login-gated, so this is informational only.
5. Two em dashes remain inside the Impact Calculator's script data (not visible text). Fix: Claude removes them.
6. Script false alarms (not site faults): the citability script reports "product page without Product schema" on six category pages (/shop/client-gift-hampers/, /shop/corporate-bulk-and-branding/, /shop/employee-welcome-kits/, /shop/everyday-desk-essentials/, /shop/festive-corporate-gifting/ and /shop/for-artists/); these are category pages and correctly have no Product schema. It also reports robots.txt and sitemap "missing from dist/" and "no content collection", because the cloud mirror does not include them and the package cannot be read from the cloud. The health script reports 12 critical from wrong probe paths (/products/..., /api/...), and flags /workshops/ and /learn/ as errors although /learn/ redirects correctly and /workshops/ is not a live page. Fix: Claude updates both scripts.

## Fixed since the last report (23 Nov)

Nothing has changed live. Locally, one new commit (9a8e402) adds the Black Friday returns guide and fixes a tsconfig resolver issue. It is not pushed.

## What's healthy

- Up and fast: 81 of 81 sitemap pages return 200, slowest 0.63 s. The branded 404 page works.
- Domain: www.ecohappy.in → ecohappy.in in one 301 hop. HTTPS serves on every request.
- Redirects: all 108 rules were tested live. Every testable rule resolves in one hop or less, and no target points at a retired product. The only failures are the four colour-pencil URLs (High 1).
- Checkout: create-order returns 200 with correct pricing and the live key. verify-payment rejects an invalid signature with 400. checkout.js loads with 200.
- AI search: robots.txt allows all crawlers and names the sitemap. /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. llms.txt returns 200 and does not mention discontinued products.
- SEO basics: every page has a title (apart from the 10 long ones), a description in range, one H1 and a canonical tag. No accidental noindex on live pages. Retired products are out of the sitemap.
- Structured data: 43 of 43 Product blocks carry shippingDetails and hasMerchantReturnPolicy. All 43 schema prices match the visible prices. The Diwali hamper's missing SKU is the only field gap (Medium 1).
- Contact: the published address works (happypencils.in Zoho MX). The WhatsApp link is the same number on all 185 wa.me links, and no visible text shows raw phone digits.
- Images: the logo, the default Open Graph image, the home hero, favicon and apple-touch icon all return 200.
- Policy facts: the Shipping & Returns page carries the 2 to 3 working day dispatch line, 5 to 7 business day delivery, and the no-refund-except-defect policy. The FAQ matches. No live page mentions cash on delivery.
- Visible text: no em dashes, and no discontinued colour pencils offered for sale (the pages say "we no longer sell colour pencils").
- Deploy freshness: live matches origin (d48b831). Local main is 8 commits ahead and nothing is uncommitted except one stray "tsconfig 2.json" file.

## Checks skipped or limited

- The Mac's home disk is full, so no local build was run and the mirror was kept in the cloud.
- The Mode A content-collection checks (word counts, answer blocks in the source) were not run, because the package is not readable from the cloud this run.
- The full question-bank re-score was not run. The last known status (22 Nov, carried) still stands.
- The HTTPS expiry date could not be verified from the cloud (the proxy substitutes its own certificate).
- The mailbox at contact@happypencils.in was checked by DNS only, not by sending a test message.

## Top 3 actions for today

1. Owner: review the eight waiting commits and push them once under the once-a-day deploy rule. This puts the Black Friday and Diwali guides, the Christmas and Children's Day updates and the four colour-pencil redirects live.
2. Owner: decide the real dispatch time for Paddy Toran and the other "within 7 days" products, so the copy and the InStock schema can be made to match. Also check rzp-key.csv in the synced Araatrika folder (move or delete it, and rotate the key if it was ever shared), and cancel or ignore the unpaid audit orders in Razorpay.
3. Owner: decide what to do with the Diwali hamper now that the date has passed, and free space on the Mac so local builds work again.
