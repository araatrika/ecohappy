# Eco Happy site audit: 13 Oct 2026

Run: Tue 13 Oct 2026, scheduled, report-only. The Mac was reachable the whole run and the live site was crawled from the Mac. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited. No API keys were read or entered.

One thing to know: the checkout check asked for a valid test order (mandala-book, "Audit", audit@example.com). That call returned 200, so it created an unpaid order record on the live Razorpay account. Nothing was charged. Yesterday's report avoided a valid order for this reason, so you may want to check the Razorpay dashboard for an unpaid order named "Audit" and ignore or cancel it there.

## Summary

Overall the site is up, fast, and deploying correctly: all 76 sitemap pages return 200, checkout answers, the forms are live, the certificate has been renewed to 21 Dec 2026, and the AI crawlers can read the site. The count is 1 Critical, 3 High, 9 Medium and 12 Low. Compared with yesterday (2 Critical, 7 High, 12 Medium, 16 Low), most items carried over unchanged. New today: a Pune address spelling mismatch, an unpushed blog commit plus an uncommitted change to the site header, and a note that our health-check script uses old paths and reports false alarms.

## Critical (1)

1. **hi@ecohappy.in cannot receive email.**
   - Where: footer and business details on every page, Contact, FAQ "How do I reach a real person?", Shipping & Returns, and the Pawfect calendar page. Checked again today on dns.google: no MX record. There is no SPF or DMARC either.
   - Fix: create a mailbox or forwarding for ecohappy.in (Zoho works, since happypencils.in already uses it), then add its MX and SPF records in Netlify DNS. Stopgap: reply "use contact@happypencils.in" and Claude will switch the published address in the next batch.
   - Who: **owner** (mailbox and DNS). Claude does the stopgap swap if you choose it.

## High (3)

1. **Checkout is configured but still not tested with a real payment.**
   - Where: all Buy now buttons. Create-order answers, verify-payment rejects a fake signature with 400 (correct), and Razorpay's checkout script loads (200). Today's probe proved the function is live, but it did not prove a payment works end to end.
   - Fix: confirm that Netlify's Production context holds live keys (rzp_live_...) rather than test keys. Then place one small real order and check that it completes, the invoice opens, and an "orders" entry appears in Netlify Forms. If test keys were pasted into chat earlier (see Medium 8), rotate them in Razorpay.
   - Who: **owner**.
2. **"Hand-made by Eco Happy's women-led team in Pune" is still on many pages, including items that may be bought in.** Today's grep found the phrase 48 times across the live pages. It appears on Cutlery Kit (steel spoon and fork), Reusable Tea Infuser, Bamboo Toothbrush and others. Paddy Toran also says "Handcrafted by Rural Artisans". The homepage says "42 products made in-house", and llms.txt says the business "manufactures what it sells".
   - Fix: owner lists which products are bought in or only assembled or packed in Pune. Claude then rewords those pages (for example "assembled and packed in Pune"), the homepage stat and llms.txt.
   - Who: **owner** (facts), then **Claude**.
3. **Vague green claims remain on live pages.** The footer says "Plantable stationery and eco-friendly gifts" on every page. /shop/ and /shop/all-products/ say "42 eco-friendly products". Bamboo Toothbrush says "BIODEGRADABLE BAMBOO HANDLE" with no conditions. The Shipping & Returns page says "materials chosen for their environmental impact". Several blog posts (Christmas, carbon footprint, greenwashing guide, and others) contain unsupported lines such as "None of this requires a sustainability department" or "a feeling instead: eco-conscious, natural".
   - Fix: name the material instead (for example "made from seed paper, recycled newspaper and upcycled fabric"). The Shipping & Returns sentence needs your instruction because it is a policy page.
   - Who: **owner** OK, then **Claude**.

## Medium (9)

