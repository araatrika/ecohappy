# Citability Audit — 2026-10-11

## Summary
Nothing on the site has changed since 7 October. ecohappy.in still serves GitHub `main` (`e8bb6eb`) byte for byte, no commits are waiting and no push is needed. Nothing qualified for a mechanical fix, so this run made no commit. Three things did move today:
- **Merchant Center:** you added the site to Google Merchant Center.
- **Payment keys:** the Razorpay keys are now in Netlify. At about 11:31 UTC checkout still answered "Payments are not configured yet"; by 11:54 UTC both payment functions answered the way a configured checkout does. One real test purchase is still needed, because Merchant Center's rules say shoppers must be able to "fully complete the checkout process". Checkout drops from Critical to High until that test passes.
- **Git lock:** the stale lock that had blocked commits since 8 October is gone. This run asked once for delete permission, it was granted, and only that one empty file was removed, so tomorrow's weekly blog run can commit.

The other Critical, hi@ecohappy.in with no mail server, is unchanged.

**Update, 12:08 UTC (your chat message).** You've set form submissions to go to contact@happypencils.in for now, and the hi@ecohappy.in mailbox will follow soon.

What the live site showed at 12:03-12:07 UTC:
- **Forms not live yet.** All forms still carry `data-netlify="true"` and `netlify-honeypot`. Netlify's own guide says "At deploy time Netlify strips the `data-netlify` attribute", and form detection "takes effect on your next deploy". A deploy did run between 11:55 and 12:03 UTC (the homepage's ETag changed), but the forms were still unregistered afterwards, so detection was probably switched on after it started. One more Trigger deploy should register them.
- **Checkout keys:** still detected (400).
- **ecohappy.in:** still no MX record.

Once the forms register, a test enquiry from /contact/ should reach contact@happypencils.in.

Escalations 2 and 3 stay open until the next probe confirms. Note for future runs: once Netlify processes the forms, it rewrites the served HTML of every page, because each page has the hidden "orders" form. The byte-for-byte deploy probe must then compare after removing `data-netlify`/`netlify-honeypot` attributes and Netlify-injected `form-name` inputs, or it will wrongly report a stale deploy.

Run notes:
- **Timing and access:** scheduled 03:31 UTC, fired 11:25 UTC (about 8 hours late). The Araatrika folder wasn't attached at the start; requesting it was granted at once.
- **Mode A + B:** `tools/ecohappy_citability_audit.py` ran on your Mac against the repo's own `dist/`. Someone rebuilt that folder at 11:22-11:24 UTC today (not this run). It is byte-identical (all 90 HTML, XML and TXT files) to a fresh cloud build of a read-only clone of GitHub `main` (83 pages, clean). Raw output is in `citability-2026-10-11-raw.txt`, line for line the same as 9 October's. No `$HOME/ehb` build was needed because nothing was edited.
- **Deploy-freshness probe: passed** (about 11:30 UTC). All 79 sitemap pages, plus `sitemap-index.xml`, `sitemap-0.xml`, `robots.txt`, `llms.txt` and `site.webmanifest`, are byte-identical to that build.
- **Git:** local `main` = GitHub `main` = `e8bb6eb` (checked with `git ls-remote`), 0 commits ahead. A dry-run push fails with "could not read Username for 'https://github.com'" (expected: you push). No lock files are left. Another session fetched from GitHub during this run (`FETCH_HEAD` at 11:27 UTC).
- **Sunday extras:** the weekly competitor scan is done (13 searches). The rules check found two new sources and no rule change (below).

## Changes since yesterday (vs the 10 Oct run)
The 10 October report never reached this folder because your Mac was offline for that run. Its summary is in the Claude project "happy" (`claude/ecohappy-audit-status.md`). Its shorthand P1-P9 pointed at existing proposals:

| 10 Oct label | Proposal |
|---|---|
| P1 | 63(a) |
| P2 | 33 |
| P3 | 1 |
| P4 | 56(i) |
| P5 | 49 |
| P6 | 62 |
| P7 | 18 |
| P8 | the vague green-claim fixes |
| P9 | 17 |

This report uses the original numbers, whose exact text is in the reports listed under "Proposed edits".

