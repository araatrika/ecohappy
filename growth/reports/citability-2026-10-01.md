# Citability Audit — 2026-10-01

## Summary
**ecohappy.in is still offline.** The .IN registry hold ("serverHold") from 27 Sep 04:16 UTC hasn't changed: RDAP still shows that as the last change (checked 1 Oct at about 07:03 UTC, and again at 17:33 UTC after this run waited for a permission approval), and DNS still answers "domain not found" at Google and Cloudflare. That means shoppers, Google, AI crawlers and anyone emailing hi@ecohappy.in still can't get through.

Mode A (content collections) and Mode B ran on a fresh build of `main` (81 pages, built cleanly in a copy outside the synced folder) and on all 76 sitemap pages of the live Netlify origin (all returned 200). Deploy probe: the origin matches GitHub `main` (c701a77) page for page, so the pipeline is healthy. One mechanical fix was committed today (00bfac9), so **3 commits are now waiting for your push**.

The site monitor ran the same morning (`site-audit-2026-10-01.md`). Its content findings were verified and are folded in here, and its checkout finding (Razorpay keys missing) is in the escalations. Rules check: `RULES_LAST_VERIFIED` was 33 days old, so the OS self-update research ran (`os-update-2026-10-01.md`).

## Escalations
1. **Get the domain out of serverHold (owner, today; day 5).** The registrar is Spaceship, Inc. and the registry is NIXI (.IN). A serverHold on a new .in domain usually means the registry's registrant verification (KYC) is still waiting. Steps:
   (a) Look for a verification email from Spaceship or the .IN registry in the inbox you bought the domain with, including spam, and complete it.
   (b) In Spaceship, open Domains → ecohappy.in and complete any verification or contact-details prompt.
   (c) If there's nothing, open a Spaceship ticket: "ecohappy.in has been on serverHold since 27 Sep; what does the .IN registry need to lift it?"

   If you've already sent documents, the registry hasn't acted on them yet, because nothing has changed since 27 Sep. Nothing needs to change on Netlify.
