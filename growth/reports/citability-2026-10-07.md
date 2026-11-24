# Citability Audit — 2026-10-07

## Summary
ecohappy.in is now public: the .IN registry lifted its hold at 13:20 UTC yesterday, your 13:45 UTC push went live, and the site matches GitHub `main` (`4a5ba7b`) byte for byte, so all 12 crawlers we test, Google's included, now get the real pages. Two Criticals still block sales (checkout can't take payments; hi@ecohappy.in can't receive mail), and three Highs are new on the live site: the enquiry forms are probably not being collected, the recycled-claim post credits a CSE figure to the CPCB, and two copies of the retired "Our Impact" graphic with unverified numbers can be downloaded. This run made one mechanical fix (commit `e8bb6eb`, removing the Pencil Box line that said prices include shipping), so with the Diwali post you asked for yesterday, 2 commits now wait for your push.

Run notes: scheduled 03:31 UTC, started 03:32 UTC; the Araatrika folder was requested and granted at once. Mode A + B: local `main` was copied to `$HOME/ehb` on your Mac and built there (83 pages, clean; rebuilt after the fix, and only the Pencil Box page changed); `tools/ecohappy_citability_audit.py` ran on that build with live probes (raw output: `citability-2026-10-07-raw.txt`). **Deploy-freshness probe: passed.** All 78 sitemap pages at ecohappy.in, plus `sitemap-index.xml`, `sitemap-0.xml`, `robots.txt`, `llms.txt` and `site.webmanifest`, are byte-identical to a fresh cloud build of GitHub `main` (`4a5ba7b`, read at 03:33 UTC). Git: no `index.lock` or `HEAD.lock` (only the harmless 19 Sep `objects/maintenance.lock`); today's commit used the lock-free method and left none; local `main` is 2 commits ahead of GitHub; a dry-run push still fails with "could not read Username for 'https://github.com'" (expected: this session has no GitHub login, so you push). Wednesday: no weekly competitor scan.

## Changes since yesterday (vs `citability-2026-10-06.md`)
- **Fixed: the domain.** RDAP at 03:54 UTC shows only "client transfer prohibited", last changed 6 Oct 13:20:59 UTC. Yesterday's Critical "ecohappy.in is unreachable" and the High "every crawler fails at ecohappy.in" are closed: GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, Googlebot, bingbot and Applebot all got 200 on /faq/ at ecohappy.in this morning.
- **Your push went live** (6 Oct, 13:45 UTC): `ec70dbf` (llms.txt) and `4a5ba7b` (the recycled-claim post). Commits waiting: 2 yesterday, then 1 after your push (`18f1348`, your Diwali gifts post, 6 Oct 14:06 UTC), now 2 with today's `e8bb6eb`.
- **Now live with a known error:** the recycled-claim post's CPCB attribution (proposal 56(i)), so it moves from "pre-live" to High.
- **New High, first reported by this morning's site monitor and re-checked here:** the enquiry forms are probably not registered with Netlify; both copies of the retired impact graphic return 200 (I viewed both: the same "100+ trees / 14+ badminton courts / 0.5+ tonnes" graphic).
- **New today:** the waiting Diwali post's two figures, checked at source. Nagpur's 200 tonnes is right (Nagpur Today, 3 Nov 2024). The NITI Aayog "101 million tonnes a year, 61% landfilled" is the report's estimate for **2020** of all solid waste, presented in the post as a current yearly figure (proposal 63).
- **Moved:** retired products' "InStock" schema from High to Medium (noindexed, out of the sitemap, no Buy button; matches the site monitor's rating). Search Console and Bing verification is now urgent: the domain is live and nothing has told Google about the sitemap.
- **Question bank:** 38 → 39 questions; 17 answered · 11 partial · 3 contradicted · 8 unanswered (yesterday 17 · 10 · 2 · 9).
- **Script totals:** 280 (Medium 107, Low 166, Info 7, no High), the same count as yesterday's 280 (High 2, Medium 106, Low 165, Info 7) but a different mix: the 2 "live fetch failed" Highs are gone because the domain resolves, and the Diwali post adds 1 Medium (no cover) and 1 Low (og:image size).

