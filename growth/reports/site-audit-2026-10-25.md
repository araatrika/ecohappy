# Site audit: 25 Oct 2026

Run: Sun 25 Oct 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site files were edited, nothing was committed or pushed, and no API keys, passwords or tokens were read or entered. The live site was mirrored outside the synced folder (79 pages, all 200) and checked from the cloud shell. The Mac's shell was available this time, so git status and the citability audit ran.

Note on the checkout probe: the create-order check was run as the task asks. The live function returned 200 and created one more unpaid live-mode order, order_Ts75K2JbqBpd0H (₹299, buyer name "Audit"). Nothing was charged. Please cancel the "Audit" test orders in the Razorpay dashboard. This probe creates a new order every day, so see Low item 8 for the suggested change.

## Summary

The site is up and healthy on availability, checkout, AI-crawler access and redirects. The mail problem is still the Critical item: hi@ecohappy.in has no mail record, so mail to the address on the site will bounce. The fixes for that and for the retired-product redirects are sitting uncommitted on the Mac (9 files), so none of them are live yet. Today's count is 1 Critical, 4 High, 14 Medium and 9 Low. Compared with yesterday, two new Medium problems turned up (a scraped social caption in a blog post and eight page titles over 60 characters), and one new Low (an em dash). Nothing from yesterday's list was confirmed fixed on the live site.

## Critical (1)

1. hi@ecohappy.in cannot receive email. Where: the address appears in mailto links, the footer, Contact, FAQ and structured data across the site. The public MX lookup for ecohappy.in returns no mail server. Fix: either create a mailbox for hi@ecohappy.in (Zoho works, since happypencils.in already uses it) and add its MX and SPF records in Netlify DNS, or approve the switch to contact@happypencils.in. That switch is already made on the Mac but not committed (see High item 1). Who: owner.

## High (4)

1. Local fixes are waiting and not deployed. Where: the Mac repo has 9 uncommitted files and one untracked file. They include the email switch to contact@happypencils.in (site.json, FAQ, Shipping & Returns, Footer), the 301 redirects for retired colour-pencil and 2024 desk-calendar pages, and corrections to the desk calendar and the Diwali hamper and Pawfect calendar entries. The privacy.md page is new and untracked. Live still shows the old state: the email is hi@ecohappy.in and the retired colour-pencil page still returns 200 and shows "Was ₹699". Fix: owner reviews the diff, confirms the email choice and the privacy page, then approves one commit and push under the once-a-day deploy rule. Who: owner, then Claude.
2. Named clients and partner logos are shown without verification. Where: the homepage "Teams we have made gifts for" block, including Reliance, Springer Nature and Sakal, and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/, which says Eco Happy supplied Six Senses Hotels Resorts Spas. Under the brief's rule a named customer may only appear when it can be verified. Fix: owner confirms each is a real past client who may be named, or the names and logos come off the page. Who: owner. Carried from 22 Oct.
3. Product FAQs misstate the shipping charge. Where: 40 product pages, for example /shop/mandala-book/ and /shop/bamboo-toothbrush-set-of-2/, say "Shipping is ₹100 on this product, and free on orders above ₹1,500." The policy and checkout charge ₹150 on orders from ₹1,000 to ₹1,500, so a buyer with a ₹1,200 cart will be surprised. The Shipping & Returns page, the FAQ page and llms.txt state the three tiers correctly. Fix: Claude changes the FAQ line on those 40 pages to the three-tier wording. Who: owner approves, then Claude. Carried from 23 Oct.
4. Retired product still shows a price. Where: /shop/mandala-books-set-with-colour-pencils/ returns 200 and shows "no longer available" next to "Was ₹699". It is noindexed and off the sitemap, but a visitor who finds it still sees a price. The uncommitted redirect in the Mac repo would fix this once deployed. Fix: deploy the redirect (High item 1). Who: owner, then Claude. Carried from 22 Oct.

## Medium (14)