2. **Checkout can't take payments (found by today's site monitor).** The Razorpay keys aren't set in Netlify, so every "Buy now" returns an error. Add `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` under Netlify → Site configuration → Environment variables, **before** the push in item 4, so one build picks up both. Claude never handles keys.
3. **hi@ecohappy.in can't receive mail, and two pages tell customers to send photos there.** The Pawfect calendar asks buyers to email their dog photos, and Shipping & Returns asks for a photo of a missing item within 12 hours. Once the domain is back, add a mailbox or forwarder and its MX records. Until then, approve proposals 14, 15 and 21d, which point those instructions to WhatsApp.
4. **Push needed: 3 commits are waiting.**
   - 105cc56 (28 Sep audit fixes)
   - 959c52a (28 Sep weekly blog post on textile waste)
   - 00bfac9 (today's fix)

   GitHub `main` is still c701a77, checked with `git ls-remote`. After adding the Razorpay keys, run:
   `cd ~/Documents/Araatrika/files/package/astro && git push origin main`
   One push = one Netlify build.
5. **No audit ran on 29 or 30 Sep.** Nothing was written to the Araatrika folder on those days, and the daily knowledge.md log skipped them too. This morning the Araatrika folder wasn't attached to the run, so I requested access; it was approved. If your Mac was asleep or offline on those days, that explains the gap. If not, check that the scheduled tasks still have the Araatrika folder attached.
6. **One file was deleted this run, and it was one this run created.** Today's commit left an empty `.git/HEAD.lock` because the sandbox blocks deletion by default. Left in place, it would have blocked your next commit and Monday's blog run. I asked for delete permission (it was granted for this run) and removed only that empty file. Nothing else was deleted.
7. **Owner facts needed** (buyer questions no page can answer, or claims that can't be fixed without them):
   - Ordering and shipping:
     - Cash on delivery: yes or no?
     - How long do the seeds stay viable before planting?
     - Lead time for 500+ unit logo orders, including the sample.
     - Last order date for Diwali logo orders.
     - Price bands for 100, 250 and 500 units.
   - 2027 editions of the Desk Calendar, Sunshine Planner, Checkerboard Planner, Pawfect calendar and Sunshine Hamper, or retire the 2026 editions?
   - Materials:
     - bristles on the bamboo toothbrush (the description says "charcoal-infused") and on the travel-kit brush
     - seed-pen ink refill
     - rakhi thread
     - laptop sleeve
     - seed-ball ingredients
     - desk calendar and Furbaby packaging
     - scrub-pad latex (is "organic" certified?)
     - paddy toran fibres
     - the recycled notebook's paper source
     - the agri-waste paper type in the planners
     - the Pawfect calendar's paper ("tree-free agri-waste" or "recycled"?)
   - Which items are bought in rather than made in Pune (tea infuser, steel cutlery, toothbrush)?
   - Paddy Toran: dispatch time ("Ships within 7 days" or 2-3 working days?) and who weaves it (rural artisans or the Pune team?).
   - Does the Upcycled Diary have any seed part?
   - Pawfect calendar: is "20% of all sales" still donated, and to which organisation? How many days does printing take?
   - A real SKU for the recycled notebook.
8. **Two policy decisions are still open:** the returns window (proposal 2) and "made to order" vs "ships from stock" (proposal 3).
9. **Privacy Policy page missing.** Terms section 10 points to one, and checkout plus four enquiry forms collect personal details. This is a legal page, so it needs your wording or approval.

## Auto-fixed this run (commit 00bfac9; verified with a clean 81-page build; not pushed)
- `/blogs/positive-environmental-news-of-2025/`: the "For Araatrika" sign-off linked to www.happypencils.in. It now links to the home page, using the same legacy-host mapping as the 28 Sep fix to the 7-best-ways post.
- Same post: the title read "Positive environmental news of 2025-". The stray trailing hyphen is gone from the title, H1, social tags and Article headline. The cover photo's alt text has the same hyphen, but alt text is never auto-edited, so it's proposal 38.
- `dateModified` was not bumped, because the change isn't substantive (OS rule 9). The build was compared before and after: only this one page changed.

Everything else the skill may fix mechanically already checks clean:
- titles, descriptions, canonicals and one H1 on every built page except the noindexed /thank-you/
- valid JSON-LD everywhere
- FAQPage schema on /faq/ matching the visible text 13/13
- shipping details, return policy and visible prices in the Product schema on all 46 product pages
- no redirect chains
- dates in order
- llms.txt matching the menu and the policy pages
- retired products noindexed and out of the sitemap

## Critical (3) / High (8) / Medium (14) / Low (14)
Script totals: 269 findings (High 2, Medium 94, Low 166, Info 7), up from 267 on 28 Sep. The +2 come from the new post: no cover photo, and its og:image size tags. 42 of the 94 Mediums are the known "image missing alt" false alarms on hidden carousel duplicates and on gallery thumbnails inside labelled buttons. The script's green-claim check still misses "plastic-free", "biodegradable", "zero trees cut", "tons of" and "liters", so those were found by hand. The groups below are the real issues.

### Critical
- **Domain on registry serverHold, so ecohappy.in is unreachable.** RDAP: "client transfer prohibited, server hold", last changed 2026-09-27T04:16:20Z. NXDOMAIN at dns.google and cloudflare-dns on 1 Oct. Fix: Escalation 1 (owner). Sprint: 3F/3G
- **The published contact email can't receive mail (no DNS, so no MX).** Where it's used: `src/data/site.json` `email`, the footer on every page, `pages/faq.md:66`, `pages/shipping-and-returns.md:39`, `pages/contact.md:32`, `products/pawfect-pet-desk-calendar-2026.md:106`. Fix: a mailbox plus MX once the hold lifts; meanwhile, proposals 14, 15 and 21d. Sprint: 3E
- **Impact quantities with no ledger row** (OS rule 4: no impact number without a ledger row):
  - `products/upcycled-bedsheet.md:44,46,84`: "Saves thousands of liters of water by reusing existing high-quality textiles." This is in the answer block and the description.
  - `products/upcycled-cloth-bags-set-of-10.md:32,69` and `upcycled-cloth-bags-set-of-5.md:33,70`: "Handcrafted from reclaimed textiles, preventing tons of fabric from reaching landfills." Also in the answer and description.

  Fix: proposals 22 and 35. Sprint: 2A-2C

### High
- **Unsubstantiated or absolute green claims on live pages (CCPA 2024 / ASCI 2024)**
  - Carried over from 28 Sep, all still live:
    - the FAQ "Is it really plastic-free? Yes, ... designed to be plastic-free" on 40 live products, and 39 answer blocks that open "X is a plastic-free product". This includes the toothbrush, whose description itself says "charcoal-infused bristles".
    - `src/pages/index.astro:51` and `:86` ("no plastic, ever")
    - `src/pages/about/index.astro:13-14`
    - seed rakhis ×5: "100% biodegradable and environment friendly"
    - seed balls: "no chemicals", "100% natural materials"
    - seed paper: "Saves trees"
    - seed pens ×2: "carbon footprint"
    - Sunshine Hamper: "100% Sustainable Seed Paper"
    - Furbaby box: "doesn't harm the planet"
    - Desk Calendar 2026: "Fully biodegradable" packaging
  - **Newly found today:**
    - `recycled-paper-notebook-set-of-2.md:40,42,76`: "100% Recycled paper, zero trees cut"
    - `sunshine-planner-2026.md:98`: "absolutely no trees were cut"
    - `checkerboard-planner-2026.md:98`: "ensuring that no trees were harmed"
    - `scrub-pads-set-of-4.md:78-79`: "100% Biodegradable", "organic latex", "Non-Toxic", "Naturally antimicrobial"
    - `paddy-toran.md:85`: "100% natural fibers"
    - `reusable-tea-infuser.md:74`: "eliminate thousands of single-use tea bags every year"
    - `travel-kit.md:102`: "Replaces hundreds of single-use items"
    - `multicolour-laptop-sleeve.md:85`: "protecting our planet"
    - `upcycled-patchwork-fabric.md:92,102`: "a guilt-free choice", "a greener, more vibrant world"
    - "supports ... women empowerment and sustainability" or "the mission of sustainability" on 8 pages, plus "supporting sustainability" on the foldable bag
    - "help help save the environment" on 4 bulk pages

  Fix: you confirm the materials, then proposals 4-11, 23-27 and 37. Sprint: 2A-2C / 3B
- **Three products are described as "plantable" when they aren't.** The answer template ("X is a plantable, plastic-free product ... plant it in soil"), the description and a "Does this actually grow? Yes" FAQ are on:
  - Paddy Toran (`paddy-toran.md:35-40,51`), a door hanging of dried rice stalks
  - Upcycled Diary A5 (`upcycled-diary-a5.md:45-50,61,98`), whose spec is "100% Recycled Paper with Upcycled Fabric Cover" with no seeds listed
  - Travel Kit (`travel-kit.md:51-56,66`): steel cutlery, a toothbrush and pencils, where only the pencils are plantable

  Answer engines quote exactly these blocks. Fix: proposal 31. Sprint: 2A-2C
- **Pawfect Pet Desk Calendar: a donation figure with no ledger row, and two different paper materials.** `products/pawfect-pet-desk-calendar-2026.md:96` says "20% of all sales go directly to help the wonderful cause, #HashAdoptDontShop", with no named recipient and no ledger row. The description says "printed on tree-free agri-waste paper" while `:90` says "Printed on recycled paper with a seed paper cover". Fix: proposal 21. Sprint: 2A-2C
- **Paddy Toran contradicts the shipping policy and itself.** `paddy-toran.md:91` "Ships within 7 days" vs `:95` "dispatch usually within 3 working days" and the policy's 2-3 working days. `:89` "Every toran is woven by rural artisans" vs `:93` and the spec "Made in Pune, India by Araatrika women-led production team". Fix: proposal 32. Sprint: 2A-2C
- **The returns policy contradicts itself.** `pages/terms.md:43` says 48 hours, with replacements or refunds possible. That contradicts `pages/shipping-and-returns.md:29-31`, `pages/faq.md:46` and `public/llms.txt:33` (no refund or exchange; 12 hours for missing items). Fix: proposal 2. Sprint: 3A-3E
- **"Made to order" vs "ships from stock."** `pages/shipping-and-returns.md:27` says "every product is made to order". But 35 live product pages say "It ships from stock, with dispatch usually within 3 working days." (InStock in schema). The Pawfect calendar also says "Pre-order yours now" (`:102`) and prints the buyer's photos, yet still says it ships from stock. Fix: proposal 3. Sprint: 2A-2C
- **Retired product pages say "This product is no longer available", but their Product schema says InStock.** Template: `src/pages/shop/[slug].astro:65`. This affects 4 pages; all are noindex and out of the sitemap, so exposure is low. Fix: proposal 20. I didn't auto-fix this because availability is an owner-owned field. Sprint: 2E
- **Every crawler fails at ecohappy.in.** GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, bingbot and Googlebot all get "could not resolve host". All get 200 for /faq/ at ecohappy.netlify.app, and robots.txt allows everyone. This clears with Critical 1. Sprint: 3F

### Medium
- **The homepage hero still shows "Dispatched in" with nothing after it, and its "Shipping & returns" link goes nowhere.** `src/pages/index.astro:93,95`. site.json lost `shipping.dispatchDays` and `shipping.policySource` on 19 Sep (2c2a8e4). Fix: proposal 1. Sprint: 1B/2E
- **No Privacy Policy page.** `pages/terms.md:68` refers to one. See Escalation 9. Sprint: 3E
- **The Contact page shows leftover Wix markdown.** `pages/contact.md:32` displays raw "[hi@ecohappy.in](mailto:...)" text, the images use file names as alt text and have no width/height, and `:35` uses a WhatsApp Business short link (`wa.me/message/MWIAW4NCEF6VF1`, also `site.json:36`) whose number can't be checked. Fix: proposal 14. Sprint: 3E
- **Orphan FAQ answers are pasted at the end of 17 product descriptions (12 newly found):**
  - "Yes, the product and its packaging are designed to be plastic-free... Yes, message us on WhatsApp..." on cutlery-kit, diy-animal-keychain-kit, foldable-cloth-bag, recycled-paper-notebook-set-of-2 and upcycled-bedsheet.
  - "Yes, plant the seed-bearing part in soil..." on desk-calendar-2026, plantable-tricolour-flags-pack-of-30, seed-balls-set-of-10, the 5 seed rakhis, seed-rakhi-festive-kit, sunshine-hamper-2026, travel-kit and upcycled-diary-a5.

  Fix: proposal 12 (extended). Sprint: 2A-2C
- **The FAQ describes the pencil wrongly.** `pages/faq.md:30` says the pencil has "a seed capsule at one end instead of graphite lead". The seed-pencil product page says "wrapped tight around a graphite core", and AI answers tend to quote the FAQ. Fix: proposal 33. Sprint: 2G
- **23 product descriptions (the `seoDescription` Google shows) stop mid-sentence,** for example "...with water and a" and "...preventing t". The same cut-off text is the Product schema `description`. They pass the 120-160 length check, which is why earlier audits missed them. Fix: proposal 34. Sprint: 2A-2C / 2E
- **"Hand-made in Pune by our women-led team" on items that may be bought in:** the tea infuser (stainless steel), the cutlery kit (steel) and the toothbrush. llms.txt also tells AI assistants "Eco Happy manufactures what it sells rather than reselling it". Fix: proposal 36 (owner fact). Sprint: 2A-2C
- **6 buyer questions have no answering page and 6 are only partly answered.** Unanswered: COD, seed shelf life, Diwali gifts for employees, wedding return gifts, Children's Day gifts, and (new) 2027 calendars. Sprint: 2G/3A
- **The Corporate Gifting page has no answer text.** `/gifting/corporate/` is a product grid and a form, with nothing on minimum order, lead time, the Diwali order-by date or GST invoices; checked today. Fix: a FAQ block once the Escalation 7 facts exist. Sprint: 2G/3A
- **2026-edition calendars, planners and the hamper are still sold as In Stock in October.** These are desk-calendar-2026, sunshine-planner-2026, checkerboard-planner-2026, pawfect-pet-desk-calendar-2026 ("Get ready for 13 months of joy") and sunshine-hamper-2026. Fix: your decision, either 2027 editions or retire the 2026 ones. Sprint: 2A-2C
- **Terms still points to the old domain and has a typo:** `pages/terms.md:83` ("www.happypencils.in") and `:63` ("gree"). This is a legal page. Fix: proposal 13. Sprint: 3A-3E
- **Thin or under-sourced blog posts:**
  - 8 are under 400 words: zero-waste-birthday-gifts 35, plantable-kites 111, luxury-resorts 118, zero-waste-day 230, labels 287, truth-about 302, embracing-2025 342, small-businesses 359.
  - 9 have fewer than 1 number or named source per 100 words.
  - 5 have no cover photo, including the new textile post, and 1 uses a stock photo.

  Sprint: 3A
- **4 product descriptions are under 150 words:** bamboo-toothbrush-set-of-2 (94), mandala-book (139), cutlery-kit (147), diy-animal-keychain-kit (147). Sprint: 2A-2C
- **Photography:**
  - 8 live products have fewer than 3 photos: mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-festive-kit, seed-rakhi-sunflower, and both cloth-bag sets.
  - 8 live products have a photo under Google Shopping's 800 px minimum: customised-seed-pencils-50, mandala-book, plantable-tricolour-flags-pack-of-30, recycled-paper-notebook-set-of-2, and 4 seed rakhis.

  Sprint: 2F

### Low
- **Answer lengths outside 40-60 words:** 39 of the 42 live product answers are under 40 words, and 10 of the 13 /faq/ answers are outside the range (shortest: "How do I reach a real person?", 10 words; "How do I pay?", 11 words). Sprint: 2A-2C / 2G
- **No WebSite schema on the home page** (`src/layouts/BaseLayout.astro:33` has the Organization @id). Fix: proposal 17. Sprint: 2E
- **`/thank-you/` is noindex but listed in the sitemap.** `astro.config.mjs:16`. Fix: proposal 18. Sprint: 3F
- **og:image width/height are missing sitewide.** This was deferred on purpose; og:image:alt is present. Sprint: 2E
- **No IndexNow key and no sitemap `lastmod`.** Search Console and Bing verification can't be checked while the domain is on hold. Sprint: 3G
- **"Last updated" dates:** About, Terms and Contact don't show one. FAQ and Shipping & Returns show "23 September 2026" but have no `dateModified` in schema. Sprint: 3B
- **Placeholder SKU:** '100' on recycled-paper-notebook-set-of-2. Fix: proposal 19. Sprint: 2A
- **The homepage says "Three quick calculators" but there are four** (`src/pages/index.astro:154`). The calculator intro says "Every number below comes from a published third-party source", while its methodology says the notebook weight is Eco Happy's own estimate (`impact-calculator/index.astro:29` vs `:148`). Fix: proposal 28. Sprint: 3B
- **Em dashes** (the brand kit allows none): `src/pages/index.astro:154` and `src/pages/impact-calculator/index.astro:30,140,148`. They're written as `&mdash;`, which the 18 Sep sweep missed. Fix: proposal 28. Sprint: 1B
- **Wix-era phrasing and typos:** "make a conscious choice" or "eco-conscious" on 4 products; "EMBEDED" (seed paper); "help help" (4 bulk pages); "Indie!Get" (Pawfect); "gree" (Terms). Desk Calendar 2026 and Pawfect also say they're "often paired with Desk Calendar 2024", a retired product. Sprint: 2A-2C
- **Heading skips and an unverified partner name:** headings jump from h1 to h3 on 10 pages, and partners.json lists an unverified partner, "KNAG". Sprint: 1B / Sprint 0
- **Old posts and the zero-waste FAQ:** the zero-waste-birthday FAQ still says "Return Gifts page" (proposal 16). Two old posts are live but nothing links to them (7-best-ways, positive-environmental-news-2025), and both are marked "redirect" in the migration plan. That's your call. Sprint: 3A
- **Repo hygiene:**
  - GitHub `araatrika/ecohappy` is **public**, although the 19 Sep notes say private. No keys, secrets or customer data are in the tracked files or the git history (checked).
  - There's a stray, empty git repo at `~/Documents/Araatrika/.git`, created 19 Sep with no commits, and it points at the same GitHub repo. An accidental commit there could publish `growth/` and other working files.
  - The site repo's `.gitignore` lacks `growth/`, `audits/` and `*.skill`.

  Fix: proposal 30. Sprint: 3F
- **Founder schema lists only 2 of the 5 press pieces.** Citizen Matters, LBB Pune and The EarthView (all 3 URLs return 200) are only in `site.json` `press`. They could go into the Organization schema as `subjectOf`. Sprint: 2E

## Fact consistency (canonical fact → pages that agree / contradict / missing)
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
| Contact: WhatsApp (the site.json number); email hi@ecohappy.in | 228 wa.me links, all with the same number; no raw phone digits in visible text | Contact page uses an unverifiable wa.me/message short link | the email doesn't work (Critical) |
| Who makes the products: "made in Pune by the women-led team" (site.json, llms.txt) | pencils, diaries, seed paper, bags | Paddy Toran "woven by rural artisans"; steel cutlery/infuser and toothbrush probably sourced | owner fact (proposal 36) |
| Seed pencil construction: newspaper body, graphite core, seed capsule (product page) | seed-pencils-set-of-4-boxes | /faq/ "instead of graphite lead" | none |
| Brand: Eco Happy (legal name Araatrika; also Happy Pencils) | schema, footer, llms.txt | Terms contact line points to www.happypencils.in | GBP still "Happy Pencils" (owner action, known) |
| Product availability | 38 live non-bulk InStock + 4 MadeToOrder | 4 retired pages say "no longer available" but schema says InStock; 5 "2026" products In Stock in October | owner decides 2027 editions |

## Question coverage (33 questions: 14 answered live + 2 answered only in the unpushed build · 6 partial · 5 contradicted/unsubstantiated · 6 unanswered)
The question → URL map is in `growth/question-bank.md`; 3 questions were added today.
- **Contradicted or unsubstantiated (5):**
  - return/refund policy
  - damaged or missing item window
  - in stock vs made to order (now also the Pawfect page)
  - "are your products really plastic-free?"
  - **"what are the pencils made from?" (new: the FAQ says "instead of graphite lead", but the product page says graphite core; proposal 33)**
- **Unanswered (6):** cash on delivery; seed shelf life; eco-friendly Diwali gifts for employees; sustainable wedding return gifts; plastic-free Children's Day gifts; **2027 desk calendars/planners/hampers (new)**.
- **Partial (6):** GST invoice (no question heading); how to plant a seed pencil (inside another answer); what seed paper is made of (body text only); custom-order lead time (no large-run figure); samples before bulk orders (no heading); kids' birthday return gifts (post is 35 words).
- **Answered only after the push (2, new):** "How much of India's textile waste actually gets recycled?" and "Are Eco Happy's cloth gift bags really upcycled?" Both are answered by the textile post, and every figure in it matches the Ministry of Textiles release of 10 Mar 2026.
- **Answered (14):**
  - Shipping and payment: shipping cost, delivery time, international, payment.
  - Seed pencils: whether they grow, which seeds, sprouting time, safe for children, what if it doesn't sprout.
  - Bulk and corporate: minimum order, logo printing, corporate quote.
  - Seasonal: Christmas gifts for colleagues, Sankranti kites.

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
| grow-me-kit | 41w | 206 | 4 | 4/4 | ✓ | 5 | ✓ | T/D | ok | needs owner fact · pot material not stated |
| mandala-book | 33w | 139 | 2 | 2/2 | ✗ | 4 | ✓ | T/D | plastic-free template | close |
| mandala-books-set-with-colour-pencils | 18w | 161 | 2 | 2/2 | ✗ | 2 | ✓ | T/D | plastic-free template; "100% Sustainable" | retired (noindex, out of sitemap; schema says InStock) |
| multicolour-laptop-sleeve | 15w | 191 | 2 | 2/2 | ✓ | 3 | ✓ | T/D | plastic-free template; "protecting our planet" | needs owner fact · materials not stated |
| newspaper-pencil-box-set-of-2 | 21w | 169 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free template | ready |
| newspaper-pencils-100-bulk | 21w | 151 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free template; "save the environment"; "sustainability" slogan | ready |
| paddy-toran | 34w | 188 | 2 | 2/2 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "100% natural"; "plantable" template on a non-plantable product | needs owner fact · "Ships within 7 days" vs 2-3 working days; "rural artisans" vs "Pune team" |
| pawfect-pet-desk-calendar-2026 | 37w | 208 | 3 | 3/3 | ✓ | 5 | ✓ | T/D | plastic-free template; "20% of all sales" (donation, no ledger) | needs owner fact · "Pre-order" vs "ships from stock"; two paper materials; photos go to a dead mailbox; 2026 edition in October |
| plant-me-diary-a5 | 37w | 151 | 4 | 4/4 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template; "sustainability" slogan | ready |
| plantable-coasters-30-units | 36w | 166 | 3 | 3/3 | ✓ | 4 | ✓ | T/D (desc cut off) | plastic-free template | ready |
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

## Citability scorecard — guides
| Guide | Answer block | Words | Stats/100w | Desc | Cover | Verdict |
|---|---|---|---|---|---|---|
| 5-personalized-gifting-ideas-for-this-christmas | ✓ | 478 | 0.4 | 138 | ✓ | close (refresh for Christmas 2026 by 13 Nov) |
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
Spot-checked on the live origin today, and all return a single 301 to the right page: an old Wix product URL, /shipping-returns, /terms-conditions, /faq, /blog, /learn/, /gifting/return-gifts/ and /gifting/bulk-and-custom/. Retired products serve a noindexed "no longer available" page. /growth/, /growth/question-bank.md and /audits/ return 404.

## Proposed edits waiting for your OK (exact before → after)
Reply with the numbers you approve. Items marked [fill in] need a fact from you first. Claude will apply everything approved in one batched commit, and you then push once.

**Carried over from 28 Sep, all still open.** The exact before → after text is in `growth/reports/citability-2026-09-28.md` and is still valid, because none of those files changed:
1. Homepage hero data fix (2 lines in site.json)
2. Returns policy: Option A or B
3. Stock vs made to order: Option A or B (now also covers the Pawfect calendar)
4. Plastic-free FAQ template on 40 products [fill in materials]. The same wording opens 39 answer blocks, which get the same fix.
5. Homepage and About plastic claims
6. Seed rakhis ×5 [thread material]
7. Seed balls [ingredients]
8. Seed paper "Saves trees" and the "EMBEDED" typo
9. Seed pens ×2 [ink refill]
10. Sunshine Hamper [seed]
11. Furbaby box and Desk Calendar packaging [material]
12. Orphan FAQ text. **Extended today from 5 to 17 descriptions:** delete the trailing "Yes, plant the seed-bearing part in soil... trying again with fresh soil." paragraph from desk-calendar-2026, plantable-tricolour-flags-pack-of-30, seed-balls-set-of-10, the 5 seed rakhis, seed-rakhi-festive-kit, sunshine-hamper-2026, travel-kit and upcycled-diary-a5. The same answers already sit in each page's FAQ.
13. Terms old-domain line and typo
14. Contact page body. Also replace the `wa.me/message/MWIAW4NCEF6VF1` short link with https://wa.me/919422062333.
15. New and longer FAQ answers (GST invoice, payment, reach a person)
16. Zero-waste birthday FAQ page name
17. WebSite schema on home
18. Sitemap: leave out /thank-you/
19. Real SKU for the recycled notebook

**New today:**

20. **Retired products' schema.** In `src/pages/shop/[slug].astro:65`:

    Before: ``availability: `https://schema.org/${p.availability}`,``

    After: ``availability: p.retired ? 'https://schema.org/Discontinued' : `https://schema.org/${p.availability}`,``

21. **Pawfect Pet Desk Calendar 2026** (`products/pawfect-pet-desk-calendar-2026.md`):
    - (a) Line 96. Before: "* 💖 Social Impact: 20% of all sales go directly to help the wonderful cause, #HashAdoptDontShop."

      After: "* 💖 Giving back: [X]% of every sale goes to [named shelter or organisation]." [fill in, and add a ledger row]. Or delete the line.
    - (b) The description says "printed on tree-free agri-waste paper" and line 90 says "Printed on recycled paper with a seed paper cover".

      After: use the same material in both places, "printed on [paper type] with a seed-paper cover". [fill in]
    - (c) Line 102 "Pre-order yours now for just ₹550 and let your Indie shine while supporting rescue efforts!" and the line "It ships from stock, with dispatch usually within 3 working days."

      After: "Made to order: once you've ordered, send us two photos of your dog and we'll print and dispatch your calendar within [N] working days." [fill in]
    - (d) Line 106. Before: "We would also appreciate if you send them to us at hi@ecohappy.in"

      After: "Please send them to us on [WhatsApp](https://wa.me/919422062333)."
    - (e) Fix "Indie!Get ready" to "Indie! Get ready".
    - (f) Decide 2027 edition or retire.
22. **Upcycled cloth bags, set of 10 and set of 5** (answer, description, and body lines 69/70).

    Before: "Handcrafted from reclaimed textiles, preventing tons of fabric from reaching landfills."

    After: "Cut and stitched in Pune from reclaimed fabric offcuts, so no two bags in a set look the same." Both facts are already on these pages.
23. **Recycled paper notebook** (answer, description, line 76).

    Before: "100% Recycled paper, zero trees cut."

    After: "Made from [recycled paper type or supplier grade], 50 pages per notebook." [fill in]
24. **Scrub pads:**
    - Line 78. Before: "- 100% Biodegradable: Made from natural coconut fibers and organic latex."

      After: "- Made from: coconut coir fibre and [natural / certified-organic] latex." [confirm; the same applies to the answer and description]
    - Line 79. Before: "- Non-Toxic & Hygienic: Naturally antimicrobial and breathable, so they don't hold onto bad odors like synthetic sponges."

      After: "- Breathable, so they don't hold onto odours the way synthetic sponges do."
25. **Paddy toran**, line 85.

    Before: "...crafted using 100% natural fibers and traditional weaving techniques that have been passed down through generations."

    After: "...woven by hand from [dried paddy stalks and thread type], using a traditional technique." [fill in]
26. **Patchwork fabric:**
    - Line 92: delete ", making it a guilt-free choice for eco-conscious consumers".
    - Line 102: delete "Join us on this journey towards a greener, more vibrant world."
27. **Bulk pencil pages** (`customised-seed-pencils-100-bulk.md:106`, `customised-seed-pencils-50.md:111`, `newspaper-pencils-100-bulk.md:84`):
    - Delete "Perfect for personal use. Save on packaging and help help save the environment in return!!"
    - In the 100-bulk page, point "do seed pencils actually grow?" to /faq/ instead of /blogs/.
28. **Homepage and Impact Calculator wording:**
    - `src/pages/index.astro:154`. Before: "Three quick calculators for pens, pencils, notebooks and corporate bulk orders &mdash; built on published emission factors, not invented numbers."

      After: "Four quick calculators for pens and pencils, corporate bulk orders, notebooks and gift hampers, built on published emission factors, not invented numbers."
    - `impact-calculator/index.astro:29-30`. Before: "Every number below comes from a published third-party source, applied to a typical product weight &mdash; these are estimates for illustration..."

      After: "Every number below comes from a published third-party source or a stated estimate, applied to a typical product weight. These are estimates for illustration..."
    - `:140`. Before: "illustrative estimates &mdash; not a certified carbon audit of your specific order &mdash; and none"

      After: "illustrative estimates (not a certified carbon audit of your specific order), and none"
    - `:148`. Before: "standard A5 notebook &mdash; our own rounded estimate"

      After: "standard A5 notebook: our own rounded estimate"
29. **Textile post** (unpushed, `guides/the-70-percent-textile-recovery-number-behind-your-gift-bag.md:50`).

    Before: 'according to the ministry's "Mapping of Textile Waste Value Chain in India," released in March 2026.'

    After: 'according to the ministry's ["Mapping of Textile Waste Value Chain in India"](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2237779), released on 10 March 2026.'

    Also add a real cover photo.
30. **Repo hygiene.** Reply OK and the next run will:
    - remove only the empty `~/Documents/Araatrika/.git` folder (it needs your delete permission; the site repo at files/package/astro is untouched)
    - add `growth/`, `audits/` and `*.skill` to the site repo's `.gitignore`

    Separately, decide whether the GitHub repo should be private: GitHub → Settings → Change visibility. Netlify works either way.
31. **"Plantable" on non-plantable products:**
    - Paddy Toran `answer`. Before: "Paddy Toran is a plantable, plastic-free product from Eco Happy's Pune workshop. Use it as intended, then plant it in soil, with water and a little sun, it can sprout depending on the season."

      After: "Paddy Toran is a 3.5-foot door hanging woven from dried paddy (rice) stalks, sized for main doors and pooja rooms. It's decorative and isn't meant to be planted." [confirm the material]
    - Upcycled Diary A5 `answer`. Before: "Upcycled Diary - A5 Size is a plantable, plastic-free product from Eco Happy's Pune workshop. Use it as intended, then plant it in soil..."

      After: "Upcycled Diary - A5 Size is an A5 diary of recycled paper bound in an upcycled fabric cover, hand-made by Eco Happy's women-led team in Pune." [confirm it has no seed part]
    - Travel Kit `answer`. Before: "Travel Kit is a plantable, plastic-free product from Eco Happy's Pune workshop. Use it as intended, then plant it in soil..."

      After: "Travel Kit is a reusable set of steel cutlery (spoon, fork, straw and cleaner), a bamboo toothbrush and plantable pencils. Only the pencils can be planted, once they're too short to write with." (contents as listed on the page)
    - For all three, delete the "Does this actually grow?" and "What happens if it doesn't sprout?" FAQs (Travel Kit: limit them to the pencils), the "Use it as intended until you're ready to plant it" step, and on the diary, "Use & Grow: Don't throw it away, plant it!".
    - The descriptions follow proposal 34.
32. **Paddy Toran consistency:**
    - Line 91 "- Ships within 7 days" vs line 95 "It ships from stock, with dispatch usually within 3 working days." Keep one [fill in].
    - Line 89 "Every toran is woven by rural artisans..." vs line 93 and the spec "Made in Pune, India by Araatrika women-led production team". Keep one [fill in].
33. **FAQ pencil description**, `pages/faq.md:30`.

    Before: "The pencil body is made from 100% recycled newspaper, hand-rolled at our Pune workshop, with a seed capsule at one end instead of graphite lead."

    After: "The pencil body is made from 100% recycled newspaper, hand-rolled at our Pune workshop around a graphite core, with a seed capsule at the blunt end." (matches the seed pencil page)
34. **Cut-off descriptions:**
    - Rewrite the 23 `seoDescription`s marked "desc cut off" above as one complete sentence each (120-160 characters, what it is + material + made by whom). These need the material facts.
    - Meanwhile, in `src/pages/shop/[slug].astro:59`, before: `description: p.seoDescription || p.answer || undefined,`

      After: `description: p.answer || p.seoDescription || undefined,`

      This way the Product schema carries complete sentences instead of cut-off ones.
35. **Upcycled bedsheet** (answer, description, line 84).

    Before: "Saves thousands of liters of water by reusing existing high-quality textiles."

    After: "Upcycled from existing fabric stock, so prints vary by batch." (already stated on the page). Or delete the sentence.
36. **"Hand-made in Pune" on sourced items** [fill in which are bought in]:
    - Tea infuser `answer`. Before: "Reusable Tea Infuser is a plastic-free product hand-made by Eco Happy's women-led team in Pune."

      After: "Reusable Tea Infuser is a food-safe stainless-steel infuser, selected and packed by Eco Happy in Pune."
    - Cutlery Kit `answer`. Before: "Cutlery Kit is a plastic-free product hand-made by Eco Happy's women-led team in Pune. High-Grade Steel Spoon & Fork."

      After: "Cutlery Kit is a steel spoon and fork in a cloth pouch, hand-assembled in Pune." (its description already says "hand-assembled")
    - Toothbrush `answer`. Before: "Bamboo Toothbrush - Set of 2 is a plastic-free product hand-made by Eco Happy's women-led team in Pune."

      After: "Bamboo Toothbrush - Set of 2: two bamboo-handled toothbrushes with charcoal-infused [bristle material] bristles, hand-finished in Pune."
    - llms.txt line, before: "Eco Happy manufactures what it sells rather than reselling it"

      After: "Eco Happy makes most of what it sells in its own Pune workshop; a few accessories (named on their product pages) are sourced and packed there".
37. **More green-claim lines:**
    - `reusable-tea-infuser.md:74`: delete ", helping you eliminate thousands of single-use tea bags every year".
    - `travel-kit.md:102`. Before: "- Plastic-Free: Replaces hundreds of single-use items."

      After: "- Reusable: carry your own cutlery and toothbrush instead of disposable ones."
    - `sunshine-planner-2026.md:98`. Before: "- Upcycled Innovation: 150 pages made from 100% agri-waste, absolutely no trees were cut."

      After: "- Paper: 150 pages of [agri-waste type] paper." [fill in]
    - `checkerboard-planner-2026.md:98`. Before: "Our 2026 Planner is crafted entirely from 100% up-cycled agri-waste, ensuring that no trees were harmed in its making."

      After: "Our 2026 Planner's pages are made from [agri-waste type] paper." [fill in]
    - `multicolour-laptop-sleeve.md:85`. Before: "By choosing this eco-friendly accessory, you're not only protecting our planet but also supporting these incredible women."

      After: "Each sleeve is stitched by these women from [materials]." [fill in]
    - `foldable-cloth-bag.md:83`. Before: "- Consciously Made: 100% Made in India, supporting sustainability and local artisans."

      After: "- Made in India by local artisans."
    - The 6 lines "- Made in India, supports local craftsmanship, women empowerment and sustainability." and the 2 seed-pen lines "...and the mission of sustainability."

      After: "- Made in Pune by Araatrika's women-led production team." (already each page's spec)
38. **2025 news post cover alt text** (`guides/positive-environmental-news-of-2025.md`). Before: "Positive environmental news of 2025-"

    After: "Positive environmental news of 2025"

## Content-queue additions (written to growth/content-queue.md)
- **Diwali (8 Nov), still OVERDUE, 38 days out.** This needs the Escalation 7 facts, and nothing can rank or be cited until the domain resolves. If the facts arrive by Sunday, you could ask for Monday's (5 Oct) weekly blog run to write this guide.
- **Children's Day (14 Nov):** publish by 3 Oct; not started.
- **New row, 2027 calendars and planners (ordering window Oct-Dec):** your decision now.
- **New row, wedding season (Nov-Feb):** guide by 31 Oct.
- **Christmas refresh:** by 13 Nov (unchanged).
- **Manual-read gaps logged:** the Pawfect page, the textile post's source link and cover, the new green-claim instances, and the retired-product schema.

## Changes since the last report (28 Sep; no audit ran 29-30 Sep)
- **Domain:** still on serverHold. The registry record hasn't changed since 27 Sep, so this is now day 5.
- **Push:** still pending, and now 3 commits are waiting (105cc56, 959c52a and today's 00bfac9). The origin still equals c701a77; verified page by page, the only differences are those commits.
- **New content:** the textile-recovery blog post (959c52a): 783 words, 3.1 stats per 100 words, every figure verified against the PIB release.
- **Fixed today (00bfac9):** the 2025 news post's old-domain link and title hyphen.
- **Fixed since 28 Sep on the site:** nothing, because there have been no owner edits and no deploy. All 19 proposals from 28 Sep are still open.
- **Newly found (all pre-existing):**
  - Critical: the bedsheet's "thousands of liters of water" claim.
  - The "plantable" template on 3 non-plantable products.
  - Paddy Toran "Ships within 7 days" and its two makers.
  - The FAQ's "instead of graphite lead".
  - 23 cut-off descriptions.
  - "Hand-made in Pune" on likely sourced items.
  - 12 more orphan FAQ paragraphs.
  - About 20 more green-claim lines.
  - Retired-product schema says InStock.
  - Pawfect: donation figure, two papers, "Pre-order", photos to a dead mailbox.
  - "Three calculators" when there are four; 4 em dashes.
  - The GitHub repo is public and there's a stray root `.git`.
  - The 2027-editions decision is now urgent.

  Several of these were first reported by this morning's site monitor; each was re-checked against the files before going in here.
- **Housekeeping:**
  - The OS self-update research ran (`growth/reports/os-update-2026-10-01.md`).
  - The question bank went from 30 to 33 questions.
  - The content queue has new seasonal rows.
  - Backups of both files are in `growth/backups/` (`*.2026-10-01.bak`).
  - The raw script output is in `citability-2026-10-01-raw.txt`.
- **Script totals:** 267 → 269 (High 2, Medium 93 → 94, Low 165 → 166, Info 7).

## What's already strong
- **Pipeline:** the deploy pipeline is healthy. The origin matches GitHub `main` page for page, apart from Netlify's injected comment and the unpushed commits, and the build of `main` is clean (81 pages).
- **Page basics:** every page except the noindexed /thank-you/ has a title and description of the right length, a self-referencing canonical and exactly one H1.
- **Schema:**
  - Every page's JSON-LD is valid.
  - Organization + LocalBusiness, with the canonical address, telephone and sameAs, is on all 81 pages.
  - All 42 live products have Product schema with matching prices, shipping details and a return policy.
  - /faq/ has FAQPage schema matching its visible text 13/13.
  - All 14 posts have Article, Breadcrumb and FAQ schema.
- **Crawlers:** robots.txt is open to every AI crawler, and all of them get 200 at the origin.
- **Contact points:** no raw phone digits appear in visible text, and all 228 wa.me links use the same number.
- **Redirects:** every old Wix URL redirects in one hop.
- **Retired products:** they're noindexed and out of the sitemap.
- **Content:** the newest post is the most citable page on the site, with government-sourced figures, plain FAQ answers and a clear statement of what Eco Happy can and can't claim.

## Next-action recommendation
1. **Owner, today:**
   - Lift the serverHold through Spaceship/NIXI (Escalation 1).
   - Add the Razorpay keys in Netlify (Escalation 2), then push the 3 commits once (Escalation 4).
   - Set up the hi@ecohappy.in mailbox and MX once the domain is back.

   (3F/3G/3E)
2. **Owner, this week:** send the Escalation 7 facts and approve proposals 2, 3, 20-38. The Critical impact claims (22, 35) and the "plantable" fix (31) need no new facts. Claude applies everything approved in one batched commit, and you push once more. (2A-2C / 3A-3E)
3. **Claude + owner, as soon as the Diwali facts arrive:** the Diwali 2026 corporate/employee gifting guide and an FAQ block on /gifting/corporate/, then the Children's Day guide; decide on the 2027 calendars now. (3A / 2G)

Audit complete. Reply with which report-only items to fix.
