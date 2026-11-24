# Citability Audit — 2026-10-21

## Summary
Mode B (live + build) plus Mode A (content collections). Deploy probe passed: origin/main = local HEAD = 10e32d5 (owner push), live sitemap has 79 URLs matching the fresh build, and four sampled pages (desk-calendar-2026, faq, shipping-and-returns, contact) match the build's visible text. Git is clean: no index.lock, no commits waiting, push dry-run returns "could not read Username" (no credentials, as before). Nothing auto-fixed and nothing committed this run because the mechanical issues were either false positives or need owner wording. The most important live problem is that ecohappy.in still has no MX record, so hi@ecohappy.in cannot receive mail.

Build used a scratch copy at $HOME/ehb (iCloud had offloaded parts of .git and claude-seo, which cannot be read, so the copy excludes them; src, public and config copied cleanly). npm ci and npm run build succeeded: 87 pages, 0 errors.

## Escalations
1. **Critical, DNS (owner action):** dns.google returns no MX record for ecohappy.in (21 Oct 2026, 03:3x UTC). Contact address hi@ecohappy.in and the site's mailto links cannot receive mail. Owner must add MX, SPF and DMARC in Netlify DNS, or change the published address.
2. **Owner fact needed, shipping:** product copy says two different things. Canonical (site.json and the Shipping & Returns page): dispatch 2–3 working days, delivery 5–7 business days, shipping from ₹100 up to ₹1,000 order value, ₹150 up to ₹1,500, free above ₹1,500. Live pages instead say "+ ₹100 shipping" on about 41 product pages and "ships within 7 days" on Paddy Toran. Owner to confirm which is correct so the copy can be aligned.
3. **Owner fact needed, international:** FAQ says "We have sent orders to customers abroad". Owner to confirm this is true and wanted on the page.
4. **Owner fact needed, Six Senses:** guide "sustainable-stationery-for-luxury-resorts" says Eco Happy supplies Six Senses Hotels Resorts Spas. Named-customer claim, needs written permission or a source, or removal.
5. **Owner decision, Paddy Toran availability:** availability is InStock with leadTimeDays 7, which contradicts the 2–3 day dispatch line. Owner to choose one.

6. **High, live copy (raw phone digits):** the live hamper page (`/shop/EcoHappyDiwaliHamper/`) shows "Message us on WhatsApp at +91 94220 62333" in visible text. Owner rule (19 Sep) says no raw digits. Proposed edit (copy, not applied): "Message us on WhatsApp (button below) with the quantity you need." Note: the hamper page was flagged on 20 Oct and is still live with the digits, so it is carried over.
7. **Owner check, live material claim:** `blogs/what-indias-draft-ecomark-rules-mean-for-eco-friendly-paper/` (live since origin 10e32d5) says "our newspaper pencils and recycled paper notebooks are made from 100% recycled material, with nothing else blended in." A material claim with a number, no ledger row or certificate on file. Owner to confirm it is provable or reword (carried from 20 Oct).

## Auto-fixed this run
None. The only candidate mechanical fixes were false positives or need owner wording (see below). No commit made. Local working tree has one uncommitted change from before this run (src/content/products/ecohappydiwalihamper.md: name trailing space removed, related products added, dateModified 2026-10-18). Not made by this run, not committed; owner or the next session should review and commit.

