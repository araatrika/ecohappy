# Eco Happy site audit: 13 Oct 2026 (second run of the day)

Run: Tue 13 Oct 2026, about 07:23 to 08:00 UTC (12:53 to 13:30 IST). Scheduled and report-only. The Mac was reachable the whole run. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited. No API keys were read or entered.

Note: a report named site-audit-2026-10-13.md was already in this folder when this run finished (written 07:53 UTC by another run of the same routine). This report is saved beside it under a -b suffix so neither overwrites the other. Both runs found the same main issues.

Note on the checkout probe: this run sent the valid test order the stored task asks for. The live create-order function returned 200 with a live Razorpay key and created an unpaid order (order_TnJhNuwsadnBaQ, ₹299, buyer name "Audit"). Nothing was charged. Please check the Razorpay dashboard and cancel or ignore it. The other run this morning also sent one, so there may be two.

## Summary

The site is up and fast: all 76 sitemap pages return 200 (slowest about 0.6 s from the cloud), checkout answers, verify-payment rejects a bad signature, and all AI crawlers get 200. Today's count is 1 Critical, 2 High, 6 Medium and 6 Low. The Critical is the same as every day this week: hi@ecohappy.in still has no mail records, so mail to it bounces. Nothing new is broken. The main new item is that the automation cannot push to GitHub, so the one local commit waiting (the Children's Day post) can only go live when the owner pushes.

## Critical (1)

1. **hi@ecohappy.in cannot receive email.**
   - Where: footer and business details on every page, Contact, FAQ, Shipping & Returns, and the Pawfect calendar page. Checked on dns.google at about 07:52 UTC: there is no MX record. The only TXT record is Google's site verification.
   - Fix: set up a mailbox (Zoho works, as happypencils.in already uses it), then add its MX and SPF records in Netlify DNS. Stopgap: reply "use contact@happypencils.in" and Claude switches the published address.
   - Who: **owner** (mailbox and DNS). Claude does the stopgap swap if you choose it.

## High (2)

1. **"Hand-made by Eco Happy's women-led team in Pune" overclaims on 49 product pages.** It also appears on the home page, About, Events, Customisation, the gifting pages, the FAQ and llms.txt ("manufactures what it sells"). Several items look bought in or assembled (for example Cutlery Kit, Reusable Tea Infuser, Bamboo Toothbrush, Furbaby Gift Box), and the Paddy Toran page says both "women-led production team" and "Handcrafted by Rural Artisans".
   - Fix: send the list of products that are bought in, assembled or made in-house. Claude then rewords those pages, the home-page stat and llms.txt (for example "assembled and packed in Pune").
   - Who: **owner** (facts), then **Claude** (wording).

2. **Vague green claims on live pages.** Footer on every page ("Plantable stationery and eco-friendly gifts"); /shop/ and /shop/all-products/ ("42 eco-friendly products"); Bamboo Toothbrush ("BIODEGRADABLE BAMBOO HANDLE" with no conditions); Shipping & Returns ("materials chosen for their environmental impact"). The brand's own greenwashing rules require each claim to name the material and be sourced.
   - Fix: name the material instead (for example "made from seed paper, recycled newspaper and upcycled fabric"). The Shipping & Returns sentence is a policy page and needs your instruction.
   - Who: **owner** OK, then **Claude**.

## Medium (6)

1. **Raw phone digits in visible text on the Contact page.** "+91 94220 62333" appears in the WhatsApp card. The owner rule (19 Sep) is no raw phone digits in visible text; the WhatsApp button links are fine. Fix: show "Chat on WhatsApp" only, keeping the link. Who: **Claude**.

