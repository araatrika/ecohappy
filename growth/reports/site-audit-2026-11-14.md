# Site audit: 14 Nov 2026

Run: Sat 14 Nov 2026, 08:16 UTC, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site files were edited, nothing was committed or pushed, and no keys, passwords or tokens were read or entered. Side effect: the checkout probe created one more unpaid live Razorpay order (see Notes).

## Summary

The site is up and fast: all 81 sitemap pages return 200 (slowest under 1 s), checkout answers correctly and the card-gateway script loads. Count today: 0 Critical, 5 High, 7 Medium groups and several Low. Nothing is broken for a buyer right now. The biggest new risk is that six audit fixes from 10 and 11 Nov are still local and unpushed, so the live site is behind the repo. Two checks also need verifying after the next deploy: the enquiry and order forms are missing the Netlify attribute on the live HTML, and the Wix colour-pencil redirect (High from yesterday) is not live yet, which is a deploy issue rather than a broken rule.

## Critical (0)

None. Three items the health script marked Critical are false alarms (see Notes).

## High (5)

1. **Live site is behind the repo (new count, carried issue).** Local main is 6 commits ahead of GitHub and the live site: a664936, 250be5b, 69a6c61, d5186e3, efaab7a and df89d15 (10 to 11 Nov audit fixes, international-shipping wording, the Wix colour-pencil redirect, zero-waste and kites guides, the Diwali tonnage guide). Where: local repo, `git log origin/main..HEAD`. Fix: owner reviews the batch, then one push, which deploys it. Who: owner (review and push), Claude (no further changes needed).

2. **Enquiry and order forms may not be captured by Netlify (new).** The repo source (`EnquiryForm.astro`, `BaseLayout.astro`) has `data-netlify="true"`, but the live HTML for /contact/ and the hidden `orders` form has no `data-netlify` attribute, so Netlify may not register them. Where: live /contact/ enquiry form (`name="enquiry-contact"`) and the hidden `orders` form. Fix: after the next deploy, submit one test enquiry and check Netlify's Forms list. If it is missing, Claude adds the attribute check to the build. Who: owner (test and check the dashboard), Claude (fix if missing).

3. **International shipping contradiction (carried since 30 Oct).** /faq/ answers "Do you ship outside India?" with "We have sent orders to customers abroad", while the shipping policy describes delivery within India only. Where: `src/content/pages/faq.md` lines 40 to 42. Fix: owner writes the real international position in one line; Claude rewrites the answer. Who: owner decides, Claude edits. Note: the local unpushed commits already reword this; the live text is still the old version.

4. **Named clients shown without confirmed permission (carried).** The homepage "Teams we have made gifts for" block still shows partner logos (19 in the list), and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/ names Six Senses properties as customers. Fix: owner confirms each name and permission, or they come off the pages. Who: owner decides, Claude edits.

5. **Old Wix colour-pencil URLs return 404 on the live site (carried; diagnosis corrected).** https://ecohappy.in/shop/colour-pencils-set-of-2-boxes/ and the seed-colour-pencils variants return 404 live. Yesterday's report said the rule was not firing. It is not in the live file at all: the four rules sit in local commit 69a6c61, which is unpushed. Fix: push as part of item 1; then recheck the four URLs. Who: owner (push), Claude (recheck).

## Medium

1. **Diwali wording is out of date.** /blogs/diwali-gifts-and-hampers-why-eco-friendly-matters/ and /blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/ still say "Diwali falls on Sunday, 8 November". Diwali has passed. Fix: owner picks wording for after Diwali (for example, point to the next season). Who: owner decides, Claude edits.

2. **Public email is on the old brand domain.** All 87 mailto links use contact@happypencils.in. Its mail server (Zoho) works, so nothing bounces. The ecohappy.in domain has no MX record, so any @ecohappy.in address published now would bounce. Fix: owner decides the address; before any @ecohappy.in address goes live, add MX, SPF and DMARC. Who: owner.

3. **Title length slightly over 60 characters on 10 pages** (61 to 65 characters): four guides (for example, /blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/, /blogs/international-zero-waste-day/) and six products (for example, /shop/plantable-kites-set-of-10/, /shop/seed-rakhi-festive-kit/). Fix: shorten titles. Who: Claude.

4. **Product photos below Google Shopping minimum (19 images under 800 px shortest side) and 11 products with fewer than three photos.** Examples: mandala-book (560 px), seed-rakhi-pumpkin, seed-rakhi-lady-finger, plantable-tricolour-flags-pack-of-30 (433 px on one image). Fix: owner supplies photos. Who: owner (photos), Claude (ordering).

