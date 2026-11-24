# Site audit: 10 Nov 2026

Run: Tue 10 Nov 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site files were edited, nothing was committed or pushed, and no API keys, passwords or tokens were read or entered. One side effect: the checkout probe created one unpaid live Razorpay order (see Notes).

## Summary

The site is up and matches the repo: all 81 sitemap pages return 200, checkout answers correctly, and nothing is waiting to push (live, GitHub main and local main are all d48b831 from 26 Oct). Count today: 0 Critical, 2 High (both carried from earlier reports and waiting on owner decisions), about 5 Medium groups and several Low. Nothing new broke since yesterday's report. Diwali (8 Nov) has now passed, so the four pages that still say "Diwali falls on Sunday, 8 November" are out of date.

## Critical (0)

None.

## High (2)

1. The FAQ says Eco Happy has sent orders abroad. Where: /faq/, answer to "Do you ship outside India?" (src/content/pages/faq.md:40-42). The rest of the site describes delivery within India. Fix: the owner states the real international position in writing, then Claude rewrites or removes the answer. Who: owner decides, Claude edits. (Carried from 30 Oct, 3 Nov, 5 Nov and 9 Nov.)

2. Named clients and partner logos shown without confirmed permission. Where: the homepage "Teams we have made gifts for" block (19 partner logos), and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/, which names Six Senses properties as customers. Fix: the owner confirms each name has permission and a source, or they come off the pages. Who: owner decides, Claude edits. (Carried.)

## Medium

1. Diwali wording is out of date. /blogs/diwali-gifts-and-hampers-why-eco-friendly-matters/ and three other live pages still say "Diwali falls on Sunday, 8 November". Fix: owner picks whether festive pages say Diwali is over and point to the next season, or stay evergreen; Claude then edits the wording. Who: owner decides, Claude edits. (Carried from 5 and 9 Nov, now overdue.)

2. No mail record for ecohappy.in. The DNS MX lookup returns nothing; the only record is the Google verification TXT. Every mailto link on the live site uses contact@happypencils.in (87 links), which is why nothing bounces today. Fix: before any ecohappy.in address goes on the site, add MX, SPF and DMARC. Who: owner. If an ecohappy.in address is published without MX, this becomes Critical. (Carried.)

3. Paddy Toran dispatch time. /shop/paddy-toran/ says "usually dispatched within 7 working days" (and "ships within 7 days" in the FAQ), while the rest of the shop and the policy say 2 to 3 working days. It may be deliberate for this item. Who: owner confirms.

4. Diwali hamper product is incomplete. /shop/ecohappydiwalihamper/ has no SKU in its Product schema and one image. Fix: owner supplies a SKU and more photos; Claude adds FAQs and expands the description. Who: owner, then Claude. (Carried.)

5. Thin guides, unsubstantiated green claims and product photos. Carried from the 9 Nov report, not re-measured today because the content-collection step did not run (see Notes). Guides under 400 words include zero-waste birthday gifts, plantable kites, sustainable stationery for resorts, the greenwashing guide and the small business carbon guide. About 12 product images are under the 800 px Google Shopping minimum and about 9 products have fewer than three photos. Who: Claude for copy under Sprint 3A; owner for photos.

## Low

- Six /shop/ collection pages (client-gift-hampers, corporate-bulk-and-branding, employee-welcome-kits, everyday-desk-essentials, festive-corporate-gifting, for-artists) show several prices but no Product schema and no BreadcrumbList. They look like collection pages rather than single products. Fix: owner confirms they are collections; if they are, no change needed. Who: owner confirms.
- "Happy Pencils" still appears on /customisation/ in the stat line "from 157 Google reviews for Happy Pencils (Eco Happy)" and in review quotes. Who: owner decides the wording.
- Empty alt text on 25 homepage images, 3 on /about/ and 3 on /events/. Valid if these are decorative (for example the scrolling tracks). Who: Claude checks and confirms.
- og:image width, height and alt are missing on about 50 product pages (already on the list as intentional). Who: no action unless wanted.
- Heading levels skip from h1 to h3 on a few collection pages. Who: Claude, next content pass.
- An untracked draft post, src/content/guides/what-diwalis-waste-count-leaves-out-about-gift-wrap.md (dated 9 Nov, draft set to false), is in the Mac repo but not committed and not live. It cites city tonnage figures from news reports rather than Eco Happy numbers. Fix: owner decides whether it goes live; if so, Claude commits it in the next batch. Who: owner.
- The GSTIN 27BSBPK1519C1Z8 is printed in llms.txt and on the live policy page, but the project brief still lists the GSTIN as pending. Who: owner confirms it is the real number.

## Fixed since last report

Nothing went live since 26 Oct, so nothing was fixed on the site today. Earlier fixes still hold: alt attributes are present on every image on the homepage, About and Events; no raw phone digits appear in visible text on the homepage, contact page or Diwali hamper page.

## What's healthy

- Availability: all 81 sitemap URLs return 200. The slowest was /faq/ at 0.48 seconds. The branded 404 page works.
- www.ecohappy.in redirects to ecohappy.in in one 301. The desk-calendar-2024 retired URL 301s to desk-calendar-2026. A sample of 15 Wix redirects all reach a final 200 in one hop.
- HTTPS certificate is valid until 10 Dec 2026 (about 30 days, so not in the 14-day warning window).
- Checkout: checkout.js returns 200. A test order for The Happy Mandala Book created order_TyWeU0uF7XaILq at ₹299 (₹199 product plus ₹100 shipping), which matches the shipping tiers. verify-payment returns 405 to a GET and 400 to a bad signature.
- AI and search access: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows them and lists the sitemap. llms.txt returns 200.
- Search Console verification TXT record is live on the domain.
- Contact: one WhatsApp number is used on every wa.me link.
- Repo: local main, origin/main and live are all d48b831 (26 Oct). No lock files and nothing waiting to push.
- Images: the logo, default OG image, home hero, favicon and product image sampled all return 200.

## Question coverage

Not re-checked today (growth/question-bank.md was not updated this run). The 9 Nov position stands: cash on delivery is still unanswered, international shipping is contradicted, and the Diwali last-order date is still on no page.

## Notes on this run (tooling, not site defects)

- The checkout probe was run with the body from today's brief (mandala-book, quantity 1). It created a live Razorpay order, unpaid. Owner: cancel or ignore order_TyWeU0uF7XaILq along with the earlier audit orders, and decide whether the daily probe should keep creating orders. A probe with an empty body now returns 404 "Unknown or unavailable product" rather than the 400 the skill expects; the function is reachable, so this is not a fault. The skill's probe should be updated.
- The health-check script still tests retired paths (/products/..., /workshops/) and an old payment path. Its 12 Critical results and its payment 404s are false alarms. Claude to update the page list in growth/config.md and the script.
- The citability script could not find the content collections from the uploaded copy (Mode A did not run), and its robots.txt, sitemap and llms.txt checks ran against a mirror that did not include those files. Its High items on robots.txt and sitemap are artifacts. The live copies of those files were checked directly and are fine.

## Top 3 actions for today

1. Owner: write down the real international shipping position (High 1) and confirm or remove the named clients (High 2). Then decide whether festive pages should say Diwali is over.
2. Owner: cancel or ignore the unpaid test orders in Razorpay (order_TyWeU0uF7XaILq today, plus earlier "Audit" orders), and tell Claude whether the daily checkout probe should keep creating orders.
3. Claude, next run: fix the health-check paths and probe body, then work through the Medium content items (Paddy Toran timing, hamper SKU, Sprint 3A guide expansions) once the owner has answered the open questions.
