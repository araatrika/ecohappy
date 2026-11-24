# Citability Audit — 2026-10-30

## Summary
Mode A (content collections) plus Mode B (live site, fetched page by page) on origin/main d48b831, which is identical to local main and to the live site (81 sitemap URLs, all 200, all fetched and checked). Local build was not run this time: the synced folder still cannot build cleanly, and nothing was changed, so the live fetch is the evidence. Git pipeline clean: 0 commits ahead or behind, no lock files, no push needed. Nothing auto-fixed. The one Critical is unchanged: ecohappy.in still has no MX record, so the published contact address cannot receive mail. Diwali (8 Nov) is 9 days away and no page states an order-by date.

## Escalations
1. **Critical, DNS (owner):** dns.google returns no MX for ecohappy.in (only an SOA answer), and no SPF or DMARC. Only the Google site-verification TXT exists. Forms still notify contact@happypencils.in. Fix: add mail records for ecohappy.in, or confirm which address is published.
2. **Owner fact needed, Diwali order-by date:** no page says the last day to order for delivery before 8 Nov. Needs the cut-off and dispatch lead time.
3. **Owner fact needed, international shipping (live contradiction):** the live FAQ answers "Do you ship outside India?" with "We have sent orders to customers abroad." The Shipping & Returns page describes delivery within India only and says nothing about international orders. Owner must confirm the real position.
4. **Owner fact needed, GSTIN:** GSTIN 27BSBPK1519C1Z8 is printed on the live FAQ and Shipping & Returns footers. The brief still lists the GSTIN as pending. Owner to confirm it matches the registration certificate.
5. **Owner fact needed, cash on delivery:** no page mentions COD. Common buyer question with no answer.
6. **Owner confirmation, client claim:** the luxury-resorts guide names Six Senses as a supplier. Needs written confirmation or a reword (carried from 25, 26 and 29 Oct).
7. **Git:** nothing waiting on origin/main. No push needed.

## Auto-fixed this run
None. Every open item is copy, data, DNS or an owner fact.

## Critical (1) / High (0 real, 5 flagged) / Medium (95 script) / Low (171 script)
- **[Critical] No MX, SPF or DMARC for ecohappy.in** — Netlify DNS — add mail records or change the published address — 3E
- **[Medium] Live FAQ says the shop ships abroad; policy says India delivery** — `/faq/` "Do you ship outside India?" — owner fact, see proposed edits — 2G / 3E
- **[Medium] Two Wix-era colour-pencil URLs return 404 live** — `/shop/seed-colour-pencils-set-of-2-boxes/` and `/shop/colour-pencils-set-of-2-boxes/` — only present in the stale package-level `_redirects`. If these were ever indexed Wix URLs, add 301s in the deployed `public/_redirects` (owner to name targets) — 3F
- **[Medium] Diwali hamper missing SKU, only one image, no FAQs** — `products/ecohappydiwalihamper.md` — owner assigns SKU and supplies copy and photos — Sprint 0 / 2G / 2F
- **[Medium] Alt text missing on home, about and events images** — templates `index.astro`, `about`, `events` — alt wording must be owner-approved — 2F
- **[Medium] Products under the 800 px Shopping bar and with 1–2 images** — owner photography list — 2F
- **[Medium] Guides under 400 words or with no stat** (plantable kites, zero-waste birthday gifts, luxury resorts, Diwali-era and others) — 3A
- **[Medium] Product answer blocks outside 40–60 words on about 40 products** (most are 33–39 words, which the script flags as short) — editorial, owner approval — 2A-2C
- **[Low] Wix-era voice on several product pages** ("make a conscious choice", "eco-conscious") — editorial — 2A-2C

### False positives from the script this run (checked)
- `_redirects` findings (High x2, Medium x ~30) come from the stale package-level `netlify/_redirects`, which is not deployed. The deployed `public/_redirects` resolves: `/learn/` → `/blogs/` 301 and `/blogs/` returns 200.
- Three "image missing in assets-web" High findings: all three URLs (`img_5194.jpeg`, `mandala-book-1.jpg`, `mandala-book-2.jpg`) return 200 on the live site.

## Live and AEO probes (30 Oct)
- Live sitemap-index and sitemap-0 (81 URLs) fetched; all 81 pages return 200; sitemap identical to 29 Oct.
- AI crawlers on /faq/ (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot): all 200.
- robots.txt allows all and lists the sitemap. llms.txt is served.
- FAQPage JSON-LD present on /faq/. Organization + LocalBusiness, WebSite on home.
- Product pages with Product JSON-LD: every offer carries `shippingDetails` and `hasMerchantReturnPolicy` (0 missing). Category pages without Product JSON-LD are expected.
- No raw phone digits in visible text on any of the 81 live pages (the hamper fix from c2758e0 is live).
- Green-claim terms ("sustainable", "green", "eco-friendly", "planet-friendly") appear about 118 times in visible text. Most are definitional or category names. Hand review of the guides is still open (escalation 6).

## Fact consistency (canonical fact → pages)
- **Dispatch 2–3 working days; delivery in India 5–7 business days:** agrees on FAQ and Shipping & Returns.
- **Returns / refunds:** FAQ and Shipping & Returns agree (sold products not eligible; defective items handled by contact). Agrees.
- **International shipping:** CONTRADICTED. FAQ says orders have been sent abroad; Shipping & Returns is silent on international. Owner fact (escalation 3).
- **GST invoice:** FAQ and Shipping & Returns both print GSTIN and "GST invoice available on request". Owner to confirm the number (escalation 4).
- **Contact email:** live pages publish contact@happypencils.in. No MX for ecohappy.in (Critical).
- **Diwali delivery cut-off:** missing everywhere. Owner fact needed (escalation 2).

## Question coverage (from growth/question-bank.md)
Re-checked the shipping, delivery, returns, GST and contact questions against the live site. Shipping time, returns, GST invoice and contact are answered in the first two sentences under question-phrased headings on /faq/. The international-shipping question is CONTRADICTED. Cash-on-delivery and the Diwali cut-off are UNANSWERED. Full question-bank rows were not rewritten this run (no new evidence beyond the above).

## Citability scorecard — products (summary)
Product answers are 14–39 words on most products (target 40–60). FAQ counts are 1–2 on about 20 products. Shopping-bar image gaps remain (owner photography). Detailed per-product table withheld this run to keep the report short; re-run with `--json` to regenerate.

## Citability scorecard — guides (summary)
Seven guides flagged thin or without a stat (see Medium list). Answer blocks are present on the guides checked. Two guides are marked merge candidates (labels and greenwashing posts into asset #8). Owner decision.

## Redirect coverage
Deployed `public/_redirects`: no dead targets found in the checked set. Two Wix-era colour-pencil URLs 404 live (see Medium). `/learn/*` redirects to `/blogs/` as intended.

## Content-queue additions
Diwali (8 Nov) is 9 days out. Added a dated line to growth/content-queue.md: order-by date missing from every page; owner fact needed.

## What's already strong
Git pipeline is clean and live matches origin. AI crawlers all reach the site. Product schema carries shipping and return policy on every product offer. FAQPage markup is present. Raw phone digits are gone from visible text. The impact graphic is gone.

## Next-action recommendation
1. Owner: add mail records for ecohappy.in (or confirm the published address). Critical, blocks trust in the contact channel. (DNS)
2. Owner: confirm the international-shipping answer and send the Diwali order-by date. Both are live gaps before 8 Nov. (copy)
3. Owner: confirm GSTIN and say whether COD is offered. (facts)

Audit complete. Reply with which report-only items to fix.
