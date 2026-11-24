# Site audit: 9 Nov 2026

Run: Mon 9 Nov 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site files were edited, nothing was committed or pushed, and no API keys, passwords or tokens were read or entered. One side effect to know about: the checkout probe created an unpaid test order (see Critical).

## Summary

The site is up and matches the repo (last deploy 26 Oct, nothing waiting to push). Count today: 0 Critical, 2 High (both carried from earlier reports and still open), about 7 Medium groups and 6 Low. Since yesterday nothing was deployed, alt text on the homepage, About and Events images is now present (it was open on 5 Nov), and Diwali (8 Nov) passed yesterday, so Diwali wording on the site is now out of date.

## Critical (0)

None. Checkout works end to end as far as this run can test: order creation returns the right amount and signature rejection behaves correctly. A real payment test still needs the owner.

Note on the checkout probe: each run creates a live Razorpay order. Today it created order_Ty1wVgQpmU1Pb9 (₹299 = ₹199 product + ₹100 shipping, buyer "Audit"). Nothing was charged, but the order sits in the Razorpay dashboard. The 5 Nov probe created order_TwNGxRFn1g9AB9. Owner: cancel or ignore these, and decide whether the daily probe should keep creating orders.

## High (2)

1. The FAQ says the shop has sent orders abroad. Where: /faq/, answer to "Do you ship outside India?" ("We have sent orders to customers abroad", also in the FAQ schema). Shipping & Returns and the rest of the site say delivery is within India. Fix: the owner states the real international position in writing, then Claude rewrites or removes the answer. Who: owner decides, Claude edits. (Carried from 30 Oct, 3 Nov and 5 Nov.)

2. Named clients shown without confirmed permission. Where: the homepage "Teams we have made gifts for" block (19 partner logos, display permission unconfirmed), and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/, which says Eco Happy supplied Six Senses Hotels Resorts Spas and names several properties. Fix: the owner confirms each name has permission and a source, or they come off the page. Who: owner decides, Claude edits. (Carried.)

## Medium

1. Diwali has passed but Diwali wording is still live. 15 pages mention Diwali, several with wording such as "Diwali falls on 8 November" or "before Diwali on Sunday, 8 November". The buyer questions (cash on delivery, last order date for Diwali delivery) still appear on no page. Fix: the owner chooses whether festive pages say Diwali is over and point to the next season, or stay evergreen; Claude then edits the wording. Who: owner decides, Claude edits. (Carried from 5 Nov, now overdue.)

2. The Diwali hamper product is incomplete. /shop/ecohappydiwalihamper/ has no SKU (so it is missing from the Product schema), one image, no product FAQs, and a 64-word description (target 150 to 300). Fix: the owner supplies a SKU and at least two more photos; Claude adds FAQs and expands the description. Who: owner, then Claude. (Carried.)

3. Thin guides and unsupported green claims. Guides under 400 words: zero-waste birthday gifts (35 words), plantable kites (98), sustainable stationery for resorts (118), international zero-waste day (230), understanding labels (287), the greenwashing guide (302), the 2026 embracing sustainability guide (342), and the small business carbon footprint guide (359). Several sentences make green claims with no material, number or source, for example seven such sentences in the "what are sustainable gifts" guide, two in the resorts guide, three in the greenwashing guide, plus one each in the FAQ and Terms. Fix: Claude expands or merges these under Sprint 3A, and rewrites claims as specific, sourced statements or removes them. Who: Claude; the owner confirms any supplier facts.

4. Product photos. About 12 images are below the 800 px Google Shopping minimum, for example mandala-book (690×630 and 560×935), customised-seed-pencils-50 (720×720), the mandala book sets, plantable tricolour flags, the recycled paper notebook set and several seed rakhi bands. About 9 products have fewer than three images, including the Diwali hamper, mandala books, multicolour laptop sleeve, paddy toran, plantable kites, seed rakhi festive kit and sunflower, and upcycled cloth bags (sets of 5 and 10). Fix: the owner supplies larger and extra photos. Who: owner. (Carried.)

5. Product descriptions and FAQs short of target. About 20 product descriptions are outside the 150 to 300 word target (for example bamboo toothbrush 82 words, DIY animal keychain 114, cutlery kit 114, foldable cloth bag 131, mandala book 138). Four products have only one FAQ (upcycled bedsheet, both upcycled cloth bag sets, upcycled patchwork fabric), and the upcycled patchwork fabric answer block is only 14 words. Who: Claude, Sprint 2A to 2G.

6. Paddy Toran dispatch time. The product page says "usually dispatched within 7 working days", while the rest of the shop and the policy say 2 to 3 working days. It may be deliberate for this item. Who: owner confirms.

