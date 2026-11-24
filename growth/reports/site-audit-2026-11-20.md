# Site audit: 20 Nov 2026

Run: Fri 20 Nov 2026, scheduled, report-only. No site files were edited, nothing was committed or pushed, and no Netlify, Razorpay or DNS settings were changed. No keys, passwords or tokens were read or entered.

Side effect: the checkout probe created one more unpaid live Razorpay order, order_U2GopoLis3QuQW (₹299: ₹199 book plus ₹100 shipping, The Happy Mandala Book). This is the second day running. Owner: cancel or ignore the audit orders in the Razorpay dashboard, and decide whether the daily order probe should keep running (see Low 6).

Method: all 81 sitemap URLs were fetched from the live site and timed, from both the cloud sandbox and the Mac. The two Python audit scripts were run on the Mac against a fresh copy of the live pages (citability audit: High 1 false positive, Medium 61, Low 167, Info 6; health check: see Tooling notes). Live HTML was checked for the schema, price, policy and claim facts. Git was read on the Mac (read-only).

## Summary

The site is up, fast and taking payments: all 81 pages return 200 (slowest 0.47 s), the Razorpay order and signature checks behave correctly, and all six AI crawlers get 200 on /faq/. Today's count is 0 Critical, 5 High, 7 Medium groups and 6 Low groups. Nothing has changed live since yesterday, and nothing has been fixed live: the deploy is still on the 26 Oct build while seven local commits wait to be pushed, so the Paddy Toran dispatch and international shipping issues cannot be fixed on the live site until that push happens. The health script's "12 critical" are probe-path errors on our side, not site faults.

## Critical (0)

None. The health script reports 12 critical items, but every one comes from the probe querying paths this site does not use (`/products/…` and `/api/create-order`). The real product pages (`/shop/…`) return 200 and both checkout functions answer correctly. Fix for the script: Claude updates it (see Tooling notes).

## High (5)

1. **Live site is three weeks behind the repo (carried, and still growing).** GitHub main and the live site are both `d48b831` (26 Oct). Seven commits wait on this Mac: `250be5b`, `a664936`, `69a6c61`, `d5186e3`, `efaab7a`, `df89d15` and `83818b2`. Visible effects: the Diwali waste guide, the 11 Nov guide rewrites and the Children's Day expansion (14 Nov, already past) are not live, and the zero-waste birthday guide still has no Children's Day section. The Mac working tree is clean and no lock file is present. Fix: the owner reviews the batch and pushes once, under the once-a-day deploy rule. Who: owner.

2. **Paddy Toran says it ships in 7 days, against the shipping policy of 2 to 3 working days (carried, still live).** `/shop/paddy-toran/` says "ships within 7 days" in the body, the bullet list and the FAQ ("Within 7 days of your order"), and marks the product InStock. Fix: the owner confirms the real dispatch time. If it is made to order, the page should say so and the schema should show MadeToOrder; if not, the copy should match the 2 to 3 working days. Who: owner decides, Claude edits (in the push).

3. **FAQ and shipping policy disagree on international orders (carried, still live).** `/faq/` says "We have sent orders to customers abroad. International shipping is priced by destination and weight", but `/shipping-and-returns/` has no international line at all. The matching wording is in commit `69a6c61`, which is not pushed. Fix: push with item 1, and the owner confirms the wording. Who: owner (confirm, push), Claude (check after push).

4. **Named clients shown without confirmed permission (carried).** The live homepage shows Six Senses, Marriott and Infosys logos in the partner strip. `/about/` has a "Marriott Bonvoy corporate gifting" photo caption and marquee. `/blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/` says "We've supplied sustainable stationery to Six Senses Hotels Resorts Spas". Fix: the owner confirms each name and permission, or the names come off the pages. Who: owner decides, Claude edits.

5. **The published address sits on the old brand's domain, and ecohappy.in still cannot send or receive mail (carried).** Every page publishes contact@happypencils.in, which works. Checked today with Google DNS: `ecohappy.in` has no MX record, no SPF record, and `_dmarc.ecohappy.in` does not exist. Nothing live shows an @ecohappy.in address, so nothing bounces today. Rule: do not publish any @ecohappy.in address until its MX record exists. Fix: add ecohappy.in to the mail account that already runs happypencils.in, add MX and SPF in Netlify DNS, and add a basic DMARC record. Who: owner (mail and DNS), then Claude (site copy).

## Medium (7 groups)

1. **Empty alt text on 31 live images (carried, up from 28).** The homepage partner logos and the Instagram photos on `/about/` and `/events/` have `alt=""`. Fix: partner names as alt text, and a short description for each Instagram photo. Who: Claude, after the owner confirms names (High 4).

2. **Product photos below Google Shopping's 800 px minimum, and products with fewer than three photos (carried).** Under 800 px: `mandala-book` (690×630), `recycled-paper-notebook-set-of-2`, `seed-rakhi-lady-finger`, `seed-rakhi-pumpkin`, `seed-rakhi-evil-eye-band`, `seed-rakhi-spinach-and-bittergourd`, `customised-seed-pencils-50`, `plantable-tricolour-flags-pack-of-30`, and the two colour-pencil mandala sets. Fewer than three photos: about 11 products, including `ecohappydiwalihamper`, `seed-rakhi-festive-kit`, `upcycled-cloth-bags-set-of-5` and `-10`, and `mandala-book`. Who: owner (photography or original files).

