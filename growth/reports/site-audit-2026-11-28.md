# Site audit: 28 Nov 2026

Run: Sat 28 Nov 2026, scheduled, report only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site file was edited, committed or pushed. No keys, passwords or tokens were read or entered. rzp-key.csv was not opened.

Side effect: the checkout probe created one more live unpaid Razorpay order, order_U5ees4AYCF5cQL (₹299 = ₹199 book plus ₹100 shipping). This is the tenth day running. Owner: cancel the audit orders in the Razorpay dashboard and decide whether the daily probe should keep running.

Method: all 82 sitemap URLs were fetched from the live site from the cloud (all 200, none slower than 3 s). Robots, llms.txt, the six AI and search crawler user agents on /faq/, the www redirect, the 404 page, checkout.js, the create-order and verify-payment probes, MX (Google DNS), TLS, the public GitHub raw files, the homepage and product copy, and the old colour-pencil redirect were checked directly. The Mac-side citability and health scripts were not run in this session. The Mac-side git state was checked through the connected folder.

## Summary

The site is up and fast, checkout and the AI crawlers work, and nothing on the live site has changed since yesterday. Today's count is 1 Critical, 6 High, about 8 Medium and 6 Low items, the same problems as yesterday. The GitHub repository is still public and exposes growth and strategy files; 13 live pages still say "ships within 7 days", which contradicts the 2 to 3 working day dispatch policy; and the eight finished commits on the Mac still cannot reach GitHub from automation. Nothing new appeared since the 27 Nov report.

## Critical (1)

1. **The public GitHub repository still exposes private business files (carried, re-confirmed today).** The raw files growth/config.md and knowledge.md at github.com/araatrika/ecohappy return 200 without a login, and so do the other growth/ and skills/ files. Anyone can read the strategy and owner notes, and the commit author emails are visible. Fix: the owner makes the repository private today, then removes growth/, skills/, tools/, knowledge.md and project_plan.md from the repository history and checks the author emails. The live site is unaffected. Who: owner. Claude cannot change repository visibility.

## High (6)

1. **Finished work cannot be pushed from this automation, and it is not live (carried).** The Mac's website repository is 8 commits ahead of its origin/main reference (oldest 10 Nov, newest 23 Nov, 9a8e402 Black Friday returns guide). A dry-run push returns "could not read Username for https://github.com", so no scheduled run can push. The Mac's origin/main reference is also stale (d48b831), while earlier runs recorded GitHub main as c15cf57, so the two sides must be reconciled before any push. The repository also holds an untracked iCloud duplicate, "tsconfig 2.json" (129 bytes, 23 Nov). Fix: the owner pushes once today from the Mac after checking the Black Friday guide's draft setting, and deletes "tsconfig 2.json". Who: owner.

2. **The checkout probe creates live unpaid orders every day (carried, tenth day).** Today's run created order_U5ees4AYCF5cQL. These are not charges, but they clutter the live Razorpay dashboard. Fix: the owner cancels the audit orders in the Razorpay dashboard and decides whether the daily probe should keep running. Claude can switch the probe to an invalid body that tests the function without creating an order, once the owner says so. Who: owner decides, Claude edits.

3. **A plaintext Razorpay key file sits in the synced Araatrika folder (carried).** rzp-key.csv is in the folder root. It is not in the website repository, and the live site returns 404 for it, so it does not deploy. It was not opened by this run. Fix: the owner checks it, moves it out of the synced folder or deletes it, and rotates the Razorpay key if it was ever shared beyond this Mac. Who: owner.

4. **13 live pages say "ships within 7 days", which contradicts the 2 to 3 working day dispatch policy (carried, count re-confirmed).** The pages are /shop/paddy-toran/, /shop/plantable-kites-set-of-10/, /shop/plantable-tricolour-flags-pack-of-30/, /shop/seed-rakhi-evil-eye-band/, /shop/seed-rakhi-festive-kit/, /shop/seed-rakhi-lady-finger/, /shop/seed-rakhi-pumpkin/, /shop/seed-rakhi-spinach-and-bittergourd/, /shop/seed-rakhi-sunflower/, /shop/ecohappydiwalihamper/, /shop/festive-corporate-gifting/, /shop/all-products/ and /blogs/maharashtras-flower-ban-and-wedding-return-gifts/. Paddy Toran's Product schema also says InStock while its visible copy says 7 days. Fix: the owner confirms each product's real dispatch time. If an item is made to order, the page says so and its schema becomes MadeToOrder. If it ships from stock, the copy changes to 2 to 3 working days. Who: owner decides, Claude edits.

5. **Homepage CO2e statistics have no ledger row and no source on the page (carried).** The homepage still shows "kg CO2e per kg of plastic avoided" and "CO2e from recycled vs virgin paper". The impact ledger has no rows, and these look like third-party emission factors rather than Eco Happy measurements. If the owner cannot name the source, this becomes Critical under the ledger rule. Fix: the owner names the source (or agrees to remove the stats), and Claude adds a visible source line or removes them. Who: owner decides, Claude edits.

6. **ecohappy.in has no working mail domain (carried, re-confirmed today).** Google DNS returns no MX record for ecohappy.in (status 0, no answer), and no SPF or DMARC is present. The site publishes contact@happypencils.in in 82 pages, which is the old domain and is not bouncing today. Fix: the owner sets up mail for ecohappy.in in Netlify DNS before any new address goes on the site. Then Claude switches the published address and the form notifications. Who: owner, then Claude.

## Medium

