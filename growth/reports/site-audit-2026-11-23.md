# Site audit: 23 Nov 2026

Run: Mon 23 Nov 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited or committed. No keys, passwords or tokens were read or entered.

Side effect: the checkout probe created one more unpaid live Razorpay order, order_U3gANGFprOm635 (₹299, ₹199 book plus ₹100 shipping). This is the fifth day running (21 Nov: order_U2jry6I4bM9DCp; 22 Nov: order_U3AlKTuP2sH5fD). Owner: cancel or ignore the audit orders in the Razorpay dashboard, and decide whether the daily checkout probe should keep running.

Method: all 81 sitemap URLs were fetched from the live site and timed. The mirror was kept in the cloud sandbox, because the Mac's home disk is still full (0 bytes free). The citability script was run in Mode B against that mirror, and the structured data, SEO, price, policy and AI-bot checks were run directly on the mirror. Git was read on the Mac (read-only). A full local build was not run. The Mode A content-collection checks were not run, since the package is not readable from the cloud.

## Summary

The site is up and fast: all 81 pages return 200 (slowest 0.53 s in this run), checkout and signature checks behave correctly, and the AI crawlers get 200. Today's count is 0 Critical, 6 High, about 9 Medium and about 6 Low items, essentially unchanged from yesterday. Nothing has changed live since 26 Oct, seven finished commits are still waiting to be pushed, and the Diwali pages are now out of date.

## Critical (0)

None. Checkout works: create-order returned 200 with a live key ID and correct pricing (₹199 + ₹100 shipping), verify-payment rejected an invalid signature with 400, and the Razorpay checkout script loads with 200. The published contact address (contact@happypencils.in) has a working mail server (Zoho), and no live page shows hi@ecohappy.in, so nothing bounces today.

## High (6)

1. **Finished work is not live (carried).** Live and GitHub main are both d48b831 (26 Oct). Seven commits wait on the Mac, the oldest from 10 Nov (250be5b, the Diwali waste guide), with 83818b2 the newest. Not live yet: the Diwali waste guide, the zero-waste birthday guide expansion, the Christmas refresh, the Children's Day wording, and the four old colour-pencil redirects (the URLs /shop/colour-pencils-set-of-2-boxes/ and /shop/seed-colour-pencils-set-of-2-boxes/ still return 404 live). Automation cannot push: a dry-run push fails with "could not read Username for github.com", so every push is manual. Fix: the owner reviews the batch and pushes once, under the once-a-day deploy rule. Who: owner.

2. **"Ships within 7 days" against the 2 to 3 working day policy (carried, now wider).** The live wording is on /shop/paddy-toran/ (body, bullets and FAQ "Within 7 days of your order"), where the product is marked InStock. The same "within 7 days" line also appears on the seed Rakhi range (sunflower, pumpkin, lady finger, spinach and bitter gourd, evil eye band, festive kit), plantable kites, plantable tricolour flags, the Diwali hamper and /shop/festive-corporate-gifting/. The Paddy Toran schema says InStock. Fix: the owner confirms each product's real dispatch time. If an item is made to order, the page says so and the schema becomes MadeToOrder. If not, the copy changes to 2 to 3 working days. Who: owner decides, Claude edits.

3. **Impact numbers on the Impact Calculator have no ledger row (carried).** /impact-calculator/ and the home teaser show figures such as "~2.5 kg CO2e per kg of plastic avoided", "~1.0 kg CO2e/kg for virgin paper" and "~10 g plastic per pen". They come from named third-party emission factors, so they are sourced, not invented. But growth/impact-ledger.md still has only one real row (team size of 8). The site's own rule requires a ledger row for every number. Fix: the owner either accepts the calculator as a labelled third-party exception and records that decision in the ledger, or adds one ledger row per factor with its source. Who: owner decides, Claude edits.

4. **A plaintext Razorpay key file sits in the synced Documents folder.** The file rzp-key.csv (66 bytes, dated 11 Oct) is in the Araatrika folder, which iCloud syncs. It is not in the website repo, so it does not deploy. It was not opened by this run. Fix: the owner checks the file, moves it out of the synced folder or deletes it, and rotates the Razorpay key if it was ever shared or synced beyond this Mac. Who: owner.

