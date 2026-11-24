# Site audit: 22 Nov 2026

Run: Sun 22 Nov 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited or committed. No keys, passwords or tokens were read or entered.

Side effect: the checkout probe created one more unpaid live Razorpay order, order_U3AlKTuP2sH5fD (₹299, ₹199 book plus ₹100 shipping). This is the fourth day running (21 Nov: order_U2jry6I4bM9DCp). The health script's own create-order probe hit a wrong path and did not create one. Owner: cancel or ignore the audit orders in the Razorpay dashboard, and decide whether the daily checkout probe should keep running.

Method: all 81 sitemap URLs were fetched from the live site and timed, and the mirror was kept outside the synced folder in /tmp/eh-audit-1795339768/site on the Mac (the Mac's home disk is still full, 0 bytes free). The citability audit (--json output at /tmp/eh-audit-1795339768/citability.json) and the health check (/tmp/eh-audit-1795339768/health.txt) were run on the Mac against that mirror. Direct checks were run from the cloud for checkout, verify, TLS, DNS and the live redirect and image URLs. Git was read on the Mac (read-only).

## Summary

The site is up and fast: all 81 pages return 200 (slowest 1.07 s), checkout and signature checks behave correctly, and the AI crawlers get 200. Today's count is 0 Critical, 5 High, 9 Medium groups and 6 Low groups, essentially unchanged from yesterday. Nothing has changed live since 26 Oct, and seven local commits are still waiting to be pushed. The only new fact is that Diwali (8 Nov) has now passed, so the Diwali pages on the live site are out of date.

## Critical (0)

None. Checkout works: create-order returned 200 with a live key ID and correct pricing (₹199 + ₹100 shipping), verify-payment rejected an invalid signature with 400, and the Razorpay checkout script loads with 200. The contact address works: contact@happypencils.in has a mail record (Zoho), so nothing bounces. The health script reports "12 critical" but these are false alarms from its probe list. It asks for /products/... paths, which this site does not use (the site uses /shop/...), and it probed the checkout on a wrong path. Fix: Claude updates the probe list in the script.

## High (5)

1. **The live site is about four weeks behind the repo (carried).** Live and GitHub main are both d48b831 (26 Oct). Seven commits wait on the Mac: 250be5b, a664936, 69a6c61, d5186e3, efaab7a, df89d15 and 83818b2. Not live yet: the Diwali waste guide, the zero-waste birthday guide expansion (live copy is 636 words including page chrome), the Christmas refresh, the Pune Diwali-waste guide (/blogs/what-diwalis-waste-count-leaves-out-about-gift-wrap/ returns 404 live), and the Children's Day wording. Fix: the owner reviews the batch and pushes once, under the once-a-day deploy rule. Who: owner.

2. **Four old colour-pencil URLs return 404 (carried, fixed by the waiting push).** /shop/colour-pencils-set-of-2-boxes/ and /shop/seed-colour-pencils-set-of-2-boxes/, with and without the trailing slash, should 301 to /shop/for-artists/. The redirect rules are in the unpushed commit. Fix: included in the push, then Claude re-checks. Who: owner (push), then Claude.

3. **Paddy Toran says "ships within 7 days" against the 2 to 3 working day policy (carried).** Live at /shop/paddy-toran/ in the body, the bullets and the FAQ, and the product is marked InStock. /shop/all-products/ and the Maharashtra blog repeat the wording. Fix: the owner confirms the real dispatch time. If the item is made to order, say so on the page and set it to MadeToOrder. If not, change the copy to 2 to 3 working days. Who: owner decides, Claude edits.

4. **ecohappy.in still has no mail records (carried).** The DNS resolver (dns.google, 22 Nov) shows no MX record for ecohappy.in, and no SPF or DMARC. The only TXT record is Google's site verification. The published address, contact@happypencils.in, does receive mail, so nothing is bouncing today. Fix: add ecohappy.in to the Zoho account that runs happypencils.in, then add MX, SPF and a basic DMARC record in Netlify DNS. Who: owner. Claude can then switch the published address.

5. **The Impact Calculator shows impact numbers with no row in the impact ledger (carried).** /impact-calculator/ shows figures such as kg CO2e per kg of plastic and recycled paper. They come from labelled third-party emission factors, so they are not invented, but growth/impact-ledger.md still has no rows, and the site's own rule requires one. Fix: the owner either accepts the calculator as a labelled exception (and records that decision in the ledger), or adds one ledger row per factor with its source. Who: owner decides, Claude edits.

## Medium (9 groups)

1. **Diwali copy is stale now that Diwali has passed (new framing, same items).** The Diwali hamper at /shop/ecohappydiwalihamper/ is still sold as a Diwali offer. The live blog /blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/ still says "before Diwali on Sunday, 8 November". The Children's Day guide (14 Nov) is also past its date. Fix: the owner decides whether the hamper stays on sale as a general hamper or is paused until next year, and Claude rewords the dated lines. Who: owner decides, Claude edits.

2. **The retired brand name appears in visible text on /customisation/ (carried).** The rating line reads "4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy), as of September 2026". Fix: change it to "Eco Happy". Who: owner OK, then Claude.

3. **Named clients on the live site (carried).** The homepage partner strip shows Six Senses, Marriott and Infosys. /about/ uses a Marriott Bonvoy photo. The luxury resorts guide names Six Senses. The owner said "keep as written" on 18 Oct, but the source is not recorded in knowledge.md, and display permission for the 19 partner logos is still unconfirmed. Fix: record the source and written OK for each name, or remove the logos. Who: owner.

4. **Product answer blocks are short, and many products have one FAQ (carried).** About 40 product answers are under 40 words, and about 17 products have only one FAQ (target three to five). Fix: rewrite from facts already on each page, with owner approval of the voice. Who: owner approves, Claude drafts.

5. **Product photos (carried).** Eleven products have fewer than three photos, including the Diwali hamper (one photo), seed-rakhi-festive-kit, and the upcycled cloth bag sets. Nine main photos are under Google Shopping's 800 px minimum, for example mandala-book (690×630). Fix: the owner shoots or re-exports. Who: owner.

6. **Short thin guides and an unfinished-looking post (carried).** /blogs/zero-waste-birthday-gifts/ is still the pre-11 Nov version live. Several other guides are under 400 words. Fix: push the batch, then the owner supplies sourced figures for the rest. Who: owner, Claude.

7. **Unsubstantiated green-claim wording remains (carried).** Examples: the Six Senses paragraph, "eco-friendly" and "sustainable" used on their own in several guides, and the /faq/ line describing Eco Happy as "a reseller of sustainability-branded products". Fix: Claude rewrites once the owner agrees the wording. Who: owner, Claude.

8. **Image alt text and heading order (carried).** Decorative Instagram and partner-logo tiles have empty alt text, and ten listing pages skip from H1 to H3. Fix: the owner confirms the alt text, then Claude fixes the heading order. Who: owner, Claude.

9. **IndexNow key file missing (carried).** /indexnow.txt returns 404, so new content is not pushed to Bing. Fix: Claude adds the key file. Who: Claude.

## Low (6 groups)

1. Titles of 61 to 65 characters on 10 pages (the live copy is slightly longer than the repo build, which measures 57 to 59). Fix: Claude shortens them after the push.
2. The Open Graph image tags have no width and height (known and deliberate). Fix: Claude adds them when an image-size step is added.
3. Three pages still use the Wix-era phrase "make a conscious choice" (/shop/seed-pens-100-bulk/, /shop/seed-pens-set-of-10/, /shop/upcycled-diary-a5/). Fix: Claude rewords on approval.
4. /admin/ returns 200 publicly (the Decap login). It is noindexed and login-gated, so this is informational only.
5. Two em dashes remain inside the Impact Calculator's script data (not visible text). Fix: Claude removes them.
6. The health script's redirect check flags /sale as wrong because it expects a 200. The live 301 to /shop/?sale=1 is correct. Fix: Claude updates the script.

## Fixed since the last report (21 Nov)

Nothing has changed live since yesterday. The only edits were to the report files.

## What's healthy

- Up and fast: 81 of 81 sitemap pages return 200, slowest 1.07 s. The branded 404 page works (a missing URL returns 404 with the site's own page).
- Domain: www.ecohappy.in → ecohappy.in in one 301 hop. HTTPS serves on every request. The certificate read from the cloud shows an expiry of 22 Dec 2026, but the cloud proxy substitutes its own certificate, so treat that as unverified. The Mac reading from 21 Nov showed 21 Dec, and Netlify auto-renews.
- Redirects: 93 of 98 Wix-era rules resolve correctly. The five failures are the four unpushed colour-pencil rules (High 2) and the /sale false alarm (Low 6). No redirect points at a retired product.
- Checkout: create-order returns 200 with correct pricing and the live key; verify-payment rejects an invalid signature with 400; checkout.js loads with 200.
- AI search: robots.txt allows all crawlers. llms.txt and the sitemaps are present and return 200. The FAQ page answers correctly to the AI crawlers.
- SEO basics: 71 of 81 pages are fully in range, and the 10 flagged are title-length items (Low 1). Descriptions are in range on every page, every page has one H1 and a canonical tag, and there is no accidental noindex. Retired products are out of the sitemap.
- Structured data: 43 of 43 Product blocks carry shippingDetails and hasMerchantReturnPolicy, and the schema prices match the visible prices. The phone digits that appear on pages are inside JSON-LD, not visible text.
- Images: the logo and default Open Graph image return 200.
- Shipping facts are consistent across pages, and no live page mentions COD.
- No fabricated impact totals on the About page.
- Deploy freshness: local main is 7 commits ahead of origin/main, and the working tree is clean. Nothing is uncommitted.

## Checks skipped or limited

- The Mac's home disk is full (0 bytes free on the /sessions volume). The audit ran from /tmp instead, which worked.
- The HTTPS expiry date could not be verified from the cloud (proxy substitutes the certificate).
- The health script's product probes, its checkout path and its redirect expectation for /sale are wrong, so its "critical" count is not a real site fault. Fix: Claude updates the script.
- Question-bank coverage was not re-run in full this session; the question bank is only partly tracked, and the 21 Nov run's status still stands.

## Top 3 actions for today

1. Owner: review the seven waiting commits and push them once under the once-a-day deploy rule. This puts the Diwali waste guide, the Children's Day and Christmas updates, the Pune Diwali-waste guide and the four colour-pencil redirects live.
2. Owner: cancel or ignore the unpaid audit orders in the Razorpay dashboard (order_U3AlKTuP2sH5fD today, and the 21 Nov order order_U2jry6I4bM9DCp), and decide whether the daily checkout probe should keep running.
3. Owner: decide what to do with the Diwali hamper and the Diwali posts now that the date has passed, confirm the Paddy Toran dispatch time, and set up mail for ecohappy.in (MX, SPF, DMARC).
