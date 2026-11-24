# Citability Audit — 2026-10-02

## Summary
**ecohappy.in is still offline: the .IN registry hold ("serverHold") is on day 6.** RDAP still shows 27 Sep 04:16 UTC as the last change (checked 2 Oct, 03:34 UTC), and Google and Cloudflare DNS still answer "domain not found". The site itself is healthy on Netlify and matches GitHub `main` (c701a77) page for page, so the deploy pipeline works; nothing new has gone live since 24 Sep only because the waiting commits haven't been pushed.

Mode A (content collections) and Mode B ran on a fresh build of local `main` (81 pages, built cleanly in a copy outside the synced folder), plus live probes of the Netlify origin (ecohappy.netlify.app). Deploy probe: the origin's sitemap equals the build's minus the one unpushed post, so the pipeline is healthy. One mechanical schema fix was committed today (17b7dff), so **4 commits are now waiting for your push**. Script totals are identical to yesterday (269 findings). No owner facts or decisions have arrived since 28 Sep, so every proposal is still open; today's manual read added 5 small proposals and corrected one finding in this morning's site-monitor report. Rules check: `RULES_LAST_VERIFIED` is 34 days old, but this cycle's research ran yesterday (`os-update-2026-10-01.md`, still waiting to be folded in), so no second proposal was written; today's searches went into the domain-hold fix below.