## Changes since yesterday (vs citability-2026-10-20)
- **Deploy stale → resolved.** Yesterday: origin 38c177c, live pre-38c177c build, sitemap 77 vs 79, hamper 404. Today: origin = local = 10e32d5 (owner pushed), live sitemap 79 = build 79, sampled pages match. The hamper page now renders.
- **Git pipeline:** yesterday 3 ahead with oldest 0cdeeca (16 Oct). Today 0 ahead, 0 behind, no lock files. Push dry-run still has no GitHub credentials.
- **New since 20 Oct:** Ecomark post (3ed7a27) is live with the "100% recycled material" line (owner check). Owner price commit 10e32d5 (whole-rupee prices).
- **Still open:** no MX for ecohappy.in (Critical, unchanged, now 4+ days). Raw WhatsApp digits in visible text on the hamper page (unchanged). Hamper uncommitted edit (name whitespace, four related products, dateModified 2026-10-18) still uncommitted in the Mac working tree.
- **New this run:** shipping-tier contradiction on about 41 product pages ("+ ₹100 shipping" vs site.json tiers); Paddy Toran "ships within 7 days" and InStock with leadTimeDays 7; green-claim sentences on live guides graded High by the rubric, not Medium.
- **Script/tooling:** the 3F dead-target Highs come from the stale package netlify/_redirects, not the live public/_redirects. Today's raw High count (5) includes 3 of these false positives.

## Critical (1) / High (N) / Medium (106) / Low (169) / Info (7)
Severity note: the script's raw High count was 5. Three of those are false positives (see Redirect coverage). Re-graded by the skill rubric (live pages count as High):

- **[Critical] No MX / SPF / DMARC for ecohappy.in** — DNS — owner adds records in Netlify DNS — Sprint 0 / 3E.
- **[High] Shipping copy contradicts canonical facts on live product pages** — `shop/*` (about 41 pages) "+ ₹100 shipping", which is wrong for orders ₹1,001–₹1,500 (₹150 per site.json) — proposed: "+ shipping from ₹100 (see shipping tiers)" once owner confirms — 2A-2C / policy.
- **[High] "ships within 7 days" on a live product** — `products/paddy-toran.md:36,50,82,86` (body, FAQ answer, bullet, FAQ) vs dispatch 2–3 working days — owner decides; proposed: "Dispatch 2–3 working days; allow 7 days for this item." — 2A-2C — **proposed, not applied.**
- **[High] Unsubstantiated green-claim sentences on live pages** (script graded Medium pre-launch; the rubric says High on a live page):
  - `guides/what-are-sustainable-gifts-why-they-matter-more-than-ever.md` (7 sentences, e.g. "A sustainable gift is one that doesn't end up in a landfill within a month of being opened.")
  - `guides/the-truth-about-sustainable-products-what-s-real-vs-greenwashing.md` (3)
  - `guides/understanding-sustainable-labels-materials-and-marketing-claims-as-a-consumer.md` (2)
  - `guides/how-small-businesses-can-reduce-their-carbon-footprint.md` (2)
  - `guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md` (2, includes the Six Senses claim)
  - `pages/faq.md` (1), `pages/terms.md` (2, legal page: owner only)
  - Fix: rewrite each sentence to name the aspect and a measure, or cut it. Editorial wording, so not auto-edited — 3A.
- **[High, verify] Two missing product images in assets-web** — `products/mandala-book.md` (2 files) — mandala-book is not in TOP_PRODUCTS; check whether it is retired and live, and fix or remove the image refs — 2F.
- **[High, verify] Missing image on Diwali hamper** — `products/EcoHappyDiwaliHamper.md` img_5194.jpeg: the live URL returns 200 and the file exists in public/assets/products, so this is a case-sensitivity or path mismatch in the source reference only. Not live-broken — downgraded to Low.

