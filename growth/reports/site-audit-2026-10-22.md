# Site audit: 22 Oct 2026

Run: Thu 22 Oct 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed, no site files were edited, nothing was committed or pushed. No API keys, passwords or tokens were read or entered. The live site was mirrored into scratch folders outside the synced Documents folder (79 pages, all 200). The citability script was run against that mirror; its results were checked by hand against the live pages.

Note on the checkout probe: the create-order check sent the valid test body from the task. The live function returned 200 and created one more unpaid live-mode order, order_TqozptFrJeHkOj (₹299, buyer name "Audit"). Nothing was charged. Please cancel the "Audit" test orders in the Razorpay dashboard (see Low item 2).

Note on the health script: ecohappy_health_check.py still reports 12 Criticals, but they come from its old /api/ payment paths (the real functions are under /.netlify/functions/, and those answer correctly). The script's own contact and redirect results are not reliable either. The checks were done by hand instead. The script needs its payment paths updated before it is trusted again.

## Summary

The site is up, fast and correct on the core checks: every page loads, checkout works, the AI crawlers are allowed, and the live site still matches GitHub main (10e32d5). Today's count is 1 Critical, 1 High, 10 Medium groups and 9 Low groups. The Critical is still the missing mail record for the published address (hi@ecohappy.in). Compared with yesterday, the forms now look registered with Netlify (the detection markers are gone from all pages), and two new problems were found: the Diwali hamper page's canonical link and sitemap entry use a mixed-case address that redirects, and the retired colour-pencil page still shows a price.

## Critical (1)

1. **hi@ecohappy.in cannot receive email.** Where: the address appears on the live site in mailto links, the footer, Contact, FAQ and structured data (3 times on the homepage alone). The public MX lookup for ecohappy.in returns no mail server. Fix: create a mailbox (Zoho works, as happypencils.in already uses it) and add its MX and SPF records in Netlify DNS. Stopgap: tell Claude to switch the published address to contact@happypencils.in. Who: owner.

## High (1)

1. **Named clients and partner logos shown without verification.** Where: the homepage block "Teams we have made gifts for" shows partner logos including Reliance, Springer Nature and Sakal; /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/ says Eco Happy has supplied Six Senses Hotels Resorts Spas, including Six Senses Zighy Bay, Con Dao and Krabey Island. The repo's partners.json still marks display permission as unconfirmed for all of them. Under the brief's rule, a named customer appears only when it can be verified. Fix: the owner confirms each one is a real past client and may be named, or the names and logos come off the page. Who: owner.

## Medium (10 groups)

1. **Diwali hamper canonical link and sitemap entry point at a redirecting address.** Where: /shop/EcoHappyDiwaliHamper/ (mixed case). Its canonical tag and its sitemap entry both use the mixed-case address, which returns a 301 to /shop/ecohappydiwalihamper/. The lowercase page itself works (200). Fix: make the canonical tag and sitemap entry use the lowercase address (or rename the slug to lowercase and keep the old address as a redirect). Who: Claude, after the owner's OK to deploy.

2. **Raw WhatsApp number visible as text on the Diwali hamper page.** Where: /shop/EcoHappyDiwaliHamper/ reads "Message us on WhatsApp at" followed by the full number. The standing rule is no raw phone digits in visible text. Fix: replace it with a "Message us on WhatsApp" button (the wa.me link already exists on the page). Who: Claude, after the owner's OK to deploy.

3. **Retired colour-pencil product page is still live and shows a price.** Where: /shop/mandala-books-set-with-colour-pencils/ returns 200 (noindex, and not in the sitemap). It says "This product is no longer available" but still shows "Was ₹699 Now ₹419". The checkout form on the page is hidden and no buy button is shown, so it cannot be bought from here. Fix: redirect it (301) to a live replacement, or show a 410 page with no price. The owner also needs to name a replacement (config TOP_PRODUCTS still lists this product). Who: owner (replacement), then Claude.

4. **Paddy Toran says it ships in 7 working days.** Where: /shop/paddy-toran/ (product text and FAQ). Site-wide, Shipping & Returns and the FAQ say 2 to 3 working days. The policy page allows for product availability, so this is not a hard contradiction, but a buyer comparing the two will see a gap. Fix: the owner confirms the toran's lead time; Claude adds it to the policy page or aligns the product copy. Who: owner, then Claude.

