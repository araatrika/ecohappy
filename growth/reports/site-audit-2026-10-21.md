# Site audit: 21 Oct 2026

Run: Wed 21 Oct 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, no site files were edited, nothing was committed or pushed. No API keys, passwords or tokens were read or entered. The live site was mirrored into scratch folders outside the synced Documents folder.

Note on the checkout probe: the create-order check sent the valid test body from the task. The live function returned 200 and created one more unpaid live-mode order, order_TqOlUECmqqa5Ch (₹299, buyer name "Audit"). Nothing was charged. Please cancel the "Audit" test orders in the Razorpay dashboard (see Low item 6).

Note on the health script: ecohappy_health_check.py was not run today, because yesterday's report showed it still raises false Criticals from old paths. The same checks were done by hand (see Checks passed). The citability script was run against a mirror of the live site; its High items on the Diwali hamper page and its missing robots.txt and sitemap items are artefacts of the mirror (the live page has its title, canonical, H1 and Product schema, and robots.txt and the sitemap are live). Its Medium and Low items are real and are listed below.

## Summary

The site is up, fast and correct on the main checks, and the live site now matches GitHub main (10e32d5). Yesterday's three waiting commits are live, including the alt text fix, the Diwali hamper page and the Ecomark blog post, and checkout now opens a Razorpay order. Today's count is 1 Critical, 2 High, 8 Medium groups and 6 Low groups. The Critical is still the missing mail record for the published address (hi@ecohappy.in). New since yesterday: the Diwali hamper page shows the raw WhatsApp number as text, and the audit flagged the unverified named-client claims more clearly.

## Critical (1)

1. **hi@ecohappy.in cannot receive email.** Where: the address appears 246 times across the live site (mailto links, footer, Contact, FAQ and structured data). The public MX lookup for ecohappy.in returns no mail server; only the nameserver and the Google verification record exist. Fix: create a mailbox (Zoho works, as happypencils.in already uses it) and add its MX and SPF records in Netlify DNS. Stopgap: tell Claude to switch the published address to contact@happypencils.in. Who: owner.

## High (2)

1. **Cannot confirm that the order and enquiry forms are registered with Netlify.** Where: the source (src/layouts/BaseLayout.astro line 131 and EnquiryForm.astro) has data-netlify="true" on the hidden "orders" form and on the four enquiry forms (enquiry-contact, enquiry-customisation, enquiry-gifting-corporate, enquiry-gifting-seasonal). The live HTML on every page shows those form tags without the data-netlify attribute, which Netlify may strip once it registers a form. The audit cannot see the Netlify dashboard. If the forms are not registered, enquiries and paid-order delivery details are not being saved. Fix: open Netlify, then Forms, and confirm all five names are listed. Submit one test enquiry through the Contact form and check that it arrives. Who: owner (dashboard check), then Claude if any form is missing.

2. **Named clients and partner logos shown without verification.** Where: /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/ says Eco Happy has supplied Six Senses Hotels Resorts Spas, including Six Senses Zighy Bay, Con Dao and Krabey Island. The homepage block "Teams we have made gifts for" shows 15 real organisations' logos, including Reliance Industries, Lulu Mall, Springer Nature, Savitribai Phule Pune University, Sakal Times and Four Points by Sheraton. The repo's partners.json already marks display permission as unconfirmed for all of them. Under the brief's rule, a named customer appears only when it can be verified. Fix: the owner confirms each one is a real past client and that it may be named, or the names and logos come off the page. Who: owner.

## Medium (8 groups)

1. **Paddy Toran says it ships in 7 working days.** Where: /shop/paddy-toran/ (the product text and the FAQ). Site-wide, Shipping & Returns and the FAQ say 2 to 3 working days. The policy page does allow for "product availability", so this is not a hard contradiction, but a buyer comparing the two will see a gap. Fix: the owner confirms the lead time for the toran; Claude adds it to the policy page or aligns the product copy. Who: owner, then Claude.

