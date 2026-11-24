# Eco Happy site audit: 12 Oct 2026

Run: Mon 12 Oct 2026, about 02:45 to 03:05 UTC (08:15 to 08:35 IST). Scheduled and report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited. No API keys were read or entered. The Mac was reachable the whole run.

## Summary

The site is much healthier than yesterday. Checkout is now configured, the enquiry and order forms are registered with Netlify, the git lock is gone, nothing is waiting to push, and the Diwali date line, retired graphics, draft posts, Wix markup on Contact, and branded 404 page are all fixed. Live matches a fresh build of GitHub main (b1f472d, pushed 11 Oct). Today's count is **1 Critical · 3 High · 6 Medium · 9 Low** (yesterday 2 · 7 · 12 · 16). The one Critical is still the contact email: hi@ecohappy.in has no mail records, so mail sent to it bounces. Nothing new appeared since yesterday's report.

## Critical (1)

1. **hi@ecohappy.in cannot receive email.**
   - Where: on every page (footer link and business details), on Contact, in the FAQ "How do I reach a real person?", in Shipping & Returns (missing-item photos), and on the Pawfect calendar page. Re-checked today on dns.google at about 02:46 UTC: no MX record, and no SPF or DMARC. The only TXT record is Google's site verification.
   - Fix: set up a mailbox or forwarding for ecohappy.in (Zoho works, since happypencils.in already uses it), then add its MX and SPF records in Netlify DNS. Stopgap: reply "use contact@happypencils.in" and Claude will switch the published address in the next batch.
   - Who: **owner** (mailbox and DNS). Claude does the stopgap swap if you choose it.

## High (3)

1. **Checkout is configured but not yet tested with a real order.**
   - Where: every Buy now button (38 product pages). Today the live create-order function answers 400 "Invalid request body" to a bad request, so Razorpay keys are present (yesterday it was 500, "not configured"). The verify-payment function correctly rejects a fake signature (400). Razorpay's checkout script loads (200).
   - I did not send a valid order. The stored task asked for one, but a valid request creates a real Razorpay order on whatever keys are live. The probe used a deliberately bad body instead.
   - Two things to confirm: (a) that Netlify's **Production** context holds live keys (`rzp_live_...`), not test keys; and (b) that one small real order completes, with the invoice and the "orders" form entry appearing. Yesterday's report says test keys were sent in chat. If that is the case, consider rotating them in Razorpay.
   - Who: **owner**.
2. **"Hand-made by Eco Happy's women-led team in Pune" appears on 36 pages, including items that may be bought in.**
   - Where: Cutlery Kit (steel spoon and fork), Reusable Tea Infuser (stainless steel), Bamboo Toothbrush, and others. Paddy Toran says both "Made by Araatrika women-led production team" and "Handcrafted by Rural Artisans". The homepage says "42 products made in-house", and llms.txt says "manufactures what it sells".
   - If any item is bought in or only assembled in Pune, these lines overclaim. That is the kind of claim the site's own greenwashing rules forbid.
   - Fix: you list which products are bought in or assembled. Claude then rewords those pages (for example "assembled and packed in Pune"), the homepage stat and llms.txt.
   - Who: **owner** (facts), then **Claude**.
3. **Vague green claims remain on live pages.**
   - Where: footer on every page ("Plantable stationery and eco-friendly gifts"); /shop/ and /shop/all-products/ ("42 eco-friendly products"); Shipping & Returns ("materials chosen for their environmental impact"); the Christmas and carbon-footprint posts; Bamboo Toothbrush ("BIODEGRADABLE BAMBOO HANDLE" with no conditions). Also still present on the Blogs index and in several posts.
   - Fix: name the material instead, for example "made from seed paper, recycled newspaper and upcycled fabric". The Shipping & Returns sentence needs your instruction because it is a policy page.
   - Who: owner OK → **Claude**.

## Medium (6)

