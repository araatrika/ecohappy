# Eco Happy daily site audit: 1 October 2026

Run: Thursday 1 Oct 2026, 12:31 to 13:15 IST (scheduled daily audit). Report-only: nothing on the site, the repo, Netlify, Razorpay or DNS was changed. The only file written is this report.

## Summary

ecohappy.in is still offline for everyone (day 5 of the .IN registry hold that began on 27 Sep) and checkout still can't take payments, although the website itself is healthy on Netlify and matches GitHub. Totals: 4 Critical, 6 High, 12 Medium, 16 Low. Nothing has been deployed since 24 Sep, so nothing from the 28 Sep report is fixed on the live site (three of its items are fixed in 2 commits waiting on your Mac); new in this report are three products wrongly described as "plantable" (Paddy Toran, Upcycled Diary, Travel Kit), an unmeasured "tons of fabric" claim on the cloth bags, a "Ships within 7 days" contradiction on the Paddy Toran, the Terms vs Shipping & Returns refund contradiction, 23 Google descriptions cut off mid-sentence, and "made in Pune" claims on steel items that may be bought in.

## Critical (4)

### 1. The whole site is still unreachable: ecohappy.in is on a registry hold (day 5)
- **Where:** the domain itself. The .IN registry record, checked at 12:32 IST today, still shows "server hold", unchanged since 27 Sep 2026 at 04:16 UTC (09:46 IST). Google's public DNS answers "this domain does not exist" for ecohappy.in, www.ecohappy.in and the mail records. Nothing on the Netlify side is wrong: Netlify's DNS zone still points at Netlify's servers, the security certificate is valid, and the site loads normally when reached directly.
- **What it means:** nobody can open the site, order, send an enquiry or email you, and Google and the AI search bots can't read it. Diwali is on 8 Nov, so this is the peak corporate-gifting window, and Google starts dropping pages after a few days of failures.
- **Fix:**
  1. Search the inbox of the email address used to buy the domain at Spaceship (spam folder too) for a verification message from Spaceship or the .IN registry (NIXI), and complete it.
  2. Log in to Spaceship, open Domains, then ecohappy.in, and complete any verification, identity (eKYC) or contact-details prompt.
  3. If there's nothing, open a Spaceship support ticket: "ecohappy.in has been on serverHold at the registry since 27 Sep. What do we need to do to lift it?" Only the registry can lift a serverHold; the site usually returns within hours of that.
  - Stopgap: the old site www.happypencils.in is still online, and WhatsApp still works.
- **Who:** Owner. This needs your Spaceship login and inbox.

### 2. Checkout still cannot take payments: the Razorpay keys are missing in Netlify
- **Where:** `/.netlify/functions/create-order` and `/.netlify/functions/verify-payment`, tested today on the live Netlify deploy (both as ecohappy.in and as ecohappy.netlify.app). The test order (Mandala Book, quantity 1, dummy buyer "Audit") returned HTTP 500: "Payments are not configured yet ... RAZORPAY_KEY_ID / RAZORPAY_KEY_SECRET are missing." A deliberately fake payment signature also got a 500 (the right answer is 400). Razorpay's own checkout script loads fine. Nothing was charged and no order was created.
- **What it means:** every "Buy now" fails, and it will keep failing after the domain comes back.
- **Fix:** In the Razorpay Dashboard, go to Account & Settings, then API Keys, and copy the Live Key ID and Key Secret. In Netlify, open your site, then Site configuration, then Environment variables, and add `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` (the scope must include Functions). Adding them doesn't rebuild the site by itself: the push in Medium 1 then deploys both in one build (or use Deploys, then Trigger deploy, if you're not pushing today).
- **Who:** Owner. Claude never handles keys.

