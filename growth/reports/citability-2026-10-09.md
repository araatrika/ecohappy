# Citability Audit — 2026-10-09

## Summary
Nothing changed on the site since yesterday: ecohappy.in still serves exactly GitHub `main` (`e8bb6eb`), byte for byte, so no commits are waiting and no push is needed. Nothing qualified for a mechanical fix, so this run made no commit. The two Criticals are unchanged (checkout can't take payments; hi@ecohappy.in can't receive mail), and yesterday's stale git lock is still in the repo, so Monday's weekly blog run won't be able to commit unless you delete it first. Today's hand checks found three gaps that were already there: the Desk Calendar 2026 page names two different papers, 21 plantable product pages share one template answer that never says what the product is made of, and two posts are signed "Abhishek Menon" while their byline and schema credit Jagruti.

Run notes: scheduled 03:31 UTC, fired 04:30 UTC. The Araatrika folder wasn't attached at the start; requesting it was granted at once. The daily knowledge.md log routine worked in the same folder at the same time again (it fetched from GitHub at 04:36:20 UTC and saved knowledge.md at 04:40 UTC). Mode A + B: the repo was copied to `$HOME/ehb` on your Mac (iCloud had offloaded `netlify.toml` and `LICENSE`, so both were downloaded again first, and `npm ci` ran fresh in the copy), built clean (83 pages), and `tools/ecohappy_citability_audit.py` ran on that build with live probes (raw output: `citability-2026-10-09-raw.txt`, line for line the same as yesterday's). **Deploy-freshness probe: passed.** All 79 sitemap pages at ecohappy.in, plus `sitemap-index.xml`, `sitemap-0.xml`, `robots.txt`, `llms.txt` and `site.webmanifest`, are byte-identical to today's build of `e8bb6eb`. Git: local `main` = GitHub `main` (checked with `git ls-remote`), 0 commits ahead; a dry-run push fails with "could not read Username for 'https://github.com'" (expected: you push); the stale `.git/index.lock` is still there (Escalation 1). Friday: no weekly competitor scan.