1. **Delivery line contradicts dispatch time on 38 product pages.** The price line says "delivery in 5-7 business days across India" and does not mention the 2 to 3 working days of dispatch that the FAQ and Shipping & Returns give. Fix: show "dispatch in 2-3 working days, then 5-7 business days in transit" from the same source (`site.shipping`). Who: owner OK → **Claude**. Carried over from 11 Oct.
2. **Product photos below Google Shopping's 800 px minimum (carried over, re-checked on the main photos).** Still short today: mandala-book (690×630), recycled-paper-notebook-set-of-2 (720×1280), seed-rakhi-lady-finger (750×1000), seed-rakhi-pumpkin (707×1000), and extra photos on customised-seed-pencils-50, plantable-tricolour-flags-pack-of-30, seed-rakhi-evil-eye-band and seed-rakhi-spinach-and-bittergourd. Fix: re-export or re-shoot at a larger size. Who: **owner** (photography).
3. **Fewer than 3 photos on 8 products (carried over).** mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-sunflower, seed-rakhi-festive-kit, upcycled-cloth-bags-set-of-5 and -10. Who: **owner** (photography).
4. **Thin blog posts (carried over, not re-measured today).** Nine of 16 posts have under 400 words of article text, the thinnest being zero-waste-birthday-gifts (about 35 words, ending in a literal "…"). Who: **Claude** drafts, owner approves.
5. **Contact address check flagged by the audit script (to verify).** The script says the Contact copy does not match site.json. The live Contact page and the Organization schema both carry the same address (Gurudatta Niwas, 95/791 ... Parvati Paytha), so this is probably a script false alarm, but it needs a look at the Contact page source. Who: **Claude**.
6. **Test keys may be in chat history.** Yesterday's run notes say Razorpay test keys were pasted into the chat. Test keys are low risk, but if they were shared outside a private channel, rotate them. Who: **owner**.

## Low (9)

1. Paddy Toran says "ships within 7 days" while marked in stock. Owner confirms stock; then Claude aligns the wording.
2. Organization `priceRange` says "₹99–₹2,999" but products run about ₹75 to ₹1,600. Who: **Claude**.
3. 35 of 42 product answer blocks are under 40 words, and 15 products have only one or two FAQs. Who: owner OK → **Claude**.
4. The SKU of Recycled Paper Notebook - Set of 2 is "100", a likely Wix placeholder. Who: **owner** confirms.
5. `/indexnow.txt` returns 404, so the IndexNow key file is missing. Who: **Claude**.
6. `/404.html` returns 200 when requested directly, so the error page is also served as a normal page. Who: **Claude** (add noindex or a redirect).
7. The logo file is 415 KB and displays at 56 px or smaller. Who: **Claude**.
8. Small copy leftovers: the homepage says "Three quick calculators" (there are four); one em dash remains on the homepage; literal "--" appears in copy and in the logo alt text; two posts are signed "For Araatrika, Abhishek Menon" while the byline is Jagruti. Who: owner for the signature question, **Claude** for the rest.
9. TLS certificate: valid until 11 Nov 2026 (30 days), issued today and renewing automatically. Not urgent, but re-check if it is still not renewed by 25 October. Who: **owner** only if the renewal fails.

## Fixed since last report