Medium (highlights; full list in the audit script output):
- Alt text missing or empty on home, /about/, /events/ hero images — 2F.
- /shop/EcoHappyDiwaliHamper/ description 116 chars (target 120–160) and Product schema without sku. Description is editorial (owner); sku is owner-assigned — Sprint 0.
- /shop/for-artists/ description 117 chars — editorial.
- Thin guides (under 400 words): 6 (embracing-sustainability…, how-small-businesses…, international-zero-waste-day, plantable-kites…, sustainable-stationery…, truth-about…, understanding-sustainable…) — 3A.
- Low stat density on 6 guides; no cover image on 6 guides (1200×630 min) — 3A.
- Redirect target / content mismatches in the package `netlify/_redirects` file (see Redirect coverage) — 3F.
- Products with only 1–2 FAQs (about 20 products) — 2G, Low.
- answer blocks outside 40–60 words on about 30 products — 2A-2C, Low.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
| Fact (canonical source) | Agree | Contradict | Missing / owner |
|---|---|---|---|
| Dispatch 2–3 working days (site.json, Shipping & Returns) | Shipping page, most product FAQ answers ("usually dispatched within 3 working days") | Paddy Toran ("within 7 days") | — |
| Delivery 5–7 business days across India (site.json) | Shipping page, about 47 products | — | — |
| Shipping tiers ₹100 / ₹150 / free above ₹1,500 (site.json) | Shipping page, FAQ | About 41 product pages say flat "+ ₹100 shipping" | Owner to confirm copy |
| Returns: no refunds/exchanges (Shipping & Returns) | FAQ, Shipping page | — | — |
| International: priced by destination (FAQ) | FAQ | — | Owner to confirm "sent orders abroad" wording |
| Contact: WhatsApp +91 94220 62333 | wa.me links everywhere (href only; visible text has no raw digits, per the 13 Oct fix) | — | — |
| Email: hi@ecohappy.in (site) | Contact page, mailto links | No MX — mail cannot be received | DNS owner action (Critical) |

## Question coverage (carried forward from growth/question-bank.md, 11 Oct full check)
43 questions in the bank. Re-checked this run only for shipping and returns: "How much does shipping cost?", "How long does delivery take?", "Return/refund policy", "Do you ship outside India?" still answered on /faq/ and /shipping-and-returns/. "How soon does it ship?" is answered **differently** on the Paddy Toran page (CONTRADICTED on that page; /faq/ answer is correct). Full re-check of the other 40 questions not repeated this run (no new pages changed since 11 Oct except owner commit 10e32d5 for whole-rupee prices). Owner to confirm the price-rounding change does not alter any shipping-tier text.

## Citability scorecard — products (summary; full per-product table in the script output)
| Product | Answer | Words | Imgs | Alt | ≥800px | FAQ | SKU | SEO title/desc | Green-claim | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| Paddy Toran | ok | ok | ok | ok | ok | 3+ | ok | ok | ok | **High (shipping contradiction, InStock vs 7-day lead)** |
| EcoHappyDiwaliHamper | ok | ok | ok | ok | ok | 0 | missing | desc 116 | ok | Medium (no FAQs, no SKU) |
| Other 45 products | mostly 35–39 words (below 40 target) | ok | mostly ok | ok | ~14 under 800px / under 3 images | 1–2 on ~20 | ok | ok | Wix phrasing on 4 ("make a conscious choice", "eco-conscious") | Low |

