# Eco Happy site audit: 16 Oct 2026

Run: Fri 16 Oct 2026, about 06:46 to 07:00 UTC (12:16 to 12:30 IST). Scheduled and report-only. The Mac was reachable. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited. No API keys or secrets were read or entered.

Note on the checkout probe: the create-order check sent the valid test order from the task. The live function returned 200 with the live-mode key and created one more unpaid order (order_ToUF3Da2VzwceX, ₹299, buyer name "Audit"). Nothing was charged. Please cancel or ignore the "Audit" test orders in the Razorpay dashboard.

## Summary

The site is up, fast and the checkout answers. Today's count is 1 Critical, 3 High, 9 Medium and 7 Low (the three Highs are a stale live deploy, the "hand-made" overclaim and vague green claims). The Critical is unchanged from yesterday: hi@ecohappy.in still has no mail records. New since yesterday: the live site is several commits behind GitHub main, so the wording fixes from 15 Oct are not live yet.

## Critical (1)

1. **hi@ecohappy.in cannot receive email.** Where: 81 mailto links across the live site (footer, Contact, FAQ, Shipping & Returns, product pages). dns.google MX lookup for ecohappy.in returns no MX record; the only TXT record is Google's site verification. Fix: create a mailbox (Zoho works, as happypencils.in already uses it) and add its MX and SPF records in Netlify DNS. Stopgap: reply "use contact@happypencils.in" and Claude switches the published address. Who: owner.

## High (3)

1. **Live site is behind GitHub main (stale deploy).** GitHub main and local main are both 38c177c (15 Oct, 19:49 IST), with nothing waiting locally. The live site still serves the older build: "hand-made" appears on 39 live pages and in the home meta description, but zero times in the current source. Live product pages also lack the newer FAQ blocks that the current build generates (for example the desk calendar dispatch and returns answers). The likely cause is that the 8ad637a commit broke the build and Netlify kept the last good deploy; the later fix commits may not have triggered a successful deploy. Fix: in Netlify, open the latest deploy for the main branch. If it failed, read the log and send it to Claude. If nothing ran, trigger one deploy (the once-a-day deploy rule still applies). Who: owner (Netlify dashboard), then Claude re-checks the live pages.
2. **"Hand-made" overclaim is still live on 39 pages.** The source fix (f9922cb, "packed in Pune") is correct but not deployed (see item 1). Several items look bought in or assembled (Cutlery Kit, Reusable Tea Infuser, Bamboo Toothbrush, Furbaby Gift Box), so the wording must match facts. Fix: owner confirms the list of bought-in or assembled products; then one deploy. Who: owner, then Claude.
3. **Vague green claims on live pages.** Footer on every page ("Plantable stationery and eco-friendly gifts"); /shop/ and /shop/all-products/ ("42 eco-friendly products"); Bamboo Toothbrush ("BIODEGRADABLE BAMBOO HANDLE" with no conditions); Terms ("All products are made with sustainability in mind"); Shipping & Returns ("materials chosen for their environmental impact"). Fix: name the material instead (for example "made from seed paper, recycled newspaper and upcycled fabric"). The Terms and Shipping & Returns sentences are policy text and need owner instruction. Who: owner (wording and policy), then Claude (edits).

## Medium (9)

