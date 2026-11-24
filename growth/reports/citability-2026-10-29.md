# Citability Audit — 2026-10-29

## Summary
Mode A + Mode B on a fresh build of local main d48b831 (identical to origin/main and to live), built in a scratch copy outside the synced folder: 89 pages built, 0 build errors. Deploy probe passes: the live sitemap (81 URLs) is identical to the build, and 7 sampled pages (home, shop hamper, FAQ, shipping, mandala book, latest blog, contact) match the build's visible text. Git pipeline: 0 commits ahead, 0 behind, clean working tree, no lock files; `git push --dry-run` still has no GitHub credentials (escalated, owner-run pushes only). Nothing auto-fixed and nothing committed this run. The one open Critical is unchanged: ecohappy.in has no mail (MX) record. Diwali (8 Nov) is 10 days out and no page yet states the last order date for Diwali delivery. Rules check: OS last verified 2026-08-29 / 2026-09-16, under 30 days from today's date only for the commerce block; no self-update needed this run.

## Escalations
1. **Critical, DNS (owner):** dns.google returns no MX record for ecohappy.in, and no SPF or DMARC. Only the Google site-verification TXT exists. Enquiry forms send to contact@happypencils.in, so the contact address on the site is not the one mail is actually set up on. Fix: add mail records for ecohappy.in, or confirm contact@happypencils.in as the published address.
2. **Owner fact needed, Diwali order-by date:** no page states the last day to order for delivery before 8 Nov. The proposed FAQ answer is waiting for the cut-off date and the dispatch lead time.
3. **Owner fact needed, international shipping (contradiction live):** the FAQ answers "Do you ship outside India?" with "We have sent orders to customers abroad." The Shipping & Returns page describes delivery within India only. Owner must confirm the real position; proposed copy is under Proposed edits.
4. **Owner fact needed, GSTIN now live:** the Shipping & Returns page now prints GSTIN 27BSBPK1519C1Z8. The brief still lists the GSTIN as pending. Owner should confirm it matches the GST registration certificate. Not verified by this run.
5. **Owner fact needed, cash on delivery:** no page mentions COD. Not a contradiction, but a common buyer question with no answer. Owner to decide whether it is offered.
6. **Owner confirmation, client claim:** the luxury-resorts guide names Six Senses as a supplier. Still needs written confirmation from the client or a reword (carried from 25 and 26 Oct).
7. **Git:** no push needed. Nothing is waiting on origin/main.

## Auto-fixed this run
None. Every open item is copy, data, DNS, or an owner fact. The script's five High findings were checked and are false positives: two come from the stale package-level netlify/_redirects file, which is not deployed (the deployed public/_redirects has 118 lines and no dead targets except the /blogs/:splat pattern); three "image missing in assets-web" findings are for files that exist in the build (assets/products/mandala-book/mandala-book-1.jpg, mandala-book-2.jpg, assets/products/img_5194.jpeg).