3. **Thin guides and unsourced green claims (carried).** Guides under the 400-word target: `embracing-sustainability…` (342 words), `how-small-businesses-can-reduce-their-carbon-footprint` (357), `international-zero-waste-day` (230), `plantable-kites-soaring-high` (205), `sustainable-stationery-for-luxury-resorts…` (120), `the-truth-about-sustainable-products…` (301), `understanding-sustainable-labels…` (288). Green-claim sentences with no named material or number appear in several of these, in `/faq/` ("How is Eco Happy different from a reseller…") and in `/terms/`. Who: Claude drafts, owner checks facts.

4. **Product descriptions under the 150-word target (about 16 products).** Examples: `cutlery-kit` (114 words), `diy-animal-keychain-kit` (114), `mandala-book` (138), `reusable-tea-infuser` (143), `seed-rakhi-pumpkin` (148). Who: Claude drafts, owner approves the facts.

5. **Hamper schema has no SKU (carried).** `/shop/ecohappydiwalihamper/` Product schema has no `sku`. Fix: owner assigns the SKU using the convention, then Claude adds it. Who: owner, then Claude.

6. **No IndexNow key file (carried).** `/indexnow.txt` returns 404, so new pages are not pushed to Bing on publish. Who: Claude (add the key file), owner OK first.

7. **Product answer blocks are short (37 products under 40 words, several under 20).** This is the paragraph AI assistants quote, so short blocks cost citations. Who: Claude drafts from facts already on each page, owner approves.

## Low (6 groups)

1. **Shipping copy.** About 37 product pages say "+ ₹100 shipping". That is right up to ₹1,000 and wrong above it, but no product above ₹1,000 was found carrying that line. The ₹1,599 bedsheet correctly says "Free shipping". Who: owner confirms tiers; no change needed today.

2. **Missing social-image dimensions (deliberate).** `og:image:width` and `height` are not set site-wide. Who: Claude, when an image-size step is added.

3. **Em dashes.** None in the visible text of the homepage, shop, about, FAQ or blogs pages. Two remain in `/impact-calculator/` script data (not visible). Who: Claude.

4. **Impact calculator examples.** Calculator outputs use published third-party factors, and the Impact Ledger is still empty. Keep them labelled as calculator outputs. Who: owner decides.

5. **TLS certificate.** The certificate read today from the cloud shows expiry 20 Dec 2026, but that date is exactly 30 days out, which suggests the cloud proxy is substituting its own certificate. Treat as unverified. Re-check from the Mac on 1 Dec. Who: owner (watch), Claude (recheck).

6. **Daily checkout probe creates real unpaid orders.** Two so far (17 and 20 Nov). They do no harm but pile up in the Razorpay dashboard. Who: owner decides whether the probe keeps running daily, or only runs on request.

## Fixed since last report

Nothing has been fixed live. The fixes from 17 Nov are still in the seven unpushed commits.

## What's healthy

- All 81 sitemap URLs return 200. Slowest 0.47 s from the cloud, and no page is over 3 s.
- www.ecohappy.in redirects to ecohappy.in in one 301 hop, and an unknown page returns the branded "Page not found | Eco Happy" 404.
- Checkout: create-order returns 200 with a live order and key, verify-payment rejects a bad signature with 400, and checkout.js loads (200).
- AI crawlers: /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows all and names the sitemap index. llms.txt is present and mentions no discontinued products or cash on delivery.
- Images: the logo, favicon, apple touch icon, default social image, homepage hero and first product images all return 200.
- SEO basics: all 81 pages have a title of 30 to 60 characters, a description of 120 to 160, one H1, a canonical tag and no accidental noindex. Retired colour-pencil and planner pages are out of the sitemap.
- Structured data: Organization and LocalBusiness on every page, Article and BreadcrumbList on blog posts, and FAQPage on /faq/. On all 50 product pages, the schema price appears in the visible text, the availability is set, and shippingDetails and hasMerchantReturnPolicy are present.
- Phone and WhatsApp: no raw phone digits in visible text. The number appears in the LocalBusiness data only.
- Policy facts: "cash on delivery" appears nowhere on the live site. Refund wording is consistent across the FAQ, policy and product pages (no refunds or exchanges except defects). The retired desk calendar 301s to the 2026 version.
- Old Wix links: `/shop/seed-pencils-and-pens/` and `/shop/desk-calendar-2024/` redirect correctly, and `/shop/mandala-books-set-with-colour-pencils/` redirects to `/shop/mandala-book/`.

## Tooling notes (not site defects)

- The health script reports 12 critical items because it probes `/products/…` and `/api/create-order`, which are not this site's paths. Claude to update the script's paths and growth/config.md. Real product URLs and checkout were checked directly and pass.
- The citability script's High "no sitemap-index.xml in dist" was a false positive from how this run's scratch copy was laid out. The live sitemap index is fine.
- The Mac's home disk (`/sessions`) is 100% full. A build or install there may fail, and this run's first attempt to write scratch files failed for that reason. Owner: free some space on the Mac.
- The Mac link dropped and re-connected during the run. All Mac reads succeeded on retry.
