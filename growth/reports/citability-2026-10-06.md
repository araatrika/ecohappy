# Citability Audit — 2026-10-06

## Summary
**Nothing changed on the live site since your 4 Oct push, and the three Criticals are the same:** ecohappy.in is still on registry hold (day 10), checkout still can't take payments, and hi@ecohappy.in still can't receive email. Two commits are now waiting for your push: yesterday's llms.txt update and the weekly blog post "Can You Trust the 'Recycled' Claim on Your Diwali Gift?", which was committed without the fixes proposed yesterday and, checked against its source today, credits a CSE research figure to the CPCB (proposal 56). No mechanical fix was needed today, so this run committed nothing.

Run notes: scheduled for 03:31 UTC, started 06:27 UTC. The Araatrika folder wasn't attached at the start (requested and granted at once), and the Mac's link then kept dropping between about 06:30 and 07:20 UTC, so the builds and checks ran in the cloud sandbox: a read-only clone of GitHub `main` (57395e6) built clean (81 pages), and a local-main equivalent (57395e6 plus ec70dbf's llms.txt and 4a5ba7b's post, both copied from the Mac and checked identical) built clean (82 pages). `tools/ecohappy_citability_audit.py` was copied from the Mac and run on that build (Mode A + B; raw output in `citability-2026-10-06-raw.txt`). **Deploy-freshness probe: passed.** All 77 sitemap pages at the Netlify origin are byte-identical to the 57395e6 build once Netlify's injected comment is stripped, and sitemap, robots.txt and llms.txt match too. Git on the Mac (read-only): local `main` is 2 commits ahead of `origin/main`, working tree clean, no `index.lock` or `HEAD.lock` (only the harmless 19 Sep `objects/maintenance.lock`), and a dry-run push still fails with "could not read Username for 'https://github.com'" (expected: this machine has no GitHub login, so you push); GitHub `main`, read from the sandbox at 07:25 UTC, is still 57395e6. Rules: `RULES_LAST_VERIFIED` is 38 days old and the 1 Oct proposal is still unfolded, so today's evidence is under Rules check. Tuesday: no weekly competitor scan.

## Changes since yesterday (vs citability-2026-10-05.md)
- **Live site: unchanged.** No push since 4 Oct 13:25 UTC. Netlify's promotional HTML comment is now on all 77 pages (73 yesterday); still harmless.
- **Commits waiting: 1 → 2.** The weekly blog run committed its post as `4a5ba7b` at 17:23 UTC on 5 Oct with none of proposal 56's eight fixes. Its log in `content-queue.md` says both sources are "linked"; the post has no external links.
- **Found today in that post (pre-live):** the Rs 4,000-6,000 a tonne "real cost" of recycling category 2 plastic is CSE's own research, not a CPCB estimate (Down To Earth, 1 Sep 2026: "CPCB estimates that the cost of plastic waste recycling is Rs 4,000 per tonne"; "Our research finds that the real cost of recycling the same category 2 plastic would be Rs 4,000 to Rs 6,000 per tonne"), yet the body and FAQ 2 attribute it to the CPCB; the 41,544 registrations figure is a 2024 count stated as current; two dates are relative and will go stale. Proposal 56(i)-(k). Yesterday's check confirmed the numbers exist in the column but missed who said them.
- **Found today on live pages (all pre-existing, missed by earlier runs):** the luxury-resorts post's FAQ shows raw markdown on the page and in its schema (58); the homepage corporate card promises "MOQ, branding, lead times and bulk pricing" that /gifting/corporate/ doesn't give (59); the kites post claims Indian Express coverage that isn't in the press list and still carries Instagram hashtags (60); no visible text anywhere connects "Eco Happy" with "Happy Pencils", the name on Google Maps and in reviews (61); the two "redirect" posts are not only unlinked but indexable and in the sitemap (62, fix ready).
- **Unchanged:** domain hold (RDAP last changed 27 Sep 04:16 UTC, registrant state still "MP"); Razorpay keys missing; no MX; all 12 bots get 200 at the origin and fail at the domain; every open proposal from yesterday.
- **Question bank:** live tallies unchanged (17 answered · 10 partial · 2 contradicted · 7 unanswered); 2 questions added today, so 38 questions with 9 unanswered.
- **Script totals:** 280 (High 2, Medium 106, Low 165, Info 7), the same as yesterday's count with the draft included.
- **Content queue:** the 5 Oct audit section survived the blog run's rewrite of the file at 17:26 UTC.

