# Site audit: 5 Nov 2026

Run: Thu 5 Nov 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site files were edited, nothing was committed or pushed, and no API keys, passwords or tokens were read or entered. The live site was mirrored (81 sitemap URLs) and checked, and the citability and health scripts were run against that mirror.

Notes on this run:
- The Mac's session disk was full, so the live mirror was written to /tmp on the Mac instead of inside the folder. Nothing was written to the owner's files except this report.
- The checkout probe was run as the task asks (mandala-book, quantity 1). It returned 200 with a live Razorpay order, order_TwNGxRFn1g9AB9 for ₹299 with buyer "Audit". Nothing was charged. Please cancel it and the earlier "Audit" test orders in the Razorpay dashboard.
- The health-check script reported 12 Critical items. All 12 are paths that no longer exist (/products/... and /workshops/). The script's list is out of date, so those results are false alarms and are not site defects.
- The certificate expiry could not be read reliably. Both the cloud and Mac shells see a sandbox proxy certificate, not the site's own, so this was not verified today.

Compared with the 3 Nov report, the most recent one: nothing on the site has changed. Origin, local and live are all d48b831 (26 Oct). The two High items from 3 Nov are still open.

## Summary

The site is up and matches the repo. All 81 pages return 200 and none is slow, checkout responds, and the AI crawlers are allowed. Count today: 0 Critical, 2 High, 7 Medium and about 6 Low (Low items grouped below). Nothing new, apart from the Diwali deadline, which is now 3 days away (8 Nov) with the two buyer answers still missing.

## Critical (0)

None. Checkout is working end to end as far as this run can test (order creation and signature rejection both behave correctly). Full payment testing with a real order still needs the owner.

## High (2)

1. The FAQ contradicts the India-only policy. Where: /faq/, the answer to "Do you ship outside India?" says "We have sent orders to customers abroad" (it appears both in visible text and in the FAQ schema). The Shipping & Returns page and the FAQ's own dispatch answer say delivery is within India. Fix: the owner states the real international position in writing, then Claude rewrites the answer or removes the question. Who: owner decides, Claude edits. (Carried from 30 Oct and 3 Nov.)

2. Named clients shown without verification. Where: the homepage "Teams we have made gifts for" block (partner logos, 19 in total, with display permission unconfirmed), and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/, which says Eco Happy supplied Six Senses Hotels Resorts Spas and names several properties. The brief's rule is that a named customer may appear only when it is verified and the customer has agreed. Fix: the owner confirms each name has permission and a source, or the logos and the blog claim come off the page. Who: owner decides, Claude edits. (Carried from 30 Oct and 3 Nov.)

## Medium (7 groups)

1. Diwali buyer questions still unanswered. Cash on delivery and the last order date for Diwali delivery are on no page. Diwali is 8 Nov, three days away. Fix: the owner gives both answers, Claude adds them to /faq/ and /gifting/seasonal/, and the owner then approves one push so they go live before 8 Nov. Who: owner, then Claude. (Carried; now urgent.)

2. Images with no alt text. Where: the homepage (25 images, mostly the partner logos and the Instagram strip), /about/ (3) and /events/ (3). Fix: Claude adds descriptive alt text. Who: Claude.

3. Diwali hamper incomplete. Where: /shop/ecohappydiwalihamper/. It has no SKU (missing from the Product schema), no FAQs, and only one image. Fix: owner supplies the SKU and two or more photos; Claude adds the FAQs. Who: owner, then Claude. (Carried.)

4. Paddy Toran shipping. The product page says "ships within 7 days", longer than the 2 to 3 working day dispatch on the rest of the site. It may be a deliberate exception. Fix: owner confirms. Who: owner. (Carried.)

5. Thin guides and unsupported green claims. Where: guides under 400 words, including zero-waste birthday gifts (35 words), plantable kites (98), sustainable stationery for resorts (118), international zero-waste day (230), understanding labels (287), the greenwashing guide (302), small businesses carbon footprint (359) and the 2026 embracing sustainability guide (342). Several sentences make green claims with no material, number or source, for example "A sustainable gift is one that doesn't end up in a landfill within a month of being opened." Fix: Claude expands or merges these (Sprint 3A) and removes or rewords unsupported claims. Who: Claude; owner confirms any supplier claims.

