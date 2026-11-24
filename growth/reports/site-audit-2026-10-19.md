# Site audit: 19 Oct 2026

Run: Mon 19 Oct 2026, fired 04:45 UTC (10:15 IST). Scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited. No API keys, passwords or tokens were read or entered. The live site was mirrored from the public internet into a scratch folder outside the synced Documents folder.

Note on the checkout probe: the create-order check sent the valid test order from the task. The live function returned 200 and created one more unpaid order (order_TpdkTG1kowZkWR, ₹299, buyer name "Audit"). Nothing was charged. Please cancel the "Audit" test orders in the Razorpay dashboard (see Low item 4).

Note on the health script: `ecohappy_health_check.py` again reported 12 Criticals. They are the same false alarms from old paths as yesterday, not real site problems (see Medium item 7).

## Summary

The site is up and fast, and checkout, the AI crawlers and the redirects all answer correctly. Today's count is 1 Critical, 2 High, 7 Medium and 5 Low. Nothing new has gone live since yesterday, so the two High items and the Critical from yesterday are unchanged. New today: one unsourced statistic on a blog post, and one uncommitted edit sitting on the Mac.

## Critical (1)

1. **hi@ecohappy.in cannot receive email.** Where: the published address appears 240 times across live pages (mailto links, footer, Contact, FAQ, structured data). The public MX lookup for ecohappy.in returns no MX record; only the SOA and Google site verification records exist. Fix: create a mailbox (Zoho works, as happypencils.in already uses it) and add its MX and SPF records in Netlify DNS. Stopgap: reply "use contact@happypencils.in" and Claude will switch the published address. Who: owner.

## High (2)

1. **Live site is stale, four days behind GitHub main.** GitHub main is 38c177c (15 Oct). The live site still serves an older build: "hand-made" appears on 39 live pages, and the live site has 42 product pages with Product schema, while the source describes 47 products. The Diwali hamper page still returns 404. Fix: in the Netlify dashboard, open the latest deploy for main. If it failed, send the log to Claude. If nothing ran, trigger one deploy today (once-a-day rule). Who: owner (Netlify dashboard), then Claude re-checks.
2. **Two fixes are stuck on the Mac and cannot be pushed from automation.** Local main is two commits ahead of origin: 0cdeeca (16 Oct, alt text on product thumbnails, which clears the empty-alt items below) and aeb1e72 (17 Oct, SEO title for the Diwali hamper). In addition, src/content/products/ecohappydiwalihamper.md has an uncommitted edit (7 lines added, 2 removed), which is not in either commit. A push attempt today failed on credentials again. Fix: owner reviews the uncommitted hamper edit, commits it if wanted, and runs the push from the Mac once; then owner reviews how credentials are set up for scheduled runs. Who: owner.

## Medium (7)

1. **Empty alt text on 42 live pages**, including product pages, the home page, About and Events. The fix is already committed locally in 0cdeeca and waits for the push in High item 2. Who: owner (push), then Claude re-checks.
2. **Product images below Google Shopping's 800 px minimum, and products with fewer than 3 photos.** Examples: the three mandala books (under 800 px), customised-seed-pencils-50, recycled-paper-notebook-set-of-2, several seed rakhis; products with only one or two photos include mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-festive-kit, seed-rakhi-sunflower and both upcycled cloth-bag sizes. Who: owner (photography), then Claude.
3. **Short guides.** Rough word counts on the live pages: zero-waste-birthday-gifts (about 230), plantable-kites-soaring-high (about 280) and sustainable-stationery-for-luxury-resorts (about 330) are below the 400-word floor. International Zero Waste Day is about 420. Who: Claude drafts, owner approves.
4. **Unsourced statistic in a blog title and body (new).** The post at /blogs/the-70-percent-textile-recovery-number-behind-your-gift-bag/ is built on a "70% of textile waste" figure and names no source. The rule that every environmental claim is specific, dated and sourced means the figure needs its source named, or the claim needs softening. This is an industry figure, not an Eco Happy impact number, so the Critical rule for the impact ledger does not apply; Medium is the lower of the two readings. Fix: name the source with a link, or remove the number. Who: Claude drafts, owner decides.
5. **Green-claim wording with no named material or number.** The Terms page says "All products are made with sustainability in mind". Related sentences on several guides (the sustainable-gifts, carbon-footprint, greenwashing and labels posts) need the same check. Fix: name the material or the measured fact, or soften the sentence. The Terms wording needs an owner instruction. Who: owner (wording and policy), then Claude.
6. **Product answer conflicts on pencil material.** The FAQ says the seed pencil has "a seed capsule at one end instead of graphite lead", while the FAQ's own safety answer refers to the "graphite core", and the set-of-4 page says "graphite core". Both can be true (graphite inside, seed capsule at the end), but the wording must match. Fix: owner confirms the construction in one sentence, Claude aligns the three places. Who: owner (confirm), then Claude.
7. **Health-check script is out of date and reports false Criticals.** Today it reported 12 Criticals, all from old paths (/products/, /workshops/, /api/). Checked by hand, every one of these works: the shop uses /shop/, events is /events/, and the functions live under /.netlify/functions/. Fix: update the script and config.md (TOP_PRODUCTS still lists the retired mandala-books-set-with-colour-pencils; the owner needs to name a replacement). Who: Claude, owner (replacement name).