1. **Product images below Google Shopping's 800 px minimum (first image, measured on the Mac copy):** advanced-mandala-book-with-colour-pencils (756×756), beginners-mandala-book-with-colour-pencils (756×756), customised-seed-pencils-50 (720×720), mandala-book (690×630), mandala-books-set-with-colour-pencils, recycled-paper-notebook-set-of-2 (720×1280), seed-rakhi-lady-finger, seed-rakhi-pumpkin and others. Who: owner (photography), then Claude.
2. **Product images with missing or empty alt text** on about 40 product pages, plus the home, About and Events pages (the citability script's count). Example: mandala-book has a thumbnail with alt="". Who: Claude.
3. **Products with fewer than 3 images:** mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-festive-kit, seed-rakhi-sunflower and about 10 others. Who: owner (photography).
4. **New Diwali hamper product (EcoHappyDiwaliHamper, not yet in the live sitemap) is not ready to publish:** no SKU, no FAQs, empty seoTitle and seoDescription, only 1 image, and a 64-word description. Fix before it goes live. Who: owner (SKU and photos), then Claude (SEO fields and FAQs).
5. **Thin guides and missing cover images.** zero-waste-birthday-gifts is measured at 35 words by the script (yesterday's note said about 361; please check the file). Plantable kites guide 111 words; sustainable-stationery-for-luxury-resorts 118 words. Six guides have no cover image. Several guides have 0 statistics per 100 words. Who: Claude drafts, owner approves.
6. **Unsubstantiated green-claim sentences in guides** (what-are-sustainable-gifts, the truth-about-sustainable-products, understanding-sustainable-labels, how-small-businesses-can-reduce-their-carbon-footprint, sustainable-stationery-for-luxury-resorts). Who: Claude edits wording; owner confirms any specific claim before it stays.
7. **Home meta description is 108 characters** (target 120 to 160) and still says "hand-made". Fix together with item 1 of High. Who: Claude.
8. **Pawfect Desk Calendar page says "ships from stock"** but the schema says MadeToOrder and the page is custom-printed with the buyer's photos (carried from yesterday). Who: owner (print time), then Claude.
9. **Monitoring config is out of date.** config.md still lists the retired mandala-books-set-with-colour-pencils in TOP_PRODUCTS (owner to name a replacement). The health script probes old paths (/products/, /api/ payments, /workshops/) and so reports 12 false Criticals every run (see notes below). Who: owner (replacement product name), Claude (script update).

## Low (7)

1. **www.ecohappy.in** from plain http takes two hops (http → https://www → apex). The https www step is one hop. Who: Claude (low priority).
2. **/404.html returns 200** when requested directly. The real missing-page URL returns 404 correctly. Who: Claude.
3. **/indexnow.txt returns 404**, so the IndexNow key file is missing (Bing feeds ChatGPT search). Who: Claude.
4. **One em dash left on /impact-calculator/** (live). Who: Claude.
5. **Customisation page still shows the old name** in the review line ("4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)"). Who: Claude, once the GBP rename is decided.
6. **Old colour-pencil links** (/product-page/happy-colour-seed-pencils-2-boxes and /product-page/happy-colour-pencils-2-boxes) land on a page that says colour pencils are no longer sold. Who: owner, to say where they should go.
7. **Organization priceRange** was not re-checked today (prices run from ₹75 to ₹1,599). Who: Claude.

## Fixed since last report

- Nothing new is confirmed live today. The 15 Oct fixes (packed-in-Pune wording, FAQ schema cleanup, CMS build fix) are committed but not visible on the live site yet (see High item 1).
- Raw phone digits are still absent from live visible text (fixed on 15 Oct and confirmed again today).

## Checks passed

- All 77 sitemap URLs return 200. None is slower than about 1.5 seconds. The sitemap index returns 200.
- Home, shop, about, contact, FAQ, gifting pages, events, customisation, terms, robots.txt and the 404 page all work. The 404 page shows the branded "Page not found" title.
- https://www.ecohappy.in → https://ecohappy.in is one 301 hop.
- Wix redirects: 15 of 15 sampled return a 301 to a page that returns 200, each in one hop. The health script's full sample is 85 lines; a full run is due Sunday.
- The retired product mandala-books-set-with-colour-pencils is noindex and absent from the sitemap.
- Checkout: create-order returns 200 with an order and key for a valid body (live mode). verify-payment rejects an invalid signature with 400 and returns 405 for GET. checkout.js returns 200.
- Images: logo, favicon, default OG image, home hero and first image of the top products all return 200.
- AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows all user agents and lists the sitemap.
- llms.txt: no discontinued products or stale policy numbers found.
- Product structured data: five sampled product pages (desk calendar, travel kit, mandala book, seed pencils set of 4, grow-me kit) have valid Product JSON-LD. Offer prices match the visible prices, availability is InStock, sku is present, and shippingDetails and hasMerchantReturnPolicy are present. FAQPage is present.
- Shipping facts: the live FAQ states ₹100 up to ₹1,000, ₹150 from ₹1,000 to ₹1,500, and free above ₹1,500. This matches the canonical facts. Bedsheet at ₹1,599 correctly shows free shipping.
- Contact: one WhatsApp number used consistently (33 links). Contact is via a form and WhatsApp.
- Git: local main = origin/main (38c177c), 0 commits waiting, no stale index.lock.
- Domain: Search Console verification TXT is present.
- TLS certificate (checked from the Mac): valid Let's Encrypt certificate, expires 21 Dec 2026 (more than 14 days away).

## Notes on tool output (not site problems)

- The health script reported 12 Critical items. All are false positives from stale paths in its config: it probes /products/<slug>/ (the live shop uses /shop/<slug>/), /api/create-order and /api/verify-payment (the live functions are under /.netlify/functions/), and /workshops/ (the events page is /events/). Checked by hand, all of these work.
- The health script also expects the eight old category pages. Six now 301 to new category pages (for example /shop/calendars/ → /shop/festive-corporate-gifting/), which is correct behaviour; the script should be updated to the new slugs.
- The citability script reported robots.txt and sitemap-index.xml as missing from dist (High). That was a gap in my local copy, not the site: both return 200 live.
- Question coverage (step 1b) was not fully re-scored today against the 68-line question bank; the statuses from 11 Oct carry forward.
- happypencils.in still serves the Wix site. This is expected until the DNS swap on cutover day (19 Nov).

## Top 3 actions for today

1. **Owner (Critical):** create the hi@ecohappy.in mailbox and add its MX and SPF records in Netlify DNS, or reply "use contact@happypencils.in" so Claude switches the published address.
2. **Owner (High):** open Netlify's latest deploy for main (38c177c). If it failed, send the log to Claude. If nothing ran, trigger one deploy today, so the live site catches up with the 15 Oct fixes.
3. **Owner (High):** confirm which products are bought in or assembled (for the "hand-made" wording) and approve the green-claim wording on the footer, shop and policy pages; also name a replacement for the retired mandala-books-set in config.md.

Report saved at growth/reports/site-audit-2026-10-16.md.
