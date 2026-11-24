# Eco Happy site audit: 11 Oct 2026

Run: Sun 11 Oct 2026, 11:08 to about 11:45 UTC (16:38 to 17:15 IST). Scheduled and report-only: nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, and no site file was edited. The only files written are this report and an archive copy of yesterday's report (`site-audit-2026-10-10.md`, which couldn't be saved here yesterday because the Mac was offline).

How it ran: the Mac was reachable this time. A fresh copy of every live page was fetched into `$HOME/live/site` on the Mac, and both audit scripts ran against it there. Every check was then repeated from the cloud against a second live copy and a fresh build of GitHub main. Details are under "How today's run went" at the end.

## Summary

The site is up and fast (79 of 79 pages load, the slowest in 0.55 s) and exactly matches GitHub main and your Mac (`e8bb6eb`, 7 Oct), but **checkout and the contact email are still broken**. Today: **2 Critical · 7 High · 12 Medium · 16 Low** (yesterday 2 · 6 · 9 · 15). Nothing on the live site has changed since 7 Oct, so nothing got better or worse on its own. The counts are higher for two reasons:

- With the Mac back, the git lock could be checked again. It is still there, so it is counted as High.
- Four long-standing issues are listed for the first time:
  - retired product pages still say "in stock" in their schema;
  - steel and bamboo items are described as "hand-made by Eco Happy's women-led team in Pune";
  - two draft blog posts are live (carried over from yesterday's citability audit);
  - one product's SKU is "100".

Deadline: the Diwali post's "a little over four weeks away" line is wrong from **tomorrow**. Good news: the Razorpay test keys you sent today work with the site's existing checkout code, so payments now only need keys added in Netlify.

## Critical (2), both unchanged since at least 9 Oct

1. **Checkout is broken: nobody can pay.**
   - Where: every "Buy now" button (38 product pages; the 4 bulk products use WhatsApp instead).
     - Today at 11:2x UTC, `POST /.netlify/functions/create-order` with the test order (mandala-book, qty 1, dummy buyer "Audit") returned **500 "Payments are not configured yet: RAZORPAY_KEY_ID / RAZORPAY_KEY_SECRET are missing."**
     - `verify-payment` with a fake signature also returned 500 (it should return 400).
     - Razorpay's checkout script loads fine (200).
     - The FAQ ("How do I pay?") and llms.txt both tell shoppers and AI assistants that Razorpay checkout works.
   - New today: you sent Razorpay **test** keys and asked for the integration. The site already has the full Razorpay Standard Checkout flow:
     - `netlify/functions/create-order.js` and `verify-payment.js`;
     - the Buy now → details → Razorpay window flow in `src/pages/shop/[slug].astro`, including cancel and failure messages;
     - the `razorpay` package, already installed.

     I ran your own functions with the test keys:
     - Order creation worked for 4 products. The prices and shipping were correct, for example Mandala Book ₹199 + ₹100 = ₹299.
     - A correctly signed payment verified (200).
     - A wrong signature was rejected (400), and missing fields were rejected (400).

     Nothing in the code needed changing. A gitignored `.env` file holding the test keys was already in the repo folder on your Mac (created 11:18 UTC today), for local testing with `netlify dev`. It is not tracked by git and never deploys.
   - Fix:
     1. Open Netlify → Site configuration → Environment variables, and add `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET`.
     2. For the **Production** context, use your **live** keys (`rzp_live_...`, from Razorpay once the account is activated). Test keys on Production would mean real shoppers go through a pretend checkout and no money is collected. If you want to try the test keys on Netlify first, scope them to Deploy Previews / Branch deploys only.
     3. Do one deploy. Changes to these keys only apply after the next deploy.
   - Who: **owner**. Keys are never pasted into the repo.
2. **The contact email can't receive mail.**
   - Where: `hi@ecohappy.in` appears on all 79 pages:
     - the footer link on every page, and the email in the business details (Organization schema) every page gives Google;
     - Contact, and the FAQ answer "How do I reach a real person?";
     - Shipping & Returns, which tells customers to send missing-item photos there within 12 hours;
     - the Pawfect calendar page, which asks buyers to send their pet photos there.

     `ecohappy.in` has **no MX record**, no SPF and no DMARC (checked today on dns.google; the only TXT record is Google's verification). Mail sent to it fails. `happypencils.in` does have a mail record (Zoho).
   - Fix: set up mailboxes or forwarding for ecohappy.in (for example Zoho, which already runs happypencils.in) and add its MX and SPF records in Netlify DNS. Stopgap: reply "use contact@happypencils.in" and Claude switches the published address in the next batch.
   - Who: **owner** (email account and DNS). Claude does the stopgap swap if you choose it.

## High (7)

1. **Enquiry forms and order records aren't being saved** (unchanged).
   - Where: the served HTML still contains `data-netlify="true"` on all 79 pages:
     - the hidden "orders" form on every page;
     - `enquiry-contact`, `enquiry-customisation`, `enquiry-gifting-corporate` and `enquiry-gifting-seasonal`.

     That attribute is only left in when Netlify did not register the forms, so enquiries from Contact, Customisation and both Gifting pages go nowhere. The gifting forms promise "we'll quote a sample within a day".
   - Fix: Netlify → Site configuration → Forms → Enable form detection → deploy (the same deploy as the Razorpay keys). Then turn on email notifications for each form name.
   - Who: **owner**.
2. **A leftover git lock on your Mac blocks every commit, including tomorrow's weekly blog post** (re-confirmed today; yesterday it couldn't be checked).
   - Where: `~/Documents/Araatrika/files/package/astro/.git/index.lock`, an empty file created 8 Oct at 04:35 UTC (10:05 IST) and still there at 11:09 UTC today. While it exists, no commit can be made, so:
     - the weekly blog run on **Mon 12 Oct at 04:00 UTC (09:30 IST)** will fail;
     - the fix batch below can't be committed.
   - Fix: close any git app (GitHub Desktop, VS Code), then in Terminal run `rm ~/Documents/Araatrika/files/package/astro/.git/index.lock`. It's an empty file, so nothing is lost. Or tell Claude "delete the git lock" in a session where you can approve the delete prompt.
   - Who: **owner**.
3. **Diwali post: a date line goes wrong tomorrow** (unchanged; deadline today).
   - Where: `/blogs/diwali-gifts-and-hampers-why-eco-friendly-matters/` opens with "Diwali is a little over four weeks away". Diwali is Sunday 8 November. Today is exactly four weeks out (28 days); from Monday 12 Oct the line is false.
   - Fix: wording that doesn't expire, for example "Diwali falls on Sunday 8 November". It needs a commit and a deploy, so the git lock has to go first.
   - Who: owner OK → **Claude**.
4. **Recycled-claim post credits a figure to the wrong body** (unchanged).
   - Where: `/blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/` says twice (article and FAQ) that the Central Pollution Control Board estimates "Rs 4,000 to Rs 6,000 a tonne". The research on 9 and 10 Oct found this is CSE's estimate, not the CPCB's (56i).
   - Fix: credit CSE and link the source.
   - Who: owner OK → **Claude**.
5. **The retired "Our Impact" graphic can still be downloaded** (unchanged).
   - Where: `/assets/brand/home-impact-infographic-gemini-generated.jpg` and `/assets/pages/our-story/image-2.png` both return 200 today. They show "100+ trees saved" and similar numbers that are not in the impact ledger. No page links to them, but image search and crawlers can still find them (64).
   - Fix: delete both files from `public/assets/` in the next batched commit.
   - Who: owner OK → **Claude**.
6. **Pawfect calendar says "ships from stock" but is printed with the buyer's pet photo** (unchanged).
   - Where: `/shop/pawfect-pet-desk-calendar-2026/` marks it in stock with 2 to 3 days to dispatch, while the same page says "Once you've placed your order we will reach out to you for pictures" (21c).
   - Fix: you confirm the real print time; Claude then marks it made-to-order.
   - Who: **owner** (fact), then Claude.
7. **Vague green claims on live pages** (unchanged).
   - Where (examples):
     - the footer on every page: "Plantable stationery and eco-friendly gifts";
     - `/shop/` and `/shop/all-products/`: "42 eco-friendly products, made by hand in our Pune workshop";
     - `/shipping-and-returns/`: "other materials chosen for their environmental impact" (`src/content/pages/shipping-and-returns.md:27`);
     - the Blogs index card: "our eco-friendly kites";
     - the carbon-footprint post: "eco-friendly gifting";
     - the Christmas post: "zero-waste alternatives that reduce your ecological footprint";
     - Bamboo Toothbrush: "BIODEGRADABLE BAMBOO HANDLE", with no conditions given.

     The site's own greenwashing guide promises Eco Happy avoids exactly this.
   - Fix: name the material instead, for example "42 products made from seed paper, recycled newspaper and upcycled fabric". The Shipping & Returns sentence needs your instruction because it's a policy page.
   - Who: owner OK → **Claude**.

## Medium (12)

1. **Homepage hero says "Dispatched in" with nothing after it, and "Shipping & returns" next to it isn't clickable** (unchanged).
   - Where: `src/pages/index.astro:93` and `:95` read `site.shipping.dispatchDays` and `site.shipping.policySource`, which were removed from `site.json` on 19 Sep.
   - Fix: "Dispatched in 2-3 working days", linked to `/shipping-and-returns/`. No new facts needed.
   - Who: owner OK → **Claude**.
2. **FAQ contradicts the product page about what's inside a seed pencil** (unchanged).
   - Where: `/faq/` says "a seed capsule at one end **instead of graphite lead**" (`src/content/pages/faq.md:30`, also in the FAQ schema AI assistants quote). `/shop/seed-pencils-set-of-4-boxes/` says "graphite core" with the capsule "instead of an eraser".
   - Fix: change it to "in place of an eraser".
   - Who: owner OK → **Claude**.
3. **First listed today: steel and bamboo items are called "hand-made by Eco Happy's women-led team in Pune".**
   - Where:
     - Cutlery Kit ("High-Grade Steel Spoon & Fork"), Reusable Tea Infuser (stainless steel) and Bamboo Toothbrush (charcoal-infused bristles) all carry that line.
     - The Paddy Toran page says both "Made by Araatrika women-led production team" and "Handcrafted by Rural Artisans".
     - The homepage says "42 products made in-house", and llms.txt says "Eco Happy manufactures what it sells rather than reselling it".

     If some items are bought in or only assembled in Pune, these lines overclaim, and that is the same kind of misleading claim the CCPA rules the site cites are about.
   - Fix: you list which products are bought in or assembled. Claude then rewords those pages (for example "assembled and packed in Pune"), the homepage stat and llms.txt.
   - Who: **owner** (fact), then Claude.
4. **First listed today: retired product pages still say "in stock" in their schema.**
   - Where: `/shop/desk-calendar-2024/` and the three colour-pencil mandala sets. Each page shows "This product is no longer available", but its Product schema says `InStock` with a price. They are noindexed, out of the sitemap and have no Buy button, so the search impact is small.
   - Fix: output `Discontinued` availability for `retired: true` products in `src/pages/shop/[slug].astro`.
   - Who: owner OK → **Claude**.
5. **Two draft blog posts are live, indexable and in the sitemap** (carried over from the 10 Oct citability audit).
   - Where: `/blogs/7-best-ways-to-stay-motivated-as-a-small-business-owner/` and `/blogs/positive-environmental-news-of-2025/`. No page links to them, but they are in the sitemap with no noindex. Cause: `src/pages/blogs/[slug].astro:7` doesn't filter drafts (the Blogs index does). Their frontmatter says to 301 them to `/blogs/`.
   - Fix: filter drafts and add 2 redirects (proposal P6).
   - Who: owner OK → **Claude**.
6. **The "page not found" screen is Netlify's plain one** (unchanged).
   - Where: any missing URL (checked today) shows a white card pointing to Netlify's support forum, with no Eco Happy menu. The repo has no `src/pages/404.astro`.
   - Fix: add a branded 404 page with links to Shop, Gifting and WhatsApp.
   - Who: **Claude** (after OK).
7. **Contact page still shows leftover Wix markup** (unchanged).
   - Where: `/contact/` shows the literal text `[ hi@ecohappy.in ](mailto: hi@ecohappy.in ?subject=Hi, I came across your website)` twice. Its icons use Wix file names as alt text ("5.jpg", "3_edited.jpg", "4202011_email_gmail_mail_logo_social_icon").
   - Fix: clean up the page. Do it together with Critical 2, because this line holds the email address.
   - Who: owner OK → **Claude**.
8. **Desk Calendar 2026 names two different papers** (unchanged).
   - Where: `/shop/desk-calendar-2026/` says "printed on tree-free agri-waste paper" and also "Made from 100% recycled newspaper and cotton pulp" (72).
   - Fix: you say which is right.
   - Who: **owner** (fact).
9. **Plastic-rules post is out of date** (unchanged).
   - Where: `/blogs/what-indias-2026-plastic-rules-mean-for-corporate-gifting/` says "That window closes this month", but it was written in September (49).
   - Watch: the recycled-claim post's "more parcels moving through courier networks this month" becomes stale on 1 Nov.
   - Fix: give the actual date, or make the line past tense.
   - Who: owner OK → **Claude**.
10. **Thin blog posts** (unchanged).
    - Where: 9 of 16 posts have under 400 words of article text:
      - `zero-waste-birthday-gifts`: about 35 words, and it ends in a literal "…"; it reads as broken.
      - `plantable-kites-soaring-high`: 111
      - `sustainable-stationery-for-luxury-resorts-across-the-globe`: 118
      - `international-zero-waste-day`: 230
      - `understanding-sustainable-labels-...`: 287
      - `the-truth-about-sustainable-products-...`: 302
      - `embracing-sustainability-...-2025`: 342
      - `how-small-businesses-can-reduce-their-carbon-footprint`: 359
      - `positive-environmental-news-of-2025`: 368
    - Fix: expand or merge, starting with zero-waste-birthday-gifts.
    - Who: **Claude** drafts, owner approves.
11. **Products with fewer than 3 photos (8)** (unchanged).
    - Where:
      - mandala-book (2)
      - multicolour-laptop-sleeve (2)
      - paddy-toran (2)
      - plantable-kites-set-of-10 (2)
      - seed-rakhi-sunflower (2)
      - seed-rakhi-festive-kit (1)
      - upcycled-cloth-bags-set-of-5 (1)
      - upcycled-cloth-bags-set-of-10 (1)
    - Who: **owner** (photography).
12. **Products with photos below Google Shopping's 800 px minimum (8)** (unchanged).
    - Main photos:
      - mandala-book (690×630)
      - recycled-paper-notebook-set-of-2 (720×1280)
      - seed-rakhi-lady-finger (750×1000)
      - seed-rakhi-pumpkin (707×1000)
    - Extra photos:
      - customised-seed-pencils-50
      - plantable-tricolour-flags-pack-of-30
      - seed-rakhi-evil-eye-band
      - seed-rakhi-spinach-and-bittergourd
      - the second photos of mandala-book, lady-finger and pumpkin
    - Fix: re-shoot or re-export these photos at a larger size.
    - Who: **owner** (photography).

## Low (16)

1. `/favicon.ico` returns 404, and so does `/apple-touch-icon.png` at the site root. Browsers ask for both by default; the declared icons in `/favicons/` all work. Who: Claude.
2. `/thank-you/` is in the sitemap but marked noindex. Who: Claude (sitemap filter in `astro.config.mjs`).
3. Paddy Toran says "ships within 7 days" (schema dispatch time 2 to 7 days) but is marked in stock. The site's rule is that anything over 3 days is made-to-order. Who: owner confirms stock.
4. The homepage says "Three quick calculators"; the Impact Calculator has four. Who: Claude.
5. Answer blocks and FAQs. Who: owner OK → Claude (the no-new-facts rewrites are drafted).
   - 35 of 42 product answer blocks are under 40 words.
   - 15 products have only 1 or 2 FAQs.
6. Three blog share images are too small for social cards. Who: Claude, from existing photos.
   - the Christmas post: 300×168
   - the carbon-footprint post: 295×171
   - the greenwashing post: 500×335
7. `og:image:width/height` tags are missing sitewide. This is known and was left off on purpose (brief item 7). Who: Claude, when the image-size tool is added.
8. Heading levels jump from H1 to H3 on 10 listing pages (home, both gifting pages, all-products, the 6 category pages). Who: Claude.
9. Em dashes, which the brand style doesn't use: 1 on the homepage (the calculator teaser) and 4 on `/impact-calculator/`. Who: Claude.
10. Literal "--" in copy. Who: Claude.
    - the mandala-book line, on its own page and on product cards on 6 pages;
    - the Bulk Gifting blurb on `/shop/`;
    - both gifting enquiry intros;
    - the logo's alt text on every page ("Eco Happy -- Plantable stationery...").
11. Two posts are signed "For Araatrika, Abhishek Menon" while the byline says Jagruti Khabiya Jain: the Christmas post and positive-environmental-news (74). Who: owner says who wrote them.
12. The sitemap has no `lastmod` dates. Who: Claude.
13. There's no IndexNow key file (`/indexnow.txt` 404). Bing Webmaster itself is set up through the Search Console import (7 Oct). Who: Claude (key file).
14. The logo file is 415 KB (1097×1200) but shows at 56 px or smaller. Who: Claude.
15. **First listed today:** Recycled Paper Notebook - Set of 2 has the SKU "100". It shows in its Product schema and in the WhatsApp bulk message "(100)", and looks like a placeholder from the Wix import. Who: owner confirms the SKU.
16. Small leftovers. Who: Claude / owner.
    - The zero-waste post's FAQ still says "Return Gifts page".
    - "4.8 from 157 Google reviews" is dated September 2026, with no re-check schedule.
    - `http://www.ecohappy.in` takes 2 redirects; the https version takes 1.

## Fixed since last report

None. All 79 live pages, both sitemaps, robots.txt, llms.txt and the manifest are byte-identical to the 7 Oct deploy, so nothing could have been fixed or broken since yesterday. The only change on your Mac today is the gitignored `.env` with the Razorpay test keys (11:18 UTC), which doesn't deploy.

## What's healthy

- **Up and fast:** all 79 sitemap pages return 200. The slowest from the cloud was 0.55 s and from the Mac 1.3 s, under parallel load. Nothing is near the 3 s limit.
- **Deploy is current:** GitHub main = your Mac's main = live = `e8bb6eb` (7 Oct 03:49 UTC), with 0 commits waiting to push. A fresh build of GitHub main matches the live site byte for byte: 79/79 pages plus sitemaps, robots.txt, llms.txt and site.webmanifest.
- **Domain and security:**
  - `www.ecohappy.in` → `ecohappy.in` in one 301; http → https works.
  - The HTTPS certificate (Let's Encrypt) is valid until 21 Dec 2026, 71 days away, and renews automatically.
- **Redirects:** all 89 path rules in `public/_redirects` go 301 → a 200 page in one hop. The `/learn/*` wildcard was checked with a real post. No redirect points at a retired product. happypencils.in is still served by Wix, so its 3 host rules wait for its DNS to move.
- **Images and links:**
  - All 190 images, icons, styles and scripts the pages use return 200 (the root favicon is Low 1).
  - Every product photo has alt text; gallery thumbnails are correctly labelled buttons.
  - All 76 internal link targets return 200 with no redirects.
- **SEO basics:** every indexable page has:
  - a title of 30 to 60 characters
  - a description of 120 to 160 characters
  - one H1
  - the correct canonical
  - complete Open Graph and Twitter tags

  There's no accidental noindex. The 4 retired products are noindex, out of the sitemap and have no Buy button.
- **Structured data:**
  - Valid JSON-LD on all 79 pages, with Organization + LocalBusiness on every one.
  - Product schema on all 42 product pages, with price equal to the visible price and the catalogue price, and availability matching the catalogue.
  - Every offer carries the right shipping tier, 2 to 3 days to dispatch, 5 to 7 days in transit, and the no-returns policy.
  - FAQ schema matches the visible FAQs on `/faq/` (13 questions) and on product pages.
  - Article + Breadcrumb schema on all 16 posts.
- **AI search:**
  - robots.txt allows everything.
  - 12 crawlers × 3 pages all got 200 (36/36): GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, Googlebot, bingbot, Applebot-Extended, CCBot and meta-externalagent, each on `/faq/`, the homepage and a product page.
  - llms.txt matches the policy pages and lists no discontinued products.
- **Facts agree everywhere:** shipping tiers, 2 to 3 working days to dispatch, 5 to 7 business days for delivery, no refunds or exchanges except defects, Razorpay, and international orders on request all read the same on the FAQ, Shipping & Returns, the product pages and llms.txt. Also:
  - No "COD" anywhere.
  - "Free shipping" appears only on the ₹1,599 bedsheet, which is correct.
  - Colour pencils aren't offered for sale.
  - "Happy Pencils" appears only in Google-review quotes.
- **Contact details:** every WhatsApp link uses the same number (plus the business short link), and no raw phone digits show in visible text.
- **Impact numbers:** none on any live page without a ledger row. The only Eco Happy number is "8 women", which is in the ledger. The calculators are labelled as estimates with named sources.
- **Checkout code:** works end to end with your Razorpay test keys (Critical 1). Only Netlify config is missing.

## Top 3 actions for today

1. **Owner, about 5 minutes, today: delete the git lock (High 2), then reply "OK" to the no-new-facts fix batch so it can ship in one deploy before the Diwali line goes wrong.**
   - The batch:
     - the Diwali line
     - the homepage "Dispatched in"
     - the FAQ graphite line
     - CPCB → CSE
     - deleting the 2 retired graphics
     - the Contact page cleanup
     - the 2 draft posts
     - the retired-product schema
   - Tomorrow's weekly blog run can carry it if the lock is gone.
2. **Owner, about 10 minutes in Netlify:**
   - Add the Razorpay keys: live keys for Production; test keys only for previews.
   - Turn on Forms → form detection.
   - Let the same single deploy pick both up.
3. **Owner:** make hi@ecohappy.in receive mail, or reply "use contact@happypencils.in for now".

Owner facts still needed:
- Pawfect print time
- Desk Calendar paper
- which products are bought in or assembled
- Paddy Toran stock
- the Diwali order-by date (Fri 23 Oct was suggested; that's 12 days away)
- the notebook SKU
- who "Abhishek Menon" is
- COD
- seed shelf life
- 2027 editions

## Question coverage

No page has changed since 9 Oct, so the statuses in `growth/question-bank.md` still stand: **42 questions · 19 answered · 14 partial · 3 contradicted · 6 unanswered**. This run didn't edit the question bank. Checked by hand against today's live copy:

- **Answered plainly and consistently:** shipping cost, delivery time, shipping abroad, returns, do seed pencils grow, which seeds, how long to sprout, minimum bulk order, logo customisation.
- **Answered, but the answer points at something broken:** "How do I pay?" (checkout is down) and "How do I reach a real person?" (the email bounces).
- **Contradicted:**
  - what the pencils are made of (FAQ vs product page, Medium 2);
  - what the desk calendar is made of (Medium 8);
  - in stock or made to order (Pawfect, High 6).
- **Unanswered:**
  - Owner facts: COD, seed shelf life, 2027 editions.
  - Content gaps: wedding return gifts, plastic-free Children's Day gifts (14 Nov is 34 days away; its publish-by date passed on 3 Oct).
  - Last day to order for delivery before Diwali: needs the order-by date.

## How today's run went

- **Mac:** reachable all run. The Araatrika folder was granted at the start.
  - One call that included a `git status` dropped the link for about a minute. That is the second time `git status` on the synced repo has done this, so git state was read from the refs instead: local main = origin/main = GitHub main = `e8bb6eb`, 0 ahead and 0 behind.
  - `git status -sb` itself was not run.
- **Live copy:** the 79 sitemap pages plus robots.txt, llms.txt, both sitemaps and the manifest were fetched into `$HOME/live/site` on the Mac.
- **`ecohappy_citability_audit.py`** on that copy: 280 findings (107 Medium, 166 Low, 7 Info, no Critical or High), used as evidence. Its 42 "image missing/empty alt" Mediums are false alarms: they are gallery thumbnails inside labelled buttons and duplicate marquee images.
- **`ecohappy_health_check.py --all`:** reported 12 Criticals, but 10 are false alarms.
  - The script still probes `/products/<slug>/` (the shop uses `/shop/<slug>/`) and the pre-17-Sep category URLs, which correctly 301 to the new categories.
  - It also flags `/sale → /shop/?sale=1`, which resolves fine in one hop.
  - Its real findings are create-order 500 (Critical 1) and favicon.ico 404 (Low 1).
  - Updating the script's paths is a small Claude job, after your OK.
- **Cloud cross-check:**
  - A fresh build of a read-only GitHub clone matched the live site byte for byte.
  - Schema, links, images, redirects, bots and DNS were checked against a second live copy.
  - The certificate was read from the Mac, because the cloud's network proxy replaces it.
- **Razorpay (your message today):**
  - Nothing in the repo was edited.
  - The repo's own `create-order` and `verify-payment` functions ran in the cloud copy with your test keys, which were supplied for that run only and not stored there.
  - 4 unpaid Test Mode orders were created: Mandala Book, Seed Pencils set of 4, Plantable Flags pack of 30, and Spinach and Bittergourd Rakhi. They show in Razorpay Dashboard → Test Mode → Orders and involve no money.
