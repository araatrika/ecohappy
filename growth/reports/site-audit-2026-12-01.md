# Site audit: 1 Dec 2026

Run: Tue 1 Dec 2026, scheduled, report only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site file was edited, committed or pushed. No keys, passwords or tokens were read or entered. rzp-key.csv was not opened.

Side effect: the checkout probe created one more live unpaid Razorpay order, order_U6e7CysiSADP4V (₹299 = ₹199 book plus ₹100 shipping). This is the eleventh day running.

Method: all 82 sitemap URLs were fetched from the live site from the cloud shell (all 200, none slower than 3 s). Robots, llms.txt, the six AI and search crawler user agents on /faq/, the www redirect, the 404 page, checkout.js, the create-order and verify-payment probes, MX and TXT (Google DNS), TLS, icons and manifest, OG image and homepage hero, 50 product pages (images, FAQs, schema), all JSON-LD, all WhatsApp links, the forms, and 98 single-path redirects from public/_redirects were checked directly. The Mac-side citability and health scripts could not be run: their files in the tools folder are locked (Resource deadlock avoided), and the Mac's VM disk is full (0 bytes free in home), so the impact ledger could not be read either.

## Summary

The site is up, fast and crawlable: all 82 pages return 200, checkout and the AI crawlers work, and every tested redirect lands in one hop. Today's count is 1 Critical, 4 High, 5 Medium and 6 Low. The live site has not changed since 11 Nov, so nothing is new on the site itself. Two things are new since yesterday: the homepage 45% CO2e figure was found (yesterday it was not), and the Mac's disk is full, which blocks Mac-side tools and may block commits.

## Critical (1)

1. **The public GitHub repository still exposes private business files (carried, re-confirmed today).** The raw files growth/config.md and knowledge.md at github.com/araatrika/ecohappy return 200 without a login, and so do the other growth/ and skills/ files. Anyone can read the strategy notes, and commit author emails are visible in the history. Fix: make the repository private today, then remove growth/, skills/, tools/, knowledge.md and project_plan.md from the history and check the author emails. The live site is unaffected. Who: owner. Claude cannot change repository visibility.

## High (4)

1. **Finished work is not live, and the Mac cannot push (carried).** The live site was last built from a push dated 11 Nov (sitemap lastmod 11 Nov). The Mac's local main is at 9a8e402 (23 Nov), with several commits not pushed. The Black Friday return-rates guide is not live (its URL returns 404). Automation has no GitHub login, so no scheduled run can push. Fix: the owner pushes once today from the Mac after checking the Black Friday guide's draft setting. Who: owner.

2. **13 pages promise "ships within 7 days", which contradicts the 2 to 3 working day dispatch policy (carried, same count).** Pages: /shop/all-products, /shop/ecohappydiwalihamper, /shop/festive-corporate-gifting, /shop/paddy-toran, /shop/plantable-kites-set-of-10, /shop/plantable-tricolour-flags-pack-of-30, /shop/seed-rakhi-evil-eye-band, /shop/seed-rakhi-festive-kit, /shop/seed-rakhi-lady-finger, /shop/seed-rakhi-pumpkin, /shop/seed-rakhi-spinach-and-bittergourd, /shop/seed-rakhi-sunflower, and the blog /blogs/maharashtras-flower-ban-and-wedding-return-gifts. Fix: the owner confirms the real dispatch time for these made-to-order or festive items, then Claude aligns the copy and schema. Who: owner confirms, Claude edits.

3. **The homepage "45% less CO2e from recycled vs virgin paper" and "~2.5 kg CO2e per kg of plastic avoided" figures need a visible source (new: found today).** These look like published emission factors (the impact calculator cites a UK government source and EcoHedge), not Eco Happy's own measured data. The impact ledger could not be read today, so this cannot be confirmed against it. If either figure is presented as Eco Happy's own impact, it is Critical under the no-unverified-impact-numbers rule. Fix: the owner confirms the source, and Claude adds a one-line citation beside each figure on the homepage. Who: owner confirms, Claude edits.

4. **The Razorpay key file sits in the synced Mac folder (new this run, noted from the folder listing only).** A file named rzp-key.csv is in ~/Documents/Araatrika/, which is inside a cloud-synced folder. The live site returns 404 for it, so it is not public. Fix: the owner moves it out of the synced folder, and if it was ever shared or synced widely, rotates the key in the Razorpay dashboard. Who: owner. Claude did not open it.

## Medium (5)

1. **The checkout probe creates live unpaid orders every day (carried, eleventh day).** Today's run created order_U6e7CysiSADP4V. These are not charges, but they clutter the live Razorpay dashboard. Fix: the owner cancels the audit orders in the dashboard and decides whether the daily probe should keep running. Claude can change the probe to an invalid body that does not create an order. Who: owner decides, Claude changes.

2. **The contact email is on the old brand's domain (carried, now re-measured).** The site's 88 mailto links, the contact page and the Organization schema all use contact@happypencils.in. That domain has a working mail record (Zoho), so mail is delivered. ecohappy.in itself has no mail record (MX), so if the site ever switches to hi@ecohappy.in, that address would bounce and be Critical. Fix: the owner decides the public address and, if it is ecohappy.in, sets up its mail records first. Who: owner.

