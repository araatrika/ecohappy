# Site audit: 17 Oct 2026

Run: Sat 17 Oct 2026, about 12:23 to 12:40 UTC (17:53 to 18:10 IST). Scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited. No API keys, passwords or tokens were read or entered.

Note on the checkout probe: the create-order check sent the valid test order from the task. The live function returned 200 with the live-mode key and created one more unpaid order (order_ToySvNyKZH1y2u, ₹299, buyer name "Audit"). Nothing was charged. Please cancel the "Audit" test orders in the Razorpay dashboard. Each daily run adds one; see Low item 6.

## Summary

The site is up, fast and the checkout answers. Today's count is 1 Critical, 3 High, 9 Medium and 7 Low. The Critical is unchanged: hi@ecohappy.in still has no mail records, and the site publishes that address 77 times. New since yesterday: the git push probe now fails with "could not read Username for github.com", so no scheduled run can push, and the 16 Oct alt-text commit (0cdeeca) is waiting on the Mac. The live site is still behind GitHub main (38c177c, 15 Oct).

## Critical (1)

1. **hi@ecohappy.in cannot receive email.** Where: the published email in the schema and about 77 live pages (mailto links, footer, Contact, FAQ). The dns.google MX lookup for ecohappy.in returns no MX record; the only TXT record is Google's site verification. Fix: create a mailbox (Zoho works, as happypencils.in already uses it) and add its MX and SPF records in Netlify DNS. Stopgap: reply "use contact@happypencils.in" and Claude switches the published address. Who: owner.

## High (3)

1. **Live site is behind GitHub main.** GitHub main is 38c177c (15 Oct, 19:49 IST). The live site still serves older copy: "hand-made" appears on the live pages checked, including the home meta description, and "packed in Pune" (the 13 Oct fix) is on only 7 pages. The source at 38c177c no longer contains "hand-made". Yesterday's probable cause still applies: the 8ad637a commit (14 Oct) broke the build, and later fixes may not have produced a successful deploy. Fix: in Netlify, open the latest deploy for main. If it failed, send the log to Claude. If nothing ran, trigger one deploy today (once-a-day rule). Who: owner (Netlify dashboard), then Claude re-checks.
2. **Automation cannot push to GitHub.** `git push --dry-run origin main` returns "could not read Username for 'https://github.com'". Commit 0cdeeca ("audit: use frontmatter alt text on product thumbnails", 16 Oct) is local only and ahead of origin by one. Until the owner's push works from the Mac, every scheduled run will commit locally and stop there. Fix: owner runs the push from the Mac once, as before, then reviews the credential setup for scheduled runs. Who: owner.
3. **"Hand-made" product claim on live product copy.** Cutlery Kit (shop/cutlery-kit/) says it is "a plastic-free product hand-made by Eco Happy's women-led team in Pune". Several items look bought in or assembled (Cutlery Kit, Reusable Tea Infuser, Bamboo Toothbrush, Furbaby Gift Box), so the wording must match the facts. Fix: owner confirms which products are made by hand, which are assembled and which are bought in. Then one deploy. Who: owner, then Claude.

## Medium (9)

1. **Vague green claims on live pages (carried from 16 Oct, not re-checked today).** Footer and /shop/ "eco-friendly" wording, the Bamboo Toothbrush "BIODEGRADABLE BAMBOO HANDLE" line with no conditions, and policy text on Terms and Shipping & Returns. Fix: name the material instead (for example "made from seed paper, recycled newspaper and upcycled fabric"). Policy text needs owner instruction. Who: owner (wording and policy), then Claude.
2. **Image alt text empty or missing on about 40 product pages** and on the home, About and Events pages (citability script: 142 Medium items, most of them this and item 3). Who: Claude.
3. **Product images below Google Shopping's 800 px minimum** (first image): advanced and beginners mandala books, mandala-books-set, mandala-book, customised-seed-pencils-50, recycled-paper-notebook-set-of-2, several seed rakhis and others. Who: owner (photography), then Claude.
4. **Products with fewer than 3 images** (mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-festive-kit, seed-rakhi-sunflower and others). Who: owner (photography).
5. **Source files missing for some images.** The citability script finds no file in assets-web for mandala-book-1.jpg and mandala-book-2.jpg, or for the Diwali hamper image img_5194.jpeg. The live pages still return 200 for the first product images checked, so this is a source-folder problem to fix before the next rebuild, not a live outage. The new Diwali hamper product is not ready to publish: no SKU, no FAQs, empty seoTitle and seoDescription, one image, and a short description. Who: owner (photos and SKU), then Claude (SEO fields and FAQs).
6. **Pawfect Pet Desk Calendar says "ships from stock"**, but its schema is MadeToOrder and the calendar is custom-printed with the buyer's photos. Who: owner (confirm print time), then Claude (wording).
7. **Thin or short guides (carried).** zero-waste-birthday-gifts, plantable kites guide and sustainable-stationery-for-luxury-resorts are short, and six guides have no cover image. Several guides have few statistics per 100 words. Who: Claude drafts, owner approves.
8. **Health-check script is out of date, so it reports false Criticals.** Today it reported 12 Critical items. All of them are stale paths: /products/<slug>/ (the live shop uses /shop/<slug>/), /api/create-order and /api/verify-payment (the live functions are under /.netlify/functions/), and /workshops/ (the events page is /events/). The payment probe also reports 404 for the same reason. Checked by hand, all of these work. The script also expects the old category slugs, six of which now redirect correctly. Fix: update the script and config.md (TOP_PRODUCTS still lists the retired mandala-books-set-with-colour-pencils, and the owner needs to name a replacement). Who: Claude, owner (replacement name).
9. **Citability script reads the old package _redirects file.** Two lines (seed-colour-pencils-set-of-2-boxes and colour-pencils-set-of-2-boxes) point to targets that are not in the content collections. The deployed file is astro/public/_redirects, which does not contain these lines, so the live site is not affected. Fix: point the script at public/_redirects. Who: Claude.