5. **Seed pencil construction wording is not aligned.** Where: /shop/seed-pencils-set-of-4-boxes/ says "graphite core" (spec table, body and FAQ), and the Children's Day guide says "standard graphite core". The FAQ and homepage describe the seed capsule at one end "in place of an eraser" and do not mention the core. The question bank tracks this as CONTRADICTED. Fix: the owner confirms the core in one sentence; Claude aligns the copy. Who: owner, then Claude.

6. **Impact numbers outside the Impact Ledger.** Where: homepage ("~2.5 kg CO2e per kg of plastic avoided", "~10g plastic in a typical pen", "45% less CO2e from recycled vs virgin") and /impact-calculator/ (its results and assumptions). These are published third-party factors with sources, not Eco Happy results, but the OS rule says no number appears unless it has a row in growth/impact-ledger.md, and the ledger is still empty. Severity is kept at Medium because the factors are sourced and labelled. Fix: the owner accepts the calculator as a labelled exception, or Claude adds a ledger row per factor with its source. Who: owner decision, then Claude.

7. **Green claims without a named material or number.** Where: the blog posts "How small businesses can reduce their carbon footprint", "The truth about sustainable products" and "Understanding sustainable labels" (each has two or more sentences of general claims), plus the Terms line "All products are made with sustainability in mind". Fix: name the material or measured fact, or soften the sentence. Who: owner (wording and the Terms policy), then Claude.

8. **Product photos below Google Shopping's 800 px minimum, and products with fewer than three photos.** Where: about 16 image files are under 800 px on the shortest side, including mandala-book-1 (690 × 630), recycled-paper-notebook-set-of-2 (720 × 1280 and 720 × 720), and several seed rakhi and tricolour flag photos. Products with only one or two photos include mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-festive-kit, seed-rakhi-sunflower, upcycled-cloth-bags-set-of-5 and set-of-10, and the Diwali hamper. Fix: the owner arranges photography; Claude re-checks sizes afterwards. Who: owner, then Claude.

9. **Enquiry forms probably registered, but not yet proven.** Where: the detection markers (data-netlify) are gone from all 79 live pages, which is what Netlify does once it registers a form, so this is an improvement on yesterday. The Netlify dashboard cannot be read from here. Fix: open Netlify, then Forms, and confirm the orders form and the four enquiry forms (enquiry-contact, enquiry-customisation, enquiry-gifting-corporate, enquiry-gifting-seasonal) are listed. Then send one test enquiry through the Contact form and check it arrives. Who: owner.

10. **Uncommitted edit to the Diwali hamper on the Mac.** Where: files/package/astro/src/content/products/ecohappydiwalihamper.md (7 lines added, 2 removed, not in git, not live). It adds related products, fixes the product name's stray space and moves dateModified to 18 Oct. Fix: the owner reviews the change; Claude commits it with the fixes in item 1 and 2, and the owner pushes once. Who: owner, then Claude.

## Low (9 groups)

1. **"Was" strike-through prices.** More than 40 products show "Was ₹X, now ₹Y". Please confirm each "Was" price is a real price the product recently sold at, because discounts that are not real are a dark pattern under consumer rules. Who: owner.

2. **Test orders from the daily probe.** Each run of the create-order check leaves an unpaid live-mode order, including today's order_TqozptFrJeHkOj. Suggestion: the owner cancels the "Audit" orders in Razorpay, and the probe is changed to send an invalid body (expecting 400) so it stops creating orders. Who: owner (cancel), Claude (probe).

3. **IndexNow key file is missing.** /indexnow.txt returns 404, so Bing (which feeds ChatGPT search) cannot take instant URL updates. Who: Claude (creates the key file).

4. **Two pages have short meta descriptions.** /shop/for-artists/ and /shop/EcoHappyDiwaliHamper/ are both 117 characters (target 120 to 160). Who: Claude drafts, owner approves.

5. **Old brand name in visible text, and a double redirect.** The Customisation page's Google review quotes say "Happy Pencils" (the Google Business Profile still has that name). Old colour-pencil links land on /shop/for-artists/, which honestly says those pencils are no longer sold. Also, http://www.ecohappy.in takes two hops (to https www, then to the apex). Who: owner (name decision), Claude (hop fix).

