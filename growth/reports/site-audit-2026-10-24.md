# Site Audit: Eco Happy (ecohappy.in), 2026-10-24

**Run mode:** cloud-only. The owner's Mac did not respond (device "vaibhavs-macbook-air-local" is not connected to this session), so the repo, growth folder, redirect file and yesterday's report could not be read. The report could not be saved to `growth/reports/` and is delivered here instead.

## Summary

The live site is up and healthy on availability, speed, checkout endpoints and AI-crawler access. One Critical issue: the contact address hi@ecohappy.in (printed on every page) has no mail server, so enquiries sent to it cannot be delivered. Two High items: a retired product page is still live instead of redirecting, and there is no privacy policy even though checkout collects personal details. Diff against yesterday's report was not possible.

**Status: CRITICAL.** Counts: Critical 1, High 2, Medium 8, Low 5.

## Critical (1)

- **hi@ecohappy.in has no MX record.** Found on about 40 pages (258 occurrences in the built HTML). DNS lookup for ecohappy.in MX returns no mail server. Mail to this address will bounce. Fix: owner either sets up email for ecohappy.in (add the MX records from the email provider in Netlify DNS) or changes the published address to contact@happypencils.in until that is done. Check: https://dns.google/resolve?name=ecohappy.in&type=MX. Who: owner.

## High (2)

- **Retired product still live.** /shop/desk-calendar-2024/ returns 200 with Product schema and an Offer (it is noindex and absent from the sitemap, which is correct). Expected a 301 to /shop/desk-calendar-2026/. Fix: add the redirect line in netlify/_redirects and remove the page. Who: owner to approve, Claude can make the edit once the repo is reachable.
- **No privacy policy.** /privacy/ returns 404 and no page links to it, while checkout collects name, email, phone and address. Fix: owner supplies or approves a privacy policy and it is linked from the footer. Claude will not write legal text without instruction. Who: owner.

## Medium (8)

- **Dispatch time contradicts shipping policy.** /shop/paddy-toran says "usually dispatched within 7 working days" and /shop/seed-rakhi-sunflower says "ships within 7 days". Policy page and FAQ say 2 to 3 working days. Owner fact needed: is 7 days a real product lead time? If yes, state it on the Shipping page too; if no, fix the two pages. Who: owner.
- **GSTIN on live llms.txt.** llms.txt publishes GSTIN 27BSBPK1519C1Z8. The project brief still lists the GSTIN as pending from the owner. Confirm the number is correct and matches the GST registration. Who: owner.
- **Raw phone digits in visible text.** /shop/EcoHappyDiwaliHamper shows "+91 94220 62333". Owner rule: no raw digits in visible text. Fix: replace with a "Chat on WhatsApp" link. Who: Claude (repo edit) after owner OK.
- **Old brand name in visible text.** /customisation/ reads "4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)". Fix: use "Eco Happy" once the Google Business Profile rename is done. Who: owner.
- **Suspicious SKU.** Product schema on /shop/recycled-paper-notebook-set-of-2 has sku "100", which looks like a fee or placeholder, not a SKU. Fix: correct the SKU. Who: owner (SKUs are owner-owned).
- **Meta description too short.** /shop/EcoHappyDiwaliHamper and /shop/for-artists are 117 characters (target 120 to 160). Editorial, so flagged only. Who: owner or Claude with approved wording.
- **Generic green claim in homepage title.** Title is "Eco Friendly Products In India | Eco Happy". "Eco friendly" needs substantiation under India's green-claims rules. Body copy is specific (newspaper and upcycled fabric), so the fix is a title that names the material. Who: owner decision.
- **Product images under 800 px.** 17 product pages have at least one image whose shortest side is below 800 px (lowest: /shop/plantable-tricolour-flags-pack-of-30 at 288 px; /shop/mandala-book at 560 px; /shop/seed-rakhi-lady-finger at 562 px). /shop/EcoHappyDiwaliHamper has only 2 images (minimum 3). Who: owner (photography list in the brief).

## Low (5)

- The logo file /assets/brand/logo-eco-happy.png is 415 KB. Convert to WebP and resize. Who: Claude.
- The 4.8 star / 157-review figure on /customisation/ is dated September 2026. Re-check it monthly. Who: owner.
- /admin/ (CMS login) is publicly reachable and noindexed. Confirm Netlify Identity is set so only the owner can sign in once enabled. Who: owner.
- IndexNow key file not found from the homepage HTML. Could not verify. Who: Claude.
- Impact calculator shows an em dash only as a JavaScript fallback for empty values, not in prose. No action.

## Fixed since last report

Unknown. Yesterday's report is in growth/reports on the Mac, which was not reachable.

## What's healthy

- All 79 sitemap URLs return 200. Slowest response 0.68 seconds (limit 3 seconds).
- www.ecohappy.in redirects to ecohappy.in in one 301 hop.
- An unknown URL returns a 404 with the branded page "Page not found | Eco Happy".
- Checkout: create-order returns 200 with an order id and amount 29900 paise (₹299 = ₹199 Mandala Book + ₹100 shipping, matching the page). verify-payment with a bad signature returns 400. Razorpay checkout.js returns 200. Note: this probe created one unpaid order record in Razorpay (order_TrmBxB955cK9F5). It is harmless but visible in the dashboard.
- AI crawlers (GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, bingbot) all receive 200 on /faq/. robots.txt allows all.
- llms.txt is present. Its shipping tiers (₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500), 2 to 3 working day dispatch, 5 to 7 day delivery and no-refund policy match the Shipping & Returns page.
- All 182 images on the site return 200, and every image has alt text.
- Every page checked has one H1, a canonical tag and a title of 30 to 60 characters. Two pages have short descriptions (see Medium).
- JSON-LD parses on every page checked. Organization and LocalBusiness appear on every page. Product price in schema matches the visible price on all product pages checked. All product offers include shippingDetails and hasMerchantReturnPolicy. No aggregateRating is copied from Google.
- Street address is identical everywhere it appears. All WhatsApp links use the same number.
- Legacy redirects work: /learn/ to /blogs/, /gifting/return-gifts/ to /gifting/seasonal/, /gifting/bulk-and-custom/ to /gifting/corporate/, /shop/desk-calendar-2026 with trailing-slash redirect.
- Thank-you, payment result and admin pages are noindexed.

## Not checked (skipped)

- Repo state, unpushed commits, git lock and push credentials. Deploy freshness could not be compared because GitHub access is not enabled for this session.
- Full _redirects table (71 lines). Only spot checks were run.
- Growth folder: question bank, impact ledger, content queue, yesterday's report diff, and the citability and health scripts.
- TLS certificate expiry. This sandbox routes HTTPS through a proxy, so the certificate it sees is not the site's own. Check the certificate in a browser.
- Question coverage (needs the question bank) and answer-block word counts.
- Connected computer: the bound Mac is named "vaibhavs-macbook-air-local", but the folder is /Users/jain/Documents/Araatrika. Confirm the right computer is linked.

## Top 3 actions for today

1. Fix mail for hi@ecohappy.in (add MX) or switch the published address to contact@happypencils.in. Enquiries are at risk now.
2. Approve and publish a privacy policy, since checkout collects personal details.
3. Confirm the 7-day dispatch on two products and the GSTIN. Reconnect the Mac so the repo, redirect and growth checks can run.