## Escalations
1. **Get the domain out of serverHold (owner, today; day 6).** A more specific route than in earlier reports: two registrars' help pages (HIOX India and Hostinger) say a .IN serverHold is lifted by sending documents to the registry, NIXI, directly.
   - (a) In Spaceship, open Domains → ecohappy.in and check that the registrant contact (name, address, email) matches the ID you'll send. Click any verification link waiting in that inbox, including spam. NIXI emails the registrant directly and copies the registrar.
   - (b) From that email address, write to **support@nixi.in** with: the domain name, the registrant details as they appear in WHOIS, Aadhaar front and back (or Araatrika's business registration, if the domain is registered to the business), and one line on what the domain is for, e.g. "the online shop of Eco Happy, a Pune business".
   - (c) Open a Spaceship ticket at the same time so they chase it as well.

   HIOX says NIXI usually updates the status within 2 to 5 working days. Enom's notes add that NIXI answers the registrant faster than the registrar, and never deletes a held domain. Nothing needs to change on Netlify.
2. **Checkout still can't take payments** (this morning's site monitor: a test order returned HTTP 500, "Payments are not configured yet"). Add `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` under Netlify → Site configuration → Environment variables **before** the push in item 4, so one build picks up both. Claude never handles keys.
3. **hi@ecohappy.in can't receive mail** (no DNS, so no MX record). It's in the footer of every page and on the FAQ, Contact, Shipping & Returns (missing-item photos within 12 hours) and the Pawfect calendar (dog photos). Either set up a mailbox and its MX records once the hold lifts, or tell Claude to publish contact@happypencils.in until then (its Zoho mail works).
4. **Push needed: 4 commits are waiting.**
   - 105cc56 and 959c52a (28 Sep: audit fixes and the textile-waste blog post)
   - 00bfac9 (1 Oct: the 2025 news post's old-domain link and title hyphen)
   - 17b7dff (today: FAQ schema date)

   GitHub `main` is still c701a77 (checked with `git ls-remote` at 03:33 UTC). The oldest waiting commit is 4 days old. After adding the Razorpay keys, run:
   `cd ~/Documents/Araatrika/files/package/astro && git push origin main`
   One push = one Netlify build. The automation can't push: a dry run confirms there's no GitHub login on this machine.
5. **No lock is blocking git, and none was created today.** Today's commit used a method that leaves no empty `.git/HEAD.lock` behind (detach HEAD, commit, move `main`, reattach), so no delete permission was needed. One old empty file, `.git/objects/maintenance.lock` (19 Sep), only makes git skip its automatic housekeeping; it's harmless and can wait for proposal 30.
6. **Owner facts still needed** (same list as 1 Oct, Escalation 7 in `citability-2026-10-01.md`):
   - Ordering: cash on delivery yes/no; seed shelf life; lead time for 500+ logo orders, including the sample; **the last order date for Diwali logo orders**; price bands for 100, 250 and 500 units.
   - 2027 editions of the Desk Calendar, both planners, the Pawfect calendar and the Sunshine Hamper, or retire the 2026 ones.
   - Materials: toothbrush and travel-kit bristles, seed-pen refill, rakhi thread, laptop sleeve, seed-ball ingredients, packaging, scrub-pad latex, toran fibres, notebook and planner paper, the Grow Me Kit pot.
   - Which items are bought in rather than made in Pune (tea infuser, cutlery, toothbrush).
   - Paddy Toran: dispatch time and who weaves it. Upcycled Diary: any seed part?
   - **Pawfect donation: is it real, what share, which organisation, and its current website?** New detail today: the Christmas post links the charity to a website that no longer exists.
7. **Policy decisions still open:** the returns window (proposal 2) and "made to order" vs "ships from stock" (proposal 3). The Privacy Policy page is still missing; Terms section 10 points to one, and checkout plus four enquiry forms collect personal details.
8. **WhatsApp Business still says "Happy Pencils".** The Contact page's WhatsApp link works (see Changes), and the account it opens is named Happy Pencils. Rename it to Eco Happy when you rename the Google Business Profile, so the site, Google and WhatsApp all show one name.

## Auto-fixed this run (commit 17b7dff; verified with a clean 81-page build; not pushed)
- **/faq/ now carries its "Last updated" date in its schema.** The page shows "Last updated: 23 September 2026", but its FAQPage schema had no date. The page template (`src/pages/[...slug].astro`) now reads that visible line and writes it into the schema as `dateModified: 2026-09-23`, so the two can't disagree. No visible text changed. A before/after build comparison shows only `/faq/index.html` changed, and the schema's 13 questions still match the visible text.
- Left for your OK, because the run's rules don't cover them: the same date on Shipping & Returns (a policy page, proposal 43), WebSite schema (17), taking /thank-you/ out of the sitemap (18) and the retired products' InStock (20).

Everything else the skill may fix mechanically still checks clean (re-verified today on the build):
- titles, descriptions, canonicals and one H1 on every indexable page
- valid JSON-LD in all 82 built files; Organization + LocalBusiness on 81 pages
- Product schema on all 46 product pages with the visible price, shippingDetails matching the site.json tiers, and a MerchantReturnPolicy; no aggregateRating (correct, there are no on-site reviews)
- Article + Breadcrumb + FAQPage on all 14 posts
- no redirect chains; dates in order; llms.txt matches the menu and the policy pages
- retired products noindexed and out of the sitemap; no `target="_blank"` link without `rel="noopener"`

## Critical (3) / High (8) / Medium (14) / Low (15)
Script totals: 269 findings (High 2, Medium 94, Low 166, Info 7), identical to yesterday. The script's 2 Highs are its own live-fetch failures, caused by the domain hold. Its "image missing alt" Mediums are false alarms: all 173 empty-alt images were checked today, and every one sits inside a labelled button (gallery thumbnails) or a hidden duplicate slider track. The script's green-claim check still misses "plastic-free", "reforestation", "tons of" and "liters", so those were found by hand. The groups below are the real issues.

### Critical
- **Domain on registry serverHold, so ecohappy.in is unreachable (day 6).** RDAP: "client transfer prohibited, server hold", last changed 2026-09-27T04:16:20Z, checked 2026-10-02 03:34 UTC. NXDOMAIN at dns.google and cloudflare-dns. The nameservers are already Netlify's (NS1), so the site comes back as soon as the hold lifts. Fix: Escalation 1. Sprint: 3F/3G
- **The published contact email can't receive mail (no DNS, so no MX).** Used in `src/data/site.json` `email`, the footer on every page, `pages/faq.md:66`, `pages/shipping-and-returns.md:39`, `pages/contact.md:32` and `products/pawfect-pet-desk-calendar-2026.md:106`. Fix: Escalation 3; meanwhile proposals 14, 15 and 21d. Sprint: 3E
- **Impact quantities with no ledger row** (OS rule 4):
  - `products/upcycled-bedsheet.md:44,46,84`: "Saves thousands of liters of water by reusing existing high-quality textiles."
  - `products/upcycled-cloth-bags-set-of-10.md:32,69` and `upcycled-cloth-bags-set-of-5.md:33,70`: "preventing tons of fabric from reaching landfills."

  All three are also the pages' Google descriptions and product-card text. Fix: proposals 22 and 35, which need no new facts. Sprint: 2A-2C

### High
- **Unsubstantiated or absolute green claims on live pages (CCPA 2024 / ASCI 2024).**
  - Everything on the 1 Oct list is still live: the "Is it really plastic-free? Yes" FAQ on 40 products and the 39 answer blocks that open "X is a plastic-free product"; the homepage "no plastic, ever"; About; the 5 seed rakhis; seed balls; seed paper; both seed pens; the hamper; Furbaby; the 2026 desk calendar; the recycled notebook; both planners; scrub pads; the toran; tea infuser; travel kit; laptop sleeve; patchwork fabric; the "sustainability" slogans; "help help save the environment".
  - **New today:** `products/plantable-coasters-30-units.md:88`: "Make every sip a statement for the environment. Our plantable coasters are embedded with live seeds, turning your desk accessory into a contribution to reforestation." A seeded coaster planted in a pot isn't reforestation.

  Fix: you confirm the materials, then proposals 4-11, 23-27 and 37; proposal 39 (the coaster) needs no new facts. Sprint: 2A-2C / 3B
- **Three products are described as "plantable" when they aren't** (Paddy Toran, Upcycled Diary A5, Travel Kit). Unchanged. Fix: proposal 31. Sprint: 2A-2C
- **The Pawfect calendar's donation is described two different ways, with no ledger row, and the charity link is dead.**
  - Product page, `pawfect-pet-desk-calendar-2026.md:96`: "20% of all sales go directly to help the wonderful cause, #HashAdoptDontShop."
  - **New today:** the Christmas post, `guides/5-personalized-gifting-ideas-for-this-christmas.md:58` and its FAQ answers (lines 34 and 38), says "a portion of every purchase supports Hash Adopt Don't Shop, Bangalore" and links to www.adoptdontshop.in, which returns "page not found" (404) on all three addresses tried today.
  - Unchanged: two different paper materials, and "Pre-order" next to "ships from stock".

  Fix: proposals 21 and 21g (owner fact). Sprint: 2A-2C / 3A
- **Paddy Toran contradicts the shipping policy and itself** ("Ships within 7 days" vs 2-3 working days; "rural artisans" vs the Pune team). Unchanged. Fix: proposal 32. Sprint: 2A-2C
- **The returns policy contradicts itself.** `pages/terms.md:43` says 48 hours, with refunds possible. `pages/shipping-and-returns.md:29-31`, `pages/faq.md:46` and `public/llms.txt:33` say no refund or exchange, and 12 hours for missing items. Fix: proposal 2 (your decision). Sprint: 3A-3E
- **"Made to order" vs "ships from stock."** `pages/shipping-and-returns.md:27` vs 35 live product pages. Fix: proposal 3 (your decision). Sprint: 2A-2C
- **Retired product pages' Product schema says InStock** (4 pages; all noindex and out of the sitemap, so exposure is low). Fix: proposal 20. Sprint: 2E
- **Every crawler fails at ecohappy.in.** Today GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, bingbot and Googlebot all got 200 for /faq/ at ecohappy.netlify.app, and robots.txt allows everyone. At ecohappy.in the name doesn't resolve. This clears with Critical 1. Sprint: 3F

### Medium
All unchanged from 1 Oct except where marked.
- **Homepage hero:** "Dispatched in" with nothing after it, and a "Shipping & returns" link that goes nowhere (`src/pages/index.astro:93,95`). Proposal 1. Sprint: 1B/2E
- **No Privacy Policy page** (`pages/terms.md:68` refers to one). Escalation 7. Sprint: 3E
- **The Contact page shows leftover Wix markdown** (`pages/contact.md:20-44`). Proposal 14, **updated today**: the WhatsApp short link works, so swapping it is now optional. Sprint: 3E
- **Orphan FAQ answers** are pasted at the end of 17 product descriptions. Proposal 12. Sprint: 2A-2C
- **The FAQ describes the pencil wrongly:** "a seed capsule at one end instead of graphite lead" (`pages/faq.md:30`), while the product page says graphite core. Proposal 33. Sprint: 2G
- **23 product descriptions stop mid-sentence** (the `seoDescription` Google shows, which is also the Product schema `description`), for example the coasters' "...with water a". Proposal 34. Sprint: 2A-2C / 2E
- **"Hand-made in Pune" on items that may be bought in** (tea infuser, cutlery kit, toothbrush), and llms.txt's "Eco Happy manufactures what it sells". Proposal 36 (owner fact). Sprint: 2A-2C
- **Buyer questions: 7 have no answering page (was 6) and 6 are only partly answered.** New: "What's the last date to order Diwali corporate gifts with our logo printed?" (owner fact). Sprint: 2G/3A
- **The Corporate Gifting page has no answer text**: nothing on minimum order, lead time, the Diwali order-by date or GST invoices, 37 days before Diwali. Sprint: 2G/3A
- **2026-edition calendars, planners and the hamper are still sold as In Stock in October.** Your decision. Sprint: 2A-2C
- **Terms still names the old domain and has a typo** (`pages/terms.md:83`, `:63`). Proposal 13. Sprint: 3A-3E
- **Thin or under-sourced blog posts:** 8 under 400 words, 9 with fewer than 1 number or named source per 100 words, 5 without a cover photo, 1 stock cover. Sprint: 3A
- **4 product descriptions are under 150 words** (toothbrush 94, mandala-book 139, cutlery kit 147, keychain kit 147). Sprint: 2A-2C
- **Photography:** 8 live products have fewer than 3 photos, and 8 have a photo under Google Shopping's 800 px minimum. Sprint: 2F

### Low
- Answer lengths: 39 of the 42 live product answers are under 40 words; 10 of the 13 /faq/ answers are outside 40-60. Sprint: 2A-2C / 2G
- No WebSite schema on the home page. Proposal 17. Sprint: 2E
- `/thank-you/` is noindex but listed in the sitemap (`astro.config.mjs:16`). Proposal 18. Sprint: 3F
- og:image width/height are missing sitewide (deferred on purpose; og:image:alt is present). Sprint: 2E
- No IndexNow key and no sitemap `lastmod`. Sprint: 3G
- "Last updated" dates: **fixed today for /faq/.** Shipping & Returns shows the date but has none in schema (proposal 43); About, Terms and Contact show no date. Sprint: 3B
- Placeholder SKU '100' on recycled-paper-notebook-set-of-2. Proposal 19. Sprint: 2A
- The homepage says "Three quick calculators" but there are four, and the calculator intro's wording. Proposal 28. Sprint: 3B
- Em dashes written as `&mdash;` (1 on the homepage, 4 on /impact-calculator/), and " -- " used as a dash on Shipping & Returns line 27 and several product pages. Proposal 28. Sprint: 1B
- Copy glitches: "make a conscious choice" / "eco-conscious" (4 products), "EMBEDED", "help help", "Indie!Get", "gree", "often paired with Desk Calendar 2024". **New today:** the coasters' line 95 reads "It's made from made from recycled paper" and "It measures Perfect 3.5" x 3.5" fit for any mug or glass"; two product names carry stray spaces that show in titles, H1s and schema ("Plantable Coasters-  30 units", "Seed Paper A4 Size  - Set Of 4"). Proposals 40 and 42. Sprint: 2A-2C
- **New today: 6 product descriptions name a category that no longer exists**, "part of Eco Happy's Home & Travel range": toothbrush `:88`, cutlery kit `:83`, coasters `:95`, tea infuser `:81`, scrub pads `:83`, travel kit `:106`. All 6 are now in Employee Welcome Kits (the old category URL already redirects there). Proposal 41. Sprint: 2A-2C
- Headings jump from h1 to h3 on 10 pages; partners.json lists an unverified partner, "KNAG". Sprint: 1B / Sprint 0
- Two old posts are live but unlinked (7-best-ways, positive-environmental-news-2025); the zero-waste-birthday FAQ still says "Return Gifts page" (proposal 16). Your call on the old posts. Sprint: 3A
- Repo hygiene: the GitHub repo is public (no secrets found on 1 Oct); a stray empty `~/Documents/Araatrika/.git`; `.gitignore` lacks `growth/`, `audits/` and `*.skill`; the old empty `.git/objects/maintenance.lock` (19 Sep). Proposal 30. Sprint: 3F
- The founder schema lists only 2 of the 5 press pieces. Sprint: 2E

## Fact consistency (canonical fact → pages that agree / contradict / missing)
Re-checked today with a fresh grep of every product, guide, page, llms.txt and the built pages. Unchanged since 1 Oct except the Contact row and the two new rows at the bottom.

| Canonical fact (source) | Agree | Contradict | Missing / owner fact |
|---|---|---|---|
| Shipping Rs 100 up to Rs 1,000 · Rs 150 up to Rs 1,500 · free above (site.json + Shipping & Returns) | FAQ; the 38 buy-now product pages; Product schema shippingDetails (46/46); llms.txt (in the unpushed build) | none | homepage, Corporate Gifting; the 4 made-to-order bulk pages (quoted on WhatsApp) |
| Delivery 5-7 business days in India (site.json + S&R) | FAQ; 38 buy-now product pages; schema transitTime 5-7 | none | none |
| Dispatch 2-3 working days (S&R) | FAQ; schema handlingTime 2-3; product pages "usually within 3 working days" | **Paddy Toran "Ships within 7 days"** | homepage hero shows "Dispatched in" with no value |
| Stock status: "every product is made to order" (S&R) | guides; the 4 bulk SKUs (MadeToOrder) | 35 live product pages "ships from stock" + InStock; Pawfect "Pre-order" + "ships from stock" | owner decides (proposal 3) |
| Returns: no refund/exchange; defective via support; missing items within 12 h (S&R) | FAQ; llms.txt; schema MerchantReturnNotPermitted | Terms section 5 (48 h; replacements and refunds possible) | owner decides (proposal 2) |
| International: priced by destination and weight, confirm on WhatsApp (FAQ) | Customisation page; llms.txt | none | S&R doesn't mention international |
| Payment: Razorpay cards, UPI, net banking (FAQ) | Terms; llms.txt | checkout currently errors (Razorpay keys missing, site monitor) | cash on delivery not stated (owner fact) |
| Bulk minimum: depends on product; 50- and 100-unit sets (FAQ) | product pages; kites "Minimum order: 10 units" (= the set of 10); seed paper "MOQ 100" for cards | none | Corporate Gifting page |
| Custom lead time: about 3 days after WhatsApp confirmation (bulk product pages) | guides | none | 500+ unit runs and sample time; Pawfect print time (owner facts) |
| GST invoice on request, GSTIN 27BSBPK1519C1Z8 (site.json, footer) | product pages; llms.txt | none | no FAQ question (proposal 15) |
| Contact: WhatsApp (the site.json number); email hi@ecohappy.in | 228 direct wa.me links, all with the same number; the Contact page's wa.me/message short link (checked 2 Oct: it opens the "Happy Pencils" WhatsApp Business account, same number); no raw phone digits in visible text | none | the email doesn't work (Critical); the WhatsApp Business display name is still "Happy Pencils" |
| Who makes the products: "made in Pune by the women-led team" (site.json, llms.txt) | pencils, diaries, seed paper, bags | Paddy Toran "woven by rural artisans"; steel cutlery/infuser and toothbrush probably sourced | owner fact (proposal 36) |
| Seed pencil construction: newspaper body, graphite core, seed capsule (product page) | seed-pencils-set-of-4-boxes | /faq/ "instead of graphite lead" | none |
| Brand: Eco Happy (legal name Araatrika; also Happy Pencils) | schema, footer, llms.txt | Terms contact line points to www.happypencils.in | GBP still "Happy Pencils" (owner action, known) |
| Product availability | 38 live non-bulk InStock + 4 MadeToOrder | 4 retired pages say "no longer available" but schema says InStock; 5 "2026" products In Stock in October | owner decides 2027 editions |
| Pawfect calendar donation (no canonical source; no ledger row) | none | product page "20% of all sales ... #HashAdoptDontShop" vs Christmas post "a portion of every purchase supports Hash Adopt Don't Shop, Bangalore" (link returns 404) | owner fact (proposals 21, 21g) |
| Product categories (site.json `categories`) | `categoryName` on all 46 products | 6 product descriptions say "part of Eco Happy's Home & Travel range", a category retired on 17 Sep | none (proposals 40-41) |

## Question coverage (34 questions: 14 answered live + 2 answered only in the unpushed build · 6 partial · 5 contradicted/unsubstantiated · 7 unanswered)
The question → URL map is in `growth/question-bank.md` (1 question added today). Nothing has reached the live site since 1 Oct, so only the new question and one caveat changed.
- **Contradicted or unsubstantiated (5), unchanged:** the return/refund policy; the damaged or missing item window; in stock vs made to order; "are your products really plastic-free?"; what the pencils are made from (FAQ "instead of graphite lead").
- **Unanswered (7):** cash on delivery; seed shelf life; eco-friendly Diwali gifts for employees; sustainable wedding return gifts; plastic-free Children's Day gifts; 2027 calendars, planners and hampers; **new: "What's the last date to order Diwali corporate gifts with our logo printed?"** (owner fact; it belongs under a question heading on /gifting/corporate/ and in the Diwali guide).
- **Partial (6), unchanged:** GST invoice; how to plant a seed pencil; what seed paper is made of; custom-order lead time; samples before bulk orders; kids' birthday return gifts.
- **Answered only after the push (2):** the two textile-waste questions (959c52a).
- **Answered (14):** shipping cost, delivery time, international, payment; whether seed pencils grow, which seeds, sprouting time, safe for children, what if one doesn't sprout; minimum order, logo printing, corporate quotes; Sankranti kites; Christmas gifts for colleagues, **now with a caveat**: that post's donation line links to a dead charity website (proposal 21g).

## Citability scorecard — products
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
| plantable-kites-set-of-10 | 38w | 163 | 2 | 2/2 | ✓ | 4 | ✓ | T/D | plastic-free template | close |
| plantable-tricolour-flags-pack-of-30 | 37w | 155 | 5 | 5/5 | ✗ | 4 | ✓ | T/D (desc cut off) | plastic-free template | ready · orphan FAQ text |
| recycled-paper-notebook-set-of-2 | 24w | 167 | 3 | 3/3 | ✗ | 2 | ✓ | T/D | plastic-free template; "zero trees cut" | needs owner fact · SKU '100' placeholder; orphan FAQ text |
| reusable-tea-infuser | 26w | 154 | 3 | 3/3 | ✓ | 2 | ✓ | T/D (desc cut off) | plastic-free template; "thousands of single-use tea bags"; "hand-made in Pune" on a steel item? | needs owner fact |
| scrub-pads-set-of-4 | 25w | 158 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free template; "100% Biodegradable"; "Non-Toxic"/"antimicrobial"; "organic latex" | needs owner fact |
| seed-balls-set-of-10 | 38w | 174 | 4 | 4/4 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "no chemicals"; "100% natural" | needs owner fact · orphan FAQ text |
| seed-paper-a4-set-of-4 | 39w | 220 | 3 | 3/3 | ✓ | 5 | ✓ | T/D (desc cut off) | plastic-free template; "Saves trees" | needs owner fact |
| seed-pencils-set-of-4-boxes | 50w | 236 | 3 | 3/3 | ✓ | 5 | ✓ | T/D | ok | ready |
| seed-pens-100-bulk | 39w | 219 | 3 | 3/3 | ✓ | 5 | ✓ | T/D (desc cut off) | plastic-free template; "carbon footprint"; "save the environment"; "sustainability" slogan | needs owner fact · ink refill not stated |
| seed-pens-set-of-10 | 37w | 220 | 4 | 4/4 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "carbon footprint"; "sustainability" slogan | needs owner fact · ink refill not stated |
| seed-rakhi-evil-eye-band | 36w | 170 | 4 | 4/4 | ✗ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% biodegradable" | needs owner fact · orphan FAQ text |
| seed-rakhi-festive-kit | 37w | 152 | 1 | 1/1 | ✓ | 5 | ✓ | T/D (desc cut off) | plastic-free template | close · orphan FAQ text |
| seed-rakhi-lady-finger | 36w | 163 | 3 | 3/3 | ✗ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% biodegradable" | needs owner fact · orphan FAQ text |
| seed-rakhi-pumpkin | 35w | 158 | 3 | 3/3 | ✗ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% biodegradable" | needs owner fact · orphan FAQ text |
| seed-rakhi-spinach-and-bittergourd | 36w | 161 | 3 | 3/3 | ✗ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% biodegradable" | needs owner fact · orphan FAQ text |
| seed-rakhi-sunflower | 35w | 158 | 2 | 2/2 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% biodegradable" | needs owner fact · orphan FAQ text |
| sunshine-hamper-2026 | 35w | 175 | 3 | 3/3 | ✓ | 4 | ✓ | T/D | plastic-free template; "100% Sustainable"; "sustainability" slogan | needs owner fact · orphan FAQ text; 2026 edition in October |
| sunshine-planner-2026 | 35w | 183 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | plastic-free template; "no trees were cut" | needs owner fact · 2026 edition in October |
| travel-kit | 34w | 181 | 5 | 5/5 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "hundreds of single-use items"; "plantable" template on a non-plantable product | needs owner fact · brush bristle material not stated; orphan FAQ text |
| upcycled-bedsheet | 25w | 165 | 4 | 4/4 | ✓ | 2 | ✓ | T/D (desc cut off) | plastic-free template; "thousands of liters of water" (impact, no ledger) | needs owner fact · orphan FAQ text |
| upcycled-cloth-bags-set-of-10 | 29w | 161 | 1 | 1/1 | ✓ | 2 | ✓ | T/D (desc cut off) | plastic-free template; "tons of fabric" (impact, no ledger) | needs owner fact |
| upcycled-cloth-bags-set-of-5 | 29w | 161 | 1 | 1/1 | ✓ | 2 | ✓ | T/D (desc cut off) | plastic-free template; "tons of fabric" (impact, no ledger) | needs owner fact |
| upcycled-diary-a5 | 36w | 190 | 4 | 4/4 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "sustainability" slogan; "plantable" template on a non-plantable product | needs owner fact · orphan FAQ text |
| upcycled-patchwork-fabric | 15w | 296 | 5 | 5/5 | ✓ | 2 | ✓ | T/D | plastic-free template; "guilt-free"; "greener, more vibrant world" | close |

All 46 Product schemas have a name, images, a price matching the visible price, availability (MadeToOrder on the 4 bulk SKUs), shippingDetails matching the site.json tiers, and a MerchantReturnPolicy. None publishes an aggregateRating, which is correct because there are no on-site reviews. The schema problems are the 4 retired pages (InStock) and the 23 cut-off descriptions.

Also new today: 5 more products (bamboo toothbrush, cutlery kit, tea infuser, scrub pads, travel kit) say "part of Eco Happy's Home & Travel range" in their descriptions (proposal 41), and seed-paper-a4-set-of-4's name carries stray spaces (proposal 42).

## Citability scorecard — guides
| Guide | Answer block | Words | Stats/100w | Desc | Cover | Verdict |
|---|---|---|---|---|---|---|
| 5-personalized-gifting-ideas-for-this-christmas | ✓ | 478 | 0.4 | 138 | ✓ | close (refresh for Christmas 2026 by 13 Nov; donation line links to a dead site and disagrees with the product page, proposal 21g) |
| 7-best-ways-to-stay-motivated-as-a-small-business-owner | n/a | 648 | n/a | n/a | n/a | marked "redirect" but live and unlinked (owner call) |
| embracing-sustainability-top-eco-friendly-corporate-gifting-trends-for-2025 | ✓ | 342 | 0.0 | 123 | — | needs work |
| how-small-businesses-can-reduce-their-carbon-footprint | ✓ | 359 | 0.0 | 130 | ✓ | close |
| international-zero-waste-day | ✓ | 230 | 0.4 | 122 | ✓ | close |
| plantable-kites-soaring-high | ✓ | 111 | 0.9 | 137 | ✓ | close |
| positive-environmental-news-of-2025 | n/a | 346 | n/a | n/a | ✓ | marked "redirect" but live and unlinked (owner call); title and old-domain link fixed today |
| sustainable-stationery-for-luxury-resorts-across-the-globe | ✓ | 118 | 0.0 | 133 | — | needs work |
| the-70-percent-textile-recovery-number-behind-your-gift-bag (new, unpushed) | ✓ | 783 | 3.1 | 151 | — | close: all 9 figures match the PIB release of 10 Mar 2026; add the source link and a cover photo (proposal 29) |
| the-truth-about-sustainable-products-what-s-real-vs-greenwashing | ✓ | 302 | 1.0 | 139 | ✓ | close (merge candidate) |
| understanding-sustainable-labels-materials-and-marketing-claims-as-a-consumer | ✓ | 287 | 0.0 | 125 | ✓ | close (merge candidate) |
| what-are-sustainable-gifts-why-they-matter-more-than-ever | ✓ | 736 | 0.3 | 129 | — | close |
| what-indias-2026-plastic-rules-mean-for-corporate-gifting | ✓ | 748 | 3.5 | 145 | — | close |
| zero-waste-birthday-gifts | ✓ | 35 | 0.0 | 140 | stock | close (expand for Children's Day) |

All 14 posts carry Article + BreadcrumbList + FAQPage schema, with an author Person linked by sameAs.

## Redirect coverage (45/45 products · 12/12 guides · 13/13 pages · 0 chains · 0 dead targets)
From the script, plus a spot check on the live origin today: an old Wix product URL, /product-page/evil-eye-seed-rakhi, /shipping-returns, /terms-conditions, /blog, /learn/, /gifting/return-gifts/, /gifting/bulk-and-custom/, /shop/home-and-travel/ and /shop-3 each return a single 301 to the right page. This morning's site monitor tested all 92 lines in `_redirects`; all work. /growth/, /growth/question-bank.md, /audits/, /.env, /.git/config and /knowledge.md all return 404 on the origin.

## Proposed edits waiting for your OK (exact before → after)
Reply with the numbers you approve. Items marked [fill in] need a fact from you first. Claude applies everything approved in one batched commit, and you then push once.

**Proposals 1-38 are all still open and unchanged**, except 14 and 21 below. The exact before → after text is in `growth/reports/citability-2026-09-28.md` (1-19) and `growth/reports/citability-2026-10-01.md` (20-38); none of those files has changed since. The ones that need **no new facts** and fix Critical or High items: **22 and 35** (the water and "tons of fabric" claims), **31** ("plantable" on the toran, diary and travel kit), **33** (FAQ "instead of graphite lead"), **12** (orphan FAQ text) and **39** below.

**Updated today:**

14. **Contact page body.** Unchanged, except the WhatsApp part: today's check shows the short link `wa.me/message/MWIAW4NCEF6VF1` opens the "Happy Pencils" WhatsApp Business account with the same number as the rest of the site, so swapping it for `https://wa.me/919422062333` is now optional (consistency only).

21g. **Christmas post donation line** (`guides/5-personalized-gifting-ideas-for-this-christmas.md`), together with 21a:
   - Line 58. Before: "A portion of every purchase supports[Hash Adopt Don’t Shop,](https://www.adoptdontshop.in/) Bangalore, helping with rescues and adoptions."

     After, if the donation is real: "[X]% of every Indie Dog Calendar sale goes to [organisation name](working website)." [fill in; use the same figure and name as 21a, and add a ledger row]

     After, if it isn't: delete the sentence.
   - FAQ line 38. Before: "A portion of every Indie Dog Calendar purchase supports Adopt Don't Shop, Bangalore, which works on rescues and adoptions."

     After: the same wording as line 58, or delete this question if the donation isn't real.
   - FAQ line 34. Before: "...with a portion of proceeds supporting dog rescue and adoption."

     After: "...with [X]% of each calendar sale going to [organisation name]." [fill in], or end the answer at "...desk calendar."

**New today:**

39. **Coasters green claim** (`products/plantable-coasters-30-units.md:88`). No new facts needed; both facts are already on the page.

    Before: "Make every sip a statement for the environment. Our plantable coasters are embedded with live seeds, turning your desk accessory into a contribution to reforestation."

    After: "Our plantable coasters are made from recycled paper and cotton fibre with seeds pressed in, so when a coaster wears out you can plant it in a pot instead of throwing it away."
40. **Coasters template line** (`products/plantable-coasters-30-units.md:95`).

    Before: "Plantable Coasters-  30 units is part of Eco Happy's Home & Travel range. It's made from made from recycled paper and soft cotton fibers. It measures Perfect 3.5" x 3.5" fit for any mug or glass. Made in Pune, India by Araatrika women-led production team."

    After: "Plantable Coasters - 30 units is part of Eco Happy's [Employee Welcome Kits](/shop/employee-welcome-kits/) range. Each coaster is made from recycled paper and soft cotton fibre and measures 3.5" x 3.5", a fit for any mug or glass. Made in Pune, India by Araatrika's women-led production team."
41. **Retired category name on 5 more product pages** (`bamboo-toothbrush-set-of-2.md:88`, `cutlery-kit.md:83`, `reusable-tea-infuser.md:81`, `scrub-pads-set-of-4.md:83`, `travel-kit.md:106`).

    Before: "[Product] is part of Eco Happy's Home & Travel range."

    After: "[Product] is part of Eco Happy's [Employee Welcome Kits](/shop/employee-welcome-kits/) range."

    This also gives each page a link to its category.
42. **Two product names with stray spaces** (they appear in the page title, H1, schema, product cards and the invoice line):
    - `plantable-coasters-30-units.md:2`. Before: "Plantable Coasters-  30 units". After: "Plantable Coasters - 30 units".
    - `seed-paper-a4-set-of-4.md:2`. Before: "Seed Paper A4 Size  - Set Of 4". After: "Seed Paper A4 Size - Set of 4".
43. **Shipping & Returns date in schema.** Let the same template code that fixed /faq/ today also emit a small WebPage schema block with `dateModified: 2026-09-23` for Shipping & Returns, read from its visible "Last updated" line. No wording on the page changes; it needs your OK only because it's a policy page.

## Content-queue additions (written to growth/content-queue.md)
- **Diwali (8 Nov), still OVERDUE, 37 days out.** Same blockers: the owner facts in Escalation 6 and the domain hold. New question-bank row for the logo-order cut-off date.
- **Children's Day (14 Nov), due tomorrow (3 Oct), not started.** It needs no new owner facts: the Grow Me Kit (soil, compost and neem mix, seed packet and pot; first sprout in 1-3 weeks; "simple enough for a child to plant themselves"), the mandala colouring book and the seed pencils already say what they are. Suggestion: tell Monday's (5 Oct) weekly blog run to write "plastic-free Children's Day gifts" as an expansion of /blogs/zero-waste-birthday-gifts/ (35 words today). The blog task picks its own angle unless you say so.
- **Christmas refresh (by 13 Nov)** is now inside the 6-week horizon. Fix the donation line (21g) first.
- **2027 editions** (your decision now) and the **wedding return-gifts guide** (by 31 Oct): unchanged.
- **Logged from today's manual read:** the coasters' "reforestation" claim and garbled line, "Home & Travel range" on 6 pages, the Christmas post's dead charity link, the two product names, and the WhatsApp short-link check.

## Changes since the last report (1 Oct)
- **Domain:** still on serverHold, unchanged since 27 Sep (day 6). New today: a concrete NIXI document route (Escalation 1).
- **Push:** still pending; now 4 commits (17b7dff added today). GitHub `main` and the live origin are still c701a77.
- **Fixed on the live site:** nothing (no deploy since 24 Sep).
- **Fixed today, waiting for the push (17b7dff):** the FAQ's "Last updated" date is now in its schema.
- **Owner replies:** none since 28 Sep. All 38 earlier proposals are still open.
- **Newly found today (all pre-existing):**
  - High: the coasters' "contribution to reforestation" claim (proposal 39).
  - High (extended): the Christmas post describes the Pawfect donation differently from the product page and links to a dead charity website (proposal 21g).
  - Low: "Home & Travel range" on 6 product pages (41); the coasters' garbled line (40); two product names with stray spaces (42).
  - Medium: a 7th unanswered buyer question, the Diwali logo-order cut-off date.
- **Corrected today:** this morning's site monitor reported that the Contact page's WhatsApp icon opens an error page. It didn't reproduce: from the cloud, the link opens the "Happy Pencils" business account with the same number as the rest of the site, while a made-up code shows "Link no longer valid". The monitor's result was probably caused by its network.
- **Verified from this morning's site monitor and folded in:** the Christmas post's dead charity link and the Terms page's old-domain line (already proposal 13). Its other new items (no branded 404 page, no anti-framing security headers, the favicon and theme colour) are site-monitor items outside this audit's scope; see `site-audit-2026-10-02.md`.
- **Housekeeping:**
  - The question bank went from 33 to 34 questions, and the Christmas row got a caveat.
  - The content queue's seasonal table and gap list were updated.
  - Backups are in `growth/backups/` (`*.2026-10-02.bak`).
  - The raw script output is in `citability-2026-10-02-raw.txt`.
  - Git: no lock blocks commits, and today's commit created none.
- **Script totals:** 269 → 269 (High 2, Medium 94, Low 166, Info 7).

## What's already strong
- **Pipeline:** the Netlify origin matches GitHub `main` page for page (its sitemap equals the build's minus the one unpushed post), and the build of local `main` is clean (81 pages in about 2 seconds).
- **Page basics:** every indexable page has a title and description of the right length, a self-referencing canonical and exactly one H1.
- **Schema:**
  - JSON-LD is valid in all 82 built files.
  - Organization + LocalBusiness, with the canonical address, telephone and sameAs, is on 81 pages.
  - All 46 product pages carry Product schema with the visible price, shipping details that match the site.json tiers (2-3 days handling, 5-7 days transit), and a return policy.
  - /faq/ has FAQPage schema matching its 13 visible questions, and now its date too.
  - All 14 posts have Article, Breadcrumb and FAQ schema with an author.
- **Crawlers:** robots.txt is open to every AI crawler, and all eight bots tested get 200 at the origin.
- **Contact points:** no raw phone digits appear in visible text; all 228 direct WhatsApp links use the same number, and the business short link opens the same account.
- **Redirects:** every old Wix URL redirects in one hop.
- **Privacy:** no working file or customer data is reachable online.
- **Content:** the two newest posts (2026 plastic rules, 3.5 sourced figures per 100 words; textile recovery, 3.1, waiting for the push) are the most citable pages on the site.

## Next-action recommendation
1. **Owner, today:** send the NIXI documents and open the Spaceship ticket (Escalation 1); add the Razorpay keys in Netlify, then push the 4 commits once (Escalations 2 and 4); decide on mail for hi@ecohappy.in, or let Claude switch to contact@happypencils.in for now (Escalation 3). (3F/3G/3E)
2. **Owner, this week:** reply "OK 12, 22, 31, 33, 35, 39-42". These need no new facts, and they clear the Critical impact claims on the bedsheet and both cloth-bag sets plus the worst High copy problems. Then send the Diwali facts (last logo-order date, 500+ lead time, price bands, COD) so the Diwali guide and a /gifting/corporate/ FAQ can be written. Claude applies everything in one batched commit; you push once. (2A-2C / 2G / 3A)
3. **Owner, before Monday:** tell Claude whether the 5 Oct weekly blog run should write the Children's Day gifts guide (due 3 Oct, needs no new facts), and decide on 2027 calendars. (3A)

Audit complete. Reply with which report-only items to fix.
