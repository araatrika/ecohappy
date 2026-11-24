# Site audit: 15 Nov 2026

Run: Sun 15 Nov 2026, scheduled, report-only. No site files were edited, nothing was committed or pushed, and no Netlify, Razorpay or DNS settings were changed. No keys, passwords or tokens were read or entered.

Side effect: the checkout probe created one more unpaid live Razorpay order, order_U0I9yoJnYrN0JS (₹299, The Happy Mandala Book, from the probe body in the brief). Owner: cancel or ignore audit orders in the Razorpay dashboard.

Method: all 81 sitemap URLs were fetched from the live site into a local mirror, and the Citability and Health Check scripts were run against that mirror. Repo state was read with git, without fetching or changing anything.

## Summary

The live site is up, fast enough and the checkout works: all 81 pages return 200, the order and payment-check endpoints behave correctly, and all seven AI crawler user agents get 200. Count today: 0 Critical, 5 High, 11 Medium groups and about 10 Low groups. The four "Critical" results from the health script are false alarms (it probes old /products/ and /api/ paths; the live site uses /shop/ and /.netlify/functions/). The same five High items as yesterday are still live: six audit fixes are unpushed, the enquiry and order forms are missing the Netlify attribute on the live HTML, the international-shipping answer contradicts the policy, four old Wix colour-pencil links return 404, and named clients appear without confirmed permission.

## Critical (0)

None confirmed. The health script's four Critical results (/products/mandala-book/, /products/seed-pencils-set-of-10/, /api/create-order, /api/verify-payment) are probe errors. The real product pages are at /shop/mandala-book/ (200) and the real endpoints are /.netlify/functions/create-order (200 on a valid order body) and /.netlify/functions/verify-payment (400 on a bad signature, as expected).

## High (5)

1. **Live site is behind the repo (carried).** Local main is 6 commits ahead of GitHub and the live site: 250be5b (10 Nov, Diwali tonnage guide), a664936, 69a6c61, d5186e3, efaab7a and df89d15 (11 Nov). GitHub main is still d48b831 (26 Oct), so everything since 26 Oct is unpushed. Where: local repo, `git log origin/main..HEAD`. The working tree is clean and there is no stale git lock. Fix: owner reviews the batch and pushes once, under the once-a-day deploy rule. Who: owner.

2. **Enquiry and order forms are missing the Netlify attribute on the live site (carried).** The repo source has `data-netlify="true"` in `src/components/EnquiryForm.astro` and `src/layouts/BaseLayout.astro`, but the live HTML has no `data-netlify` anywhere. That covers the enquiry forms on /contact/, /customisation/, /gifting/corporate/ and /gifting/seasonal/, and the hidden `orders` form on about 70 pages. So Netlify may not register them, and enquiries and order records may not be captured. The live build does not match the source as it stands. Fix: after the push, submit one test enquiry and check Netlify Forms. If it does not appear, the build needs the attribute checked. Who: owner (test and check the dashboard), Claude (investigate the build if it is still missing).

3. **International shipping answer contradicts the policy (carried; owner decision needed).** Live /faq/ (visible text and FAQPage schema) says "We have sent orders to customers abroad", from `src/content/pages/faq.md` line 42. The Shipping & Returns page says "Delivery within India" and nothing about international orders, and llms.txt describes shipping within India only. The local unpushed commit rewords the answer to "Yes. We have sent orders to customers abroad", which still needs the owner's confirmation. Fix: owner states whether Eco Happy ships abroad and at what cost, then the FAQ, the policy page and llms.txt are aligned. Who: owner decides, Claude edits.

4. **Four old Wix colour-pencil links return 404 on the live site (carried).** /shop/colour-pencils-set-of-2-boxes and /shop/seed-colour-pencils-set-of-2-boxes return 404, with and without the trailing slash. Their redirect lines (`public/_redirects` lines 121 to 124, to /shop/for-artists/, which returns 200) are in local commit 69a6c61 and are not pushed. Fix: push with item 1, then recheck the four URLs. Who: owner (push), Claude (recheck).

5. **Named clients shown without confirmed permission (carried).** The homepage "Teams we have made gifts for" block names clients, and the homepage, /about/ and /events/ mention Marriott and Infosys. /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/ names Six Senses about 12 times and states that Eco Happy supplied them. Fix: owner confirms each name and permission, or the names come off the pages. Who: owner decides, Claude edits.

## Medium (grouped)

1. **Five product pages were slow on this run (new).** /shop/seed-rakhi-spinach-and-bittergourd/ took 5.1 s, /shop/seed-rakhi-sunflower/ 4.5 s, /shop/travel-kit/ 3.5 s, /shop/seed-rakhi-evil-eye-band/ 3.05 s and /shop/seed-balls-set-of-10/ 3.04 s. Everything else was under 1 s. This may be a cold cache, so it will be rechecked tomorrow. If it repeats, check image sizes on those pages. Who: Claude.

2. **Image gaps (carried; owner photography list).** About 17 products have only 1 or 2 images (the rule is at least 3), including ecohappydiwalihamper (1), mandala-book (2) and multicolour-laptop-sleeve (2). About 15 products have an image under 800 px on the shortest side, the Google Shopping minimum, such as mandala-book (690×630 and 560×935), seed-rakhi-lady-finger, seed-rakhi-pumpkin and recycled-paper-notebook-set-of-2. Who: owner (photos), Claude (uploads once received).

3. **Missing alt text on three images (new in this list).** The home, /about/ and /events/ pages each have an image with empty alt text. Fix: add alt text from the frontmatter or the copy. Who: Claude, after the push.

4. **Missing SKU on ecohappydiwalihamper (carried).** It is a made-to-order item and is correctly marked MadeToOrder, but it has no SKU. Who: owner assigns the SKU.