3. **Old brand name "Happy Pencils" in visible text on /customisation (new to this list, found today).** It appears in three Google review quotes ("…from Happy Pencils (Araatrika)…" and "…Jagruti and the team at Happy Pencils…"). The Organization schema also lists it as an alternate name, which is fine. Fix: the owner chooses whether to keep the quotes unchanged (they are real reviews) or edit the wording with the reviewer's agreement. Who: owner.

4. **Product photos are small on about 20 product and category pages.** Examples: plantable-tricolour-flags-pack-of-30 (one image 288 px on its shortest side), mandala-book (two images at 560 px), seed-rakhi-lady-finger and seed-rakhi-pumpkin (562 px), and /shop/all-products (630 px). Google Shopping wants 800 px. Fix: the owner re-exports or re-shoots these photos. Who: owner.

5. **Thin pages and missing FAQs (carried).** /shop/for-artists (177 words, 1 photo, no FAQ), /shop/ (282 words), /shop/client-gift-hampers (267), /gifting/seasonal (349), /contact (369) and /events (392) are under 400 words. Five category pages have no FAQ, and most product pages have one FAQ. Fix: the owner decides which pages need more text; Claude drafts FAQs from facts already on each page for approval. Who: owner, Claude.

## Low (6)

1. **Wix-era phrase "make a conscious choice" (carried).** It appears on /shop/seed-pens-set-of-10, /shop/upcycled-diary-a5 and /shop/seed-pens-100-bulk. Fix: Claude rewords on approval. Who: Claude.
2. **No IndexNow key file (carried, not re-checked today).** Fix: Claude adds it so new pages reach Bing, which feeds ChatGPT search. Who: Claude.
3. **Open Graph image tags have no alt text on the default image (deliberate, known).** Fix: Claude adds width, height and alt when an image-size step is added. Who: Claude.
4. **Duplicate iCloud file in the repository.** "tsconfig 2.json" sits beside tsconfig.json. Fix: the owner deletes it. Who: owner.
5. **Green-claim wording is still loose (carried, not re-measured today).** "Eco-friendly" and "sustainable" appear without a named material or number in several guides and on the About and Customisation pages. Fix: Claude rewrites once the owner agrees the wording. Who: owner, Claude.
6. **TLS certificate (not fully verifiable from the cloud).** This check saw a Let's Encrypt certificate that expires 19 Feb 2027, which is not within 14 days, but the cloud proxy can substitute certificates. Fix: the owner checks the padlock in a normal browser. Who: owner.

## Fixed since the last report (28 Nov)

Nothing is confirmed as fixed on the live site. The sitemap still lists 82 pages, and the live pages match yesterday's content.

## What's healthy

- Up and fast: 82 of 82 sitemap pages return 200, none slower than 3 seconds. The branded 404 page works and is noindexed.
- Domain: www.ecohappy.in redirects to ecohappy.in in one 301 hop.
- Redirects: all 98 single-path redirect sources in public/_redirects return 200 in one hop, including the retired colour-pencil and calendar products, which point to live successors.
- Checkout: create-order returns 200 with the live key and correct pricing (₹199 plus ₹100 shipping). verify-payment rejects an invalid signature with 400. checkout.js loads with 200.
- AI search: robots.txt allows all crawlers and names the sitemap. /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. llms.txt returns 200.
- Structured data: every page has Organization and LocalBusiness. All 50 product pages carry Product schema with a price that matches the visible price, InStock or MadeToOrder availability, and FAQ and breadcrumb markup. Blog posts carry Article, BreadcrumbList and FAQPage. No invalid JSON-LD was found.
- Forms: the hidden Netlify forms (orders, enquiry-contact, enquiry-customisation, enquiry-gifting-corporate, enquiry-gifting-seasonal) are declared in the HTML.
- Contact: every WhatsApp link uses the same number (+91 94220 62333), and no raw phone digits appear in visible text.
- Mail: happypencils.in has a mail record, so the published contact address accepts mail.
- Private files: the live site returns 404 for rzp-key.csv.
- Colour pencils: the mandala-book FAQ correctly says the colour pencils are discontinued.
- Em dashes: none in visible page text.

## Checks skipped or limited

- The Mac-side citability and health scripts were not run: their files are locked on the Mac (Resource deadlock avoided), so the question-bank re-score and impact-ledger check were not done.
- The Mac's VM disk is full, so the impact ledger and the question bank could not be read on the Mac, and the Mac-side git status returned no output.
- The GitHub API did not answer, so the repository's visibility was confirmed through public raw file URLs, not the GitHub page.
- Carried items not re-measured today: green-claim wording, IndexNow, and the "conscious choice" phrase's full site count.

## Top 3 actions for today

1. Owner: make the GitHub repository araatrika/ecohappy private today, then check the commit author emails and remove the private folders from its history. Growth files and knowledge.md are readable by anyone right now.
2. Owner: confirm the real dispatch time for the 13 "within 7 days" pages and the source for the homepage CO2e figures. Then push the waiting commits once from your Mac, after checking the Black Friday guide.
3. Owner: move rzp-key.csv out of the synced Araatrika folder (and rotate the key if it was ever shared), and free up space on the Mac so the audit tools and git can run again.
