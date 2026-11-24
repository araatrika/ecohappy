# Site audit: 18 Oct 2026

Run: Sun 18 Oct 2026, about 02:45 to 03:30 UTC (08:15 to 09:00 IST). Scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited. No API keys, passwords or tokens were read or entered. The live site was mirrored from the public internet into a scratch folder outside the synced Documents folder, and the citability and health scripts were run against that copy.

Note on the checkout probe: the create-order check sent the valid test order from the task. The live function returned 200 with the live-mode key and created one more unpaid order (order_TpD9xDwA4Yv0yL, ₹299, buyer name "Audit"). Nothing was charged. Please cancel the "Audit" test orders in the Razorpay dashboard (see Low item 4).

## Summary

The site is up, fast, and the checkout and AI crawlers all answer correctly. Today's count is 1 Critical, 2 High, 9 Medium and 6 Low. The Critical is unchanged: hi@ecohappy.in still has no mail records, and the site publishes that address on 77 pages. New since yesterday: one more local-only commit (aeb1e72, Diwali hamper SEO title), so two commits now wait on the Mac for a push. The live site is still behind GitHub main (38c177c, 15 Oct), and the Mac still cannot push to GitHub.

## Critical (1)

1. **hi@ecohappy.in cannot receive email.** Where: the published address in the schema and on 77 live pages (mailto links, footer, Contact, FAQ). The dns.google MX lookup for ecohappy.in returns no MX record. The only TXT record is Google's site verification. Fix: create a mailbox (Zoho works, as happypencils.in already uses it) and add its MX and SPF records in Netlify DNS. Stopgap: reply "use contact@happypencils.in" and Claude switches the published address. Who: owner.

## High (2)

1. **Live site is behind GitHub main.** GitHub main is 38c177c (15 Oct). The live site still serves the older copy. "hand-made" appears on 39 live pages, including the home meta description and the Cutlery Kit page. The source on main has removed it, and the owner's 13 Oct decision ("packed in Pune") is only partly live. Fix: in Netlify, open the latest deploy for main. If it failed, send the log to Claude. If nothing ran, trigger one deploy today (once-a-day rule). Who: owner (Netlify dashboard), then Claude re-checks.
2. **Automation cannot push to GitHub, and two fixes are stuck on the Mac.** `git push --dry-run origin main` returns "could not read Username for 'https://github.com'". Two local commits are ahead of origin: 0cdeeca (16 Oct, alt text on product thumbnails, which clears about 40 Medium items) and aeb1e72 (17 Oct, SEO title for the Diwali hamper). The Diwali hamper page is not live (it returns 404), so it stays unpublished. Fix: owner runs the push from the Mac once, then reviews the credential setup for scheduled runs. Who: owner.

## Medium (9)

1. **Image alt text empty on about 40 live product pages**, plus the home, About and Events pages. The fix is already committed locally in 0cdeeca and waits for the push in High item 2. Who: owner (push), then Claude re-checks.
2. **Product images below Google Shopping's 800 px minimum.** Examples: advanced and beginners mandala books (756 px), mandala-book (690 px and 560 px), customised-seed-pencils-50 (720 px), recycled-paper-notebook-set-of-2 (720 px), plantable-tricolour-flags-pack-of-30, several seed rakhis. Who: owner (photography), then Claude.
3. **Products with fewer than 3 images**: mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-festive-kit, seed-rakhi-sunflower, upcycled-cloth-bags (both sizes). Who: owner (photography).
4. **Guides that are thin or have no cover image.** zero-waste-birthday-gifts (35 words of body, no statistics), plantable-kites-soaring-high (111 words), sustainable-stationery-for-luxury-resorts (118 words), international-zero-waste-day (230 words). Six guides have no cover image: the recycled-claim Diwali post, the children's day guide, the Diwali hamper guide, the corporate trends guide, the sustainable-gifts guide and the 70% textile post. Who: Claude drafts, owner approves.
5. **Green-claim wording without a named material or number.** Examples: Terms ("All products are made with sustainability in mind"), the FAQ line "How is Eco Happy different from a reseller of sustainability-branded products?", and sentences in the sustainable-gifts, carbon-footprint, greenwashing and labels guides. Fix: name the material or the measured fact, or soften the sentence. The Terms wording needs owner instruction. Who: owner (wording and policy), then Claude.
6. **Home meta description is 108 characters** (target 120 to 160). The description still uses the "hand-made" phrase, which is removed on main, so the fix is the same deploy as High item 1. Who: Claude.
7. **Netlify form registration could not be confirmed.** The live HTML has no data-netlify attribute on the enquiry forms (the hidden "orders" form and the Contact "enquiry-contact" form are present). Netlify usually registers forms from that attribute at build time. Fix: after the next deploy, check Netlify's Forms list for "orders" and "enquiry-contact" and turn on email notifications. Who: owner (dashboard), then Claude verifies.
8. **Health-check script is out of date and reports false Criticals.** Today it reported 12 Critical items, all from old paths (/products/…, /workshops/, /api/…). Checked by hand, every one of these works (the shop uses /shop/, the events page is /events/, and the functions live under /.netlify/functions/). Fix: update the script and config.md (TOP_PRODUCTS still lists the retired mandala-books-set-with-colour-pencils; the owner needs to name a replacement). Who: Claude, owner (replacement name).
9. **Citability script reads the old package _redirects file.** Two lines point to targets that are not in the content collections. The deployed file (astro/public/_redirects) is correct, so the live site is not affected. Fix: point the script at public/_redirects. Who: Claude.