1. The Diwali hamper page shows a raw phone number in visible text. Where: /shop/EcoHappyDiwaliHamper/ contains "+91 94220 62333" in visible text. The standing rule is no raw phone digits in visible text. The uncommitted hamper edit may fix this. Fix: replace it with the existing "Message us on WhatsApp" button. Who: Claude, after the owner's OK to deploy. Carried from 22 Oct.
2. The Diwali hamper page uses a mixed-case address. Where: its canonical tag and its sitemap entry use /shop/EcoHappyDiwaliHamper/, which 301s to /shop/ecohappydiwalihamper/. Fix: lowercase the canonical tag and sitemap entry. Who: Claude, after deploy approval. Carried from 22 Oct.
3. Product FAQs promise a 48-hour window on 43 product pages. Where: the damaged or incorrect-item line, e.g. /shop/bamboo-toothbrush-set-of-2/. The policy page says defects go to customer support with no time limit, and gives 12 hours for missing items only. Fix: owner says whether 48 hours is the real rule; if so, the policy page gets it too. Otherwise Claude removes it from the product pages. Who: owner decides, then Claude. Carried.
4. Paddy Toran dispatch time is longer than policy. Where: /shop/paddy-toran/ says "ships within 7 days". The policy says 2 to 3 working days. Fix: owner confirms the lead time; Claude aligns the copy or adds the exception to the policy page. Who: owner, then Claude. Carried.
5. The pencil construction is described two ways. Where: /faq/ says the pencil has a "seed capsule at one end in place of an eraser", and /shop/seed-pencils-set-of-4-boxes/ says "graphite core, embedded seed capsule". Fix: owner confirms the construction in one sentence; Claude aligns the copy. Who: owner, then Claude. Carried.
6. The desk calendar gives two paper types. Where: /shop/desk-calendar-2026/ says "tree-free agri-waste paper" in one place and "Made from 100% recycled newspaper and cotton pulp" in another. A correction is uncommitted on the Mac (High item 1). Fix: owner confirms the paper; Claude makes the copy and schema match. Who: owner, then Claude. Carried.
7. "Plastic-free" and similar claims without a named material. Where: about 55 product pages use the template line "is a plantable, plastic-free product". Some are bought-in items (the reusable tea infuser and the bamboo toothbrush), where the material is not stated. The paddy toran also says it "stays beautiful for up to 5 years", and the Terms page says "All products are made with sustainability in mind". Fix: owner confirms the material for each product; Claude rewrites each claim to name it and removes unevidenced durability and general sustainability lines. Who: owner, then Claude. Carried.
8. Impact figures on the site have no rows in the Impact Ledger. Where: the homepage ("~2.5 kg CO2e per kg of plastic avoided", "~10g plastic in a typical pen") and the Impact Calculator's results. They are labelled as published third-party factors, so they are not fabricated. But the rule is no number without a ledger row, and growth/impact-ledger.md is still empty. Fix: owner accepts the calculator as a labelled exception, or Claude adds one ledger row per factor with its source. Who: owner decision, then Claude. Carried.
9. Product photos are small or few. Where: the citability audit found 40 image issues, including mandala-book (690×630 and 560×935 photos), recycled-paper-notebook-set-of-2 (three photos under 800 px), seed-rakhi-pumpkin, seed-rakhi-lady-finger and the tricolour flags. About 12 products show fewer than three photos, including mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-sunflower, seed-rakhi-festive-kit and both upcycled cloth bag sets. Fix: owner arranges photography; Claude re-checks sizes afterwards. Who: owner, then Claude. Carried.
10. A scraped social-media caption is in a blog post. Where: /blogs/plantable-kites-soaring-high/ contains "Grateful 🌱✨ Onwards and upwards 2025! #momboss #entreprenuer #media" as visible text. It is also a spelling error in the hashtag and not Eco Happy's own copy. Fix: Claude removes the caption and keeps the article. Who: Claude, after deploy approval. New today.
11. Eight page titles are longer than 60 characters. Where: /blogs/international-zero-waste-day/ (63), /blogs/can-you-trust-the-recycled-claim-on-your-diwali-gift/ (63), /blogs/what-indias-draft-ecomark-rules-mean-for-eco-friendly-paper/ (65), /blogs/what-indias-2026-plastic-rules-mean-for-corporate-gifting/ (61), /shop/seed-rakhi-festive-kit/ (63), /shop/plantable-kites-set-of-10/ (63), /shop/seed-paper-a4-set-of-4/ (61), /shop/seed-rakhi-evil-eye-band/ (61), /shop/furbaby-premium-gift-box/ (63) and /shop/plantable-coasters-30-units/ (61). Fix: Claude shortens each title to 60 characters or fewer. Who: Claude. New today.
12. Two meta descriptions are 117 characters, below the 120 minimum. Where: /shop/EcoHappyDiwaliHamper/ and /shop/for-artists/. Fix: Claude lengthens them. Who: Claude. Carried.
13. Organisation price range is wrong on every page. Where: the Organization schema on all 79 pages says priceRange "₹99–₹2,999". Individual product prices are correct, but the range does not match the catalogue. Fix: Claude sets the range to the real catalogue range. Who: Claude. Carried.
14. Enquiry forms and the orders form are not confirmed as registered. Where: the hidden forms are in the HTML on all pages, but the Netlify dashboard cannot be read from here. Fix: open Netlify, then Forms, confirm all five are listed, and send one test enquiry. Who: owner. Carried.