5. **The Mac's home disk is full (0 bytes free).** This blocks local builds and some growth-folder writes. It is not a site fault, but it forces every audit onto a cloud mirror. Fix: the owner frees space on the Mac (the largest items are the old zip archives and the duplicate files.zip, ziv3AMYF and dist-check.zip in the Araatrika folder). Who: owner.

6. **Daily checkout probe creates live unpaid orders (new this week).** Each audit run creates one unpaid order on the live Razorpay account (today order_U3gANGFprOm635). These are not charges, but they clutter the dashboard and count as live activity. Fix: the owner decides whether the probe should keep running, and cancels or ignores the audit orders. Claude can switch the probe to an invalid body, which checks the function without creating an order. Who: owner decides, Claude edits the probe.

## Medium (about 9 groups)

1. **Diwali copy is out of date (carried).** Diwali (8 Nov) has passed. The Diwali hamper at /shop/ecohappydiwalihamper/ is still sold as a Diwali offer (₹899, MadeToOrder, and its schema has no SKU). The live blog /blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/ still says "before Diwali on Sunday, 8 November". The Children's Day guide (14 Nov) is also past its date. Fix: the owner decides whether the hamper stays on sale as a general hamper or is paused until next year, and Claude rewords the dated lines. Who: owner decides, Claude edits.

2. **The retired brand name appears in visible text on /customisation/ (carried).** The rating line reads "4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)", and the page also says "Happy Pencils have built something genuine" and "Happy Pencils (Araatrika)". Fix: change these to "Eco Happy". Who: owner OK, then Claude.

3. **Shipping copy on about 40 product pages (carried).** Many product pages say "+ ₹100 shipping". The tiers are ₹100 up to ₹1,000, ₹150 up to ₹1,500, and free above ₹1,500, so the copy is right only for lower-priced items. Fix: the owner confirms the tiers, and Claude aligns the copy so each page shows the correct tier. Who: owner confirms, Claude edits.

4. **"Free shipping" badge on a single product page (new, Low in severity).** /shop/upcycled-bedsheet/ shows "Free shipping · delivery in 5-7 business days across India" next to ₹1,599. That is true at this price, but the wording is unconditional. Fix: say "Free shipping on orders above ₹1,500". Who: Claude, after owner OK.

5. **Named clients on the live site (carried).** The homepage partner strip shows Six Senses, Marriott and Infosys, /about/ uses a Marriott Bonvoy photo, and the luxury resorts guide names Six Senses. The owner said "keep as written" on 18 Oct, but the source and permission are not recorded in knowledge.md, and display permission for the partner logos is still unconfirmed. Fix: record the source and written OK for each name, or remove the logos. Who: owner.

6. **No mail records for ecohappy.in (carried).** The DNS resolver shows no MX, SPF or DMARC for ecohappy.in. Only the Google site-verification TXT record exists. The published address works today, so this is Medium rather than Critical. Fix: set up mail for ecohappy.in, add MX, SPF and DMARC in Netlify DNS, then switch the published address. Who: owner. Claude can do the switch.

7. **The IndexNow key file is missing (carried).** /indexnow.txt returns 404, so new content is not pushed to Bing, which feeds ChatGPT search. Fix: Claude adds the key file. Who: Claude.

8. **Image alt text and heading order (carried).** The decorative images on the home page, /about/ and /events/ have empty alt text, and about ten listing pages skip from H1 to H3. Fix: the owner confirms the alt text, then Claude fixes the heading order. Who: owner, Claude.

9. **Product photos and answer blocks (carried).** Eleven products have fewer than three photos, including the Diwali hamper (one photo) and the seed Rakhi festive kit. Nine main photos are under Google Shopping's 800 px minimum. About 40 product answer blocks are under 40 words, and about 17 products have only one FAQ. Fix: the owner shoots or re-exports the photos, and Claude drafts the answers from facts already on each page for the owner to approve. Who: owner, Claude.

10. **Unsubstantiated green-claim wording remains (carried).** Examples: the Six Senses paragraph, "eco-friendly" and "sustainable" used on their own in several guides, and the FAQ line calling Eco Happy "a reseller of sustainability-branded products". Fix: Claude rewrites once the owner agrees the wording, naming the material or number in each sentence. Who: owner, Claude.

## Low (about 6 groups)