6. **Short product answers and FAQs.** The citability script flags product answer blocks of 15 to 37 words (target 40 to 60) on about a dozen products, including upcycled-patchwork-fabric (15 words) and upcycled-bedsheet (24 words), plus several products with one FAQ (target 3 to 5). Fix: Claude drafts the answers and FAQs; the owner approves. Who: Claude drafts, owner approves.

7. **Organisation schema price range looks wrong.** The Organization schema says priceRange ₹99–₹2,999. Yesterday's check found live product prices from about ₹75 to ₹1,600. Fix: Claude sets it to match the real range. Who: Claude.

8. **Guides: missing cover images and thin or low-stat posts.** Several blog posts have no cover image (1200 × 630 minimum), and some are short (the zero-waste birthday gifts guide is about 35 words; the resorts guide and the plantable kites guide are about 110 to 120 words). Who: owner (photos and merges), Claude (expansion or merge).

9. **Some images on the homepage, About and Events have empty alt text.** The script flags missing or empty alt on those pages. Some may be decorative (for example the duplicate Instagram slider track), in which case empty alt is correct. Who: Claude checks each one.

Not re-checked today: H1-to-H3 heading skips, the Open Graph image size and the logo file size, all flagged on 21 Oct. The question-bank statuses from 19 Oct still hold on spot checks (seed pencil core still inconsistent, no page answers the cash-on-delivery question, no page answers the last order date for Diwali).

## Fixed since last report

- Netlify enquiry and order forms: the detection markers are gone from all 79 live pages, which suggests the forms are now registered. A test enquiry is still needed to prove it (Medium item 9).
- The live site still matches GitHub main (10e32d5), and the Mac has no unpushed commits. The only local change is the uncommitted hamper edit (Medium item 10).
- Homepage meta description is 147 characters (fine). No paise appear in any price on the live site.

## What's healthy

- Availability: all 79 sitemap URLs return 200, the slowest in 1.8 seconds from the check server. The sitemap index, robots.txt and llms.txt all return 200. A missing URL shows the branded 404 page.
- Redirects: www.ecohappy.in goes to ecohappy.in in one 301 hop. The old Diwali hamper address goes to the lowercase page in one hop.
- HTTPS: the certificate is valid and runs to 21 Nov 2026 (about 30 days). Netlify usually renews automatically about 30 days before expiry, so nothing is due inside the 14-day window. Recheck tomorrow.
- Checkout: the Razorpay script returns 200. create-order returns an order and public key for a valid body, and verify-payment rejects a bad signature with 400.
- AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot, and robots.txt allows all of them.
- Structured data: all 43 product pages have Product schema, and the price in schema matches the visible "Now" price on every one (0 mismatches). Each has availability, shippingDetails and a return policy.
- Shipping and returns: the tiers (₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500), the dispatch and delivery times, and the no-refund policy agree across the product pages, the FAQ, Shipping & Returns, Terms and llms.txt (apart from Paddy Toran, Medium item 4).
- SEO basics: titles are 35 to 48 characters on the pages checked. Pages have one H1, a canonical link and Open Graph tags. No live page is set to noindex, and no retired product is in the sitemap.
- Contact and identity: the WhatsApp number is the same in every wa.me, tel: and structured-data link. The GSTIN shown in the footer and FAQ should be confirmed by the owner as correct.
- Copy hygiene: no em dashes in visible text, and no "Happy Pencils" in headings or meta descriptions.
- Icons and images: favicon, apple-touch icon, web manifest, default Open Graph image and homepage hero return 200.

## Not run or partly run today

- The Netlify dashboard (deploy log and form registration) cannot be read from here, so Medium item 9 needs the owner to check.
- ecohappy_health_check.py was run, but its results are not reliable until its /api/ payment paths are updated (see the note at the top).
- Question coverage was not fully re-scored (see above).
- The GitHub push dry-run was not repeated; there is nothing waiting to push.

## Top 3 actions for today

1. Owner: create the mailbox for hi@ecohappy.in and add its MX and SPF records in Netlify DNS, or tell Claude to switch the published address to contact@happypencils.in. (Critical)
2. Owner: confirm or remove the Six Senses mention and the partner logos on the homepage. (High)
3. Owner: open Netlify, then Forms, confirm the five forms are listed, and send one test enquiry through the Contact form. (Medium)
