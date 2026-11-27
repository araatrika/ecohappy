# Site audit: 26 Nov 2026

Run: Thu 26 Nov 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site file was edited, committed or pushed. No keys, passwords or tokens were read or entered.

Side effect: the checkout probe created one more unpaid live Razorpay order, order_U4dzkIj5Vu8YtE (₹299, ₹199 book plus ₹100 shipping). This is the eighth day running. Owner: cancel or ignore the audit orders in the Razorpay dashboard, and decide whether the daily probe should keep running (see High 3).

Method: all 82 sitemap URLs were fetched from the live site and timed from the cloud. Robots, llms.txt, the AI crawler user agents on /faq/, the www redirect, the 404 page, checkout.js, the four old colour-pencil links and the verify-payment check were probed directly. The HTML was checked for titles, descriptions, H1s, canonicals, JSON-LD (43 Product blocks), visible phone numbers, dashes and banned wording. DNS was read through Google DNS. Git was read on the Mac (read-only). The Mac's home disk is still full, so no local build ran, and the Mac-side citability and health scripts were not run.

## Summary

The site is up and fast: all 82 sitemap pages return 200 (slowest 0.45 s from the cloud), checkout works, and the AI crawlers get 200. Today's count is 1 Critical, 4 High and about 12 Medium groups, all carried from yesterday except where noted below. The biggest open problem is still the public GitHub repository, which exposes the growth folder, the strategy documents and the commit author emails to anyone.

## Critical (1)

1. **The public GitHub repository exposes private business files (carried, still public).** The repository araatrika/ecohappy is readable without a login. Anyone can open growth/config.md and knowledge.md at raw.githubusercontent.com (both return 200 today). The same repo also holds project_plan.md, the tools folder, the skills folder and the growth reports. The commit history shows author email addresses, including a personal one on commit c15cf57. Fix: the owner makes the repository private today, then removes the growth, skills, tools and knowledge files from the repo history or at least from main, and checks the author emails. Once private, the live site is unaffected. Who: owner. Claude cannot change repo visibility.

## High (4)

1. **A plaintext Razorpay key file sits in the synced Araatrika folder (carried).** The file rzp-key.csv is in the folder root. It is not in the website repo, and the live site returns 404 for it, so it does not deploy. It was not opened by this run. Fix: the owner checks the file, moves it out of the synced folder or deletes it, and rotates the Razorpay key if it was ever shared beyond this Mac. Who: owner.

2. **"Ships within 7 days" contradicts the 2 to 3 working day dispatch policy (carried, and more pages than yesterday).** The live text says "ships within 7 days" or "usually dispatched within 7 working days" on about 13 product and guide pages. They include /shop/paddy-toran/, the seed Rakhi range, the plantable kites, the plantable tricolour flags, /shop/ecohappydiwalihamper/, /shop/festive-corporate-gifting/, /shop/all-products/ and the Maharashtra flower-ban blog. Paddy Toran's schema also says InStock. Fix: the owner confirms each product's real dispatch time. If an item is made to order, the page says so and its schema becomes MadeToOrder. If it ships from stock, the copy changes to 2 to 3 working days. Who: owner decides, Claude edits.

3. **The daily checkout probe creates live unpaid orders (carried, eighth day).** Each run creates one unpaid order on the live Razorpay account. Today's is order_U4dzkIj5Vu8YtE. These are not charges, but they clutter the dashboard. Fix: the owner cancels or ignores the audit orders and decides whether the probe should keep running. Claude can switch it to an invalid request body, which checks the function without creating an order. Who: owner decides, Claude edits the probe.

4. **Finished work is not all live (changed).** The Diwali waste guide, the four colour-pencil redirects and the Christmas and Children's Day updates are now live. But the Black Friday returns guide (commit 9a8e402 in the Mac's Astro repo) is not. The Mac's Astro repo is 8 commits ahead of its own record of GitHub, and none of them are on GitHub yet. Fix: the owner or Claude pushes once today under the once-a-day rule, after checking the Black Friday guide's draft setting. Who: owner.

## Medium (about 12 groups)

1. **Old colour-pencil URL returns 404 (carried).** /shop/mandala-books-with-colour-pencils/ still returns 404 and is not in the redirect file. The four other colour-pencil links now redirect to /shop/for-artists/. Fix: Claude adds a 301 to /shop/mandala-book/ in the next push. Who: Claude, after owner OK.

2. **No mail records for ecohappy.in (carried).** DNS shows no MX record, no SPF and no DMARC for ecohappy.in. Only a Google site-verification record exists. No ecohappy.in address is published on the site yet, so nothing is bouncing today. Fix: the owner sets up mail for ecohappy.in in Netlify DNS, then Claude switches the published address. Who: owner, then Claude.

3. **The contact address is on the old domain (carried).** contact@happypencils.in appears in 88 mailto links. It works, but the brand site uses the old domain for mail. Who: owner, then Claude, after item 2.

4. **Diwali copy is out of date (carried).** Diwali has passed. The Diwali hamper at /shop/ecohappydiwalihamper/ is still sold as a Diwali offer (₹899, made to order, and its schema has no SKU). The blog /blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/ still reads as a pre-Diwali post. Fix: the owner decides whether the hamper stays on sale as a general hamper or is paused until next year. Claude rewords the dated lines. Who: owner decides, Claude edits.

5. **The retired brand name is still in visible text on /customisation/ (carried).** The rating line reads "4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)", and two review quotes name Happy Pencils. This is the only live page where the old name shows in visible text. Fix: change the framing line to "Eco Happy", and the owner decides whether quoted reviews stay as written. Who: owner OK, then Claude.

