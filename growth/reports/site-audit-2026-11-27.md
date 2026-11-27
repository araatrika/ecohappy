# Site audit: 27 Nov 2026

Run: Fri 27 Nov 2026, scheduled, report only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site file was edited, committed or pushed. No keys, passwords or tokens were read or entered. The raw key file in the folder was not opened.

Side effect: the checkout probe created one more live unpaid Razorpay order, order_U52XANQLRNCNDK (₹299 = ₹199 book plus ₹100 shipping). This is the ninth day running. Owner: cancel or ignore the audit orders in the Razorpay dashboard and decide whether the daily probe should keep running (see High 2).

Method: all 82 sitemap URLs were fetched from the live site and timed from the cloud. Robots, llms.txt, the six AI and search crawler user agents on /faq/, the www and legacy redirects, the 404 page, checkout.js, the create-order and verify-payment probes, DNS (MX, TXT, DMARC via Google DNS), the image and favicon paths, a 26-path redirect sample, and the public GitHub raw files were all probed. The HTML of all 82 pages was checked for titles, descriptions, H1s, canonicals, JSON-LD (348 blocks, 43 Product blocks), visible phone numbers, dashes, old brand name, Wix phrases and shipping copy. The Mac's disk is full, so no local build ran and the Mac-side citability and health scripts were not run. The growth question bank and impact ledger could not be read on the Mac today (iCloud "Resource deadlock avoided").

## Summary

The site is up and fast: all 82 sitemap pages return 200 (slowest 0.40 s from the cloud), checkout and the AI crawlers work, and the live site has not changed since yesterday. Today's count is 1 Critical, 6 High, about 10 Medium and 6 Low items. The main problems are the same as yesterday: the GitHub repository is still public and exposes growth files, and 13 live pages still say "ships within 7 days", which contradicts the 2 to 3 day dispatch policy. One new issue: the eight finished commits on the Mac still cannot reach GitHub from an automated run, because there are no GitHub credentials there.

## Critical (1)

1. **The public GitHub repository still exposes private business files (carried from 26 Nov, re-confirmed today).** The raw files growth/config.md and knowledge.md at github.com/araatrika/ecohappy return 200 without a login. Anyone can read the strategy, the owner's notes and the commit author emails. Fix: the owner makes the repository private today. Then the owner (or Claude, with owner OK) removes growth/, skills/, tools/, knowledge.md and project_plan.md from the repository history, and checks the author emails. The live site is unaffected. Who: owner. Claude cannot change repository visibility.

## High (6)

1. **Finished work cannot be pushed from this automation, and it is not live (new detail).** The Mac's website repository is 8 commits ahead of GitHub (oldest 10 Nov, newest 23 Nov, including the Black Friday returns guide in 9a8e402). A dry-run push returns "could not read Username for https://github.com". So no scheduled run can push, and the commits stay unlive until someone pushes from the owner's own Mac. The repository also has an untracked iCloud duplicate file, "tsconfig 2.json". Fix: the owner pushes once today from the Mac (rule: once a day), after checking the Black Friday guide's draft setting. Owner should also delete "tsconfig 2.json". Who: owner.

2. **The checkout probe creates live unpaid orders every day (carried, ninth day).** Today's run created order_U52XANQLRNCNDK. These are not charges, but they clutter the live Razorpay dashboard and the order records. Fix: the owner cancels the audit orders in the Razorpay dashboard and decides whether the daily probe should keep running. Claude can change the probe to send an invalid body, which checks the function without creating an order, once the owner says so. Who: owner decides, Claude edits.

3. **A plaintext Razorpay key file sits in the synced Araatrika folder (carried).** rzp-key.csv (66 bytes) is in the folder root. It is not in the website repository and the live site returns 404 for it, so it does not deploy. It was not opened by this run. Fix: the owner checks it, moves it out of the synced folder or deletes it, and rotates the Razorpay key if it was ever shared beyond this Mac. Who: owner.

