# Site audit: 23 Oct 2026

Run: Fri 23 Oct 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site files were edited, nothing was committed or pushed, and no API keys, passwords or tokens were read or entered. The live site was mirrored outside the synced folder (79 pages, all 200) and checked from the cloud shell. The Mac's own shell was still starting up during the run, so the local checks (git status, the two audit scripts, the Netlify dashboard) were run partly, or not at all. See "Not run" at the end.

Note on the checkout probe: the create-order check was run as the task asks. The live function returned 200 and created one more unpaid live-mode order, order_TrFrZTMSszPklg (₹299, buyer name "Audit"). Nothing was charged. Please cancel the "Audit" test orders in the Razorpay dashboard (see Low item 9).

## Summary

The site is up, the core pages load, checkout works and the AI crawlers are allowed. The mail problem is still the big one: hi@ecohappy.in has no mail record, so mail sent to the address on the site will bounce. Today's count is 1 Critical, 2 High, 12 Medium and 9 Low. Nothing I could confirm was fixed since yesterday's report. Two new problems came up on closer reading: the shipping line in the product FAQs leaves out the ₹150 tier on 40 product pages, and 43 product pages promise a 48-hour window for damaged items that the policy page does not mention.

## Critical (1)

1. hi@ecohappy.in cannot receive email. Where: the address appears in mailto links, the footer, Contact, FAQ and structured data across the site. The public MX lookup for ecohappy.in returns no mail server, and no mail record is set for the domain. Fix: create a mailbox (Zoho works, since happypencils.in already uses it) and add its MX and SPF records in Netlify DNS. If you would rather not set that up yet, tell Claude to switch the published address to contact@happypencils.in as a stopgap. Who: owner.

## High (2)

1. Named clients and partner logos are shown without verification. Where: the homepage "Teams we have made gifts for" block (46 logo references on the home page), including Reliance, Springer Nature and Sakal, and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/, which says Eco Happy supplied Six Senses Hotels Resorts Spas. Under the brief's rule a named customer may only appear when it can be verified. Fix: you confirm each is a real past client who may be named, or the names and logos come off the page. Who: owner. Carried from 22 Oct.

2. Product FAQs misstate the shipping charge. Where: 40 product pages, for example /shop/mandala-book/ and /shop/bamboo-toothbrush-set-of-2/, say "Shipping is ₹100 on this product, and free on orders above ₹1,500." The policy (and the checkout) charge ₹150 on orders from ₹1,000 to ₹1,500, so a buyer with a ₹1,200 cart will be surprised. The Shipping & Returns page, the FAQ page and llms.txt all state the three tiers correctly. Fix: Claude changes the FAQ line on those 40 pages to the three-tier wording. Who: owner approves, then Claude. Yesterday's report marked product-page shipping as healthy; that was too generous.

## Medium (12)

1. Product FAQs promise a 48-hour window on 43 product pages. Where: the damaged/incorrect-item line, e.g. /shop/bamboo-toothbrush-set-of-2/. The policy page says defects go to customer support with no time limit, and gives 12 hours for missing items only. Fix: owner says whether 48 hours is the real rule; if so, the policy page gets it too. Otherwise Claude removes it from the product pages. Who: owner decides, then Claude.

2. A raw phone number is visible in text on the Diwali hamper page. Where: /shop/EcoHappyDiwaliHamper/ reads "Message us on WhatsApp at +91 94220 62333". The standing rule is no raw phone digits in visible text. Fix: replace it with the existing "Message us on WhatsApp" button. Who: Claude, after the owner's OK to deploy. Carried from 22 Oct.

3. The Diwali hamper page uses a mixed-case address that redirects. Where: its canonical tag and its sitemap entry use /shop/EcoHappyDiwaliHamper/, which returns 301 to /shop/ecohappydiwalihamper/. Fix: make the canonical tag and sitemap entry lowercase. Who: Claude, after the owner's OK to deploy. Carried from 22 Oct.

4. A retired colour-pencil product is still live and shows a price. Where: /shop/mandala-books-set-with-colour-pencils/ returns 200. It says "no longer available" but still shows "Was ₹699 Now ₹419". It is noindexed and not in the sitemap, so search engines are not sending people there, but a visitor who finds it can still see a price. Fix: 301 it to a live replacement, or show a 410 page with no price. Who: owner names the replacement, then Claude. Carried from 22 Oct.

