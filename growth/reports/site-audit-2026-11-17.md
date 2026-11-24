# Site audit: 17 Nov 2026

Run: Tue 17 Nov 2026, scheduled, report-only. No site files were edited, nothing was committed or pushed, and no Netlify, Razorpay or DNS settings were changed. No keys, passwords or tokens were read or entered.

Side effect: the checkout probe (the body in the brief) created one more unpaid live Razorpay order, order_U18Erjq5TpWcqK (₹299 subtotal ₹100 shipping, The Happy Mandala Book). Owner: cancel or ignore audit orders in the Razorpay dashboard.

Method: all 81 sitemap URLs were fetched from the live site from the cloud sandbox and timed. Live HTML was grepped for contact, policy, claim, schema and SEO facts. The Mac was read with git only (no fetch, no changes). The two Python audit scripts were not run today (see Tooling notes). Product image sizes were not re-measured; the yesterday measurements are carried.

## Summary

The live site is healthy and fast: all 81 pages return 200 (slowest 0.6 s), checkout answers correctly, the bad-signature check returns 400, and all six AI crawler user agents get 200 on /faq/. Count today: 0 Critical, 3 High (all carried), 6 Medium groups, 4 Low groups. New since yesterday: one more unpushed commit (83818b2, the Pune Diwali waste post), 11 pages with titles of 61 to 65 characters, and the empty-alt count on live images rose from 28 to 31.

## Critical (0)

None.

## High (4)

1. **Live site is far behind the repo (carried, now 3 weeks old).** Local main is 7 commits ahead of GitHub and the live site. GitHub main and live are both d48b831 (26 Oct). Unpushed: 250be5b, a664936, 69a6c61, d5186e3, efaab7a, df89d15, 83818b2. The working tree is clean. Fix: owner reviews the batch and pushes once, under the once-a-day deploy rule. Who: owner.

2. **Four old Wix colour-pencil links return 404 (carried).** /shop/colour-pencils-set-of-2-boxes and /shop/seed-colour-pencils-set-of-2-boxes return 404 on the live site. Their redirects (public/_redirects, to /shop/for-artists/) are in commit 69a6c61 and are not pushed. Fix: push with item 1, then recheck. Who: owner (push), Claude (recheck).

3. **Named clients shown without confirmed permission (carried).** The live homepage, /about/, /events/ and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/ still name Marriott, Infosys and Six Senses. Fix: owner confirms each name and permission, or the names come off the pages. Who: owner decides, Claude edits.

4. **Deploy is stale against the brief's own standard (new framing of item 1).** Live content is 3 weeks behind the repo, so the 11 Oct audit fixes and the Diwali guide are still not visible to visitors. Fix: the same single push as item 1. Who: owner.

## Medium (grouped)

1. **International shipping is still missing from the live policy page (carried).** /faq/ and llms.txt describe orders sent abroad, but /shipping-and-returns/ has no international line (0 matches on the live page). The fix is in commit 69a6c61, not live. Who: owner approves wording, Claude edits (in the push).

2. **Empty alt text on 31 live images (up from 28).** 25 homepage partner logos (for example partner-01-skretting.png) and the Instagram photos on /about/ and /events/ have alt="". Fix: partner names as alt text, and a short description for each Instagram photo. Who: Claude, after owner confirms names (see High 3).

3. **Product images under 800 px on the shortest side (carried).** 16 images across 8 products: mandala-book, seed-rakhi-evil-eye-band, seed-rakhi-lady-finger, seed-rakhi-pumpkin, seed-rakhi-spinach-and-bittergourd, recycled-paper-notebook-set-of-2, plantable-tricolour-flags-pack-of-30, customised-seed-pencils-50. Google Shopping needs at least 800 px. Who: owner (re-shoot or send originals), Claude (uploads).

4. **Too few product images (carried).** /shop/for-artists/ (the target of the Wix colour-pencil redirects) has 2 images; the rule is at least 3. Who: owner (photos).

5. **Thin guides (carried).** /blogs/plantable-kites-soaring-high/ has about 396 words and /blogs/zero-waste-birthday-gifts/ about 362 words (target 400 to 600). Who: Claude drafts, owner checks the facts.

6. **No mail records on ecohappy.in (carried).** Google DNS still shows no MX record for ecohappy.in (only the Netlify verification TXT). Nothing live publishes an @ecohappy.in address; all contact points use contact@happypencils.in, which has working mail, so nothing bounces today. Rule: do not publish hello@ecohappy.in until an MX record exists. This becomes Critical the moment such an address is published. Who: owner (DNS in Netlify), Claude (check before publishing).