1. **Old colour-pencil URL returns 404 (carried, re-confirmed).** /shop/mandala-books-with-colour-pencils/ returns 404 and is not in public/_redirects. Fix: Claude adds a 301 to /shop/for-artists/ or /shop/mandala-book/ on the next push, after owner OK. Who: Claude.
2. **"Happy Pencils" still appears in visible text on /customisation/ (carried, re-confirmed).** The rating line and review quotes name Happy Pencils. Fix: change the framing line to "Eco Happy"; the owner decides whether quoted reviews stay as written. Who: owner OK, then Claude.
3. **Diwali copy is out of date (carried).** Diwali has passed, but /shop/ecohappydiwalihamper/ is still sold as a Diwali offer and has no SKU in its schema. The Diwali blog post still reads as pre-Diwali. Fix: the owner decides whether the hamper stays on sale; Claude rewords the dated lines and adds the SKU. Who: owner decides, Claude edits.
4. **Shipping copy is not conditional on several pages (carried; /shop/upcycled-bedsheet/ re-confirmed).** That page reads "Free shipping · delivery in 5-7 business days across India" beside a ₹1,599 price, with no condition, while the tiers are ₹100 up to ₹1,000, ₹150 up to ₹1,500 and free above ₹1,500. Many other product pages say "+ ₹100 shipping" without the tier. Fix: the owner confirms the tiers, then Claude aligns each page. Who: owner confirms, Claude edits.
5. **Product photos and answer blocks (carried, not re-measured today).** Eleven products have fewer than three photos, several main photos are under 800 px, many answer blocks are under 40 words, and many products have only one FAQ. Fix: the owner shoots or re-exports the photos; Claude drafts answers from facts already on each page for approval. Who: owner, Claude.
6. **Green-claim wording is still loose (carried, not re-measured today).** "Eco-friendly" and "sustainable" appear without a named material or number in several guides and on the About and Customisation pages. Fix: Claude rewrites once the owner agrees the wording. Who: owner, Claude.
7. **Named clients on the live site (carried, not re-checked today).** The homepage partner strip names Six Senses, Marriott and Infosys, and /about/ uses a Marriott Bonvoy photo. Written permission is not recorded in the repository. Fix: the owner records permission for each name, or the logos are removed. Who: owner.
8. **Local tools were not run.** The Mac-side citability and health scripts were not run this session, so the question-bank re-score and the impact-ledger read were not done. The connected folder is writable again today (about 15 GB free on the mount), so this can be run next time. Who: Claude.

## Low

1. **Wix-era phrase "make a conscious choice" (carried, not re-checked today).** Fix: Claude rewords on approval. Who: Claude.
2. **No IndexNow key file (carried, not re-checked today).** Fix: Claude adds the key file so new pages reach Bing, which feeds ChatGPT search. Who: Claude.
3. **Thin category and contact pages (carried).** /shop/for-artists/, /shop/, /shop/client-gift-hampers/, /gifting/seasonal/, /contact/ and /events/ are under 400 words. Fix: the owner decides whether any need more text. Who: owner.
4. **TLS certificate expiry (not verifiable from the cloud).** The cloud proxy substitutes its own certificate, so the expiry date seen here is not reliable. Fix: the owner checks the padlock in a normal browser and confirms renewal in Netlify. Who: owner.
5. **Open Graph image tags have no width, height or alt (deliberate, known).** Fix: Claude adds them when an image-size step is added. Who: Claude.
6. **Duplicate iCloud file in the repository.** "tsconfig 2.json" sits beside tsconfig.json. Fix: the owner deletes it. Who: owner.

## Fixed since the last report (27 Nov)

Nothing is confirmed as fixed on the live site. The sitemap still lists 82 pages, and every sitemap URL returns 200.

## What's healthy

- Up and fast: 82 of 82 sitemap pages return 200, none slower than 3 seconds. The branded 404 page works.
- Domain: www.ecohappy.in redirects to ecohappy.in in one 301 hop.
- Checkout: create-order returns 200 with the live key and the correct pricing (₹199 plus ₹100 shipping). verify-payment rejects an invalid signature with 400. checkout.js loads with 200.
- AI search: robots.txt allows all crawlers and names the sitemap. /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. llms.txt returns 200.
- Contact: every wa.me link uses the same number, and no raw phone digits appear in visible text (only inside links).
- Private files: the live site returns 404 for rzp-key.csv.
- Em dashes: none in visible page text.

## Checks skipped or limited

- The Mac-side citability and health scripts were not run, so the question-bank re-score and impact-ledger check were not done this session.
- The 45% homepage figure from yesterday's report was not found in today's HTML; the CO2e stat wording may have changed, so High 5 should be re-checked against the owner's answer.
- The GitHub repository's visibility was confirmed through public raw file URLs, not the GitHub page.
- Carried items not re-measured today: photo sizes, answer-block word counts, green-claim wording, named-client permissions, IndexNow, and the "conscious choice" phrase.

## Top 3 actions for today

1. Owner: make the GitHub repository araatrika/ecohappy private today, then check the commit author emails. Growth files and knowledge.md are readable by anyone right now.
2. Owner: push the eight waiting commits once from your Mac (the automation has no GitHub login), after checking the Black Friday guide. Also move or delete rzp-key.csv from the synced folder and cancel the audit orders in Razorpay.
3. Owner: confirm the real dispatch time for the 13 "within 7 days" pages and the source for the homepage CO2e statistics. Claude then makes the copy, schema and stats match.
