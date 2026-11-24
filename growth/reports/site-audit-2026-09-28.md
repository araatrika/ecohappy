# Eco Happy daily site audit: 28 September 2026

Run: Monday 28 Sep 2026, 09:25 to 09:50 IST (scheduled daily audit). Report-only: nothing on the site, the repo, Netlify, Razorpay or DNS was changed. The only file written is this report.

## Summary

ecohappy.in is down for every visitor: the .IN domain registry put the domain on "serverHold" at about 09:46 IST on Sunday 27 Sep, so the address has disappeared from the internet, even though the website itself is healthy and fully up to date on Netlify. Behind that, checkout cannot take payments (the Razorpay keys are missing in Netlify), hi@ecohappy.in still cannot receive email, and the Upcycled Bedsheet page claims it "saves thousands of liters of water" with no measurement behind it. Totals: 4 Critical, 3 High, 10 Medium, 16 Low. This is the first site-audit report in this folder, so there is no earlier site-audit to compare with; against the 23 Sep citability audit, the domain hold, the checkout failure and the product-copy claims are new, and 9 of that audit's issues are now fixed.

## Critical (4)

### 1. The whole site is unreachable: ecohappy.in is on a registry hold
- **Where:** the domain itself (ecohappy.in and www.ecohappy.in). The registry record shows status "server hold" (plus the normal "client transfer prohibited" lock). The domain was registered on 22 Sep 2026 through Spaceship and was last changed on 27 Sep 2026 at 04:16 UTC (09:46 IST), exactly five days after purchase. Google DNS, Cloudflare DNS and your Mac all answer "this domain does not exist". Re-checked at 09:49 IST: still on hold.
- **What it means:** nobody can open the site, place an order, send an enquiry form or email hi@ecohappy.in, and Google and the AI search bots can't read it either. If it lasts more than a few days, Google starts dropping pages from its results. It is also the peak Diwali corporate-gifting window. The Netlify side is fine: ecohappy.netlify.app loads, the Netlify DNS zone points to the right servers, and the security certificate is valid. So this is purely a registration problem.
- **Fix:**
  1. Search the inbox of the email address used to buy the domain at Spaceship (check spam too) for a verification or "validate your email" message from Spaceship or the .IN registry (NIXI), and click the link.
  2. Log in to Spaceship, open Domains, then ecohappy.in, and complete any verification, identity (eKYC) or contact-details prompt. Make sure the registrant name, email and phone are correct and reachable.
  3. If you find nothing, open a Spaceship support ticket that says: "ecohappy.in has been on serverHold at the registry since 27 Sep. What do we need to do to lift it?" Only the registry can lift a serverHold. Once it's lifted, the site usually comes back within a few hours.
  - Stopgap: the old Wix site www.happypencils.in is still online, and WhatsApp still works, so customers can still reach you there for now.
- **Who:** Owner. This needs your Spaceship login and inbox, so Claude can't do it.

### 2. Checkout cannot take payments: the Razorpay keys are missing on Netlify
- **Where:** the payment functions `/.netlify/functions/create-order` and `/.netlify/functions/verify-payment`. They were tested against the live Netlify deploy, both through ecohappy.netlify.app and by connecting straight to Netlify's servers as ecohappy.in. The test order (Mandala Book, quantity 1, dummy buyer "Audit") returned HTTP 500: "Payments are not configured yet ... RAZORPAY_KEY_ID / RAZORPAY_KEY_SECRET are missing." A deliberately fake payment signature sent to verify-payment also got a 500 ("Payments are not configured yet"); the expected answer was a 400. Razorpay's own checkout script (checkout.js) loads fine.
- **What it means:** every "Buy now" fails, and it will keep failing after the domain comes back. No money can be collected online. The test didn't charge anything, and no Razorpay order was created because there are no keys.
- **Fix:** In the Razorpay Dashboard, go to Account & Settings, then API Keys, and copy the Live Key ID and Key Secret. In Netlify, open your site, then Site configuration, then Environment variables, and add `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` (the scope must include Functions). Then go to Deploys, choose Trigger deploy, then Deploy site. That's one build, within the once-a-day deploy rule. Once the domain is back, place one real low-value order to confirm the payment, invoice and order record all work.
- **Who:** Owner. Claude never handles keys.

