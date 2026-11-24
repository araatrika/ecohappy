# Citability Audit — 2026-10-03

## Summary
**ecohappy.in is still offline: the .IN registry hold ("serverHold") is on day 7.** RDAP still shows 27 Sep 04:16 UTC as the last change (checked 3 Oct, 06:26 UTC), and Google and Cloudflare DNS still answer "domain not found". The site itself is healthy on Netlify: all 76 sitemap pages return 200 at ecohappy.netlify.app and still serve GitHub `main` (c701a77); spot checks of four pages and llms.txt show only the differences the 4 unpushed commits explain, so the deploy pipeline works.

Mode A (content collections) and Mode B ran on a fresh build of local `main` (17b7dff; 81 pages, built cleanly in a copy outside the synced folder), plus live probes of the Netlify origin. Deploy probe: the origin's sitemap equals the build's minus the one unpushed post, so the pipeline is healthy. When this run started, nothing in the repo or the `growth/` folder had changed since yesterday's run, and the script's output is byte-identical to yesterday's (269 findings). No mechanical fix was due, so there is no new commit; **the same 4 commits are still waiting for your push.** Today's manual read found four pre-existing problems the earlier runs missed (retired category names on 29 product pages, not 6; the kites product name; an unsupported "lower-impact" claim in the hotel-stationery post; shipping wording that overlaps at exactly Rs 1,000), and showed that the seed-rakhi green-claim fix (proposal 6) needs no new facts. This morning's site monitor (running at the same time) found one more, verified here: a blog post says orders ship in "kraft paper and minimal plastic", while the homepage and About page promise plastic-free packaging. Rules check: `RULES_LAST_VERIFIED` is 35 days old and the 1 Oct proposal (`os-update-2026-10-01.md`) is still unfolded, so no second file was written; two searches today added dated confirmation to its item 4 (see Changes).

## Escalations
1. **Domain hold, day 7 (owner).** Where it stands, from your chat this morning: NIXI ticket **RegistrySupport#202609263200624** says the hold is "due to discrepancies found in your WHOIS" details. You replied on that thread on 1 Oct (12:27 IST, from araatrikamakes@gmail.com) with the front of the registrant's Aadhaar, number masked by hand, and a one-line note. NIXI hasn't answered; it has had about half a working day (2 Oct was Gandhi Jayanti, then the weekend). Next steps:
   - (a) In Spaceship, check that the registrant name and address match the Aadhaar exactly, letter for letter.
   - (b) Reply on the same NIXI thread with the domain name, the ticket number, the registrant details as WHOIS now shows them, one line on what the domain is for (e.g. "the online shop of Eco Happy, a Pune business"), and both sides of the masked Aadhaar downloaded from the UIDAI website.
   - (c) Call NIXI on Monday 5 Oct (+91-11-48202008) and quote the ticket number.
   - (d) Open a Spaceship ticket in parallel.

   Nothing needs to change on Netlify.
