# Citability Audit — 2026-10-05

## Summary
**Your push last night worked:** GitHub, your Mac and the Netlify site all serve the same build, so the 4 Oct clean-up is live (the unmeasured water and fabric numbers, the three "plantable" mistakes, the pet-calendar donation line, the refund and stock contradictions and the Terms fixes). **ecohappy.in is still offline** (registry "serverHold", day 9), **checkout still can't take payments** (the Razorpay keys aren't in Netlify yet) and **hi@ecohappy.in still can't receive email**. This run made one small safe fix (llms.txt now states the new stock and packaging policy; commit `ec70dbf`, waiting for your push) and found 7 new problems the earlier runs missed, mostly leftover vague green claims and a few wrong catalogue facts in blog posts.

Run notes: scheduled for 03:31 UTC, started 09:13 UTC (all of today's Eco Happy tasks ran about 6 hours late). Mode A (content files) and Mode B (a fresh build of local `main`, 81 pages, 0 errors, built in a copy outside the synced folder) plus live probes. **Deploy-freshness probe: passed.** The Netlify origin's sitemap is byte-identical to the build's, and all 77 sitemap pages match the build exactly once Netlify's own injected comment is ignored (see Info). Git: `main` = `origin/main` before this run's commit, no lock files, and a dry-run push still fails for lack of a GitHub login on this machine (expected; you push). The daily site monitor's report (`site-audit-2026-10-05.md`, written 09:40 UTC) was read and its verified findings are folded in below. Today's weekly blog run was writing a new post in the same folder during this audit and hadn't committed it by the time this report was written (see Content-queue). Rules check: `RULES_LAST_VERIFIED` is 37 days old and the 1 Oct proposal is still unfolded, so no second proposal file was written; today's evidence is under Changes.

## Escalations
1. **Domain hold, day 9 (owner, today is the Monday call).** RDAP at 09:15 UTC: "client transfer prohibited, server hold", last changed 27 Sep 04:16 UTC, registrant state still **"MP"**. Google and Cloudflare DNS still answer "domain not found".
   - (a) In Spaceship, open the registrant contact attached to ecohappy.in and check the State field against your Aadhaar address. If your Aadhaar says Maharashtra, change "MP" to Maharashtra and save.
   - (b) Call NIXI on +91-11-48202008, quote ticket **RegistrySupport#202609263200624**, and ask exactly which detail still doesn't match.
   - (c) Open a Spaceship ticket the same day so the registrar chases it too. Nothing needs changing in Netlify.
2. **Checkout can't take payments.** At 09:25 UTC this run sent the payment function a deliberately empty request (nothing is created that way): it answered "Payments are not configured yet ... RAZORPAY_KEY_ID / RAZORPAY_KEY_SECRET are missing". The site monitor's test order got the same. Add both keys in Netlify (Site configuration, then Environment variables, scope including Functions), **then** push (item 4): Netlify only gives new keys to the payment functions on the next deploy, so one push covers both. Claude never handles keys.
3. **hi@ecohappy.in can't receive email** (no DNS, so no mail record). It's in the footer of every page and on the FAQ, Contact and Shipping & Returns pages, where customers are told to send missing-item photos within 12 hours. Set up a mailbox and its MX records once the hold lifts, or tell Claude to publish contact@happypencils.in for now (its only mail record is mx3.zoho.com; add Zoho's mx and mx2 when you're in that domain's DNS).
4. **Push needed: 1 commit is waiting** (`ec70dbf`, today, llms.txt only), plus today's blog post if its run commits it. After adding the Razorpay keys, run:
   `cd ~/Documents/Araatrika/files/package/astro && git push origin main`
   One push = one Netlify build, within your once-a-day rule.
5. **Owner facts still needed** (unchanged unless marked new):
   - Ordering: cash on delivery yes/no; seed shelf life; lead time for 500+ logo orders including the sample; **the last order date for Diwali logo orders** (34 days to Diwali); price bands for 100, 250 and 500 units; can bulk or logo buyers choose the seed?
   - 2027 editions of the Desk Calendar, both planners, the Pawfect calendar and the Sunshine Hamper, or retire the 2026 ones.
   - Materials: the plain newspaper pencils' core (graphite?), the seed-pen ink refill, the planners' paper ("agri-waste" of what?), the Pawfect calendar's paper ("tree-free agri-waste" or "recycled"?), the laptop-sleeve padding, the seed-ball species, the Festive Kit's contents.
   - Which items are bought in rather than made in Pune (cutlery, tea infuser, toothbrush, scrub pads, the Furbaby box contents).
   - **New:** how long a Pawfect calendar takes to print after the customer sends the photos (proposal 21c).
   - **New:** does the Furbaby box contain anything plantable? Its page says "plantable-paper items" and "a seed component (Pumpkin)", but the only pumpkin in its contents list is the dog treats (proposal 57).
   - **New:** does every Lady Finger rakhi carry both lady finger and tulsi seeds (proposal 52)?
   - Does the packaging card's "Soak the rakhi overnight, plant it next day" apply to all five seed rakhis? Are both laptop-sleeve sizes the same price?
6. **Policy decision still open:** there is no Privacy Policy page, although Terms (`pages/terms.md:68`) promises one, and checkout plus four enquiry forms collect names, emails, phones and addresses.
7. **WhatsApp Business is still named "Happy Pencils".** Rename it when you rename the Google Business Profile.

## Auto-fixed this run
- **`public/llms.txt` regenerated** (commit `ec70dbf`, "audit: add stock and packaging facts to llms.txt"). The "Key facts" block now matches the policy wording you approved on 4 Oct: the dispatch line carries Shipping & Returns' own caveat ("though this can vary by product availability"), and two lines were added: "Stock: some products ship from stock and others, such as bulk and customised orders, are made to order." and "Packaging: orders are packed in paper; plastic is used only when it can't be avoided." No page changed. Verified with a clean build (81 pages, 0 errors): every built page is still identical to the live Netlify origin; only llms.txt differs. Committed with the lock-free method; no lock files left. Not pushed (no GitHub login here): **push needed** (Escalation 4).
- Everything else the skill may fix mechanically still checks clean: titles (30-60 characters), descriptions (120-160), self-referencing canonicals, one H1 and complete Open Graph/Twitter tags on all 76 indexable pages; 262 JSON-LD blocks valid; Product schema on all 42 live product pages with price equal to the visible price, availability matching the product file, the right shipping tier, handling time (2-3 days, up to 7 for the Paddy Toran), 5-7 days transit and a no-returns policy; FAQPage on every product, post and /faq/ matching the visible text; no date inversions, redirect chains, old-domain links or `target="_blank"` without `rel="noopener"`; retired products noindexed and out of the sitemap; 0 broken internal links and 0 missing #anchors across all built pages.
- Housekeeping (not site changes): `growth/question-bank.md` re-mapped, `growth/content-queue.md` and `growth/config.md` updated; backups in `growth/backups/*.md.2026-10-05.bak`; raw script output in `citability-2026-10-05-raw.txt`.
- Still waiting for your OK because the run's rules don't cover them: the homepage "Dispatched in" line (1), WebSite schema (17), taking /thank-you/ out of the sitemap (18), the retired products' InStock (20; availability is your field) and a schema date for Shipping & Returns (43).

## Critical (3) / High (4) / Medium (13) / Low (24)
Script totals on today's committed build: 278 findings (High 2, Medium 105, Low 164, Info 7), up from 269 in yesterday morning's run. All 9 extra findings are side effects of the 4 Oct clean-up (shorter product descriptions, products left with 1 FAQ). With today's uncommitted blog draft included it's 280 (no cover image; og:image size). The script's 2 Highs are its own live-fetch failures caused by the domain hold, and its 42 "image missing alt" Mediums are the known false alarm (all 173 empty alts on the site sit inside labelled gallery buttons or hidden duplicate slider tracks; re-checked today). The groups below are the real issues.

### Critical
- **ecohappy.in is unreachable (registry serverHold, day 9).** RDAP 09:15 UTC unchanged since 27 Sep; NXDOMAIN at dns.google and cloudflare-dns. The site comes back as soon as the hold lifts (Netlify is already set up). Fix: Escalation 1. Sprint: 3F/3G
- **Checkout returns "Payments are not configured yet"** on all 38 Buy-now product pages (site monitor's Critical, re-verified with a no-side-effect probe). Fix: Escalation 2. Sprint: 3F
- **The published contact email can't receive mail (no MX).** `src/data/site.json` (`email`), the footer on every page, `pages/faq.md:66`, `pages/shipping-and-returns.md:39`, `pages/contact.md:32,36`, `products/pawfect-pet-desk-calendar-2026.md:101`. Fix: Escalation 3; meanwhile proposals 14, 15 and 21d. Sprint: 3E

### High
- **Every crawler fails at ecohappy.in.** At the Netlify origin, GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, bingbot, Googlebot and Applebot all get 200 for /faq/, and robots.txt allows everyone; at ecohappy.in the name doesn't resolve. Clears with Critical 1. Sprint: 3F
- **Vague green claims the 4 Oct clean-up missed (CCPA 2024 / ASCI 2024).** Far fewer than yesterday; these are the ones left on live pages:
  - **New:** the Zero Waste Day post's FAQ (also in its FAQ schema, so answer engines read it as Eco Happy's official answer) says the plantable and upcycled lines "are designed to leave no waste behind after use" (`guides/international-zero-waste-day.md:38-39`). That's an absolute claim, and your own packaging line ("plastic only when it can't be avoided") contradicts it. Proposal 53.
  - **New:** the Christmas post: "Choose zero-waste alternatives that reduce your ecological footprint ... help eliminate single-use plastics" and "Lets make this planet a better place" (`guides/5-personalized-gifting-ideas-for-this-christmas.md:66,82`). Proposal 51.
  - **New:** the kites page ends "Let the joy of Sankranti soar high while being kind to our planet!" (`products/plantable-kites-set-of-10.md:96`); the patchwork fabric says it uses "pre-consumed materials that would otherwise end up in landfills" and twice calls itself "eco-conscious" (`products/upcycled-patchwork-fabric.md:89,95,99`); the tea infuser is "the ultimate tool for a plastic-free kitchen" (`products/reusable-tea-infuser.md:71`). Proposal 54.
  - **From this morning's site monitor (verified):** Sunshine Planner 2026 "Crafted with zero-tree technology ... without the environmental cost" (`products/sunshine-planner-2026.md:93`); Furbaby box "a gift that gives back ... selected for its ... environmental impact" and "reducing waste one play-session at a time" (`products/furbaby-premium-gift-box.md:69,71`); the Shop and All-products intros "42 eco-friendly products, made by hand in our Pune workshop" (`src/pages/shop/index.astro:18`, `src/pages/shop/all-products/index.astro:14`). Proposal 54.
  - Still open: the hotel post's "genuinely lower-impact than what it replaces" (proposal 45).

  Fix: proposals 45, 51, 53 and 54 need no new facts except the Sunshine Planner's paper type and which shop items are bought in. Sprint: 2A-2C / 3A
- **The Pawfect calendar still says it ships from stock.** It's printed with the buyer's own dog photos ("Once you've placed your order we will reach out to you for pictures"), yet line 105 says "It ships from stock, with dispatch usually within 3 working days". Since 4 Oct, Shipping & Returns says customised orders are made to order, so this is now the only page that contradicts the stock wording. Fix: proposal 21(c) with your print time. Sprint: 2A-2C
- **Retired product pages' Product schema says InStock** (4 pages, all noindex and out of the sitemap, so exposure is low). Fix: proposal 20. Sprint: 2E

### Medium
Unchanged in substance (detail in `citability-2026-10-04.md`):
1. The homepage hero still reads "Dispatched in" with nothing after it, and its "Shipping & returns" link has no address (proposal 1; `src/pages/index.astro:93,95` read `site.shipping.dispatchDays` and `policySource`, which don't exist).
2. No Privacy Policy page (Escalation 6).
3. The Contact page's Wix leftovers (proposal 14).
4. What the pencils are made from: /faq/ says "a seed capsule at one end instead of graphite lead" (`pages/faq.md:30`, proposal 33) while the hero product says "graphite core"; the 2 customised seed-pencil, 2 newspaper-pencil and 2 seed-pen pages give the whole material as "100% Recycled Newspaper" (proposal 48, line numbers below); today's blog draft repeats it (proposal 56).
5. 17 product meta descriptions are cut off mid-word (proposal 34; was 23): the 5 seed rakhis and the Festive Kit, both seed-pen sets, both customised seed-pencil sets, Seed Paper A4, Seed Balls, Plantable Flags, Plantable Coasters, the Plant Me Diary, the Checkerboard Planner and the Tea Infuser.
6. "Hand-made in Pune" on items that may be bought in (proposal 36): the Cutlery Kit, Tea Infuser, Bamboo Toothbrush and Scrub Pads answers, the shop intros, the FAQ's "We manufacture what we sell" and llms.txt. **Extended today (site monitor, verified):** the Furbaby box's page says "plantable-paper items" and "It carries a seed component (Pumpkin)" (`products/furbaby-premium-gift-box.md:38,73,82`, specs `seeds: Pumpkin`), but its contents list (bow tie, leash, chew toy, keychain, carrot-and-pumpkin treats) has nothing plantable. Proposal 57 (owner fact).
7. Unanswered and partly answered buyer questions (7 unanswered, 10 partial; see Question coverage). /gifting/corporate/ has no question-and-answer text 34 days before Diwali, the Diwali gifts guide is overdue, and the Children's Day guide is 2 days past its publish-by date.
8. The 2026-edition calendars, planners and hamper are still In Stock in October (owner decision).
9. Thin or under-sourced posts: 8 under 400 words; 9 under 1 number or named source per 100 words; 5 linked posts without a cover photo (plus today's draft); 1 stock cover.
10. 15 product descriptions are now under 150 words (was 4), mostly because unproven lines came out on 4 Oct (Bamboo Toothbrush 84 words, Upcycled Bedsheet 112, Cutlery Kit and DIY Keychain Kit 115). And proposal 12 was only partly applied: 10 descriptions still end with the orphan "Yes, plant the seed-bearing part in soil..." paragraph (desk-calendar-2026, plantable flags, seed balls, the 5 seed rakhis, the Festive Kit, Sunshine Hamper 2026).
11. Photography: 8 live products have fewer than 3 photos and 8 have a photo under Google Shopping's 800 px.
12. Choices checkout can't take: laptop-sleeve size, Festive Kit rakhi and message, Pawfect pet name (proposal 47).

New today:
13. **A long guide states catalogue facts that are wrong.** `guides/what-are-sustainable-gifts-why-they-matter-more-than-ever.md:70` says the seed rakhis include "marigold" (no marigold rakhi is sold; the five are sunflower, lady finger, pumpkin, spinach and bittergourd, and the evil-eye band), "For Diwali specifically, we make plantable tricolour flags" (the flags are a Republic Day and Independence Day product), and "Our newspaper pencils and seed pencils are ... plantable at the end of their life" (only the seed pencils are). An engine asked about Eco Happy's Diwali range could repeat all three. Proposal 55. Sprint: 3A

### Low
Unchanged: retired category names in 29 live product descriptions (41); product names "Eco happy kites- set of 10", the coasters and seed paper (42); shipping wording that puts exactly Rs 1,000 in both tiers (44); 35 of the 42 live product answers outside 40-60 words; 14 live products with 1 FAQ and 1 with 2; no WebSite schema (17); /thank-you/ in the sitemap (18); og:image width/height missing sitewide (deferred on purpose); no IndexNow key and no sitemap `lastmod`; Shipping & Returns shows "Last updated: 4 October 2026" but carries no schema date (43); the placeholder SKU '100' on the recycled-paper notebooks (19); "Three quick calculators" when there are four, plus em dashes and " -- " (28); copy glitches (40); headings jumping from h1 to h3 on 10 pages; the unverified partner "KNAG"; two old posts live but unlinked (16); repo hygiene (30); the founder schema lists 2 of 5 press pieces; the plastic-rules post's "That window closes this month" (49, now `...plastic-rules...md:39`); the "do seed pencils actually grow?" link that goes to the blog index (50, now `customised-seed-pencils-100-bulk.md:102`); the textile post names its source but doesn't link it (29; also flagged by the site monitor).

New today:
- **The Lady Finger rakhi's own page disagrees about its seed.** The spec table and the description say the seed is "Tulsi" only (`products/seed-rakhi-lady-finger.md:44-45,93`), while the same page's body says "Ladies finger seed and Tulsi seed" (line 91). Proposal 52. Sprint: 2A-2C
- **Christmas post mechanics:** the "cutlery" link opens the Travel Kit instead of the Cutlery Kit (line 66), the children's "seed-embedded stationery" link goes to the corporate gifting page (line 62), "able to,you" (line 80) and a stray " -" after all six headings. "Planting trees through seed balls" (line 68) assumes tree seeds, but no page says what the seed balls hold. Proposal 51. Sprint: 3A
- **Zero Waste Day post:** "March 30th, was the first official..." has no year (UNEP: first observed on 30 March 2023, under UN General Assembly resolution 77/161); FAQ 1 and FAQ 5 say the same thing, both with the garbled "reuse loss". Proposal 53. Sprint: 3A

### Info
- **Netlify now adds a promotional HTML comment** ("This site is hosted on Netlify. Anyone can build and deploy a site like this one for free ...") to 73 of the 77 pages it serves. Visitors don't see it; some crawlers that read raw HTML might. It started around late September (a Netlify forum thread from 24 Sep has no staff answer yet). No action needed; ask Netlify support if you want it off.
- No impact number without a ledger row was found anywhere today (the bedsheet and cloth-bag numbers are gone and live).

## Fact consistency (canonical fact → pages that agree / contradict / missing)
Re-checked today against a fresh build of local `main` (= the live origin) plus the Product schema on all 46 product pages. Rows marked (5 Oct) changed.

| Canonical fact (source) | Agree | Contradict | Missing / owner fact |
|---|---|---|---|
| Shipping Rs 100 up to Rs 1,000 · Rs 150 up to Rs 1,500 · free above (site.json + S&R) | FAQ; 38 buy-now pages; schema shippingDetails 46/46; llms.txt; checkout + invoice code | none (S&R, FAQ and llms.txt put exactly Rs 1,000 in both tiers; checkout charges Rs 100: proposal 44) | homepage, Corporate Gifting; the 4 bulk pages (quoted on WhatsApp) |
| Delivery 5-7 business days in India (site.json + S&R) | FAQ; 38 buy-now pages; schema transitTime 5-7; llms.txt | none | none |
| Dispatch 2-3 working days, "can vary depending on product availability" (S&R) (5 Oct) | FAQ; schema handlingTime 2-3 (7 for the toran); product pages "usually within 3 working days"; llms.txt (with the caveat since `ec70dbf`) | Pawfect: custom print but "within 3 working days" (see stock row) | homepage hero "Dispatched in" is empty (proposal 1) |
| Paddy Toran ships within 7 days (owner, 4 Oct) (5 Oct) | toran page; schema handlingTime 7 | none | none |
| Stock: some products ship from stock; bulk and customised orders are made to order (S&R, 4 Oct) (5 Oct) | 38 InStock pages "ships from stock"; 4 bulk SKUs MadeToOrder; the what-are-sustainable-gifts post; llms.txt (since `ec70dbf`) | **Pawfect calendar** (printed with your dog's photos) "ships from stock" (21c) | Pawfect print time (owner) |
| Returns: none; defects via support; missing items with a photo within 12 h (S&R) (5 Oct) | FAQ; **Terms section 5 (since 4 Oct)**; llms.txt; schema MerchantReturnNotPermitted | none | no heading phrased as the damaged/missing question |
| International: priced by destination and weight, confirm on WhatsApp (FAQ) | Customisation; llms.txt | none | S&R doesn't mention international |
| Payment: Razorpay cards, UPI, net banking (FAQ) | Terms; llms.txt | checkout errors until the keys are added | COD (owner) |
| Bulk minimum: depends on product; 50- and 100-unit sets (FAQ) | product pages; kites "Minimum order: 10 units" (= the set of 10) | none | Corporate Gifting page |
| Custom lead time: about 3 days after WhatsApp confirmation (bulk pages) | guides | (5 Oct) today's blog draft says /gifting/corporate/ "has the bulk pricing and lead times"; it shows prices but no lead times (56) | 500+ runs and sample time (owner) |
| GST invoice on request, GSTIN 27BSBPK1519C1Z8 | product pages; footer; llms.txt | none | no FAQ question (15) |
| Contact: one WhatsApp number; email hi@ecohappy.in | every wa.me link uses 919422062333; no raw phone digits in visible text | none | the email has no MX (Critical) |
| Packaging: "We pack orders in paper and use plastic only when it can't be avoided" (homepage + About, owner 4 Oct) (5 Oct) | the blog's "kraft paper and minimal plastic"; the plastic-rules post; llms.txt (since `ec70dbf`); today's blog draft | none (the "plastic-free packaging" claims are gone) | exact materials (owner) |
| Who makes the products: "made in Pune by the women-led team" (site.json, llms.txt) | pencils, diaries, seed paper, bags; the toran's two makers (owner OK) | "hand-made by Eco Happy's women-led team in Pune" on steel cutlery and infuser, toothbrush, scrub pads; shop intros; FAQ "We manufacture what we sell" | which items are bought in (36) |
| Seed pencil construction: newspaper body, graphite core, seed capsule (`seed-pencils-set-of-4-boxes.md:48`) | that page | /faq/ "instead of graphite lead" (33); 6 pencil/pen pages "100% Recycled Newspaper" (48); today's blog draft FAQ (56) | plain pencils' core; pen refill (owner) |
| Plantable or not (5 Oct) | Paddy Toran, Upcycled Diary, Travel Kit (fixed 4 Oct, live) | Furbaby "plantable-paper items" + "seed component (Pumpkin)" with nothing plantable listed (57); what-are-sustainable-gifts implies plain newspaper pencils are plantable (55) | Furbaby contents (owner) |
| Seed rakhi range (5 Oct, new row) | the 5 rakhi pages (sunflower; lady finger; pumpkin; spinach and bittergourd; evil eye with spinach and tulsi) | what-are-sustainable-gifts lists "marigold" (55); Lady Finger's spec says Tulsi only (52) | Festive Kit contents (owner) |
| Product categories (site.json) | `categoryName` on all 46 products; breadcrumbs | 29 descriptions name a category retired on 17 Sep (41) | none |
| Availability | 38 live InStock + 4 MadeToOrder | 4 retired pages' schema InStock (20); 5 "2026" products In Stock in October | 2027 editions (owner) |
| Brand: Eco Happy (legal name Araatrika; also Happy Pencils) | schema, footer, llms.txt; "Happy Pencils" visible only in quoted Google reviews | kites product name "Eco happy kites- set of 10" (42) | GBP and WhatsApp still "Happy Pencils" |
| India's 2026 plastic rules (as in the plastic-rules post) | notification 31 Mar 2026 and recycled-content targets (verified 4 Oct) | "That window closes this month" (window ended 30 Sep); auditor-only wording (49) | whether CPCB has published its verification guidelines |

## Question coverage (36 questions: 17 answered · 10 partial · 2 contradicted · 7 unanswered)
The question → URL map in `growth/question-bank.md` was re-mapped today; no question was added. Yesterday: 14 answered live + 2 only in the unpushed build, 8 partial, 5 contradicted, 7 unanswered.
- **Moved to answered (live since your push):** the return and refund policy (Terms now agrees); India's textile recycling rate and "are the cloth gift bags really upcycled?" (the textile post is live, the "tons of fabric" claim is gone). The Christmas answer no longer needs its dead-link caveat.
- **No longer contradicted, still partial:** damaged or missing items (every page now says 12 hours, but no question heading); "are your products really plastic-free?" (homepage and About give the honest packaging line, the product FAQs are gone, no page answers it under the question). Today's blog draft has a FAQ, "Is Eco Happy's own packaging plastic-free?", that answers it honestly in its first sentence; it counts once that post is committed and pushed.
- **Contradicted (2):** in stock or made to order (now just the Pawfect page; the site monitor counts this one as answered, this audit doesn't because of that page); what the pencils are made from.
- **Unanswered (7):** cash on delivery; seed shelf life; eco-friendly Diwali gifts for employees; the last date to order Diwali logo gifts; sustainable wedding return gifts; plastic-free Children's Day gifts (2 days past its publish-by date); 2027 calendars, planners and hampers.
- **Partial (10):** damaged/missing items; GST invoice; how to plant a seed pencil; what seed paper is made of; really plastic-free?; custom-order lead time; samples before bulk orders; kids' birthday return gifts (35-word post); how to plant a seed rakhi; choosing seeds for a bulk order.

Answer-block check on /faq/: all 13 answers sit under a heading phrased as the question and answer it in the first sentence or two; 10 are outside the 40-60 word target (the shortest, "How do I pay?", is 11 words). /gifting/corporate/ and /gifting/seasonal/ still have no question headings, which is the biggest gap for October buyers.

## Citability scorecard — products
From the script on today's build ("Green" counts the script's own vague-claim test, which misses claims like "kind to our planet"; see High). Changed since 4 Oct: descriptions and FAQ counts dropped on the products cleaned up on 4 Oct; the Paddy Toran, Travel Kit and Upcycled Diary answers were rewritten (now 53, 46 and 49 words).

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
| furbaby-premium-gift-box | 16w | 173 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close (vague claims; plantable? 54, 57) |
| grow-me-kit | 40w | 203 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | 0 | ready |
| mandala-book | 33w | 139 | 2 | 2/2 | ✗ | 3 | ✓ | T/D | 0 | close |
| mandala-books-set-with-colour-pencils (retired) | 18w | 156 | 2 | 2/2 | ✗ | 1 | ✓ | T/D | 0 | close |
| multicolour-laptop-sleeve | 22w | 171 | 2 | 2/2 | ✓ | 2 | ✓ | T/D | 0 | close |
| newspaper-pencil-box-set-of-2 | 21w | 164 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | ready |
| newspaper-pencils-100-bulk | 21w | 130 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close |
| paddy-toran | 53w | 175 | 2 | 2/2 | ✓ | 5 | ✓ | T/D | 0 | close |
| pawfect-pet-desk-calendar-2026 | 37w | 186 | 3 | 3/3 | ✓ | 4 | ✓ | T/D | 0 | close (ships from stock? 21c) |
| plant-me-diary-a5 | 37w | 145 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | close |
| plantable-coasters-30-units | 36w | 174 | 3 | 3/3 | ✓ | 3 | ✓ | T/D | 0 | ready |
| plantable-kites-set-of-10 | 38w | 163 | 2 | 2/2 | ✓ | 3 | ✓ | T/D | 0 | close ("kind to our planet", 54) |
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
| seed-rakhi-lady-finger | 36w | 154 | 3 | 3/3 | ✗ | 3 | ✓ | T/D | 0 | close (seed spec, 52) |
| seed-rakhi-pumpkin | 35w | 149 | 3 | 3/3 | ✗ | 3 | ✓ | T/D | 0 | close |
| seed-rakhi-spinach-and-bittergourd | 36w | 152 | 3 | 3/3 | ✗ | 3 | ✓ | T/D | 0 | ready |
| seed-rakhi-sunflower | 35w | 149 | 2 | 2/2 | ✓ | 3 | ✓ | T/D | 0 | close |
| sunshine-hamper-2026 | 35w | 163 | 3 | 3/3 | ✓ | 3 | ✓ | T/D | 0 | ready |
| sunshine-planner-2026 | 35w | 177 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | close ("zero-tree technology", 54) |
| travel-kit | 46w | 129 | 5 | 5/5 | ✓ | 4 | ✓ | T/D | 0 | close |
| upcycled-bedsheet | 24w | 112 | 4 | 4/4 | ✓ | 1 | ✓ | T/D | 0 | close |
| upcycled-cloth-bags-set-of-10 | 37w | 168 | 1 | 1/1 | ✓ | 1 | ✓ | T/D | 0 | close |
| upcycled-cloth-bags-set-of-5 | 37w | 168 | 1 | 1/1 | ✓ | 1 | ✓ | T/D | 0 | close |
| upcycled-diary-a5 | 49w | 126 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | 0 | close |
| upcycled-patchwork-fabric | 15w | 275 | 5 | 5/5 | ✓ | 1 | ✓ | T/D | 0 | close ("eco-conscious", landfill line, 54) |

## Citability scorecard — guides
| Guide | Answer block | Words | Stats/100w | Desc | Cover | Verdict |
|---|---|---|---|---|---|---|
| 5-personalized-gifting-ideas-for-this-christmas | ✓ | 455 | 0.4 | 138 | ✓ | close (refresh by 13 Nov; donation line gone; proposal 51) |
| 7-best-ways-to-stay-motivated-as-a-small-business-owner | n/a | 648 | n/a | n/a | n/a | marked "redirect" but live and unlinked (16) |
| embracing-sustainability-top-eco-friendly-corporate-gifting-trends-for-2025 | ✓ | 342 | 0.0 | 123 | — | needs work |
| how-small-businesses-can-reduce-their-carbon-footprint | ✓ | 359 | 0.0 | 130 | ✓ | close |
| international-zero-waste-day | ✓ | 230 | 0.4 | 122 | ✓ | needs work ("leave no waste behind" FAQ, undated opener: 53) |
| plantable-kites-soaring-high | ✓ | 111 | 0.9 | 137 | ✓ | close |
| positive-environmental-news-of-2025 | n/a | 346 | n/a | n/a | ✓ | marked "redirect" but live and unlinked (16) |
| sustainable-stationery-for-luxury-resorts-across-the-globe | ✓ | 118 | 0.0 | 133 | — | needs work (45) |
| the-70-percent-textile-recovery-number-behind-your-gift-bag (live since 4 Oct) | ✓ | 783 | 3.1 | 151 | — | close (link the source, add a cover: 29) |
| the-truth-about-sustainable-products-what-s-real-vs-greenwashing | ✓ | 302 | 1.0 | 139 | ✓ | close (merge candidate) |
| understanding-sustainable-labels-materials-and-marketing-claims-as-a-consumer | ✓ | 287 | 0.0 | 125 | ✓ | close (merge candidate) |
| what-are-sustainable-gifts-why-they-matter-more-than-ever | ✓ | 736 | 0.3 | 129 | — | close (catalogue errors: 55) |
| what-indias-2026-plastic-rules-mean-for-corporate-gifting | ✓ | 740 | 3.5 | 145 | — | close (49) |
| zero-waste-birthday-gifts | ✓ | 35 | 0.0 | 140 | stock | close (expand for Children's Day) |
| can-you-trust-the-recycled-claim-on-your-diwali-gift (draft, not committed) | ✓* | 625 | 2.7 | 149 | — | close (56) |

\* The script's heuristic passes it, but the opening doesn't answer the title question directly (proposal 56). All committed posts carry Article + BreadcrumbList + FAQPage schema with both dates and an author linked by sameAs.

## Redirect coverage (45/45 products · 12/12 guides · 13/13 pages · 0 chains · 0 dead targets)
From the script. The site monitor also tested all 92 `_redirects` lines at the origin today: every path rule reaches a working page in one hop; the two happypencils.in rules wait for that domain's DNS to move (it's still on Wix). This run found 0 broken internal links and 0 missing #anchors across all built pages. No working file or customer data is reachable online (site monitor, 16 private paths, all 404).

## Proposed edits waiting for your OK (exact before → after)
Reply with the numbers you approve. Items marked [fill in] or [confirm] need a fact from you first. Claude applies everything approved in one batched commit, and you then push once.

**Still open from earlier reports** (exact text in `citability-2026-09-28.md` for 1-19, `-10-01.md` for 20-38, `-10-02.md` for 21g and 39-43, `-10-03.md` for 44-46, `-10-04.md` for 47-50): 1, 12 (the 10 descriptions listed in Medium 10), 14-20, 21b-f, 23 (paper type), 28-30, 33, 34, 36 (tea infuser, cutlery, scrub pads, shop intros, FAQ, llms.txt), 38, 40-45, 47, 48 (except the landfill line, done), 49, 50. Line numbers that moved on 4 Oct: proposal 48 is now `customised-seed-pencils-50.md:55,101,111`, `customised-seed-pencils-100-bulk.md:52,96,104`, `newspaper-pencil-box-set-of-2.md:40,42,44,74,88`, `newspaper-pencils-100-bulk.md:41,43,45,75,82`, `seed-pens-set-of-10.md:47,87,92`, `seed-pens-100-bulk.md:44,87,91`; proposal 49 is line 39 (and FAQ line 23); proposal 50 is line 102.

**No-new-facts batch to approve first: 1, 12, 14, 17, 18, 28, 33, 40-42, 44, 45, 49, 50, 51 (all but the seed-ball line), 52, 53, 54 (all but the Sunshine Planner line and the shop intros), 55.** Together these clear the rest of the vague-claims High, the wrong catalogue facts in two posts, the empty "Dispatched in" line, the FAQ's pencil mistake and most of the copy problems.

**New today:**

51. **Christmas post** (`guides/5-personalized-gifting-ideas-for-this-christmas.md`), before the 13 Nov refresh.
    - Line 66. Before: "Choose zero-waste alternatives that reduce your ecological footprint, reusable[tea infusers](/shop/reusable-tea-infuser/)**,** coconut [scrub pads](/shop/scrub-pads-set-of-4/), and our reusable [cutlery](/shop/travel-kit/) or [travel kits](/shop/travel-kit/) help eliminate single-use plastics." After: "Choose reusable swaps for everyday disposables: a stainless-steel [tea infuser](/shop/reusable-tea-infuser/) instead of tea bags, coconut-fibre [scrub pads](/shop/scrub-pads-set-of-4/), and a steel [cutlery kit](/shop/cutlery-kit/) or [travel kit](/shop/travel-kit/) instead of disposable spoons and straws."
    - Line 62. Before: "Inspire sustainability in children by gifting eco-friendly items such as our[seed-embedded stationery](/gifting/corporate/) made from recycled newspaper." After: "Inspire children to grow something by gifting our [seed pencils](/shop/seed-pencils-set-of-4-boxes/), rolled from recycled newspaper with a seed capsule at the end."
    - Line 68. Before: "Planting trees through seed balls is another meaningful contribution." After: "Our [seed balls](/shop/seed-balls-set-of-10/) hold [species] seeds: toss them onto bare soil before the rains." [fill in species], or delete the line.
    - Line 80: "able to,you" → "able to, you". Line 82. Before: "Lets make this planet a better place one step at a time until then a very Merry Christmas from our team to you and your loved ones!" After: "A very Merry Christmas from our team to you and your loved ones!"
    - Lines 52, 54, 60, 64, 72 and 76: remove the trailing " **-**" from each heading. Then set `dateModified` to the day it ships.
52. **Lady Finger Seed Rakhi** (`products/seed-rakhi-lady-finger.md`). Uses the page's own "Ladies finger seed and Tulsi seed" [confirm].
    - Lines 44-45 (specs). Before: `seeds: [Tulsi]`. After: `seeds: [Lady finger (okra), Tulsi]`.
    - Line 93. Before: "It carries a seed component (Tulsi), so the plantable part can be grown after use." After: "It carries lady finger (okra) and tulsi seeds, so the plantable part can be grown after use."
53. **Zero Waste Day post** (`guides/international-zero-waste-day.md`).
    - Lines 37-39 (FAQ). Before: "We highlight our plantable and upcycled product lines, which are designed to leave no waste behind after use." After: "We highlight the products you plant instead of throwing away, such as seed pencils and seed paper, and the ones made from waste newspaper and upcycled fabric."
    - Line 49. Before: "March 30th, was the first official "International Day of Zero Waste", jointly facilitated by UNEP and UN-Habitat." After: "The International Day of Zero Waste falls on 30 March. The UN General Assembly declared it in resolution 77/161, and the first one was marked on 30 March 2023, jointly facilitated by UNEP and UN-Habitat." Source: UNEP, https://www.unep.org/zerowasteday/about/history
    - Lines 34-36: delete FAQ 1 (it repeats FAQ 5). Lines 44-45 (FAQ 5). Before: "No. It means designing out waste and reuse loss as much as realistically possible, not literally zero, which is close to impossible for most businesses." After: "No. It means designing waste out as far as realistically possible, not producing literally none, which is close to impossible for most businesses."
    - Then set `dateModified` to the day it ships (the next refresh is due by 16 Feb 2027 for Zero Waste Day).
54. **Leftover vague claims on product and shop pages.**
    - Kites, `products/plantable-kites-set-of-10.md:96`: delete "Let the joy of Sankranti soar high while being kind to our planet! 🌏🪁 #EcoCelebration #SankrantiSpecial" (the list above it already says "use me, grow me").
    - Patchwork fabric, `products/upcycled-patchwork-fabric.md`: line 89, delete "A stylish solution for conscious individuals who value both the environment and aesthetic appeal. This fabric is crafted using pre-consumed materials that would otherwise end up in landfills." (line 97 already gives the checkable source: offcuts from your own production floor); line 95, "For home decorators seeking an eco-conscious touch, our upcycled patchwork fabric can transform any space." → "For home decorators, our upcycled patchwork fabric can transform any space."; line 99, delete "Embrace the uniqueness, embrace the eco-consciousness, and embrace the beauty of our upcycled patchwork fabric."
    - Tea infuser, `products/reusable-tea-infuser.md:71`. Before: "A reusable steel tea infuser, no disposable tea bags needed. Our tea infuser is the ultimate tool for a plastic-free kitchen." After: "A reusable stainless-steel tea infuser, so you don't need disposable tea bags."
    - Furbaby box, `products/furbaby-premium-gift-box.md`: line 69. Before: "Upgrade your pet's lifestyle with a gift that gives back. Every item in the Happy Furbaby Box is selected for its high quality, safety, and environmental impact." After: "A gift box for a pet lover: an upcycled-fabric bow tie, a recycled-cotton leash, a cotton carrot chew toy, a Happy Pooch keychain and vegan carrot-and-pumpkin treats." Line 71. Before: "- Upcycled Comfort: Includes handcrafted items made from reclaimed textiles, reducing waste one play-session at a time." After: "- Reclaimed fabric: the bow tie is made from upcycled fabric and the leash from recycled cotton."
    - Sunshine Planner, `products/sunshine-planner-2026.md:93`. Before: "Why choose between organization and the environment? Our Sunshine Planner allows you to do both. Crafted with zero-tree technology, this planner uses upcycled materials to give you a premium writing experience without the environmental cost." After: "150 pages of [agri-waste type] paper, with a cover embedded with Tulsi seeds that you can plant when the year is over." [fill in]
    - Shop intros, `src/pages/shop/index.astro:18` and `src/pages/shop/all-products/index.astro:14`. Before: "{N} eco-friendly products, made by hand in our Pune workshop" After: "{N} products, most of them made by hand in our Pune workshop" [confirm, with proposal 36].
55. **What-are-sustainable-gifts post** (`guides/what-are-sustainable-gifts-why-they-matter-more-than-ever.md:70`). Catalogue facts only. Before: "Our newspaper pencils and seed pencils are the ones people come back for, plantable at the end of their life, no plastic casing. The [seed pencils set of 4 boxes](/shop/seed-pencils-set-of-4-boxes/) is one of our most-gifted individual items. For festivals, our seed rakhis (sunflower, marigold, tulsi, and a few other varieties) replace the usual synthetic-thread rakhi with one that can be planted after Raksha Bandhan. For Diwali specifically, we make plantable tricolour flags and toran made from paddy stalks, which is a genuinely unusual material choice worth asking about if you're curious how it's made." After: "Our seed pencils are the ones people come back for: rolled from newspaper with no plastic casing, and plantable once they're too short to write with. The [seed pencils set of 4 boxes](/shop/seed-pencils-set-of-4-boxes/) is one of our most-gifted individual items. For Raksha Bandhan, our seed rakhis (sunflower, lady finger, pumpkin, spinach and bittergourd, and an evil-eye band with spinach and tulsi) replace the usual synthetic-thread rakhi with one that can be planted afterwards. For Diwali, we make a [toran woven from dried paddy stalks](/shop/paddy-toran/), a genuinely unusual material worth asking about; for Republic Day and Independence Day, [plantable tricolour flags](/shop/plantable-tricolour-flags-pack-of-30/)." Then set `dateModified`.
56. **Today's weekly blog draft**, `guides/can-you-trust-the-recycled-claim-on-your-diwali-gift.md` (as written at 09:29 UTC; for the blog run or the next batch). Its figures check out: the 17 million tonnes, Rs 2,500 crore, 41,544 registrants, 28 June portal restriction, Rs 4,000-6,000 and Rs 1,500 a tonne are all in Sunita Narain's Down To Earth column (1 Sep 2026), and the 25% vs 16% festive growth and "strongest H1 in four years" are in The Week's Redseer report (18 Sep 2026). Before it ships:
    - Link both sources: https://www.downtoearth.org.in/waste/plastic-regime-needs-transparency and https://www.theweek.in/news/biz-tech/2026/09/18/india-festive-online-retail-growth.html
    - "a 2024 analysis by her own CSE colleagues of Agra's drains" → "an audit by her CSE colleagues of Agra's drains" (the column gives no year).
    - "That means more parcels moving through courier networks this month than in any festive season on record" → "That means more parcels than usual moving through courier networks this month" (the source projects the strongest festive season in five years, not on record).
    - FAQ question "Did last month's plastic rules update fix this problem?" → "Did the 2026 plastic rules amendment fix this problem?" (it was notified on 31 March 2026; read alone, "last month's" is wrong).
    - FAQ answer, before: "The pencils themselves, including our bulk seed pencils and newspaper pencils, are made from 100% recycled newspaper with no plastic in the product at all." After: "The pencils themselves are rolled from 100% recycled newspaper around a graphite core, with no plastic casing." [confirm the plain pencils' core, as in 48]
    - "Our [corporate gifting page](/gifting/corporate/) has the bulk pricing and lead times." → "Our [corporate gifting page](/gifting/corporate/) lists the bulk sets and prices; WhatsApp us for lead times on larger runs." (that page shows no lead times)
    - Open with a direct answer (55 words): "Not easily, this Diwali. India's plastic recycling figures are mostly self-reported by the producers and brands behind the packaging, and since 28 June 2026 the government portal holding them has been open only to "a closed group of users" (Sunita Narain, Down To Earth). So ask what the packaging is made of instead." Add a cover photo.
57. **Furbaby box: plantable or not?** [fill in] If nothing in the box is plantable: `seoDescription` (lines 38-39) → "A gift box for pet lovers: an upcycled-fabric bow tie, a recycled-cotton leash, a cotton chew toy, a keychain and vegan treats, packed in Pune." (143 characters); line 73, "upcycled-fabric and plantable-paper items" → "upcycled-fabric and recycled-cotton items"; line 82, delete "It carries a seed component (Pumpkin), so the plantable part can be grown after use."; remove `seeds: Pumpkin` from the specs. If something is plantable, name it and keep the planting line.
21(c) **Pawfect calendar, updated for the new stock wording.** `products/pawfect-pet-desk-calendar-2026.md:105`. Before: "It ships from stock, with dispatch usually within 3 working days." After: "It's made to order: once you've ordered, send us your dog's name and two photos on WhatsApp, and we dispatch it within [N] working days of receiving them." [fill in N]

## Content-queue additions (written to growth/content-queue.md)
- **Seasonal table refreshed (today 5 Oct, 6-week horizon to 16 Nov):** Diwali (8 Nov, 34 days) still OVERDUE and blocked on owner facts; Children's Day now 2 days past its publish-by date (needs no owner facts; the next weekly blog run, Mon 12 Oct, could take it if you ask); Christmas refresh by 13 Nov (39 days, proposal 51 first); wedding guide by 31 Oct (26 days); 2027 editions (owner decision); Sankranti and Republic Day rows now point at proposals 54 and 55.
- **New 5 Oct section:** the Pawfect stock line, the Zero Waste Day FAQ, the kites and patchwork lines, the what-are-sustainable-gifts catalogue errors, the Lady Finger seed spec, the 10 orphan FAQ paragraphs, and the notes on today's blog draft.
- **Today's weekly blog run** was writing "Can You Trust the 'Recycled' Claim on Your Diwali Gift?" (`src/content/guides/can-you-trust-the-recycled-claim-on-your-diwali-gift.md`, created 09:29 UTC, 625 words, 2.7 sourced figures per 100 words, 5 FAQs) and had not committed it or logged it in the content queue when this report was written. If it commits, push it with `ec70dbf`. It covers a Diwali angle but not the "what to give employees" question, so the Diwali gifts guide is still needed.
- No weekly competitor scan today (Sundays only; the last one was 4 Oct).

## Changes since the last report (4 Oct)
- **Push: done.** You pushed at 13:25 UTC (18:55 IST) on 4 Oct; GitHub `main` became `57395e6` and Netlify deployed it. Live, local and GitHub matched at the start of this run; now 1 commit (`ec70dbf`) is waiting.
- **Fixed and now live** (from the 4 Oct chat session's commits `1a9d1a5` and `57395e6`): the Critical impact numbers (bedsheet water, cloth bags' "tons of fabric"); the High "three products called plantable" (Paddy Toran, Upcycled Diary, Travel Kit); the High Pawfect donation and dead charity link; the High refund contradiction (Terms now matches); the High Paddy Toran dispatch and maker lines (your decisions); the "plastic-free packaging" claims and the 40-product "Is it really plastic-free?" FAQ; the Terms typo and old-domain contact line. Cut-off meta descriptions went from 23 to 17.
- **Narrowed:** "made to order vs ships from stock" went from 35 contradicting pages to 1 (the Pawfect calendar).
- **Unchanged:** the domain hold (day 9, state still "MP"), the Razorpay keys, the email.
- **Fixed today:** llms.txt (`ec70dbf`).
- **Newly found today (all pre-existing, missed by earlier runs):** the Zero Waste Day "leave no waste behind" FAQ (High), the Christmas post's vague lines and cutlery mislink, the kites, patchwork and tea-infuser lines, the what-are-sustainable-gifts catalogue errors (Medium), the Lady Finger seed spec (Low), and that proposal 12 was only partly applied (10 descriptions). **From this morning's site monitor, verified and folded in:** Sunshine Planner "zero-tree technology", the Furbaby box's claims and its "plantable" question, the shop intros. Its items outside this audit's scope (branded 404 page, favicon.ico, security headers, Search Console and Bing verification, the theme colour, the stale health-check script, the invoice function, sale prices in paise) are in `site-audit-2026-10-05.md`.
- **Question bank:** 14 answered live (+2 unpushed) / 8 partial / 5 contradicted / 7 unanswered → 17 / 10 / 2 / 7.
- **Script totals:** 269 → 278 (High 2, Medium 94 → 105, Low 166 → 164, Info 7): the shorter descriptions and 1-FAQ products left by the 4 Oct clean-up. 280 with today's blog draft.
- **Rules (adds to `os-update-2026-10-01.md`, still unfolded; two searches today):** no amendment to the CCPA 2024 greenwashing guidelines and no new enforcement action turned up (results were the 2024 PIB release and the same 2026 Mondaq explainer as on 1 Oct), so `ECOM_RULES_LAST_VERIFIED` stands. One qualifying data point: AuthorityTech (a PR firm, 21 Mar 2026) cites McKinsey saying brand-owned sites are only 5-10% of the sources AI search references for general queries. That doesn't contradict the OS's 64.7% brand-site share for shopping queries (LLM Pulse), but it supports bet 3: off-site mentions matter more for informational questions. Source: https://authoritytech.io/blog/machine-relations-evidence-earned-media-ai-citations

## What's already strong
- **Pipeline:** push → Netlify deploy works, and the live site is byte-identical to the local build (77/77 pages); the build is clean (81 pages in about 4 seconds); git commits work without leaving locks.
- **Page basics:** every indexable page has a title and description of the right length, a self-referencing canonical, exactly one H1 and complete social-sharing tags.
- **Schema:** 262 valid JSON-LD blocks; Organization + LocalBusiness with the canonical address on every page; Product schema on all 42 live product pages with the visible price, the right shipping tier and handling time (including the toran's 7 days), a no-returns policy and FAQPage; /faq/ FAQPage matching its 13 questions with the visible "Last updated" date; Article + Breadcrumb + FAQ schema with author and both dates on all 14 posts.
- **Policy consistency:** for the first time, shipping charges, dispatch, delivery, returns, the 12-hour missing-item window and the packaging line agree across the FAQ, Shipping & Returns, Terms, product pages, schema and llms.txt.
- **Crawlers:** robots.txt open to every AI crawler; 12 bots get 200 at the origin.
- **Contact points and privacy:** one WhatsApp number everywhere, no raw phone digits, no private files reachable online.
- **Content:** the plastic-rules post (3.5 sourced figures per 100 words) and the textile post (3.1, now live) are the most citable pages on the site, and today's blog draft (2.7) checks out against its two sources.

## Next-action recommendation
1. **Owner, today:** call NIXI and check the "MP" State field in Spaceship (Escalation 1); add the Razorpay keys in Netlify, then push once (`ec70dbf` plus today's blog post if it's committed); decide on mail for hi@ecohappy.in or OK the contact@happypencils.in stopgap. (3F/3G/3E)
2. **Owner, this week:** reply "OK 1, 12, 14, 17, 18, 28, 33, 40-42, 44, 45, 49-55". None of these needs a new fact; together they clear the rest of the vague-claims High, the wrong catalogue facts in two posts, the empty "Dispatched in" line and the FAQ's pencil mistake. Claude applies them in one batched commit; you push once. (2A-2C / 2E / 3A)
3. **Owner, before Diwali:** send the Diwali facts (last logo-order date, 500+ lead time, price bands, COD) so the Diwali gifts guide and a question-and-answer block on /gifting/corporate/ can go up, plus the Pawfect print time (21c), the Furbaby answer (57) and which items are bought in (36). (3A / 2G)

Audit complete. Reply with which report-only items to fix.