### 3. hi@ecohappy.in cannot receive email
- **Where:** this address appears in the footer of all 76 pages, the FAQ, the Contact page and the business details that search engines read. Netlify's DNS zone for ecohappy.in (checked directly at its nameservers) has **no MX (mail) record**, so email had nowhere to go even before the hold. With the hold, every email bounces. This has been open since the 23 Sep audit.
- **Fix:** Set up a mailbox for ecohappy.in (Zoho Mail already handles mail for happypencils.in, or use any email provider), then add the MX and SPF records it gives you in Netlify under Domains, ecohappy.in, DNS records. For a quicker stopgap, tell Claude to switch the published address to contact@happypencils.in, which does have a working mail record.
- **Who:** Owner sets up the mail account and DNS records. If you choose the stopgap, Claude can switch the published address.

### 4. A product page publishes an impact claim nobody has measured
- **Where:** /shop/upcycled-bedsheet/ says "The Impact: Saves thousands of liters of water by reusing existing high-quality textiles." The same sentence also appears in that product's short description on 8 pages (/shop/all-products/, its category page and "You may also like" cards). Source: `src/content/products/upcycled-bedsheet.md` lines 44, 46 and 84.
- **Why it's Critical:** growth/impact-ledger.md has no row for water saved, and your own About page promises "We won't publish an impact number we can't measure yet". India's CCPA 2024 greenwashing guidelines require evidence for exactly this kind of claim.
- **Fix:** Replace it with something checkable, for example: "Cut and stitched from a pre-used cotton bedsheet in our Pune workshop, so no new fabric is woven for it." If you do have a measured figure, add it to the impact ledger (with how it was measured) first.
- **Who:** Claude, in the next batched fix, once you OK the wording.

## High (3)

### 1. A donation promise nobody has verified
- **Where:** /shop/pawfect-pet-desk-calendar-2026/ says "Social Impact: 20% of all sales go directly to help the wonderful cause, #HashAdoptDontShop." (`src/content/products/pawfect-pet-desk-calendar-2026.md:96`). This is copy carried over from the Wix site, and it isn't in the impact ledger.
- **Fix:** If it's true for the 2026 calendar, tell Claude the organisation's name and how the 20% is paid, and it will go into the ledger and onto the page. If it isn't true, remove the line.
- **Who:** Owner decides, then Claude edits.

### 2. Vague green claims with no evidence on 13 product pages
- **Where:** leftover Wix sales copy on these pages:
  - `multicolour-laptop-sleeve.md:85`: "By choosing this eco-friendly accessory, you're not only protecting our planet..."
  - `seed-balls-set-of-10.md:92`: "Eco-Friendly: 100% natural materials, no plastic, no chemicals." (No product can truthfully claim "no chemicals".)
  - `scrub-pads-set-of-4.md:78` (also lines 41, 43, 76): "100% Biodegradable ... organic latex". Both "organic" and "100% biodegradable" need a certificate or a supplier spec behind them.
  - `foldable-cloth-bag.md:83`: "...supporting sustainability and local artisans."
  - "Made in India, supports local craftsmanship, women empowerment and sustainability." on six pages: `customised-seed-pencils-100-bulk.md:102`, `customised-seed-pencils-50.md:107`, `newspaper-pencils-100-bulk.md:80`, `plant-me-diary-a5.md:101`, `sunshine-hamper-2026.md:92` and `upcycled-diary-a5.md:99`
  - `seed-pens-100-bulk.md:97` and `seed-pens-set-of-10.md:97`: "...the mission of sustainability."
  - `upcycled-patchwork-fabric.md:102`: "Join us on this journey towards a greener, more vibrant world."