2. **The raw WhatsApp number is visible as text on the Diwali hamper page.** Where: /shop/EcoHappyDiwaliHamper/ reads "Message us on WhatsApp at +91 94220 62333". The standing rule is no raw phone digits in visible text. Fix: replace it with a "Message us on WhatsApp" button (the wa.me link already exists on the page). Who: Claude, after the owner's OK to deploy.

3. **Seed pencil construction wording is not yet aligned.** Where: /shop/seed-pencils-set-of-4-boxes/ says "graphite core" (spec table, body and FAQ), and the Children's Day guide says "standard graphite core". The FAQ and homepage describe the seed capsule at one end "in place of an eraser" and do not mention the core. The question bank tracks this as CONTRADICTED. Fix: the owner confirms the core in one sentence; Claude aligns the copy. Who: owner, then Claude.

4. **Impact numbers outside the Impact Ledger.** Where: homepage ("~2.5 kg CO2e per kg of plastic avoided", "~10g plastic in a typical pen", "45% less CO2e from recycled vs virgin") and /impact-calculator/ (its results and assumptions). These are published third-party factors, not Eco Happy results, but the OS rule says no number appears unless it has a row in growth/impact-ledger.md, and the ledger is still empty. This is a judgement call on severity. Fix: the owner either accepts the calculator as a labelled exception, or Claude adds a row per factor with its source. Who: owner decision, then Claude.

5. **Uncommitted edit to the Diwali hamper on the Mac.** Where: files/package/astro/src/content/products/ecohappydiwalihamper.md (7 lines added, 2 removed, not in git, not live). Fix: the owner reviews the change and either commits it (and pushes once) or discards it. Who: owner.

6. **Product photos below Google Shopping's 800 px minimum.** 16 image files are under 800 px on the shortest side, including mandala-book-1 (690 × 630), recycled-paper-notebook-set-of-2 (720 × 1280 and 720 × 720) and the seed rakhi and tricolour flag photos. Several products also have fewer than three photos (mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10). Who: owner (photography), then Claude re-checks.

7. **Short product answers and FAQs.** Where: the citability script flags product answer blocks of 15 to 37 words (target 40 to 60) on about a dozen products, including upcycled-patchwork-fabric (15 words) and upcycled-bedsheet (24 words), and several products with one FAQ (target 3 to 5). Fix: Claude drafts the answers and FAQs from the product files; the owner approves. Who: Claude drafts, owner approves.

8. **Green claims without a named material or number.** Where: the blog posts "How small businesses can reduce their carbon footprint", "The truth about sustainable products", "Understanding sustainable labels" and "What are sustainable gifts" (each has one to seven sentences), plus the Terms line "All products are made with sustainability in mind". Also, about 40 product pages use the same meta description template ("…is a plantable, plastic-free product from Eco Happy's Pune workshop. Use it as intended…"), which is generic and repeated. Fix: name the material or measured fact, or soften the sentence; Claude rewrites the meta descriptions to be specific to each product. Who: owner (wording and the Terms policy), then Claude.

## Low (6 groups)

1. **"Was" strike-through prices.** More than 40 products show "Was ₹X, now ₹Y". Please confirm that each "Was" price is a real price the product recently sold at, because discounts that are not real are a dark pattern under the consumer rules. Who: owner.

2. **Images and headings.** The Open Graph image has no width, height or alt text on most pages. Ten pages skip from H1 straight to H3 (home, both gifting pages, /shop/all-products/, and six shop category pages). The logo PNG is 405 KB and nine images are over 400 KB. Who: Claude.

3. **IndexNow key file is missing.** /indexnow.txt returns 404, so Bing (which feeds ChatGPT search) cannot take instant URL updates. Who: Claude (creates the key file).

4. **Two pages have short meta descriptions.** /shop/for-artists/ and /shop/EcoHappyDiwaliHamper/ are both 117 characters (target 120 to 160). Who: Claude drafts, owner approves.

5. **Old brand name in visible text.** The Customisation page's Google review lines say "Happy Pencils" (the Google Business Profile still has that name). Old colour-pencil links land on /shop/for-artists/, which honestly says those pencils are no longer sold. Also, http://www.ecohappy.in takes two hops (first to https, then to the apex). Who: owner (name and destination decisions), Claude (hop fix).

