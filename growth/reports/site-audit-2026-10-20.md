# Site audit: 20 Oct 2026

Run: Tue 20 Oct 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, no files in the repo were edited, nothing was committed or pushed. No API keys, passwords or tokens were read or entered. The live site was mirrored into a scratch folder outside the synced Documents folder.

Note on the checkout probe: the create-order check sent the valid test body from the task. The live function returned 200 and created one more unpaid live-mode order, order_Tq0FKCVJ08CRpp (₹299, buyer name "Audit"). Nothing was charged. Please cancel the "Audit" test orders in the Razorpay dashboard (see Low item 4).

Note on the health script: `ecohappy_health_check.py` again reported 12 Criticals. They are the same false alarms from old paths as the last few days (see Medium item 7).

## Summary

The site is up, fast and answering correctly: all 77 sitemap pages return 200 (slowest 1.1 s), checkout opens and rejects bad signatures, and every AI crawler gets a 200. Today's count is 1 Critical, 2 High, about 10 Medium groups and several Low items, the same as yesterday. Nothing new has gone live, but one more blog post (19 Oct) is now waiting on the Mac, so there are three unpushed commits. The Critical is still the missing mail record for the published address (hi@ecohappy.in).

## Critical (1)

1. **hi@ecohappy.in cannot receive email.** Where: the address appears across the live site (mailto links, footer, Contact, FAQ, structured data). The public MX lookup for ecohappy.in returns no mail server; only the nameserver record and the Google verification record exist. Fix: create a mailbox (Zoho works, as happypencils.in already uses it) and add its MX and SPF records in Netlify DNS. Stopgap: tell Claude to switch the published address to contact@happypencils.in. Who: owner.

## High (2)