2. **Checkout still can't take payments** (2 Oct site monitor: "Payments are not configured yet"). Add `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` under Netlify → Site configuration → Environment variables **before** the push in item 4, so one build picks up both. Claude never handles keys.
3. **hi@ecohappy.in can't receive mail** (no DNS, so no mail record). It's in the footer of every page and on the FAQ, Contact, Shipping & Returns and the Pawfect calendar page. Set up a mailbox and its MX records once the hold lifts, or tell Claude to publish contact@happypencils.in until then. New detail today: happypencils.in has only one mail record (`mx3.zoho.com`, Zoho's lowest-priority server). Mail can still arrive, but Zoho's standard setup lists three servers (mx, mx2 and mx3), so if you use that address as the stopgap, ask whoever manages happypencils.in's DNS to add the other two.
4. **Push needed: the same 4 commits are waiting.**
   - 105cc56 and 959c52a (28 Sep: audit fixes and the textile-waste blog post)
   - 00bfac9 (1 Oct: the 2025 news post's old-domain link and title hyphen)
   - 17b7dff (2 Oct: FAQ schema date)

   GitHub `main` is still c701a77 (checked with `git ls-remote` at 06:26 UTC today). The oldest waiting commit is 5 days old. After adding the Razorpay keys, run:
   `cd ~/Documents/Araatrika/files/package/astro && git push origin main`
   One push = one Netlify build. The automation can't push: a dry run confirms there's no GitHub login on this machine.
5. **No lock is blocking git.** There's no `index.lock` or `HEAD.lock`. The old empty `.git/objects/maintenance.lock` (19 Sep) only makes git skip its automatic housekeeping; it's harmless.
6. **Owner facts still needed** (same list as 2 Oct, one item narrowed, one small one added):
   - Ordering: cash on delivery yes/no; seed shelf life; lead time for 500+ logo orders, including the sample; **the last order date for Diwali logo orders**; price bands for 100, 250 and 500 units.
   - 2027 editions of the Desk Calendar, both planners, the Pawfect calendar and the Sunshine Hamper, or retire the 2026 ones.
   - Materials: toothbrush and travel-kit bristles, seed-pen refill, laptop sleeve, seed-ball ingredients, packaging (any plastic tape, pouch, sleeve or filler? one blog post says "minimal plastic", see High), scrub-pad latex, toran fibres, notebook and planner paper, the Grow Me Kit pot, and **what's inside the Seed Rakhi Festive Kit**. Rakhi thread is no longer needed: the five single-rakhi pages already say "100% cotton thread".
   - Which items are bought in rather than made in Pune (tea infuser, cutlery, toothbrush).
   - Paddy Toran: dispatch time and who weaves it. Upcycled Diary: any seed part?
   - Pawfect donation: is it real, what share, which organisation, and its current website?
   - New, small: does the packaging card's "Soak the rakhi overnight, plant it next day" apply to all five seed rakhis?
7. **Policy decisions still open:** the returns window (proposal 2) and "made to order" vs "ships from stock" (proposal 3). The Privacy Policy page is still missing; Terms section 10 points to one, and checkout plus four enquiry forms collect personal details.
8. **WhatsApp Business still says "Happy Pencils".** Rename it to Eco Happy when you rename the Google Business Profile.

## Auto-fixed this run
None. Everything the skill may fix mechanically still checks clean on today's build:
- titles (30-60 characters), descriptions (120-160), self-referencing canonicals, exactly one H1, and complete Open Graph and Twitter tags (with og:image:alt) on all 76 indexable pages
- valid JSON-LD in all 82 built files; Organization + LocalBusiness on 81 pages
- Product schema on all 46 product pages, with the schema price equal to the visible price (20 of them on sale), shippingDetails matching the site.json tiers, a MerchantReturnPolicy, and no aggregateRating (correct: there are no on-site reviews)
- Article + Breadcrumb + FAQPage on all 14 posts; FAQPage on /faq/ matching all 13 visible questions, with its date (in the build)
- no redirect chains; dates in order; llms.txt matches the menu and the policy pages; retired products noindexed and out of the sitemap; no `target="_blank"` link without `rel="noopener"`

Still waiting for your OK because the run's rules don't cover them: WebSite schema (17), taking /thank-you/ out of the sitemap (18), the retired products' InStock (20; availability is an owner-owned field) and the Shipping & Returns schema date (43).

## Critical (3) / High (8) / Medium (14) / Low (17)
Script totals: 269 findings (High 2, Medium 94, Low 166, Info 7), identical to yesterday. The script's 2 Highs are its own live-fetch failures, caused by the domain hold. Its 42 "image missing alt" Mediums are the known false alarm (the empty alts sit inside labelled gallery buttons or hidden duplicate slider tracks). The groups below are the real issues; unchanged groups are summarised, with full detail in `citability-2026-10-02.md`. (Low went from 15 to 17 groups: product names became their own group, and the Rs 1,000 wording is new.)

### Critical
- **Domain on registry serverHold, so ecohappy.in is unreachable (day 7).** RDAP: "client transfer prohibited, server hold", last changed 2026-09-27T04:16:20Z, checked 2026-10-03 06:26 UTC. NXDOMAIN at dns.google and cloudflare-dns. The nameservers are already Netlify's (NS1), so the site comes back as soon as the hold lifts. Fix: Escalation 1. Sprint: 3F/3G
- **The published contact email can't receive mail (no DNS, so no MX).** Used in `src/data/site.json:181` (`email`), the footer on every page, `pages/faq.md:66`, `pages/shipping-and-returns.md:39`, `pages/contact.md:32,36` and `products/pawfect-pet-desk-calendar-2026.md:106`. Fix: Escalation 3; meanwhile proposals 14, 15 and 21d. Sprint: 3E
- **Impact quantities with no ledger row** (OS rule 4):
  - `products/upcycled-bedsheet.md:44,46,84`: "Saves thousands of liters of water by reusing existing high-quality textiles."
  - `products/upcycled-cloth-bags-set-of-10.md:32,69` and `upcycled-cloth-bags-set-of-5.md:33,70`: "preventing tons of fabric from reaching landfills."

  Fix: proposals 22 and 35, which need no new facts. Sprint: 2A-2C

### High
- **Unsubstantiated or absolute green claims on live pages (CCPA 2024 / ASCI 2024).** Everything on the 1-2 Oct lists is still live: the "Is it really plastic-free? Yes" FAQ on 40 products and the 39 answer blocks that open "X is a plastic-free product"; the homepage "no plastic, ever"; About; seed balls, seed paper, both seed pens, the hamper, Furbaby, the 2026 desk calendar, the recycled notebook, both planners, scrub pads, the toran, tea infuser, travel kit, laptop sleeve, patchwork fabric; the coasters' "contribution to reforestation"; the "sustainability" slogans.
  - **New today:** `guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md:48`: "Plantable and recycled-paper stationery solves both problems at once: it reads as premium, and it's genuinely lower-impact than what it replaces." A comparison with no number or source behind it. Proposal 45 (no new facts needed).
  - **Changed today:** the five seed rakhis' "100% biodegradable and environment friendly." (`seed-rakhi-evil-eye-band.md:104`, `seed-rakhi-lady-finger.md:96`, `seed-rakhi-pumpkin.md:95`, `seed-rakhi-spinach-and-bittergourd.md:97`, `seed-rakhi-sunflower.md:92`) can be fixed without a new fact. Each page already names the material one line above ("These Rakhis are made using 100% cotton thread along with local indigenous- desi seeds"), and the Evil Eye rakhi's photo shows a crocheted thread band with seeds in the tassels. Proposal 6, updated.

  - **New today (found by this morning's site monitor, verified here): the blog contradicts the plastic-free packaging promise.** `guides/what-are-sustainable-gifts-why-they-matter-more-than-ever.md:52` says "We ship in kraft paper and minimal plastic", and its FAQ answer at line 36 says "Kraft paper and minimal plastic". The homepage (`src/pages/index.astro:51`, "Every product and its packaging are plastic-free, start to finish"), About (`src/pages/about/index.astro:14`, "Every product and its packaging skips plastic entirely") and the "Is it really plastic-free? Yes" FAQ on 40 product pages say the opposite. Answer engines can quote either. Proposal 46 (owner fact: what the packaging really uses).

  Fix: proposals 6, 39 and 45 now; 4-11, 23-27, 37 and 46 once you confirm the materials and the packaging. Sprint: 2A-2C / 3A / 3B
- **Three products are described as "plantable" when they aren't** (Paddy Toran, Upcycled Diary A5, Travel Kit). Unchanged. Fix: proposal 31. Sprint: 2A-2C
- **The Pawfect calendar's donation is described two different ways, with no ledger row, and the charity link is dead.** `products/pawfect-pet-desk-calendar-2026.md:96` says "20% of all sales"; `guides/5-personalized-gifting-ideas-for-this-christmas.md:58` (and FAQ lines 34 and 38) says "a portion of every purchase" and links to www.adoptdontshop.in (404). Unchanged. Fix: proposals 21 and 21g (owner fact). Sprint: 2A-2C / 3A
- **Paddy Toran contradicts the shipping policy and itself** (`products/paddy-toran.md:91` "Ships within 7 days" vs 2-3 working days; "rural artisans" vs the Pune team). Unchanged. Fix: proposal 32. Sprint: 2A-2C
- **The returns policy contradicts itself.** `pages/terms.md:43` says 48 hours, with refunds possible; `pages/shipping-and-returns.md:29-31`, `pages/faq.md:46` and `public/llms.txt:33` say no refund or exchange, and 12 hours for missing items. Fix: proposal 2 (your decision). Sprint: 3A-3E
- **"Made to order" vs "ships from stock."** `pages/shipping-and-returns.md:27` vs 35 live product pages (re-counted today). Fix: proposal 3 (your decision). Sprint: 2A-2C
- **Retired product pages' Product schema says InStock** (4 pages; all noindex and out of the sitemap, so exposure is low). Fix: proposal 20. Sprint: 2E
- **Every crawler fails at ecohappy.in.** At the origin today, GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, bingbot, Googlebot and Applebot all got 200 for /faq/, and robots.txt allows everyone. At ecohappy.in the name doesn't resolve. This clears with Critical 1. Sprint: 3F

### Medium
All unchanged from 2 Oct.
- **Homepage hero:** "Dispatched in" with nothing after it, and a "Shipping & returns" link that goes nowhere (`src/pages/index.astro:93,95`). Proposal 1. Sprint: 1B/2E
- **No Privacy Policy page** (`pages/terms.md:68` refers to one). Escalation 7. Sprint: 3E
- **The Contact page shows leftover Wix markdown** (`pages/contact.md:20-44`). Proposal 14. Sprint: 3E
- **Orphan FAQ answers** pasted at the end of 17 product descriptions. Proposal 12. Sprint: 2A-2C
- **The FAQ describes the pencil wrongly:** "a seed capsule at one end instead of graphite lead" (`pages/faq.md:30`), while the product page says graphite core. Proposal 33. Sprint: 2G
- **23 product descriptions stop mid-sentence** (the `seoDescription` Google shows, which is also the Product schema `description`). Proposal 34. Sprint: 2A-2C / 2E
- **"Hand-made in Pune" on items that may be bought in** (tea infuser, cutlery kit, toothbrush), and llms.txt's "Eco Happy manufactures what it sells". Proposal 36 (owner fact). Sprint: 2A-2C
- **Buyer questions: 7 have no answering page and 7 are only partly answered** (one partial added today, see Question coverage). Sprint: 2G/3A
- **The Corporate Gifting page has no answer text**: not one question heading, so nothing on minimum order, lead time, the Diwali order-by date or GST invoices, 36 days before Diwali. Sprint: 2G/3A
- **2026-edition calendars, planners and the hamper are still sold as In Stock in October.** Your decision. Sprint: 2A-2C
- **Terms still names the old domain and has a typo** (`pages/terms.md:83`, `:63`). Proposal 13. Sprint: 3A-3E
- **Thin or under-sourced blog posts:** 8 under 400 words, 9 with fewer than 1 number or named source per 100 words, 5 without a cover photo, 1 stock cover. Sprint: 3A
- **4 product descriptions are under 150 words** (toothbrush 94, mandala-book 139, cutlery kit 147, keychain kit 147). Sprint: 2A-2C
- **Photography:** 8 live products have fewer than 3 photos, and 8 have a photo under Google Shopping's 800 px minimum (16 photos, re-checked against the actual image files today). Sprint: 2F

### Low
- **Extended today: retired category names in 29 live product descriptions, not 6.** Each reads "[Product] is part of Eco Happy's [old name] range." Besides "Home & Travel" (6 pages, logged 2 Oct), today's sweep found "Seed Pencils & Pens" (6 pages), "Kits & Seeds" (3 live), "Notebooks, Diaries & Planners" (5), "Upcycled Fabric" (5), "Gift Hampers & Boxes" (2) and "Calendars" (2), all product-type categories retired on 17 Sep. The page titles and photo descriptions use the same old names, but there they read as plain descriptions ("Foldable Cloth Bag | Upcycled Fabric"), so only the "range" sentence needs changing. Proposal 41, extended. Sprint: 2A-2C
- **Extended today: product names.** Besides the coasters and seed paper (2 Oct, proposal 42), the kites are named "Eco happy kites- set of 10" (lowercase brand, stray hyphen) at `products/plantable-kites-set-of-10.md:2`, and that name reaches everything built from it: the page title, H1, Product schema, product cards and the "often paired with" line on 8 other product pages (11 built pages in all). Proposal 42, extended. Sprint: 2A-2C
- **New: shipping wording overlaps at exactly Rs 1,000.** `pages/shipping-and-returns.md:19` ("orders up to Rs 1,000 are charged Rs 100, orders between Rs 1,000 and Rs 1,500 are charged Rs 150"), `pages/faq.md:34` and `public/llms.txt:30` all put Rs 1,000 in both tiers. Checkout (`netlify/functions/create-order.js:16`) charges Rs 100 on a Rs 1,000 order, and an order can land on exactly Rs 1,000 (4 keychain kits at Rs 250, or 5 notebook sets at Rs 200). Proposal 44. Sprint: 3A-3E
- Answer lengths: 39 of the 42 live product answers are under 40 words (script count); 10 of the 13 /faq/ answers are outside 40-60. Sprint: 2A-2C / 2G
- No WebSite schema on the home page. Proposal 17. Sprint: 2E
- `/thank-you/` is noindex but listed in the sitemap (`astro.config.mjs:16`). Proposal 18. Sprint: 3F
- og:image width/height are missing sitewide (deferred on purpose; og:image:alt is present). Sprint: 2E
- No IndexNow key and no sitemap `lastmod`. Sprint: 3G
- "Last updated" dates: /faq/ is fixed in the build; Shipping & Returns shows the date but has none in schema (proposal 43); About, Terms and Contact show no date. Sprint: 3B
- Placeholder SKU '100' on recycled-paper-notebook-set-of-2. Proposal 19. Sprint: 2A
- The homepage says "Three quick calculators" but there are four. Proposal 28. Sprint: 3B
- Em dashes written as `&mdash;` (1 on the homepage, 4 on /impact-calculator/), and " -- " used as a dash on Shipping & Returns line 27 and several product pages. Proposal 28. Sprint: 1B
- Copy glitches (unchanged): "make a conscious choice" / "eco-conscious" (4 products), "EMBEDED", "help help", "Indie!Get", "gree", "often paired with Desk Calendar 2024", the coasters' garbled line (proposal 40). Newly noticed: "indigenous- desi" on the five rakhi pages (fixed by proposal 6), and, from this morning's site monitor, the Christmas post's headings end in a stray " -" (`guides/5-personalized-gifting-ideas-for-this-christmas.md:54,56,62,66,74,78`; fix in the Christmas refresh). Sprint: 2A-2C / 3A
- Headings jump from h1 to h3 on 10 pages; partners.json lists an unverified partner, "KNAG". Sprint: 1B / Sprint 0
- Two old posts are live but unlinked (7-best-ways, positive-environmental-news-2025); the zero-waste-birthday FAQ still says "Return Gifts page" (proposal 16). Sprint: 3A
- Repo hygiene: the GitHub repo is public; a stray empty `~/Documents/Araatrika/.git`; `.gitignore` lacks `growth/`, `audits/` and `*.skill`; the old empty `.git/objects/maintenance.lock`. Proposal 30. Sprint: 3F
- The founder schema lists only 2 of the 5 press pieces. Sprint: 2E

## Fact consistency (canonical fact → pages that agree / contradict / missing)
Re-checked today (3 Oct) with a fresh grep of every product, guide, page, llms.txt, the Netlify function data and the built pages. Unchanged since 2 Oct except the rows marked (3 Oct).

| Canonical fact (source) | Agree | Contradict | Missing / owner fact |
|---|---|---|---|
| Shipping Rs 100 up to Rs 1,000 · Rs 150 up to Rs 1,500 · free above (site.json + Shipping & Returns) (3 Oct) | FAQ; the 38 buy-now product pages; Product schema shippingDetails (46/46); llms.txt (in the unpushed build); checkout and invoice code (same tiers, read from site.json) | no contradiction, but S&R, FAQ and llms.txt word the tiers so that exactly Rs 1,000 falls in both, while checkout charges Rs 100 (proposal 44) | homepage, Corporate Gifting; the 4 made-to-order bulk pages (quoted on WhatsApp) |
| Delivery 5-7 business days in India (site.json + S&R) | FAQ; 38 buy-now product pages; schema transitTime 5-7 | none | none |
| Dispatch 2-3 working days (S&R) | FAQ; schema handlingTime 2-3; product pages "usually within 3 working days" | **Paddy Toran "Ships within 7 days"** | homepage hero shows "Dispatched in" with no value |
| Stock status: "every product is made to order" (S&R) | guides; the 4 bulk SKUs (MadeToOrder) | 35 live product pages "ships from stock" + InStock; Pawfect "Pre-order" + "ships from stock" | owner decides (proposal 3) |
| Returns: no refund/exchange; defective via support; missing items within 12 h (S&R) | FAQ; llms.txt; schema MerchantReturnNotPermitted | Terms section 5 (48 h; replacements and refunds possible) | owner decides (proposal 2) |
| International: priced by destination and weight, confirm on WhatsApp (FAQ) | Customisation page; llms.txt | none | S&R doesn't mention international |
| Payment: Razorpay cards, UPI, net banking (FAQ) | Terms; llms.txt | checkout currently errors (Razorpay keys missing, site monitor) | cash on delivery not stated (owner fact) |
| Bulk minimum: depends on product; 50- and 100-unit sets (FAQ) | product pages; kites "Minimum order: 10 units" (= the set of 10); seed paper "MOQ 100" for cards | none | Corporate Gifting page |
| Custom lead time: about 3 days after WhatsApp confirmation (bulk product pages) | guides | none | 500+ unit runs and sample time; Pawfect print time (owner facts) |
| GST invoice on request, GSTIN 27BSBPK1519C1Z8 (site.json, footer) | product pages; llms.txt | none | no FAQ question (proposal 15) |
| Contact: WhatsApp (the site.json number); email hi@ecohappy.in | 228 direct wa.me links, all with the same number; the Contact page's wa.me/message short link (checked 2 Oct: it opens the "Happy Pencils" WhatsApp Business account, same number); no raw phone digits in visible text | none | the email doesn't work (Critical); the WhatsApp Business display name is still "Happy Pencils"; (3 Oct) the fallback contact@happypencils.in has only one mail record, mx3.zoho.com |
| Who makes the products: "made in Pune by the women-led team" (site.json, llms.txt) | pencils, diaries, seed paper, bags | Paddy Toran "woven by rural artisans"; steel cutlery/infuser and toothbrush probably sourced | owner fact (proposal 36) |
| Seed pencil construction: newspaper body, graphite core, seed capsule (product page) | seed-pencils-set-of-4-boxes | /faq/ "instead of graphite lead" | none |
| Brand: Eco Happy (legal name Araatrika; also Happy Pencils) (3 Oct) | schema, footer, llms.txt; visible "Happy Pencils" appears only inside quoted Google reviews and the review-count attribution, which is correct | Terms contact line points to www.happypencils.in; the kites product name "Eco happy kites- set of 10" lowercases the brand on 11 built pages (proposal 42) | GBP still "Happy Pencils" (owner action, known) |
| Product availability | 38 live non-bulk InStock + 4 MadeToOrder | 4 retired pages say "no longer available" but schema says InStock; 5 "2026" products In Stock in October | owner decides 2027 editions |
| Pawfect calendar donation (no canonical source; no ledger row) | none | product page "20% of all sales ... #HashAdoptDontShop" vs Christmas post "a portion of every purchase supports Hash Adopt Don't Shop, Bangalore" (link returns 404) | owner fact (proposals 21, 21g) |
| Product categories (site.json `categories`) (3 Oct) | `categoryName` on all 46 products; breadcrumbs and category pages | 29 live product descriptions name a product-type category retired on 17 Sep (Home & Travel, Seed Pencils & Pens, Kits & Seeds, Notebooks, Diaries & Planners, Upcycled Fabric, Gift Hampers & Boxes, Calendars) | none (proposals 40-41) |
| Seed rakhi materials: "100% cotton thread along with local indigenous- desi seeds" (the 5 single-rakhi pages) (3 Oct, new row) | the Evil Eye rakhi's photos (crocheted thread band, seeds in the tassels, paper card) | the absolute "100% biodegradable and environment friendly." on the same 5 pages (proposal 6) | Festive Kit contents; whether the card's "soak overnight" step applies to all 5 (owner) |
| Packaging: "Every product and its packaging are plastic-free" (homepage `index.astro:51`, About `about/index.astro:14`) (3 Oct, new row) | the "Is it really plastic-free?" FAQ on 40 product pages; the 2026 plastic-rules post (paper, kraft, cloth) | `guides/what-are-sustainable-gifts-why-they-matter-more-than-ever.md:36,52` "kraft paper and minimal plastic" (found by the 3 Oct site monitor) | owner fact: what the packaging really uses (proposal 46) |

## Question coverage (35 questions: 14 answered live + 2 answered only in the unpushed build · 7 partial · 5 contradicted/unsubstantiated · 7 unanswered)
The question → URL map is in `growth/question-bank.md` (1 question added today). No content changed since 2 Oct, so only the new row and the Children's Day status moved.
- **Contradicted or unsubstantiated (5), unchanged in number:** the return/refund policy; the damaged or missing item window; in stock vs made to order; "are your products really plastic-free?" (now also contradicted by the blog's "kraft paper and minimal plastic" packaging line); what the pencils are made from (FAQ "instead of graphite lead").
- **Unanswered (7), unchanged:** cash on delivery; seed shelf life; eco-friendly Diwali gifts for employees; sustainable wedding return gifts; plastic-free Children's Day gifts (**its publish-by date is today**); 2027 calendars, planners and hampers; the last date to order Diwali logo gifts (owner fact).
- **Partial (7):** GST invoice; how to plant a seed pencil; what seed paper is made of; custom-order lead time; samples before bulk orders; kids' birthday return gifts; **new: how to plant a seed rakhi.** Each rakhi page has a "how to use" list but no question heading, and the packaging card's "Soak the rakhi overnight, plant it next day" (photo 2 of the Evil Eye rakhi) isn't on the site.
- **Answered only after the push (2):** the two textile-waste questions (959c52a).
- **Answered (14), unchanged:** shipping cost, delivery time, international, payment; whether seed pencils grow, which seeds, sprouting time, safe for children, what if one doesn't sprout; minimum order, logo printing, corporate quotes; Sankranti kites; Christmas gifts for colleagues (with the dead-charity-link caveat, proposal 21g).

Answer-block check on /faq/ today: all 13 answers sit directly under a heading phrased as the question and answer it in the first sentence or two; 10 of them are shorter than the 40-60 word target (the shortest, "How do I pay?", is 11 words). /gifting/corporate/ and /gifting/seasonal/ have no question headings at all, which is the main coverage gap for October buyers.

## Citability scorecard — products
Unchanged since 2 Oct except the rows and the note marked 3 Oct.

| Product | Answer | Words | Imgs | Alt | ≥800px | FAQ | SKU | SEO title/desc | Green-claim | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| advanced-mandala-book-with-colour-pencils | 28w | 155 | 2 | 2/2 | ✗ | 2 | ✓ | T/D (desc cut off) | plastic-free template | retired (noindex, out of sitemap; schema says InStock) |
| bamboo-toothbrush-set-of-2 | 17w | 94 | 4 | 4/4 | ✓ | 2 | ✓ | T/D | plastic-free template; "charcoal-infused bristles" vs plastic-free; "hand-made in Pune" on a sourced item? | needs owner fact · bristle material not stated |
| beginners-mandala-book-with-colour-pencils | 28w | 157 | 2 | 2/2 | ✗ | 2 | ✓ | T/D (desc cut off) | plastic-free template | retired (noindex, out of sitemap; schema says InStock) |
| checkerboard-planner-2026 | 35w | 183 | 4 | 4/4 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "no trees were harmed" | needs owner fact · 2026 edition in October |
| customised-seed-pencils-100-bulk | 40w | 182 | 4 | 4/4 | ✓ | 5 | ✓ | T/D (desc cut off) | plastic-free template; "save the environment"; "sustainability" slogan | ready |
| customised-seed-pencils-50 | 37w | 192 | 3 | 3/3 | ✗ | 5 | ✓ | T/D (desc cut off) | plastic-free template; "save the environment"; "sustainability" slogan | ready |
| cutlery-kit | 18w | 147 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free template; "hand-made in Pune" on a steel item? | needs owner fact · orphan FAQ text |
| desk-calendar-2024 | 35w | 50 | 4 | 4/4 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template | retired (noindex, out of sitemap; schema says InStock) |
| desk-calendar-2026 | 35w | 181 | 5 | 5/5 | ✓ | 4 | ✓ | T/D | plastic-free template; "Fully biodegradable" | needs owner fact · orphan FAQ text; 2026 edition in October |
| diy-animal-keychain-kit | 16w | 147 | 4 | 4/4 | ✓ | 2 | ✓ | T/D | plastic-free template | close · orphan FAQ text |
| foldable-cloth-bag | 26w | 169 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free template; "sustainability" slogan | ready · orphan FAQ text |
| furbaby-premium-gift-box | 16w | 186 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free template; "harm the planet" | needs owner fact |
| grow-me-kit | 41w | 206 | 4 | 4/4 | ✓ | 5 | ✓ | T/D | ok | needs owner fact · pot material not stated; hero product for the Children's Day guide |
| mandala-book | 33w | 139 | 2 | 2/2 | ✗ | 4 | ✓ | T/D | plastic-free template | close |
| mandala-books-set-with-colour-pencils | 18w | 161 | 2 | 2/2 | ✗ | 2 | ✓ | T/D | plastic-free template; "100% Sustainable" | retired (noindex, out of sitemap; schema says InStock) |
| multicolour-laptop-sleeve | 15w | 191 | 2 | 2/2 | ✓ | 3 | ✓ | T/D | plastic-free template; "protecting our planet" | needs owner fact · materials not stated |
| newspaper-pencil-box-set-of-2 | 21w | 169 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free template | ready |
| newspaper-pencils-100-bulk | 21w | 151 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free template; "save the environment"; "sustainability" slogan | ready |
| paddy-toran | 34w | 188 | 2 | 2/2 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% natural"; "plantable" template on a non-plantable product | needs owner fact · "Ships within 7 days" vs 2-3 working days; "rural artisans" vs "Pune team" |
| pawfect-pet-desk-calendar-2026 | 37w | 208 | 3 | 3/3 | ✓ | 5 | ✓ | T/D | plastic-free template; "20% of all sales" (donation, no ledger) | needs owner fact · "Pre-order" vs "ships from stock"; two paper materials; photos go to a dead mailbox; 2026 edition in October; the Christmas post describes the donation differently and links to a dead charity site (21g) |
| plant-me-diary-a5 | 37w | 151 | 4 | 4/4 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "sustainability" slogan | ready |
| plantable-coasters-30-units | 36w | 166 | 3 | 3/3 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "contribution to reforestation" (new 2 Oct) | close · garbled template line, "Home & Travel range", stray spaces in the name (proposals 39-42) |
| plantable-kites-set-of-10 | 38w | 163 | 2 | 2/2 | ✓ | 4 | ✓ | T/D | plastic-free template | close · product name "Eco happy kites- set of 10" (proposal 42, new 3 Oct) |
| plantable-tricolour-flags-pack-of-30 | 37w | 155 | 5 | 5/5 | ✗ | 4 | ✓ | T/D (desc cut off) | plastic-free template | ready · orphan FAQ text |
| recycled-paper-notebook-set-of-2 | 24w | 167 | 3 | 3/3 | ✗ | 2 | ✓ | T/D | plastic-free template; "zero trees cut" | needs owner fact · SKU '100' placeholder; orphan FAQ text |
| reusable-tea-infuser | 26w | 154 | 3 | 3/3 | ✓ | 2 | ✓ | T/D (desc cut off) | plastic-free template; "thousands of single-use tea bags"; "hand-made in Pune" on a steel item? | needs owner fact |
| scrub-pads-set-of-4 | 25w | 158 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free template; "100% Biodegradable"; "Non-Toxic"/"antimicrobial"; "organic latex" | needs owner fact |
| seed-balls-set-of-10 | 38w | 174 | 4 | 4/4 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "no chemicals"; "100% natural" | needs owner fact · orphan FAQ text |
| seed-paper-a4-set-of-4 | 39w | 220 | 3 | 3/3 | ✓ | 5 | ✓ | T/D (desc cut off) | plastic-free template; "Saves trees" | needs owner fact |
| seed-pencils-set-of-4-boxes | 50w | 236 | 3 | 3/3 | ✓ | 5 | ✓ | T/D | ok | ready |
| seed-pens-100-bulk | 39w | 219 | 3 | 3/3 | ✓ | 5 | ✓ | T/D (desc cut off) | plastic-free template; "carbon footprint"; "save the environment"; "sustainability" slogan | needs owner fact · ink refill not stated |
| seed-pens-set-of-10 | 37w | 220 | 4 | 4/4 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "carbon footprint"; "sustainability" slogan | needs owner fact · ink refill not stated |
| seed-rakhi-evil-eye-band | 36w | 170 | 4 | 4/4 | ✗ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% biodegradable" | close · the "100% biodegradable" line can go now, no new facts (proposal 6) · orphan FAQ text |
| seed-rakhi-festive-kit | 37w | 152 | 1 | 1/1 | ✓ | 5 | ✓ | T/D (desc cut off) | plastic-free template | close · orphan FAQ text; kit contents not stated (owner fact) |
| seed-rakhi-lady-finger | 36w | 163 | 3 | 3/3 | ✗ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% biodegradable" | close · the "100% biodegradable" line can go now, no new facts (proposal 6) · orphan FAQ text |
| seed-rakhi-pumpkin | 35w | 158 | 3 | 3/3 | ✗ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% biodegradable" | close · the "100% biodegradable" line can go now, no new facts (proposal 6) · orphan FAQ text |
| seed-rakhi-spinach-and-bittergourd | 36w | 161 | 3 | 3/3 | ✗ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% biodegradable" | close · the "100% biodegradable" line can go now, no new facts (proposal 6) · orphan FAQ text |
| seed-rakhi-sunflower | 35w | 158 | 2 | 2/2 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% biodegradable" | close · the "100% biodegradable" line can go now, no new facts (proposal 6) · orphan FAQ text |
| sunshine-hamper-2026 | 35w | 175 | 3 | 3/3 | ✓ | 4 | ✓ | T/D | plastic-free template; "100% Sustainable"; "sustainability" slogan | needs owner fact · orphan FAQ text; 2026 edition in October |
| sunshine-planner-2026 | 35w | 183 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | plastic-free template; "no trees were cut" | needs owner fact · 2026 edition in October |
| travel-kit | 34w | 181 | 5 | 5/5 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "hundreds of single-use items"; "plantable" template on a non-plantable product | needs owner fact · brush bristle material not stated; orphan FAQ text |
| upcycled-bedsheet | 25w | 165 | 4 | 4/4 | ✓ | 2 | ✓ | T/D (desc cut off) | plastic-free template; "thousands of liters of water" (impact, no ledger) | needs owner fact · orphan FAQ text |
| upcycled-cloth-bags-set-of-10 | 29w | 161 | 1 | 1/1 | ✓ | 2 | ✓ | T/D (desc cut off) | plastic-free template; "tons of fabric" (impact, no ledger) | needs owner fact |
| upcycled-cloth-bags-set-of-5 | 29w | 161 | 1 | 1/1 | ✓ | 2 | ✓ | T/D (desc cut off) | plastic-free template; "tons of fabric" (impact, no ledger) | needs owner fact |
| upcycled-diary-a5 | 36w | 190 | 4 | 4/4 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "sustainability" slogan; "plantable" template on a non-plantable product | needs owner fact · orphan FAQ text |
| upcycled-patchwork-fabric | 15w | 296 | 5 | 5/5 | ✓ | 2 | ✓ | T/D | plastic-free template; "guilt-free"; "greener, more vibrant world" | close |

All 46 Product schemas have a name, images, a price matching the visible price, availability (MadeToOrder on the 4 bulk SKUs), shippingDetails matching the site.json tiers, and a MerchantReturnPolicy. None publishes an aggregateRating, which is correct because there are no on-site reviews. The schema problems are the 4 retired pages (InStock) and the 23 cut-off descriptions.

New on 3 Oct: proposal 41 now covers 29 live rows, not 6. Old category names in the "is part of Eco Happy's ... range" sentence: Seed Pencils & Pens (customised-seed-pencils-100-bulk, customised-seed-pencils-50, newspaper-pencil-box-set-of-2, newspaper-pencils-100-bulk, seed-pens-100-bulk, seed-pens-set-of-10); Kits & Seeds (diy-animal-keychain-kit, seed-balls-set-of-10, seed-paper-a4-set-of-4, plus the 3 retired mandala sets); Notebooks, Diaries & Planners (checkerboard-planner-2026, plant-me-diary-a5, recycled-paper-notebook-set-of-2, sunshine-planner-2026, upcycled-diary-a5); Upcycled Fabric (foldable-cloth-bag, multicolour-laptop-sleeve, upcycled-bedsheet, upcycled-cloth-bags-set-of-10, upcycled-cloth-bags-set-of-5); Gift Hampers & Boxes (furbaby-premium-gift-box, sunshine-hamper-2026); Calendars (desk-calendar-2026, pawfect-pet-desk-calendar-2026); Home & Travel (bamboo-toothbrush-set-of-2, cutlery-kit, plantable-coasters-30-units, reusable-tea-infuser, scrub-pads-set-of-4, travel-kit). Also checked today: every schema price equals the visible price (20 sale prices included), and the Sunshine Planner's three shared Checkerboard Planner photos are byte-identical shared shots, not a mix-up.

## Citability scorecard — guides
Unchanged since 2 Oct except the row marked 3 Oct.

| Guide | Answer block | Words | Stats/100w | Desc | Cover | Verdict |
|---|---|---|---|---|---|---|
| 5-personalized-gifting-ideas-for-this-christmas | ✓ | 478 | 0.4 | 138 | ✓ | close (refresh for Christmas 2026 by 13 Nov; donation line links to a dead site and disagrees with the product page, proposal 21g) |
| 7-best-ways-to-stay-motivated-as-a-small-business-owner | n/a | 648 | n/a | n/a | n/a | marked "redirect" but live and unlinked (owner call) |
| embracing-sustainability-top-eco-friendly-corporate-gifting-trends-for-2025 | ✓ | 342 | 0.0 | 123 | — | needs work |
| how-small-businesses-can-reduce-their-carbon-footprint | ✓ | 359 | 0.0 | 130 | ✓ | close |
| international-zero-waste-day | ✓ | 230 | 0.4 | 122 | ✓ | close |
| plantable-kites-soaring-high | ✓ | 111 | 0.9 | 137 | ✓ | close |
| positive-environmental-news-of-2025 | n/a | 346 | n/a | n/a | ✓ | marked "redirect" but live and unlinked (owner call); title and old-domain link fixed today |
| sustainable-stationery-for-luxury-resorts-across-the-globe | ✓ | 118 | 0.0 | 133 | — | needs work · "genuinely lower-impact than what it replaces" (proposal 45, new 3 Oct); expand with a client story |
| the-70-percent-textile-recovery-number-behind-your-gift-bag (new, unpushed) | ✓ | 783 | 3.1 | 151 | — | close: all 9 figures match the PIB release of 10 Mar 2026; add the source link and a cover photo (proposal 29) |
| the-truth-about-sustainable-products-what-s-real-vs-greenwashing | ✓ | 302 | 1.0 | 139 | ✓ | close (merge candidate) |
| understanding-sustainable-labels-materials-and-marketing-claims-as-a-consumer | ✓ | 287 | 0.0 | 125 | ✓ | close (merge candidate) |
| what-are-sustainable-gifts-why-they-matter-more-than-ever | ✓ | 736 | 0.3 | 129 | — | close |
| what-indias-2026-plastic-rules-mean-for-corporate-gifting | ✓ | 748 | 3.5 | 145 | — | close |
| zero-waste-birthday-gifts | ✓ | 35 | 0.0 | 140 | stock | close (expand for Children's Day) |

All 14 posts carry Article + BreadcrumbList + FAQPage schema, with an author Person linked by sameAs.

## Redirect coverage (45/45 products · 12/12 guides · 13/13 pages · 0 chains · 0 dead targets)
From the script, plus a spot check on the live origin today: /product-page/evil-eye-seed-rakhi, /shipping-returns, /terms-conditions, /blog, /learn/, /gifting/return-gifts/, /gifting/bulk-and-custom/, /shop/home-and-travel/ and /shop-3 each return a single 301 to the right page. /growth/, /growth/question-bank.md, /audits/, /.env, /.git/config, /knowledge.md, /claude-seo/, /package.json and /netlify.toml all return 404 on the origin, so no working file or customer data is reachable.

## Proposed edits waiting for your OK (exact before → after)
Reply with the numbers you approve. Items marked [fill in] need a fact from you first. Claude applies everything approved in one batched commit, and you then push once.

**Proposals 1-43 are still open.** The exact text is in `growth/reports/citability-2026-09-28.md` (1-19), `citability-2026-10-01.md` (20-38) and `citability-2026-10-02.md` (14 and 21 updates, 21g, 39-43). None of those files has changed. Updated today: 6, 41 and 42. New today: 44, 45 and 46.

**No-new-facts batch to approve first: 6, 12, 22, 31, 33, 35, 39-42, 44, 45.** Together these clear the impact-number Critical (22, 35) and the rakhi, coaster and hotel-post green claims (6, 39, 45), plus the worst copy problems.

**Updated today:**

6. **Seed rakhis ×5: no new facts needed any more.** Pages: `seed-rakhi-evil-eye-band.md`, `seed-rakhi-lady-finger.md`, `seed-rakhi-pumpkin.md`, `seed-rakhi-spinach-and-bittergourd.md`, `seed-rakhi-sunflower.md`.
   - Delete the line "100% biodegradable and environment friendly." (`seed-rakhi-evil-eye-band.md:104`, where it's a list item, `seed-rakhi-lady-finger.md:96`, `seed-rakhi-pumpkin.md:95`, `seed-rakhi-spinach-and-bittergourd.md:97`, `seed-rakhi-sunflower.md:92`).
   - Tidy the material line just above it, on all 5 pages. Before: "These Rakhis are made using 100% cotton thread along with local indigenous- desi seeds" After: "These rakhis are made from 100% cotton thread with local desi (indigenous) seeds."
   - Optional, only if the same card goes with all five: add "After Raksha Bandhan, soak the rakhi overnight and plant it the next day." [confirm]. This comes from the packaging card in the Evil Eye rakhi's second photo.

41. **Retired category names: 23 more pages** (the 6 "Home & Travel" pages from 2 Oct stay as written there). Same pattern on each page.

    Before: "[Product] is part of Eco Happy's [old name] range."

    After: "[Product] is part of Eco Happy's [current category](/shop/[slug]/) range."

    | Page (line) | Old name | Current category |
    |---|---|---|
    | customised-seed-pencils-100-bulk.md:108 · customised-seed-pencils-50.md:115 · newspaper-pencil-box-set-of-2.md:92 · newspaper-pencils-100-bulk.md:86 · seed-pens-100-bulk.md:101 · seed-pens-set-of-10.md:102 | Seed Pencils & Pens | [Bulk Gifting & Branding](/shop/corporate-bulk-and-branding/) |
    | diy-animal-keychain-kit.md:91 · seed-paper-a4-set-of-4.md:203 | Kits & Seeds | [Bulk Gifting & Branding](/shop/corporate-bulk-and-branding/) |
    | seed-balls-set-of-10.md:96 | Kits & Seeds | [Employee Welcome Kits](/shop/employee-welcome-kits/) |
    | plant-me-diary-a5.md:107 · recycled-paper-notebook-set-of-2.md:82 · upcycled-diary-a5.md:105 | Notebooks, Diaries & Planners | [Everyday Desk Essentials](/shop/everyday-desk-essentials/) |
    | checkerboard-planner-2026.md:105 · sunshine-planner-2026.md:103 | Notebooks, Diaries & Planners | [Festive & Seasonal Corporate Gifting](/shop/festive-corporate-gifting/) |
    | foldable-cloth-bag.md:87 · upcycled-cloth-bags-set-of-10.md:74 · upcycled-cloth-bags-set-of-5.md:75 | Upcycled Fabric | [Everyday Desk Essentials](/shop/everyday-desk-essentials/) |
    | multicolour-laptop-sleeve.md:93 · upcycled-bedsheet.md:90 | Upcycled Fabric | [Client & Leadership Hampers](/shop/client-gift-hampers/) |
    | furbaby-premium-gift-box.md:87 · sunshine-hamper-2026.md:98 | Gift Hampers & Boxes | [Client & Leadership Hampers](/shop/client-gift-hampers/) |
    | desk-calendar-2026.md:107 · pawfect-pet-desk-calendar-2026.md:108 | Calendars | [Festive & Seasonal Corporate Gifting](/shop/festive-corporate-gifting/) |

    The current category is each product's own `categoryName` in site.json, so no new fact is involved. The 3 retired mandala sets can stay as they are (noindexed).

42. **Product names: add the kites.** `plantable-kites-set-of-10.md:2`. Before: "Eco happy kites- set of 10". After: "Plantable Kites - Set of 10" (it matches the page address), or "Eco Happy Kites - Set of 10" if you'd rather keep the brand in the name. The old name is also typed out, and would change to match, at lines 20 and 25 (photo descriptions), 31 (Google title), 34 (answer), 57 (FAQ question) and 101, and in the "often paired with" line of 8 pages: `paddy-toran.md:95`, `plantable-tricolour-flags-pack-of-30.md:108`, `seed-rakhi-evil-eye-band.md:108`, `seed-rakhi-festive-kit.md:94`, `seed-rakhi-lady-finger.md:102`, `seed-rakhi-pumpkin.md:101`, `seed-rakhi-spinach-and-bittergourd.md:103`, `seed-rakhi-sunflower.md:98`. The coasters and seed-paper names from 2 Oct are unchanged.

**New today:**

44. **Shipping wording at exactly Rs 1,000.** No new facts: it matches what checkout already charges. It needs your OK because two of the three lines are on the policy page and the FAQ.
    - `pages/shipping-and-returns.md:19`. Before: "orders between Rs 1,000 and Rs 1,500 are charged Rs 150". After: "orders above Rs 1,000 and up to Rs 1,500 are charged Rs 150".
    - `pages/faq.md:34`. Before: "orders from ₹1,000 to ₹1,500 pay ₹150". After: "orders above ₹1,000 and up to ₹1,500 pay ₹150".
    - `public/llms.txt:30`. Before: "Rs 150 on orders from Rs 1,000 to Rs 1,500". After: "Rs 150 on orders above Rs 1,000 and up to Rs 1,500".
    - Then move the "Last updated" line on Shipping & Returns and the FAQ to the day this ships.
45. **Hotel-stationery post claim** (`guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md:48`). No new facts needed for the first version.

    Before: "Plantable and recycled-paper stationery solves both problems at once: it reads as premium, and it's genuinely lower-impact than what it replaces."

    After: "Plantable and recycled-paper stationery solves both problems at once: it reads as premium, and it's paper, not plastic."

    Better, if you can say what Six Senses actually received: "...it reads as premium, and the [items, e.g. newspaper pencils and seed-paper notecards] in each room replace plastic pens." [fill in]

46. **Packaging: one true answer everywhere** (owner fact first). Tell Claude what an order ships in (box or envelope material, tape, and any pouch, sleeve or filler). Then:
    - If nothing is plastic: `guides/what-are-sustainable-gifts-why-they-matter-more-than-ever.md:52`. Before: "We ship in kraft paper and minimal plastic, which sounds like a small thing..." After: "We ship in kraft paper with no plastic, which sounds like a small thing..." Line 36 (FAQ). Before: "Kraft paper and minimal plastic, to avoid undoing the lower-impact material choices with heavy gift wrap." After: "Kraft paper, with no plastic, so the packaging doesn't undo the product." Proposal 5 (homepage and About, 28 Sep) can then go ahead as written.
    - If some plastic is used (tape, a pouch, a sleeve): keep the blog's honest line as it is, and change proposal 5's homepage and About wording from "packed in paper and cloth, not plastic" to "packed in kraft paper, with [the plastic part] only where we still need it" [fill in]. The 40 product FAQs (proposal 4) then say the same.

## Content-queue additions (written to growth/content-queue.md)
- **Diwali (8 Nov), still OVERDUE, 36 days out.** Same blockers: the owner facts in Escalation 6 and the domain hold.
- **Children's Day (14 Nov): the publish-by date is today and nothing exists yet.** It needs no new owner facts (the Grow Me Kit, the mandala colouring book and the seed pencils already say what they are). If you say so before Monday 04:00 UTC, the 5 Oct weekly blog run can write "plastic-free Children's Day gifts" as an expansion of /blogs/zero-waste-birthday-gifts/ (35 words today); it would be two days late but still five weeks ahead of the day.
- **Christmas refresh (by 13 Nov, 41 days), wedding return-gifts guide (by 31 Oct, 28 days), 2027 editions (your decision now):** unchanged. Fix the Christmas post's donation line (21g) before the refresh.
- **Logged from today's manual read:** retired category names on 29 pages; the kites name; the hotel post's "lower-impact" line; the Rs 1,000 wording; the rakhi materials and the packaging's soak-overnight step; and, from the site monitor, the blog's "minimal plastic" packaging line and the Christmas post's stray heading hyphens. Checked and cleared: the Sunshine Planner's shared photos, and the 64 product photos whose recorded sizes are the pre-shrink originals (same proportions as the files, so pages don't jump while loading).

## Changes since the last report (2 Oct)
- **Domain:** still on serverHold (day 7), RDAP unchanged since 27 Sep. New from your chat this morning: the NIXI ticket number, the stated reason (WHOIS discrepancies) and what your 1 Oct reply contained; Escalation 1 now gives the follow-up steps instead of the first-contact route.
- **Push:** still pending, the same 4 commits. GitHub `main` and the live origin are still c701a77.
- **Fixed on the live site:** nothing (no deploy since 24 Sep).
- **Fixed today:** nothing; no mechanical fix was due, so no commit.
- **Content:** no file in the repo or `growth/` changed between the 2 Oct run and this one; the git working tree is clean.
- **Owner replies on proposals:** none since 28 Sep. All earlier proposals are still open.
- **Newly found today (all pre-existing):**
  - High: the hotel-stationery post's "genuinely lower-impact than what it replaces" (proposal 45); the blog's "minimal plastic" packaging line (proposal 46, found by the site monitor).
  - Low: retired category names on 23 more product pages (41 now covers 29); the kites product name (42); the Rs 1,000 shipping wording (44).
  - Proposal 6 (seed rakhis) moved into the no-new-facts batch.
  - Question bank: 34 → 35 questions (how to plant a seed rakhi, partial).
- **Verified from this morning's site monitor (`site-audit-2026-10-03.md`) and folded in:** the blog's "kraft paper and minimal plastic" vs the plastic-free packaging promise (High, proposal 46) and the Christmas post's stray heading hyphens (Low). Its other new items (two redirects for http://www, paise in sale prices, missing security headers, the stale health-check script and config payment paths) are outside this audit's scope; see that report. It independently reached the same domain steps and the same happypencils.in mail-record note.
- **Checked and cleared today:** schema price = visible price on all 46 product pages (including the 20 sale prices); the homepage calculator figures are sourced on /impact-calculator/ (for example the UK Government's 2021 GHG conversion factors, via Climatiq); the checkout's copy of site.json matches the source; the Sunshine Planner's shared photos; the 64 pre-shrink photo sizes.
- **Rules (adds to `os-update-2026-10-01.md`, still unfolded):** item 4 now has dates. PPC Land (27 May 2026) and Search Engine Roundtable (14 Jul 2026) both list India among the first markets for Merchant Center's "AI performance insights" (share of voice, product-term insights, missing-attribute flags), arriving "in the coming months"; Search Engine Roundtable says it starts as a pilot with select US accounts. No amendment to the CCPA greenwashing guidelines and no 2026 enforcement action turned up; the latest primary source is still PIB's October 2024 release. Sources: https://ppc.land/googles-new-merchant-center-report-tracks-your-brand-in-ai-mode/ · https://www.seroundtable.com/google-merchant-center-ai-performance-insights-41675.html · https://www.pib.gov.in/PressReleasePage.aspx?PRID=2064963&reg=48&lang=2 · https://www.mondaq.com/india/consumer-law/1828468/greenwashing-in-india-legal-risks-of-esg-claims-explained-2026
- **Housekeeping:** question bank, content queue and config updated; backups in `growth/backups/` (`*.2026-10-03.bak`); raw script output in `citability-2026-10-03-raw.txt`.
- **Script totals:** 269 → 269 (High 2, Medium 94, Low 166, Info 7); the raw output is byte-identical to 2 Oct.

## What's already strong
- **Pipeline:** the Netlify origin serves GitHub `main` (all 76 sitemap pages return 200; its sitemap equals the build's minus the one unpushed post, and spot-checked pages differ only where the unpushed commits change them), and the build of local `main` is clean (81 pages in about 4 seconds).
- **Page basics:** every indexable page has a title and description of the right length, a self-referencing canonical, exactly one H1 and complete social-sharing tags.
- **Schema:**
  - JSON-LD is valid in all 82 built files.
  - Organization + LocalBusiness, with the canonical address, telephone and sameAs, is on 81 pages.
  - All 46 product pages carry Product schema with the visible price, shipping details that match the site.json tiers (2-3 days handling, 5-7 days transit) and a return policy.
  - /faq/ has FAQPage schema matching its 13 visible questions, and its date in the build.
  - All 14 posts have Article, Breadcrumb and FAQ schema with an author.
- **Crawlers:** robots.txt is open to every AI crawler, and all 12 bots tested get 200 at the origin.
- **Contact points:** no raw phone digits appear in visible text; all 228 direct WhatsApp links use the same number, and the business short link opens the same account.
- **Redirects:** every old Wix URL redirects in one hop.
- **Privacy:** no working file or customer data is reachable online.
- **Content:** the two newest posts (2026 plastic rules, 3.5 sourced figures per 100 words; textile recovery, 3.1, waiting for the push) are the most citable pages on the site, and the impact calculator names a source for every emission factor and labels its one in-house estimate (notebook weight) as such.

## Next-action recommendation
1. **Owner, today or Monday:** follow Escalation 1 (match the Spaceship registrant to the Aadhaar, send the fuller reply on the NIXI thread, call NIXI on Monday, open a Spaceship ticket); add the Razorpay keys in Netlify, then push the 4 commits once; decide on mail for hi@ecohappy.in, or let Claude switch to contact@happypencils.in for now. (3F/3G/3E)
2. **Owner, this week:** reply "OK 6, 12, 22, 31, 33, 35, 39-42, 44, 45". None of these needs a new fact; together they clear the impact-number Critical on the bedsheet and both cloth-bag sets and the rakhi, coaster and hotel-post green claims. Then send the Diwali facts (last logo-order date, 500+ lead time, price bands, COD), so the Diwali guide and a question-and-answer block on /gifting/corporate/ can be written, and say what an order's packaging really uses (proposal 46). Claude applies everything in one batched commit; you push once. (2A-2C / 2G / 3A)
3. **Owner, before Monday 04:00 UTC:** tell Claude whether the 5 Oct weekly blog run should write the Children's Day gifts guide (due today, needs no new facts), and decide on the 2027 calendars. (3A)

Audit complete. Reply with which report-only items to fix.