- **Checkout keys are set** (was Critical 1). create-order now answers 400 instead of 500.
- **Enquiry and order forms are registered** (was High 1). 0 of 76 live pages still carry the unregistered Netlify form marker.
- **Git lock removed** (was High 2). Local main, origin/main and GitHub main are all b1f472d, with nothing waiting to push. The weekly blog run can commit.
- **Diwali line corrected** (was High 3). No "a little over four weeks" or "a month away" text remains.
- **CPCB → CSE credit fixed** (was High 4). The recycled-claim post now credits CSE.
- **Retired "Our Impact" graphics return 404** (was High 5).
- **Pawfect calendar now says "Made to order"** (was High 6).
- **Draft posts redirect to /blogs/** (was Medium 5), and the old 7-best-ways and positive-news URLs return 301.
- **Homepage "Dispatched in 2-3 working days" now shows the number** (was Medium 1).
- **FAQ says "in place of an eraser"** (was Medium 2).
- **Retired product schema now says Discontinued** (was Medium 4).
- **Contact page has no Wix markup and no literal mailto text** (was Medium 7).
- **Desk calendar now has one paper claim** (was Medium 8). Still needs your confirmation that "tree-free agri-waste" is correct.
- **Branded 404 page is live** (was High 6 in the 11 Oct report).
- **favicon.ico and apple-touch-icon.png return 200** (was Low 1).
- **Retired "Our Impact" image files gone** (was High 5).

## What's healthy

- **Up and fast:** all 76 sitemap pages return 200. The slowest load in about 1.8 s from the Mac, under parallel load, well inside the 3 s limit.
- **Deploy is current:** live matches a fresh cloud build of GitHub main (b1f472d). The sitemap matches exactly. Pages differ only in Netlify's form markup.
- **Domain and security:** www.ecohappy.in → ecohappy.in in one 301. The certificate is valid (see Low 9).
- **Redirects:** all 85 fixed redirect rules return 200 in one hop or less.
- **Forms:** registered; the thank-you page returns 200.
- **Payment screens:** /payment/success/ and /payment/failed/ are noindex and off the sitemap.
- **Verify-payment:** rejects a bad signature with 400.
- **AI search:** GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all get 200 on /faq/.
- **WhatsApp:** all 221 WhatsApp links use the same number. No raw phone digits in visible text.
- **Retired products:** noindex, Discontinued in schema, and absent from the sitemap.
- **Product schema:** the Mandala Book price in schema (₹199) matches the visible price, with shipping details and merchant return policy present.
- **SEO basics:** title and description lengths are in range, and each sampled page has one H1.
- **Facts agree:** shipping tiers, the 2 to 3 working day dispatch, 5 to 7 day transit, no refunds except defects, Razorpay. No "COD" anywhere.
- **Impact numbers:** none beyond the ledger's "8 women"; calculator constants are named and sourced.
- **Open-graph image:** the default OG image returns 200.

## Top 3 actions for today

1. **Owner (Critical 1):** make hi@ecohappy.in receive mail (Zoho, MX and SPF in Netlify DNS), or reply "use contact@happypencils.in" and Claude switches the address in the next batch.
2. **Owner (High 1):** in Netlify, confirm Production holds live Razorpay keys, then place one small real order to check the flow and the invoice. If test keys were pasted into chat, rotate them.
3. **Owner (High 2 and 3):** send the list of bought-in or assembled products and approve the green-claim rewording, so Claude can fix the 36 "women-led in Pune" pages and the eco-friendly lines in one batch.

Owner facts still needed: which products are bought in or assembled; Paddy Toran stock; Desk Calendar paper; the notebook SKU; who signed "Abhishek Menon"; the Diwali order-by date; COD; seed shelf life; 2027 editions.

## How today's run went

- **Mac:** reachable the whole run. Git state was read from the refs, not `git status`, which has dropped the link before.
- **Live copy:** all 76 sitemap pages, robots.txt, llms.txt, both sitemaps and the manifest were fetched into `$HOME/live/site` on the Mac.
- **Citability audit** on that copy: 278 findings (1 High, 107 Medium, 164 Low, 6 Info). The Medium "image missing alt" items are mostly false alarms (gallery buttons and marquee duplicates), as noted yesterday.
- **Health check script:** not run this time. Its paths are out of date (it probes `/products/` and retired category URLs), so its results would be noise until updated.
- **Cloud cross-check:** a fresh clone and build of GitHub main (b1f472d) produced 84 pages. The live sitemap matches it exactly, and page-level comparison differs only in form markup.
- **Checkout:** a non-JSON probe was used instead of the valid order, so no live order was created. Verify-payment was checked with a fake signature.
- **Skipped:** none of the listed checks were skipped.
