# Site audit: 16 Nov 2026

Run: Mon 16 Nov 2026, scheduled, report-only. No site files were edited, nothing was committed or pushed, and no Netlify, Razorpay or DNS settings were changed. No keys, passwords or tokens were read or entered.

Side effect: the checkout probe (the body in the brief) created one more unpaid live Razorpay order, order_U0geZNWlA6s9vm (₹299, The Happy Mandala Book). Owner: cancel or ignore audit orders in the Razorpay dashboard.

Method: all 81 sitemap URLs were fetched from the live site and timed from the cloud sandbox. The 124-line public/_redirects file was tested against the live site (98 explicit lines; the wildcard lines were not tested). Titles, descriptions, headings, canonicals, schema, phone numbers, email addresses, WhatsApp links and copy were checked on the live HTML. Product and logo images were downloaded and measured. Repo state was read with git on the Mac, without fetching or changing anything. The Mac's Cowork scratch space was full, so the two audit scripts could not run this time (see Tooling notes).

## Summary

The live site is healthy and fast: all 81 pages return 200, the slowest took 0.4 s today (yesterday's 5 s spikes did not repeat), checkout answers correctly, and all seven AI crawler user agents get 200. Count today: 0 Critical, 3 High (all carried from yesterday), 6 Medium groups, and 6 Low groups. Nothing new is broken. Two items were re-judged: the international-shipping wording moved from High to Medium because the owner confirmed the policy on 18 Oct, and the Netlify form attribute finding was a misreading (its absence is expected after deploy).

## Critical (0)

None.

## High (3)

1. **Live site is behind the repo (carried).** Local main is 6 commits ahead of GitHub and the live site: 250be5b, a664936, 69a6c61, d5186e3, efaab7a and df89d15. GitHub main and live are both d48b831 (26 Oct). The working tree is clean and there is no lock file. The Diwali waste-count guide and the audit fixes are not live yet. Fix: owner reviews the batch and pushes once, under the once-a-day deploy rule. Who: owner.

2. **Four old Wix colour-pencil links return 404 (carried).** /shop/colour-pencils-set-of-2-boxes and /shop/seed-colour-pencils-set-of-2-boxes return 404, with and without the trailing slash. Their redirect lines (public/_redirects, lines 121 to 124, to /shop/for-artists/, which returns 200) are in commit 69a6c61 and are not pushed. Fix: push with item 1, then recheck those four URLs. Who: owner (push), Claude (recheck).

3. **Named clients shown without confirmed permission (carried).** The homepage "Teams we have made gifts for" block names clients, the homepage, /about/ and /events/ mention Marriott and Infosys, and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/ names Six Senses about 12 times and says Eco Happy supplied them. The partner logo names also appear as image alt text (see Medium 2). Fix: owner confirms each name and permission, or the names come off the pages. Who: owner decides, Claude edits.

## Medium (grouped)

1. **International shipping: the policy page is silent (moved from High).** /faq/ and llms.txt say Eco Happy has sent orders abroad, priced by destination and weight and confirmed on WhatsApp. The owner confirmed this on 18 Oct. The Shipping & Returns page still describes delivery within India only and has no international line. The fix (in commit 69a6c61) is not live yet. Fix: add one sentence to the Shipping & Returns page, in the push. Who: owner approves wording, Claude edits.

2. **Empty alt text on 28 images (new count; yesterday said 3).** The homepage has 25 partner logos with alt="" (for example /assets/brand/partner-logos/partner-01-skretting.png). /about/ and /events/ each have 3 Instagram photos with alt="". Fix: give each logo its partner name as alt text, and describe each Instagram photo. Who: Claude, after the push.

3. **Product images under 800 px on the shortest side (carried).** 16 images across 8 products: mandala-book (690×630 and 560×935), seed-rakhi-evil-eye-band, seed-rakhi-lady-finger, seed-rakhi-pumpkin, seed-rakhi-spinach-and-bittergourd, recycled-paper-notebook-set-of-2, plantable-tricolour-flags-pack-of-30, customised-seed-pencils-50. Google Shopping needs at least 800 px. Who: owner (re-shoot or send originals), Claude (uploads once received).

4. **Too few product images.** /shop/for-artists/ (the target of the Wix colour-pencil redirects) has 2 images; the rule is at least 3. Who: owner (photos).

5. **Thin guides.** /blogs/plantable-kites-soaring-high/ has about 396 words and /blogs/zero-waste-birthday-gifts/ about 362 words (target 400 to 600). Who: Claude drafts, owner reviews the facts.

6. **No mail on the ecohappy.in domain (carried).** ecohappy.in still has no MX record (checked via Google DNS). Only the TXT verification record exists. Nothing live publishes an @ecohappy.in address; all contact points use contact@happypencils.in, which has a working MX, so nothing bounces today. Rule: do not publish hello@ecohappy.in until an MX record exists. This becomes Critical the moment such an address is published. Who: owner (DNS in Netlify), Claude (check before publishing).

## Low (grouped)

1. **Netlify forms: corrected reading.** Yesterday's High 2 said the forms are missing the Netlify attribute and may not be captured. The attribute is absent from the live HTML today, and per the earlier Netlify note, Netlify removes it at deploy time, so this suggests the forms are registered. It is not proof. Fix: submit one test enquiry and check it appears in Netlify Forms. Who: owner.

2. **Paddy Toran dispatch wording.** The product page says it ships within 7 working days, while the policy says 2 to 3. Check whether it is made to order and say so on the page. Who: owner confirms, Claude edits.

3. **Impact calculator example outputs.** The calculators show pre-filled example results (for example "5 kg plastic avoided, 12.5 kg CO2e avoided"), using published third-party emission factors. The Impact Ledger is still empty, and the OS rule says no impact number may appear without a ledger row. These are calculator outputs, not Eco Happy claims, so this is Low, but the owner should decide whether the examples stay. Who: owner decides.

4. **Diwali guide cites a news figure.** The 200-tonne waste figure in /blogs/diwali-gifts-and-hampers-why-eco-friendly-matters/ is quoted from local news, not Eco Happy data. It is sourced, so no action beyond keeping the source visible. Who: none.

5. **IndexNow key not found (carried).** No IndexNow key file or reference was found on the live site. It matters for Bing and ChatGPT search. Who: Claude (add key file, then verify in Bing Webmaster Tools).

6. **Quoted "Happy Pencils" in Google review text on /customisation/.** Quoted reviews, leave as they are. Who: none.

## Fixed since last report

Nothing is confirmed fixed live. Four items are fixed in the unpushed commits (High 1, High 2, Medium 1 and the Diwali wording). The slow product pages from yesterday (Medium 1 in the 15 Nov report) were fast today, so they were not reproduced.

## What's healthy

- All 81 sitemap URLs return 200. Today the slowest took 0.4 s from the cloud sandbox.
- www.ecohappy.in redirects to ecohappy.in in one 301 hop.
- The TLS certificate for ecohappy.in is valid until 21 Dec 2026 (35 days away), checked from the Mac.
- Checkout: create-order returns a live Razorpay order and key, verify-payment rejects a bad signature with 400, and checkout.js loads (200).
- AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows all, and it points to the sitemap index.
- 98 of 98 explicit redirect lines resolve to 200 in one hop or fewer, except the four colour-pencil lines in High 2.
- Every page has one H1, a canonical tag, Open Graph and Twitter tags, and a title and description within length. None are noindexed. All 81 pages carry LocalBusiness data.
- Product pages carry Product schema with offers, shippingDetails and hasMerchantReturnPolicy, and the schema price matches the visible price.
- Shipping facts agree across the Shipping & Returns page, the FAQ, product pages and llms.txt: ₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500, dispatch in 2 to 3 working days, delivery in 5 to 7 business days across India.
- Returns facts agree: sold products are not refundable or exchangeable, and defects go through support. Cash on delivery is not mentioned anywhere on the live site.
- No raw phone digits in visible text. All WhatsApp links use the same number.
- No @ecohappy.in address is published. The old brand name appears only inside quoted Google reviews.
- llms.txt is present and free of discontinued products. The retired products are absent from the sitemap, and their old URLs redirect to the successors.
- The homepage hero, logo, favicon and default OG image return 200. Product images all return 200.

## Not checked today

The full question-bank re-run (the 11 Nov position stands), heading order on every page, the missing SKU on the Diwali hamper, the product description word counts, and the Organization schema check on every page (only LocalBusiness was checked across the site).

## Tooling notes (not site defects)

- The Cowork scratch space on the Mac was full, so the citability audit script could not run (it needs the repo's content and data files), and no local build was possible. The checks above were run on the live HTML instead. Yesterday's note that the health script reports false Criticals still holds, and the health script was not run today.
- The health script still probes /products/ and /api/create-order, which are the wrong paths. Claude to update the script and growth/config.md.
- The checkout probe creates an unpaid order each run. Yesterday's note suggested a probe body that returns 400 without creating an order, which is an owner decision. This run used the body in the brief, as instructed.

## Top 3 actions for today

1. Owner: review the six unpushed audit commits and push once. This fixes the four Wix colour-pencil 404s (High 2), adds the international line to the Shipping & Returns page (Medium 1), and puts the Diwali guide live.
2. Owner: confirm or remove the named clients (High 3), and confirm the partner names so Claude can add them as alt text (Medium 2).
3. Owner: cancel or ignore the audit orders in the Razorpay dashboard (order_U0I9yoJnYrN0JS from 15 Nov and order_U0geZNWlA6s9vm from today). Then submit one test enquiry and check it appears in Netlify Forms (Low 1).