1. Titles of 61 to 65 characters on 10 pages (the live copy is a little longer than the repo build). Fix: Claude shortens them after the push.
2. The Open Graph image tags have no width, height or alt (deliberate, known). Fix: Claude adds them when an image-size step is added.
3. Three pages still use the Wix-era phrase "make a conscious choice": /shop/seed-pens-100-bulk/, /shop/seed-pens-set-of-10/ and /shop/upcycled-diary-a5/. Fix: Claude rewords on approval.
4. /admin/ returns 200 publicly (the Decap login). It is noindexed and login-gated, so this is informational only.
5. Two em dashes remain inside the Impact Calculator's script data (not visible text). Fix: Claude removes them.
6. Script false alarms (not site faults): the citability script reports "product page without Product schema" on seven category pages (/shop/for-artists/, /shop/client-gift-hampers/, /shop/corporate-bulk-and-branding/, /shop/employee-welcome-kits/, /shop/everyday-desk-essentials/, /shop/festive-corporate-gifting/ and /shop/all-products/). These are category pages and correctly have no Product schema. The health script also reports "12 critical" from wrong probe paths (/products/...), and flags /sale as wrong because it expects a 200, when the live 301 to /shop/?sale=1 is correct. Fix: Claude updates both scripts.

## Fixed since the last report (22 Nov)

Nothing has changed live since yesterday. The only edits were to the report files.

## What's healthy

- Up and fast: 81 of 81 sitemap pages return 200 in this run, slowest 0.53 s. The branded 404 page works (a missing URL returns 404 with the site's own page).
- Domain: www.ecohappy.in → ecohappy.in in one 301 hop. HTTPS serves on every request. The certificate expiry read from the cloud (23 Dec 2026) is unverified because the cloud proxy substitutes its own certificate. The Mac reading from 21 Nov showed 21 Dec, and Netlify auto-renews.
- Redirects: the sampled rules work. desk-calendar-2024 → desk-calendar-2026 is a single 301, /sale → /shop/?sale=1 is a single 301, and the old colour-pencil URLs are the known 404s waiting in the unpushed commit (High 1). No redirect points at a retired product.
- Checkout: create-order returns 200 with correct pricing and the live key; verify-payment rejects an invalid signature with 400; checkout.js loads with 200.
- AI search: robots.txt allows all crawlers and names the sitemap. /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. llms.txt returns 200 and does not mention discontinued products.
- SEO basics: every indexable page has a description in range, one H1 and a canonical tag, and there is no accidental noindex. Retired products are out of the sitemap.
- Structured data: 43 of 43 Product blocks carry shippingDetails and hasMerchantReturnPolicy, and the schema prices match the visible prices. The one schema gap is the Diwali hamper's missing SKU (Medium 1). The phone digits on pages sit inside JSON-LD, not visible text, and no visible text shows raw digits.
- Images: the logo, the default Open Graph image and the home hero all return 200. The favicon returns 200.
- Policy facts: shipping tiers, the 2 to 3 working day dispatch line and the 5 to 7 business day delivery line agree across the FAQ, the Shipping & Returns page and most product pages. No live page mentions cash on delivery.
- Deploy freshness: live matches origin (81 sitemap URLs, the same count as d48b831). Nothing is uncommitted, no git lock files are present, and local main is 7 commits ahead of origin.

## Checks skipped or limited

- The Mac's home disk is full, so no local build was run. The audit used a cloud mirror of the live site.
- The Mode A content-collection checks (word counts, stat density, answer blocks in the source) were not run, because the package is not readable from the cloud this run.
- The full question-bank re-score was not run. The last known status (22 Nov, carried) still stands.
- The full 98-line redirect table was not re-checked; only the lines named above were probed.
- The HTTPS expiry date could not be verified from the cloud.

## Top 3 actions for today

1. Owner: review the seven waiting commits and push them once under the once-a-day deploy rule. This puts the Diwali waste guide, the Children's Day and Christmas updates and the four colour-pencil redirects live.
2. Owner: check rzp-key.csv in the synced Araatrika folder (move or delete it, and rotate the key if it was ever shared). Also cancel or ignore the unpaid audit orders in Razorpay, and decide whether the daily checkout probe should keep running.
3. Owner: confirm the real dispatch time for Paddy Toran and the "within 7 days" products, decide what to do with the Diwali hamper now that the date has passed, and free space on the Mac so local builds work again.