## Rules check (OS self-update protocol)
`RULES_LAST_VERIFIED` (29 Aug) is 39 days old and `os-update-2026-10-01.md` is still unfolded, so today's evidence goes here rather than into a second file. Two searches ("Google merchant listings structured data shipping return policy update October 2026"; "CCPA greenwashing guidelines India action notice eco-friendly claim October 2026") surfaced nothing newer than Google's November 2025 Search Central post on more ways to share shipping and returns policies ([Google Search Central](https://developers.google.com/search/blog/2025/11/more-ways-to-share-shipping)) and nothing from CCPA or ASCI beyond the October 2024 guidelines. No rule change. Folding in the 1 Oct proposal, and moving the date, is still your call.

## Escalations
1. **Checkout can't take payments (Critical, now in front of real visitors).** This morning's no-side-effect probe (a request the function rejects before creating anything) got "Payments are not configured yet — RAZORPAY_KEY_ID / RAZORPAY_KEY_SECRET are missing." Add both keys in Netlify (Site configuration, then Environment variables, with Functions in the scope); they take effect on the next deploy. Claude never handles keys.
2. **hi@ecohappy.in can't receive mail (Critical).** Google's DNS this morning: no MX record and no TXT/SPF record for ecohappy.in. The address is linked 84 times on the live site, including the Shipping & Returns line that asks for missing-item photos within 12 hours. Set up the mailbox and add its MX and SPF records in Netlify DNS, or reply "use contact@happypencils.in" for a stopgap (that domain's MX lists only mx3.zoho.com; Zoho normally gives three).
3. **Enquiry forms (High, a Netlify setting).** In Netlify, open Forms and click "Enable form detection" if it's offered, before the next deploy. Afterwards the Forms page should list five forms (orders, enquiry-contact, enquiry-customisation, enquiry-gifting-corporate, enquiry-gifting-seasonal); send their notifications to an inbox that works today.
4. **Push: 2 commits waiting**, `18f1348` (your Diwali gifts post) and `e8bb6eb` (this run's Pencil Box fix). Do 1 and 3 first, then push once: `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. The Diwali post has two sentences worth fixing (proposal 63: "covers lead times" isn't true of the corporate page, and a 2020 waste figure reads as current). With 32 days to Diwali it's still worth publishing today, and the next run can correct both Diwali-season posts in one commit once you reply "OK 56, 63". If you'd rather nothing imprecise goes live, reply first and push tomorrow.
5. **Search Console and Bing (urgent now).** ecohappy.in has no verification TXT record and no verification meta tag. Add a "Domain" property for ecohappy.in in Search Console, paste its TXT record into Netlify DNS (the same screen as the mail records), submit `https://ecohappy.in/sitemap-index.xml`, and request indexing for /, /shop/, /gifting/corporate/ and /faq/. Then import the site into Bing Webmaster Tools; Bing's index feeds ChatGPT search.
6. **Owner facts still needed** (unchanged): cash on delivery; seed shelf life; last order date for Diwali logo orders (32 days to Diwali); lead time for 500+ units including the sample; price bands for 100, 250 and 500 units; can bulk buyers choose the seed; 2027 editions or retire the 2026 ones; the plain pencils' core and the seed-pen refill; planner and Pawfect paper type; which items are bought in (cutlery, infuser, toothbrush, scrub pads, Furbaby contents); Pawfect print time (21c); is anything in the Furbaby box plantable (57); Lady Finger rakhi seeds (52); rakhi soak step; laptop-sleeve size prices; the Indian Express kites article link and date, or OK to remove the line (60). **New:** what's in the Sunshine Hamper; its photo 2 is the Desk Calendar 2026, but its description lists the Sunshine Planner, seed pens and upcycled-fabric items (65).
7. **Still open:** no Privacy Policy page although Terms promises one (`pages/terms.md:68`), and real visitors' details now go through checkout and the forms; WhatsApp Business and the Google Business Profile are still named "Happy Pencils".
8. **The blog runs commit without linking their sources.** The 5 Oct post went out without proposal 56's fixes, and your 6 Oct post's log says every claim is externally sourced, yet none of its figures is linked and the NITI figure's year is missing. Suggest adding to the weekly blog brief: "Link every external figure, give the year it refers to, and apply any open audit proposals for the post before committing."

## Auto-fixed this run
- **Commit `e8bb6eb` (not pushed): "audit: remove the Pencil Box line saying prices include shipping".** Removed from `src/content/products/newspaper-pencil-box-set-of-2.md` (was lines 84-87): the heading "**Shipping**" and the sentence "All listed prices include pan-India shipping." The page shows "₹130 + ₹100 shipping" just above it, and the charge is set in `src/data/site.json` (`shipping.tiers`) and on Shipping & Returns, so the sentence contradicted a fact you have confirmed in writing. The skill allows removing such a sentence; nothing was added. `dateModified` moved from 2026-10-04 to 2026-10-07 because a visible claim changed. Verified in `$HOME/ehb`: clean build, 83 pages, only that product page's HTML changed, and its Product schema (price 130, shipping 100) is unchanged. Committed with git's optional locks off and objects written by rename, so no lock file was left behind.
- Nothing else on the skill's mechanical list needed fixing (see What's already strong). Not applied because the rules don't cover them: the homepage "Dispatched in" line (1), WebSite schema (17), taking /thank-you/ and the two "redirect" posts out of the sitemap (18, 62), retired products' InStock (20; availability is your field), a schema date for Shipping & Returns (43), and removing the impact graphics (64).
- Housekeeping (not site changes): `growth/question-bank.md` re-mapped (1 question added), `growth/content-queue.md` (seasonal table and a 7 Oct section), `growth/config.md` (domain line rewritten: the hold is over); backups in `growth/backups/*.md.2026-10-07.bak`.

## Critical (2) / High (6) / Medium (17) / Low (29)
Script totals after the fix: 280 findings (Medium 107, Low 166, Info 7). Its 42 "image missing/empty alt" Mediums are the known false alarm: the live site has 658 `<img>` tags, every one with an alt attribute, and every empty one sits inside a labelled gallery button or a hidden duplicate slider track. The groups below are the real issues.

### Critical
- **Checkout returns "Payments are not configured yet"** (`/.netlify/functions/create-order`, probe this morning). Fix: Escalation 1. Sprint: 3F
- **The published contact email can't receive mail (no MX, no SPF).** `src/data/site.json` (`email`), the footer on every page, `pages/faq.md:66`, `pages/shipping-and-returns.md:39`, `pages/contact.md:32`, and `products/pawfect-pet-desk-calendar-2026.md:101`, which asks buyers to email their dog photos there. Fix: Escalation 2. Sprint: 3E

### High
- **CSE's figure credited to the CPCB, now live.** `guides/can-you-trust-the-recycled-claim-on-your-diwali-gift.md:41` ("The Central Pollution Control Board's own estimate puts the real cost of recycling category 2 plastic at Rs 4,000 to Rs 6,000 a tonne") and FAQ 2 (`:21`). Its source (Sunita Narain, Down To Earth, 1 Sep 2026) gives the CPCB's estimate as Rs 4,000 a tonne; the Rs 4,000-6,000 range is CSE's own research. AI answers will quote it as "CPCB estimates...". Fix: proposal 56(i). Sprint: 3A
- **The enquiry forms are probably not being collected.** All 78 live pages still carry `data-netlify="true"` (the hidden "orders" form in `src/layouts/BaseLayout.astro`, and the 4 enquiry forms from `src/components/EnquiryForm.astro`); Netlify removes that marker when it registers a form at deploy. Not test-submitted, since that would put a fake lead in your account. Fix: Escalation 3. Sprint: 3F
- **The retired "Our Impact" graphic can be downloaded twice.** `https://ecohappy.in/assets/brand/home-impact-infographic-gemini-generated.jpg` and `https://ecohappy.in/assets/pages/our-story/image-2.png` both return 200 and show "100+ trees saved through our products", "14+ badminton courts worth waste diverted" and "0.5+ tonnes of plastic avoided": none has an impact-ledger row, and the OS says this graphic must never ship. No live page links either file (so High, not Critical). Fix: proposal 64. Sprint: 3B
- **Pencil Box "All listed prices include pan-India shipping."** (`products/newspaper-pencil-box-set-of-2.md:86`, under "₹130 + ₹100 shipping"). **Fixed in `e8bb6eb`; live until you push.** Sprint: 2A-2C
- **The Pawfect calendar says it ships from stock** though it's printed with two photos of the buyer's own dog and Shipping & Returns says customised orders are made to order (`products/pawfect-pet-desk-calendar-2026.md:105`). Fix: 21(c), with your print time. Sprint: 2A-2C
- **Vague green claims on live pages (carried).** Zero Waste Day FAQ "leave no waste behind after use" (`guides/international-zero-waste-day.md:39`, 53); Christmas post "zero-waste alternatives that reduce your ecological footprint" and "Lets make this planet a better place" (`guides/5-personalized-gifting-ideas-for-this-christmas.md:66,82`, 51); kites "being kind to our planet!" (`products/plantable-kites-set-of-10.md:96`); patchwork "would otherwise end up in landfills", "eco-conscious touch" and "embrace the eco-consciousness" (`products/upcycled-patchwork-fabric.md:89,95,99`); tea infuser "the ultimate tool for a plastic-free kitchen" (`products/reusable-tea-infuser.md:71`); Sunshine Planner "Crafted with zero-tree technology" (`products/sunshine-planner-2026.md:93`); Furbaby "a gift that gives back ... environmental impact" (`products/furbaby-premium-gift-box.md:69`); shop intros "N eco-friendly products, made by hand in our Pune workshop" (`src/pages/shop/index.astro:18`, `src/pages/shop/all-products/index.astro:14`) (all 54); hotel post "lower-impact" (`guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md:48`, 45); and, on a policy page you'd need to OK, Shipping & Returns "materials chosen for their environmental impact" (`pages/shipping-and-returns.md:27`). Sprint: 2A-2C / 3A

### Medium
1. **Homepage hero:** "Dispatched in" with nothing after it, and a "Shipping & returns" link with no address (`src/pages/index.astro:93,95` read `site.shipping.dispatchDays` and `policySource`, absent from site.json since 19 Sep). Proposal 1. Sprint: 2E
2. **Search Console and Bing not verified; the sitemap has never been submitted** (Escalation 5). Urgent since the domain went live. Sprint: 3G
3. **The waiting Diwali post** (`guides/diwali-gifts-and-hampers-why-eco-friendly-matters.md`, `18f1348`): line 39 gives NITI Aayog's estimate for 2020 of all solid waste as a current yearly municipal figure (report, p. 7: "India generated an estimated total of 101 Mt of solid waste in 2020. Of this, 61% ended up in landfills"); line 53 says /gifting/corporate/ "covers lead times and pricing" (it has no lead times); the Nagpur source (line 37) checks out but isn't linked; line 33 "a little over four weeks away" will date; FAQ 2 (line 21) says plantable gifts "skip the plastic-packaging ... questions"; no cover photo. Not live, so Medium; High once pushed unchanged. Proposal 63. Sprint: 3A
4. **Retired products' Product schema says InStock with a price** while the page says "no longer available" (desk-calendar-2024 and the 3 mandala sets with colour pencils; all noindexed and out of the sitemap). Proposal 20. Moved from High. Sprint: 2E
5. **No Privacy Policy page** although `pages/terms.md:68` points to one (Escalation 7). Sprint: 3E
6. **Contact page Wix leftovers:** raw "[ hi@ecohappy.in ](mailto: ...)" text and the old "LET'S STAY CONNECTED" block (`pages/contact.md:20-44`). Proposal 14. Sprint: 3E
7. **What the pencils are made from:** /faq/ "with a seed capsule at one end instead of graphite lead" (`pages/faq.md:30`) vs the seed-pencil page's "graphite core"; six pencil and pen pages say only "100% Recycled Newspaper" (48); the live recycled-claim post's FAQ 5 adds a third wording (56(d)). Proposal 33. Sprint: 2G
8. **"We cover lead times" promises the corporate page doesn't keep:** the homepage card "MOQ, branding, lead times and bulk pricing" (`src/pages/index.astro:213`), the live recycled-claim post (`:53`) and the waiting Diwali post (`:53`). /gifting/corporate/ has prices but no MOQ and no lead times. Proposals 59, 56(e), 63(d). Sprint: 2G
9. **17 product meta descriptions cut off mid-sentence** (16 stop partway through "...then plant it in soil, with water and a little sun...", plus the tea infuser's "...stainless steel that won't"). Proposal 34. Sprint: 2A-2C
10. **"Hand-made in Pune" / "made in-house" on items that may be bought in** (cutlery, infuser, toothbrush, scrub pads, the homepage "products made in-house" count, Shipping & Returns line 27) (36); Furbaby "plantable" with nothing plantable listed (57). Sprint: 2A-2C
11. **Buyer questions:** 8 unanswered and 11 partial (see Question coverage); /gifting/corporate/ has no question headings 32 days before Diwali. Sprint: 2G / 3A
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
8. og:image width and height missing sitewide (deferred on purpose; og:image:alt is present and set to the page title).
9. No IndexNow key; no sitemap `lastmod`.
10. Shipping & Returns shows "Last updated: 4 October 2026" with no schema date; About has neither (43).
11. Placeholder SKU '100' on the notebooks (19).
12. Homepage "Three quick calculators" for four (`src/pages/index.astro:154`); em dashes: 1 on the homepage, 4 on /impact-calculator/ (28).
13. Copy glitches (40).
14. Headings jump from h1 to h3 on 10 pages (homepage, both gifting pages, All products and the 6 category pages).
15. Unverified partner name "KNAG".
16. Repo hygiene (30); also 29 leftover `tmp_obj_*` files in `.git/objects` from 23 Sep (harmless).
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
27. **New:** the Evil Eye rakhi shows literal asterisks, `**Innovative "nazar na lage" band for Brother **` (`products/seed-rakhi-evil-eye-band.md:93`; the space before the closing asterisks stops the bold). Proposal 66.
28. **New:** Desk Calendar 2026 and Pawfect say they're "often paired with Desk Calendar 2024", a retired product (line 105 of both files; the related-products block already hides it). Proposal 67.
29. **New:** shared photos with loose alt text. Sunshine Planner photos 2-4 are the Checkerboard Planner's photos 2-4 (byte-identical; photo 2 is the shared inside pages); Sunshine Hamper photos 2-3 are the Desk Calendar 2026 and Sunshine Planner covers; all are labelled "shown from another angle" or "close-up detail". Proposal 65.

Site-monitor items not repeated here: no branded 404 page, /favicon.ico 404, logo file weight, security headers, theme colour, the invoice function's payment check, the stale health-check script.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
Checked on the local-main build (= live + the 2 waiting commits) and the live mirror; Product schema read on all 46 product pages.

| Canonical fact (source) | Agree | Contradict | Missing / owner fact |
|---|---|---|---|
| Shipping Rs 100 up to Rs 1,000 · Rs 150 up to Rs 1,500 · free above (site.json + S&R) | FAQ; every product's shipping note; `shippingRate` on 42/42 live offers matches its tier; llms.txt | Pencil Box "All listed prices include pan-India shipping" (live; removed in `e8bb6eb`) | homepage and /gifting/corporate/ say nothing; the 4 bulk pages are quoted on WhatsApp |
| Delivery 5-7 business days from dispatch (site.json + S&R) | FAQ; product pages; `transitTime` 5-7 on 42/42; llms.txt | none | none |
| Dispatch 2-3 working days, "can vary depending on product availability" (S&R) | FAQ; `handlingTime` 2-3 (7 for the Paddy Toran, your 4 Oct call); product pages "usually within 3 working days"; llms.txt | Pawfect: customised but "within 3 working days" (21c) | homepage hero "Dispatched in" is empty (1) |
| Stock vs made to order (S&R) | 34 of the 38 live in-stock pages say "ships from stock"; the 4 bulk items are MadeToOrder with "about 3 days"; llms.txt | Pawfect calendar (21c) | Pawfect print time (owner) |
| Returns: none; defects via support; missing items with a photo within 12 h (S&R) | FAQ; Terms §5; llms.txt; `MerchantReturnNotPermitted` on 42/42 | none | no heading phrased as the damaged/missing question |
| International: priced by destination and weight, confirm on WhatsApp (FAQ) | Customisation; llms.txt; schema ships to IN only | none | S&R doesn't mention international |
| Payment: Razorpay cards, UPI, net banking (FAQ) | Terms; llms.txt | checkout errors until the keys are added (Critical) | COD (owner) |
| Bulk minimum depends on product; 50- and 100-unit sets (FAQ) | product pages; kites "Minimum order: 10 units" = one set | homepage card says /gifting/corporate/ gives the MOQ (59) | /gifting/corporate/ |
| Custom lead time about 3 days after WhatsApp confirmation (bulk pages) | guides | homepage card (59), live recycled post (56e), waiting Diwali post (63d) all say /gifting/corporate/ has lead times | 500+ runs and sample time (owner) |
| GST invoice on request, GSTIN 27BSBPK1519C1Z8 | product pages; footer; llms.txt | none | no FAQ question (15) |
| Contact: one WhatsApp number; email hi@ecohappy.in | 223/223 direct `wa.me` links on the live site use the same number (plus the one business short link); no raw phone digits in visible text | none | the email has no MX (Critical) |
| Packaging: "We pack orders in paper and use plastic only when it can't be avoided" (homepage + About) | live recycled post's FAQ 5; llms.txt; waiting Diwali post | none | exact materials (owner) |
| Who makes the products (site.json, llms.txt, FAQ "We manufacture what we sell") | pencils, diaries, seed paper, bags; the toran's two makers (your 4 Oct OK) | "hand-made by Eco Happy's women-led team" on cutlery, infuser, toothbrush, scrub pads; shop intros; S&R line 27 "every product is made ... by our Pune-based team" (36) | which items are bought in (owner) |
| Seed pencil: newspaper body, graphite core, seed capsule (`seed-pencils-set-of-4-boxes` specs) | that page | /faq/ "instead of graphite lead" (33); six pencil/pen pages "100% Recycled Newspaper" (48); live recycled post FAQ 5 (56d) | plain pencils' core; pen refill (owner) |
| Brand: Eco Happy (legal name Araatrika; also Happy Pencils) | schema `name`/`legalName`/`alternateName`; footer; llms.txt; /customisation/ "157 Google reviews for Happy Pencils (Eco Happy)" | none | no plain sentence (61); GBP and WhatsApp still "Happy Pencils" |
| Press (site.json: Citizen Matters, LBB Pune, The EarthView, Sororedit, eChai) | About recognition list | kites post's Indian Express claim (60) | the article link and date (owner) |
| Sourced figures in posts | plastic-rules post (Down To Earth, 1 Sep 2026); textile post (Ministry of Textiles, Mar 2026); recycled post's Redseer figures (The Week, 18 Sep 2026); Diwali post's Nagpur figures (Nagpur Today, 3 Nov 2024), SEBI BRSR and Companies Act s.135 | live recycled post: CSE's figure credited to the CPCB (56i), 41,544 as a current count (56j); waiting Diwali post: NITI Aayog's 2020 estimate given as yearly (63c) | links in both Diwali-season posts |

## Question coverage (39 questions: 17 answered · 11 partial · 3 contradicted · 8 unanswered)
Mapping refreshed in `growth/question-bank.md`.
- **Changed today:** "Can I trust a 'recycled plastic' claim on gift packaging?" is ANSWERED live (FAQ 1 of the recycled-claim post; fix its CPCB line, 56(i)). "Is Eco Happy the same as Happy Pencils?" moves to PARTIAL (/customisation/ says "157 Google reviews for Happy Pencils (Eco Happy)", but no plain sentence or heading; 61). "How much does shipping cost?" is re-classified CONTRADICTED by the Pencil Box line, which predates this run and is removed in `e8bb6eb`, so it returns to ANSWERED once you push.
- **Added (UNANSWERED live):** "What should I check before buying a 'sustainable' Diwali hamper?" The waiting Diwali post's FAQ 1 answers it in its first sentence once pushed.
- **Contradicted (3):** shipping cost (Pencil Box, fixed pending push); in stock or made to order (Pawfect, 21c); what the pencils are made from (33, 48, 56d).
- **Unanswered (8):** cash on delivery; seed shelf life; eco-friendly Diwali gifts for employees (the waiting post covers it in body and FAQs, PARTIAL once pushed); the last date to order Diwali logo gifts; sustainable wedding return gifts; plastic-free Children's Day gifts (4 days past publish-by); 2027 calendars, planners and hampers; the hamper checklist added today.
- **Partial (11):** Eco Happy vs Happy Pencils; damaged or missing items; GST invoice; how to plant a seed pencil; what seed paper is made of; really plastic-free? (the live post's FAQ answers the packaging half); custom-order lead time; samples before a bulk order; kids' birthday return gifts (35-word post); how to plant a seed rakhi; choosing seeds for a bulk order.

Answer-block check: all 13 /faq/ answers sit under a heading phrased as the question and answer it in the first sentence or two. /gifting/corporate/ and /gifting/seasonal/ still have no question headings, the biggest gap for October buyers.

## Citability scorecard — products
From the script (after today's fix). All 42 live products have SKUs, alt text on every image and in-range SEO titles. The script's Green column misses the vague claims listed under High (it only catches sentences that name no material), so read the two together.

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
| diwali-gifts-and-hampers-why-eco-friendly-matter (unpushed) | keep | ✓ | 713 | 2.1/100w | 134 | — | close |
| embracing-sustainability-top-eco-friendly-corpor | keep | ✓ | 342 | 0.0/100w | 123 | — | needs work |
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
From the script (92 `_redirects` lines). This morning's site monitor walked every line on ecohappy.in: each path rule reaches a 200 in one hop, www goes to the bare domain in one 301, and the happypencils.in host rules wait for that domain to leave Wix. No private file is reachable (re-checked: `/growth/config.md`, `/.env` and `/.git/HEAD` all 404).

## Content-queue additions (written to growth/content-queue.md)
- **Seasonal table refreshed (today 7 Oct, 6-week horizon to 18 Nov):** Diwali 8 Nov (32 days) still OVERDUE: your Diwali gifts post waits to push (63 first or right after), and /gifting/corporate/ Q&A is blocked on owner facts. Children's Day 14 Nov, 4 days past its publish-by date, needs no owner facts: suggested for the Mon 12 Oct weekly run. Wedding guide by 31 Oct (24 days). Christmas refresh by 13 Nov (37 days; 51 first). 2027 editions: owner decision. Sankranti kites refresh enters the look-ahead on 22 Oct (60 first).
- **New 7 Oct section:** the e8bb6eb fix; 63-65; 56(i) now live; the question added; the blog-brief suggestion.
- No weekly competitor scan today (Sundays only).

## What's already strong
- **Pipeline:** the public site is byte-identical to GitHub `main`; the site builds clean on your Mac (83 pages in about 6 seconds) and in the cloud; today's commit left no lock files.
- **Page basics:** every indexable page has a 30-60 character title, a 120-160 character description, a self-referencing canonical, exactly one H1 and complete Open Graph/Twitter tags (apart from og:image size, deferred).
- **Schema:** valid JSON-LD everywhere; Organization + LocalBusiness with the canonical Pune address on every page; Product schema on all 46 product pages with the visible price (paise included), availability matching the product file, the right shipping tier, 5-7 day transit, the no-returns policy and no copied ratings; Article + Breadcrumb on all 16 posts; FAQPage text matching the visible Q&As on every page that carries FAQs (63 in the local build; on /faq/ the only difference is a curly apostrophe), with /faq/'s `dateModified` matching its visible "Last updated: 23 September 2026".
- **AI access:** robots.txt allows everyone; 12 crawler user agents get 200 at ecohappy.in; llms.txt is current (its key pages match the nav, its policy facts match Shipping & Returns, no discontinued products).
- **Contact and images:** one WhatsApp number on all 223 direct links; no phone digits in visible text; all 658 live `<img>` tags carry an alt attribute.
- **Content:** the plastic-rules post (3.5 sourced figures per 100 words) and the textile post (3.1) are the most citable pages on the site; the recycled-claim post (2.7) and your Diwali post (2.1) join them once 56 and 63 are applied.

## Next-action recommendation
1. **Owner, today, in Netlify (about 10 minutes):** add the Razorpay keys, click "Enable form detection", then push once (Escalations 1, 3, 4). That one deploy turns on payments and lead capture and publishes your Diwali post and the Pencil Box fix. (3F)
2. **Owner, today, one DNS sitting:** mail records for hi@ecohappy.in (or reply "use contact@happypencils.in"), plus the Search Console TXT record; then submit the sitemap and import into Bing (Escalations 2, 5). Nothing is indexed until Google is told the site exists. (3E, 3G)
3. **Owner, one reply:** "OK 56, 63, 64" plus the no-new-facts batch below, and the Diwali facts (last logo-order date, 500+ lead time, MOQ, price bands, COD) so /gifting/corporate/ can answer them under question headings. The next run applies everything in one commit and you push once. (3A, 2G)

## Proposed edits waiting for your OK (exact before → after)
Reply with the numbers you approve. Items marked [fill in] or [confirm] need a fact from you first. Claude applies everything approved in one batched commit, and you then push once.

**Still open from earlier reports** (exact text in `citability-2026-09-28.md` for 1-19, `-10-01.md` for 20-38, `-10-02.md` for 21g and 39-43, `-10-03.md` for 44-46, `-10-04.md` for 47-50, `-10-05.md` for 51-57 and 21c, `-10-06.md` for 56(i)-(k) and 58-62): 1, 12, 14-20, 21b-f, 23, 28-30, 33, 34, 36, 38, 40-45, 47-62. Line numbers are unchanged except the Pencil Box file (fixed today).

**No-new-facts batch to approve first: 1, 12, 14, 17, 18, 28, 33, 40-42, 44, 45, 49-55, 56 (all but (d) and the cover photo), 58, 59, 60 (the caption leftovers), 61, 62, 63 (all but the cover photo), 64, 66, 67.**

**Updated today:**

56. **The recycled-claim post is now live** (`guides/can-you-trust-the-recycled-claim-on-your-diwali-gift.md`). The exact before → after text for (a)-(k) is in `citability-2026-10-06.md`, unchanged. The one that matters most, (i): body (line 41), before: "The Central Pollution Control Board's own estimate puts the real cost of recycling category 2 plastic at Rs 4,000 to Rs 6,000 a tonne. Recyclers are credited far less, around Rs 1,500 a tonne for flexible plastic." After: "Research by Narain's own team at CSE puts the real cost of recycling category 2 (flexible) plastic at Rs 4,000 to Rs 6,000 a tonne. The rate the Central Pollution Control Board sets for recycling it is Rs 1,500 a tonne." FAQ 2 (line 21), before: "The Central Pollution Control Board estimates that recycling category 2 plastic actually costs Rs 4,000 to Rs 6,000 a tonne, but recyclers are credited only around Rs 1,500 a tonne for flexible plastic under the EPR scheme, per the same column." After: "Research by the Centre for Science and Environment puts the real cost of recycling category 2 (flexible) plastic at Rs 4,000 to Rs 6,000 a tonne, against the Rs 1,500 a tonne rate the Central Pollution Control Board sets, per the same column." Because the post is live, applying 56 also moves its `dateModified`.

**New today:**

63. **Your Diwali gifts post** (`guides/diwali-gifts-and-hampers-why-eco-friendly-matters.md`, commit `18f1348`, not live).
    - (a) Open with the answer and drop the relative date (line 33). Before: "Diwali is a little over four weeks away, and gift and hamper shopping is already picking up. Most people pick by how a hamper looks in photos, and most procurement teams pick by price per unit." After: "An eco-friendly Diwali gift or hamper names its material (seed paper, kraft, cloth or steel) and comes in packaging that matches the claim. It matters more for a corporate order than a personal gift, because one packaging choice repeated across hundreds of hampers becomes real waste in the week after Diwali, which falls on 8 November 2026. Most people pick a hamper by how it looks in photos, and most procurement teams pick by price per unit." (The first two sentences are a 57-word answer block, built only from the post's own section on what eco-friendly should mean.)
    - (b) Name and link the Nagpur source (line 37). Before: "the city's sanitation department told local reporters that waste collection jumped by more than 200 tonnes in just two days" After: "the Nagpur Municipal Corporation's chief sanitation officer [told Nagpur Today](https://www.nagpurtoday.in/diwali-delights-or-disaster-nagpurs-waste-collection-skyrockets-by-200-tonnes-in-just-two-days/) (3 November 2024) that waste collection jumped by more than 200 tonnes in just two days" (the article quotes Dr Gajendra Mahalle with the same 200, 77 and 64 tonne figures).
    - (c) Give the NITI Aayog figure its year and link it (line 39). Before: "A February 2026 NITI Aayog sectoral report puts India's municipal solid waste at roughly 101 million tonnes a year, with 61% of it ending up in landfill rather than composted or recycled." After: "A [February 2026 NITI Aayog report](https://www.niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Waste.pdf) estimates that India generated about 101 million tonnes of solid waste in 2020, and that 61% of it ended up in landfill." (Report, p. 7: "India generated an estimated total of 101 Mt of solid waste in 2020. Of this, 61% ended up in landfills, and the remaining primarily underwent treatment, processing and incineration.")
    - (d) Line 53. Before: "For bulk, our [corporate gifting page](/gifting/corporate/) covers lead times and pricing, and our [impact calculator](/impact-calculator/) will run..." After: "For bulk, our [corporate gifting page](/gifting/corporate/) lists the bulk sets and prices (message us on WhatsApp for lead times), and our [impact calculator](/impact-calculator/) will run..."
    - (e) FAQ 2 (line 21). Before: "They skip the plastic-packaging and disposal questions a regular gift carries, because there is a real second use for the material, planting it, instead of the bin. That is a difference you can point to, not just a label on a box." After: "They answer the disposal question better than most gifts, because the material has a real second use, planting it, instead of the bin. Packaging is a separate question: a seed-paper gift can still arrive wrapped in plastic, so check that too."
    - (f) A cover photo (yours; no stock).
64. **Stop shipping the retired impact graphic.** Move `public/assets/brand/home-impact-infographic-gemini-generated.jpg` and `public/assets/pages/our-story/image-2.png` out of the site to `~/Documents/Araatrika/files/retired-assets/` (nothing is deleted; they just stop deploying), and remove the line `![Eco Happy, photo from our Pune workshop](/assets/pages/our-story/image-2.png)` from `src/content/pages/about.md:43` (that legacy file isn't rendered, /about/ is built from `src/pages/about/index.astro`, and its alt text calls the graphic a workshop photo). Verified: no page references either file.
65. **Shared product photos' alt text** [confirm]. `products/sunshine-planner-2026.md` images 2-4 ("Sunshine Planner 2026, shown from another angle" twice, "close-up detail") are the Checkerboard Planner's photos 2-4. If both planners share the same inside pages: "Inside pages of the Sunshine Planner 2026 (the same pages as the Checkerboard Planner)". `products/sunshine-hamper-2026.md` image 2 ("Sunshine Hamper 2026, shown from another angle") is the Desk Calendar 2026 photo and image 3 ("close-up detail") is the Sunshine Planner cover: "Desk Calendar 2026, one of the items in the Sunshine Hamper 2026" [confirm the calendar is in the hamper; otherwise swap the photo] and "Sunshine Planner 2026, one of the items in the Sunshine Hamper 2026".
66. **Evil Eye rakhi asterisks** (`products/seed-rakhi-evil-eye-band.md:93`). Before: `- **Innovative "nazar na lage" band for Brother **` After: `- **Innovative "nazar na lage" band for Brother**`
67. **Retired product named in "often paired with"** (line 105 of both files). `products/desk-calendar-2026.md`, before: "it's often paired with Desk Calendar 2024 and Pawfect Pet Desk Calendar 2026." After: "it's often paired with Pawfect Pet Desk Calendar 2026." `products/pawfect-pet-desk-calendar-2026.md`, before: "it's often paired with Desk Calendar 2024 and Desk Calendar 2026." After: "it's often paired with Desk Calendar 2026." Also drop `desk-calendar-2024` from both files' `related:` lists (no visible change; the template already hides retired products).

Sources checked this run: [Nagpur Today, 3 Nov 2024](https://www.nagpurtoday.in/diwali-delights-or-disaster-nagpurs-waste-collection-skyrockets-by-200-tonnes-in-just-two-days/); [NITI Aayog, Scenarios Towards Viksit Bharat and Net Zero: Sectoral Insights, Waste (Feb 2026)](https://www.niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Waste.pdf); [Google Search Central, Nov 2025](https://developers.google.com/search/blog/2025/11/more-ways-to-share-shipping). Relied on from earlier runs (re-read by this morning's site monitor): [Down To Earth, Sunita Narain, 1 Sep 2026](https://www.downtoearth.org.in/waste/plastic-regime-needs-transparency).

Audit complete. Reply with which report-only items to fix.