6. Product images below the Google Shopping bar and products with fewer than three images. About 12 images are under 800 px on the shortest side (mandala books, seed rakhis, recycled notebook set, plantable tricolour flags). About 9 products have fewer than three images (for example the Diwali hamper, mandala book, multicolour laptop sleeve, paddy toran, plantable kites, seed rakhi festive kit and sunflower, upcycled cloth bags of 5 and 10). Fix: owner supplies larger and extra photos. Who: owner.

7. Product descriptions outside the target length. About 20 product descriptions sit outside the 150 to 300 word target, and about 15 products have only one FAQ (target 3 to 5). Who: Claude, in the Sprint 3A pass.

## Low

- The "Happy Pencils" name is still visible on /customisation/ in the summary line "4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)". The verbatim review quotes can stay. Who: owner decides the wording.
- The GSTIN 27BSBPK1519C1Z8 appears in llms.txt and the GST line. The brief still lists the GSTIN as pending from the owner. Please confirm it is the owner's real number. Who: owner.
- The retired product mandala-books-set-with-colour-pencils is correctly noindexed, absent from the sitemap and 301'd. But the internal config's TOP_PRODUCTS list still names it, so the owner needs to name a replacement. Who: owner.
- The home meta description is 108 characters (target 120 to 160). Who: Claude.
- An em dash appears in the impact-calculator page source (not in visible text). Who: Claude.
- ecohappy.in itself has no mail record (MX). No ecohappy.in address is published, so nothing bounces today. Any future ecohappy.in address needs MX first. Who: owner, before publishing any such address.
- The health-check script's page list is out of date (see the notes above), and it needs updating before its output can be trusted. Who: Claude.

## Fixed since last report

Nothing. No commits have gone live since 26 Oct.

## What's healthy

- Availability: all 81 sitemap URLs return 200. The slowest took 0.71 seconds. The branded 404 page works. The sitemap index is live.
- Redirects: www.ecohappy.in goes to ecohappy.in in one 301. The retired product redirects to /shop/mandala-book/. The 120 lines in _redirects were not all re-resolved this run; earlier samples all resolved in one hop.
- Checkout: checkout.js returns 200. create-order returns 200 with a live order ID and the correct amount (₹199 product plus ₹100 shipping). verify-payment rejects an invalid signature with 400.
- AI and search access: GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all get 200 on /faq/. robots.txt allows them and lists the sitemap. llms.txt is live.
- Structured data: all 81 pages carry JSON-LD. 43 product pages have Product schema with shippingDetails and hasMerchantReturnPolicy. 61 pages have FAQPage schema. 17 blog posts carry Article schema. The product price match was verified on 3 Nov (43 of 43) and was not repeated today.
- Policy consistency: the shipping tiers match across the policy page, product pages and the FAQ (₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500). A product showing "Free shipping" (the ₹1,599 bedsheet) is consistent with the policy.
- Contact: all published addresses are contact@happypencils.in, which has a working mail record (Zoho). WhatsApp uses one number (wa.me/919422062333) across 236 links. No raw phone digits appear in visible text.
- Impact numbers: the homepage and calculators use published third-party emission factors, labelled as illustrative. No Eco Happy-specific impact figure was found on any page. The Impact Ledger is still empty, so none may be added.
- Repo: origin, local and live are all d48b831 and nothing is waiting to push. A spot check of a recent blog post (the Maharashtra flower-ban post) confirms the live site is current.

## Top 3 actions for today

1. Owner: answer cash on delivery and the Diwali last order date (Medium 1), and state the real international shipping position (High 1). Then approve one push before 8 Nov so the answers go live.
2. Owner: confirm or remove the named clients (High 2), and cancel the "Audit" test orders in Razorpay, including order_TwNGxRFn1g9AB9 for ₹299. Tell Claude whether the daily checkout probe should keep creating orders.
3. Claude, next run: add alt text to the homepage, About and Events images (Medium 2), and update the health-check page list so it stops reporting false 404 criticals.
