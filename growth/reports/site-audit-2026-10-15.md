# Eco Happy site audit: 15 Oct 2026

Run: Thu 15 Oct 2026, about 04:20 to 04:45 UTC (09:50 to 10:15 IST). Scheduled and report-only. The Mac was reachable. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited. No API keys were read or entered.

Note on the checkout probe: the create-order check sent the valid test order the task asks for. The live function returned 200 with the live key and created an unpaid order (order_To3IQpddV1QJ3s, ₹299, buyer name "Audit"). Nothing was charged. This is the third "Audit" test order this week, so please cancel or ignore them in the Razorpay dashboard.

## Summary

The site is up, fast enough and the checkout answers. Today's count is 1 Critical, 2 High, 7 Medium and 6 Low. The Critical is the same as every day this week: hi@ecohappy.in still has no mail records. Nothing new broke since 13 Oct. Two things improved: the raw phone digits on the Contact page are gone from live text, and the Children's Day post is now live. The High items are the "hand-made / women-led" overclaim and the vague green claims. The fix for the first is already committed on the Mac but not pushed.

## Critical (1)

1. **hi@ecohappy.in cannot receive email.**
   - Where: footer and business details on every page, Contact, FAQ, Shipping & Returns. Checked on dns.google at about 04:25 UTC: ecohappy.in has no MX record. The only TXT record is Google's site verification.
   - Fix: set up a mailbox (Zoho works, as happypencils.in already uses it), then add its MX and SPF records in Netlify DNS. Stopgap: reply "use contact@happypencils.in" and Claude switches the published address.
   - Who: owner (mailbox and DNS). Claude does the stopgap swap if you choose it.

## High (2)

1. **"Hand-made by Eco Happy's women-led team in Pune" overclaims, live on about 80 pages.** It is on the home page, About, Events, Contact, FAQ, the gifting pages, Terms, the blog posts and nearly every product page. Several items look bought in or assembled (Cutlery Kit, Reusable Tea Infuser, Bamboo Toothbrush, Furbaby Gift Box). llms.txt also says "hand-made in Pune, India, by a women-led team since 2017".
   - Status: the wording fix ("packed in Pune") is already committed locally as f9922cb, not pushed. Live is still the old wording.
   - Fix: owner pushes once. After the push, Claude checks that llms.txt and the About page also dropped the claim. Owner still needs to confirm the list of bought-in or assembled products so the wording stays accurate.
   - Who: owner (push, product facts), then Claude (anything left over).

2. **Vague green claims on live pages.** Footer on every page ("Plantable stationery and eco-friendly gifts"); /shop/ and /shop/all-products/ ("42 eco-friendly products"); Bamboo Toothbrush ("BIODEGRADABLE BAMBOO HANDLE" with no conditions); Terms ("All products are made with sustainability in mind"); Shipping & Returns ("materials chosen for their environmental impact"). The brand's own greenwashing rules require each claim to name the material and be sourced.
   - Fix: name the material instead (for example "made from seed paper, recycled newspaper and upcycled fabric"). The Terms and Shipping & Returns sentences are policy text and need your instruction.
   - Who: owner (OK and policy wording), then Claude (edits).

## Medium (7)

1. **Product photos below Google Shopping's 800 px minimum** (first image, measured on the Mac): advanced-mandala-book-with-colour-pencils, beginners-mandala-book-with-colour-pencils (756×756), customised-seed-pencils-50 (720×720), mandala-book (690×630), for-artists (690×630), recycled-paper-notebook-set-of-2 (720×1280), seed-rakhi-lady-finger (750×1000), seed-rakhi-pumpkin (707×1000). Carried over. Who: owner (photography).
2. **Many product images have no alt text** (about 40 product pages, found by the citability script). Who: Claude, once the photo list is settled.
3. **For-artists product page has only 2 images**, and about 10 products have fewer than 3 (carried over). Who: owner (photography).
4. **Delivery line on product pages skips dispatch time.** The price line says "delivery in 5-7 business days across India" and does not mention the 2 to 3 working days for dispatch. Carried over. Who: owner OK, then Claude.
5. **Pawfect Desk Calendar page says "ships from stock"** but the schema says MadeToOrder and the page is custom-printed with the buyer's photos. Who: owner (print time), then Claude.
6. **Thin blog post.** zero-waste-birthday-gifts has about 361 words. Six guides have no cover image. Who: Claude drafts, owner approves.
7. **Question bank and TOP_PRODUCTS.** TOP_PRODUCTS in config still lists the retired mandala-books-set-with-colour-pencils. Owner to name a replacement. Question coverage was not re-scored today; statuses carry from 11 Oct because no page that answers a buyer question changed except the wording above.