1. **Live site is stale, about five days behind GitHub main.** GitHub main is 38c177c (15 Oct). The live site still serves the build from before it. The Diwali hamper page is absent from the live sitemap (live 77 pages; source 78), and the 15 Oct commit did not reach the live site. Fix: open the Netlify dashboard, check the latest deploy for main. If it failed, send the log to Claude. If nothing ran, trigger one deploy today (once-a-day rule). Who: owner (Netlify dashboard), then Claude re-checks.
2. **Three finished commits and one edit are stuck on the Mac, and automation cannot push.** Local main is three commits ahead of origin: 0cdeeca (16 Oct, alt text on product thumbnails, which clears the empty-alt items below), aeb1e72 (17 Oct, SEO title for the Diwali hamper) and 3ed7a27 (19 Oct, the blog post on India's draft Ecomark rules). There is also an uncommitted edit to src/content/products/ecohappydiwalihamper.md (7 lines added, 2 removed). A push dry-run today failed with "could not read Username for 'https://github.com'", so no scheduled run can push. Fix: owner reviews the hamper edit and the new blog post, commits what is wanted, and pushes once from the Mac; then owner decides how credentials will be provided to scheduled runs. Who: owner.

## Medium (grouped)

1. **Images without alt text on most product and content pages**, including the home page, About, Events and most product pages (42 pages in yesterday's count, same picture today). The fix is already committed locally in 0cdeeca and waits for the push in High item 2. Who: owner (push), then Claude re-checks.
2. **Product images below Google Shopping's 800 px minimum, and products with fewer than 3 photos.** Under 800 px: advanced-mandala-book-with-colour-pencils, beginners-mandala-book-with-colour-pencils, mandala-books-set-with-colour-pencils, customised-seed-pencils-50, plantable-tricolour-flags-pack-of-30 (three images), recycled-paper-notebook-set-of-2, the seed rakhis, mandala-book (both images). Fewer than 3 photos: mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, and others. Who: owner (photography), then Claude.
3. **Thin guides (under 400 words).** Script word counts today: plantable-kites-soaring-high 111 words (yesterday's estimate was about 280, so the script may be counting only the main body; check before rewriting), international-zero-waste-day 230, how-small-businesses-can-reduce-their-carbon-footprint 359, embracing-sustainability-top-eco-friendly-corporate-gifting-trends-for-2025 342. Also low on numbers or named sources: the Christmas gifting guide (2 signals in 449 words) and the three guides with no stat at all. Who: Claude drafts, owner approves.
4. **Guides with no cover image.** Four guides have no real cover photo: can-you-trust-the-recycled-claim-on-your-diwali-gift, childrens-day-gifts-beyond-the-toy-aisle, diwali-gifts-and-hampers-why-eco-friendly-matters, and embracing-sustainability-top-eco-friendly-corporate-gifting-trends-for-2025. Who: owner (photos), then Claude.
5. **Unsourced statistic in a blog post.** /blogs/the-70-percent-textile-recovery-number-behind-your-gift-bag/ is built on a "70% of textile waste" figure. The page now names a Ministry of Textiles report in its description, but the body should name the source with a link, or soften the number. This is an industry figure, not an Eco Happy impact number. Who: Claude drafts, owner decides.
6. **Green-claim sentences with no named material, number or source.** Live guides: how-small-businesses-can-reduce-their-carbon-footprint (2 sentences), sustainable-stationery-for-luxury-resorts-across-the-globe (2, including a named-client claim that needs the client's permission to name), the-truth-about-sustainable-products (3), understanding-sustainable-labels (2), what-are-sustainable-gifts (7). Live pages: the FAQ ("How is Eco Happy different from a reseller...") and the Terms ("All products are made with sustainability in mind"). Fix: name the material or the measured fact, or soften the sentence. The Terms wording needs an owner instruction. Who: owner (wording and policy), then Claude.
7. **Health-check script and monitor checklist are out of date (false Criticals).** Today it reported 12 Criticals, all from old paths (/products/, /workshops/, /api/, and an old category list). By hand, all work: the shop uses /shop/, events is /events/, the functions live under /.netlify/functions/. The category pages that still exist under the old names redirect correctly to the new categories (for example /shop/home-and-travel/ goes to /shop/employee-welcome-kits/), so this is not a site fault. Fix: Claude updates the script, the category list and config.md. TOP_PRODUCTS still lists the retired mandala-books-set-with-colour-pencils; the owner needs to name a replacement. Who: Claude, owner (replacement name).
8. **Home page meta description is 108 characters** (target 120–160). Who: Claude drafts, owner approves wording.
9. **Pencil construction wording.** The live pages describe the seed pencil core as "graphite core" in some places and "seed capsule instead of graphite lead" in one FAQ answer. Both can be true, but the wording should match. Who: owner confirms the construction in one sentence, Claude aligns the copy.
10. **Short product descriptions** (under the 150-word target) on about ten products, and no FAQs or a single image on the Diwali hamper (unpublished, see High 1). Who: Claude drafts, owner approves.

## Low (5 groups)

1. **Open Graph image has no width, height or alt text** on almost every page (the script's check 2E). Who: Claude.
2. **Heading skip** (h1 straight to h3) on the home page and the corporate gifting page. Who: Claude.
3. **/indexnow.txt returns 404**, so the IndexNow key file is missing (Bing feeds ChatGPT search). Who: Claude.
4. **Test orders in Razorpay.** Each run's create-order probe leaves an unpaid live-mode order, including today's order_Tq0FKCVJ08CRpp (₹299) and yesterday's ones. Suggestion: cancel the "Audit" orders in the dashboard, and let the probe send an invalid body (expect 400) rather than a valid order. Who: owner (cancel, decide), Claude (script).
5. **Leftover old brand and old links.** The Customisation page's review line says "from 157 Google reviews for Happy Pencils (Eco Happy)". Old colour-pencil links (/product-page/happy-colour-pencils-2-boxes and similar) land on /shop/for-artists/, which honestly says the colour pencils are no longer sold. Also: http://www.ecohappy.in takes two hops (to https://www, then to the apex). Who: owner (rename and destination decisions), Claude (hop fix).

## Fixed since last report

Nothing new is live, and nothing was fixed on the site today. The stale .git/index.lock that blocked commits in October is gone (no lock files are present today).

## Checks passed

- Availability: all 77 sitemap URLs return 200 from the mirror (slowest 1.1 s); the sitemap index, robots.txt, llms.txt return 200. The branded missing-page URL returns 404 correctly.
- Redirects: https://www.ecohappy.in → https://ecohappy.in is one 301 hop. A 15-URL sample of the Wix redirect table (for example /our-story → /about/, /bulkbuy → /gifting/corporate/, /product-page/eco-happy-paddy-toran → /shop/paddy-toran/) all resolve in one hop to a 200. The full 95-line table was not re-tested today.
- Checkout: create-order returns 200 with an order id and a public key for a valid body. verify-payment returns 400 for an invalid signature and 405 for a GET (correct: POST-only). checkout.js returns 200.
- AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot.
- Contact: the WhatsApp number (919422062333) is the same in every wa.me, tel: and structured-data link. No raw digits appear in visible text on the Contact page.
- Shipping facts: the live product-page shipping copy and the structured data match the policy (dispatch 2 to 3 working days, delivery 5 to 7 days across India, from ₹100). The shipping details are present on the 41 product offers that carry them.
- Product structured data: the script found no schema price that differs from the visible price.
- Certificate: Let's Encrypt, valid until 21 Dec 2026 (about 62 days), so no renewal action is needed inside the 14-day window.
- Retired colour-pencil products are not in the sitemap.

## What's healthy

Uptime, speed, the main redirects, checkout, AI bot access, the contact number, the shipping facts and the product price data are all correct on the live site. The problems are about the gap between live and the Mac (a stale deploy and unpushed commits), one missing mail setup, and wording.

## Not run today

Question coverage (growth/question-bank.md) and the full 95-line redirect pass were not re-run. The TLS check was run from the Mac, so it reflects the public certificate.

## Top 3 actions for today

1. Owner: fix mail for hi@ecohappy.in (create the mailbox and add MX and SPF in Netlify DNS), or tell Claude to switch the published address to contact@happypencils.in. (Critical)
2. Owner: open the Netlify dashboard for main, find out why 38c177c is not live, and trigger one deploy today. (High)
3. Owner: review the hamper edit and the 19 Oct blog post, commit what you want, and push the Mac's commits once. Then cancel the "Audit" test orders in Razorpay. (High, Low)