## Critical (1) / High (0) / Medium (about 95) / Low (about 170)
- **[Critical] No MX, SPF or DMARC for ecohappy.in** — DNS (Netlify DNS) — add mail records or change the published address — 3E
- **[Medium] Live FAQ says ship abroad; policy says India delivery** — `faq/` "Do you ship outside India?" — owner fact, see Proposed edits — 2G / 3E
- **[Medium] Missing SKU on the Diwali hamper** — `products/ecohappydiwalihamper.md` — owner assigns (ESP###) — Sprint 0
- **[Medium] No FAQs on the Diwali hamper and only one image** — owner-supplied copy and photos — 2G / 2F
- **[Medium] Alt text missing on the home, about and events images** — templates `index.astro`, `about`, `events` — add alt from frontmatter; alt wording is owner-approved — 2F
- **[Medium] Products under the 800 px Shopping bar** (mandala books, seed rakhi pumpkin/lady finger/spinach, recycled notebook, tricolour flags, customised seed pencils 50) — owner photography — 2F
- **[Medium] Products with 1–2 images** (about 14, e.g. upcycled cloth bags 5 and 10, seed rakhi festive kit, multicolour laptop sleeve) — owner photography list — 2F
- **[Medium] Guides under 400 words or with no stat** (plantable kites 98 words, zero-waste birthday gifts 35 words, luxury resorts 118 words, carbon footprint 359, greenwashing 302, sustainable labels 287, Diwali-era 230) — 3A
- **[Medium] Unsubstantiated green-claim sentences in guides** — mostly definitional ("eco-friendly" quoted as the vague term), so the script over-flags. Hand review: the luxury-resorts sentence about Six Senses is a real claim and needs confirmation (escalation 6) — 3A
- **[Medium] Product descriptions outside 150–300 words** (about 20 products) — editorial, owner approval — 2A-2C
- **[Low] Product FAQ count 1–2 on about 20 products** — 2G
- **[Low] Free shipping badge on the upcycled bedsheet has no threshold** — copy, see Proposed edits — 2A-2C
- **[Low] og:image width, height and alt missing on most pages** — template, intentionally left off — 2E
- **[Low] Heading skips h1→h3 on several shop and gifting pages** — 1B
- **[Low] Product answer blocks under 40 words on some products** — editorial — 2A-2C
- **[Info] Retired AI-generated impact graphic still in the package** (home-impact-infographic-gemini-generated.jpg) — must never ship; confirm it is not in public/ — 1D/3B

## Live and build probes (29 Oct)
- Live sitemap-index, sitemap-0 (81 URLs), robots.txt, llms.txt, /faq/, /shipping-and-returns/, /contact/, /shop/ecohappydiwalihamper/: all 200.
- AI crawlers on /faq/ (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot, plain browser): all 200.
- robots.txt allows all; sitemap-index listed.
- llms.txt: 200, 44 lines, no discontinued products listed.
- FAQPage JSON-LD present on /faq/ (two JSON-LD blocks on the page).
- Product pages: all Product JSON-LD blocks carry shippingDetails and hasMerchantReturnPolicy (0 missing across the build).
- Retired products (mandala-books-set-with-colour-pencils, desk-calendar-2024): noindex,nofollow and absent from the sitemap.
- Raw WhatsApp digits: the Diwali hamper's visible text is clean. The only occurrences are wa.me links and the JSON-LD telephone field, which the owner rule allows.
- The 48-hour damaged-item line and "plastic-free" wording: not on the hamper page live.
- Live sitemap and build sitemap: identical (81 URLs), including the lowercase hamper slug.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Dispatch 2–3 working days: policy page, site.json, product pages agree.
- Delivery 5–7 business days across India: policy page, site.json, product pages and FAQ agree.
- Shipping tiers (≤₹1,000 ₹100; ₹1,000–₹1,500 ₹150; above ₹1,500 free): policy, FAQ and site.json agree. The bedsheet's "Free shipping" badge is true at ₹1,599 but reads as unconditional (Low).
- Returns: policy page says no refund or exchange on sold products except missing-item claims within 12 hours; no contradictions found in this pass.
- International: CONTRADICTED on the FAQ ("sent orders to customers abroad") versus the India-only policy. Owner fact needed.
- COD: owner fact needed (no page states it).
- GST invoice: GSTIN now printed on the policy page; owner to confirm.
- Contact: contact@happypencils.in on live pages (hi@ecohappy.in is gone); no MX (Critical).

## Question coverage (carried forward from 26 Oct, not fully re-scored)
34 of 34 questions have a page. Contradicted: 1 (ship outside India). Unanswered: 1 (Diwali order-by date). Open owner fact: COD. The question bank was not rewritten this run.

## Citability scorecard — products (sample: hamper, mandala book, bedsheet)
| Product | Answer | Words | Imgs | Alt | ≥800px | FAQ | SKU | SEO title/desc | Green-claim | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| Diwali hamper | short | 64 | 1 | ok | ok | 0 | missing | ok | none | Medium (owner: SKU, FAQ, photos) |
| Mandala book | 14–38 range | 138 | 2 | ok | 2 under 800 | 1 | ok | ok | none | Medium (photos, FAQ) |
| Upcycled bedsheet | short | 111 | 1–2 | ok | ok | 1 | ok | ok | none | Low (free-shipping copy) |

## Citability scorecard — guides (latest post highlighted)
| Guide | Answer block | Words | Stats/100w | Desc | Cover | Verdict |
|---|---|---|---|---|---|---|
| Maharashtra flower ban and wedding return gifts (new, 26 Oct) | yes | pass | pass | ok | ok | Low (og dims) |
| Zero-waste birthday gifts | yes | 35 | 0 | ok | stock (owner) | Medium |
| Plantable kites | yes | 98 | 0 | ok | missing | Medium |
| Luxury resorts | yes | 118 | 0 | ok | missing | Medium + escalation 6 |

## Redirect coverage
Deployed public/_redirects: 118 lines; all targets resolve except the /blogs/:splat pattern, which is a valid wildcard. Retired product URLs 301 correctly (checked 26 Oct; no change). Stale package netlify/_redirects produces the false High findings (not deployed).

## Content-queue additions
No new seasonal item beyond what is already in the queue. Diwali order-by FAQ remains due now (owner fact). Children's Day 14 Nov plastic-free gifts guide remains waiting on copy approval. Weekly SERP scan skipped (Sundays only; today is Thursday).

## What's already strong
Deploy is current and verified against a fresh build. Every AI crawler tested returns 200. FAQPage, Product schema with merchant shipping and return fields, and WebSite schema are present. Retired products are noindexed and out of the sitemap. The Diwali hamper's visible text is clean of raw phone digits. The git pipeline is clean and nothing is waiting to push.

## Proposed edits (owner to approve; not applied)
1. FAQ "Do you ship outside India?" — before: "We have sent orders to customers abroad. International shipping is priced by destination and weight, so message us on WhatsApp before you order and we'll confirm the cost and delivery time." — after (only if confirmed): "We currently deliver within India. For enquiries from outside India, message us on WhatsApp and we'll tell you whether we can ship to you."
2. Upcycled bedsheet badge — before: "Free shipping · delivery in 5-7 business days across India" — after: "Free shipping on orders above ₹1,500 · delivery in 5-7 business days across India"
3. Diwali order-by FAQ — owner to supply the last order date and dispatch lead time; proposed answer follows once supplied.

## Changes since yesterday (vs citability-2026-10-26)
- Origin and live moved from f0e10f3 to d48b831: c2758e0 (Medium fixes), fad3af5 (thumbnails for ten posts without a cover), and d48b831 (Maharashtra flower-ban blog post) are now live. Live matches a fresh build.
- Diwali hamper: raw WhatsApp digits in visible text are gone; the 48-hour damaged-item line is gone from the hamper page.
- Hamper slug: the live sitemap now matches the build (81 URLs, lowercase slug). The Oct 26 "80 vs 81" gap is closed.
- GSTIN now printed on the live Shipping & Returns page (new since yesterday; owner to confirm).
- Critical MX finding: unchanged.
- Diwali is now 10 days out (was 13).
- Script High findings: five reported, all verified as false positives (see Auto-fixed).
- Sunday SERP scan: not run (Thursday).
