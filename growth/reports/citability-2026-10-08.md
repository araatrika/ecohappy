# Citability Audit — 2026-10-08

## Summary
Your 7 October push is live: ecohappy.in now serves exactly GitHub `main` (`e8bb6eb`), so the Diwali gifts post and the Pencil Box shipping fix are public and nothing is waiting to push. Nothing on the site needed a mechanical fix today, so this run made no commit. The two Criticals are unchanged (checkout can't take payments; hi@ecohappy.in can't receive mail), the Diwali post's known errors are now on a live page (High), and one new blocker appeared: a stale git lock file that showed up in the repo at 04:35 UTC, most likely left by one of the other routines running at the same time, will stop the next commit until it is deleted.

Run notes: scheduled 03:31 UTC, fired 04:32 UTC. The Eco Happy site audit and the daily knowledge.md log were held until the same minute, so three routines worked in the Araatrika folder at once. The folder was requested and granted at once. Mode A + B: the repo was copied to `$HOME/ehb` on your Mac (iCloud had offloaded part of `node_modules`, so a fresh `npm ci` ran there first), built clean (83 pages), and `tools/ecohappy_citability_audit.py` ran on that build with live probes (raw output: `citability-2026-10-08-raw.txt`, line for line the same as yesterday's). **Deploy-freshness probe: passed.** All 79 sitemap pages at ecohappy.in, plus `sitemap-index.xml`, `sitemap-0.xml`, `robots.txt`, `llms.txt` and `site.webmanifest`, are byte-identical to a fresh cloud build of GitHub `main` (`e8bb6eb`, read 04:34 UTC). Git: local `main` = GitHub `main`, 0 commits ahead; a dry-run push fails with "could not read Username for 'https://github.com'" (expected: you push); **new: a stale `.git/index.lock`** (Escalation 1). Thursday: no weekly competitor scan.

## Changes since yesterday (vs `citability-2026-10-07.md`)
- **Your push went live** (7 Oct): `18f1348` (Diwali gifts post) and `e8bb6eb` (Pencil Box fix). Commits waiting: 0 (2 yesterday).
- **Closed:** the High "Pencil Box says all listed prices include pan-India shipping" (gone from the live page). The Medium "Search Console and Bing not verified": you verified the Domain property by DNS (the google-site-verification TXT record is on public DNS this morning) and submitted the sitemap in both.
- **Moved up:** the Diwali post's issues (proposal 63) from Medium to High, because the post is now live.
- **New today:**
  - A stale `.git/index.lock` (0 bytes, created 04:35:19 UTC, not by this run) blocks commits (Escalation 1).
  - The main corporate-gifting guide is still titled "Corporate Gifting Trends for 2025" at the start of the 2026 Diwali season, and it holds the site's only answer to "how far in advance should I order for Diwali?" (proposal 68).
  - The footer tagline on every page, "Plantable stationery and eco-friendly gifts...", is a vague green claim that earlier runs missed (proposal 69).
  - No page gives an order-by date for Diwali delivery (proposal 70), or answers "can you ship to several addresses?" under a question (71).
  - Google Merchant Center moves up: Google's AI shopping answers in India draw on it, and Google is testing a Buy button inside them (Rules check). Added as Medium.
- **Question bank:** 39 → 41 questions; 19 answered · 14 partial · 2 contradicted · 6 unanswered (yesterday 17 · 11 · 3 · 8).
- **Unchanged:** both Criticals (create-order probe this morning: "Payments are not configured yet"; Google's DNS: no MX, no SPF); form detection still off (all 79 live pages carry `data-netlify="true"`); both copies of the retired impact graphic still return 200; script totals 280 (Medium 107, Low 166, Info 7).

## Rules check (OS self-update protocol)
`RULES_LAST_VERIFIED` (29 Aug) is 40 days old and `os-update-2026-10-01.md` is still unfolded, so today's evidence goes here rather than into a second file. Searches: "AI search citations ranking factors study October 2026"; "Google AI Mode shopping merchant center India update 2026".
- **Contradicts item 5 of the 1 Oct proposal** ("keep 'agentic checkout is US-only so far'"). CXO Digital Pulse (28 Sep 2026) reports that Google is letting some users in India buy Flipkart products directly inside Gemini and AI Mode: selected listings show a "Buy" button that opens a Flipkart checkout without leaving the AI answer, and a broader rollout is expected later in October, ahead of the festive season (unnamed source; the article says it isn't confirmed whether this uses UCP). Google's own India post (7 Apr 2026) says Gemini and AI Mode in India already answer shopping questions with shoppable listings, price comparisons and places to buy, powered by the Shopping Graph: "our dataset of more than 50 billion of the world's products, 2 billion of which are updated every hour". Proposed OS text: "In India, Gemini and AI Mode show shoppable listings from the Shopping Graph (Apr 2026), and Google is testing in-answer purchase with Flipkart (Sep 2026). A Merchant Center listing is how Eco Happy's own product pages get into those answers."
- **Confirms item 2 (ranking and citation have decoupled).** Rankability (23 Sep 2026; an August 2026 snapshot of 1,645 AI query-page observations across 11 platforms): "55.2% of top-10 AI citations did not rank in the traditional top 10" and "No pair of AI platforms shared more than 24.1% of the pages they cited"; also "Traditional positions 1–3 had a 98.9% chance of being cited by AI". Vendor research: directional only, never for the site.
- No CCPA/ASCI search today (checked 7 Oct, no change). Folding the 1 Oct proposal in, with today's correction to item 5, is your call.

## Escalations
1. **A stale git lock now blocks commits (new).** `files/package/astro/.git/index.lock` (an empty file) appeared at 04:35:19 UTC, while two other Eco Happy routines that started the same minute as this audit were running (the daily knowledge.md log, which saved knowledge.md at 04:40 UTC, and the site audit). This run only read the repo (its one `git status` ran with optional locks off) and made no commit, and the site audit's report (saved 04:58 UTC) says its git checks also ran with optional locks off, which points to the knowledge.md log. The lock was still there at 05:00 UTC, and this session isn't allowed to delete files in your folder, so as your instructions say, I'm reporting it rather than working around it. It does not stop `git push` (and nothing is waiting), but every commit will fail until it is gone, including Monday's blog run. Fix, in Terminal: `rm ~/Documents/Araatrika/files/package/astro/.git/index.lock`. To stop it coming back: have the knowledge.md log routine run git as `git --no-optional-locks ...` (it only reads the history), and give the three Eco Happy routines start times that can't overlap. Today's site audit (2 Critical · 6 High · 11 Medium · 25 Low, `site-audit-2026-10-08.md`) agrees with this report on both Criticals and the Diwali post.
2. **Checkout can't take payments (Critical, unchanged).** This morning's no-side-effect probe got "Payments are not configured yet — RAZORPAY_KEY_ID / RAZORPAY_KEY_SECRET are missing." Add both keys in Netlify (Site configuration, then Environment variables, with Functions in the scope), then Deploys, then Trigger deploy; no push is needed. Claude never handles keys.
3. **hi@ecohappy.in can't receive mail (Critical, unchanged).** Google's DNS this morning: no MX and no SPF record for ecohappy.in (your Search Console TXT record is there, so DNS edits in Netlify are working). The address is linked 85 times across all 79 live pages, including the missing-item instructions on Shipping & Returns and the Pawfect page's request for dog photos. Add the mailbox's MX and SPF records in Netlify DNS, or reply "use contact@happypencils.in" for a stopgap (that domain has a mail server record).
4. **Enquiry forms (High, unchanged).** All 79 live pages still carry `data-netlify="true"`, so Netlify hasn't registered the forms. In Netlify, open Forms and click "Enable form detection", then use the same Trigger deploy as in 2.
5. **Push: none needed.** GitHub `main` = the live site = your local `main`.
6. **Owner facts still needed:** cash on delivery; seed shelf life; **the last order date for Diwali delivery (regular orders, proposal 70) and for logo orders**; lead time for 500+ units including the sample; price bands for 100, 250 and 500 units; can bulk buyers choose the seed; 2027 editions or retire the 2026 ones; the plain pencils' core and the seed-pen refill; planner and Pawfect paper type; which items are bought in (cutlery, infuser, toothbrush, scrub pads, Furbaby contents); Pawfect print time (21c); is anything in the Furbaby box plantable (57); Lady Finger rakhi seeds (52); rakhi soak step; laptop-sleeve size prices; the Indian Express kites article link and date (60); what's in the Sunshine Hamper (65). **New:** can one bulk order be split across several addresses, and at what shipping cost (71); are the three corporate trends in the 2025 guide still what you see in 2026 (68).
7. **Still open:** no Privacy Policy page although Terms promises one (`pages/terms.md:68`), while real visitors' details go through checkout and the forms; WhatsApp Business and the Google Business Profile are still named "Happy Pencils".

## Auto-fixed this run
- **None.** Every item on the skill's mechanical list passes on the live build: titles, descriptions, canonicals, Open Graph/Twitter tags, one H1 per indexable page, FAQPage schema matching the visible Q&As, `shippingDetails` and `hasMerchantReturnPolicy` on all 46 product offers, retired products noindexed and out of the sitemap, llms.txt current, no old-domain links, no missing redirects, no chains, no date or category drift. No commit was made, so no push is needed.
- Not applied because the rules don't cover them (unchanged): the homepage "Dispatched in" line (1), WebSite schema (17), taking /thank-you/ and the two "redirect" posts out of the sitemap (18, 62), retired products' InStock (20; availability is your field), a schema date for Shipping & Returns (43), removing the impact graphics (64).
- Housekeeping (not site changes): `growth/question-bank.md` re-mapped (2 questions added, 4 statuses changed), `growth/content-queue.md` (seasonal table and an 8 Oct section), `growth/config.md` (one line); backups in `growth/backups/*.md.2026-10-08.bak`.

## Critical (2) / High (6) / Medium (17) / Low (29)
Script totals: 280 findings (Medium 107, Low 166, Info 7), the same lines as yesterday. Its 42 "image missing/empty alt" Mediums are the known false alarm: all 661 `<img>` tags on the live pages have an alt attribute, and every empty one is either a decorative duplicate inside a hidden slider track or a thumbnail inside a gallery button that carries its own label. The groups below are the real issues.

### Critical
- **Checkout returns "Payments are not configured yet"** (`/.netlify/functions/create-order`, probe this morning). Fix: Escalation 2. Sprint: 3F
- **The published contact email can't receive mail (no MX, no SPF).** `src/data/site.json` (`email`), the footer on every page, `pages/faq.md:66`, `pages/shipping-and-returns.md:39`, `pages/contact.md:32`, and `products/pawfect-pet-desk-calendar-2026.md:101`, which asks buyers to email their dog photos there. Fix: Escalation 3. Sprint: 3E

### High
- **The Diwali gifts post is live with known errors (moved up from Medium).** `guides/diwali-gifts-and-hampers-why-eco-friendly-matters.md`: line 39 gives NITI Aayog's estimate of all solid waste in **2020** as a current yearly municipal figure, so an answer engine quoting it repeats the wrong year; line 53 says /gifting/corporate/ "covers lead times" (it has none); line 33 "a little over four weeks away" stops being true around 11 October; the Nagpur figures (line 37) are right but unlinked; FAQ 2 (line 21) says plantable gifts "skip the plastic-packaging ... questions". Fix: proposal 63 (exact text in `citability-2026-10-07.md`). Sprint: 3A
- **CSE's figure credited to the CPCB.** `guides/can-you-trust-the-recycled-claim-on-your-diwali-gift.md:41` and FAQ 2 (`:21`). Its source (Sunita Narain, Down To Earth, 1 Sep 2026, re-read today) gives the CPCB-mandated rate for flexible plastic as Rs 1,500 a tonne and the CPCB's own cost estimate as Rs 4,000 a tonne; the Rs 4,000-6,000 range is CSE's research ("Our research finds that the real cost of recycling the same category 2 plastic would be Rs 4,000 to Rs 6,000 per tonne"). Fix: proposal 56(i). Sprint: 3A
- **The enquiry forms are probably not being collected** (`data-netlify="true"` still served). Fix: Escalation 4. Sprint: 3F
- **The retired "Our Impact" graphic can be downloaded twice.** `https://ecohappy.in/assets/brand/home-impact-infographic-gemini-generated.jpg` and `https://ecohappy.in/assets/pages/our-story/image-2.png` both returned 200 this morning (100+ trees, 14+ badminton courts, 0.5+ tonnes: no impact-ledger row). No page links them. Fix: proposal 64. Sprint: 3B
- **The Pawfect calendar says it ships from stock** though it's printed with two photos of the buyer's own dog, and Shipping & Returns says customised orders are made to order (`products/pawfect-pet-desk-calendar-2026.md:105`). Fix: 21(c), with your print time. Sprint: 2A-2C
- **Vague green claims on live pages.** **New today:** the footer tagline on all 79 pages, also used as the logo's alt text: "Plantable stationery and eco-friendly gifts, made in Pune by a women-led team since 2017" (`src/data/site.json:9`); "eco-friendly gifts" names no material (proposal 69). Carried: Zero Waste Day FAQ "leave no waste behind after use" (`guides/international-zero-waste-day.md:39`, 53); Christmas post "zero-waste alternatives that reduce your ecological footprint" and "Lets make this planet a better place" (`guides/5-personalized-gifting-ideas-for-this-christmas.md:66,82`, 51); kites "being kind to our planet!" (`products/plantable-kites-set-of-10.md:96`); patchwork "would otherwise end up in landfills", "eco-conscious touch", "embrace the eco-consciousness" (`products/upcycled-patchwork-fabric.md:89,95,99`); tea infuser "the ultimate tool for a plastic-free kitchen" (`products/reusable-tea-infuser.md:71`); Sunshine Planner "Crafted with zero-tree technology" (`products/sunshine-planner-2026.md:93`); Furbaby "a gift that gives back ... environmental impact" (`products/furbaby-premium-gift-box.md:69`); shop intros "N eco-friendly products, made by hand in our Pune workshop" (`src/pages/shop/index.astro:18`, `src/pages/shop/all-products/index.astro:14`) (all 54); hotel post "lower-impact" (`guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md:48`, 45); and, on a policy page you'd need to OK, Shipping & Returns "materials chosen for their environmental impact" (`pages/shipping-and-returns.md:27`). Sprint: 2A-2C / 3A

### Medium
1. **Homepage hero:** "Dispatched in" with nothing after it, and a "Shipping & returns" link with no address (`src/pages/index.astro:93,95`). Proposal 1. Sprint: 2E
2. **New: no Google Merchant Center listing.** Gemini and AI Mode in India answer shopping questions with listings from Google's Shopping Graph, which Merchant Center feeds, and Google is testing a Buy button inside those answers (see Rules check). Eco Happy has no Merchant Center account, so its products can't appear there however good the pages are. The product pages already carry the main things a listing needs in their markup (name, photos, price, availability, SKU, shipping and returns). Set it up after the Razorpay keys work, or shoppers would land on a Buy button that fails. Sprint: 3G
3. **Retired products' Product schema says InStock with a price** while the page says "no longer available" (desk-calendar-2024 and the 3 mandala sets with colour pencils; all noindexed and out of the sitemap). Proposal 20. Sprint: 2E
4. **No Privacy Policy page** although `pages/terms.md:68` points to one (Escalation 7). Sprint: 3E
5. **Contact page Wix leftovers:** raw "[ hi@ecohappy.in ](mailto: ...)" text and the old "LET'S STAY CONNECTED" block (`pages/contact.md:20-44`). Proposal 14. Sprint: 3E
6. **What the pencils are made from:** /faq/ "with a seed capsule at one end instead of graphite lead" (`pages/faq.md:30`) vs the seed-pencil page's "graphite core"; six pencil and pen pages say only "100% Recycled Newspaper" (48); the recycled-claim post's FAQ 5 adds a third wording (56(d)). Proposal 33. Sprint: 2G
7. **"We cover lead times" promises the corporate page doesn't keep:** the homepage card "MOQ, branding, lead times and bulk pricing" (`src/pages/index.astro:213`), the recycled-claim post (`:53`) and the Diwali post (`:53`). Proposals 59, 56(e), 63(d). Sprint: 2G
8. **17 product meta descriptions cut off mid-sentence.** Proposal 34. Sprint: 2A-2C
9. **"Hand-made in Pune" / "made in-house" on items that may be bought in** (cutlery, infuser, toothbrush, scrub pads, the homepage "products made in-house" count, Shipping & Returns line 27) (36); Furbaby "plantable" with nothing plantable listed (57). Sprint: 2A-2C
10. **Buyer questions:** 6 unanswered and 14 partial (see Question coverage). With 31 days to Diwali, **no page gives an order-by date** for Diwali delivery (70), and /gifting/corporate/ still has no question headings. Sprint: 2G / 3A
11. **New: the main corporate-gifting guide still says 2025.** `guides/embracing-sustainability-top-eco-friendly-corporate-gifting-trends-for-2025.md`: title and H1 "Corporate Gifting Trends for 2025", description, FAQ 1. In October 2026 that reads as out of date to buyers and to answer engines, which favour fresh pages, and this post holds the site's only answer to "How far in advance should I order for Diwali corporate gifting?" (FAQ 5: "Start the conversation before the last week of October"), which deserves a real date. Proposal 68. Sprint: 3A
12. **2026-edition calendars, planners and the Sunshine Hamper still In Stock** in October with no word on 2027 (owner decision). Sprint: 2A-2C
13. **Posts:** 8 published under 400 words; 9 under 1 number or named source per 100 words; 7 without a cover photo (both Diwali-season posts included); 1 stock cover. Sprint: 3A
14. **15 product descriptions under 150 words**, and 10 still end with the orphan "Yes, plant the seed-bearing part in soil..." paragraph (12). Sprint: 2A-2C
15. **Photography:** 8 live products have fewer than 3 photos and 8 have a photo under 800 px (for 4 it's the main photo: mandala-book, recycled-paper-notebook-set-of-2, seed-rakhi-lady-finger, seed-rakhi-pumpkin). Owner. Sprint: 2F
16. **Choices checkout can't take** (laptop-sleeve size, Festive Kit options, Pawfect pet name; 47). Sprint: 3F
17. **Wrong catalogue facts in the what-are-sustainable-gifts post** (55). Sprint: 3A

### Low
1. Retired category names in 29 product descriptions ("part of Eco Happy's ... range") (41).
2. Product names with stray spaces or hyphens (42).
3. Exactly Rs 1,000 sits in both shipping tiers' wording (44).
4. 36 of the 42 live product answers are outside 40-60 words; 14 live products have 1 FAQ and 1 has 2.
5. No WebSite schema on the homepage (17).
6. /thank-you/ (noindex) is in the sitemap (18).
7. The two "redirect" posts are indexable and in the sitemap (62; fix ready, your call).
8. og:image width and height missing sitewide (deferred on purpose; og:image:alt is present).
9. No IndexNow key; no sitemap `lastmod`.
10. Shipping & Returns shows "Last updated: 4 October 2026" with no schema date; About has neither (43).
11. Placeholder SKU '100' on the notebooks (19).
12. Homepage "Three quick calculators" for four (`src/pages/index.astro:154`); em dashes: 1 on the homepage, 4 on /impact-calculator/ (28).
13. Copy glitches (40).
14. Headings jump from h1 to h3 on 10 pages (homepage, both gifting pages, All products and the 6 category pages).
15. Unverified partner name "KNAG".
16. Repo hygiene (30); the 29 leftover `tmp_obj_*` files in `.git/objects` from 23 Sep are still there (harmless).
17. The founder's schema lists 2 of the 5 press pieces.
18. Plastic-rules post: "That window closes this month" (49).
19. The "do seed pencils actually grow?" link goes to the blog index (50).
20. Textile post names its source but doesn't link it; "which we wrote about last week" will date (29).
21. Lady Finger seed spec (52).
22. Christmas post mechanics (51).
23. Zero Waste Day post's undated opener and duplicate FAQ (53).
24. Raw markdown in the luxury-resorts FAQ: "see the [impact calculator](/impact-calculator/)" shows its brackets on the page and in its FAQPage schema (`guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md:40`) (58).
25. Kites post: an Indian Express coverage claim that isn't in the press list, plus Instagram leftovers (60).
26. No visible sentence says Eco Happy and Happy Pencils are one business (61).
27. The Evil Eye rakhi shows literal asterisks (`products/seed-rakhi-evil-eye-band.md:93`) (66).
28. Desk Calendar 2026 and Pawfect say they're "often paired with Desk Calendar 2024", a retired product (67).
29. Shared photos with loose alt text on the Sunshine Planner and Sunshine Hamper (65).

Site-monitor items not repeated here: no branded 404 page, /favicon.ico 404, logo file weight, security headers, theme colour, the invoice function's payment check, the stale health-check script.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
Checked on the live site (= a fresh build of GitHub `main`); Product schema read on all 46 product pages.

| Canonical fact (source) | Agree | Contradict | Missing / owner fact |
|---|---|---|---|
| Shipping Rs 100 up to Rs 1,000 · Rs 150 up to Rs 1,500 · free above (site.json + S&R) | FAQ; every product's shipping note, the Pencil Box page included since 7 Oct; `shippingRate` on 46/46 offers matches its tier; llms.txt | none | homepage and /gifting/corporate/ say nothing; the 4 bulk pages are quoted on WhatsApp |
| Delivery 5-7 business days from dispatch (site.json + S&R) | FAQ; product pages; `transitTime` 5-7 on 46/46; llms.txt | none | none |
| Dispatch 2-3 working days, "can vary depending on product availability" (S&R) | FAQ; `handlingTime` 2-3 (7 for the Paddy Toran, your 4 Oct call); product pages "usually within 3 working days"; llms.txt; the old Wix policy page says the same | Pawfect: customised but "within 3 working days" (21c) | homepage hero "Dispatched in" is empty (1); **no order-by date for Diwali anywhere (70)** |
| One order ships to one address; separate orders for different addresses (S&R line 21) | S&R | none | no question heading (71); split shipping for bulk orders (owner) |
| Stock vs made to order (S&R) | 34 of the 38 live in-stock pages say "ships from stock"; the 4 bulk items are MadeToOrder with "about 3 days"; llms.txt | Pawfect calendar (21c) | Pawfect print time (owner) |
| Returns: none; defects via support; missing items with a photo within 12 h (S&R) | FAQ; Terms §5; llms.txt; `MerchantReturnNotPermitted` on 46/46 | none | no heading phrased as the damaged/missing question |
| International: priced by destination and weight, confirm on WhatsApp (FAQ) | Customisation; llms.txt; schema ships to IN only | none | S&R doesn't mention international |
| Payment: Razorpay cards, UPI, net banking (FAQ) | Terms; llms.txt | checkout errors until the keys are added (Critical) | COD (owner) |
| Bulk minimum depends on product; 50- and 100-unit sets (FAQ) | product pages; kites "Minimum order: 10 units" = one set | homepage card says /gifting/corporate/ gives the MOQ (59) | /gifting/corporate/ |
| Custom lead time about 3 days after WhatsApp confirmation (bulk pages) | the 2025 corporate guide ("a few days longer than in-stock items") | homepage card (59), recycled-claim post (56e), Diwali post (63d) all say /gifting/corporate/ has lead times | 500+ runs and sample time; the Diwali logo-order cut-off (owner) |
| GST invoice on request, GSTIN 27BSBPK1519C1Z8 | product pages; footer; llms.txt | none | no FAQ question (15) |
| Contact: one WhatsApp number; email hi@ecohappy.in | 226/226 direct `wa.me` links on the live pages use the same number (plus the one business short link); no raw phone digits in visible text | none | the email has no MX (Critical) |
| Packaging: "We pack orders in paper and use plastic only when it can't be avoided" (homepage + About) | recycled-claim post FAQ 5; Diwali post line 53; llms.txt | none | exact materials (owner) |
| Who makes the products (site.json, llms.txt, FAQ "We manufacture what we sell") | pencils, diaries, seed paper, bags; the toran's two makers (your 4 Oct OK) | "hand-made by Eco Happy's women-led team" on cutlery, infuser, toothbrush, scrub pads; shop intros; S&R line 27; footer tagline "eco-friendly gifts, made in Pune" (36, 69) | which items are bought in (owner) |
| Seed pencil: newspaper body, graphite core, seed capsule (`seed-pencils-set-of-4-boxes` specs) | that page | /faq/ "instead of graphite lead" (33); six pencil/pen pages "100% Recycled Newspaper" (48); recycled-claim post FAQ 5 (56d) | plain pencils' core; pen refill (owner) |
| Brand: Eco Happy (legal name Araatrika; also Happy Pencils) | schema `name`/`legalName`/`alternateName`; footer; llms.txt; /customisation/ "157 Google reviews for Happy Pencils (Eco Happy)" | none | no plain sentence (61); GBP and WhatsApp still "Happy Pencils" |
| Press (site.json: Citizen Matters, LBB Pune, The EarthView, Sororedit, eChai) | About recognition list | kites post's Indian Express claim (60) | the article link and date (owner) |
| Sourced figures in posts | plastic-rules post (Down To Earth, 1 Sep 2026); textile post (Ministry of Textiles, Mar 2026); recycled-claim post's Redseer figures (The Week, 18 Sep 2026); Diwali post's Nagpur figures (Nagpur Today, 3 Nov 2024), SEBI BRSR and Companies Act s.135 | recycled-claim post: CSE's figure credited to the CPCB (56i), 41,544 as a current count (56j); Diwali post: NITI Aayog's 2020 estimate given as yearly (63c), both live | links in both Diwali-season posts |

## Question coverage (41 questions: 19 answered · 14 partial · 2 contradicted · 6 unanswered)
Mapping refreshed in `growth/question-bank.md`.
- **Changed today:** "How much does shipping cost?" is ANSWERED again (the Pencil Box line is gone from the live site). "What should I check before buying a 'sustainable' Diwali hamper?" is ANSWERED live (FAQ 1 of the Diwali post; fix 63 on the same page). "What are good eco-friendly Diwali gifts for employees?" is PARTIAL live (the Diwali post covers it in its body and FAQs 3 and 5, but no heading asks it). "What's the last date to order Diwali corporate gifts with our logo printed?" moves from UNANSWERED to PARTIAL: the 2025 corporate guide's FAQ "How far in advance should I order for Diwali corporate gifting?" has said "Start the conversation before the last week of October" all along (found today); it gives no firm date and no 500+ lead time.
- **Added:** "When is the last day to order for delivery before Diwali?" (UNANSWERED; your published windows point to Friday 23 October, but the date is yours to set: proposal 70). "Can you ship gifts to several different addresses?" (PARTIAL: Shipping & Returns says one order ships to one address and different addresses need separate orders, with no question heading; bulk split shipping is an owner fact: proposal 71).
- **Contradicted (2):** in stock or made to order (Pawfect, 21c); what the pencils are made from (33, 48, 56d).
- **Unanswered (6):** cash on delivery; seed shelf life; sustainable wedding return gifts; plastic-free Children's Day gifts (5 days past publish-by); 2027 calendars, planners and hampers; the last day to order for Diwali delivery.
- **Partial (14):** Eco Happy vs Happy Pencils; damaged or missing items; GST invoice; how to plant a seed pencil; what seed paper is made of; really plastic-free?; custom-order lead time; samples before a bulk order; kids' birthday return gifts (35-word post); how to plant a seed rakhi; choosing seeds for a bulk order; Diwali gifts for employees; the last date for Diwali logo orders; shipping to several addresses.

Answer-block check: all 13 /faq/ answers sit under a heading phrased as the question and answer it in the first sentence or two. /gifting/corporate/ and /gifting/seasonal/ still have no question headings, the biggest gap for October buyers.

## Citability scorecard — products
From the script (unchanged since yesterday). All 42 live products have SKUs, alt text on every image and in-range SEO titles. The script's Green column misses the vague claims listed under High (it only catches sentences that name no material), so read the two together.

| Product | Answer | Words | Imgs | Alt | ≥800px | FAQ | SKU | SEO T/D | Green | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| advanced-mandala-book-with-colour-pencils (retired) | 28w | 138 | 2 | 2/2 | ✗ | 1 | ✓ | T/D | 0 | close |
| bamboo-toothbrush-set-of-2 | 25w | 84 | 4 | 4/4 | ✓ | 1 | ✓ | T/D | 0 | close |
| beginners-mandala-book-with-colour-pencils (retired) | 28w | 140 | 2 | 2/2 | ✗ | 1 | ✓ | T/D | 0 | close |
| checkerboard-planner-2026 | 35w | 171 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | ready |
| customised-seed-pencils-100-bulk | 40w | 161 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | 0 | ready |
| customised-seed-pencils-50 | 37w | 171 | 3 | 3/3 | ✗ | 4 | ✓ | T/D | 0 | ready |
| cutlery-kit | 18w | 115 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close |
| desk-calendar-2024 (retired) | 35w | 50 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | close |
| desk-calendar-2026 | 35w | 174 | 5 | 5/5 | ✓ | 3 | ✓ | T/D | 0 | ready |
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
| pawfect-pet-desk-calendar-2026 | 37w | 186 | 3 | 3/3 | ✓ | 4 | ✓ | T/D | 0 | ready |
| plant-me-diary-a5 | 37w | 145 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | close |
| plantable-coasters-30-units | 36w | 174 | 3 | 3/3 | ✓ | 3 | ✓ | T/D | 0 | ready |
| plantable-kites-set-of-10 | 38w | 163 | 2 | 2/2 | ✓ | 3 | ✓ | T/D | 0 | close |
| plantable-tricolour-flags-pack-of-30 | 37w | 155 | 5 | 5/5 | ✗ | 3 | ✓ | T/D | 0 | ready |
| recycled-paper-notebook-set-of-2 | 23w | 131 | 3 | 3/3 | ✗ | 1 | ✓ | T/D | 0 | close |
| reusable-tea-infuser | 26w | 144 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close |
| scrub-pads-set-of-4 | 36w | 129 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close |
| seed-balls-set-of-10 | 38w | 166 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | ready |
| seed-paper-a4-set-of-4 | 39w | 214 | 3 | 3/3 | ✓ | 4 | ✓ | T/D | 0 | ready |
| seed-pencils-set-of-4-boxes | 50w | 215 | 3 | 3/3 | ✓ | 5 | ✓ | T/D | 0 | ready |
| seed-pens-100-bulk | 38w | 171 | 3 | 3/3 | ✓ | 4 | ✓ | T/D | 0 | ready |
| seed-pens-set-of-10 | 36w | 180 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | ready |
| seed-rakhi-evil-eye-band | 36w | 161 | 4 | 4/4 | ✗ | 3 | ✓ | T/D | 0 | ready |
| seed-rakhi-festive-kit | 37w | 152 | 1 | 1/1 | ✓ | 4 | ✓ | T/D | 0 | close |
| seed-rakhi-lady-finger | 36w | 154 | 3 | 3/3 | ✗ | 3 | ✓ | T/D | 0 | ready |
| seed-rakhi-pumpkin | 35w | 149 | 3 | 3/3 | ✗ | 3 | ✓ | T/D | 0 | close |
| seed-rakhi-spinach-and-bittergourd | 36w | 152 | 3 | 3/3 | ✗ | 3 | ✓ | T/D | 0 | ready |
| seed-rakhi-sunflower | 35w | 149 | 2 | 2/2 | ✓ | 3 | ✓ | T/D | 0 | close |
| sunshine-hamper-2026 | 35w | 163 | 3 | 3/3 | ✓ | 3 | ✓ | T/D | 0 | ready |
| sunshine-planner-2026 | 35w | 177 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | ready |
| travel-kit | 46w | 129 | 5 | 5/5 | ✓ | 4 | ✓ | T/D | 0 | close |
| upcycled-bedsheet | 24w | 112 | 4 | 4/4 | ✓ | 1 | ✓ | T/D | 0 | close |
| upcycled-cloth-bags-set-of-10 | 37w | 168 | 1 | 1/1 | ✓ | 1 | ✓ | T/D | 0 | close |
| upcycled-cloth-bags-set-of-5 | 37w | 168 | 1 | 1/1 | ✓ | 1 | ✓ | T/D | 0 | close |
| upcycled-diary-a5 | 49w | 126 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | 0 | close |
| upcycled-patchwork-fabric | 15w | 275 | 5 | 5/5 | ✓ | 1 | ✓ | T/D | 0 | ready |

## Citability scorecard — guides
From the script. Its answer-block test passes every post; read by hand, the openings of both Diwali-season posts, the Christmas post and the zero-waste-birthday stub don't answer their title question (56(a), 63(a); the Christmas post in its 13 Nov refresh; the birthday post needs a rewrite). Stats = numbers or named sources per 100 words.

| Guide | Action | Answer block | Words | Stats | Desc len | Cover | Verdict |
|---|---|---|---|---|---|---|---|
| 5-personalized-gifting-ideas-for-this-christmas | keep | ✓ | 455 | 0.4/100w | 138 | ✓ | close |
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
From the script (92 `_redirects` lines it checks), plus a live walk this morning: all 83 fixed-path rules return a single 301 to a page that returns 200; the wildcard rules send old Wix `/blog/`, `/product-page/`, `/_partials/` and `/lightbox/` addresses to /blogs/, /shop/ or the homepage in one hop; www goes to the bare domain in one 301. The happypencils.in host rules wait for that domain to leave Wix (the old site still serves its own pages; cutover 19 Nov). No private file is reachable: `/growth/config.md`, `/question-bank.md`, `/.env` and `/.git/HEAD` all 404.

## Content-queue additions (written to growth/content-queue.md)
- **Seasonal table refreshed (today 8 Oct, 6-week horizon to 19 Nov):** Diwali 8 Nov (31 days) still OVERDUE: the Diwali gifts post is live (apply 63), the main corporate guide still says 2025 (68), no page gives an order-by date (70), and /gifting/corporate/ Q&A is blocked on owner facts. Children's Day 14 Nov is 5 days past its publish-by date and needs no owner facts: suggested for the Mon 12 Oct weekly run. Wedding guide by 31 Oct (23 days). Christmas refresh by 13 Nov (36 days; 51 first). 2027 editions: owner decision. The Sankranti kites refresh enters the look-ahead on 22 Oct (60 first).
- **New 8 Oct section:** proposals 68-71, the stale git lock, the Merchant Center note, 2 questions added.
- No weekly competitor scan today (Sundays only).

## What's already strong
- **Pipeline:** the public site is byte-identical to GitHub `main`; the site builds clean on your Mac (83 pages) and in the cloud.
- **Page basics:** every indexable page has a 30-60 character title, a 120-160 character description, a self-referencing canonical, exactly one H1 and complete Open Graph/Twitter tags (apart from og:image size, deferred).
- **Schema:** valid JSON-LD on all 84 built pages; Organization + LocalBusiness with the canonical Pune address on every page; Product schema on all 46 product pages with the visible price (paise included), availability matching the product file, the right shipping tier, 5-7 day transit, the no-returns policy and no copied ratings; Article + Breadcrumb on all 16 posts; FAQPage on 63 pages (199 questions), each matching the visible text, with /faq/'s `dateModified` matching its visible "Last updated: 23 September 2026".
- **AI access:** robots.txt allows everyone; 12 crawler user agents (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, Googlebot, bingbot, Applebot) got 200 on /faq/, a product page and llms.txt (36 of 36); llms.txt is current.
- **Search engines:** Search Console Domain property verified and the sitemap submitted to Google and Bing (your 7 Oct work).
- **Contact and images:** one WhatsApp number on all 226 direct links; no phone digits in visible text; all 661 live `<img>` tags carry an alt attribute.
- **Content:** the plastic-rules post (3.5 sourced figures per 100 words) and the textile post (3.1) are the most citable pages on the site; the recycled-claim post (2.7) and the Diwali post (2.1) join them once 56 and 63 are applied.

## Next-action recommendation
1. **Owner, today, about 15 minutes:** in Terminal, delete the stale lock (Escalation 1); in Netlify, add the Razorpay keys, click "Enable form detection", add the mail records for hi@ecohappy.in (or reply "use contact@happypencils.in"), then Trigger deploy once. That turns on payments, enquiries and email before the Diwali rush. (3F, 3E)
2. **Owner, once payments work:** create a Google Merchant Center account for ecohappy.in and add the products from the website, so Eco Happy can appear in Google's Shopping tab and in Gemini and AI Mode shopping answers in India; in Search Console, request indexing for /, /shop/, /gifting/corporate/, /faq/ and the Diwali post if not done. (3G)
3. **Owner, one reply:** "OK 56, 63, 68, 69" plus the no-new-facts batch below, and your Diwali dates (the last order date for regular delivery, Friday 23 October suggested, and for logo orders) so the site can answer "when should I order?" under a question heading. The next run applies everything in one commit and you push once. (3A, 2G)

## Proposed edits waiting for your OK (exact before → after)
Reply with the numbers you approve. Items marked [fill in] or [confirm] need a fact from you first. Claude applies everything approved in one batched commit, and you then push once.

**Still open from earlier reports** (exact text in `citability-2026-09-28.md` for 1-19, `-10-01.md` for 20-38, `-10-02.md` for 21g and 39-43, `-10-03.md` for 44-46, `-10-04.md` for 47-50, `-10-05.md` for 51-57 and 21c, `-10-06.md` for 56(i)-(k) and 58-62, `-10-07.md` for 56(i) updated and 63-67): 1, 12, 14-20, 21b-f, 23, 28-30, 33, 34, 36, 38, 40-45, 47-67. Line numbers are unchanged since yesterday.

**No-new-facts batch to approve first: 1, 12, 14, 17, 18, 28, 33, 40-42, 44, 45, 49-55, 56 (all but (d) and the cover photo), 58, 59, 60 (the caption leftovers), 61, 62, 63 (all but the cover photo), 64, 66, 67, 69.** Both Diwali-season posts are live, so applying 56 and 63 also moves their `dateModified`.

**New today:**

68. **Bring the main corporate-gifting guide into 2026** [confirm] (`guides/embracing-sustainability-top-eco-friendly-corporate-gifting-trends-for-2025.md`). Only if the three trends in it (plantable stationery over branded merch, upcycled fabric, reusable kits) are still what you see in this year's orders, since the post speaks in your voice.
    - Title (line 2; also the page's H1 and browser title). Before: "Corporate Gifting Trends for 2025". After: "Corporate Gifting Trends for 2026".
    - Description (lines 4-5). Before: "Corporate gifting trends for 2025: why plantable, reusable and upcycled items are replacing single-use branded merchandise." After: "Corporate gifting trends for 2026: why plantable, reusable and upcycled items are replacing single-use branded merchandise." (same length).
    - FAQ 1 (line 28). Before: "What corporate gifting trends does Eco Happy see for 2025?" After: "What corporate gifting trends does Eco Happy see for 2026?"
    - Cover alt text (line 10, shown once the post has a cover). Before: "Top Eco-Friendly Corporate Gifting Trends for 2025". After: "Top Eco-Friendly Corporate Gifting Trends for 2026".
    - FAQ 5 (line 39) [fill in]. Before: "Start the conversation before the last week of October. Bulk batches are rolled and packed after you order, so lead time runs a few days longer than in-stock items." After: "For Diwali on 8 November 2026, message us by [last date for logo orders] for printed or bulk orders. Bulk batches are rolled and packed after you order, so lead time runs a few days longer than in-stock items."
    - Keep the web address as it is (it contains "2025", but changing it needs a redirect and gains nothing). `dateModified` moves to the day of the change.
69. **Footer tagline** (`src/data/site.json:9`; shown in the footer of every page and in the logo's alt text). Before: "Plantable stationery and eco-friendly gifts, made in Pune by a women-led team since 2017". After: "Plantable stationery, newspaper pencils and upcycled-fabric gifts, made in Pune by a women-led team since 2017". This names the materials instead of "eco-friendly" and narrows "made in Pune" to the three product families the site already says you make (see 36 for the items that may be bought in).
70. **When to order for Diwali delivery** [confirm the date]. Add to `pages/faq.md` after "How long does delivery take?" (after line 38), and the same answer on /gifting/seasonal/:
    - Heading: "## When should I order for delivery before Diwali?"
    - Answer (53 words): "Order by Friday 23 October for delivery before Diwali on Sunday 8 November. We dispatch within 2 to 3 working days and delivery within India takes 5 to 7 business days, so allow up to two working weeks. Logo and bulk orders take a few days longer, so message us on WhatsApp first."
    - Why 23 October: it is the latest order date that still arrives by Friday 6 November under your own published maximums (3 working days to dispatch, dispatched by Wednesday 28 October, then 7 business days in transit). Choose an earlier date if couriers slow down before Diwali. Move the /faq/ "Last updated" line, and remove or roll this answer forward after 8 November.
71. **Shipping to several addresses** [confirm the second sentence]. Add to `pages/faq.md` after "How much does shipping cost?" (after line 34):
    - Heading: "## Can you ship gifts to several different addresses?"
    - Answer: "Each order ships to one address, so place a separate order for each address you want us to deliver to. For a bulk or corporate order going to several people, message us on WhatsApp before you order [confirm: and we'll quote shipping for each address]."
    - The first sentence restates Shipping & Returns line 21, which you've already published.

Sources checked this run: [CXO Digital Pulse, 28 Sep 2026: Google tests direct Flipkart purchases through Gemini and AI Mode in India](https://www.cxodigitalpulse.com/?p=62661); [Google India blog, 7 Apr 2026: New ways Google is using AI to make shopping easier](https://blog.google/intl/en-in/products/explore-communicate/new-ways-google-is-using-ai-to-make-shopping-easier/); [t2online, 7 Apr 2026: Gemini, Search and Circle to Search shopping upgrades in India](https://t2online.in/tech/tech-news/google-gemini--search-and-circle-to-search-get-major-shopping-upgrades-in-india/2004544); [Rankability, 23 Sep 2026: Does ranking predict AI citations?](https://www.rankability.com/data/does-ranking-predict-ai-citations/). Relied on from earlier runs: [Down To Earth, Sunita Narain, 1 Sep 2026](https://www.downtoearth.org.in/waste/plastic-regime-needs-transparency); [Nagpur Today, 3 Nov 2024](https://www.nagpurtoday.in/diwali-delights-or-disaster-nagpurs-waste-collection-skyrockets-by-200-tonnes-in-just-two-days/); [NITI Aayog, Feb 2026](https://www.niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Waste.pdf).

Audit complete. Reply with which report-only items to fix.
