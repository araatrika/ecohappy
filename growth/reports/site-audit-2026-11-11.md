# Site audit: 11 Nov 2026

Run: Wed 11 Nov 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site files were edited, nothing was committed or pushed, and no keys, passwords or tokens were read or entered. Side effect: the checkout probe created one more unpaid live Razorpay order (see Notes).

## Summary

The site is up and healthy: all 81 sitemap pages return 200 (slowest 0.45 s), checkout answers correctly and the card-gateway script loads. Count today: 0 Critical, 2 High (both carried from earlier reports and waiting on owner decisions, plus one new High: an old Wix colour-pencil URL returns 404 even though a redirect rule exists for it), about 6 Medium groups and several Low. New since yesterday: two local commits from the 10 Nov fix run (a664936, 250be5b) are not yet pushed, so the Diwali waste guide is not live.

## Critical (0)

None.

## High (3)

1. **International shipping contradiction (carried since 30 Oct).** /faq/, answer to "Do you ship outside India?", says "We have sent orders to customers abroad", while the shipping policy describes delivery within India only. Where: src/content/pages/faq.md (about lines 40 to 42). Fix: the owner writes the real international position in one line; Claude then rewrites or removes the answer. Who: owner decides, Claude edits.

2. **Named clients shown without confirmed permission (carried).** The homepage "Teams we have made gifts for" block shows 19 partner logos, and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/ names Six Senses properties as customers. Fix: the owner confirms each name has permission and a source, or they come off the pages. Who: owner decides, Claude edits.

3. **Old Wix colour-pencil URL returns 404 (new finding).** https://ecohappy.in/shop/colour-pencils-set-of-2-boxes/ returns 404. The deployed public/_redirects has a rule for it at line 124 (sends it to /shop/for-artists/, which returns 200), so the rule is not firing on the live site. The same rule works for the URL without its trailing slash. Fix: Claude checks the rule order and the trailing-slash form in the next interactive session, then redeploys once with the other fixes. Who: Claude, after owner approval of a push.

## Medium

1. **Two local commits not pushed.** Local main is 2 commits ahead of GitHub and the live site: a664936 (audit fixes from 10 Nov) and 250be5b (Diwali gift-wrap guide, draft set to live). Live still matches GitHub (d48b831 from 26 Oct plus no newer pushes). Fix: owner reviews the Diwali guide, then pushes once. Who: owner.
2. **Stale Git lock file.** .git/HEAD.lock (0 bytes, created 10 Nov 16:39) is still in the repo folder. It will block the next commit. Not removed in this run (report-only). Fix: remove it in the next interactive session with delete permission, once no git process is running. Who: Claude with owner approval.
3. **No mail record for ecohappy.in.** The DNS MX lookup for ecohappy.in returns nothing. Every mailto link on the live site uses contact@happypencils.in, whose mail server works (Zoho), so nothing bounces today. Fix: before any @ecohappy.in address goes on the site, add MX, SPF and DMARC. If it is published without MX, this becomes Critical. Who: owner.
4. **Diwali wording out of date.** /blogs/diwali-gifts-and-hampers-why-eco-friendly-matters/ still says "Diwali falls on Sunday, 8 November" (down from four pages on 10 Nov). Fix: owner picks whether festive pages say Diwali has passed and point to the next season. Who: owner decides, Claude edits.
5. **Thin guides and unsubstantiated green-claim sentences.** Guides under 400 words: zero-waste birthday gifts (about 35 words of body), plantable kites (98), sustainable stationery for resorts (120), the small-business carbon guide (357), the sustainable-labels guide (288), international zero waste day (230), the greenwashing guide (301) and the 2025 corporate-gifting guide (342). Several sentences use "sustainable" or "eco-friendly" without a material or number. Fix: Claude expands these under Sprint 3A with specific, sourced facts; no impact numbers without a ledger row. Who: Claude.
6. **Product photos and copy.** About 12 product images are below the 800 px Google Shopping minimum, about 9 products have fewer than three photos, and the Diwali hamper has no SKU, no FAQs and one image. Several product descriptions are under 150 words. Fix: owner supplies photos and the hamper SKU; Claude adds FAQs and expands copy. Who: owner (photos, SKU), Claude (copy).
7. **Paddy Toran dispatch time.** /shop/paddy-toran/ says dispatch "within 7 working days", while the rest of the shop says 2 to 3. It may be deliberate for this made-to-order item. Who: owner confirms.