## Low

- "Happy Pencils" is still visible on /customisation/ in the stat line "from 157 Google reviews for Happy Pencils (Eco Happy)". Verbatim review quotes can keep the old name. Who: owner decides the wording.
- The GSTIN 27BSBPK1519C1Z8 is printed in llms.txt, but the brief still lists the GSTIN as pending from the owner. Who: owner confirms it is the real number.
- ecohappy.in has no mail record (MX). No ecohappy.in address is published (all contact points use contact@happypencils.in, 87 links), so nothing bounces today. Add MX, SPF and DMARC before any ecohappy.in address goes on the site. Who: owner.
- The retired product mandala-books-set-with-colour-pencils is correctly redirected and noindexed, but the internal TOP_PRODUCTS list still names it. Who: owner names a replacement. (Carried; not re-checked today.)
- The SSL certificate expiry could not be read. The sandbox only sees its own proxy certificate. Who: owner checks in Netlify that the certificate is active and renewing.

## Fixed since last report

- Alt text on the homepage, About and Events images: every image on the live site now carries an alt attribute (this was open on 5 Nov).
- Nothing else. No commits have gone live since 26 Oct.

## What's healthy

- Availability: all 81 sitemap URLs return 200 from the cloud shell, the slowest in 0.73 seconds. The branded 404 page works.
- Redirects: www.ecohappy.in goes to ecohappy.in in one 301. All 100 lines in public/_redirects resolve to a final 200 with no chains. Retired desk-calendar-2024 and mandala-books-set-with-colour-pencils both 301 to live pages.
- Checkout: checkout.js returns 200. create-order returns 200 with the correct amount. verify-payment rejects an invalid signature with 400 and returns 405 to a GET.
- Prices: the Product schema price equals the sale ("Now") price shown on all 43 product pages, and shippingDetails and hasMerchantReturnPolicy are present on all 43. An automated price warning was a false alarm: the pages show the crossed-out "Was" price first.
- AI and search access: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows them and lists the sitemap. llms.txt is live and mentions no discontinued products.
- SEO basics: all 81 pages have a title of 30 to 60 characters, a description of 120 to 160 characters, one H1 and a canonical on https://ecohappy.in. The homepage has Organization and LocalBusiness schema, /faq/ has FAQPage, and blog posts have Article and BreadcrumbList. All JSON-LD parses.
- Contact: one WhatsApp number is used across 236 links, and no raw phone digits appear in visible text.
- Shipping copy agrees with the policy on every page checked: ₹100 up to ₹1,000, ₹150 up to ₹1,500, free above that, dispatch in 2 to 3 working days, delivery in 5 to 7 business days.
- Repo: local main, origin/main and live are all d48b831 (26 Oct), the working tree is clean, and nothing is waiting to push.
- Images: the logo, default OG image, home hero, favicon and apple-touch icon all return 200, and the first image of the sampled product returns 200.

## Question coverage

The FAQ answers the main buyer questions: whether seed pencils grow, which seeds are used, sprouting time, materials, shipping cost, delivery time, returns, customisation, bulk minimums, payment and contact. Two gaps: cash on delivery is not mentioned anywhere (the owner must say whether it exists), and the Diwali last-order date is on no page. International shipping is contradicted (High 1). growth/question-bank.md was not re-checked today.

## Owner facts needed

International shipping position. Whether cash on delivery exists. Permission for each named client and partner logo. Diwali hamper SKU. GSTIN confirmation. Paddy Toran dispatch time. Whether to keep the daily checkout probe creating orders.

## Notes on this run (tooling, not site defects)

- The Mac health script still checks retired paths (/products/..., /workshops/, /learn/) and a default payment path (/api/create-order) that does not match the live site (/.netlify/functions/create-order). Its 12 Critical results and its payment 404s are false alarms. Claude to update growth/config.md and the script's page list.
- The Mac citability script had no built dist folder, so its Mode B checks ran against nothing. Its two High items (robots.txt and sitemap) were artifacts. Today's SEO and schema checks were run directly on the live pages.

## Top 3 actions for today

1. Owner: write down the real international shipping position (High 1) and confirm or remove the named clients (High 2). Then decide whether an update goes out this week, since nothing has changed live since 26 Oct and Diwali has passed.
2. Owner: cancel or ignore the unpaid test orders in Razorpay (order_Ty1wVgQpmU1Pb9 today, order_TwNGxRFn1g9AB9 from 5 Nov, and any earlier "Audit" orders), and tell Claude whether the daily checkout probe should keep creating orders.
3. Claude, next run: fix the health-check paths, and update the Diwali wording once the owner picks an approach. Then start the Sprint 3A guide expansions and the product FAQ and photo gaps.
