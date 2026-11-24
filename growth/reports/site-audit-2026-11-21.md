# Site audit: 21 Nov 2026

Run: Sat 21 Nov 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited or committed. No keys, passwords or tokens were read or entered.

Side effect: the checkout probe created one more unpaid live Razorpay order, order_U2jry6I4bM9DCp (₹299: ₹199 book plus ₹100 shipping). This is the third day running. Owner: cancel or ignore the audit orders in the Razorpay dashboard, and decide whether the daily checkout probe should keep running.

Method: all 81 sitemap URLs were fetched from the live site and timed, from the cloud sandbox and from the Mac (mirror kept outside the synced folder, in /tmp, because the Mac's home disk is full). The citability audit and the health check were run on the Mac against that live mirror. Live HTML was checked for schema, price, policy and claim facts. Git and the redirect file were read on the Mac (read-only). The health check was run with payments skipped to avoid extra test orders.

## Summary

The site is up and fast: all 81 pages return 200 (slowest 0.44 s), checkout and signature checks behave correctly, every AI crawler gets 200 on /faq/, and every product's schema price matches its visible price. Today's count is 0 Critical, 4 High, 9 Medium groups and 6 Low groups. Nothing has changed live since yesterday, and seven local commits are still waiting to be pushed. Two new things: the Diwali copy is now out of date (Diwali was on 8 November), and four old colour-pencil URLs return 404 until the waiting push goes out.

## Critical (0)

None. Checkout works (order created at the correct price, live key ID returned, bad signature rejected with 400, Razorpay checkout script loads with 200). No contact address bounces: contact@happypencils.in has a working mail record (Zoho), verified today. The health script's "10 critical" are probe-path errors on its side: it asks for /products/…, /learn/, /workshops/ and /robots.txt-style paths this site does not use, and its probes for /robots.txt and /sitemap-index.xml pass when fetched directly. Fix for the script: Claude updates the probe list.

## High (4)

1. **The live site is three weeks behind the repo (carried, unchanged).** GitHub main and the live site are both d48b831 (26 Oct). Seven commits wait on the Mac: 250be5b, a664936, 69a6c61, d5186e3, efaab7a, df89d15 and 83818b2. Visible effects: the Diwali waste guide, the 11 Nov guide rewrites, the zero-waste birthday guide expansion, the Christmas guide refresh and the Pune Diwali-waste guide are not live. Fix: the owner reviews the batch and pushes once, under the once-a-day deploy rule. Who: owner.

2. **Two products say they ship in 7 days, against the shipping policy of 2 to 3 working days (carried, still live).** `/shop/paddy-toran/` says "ships within 7 days" in the body, the bullets and the FAQ, and is marked InStock. `/shop/all-products/` repeats "ships within 7 days" for the Pawfect Pet Desk Calendar, which is marked MadeToOrder in its schema. The Maharashtra blog also repeats the Paddy Toran wording. Fix: the owner confirms the real dispatch time. If the items are made to order, say so on the page and in the policy; if not, change the copy to 2 to 3 working days. Who: owner decides, Claude edits (after the push).

3. **ecohappy.in still cannot send or receive mail (carried).** Checked today with the public DNS resolver: ecohappy.in has no MX record. The site publishes contact@happypencils.in, which does receive mail, so nothing is bouncing now. But the new domain earns no email trust, and anyone can spoof mail from it. Fix: add ecohappy.in to the Zoho account that already runs happypencils.in, then add MX, SPF and a basic DMARC record in Netlify DNS. Then Claude can switch the published address if wanted. Who: owner.

4. **The Impact Calculator shows impact numbers with no row in the impact ledger (carried).** `/impact-calculator/` shows figures such as "kg plastic avoided" and "kg CO2e avoided" per order. `growth/impact-ledger.md` still has no filled-in rows, and the site's own rule says no impact number may appear without a ledger row. The numbers come from published third-party emission factors and are labelled as such, so they are not invented, but the rule is not met. Fix: the owner either accepts the calculator as a labelled exception (and writes that decision in the ledger), or adds one ledger row per factor with its source. Who: owner decides, Claude edits the ledger or the page wording.

## Medium (9 groups)

1. **Diwali copy is stale after 8 November.** The Diwali hamper (`/shop/ecohappydiwalihamper/`) is still sold as a Diwali offer, with its FAQ and the gifting pages still framed around Diwali. The live blog `/blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/` still says "before Diwali on Sunday, 8 November". The Children's Day guide (14 Nov) is also past. Fix: the owner decides whether the hamper stays on sale as a general hamper or is paused until next year; Claude then rewords the dated lines. Who: owner decides, Claude edits.

2. **Four old colour-pencil URLs return 404 (new, pending the push).** `/shop/colour-pencils-set-of-2-boxes/` and `/shop/seed-colour-pencils-set-of-2-boxes/`, with and without trailing slash, are in the redirect file, which was added in 69a6c61 and is not yet live. Fix: included in the push. Who: owner (push), then Claude checks.

3. **Thin or unfinished guides on the live site.** `/blogs/zero-waste-birthday-gifts/` is 354 words live (the 11 Nov expansion to about 740 words is unpushed). Five other guides are under 400 words: the sustainable-gifts/greenwashing/labels posts, kites, and the 2026 stat-light post on the luxury resorts guide. Fix: push the 11 Nov batch; sourced figures for the rest are an owner decision. Who: owner, Claude.

4. **Unsubstantiated green-claim sentences remain on live guides and pages (carried).** Examples: the luxury resorts guide's Six Senses paragraph (see item 5 below); the sustainable-gifts guide's "eco-friendly on its own"-type sentences (these are rhetorical, but the site's own rule asks for a named material on claims); `/terms/` "not responsible for delays caused by natural events"; `/faq/` "a reseller of sustainability-branded products". Fix: Claude rewrites once the owner agrees the wording. Who: owner, Claude.

5. **Named clients shown on the live site.** The homepage partner strip shows Six Senses, Marriott and Infosys; `/about/` has a Marriott Bonvoy photo; `/blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/` says "We've supplied sustainable stationery to Six Senses Hotels Resorts Spas". The owner confirmed "keep as written" on 18 Oct, but the source is not yet recorded in knowledge.md, and display permission for the 19 partner logos is still unconfirmed. Fix: record the source and written OK for each name, or remove the logos. Who: owner.

6. **Customisation page still uses the retired brand name in Claude-written copy (carried).** `/customisation/` reads "4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy), as of September 2026". The quotes beneath are real customer words and are fine. Fix: change the line to "Eco Happy". Who: owner OK, then Claude.

7. **Product answer blocks and short product descriptions.** About 40 product pages have an answer paragraph under 40 words, and 17 products have only one FAQ (target three to five). Fourteen product descriptions are 110 to 148 words (target 150 to 300). Fix: rewrite from facts already on each page, with owner approval of the voice. Who: owner approves, Claude drafts.

8. **Product photos.** Eleven products have fewer than three photos, including `/shop/ecohappydiwalihamper/` (one), `/shop/seed-rakhi-festive-kit/` (one), `/shop/upcycled-cloth-bags-set-of-5/` and `set-of-10/` (one each). Nine products have main photos under Google Shopping's 800 px minimum, for example `mandala-book` (690×630), `recycled-paper-notebook-set-of-2` (720×1280) and `seed-rakhi-lady-finger`. Fix: the owner shoots or re-exports. Who: owner (photography).

9. **Image alt text and heading structure.** The partner-logo tiles and the Instagram tiles on the homepage, About and Events have empty alt text (decorative, but the owner should confirm). Ten listing pages skip from H1 to H3. The IndexNow key file (`/indexnow.txt`) returns 404, so new content is not pushed to Bing. Fix: Claude adds alt text after owner review, fixes the heading order and adds the IndexNow key file. Who: owner (alt text review), Claude.

## Low (6 groups)

1. The Open Graph image on every page has no width and height in its tags (known and deliberate). Fix: Claude adds them when an image-size step is added.
2. Three pages (`/shop/seed-pens-100-bulk/`, `/shop/seed-pens-set-of-10/`, `/shop/upcycled-diary-a5/`) still use the Wix-era phrase "make a conscious choice". Fix: Claude rewords on approval.
3. The `/admin/` page returns 200 publicly (the Decap login). It is noindexed and login-gated, so this is informational only.
4. The health-check script's probe list uses paths this site does not use, so its "critical" count is not a real site fault. Fix: Claude updates the script.
5. The robots.txt "missing" result from the citability script is a mirror artifact: the live robots.txt returns 200 and allows all AI crawlers.
6. `/learn/` redirects to `/blogs/` in one hop, which is correct. The `/workshops/` and `/products/…` paths return 404, as expected, because they are not part of the site.

## Fixed since the last report (20 Nov)

Nothing has changed live since yesterday. The only edits this run were to the report file itself.

## What's healthy

- Up and fast: 81 of 81 sitemap pages return 200, slowest 0.44 s. The branded 404 page works.
- Domain: www.ecohappy.in → ecohappy.in in one 301 hop. HTTPS certificate valid until 21 Dec 2026 (auto-renews).
- Redirects: 94 of 98 non-wildcard rules resolve to 200 in one hop. The four failures are the unpushed colour-pencil rules (Medium 2). No redirect points at a retired product page.
- Checkout: create-order returns 200 with correct pricing (₹199 + ₹100 shipping), the live key is present, verify-payment rejects a bad signature with 400, and the Razorpay checkout script loads.
- AI search: robots.txt allows all crawlers, and GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all get 200 on /faq/. llms.txt is present with the GSTIN and the international-shipping wording.
- SEO basics: titles and descriptions in range on all pages, one H1, canonical tags and OG/Twitter tags present, no accidental noindex, retired products out of the sitemap.
- Structured data: Product schema on all 43 product pages, and every price in the schema equals the visible price. Category pages correctly have no Product schema. FAQPage on /faq/.
- Contact and forms: all 236 WhatsApp links use the same number, no raw phone digits appear in visible text, and the Netlify forms (orders and enquiries) are declared on their pages.
- Shipping facts: ₹100 / ₹150 / free above ₹1,500 is consistent across product pages. Free shipping appears only on the ₹1,599 bedsheet, where it is correct. No live page mentions COD. Refund wording is consistent across FAQ, Shipping & Returns and Terms.
- No em dashes in visible text, no "plastic-free" claims on the product pages, and no fabricated tree or plastic totals (the About page explains why none are published).

## Top 3 actions for today

1. Owner: review the seven waiting commits and push them once, under the once-a-day deploy rule. This puts the Diwali waste guide, the Children's Day and Christmas updates and the colour-pencil redirects live.
2. Owner: decide the Paddy Toran and Pawfect dispatch times (High 2), and whether the Diwali hamper stays on sale now that Diwali has passed (Medium 1).
3. Owner: set up mail for ecohappy.in (MX, SPF, DMARC) and decide how to handle the impact calculator's numbers against the empty ledger (High 3 and 4).