## Low

- og:image width, height and alt are missing on about 50 pages. Already on the known list as intentional. No action unless wanted.
- Empty alt text on the homepage (25 images), /about/ (3) and /events/ (3). Valid if decorative, such as the scrolling tracks. Who: Claude to confirm.
- Heading levels skip from h1 to h3 on about 8 pages (collection pages, the home page, the gifting pages). Who: Claude, next content pass.
- /customisation/ still says "from 157 Google reviews for Happy Pencils (Eco Happy)" and quotes a review that names Happy Pencils. The stat is accurate; the old name is visible. Who: owner decides the wording.
- Six /shop/ collection pages show several prices but no Product schema. Looks deliberate for collections. Who: owner confirms.
- The GSTIN is printed on the live policy page and in llms.txt, but the project brief still lists it as pending. Who: owner confirms it is the real number.

## Fixed since last report

Phone digits no longer appear in visible text on any of the 81 live pages. The "Diwali falls on Sunday" wording was fixed on three of four pages. The draft Diwali gift-wrap guide is now committed (250be5b), though not yet live.

## What's healthy

- Availability: all 81 sitemap URLs return 200 (fastest about 0.4 s, slowest 0.45 s). The branded 404 page works.
- Redirects: www.ecohappy.in redirects to ecohappy.in in one 301. The retired mandala-book URL redirects correctly. 14 of 15 sampled Wix redirects reach a final 200 in one hop (the colour-pencil one is High 3).
- HTTPS certificate valid until 11 Dec 2026, which is about 30 days, so outside the 14-day warning window.
- Checkout: the create-order function returns 200 for a valid order (live Razorpay key). verify-payment returns 405 to a GET and 400 to a bad signature. checkout.js returns 200.
- Product schema: on all product pages the offer price matches a visible price, and shipping and returns fields are present. One product (Diwali hamper) has no SKU.
- AI and search access: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows them and lists the sitemap. llms.txt returns 200.
- SEO basics: every page has a title, a description (where the scan length check passed), one H1 and a canonical. JSON-LD parses on all 81 pages. Organization and LocalBusiness appear on every page. FAQPage schema is present on /faq/ and on product and guide pages. Article and BreadcrumbList are on every guide.
- Contact: one WhatsApp number on every wa.me link. The published email domain (happypencils.in) has a working mail server.
- Images: the logo, default OG image, homepage hero, favicon and sampled product images return 200.
- Search Console verification TXT record is live.

## Question coverage

Not fully re-run today. The 10 Nov position stands: cash on delivery is still not answered on any page (none found in a live scan), international shipping is contradicted (High 1), and no page gives a Diwali last-order date.

## Notes on this run (tooling, not site defects)

- The checkout probe used the body from today's brief (mandala-book, quantity 1). It created a live Razorpay order, unpaid: order_TykiX3OKkjHxtZ (₹299). Yesterday's run created order_TyWeU0uF7XaILq. Owner: cancel or ignore the audit orders in Razorpay. Recommendation: switch the probe to a non-JSON body, which earlier runs showed returns 400 "Invalid request body" without creating an order.
- The health-check script still tests retired paths (/products/… for 10 products, /workshops/) and an old payment path. Its 12 Critical results and payment 404s are false alarms: the products live at /shop/… and return 200. Claude to update the page list in growth/config.md and the script.
- The Mac folder has almost no free space and the citability script's image checks ran against a mirror without image files. Its image "missing" High items (about 140) are artifacts of the mirror, not site defects. The content, data and redirect checks ran against the staged package copies.
- Live copies of robots.txt, llms.txt and the sitemaps were checked directly and are fine.

## Top 3 actions for today

1. Owner: write down the real international shipping position (High 1), confirm or remove the named clients (High 2), and review the 10 Nov commits (Medium 1). Then push once.
2. Owner: cancel or ignore the unpaid audit orders in Razorpay, and say whether the daily checkout probe may keep creating orders (or accept the non-JSON probe change).
3. Claude, next interactive session: fix the Wix colour-pencil redirect (High 3), clear the stale HEAD.lock with permission, update the health-check paths, then begin the Sprint 3A guide expansions.