### 3. hi@ecohappy.in still cannot receive email
- **Where:** this address is on all 76 pages (82 email links: footer, FAQ, Contact page) and in the business details search engines read. Netlify's DNS zone for ecohappy.in, checked directly on its nameservers today, still has no MX (mail) record, so mail had nowhere to go even before the hold. Open since 23 Sep.
- **Fix:** Set up a mailbox for ecohappy.in (Zoho already handles mail for happypencils.in), then add the MX and SPF records it gives you in Netlify under Domains, ecohappy.in, DNS records. Quicker stopgap: tell Claude to publish contact@happypencils.in instead, which has a working mail record.
- **Who:** Owner. If you choose the stopgap, Claude switches the published address.

### 4. Product pages publish impact numbers nobody has measured (now two products)
- **Where:**
  - /shop/upcycled-bedsheet/: "Saves thousands of liters of water by reusing existing high-quality textiles." It's also the page's Google description and appears on the product's card on 7 other pages. Source: `src/content/products/upcycled-bedsheet.md` lines 44, 46 and 84. Open since 28 Sep.
  - **Newly spotted:** /shop/upcycled-cloth-bags-set-of-10/ and /shop/upcycled-cloth-bags-set-of-5/: "Handcrafted from reclaimed textiles, preventing tons of fabric from reaching landfills." It's also their Google description and appears on their cards, 7 pages in all. Source: `upcycled-cloth-bags-set-of-10.md` lines 32 and 69, `upcycled-cloth-bags-set-of-5.md` lines 33 and 70.
- **Why it's Critical:** growth/impact-ledger.md has no row for water saved or fabric diverted, your About page promises "We won't publish an impact number we can't measure yet", and India's CCPA 2024 greenwashing guidelines require evidence for exactly this kind of claim.
- **Fix:** replace each with something checkable, for example "Cut and stitched in Pune from reclaimed fabric offcuts, so no new fabric is woven for them." If you do have a measured figure, add it to the impact ledger first (value, date and how it was measured).
- **Who:** Claude, in the next batched fix, once you OK the wording.

## High (6)

### 1. Three products are described as "plantable" when they aren't (new)
- **Where:** an automatic template wrote "*name* is a plantable, plastic-free product from Eco Happy's Pune workshop. Use it as intended, then plant it in soil..." into the answer box at the top of the page, the Google description and the hidden product data, and added planting steps plus a "Does this actually grow? Yes, plant the seed-bearing part in soil" FAQ. That's right for seed pencils, rakhis and seed paper, but wrong for:
  - **Paddy Toran** (/shop/paddy-toran/): a door hanging of dried rice stalks that the same page says is "designed to stay beautiful for up to 5 years". `src/content/products/paddy-toran.md` lines 35, 38 and 51.
  - **Upcycled Diary A5** (/shop/upcycled-diary-a5/): recycled paper with a fabric cover. No seeds are listed, yet the page says "Use & Grow: Don't throw it away, plant it!" `upcycled-diary-a5.md` lines 45, 48, 61 and 98.
  - **Travel Kit** (/shop/travel-kit/): steel cutlery, a bamboo toothbrush and plantable pencils. Only the pencils can be planted, but the whole kit is called plantable. `travel-kit.md` lines 51 and 54.
- **Why it matters:** shoppers, and AI answers that quote the answer box and FAQ, are told they can plant a door hanging. Under the site's own green-claims rule, a misleading claim on a live page is High.
- **Fix:** rewrite the answer, description, planting steps and FAQ for these three so they say what the product is (for example, Travel Kit: "a steel cutlery set, a bamboo toothbrush and plantable pencils; only the pencils can be planted"). Please confirm whether the Upcycled Diary has any seed part at all.
- **Who:** Claude drafts, owner confirms.

### 2. A donation promise nobody has verified (still open)
- **Where:** /shop/pawfect-pet-desk-calendar-2026/: "Social Impact: 20% of all sales go directly to help the wonderful cause, #HashAdoptDontShop." The page also still says "Pre-order yours now for just ₹550", although the calendar is listed as in stock. Source: `pawfect-pet-desk-calendar-2026.md` lines 96 and 102.
- **Fix:** if the 20% is true for the 2026 calendar, tell Claude the organisation's name and how it's paid, so it can go into the impact ledger and stay on the page. If it isn't, remove the line. Either way, drop "Pre-order".
- **Who:** Owner decides, then Claude edits.

