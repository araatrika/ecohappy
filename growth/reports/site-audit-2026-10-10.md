<!-- Archive copy saved on 11 Oct 2026 by the 11 Oct site audit, from the Claude project "happy" (claude/ecohappy-site-audit-latest.md as it stood after the 10 Oct run). The Mac was offline on 10 Oct, so this report could not be saved here at the time. -->

# Eco Happy site audit: 10 Oct 2026

Run: Sat 10 Oct 2026, 02:50 to 03:15 UTC (08:20 to 08:45 IST). Scheduled, report-only: nothing on the site, GitHub, Netlify, Razorpay or DNS was changed.

How it ran: the Mac was offline for the whole run ("not connected"), so every check was done from the cloud against the live site at https://ecohappy.in, plus a read-only copy of GitHub `araatrika/ecohappy` (main). The Mac audit scripts, yesterday's report, the question bank, the impact ledger and local git status could not be read. Details are under "Not checked today" at the end.

## Summary

The site is up and fast (79 of 79 pages load, the slowest in 0.73 s) and what's live exactly matches GitHub main (commit `e8bb6eb`, 7 Oct), but **checkout and the contact email are still broken**. Today: **2 Critical · 6 High · 9 Medium · 15 Low**. Nothing on the live site has changed since the 7 Oct deploy, so nothing got better or worse on its own. What's new: the Diwali post's "a little over four weeks away" line becomes false on **Monday 12 Oct**, and five issues that have been live for a while were spotted for the first time today (homepage hero says "Dispatched in" with nothing after it, the FAQ says seed pencils have no graphite, the 404 page is Netlify's plain one, `/favicon.ico` is missing, and the thank-you page sits in the sitemap). Today's counts can't be compared line by line with yesterday's (2 / 7 / 12 / 27) because yesterday's full report is on the offline Mac and today's checks are grouped differently.

## Critical (2), both unchanged since at least 9 Oct

1. **Checkout is broken: nobody can pay.**
   - Where: every "Buy now" button (38 product pages). `POST /.netlify/functions/create-order` with the test order (mandala-book, qty 1) returned **500 "Payments are not configured yet: RAZORPAY_KEY_ID / RAZORPAY_KEY_SECRET are missing."** `verify-payment` with a fake signature also returned 500 (it should return 400). Razorpay's own checkout script loads fine (200). The FAQ ("How do I pay?") and llms.txt both tell shoppers and AI assistants that Razorpay checkout works.
   - Fix: Netlify → Site configuration → Environment variables → add `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` (live keys from the Razorpay dashboard) → one deploy. Keys are never pasted into chat or the repo.
   - Who: **owner**.
2. **The contact email can't receive mail.**
   - Where: `hi@ecohappy.in` is on all 79 pages (85 mailto links in the footer and Contact page, the Organization schema on every page, and the FAQ answer "How do I reach a real person?"). `ecohappy.in` has **no MX record**, and no SPF or DMARC either, so mail sent to it fails.
   - Fix: set up mailboxes or forwarding for ecohappy.in (for example Zoho Mail, which already runs happypencils.in) and add its MX and SPF records in Netlify DNS. Stopgap: tell Claude to switch the published address to `contact@happypencils.in`, which does have an MX record (Zoho).
   - Who: **owner** (email account and DNS). Claude can do the address swap once you say which one.

## High (6), all unchanged since 9 Oct

1. **Enquiry forms and order records aren't being saved.**
   - Where: the served HTML still contains `data-netlify="true"` on all 79 pages: the hidden "orders" form on every page, plus `enquiry-contact`, `enquiry-customisation`, `enquiry-gifting-corporate` and `enquiry-gifting-seasonal`. That attribute is only left in when Netlify didn't register the forms, so enquiries sent from Contact, Customisation and both Gifting pages go nowhere. The gifting forms promise "we'll quote a sample within a day".
   - Fix: Netlify → Site configuration → Forms → Enable form detection → deploy (the same deploy as the Razorpay keys). Then turn on email notifications for each form name.
   - Who: **owner**.