- **Site: no change.** The same commit is live (`e8bb6eb`), 0 commits are waiting, and the script's output is identical (280 findings).
- **Fixed: the git lock.** `files/package/astro/.git/index.lock` (an empty file from 8 Oct, 04:35:19 UTC) had blocked every commit for three days. `rm` failed with "Operation not permitted". Per OS rule 6, this run then asked once for delete permission on the Araatrika folder, and the request was granted. I can't tell whether you approved it or the task's settings allowed it. The lock was deleted at about 11:40 UTC after checking it was still the same empty 8 October file, and nothing else was deleted. Monday's weekly blog run (12 Oct) can commit again.
- **Your news: Google Merchant Center.** You told me today that the site is added. The live site didn't change, so nothing on the site was needed for it. What it changes here:
  - A working checkout now matters to Merchant Center as well as to sales (next bullet).
  - Proposal 20 (retired products' code says In Stock) becomes urgent, because Google reads that code.
  - Medium 2 is now "check the setup" rather than "set it up" (Escalation 4).
- **Payment keys: added during this run.**
  - The no-side-effect probe (a deliberately invalid request) got 500 "Payments are not configured yet — RAZORPAY_KEY_ID / RAZORPAY_KEY_SECRET are missing." at about 11:31 UTC.
  - At 11:54 and 11:55 UTC, `create-order` and `verify-payment` both answered 400 "Invalid request body", which means the keys are now set in Netlify.
  - The live pages are still byte-identical to `e8bb6eb` (re-checked 11:56 UTC), so this was a settings change, not a content change.
  - Not yet known: whether the keys work end to end, and whether they are test or live keys. That needs one real order (Escalation 1). Former Critical 1 is now High 7.
- **Still there:** the email Critical (hi@ecohappy.in has no mail server), the unregistered enquiry forms (High; still `data-netlify="true"` at 11:55 UTC) and the two downloadable copies of the retired impact graphic (High). All were re-probed this morning.
- **Dates:** Diwali is 28 days away (Sunday 8 November).
  - The Diwali post's "Diwali is a little over four weeks away" stops being true tomorrow, Monday 12 October (63a).
  - **Newly noticed:** the recycled-claim post's "before Diwali, a little over a month away now" (line 51, proposal 56(k)) has been false since 8 October.
  - Friday 23 October, the order-by date suggested in proposal 70, is 12 days away.
  - Children's Day is 8 days past its publish-by date.
- **New today (already on the site, found by today's checks):**
  - 75 (Medium): the price line on 38 product pages says "delivery in 5-7 business days across India" and leaves out the 2-3 working days to dispatch that /faq/ and Shipping & Returns put first.
  - 77 (Low): 38 product pages end "See the FAQ below for sizing, care and bulk-order questions.", but no product FAQ has a sizing or care question.
  - Question 43, "What are good eco-friendly Diwali gifts for employees under Rs 500?", is UNANSWERED although 32 of the 38 in-stock products qualify (proposal 76).
- **Carried from 10 Oct, confirmed today:** the two `draft: true` posts are live, indexable and in the sitemap (now Medium 19; proposal 62). The Organization schema's `priceRange` says "₹99–₹2,999" while live prices run from ₹75 to ₹1,600 (Low 31).
- **Question bank:** 42 → 43 questions; 19 answered · 14 partial · 3 contradicted · 7 unanswered.
- **Weekly scan:** Eco Happy doesn't appear for any of the 13 queries, and `site:ecohappy.in` returns nothing yet. Big-domain listicles and one dated planning guide win the Diwali corporate queries, and none of them gives a maker's prices plus an order-by date.
- **Rules check:** Google Merchant Center's "AI performance insights" are coming to India. Seer Interactive's AI Overviews study found that sites with heavy FAQ/HowTo schema underperformed.

## Rules check (OS self-update protocol)
`RULES_LAST_VERIFIED` (29 Aug) is 43 days old and `os-update-2026-10-01.md` is still not folded in, so today's evidence goes here rather than into a second file. Searches:
- "Google AI Mode shopping India Merchant Center October 2026"
- "CCPA greenwashing environmental claims guidelines India enforcement 2026"
- "AI Overviews citation study October 2026 ranking factors"
- "CPCB guidelines registered environment auditors EPR plastic verification published October 2026"
- for your Merchant Center news, Google's Merchant Center onboarding guide

Findings:
- **New, relevant to today's Merchant Center setup.** Google Merchant Center Help, "Insights for AI-powered shopping experiences coming soon" (27 May 2026), announces "AI performance insights" that show how products are discovered in AI Mode, AI Overviews and the Gemini app. They will roll out "to the U.S., Canada, Australia, India, and New Zealand in the coming months". Once Eco Happy's products are approved, Merchant Center may become the first place to measure KPI 6 (shopping visibility). Proposed OS line for the commerce block: "Merchant Center AI performance insights (announced 27 May 2026, India included) report product discovery in AI Mode, AI Overviews and Gemini; read them weekly once available."
- **Merchant Center website requirements** (Google's onboarding guide, support.google.com/merchants/answer/6363310):
  - "Make sure users can successfully add products to the cart and fully complete the checkout process"
  - "Make sure at least one conventional method of payment is available to users during checkout"
  - contact information "clearly available" on the site
  - a stated return policy even when there are no returns
  - "The products that you promote in Shopping need to be available for purchase through your online store."

  Proposed OS line: "A failing checkout blocks Merchant Center as well as sales; WhatsApp-only and retired products stay out of the Merchant Center product set."
- **Nuance for the AI-search block.** Seer Interactive studied 8,500 US keywords with AI Overviews captured on 7-13 May 2026 (published 28 May 2026):
  - Reddit took 20.4% of first-citation slots.
  - The sites with the most FAQ and HowTo schema "underperformed by roughly 10x".
  - AI Overviews cite a mean of 11.4 sources per query.
  - Winning definitional pages cluster under 250 words or at 1,000-2,000 words.

  This is correlational and US-only. It agrees with the OS line "keep FAQPage markup for extraction, never score a FAQ mismatch above Low": schema isn't the lever, plain answers and mentions are.
- **No change found:** no CCPA/ASCI update (only 2024 guideline commentaries came back). There's still no sign the CPCB has published verification guidelines under the 2026 plastic amendment: Agile Regulatory (10 Jul 2026) describes the audit requirement with no CPCB guidance document. Proposal 49's wording stays correct either way.
- Folding the 1 Oct proposal in, with these additions, is your call.

## Weekly competitor scan (Sunday; 13 searches, 11 Oct)
The search tool is US-based, so treat positions as directional. Eco Happy, ecohappy.in and Araatrika appeared for none of these queries, including the two brand queries. `site:ecohappy.in` returned nothing yet; the domain has been live since 6 October and the sitemap went to Google and Bing on 7 October. Search Console's Pages report is the real check.

| Query | Who ranks / gets cited | Why they win | Gap for Eco Happy |
|---|---|---|---|
| eco friendly Diwali corporate gifts India 2026 | Zaggle "25 Sustainable Diwali Corporate Gift Ideas" (1 Sep 2025), Brown Living hamper page, Bare Necessities, Giftpack "Diwali corporate gifting 2026" (31 Aug 2026), Nestasia, Ugaoo, India CSR | Domain strength and breadth. Zaggle has no prices, no FAQ, no named makers and one Deloitte figure cited through a third-party blog. Giftpack gives a dated direct answer anchored to Sun 8 Nov 2026 ("deliver 7 to 14 days before") but no eco options. | A maker's page with real prices, a named material and an order-by date: 68, 70, 76 |
| eco friendly Diwali gifts for employees under 500 | Pocket HRMS "50 Budget Corporate Diwali Gift Ideas" (undated; headings "Under 500/1000/2000/5000"), qikink, Infinity Learn, Vantage Circle, Indian Retailer, People Matters, Zaggle | Price-band headings that match the query word for word | 32 of 38 in-stock products are under Rs 500 (76) |
| plantable seed pencils India | GlobalLinker listings, Brown Living, Powered by People, VibeCity, Isha Life, HunarSetu, Google Arts & Culture story | Product pages with price and pack size | Seed-pencil pages exist; the entity is new to the index |
| plantable pencils bulk order with logo India | GlobalLinker, Sprout World (3 pages), Brown Living, Fluid Branding | Logo-pencil pages with seed choice and per-unit pricing | Seed choice and per-unit bands are owner facts |
| sustainable corporate gifts India | Dwij's list (sites.google.com), Pluxee, Money9, Bare Necessities, Brown Living (corporate Christmas guide), The CSR Journal | Lists and brand blogs | Outreach targets (authority-engine, draft only) |
| eco friendly return gifts India | GlobalLinker, Women's Web (2016), IndiaMART sellers, DigiRake, News Today (Navaratri, 26 Sep 2025) | Old lists and directories | Wedding and Children's Day guides (content queue) |
| eco friendly Children's Day gifts for kids India | Brown Living x3 (14 Nov 2024 post), Kasiga School, Noticias Ambientales | One brand blog owns it. Brown Living's post (about 750 words) has no prices, no FAQ, no direct answer and names no seed pencils or grow kits. | Children's Day post, now unblocked for Monday's run |
| sustainable wedding return gifts India | Outlook Traveller, The Better India (x2), Manyavar, Bare Necessities, WeddingWire vendor | Editorial; no per-unit prices | Wedding guide due 31 Oct with seed-paper favour prices |
| plantable seed paper A4 sheets India buy | LBB shop (A4 basil seed paper, 200 GSM, sets of 20 and 50), IndiaMART (Devraaj), GlobalLinker, Civil Society gifting guide | Titles state size, GSM, seed and pack count | "Seed Paper A4 Size - Set Of 4" names no GSM or seed in its title (owner fact) |
| newspaper pencils manufacturer Pune eco friendly gifts | IndiaMART suppliers (YB International, Eco Trust, Superkraft), The Better India (Vikash Khandelwal) | B2B directories | A directory listing linking to ecohappy.in (local-dominance, draft only, your call) |
| plantable desk calendar 2027 India | Barnardo's/Willsow RHS 2027 seed calendars (UK), Ethical Superstore, Isha Life's Save Soil Plantable Calendar, Mochi Things, IndiaMART | First movers with 2027 stock | No Indian maker's 2027 plantable calendar page yet (owner decision) |
| do seed pencils actually grow | 2012-2015 editorial features of Sprout (WTKR, The Globe and Mail, New Atlas, MIT alumni) | Old press with first-hand tests | A dated "we planted 20 of each" trial (needs your trial data) |
| brand checks ("ecohappy.in Eco Happy plantable stationery Pune", "Araatrika Happy Pencils seed pencils Pune", "site:ecohappy.in") | none of Eco Happy's pages | New domain; weak entity | Entity work (61), mentions, Merchant Center |

New outreach lead (authority-engine, draft only): The Bridge Chronicle's "Your Pune-based Ultimate Gifting For The Upcoming Festival Season" (27 Jul 2024, by Najooka). It lists 14 Pune makers and mentions "plantable seed paper cards", but not Araatrika or Eco Happy.

## Escalations
1. **Checkout: keys added today, now test it once (was Critical, now High 7).**
   - Both payment functions now get past the "not configured" check (400 instead of 500 since about 11:54 UTC).
   - Merchant Center's onboarding guide asks that shoppers can "fully complete the checkout process". Please place one real order, for example the cheapest item, and check four things: the Razorpay payment page opens, payment succeeds, the branded invoice opens afterwards, and the payment shows in your Razorpay dashboard.
   - If you used Razorpay test keys, swap in the live keys before Google reviews your products (Netlify, then Environment variables, then Trigger deploy).
   - Claude never handles keys.
2. **hi@ecohappy.in can't receive mail (Critical, unchanged).**
   - Google's DNS this run shows no MX, no SPF and no DMARC record for ecohappy.in (the google-site-verification TXT is there).
   - The address appears as a mailto link 85 times across all 79 live pages, and in the Organization schema.
   - Merchant Center asks for contact information "clearly available". WhatsApp, the address and the forms are there, but a published email that bounces works against you.
   - Fix: add the mailbox's MX and SPF records in Netlify DNS, or reply "use contact@happypencils.in" for a stopgap (happypencils.in has a Zoho mail server).
3. **Forms are not registered (High), and since today's keys they also hold paid orders' delivery addresses.** All 79 live pages still carry `data-netlify="true"` (re-checked 11:55 UTC), so Netlify hasn't registered the forms.
   - `netlify/functions/create-order.js` stores only the buyer's name, email and phone in the Razorpay order notes.
   - The delivery address, city and pincode are sent only to the Netlify "orders" form (`src/pages/shop/[slug].astro:310`) and to the invoice page in the buyer's browser.
   - Until form detection is on, a paid order arrives without an address you can see, and you would have to phone the buyer.
   - Fix: in Netlify, open Forms, click "Enable form detection", then click Trigger deploy. That also turns on the four enquiry forms. Told to you in chat at about 11:57 UTC.
4. **Merchant Center follow-through (new).** I can't see inside your Merchant Center account, so please check:
   - **(a) Shipping and returns settings match the site:**
     - ₹100 on orders up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500
     - 2-3 working days to dispatch, then 5-7 business days in transit
     - returns not accepted
   - **(b) Leave out the products Google can't treat as buyable on the site:**
     - the 4 WhatsApp-only bulk items: Pencils Set of 100, Customized Seed Pencils Set of 100, Customized Seed Pencils 50 units, Seed Pens Set of 100
     - the 4 retired ones: Desk Calendar 2024 and the 3 mandala sets with colour pencils
   - **(c) Approve proposal 20,** so the retired pages' code stops saying In Stock. Availability is your field.
   - **(d) In two or three days, open Products and look at "Needs attention".** Warnings about missing GTINs (barcodes) are expected for handmade items. Send me anything else it flags.
5. **Push: none needed.** GitHub `main` = the live site = your local `main`.
6. **Diwali dates (time-sensitive).**
   - 63(a) is false from tomorrow.
   - 56(k) is already false.
   - 70 needs one date from you: the last order date for delivery before Diwali. Friday 23 October fits your published dispatch and delivery windows and is 12 days away.
   - One reply, for example "OK 63, 56, 70 with 23 Oct", gets all three into the next run's single commit.
7. **Owner facts still needed:**
   - cash on delivery
   - seed shelf life
   - the Diwali order-by dates (regular orders and logo orders)
   - lead time for 500+ units, including the sample
   - price bands for 100, 250 and 500 units
   - whether bulk buyers can choose the seed
   - 2027 editions, or retire the 2026 ones
   - the plain pencils' core and the seed-pen refill
   - planner and Pawfect paper type
   - which items are bought in (cutlery, infuser, toothbrush, scrub pads, Furbaby contents)
   - Pawfect print time (21c)
   - is anything in the Furbaby box plantable (57)
   - Lady Finger rakhi seeds (52)
   - the rakhi soak step
   - laptop-sleeve size prices
   - the Indian Express kites article link and date (60)
   - what's in the Sunshine Hamper (65)
   - can one bulk order be split across addresses (71)
   - are the 2025 guide's trends still true in 2026 (68)
   - what paper the Desk Calendar 2026 is printed on (72)
   - who wrote the two posts signed "Abhishek Menon" (74)
   - **New:** which products to feature in the Diwali under-Rs 500 list (76)
8. **Still open:**
   - no Privacy Policy page, although the Terms promise one (`pages/terms.md:68`)
   - WhatsApp Business and the Google Business Profile are still named "Happy Pencils"
   - `growth/config.md` still lists the retired mandala set among TOP_PRODUCTS; name a replacement

## Auto-fixed this run
- **Site: none.** Every item on the skill's mechanical list passes on the live build:
  - titles, descriptions, canonicals, Open Graph/Twitter tags, one H1 per indexable page
  - FAQPage schema matching the visible Q&As
  - `shippingDetails` and `hasMerchantReturnPolicy` on all 46 product offers
  - retired products noindexed and out of the sitemap
  - llms.txt current
  - no old-domain links, missing redirects, chains, or date or category drift

  No commit was made, so no push is needed.
- **Git housekeeping:** deleted the stale `files/package/astro/.git/index.lock` (0 bytes, 8 Oct 04:35:19 UTC), after the one-time delete permission was granted (see Changes). Nothing else was deleted.
- **Not applied, because the rules don't cover them (unchanged):**
  - the homepage "Dispatched in" line (1)
  - WebSite schema (17)
  - taking /thank-you/ and the two draft posts out of the sitemap (18, 62)
  - retired products' In Stock (20; availability is your field)
  - a schema date for Shipping & Returns (43)
  - removing the impact graphics (64)
- **Housekeeping (not site changes):**
  - `growth/question-bank.md`: 2 coverage lines (10 and 11 Oct), 1 question added, 4 rows annotated
  - `growth/content-queue.md`: seasonal table and an 11 Oct section with the weekly scan
  - `growth/config.md`: one line
  - backups in `growth/backups/*.md.2026-10-11.bak`

## Critical (1) / High (7) / Medium (20) / Low (32)
Script totals: 280 findings (Medium 107, Low 166, Info 7), the same lines as 9 Oct. Its 42 "image missing/empty alt" Mediums are the known false alarm. All 661 `<img>` tags on the live pages have an alt attribute, and the 163 empty ones are decorative duplicates inside hidden slider tracks, or thumbnails inside gallery buttons that carry their own label. The groups below are the real issues.

### Critical
- **The published contact email can't receive mail (no MX, no SPF, no DMARC).** It's in `src/data/site.json` (`email`), in the footer on every page, and in:
  - `pages/faq.md:66`
  - `pages/shipping-and-returns.md:39`
  - `pages/contact.md:32`
  - `products/pawfect-pet-desk-calendar-2026.md:101`, which asks buyers to email their dog photos there

  Fix: Escalation 2. Sprint: 3E

### High
1. **The Diwali gifts post is live with known errors, and its opening line goes stale tomorrow.** `guides/diwali-gifts-and-hampers-why-eco-friendly-matters.md`:
   - line 33 "Diwali is a little over four weeks away" is false from 12 October
   - line 39 gives NITI Aayog's estimate of all solid waste in **2020** as a current yearly municipal figure
   - line 53 says /gifting/corporate/ "covers lead times" (it has none)
   - the Nagpur figures (line 37) are right but unlinked
   - FAQ 2 (line 21) says plantable gifts "skip the plastic-packaging ... questions"

   Fix: proposal 63 (exact text in `citability-2026-10-07.md`; 63(a) repeated below). Sprint: 3A
2. **CSE's figure is credited to the CPCB, and a Diwali countdown line is already wrong.** `guides/can-you-trust-the-recycled-claim-on-your-diwali-gift.md:41` and FAQ 2 (`:21`) credit the Rs 4,000-6,000 range to the CPCB. Its source (Sunita Narain, Down To Earth, 1 Sep 2026) gives the CPCB-mandated rate for flexible plastic as Rs 1,500 a tonne and the CPCB's own cost estimate as Rs 4,000 a tonne; the Rs 4,000-6,000 range is CSE's research. On the same page, line 51 "before Diwali, a little over a month away now" has been false since 8 October. Fix: proposals 56(i) and 56(k) (exact text in `citability-2026-10-06.md`; 56(k) repeated below). Sprint: 3A
3. **The enquiry forms, and now paid orders' delivery addresses, are probably not being collected** (`data-netlify="true"` still served on 79/79 pages at 11:55 UTC). Fix: Escalation 3. Sprint: 3F
4. **The retired "Our Impact" graphic can be downloaded twice.** Both URLs returned 200 this morning:
   - `https://ecohappy.in/assets/brand/home-impact-infographic-gemini-generated.jpg`
   - `https://ecohappy.in/assets/pages/our-story/image-2.png`

   The graphic claims 100+ trees, 14+ badminton courts and 0.5+ tonnes, with no impact-ledger row. No page links it. Fix: proposal 64. Sprint: 3B
5. **The Pawfect calendar says it ships from stock**, though it's printed with two photos of the buyer's own dog and Shipping & Returns says customised orders are made to order (`products/pawfect-pet-desk-calendar-2026.md:105`). Fix: 21(c), with your print time. Sprint: 2A-2C
6. **Vague green claims on live pages (unchanged).** Sprint: 2A-2C / 3A.
   - the footer tagline on all 79 pages and the logo's alt text, "Plantable stationery and eco-friendly gifts, made in Pune by a women-led team since 2017" (`src/data/site.json:9`, 69)
   - Zero Waste Day FAQ "leave no waste behind after use" (`guides/international-zero-waste-day.md:39`, 53)
   - Christmas post "zero-waste alternatives that reduce your ecological footprint" and "Lets make this planet a better place" (`guides/5-personalized-gifting-ideas-for-this-christmas.md:66,82`, 51)
   - kites "being kind to our planet!" (`products/plantable-kites-set-of-10.md:96`)
   - patchwork "would otherwise end up in landfills", "eco-conscious touch", "embrace the eco-consciousness" (`products/upcycled-patchwork-fabric.md:89,95,99`)
   - tea infuser "the ultimate tool for a plastic-free kitchen" (`products/reusable-tea-infuser.md:71`)
   - Sunshine Planner "Crafted with zero-tree technology" (`products/sunshine-planner-2026.md:93`)
   - Furbaby "a gift that gives back ... environmental impact" (`products/furbaby-premium-gift-box.md:69`)
   - shop intros "N eco-friendly products, made by hand in our Pune workshop" (`src/pages/shop/index.astro:18`, `src/pages/shop/all-products/index.astro:14`); 54 covers these and the four product items above
   - hotel post "lower-impact" (`guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md:48`, 45)
   - on a policy page you'd need to OK: Shipping & Returns "materials chosen for their environmental impact" (`pages/shipping-and-returns.md:27`)

   The greenwashing guide's FAQ promises Eco Happy avoids vague claims, so these also contradict a published promise.
7. **Checkout: keys added today, not yet tested end to end** (was Critical 1).
   - At about 11:31 UTC, `/.netlify/functions/create-order` and `/verify-payment` still answered "Payments are not configured yet".
   - At 11:54-11:55 UTC both answered 400 "Invalid request body" to the same deliberately invalid request, so the keys are set in Netlify.
   - Merchant Center requires that shoppers can "fully complete the checkout process", and whether the keys are valid, live or test isn't visible from outside.
   - Fix: one real test order (Escalation 1); do it after turning on forms (Escalation 3) so the order record lands too. Sprint: 3F

### Medium
1. **Homepage hero:** "Dispatched in" with nothing after it, and a "Shipping & returns" link with no address (`src/pages/index.astro:93,95`; `site.json` has no `shipping.dispatchDays` or `shipping.policySource`). Proposal 1. Sprint: 2E
2. **Google Merchant Center: added by you today; the setup needs checking.** Gemini and AI Mode in India answer shopping questions from Google's Shopping Graph, which Merchant Center feeds. Google is testing a Flipkart Buy button inside those answers (TechCrunch, 26 Sep 2026). Merchant Center "AI performance insights" are coming to India (Google, 27 May 2026). The product pages already carry what a listing needs in their code: name, photos, price, availability, SKU, shipping and returns. Fix: Escalations 1 and 4. Sprint: 3G
3. **Retired products' Product schema says InStock with a price** while the page says "no longer available". This affects desk-calendar-2024 and the 3 mandala sets with colour pencils; all are noindexed and out of the sitemap. Google's product crawler can still read these pages. Proposal 20 (`citability-2026-10-01.md`). Sprint: 2E
4. **No Privacy Policy page**, although `pages/terms.md:68` points to one (Escalation 8). Sprint: 3E
5. **Contact page Wix leftovers:** raw "[ hi@ecohappy.in ](mailto: ...)" text and the old "LET'S STAY CONNECTED" block (`pages/contact.md:20-44`). Proposal 14. Sprint: 3E
6. **What the pencils are made from:** three different wordings. Proposal 33. Sprint: 2G
   - /faq/ says "with a seed capsule at one end instead of graphite lead" (`pages/faq.md:30`), while the seed-pencil page says "graphite core"
   - six pencil and pen pages say only "100% Recycled Newspaper" (48)
   - the recycled-claim post's FAQ 5 adds a third wording (56(d))
7. **What the Desk Calendar 2026 is made of:** two papers on one page (`products/desk-calendar-2026.md`). Proposal 72 [fill in]. Sprint: 2A-2C
8. **"We cover lead times" promises the corporate page doesn't keep.** Proposals 59, 56(e), 63(d). Sprint: 2G
   - the homepage card (`src/pages/index.astro:213`)
   - the recycled-claim post (`:53`)
   - the Diwali post (`:53`)
9. **17 product meta descriptions cut off mid-sentence**, for example Plantable Flags "...plant it in soil, with water an". Proposal 34. Sprint: 2A-2C
10. **"Hand-made in Pune" / "made in-house" on items that may be bought in:** cutlery, infuser, toothbrush, scrub pads, the homepage "products made in-house" count, and Shipping & Returns line 27 (36). Also Furbaby is called "plantable" with nothing plantable listed (57). Sprint: 2A-2C
11. **Buyer questions:** 7 unanswered and 14 partial (see Question coverage). Sprint: 2G / 3A
    - With 28 days to Diwali, **no page gives an order-by date** (70).
    - /gifting/corporate/ still has no question headings.
    - New today: nothing answers "Diwali gifts for employees under Rs 500" (76).
12. **The main corporate-gifting guide still says 2025** (title, H1, description, FAQ 1). It holds the site's only Diwali order-timing answer: FAQ 5, "Start the conversation before the last week of October". Proposal 68. Sprint: 3A
13. **2026-edition calendars, planners and the Sunshine Hamper still In Stock** in October, with no word on 2027 (owner decision). Sprint: 2A-2C
14. **Posts:** 8 published under 400 words; 9 under 1 number or named source per 100 words; 7 without a cover photo (both Diwali-season posts included); 1 stock cover. Sprint: 3A
15. **15 product descriptions under 150 words**, and 10 still end with the orphan "Yes, plant the seed-bearing part in soil..." paragraph (12). Sprint: 2A-2C
16. **Photography:** 8 live products have fewer than 3 photos, and 8 have a photo under 800 px. For 4 of them it's the main photo: mandala-book, recycled-paper-notebook-set-of-2, seed-rakhi-lady-finger, seed-rakhi-pumpkin. Owner. Sprint: 2F
17. **Choices checkout can't take:** laptop-sleeve size, Festive Kit options, Pawfect pet name (47). Sprint: 3F
18. **Wrong catalogue facts in the what-are-sustainable-gifts post** (55). Sprint: 3A
19. **Two draft posts are live** (moved up from Low on 10 Oct): `/blogs/7-best-ways-to-stay-motivated-as-a-small-business-owner/` and `/blogs/positive-environmental-news-of-2025/`. Both are `draft: true` but built, indexable and in the sitemap, because `src/pages/blogs/[slug].astro:7` doesn't filter drafts (the /blogs/ index does). Your migration plan marks both "redirect". Proposal 62. Sprint: 3A
20. **New today: product pages' delivery line leaves out dispatch time.** 38 product pages show "+ ₹100 shipping · delivery in 5-7 business days across India" (or "Free shipping · ...") next to Buy now. The line comes from `src/pages/shop/[slug].astro:175` and `site.json`'s `shipping.deliveryEstimate`. /faq/ ("We dispatch within 2 to 3 working days of your order, and delivery within India then takes 5 to 7 business days") and Shipping & Returns ("5-7 business days from dispatch") both put dispatch first. Read alone, the product line suggests 2-3 working days less than your policy, and in the weeks before Diwali that's the line shoppers plan by. Proposal 75 (shipping text, so your OK). Sprint: 2E

### Low
1. Retired category names in 29 product descriptions ("part of Eco Happy's ... range") (41).
2. Product names with stray spaces or hyphens (42).
3. Exactly Rs 1,000 sits in both shipping tiers' wording (44).
4. 36 of the 42 live product answers are outside 40-60 words; 14 live products have 1 FAQ and 1 has 2.
5. 21 live product answers are one template that names no material and no part to plant. It covers five of the 9 live top products (73).
6. Two posts are signed "Abhishek Menon" while their byline and Article schema credit Jagruti (74).
7. No WebSite schema on the homepage (17).
8. /thank-you/ (noindex) is in the sitemap (18).
9. og:image width and height are missing sitewide (deferred on purpose; og:image:alt is present).
10. No IndexNow key; no sitemap `lastmod`.
11. Shipping & Returns shows "Last updated: 4 October 2026" with no schema date; About has neither (43).
12. Placeholder SKU '100' on the notebooks (19).
13. Homepage says "Three quick calculators" for four (`src/pages/index.astro:154`). Em dashes: 1 on the homepage, 4 on /impact-calculator/ (28).
14. Copy glitches (40), for example Plantable Flags "USE AND GROW , don't just use and throw."
15. Headings jump from h1 to h3 on 10 pages: homepage, both gifting pages, All products and the 6 category pages.
16. Unverified partner name "KNAG".
17. Repo hygiene (30). The 29 leftover `tmp_obj_*` files in `.git/objects` from 23 Sep are still there (harmless).
18. The founder's schema lists 2 of the 5 press pieces.
19. Plastic-rules post: "That window closes this month" (line 39) was written in September and now reads as October; the window ran to 30 September (49).
20. The "do seed pencils actually grow?" link goes to the blog index (50).
21. Textile post names its source but doesn't link it, and "which we wrote about last week" will date (29).
22. Lady Finger seed spec (52).
23. Christmas post mechanics (51).
24. Zero Waste Day post's undated opener and duplicate FAQ (53).
25. Raw markdown in the luxury-resorts FAQ (58).
26. Kites post: an Indian Express coverage claim that isn't in the press list, plus Instagram leftovers (60).
27. No visible sentence says Eco Happy and Happy Pencils are one business (61).
28. The Evil Eye rakhi shows literal asterisks (66).
29. Desk Calendar 2026 and Pawfect say they're "often paired with Desk Calendar 2024", a retired product (67).
30. Shared photos with loose alt text on the Sunshine Planner and Sunshine Hamper (65).
31. **From 10 Oct:** the Organization schema's `priceRange` is "₹99–₹2,999" (`src/layouts/BaseLayout.astro:64`), while live prices run from ₹75 (Sunflower Seed Rakhi) to ₹1,600 (Seed Pens, Set of 100). Update it when 20 is applied (your prices, your OK).
32. **New today: an FAQ promise the FAQs don't keep.** 38 of the 42 live product pages end with "See the FAQ below for sizing, care and bulk-order questions.", but no product FAQ has a sizing or care question. Examples: `products/newspaper-pencils-100-bulk.md:84`, `products/plantable-tricolour-flags-pack-of-30.md:105`. Proposal 77.

Site-monitor items not repeated here:
- no branded 404 page (Netlify's default "Page not found")
- /favicon.ico 404
- logo file weight
- security headers
- theme colour
- the invoice function's payment check
- the stale health-check script
- the stray `.git` folder at the top of your Araatrika folder
- `http://www.ecohappy.in` takes two hops to the bare domain

## Fact consistency (canonical fact → pages that agree / contradict / missing)
Checked on the live site (= today's build of GitHub `main`); Product schema read on all 46 product pages.

| Canonical fact (source) | Agree | Contradict | Missing / owner fact |
|---|---|---|---|
| Shipping Rs 100 up to Rs 1,000 · Rs 150 up to Rs 1,500 · free above (site.json + S&R) | FAQ; every product's shipping note; `shippingRate` on 46/46 offers matches its tier; llms.txt | none | homepage and /gifting/corporate/ say nothing; the 4 bulk pages are quoted on WhatsApp; Merchant Center settings (yours to check, Escalation 4) |
| Delivery 5-7 business days from dispatch (S&R; site.json says "5-7 business days across India") | FAQ; `transitTime` 5-7 on 46/46; llms.txt | **new: the price line on 38 product pages says "delivery in 5-7 business days across India" with no dispatch time (75)** | none |
| Dispatch 2-3 working days, "can vary depending on product availability" (S&R) | FAQ; `handlingTime` 2-3 (7 for the Paddy Toran, your 4 Oct call); product bodies "usually within 3 working days"; llms.txt | Pawfect: customised but "within 3 working days" (21c) | homepage hero "Dispatched in" is empty (1); **no order-by date for Diwali anywhere (70)** |
| One order ships to one address; separate orders for different addresses (S&R line 21) | S&R | none | no question heading (71); split shipping for bulk orders (owner) |
| Stock vs made to order (S&R) | 34 of the 38 live in-stock pages say "ships from stock"; the 4 bulk items are MadeToOrder with "about 3 days"; llms.txt | Pawfect calendar (21c) | Pawfect print time (owner) |
| Returns: none; defects via support; missing items with a photo within 12 h (S&R) | FAQ; Terms §5; llms.txt; `MerchantReturnNotPermitted` on 46/46 | none | no heading phrased as the damaged/missing question |
| International: priced by destination and weight, confirm on WhatsApp (FAQ) | Customisation; llms.txt; schema ships to IN only | none | S&R doesn't mention international |
| Payment: Razorpay cards, UPI, net banking (FAQ) | Terms; llms.txt; checkout functions see the keys since about 11:54 UTC today | not yet tested end to end (High 7); a paid order's delivery address is saved only by the unregistered "orders" form (High 3) | COD (owner) |
| Bulk minimum depends on product; 50- and 100-unit sets (FAQ) | product pages; kites "Minimum order: 10 units" = one set | homepage card says /gifting/corporate/ gives the MOQ (59) | /gifting/corporate/ |
| Custom lead time about 3 days after WhatsApp confirmation (bulk pages) | the 2025 corporate guide ("a few days longer than in-stock items") | homepage card (59), recycled-claim post (56e) and Diwali post (63d) all say /gifting/corporate/ has lead times | 500+ runs and sample time; the Diwali logo-order cut-off (owner) |
| GST invoice on request, GSTIN 27BSBPK1519C1Z8 | product pages; footer; llms.txt | none | no FAQ question (15) |
| Contact: one WhatsApp number; email hi@ecohappy.in | 226/226 direct `wa.me` links on the 79 live pages use the same number (plus the one business short link); no raw phone digits in visible text | none | the email has no MX (Critical) |
| Packaging: "We pack orders in paper and use plastic only when it can't be avoided" (homepage + About) | recycled-claim post FAQ 5; Diwali post line 53; llms.txt | none | exact materials (owner) |
| Who makes the products (site.json, llms.txt, FAQ "We manufacture what we sell") | pencils, diaries, seed paper, bags; the toran's two makers (your 4 Oct OK) | "hand-made by Eco Happy's women-led team" on cutlery, infuser, toothbrush, scrub pads; shop intros; S&R line 27; footer tagline (36, 69) | which items are bought in (owner) |
| Seed pencil: newspaper body, graphite core, seed capsule (`seed-pencils-set-of-4-boxes` specs) | that page | /faq/ "instead of graphite lead" (33); six pencil/pen pages "100% Recycled Newspaper" (48); recycled-claim post FAQ 5 (56d) | plain pencils' core; pen refill (owner) |
| Calendar paper (no canonical source yet) | none | Desk Calendar 2026: "tree-free agri-waste paper" vs "100% recycled newspaper and cotton pulp" (72); Pawfect: "tree-free agri-waste paper" vs "recycled paper with a seed paper cover" (21b) | the paper type (owner) |
| Brand: Eco Happy (legal name Araatrika; also Happy Pencils) | schema `name`/`legalName`/`alternateName`; footer; llms.txt; /customisation/ "157 Google reviews for Happy Pencils (Eco Happy)" | none | no plain sentence (61); GBP and WhatsApp still "Happy Pencils" |
| Press (site.json: Citizen Matters, LBB Pune, The EarthView, Sororedit, eChai) | About recognition list | kites post's Indian Express claim (60) | the article link and date (owner) |
| Post authorship (`author:` field → byline + Article schema) | 14 of the 16 posts | Christmas post and 2025 news post signed "Abhishek Menon" (74) | who wrote them (owner) |
| Price range (live catalogue: ₹75-₹1,600) | Product schema on every page | Organization `priceRange` "₹99–₹2,999" (Low 31) | none |
| Sourced figures in posts | plastic-rules post (Down To Earth, 1 Sep 2026); textile post (Ministry of Textiles, Mar 2026); recycled-claim post's Redseer figures (The Week, 18 Sep 2026); Diwali post's Nagpur figures (Nagpur Today, 3 Nov 2024), SEBI BRSR and Companies Act s.135 | recycled-claim post: CSE's figure credited to the CPCB (56i), 41,544 as a current count (56j); Diwali post: NITI Aayog's 2020 estimate given as yearly (63c); plastic-rules post: "That window closes this month" (49) | links in both Diwali-season posts |

## Question coverage (43 questions: 19 answered · 14 partial · 3 contradicted · 7 unanswered)
Mapping refreshed in `growth/question-bank.md`. No page changed since 7 October, so no status moved.
- **Added:** "What are good eco-friendly Diwali gifts for employees under Rs 500?" (UNANSWERED). It comes from the OS buyer-query list, and Pocket HRMS ranks with an "Under 500" heading. 32 of the 38 in-stock products cost under Rs 500 before shipping, so the answer needs no new fact (proposal 76).
- **Contradicted (3):**
  - in stock or made to order (Pawfect, 21c)
  - what the pencils are made from (33, 48, 56d)
  - what the desk calendar is made of (72, 21b)
- **Unanswered (7):**
  - cash on delivery
  - seed shelf life
  - sustainable wedding return gifts (guide due 31 Oct)
  - plastic-free Children's Day gifts (8 days past publish-by; Monday's run can now commit it)
  - 2027 calendars, planners and hampers
  - the last day to order for Diwali delivery (70; 12 days to the suggested 23 October)
  - Diwali gifts for employees under Rs 500 (76)
- **Partial (14):**
  - Eco Happy vs Happy Pencils
  - damaged or missing items
  - GST invoice
  - how to plant a seed pencil
  - what seed paper is made of
  - really plastic-free?
  - custom-order lead time
  - samples before a bulk order
  - kids' birthday return gifts (35-word post)
  - how to plant a seed rakhi
  - choosing seeds for a bulk order
  - Diwali gifts for employees
  - the last date for Diwali logo orders
  - shipping to several addresses

Answer-block check: all 13 /faq/ answers sit under a heading phrased as the question and answer it in the first sentence or two. FAQPage `dateModified` 2026-09-23 matches the visible "Last updated: 23 September 2026". /gifting/corporate/ and /gifting/seasonal/ still have no question headings; that is the biggest gap for October buyers, and proposals 70 and 76 would start filling it.

## Citability scorecard — products
From the script (unchanged since 9 Oct). All 42 live products have SKUs, alt text on every image and in-range SEO titles. The script's Green column misses the vague claims listed under High (it only catches sentences that name no material), so read the two together. A † after the answer length marks the template answer (Low 5, proposal 73).

| Product | Answer | Words | Imgs | Alt | ≥800px | FAQ | SKU | SEO T/D | Green | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| advanced-mandala-book-with-colour-pencils (retired) | 28w | 138 | 2 | 2/2 | ✗ | 1 | ✓ | T/D | 0 | close |
| bamboo-toothbrush-set-of-2 | 25w | 84 | 4 | 4/4 | ✓ | 1 | ✓ | T/D | 0 | close |
| beginners-mandala-book-with-colour-pencils (retired) | 28w | 140 | 2 | 2/2 | ✗ | 1 | ✓ | T/D | 0 | close |
| checkerboard-planner-2026 | 35w† | 171 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | ready |
| customised-seed-pencils-100-bulk | 40w† | 161 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | 0 | ready |
| customised-seed-pencils-50 | 37w† | 171 | 3 | 3/3 | ✗ | 4 | ✓ | T/D | 0 | ready |
| cutlery-kit | 18w | 115 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close |
| desk-calendar-2024 (retired) | 35w | 50 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | close |
| desk-calendar-2026 | 35w† | 174 | 5 | 5/5 | ✓ | 3 | ✓ | T/D | 0 | ready |
| diy-animal-keychain-kit | 16w | 115 | 4 | 4/4 | ✓ | 1 | ✓ | T/D | 0 | close |
| foldable-cloth-bag | 26w | 132 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close |
| furbaby-premium-gift-box | 16w | 173 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | ready |
| grow-me-kit | 40w | 203 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | 0 | ready |
| mandala-book | 33w | 139 | 2 | 2/2 | ✗ | 3 | ✓ | T/D | 0 | close |
| mandala-books-set-with-colour-pencils (retired) | 18w | 156 | 2 | 2/2 | ✗ | 1 | ✓ | T/D | 0 | close |
| multicolour-laptop-sleeve | 22w | 171 | 2 | 2/2 | ✓ | 2 | ✓ | T/D | 0 | close |
| newspaper-pencil-box-set-of-2 | 21w | 157 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | ready |
| newspaper-pencils-100-bulk | 21w | 130 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close |
| paddy-toran | 53w | 175 | 2 | 2/2 | ✓ | 5 | ✓ | T/D | 0 | close |
| pawfect-pet-desk-calendar-2026 | 37w† | 186 | 3 | 3/3 | ✓ | 4 | ✓ | T/D | 0 | ready |
| plant-me-diary-a5 | 37w† | 145 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | close |
| plantable-coasters-30-units | 36w† | 174 | 3 | 3/3 | ✓ | 3 | ✓ | T/D | 0 | ready |
| plantable-kites-set-of-10 | 38w† | 163 | 2 | 2/2 | ✓ | 3 | ✓ | T/D | 0 | close |
| plantable-tricolour-flags-pack-of-30 | 37w† | 155 | 5 | 5/5 | ✗ | 3 | ✓ | T/D | 0 | ready |
| recycled-paper-notebook-set-of-2 | 23w | 131 | 3 | 3/3 | ✗ | 1 | ✓ | T/D | 0 | close |
| reusable-tea-infuser | 26w | 144 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close |
| scrub-pads-set-of-4 | 36w | 129 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close |
| seed-balls-set-of-10 | 38w† | 166 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | ready |
| seed-paper-a4-set-of-4 | 39w† | 214 | 3 | 3/3 | ✓ | 4 | ✓ | T/D | 0 | ready |
| seed-pencils-set-of-4-boxes | 50w | 215 | 3 | 3/3 | ✓ | 5 | ✓ | T/D | 0 | ready |
| seed-pens-100-bulk | 38w† | 171 | 3 | 3/3 | ✓ | 4 | ✓ | T/D | 0 | ready |
| seed-pens-set-of-10 | 36w† | 180 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | ready |
| seed-rakhi-evil-eye-band | 36w† | 161 | 4 | 4/4 | ✗ | 3 | ✓ | T/D | 0 | ready |
| seed-rakhi-festive-kit | 37w† | 152 | 1 | 1/1 | ✓ | 4 | ✓ | T/D | 0 | close |
| seed-rakhi-lady-finger | 36w† | 154 | 3 | 3/3 | ✗ | 3 | ✓ | T/D | 0 | ready |
| seed-rakhi-pumpkin | 35w† | 149 | 3 | 3/3 | ✗ | 3 | ✓ | T/D | 0 | close |
| seed-rakhi-spinach-and-bittergourd | 36w† | 152 | 3 | 3/3 | ✗ | 3 | ✓ | T/D | 0 | ready |
| seed-rakhi-sunflower | 35w† | 149 | 2 | 2/2 | ✓ | 3 | ✓ | T/D | 0 | close |
| sunshine-hamper-2026 | 35w† | 163 | 3 | 3/3 | ✓ | 3 | ✓ | T/D | 0 | ready |
| sunshine-planner-2026 | 35w† | 177 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | ready |
| travel-kit | 46w | 129 | 5 | 5/5 | ✓ | 4 | ✓ | T/D | 0 | close |
| upcycled-bedsheet | 24w | 112 | 4 | 4/4 | ✓ | 1 | ✓ | T/D | 0 | close |
| upcycled-cloth-bags-set-of-10 | 37w | 168 | 1 | 1/1 | ✓ | 1 | ✓ | T/D | 0 | close |
| upcycled-cloth-bags-set-of-5 | 37w | 168 | 1 | 1/1 | ✓ | 1 | ✓ | T/D | 0 | close |
| upcycled-diary-a5 | 49w | 126 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | 0 | close |
| upcycled-patchwork-fabric | 15w | 275 | 5 | 5/5 | ✓ | 1 | ✓ | T/D | 0 | ready |

Today's hand-read of two random products and one guide:
- **newspaper-pencils-100-bulk:** its 21-word answer ("...is a plastic-free product hand-made by Eco Happy's women-led team in Pune. 100% Recycled Newspaper.") doesn't say whether these are plain or seed pencils, or who they're for. It also carries the pencil-material wording (48) and the unkept FAQ promise (77).
- **plantable-tricolour-flags-pack-of-30:** it uses the template answer (73) and the truncated meta description (34), and names no paper in its specs.
- **The recycled-claim post:** it confirmed 56(d), (e), (i), (j) and the now-false 56(k).

## Citability scorecard — guides
From the script. Its answer-block test passes every post. Read by hand, these don't answer their title question: the openings of both Diwali-season posts (56(a), 63(a)), the Christmas post (for its 13 Nov refresh) and the zero-waste-birthday stub (needs a rewrite). Stats = numbers or named sources per 100 words. The two "redirect" rows are the draft posts that are still built and indexable (Medium 19, proposal 62).

| Guide | Action | Answer block | Words | Stats | Desc len | Cover | Verdict |
|---|---|---|---|---|---|---|---|
| 5-personalized-gifting-ideas-for-this-christmas (signed "Abhishek Menon", 74) | keep | ✓ | 455 | 0.4/100w | 138 | ✓ | close |
| 7-best-ways-to-stay-motivated-as-a-small-busines | redirect | n/a | 648 | n/a | n/a | n/a | redirect |
| can-you-trust-the-recycled-claim-on-your-diwali- | keep | ✓ | 625 | 2.7/100w | 149 | — | close |
| diwali-gifts-and-hampers-why-eco-friendly-matter | keep | ✓ | 713 | 2.1/100w | 134 | — | close |
| embracing-sustainability-top-eco-friendly-corpor (titled "for 2025") | keep | ✓ | 342 | 0.0/100w | 123 | — | needs work |
| how-small-businesses-can-reduce-their-carbon-foo | keep | ✓ | 359 | 0.0/100w | 130 | ✓ | close |
| international-zero-waste-day | keep | ✓ | 230 | 0.4/100w | 122 | ✓ | close |
| plantable-kites-soaring-high | keep | ✓ | 111 | 0.9/100w | 137 | ✓ | close |
| positive-environmental-news-of-2025 | redirect | n/a | 346 | n/a | n/a | n/a | redirect |
| sustainable-stationery-for-luxury-resorts-across | keep | ✓ | 118 | 0.0/100w | 133 | — | needs work |
| the-70-percent-textile-recovery-number-behind-yo | keep | ✓ | 783 | 3.1/100w | 151 | — | close |
| the-truth-about-sustainable-products-what-s-real | merge | ✓ | 302 | 1.0/100w | 139 | ✓ | close |
| understanding-sustainable-labels-materials-and-m | merge | ✓ | 287 | 0.0/100w | 125 | ✓ | close |
| what-are-sustainable-gifts-why-they-matter-more- | keep | ✓ | 736 | 0.3/100w | 129 | — | close |
| what-indias-2026-plastic-rules-mean-for-corporat | keep | ✓ | 740 | 3.5/100w | 145 | — | close |
| zero-waste-birthday-gifts | keep | ✓ | 35 | 0.0/100w | 140 | stock | close |

## Redirect coverage (45/45 products · 12/12 guides · 13/13 pages · 0 chains · 0 dead targets)
- **Script:** 92 `_redirects` lines checked.
- **Live walk this morning:** all 83 fixed-path rules return a single 301 to a page that returns 200.
- **Wildcard spot checks:** each went to the right place in one hop:
  - old Wix `/blog/...` → /blogs/
  - `/post/international-zero-waste-day` → its post
  - `/product-page/happy-pencils-100-units-bulk-buy` → /shop/newspaper-pencils-100-bulk/
- **Hosts:** www goes to the bare domain in one 301, and http to https in one 301. `http://www` takes two hops (site-monitor item).
- **Legacy domain:** the happypencils.in host rules wait for that domain to leave Wix. The old site still serves its own pages (200); cutover is 19 Nov, 39 days away.
- **Private files:** none is reachable. `/growth/config.md`, `/growth/`, `/reports/`, `/question-bank.md`, `/orders.csv`, `/.env` and `/.git/HEAD` all return 404.

## Content-queue additions (written to growth/content-queue.md)
- **Seasonal table refreshed (today 11 Oct, 6-week horizon to 22 Nov):**
  - **Diwali 8 Nov (28 days): OVERDUE.**
    - 63(a) turns false tomorrow, and 56(k) is already false.
    - The order-by date (70; Fri 23 Oct suggested) is 12 days away.
    - The main corporate guide still says 2025 (68).
    - Weekly scan: listicles without prices or dates own the Diwali corporate queries.
  - **Children's Day 14 Nov:** 8 days past publish-by and needs no owner facts. The git lock is gone, so Monday's weekly run can commit it. Brown Living's 2024 post holds 3 results with no prices or FAQ.
  - **Wedding guide by 31 Oct (20 days):** the SERP is editorial, with no per-unit prices.
  - **Christmas refresh by 13 Nov (33 days):** 51 and 74 first.
  - **2027 editions (owner decision):** UK seed calendars and Isha Life's plantable calendar now show; still no Indian maker's 2027 page.
  - **Sankranti:** enters the look-ahead on 22 Oct (60 first).
- **New 11 Oct section:** the weekly competitor scan (13 queries, with who ranks and why), proposals 75-77, the git lock removed, Merchant Center added, 1 question added.

## What's already strong
- **Pipeline:** the public site is byte-identical to GitHub `main`, and the site builds clean (83 pages). Commits are unblocked again.
- **Page basics:** every indexable page has:
  - a 30-60 character title and a 120-160 character description
  - a self-referencing canonical
  - exactly one H1
  - complete Open Graph/Twitter tags (apart from og:image size, deferred)
- **Schema:** valid JSON-LD on all 84 built pages (270 blocks, 0 errors).
  - Organization + LocalBusiness with the canonical Pune address on every page.
  - Product schema on all 46 product pages: the visible price (paise included), availability matching the product file, the right shipping tier, 5-7 day transit, 2-3 day handling, the no-returns policy, and no copied ratings. That is what Merchant Center reads from the site.
  - Article + Breadcrumb on all 16 posts.
  - FAQPage on 63 pages (199 questions), each matching the visible text.
- **AI access:** robots.txt allows everyone. 12 crawler user agents got 200 on /faq/, a product page and llms.txt (36 of 36): GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, Googlebot, bingbot, Applebot. llms.txt is current: all 13 links resolve to indexable pages, and its shipping, dispatch, stock and returns lines match the policy pages.
- **Search and shopping:**
  - Search Console Domain property verified, and the sitemap submitted to Google and Bing (your 7 Oct work).
  - **Merchant Center added and the Razorpay keys set in Netlify (your 11 Oct work).**
- **Contact and images:** one WhatsApp number on all 226 direct links, no phone digits in visible text, and all 661 live `<img>` tags carry an alt attribute.
- **Content:** the plastic-rules post (3.5 sourced figures per 100 words) and the textile post (3.1) are the most citable pages on the site. The recycled-claim post (2.7) and the Diwali post (2.1) join them once 56 and 63 are applied.

## Next-action recommendation
1. **Owner, today, about 15 minutes, in Netlify** (3F, 3E, 3G). The Razorpay keys are already in.
   - click "Enable form detection"
   - add the mail records for hi@ecohappy.in (or reply "use contact@happypencils.in")
   - then click Trigger deploy once
   - then place one real test order and check that it reaches Razorpay and Netlify's Forms

   That makes checkout provably work before Google reviews your products in Merchant Center, keeps every paid order's delivery address, and turns on enquiries and email for the last four weeks before Diwali.
2. **Owner, one reply** (3A, 2G, 2E):
   - your Diwali date for 70 (Friday 23 October suggested)
   - "OK 56, 63, 70" plus the no-new-facts batch below
   - "OK 20" (retired products out of stock)
   - your picks for the under-Rs 500 list (76)

   The next run applies everything in one commit, now that the lock is gone, and you push once. Answer engines then get a dated, quotable "when should I order?" answer and a price-band answer while Diwali searches peak.
3. **Owner, in Merchant Center and Search Console** (3G):
   - match the shipping and returns settings and leave out the 8 products in Escalation 4
   - look at "Needs attention" in two or three days
   - in Search Console, request indexing for /, /shop/, /gifting/corporate/, /faq/ and the Diwali post, if not done; Google hasn't shown any ecohappy.in page in today's searches yet

## Proposed edits waiting for your OK (exact before → after)
Reply with the numbers you approve. Items marked [fill in] or [confirm] need a fact from you first. Claude applies everything approved in one batched commit, and you then push once.

**Still open from earlier reports:** 1, 12, 14-20, 21b-f, 23, 28-30, 33, 34, 36, 38, 40-45, 47-74. Exact text is in:

| Proposals | Report |
|---|---|
| 1-19 | `citability-2026-09-28.md` |
| 20-38 | `-10-01.md` |
| 21g, 39-43 | `-10-02.md` |
| 44-46 | `-10-03.md` |
| 47-50 | `-10-04.md` |
| 51-57, 21c | `-10-05.md` |
| 56(i)-(k), 58-62 | `-10-06.md` |
| 56(i) updated, 63-67 | `-10-07.md` |
| 68-71 | `-10-08.md` |
| 72-74 | `-10-09.md` |

Line numbers are unchanged. Several older reports (09-28, 10-02, 10-03) have been moved to iCloud: opening them on your Mac downloads them again.

**No-new-facts batch to approve first:** 1, 12, 14, 17, 18, 28, 33, 40-42, 44, 45, 49-55, 56 (all but (d) and the cover photo), 58, 59, 60 (the caption leftovers), 61, 62, 63 (all but the cover photo), 64, 66, 67, 69, 73, 77. Both Diwali-season posts are live, so applying 56 and 63 also moves their `dateModified`.

**Time-critical, repeated here so you don't need the older files:**
- **63(a)**, `guides/diwali-gifts-and-hampers-why-eco-friendly-matters.md:33`. False from Monday 12 October.
  - Before: "Diwali is a little over four weeks away, and gift and hamper shopping is already picking up. Most people pick by how a hamper looks in photos, and most procurement teams pick by price per unit."
  - After: "An eco-friendly Diwali gift or hamper names its material (seed paper, kraft, cloth or steel) and comes in packaging that matches the claim. It matters more for a corporate order than a personal gift, because one packaging choice repeated across hundreds of hampers becomes real waste in the week after Diwali, which falls on 8 November 2026. Most people pick a hamper by how it looks in photos, and most procurement teams pick by price per unit."
  - The first two sentences are a 57-word answer block, built only from the post's own section on what eco-friendly should mean.
- **56(k)**, `guides/can-you-trust-the-recycled-claim-on-your-diwali-gift.md:51`. False since 8 October.
  - Before: "...no practical way to check one before Diwali, a little over a month away now."
  - After: "...no practical way to check one before Diwali on 8 November."
- **70: When to order for Diwali delivery** [confirm the date]. Add it to `pages/faq.md` after "How long does delivery take?" (after line 38), and put the same answer on /gifting/seasonal/.
  - Heading: "## When should I order for delivery before Diwali?"
  - Answer (53 words): "Order by Friday 23 October for delivery before Diwali on Sunday 8 November. We dispatch within 2 to 3 working days and delivery within India takes 5 to 7 business days, so allow up to two working weeks. Logo and bulk orders take a few days longer, so message us on WhatsApp first."
  - Why 23 October: it is the latest order date that still arrives by Friday 6 November under your own published maximums (dispatched by Wednesday 28 October, then 7 business days in transit). Choose an earlier date if couriers slow down before Diwali.
  - Move the /faq/ "Last updated" line, and remove or roll this answer forward after 8 November.
- **20** (retired products' availability, your field; exact text in `citability-2026-10-01.md`). Google's product crawler can read these four pages, and they say In Stock with a price while the page says "no longer available". With Merchant Center on, approve it now.

**New today:**

75. **Say dispatch time in the product pages' delivery line** (shipping text, so your OK).
    - `src/pages/shop/[slug].astro:175`. Before (as shown on 38 product pages): "+ ₹100 shipping · delivery in 5-7 business days across India" (or "Free shipping · delivery in 5-7 business days across India"). After: "+ ₹100 shipping · dispatched in 2 to 3 working days, then delivered in 5-7 business days across India" (same change after "Free shipping").
    - In the template: replace `delivery in {site.shipping?.deliveryEstimate || '5-7 business days across India'}` with `dispatched in {site.shipping?.dispatchDays || '2 to 3 working days'}, then delivered in {site.shipping?.deliveryEstimate || '5-7 business days across India'}`. Proposal 1 (`citability-2026-09-28.md`) adds `"dispatchDays": "2 to 3 working days"` to `site.json` for the homepage hero, so approving 1 and 75 together makes both lines read from the same value.
    - Why: /faq/ and Shipping & Returns both say dispatch comes first, so the current line understates delivery by up to 3 working days.
76. **Answer "Diwali gifts for employees under Rs 500" on /gifting/corporate/** [choose the products] (content: `src/content/pages/gifting-corporate.md`; page template: `src/pages/gifting/[slug].astro`).
    - Add heading: "## What can we give employees for Diwali under ₹500?"
    - Answer (60 words, no prices typed into the text): "Most of the products in our shop cost under ₹500 each before shipping, so a ₹500-per-person Diwali budget has plenty of choice, from seed pencils and seed pens to an upcycled diary or a grow kit. The list below comes straight from our shop, so prices stay current. For bulk quantities or a logo, message us on WhatsApp for a per-unit quote."
    - Below it, a product list that reads each item's price from its product file, so it never drifts. A small template addition (design-studio) that only shows the products you pick.
    - Suggested picks from the 32 in-stock items under ₹500:
      - Seed Pencils, Set of 4 boxes
      - Seed Pen, Set of 10
      - Plant Me Diary A5
      - Upcycled Diary A5
      - Grow Me Kit
      - Seed Balls, Set of 10
      - Plantable Coasters (30 units)
      - Travel Kit
      - Foldable Cloth Bag
      - The Happy Mandala Book
    - Leave out the rakhis and the 2026 calendars and planners.
    - Fact check: 32 of the 38 in-stock live products are priced under ₹500 in their Product schema today (₹75 to ₹499), so "most" is true. Orders under ₹1,000 pay ₹100 shipping, per /faq/.
77. **Drop an FAQ promise the FAQs don't keep** (product descriptions, so your OK). On the 38 live product pages that end their description with "See the FAQ below for sizing, care and bulk-order questions." (for example `products/newspaper-pencils-100-bulk.md:84` and `products/plantable-tricolour-flags-pack-of-30.md:105`):
    - Before: "...it's often paired with [X] and [Y]. See the FAQ below for sizing, care and bulk-order questions."
    - After: "...it's often paired with [X] and [Y]." (delete the last sentence; the FAQ section follows directly).
    - The Happy Mandala Book's version ("what's included and bulk-order questions") is accurate and stays.

Sources checked this run:
- [Google Merchant Center Help, 27 May 2026: Insights for AI-powered shopping experiences coming soon](https://support.google.com/merchants/answer/17117204)
- [Google Merchant Center Help: Onboarding guide](https://support.google.com/merchants/answer/6363310)
- [Seer Interactive, 28 May 2026: What it takes to rank in Google's AI Overviews in 2026](https://www.seerinteractive.com/insights/what-it-takes-to-rank-in-googles-ai-overviews-in-2026-is-not-what-you-think)
- [t2online, 7 Apr 2026: Gemini, Search and Circle to Search shopping upgrades in India](https://t2online.in/tech/tech-news/google-gemini--search-and-circle-to-search-get-major-shopping-upgrades-in-india/2004544)
- [Agile Regulatory, 10 Jul 2026: CPCB EPR plastic portal 2026 rule changes](https://www.agileregulatory.com/latest-updates/cpcb-epr-plastic-portal-2026-rule-changes)
- [Zaggle, 1 Sep 2025: 25 Sustainable Diwali Corporate Gift Ideas](https://www.zaggle.in/knowledge-hub/blog/25-sustainable-diwali-corporate-gift-ideas-that-employees-will-love)
- [Giftpack, 31 Aug 2026: Diwali corporate gifting 2026](https://blog.giftpack.ai/article/en-diwali-corporate-gifting-2026-india-global-teams)
- [Pocket HRMS: 50 Budget Corporate Diwali Gift Ideas for Employees](https://www.pockethrms.com/blog/corporate-diwali-gifts-for-employees/)
- [Brown Living, 14 Nov 2024: Eco-friendly gifts for children](https://brownliving.in/blogs/sustainable-living-journal/eco-friendly-gifts-for-children-sustainable-ideas-for-childrens-day)
- [The Bridge Chronicle, 27 Jul 2024: Your Pune-based Ultimate Gifting For The Upcoming Festival Season](https://www.thebridgechronicle.com/pune/your-pune-based-ultimate-gifting-for-the-upcoming-festival-season)
- [Haindavam: Diwali 2026-11-08](https://haindavam.org/festivals/diwali/2026-11-08/doha)

Relied on from earlier runs:
- [TechCrunch, 26 Sep 2026](https://techcrunch.com/2026/09/26/google-tests-buying-from-walmart-owned-flipkart-through-gemini-and-ai-mode-in-india/)
- [Down To Earth, Sunita Narain, 1 Sep 2026](https://www.downtoearth.org.in/waste/plastic-regime-needs-transparency)
- [Nagpur Today, 3 Nov 2024](https://www.nagpurtoday.in/diwali-delights-or-disaster-nagpurs-waste-collection-skyrockets-by-200-tonnes-in-just-two-days/)
- [NITI Aayog, Feb 2026](https://www.niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Waste.pdf)

Audit complete. Reply with which report-only items to fix.