1. **Delivery line contradicts dispatch time on 38 product pages.** The price line says "delivery across India in 5-7 business days" and does not mention the 2 to 3 working days of dispatch that the FAQ and Shipping & Returns give. Fix: show "dispatch in 2-3 working days, then 5-7 business days in transit", taken from the same source (site.json shipping). Who: **owner** OK, then **Claude**. Carried over.
2. **Pune address spelling differs between two places.** The address on the site says "Parvati Paytha", but the "Find us" map link (src/data/site.json, mapsSearchUrl) says "Parvati Peth". Parvati Peth is the usual name of the locality, so "Paytha" is probably a typo, though this needs your confirmation. The map link's postcode (411009) is also an approximate pin, as the source note says. Fix: confirm the correct locality, and use the exact pin from the Google Business Profile. Who: **owner** confirms, then **Claude** updates the address and the schema together.
3. **Product photos below Google Shopping's 800 px minimum (carried over).** Still short: mandala-book (690×630), recycled-paper-notebook-set-of-2 (720×1280), seed-rakhi-lady-finger (750×1000), seed-rakhi-pumpkin (707×1000), and extra photos on customised-seed-pencils-50, plantable-tricolour-flags-pack-of-30, seed-rakhi-evil-eye-band and seed-rakhi-spinach-and-bittergourd. Who: **owner** (photography).
4. **Eight products have fewer than 3 photos (carried over).** mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-sunflower, seed-rakhi-festive-kit, upcycled-cloth-bags-set-of-5 and -10. Who: **owner** (photography).
5. **Images without alt text on about 40 product pages and the homepage and About page.** The audit flags an empty or missing alt on the homepage, /about/, /events/ and most product pages. Fix: give each product photo a short descriptive alt, for example "Mandala book with colour pencils laid open". Who: **Claude**.
6. **Thin blog posts (carried over).** Several posts are under 400 words, the thinnest being Plantable Kites (about 111 words) and Sustainable Stationery for Luxury Resorts (about 118 words). Who: **Claude** drafts, owner approves.
7. **Product material contradicts itself.** The question bank marks "what are the pencils made from" as CONTRADICTED (the FAQ has a graphite error). Today's check also confirms the Desk Calendar 2026 page says "tree-free agri-waste paper" and "100% recycled newspaper and cotton pulp", while the Pawfect calendar gives two papers. Fix: owner confirms the materials, then Claude makes the pages agree. Who: **owner**, then **Claude**.
8. **Test keys may be in chat history.** Yesterday's run notes say Razorpay test keys were pasted into the chat. Test keys are low risk, but if they were shared outside a private channel, rotate them. Who: **owner**.
9. **Unpushed work and an uncommitted change.** Local main is one commit ahead of GitHub (aa07b21, the Children's Day blog post from Monday, 12 Oct). The live site is still on b1f472d, so the post is not yet live. There is also an uncommitted edit to src/layouts/BaseLayout.astro (13 lines) that adds a redirect for Netlify Identity invite and recovery links to /admin/. That edit runs on every page, so it should be reviewed and committed deliberately before the push. Fix: once you approve, Claude commits the layout change on its own and the owner pushes once today, per the once-a-day deploy rule. Who: **owner** (approve and push), **Claude** (commit).

## Low (12)

1. The IndexNow key file /indexnow.txt returns 404. Who: **Claude**.
2. /404.html still returns 200 when requested directly, so the error page is also served as a normal page. The real missing-page URL correctly returns 404. Who: **Claude** (add noindex).
3. The logo file (logo-eco-happy.png) is 415 KB and displays at 56 px or smaller. Who: **Claude**.
4. Organization priceRange says "₹99–₹2,999" but products run about ₹75 to ₹1,600. Who: **Claude**.
5. Product answer blocks: about 35 of 46 are under the 40-word target, and about 15 products have only one or two FAQs. Who: owner OK, then **Claude**.
6. Customer quotes on /customisation/ say "Happy Pencils". These are verbatim Google reviews, so they are fine. The customisation stat line also says "Google reviews for Happy Pencils (Eco Happy)". Who: none, unless you want that line reworded.
7. Copy leftovers: the homepage says "Three quick calculators" (there are four), one em dash remains on the homepage, and a literal "--" appears in copy and logo alt text. Who: **Claude**.
8. Two posts are signed "For Araatrika, Abhishek Menon" while the byline is Jagruti. Who: **owner** (decide the signature), then **Claude**.
9. The SKU for Recycled Paper Notebook - Set of 2 is "100", a likely Wix placeholder. Who: **owner** confirms.
10. Some older product copy still has Wix-era phrasing ("make a conscious choice", "eco-conscious"). Who: **Claude**, with the green-claims batch.
11. The SEO health-check script (ecohappy_health_check.py) still uses old paths (/products/, /api/create-order). Its "Critical" product and checkout alarms today are false alarms: the real pages are under /shop/ and the real functions are under /.netlify/functions/, and both respond correctly. Fix: Claude updates the script defaults. Who: **Claude**.
12. TLS certificate: renewed, now valid until 21 Dec 2026 (yesterday's report had 11 Nov). No action needed.

## Fixed since last report

- **Checkout answers normally** (it no longer reports "not configured").
- **Certificate renewed** (valid until 21 Dec 2026).
- **Blog post on Children's Day gifts** is committed locally, not yet live.

## What's healthy

- **Up and fast.** All 76 sitemap pages return 200, none slower than 3 seconds.
- **Domain.** www.ecohappy.in redirects to ecohappy.in in one 301, and HTTP redirects to HTTPS.
- **Titles, descriptions, H1s, canonicals and social tags.** All 76 pages pass the length and tag checks. No live page is set to noindex by accident.
- **Product schema.** Every product page has a price that matches its visible price, with availability, shipping details and a return policy. Retired products are marked Discontinued.
- **AI and search access.** robots.txt allows everyone. GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all receive 200 on /faq/. llms.txt is present, with no discontinued products and dispatch and delivery times consistent with the policy.
- **Payments.** verify-payment rejects a fake signature with 400 (correct), and the checkout script loads.
- **Redirects.** The old /shop/ and /learn/ addresses each resolve in one hop.
- **Images.** Logo, favicon, default social image and the homepage hero all return 200.
- **Forms.** The enquiry and order forms are registered, and the thank-you page returns 200.

## Top 3 actions for today

1. **Owner: fix hi@ecohappy.in (Critical).** Set up a mailbox or forwarding and its MX and SPF records, or tell Claude to switch the site to contact@happypencils.in for now.
2. **Owner: check the Razorpay dashboard and do one real small order.** Confirm Production uses live keys, remove or ignore the unpaid "Audit" order from this morning, and check that the invoice and order entry appear.
3. **Owner: approve the one daily push.** Confirm the Children's Day post and the BaseLayout change, then push once today. Claude commits the layout change first.

Sources: live site https://ecohappy.in (sitemap, robots.txt, llms.txt, /faq/, /.netlify/functions/create-order and verify-payment, dns.google MX lookup); local repo at files/package/astro (git status and log); yesterday's report site-audit-2026-10-12.md.