5. **Third-party statistics on blog pages need visible sources.** /blogs/the-70-percent-textile-recovery-number-behind-your-gift-bag/, /blogs/what-indias-draft-ecomark-rules-mean-for-eco-friendly-paper/ and the blog index quote outside figures (70% textile recovery, about 95% pre-consumer waste, about 55% diverted from landfill, 25% online retail growth). These are not Eco Happy's own impact numbers, so the ledger rule does not apply, but each should name its source and date. Who: Claude checks sources; owner confirms.

6. **Paddy Toran dispatch time differs.** /shop/paddy-toran/ says "usually dispatched within 7 working days", while the rest of the shop says 2 to 3. It may be deliberate for a made-to-order item. Who: owner confirms.

7. **Admin page is publicly reachable.** /admin/ returns 200 with the Decap CMS title, but login (Netlify Identity) is not set up. It is harmless today. Fix: keep it, or hide it until login is ready. Who: owner decides.

## Low

- The product FAQ answer blocks are 14 to 38 words (target 40 to 60) on about 30 products, and about 10 products have only one FAQ (target 3 to 5). Who: Claude, next content pass.
- Several Wix-era phrases remain on product pages (for example, "make a conscious choice" on seed-pens-100-bulk and upcycled-diary-a5). Who: Claude.
- og:image width and height are still absent on most pages. Already known and intentional.
- The Customisation page still says "from 157 Google reviews for Happy Pencils (Eco Happy)". The stat is accurate; the old name is visible. Who: owner decides wording.
- "Happy Pencils" appears only in JSON-LD alternateName, not in visible text. This is fine and helps old-brand searches.

## Fixed since last report

No phone digits in visible text (checked on all 81 live pages). Every image on the live site has alt text. Payment result pages are noindex on the live site. The Diwali gift-wrap guide is committed locally (250be5b) but not live yet.

## What's healthy

- Availability: all 81 sitemap URLs return 200. Slowest 0.75 s on the homepage check, none over 3 s. Branded 404 page works.
- Redirects: www.ecohappy.in goes to ecohappy.in in one 301. Of the 98 redirect rules on the live site, 94 reach 200 and 4 are the unpushed colour-pencil rules (item 5 above).
- Certificate: valid until 21 Dec 2026, so outside the 14-day warning window.
- Checkout: create-order returns 200 with an order ID and key (live). verify-payment returns 400 for a bad signature. checkout.js returns 200.
- Product schema: on all product pages the offer price matches the visible price, availability is set, and shippingDetails and hasMerchantReturnPolicy are present. The FAQPage schema on /faq/ and product pages is present. JSON-LD parses on all pages.
- Shipping and returns text matches the policy on the pages checked (₹100 shipping, dispatch 2 to 3 working days, delivery 5 to 7 business days, no refunds except defects).
- AI and search access: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows them and lists the sitemap. llms.txt and llms-full (not present, which is fine) are checked.
- Contact: one WhatsApp number on every wa.me link (919422062333). Phone appears only in links, not visible text.
- SEO basics: one H1 and a canonical on every page; titles and descriptions within length except item Medium 3.
- Images: logo, favicon, default OG image, homepage hero and sampled product images return 200.
- Retired-product URLs (/shop/...) are absent from the sitemap or redirect correctly.

## Notes (tooling, not site defects)

- The health-check script still probes old /products/ paths for 10 products (they live at /shop/ and return 200), and its create-order probe hits /api/create-order, which returns 404. These are the 12 "Critical" results and the payment 404s. They are false alarms. Claude to update growth/config.md and the script.
- The checkout probe was run with the JSON body from today's brief. It created one more unpaid live order, order_TzzEjjIdUhKl3I (₹299). Owner: ignore or cancel audit orders in Razorpay. Yesterday's report suggested a non-JSON probe body that returns 400 without creating an order; owner decides whether to switch.
- The ecohappy-* skills were not loaded for this run. The checks above follow this prompt's checklist directly.
- Question coverage (growth/question-bank.md) was not re-run today; the 11 Nov position stands. Cash on delivery is still not mentioned on any live page.

## Top 3 actions for today

1. Owner: review the six unpushed audit commits and push once. This puts the international-shipping wording, the colour-pencil redirects and the Diwali guide live.
2. Owner: decide the international shipping sentence (High 3) and confirm or remove the named clients (High 4). After the push, submit one test enquiry and check that it appears in Netlify Forms (High 2).
3. Claude, next interactive session: shorten the 10 long titles, update the health-check paths and probe, and fix the product FAQ and answer-length gaps.