4. **13 live pages say "ships within 7 days", which contradicts the 2 to 3 working day dispatch policy (carried, unchanged count).** The pages are /shop/paddy-toran/, /shop/plantable-kites-set-of-10/, /shop/plantable-tricolour-flags-pack-of-30/, /shop/seed-rakhi-evil-eye-band/, /shop/seed-rakhi-festive-kit/, /shop/seed-rakhi-lady-finger/, /shop/seed-rakhi-pumpkin/, /shop/seed-rakhi-spinach-and-bittergourd/, /shop/ecohappydiwalihamper/, /shop/festive-corporate-gifting/, /shop/all-products/, /blogs/maharashtras-flower-ban-and-wedding-return-gifts/. The same sentence sits on several listing pages. Paddy Toran's Product schema also says InStock, while its visible copy says the item ships within 7 days. Fix: the owner confirms each product's real dispatch time. If an item is made to order, the page says so and its schema becomes MadeToOrder. If it ships from stock, the copy changes to 2 to 3 working days. Who: owner decides, Claude edits (source: src/content/products/paddy-toran.md and the guide file).

5. **Two impact figures on the homepage have no ledger row and no source on the page.** Homepage mini-stats read "~2.5 kg CO2e per kg of plastic avoided" and "45% less CO2e from recycled vs virgin paper" (src/pages/index.astro lines 158 and 160). The impact ledger is still empty. These look like published third-party emission factors rather than Eco Happy's own measurements, which is why this is High and not Critical. If the owner cannot name the source, this is Critical under the ledger rule. Fix: the owner names the source (or agrees to remove the two stats), and Claude adds a visible source line or removes them. Who: owner decides, Claude edits.

6. **No working mail domain for ecohappy.in yet, and the published contact address is on the old domain (carried).** ecohappy.in has no MX record, no SPF and no DMARC (DNS checked today). The site publishes contact@happypencils.in in 88 mailto links, which is the old domain and is not bouncing. No ecohappy.in address is published, so nothing is bouncing today. Fix: the owner sets up mail for ecohappy.in in Netlify DNS before the new address goes on the site. Then Claude switches the published address and the stopgap form notifications. Who: owner, then Claude.

## Medium (about 10 groups)

1. **Old colour-pencil URL returns 404 (carried).** /shop/mandala-books-with-colour-pencils/ is not in public/_redirects, so it still 404s. The four sibling links redirect to /shop/for-artists/. Fix: Claude adds a 301 to /shop/mandala-book/ or /shop/for-artists/ on the next push. Who: Claude, after owner OK.

2. **"Happy Pencils" appears in visible text on /customisation/ (carried).** The rating line reads "4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)", and two review quotes name Happy Pencils. This is the only live page with the old name in visible text. Fix: change the framing line to "Eco Happy". The owner decides whether the quoted reviews stay as written. Who: owner OK, then Claude.

3. **Diwali copy is out of date (carried).** Diwali has passed. The Diwali hamper at /shop/ecohappydiwalihamper/ is still sold as a Diwali offer at ₹899 (MadeToOrder) and has no SKU in its schema. The blog /blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/ still reads as a pre-Diwali post. Fix: the owner decides whether the hamper stays on sale as a general hamper or pauses until next year. Claude rewords the dated lines and adds the SKU. Who: owner decides, Claude edits.

4. **Shipping copy on product pages is not conditional (carried, not re-counted today).** About 37 product pages say "+ ₹100 shipping", but the tiers are ₹100 up to ₹1,000, ₹150 up to ₹1,500 and free above ₹1,500. /shop/upcycled-bedsheet/ says "Free shipping" next to ₹1,599 without a condition. Fix: the owner confirms the tiers, then Claude aligns each page to its correct tier. Who: owner confirms, Claude edits.


5. **Product photos and answer blocks (carried, not re-measured today).** Eleven products have fewer than three photos, nine main photos are under Google Shopping's 800 px minimum, about 40 product answer blocks are under 40 words, and about 17 products have only one FAQ. Fix: the owner shoots or re-exports the photos, and Claude drafts answers from facts already on each page for the owner to approve. Who: owner, Claude.

6. **Green-claim wording is still loose (carried, not re-measured today).** "Eco-friendly" and "sustainable" appear without a named material or number in several guides and in the About and Customisation copy. Fix: Claude rewrites once the owner agrees the wording. Who: owner, Claude.

7. **Named clients on the live site (carried, not re-checked today).** The homepage partner strip names Six Senses, Marriott and Infosys, and /about/ uses a Marriott Bonvoy photo. The written permission is not recorded in the repository. Fix: the owner records permission for each name, or the logos are removed. Who: owner.


8. **Mac disk is full, so the local tools could not run.** The Mac's disk is at 100 percent, so the citability and health scripts cannot build or run, and the growth question bank and impact ledger could not be read today (iCloud "Resource deadlock avoided"). Fix: the owner frees space on the Mac and opens the Araatrika folder in Finder once so iCloud finishes syncing. Who: owner.