6. **Test orders and schema details.** Each run's create-order probe leaves an unpaid live-mode order, including today's order_TqOlUECmqqa5Ch. Suggestion: the owner cancels the "Audit" orders, and the probe is changed to send an invalid body (expecting 400) so it stops creating orders. The Organization schema priceRange says ₹99–₹2,999, but the live product prices run from ₹75 to ₹1,600. The Diwali hamper's URL uses mixed case (/shop/EcoHappyDiwaliHamper/), which is harmless but unusual. Who: owner (cancel orders), Claude (probe, priceRange, and the URL later with a redirect).

## Fixed since last report

- The live site now matches GitHub main 10e32d5. Yesterday's waiting commits are live: the product thumbnail alt text (no missing-alt items remain on the checked pages), the Diwali hamper page with its SEO title, and the Ecomark blog post.
- Whole-rupee prices are live on every page; no page shows paise any more.
- Checkout is now live: create-order returns an order and public key for a valid body, and verify-payment rejects a bad signature with 400. Yesterday's "Payments are not configured" message is gone.
- The homepage meta description is now 147 characters (it was 108).
- The Mac has no unpushed commits and no stale git lock file. The only local change is the uncommitted hamper edit (Medium item 5).

## What's healthy

- Availability: all 79 sitemap pages return 200, the slowest in 0.7 seconds from the check server. The sitemap index, robots.txt and llms.txt return 200, and a missing URL shows the branded 404 page.
- Redirects: all 95 rules were tested. 90 reach a 200 in one hop or none. The other 5 looked like 404s only because the test path "sample" does not exist on the destination, and the redirect itself works. The legacy happypencils.in hosts are not yet pointed at Netlify, as the plan intends.
- HTTPS: the Let's Encrypt certificate runs to 21 Dec 2026 (about 61 days), so no renewal is due inside the 14-day window.
- Checkout: the Razorpay script returns 200, create-order works, and verify-payment rejects bad signatures.
- AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot, and robots.txt allows all of them.
- Structured data: all 43 product pages have Product schema with a price that matches the visible "Now" price (0 mismatches), availability, shippingDetails and a return policy. Every page has Organization or LocalBusiness schema, and FAQPage schema matches the visible FAQ on /faq/ and the product pages.
- Shipping facts: the tiers (₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500) agree across all 43 product pages, the FAQ, the Shipping & Returns page and llms.txt. Dispatch and delivery times agree apart from Paddy Toran (Medium item 1).
- SEO basics: all 79 pages have one H1, a canonical link and Open Graph and Twitter tags. Every title is within 30 to 60 characters. No page is set to noindex, and no retired colour-pencil product is in the sitemap.
- Contact and identity: the WhatsApp number is the same in every wa.me, tel: and structured-data link. The GSTIN 27BSBPK1519C1Z8 now shows on the FAQ and footer; the owner should confirm it is the right number, since yesterday's brief listed it as pending.
- Copy hygiene: no em dashes in visible text, no "Happy Pencils" in headings or meta, and no secret keys found in the HTML.
- Icons and images: favicon, apple-touch icon, web manifest, the default Open Graph image and the homepage hero all return 200. All 178 image URLs on the checked pages return 200.

## Not run or partly run today

- Question coverage (growth/question-bank.md) was not fully re-scored. Spot checks showed the statuses from 19 Oct still hold: the seed pencil core is still inconsistent, nothing answers the cash-on-delivery question, and nothing answers the last order date for Diwali.
- The Netlify dashboard (deploy log and form registration) cannot be read from here, so High item 1 needs the owner to check.
- ecohappy_health_check.py was not run (see the note at the top).

## Top 3 actions for today

1. Owner: create the mailbox for hi@ecohappy.in and add its MX and SPF records in Netlify DNS, or tell Claude to switch the published address to contact@happypencils.in. (Critical)
2. Owner: open Netlify, then Forms, and confirm the orders and four enquiry forms are listed; then send one test enquiry through the Contact form. (High)
3. Owner: confirm or remove the Six Senses mention and the 15 partner logos on the homepage. (High)