2. **Commit waiting, and the automation cannot push.** Local main is one commit ahead of GitHub: aa07b21 "add blog post on Children's Day gifts beyond the toy aisle" (12 Oct). There is also an uncommitted change to src/layouts/BaseLayout.astro (+13 lines) that was not made by this audit. A dry-run push from the Mac returns "could not read Username for 'https://github.com'", so scheduled runs have no GitHub credentials and cannot push. The live site matches GitHub main (the Children's Day post is absent live, as expected). Fix: owner reviews the post and the header change, then pushes once. Who: **owner**.

3. **Delivery line on product pages skips dispatch time.** The price line says "delivery in 5-7 business days across India" and does not mention the 2 to 3 working days for dispatch, which the FAQ and Shipping & Returns give. Carried over from 11 Oct. Who: owner OK, then **Claude**.

4. **Product photos below Google Shopping's 800 px minimum** (first image, measured today): mandala-book (690×630), for-artists (690×630), recycled-paper-notebook-set-of-2 (720×1280), seed-rakhi-lady-finger (750×1000), seed-rakhi-pumpkin (707×1000). Carried over. Who: **owner** (photography).

5. **Checkout not yet tested end to end.** The API answers correctly and the keys are live, but no real payment has been made since the keys were set. Who: **owner**, to place one small real order and confirm the invoice and the "orders" form entry.

6. **Thin blog post.** zero-waste-birthday-gifts has about 361 words including page furniture, so article text is still short. Carried over. Who: **Claude** drafts, owner approves.

## Low (6)

1. **Organization priceRange says ₹99–₹2,999**, but products run from ₹75 to ₹1,600. Who: **Claude**.
2. **/404.html returns 200** when requested directly, so the error page is also served as a normal page. Carried over. Who: **Claude**.
3. **/indexnow.txt returns 404**, so the IndexNow key file is missing. Carried over. Who: **Claude**.
4. **http://www.ecohappy.in takes two hops** (to https://www, then to the apex). The https www redirect is one hop. Who: **Claude** (low priority).
5. **Customisation page still shows the old name** in the review line ("4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)"). Who: **Claude**, once the GBP rename decision is made.
6. **Old colour-pencil links land on a page that says colour pencils are no longer sold.** /product-page/happy-colour-seed-pencils-2-boxes and /product-page/happy-colour-pencils-2-boxes redirect to /shop/for-artists/, which says "We no longer sell colour pencils, so bring your own." The redirect works, but the destination is not a colour-pencil page. Who: **owner** to say where these should go.

Also carried over, not re-measured today: Paddy Toran "ships within 7 days" while in stock (owner confirms stock); recycled notebook SKU "100" (owner confirms); 35 of 42 product answer blocks under 40 words; logo file size; Paddy Toran and Desk Calendar paper wording (owner).

## Fixed since last report

- "Three quick calculators" now correct on the home page (no longer found).
- "Abhishek Menon" sign-off no longer appears on any live page.
- The one em dash in the old impact-calculator text is in script code, not visible text.

## What's healthy

- **Up and fast:** all 76 sitemap URLs return 200. Home page about 0.8 s, slowest product page about 0.6 s.
- **Branded 404:** a missing URL returns 404.
- **Domain and TLS:** ecohappy.in serves a certificate valid to 21 Dec 2026 (checked from the Mac). The cloud check showed a proxy certificate and was not used. https://www.ecohappy.in → ecohappy.in is one 301 hop.
- **Redirects:** all 84 single-page redirects in public/_redirects return 301 and end at a 200 in no more than one hop. Wildcard rules were not tested individually.
- **Images:** all 143 image files used on live pages return 200, including the logo, OG image and product photos.
- **Checkout:** create-order returns 200 with a live key (see the note at the top). verify-payment rejects a bad signature with 400. Razorpay's checkout.js returns 200.
- **Forms:** the Netlify form markers are gone from live pages, so the forms are registered.
- **Schema:** all 42 product pages have a Product schema whose price matches the visible sale or list price, with shipping details and a merchant return policy. JSON-LD parses on every page checked. The FAQ page has FAQPage schema. The home page has Organization, LocalBusiness and WebSite schema.
- **Retired products:** the old colour-pencil set is noindex and absent from the sitemap.
- **Shipping facts agree everywhere checked:** ₹100 up to ₹1,000, ₹150 from ₹1,000 to ₹1,500, free above ₹1,500 (site.json, Shipping & Returns, llms.txt, and the per-product shipping line). Dispatch 2 to 3 working days. Returns: no refunds except defects. No "COD" anywhere.
- **AI crawlers:** GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot each get 200 on /faq/. robots.txt allows them.
- **WhatsApp:** every WhatsApp link uses the same number. Contact email domain still lacks MX (Critical above).
- **Impact numbers:** none beyond the ledger's entries found on the pages checked.
- **Deploy freshness:** the live sitemap matches the 76 pages of GitHub main (b1f472d), and the unpushed Children's Day post is not live, as expected.

## What was not run

- The citability audit script on the Mac: it needs a local build of dist/ and the Mac repo has an uncommitted file, so the same checks were run against the live HTML from the cloud instead.
- The site health script: its paths are out of date (noted 12 Oct).
- The question-coverage step (growth/question-bank.md): not re-run today.

## Top 3 actions for today

1. **Owner (Critical):** make hi@ecohappy.in receive mail (Zoho, then MX and SPF in Netlify DNS), or reply "use contact@happypencils.in" and Claude switches the address.
2. **Owner:** check the Razorpay dashboard for the unpaid "Audit" order (order_TnJhNuwsadnBaQ) and cancel or ignore it. Then place one small real order to test checkout end to end.
3. **Owner:** review the Children's Day post (aa07b21) and the BaseLayout.astro change on the Mac, then push once, since automation cannot push. Send the list of bought-in or assembled products so Claude can fix the women-led and green-claim wording in one batch.

Owner facts still needed: which products are bought in or assembled; Paddy Toran stock; desk calendar paper; the notebook SKU; where the old colour-pencil links should go; whether the Shipping & Returns green sentence can be reworded.