- **Fix:** Replace each with the concrete fact (the material, where it's made and who makes it), for example "Hand-made in Pune by our team of eight women." Under the site's own green-claims rule, a vague claim on a live page counts as High.
- **Who:** Claude drafts all 13 in one batch, and you approve them.

### 3. The product pages and the returns policy disagree about how orders are made
- **Where:** Shipping & Returns says "every product is made to order ... rather than picked off a shelf, we're not able to offer refunds or exchanges." But **35 product pages** say "It ships from stock, with dispatch usually within 3 working days" (for example `src/content/products/travel-kit.md:108`). Only the 4 bulk items say "made to order". A customer, or an AI answer, can quote either version.
- **Fix:** Decide which is true. If most items are kept in stock, change the reason given on the returns page (for example "handmade in small batches"). If everything is made after the order comes in, change the product-page line to something like "Made in small batches in Pune, dispatched within 2 to 3 working days."
- **Who:** Owner decides, because the returns page is a policy page. Claude then updates the product text.

## Medium (10)

1. **The homepage hero reads "Dispatched in" with nothing after it, and the "Shipping & returns" link beside it goes nowhere.** You can see this above the fold (confirmed with a screenshot). The cause: `src/pages/index.astro` lines 93 and 95 read `site.shipping.dispatchDays` and `site.shipping.policySource`, but neither exists in `src/data/site.json`. Fix: add `"dispatchDays": "2-3 working days"` and `"policySource": "/shipping-and-returns/"` to the shipping block (`src/data/site.json:120`). **Who:** Claude.
2. **There's no branded 404 page.** Any mistyped or old link shows Netlify's plain grey "Page not found", with no logo and no way back to the shop (the repo has no `src/pages/404.astro`). Fix: add a branded 404 page with links to Shop, Gifting, FAQ and WhatsApp. **Who:** Claude.
3. **The Contact page still shows broken Wix leftovers.** The literal text "[hi@ecohappy.in](mailto:hi@ecohappy.in?subject=Hi, I came across your website)" appears twice, the images use file names as their descriptions ("5.jpg", "3_edited.jpg", "google-logo-9808"), and the old "LET'S STAY CONNECTED ... contact me" block is still there. The page has only 117 words. Source: `src/content/pages/contact.md` lines 32 to 38. Open since 18 Sep. **Who:** Claude.
4. **The FAQ describes the pencil wrongly.** /faq/ says the pencil has "a seed capsule at one end instead of graphite lead" (`src/content/pages/faq.md:30`), but the product page says it has a "graphite core ... seed capsule pressed into the blunt end instead of an eraser". AI answers tend to quote the FAQ. Fix: "...with a graphite core and a seed capsule at the blunt end instead of an eraser." **Who:** Claude.
5. **Two page titles are longer than 60 characters:** the plastic-rules blog post (69) and /shop/festive-corporate-gifting/ (63). Search results will cut them off. **Who:** Claude.
6. **Some products don't have enough photos, or have photos that are too small.**
   - 8 products have fewer than 3 photos: mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10 and seed-rakhi-sunflower have 2 each; seed-rakhi-festive-kit, upcycled-cloth-bags-set-of-10 and upcycled-cloth-bags-set-of-5 have 1 each.
   - 8 products have photos below Google Shopping's 800 px minimum. For 4 of them the **main** photo is too small: mandala-book (690x630), recycled-paper-notebook-set-of-2 (720x1280), seed-rakhi-lady-finger (750x1000) and seed-rakhi-pumpkin (707x1000). The other 4 are customised-seed-pencils-50, plantable-tricolour-flags-pack-of-30, seed-rakhi-evil-eye-band and seed-rakhi-spinach-and-bittergourd.
   - **Who:** Owner (new photos).
7. **Some pages are too short to be useful.**
   - 8 blog posts have under 400 words of article text: zero-waste-birthday-gifts (35), plantable-kites-soaring-high (111), sustainable-stationery-for-luxury-resorts (118), international-zero-waste-day (230), understanding-sustainable-labels (287), truth-about-sustainable-products (302), corporate-gifting-trends-2025 (342) and small-business-carbon-footprint (359).
   - 4 posts have no cover photo.
   - Two pages are also thin: /gifting/seasonal/ (231 words) and /events/ (271 words).
   - **Who:** Claude expands the text, and you supply the cover photos.
8. **The 4 retired products still claim to be in stock behind the scenes.** The pages for desk-calendar-2024 and the three mandala sets that came with colour pencils correctly say "This product is no longer available", and Google is told not to index them. But the hidden product data search engines read still says "InStock" with a price, and the page text still says "ships from stock" and offers bulk orders of the discontinued colour pencils. Few people will see this: nothing links to these pages and they aren't in the sitemap. Fix: remove the price, shipping line and product data from retired pages, or redirect each one to its successor. **Who:** Claude.
9. **Some common buyer questions have no answer anywhere on the site.** Nothing says how long the seeds stay plantable (seed shelf life), and nothing says whether cash on delivery is available. International shipping is answered only as "message us on WhatsApp". The full list of 20 questions is at the end of this report. **Who:** Owner supplies the facts, then Claude writes the answers.
10. **There's no sign Google Search Console or Bing Webmaster Tools are verified for ecohappy.in.** The homepage has no verification tag, and Netlify DNS has no TXT record. You'll want these to see indexing and to ask Google to re-crawl the site after the outage. **Who:** Owner signs in and picks "HTML tag" or "DNS" verification. Claude can add the tag.

## Low (16)

1. /favicon.ico returns a 404 on ecohappy.in. The icons the pages declare all load, so browsers show your icon, but some tools still look for /favicon.ico. Fix: add one to `public/`. **Claude.**
2. Every page is missing the og:image width and height tags. This is already known and waiting on an image-size step in the build. **Claude.**
3. Live pages have 5 em dashes: 1 in the homepage calculator teaser and 4 on /impact-calculator/. " -- " is also used as a dash on about 10 pages (for example the Mandala Book description). **Claude.**
4. The homepage says "Three quick calculators", but /impact-calculator/ has four (`src/pages/index.astro:154`). **Claude.**
5. /thank-you/ is in the sitemap even though it's set to noindex. The sitemap also has no "last modified" dates. **Claude.**
6. Two old posts are live and indexable, but nothing on the site links to them, and their old Wix addresses redirect to /blogs/ instead of to the posts. The posts are /blogs/7-best-ways-to-stay-motivated-as-a-small-business-owner/ and /blogs/positive-environmental-news-of-2025/ (whose title ends in a stray hyphen: "Positive environmental news of 2025-"). Decide whether to keep them (link them and point the old addresses at them) or retire them. **Owner decides, Claude does it.**
7. llms.txt still calls the blog "Learn" and doesn't list Events, Seasonal gifting or Shipping & Returns. **Claude.**
8. There's no IndexNow key. It helps Bing, which feeds ChatGPT search, pick up changes quickly. **Claude.**
9. 37 of the 42 product "answer" blurbs are under 40 words, and 14 products have only 2 FAQs. **Claude drafts, owner approves.**
10. Heading levels jump from H1 straight to H3 on the homepage and the category pages. **Claude.**
11. http://www.ecohappy.in takes two redirects to reach https://ecohappy.in (https://www takes one, as it should). Optional.
12. Several sale prices end in paise (₹139.30, ₹374.25, ₹551.65, ₹399.20 and so on); consider rounding them. **Owner** (prices are yours to set).
13. The invoice function will print a branded receipt showing your GSTIN for any request, without checking that a real Razorpay payment happened, so someone could make a real-looking Eco Happy receipt for an order that never happened. Consider having it check the payment first. **Owner OK needed** (this is payment code), then Claude.
14. The monitoring script itself: `tools/ecohappy_health_check.py` crashes when the domain doesn't resolve (error `KeyError: 'location'`), so it couldn't report today's outage. It also still checks old paths (/products/..., /learn/, the 8 old categories, /api/...). **Claude.**
15. The homepage shows 25 client logos (including Google, Meta, TCS, Infosys and Marriott), but permission to display them is still unconfirmed. This is an open decision. **Owner.**
16. The browser theme colour is still the old yellow (#FFD600) in site.webmanifest and on every page. Cosmetic. **Claude.**

Note, not an issue: "Happy Pencils" appears in visible text only inside the Google-review quotes on /customisation/. That's accurate while your Google Business Profile is still named Happy Pencils.

## Fixed since last report

No earlier site-audit report exists in growth/reports (this is the first), so this compares with the 23 Sep citability audit. Checked on the live Netlify deploy today:

- "FREE SHIPPING PAN INDIA" (bamboo toothbrush) and "Delivery within 7-10 days" (cutlery kit) are gone. Every product page now shows the real shipping charge (₹100, ₹150, or free above ₹1,500) and 5 to 7 business days.
- The redirects that pointed at a deleted product are fixed. All 90 testable redirect lines now land on a working page in a single hop.
- /faq/ now has FAQ schema that matches the visible text. It also answers shipping cost, delivery time, international orders, seed varieties and sprouting time.
- The Terms page no longer names "Happy Pencils".
- Retired products are hidden from Google and removed from the sitemap.
- The /blog and /learn/ redirect chains now go straight to /blogs/ in one hop.
- All 42 product offers now include shipping details and the returns policy.
- The duplicated "It ships from stock" paragraph on the bamboo toothbrush page has been removed.
- Every indexable page now has a meta description of 120 to 160 characters.

Still open from 23 Sep: the missing mail record for hi@ecohappy.in, the thin guides and missing covers, the product photos, the og:image sizes, the IndexNow key and the empty question bank.

## What's healthy

- **The website itself is healthy on Netlify.** All 76 sitemap pages return 200, with a median of 0.23 s and a maximum of 0.67 s measured from the cloud, so none is anywhere near 3 s. The live deploy matches GitHub main (`c701a77`, 24 Sep): that commit's "Payment cancelled, nothing was charged" message is live on all 42 product pages. Nothing is waiting to be pushed, and there is no stale git lock.
- **Certificate and DNS setup.** The Let's Encrypt certificate covers ecohappy.in and *.ecohappy.in and is valid until 21 Dec 2026 (84 days). Netlify's DNS zone points at Netlify correctly. www goes to the main address in one 301, and http goes to https.
- **Redirects.** All 90 testable lines in `public/_redirects` land on a working page in one hop, and none points at a retired product.
- **Images.** All 185 images and icons the pages use load (logo, share image, homepage hero, every product photo, app icons), and none is over 500 KB. The main product photos have real descriptions. Gallery thumbnails sit inside labelled buttons, and the duplicate logo and Instagram strips are hidden from screen readers, which is fine.
- **Prices and product data.** On all 42 product pages, the price in the hidden product data equals the price shown, which equals the catalogue price. Availability matches, bulk items are marked made-to-order, and each page has shipping details (₹100 or free, 2 to 3 days to dispatch, 5 to 7 days to deliver), the no-returns policy and breadcrumbs.
- **FAQs and articles.** The FAQ data matches the visible text on /faq/ and on every product and blog page (217 questions and answers checked). All 13 blog posts carry complete Article and breadcrumb data.
- **SEO basics.** Business details (Organization and LocalBusiness) appear on every page. Every page has a canonical tag, exactly one H1, and complete sharing tags for social media. There's no accidental noindex, and there are no broken internal links.
- **AI search access.** robots.txt allows every bot. GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended and bingbot all get a 200 from Netlify; today they're blocked only by the domain hold. llms.txt is present, with no discontinued products and no stale policy numbers.
- **Facts.** Shipping, delivery, returns and payment facts agree across the FAQ, Shipping & Returns, the product pages and the hidden product data. There's no mention of COD, no old "free shipping" line and no "7-10 day" leftover. Colour pencils are described only as discontinued.
- **Forms and contact.** The hidden "orders" form is on every page, and the 4 enquiry forms (Contact, Customisation, Corporate, Seasonal) are registered with Netlify. Every WhatsApp link goes to the same business (the Contact page uses the business short link), and no raw phone digits are visible anywhere.
- **Privacy.** No private files can be reached online: growth/, .env, .git, the source data and the zip files all return 404. /admin/ is hidden from search engines.

## Top 3 actions for today

1. **Owner: get the ecohappy.in hold lifted** (the inbox and Spaceship steps are in Critical 1). Everything else depends on this.
2. **Owner: add `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` in Netlify and trigger one deploy**, so checkout works the moment the domain is back.
3. **Owner: set up a mailbox and an MX record for hi@ecohappy.in** (or tell Claude to publish contact@happypencils.in for now). Then reply with your OKs on the copy decisions (the water claim, the 20% donation line, the green claims, and "ships from stock" versus made to order). Claude will bundle them with the "Dispatched in", 404, Contact page and FAQ fixes into one deploy.

## Question coverage (20 top buyer questions; growth/question-bank.md is still empty)

Because this run is report-only, the question bank file was not edited. You can copy this list into it.

| # | Question | Where it's answered | Status |
|---|---|---|---|
| 1 | How much is shipping? | /faq/, /shipping-and-returns/, every product page | Answered, consistent |
| 2 | How long does delivery take? | /faq/, /shipping-and-returns/ | Answered, consistent |
| 3 | Do you ship outside India? | /faq/ | Partly: "message us on WhatsApp", no rates |
| 4 | Do seed pencils actually grow? | /faq/ | Answered |
| 5 | Which seeds are inside? | /faq/ | Answered |
| 6 | How long do they take to sprout? | /faq/ | Answered |
| 7 | What are the pencils made of? | /faq/ | Answered, but contradicts the product page (Medium 4) |
| 8 | Are seed pencils safe for kids? | /shop/seed-pencils-set-of-4-boxes/ FAQ | Answered (not on /faq/) |
| 9 | How long do the seeds stay viable? | nowhere | **Unanswered** (owner fact needed) |
| 10 | What's the minimum bulk order? | /faq/ | Answered |
| 11 | How long does a custom-logo order take? | bulk product pages ("about 3 days after we confirm"), /customisation/ | Answered |
| 12 | Do you give a GST invoice? | footer on every page, product pages | Answered |
| 13 | Can I return or exchange? | /faq/, /shipping-and-returns/ | Answered, but see High 3 |
| 14 | How do I pay? | /faq/ | Answered, but checkout is broken (Critical 2) |
| 15 | Is cash on delivery available? | nowhere | **Unanswered** (owner fact needed) |
| 16 | How do I get a corporate quote? | /gifting/corporate/ form, WhatsApp | Answered |
| 17 | Can you add our logo? | /faq/, /customisation/ | Answered |
| 18 | Is it really plastic-free? | product FAQs | Answered |
| 19 | Eco-friendly Diwali gifts for employees? | plastic-rules blog post, /shop/festive-corporate-gifting/ | Answered |
| 20 | How do I reach a real person? | /faq/, /contact/ | Answered, but email bounces (Critical 3) |

Result: 13 answered cleanly, 4 answered with a problem flagged above, 1 partly answered, 2 unanswered.

## How this run was done (method notes)

- Because the public domain doesn't resolve, every page check ran against the identical Netlify deploy. Pages were fetched from ecohappy.netlify.app, and also by connecting straight to Netlify's servers as ecohappy.in; both returned the same page fingerprint. The security certificate and the www redirect were checked the same way. The only checks that couldn't be done "as the public sees it" are the ones the domain hold breaks for everyone.
- `ecohappy_citability_audit.py` reported 290 findings (High 2, Medium 116, Low 165, Info 7). Its 2 High findings are the live-fetch failures, which are real this time (same cause as Critical 1). Most of its "empty alt text" Medium findings are acceptable decorative duplicates or labelled gallery buttons. Its "_redirects target not found" findings are false alarms: the script still looks for /learn/ paths, and every redirect was tested live and works.
- `ecohappy_health_check.py` crashed on the DNS failure (Low 14). Re-run with DNS bypassed, it confirmed the Razorpay failure and 15 out of 15 sampled Wix redirects. Its ten "/products/..." 404s come from stale paths in the script, not from the site.
- The skills' self-update check isn't due yet: the rules were last verified on 29 Aug, which is exactly 30 days ago.
