# Site audit: 26 Oct 2026

Run: Mon 26 Oct 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site files were edited, nothing was committed or pushed, and no API keys, passwords or tokens were read or entered. The live site was mirrored on the Mac and in the cloud (80 sitemap URLs). Both audit scripts ran on the Mac against that mirror.

Note on the checkout probe: the create-order check was run as the task asks. The live function returned 200 and created one more unpaid live-mode order, order_TsPIHO1Eb5NQcu (₹299 total, buyer "Audit"). Nothing was charged. Please cancel the "Audit" test orders in the Razorpay dashboard. The health-check script's payment step was skipped on purpose so it did not add a second order.

## Summary

The site is up and healthy. All 79 live pages return 200 and load in about one second, checkout and the AI crawlers work, and the contact address on the site now uses a mailbox that receives mail, so yesterday's Critical item is resolved. Count today: 0 Critical, 4 High, 9 Medium and 7 Low. Compared with yesterday, the retired colour-pencil page now redirects correctly and the visible raw phone digits are gone. The four High items are still live, and the local fix commit cannot reach GitHub from automation, so the owner has to push it.

## Critical (0)

None. The contact-address Critical from 25 Oct is resolved: the site now shows contact@happypencils.in, which has a working Zoho mail record. ecohappy.in itself still has no mail record, which only matters if anyone starts using a hi@ecohappy.in address again.

## High (4)

1. Local fixes cannot be pushed from automation. Where: the Mac repo at ~/Documents/Araatrika/files/package/astro. Local main has commit c2758e0 ("Medium audit items: unverified claims, raw phone, hamper slug, meta lengths") that is not on GitHub. Live matches origin/main f0e10f3. A dry-run push returns "could not read Username for https://github.com", so no scheduled run can push. Fix: owner pushes c2758e0 from the Mac, once, after review, under the once-a-day deploy rule, and sets up GitHub credentials for the automation if future pushes should be possible. Who: owner.
2. An unverified environmental claim is still live on 55 product pages. Where: the template line "is a plantable, plastic-free product", for example /shop/mandala-book/. Some items are bought in (the reusable tea infuser and bamboo toothbrush), and the material is not named. Fix: the commit c2758e0 removes the line, and it goes live with the push in item 1. Owners can restore it per product once the material is named. Who: owner pushes, then Claude. Carried from 25 Oct.
3. A returns window that contradicts the policy is live on 42 product pages. Where: "damaged or incorrect items are put right if you contact us within 48 hours of delivery", for example /shop/mandala-book/. The Shipping & Returns page sets no time limit for defective items, and 12 hours for missing items. Fix: the same c2758e0 commit removes it. Who: owner pushes, then Claude. Carried from 25 Oct.
4. Named clients and partner logos are shown without verification. Where: the homepage "Teams we have made gifts for" block (Reliance, Springer Nature, Six Senses), and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/, which says Eco Happy supplied Six Senses Hotels Resorts Spas and several named properties. Under the brief's rule, a named customer may only appear when it can be verified. Fix: owner confirms each is a real past client who may be named, or the names and logos come off. Who: owner. Carried from 22 Oct.

## Medium (9)