## Low (7)

1. **www.ecohappy.in from plain http takes two hops** (http → https://www → apex). The https www step is one hop. Who: Claude (low priority).
2. **/404.html returns 200** when requested directly. The real missing-page URL returns 404 correctly. Who: Claude.
3. **/indexnow.txt returns 404**, so the IndexNow key file is missing (Bing feeds ChatGPT search). Who: Claude.
4. **Certificate expiry differs by viewer.** Checked from the cloud the certificate expires 16 Nov 2026, and from the Mac it expires 21 Dec 2026. Both are more than 14 days away, and Let's Encrypt renews automatically, but the certificate should be re-checked after the next deploy. Who: Claude (watch item).
5. **Customisation page** still shows the old name in the review line ("4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)"). Who: Claude, once the GBP rename is decided.
6. **Test orders in Razorpay.** Each run's create-order probe leaves an unpaid order in live mode. Suggestion: the owner decides whether the probe should use an invalid body (the monitor skill's 400 check) instead. Who: owner (decision), Claude (script).
7. **Old colour-pencil links** (/product-page/happy-colour-seed-pencils-2-boxes and /product-page/happy-colour-pencils-2-boxes) reach a page that says colour pencils are no longer sold. Who: owner, to say where they should go.

## Fixed since last report

- Nothing new is confirmed live today. The 15 Oct fixes are still not on the live site (High item 1).
- The stale package _redirects false positives from yesterday are explained (Medium item 9).

## Checks passed

- All 77 sitemap URLs return 200. The slowest page took 0.78 seconds. The sitemap index returns 200.
- The branded 404 page and the missing-page URL both work.
- https://www.ecohappy.in → https://ecohappy.in is one 301 hop. http://ecohappy.in → https is one 301 hop.
- Wix redirects: 15 of 15 sampled return a 301 to a page that returns 200, each in one hop.
- Old colour-pencil product pages (product-page/*) resolve to a live page (one hop).
- Checkout: create-order returns 200 with an order and the live key for a valid body. verify-payment returns 400 for an invalid signature and 405 for GET. checkout.js returns 200.
- Images: favicon, default OG image, logo, home hero and the first image of the top product checked all return 200.
- AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows all agents and lists the sitemap.
- llms.txt: present, no discontinued products found.
- Product structured data: six product pages sampled (mandala book ₹199, desk calendar ₹399.20, travel kit ₹440, cutlery kit ₹299, customised seed pencils 100 bulk ₹1,300 as MadeToOrder, bamboo toothbrush ₹139.30). Schema prices match the visible prices, availability is correct, and SKU, FAQPage and merchant fields are present.
- Organization and LocalBusiness are on the pages checked, with the canonical NAP, the same address and the same WhatsApp number.
- Raw phone digits: none in visible text. The number appears only in JSON-LD telephone and in wa.me links, which the owner's rule allows.
- Netlify form markers are no longer served on the Contact page, so the forms appear to be registered.
- Git local tree: no stale index.lock.

## Not checked today

Question coverage (step 1b) was not re-scored against the question bank. The shipping facts on the live FAQ and Shipping & Returns pages were not re-read today (they matched on 16 Oct). The GBP and Merchant Center status are owner-supplied and were not checked. Live product images were checked for status only, not for size.

## Top 3 actions for today

1. **Owner (Critical):** create the hi@ecohappy.in mailbox and add its MX and SPF records in Netlify DNS, or reply "use contact@happypencils.in" so Claude switches the published address.
2. **Owner (High):** push 0cdeeca from the Mac, then open Netlify's latest deploy for main. If it failed, send the log to Claude. If nothing ran, trigger one deploy today so the live site catches up with the 15 Oct fixes.
3. **Owner (High):** confirm which products are made by hand, assembled or bought in (for the Cutlery Kit wording), and approve the green-claim wording on the footer, shop and policy pages. Name a replacement for the retired mandala-books-set in config.md.

Report saved at growth/reports/site-audit-2026-10-17.md.