## Low (6)

1. **www.ecohappy.in takes two hops** (http → https://www → apex). The https www step is one hop. Who: Claude (low priority).
2. **/404.html returns 200** when requested directly. The real missing-page URL returns 404 correctly. Who: Claude.
3. **/indexnow.txt returns 404**, so the IndexNow key file is missing. Who: Claude.
4. **Customisation page still shows the old name** in the review line ("4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)"). Who: Claude, once the GBP rename is decided.
5. **Old colour-pencil links land on a page that says colour pencils are no longer sold.** /product-page/happy-colour-seed-pencils-2-boxes and /product-page/happy-colour-pencils-2-boxes redirect to /shop/for-artists/. Who: owner, to say where these should go.
6. **Organization priceRange** (₹99–₹2,999 in the last report) was not re-checked today. Prices now run from ₹75 to ₹1,599. Who: Claude.

## Tool warnings (not site problems)

The site health script reported 12 Critical items. All are false positives from out-of-date paths in the script: it probes /products/<slug>/ (the live shop uses /shop/<slug>/), and it probes /api/create-order and /api/verify-payment (the live functions are /.netlify/functions/create-order and /verify-payment). Checked by hand, every product page, the payment functions and the redirects work. The script also counts one-hop redirects to /shop/ as chains. Who: Claude (update the script's paths in config.md and the script).

## Fixed since last report

- The raw phone digits on the Contact page are gone from visible text. The page now says "Call our Pune team" (live).
- The Children's Day post (/blogs/childrens-day-gifts-beyond-the-toy-aisle/) is now live.
- The "Abhishek Menon" sign-off is absent from every live page checked.
- The Netlify form markers are no longer served, so the forms look registered with Netlify.
- Razorpay keys are set: create-order answers 200 with the live key, and verify-payment rejects a bad signature with 400.

## What's healthy

- **Availability:** all 77 sitemap URLs return 200. Timings from the cloud were 0.4 to 1.0 s. A missing URL returns 404.
- **Domain and TLS:** ecohappy.in serves a Let's Encrypt certificate valid to 21 Dec 2026 (checked from the Mac).
- **Redirects:** all 95 lines in public/_redirects return 200 within one hop when followed from the Mac.
- **Images:** the favicon, the OG image, the logo and the home hero return 200.
- **Checkout:** create-order returns 200 with a live key; verify-payment rejects a bad signature with 400; checkout.js returns 200.
- **AI crawlers:** GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot each get 200 on /faq/. robots.txt allows them and lists the sitemap.
- **Schema:** JSON-LD parses on every live page checked. All 42 product pages have Product schema with a price, availability, shipping details and a merchant return policy. Retired colour pencils are absent from the sitemap.
- **Titles and canonicals:** every live page checked has one H1, a canonical tag and an OG image.
- **Shipping facts** agree on every page checked: ₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500. The ₹1,599 bedsheet's "Free shipping" line is correct.
- **Contact:** every WhatsApp link uses the same number. No COD mention anywhere.
- **Deploy:** the live site matches GitHub main (b1451b3). One commit (f9922cb) is waiting on this Mac and needs one push.

## What was not run

- The citability script ran on the Mac against a live copy of the site, not a local build. Its 279 findings are summarised above.
- Question-coverage re-scoring (growth/question-bank.md) was not re-run today.

## Top 3 actions for today

1. **Owner (Critical):** make hi@ecohappy.in receive mail (Zoho, then MX and SPF in Netlify DNS), or reply "use contact@happypencils.in" and Claude switches the address.
2. **Owner (High):** push f9922cb once so the "packed in Pune" wording goes live, and send the list of bought-in or assembled products. Then cancel the "Audit" test orders in Razorpay and place one small real order to test checkout end to end.
3. **Owner (High):** say whether the green-claim wording on the footer, /shop/ and the Bamboo Toothbrush page can be reworded to name the material, and say whether the Terms and Shipping & Returns sentences can change.