2. **Diwali post: a date line goes wrong on Monday.**
   - Where: `/blogs/diwali-gifts-and-hampers-why-eco-friendly-matters/` says "Diwali is a little over four weeks away". That's true today (29 days to Sun 8 Nov) and false from Mon 12 Oct.
   - Fix: change it to wording that doesn't expire, for example "Diwali falls on Sunday 8 November". This is part of the no-new-facts batch (63).
   - Who: owner OK → **Claude**. Deadline: before Monday.
3. **Recycled-claim post credits a figure to the wrong body.**
   - Where: `/blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/` says, twice (once in the article, once in its FAQ), that the Central Pollution Control Board estimates "Rs 4,000 to Rs 6,000 a tonne". The 9 Oct research found this estimate comes from CSE, not the CPCB (56i).
   - Fix: credit it to CSE and link the source.
   - Who: owner OK → **Claude**.
4. **The retired "Our Impact" graphic can still be downloaded.**
   - Where: `/assets/brand/home-impact-infographic-gemini-generated.jpg` and `/assets/pages/our-story/image-2.png` both return 200. They show "100+ trees saved", "14+ badminton courts" of waste and "0.5+ tonnes of plastic", none of which is in the impact ledger. No page links to them, but image search and crawlers can still find them (64).
   - Fix: delete both files from `public/assets/` in the next batched commit.
   - Who: owner OK → **Claude**.
5. **Pawfect calendar says it "ships from stock", but it's printed with the buyer's pet photo.**
   - Where: `/shop/pawfect-pet-desk-calendar-2026/`. The same page says "Once you've placed your order we will reach out to you for pictures", while its schema says InStock with 2 to 3 days to dispatch (21c).
   - Fix: owner confirms the real print time. Claude then marks it made-to-order and replaces the stock line.
   - Who: **owner** (fact), then Claude.
6. **Vague green claims on live pages.**
   - Where (examples):
     - `/shop/` and `/shop/all-products/`: "42 eco-friendly products, made by hand in our Pune workshop".
     - The footer on every page: "Plantable stationery and eco-friendly gifts".
     - `/shipping-and-returns/`: "other materials chosen for their environmental impact" (`src/content/pages/shipping-and-returns.md:27`).
     - The Blogs index card: "our eco-friendly kites".
     - The luxury-resorts post FAQ: "sustainable stationery".
     - Bamboo toothbrush: "BIODEGRADABLE BAMBOO HANDLE", with no conditions given.
   - Fix: name the material instead of saying "eco-friendly", for example "42 products made from seed paper, recycled newspaper and upcycled fabric". The Shipping & Returns sentence needs your instruction because it's a policy page.
   - Who: owner OK → **Claude**.

## Medium (9)

1. **New today (live since about 19 Sep): the homepage hero says "Dispatched in" with nothing after it, and "Shipping & returns" next to it isn't clickable.**
   - Where: the first screen of the homepage, just under the Shop now and Corporate gifting buttons. Cause: `src/pages/index.astro:93` and `:95` read `site.shipping.dispatchDays` and `site.shipping.policySource`, and both were removed from `site.json` on 19 Sep (commit `2c2a8e4`). Confirmed with a screenshot.
   - Fix: show "Dispatched in 2-3 working days" and link to `/shipping-and-returns/`. Both are already stated on the Shipping & Returns page, so no new facts are needed.
   - Who: owner OK → **Claude**.