1. Product FAQ and checkout lines are fine, but the create-order probe creates a live-mode unpaid order every day. Fix: owner cancels the "Audit" orders in Razorpay, and the probe is changed to send an invalid body and expect 400, which still shows the function is alive. Who: owner cancels, Claude changes the probe. New to this list, carried from 25 Oct.
2. The Diwali hamper's sitemap entry and canonical use mixed-case /shop/EcoHappyDiwaliHamper/, which 301s to the lowercase URL. Fix: the lowercase slug fix is in c2758e0 (unpushed). Who: owner pushes, then Claude. Carried.
3. The Organization schema on every page says priceRange "₹99–₹2,999". Fix: the c2758e0 commit sets it to the catalogue range ₹75 to ₹1,600. Who: owner pushes, then Claude. Carried.
4. A scraped social-media caption is visible in /blogs/plantable-kites-soaring-high/ ("Grateful 🌱✨ ... #momboss #entreprenuer #media"). Fix: c2758e0 removes it; it goes live with the push. Who: owner pushes. New since 25 Oct's list was written, carried from yesterday's report.
5. Two buyer questions have no answer on the live site: whether cash on delivery is available, and the last order date for Diwali delivery (Diwali is 8 Nov). Fix: owner gives both answers, then Claude adds them to /faq/ and /gifting/seasonal/. Who: owner, then Claude. Carried.
6. Impact figures on the homepage and in the Impact Calculator have no rows in growth/impact-ledger.md, which is still empty. They are labelled as published third-party factors, so they are not invented, but the rule is no number without a ledger row. Fix: owner accepts the calculator as a labelled exception, or Claude adds one ledger row per factor with its source. Who: owner decision, then Claude. Carried.
7. Several product photos are under 800 px or there are fewer than three per product: mandala books, seed rakhi items, the laptop sleeve, paddy toran, plantable kites, both cloth bag sets and the Diwali hamper. Fix: owner arranges photography; Claude re-checks sizes afterwards. Who: owner, then Claude. Carried.
8. Guides are thin or light on numbers: the plantable kites guide is 98 words, the zero-waste guide 35 words, and several others have no measured figure or source. Fix: Sprint 3A content work. Who: Claude drafts, owner approves. Carried.
9. Two old redirect targets point at colour-pencil pages that are not live: /shop/seed-colour-pencils-set-of-2-boxes/ and /shop/colour-pencils-set-of-2-boxes/ both return 404 today. The package file netlify/_redirects that holds these lines is stale (yesterday's note), so the check needs to be done against the deployed astro/public/_redirects. Who: Claude checks, then fixes the target. New today.

## Low (7)

1. "Happy Pencils" still appears on the site as a visible label on /customisation/ ("4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)") and in the organisation alternate name. Who: owner decides the name, then Claude.
2. One em dash remains on /impact-calculator/. Who: Claude, with the next push.
3. /admin/ loads publicly. It is set to noindex, and sign-in is not configured yet. Who: owner confirms this is intended until Netlify Identity is set up.
4. The "Was ₹X" strike-through prices on 18 pages need the owner to confirm each is a real recent price. Who: owner. Carried.
5. Some product answers are 34 to 36 words against a 40 target, and several products have one FAQ only. Who: Claude drafts, owner approves. Carried.
6. Some older copy still uses Wix-era phrases ("make a conscious choice", "eco-conscious") on a few product pages. Who: Claude.
7. /favicon-32x32.png returns 404. Fix: if a page links it, point it at the existing favicon. Who: Claude.

## Fixed since last report (live)

- The contact address on the site is now contact@happypencils.in, which has a working mail record (Zoho). No live page shows hi@ecohappy.in.
- The retired colour-pencil page (/shop/mandala-books-set-with-colour-pencils/) now 301s to /shop/mandala-book/ (one hop) and no longer shows a price.
- The homepage phone digits and the Diwali hamper phone digits are not in visible text on the live pages checked this run. The only phone digits left are in the structured data, which is allowed.
- No page title on the live site is over 60 characters this run (10 were flagged yesterday), and the two meta descriptions flagged yesterday are within range on the live pages.

## What's healthy

Availability: all 79 sitemap URLs return 200, and the slowest checked page took about one second. Homepage, shop and about all load in under 0.5 seconds. The branded 404 page shows for a missing URL. The sitemap index, robots.txt and llms.txt all return 200.

Redirects: www.ecohappy.in goes to the apex in one 301 hop. The old /post/ and /blog paths land on /blogs/ in one hop. The mixed-case hamper URL and the retired colour-pencil URL each resolve in one hop.

Checkout: the Razorpay script returns 200. create-order returns an order and the live key. verify-payment rejects a bad signature with 400.

AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows all of them and points to the sitemap index.

Certificate: valid until 21 Dec 2026 (Let's Encrypt, auto-renewing), so not within the 14-day warning window.

Images: the homepage hero, the default OG image, the logo, the apple touch icon and the mandala book product images all return 200.

Mail: the published contact domain for the site (happypencils.in) has an MX record.

Git pipeline: no stale .git/index.lock. One local commit is waiting (see High item 1).

Shipping, dispatch and return policy wording agrees across the policy page, FAQ, Terms and llms.txt, except for the product-page 48-hour line in High item 3. The bedsheet's "free shipping" line is correct at its ₹1,599 price.

## Not run or only partly run

The health-check script's page list is out of date: it probes /products/ and /workshops/ paths that no longer exist, so its 404s on those are false alarms. The payment step was skipped on purpose (see note at the top). The Netlify deploy log and form registration cannot be read from here. The citability audit's redirect findings come from the stale package _redirects file and are only partly reliable (Medium item 9).

## Top 3 actions for today

1. Owner: push c2758e0 from the Mac once (it removes the plastic-free line, the 48-hour line, the Diwali phone digits, the priceRange and the scraped caption), and set up GitHub credentials if automation should push in future. (High items 1, 2, 3)
2. Owner: confirm or remove the Six Senses mention and the partner logos on the homepage. (High item 4)
3. Owner: cancel the "Audit" test orders in Razorpay, and answer the two open buyer questions (cash on delivery, Diwali last order date). (Medium items 1, 5)