### 3. Vague or absolute green claims on product pages (still open, list now longer)
- **Still live from 28 Sep (13 sentences):** laptop sleeve "protecting our planet"; seed balls "100% natural materials, no plastic, no chemicals"; scrub pads "100% Biodegradable ... organic latex"; foldable bag "supporting sustainability"; "women empowerment and sustainability" on 6 pages; seed pens "the mission of sustainability"; patchwork fabric "a greener, more vibrant world".
- **Newly spotted, same problem:**
  - "100% Recycled paper, zero trees cut": Recycled Paper Notebook (`recycled-paper-notebook-set-of-2.md` lines 40, 42 and 76), also its Google description and its card on 6 more pages.
  - "absolutely no trees were cut" (Sunshine Planner 2026, line 98), "ensuring that no trees were harmed" (Checkerboard Planner 2026, line 98), "Saves trees" (Seed Paper A4).
  - "helping you eliminate thousands of single-use tea bags every year" (Reusable Tea Infuser, line 74) and "Replaces hundreds of single-use items" (Travel Kit, line 102).
  - "100% biodegradable and environment friendly" (all 5 seed rakhis) and "100% Sustainable Seed Paper" (Sunshine Hamper 2026).
  - "Save on packaging and help help save the environment in return!!" on 4 bulk pages (customised seed pencils 50 and 100, newspaper pencils 100, seed pens 100), with a doubled "help".
  - The absolute "plastic-free" promises that still need your materials confirmed: the homepage's "no plastic, ever" and "Every product and its packaging are plastic-free", and the "Is it really plastic-free? Yes" FAQ on 40 product pages (toothbrush bristles, seed-pen refill, rakhi thread, laptop sleeve and packaging are the open questions).
- **Fix:** replace each with the concrete fact: the material, where it's made and who makes it.
- **Who:** Claude drafts all of them in one batch; you approve the wording and confirm the materials.

### 4. Terms and Shipping & Returns disagree about refunds (missed by the 28 Sep site audit)
- **Where:** /shipping-and-returns/ and /faq/ say there are no refunds or exchanges, and missing items must be reported within 12 hours. /terms/ (Returns & Refunds, `src/content/pages/terms.md:43`) says returns or replacements are accepted for damaged, defective or incorrect products within 48 hours, and "Refunds, if approved, will be processed to the original payment method."
- **Fix:** decide one rule (12 or 48 hours; refunds never, or only for defects), then Claude makes all three pages say the same thing.
- **Who:** Owner decides (policy and legal pages), then Claude edits.

### 5. "Every product is made to order" vs "ships from stock" (still open)
- **Where:** /shipping-and-returns/ says "every product is made to order ... rather than picked off a shelf", and gives that as the reason for no refunds. 35 product pages say "It ships from stock, with dispatch usually within 3 working days" (for example `src/content/products/travel-kit.md:108`).
- **Fix:** decide which is true. If most items are kept in stock, change the reason on the returns page (for example "handmade in small batches"). If items are made after the order arrives, change the product-page line to something like "Made in small batches in Pune, dispatched within 2 to 3 working days."
- **Who:** Owner decides, then Claude updates the text.

### 6. Paddy Toran: "Ships within 7 days" and two different makers on one page (new)
- **Where:** /shop/paddy-toran/ (`paddy-toran.md` lines 89 and 91). "Ships within 7 days" contradicts the same page's "dispatch usually within 3 working days" and the 2 to 3 working days in your shipping policy. The page also says "Every toran is woven by rural artisans" and, further down, "Made in Pune, India by Araatrika women-led production team".
- **Fix:** tell Claude the real dispatch time and who makes the torans, and Claude makes the page consistent. If it really takes 7 days, mark it as made to order like the bulk items.
- **Who:** Owner confirms, then Claude edits.