5. Paddy Toran dispatch time is longer than the policy. Where: /shop/paddy-toran/ says "ships within 7 days" and "usually dispatched within 7 working days", while the policy says 2 to 3 working days. Fix: owner confirms the toran's lead time; Claude aligns the copy or adds the exception to the policy page. Who: owner, then Claude. Carried.

6. The pencil material is described two different ways. Where: /faq/ says the pencil has a "seed capsule at one end in place of an eraser", and /shop/seed-pencils-set-of-4-boxes/ says "graphite core, embedded seed capsule". The question bank marks this CONTRADICTED. Fix: owner confirms the construction in one sentence; Claude aligns the copy. Who: owner, then Claude. Carried.

7. The desk calendar gives two paper types on one page. Where: /shop/desk-calendar-2026/ says "tree-free agri-waste paper" in the description and "Made from 100% recycled newspaper and cotton pulp" in the body. Fix: owner states the paper; Claude fixes the page and the Product schema description. Who: owner, then Claude. Carried.

8. "Plastic-free", "plantable" and similar claims appear without material or evidence. Where: about 55 product pages use the template line "is a plantable, plastic-free product" or "plastic-free product". Some are bought-in items (the reusable tea infuser and the bamboo toothbrush), where the material is not stated on the page. The paddy toran also says it "stays beautiful for up to 5 years", and the Terms page says "All products are made with sustainability in mind". The brief's rule is that each environmental claim names the material or a measured fact. I have set this at Medium because the template is easy to fix, but it is the item most likely to matter if challenged. Fix: owner confirms the material for each product (or the bought-in ones); Claude rewrites each claim to name the material and removes the durability and general "sustainability" lines unless they are evidenced. Who: owner, then Claude.

9. Impact figures on the site have no rows in the Impact Ledger. Where: the homepage ("~2.5 kg CO2e per kg of plastic avoided", "~10g plastic in a typical pen") and the Impact Calculator's results and examples (for example "5 kg plastic avoided, 12.5 kg CO2e avoided"). These come from published third-party factors and are labelled as such, so they are not fabricated. But the OS rule says no number appears without a ledger row, and the ledger is still empty. Fix: owner accepts the calculator as a labelled exception, or Claude adds one ledger row per factor with its source. Who: owner decision, then Claude. Carried.

10. Product photos are small or few. Where: 18 product image files have a shortest side under 800 px (for example mandala-book-1, recycled-paper-notebook-set-of-2, seed-rakhi-evil-eye-band, and the tricolour flags), and about 12 products show fewer than three photos (customised-seed-pencils-50, mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-sunflower, seed-rakhi-festive-kit, sunshine-hamper-2026, sunshine-planner-2026, upcycled-cloth-bags-set-of-5 and set-of-10). Fix: owner arranges photography; Claude re-checks sizes afterwards. Who: owner, then Claude. Carried.

11. A scraped social-media caption is in the body of a blog post. Where: /blogs/plantable-kites-soaring-high/ includes "Grateful 🌱✨ Onwards and upwards 2025! #momboss #entreprenuer #media ..." as visible text, with a spelling error in the hashtag. Fix: Claude removes the caption and keeps the article. Who: Claude. New today.

12. Organization price range is wrong. Where: the Organization schema on every page says priceRange "₹99–₹2,999". The live products run from ₹75 to ₹1,599. The individual product prices in the Product schema are correct. Fix: Claude sets the range to match the real catalogue. Who: Claude. Carried.

13. Enquiry forms and the orders form are not proven to be registered. Where: the hidden forms are in the HTML on all pages (the orders form on 79 pages; the four enquiry forms on Contact, Customisation and both gifting pages). The Netlify dashboard cannot be read from here. Fix: open Netlify, then Forms, confirm all five are listed, and send one test enquiry through the Contact form. Who: owner. Carried.

14. Two buyer questions are still unanswered on the live site. The first is the last day to order for Diwali delivery (Diwali is 8 Nov, about two weeks away; no page gives an order-by date). The second is whether cash on delivery is available (no page answers it). Fix: owner gives the order-by date and the COD answer; Claude adds them to /faq/ and /gifting/seasonal/. Who: owner, then Claude. Carried.

## Low (9)

1. "Happy Pencils" appears as visible text on /customisation/, in the Google review labels ("4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)"). The Google Business Profile still carries the old name, so this matches the listing for now. Who: owner (decide the name), then Claude.