2. **New today (live since 17 Sep): the FAQ contradicts the product page about what's inside a seed pencil.**
   - Where: `/faq/` (`src/content/pages/faq.md:30`) says "with a seed capsule at one end **instead of graphite lead**". `/shop/seed-pencils-set-of-4-boxes/` says "graphite core ... seed capsule pressed into the blunt end **instead of an eraser**". The FAQ version is also in the FAQ schema, which is what AI assistants quote.
   - Fix: change "instead of graphite lead" to "in place of an eraser".
   - Who: owner OK → **Claude** (FAQ wording isn't changed without your OK).
3. **New today: the "page not found" screen is Netlify's plain one.**
   - Where: any missing URL. Visitors get a white card that points to Netlify's support forum, with no Eco Happy menu or link back to the shop. The repo has no `src/pages/404.astro`. This will matter more once happypencils.in links start pointing here. Confirmed with a screenshot.
   - Fix: add a branded 404 page with links to Shop, Gifting and WhatsApp.
   - Who: **Claude** (after OK).
4. **The Contact page still shows leftover Wix markup.**
   - Where: `/contact/`. The email line reads literally `[hi@ecohappy.in](mailto:hi@ecohappy.in?subject=Hi, I came across your website)`, and the Google, WhatsApp and email icons display about 480 px wide. Confirmed with a screenshot.
   - Fix: clean up the page content. Do it together with Critical 2, because this line holds the email address.
   - Who: owner OK → **Claude**.
5. **Desk Calendar 2026 names two different papers.**
   - Where: `/shop/desk-calendar-2026/` says "printed on tree-free agri-waste paper" and also "Made from 100% recycled newspaper and cotton pulp" (72).
   - Fix: owner says which is right.
   - Who: **owner** (fact).
6. **Plastic-rules post is out of date.**
   - Where: `/blogs/what-indias-2026-plastic-rules-mean-for-corporate-gifting/` says "That window closes this month", but it was written in September (49).
   - Fix: replace it with the actual date or a past-tense line.
   - Who: owner OK → **Claude**.
7. **Thin blog posts.**
   - Where: 9 of 16 posts have under 400 words of article text (word counts below). Four are still under 400 even counting their FAQs: zero-waste, kites, luxury resorts and Zero Waste Day.
     - `zero-waste-birthday-gifts`: **35**. The body is one sentence followed by a literal "…"; the rest of the Wix import is missing.
     - `plantable-kites-soaring-high`: 111
     - `sustainable-stationery-for-luxury-resorts-across-the-globe`: 118
     - `international-zero-waste-day`: 230
     - `understanding-sustainable-labels-...`: 287
     - `the-truth-about-sustainable-products-...`: 302
     - `embracing-sustainability-...-2025`: 342
     - `how-small-businesses-can-reduce-their-carbon-footprint`: 359
     - `positive-environmental-news-of-2025`: 368
   - Fix: expand or merge them. Start with zero-waste-birthday-gifts, which reads as broken.
   - Who: **Claude** drafts, owner approves.
8. **Products with fewer than 3 photos (8):**
   - mandala-book (2), multicolour-laptop-sleeve (2), paddy-toran (2), plantable-kites-set-of-10 (2), seed-rakhi-sunflower (2), seed-rakhi-festive-kit (1), upcycled-cloth-bags-set-of-5 (1), upcycled-cloth-bags-set-of-10 (1).
   - Fix: add photos.
   - Who: **owner** (photography).
9. **Products with photos below Google Shopping's 800 px minimum (8):**
   - mandala-book (both photos, including the main one at 690×630)
   - recycled-paper-notebook-set-of-2 (all 3)
   - seed-rakhi-lady-finger, seed-rakhi-pumpkin (main photo plus one more)
   - seed-rakhi-spinach-and-bittergourd, customised-seed-pencils-50, seed-rakhi-evil-eye-band, plantable-tricolour-flags-pack-of-30 (one or more of their extra photos)
   - Fix: re-shoot or re-export these photos at a larger size.
   - Who: **owner** (photography).

## Low (15)

1. **New:** `/favicon.ico` returns 404. The declared PNG icons all work. Fix: add a favicon.ico. Who: Claude.
2. **New:** `/thank-you/` is in the sitemap but marked noindex, so Search Console will flag it as "Submitted URL marked noindex". Fix: leave it out of the sitemap (`astro.config.mjs` sitemap filter). Who: Claude.
3. **New:** Paddy Toran says "ships within 7 days" but is marked InStock. The site's rule is that anything over 3 days is made-to-order. Fix: owner confirms whether it's kept in stock. Who: owner.
4. **New:** the homepage says "Three quick calculators", but the Impact Calculator has four (hampers was added 18 Sep). Fix: say "Four". Who: Claude.
5. 35 of 42 product answer blocks are under 40 words, and 21 share one template sentence (73). Fix: the no-new-facts rewrites already drafted. Who: owner OK → Claude.
6. Three blog share images are too small for social cards: the Christmas post (300×168), the carbon-footprint post (295×171) and the greenwashing post (500×335). Who: Claude, from existing photos.
7. `og:image:width/height` tags are missing sitewide. This is known and was left off on purpose (brief item 7). Who: Claude, when the image-size tool is added.
8. Heading levels jump from H1 to H3 on 10 listing pages (home, both gifting pages, /shop/all-products/, the 6 category pages). Who: Claude.
9. Em dashes, which the brand style doesn't use: 1 on the homepage (the calculator teaser) and 4 on `/impact-calculator/`. Who: Claude.
10. Literal "--" shows in some copy: the mandala-book answer and FAQ (also repeated on product cards), the Bulk Gifting category blurb on `/shop/`, and the intros of both gifting enquiry forms. Who: Claude.
11. Two posts are signed "For Araatrika, Abhishek Menon" while the byline and schema say Jagruti Khabiya Jain: the Christmas post and positive-environmental-news (74). Fix: owner says who wrote them. Who: owner.
12. The sitemap has no `lastmod` dates. Who: Claude.
13. There's no IndexNow key file, and no Bing Webmaster verification tag was found. Bing's index feeds ChatGPT search. A Google Search Console DNS verification record is in place. Who: owner (Bing account), Claude (key file).
14. The logo file is 405 KB (1097×1200) but shows at 56 px or smaller, which slows every page a little. Who: Claude.
15. Small copy leftovers:
    - The zero-waste post's FAQ still says "Return Gifts page" (renamed to Seasonal & Informal Gifting).
    - The "4.8 from 157 Google reviews" figure is dated "September 2026" and has no re-check schedule (brief 15).
    - `http://www.ecohappy.in` takes 2 redirects to reach the site; the https version takes 1.

   Who: Claude / owner.

## Fixed since last report

None. All 79 live pages, both sitemaps, robots.txt, llms.txt and the manifest are byte-identical to the 7 Oct deploy, so nothing could have been fixed or broken since yesterday's report.

## What's healthy

- **Up and fast:** all 79 sitemap pages return 200. Median 0.34 s, slowest 0.73 s (the homepage); nothing near the 3 s limit.
- **Deploy is current:** a fresh cloud build of GitHub main (`e8bb6eb`, 7 Oct 03:49 UTC) matches the live site byte for byte (79/79 pages plus sitemaps, robots.txt, llms.txt, site.webmanifest).
- **Domain and security:**
  - `www.ecohappy.in` → `ecohappy.in` in one 301; http → https works.
  - The HTTPS certificate (Let's Encrypt, covers ecohappy.in and *.ecohappy.in) is valid until 21 Dec 2026, 72 days away, and Netlify renews it automatically.
  - No private files are reachable: `/growth/`, `.git`, `.env`, `package.json` and order CSVs all 404. `/admin/` holds only the CMS login shell, with no secrets.
- **Redirects:** all 89 path rules in `public/_redirects` go 301 → a 200 page in one hop, and none points at a retired product. happypencils.in is still served by Wix; the 3 host rules for it will only take effect once its DNS moves to Netlify.
- **Images and links:** all 186 images, styles, scripts and icons referenced by the pages return 200, including:
  - the logo
  - the default share image (1280×1280)
  - the homepage hero (1600×1200)
  - the 16, 32, 180, 192 and 512 px icons
  - every product's main photo

  Every product photo has alt text. There are no broken internal links.
- **SEO basics:** every indexable page has:
  - a title of 30 to 60 characters
  - a description of 120 to 160 characters
  - exactly one H1
  - the correct canonical
  - complete Open Graph and Twitter tags

  There's no accidental noindex. The 4 retired products (the colour-pencil mandala sets and desk-calendar-2024) are noindex, out of the sitemap and have no Buy button.
- **Structured data:**
  - Organization + LocalBusiness on all 79 pages.
  - Product schema on all 42 product pages, with price equal to the visible price and the catalogue price on every one.
  - Availability matches the catalogue.
  - Shipping details (₹100 / ₹150 / free tiers, 2 to 3 days to dispatch, 5 to 7 days in transit) and the return policy are on every offer.
  - Breadcrumbs, plus FAQ schema that matches the visible FAQs.
  - FAQPage on `/faq/` (13 questions, text matches).
  - Article + Breadcrumb schema on all 16 blog posts.
- **AI search:**
  - robots.txt allows every crawler.
  - GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, Googlebot and bingbot all got 200 on `/faq/`, the homepage and a product page (27 of 27).
  - llms.txt is live, its policy numbers match the site and it lists no discontinued products.
- **Facts agree everywhere:** shipping tiers (₹100 up to ₹1,000, ₹150 up to ₹1,500, free above), 2 to 3 working days to dispatch, 5 to 7 business days for delivery, no refunds or exchanges except defects, and Razorpay as the payment method all read the same on the FAQ, Shipping & Returns, the product pages and llms.txt. Also:
  - No "COD" anywhere.
  - "Free shipping" appears only on the ₹1,599 bedsheet, which is correct.
  - Discontinued colour pencils aren't offered for sale.
  - "Happy Pencils" appears only in genuine Google-review quotes and the Google profile name.
- **Contact details:** every WhatsApp link uses the same number (plus the business short link on Contact), and no raw phone digits show in visible text.

## Top 3 actions for today

1. **Owner, about 10 minutes in Netlify: turn checkout and the forms back on.** Add `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` (Environment variables), turn on Forms → form detection, then do one deploy.
   - To save a build, do these settings first and let the deploy that ships action 3 pick them up.
2. **Owner: make hi@ecohappy.in receive mail** (email account plus MX and SPF records in Netlify DNS), or reply "use contact@happypencils.in for now" and Claude will switch the site over.
3. **Owner: reply "OK" to the no-new-facts fix batch so it ships in one deploy before Monday.**
   - What's in it:
     - the Diwali "four weeks away" line (wrong from Mon 12 Oct)
     - the blank "Dispatched in" on the homepage
     - the FAQ "instead of graphite lead"
     - CPCB → CSE in the recycled-claim post
     - deleting the two retired impact graphics
     - the Contact page cleanup
   - First, delete the stale git lock if it's still there: `rm ~/Documents/Araatrika/files/package/astro/.git/index.lock`. It was there on 8 and 9 Oct, and while it exists no commit can be made, including Monday's weekly blog post.

## Question coverage

The question bank (`growth/question-bank.md`) is on the offline Mac. On 9 Oct it had 42 questions: 19 answered, 14 partial, 3 contradicted, 6 unanswered. Checked by hand against the live site today:

- **Answered plainly and consistently:** shipping cost, delivery time, shipping abroad, returns, do seed pencils grow, which seeds, how long to sprout, customising for bulk orders, GST invoice.
- **Answered, but the answer points at something broken:** "How do I pay?" (checkout is down) and "How do I reach a real person?" (the email bounces).
- **Partial:** minimum order ("depends on the product").
- **Contradicted:** what seed pencils are made of (FAQ vs product page, new today, Medium 2) and what the desk calendar is made of (72).
- **Unanswered, owner facts needed:** cash on delivery, seed shelf life, Diwali order-by date (Fri 23 Oct was suggested, 13 days away).

No page changed, so the 9 Oct statuses still stand apart from the new contradiction.

## Not checked today (Mac offline)

- **Local git:** couldn't check unpushed commits (`git status -sb`) or the stale `.git/index.lock`. GitHub itself has no new commits since 7 Oct.
- **Audit scripts:** couldn't run `tools/ecohappy_citability_audit.py` or `tools/ecohappy_health_check.py`. The same checks were done with cloud scripts instead.
- **Impact numbers:** couldn't read `growth/impact-ledger.md`. On 9 Oct it was still empty, so any Eco Happy impact number would be unbacked. None appears on any live page today; the only ones are in the two orphaned graphics (High 4). The Impact Calculator uses named third-party factors and is labelled as estimates.
- **Diff against yesterday:** couldn't compare with `growth/reports/site-audit-2026-10-09.md`. Compared with the 9 Oct summary saved in the Claude project instead.
- **This report itself:** it was meant to be saved in `growth/reports/` on the Mac. If the Mac reconnected before the run ended, it's there as `site-audit-2026-10-10.md`. Otherwise it's in this session's outputs and in the Claude project "happy".
