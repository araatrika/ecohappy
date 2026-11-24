# Site audit: 3 Nov 2026

Run: Tue 3 Nov 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site files were edited, nothing was committed or pushed, and no API keys, passwords or tokens were read or entered. The live site was mirrored on the Mac (81 sitemap URLs) and checked there, and the citability audit script was run against that mirror.

Note on the checkout probe: I did not send the order-creating request (mandala-book, quantity 1) this run, because the last run already left an unpaid live-mode order and the owner has not yet cancelled the test orders. Instead I sent an empty body to create-order, which creates nothing. It returned 404 "Unknown or unavailable product", so the function is running, but a full credentials check was not done. Verify-payment rejected an invalid signature with 400, and checkout.js returned 200.

Compared with the 30 Oct report, the most recent one. Nothing has changed on the site: origin, local and live are all d48b831 (26 Oct). Both High items from 30 Oct are still open.

## Summary

The site is up and matches the repo: all 81 pages return 200, none is slow, and checkout responds. Count today: 0 Critical, 2 High, 6 Medium and 2 Low. Two things are new in this run's detail: the homepage partner logos have empty alt text (25 empty alts on the homepage), and the Diwali deadline is now five days away with the two buyer answers still missing.

## Critical (0)

None.

## High (2)

1. **The FAQ says Eco Happy has shipped abroad, which contradicts the India-only delivery policy.** Where: /faq/, the answer to "Do you ship outside India?" ("We have sent orders to customers abroad"). The Shipping & Returns page and the FAQ's own dispatch answer say delivery is within India. Fix: the owner states the real international position in writing. Then Claude rewrites the answer to match, or removes the question if the answer is no. Who: owner decides, Claude edits. (Carried from 30 Oct, unchanged.)

2. **Named clients are shown without verification.** Where: the homepage "Teams we have made gifts for" block, whose logos (Skretting, Society of Women Engineers, Trouv and others) are image-only with empty alt text, and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/, which says Eco Happy supplied Six Senses Hotels Resorts Spas and names three properties. The brief's rule is that a named customer may appear only when it can be verified and the customer has agreed. Fix: the owner confirms each name has permission and a source, or the logos and the blog claim come off the page. Who: owner decides, Claude edits. (Carried from 30 Oct, unchanged.)

## Medium (6)

1. **Diwali buyer questions still unanswered.** Cash on delivery and the last order date for Diwali delivery are on no page. Diwali is 8 Nov, five days away. Fix: the owner gives both answers, then Claude adds them to /faq/ and /gifting/seasonal/. Who: owner, then Claude. (Carried from 30 Oct; now urgent.)

2. **Homepage images have no alt text.** Where: the homepage (25 images with empty alt, mostly the partner logos and the Instagram strip), /about/ (3) and /events/ (3). Fix: Claude adds descriptive alt text. Who: Claude. (Carried from 30 Oct; the homepage count is new.)

3. **Paddy Toran says it ships within 7 days.** The product page says "ships within 7 days", which is longer than the 2 to 3 working day dispatch on the rest of the site. It may be a deliberate exception. Fix: the owner confirms; if it is an exception, it is fine as written. Who: owner. (Carried from 30 Oct.)

4. **The Diwali hamper has no SKU.** Where: /shop/ecohappydiwalihamper/ (Product schema has no sku). Fix: the owner supplies the SKU and Claude adds it. Who: owner, then Claude. (Carried from 30 Oct.)

5. **Several guides are thin or light on evidence, and two make claims that need sources.** Where: guides with fewer than 400 words (zero-waste birthday gifts at 35 words, plantable kites at 98, sustainable stationery for resorts at 118) and guides with almost no numbers or named sources. The resorts guide repeats the unverified Six Senses claim. Other green-claim sentences ("A sustainable gift is one that doesn't end up in a landfill within a month") are opinions without a stated basis. Fix: Claude expands or merges these in the Sprint 3A content work and removes unsupported claims, and the owner confirms any named supplier. Who: Claude, owner for the supplier claim.

6. **Product descriptions and some product images are below the Google Shopping bar.** Where: about 20 product pages with descriptions outside the target length, and about 12 product images under 800 px on the shortest side (for example the mandala books, seed rakhi pieces and recycled notebook set). Four products still have fewer than three images. Fix: the owner supplies larger or extra photos; Claude tidies the descriptions. Who: owner (photos), Claude (text). (Carried from 30 Oct and the photography list.)

## Low (2)

1. **The word "Happy Pencils" is still visible on /customisation/.** It appears in the review quotes and in the line "4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)". The quotes can stay as written because they are verbatim. Fix: the owner decides whether the summary line should say Eco Happy. Who: owner. (Carried from 30 Oct; I did not re-check the other pages' visible text.)

2. **The home description is slightly short.** It is 108 characters, and the target is 120 to 160. Fix: Claude extends it. Who: Claude.

## Fixed since last report

Nothing. No new commits have gone live since 26 Oct.

## What's healthy

- **Availability:** all 81 sitemap URLs return 200, and none took more than 3 seconds. The branded 404 page works. The sitemap index is live.
- **Redirects:** www.ecohappy.in goes to ecohappy.in in one 301. The retired product mandala-books-set-with-colour-pencils 301s to /shop/mandala-book/. A sample of 20 Wix-era redirects all resolve to a 200 in one hop.
- **Checkout:** checkout.js returns 200, verify-payment rejects an invalid signature with 400, and create-order responds (see the note above).
- **AI and search access:** GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended and bingbot all get 200 on /faq/. robots.txt allows them all and lists the sitemap. The IndexNow key file is in place (I did not re-verify its contents this run).
- **Product prices:** all 43 product pages with a price block have a schema price equal to the visible sale price (the "Now" price). The earlier mismatch flags were a script reading the struck-through "Was" price, and were checked by hand. Availability matches the made-to-order and in-stock labels.
- **Policy consistency:** the shipping tiers match across the Shipping & Returns page, the product pages and the FAQ (₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500). Dispatch is 2 to 3 working days and delivery in India is 5 to 7 business days. Returns say sold items are not refundable except for defects, which matches the terms page.
- **Contact:** every published address is contact@happypencils.in, which has a working mail record (Zoho MX). ecohappy.in itself has no MX record, but no ecohappy.in address is published, so nothing bounces today. No raw phone digits appear in visible text.
- **Certificate:** HTTPS certificate valid until 21 Dec 2026, so not expiring within 14 days.
- **Repo:** origin, local and live all at d48b831. No stale git lock. Nothing waiting to push.

## Scheduled runs cannot push

The dry-run push still fails with "could not read Username for https://github.com". No automated run can publish a fix until the owner pushes from the Mac or sets up GitHub credentials for automation. Nothing is waiting today, so nothing is blocked.

## Tool notes

The health-check script still tests /products/ and /workshops/ paths that do not exist (products live under /shop/), and /learn/ now redirects to /blogs/. Its page list is out of date, so its "page" results are not trustworthy until the path list is updated. Its redirect and payment checks worked.

## Top 3 actions for today

1. **Owner:** answer cash on delivery and the Diwali last order date before 8 Nov (Medium 1). Then answer the international-shipping question (High 1) and confirm or remove the named clients (High 2). These are visible to shoppers this week.
2. **Owner:** cancel the earlier "Audit" test orders in the Razorpay dashboard, and send the Diwali hamper's SKU and the Paddy Toran shipping answer (Medium 3 and 4).
3. **Claude, next run:** add alt text to the homepage, About and Events images, and update the health-check page list so it stops reporting false 404s.