## Low (grouped)

1. **Title length on 11 pages.** Titles run 61 to 65 characters (target 30 to 60), for example /blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/, /blogs/what-indias-2026-plastic-rules-mean-for-corporate-gifting/, /shop/furbaby-premium-gift-box/, /shop/seed-rakhi-festive-kit/. Descriptions are within 120 to 160. Who: Claude, in the next content push.

2. **Paddy Toran dispatch wording (carried).** The product page says it ships within 7 days (schema says 7 working days), while the policy says 2 to 3 working days. The visible price (₹552) matches the schema. Check whether it is made to order and say so on the page. Who: owner confirms, Claude edits.

3. **Impact calculator examples and one dash.** The calculators show pre-filled example results (for example "12.5 kg CO2e avoided") from published third-party factors, while the Impact Ledger is still empty. Keep as calculator outputs, not Eco Happy claims; owner decides whether the examples stay. Also one em dash remains on /impact-calculator/. Who: owner decides; Claude removes the dash.

4. **Netlify forms not yet verifiable (carried).** The live HTML has no data-netlify attribute, which is expected until deploy, so this is not proof of a fault. Fix: after the push, submit one test enquiry and check it appears in Netlify Forms. Who: owner.

5. **IndexNow key not found on the live site (carried).** It matters for Bing and ChatGPT search. Who: Claude (add the key file, then verify in Bing Webmaster Tools).

6. **Certificate renewal window.** The TLS certificate for ecohappy.in is valid until 17 Dec 2026, about 30 days away. Not yet inside the 14-day alarm window. Netlify normally renews automatically; check the certificate again on 1 Dec. Who: owner (watch), Claude (recheck).

## Fixed since last report

Nothing is confirmed fixed live. Yesterday's four unpushed fixes are still unpushed, and the Diwali Pune post (83818b2) was added to the batch. Yesterday's note on the 5 s product-page spikes did not recur: the slowest page today took 0.6 s.

## What's healthy

- All 81 sitemap URLs return 200. Slowest 0.6 s from the cloud sandbox.
- www.ecohappy.in redirects to ecohappy.in in one 301 hop.
- Checkout: create-order returns a live Razorpay order and key (200). verify-payment rejects a bad signature with 400. checkout.js loads (200).
- Missing pages return a real 404 with the branded "We couldn't find that page" message.
- AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows all and points to the sitemap index. llms.txt returns 200.
- Phone and WhatsApp: every wa.me link uses the same number (919422062333) on all 236 links. No raw phone digits in visible text (the number appears only in LocalBusiness telephone data).
- Email: the only published address is contact@happypencils.in. No @ecohappy.in address is live.
- Product schema: all 47 product pages with schema carry offers, shippingDetails and hasMerchantReturnPolicy. Spot-checked prices match the visible price on mandala-book (₹199) and paddy-toran (₹552).
- Shipping facts agree on the live site: ₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500, dispatch in 2 to 3 working days, delivery in 5 to 7 business days in India.
- No live page shows a discontinued colour-pencil product for sale, and no "Cash on delivery" or "free shipping" contradiction was found.
- Every page checked has one H1, a canonical tag and structured data. No page is noindexed. Retired products are absent from the sitemap.

## Not checked today

The full question-bank re-run, the per-page product image sizes (carried from 16 Nov), the Organization schema check on every page, heading order on every page, and the homepage hero/OG image status (checked on 16 Nov, not repeated).

## Tooling notes (not site defects)

- The two Python audit scripts were not run today: the Mac's connected folder was the only place they could run, and the live site had to be grepped from the cloud sandbox instead.
- The health script still probes /products/ and /api/create-order, which are the wrong paths. Claude to update the script and growth/config.md.
- The checkout probe creates an unpaid order each run. Yesterday's note suggested a probe body that returns 400 without creating an order; this is an owner decision. This run used the body in the brief, as instructed.

## Top 3 actions for today

1. Owner: review the seven unpushed audit commits and push once. This fixes the four Wix colour-pencil 404s, adds the international line to the Shipping & Returns page, and puts the Diwali guides live.
2. Owner: confirm or remove the named clients (Marriott, Infosys, Six Senses), and confirm the partner names so Claude can add them as alt text.
3. Owner: cancel or ignore the audit orders in Razorpay (order_U18Erjq5TpWcqK today, plus the earlier ones). Then submit one test enquiry after the push and check it appears in Netlify Forms.