## Low (6)

1. **www.ecohappy.in from plain http takes two hops** (http, then https://www, then the apex). The https www step is one hop. Who: Claude (low priority).
2. **/404.html returns 200** when requested directly. The real missing-page URL returns 404 correctly. Who: Claude.
3. **/indexnow.txt returns 404**, so the IndexNow key file is missing (Bing feeds ChatGPT search). Who: Claude.
4. **Test orders in Razorpay.** Each run's create-order probe leaves an unpaid order in live mode, including today's order_TpD9xDwA4Yv0yL (₹299). Suggestion: cancel the "Audit" orders in the dashboard, and decide whether the probe should use an invalid body (a 400 check) instead. Who: owner (cancel and decide), Claude (script).
5. **Old colour-pencil links** (/product-page/happy-colour-pencils-2-boxes and similar) land on /shop/for-artists/, which honestly says "We no longer sell colour pencils, so bring your own." It works, but the owner may want a better destination. Who: owner.
6. **Customisation page** still shows the old name in the review line ("from 157 Google reviews for Happy Pencils (Eco Happy)"). Also several title tags are 61 to 63 characters (limit 60). Who: Claude, once the GBP rename is decided.

## Fixed since last report

Nothing new is live. The Cutlery Kit and home-page wording fixes from 15 Oct are still missing from the live site (High item 1). Locally, 0cdeeca and aeb1e72 are committed and waiting for the push. On the live desk-calendar page, only the "tree-free agri-waste paper" wording now appears, so the old two-paper contradiction is not visible today. The question bank should be re-scored once the owner confirms the paper type.

## Checks passed

- All 77 sitemap URLs return 200. The slowest page took 0.66 seconds from the cloud and 0.78 seconds in yesterday's run. The sitemap index returns 200.
- The branded 404 page works, and the missing-page URL returns 404.
- https://www.ecohappy.in → https://ecohappy.in is one 301 hop. http://ecohappy.in → https is one 301 hop.
- All 91 redirect rules in public/_redirects end at a 200 page in one hop, including the retired colour-pencil and bulk-buy links.
- Checkout: create-order returns 200 with an order and the live key for a valid body. verify-payment returns 400 for an invalid signature. checkout.js returns 200.
- Certificate: valid, expires 17 Nov 2026 (about 30 days away). Let's Encrypt renews it automatically, so no action.
- AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows all agents and lists the sitemap.
- llms.txt: present (44 lines), no discontinued products, and the shipping tiers in it match the policy.
- Product structured data: all 47 product pages checked. Every schema price equals the visible price, availability is correct, and shippingDetails and hasMerchantReturnPolicy are present.
- Shipping facts: ₹100 up to ₹1,000, ₹150 from ₹1,000 to ₹1,500, free above ₹1,500, dispatch in 2 to 3 working days, delivery in 5 to 7 business days. The FAQ, Shipping & Returns and llms.txt all agree.
- Phone digits: none in visible text. The single WhatsApp number appears only in wa.me links and JSON-LD, which the owner's rule allows.
- Images: favicon, Apple icon, logo, default OG image and home hero return 200. Every product page's first image returns 200.
- Organization and LocalBusiness JSON-LD are on the pages checked, with the same name and WhatsApp number.
- No noindex on live pages. Retired products are not in the sitemap.

## Not checked today

The full question-bank re-score (43 questions) was not repeated. Statuses are carried from 11 Oct, with the changes noted above. Google Business Profile and Merchant Center status are owner-supplied and were not checked. Live product images were checked for status and, through the citability script, for size.

## Top 3 actions for today

1. **Owner (Critical):** create the hi@ecohappy.in mailbox and add its MX and SPF records in Netlify DNS, or reply "use contact@happypencils.in" so Claude switches the published address.
2. **Owner (High):** push 0cdeeca and aeb1e72 from the Mac once, then open Netlify's latest deploy for main. If it failed, send the log to Claude. If nothing ran, trigger one deploy today so the live site catches up with main (this also fixes the "hand-made" wording and about 40 alt texts).
3. **Owner:** cancel the "Audit" test orders in Razorpay (including order_TpD9xDwA4Yv0yL) and reply on the Terms wording and the Cutlery Kit "made by hand" question so Claude can finish the green-claim fixes.

Report saved at growth/reports/site-audit-2026-10-18.md.