## Changes since yesterday (vs `citability-2026-10-08.md`)
- **Site: no change.** The same commit is live (`e8bb6eb`), 0 commits are waiting, and the script's output is identical (280 findings).
- **Still there:** the stale `.git/index.lock` (now 24 hours old). This morning's probes show both Criticals, the unregistered enquiry forms (High) and the two downloadable copies of the retired impact graphic (High) unchanged.
- **Dates getting close:** Diwali is 30 days away. The Diwali post's opening line "Diwali is a little over four weeks away" stops being true on Monday 12 October (63a). Friday 23 October, the order-by date suggested in proposal 70, is 14 days away. The plastic-rules post's "That window closes this month" has been out of date since 1 October (the CPCB's six months ran to 30 September), and today's search found no sign that the CPCB's verification guidelines are out (49).
- **New today (already on the site, found by today's hand checks):**
  - The Desk Calendar 2026 page, one of your top products, names two different materials: "printed on tree-free agri-waste paper" (its description, the Product schema description and line 97) and "Made from 100% recycled newspaper and cotton pulp" (line 100). Medium; proposal 72 [fill in].
  - 21 live plantable products, 5 of your 9 live top products among them, share one template answer: "X is a plantable, plastic-free product from Eco Happy's Pune workshop. Use it as intended, then plant it in soil...". It never says what the product is made of or which part to plant, so an answer engine has nothing specific to quote. Low; proposal 73 rewrites the two top products that need no new fact.
  - Two posts end "For Araatrika, Abhishek Menon" while their byline and Article schema say Jagruti Khabiya Jain: the Christmas post (live, listed on /blogs/) and the 2025 news post (left off /blogs/ but still indexable). Low; proposal 74 [confirm].
- **Question bank:** 41 → 42 questions (added "What is the plantable desk calendar made of?", CONTRADICTED); 19 answered · 14 partial · 3 contradicted · 6 unanswered.
- **Rules check:** TechCrunch (26 Sep 2026) confirms yesterday's evidence that Google is testing a Flipkart Buy button inside Gemini and AI Mode in India.

## Rules check (OS self-update protocol)
`RULES_LAST_VERIFIED` (29 Aug) is 41 days old and `os-update-2026-10-01.md` is still "STATUS: PROPOSED (not folded in)", so today's evidence goes here rather than into a second file. Searches: "Google Gemini AI Mode Flipkart buy button India rollout October 2026"; "CPCB guidelines verification registered environment auditors plastic waste management amendment rules 2026"; "ChatGPT shopping India merchants product feed Instant Checkout 2026".
- **Confirms yesterday's correction to item 5** ("agentic checkout is US-only"). TechCrunch (26 Sep 2026) reports a test of a Buy button on select Flipkart listings in Gemini and AI Mode in India that "takes them directly to a Flipkart checkout flow without leaving the AI interface". The test is limited to some users and mainly smartphones, electronics and accessories; Amazon listings appeared alongside without the button; "It is not clear what technology powers the test"; per one source, Google "plans to roll out the experience more broadly later in October". Google's only comment was that it is "always testing new features". Proposed OS text stays as written yesterday.
- **For the site (proposal 49):** the Plastic Waste Management (Amendment) Rules, 2026 were notified on 31 March 2026 and gave the CPCB six months to issue verification guidelines (Respose India, 8 Oct 2026). That article still describes the guidelines as required, not issued, and no search result showed them published. Proposal 49's wording ("until 30 September 2026") stays correct either way.
- **No change:** no source found showing ChatGPT's in-chat checkout open to Indian merchants (the only result was a secondary summary, eesel, last edited 5 Jun 2026, that mentions the US only). No CCPA/ASCI search today (checked 7 Oct). Folding the 1 Oct proposal in, with yesterday's correction to item 5, is your call.

## Escalations
1. **The stale git lock is still blocking commits (day 2).** `files/package/astro/.git/index.lock` (an empty file created 8 Oct at 04:35:19 UTC) is still there. Nothing needed committing today, so it didn't stop this run, but every commit fails until it's gone, including **Monday's weekly blog run** (12 Oct). This run doesn't delete files in your folder, so as your instructions say, I'm reporting it rather than working around it. Fix, in Terminal: `rm ~/Documents/Araatrika/files/package/astro/.git/index.lock`. To stop it coming back: give the daily knowledge.md log its own start time (today it again ran in the same minutes as this audit) and have it run git as `git --no-optional-locks ...`, since it only reads the history. Today's site audit (2 Critical · 7 High · 12 Medium · 27 Low, `site-audit-2026-10-09.md`, saved 04:56 UTC) agrees on both Criticals and lists the lock as its High 1.
2. **Checkout can't take payments (Critical, unchanged).** This morning's no-side-effect probe got "Payments are not configured yet — RAZORPAY_KEY_ID / RAZORPAY_KEY_SECRET are missing." (verify-payment says the same). Add both keys in Netlify (Site configuration, then Environment variables, with Functions in the scope), then Deploys, then Trigger deploy; no push is needed. Claude never handles keys.
3. **hi@ecohappy.in can't receive mail (Critical, unchanged).** Google's DNS this morning: no MX and no SPF for ecohappy.in (the google-site-verification TXT record is there). The address is a mailto link 85 times across all 79 live pages, including the missing-item instructions on Shipping & Returns and the Pawfect page's request for dog photos. Add the mailbox's MX and SPF records in Netlify DNS, or reply "use contact@happypencils.in" for a stopgap (happypencils.in has a Zoho mail server record).
4. **Enquiry forms (High, unchanged).** All 79 live pages still carry `data-netlify="true"`, so Netlify hasn't registered the forms. In Netlify, open Forms and click "Enable form detection", then use the same Trigger deploy as in 2.
5. **Push: none needed.** GitHub `main` = the live site = your local `main`.
6. **Diwali dates (time-sensitive).** Proposal 70 needs one reply: the last order date for delivery before Diwali (Friday 23 October fits your published dispatch and delivery windows and is 14 days away) and the last date for logo orders. Proposal 63(a) replaces the "a little over four weeks away" line, which turns false on Monday.
7. **Owner facts still needed:** cash on delivery; seed shelf life; the Diwali order-by dates above; lead time for 500+ units including the sample; price bands for 100, 250 and 500 units; can bulk buyers choose the seed; 2027 editions or retire the 2026 ones; the plain pencils' core and the seed-pen refill; planner and Pawfect paper type; which items are bought in (cutlery, infuser, toothbrush, scrub pads, Furbaby contents); Pawfect print time (21c); is anything in the Furbaby box plantable (57); Lady Finger rakhi seeds (52); rakhi soak step; laptop-sleeve size prices; the Indian Express kites article link and date (60); what's in the Sunshine Hamper (65); can one bulk order be split across addresses (71); are the 2025 guide's trends still true in 2026 (68). **New:** what paper the Desk Calendar 2026 is printed on (72); who wrote the two posts signed "Abhishek Menon" (74).
8. **Still open:** no Privacy Policy page although Terms promises one (`pages/terms.md:68`), while real visitors' details go through checkout and the forms; WhatsApp Business and the Google Business Profile are still named "Happy Pencils".

## Auto-fixed this run
- **None.** Every item on the skill's mechanical list passes on the live build: titles, descriptions, canonicals, Open Graph/Twitter tags, one H1 per indexable page, FAQPage schema matching the visible Q&As, `shippingDetails` and `hasMerchantReturnPolicy` on all 46 product offers, retired products noindexed and out of the sitemap, llms.txt current, no old-domain links, no missing redirects, no chains, no date or category drift. No commit was made, so no push is needed.
- Not applied because the rules don't cover them (unchanged): the homepage "Dispatched in" line (1), WebSite schema (17), taking /thank-you/ and the two draft posts out of the sitemap (18, 62), retired products' InStock (20; availability is your field), a schema date for Shipping & Returns (43), removing the impact graphics (64).
- Housekeeping (not site changes): `growth/question-bank.md` (1 question added, 4 rows annotated), `growth/content-queue.md` (seasonal table and a 9 Oct section), `growth/config.md` (one line); backups in `growth/backups/*.md.2026-10-09.bak`.

## Critical (2) / High (6) / Medium (18) / Low (31)
Script totals: 280 findings (Medium 107, Low 166, Info 7), the same lines as yesterday. Its 42 "image missing/empty alt" Mediums are the known false alarm: all 661 `<img>` tags on the live pages have an alt attribute, and the 163 empty ones are decorative duplicates inside hidden slider tracks or thumbnails inside gallery buttons that carry their own label. The groups below are the real issues.

### Critical
- **Checkout returns "Payments are not configured yet"** (`/.netlify/functions/create-order`, probe this morning). Fix: Escalation 2. Sprint: 3F
- **The published contact email can't receive mail (no MX, no SPF).** `src/data/site.json` (`email`), the footer on every page, `pages/faq.md:66`, `pages/shipping-and-returns.md:39`, `pages/contact.md:32`, and `products/pawfect-pet-desk-calendar-2026.md:101`, which asks buyers to email their dog photos there. Fix: Escalation 3. Sprint: 3E

### High
- **The Diwali gifts post is live with known errors, and its opening line goes stale on Monday.** `guides/diwali-gifts-and-hampers-why-eco-friendly-matters.md`: line 33 "Diwali is a little over four weeks away" is false from 12 October; line 39 gives NITI Aayog's estimate of all solid waste in **2020** as a current yearly municipal figure; line 53 says /gifting/corporate/ "covers lead times" (it has none); the Nagpur figures (line 37) are right but unlinked; FAQ 2 (line 21) says plantable gifts "skip the plastic-packaging ... questions". Fix: proposal 63 (exact text in `citability-2026-10-07.md`). Sprint: 3A
- **CSE's figure credited to the CPCB.** `guides/can-you-trust-the-recycled-claim-on-your-diwali-gift.md:41` and FAQ 2 (`:21`). Its source (Sunita Narain, Down To Earth, 1 Sep 2026) gives the CPCB-mandated rate for flexible plastic as Rs 1,500 a tonne and the CPCB's own cost estimate as Rs 4,000 a tonne; the Rs 4,000-6,000 range is CSE's research. Fix: proposal 56(i). Sprint: 3A
- **The enquiry forms are probably not being collected** (`data-netlify="true"` still served on 79/79 pages). Fix: Escalation 4. Sprint: 3F
- **The retired "Our Impact" graphic can be downloaded twice.** `https://ecohappy.in/assets/brand/home-impact-infographic-gemini-generated.jpg` and `https://ecohappy.in/assets/pages/our-story/image-2.png` both returned 200 this morning (100+ trees, 14+ badminton courts, 0.5+ tonnes: no impact-ledger row). No page links them. Fix: proposal 64. Sprint: 3B
- **The Pawfect calendar says it ships from stock** though it's printed with two photos of the buyer's own dog, and Shipping & Returns says customised orders are made to order (`products/pawfect-pet-desk-calendar-2026.md:105`). Fix: 21(c), with your print time. Sprint: 2A-2C
- **Vague green claims on live pages (unchanged).** The footer tagline on all 79 pages and the logo's alt text, "Plantable stationery and eco-friendly gifts, made in Pune by a women-led team since 2017" (`src/data/site.json:9`, 69); Zero Waste Day FAQ "leave no waste behind after use" (`guides/international-zero-waste-day.md:39`, 53); Christmas post "zero-waste alternatives that reduce your ecological footprint" and "Lets make this planet a better place" (`guides/5-personalized-gifting-ideas-for-this-christmas.md:66,82`, 51); kites "being kind to our planet!" (`products/plantable-kites-set-of-10.md:96`); patchwork "would otherwise end up in landfills", "eco-conscious touch", "embrace the eco-consciousness" (`products/upcycled-patchwork-fabric.md:89,95,99`); tea infuser "the ultimate tool for a plastic-free kitchen" (`products/reusable-tea-infuser.md:71`); Sunshine Planner "Crafted with zero-tree technology" (`products/sunshine-planner-2026.md:93`); Furbaby "a gift that gives back ... environmental impact" (`products/furbaby-premium-gift-box.md:69`); shop intros "N eco-friendly products, made by hand in our Pune workshop" (`src/pages/shop/index.astro:18`, `src/pages/shop/all-products/index.astro:14`) (all 54); hotel post "lower-impact" (`guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md:48`, 45); and, on a policy page you'd need to OK, Shipping & Returns "materials chosen for their environmental impact" (`pages/shipping-and-returns.md:27`). Sprint: 2A-2C / 3A

### Medium
1. **Homepage hero:** "Dispatched in" with nothing after it, and a "Shipping & returns" link with no address (`src/pages/index.astro:93,95`). Proposal 1. Sprint: 2E
2. **No Google Merchant Center listing.** Gemini and AI Mode in India answer shopping questions with listings from Google's Shopping Graph, which Merchant Center feeds, and Google is testing a Flipkart Buy button inside those answers (TechCrunch, 26 Sep 2026). The product pages already carry what a listing needs in their markup (name, photos, price, availability, SKU, shipping and returns). Set it up after the Razorpay keys work, or shoppers would land on a checkout that fails. Sprint: 3G
3. **Retired products' Product schema says InStock with a price** while the page says "no longer available" (desk-calendar-2024 and the 3 mandala sets with colour pencils; all noindexed and out of the sitemap). Proposal 20. Sprint: 2E
4. **No Privacy Policy page** although `pages/terms.md:68` points to one (Escalation 8). Sprint: 3E
5. **Contact page Wix leftovers:** raw "[ hi@ecohappy.in ](mailto: ...)" text and the old "LET'S STAY CONNECTED" block (`pages/contact.md:20-44`). Proposal 14. Sprint: 3E
6. **What the pencils are made from:** /faq/ "with a seed capsule at one end instead of graphite lead" (`pages/faq.md:30`) vs the seed-pencil page's "graphite core"; six pencil and pen pages say only "100% Recycled Newspaper" (48); the recycled-claim post's FAQ 5 adds a third wording (56(d)). Proposal 33. Sprint: 2G
7. **New today: what the Desk Calendar 2026 is made of.** `products/desk-calendar-2026.md`: "printed on tree-free agri-waste paper" in the description (lines 51-52, which is also the Product schema description) and line 97, but "Handcrafted: Made from 100% recycled newspaper and cotton pulp." on line 100; no `specs.material`. It's a top product in the season when corporate buyers order calendars, and the Pawfect calendar has the same two-paper problem (21b). Proposal 72 [fill in]. Sprint: 2A-2C
8. **"We cover lead times" promises the corporate page doesn't keep:** the homepage card "MOQ, branding, lead times and bulk pricing" (`src/pages/index.astro:213`), the recycled-claim post (`:53`) and the Diwali post (`:53`). Proposals 59, 56(e), 63(d). Sprint: 2G
9. **17 product meta descriptions cut off mid-sentence.** Proposal 34. Sprint: 2A-2C
10. **"Hand-made in Pune" / "made in-house" on items that may be bought in** (cutlery, infuser, toothbrush, scrub pads, the homepage "products made in-house" count, Shipping & Returns line 27) (36); Furbaby "plantable" with nothing plantable listed (57). Sprint: 2A-2C
11. **Buyer questions:** 6 unanswered and 14 partial (see Question coverage). With 30 days to Diwali, **no page gives an order-by date** for Diwali delivery (70), and /gifting/corporate/ still has no question headings. Sprint: 2G / 3A
12. **The main corporate-gifting guide still says 2025** (title, H1, description, FAQ 1) and holds the site's only answer to "How far in advance should I order for Diwali corporate gifting?" (FAQ 5: "Start the conversation before the last week of October"). Proposal 68. Sprint: 3A
13. **2026-edition calendars, planners and the Sunshine Hamper still In Stock** in October with no word on 2027 (owner decision). Sprint: 2A-2C
14. **Posts:** 8 published under 400 words; 9 under 1 number or named source per 100 words; 7 without a cover photo (both Diwali-season posts included); 1 stock cover. Sprint: 3A
15. **15 product descriptions under 150 words**, and 10 still end with the orphan "Yes, plant the seed-bearing part in soil..." paragraph (12). Sprint: 2A-2C
16. **Photography:** 8 live products have fewer than 3 photos and 8 have a photo under 800 px (for 4 it's the main photo: mandala-book, recycled-paper-notebook-set-of-2, seed-rakhi-lady-finger, seed-rakhi-pumpkin). Owner. Sprint: 2F
17. **Choices checkout can't take** (laptop-sleeve size, Festive Kit options, Pawfect pet name; 47). Sprint: 3F
18. **Wrong catalogue facts in the what-are-sustainable-gifts post** (55). Sprint: 3A

### Low
1. Retired category names in 29 product descriptions ("part of Eco Happy's ... range") (41).
2. Product names with stray spaces or hyphens (42).
3. Exactly Rs 1,000 sits in both shipping tiers' wording (44).
4. 36 of the 42 live product answers are outside 40-60 words; 14 live products have 1 FAQ and 1 has 2.
5. **New today: 21 live product answers are one template** ("X is a plantable, plastic-free product from Eco Happy's Pune workshop. Use it as intended, then plant it in soil, with water and a little sun, it can sprout depending on the season."; the two seed-pen pages drop "plastic-free"). It names no material and doesn't say which part to plant. Five of the 9 live top products use it: desk-calendar-2026, plant-me-diary-a5, customised-seed-pencils-100-bulk, sunshine-hamper-2026, seed-pens-set-of-10. Proposal 73 (two of them now; the rest after 72, 65, 48 and 21). Sprint: 2A-2C
6. **New today: two posts signed by someone other than their credited author.** `guides/5-personalized-gifting-ideas-for-this-christmas.md:84-86` and `guides/positive-environmental-news-of-2025.md:63-65` end "For Araatrika, Abhishek Menon", but both have `author: Jagruti Khabiya Jain`, which the byline and the Article schema show (with Jagruti's profile links). Proposal 74 [confirm]. Sprint: 3A
7. No WebSite schema on the homepage (17).
8. /thank-you/ (noindex) is in the sitemap (18).
9. The two draft posts (`draft: true`, marked "redirect" in your migration plan) are built, indexable and in the sitemap, though /blogs/ doesn't list them (62; fix ready, your call).
10. og:image width and height missing sitewide (deferred on purpose; og:image:alt is present).
11. No IndexNow key; no sitemap `lastmod`.
12. Shipping & Returns shows "Last updated: 4 October 2026" with no schema date; About has neither (43).
13. Placeholder SKU '100' on the notebooks (19).
14. Homepage "Three quick calculators" for four (`src/pages/index.astro:154`); em dashes: 1 on the homepage, 4 on /impact-calculator/ (28).
15. Copy glitches (40).
16. Headings jump from h1 to h3 on 10 pages (homepage, both gifting pages, All products and the 6 category pages).
17. Unverified partner name "KNAG".
18. Repo hygiene (30); the 29 leftover `tmp_obj_*` files in `.git/objects` from 23 Sep are still there (harmless).
19. The founder's schema lists 2 of the 5 press pieces.
20. Plastic-rules post: "That window closes this month" (line 39), written in September, now reads as October; the window ran to 30 September (49).
21. The "do seed pencils actually grow?" link goes to the blog index (50).
22. Textile post names its source but doesn't link it; "which we wrote about last week" will date (29).
23. Lady Finger seed spec (52).
24. Christmas post mechanics (51).
25. Zero Waste Day post's undated opener and duplicate FAQ (53).
26. Raw markdown in the luxury-resorts FAQ: "see the [impact calculator](/impact-calculator/)" shows its brackets on the page and in its FAQPage schema (`guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md:40`) (58).
27. Kites post: an Indian Express coverage claim that isn't in the press list, plus Instagram leftovers (60).
28. No visible sentence says Eco Happy and Happy Pencils are one business (61).
29. The Evil Eye rakhi shows literal asterisks (`products/seed-rakhi-evil-eye-band.md:93`) (66).
30. Desk Calendar 2026 and Pawfect say they're "often paired with Desk Calendar 2024", a retired product (67).
31. Shared photos with loose alt text on the Sunshine Planner and Sunshine Hamper (65).

Site-monitor items not repeated here: no branded 404 page, /favicon.ico 404, logo file weight, security headers, theme colour, the invoice function's payment check, the stale health-check script, and (new in today's site audit, its Medium 12) a stray `.git` folder at the top of your Araatrika folder.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
Checked on the live site (= today's build of GitHub `main`); Product schema read on all 46 product pages.

| Canonical fact (source) | Agree | Contradict | Missing / owner fact |
|---|---|---|---|
| Shipping Rs 100 up to Rs 1,000 · Rs 150 up to Rs 1,500 · free above (site.json + S&R) | FAQ; every product's shipping note; `shippingRate` on 46/46 offers matches its tier; llms.txt | none | homepage and /gifting/corporate/ say nothing; the 4 bulk pages are quoted on WhatsApp |
| Delivery 5-7 business days from dispatch (site.json + S&R) | FAQ; product pages; `transitTime` 5-7 on 46/46; llms.txt | none | none |
| Dispatch 2-3 working days, "can vary depending on product availability" (S&R) | FAQ; `handlingTime` 2-3 (7 for the Paddy Toran, your 4 Oct call); product pages "usually within 3 working days"; llms.txt | Pawfect: customised but "within 3 working days" (21c) | homepage hero "Dispatched in" is empty (1); **no order-by date for Diwali anywhere (70)** |
| One order ships to one address; separate orders for different addresses (S&R line 21) | S&R | none | no question heading (71); split shipping for bulk orders (owner) |
| Stock vs made to order (S&R) | 34 of the 38 live in-stock pages say "ships from stock"; the 4 bulk items are MadeToOrder with "about 3 days"; llms.txt | Pawfect calendar (21c) | Pawfect print time (owner) |
| Returns: none; defects via support; missing items with a photo within 12 h (S&R) | FAQ; Terms §5; llms.txt; `MerchantReturnNotPermitted` on 46/46 | none | no heading phrased as the damaged/missing question |
| International: priced by destination and weight, confirm on WhatsApp (FAQ) | Customisation; llms.txt; schema ships to IN only | none | S&R doesn't mention international |
| Payment: Razorpay cards, UPI, net banking (FAQ) | Terms; llms.txt | checkout errors until the keys are added (Critical) | COD (owner) |
| Bulk minimum depends on product; 50- and 100-unit sets (FAQ) | product pages; kites "Minimum order: 10 units" = one set | homepage card says /gifting/corporate/ gives the MOQ (59) | /gifting/corporate/ |
| Custom lead time about 3 days after WhatsApp confirmation (bulk pages) | the 2025 corporate guide ("a few days longer than in-stock items") | homepage card (59), recycled-claim post (56e), Diwali post (63d) all say /gifting/corporate/ has lead times | 500+ runs and sample time; the Diwali logo-order cut-off (owner) |
| GST invoice on request, GSTIN 27BSBPK1519C1Z8 | product pages; footer; llms.txt | none | no FAQ question (15) |
| Contact: one WhatsApp number; email hi@ecohappy.in | 226/226 direct `wa.me` links on the 79 live pages use the same number (plus the one business short link); no raw phone digits in visible text | none | the email has no MX (Critical) |
| Packaging: "We pack orders in paper and use plastic only when it can't be avoided" (homepage + About) | recycled-claim post FAQ 5; Diwali post line 53; llms.txt | none | exact materials (owner) |
| Who makes the products (site.json, llms.txt, FAQ "We manufacture what we sell") | pencils, diaries, seed paper, bags; the toran's two makers (your 4 Oct OK) | "hand-made by Eco Happy's women-led team" on cutlery, infuser, toothbrush, scrub pads; shop intros; S&R line 27; footer tagline "eco-friendly gifts, made in Pune" (36, 69) | which items are bought in (owner) |
| Seed pencil: newspaper body, graphite core, seed capsule (`seed-pencils-set-of-4-boxes` specs) | that page | /faq/ "instead of graphite lead" (33); six pencil/pen pages "100% Recycled Newspaper" (48); recycled-claim post FAQ 5 (56d) | plain pencils' core; pen refill (owner) |
| **New: calendar paper (no canonical source yet)** | none | Desk Calendar 2026: "tree-free agri-waste paper" vs "100% recycled newspaper and cotton pulp" (72); Pawfect: "tree-free agri-waste paper" vs "recycled paper with a seed paper cover" (21b) | the paper type (owner) |
| Brand: Eco Happy (legal name Araatrika; also Happy Pencils) | schema `name`/`legalName`/`alternateName`; footer; llms.txt; /customisation/ "157 Google reviews for Happy Pencils (Eco Happy)" | none | no plain sentence (61); GBP and WhatsApp still "Happy Pencils" |
| Press (site.json: Citizen Matters, LBB Pune, The EarthView, Sororedit, eChai) | About recognition list | kites post's Indian Express claim (60) | the article link and date (owner) |
| Post authorship (`author:` field → byline + Article schema) | 14 of the 16 posts | Christmas post and 2025 news post signed "Abhishek Menon" (74) | who wrote them (owner) |
| Sourced figures in posts | plastic-rules post (Down To Earth, 1 Sep 2026); textile post (Ministry of Textiles, Mar 2026); recycled-claim post's Redseer figures (The Week, 18 Sep 2026); Diwali post's Nagpur figures (Nagpur Today, 3 Nov 2024), SEBI BRSR and Companies Act s.135 | recycled-claim post: CSE's figure credited to the CPCB (56i), 41,544 as a current count (56j); Diwali post: NITI Aayog's 2020 estimate given as yearly (63c), both live; plastic-rules post: "That window closes this month" (49) | links in both Diwali-season posts |

## Question coverage (42 questions: 19 answered · 14 partial · 3 contradicted · 6 unanswered)
Mapping refreshed in `growth/question-bank.md`. No page changed since yesterday, so no status moved.
- **Added:** "What is the plantable desk calendar made of?" (CONTRADICTED: the Desk Calendar 2026 page gives two papers, and so does the Pawfect calendar; owner fact, proposal 72).
- **Contradicted (3):** in stock or made to order (Pawfect, 21c); what the pencils are made from (33, 48, 56d); what the desk calendar is made of (72, 21b).
- **Unanswered (6):** cash on delivery; seed shelf life; sustainable wedding return gifts (guide due 31 Oct); plastic-free Children's Day gifts (6 days past publish-by); 2027 calendars, planners and hampers; the last day to order for Diwali delivery (70; 14 days to the suggested 23 October).
- **Partial (14):** Eco Happy vs Happy Pencils; damaged or missing items; GST invoice; how to plant a seed pencil; what seed paper is made of; really plastic-free?; custom-order lead time; samples before a bulk order; kids' birthday return gifts (35-word post); how to plant a seed rakhi; choosing seeds for a bulk order; Diwali gifts for employees; the last date for Diwali logo orders; shipping to several addresses.

Answer-block check: all 13 /faq/ answers sit under a heading phrased as the question and answer it in the first sentence or two (FAQPage `dateModified` 2026-09-23 matches the visible "Last updated: 23 September 2026"). /gifting/corporate/ and /gifting/seasonal/ still have no question headings, the biggest gap for October buyers.

## Citability scorecard — products
From the script (unchanged since yesterday). All 42 live products have SKUs, alt text on every image and in-range SEO titles. The script's Green column misses the vague claims listed under High (it only catches sentences that name no material), so read the two together. A † after the answer length marks the template answer (Low 5, proposal 73).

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

## Citability scorecard — guides
From the script. Its answer-block test passes every post; read by hand, the openings of both Diwali-season posts, the Christmas post and the zero-waste-birthday stub don't answer their title question (56(a), 63(a); the Christmas post in its 13 Nov refresh; the birthday post needs a rewrite). Stats = numbers or named sources per 100 words. The two "redirect" rows are the draft posts that are still built and indexable (62).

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
From the script (92 `_redirects` lines it checks), plus a live walk this morning: all 83 fixed-path rules return a single 301 to a page that returns 200; spot checks of the wildcard rules sent old Wix `/blog/`, `/post/`, `/product-page/`, `/_partials/` and `/lightbox/` addresses to /blogs/, the matching post, /shop/ or the homepage in one hop; www goes to the bare domain in one 301. The happypencils.in host rules wait for that domain to leave Wix (the old site still serves its own pages; cutover 19 Nov, 41 days away). No private file is reachable: `/growth/config.md`, `/growth/`, `/reports/`, `/question-bank.md`, `/orders.csv`, `/.env` and `/.git/HEAD` all 404.

## Content-queue additions (written to growth/content-queue.md)
- **Seasonal table refreshed (today 9 Oct, 6-week horizon to 20 Nov):** Diwali 8 Nov (30 days) still OVERDUE: the Diwali post's opening line goes stale on Monday (63a), the main corporate guide still says 2025 (68), no page gives an order-by date (70; the suggested Fri 23 Oct is 14 days away), and /gifting/corporate/ Q&A is blocked on owner facts. Children's Day 14 Nov is 6 days past its publish-by date and needs no owner facts: suggested for the Mon 12 Oct weekly run, which can only commit once the git lock is deleted. Wedding guide by 31 Oct (22 days). Christmas refresh by 13 Nov (35 days; 51 and 74 first). 2027 editions: owner decision (72 settles the calendar's paper either way). The Sankranti kites refresh enters the look-ahead on 22 Oct (60 first).
- **New 9 Oct section:** proposals 72-74, the lock still blocking Monday's commit, the stale "window closes this month" line, 1 question added.
- No weekly competitor scan today (Sundays only).

## What's already strong
- **Pipeline:** the public site is byte-identical to GitHub `main`; the site builds clean on your Mac (83 pages).
- **Page basics:** every indexable page has a 30-60 character title, a 120-160 character description, a self-referencing canonical, exactly one H1 and complete Open Graph/Twitter tags (apart from og:image size, deferred).
- **Schema:** valid JSON-LD on all 84 built pages (270 blocks); Organization + LocalBusiness with the canonical Pune address on every page; Product schema on all 46 product pages with the visible price (paise included), availability matching the product file, the right shipping tier, 5-7 day transit, the no-returns policy and no copied ratings; Article + Breadcrumb on all 16 posts; FAQPage on 63 pages (199 questions), each matching the visible text, with /faq/'s `dateModified` matching its visible "Last updated: 23 September 2026".
- **AI access:** robots.txt allows everyone; 12 crawler user agents (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, Googlebot, bingbot, Applebot) got 200 on /faq/, a product page and llms.txt (36 of 36); llms.txt is current (all 13 links resolve to indexable pages; shipping, dispatch, stock and returns lines match the policy pages).
- **Search engines:** Search Console Domain property verified and the sitemap submitted to Google and Bing (your 7 Oct work).
- **Contact and images:** one WhatsApp number on all 226 direct links; no phone digits in visible text; all 661 live `<img>` tags carry an alt attribute.
- **Content:** the plastic-rules post (3.5 sourced figures per 100 words) and the textile post (3.1) are the most citable pages on the site; the recycled-claim post (2.7) and the Diwali post (2.1) join them once 56 and 63 are applied. The seed-pencil page's answer ("hand-rolled from waste newspaper with a seed capsule at one end ... sprout in one to three weeks") is the model for proposal 73.

## Next-action recommendation
1. **Owner, today, about 15 minutes:** in Terminal, delete the stale lock (Escalation 1) so Monday's blog run can commit; in Netlify, add the Razorpay keys, click "Enable form detection", add the mail records for hi@ecohappy.in (or reply "use contact@happypencils.in"), then Trigger deploy once. That turns on payments, enquiries and email for the last four weeks before Diwali. (3F, 3E)
2. **Owner, one reply:** your Diwali dates (the last order date for regular delivery, Friday 23 October suggested, and for logo orders), plus "OK 56, 63, 68-71, 73" and the no-new-facts batch below. Answer engines then get a dated, quotable "when should I order?" answer while Diwali searches peak, and the next run applies everything in one commit for you to push once. (3A, 2G)
3. **Owner, once payments work:** create a Google Merchant Center account for ecohappy.in and add the products from the website, so Eco Happy can appear in Google's Shopping tab and in Gemini and AI Mode shopping answers in India; in Search Console, request indexing for /, /shop/, /gifting/corporate/, /faq/ and the Diwali post if not done. (3G)

## Proposed edits waiting for your OK (exact before → after)
Reply with the numbers you approve. Items marked [fill in] or [confirm] need a fact from you first. Claude applies everything approved in one batched commit (once the git lock is gone), and you then push once.

**Still open from earlier reports** (exact text in `citability-2026-09-28.md` for 1-19, `-10-01.md` for 20-38, `-10-02.md` for 21g and 39-43, `-10-03.md` for 44-46, `-10-04.md` for 47-50, `-10-05.md` for 51-57 and 21c, `-10-06.md` for 56(i)-(k) and 58-62, `-10-07.md` for 56(i) updated and 63-67, `-10-08.md` for 68-71): 1, 12, 14-20, 21b-f, 23, 28-30, 33, 34, 36, 38, 40-45, 47-71. Line numbers are unchanged since yesterday.

**No-new-facts batch to approve first: 1, 12, 14, 17, 18, 28, 33, 40-42, 44, 45, 49-55, 56 (all but (d) and the cover photo), 58, 59, 60 (the caption leftovers), 61, 62, 63 (all but the cover photo), 64, 66, 67, 69, 73.** Both Diwali-season posts are live, so applying 56 and 63 also moves their `dateModified`. 63(a) is the most time-sensitive: its "a little over four weeks away" line is false from Monday 12 October.

**New today:**

72. **What paper is the Desk Calendar 2026 printed on?** [fill in] (`products/desk-calendar-2026.md`; the page gives two answers).
    - Line 97. Before: "A 2026 desk calendar printed on tree-free agri-waste paper, made for a desk that could use less throwaway paper." After: "A 2026 desk calendar printed on [paper], made for a desk that could use less throwaway paper."
    - Line 100. Before: "- Handcrafted: Made from 100% recycled newspaper and cotton pulp." After: "- Handcrafted: Made from [paper]." (or delete the bullet, since line 97 then says it).
    - Lines 51-52 (`seoDescription`, also the Product schema description). Before: "A 2026 desk calendar printed on tree-free agri-waste paper, hand-assembled in Pune. A plastic-free, tear-off desk accessory for the year ahead." After: the same sentence with [paper] in place of "tree-free agri-waste paper" (kept within 120-160 characters).
    - `specs` (after line 56): add `material: [paper]`, so the page's spec list says it too.
    - `answer` (lines 53-55). Before: "Desk Calendar 2026 is a plantable, plastic-free product from Eco Happy's Pune workshop. Use it as intended, then plant it in soil, with water and a little sun, it can sprout depending on the season." After (52 words plus the paper's name): "Desk Calendar 2026 is a 2026 desk calendar printed on [paper], with a stand you keep and reuse each year. Each month's page can be planted in soil; keep it watered and in some sun, and the seeds can sprout depending on the season. It's made in Pune by Araatrika's women-led production team."
    - If the Pawfect calendar uses the same paper, the same answer settles 21(b).
73. **Self-contained answers for two top products** (no new facts: every fact below is already on the same page). 21 live plantable products share one template answer; these two need nothing from you. The others follow once 72 (desk calendar), 65 (Sunshine Hamper contents), 48 (seed-pen refill) and 21 (Pawfect paper) are answered.
    - `products/plant-me-diary-a5.md:50-52` (`answer`). Before: "Plant Me Diary - A5 Notebook is a plantable, plastic-free product from Eco Happy's Pune workshop. Use it as intended, then plant it in soil, with water and a little sun, it can sprout depending on the season." After (59 words): "Plant Me Diary - A5 Notebook is an A5 diary made from 100% recycled paper, with seeds embedded in its cover. Write in it as usual, then plant the cover in soil once you're done; keep it watered and in some sun, and the seeds can sprout depending on the season. It's made in Pune by Araatrika's women-led production team."
    - `products/customised-seed-pencils-100-bulk.md:49-50` (`answer`). Before: "Customized Seed Pencils -Set of 100 (Bulk Buy) is a plantable, plastic-free product from Eco Happy's Pune workshop. Use it as intended, then plant it in soil, with water and a little sun, it can sprout depending on the season." After (58 words): "Customized Seed Pencils (Set of 100) are 100 seed pencils hand-rolled in Pune from recycled newspaper, each with a seed capsule at one end. They can carry your name, logo or message and are made to order, with a lead time of about 3 days. Once a pencil is too short to use, plant the stub in soil."
74. **Who wrote the two posts signed "Abhishek Menon"?** [confirm] Both end "For Araatrika, Abhishek Menon" but carry `author: Jagruti Khabiya Jain`, which becomes the byline and the Article schema author, with Jagruti's profile links attached.
    - `guides/5-personalized-gifting-ideas-for-this-christmas.md` (live, listed on /blogs/, due for its Christmas refresh by 13 Nov). If Jagruti is the author: delete lines 84-86 ("For [**Araatrika**](/)**,**", a blank line, "Abhishek Menon"). If Abhishek wrote it: line 6 Before: "author: Jagruti Khabiya Jain" After: "author: Abhishek Menon", **and** in `src/pages/blogs/[slug].astro:46` Before: "author: { '@type': 'Person', name: g.author, sameAs: site.founder.sameAs }," After: "author: { '@type': 'Person', name: g.author, ...(g.author === site.founder.name ? { sameAs: site.founder.sameAs } : {}) }," so Jagruti's profile links aren't attached to someone else.
    - `guides/positive-environmental-news-of-2025.md:63-65`: the same choice; approving 62 takes this draft post out of search anyway.

Sources checked this run: [TechCrunch, 26 Sep 2026: Google tests buying from Walmart-owned Flipkart through Gemini and AI Mode in India](https://techcrunch.com/2026/09/26/google-tests-buying-from-walmart-owned-flipkart-through-gemini-and-ai-mode-in-india/); [Respose India, 8 Oct 2026: EPR certificate fraud and plastic waste verification](https://www.resposeindia.com/post/epr-certificate-fraud-plastic-waste-verification); [eesel, last edited 5 Jun 2026: ChatGPT Instant Checkout 2026](https://www.eesel.ai/blog/chatgpt-instant-checkout-2026). Relied on from earlier runs: [Down To Earth, Sunita Narain, 1 Sep 2026](https://www.downtoearth.org.in/waste/plastic-regime-needs-transparency); [Nagpur Today, 3 Nov 2024](https://www.nagpurtoday.in/diwali-delights-or-disaster-nagpurs-waste-collection-skyrockets-by-200-tonnes-in-just-two-days/); [NITI Aayog, Feb 2026](https://www.niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Waste.pdf); [Google India blog, 7 Apr 2026](https://blog.google/intl/en-in/products/explore-communicate/new-ways-google-is-using-ai-to-make-shopping-easier/); [Corporate Professionals, 7 Apr 2026: PWM (Amendment) Rules, 2026](https://www.corporateprofessionals.com/regulatoryupdate/plastic-waste-management-amendment-rules-2026-strengthening-epr-recycled-content-and-reuse-obligations/).

Audit complete. Reply with which report-only items to fix.