## Low (5)

1. **www.ecohappy.in from plain http takes two hops** (http, then https://www, then the apex). The https www step is one hop. Who: Claude (low priority).
2. **/404.html returns 200** when requested directly. The real missing-page URL returns 404 correctly. Who: Claude.
3. **/indexnow.txt returns 404**, so the IndexNow key file is missing (Bing feeds ChatGPT search). Who: Claude.
4. **Test orders in Razorpay.** Each run's create-order probe leaves an unpaid live-mode order, including today's order_TpdkTG1kowZkWR (₹299) and yesterday's order_TpD9xDwA4Yv0yL. Suggestion: cancel the "Audit" orders in the dashboard, and decide whether the probe should send an invalid body (a 400 check) instead. Who: owner (cancel and decide), Claude (script).
5. **Leftover Happy Pencils name on the Customisation page.** The review line reads "from 157 Google reviews for Happy Pencils (Eco Happy)", and the quoted reviews name the old brand. Also old colour-pencil links (/product-page/happy-colour-pencils-2-boxes and similar) land on /shop/for-artists/, which honestly says "We no longer sell colour pencils, so bring your own." Who: owner (rename decision, destination for old links).

## Fixed since last report

Nothing new is live. The Mac commits 0cdeeca and aeb1e72 remain unpushed. No new fix has been made on the site today.

## Checks passed

- All 77 sitemap URLs return 200. The slowest took 0.61 seconds from the cloud. The sitemap index returns 200.
- The branded 404 page works, and the missing-page URL returns 404.
- https://www.ecohappy.in → https://ecohappy.in is one 301 hop.
- A sample of 20 redirect destinations (products, guides, categories and the sale/shop pages) returns 200 with no extra hop. Not every rule in public/_redirects was re-tested today; the full 108-line pass is still due.
- Checkout: create-order returns 200 with an order and the live public key for a valid body. verify-payment returns 400 for an invalid signature. checkout.js returns 200.
- AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows all agents and lists the sitemap. llms.txt is present.
- Product structured data: all 42 product pages with Product schema were checked. Every schema price matches the visible "now" price, and availability, shippingDetails and hasMerchantReturnPolicy are present. The seven shop listing pages correctly carry no Product schema.
- Shipping facts: the live shipping note on product pages matches the policy (₹100 up to ₹1,000, ₹150 up to ₹1,500, free above, 2 to 3 working days dispatch, 5 to 7 business days delivery). The bedsheet at ₹1,599 is free shipping, which is consistent with the policy.
- Phone digits: none in visible text. The WhatsApp number appears only in wa.me links and structured data, which the owner's rule allows.
- No noindex on live pages. Retired colour-pencil products are not in the sitemap.
- Not checked today: the TLS certificate. This environment reaches the site through a proxy that presents its own certificate, so the expiry date it reports is not meaningful. Yesterday's run recorded an expiry of 17 Nov 2026 with automatic renewal.

## What's healthy

Uptime, speed, redirects, checkout, AI bot access, the product price data, and shipping facts are all correct on the live site. The problems are about what is live versus what is on the Mac (stale deploy and unpushed commits), one missing email setup, and wording.

## Top 3 actions for today

1. Owner: send the email setup fix (create a mailbox and add the MX and SPF records in Netlify DNS), or reply "use contact@happypencils.in" so Claude switches the published address. This is the only Critical.
2. Owner: on the Mac, review the uncommitted hamper edit, then push once, and trigger one Netlify deploy today so the live site matches main (this clears the stale-build High and the 42 empty alt texts together).
3. Owner: cancel the two "Audit" test orders in Razorpay (order_TpdkTG1kowZkWR and order_TpD9xDwA4Yv0yL) and decide on the Terms "sustainability in mind" wording and the pencil construction sentence.