6. **Shipping copy on 37 product pages says "+ ₹100 shipping" (carried, count down from about 40).** The tiers are ₹100 up to ₹1,000, ₹150 up to ₹1,500, and free above ₹1,500. The copy is right only for lower-priced items. Fix: the owner confirms the tiers, and Claude aligns the copy so each page shows the correct tier. Who: owner confirms, Claude edits.

7. **"Free shipping" is unconditional on one page (carried).** /shop/upcycled-bedsheet/ says "Free shipping · delivery in 5-7 business days" next to ₹1,599. That is true at this price, but the wording is not conditional. Fix: say "Free shipping on orders above ₹1,500". Who: Claude, after owner OK.

8. **Named clients on the live site (carried, not re-checked today).** The homepage partner strip names Six Senses, Marriott and Infosys, and /about/ uses a Marriott Bonvoy photo. The source and written permission are not recorded. Fix: record the source and written OK for each name, or remove the logos. Who: owner.

9. **IndexNow key file missing (confirmed today).** /indexnow.txt returns 404, so new content is not pushed to Bing, which feeds ChatGPT search. Fix: Claude adds the key file. Who: Claude.

10. **Product photos and answer blocks (carried, not re-measured today).** Eleven products have fewer than three photos, nine main photos are under Google Shopping's 800 px minimum, about 40 product answer blocks are under 40 words, and about 17 products have only one FAQ. Fix: the owner shoots or re-exports the photos, and Claude drafts answers from facts already on each page for the owner to approve. Who: owner, Claude.

11. **Green-claim wording is still loose (carried, not re-measured today).** "Eco-friendly" and "sustainable" are used on their own in many guides and in the About and Customisation copy, without a named material or number. Fix: Claude rewrites once the owner agrees the wording. Who: owner, Claude.

12. **Thin pages (carried).** These live pages have fewer than 400 words of visible text: /shop/for-artists/ (249), /shop/ (351), /shop/client-gift-hampers/ (339), /gifting/seasonal/ (447), /contact/ (467) and /events/ (470). Today's counts use a different method from yesterday's, so the numbers are not comparable with yesterday's. Most are category or contact pages, so this is a low-value gap. Fix: the owner decides whether any need more text. Who: owner decides.

## Low (about 5 groups)

1. **Wix-era phrase "make a conscious choice" (carried).** It still appears on /shop/seed-pens-set-of-10/, /shop/seed-pens-100-bulk/ and /shop/upcycled-diary-a5/. Fix: Claude rewords on approval. Who: Claude.

2. **Open Graph image tags have no width, height or alt (deliberate, known).** Fix: Claude adds them when an image-size step is added.

3. **Decorative images use empty alt text on some pages.** Empty alt is correct for decorative images, so this is information only.

4. **The old /sale link redirects to /shop/?sale=1 (information only).** It returns 200.

5. **The health script uses out-of-date paths.** It still probes /products/, /api/ and /workshops/, which are not the live paths, so it reports false criticals. It was not run today. Fix: Claude updates the script's paths.

## Fixed since the last report (25 Nov)

- The four old colour-pencil URLs now return 301 instead of 404. They go to /shop/for-artists/.
- Every live page's title is now between 30 and 60 characters. Yesterday about 10 pages were 61 to 65 characters.
- The Diwali waste guide, the Christmas and Children's Day updates, and the Diwali recycled-claim fix are live, after the batch was pushed on 24 Nov.
- No new Critical items. The sitemap still lists 82 pages, the same as yesterday.

## What's healthy

- Up and fast: 82 of 82 sitemap pages return 200. The slowest page took 0.45 s from the cloud, and the homepage took about 0.45 s too. The branded 404 page works.
- Domain: www.ecohappy.in redirects to ecohappy.in in one 301 hop.
- Checkout: create-order returns 200 with the live key and correct pricing (₹199 plus ₹100 shipping). verify-payment rejects an invalid signature with 400. checkout.js loads with 200.
- AI search: robots.txt allows all crawlers and names the sitemap. /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. llms.txt returns 200.
- SEO basics: every live page checked has a title in range, a description in range, exactly one H1 and a canonical tag pointing to ecohappy.in. No live page is noindexed. The JSON-LD on every page parses.
- Structured data: all 43 Product blocks carry shippingDetails and hasMerchantReturnPolicy, and their prices match the visible prices. The one gap is the Diwali hamper's missing SKU (Medium item 4).
- Visible text: no raw phone digits, no em dashes and no cash-on-delivery mentions in visible text. No discontinued colour pencils are offered for sale.
- FAQPage markup is present on /faq/.
- Images: the logo, default Open Graph image, home hero and favicon returned 200 in the earlier runs and were not changed in today's sitemap sweep.

## Checks skipped or limited

- The Mac's home disk is still full, so no local build ran. The citability script and health script were not run on the Mac today.
- The sitemap check covers the 82 live pages, but the product photo sizes, answer-block word counts and green-claim wording were not re-measured. Yesterday's numbers stand.
- The GitHub repository's visibility was confirmed through the public raw file URLs, not the GitHub API, which refused the request from the cloud.
- The HTTPS certificate expiry date could not be verified from the cloud, because the proxy substitutes its own certificate.
- Mail was checked by DNS only. No test message was sent.
- The named-client permissions, the question-bank re-score and the shipping-and-returns page wording were not re-checked today.

## Top 3 actions for today

1. Owner: make the GitHub repository araatrika/ecohappy private today, and check the commit author emails. Growth files and knowledge.md are readable by anyone right now.
2. Owner: move or delete rzp-key.csv from the synced Araatrika folder, and rotate the Razorpay key if it was ever shared. Then cancel the audit orders in the Razorpay dashboard and decide whether the daily checkout probe should keep running.
3. Owner: confirm the real dispatch time for Paddy Toran and the other "within 7 days" products, so the copy and the InStock schema match. Free space on the Mac so local builds work again.