## Medium (12)

1. **Two finished commits are waiting on your Mac and aren't live (since 28 Sep).** `105cc56` refreshes llms.txt, shortens the two page titles that are too long for Google (69 and 63 characters, on the 2026 plastic-rules post and /shop/festive-corporate-gifting/), and fixes an old-domain link. `959c52a` adds the blog post "The 70% Textile Recovery Number Behind Your Gift Bag"; its figures come from the Ministry of Textiles' March 2026 report, which I checked exists. GitHub and the live site are both still on `c701a77` (24 Sep). **Fix:** in Terminal, run `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. Do it right after adding the Razorpay keys (Critical 2) so a single build picks up both. The new post still needs a cover photo. **Who:** Owner (this audit is report-only and never pushes).
2. **The homepage hero reads "Dispatched in" with nothing after it, and the "Shipping & returns" link next to it goes nowhere** (since 19 Sep). Cause: `src/pages/index.astro` lines 93 and 95 read `site.shipping.dispatchDays` and `site.shipping.policySource`, which don't exist in `src/data/site.json`. **Fix:** add `"dispatchDays": "2-3 working days"` and `"policySource": "/shipping-and-returns/"` to the shipping block. **Who:** Claude.
3. **There's no branded 404 page.** A mistyped or old link shows Netlify's plain "Page not found", with no logo and no way back to the shop. **Fix:** add `src/pages/404.astro` with links to Shop, Gifting, FAQ and WhatsApp. **Who:** Claude.
4. **The Contact page still shows broken Wix leftovers** (since 18 Sep): the literal text "[hi@ecohappy.in](mailto:...)" twice, images described by their file names ("5.jpg", "3_edited.jpg", "google-logo-9808"), and the old "LET'S STAY CONNECTED ... contact me" block. The page has only 109 words. Source: `src/content/pages/contact.md` lines 20 to 44. **Who:** Claude.
5. **The FAQ describes the pencil wrongly.** /faq/ says the pencil has "a seed capsule at one end instead of graphite lead" (`src/content/pages/faq.md:30`), but the product pages say it has a graphite core, and AI answers tend to quote the FAQ. **Fix:** "...with a graphite core and a seed capsule at the blunt end." **Who:** Claude.
6. **23 Google descriptions are cut off mid-sentence (new).** On 23 product pages, the description Google shows stops mid-word, for example Travel Kit "...with water and a little sun, it" and Upcycled Cloth Bags "...preventing t". 19 of them are the same "is a plantable, plastic-free product" template, so they also read as duplicates. Their length passes the 120 to 160 character check, which is why earlier audits didn't flag them. **Fix:** a real one-sentence description per product (the `seoDescription` field). **Who:** Claude drafts, owner approves.
7. **"Made in Pune by our women-led team" on items that may be bought in (new).** The Reusable Tea Infuser (food-safe stainless steel), the Cutlery Kit (steel spoon, fork, knife and straw) and the Bamboo Toothbrush (charcoal bristles) all say "Made in Pune, India" and "Made by Araatrika women-led production team". /shop/ and /shop/all-products/ say "42 eco-friendly products, made by hand in our Pune workshop", and llms.txt tells AI assistants that "Eco Happy manufactures what it sells rather than reselling it". If any of these are sourced, the honest wording is "selected, assembled and packed in Pune". **Who:** Owner confirms, then Claude edits.
8. **Product photos** (unchanged). 8 products have fewer than 3 photos: mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10 and seed-rakhi-sunflower have 2 each; seed-rakhi-festive-kit, upcycled-cloth-bags-set-of-10 and upcycled-cloth-bags-set-of-5 have 1 each. 8 products have photos below Google Shopping's 800 px minimum; for 4 of them the main photo is too small: mandala-book (690x630), recycled-paper-notebook-set-of-2 (720x1280), seed-rakhi-lady-finger (750x1000) and seed-rakhi-pumpkin (707x1000). The others are customised-seed-pencils-50, plantable-tricolour-flags-pack-of-30, seed-rakhi-evil-eye-band and seed-rakhi-spinach-and-bittergourd. **Who:** Owner (new photos).
9. **Thin pages** (unchanged). 8 blog posts have under 400 words of article text: zero-waste-birthday-gifts (35), plantable-kites-soaring-high (111), sustainable-stationery-for-luxury-resorts (118), international-zero-waste-day (230), understanding-sustainable-labels (287), truth-about-sustainable-products (302), corporate-gifting-trends-2025 (342) and small-business-carbon-footprint (359). 4 live posts have no cover photo (corporate-gifting-trends-2025, luxury-resorts, what-are-sustainable-gifts, the 2026 plastic-rules post) and zero-waste-birthday-gifts uses a stock photo. /gifting/seasonal/ (224 words), /events/ (264) and /contact/ (109) are thin too. **Who:** Claude expands the text; you supply cover photos.
10. **Retired products still claim "InStock" in their hidden product data** (unchanged). desk-calendar-2024 and the three mandala sets that came with colour pencils correctly say "no longer available", are hidden from Google and are out of the sitemap, but their product data still says InStock with a price, and three of them still say "ships from stock". Nothing links to them. **Fix:** remove the price, shipping line and product data from retired pages, or redirect each to its successor. **Who:** Claude.
11. **Buyer questions and seasonal pages still missing.** Nothing on the site says whether cash on delivery is available or how long the seeds stay plantable, and international shipping is answered only with "message us on WhatsApp". Deadlines: the Children's Day (14 Nov) gifts guide is due by 3 Oct; the Diwali (8 Nov) employee-gifting guide is overdue (target 3 Oct), and neither /gifting/corporate/ nor the Festive & Seasonal Corporate Gifting category mentions Diwali at all, 38 days out; the wedding return-gifts guide is due by 31 Oct. **Who:** Owner answers COD and seed shelf life; Claude writes the guides.
12. **Google Search Console and Bing Webmaster Tools still aren't verified** (no verification tag on the homepage, no TXT record in Netlify DNS). You'll want Search Console to ask Google to re-crawl the site once the hold is lifted. **Who:** Owner signs in and picks "HTML tag" (Claude adds it) or "DNS".

## Low (16)

1. /favicon.ico returns 404. The icons the pages actually declare all load, so browsers show your icon. **Claude.**
2. Every page is missing the og:image width and height tags (known; waiting on an image-size step in the build). **Claude.**
3. Dashes: 5 em dashes (1 in the homepage calculator teaser, 4 on /impact-calculator/), and " -- " used as a dash on 9 pages, plus in the logo's description that screen readers read on every page ("Eco Happy -- Plantable stationery..."). **Claude.**
4. The homepage says "Three quick calculators", but /impact-calculator/ has four (`src/pages/index.astro:154`). **Claude.**
5. The sitemap includes /thank-you/ (set to noindex) and /terms/, and has no "last modified" dates. **Claude.**
6. Two old posts are live but nothing links to them: /blogs/7-best-ways-to-stay-motivated-as-a-small-business-owner/ and /blogs/positive-environmental-news-of-2025/ (title ends "2025-", and it still links to www.happypencils.in). Keep them (link them in) or retire them. **Owner decides, Claude does it.**
7. There's no IndexNow key. It helps Bing, which feeds ChatGPT search, pick up changes quickly. **Claude.**
8. 37 of the 42 product "answer" blurbs are under 40 words. **Claude drafts, owner approves.**
9. Heading levels jump from H1 straight to H3 on the homepage and the category pages. **Claude.**
10. http://www.ecohappy.in takes two redirects to reach https://ecohappy.in (https://www takes one, as it should). Optional.
11. Several sale prices end in paise (₹139.30, ₹374.25, ₹551.65 and so on). **Owner** (prices are yours to set).
12. The invoice function prints a branded receipt showing your GSTIN for any request, without checking that a real Razorpay payment happened. **Owner OK needed** (payment code), then Claude.
13. The monitoring tools are stale. `tools/ecohappy_health_check.py` still crashes when the domain doesn't resolve (`KeyError: 'location'`), still checks old paths (/products/..., /learn/, the 8 old categories, /workshops/), and wrongly reports the /sale redirect as broken (it works). `growth/config.md` lists the payment paths as /api/create-order and /api/verify-payment (both 404; the real ones are under /.netlify/functions/), and its TOP_PRODUCTS list includes a retired product. **Claude.**
14. The homepage shows 25 client logos (Google, Meta, TCS, Infosys, Marriott and others) without confirmed display permission. Open decision. **Owner.**
15. The browser theme colour is still the old yellow (#FFD600) in site.webmanifest and on every page. Cosmetic. **Claude.**
16. The homepage has no WebSite schema pointing at the Organization (new, minor). **Claude.**

Note, not an issue: "Happy Pencils" appears in visible text only inside the Google-review quotes on /customisation/, which is accurate while your Google Business Profile still has that name.

## Fixed since last report (28 Sep)

- **On the live site: nothing.** There has been no deploy since 24 Sep (`c701a77`), so everything the 28 Sep report found is still live.
- **Fixed on your Mac, waiting for the push (Medium 1):** the two over-long titles (28 Sep Medium 5), the stale llms.txt (28 Sep Low 7) and the old-domain link in the 7-best-ways post (part of 28 Sep Low 6).
- **In the growth folder:** growth/question-bank.md now holds 30 buyer questions mapped to pages (it was empty on 28 Sep).
- **Still waiting outside the site:** the domain hold, the Razorpay keys and the mail record.

## What's healthy

- **The website itself is healthy on Netlify.** All 76 sitemap pages return 200 when reached directly (median 0.72 s, slowest 1.35 s, none near 3 s). The live deploy matches GitHub main (`c701a77`): that commit's "Payment cancelled, nothing was charged" message is on all 42 product pages, and the 28 Sep commits are correctly not live yet. There's no stale git lock and no uncommitted work.
- **Certificate and redirects.** The Let's Encrypt certificate covers ecohappy.in and *.ecohappy.in and is valid until 21 Dec 2026 (81 days). www goes to the main address in one 301, and http goes to https. All 92 lines in `public/_redirects` work: the 83 exact paths each reach a working page in one hop, the wildcard rules (/blog/*, /learn/*, /product-page/* and others) behave, all 71 distinct targets return 200, and none points at a retired product.
- **Images.** All 183 images and icons the pages use load (logo, share image, homepage hero, every product photo, app icons), and none is over 500 KB. Every product's main photo has a real description; gallery thumbnails sit inside labelled buttons and the duplicate slider images are hidden from screen readers, which is fine.
- **Prices and product data.** On all 42 product pages, the price in the hidden product data equals the price shown, which equals the catalogue price. Availability matches, bulk items are marked made to order, and every offer includes shipping details (₹100, ₹150 or free, 2 to 3 days to dispatch, 5 to 7 days to deliver) and the returns policy, plus breadcrumbs.
- **FAQs and articles.** /faq/ has FAQ data matching its 13 visible questions and answers; the 147 product FAQs and 57 blog FAQs match theirs too. All 13 blog posts carry complete Article and breadcrumb data. Business details (Organization and LocalBusiness) are on every page, and every block of structured data is valid.
- **SEO basics.** Every page has a correct canonical tag, exactly one H1 and complete social sharing tags. Only /thank-you/ is set to noindex. There are no broken internal links. Retired products are hidden from Google, out of the sitemap and not linked from anywhere.
- **AI search access.** robots.txt allows every bot. GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, bingbot and Googlebot all get a 200 on /faq/ from Netlify; today they're blocked only by the domain hold. llms.txt is present and has no discontinued products or policy numbers.
- **Facts.** The shipping charges and the 5 to 7 day delivery time agree across the FAQ, Shipping & Returns, every product page and the hidden product data. There's no mention of COD, and the one "Free shipping" line is correct (the ₹1,599 bedsheet). Colour pencils appear only as discontinued.
- **Forms and contact.** The hidden "orders" form is on all 76 pages, and the 4 enquiry forms (Contact, Customisation, Corporate, Seasonal) are declared for Netlify. All 218 WhatsApp links go to the same business (217 direct links plus the business short link on Contact), and no phone digits are visible anywhere.
- **Privacy.** No private files can be reached online: growth/, .env, .git, source data, knowledge.md and the zip files all return 404. /admin/ is hidden from search engines and its settings file contains no secrets.

## Top 3 actions for today

1. **Owner: get the ecohappy.in hold lifted** (the inbox, Spaceship and ticket steps are in Critical 1). Everything else depends on this.
2. **Owner: add `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` in Netlify, then push the two waiting commits** (`git push origin main`), so one build turns checkout on and publishes the waiting fixes.
3. **Owner: set up mail for hi@ecohappy.in** (or tell Claude to publish contact@happypencils.in for now), then reply with your decisions on the copy questions: the water and "tons of fabric" claims, the 20% donation line, what the Paddy Toran, Upcycled Diary and Travel Kit really are, the Paddy Toran's dispatch time, the refund window, and made to order vs in stock. Claude will bundle those with the homepage "Dispatched in", 404 page, Contact page and FAQ fixes into one deploy.

## Question coverage (growth/question-bank.md, 30 questions)

Unchanged since 28 Sep, because nothing has been deployed: 15 answered, 6 partly answered, 4 contradicted or unsubstantiated, 5 unanswered. Re-checked on the live pages today:
- **Answered and consistent:** shipping cost, delivery time, payment methods, minimum bulk order, logo printing, corporate quotes, do seed pencils grow, which seeds, how long they take to sprout, and whether they're safe for children.
- **Contradicted:** returns and refunds (Terms disagrees, High 4) and "in stock or made to order" (High 5).
- **Unsubstantiated:** "Are your products really plastic-free?" (High 3).
- **Unanswered:** cash on delivery and seed shelf life (owner facts needed), plus Diwali employee gifts, wedding return gifts and Children's Day gifts, which have no page yet (Medium 11). International shipping is only partly answered.
- No page contradicts the shipping charges or delivery times.

## How this run was done

- The public domain doesn't resolve, so every page check ran against the live Netlify deploy by connecting straight to Netlify's servers as ecohappy.in (the address in Netlify's own DNS zone), with ecohappy.netlify.app for the scripts. All 76 sitemap pages were copied to scratch space on the Mac (outside your folders) and audited there. The cloud workspace couldn't reach ecohappy.in at all, which is what every visitor sees right now.
- `ecohappy_citability_audit.py` (run without --fix): 270 findings (High 2, Medium 96, Low 165, Info 7). Its 2 High findings are the live-fetch failures (Critical 1). Its 44 "empty alt" Medium findings are false alarms (labelled gallery buttons and hidden duplicate slider images).
- `ecohappy_health_check.py` crashed on the DNS failure (Low 13). Re-run against ecohappy.netlify.app with the correct payment paths, it confirmed Critical 2, and 82 of 83 redirect lines passed (the 83rd is the script misreading /sale, which works).
- Checkout probes: the test order returned 500 (keys missing), the fake signature 500, a plain GET of verify-payment 405, and Razorpay's checkout.js 200. No order was created and nothing was charged.
- There are no site-audit reports for 29 or 30 Sep, so this compares with 28 Sep. This run started without the Araatrika folder connected and had to ask for access (it was granted); the missing days may have the same cause.
- The visibility OS rules were last verified on 29 Aug (33 days ago), so a rules refresh is due. It's left to today's Thursday citability audit, whose checklist includes it, so it isn't done twice.