## Rules check (OS self-update protocol)
`RULES_LAST_VERIFIED` (29 Aug) is 38 days old and `os-update-2026-10-01.md` is still unfolded, so evidence goes here rather than into a second file. Two searches today:
- CCPA/ASCI green claims: no new guideline, amendment or enforcement notice turned up beyond the October 2024 CCPA guidelines ([PIB release](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2064963&reg=48&lang=2)). The current rule text stands.
- Google shopping: Merchant Center's "AI performance insights" report (share of voice on AI Mode shopping journeys, funnel performance, product-attribute completeness) is rolling out to the US, Canada, Australia, **India** and New Zealand ([PPC Land, 27 May 2026](https://ppc.land/googles-new-merchant-center-report-tracks-your-brand-in-ai-mode/)). It strengthens the case for the Merchant Center feed once the domain works; no rule change.

## Escalations
1. **Domain hold, day 10 (owner).** RDAP at 06:31 UTC: "client transfer prohibited, server hold", last changed 27 Sep 04:16 UTC, registrant state still **"MP"**; DNS answers "domain not found". (a) In Spaceship, check the registrant State field against your Aadhaar address and correct it if it should be Maharashtra. (b) Call NIXI, quote ticket **RegistrySupport#202609263200624**, and ask which detail still doesn't match. (c) Open a Spaceship ticket the same day. Nothing needs changing in Netlify.
2. **Checkout can't take payments.** This morning's no-side-effect probe (a request the function rejects before creating anything) still got "Payments are not configured yet ... RAZORPAY_KEY_ID / RAZORPAY_KEY_SECRET are missing". Add both keys in Netlify (Site configuration, then Environment variables, scope including Functions) **before** the push; functions only get new keys on the next deploy. Claude never handles keys.
3. **hi@ecohappy.in can't receive email** (no DNS, so no mail record). It's on every page, including where customers are told to send missing-item photos within 12 hours. Set up the mailbox and MX once the hold lifts, or tell Claude to publish contact@happypencils.in for now (proposals 14, 15, 21d).
4. **Push: 2 commits waiting** (`ec70dbf` llms.txt, `4a5ba7b` the new post). Recommended order: add the Razorpay keys; reply "OK 56" (or "drop the post"); the next run applies it with your other approvals in one commit; then push once: `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. If you push before that, the post goes live with the CPCB attribution error; nobody can reach ecohappy.in during the hold, so exposure is low, but it would be fixed in a second deploy.
5. **The weekly blog run commits without applying open audit proposals.** Its 5 Oct log also says the sources are linked when they aren't. Suggest adding to its brief: "Before committing, apply any open citability proposals for the new post, and only call a source linked if its URL is in the post."
6. **Owner facts still needed** (unchanged): cash on delivery; seed shelf life; last order date for Diwali logo orders (33 days to Diwali); lead time for 500+ units including the sample; price bands for 100, 250 and 500 units; can bulk buyers choose the seed; 2027 editions or retire the 2026 ones; the plain pencils' core and the seed-pen refill; planner and Pawfect paper type; which items are bought in (cutlery, infuser, toothbrush, scrub pads, Furbaby contents); Pawfect print time (21c); is anything in the Furbaby box plantable (57); Lady Finger rakhi seeds (52); rakhi soak step; laptop-sleeve size prices. **New:** the Indian Express article about the kites, with its date and link, or OK to remove the line (60).
7. **Still open:** no Privacy Policy page although Terms promises one; WhatsApp Business still named "Happy Pencils".

## Auto-fixed this run
- **None.** Everything on the skill's mechanical list checks clean: titles (30-60 characters) and descriptions (121-155) on all 76 indexable pages, self-referencing canonicals, one H1, Open Graph/Twitter tags, valid JSON-LD everywhere, Product offers on 42/42 live products with the visible price (paise included), availability matching the product file, `shippingDetails` on the right tier with 5-7 day transit and `hasMerchantReturnPolicy` (MerchantReturnNotPermitted, matching Shipping & Returns), FAQPage on /faq/, every product and every post matching the visible text, no redirect chains, no date inversions, retired products noindexed and out of the sitemap, and llms.txt (as of `ec70dbf`) matching the policy pages. Today's open items are wording changes or owner calls that a scheduled run may not make.
- **Ready to apply on your OK (verified in a cloud build, 81 pages, clean):** proposals 18 + 62 together: `noindex` on posts marked `draft: true` (`src/pages/blogs/[slug].astro`) and a sitemap filter in `astro.config.mjs` that leaves out those posts and /thank-you/. The sitemap goes from 77 to 74 URLs; no other page changes.

## Critical (3) / High (5) / Medium (14) / Low (28)
Script totals on the local-main build: 280 findings (High 2, Medium 106, Low 165, Info 7). The script's 2 Highs are its own live-fetch failures caused by the domain hold, and its 42 "image missing/empty alt" Mediums are the known false alarm (empty alts sit inside labelled gallery buttons and hidden duplicate slider tracks; a sandbox check found no `<img>` without an alt attribute). The groups below are the real issues.

### Critical
- **ecohappy.in is unreachable (registry serverHold, day 10).** RDAP 06:31 UTC unchanged since 27 Sep; NXDOMAIN. Netlify is already set up, so the site comes back when the hold lifts. Fix: Escalation 1. Sprint: 3F/3G
- **Checkout returns "Payments are not configured yet"** (`/.netlify/functions/create-order`, no-side-effect probe this morning). Fix: Escalation 2. Sprint: 3F
- **The published contact email can't receive mail (no MX).** `src/data/site.json` (`email`), the footer on every page, `pages/faq.md`, `pages/shipping-and-returns.md`, `pages/contact.md`. Fix: Escalation 3. Sprint: 3E

### High
- **Every crawler fails at ecohappy.in.** At the Netlify origin, GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, Googlebot, bingbot and Applebot all get 200 for /faq/, and robots.txt allows everyone; at ecohappy.in the name doesn't resolve. Clears with Critical 1. Sprint: 3F
- **New post credits CSE's figure to the CPCB (pre-live, in `4a5ba7b`).** `guides/can-you-trust-the-recycled-claim-on-your-diwali-gift.md` body ("The Central Pollution Control Board's own estimate puts the real cost of recycling category 2 plastic at Rs 4,000 to Rs 6,000 a tonne") and FAQ 2. An answer engine would quote this as "CPCB estimates...". High once pushed. Fix: proposal 56(i). Sprint: 3A
- **Vague green claims (carried).** Zero Waste Day FAQ "designed to leave no waste behind after use" (`guides/international-zero-waste-day.md:39`, proposal 53); Christmas post "zero-waste alternatives that reduce your ecological footprint" and "Lets make this planet a better place" (`guides/5-personalized-gifting-ideas-for-this-christmas.md:66,82`, 51); kites "kind to our planet" (`products/plantable-kites-set-of-10.md:96`), patchwork "would otherwise end up in landfills" and "eco-conscious" (`products/upcycled-patchwork-fabric.md:89,95,99`), tea infuser "the ultimate tool for a plastic-free kitchen" (`products/reusable-tea-infuser.md:71`), Sunshine Planner "zero-tree technology" (`products/sunshine-planner-2026.md:93`), Furbaby "a gift that gives back ... environmental impact" (`products/furbaby-premium-gift-box.md:69`), shop intros "N eco-friendly products, made by hand in our Pune workshop" (`src/pages/shop/index.astro:18`, `src/pages/shop/all-products/index.astro:14`) (54); hotel post "genuinely lower-impact" (45). Sprint: 2A-2C / 3A
- **The Pawfect calendar says it ships from stock** though it's printed with the buyer's photos and Shipping & Returns says customised orders are made to order (`products/pawfect-pet-desk-calendar-2026.md:105`). Fix: 21(c) with your print time. Sprint: 2A-2C
- **Retired product pages' Product schema says InStock** while the page says "no longer available" (4 pages, noindex and out of the sitemap, so exposure is low). Fix: proposal 20 (availability is your field; a template-only mapping of `retired: true` to Discontinued would leave the field itself untouched). Sprint: 2E

### Medium
Unchanged (detail in `citability-2026-10-05.md` and earlier):
1. Homepage hero: "Dispatched in" with nothing after it, and a "Shipping & returns" link with no address (proposal 1; `src/pages/index.astro:93,95` read `site.shipping.dispatchDays` and `policySource`, removed from site.json in `2c2a8e4` on 19 Sep).
2. No Privacy Policy page (Escalation 7).
3. Contact page Wix leftovers: raw "[ hi@ecohappy.in ](mailto: ...)" text on the page (proposal 14).
4. What the pencils are made from: /faq/ "instead of graphite lead" (33) vs the hero product's "graphite core"; six pencil and pen pages say just "100% Recycled Newspaper" (48); the new post's FAQ 5 repeats it (56d).
5. 17 product meta descriptions cut off mid-word (34).
6. "Hand-made in Pune" on items that may be bought in (36); Furbaby "plantable" with nothing plantable listed (57).
7. Buyer questions: 9 unanswered and 10 partial (see Question coverage); /gifting/corporate/ has no question-and-answer text 33 days before Diwali; the Diwali gifts guide is overdue; Children's Day is 3 days past its publish-by date.
8. 2026-edition calendars, planners and the Sunshine Hamper still In Stock in October (owner decision).
9. Posts: 8 published under 400 words, 9 under 1 number or named source per 100 words, 6 without a cover photo (the new post included), 1 stock cover.
10. 15 product descriptions under 150 words; 10 still end with the orphan "Yes, plant the seed-bearing part in soil..." paragraph (12).
11. Photography: 8 live products with fewer than 3 photos and 8 with a photo under 800 px.
12. Choices checkout can't take (laptop-sleeve size, Festive Kit options, Pawfect pet name; 47).
13. Wrong catalogue facts in the what-are-sustainable-gifts post (55).

New today:
14. **The homepage promises corporate answers the corporate page doesn't have.** The "Corporate gifting" card says "MOQ, branding, lead times and bulk pricing for Diwali, onboarding and client gifts." (`src/pages/index.astro:213`); `/gifting/corporate/` lists products and prices, but no MOQ and no lead times. Fix: proposal 59 now, or the Diwali facts (Escalation 6) so the page can answer them. Sprint: 2G

### Low
Unchanged: retired category names in 29 product descriptions (41); product names with stray spaces (42); exactly Rs 1,000 sits in both shipping tiers (44); 36 of the 42 live product answers outside 40-60 words; 14 live products with 1 FAQ and 1 with 2; no WebSite schema (17); /thank-you/ in the sitemap (18); og:image width/height missing sitewide (deferred on purpose); no IndexNow key and no sitemap `lastmod`; Shipping & Returns shows "Last updated: 4 October 2026" with no schema date (43); placeholder SKU '100' on the notebooks (19); "Three quick calculators" for four, plus em dashes (28); copy glitches (40); headings jumping from h1 to h3 on 10 pages; unverified partner "KNAG"; repo hygiene (30); founder schema lists 2 of 5 press pieces; the plastic-rules post's "That window closes this month" (49, line 39); the "do seed pencils actually grow?" link to the blog index (50); the textile post names but doesn't link its source (29); Lady Finger seed spec (52); Christmas post mechanics (51); Zero Waste Day post's undated opener and duplicate FAQ (53).

New today:
- **Raw markdown in a FAQ answer.** The luxury-resorts post's FAQ ends "see the [impact calculator](/impact-calculator/)."; FAQ answers render as plain text, so the brackets show on the page and in its FAQPage schema (`guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md:40`). Proposal 58. Sprint: 2G
- **Kites post: an unverified press claim and Instagram leftovers.** "It's an honour to have been covered by the Indian Express for this offering, without paying for the placement." (Indian Express isn't in site.json's press list), then "Grateful 🌱✨", "Onwards and upwards 2025!" and a hashtag line ending "#ecofriendly #seedpen" (`guides/plantable-kites-soaring-high.md`). Proposal 60. Sprint: 3A
- **No visible text connects the two brand names.** Google Maps and the reviews quoted on /customisation/ say "Happy Pencils", but no page says Eco Happy and Happy Pencils are the same business; only the schema's `alternateName` does. Proposal 61. Sprint: 3B
- **The two "redirect" posts are indexable and in the sitemap**, not just unlinked: `/blogs/positive-environmental-news-of-2025/` and `/blogs/7-best-ways-to-stay-motivated-as-a-small-business-owner/` (both `draft: true`, `action: redirect`; their old Wix URLs already 301 to /blogs/; only the /blogs/ index filters drafts). Proposal 62 (fix ready). Sprint: 3A
- Pre-live nits in the new post: 41,544 is a 2024 count (56j); "a little over a month away now" and "published this September" will date the page (56k).

## Fact consistency (canonical fact → pages that agree / contradict / missing)
Re-checked today on the 57395e6 build (= live origin) plus the unpushed post; Product schema read on all 46 product pages.

| Canonical fact (source) | Agree | Contradict | Missing / owner fact |
|---|---|---|---|
| Shipping Rs 100 up to Rs 1,000 · Rs 150 to Rs 1,500 · free above (site.json + S&R) | FAQ; buy-now pages; Product `shippingRate` on 42/42 offers matches the tier; llms.txt | none (exactly Rs 1,000 sits in both tiers' wording: 44) | homepage, Corporate Gifting; the 4 bulk pages (quoted on WhatsApp) |
| Delivery 5-7 business days from dispatch (site.json + S&R) | FAQ; buy-now pages; `transitTime` 5-7 on 42/42; llms.txt | none | none |
| Dispatch 2-3 working days, "can vary depending on product availability" (S&R) | FAQ (without the caveat); `handlingTime` 2-3 (7 for the Paddy Toran); product pages; llms.txt (with the caveat since `ec70dbf`, unpushed) | Pawfect: custom print but "within 3 working days" (21c) | homepage hero "Dispatched in" is empty (1) |
| Stock vs made to order (S&R, 4 Oct) | 34 of the 38 InStock pages say "ships from stock"; 4 bulk SKUs MadeToOrder; llms.txt (unpushed) | Pawfect calendar (21c) | Pawfect print time (owner) |
| Returns: none; defects via support; missing items with a photo within 12 h (S&R) | FAQ; Terms; llms.txt; schema MerchantReturnNotPermitted on 42/42 | none | no heading phrased as the damaged/missing question |
| International: priced by destination and weight, confirm on WhatsApp (FAQ) | Customisation; llms.txt; schema ships to IN only | none | S&R doesn't mention international |
| Payment: Razorpay cards, UPI, net banking (FAQ) | Terms; llms.txt | checkout errors until the keys are added (Critical) | COD (owner) |
| Bulk minimum: depends on product; 50- and 100-unit sets (FAQ) | product pages | homepage card says /gifting/corporate/ gives the MOQ; it doesn't (59) | Corporate Gifting page |
| Custom lead time: about 3 days after WhatsApp confirmation (bulk pages) | guides | the new post says /gifting/corporate/ "has the bulk pricing and lead times" (56e); the homepage card says the same (59) | 500+ runs and sample time (owner) |
| GST invoice on request, GSTIN 27BSBPK1519C1Z8 | product pages; footer; llms.txt | none | no FAQ question (15) |
| Contact: one WhatsApp number; email hi@ecohappy.in | 220/220 `wa.me` links use the same number; no raw phone digits in visible text | none | the email has no MX (Critical) |
| Packaging: "We pack orders in paper and use plastic only when it can't be avoided" (homepage + About) | the plastic-rules post; llms.txt (unpushed); the new post's FAQ 5 | none | exact materials (owner) |
| Who makes the products (site.json, llms.txt, FAQ "We manufacture what we sell") | pencils, diaries, seed paper, bags | "hand-made by Eco Happy's women-led team in Pune" on steel cutlery and infuser, toothbrush, scrub pads; shop intros (36) | which items are bought in (owner) |
| Seed pencil construction: newspaper body, graphite core, seed capsule (`seed-pencils-set-of-4-boxes.md` specs) | that page | /faq/ "instead of graphite lead" (33); six pencil/pen pages "100% Recycled Newspaper" (48); the new post's FAQ 5 "made from 100% recycled newspaper with no plastic in the product at all" (56d, pre-live) | plain pencils' core; pen refill (owner) |
| Brand: Eco Happy (legal name Araatrika; also Happy Pencils) | schema `name`/`legalName`/`alternateName`, footer, llms.txt | none | no visible sentence links the names (61); GBP and WhatsApp still "Happy Pencils" |
| Press coverage (site.json `press`: Citizen Matters, LBB Pune, The EarthView, Sororedit, eChai) | About page recognition list (the same four outlets) | kites post claims Indian Express coverage not in the list (60) | the article link and date (owner) |
| India's plastic rules and EPR data (as in the two plastic posts) | the 31 Mar 2026 notification; the 17 million tonnes, Rs 2,500 crore and 28 June portal restriction (Down To Earth, 1 Sep 2026) | "That window closes this month" (49); the new post's CPCB attribution of CSE's cost figure (56i) | whether CPCB has published its verification guidelines |

## Question coverage (38 questions: 17 answered · 10 partial · 2 contradicted · 9 unanswered)
Mapping refreshed in `growth/question-bank.md`. Nothing new is live, so yesterday's 36 keep their status; 2 questions were added today.
- **Added (both UNANSWERED):** "Is Eco Happy the same as Happy Pencils?" (entity question; buyers who know the Google Maps name land on a site that never says it; proposal 61). "Can I trust a 'recycled plastic' claim on gift packaging?" (the new post answers it in FAQ 1, "Not easily, as of now...", but it isn't live; it counts once pushed with 56).
- **Contradicted (2):** in stock or made to order (Pawfect page, 21c); what the pencils are made from (33, 48; the new post would add a third contradicting page unless 56d is applied).
- **Unanswered (9):** cash on delivery; seed shelf life; eco-friendly Diwali gifts for employees; the last date to order Diwali logo gifts; sustainable wedding return gifts; plastic-free Children's Day gifts (3 days past its publish-by date); 2027 calendars, planners and hampers; the two added today.
- **Partial (10):** damaged or missing items; GST invoice; how to plant a seed pencil; what seed paper is made of; really plastic-free? (the new post's FAQ 5 answers it honestly once live); custom-order lead time; samples before bulk orders; kids' birthday return gifts (35-word post); how to plant a seed rakhi; choosing seeds for a bulk order.

Answer-block check: all 13 /faq/ answers sit under a heading phrased as the question and answer it in the first sentence or two. /gifting/corporate/ and /gifting/seasonal/ still have no question headings, the biggest gap for October buyers.

## Citability scorecard — products
From the script. All 42 live products have SKUs, alt text on every image and in-range SEO titles; the script's Green column misses the vague claims listed under High (it only catches sentences that name no material), so read it with that list.

| Product | Answer | Words | Imgs | Alt | ≥800px | FAQ | SKU | SEO T/D | Green | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| advanced-mandala-book-with-colour-pencils | 28w | 138 | 2 | 2/2 | ✗ | 1 | ✓ | T/D | 0 | close |
| bamboo-toothbrush-set-of-2 | 25w | 84 | 4 | 4/4 | ✓ | 1 | ✓ | T/D | 0 | close |
| beginners-mandala-book-with-colour-pencils | 28w | 140 | 2 | 2/2 | ✗ | 1 | ✓ | T/D | 0 | close |
| checkerboard-planner-2026 | 35w | 171 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | ready |
| customised-seed-pencils-100-bulk | 40w | 161 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | 0 | ready |
| customised-seed-pencils-50 | 37w | 171 | 3 | 3/3 | ✗ | 4 | ✓ | T/D | 0 | ready |
| cutlery-kit | 18w | 115 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close |
| desk-calendar-2024 | 35w | 50 | 4 | 4/4 | ✓ | 3 | ✓ | T/D | 0 | close |
| desk-calendar-2026 | 35w | 174 | 5 | 5/5 | ✓ | 3 | ✓ | T/D | 0 | ready |
| diy-animal-keychain-kit | 16w | 115 | 4 | 4/4 | ✓ | 1 | ✓ | T/D | 0 | close |
| foldable-cloth-bag | 26w | 132 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | close |
| furbaby-premium-gift-box | 16w | 173 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | ready |
| grow-me-kit | 40w | 203 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | 0 | ready |
| mandala-book | 33w | 139 | 2 | 2/2 | ✗ | 3 | ✓ | T/D | 0 | close |
| mandala-books-set-with-colour-pencils | 18w | 156 | 2 | 2/2 | ✗ | 1 | ✓ | T/D | 0 | close |
| multicolour-laptop-sleeve | 22w | 171 | 2 | 2/2 | ✓ | 2 | ✓ | T/D | 0 | close |
| newspaper-pencil-box-set-of-2 | 21w | 164 | 3 | 3/3 | ✓ | 1 | ✓ | T/D | 0 | ready |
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
From the script. Its answer-block test passes every post; read by hand, the openings of the new post, the Christmas post and the zero-waste-birthday stub don't answer their title question (the new post: 56a; the Christmas post opens with a reflection, worth fixing in its 13 Nov refresh; the birthday post needs a rewrite for Children's Day). Stats are numbers or named sources per 100 words.

| Guide | Action | Answer block | Words | Stats | Desc len | Cover | Verdict |
|---|---|---|---|---|---|---|---|
| 5-personalized-gifting-ideas-for-this-christmas | keep | ✓ | 455 | 0.4/100w | 138 | ✓ | close |
| 7-best-ways-to-stay-motivated-as-a-small-busines | redirect | n/a | 648 | n/a | n/a | n/a | redirect |
| can-you-trust-the-recycled-claim-on-your-diwali- | keep | ✓ | 625 | 2.7/100w | 149 | — | close |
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
From the script. This run also tested all 83 exact path rules in `_redirects` at the Netlify origin: each returns a 301 to its mapped target and every target returns 200, in one hop. The 3 host rules (www.ecohappy.in, www.happypencils.in and happypencils.in) wait for DNS. The 404 page returns a real 404. No working file, order data, `.git` or `.env` is reachable online (checked 8 private paths, all 404; `/admin/` is Decap CMS, noindex by design).

## Content-queue additions (written to growth/content-queue.md)
- **Seasonal table refreshed (today 6 Oct, 6-week horizon to 17 Nov):** Diwali (8 Nov, 33 days) still OVERDUE and blocked on owner facts; Children's Day now 3 days past its publish-by date (needs no owner facts; next weekly blog run is Mon 12 Oct, 33 days before the day, if you point it there); wedding guide by 31 Oct (25 days); Christmas refresh by 13 Nov (38 days; 51 first); 2027 editions (owner decision); Sankranti kites refresh by 3 Dec (60 first, then 54).
- **New 6 Oct section:** the post's misattribution and the gap between its log and its content; 58-62; the two added questions.
- No weekly competitor scan today (Sundays only).

## What's already strong
- **Pipeline:** the live site is byte-identical to GitHub `main`; the build is clean (81 pages in about 2 seconds); git on the Mac has no stale locks; and the site could be rebuilt and audited from the cloud while the Mac was offline.
- **Page basics:** every indexable page has a title and description of the right length, a self-referencing canonical, exactly one H1 and complete social-sharing tags.
- **Schema:** Organization + LocalBusiness with the canonical address on every page; Product schema on all 42 live products with the visible price (paise included), the right shipping tier and handling time (7 days for the toran), a no-returns policy and FAQPage; /faq/ FAQPage matching its 13 questions with the visible "Last updated" date; Article + Breadcrumb + FAQ schema on every post.
- **Policy consistency:** shipping charges, delivery, returns, the 12-hour missing-item window and the packaging line agree across the FAQ, Shipping & Returns, Terms, product pages, schema and llms.txt.
- **Crawlers and privacy:** robots.txt open to every AI crawler, 12 bots get 200 at the origin, one WhatsApp number everywhere, no raw phone digits, no private files reachable.
- **Content:** the plastic-rules post (3.5 sourced figures per 100 words) and the textile post (3.1) are the most citable pages on the site; the new post (2.7) joins them once its attribution is fixed.

## Next-action recommendation
1. **Owner, today:** call NIXI and check the "MP" State field in Spaceship (Escalation 1). Every ranking and citation gain waits on the domain. (3F/3G)
2. **Owner, today or tomorrow:** add the Razorpay keys in Netlify, reply "OK 56, 58-61" plus yesterday's no-new-facts batch "1, 12, 14, 17, 18, 28, 33, 40-42, 44, 45, 49-55", and say yes or no to 62. The next run applies them in one commit; you then push once. (3F, 3A, 2A-2C, 2E)
3. **Owner, this week:** send the Diwali facts (last logo-order date, 500+ lead time, price bands, MOQ, COD). With 33 days to Diwali, a question-and-answer block on /gifting/corporate/ is the most valuable page to publish, and it also makes the homepage card (59) true. (2G/3A)

## Proposed edits waiting for your OK (exact before → after)
Reply with the numbers you approve. Items marked [fill in] or [confirm] need a fact from you first. Claude applies everything approved in one batched commit, and you then push once.

**Still open from earlier reports** (exact text in `citability-2026-09-28.md` for 1-19, `-10-01.md` for 20-38, `-10-02.md` for 21g and 39-43, `-10-03.md` for 44-46, `-10-04.md` for 47-50, `-10-05.md` for 51-57 and 21c): 1, 12, 14-20, 21b-f, 23, 28-30, 33, 34, 36, 38, 40-45, 47-55, 57. Line numbers are unchanged since 5 Oct (no content file changed).

**No-new-facts batch to approve first: 1, 12, 14, 17, 18, 28, 33, 40-42, 44, 45, 49-55, 56 (all but (d), which needs the pencil-core fact, and the cover photo), 58, 59, 60 (the caption leftovers), 61, 62.**

**Updated today:**

56. **The new post**, `guides/can-you-trust-the-recycled-claim-on-your-diwali-gift.md` (committed in `4a5ba7b`, not live). Yesterday's fixes, unchanged:
    - (a) Open with a direct answer. Before: "Every festive season brings a wave of "recycled plastic" claims on gift packaging, and most buyers nod along without asking what backs them up. This year, that question has a sharper answer than usual, and it isn't reassuring." After: "Not easily, this Diwali. India's plastic recycling figures are mostly self-reported by the producers and brands behind the packaging, and since 28 June 2026 the government portal holding them has been open only to "a closed group of users" (Sunita Narain, Down To Earth). So ask what the packaging is made of instead."
    - (b) "That means more parcels moving through courier networks this month than in any festive season on record" → "That means more parcels than usual moving through courier networks this month" (The Week's report says nothing about record parcel volumes).
    - (c) Link both sources: "A Redseer report cited by The Week" → "A Redseer report [cited by The Week](https://www.theweek.in/news/biz-tech/2026/09/18/india-festive-online-retail-growth.html)"; "laid out the problem in a column published this September" → "laid out the problem in a [column published on 1 September 2026](https://www.downtoearth.org.in/waste/plastic-regime-needs-transparency)" (this also fixes 56k's second date).
    - (d) FAQ 5. Before: "The pencils themselves, including our bulk seed pencils and newspaper pencils, are made from 100% recycled newspaper with no plastic in the product at all." After: "The pencils themselves are rolled from 100% recycled newspaper around a graphite core, with no plastic casing." [confirm the plain pencils' core, as in 48]
    - (e) "Our [corporate gifting page](/gifting/corporate/) has the bulk pricing and lead times." → "Our [corporate gifting page](/gifting/corporate/) lists the bulk sets and prices; WhatsApp us for lead times on larger runs."
    - (f) FAQ 3: "Did last month's plastic rules update fix this problem?" → "Did the 2026 plastic rules amendment fix this problem?" (notified 31 March 2026); in its answer, "as of this September" → "as of September 2026".
    - (g) "a 2024 analysis by her own CSE colleagues of Agra's drains" → "an audit by her CSE colleagues of Agra's drains" (the column gives no year).
    - (h) Add a cover photo (yours; no stock).
    New today:
    - (i) **Who estimated what.** Body, before: "The Central Pollution Control Board's own estimate puts the real cost of recycling category 2 plastic at Rs 4,000 to Rs 6,000 a tonne. Recyclers are credited far less, around Rs 1,500 a tonne for flexible plastic." After: "Research by Narain's own team at CSE puts the real cost of recycling category 2 (flexible) plastic at Rs 4,000 to Rs 6,000 a tonne. The rate the Central Pollution Control Board sets for recycling it is Rs 1,500 a tonne." FAQ 2, before: "The Central Pollution Control Board estimates that recycling category 2 plastic actually costs Rs 4,000 to Rs 6,000 a tonne, but recyclers are credited only around Rs 1,500 a tonne for flexible plastic under the EPR scheme, per the same column." After: "Research by the Centre for Science and Environment puts the real cost of recycling category 2 (flexible) plastic at Rs 4,000 to Rs 6,000 a tonne, against the Rs 1,500 a tonne rate the Central Pollution Control Board sets, per the same column." Then the content-queue log line "CPCB's own estimated real recycling cost" should be corrected the same way.
    - (j) "Behind that figure sit 41,544 producers, importers and brand owners registered in the system, reporting their own numbers." → "Behind that figure sit the producers, importers and brand owners registered in the system (41,544 of them when CSE analysed the portal in 2024), reporting their own numbers."
    - (k) "...no practical way to check one before Diwali, a little over a month away now." → "...no practical way to check one before Diwali on 8 November."

**New today:**

58. **Luxury-resorts FAQ** (`guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md:40`). Before: "...For a rough sense of plastic and CO2e avoided at guest-amenity scale, see the [impact calculator](/impact-calculator/)." After: "...For a rough sense of plastic and CO2e avoided at guest-amenity scale, try the Impact Calculator page on this site." (FAQ answers render as plain text.)
59. **Homepage corporate card** (`src/pages/index.astro:213`). Before: "MOQ, branding, lead times and bulk pricing for Diwali, onboarding and client gifts." After, until the Diwali facts arrive: "Branded, bulk gifts for Diwali, onboarding and clients. Ask us for MOQ, lead time and pricing."
60. **Kites post leftovers** (`guides/plantable-kites-soaring-high.md`). Delete "Grateful 🌱✨", "Onwards and upwards 2025!" and "#momboss #entreprenuer #media #sustainable #eco #gifts #ecofriendly #seedpen". "It's an honour to have been covered by the Indian Express for this offering, without paying for the placement." → keep only with the article's link and date [fill in], otherwise delete. Then set `dateModified`.
61. **Connect the brand names** (`src/pages/about/index.astro`, end of "How Eco Happy started"). Add: "Eco Happy is the brand name of Araatrika. Our Google Maps listing and many customer reviews still use our earlier name, Happy Pencils." (Both facts are in site.json: `legalName`, `alternateName` and the Google Business Profile name.)
62. **Hide the two "redirect" posts from search** (owner call since 28 Sep; your migration plan marks both "redirect"). `src/pages/blogs/[slug].astro`: `<BaseLayout title={pageTitle} description={g.description} image={g.cover || fallbackCover}>` → `... image={g.cover || fallbackCover} noindex={g.draft}>`; `astro.config.mjs`: add a `draftGuidePaths` list built like `retiredPaths` and filter the sitemap on `[...retiredPaths, ...draftGuidePaths, '/thank-you/']` (this also does 18). Verified: build clean, sitemap 77 → 74 URLs, both posts noindex, every other page unchanged. The pages stay reachable; only search engines are asked to drop them.

Audit complete. Reply with which report-only items to fix.