2. Strike-through "Was ₹X" prices appear on 18 pages. Please confirm each "Was" price is a real price the product recently sold at, since invented discounts breach consumer rules. Who: owner. Carried.

3. Two meta descriptions are 117 characters, just under the 120 minimum: /shop/for-artists/ and /shop/EcoHappyDiwaliHamper/. Who: Claude.

4. The IndexNow key file is missing. /indexnow.txt returns 404, so Bing (which feeds some AI search) cannot take instant URL updates. Who: Claude creates the key file.

5. Plain http://www.ecohappy.in takes two redirects (to https://www, then to the apex). The https www address goes to the apex in one hop. Who: Claude adjusts the redirect rule.

6. Retired colour-pencil addresses redirect to /shop/for-artists/, a category page, rather than a specific product. The category page honestly says those pencils are no longer sold. Who: owner decides whether that is the right landing place.

7. Short product answers and thin guides are carried from 22 Oct and were not re-measured today. Who: Claude drafts, owner approves.

8. /admin/ loads publicly. It is set to noindex, and no sign-in is configured yet (Netlify Identity is still pending), so the page is a sign-in screen that does nothing useful. Confirm this is intended once sign-in is set up. Who: owner, then Claude.

9. Test orders from the daily probe. Each run of the create-order check leaves an unpaid live-mode order, including today's order_TrFrZTMSszPklg. Suggestion: owner cancels the "Audit" orders in Razorpay, and the probe is changed to send an invalid body (expecting 400) so it stops creating orders. Who: owner (cancel), Claude (probe). Carried from 22 Oct.

## Fixed since last report

Nothing I could confirm from outside. The live site still does not include the Diwali hamper canonical or the raw phone number fix from the 22 Oct list, and the retired colour-pencil page is still live. The local repo's last recorded state (from the .git refs) matches origin/main at 10e32d5, so nothing is waiting to push. Whether the uncommitted hamper edit from 22 Oct is still on the Mac could not be checked today.

## What's healthy

Availability: all 79 sitemap URLs return 200, and the sitemap index, robots.txt and llms.txt all return 200. The slowest page took under 1 second from the cloud check. The branded 404 page shows for a missing URL. Redirects: https://www.ecohappy.in goes to the apex in one 301 hop. The old mixed-case hamper address resolves in one hop. Every redirect target in public/_redirects exists on the live site, and every internal link on the 79 pages resolves.

Checkout: the Razorpay script returns 200. create-order returns an order and the public key for a valid body. verify-payment rejects a bad signature with 400. The payment success, failed and thank-you pages are noindexed and off the sitemap.

AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot, and robots.txt allows all of them.

Structured data: all product pages carry Product schema with availability and offers. The schema price matches the "Now" price on every product page I checked, and the FAQ questions match the visible FAQs. The WhatsApp number is the same on all 79 pages (the wa.me links), and the email on the site is hi@ecohappy.in everywhere.

Titles are 30 to 60 characters, every page has one H1, a canonical link and Open Graph and Twitter tags, and no live page is set to noindex apart from the deliberately private pages. Every image referenced on the site returns 200, the logo and favicon load, and the default Open Graph image is present. No "—" dashes appear in visible text.

Shipping tiers (₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500), the dispatch and delivery times, and the no-refund policy agree across Shipping & Returns, the FAQ, Terms and llms.txt. The only exception is the product-page wording in High item 2.

Impact: the Impact Calculator's numbers are labelled as published third-party factors, and the About page no longer carries the old unverified impact figures.

## Not run or only partly run

The Mac's shell was still starting up during this run, so the local git status, the citability and health audit scripts, and the uncommitted-edit check could not run. The health script's old payment paths are also still wrong, as yesterday's report noted, so its results should not be trusted yet. The Netlify dashboard (deploy log and form registration) cannot be read from here. The TLS certificate could not be checked from the cloud shell, because the shell's proxy presents its own certificate; check the padlock in a browser or Netlify's domain page. The question bank was checked against the live pages for the items listed above, not re-scored in full.

## Top 3 actions for today

1. Owner: create the mailbox for hi@ecohappy.in and add its MX and SPF records in Netlify DNS, or tell Claude to switch the published address to contact@happypencils.in for now. (Critical)

2. Owner: confirm or remove the Six Senses mention and the partner logos on the homepage. (High)

3. Owner: approve the three-tier shipping wording for the 40 product FAQs, so Claude can make that change in the next batch. (High)