Also still open at Medium, carried and not re-measured today: two buyer questions have no answer on the live site (the last order date for Diwali delivery, with Diwali on 8 Nov, and whether cash on delivery is available). Fix: owner gives both answers, then Claude adds them to /faq/ and /gifting/seasonal/. Who: owner, then Claude.

## Low (9)

1. "Happy Pencils" appears in the Organization alternateName on every page and as a visible label on /customisation/ ("4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)"). Who: owner decides the name, then Claude.
2. Strike-through "Was ₹X" prices appear on 18 pages. Owner must confirm each "Was" price is a real recent price, since invented discounts breach consumer rules. Who: owner. Carried.
3. An em dash remains on /impact-calculator/. Who: Claude. New today.
4. The retired colour-pencil addresses redirect to /shop/for-artists/, a category page, rather than a specific product. The uncommitted redirect would send them to /shop/mandala-book/ instead. Who: owner confirms the landing page.
5. Short product answers (35 to 39 words against a 40 target) and some single-FAQ product pages. These are carried and were not re-scored in detail today. Who: Claude drafts, owner approves.
6. Some older copy still has Wix-era phrases such as "make a conscious choice" and "eco-conscious" on a few product pages. Who: Claude.
7. /admin/ loads publicly. It is set to noindex, and sign-in is not configured yet, so the page does nothing useful for now. Who: owner confirms this is intended until Netlify Identity is set up.
8. The daily checkout probe leaves an unpaid live-mode order each day. Suggestion: owner cancels the "Audit" orders in Razorpay, and the probe is changed to send an invalid body and expect a 400, so it stops creating orders. Who: owner cancels, Claude changes the probe.
9. The IndexNow key file and the Shipping & Returns metadata are carried from yesterday and were not re-checked today. Who: Claude.

## Fixed since last report

Nothing confirmed on the live site. On the Mac, the uncommitted changes listed in High item 1 are fixes in progress (email switch, retired-product redirects, desk calendar, Diwali hamper entry, Pawfect calendar, FAQ wording). They are not live.

## What's healthy

Availability: all 79 sitemap URLs return 200, each under 3 seconds from the cloud check. The sitemap index, robots.txt and llms.txt all return 200. The branded 404 page shows for a missing URL. Redirects: https://www.ecohappy.in goes to the apex in one 301 hop, and the old mixed-case hamper address resolves in one hop.

Checkout: the Razorpay script returns 200. create-order returns an order and the public key for a valid body. verify-payment rejects a bad signature with 400.

AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows all of them.

Structured data: all product pages carry Product schema with offers, shipping details and a return policy. The schema price matches the visible price on the pages checked, and FAQ questions match the visible FAQs. The WhatsApp number is the same across every wa.me link on the site.

Titles on the other pages are within 30 to 60 characters, and descriptions are within range except the two in Medium item 12. Every page has one H1, a canonical link and Open Graph and Twitter tags. No live page is noindexed apart from the deliberately private ones.

Shipping tiers, dispatch and delivery times, and the no-refund policy agree across Shipping & Returns, the FAQ, Terms and llms.txt. The only exception is the product-page wording in High item 3.

Diwali hamper and retired-product pages: the hamper's visible phone number is the only raw-digit exception; no other visible phone numbers appear.

## Not run or only partly run

The health-check script was not run: its payment paths were already known to be out of date (noted yesterday). The citability audit was run on the Mac against the live mirror. Its two High findings (no robots.txt and no sitemap index in the build folder) are an artifact of the mirror, because those files were not copied into it, and the live files return 200. The Netlify dashboard (deploy log and form registration) cannot be read from here. The TLS certificate could not be checked from the cloud shell, because the sandbox's proxy presents its own certificate; check the padlock in a browser or Netlify's domain page.

## Top 3 actions for today

1. Owner: decide the mail address. Either create the mailbox for hi@ecohappy.in with MX and SPF in Netlify DNS, or approve the switch to contact@happypencils.in that is already on the Mac, then approve one commit and push. (Critical)
2. Owner: confirm or remove the Six Senses mention and the homepage partner logos. (High)
3. Owner: approve the three-tier shipping wording for the 40 product FAQs, and say whether the 48-hour damaged-item line is real, so Claude can make both changes in the next batch. (High)