## Low (6)

1. **Wix-era phrase "make a conscious choice" (carried).** It appears on /shop/seed-pens-set-of-10/, /shop/seed-pens-100-bulk/ and /shop/upcycled-diary-a5/. Fix: Claude rewords on approval. Who: Claude.

2. **No IndexNow key file (confirmed today).** /indexnow.txt returns 404, so new pages are not pushed to Bing, which feeds ChatGPT search. Fix: Claude adds the key file. Who: Claude.

3. **Thin category and contact pages (carried, counted by visible words).** These live pages have under 400 words: /shop/for-artists/ (177), /shop/ (282), /shop/client-gift-hampers/ (267), /gifting/seasonal/ (349), /contact/ (369) and /events/ (392). Most are category or contact pages, so this is a low-value gap. Fix: the owner decides whether any need more text. Who: owner decides.

4. **TLS certificate expiry (not verifiable from the cloud).** The cloud reports the certificate for ecohappy.in runs to 27 Dec 2026, but the proxy substitutes its own certificate, so this is not reliable. Netlify normally renews automatically. Fix: the owner opens the site in a normal browser and checks the padlock, and confirms the expiry date in Netlify. Who: owner.

5. **Open Graph image tags have no width, height or alt (deliberate, known).** Fix: Claude adds them when an image-size step is added.

6. **Stale checks.** The Mac-side health script still probes old paths (/products/, /api/, /workshops/), so it reports false criticals. It was not run today. Fix: Claude updates the paths once the Mac has disk space.

## Fixed since the last report (26 Nov)

Nothing new is confirmed as fixed on the live site. The sitemap still lists 82 pages, the same as yesterday. Every live page's title is 30 to 60 characters and every live description is in range. The four old colour-pencil links still redirect correctly. The Black Friday returns guide is ready on the Mac but not yet live.

## What's healthy

- Up and fast: 82 of 82 sitemap pages return 200. The slowest took 0.40 s from the cloud, and the homepage took 0.36 s. The branded 404 page works.
- Domain: www.ecohappy.in redirects to ecohappy.in in one 301 hop. The old /sale link and the old shop query string both redirect correctly.
- Checkout: create-order returns 200 with the live key and correct pricing (₹199 plus ₹100 shipping). verify-payment rejects an invalid signature with 400. checkout.js loads with 200.
- AI search: robots.txt allows all crawlers and names the sitemap. /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. llms.txt returns 200.
- SEO basics: all 82 pages have a title in range, a description in range, one H1 and a canonical tag on ecohappy.in. No page is noindexed. All 348 JSON-LD blocks parse.
- Structured data: all 43 Product blocks carry shippingDetails and hasMerchantReturnPolicy, and the schema price matches the visible sale price on every product page checked. The one missing SKU is the Diwali hamper (Medium 3).
- Redirects: 26 sampled redirects, including the forced retired-product paths, all return 301 to a live page. Only the known colour-pencil path 404s.
- Visible text: no raw phone digits, no em dashes, no cash-on-delivery mentions and no discontinued colour pencils offered for sale. The Wix phrase count is down to three pages.
- Images: the logo, favicon, Apple touch icon, default Open Graph image and sampled product and blog images all return 200.
- Private files: the live site returns 404 for rzp-key.csv and for /growth/config.md.

## Checks skipped or limited

- The Mac's disk is full, so no local build ran and the Mac-side citability and health scripts did not run. The question-bank re-score and the impact-ledger read could not be done (iCloud deadlock).
- Price check: the first visible rupee amount on sale products is the crossed-out regular price, so the check compared the second amount. Schema matches the sale price on all product pages checked.
- Carried items not re-measured today: photo sizes, answer-block word counts, green-claim wording, named-client permissions, the Shipping & Returns page wording and the mail-domain test.
- The GitHub repository's visibility was confirmed through the public raw file URLs, not the GitHub page (which refused the cloud request).

## Top 3 actions for today

1. Owner: make the GitHub repository araatrika/ecohappy private today, then check the commit author emails. Growth files and knowledge.md are readable by anyone right now.
2. Owner: push the eight waiting commits once from your Mac (the automation has no GitHub login), after checking the Black Friday guide. Also move or delete rzp-key.csv from the synced folder, cancel the audit orders in Razorpay, and free disk space on the Mac.
3. Owner: confirm the real dispatch time for Paddy Toran and the other "within 7 days" products (13 pages), and the source for the two homepage impact stats. Claude then makes the copy, schema and stats match.