5. **Thin guides (carried).** Seven guides are between 120 and 357 words, with the Sprint 3A target at 400 to 600. The worst is sustainable-stationery-for-luxury-resorts-across-the-globe at 120 words. Who: Claude drafts, owner reviews the facts.

6. **Low stat density on guides (carried).** Seven guides have fewer than one number or named source per 100 words. Who: Claude, with sources, only where a real source exists.

7. **Product descriptions outside the target length (carried).** 16 product descriptions are shorter or longer than the 150 to 300 word target. This is editorial, so Claude suggests and the owner approves. Who: owner and Claude.

8. **Unsubstantiated green-claim sentences on six pages (carried).** The flagged sentences are on the four guides listed above, /faq/ ("How is Eco Happy different from a reseller...") and /terms/ ("natural events"). Most are rhetorical lines, not product claims. The Six Senses line on the luxury-resorts guide also needs the client check in High item 5. Who: Claude rewords, owner reviews.

9. **No mail on the ecohappy.in domain (new note).** The domain has no MX record (checked via Google DNS). Nothing live publishes an @ecohappy.in address; all contact points use contact@happypencils.in, and that domain has a working MX (Zoho). So nothing bounces today. Rule: do not publish hello@ecohappy.in until an MX record exists. Who: owner (DNS, Netlify), Claude (check before publishing).

10. **Products with fewer than three FAQs or answers outside 40 to 60 words (Low in the script, grouped here).** 18 products have fewer than three FAQs and 42 answer blocks are outside the 40 to 60 word target. Who: Claude.

11. **Retired-product redirects are 301s, not noindex (acceptable).** The four retired products redirect correctly and are absent from the sitemap. Yesterday's rule wording asked for noindex; a redirect is accepted by the rules, so no action.

## Low (grouped)

1. **og:image width and height missing on all 81 pages.** Intentional per the brief (item 7), needs an image-size step. No action today.
2. **Heading skips on 10 pages and one page with no heading recorded.** Cosmetic, Claude can fix in the template.
3. **IndexNow key not found** in the built site or the repo, which matters for Bing and ChatGPT search. Who: Claude (add key file, then verify in Bing Webmaster).
4. **Third-party emission figures on the home page and the impact calculator** (for example ~2.5 kg CO2e per kg of plastic) and tonnage figures in the Diwali guide. These are cited to outside sources, not Eco Happy's own data, so they are not impact claims, but there is no Impact Ledger row for them. The Impact Ledger itself is still empty (no Eco Happy impact numbers appear live, which is correct).
5. **"Happy Pencils" appears inside quoted Google review text** on /customisation/. Quoted reviews, leave as they are.
6. **Wix-era phrase "make a conscious choice"** on three pages. Copy, owner's voice.
7. **Dispatch wording:** product pages say "dispatched within 3 working days" or "within 7" (Paddy Toran), while the policy says 2 to 3 working days. Only Paddy Toran differs; check whether it is a made-to-order item and say so.
8. **Visible "Happy Pencils" in 81 pages' head and schema** is alternateName in JSON-LD and the GBP name, which is intended. No action.

## Fixed since last report

Nothing is confirmed fixed live since yesterday, because no push has happened since 26 Oct. The fixes are in the six unpushed commits (High 1 and 4). Title and description lengths are all within range on the live site today.

## What's healthy

- All 81 sitemap URLs return 200; the median is about 0.5 s and the slowest is 5.1 s (Medium 1).
- www.ecohappy.in and http:// both reach https://ecohappy.in in one 301 hop.
- TLS certificate is valid until 21 Dec 2026 (36 days away), auto-renewal expected.
- Checkout: create-order returns a valid Razorpay order and key, verify-payment rejects a bad signature with 400, and checkout.js loads (200).
- AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows all.
- Logo, favicon, default OG image, home hero and sampled product images all return 200.
- Every page has one H1, a canonical tag, and a title and description within length. None are noindexed.
- Product schema on all product pages carries offers, the visible price matches the schema price, and shippingDetails and hasMerchantReturnPolicy are present. FAQPage schema is on /faq/ and on 61 pages. Organization and LocalBusiness are on the home page.
- Shipping facts agree across the Shipping & Returns page, the FAQ, meta descriptions and llms.txt: ₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500, dispatch in 2 to 3 working days, delivery in 5 to 7 business days across India.
- Returns facts agree: sold products are not refundable or exchangeable, defects are handled through support. COD is not mentioned anywhere.
- No raw phone digits in visible text. All 237 WhatsApp links use the same number.
- No @ecohappy.in address is published. contact@happypencils.in has a working MX.
- Retired products redirect to the right replacements and are absent from the sitemap. The mandala-book page correctly says the colour pencils are discontinued.
- No fabricated Eco Happy impact figures on the live site.

## Top 3 actions for today

1. Owner: review the six unpushed audit commits and push once. This fixes the four Wix colour-pencil 404s (High 4), the international-shipping wording (High 3, once you confirm it), and the Diwali guide.
2. Owner: decide the international shipping position (High 3), and confirm or remove the named clients on the home, about, events and luxury-resorts pages (High 5).
3. Owner, after the push: submit one test enquiry and check it appears in Netlify Forms (High 2). Then cancel or ignore the audit orders in Razorpay.

## Tooling notes (not site defects)

- The health script still probes /products/ and /api/create-order, which are the wrong paths. Its Critical results are false alarms. Claude to update the script and growth/config.md. Not changed in this run.
- Yesterday's note asked for a probe body that returns 400 without creating an order. That is an owner decision; this run used the brief's body, as instructed.
- The question bank was not re-run; the 11 Nov position stands.