## Citability scorecard — guides
| Guide | Answer block | Words | Stats/100w | Desc | Cover | Verdict |
|---|---|---|---|---|---|---|
| what-are-sustainable-gifts… | ok | 736 | low (2 signals) | ok | missing | High (7 green-claim sentences) |
| truth-about-sustainable-products… | ok | 302 | 1.0 | ok | ok | High (3 green-claim sentences), thin |
| understanding-sustainable-labels… | ok | 287 | 0 | ok | ok | High (2 green claims), thin |
| sustainable-stationery-for-luxury-resorts… | ok | 118 | 0 | ok | missing | High (Six Senses claim), thin |
| how-small-businesses-can-reduce… | ok | 359 | 0 | ok | ok | High (2 green claims), thin |
| embracing-sustainability… | ok | 342 | 0 | ok | missing | Medium, thin |
| plantable-kites-soaring-high | ok | 111 | — | ok | ok | Medium, thin |
| international-zero-waste-day | ok | 230 | 1 | ok | ok | Medium, thin |
| 5-personalized-gifting-ideas… | ok | 449 | 2 | ok | ok | Medium (low stat density) |
| Others (Diwali, Children's Day, 70% textile recovery) | ok | — | — | ok | missing covers | Medium (cover) |

## Redirect coverage
- Live `public/_redirects` (what Netlify serves): **no dead targets found.** Spot checks: /gifting/return-gifts/ 301, /gifting/bulk-and-custom/ 301, /learn/ 301 to /blogs/, /shop/seed-colour-pencils-set-of-2-boxes/ 404 (not a redirect source on the live file).
- The 3F "dead target" Highs and the /learn/ Mediums come from the stale **package** `netlify/_redirects` file (sources like /product-page/happy-colour-seed-pencils-2-boxes → /shop/seed-colour-pencils-set-of-2-boxes/, which does not exist). They are not what Netlify serves. Recommend deleting that stale package file, or pointing the script at `astro/public/_redirects`.
- Open question: are the legacy Wix URLs /product-page/… and /post/… (from happypencils.in) still mapped in the live file? Not checked in depth this run; verify before cutover.

## Content-queue additions
No new rows this run. Existing deadlines (from growth/content-queue.md): Diwali 8 Nov (overdue on the Diwali post, owner input needed), Children's Day 14 Nov (verify live), Wedding guide by 31 Oct, Christmas refresh by 13 Nov, Sankranti (enters six-week look-ahead 22 Oct), Republic Day (publish by 15 Dec). Add: Paddy Toran shipping copy fix, before Diwali (owner decision).

## What's already strong
- Live = build parity (79/79 sitemap URLs; four pages identical). Origin = local HEAD, so nothing is stuck.
- All AI crawler user agents (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot) get 200 on /faq/; robots.txt, llms.txt, sitemap-index.xml all 200.
- 47/47 products carry shippingDetails and hasMerchantReturnPolicy; /faq/ has FAQPage markup.
- Retired and renamed products are handled: /shop/EcoHappyDiwaliHamper/ 301s to the lowercase slug and that page returns 200.
- Raw phone digits are gone from every page except the hamper page (see Escalations 6). wa.me href attributes are allowed.
- Seasonal calendar is being tracked and the Children's Day post is live.

## Next-action recommendation
1. **Owner, today:** add MX/SPF/DMARC for ecohappy.in in Netlify DNS (or name a working address). Without it every enquiry sent to hi@ecohappy.in is lost. Owner: Jagruti.
2. **Owner, before Diwali (8 Nov):** confirm the shipping tier line for product pages ("+ ₹100 shipping" vs ₹100/₹150 tiers) and the Paddy Toran dispatch/lead-time, then approve the proposed copy. Sprint 2A-2C / policy.
3. **Owner, this week:** decide the six green-claim guide sentences and the Six Senses claim (source it, or cut it). Sprint 3A. Also delete the stale package netlify/_redirects so the script stops raising false redirect Highs (3F).

## Proposed edits (owner to approve; not applied)
- `shop/*` product pages (about 41): "+ ₹100 shipping · delivery in 5-7 business days across India" → "+ shipping from ₹100 (₹150 up to ₹1,500; free above ₹1,500) · delivery in 5-7 business days across India". Owner to confirm tiers first.
- `src/content/products/paddy-toran.md:36`: "It's a festive décor piece rather than a plantable product, and it ships within 7 days." → "It's a festive décor piece rather than a plantable product. Dispatch takes 2–3 working days like the rest of the range, or up to 7 days for this item." (owner decides the true lead time)
- `src/content/products/paddy-toran.md:50`: "Within 7 days of your order." → matches the line above, owner decides.
- Green-claim sentences in the six guides listed under High: owner to supply evidence (material, certification, measure, date) or accept a cut. Example: `what-are-sustainable-gifts…`: "A sustainable gift is one that doesn't end up in a landfill within a month of being opened." → cut or reword with a measured claim.

Audit complete. Reply with which report-only items to fix.
