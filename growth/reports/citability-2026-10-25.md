# Citability Audit — 2026-10-25

## Summary
Full run, Mode A + Mode B, on a clean build of origin/main (10e32d5) in the cloud sandbox: 87 pages built, 79 sitemap URLs, and the live sitemap is identical to that build. Deploy probe passed (live = origin). Git pipeline is clean (0 commits ahead or behind, no lock files, push still has no credentials). Two owner-only problems stand out: the published contact address (hi@ecohappy.in) still has no mail records (Critical), and the live Diwali hamper page still shows the raw WhatsApp digits (High). Diwali is 8 Nov, 14 days out, and no page yet gives a last order-by date. Nothing was auto-fixed or pushed this run, because every open item is copy, data or DNS that the owner must approve.

## Escalations
1. **Critical, DNS (owner):** dns.google returns no MX record for ecohappy.in, and there is no SPF or DMARC record. hi@ecohappy.in appears in 4 source files on origin (pawfect-pet-desk-calendar-2026.md, shipping-and-returns.md, faq.md, site.json). Your Mac working copy of site.json has already been switched to contact@happypencils.in, uncommitted. Owner decision: add MX/SPF/DMARC in Netlify DNS, or pick the address the site should show, and then commit.
2. **Owner fact needed, Diwali order-by date:** Diwali is 8 Nov (14 days out). No page states the last day to order for delivery before Diwali. Question-bank entries dated 2 Oct and 8 Oct remain UNANSWERED. Proposed FAQ answer is in the owner-approval section below.
3. **Owner fact needed, COD and international:** COD is still unanswered. The FAQ says "We have sent orders to customers abroad", which is vague and conflicts with the shipping page, which gives India-only delivery times. Owner must confirm whether international shipping is offered and how it is priced.
4. **Owner fact needed, client naming and claims:** the guide sustainable-stationery-for-luxury-resorts names Six Senses as a supplier ("We've supplied sustainable stationery to Six Senses Hotels Resorts Spas"). It needs a written confirmation from the client or a reword. The same applies to the "100% recycled" wording in the product pages (checked: it is a material statement, but it needs the owner's confirmation for the Diwali hamper and paper items).
5. **Uncommitted work on the Mac repo (not created by this run):** 9 modified files and 1 untracked file, src/content/pages/privacy.md (a new legal page). Nothing from it is live. The owner should review, then commit or discard it. This run did not commit it.

## Auto-fixed this run
None. The script's --fix mode would only touch mechanical fields, and none of the findings this run were mechanical and safe: the hamper SKU and seoDescription are owner-owned, the paddy toran and hamper copy are editorial, and the redirect and dateModified checks passed. No commit was made and no push was attempted.

## Critical (1) / High (1) / Medium (78) / Low (170)
(Medium and Low counts are from the script run.)
- **[Critical] No MX, SPF or DMARC for the published contact email** — DNS — owner — 3F/3G
- **[High] Live Diwali hamper page shows raw WhatsApp digits in visible text** — `https://ecohappy.in/shop/ecohappydiwalihamper/` (source: src/content/products/ecohappydiwalihamper.md, "Message us on WhatsApp at +91 94220 62333") — copy edit: replace the number with the words "message us on WhatsApp" linked to https://wa.me/919422062333 — 2A-2C / 3E. The owner's rule: no raw phone digits in visible text. The digits also appear on the build copy. Owner approval needed for the wording.
- **[Medium] Sitemap lists a URL that redirects** — `sitemap-0.xml` lists https://ecohappy.in/shop/EcoHappyDiwaliHamper/ (mixed case), which returns 301 to /shop/ecohappydiwalihamper/. Fix: keep one canonical URL in the sitemap (lowercase). This is a build-config fix, so the owner should approve it before it is committed — 2E/3F.
- **[Medium] Paddy Toran states the wrong dispatch time** — live page says "ships within 7 days" and "Within 7 days of your order" (src/content/products/paddy-toran.md lines 50, 82, 86). Canonical dispatch is 2–3 working days (site.json, Shipping & Returns). Proposed edit below — 2A-2C.
- **[Medium] Product answers under 40 words, 1-FAQ products, thin guides, stat density** — as listed in the script output (78 Medium, 170 Low). These are copy and content tasks for the content sprints, not mechanical fixes.
- **[Low] No IndexNow key file** — public/ has no IndexNow key. Bing feeds ChatGPT search, so add a key (owner or dev) — 3F.
- **[Low] Wix-era voice** — "make a conscious choice" and "eco-conscious" on seed-pens-100-bulk, seed-pens-set-of-10, upcycled-diary-a5, upcycled-patchwork-fabric — 2A-2C.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- **Shipping tiers (₹100 up to ₹1,000, ₹150 up to ₹1,500, free above ₹1,500):** site.json, Shipping & Returns and FAQ agree. The Diwali hamper product FAQ also agrees. Product pages carry "+ ₹100 shipping" wording, which should be checked against the tiers by the owner (₹150 band is not on product pages).
- **Dispatch 2–3 working days, delivery 5–7 business days:** Shipping & Returns and FAQ agree. **Contradicted:** Paddy Toran ("within 7 days"). **Contradicted:** Diwali hamper says "about 3 days after we confirm" (consistent with made-to-order; OK).
- **Returns and refunds (no refunds or exchanges on sold products):** Shipping & Returns, FAQ and terms agree.
- **Payment (Razorpay):** FAQ and checkout agree; live keys are present (create-order and verify-payment return 400 for non-JSON bodies, not "not configured").
- **Bulk MOQ and made-to-order:** FAQ and shipping page agree (made to order for bulk and customised).
- **International shipping:** FAQ says "We have sent orders to customers abroad" and "priced by destination and weight", shipping page is India-only. **Owner fact needed.**
- **COD:** no page states it. **Owner fact needed.**
- **GST invoice:** footer and product pages say "available on request"; checkout asks for an optional GSTIN. Consistent.
- **NAP / contact:** footer, contact page and schema use the same address. Email is the open item above (Critical).

## Question coverage (from question-bank.md, re-checked against live pages on 25 Oct)
Gaps still open (the full 36-question re-map is not written back this run; the list below is from the 23 Oct map plus today's live checks):
- UNANSWERED (owner fact needed): Is cash on delivery available? · Do you ship outside India (contradicted in part, see above) · How long do seed viability windows last · 2027 desk calendars, planners and hampers (2027 editions, dates) · last day to order for Diwali delivery (Diwali 8 Nov, 14 days out) · what Children's Day (14 Nov) plastic-free gifts are available (content gap, 20 days out).
- UNANSWERED (content gap, no owner fact needed): What are sustainable wedding return gifts? (seed paper for wedding cards and tags is already sold, so a short answer block is possible).
- CONTRADICTED: Paddy Toran dispatch (7 days) — see above.
- Question-to-URL mapping for the bank is unchanged from 23 Oct; a full re-map was not written back to question-bank.md this run (the file was staged for reading only).

## Citability scorecard — products (summary)
47 products checked by script. Shopping-bar image sizes, alt text and FAQ counts are the main gaps (see script output). All 47 product pages carry Product schema with shippingDetails and hasMerchantReturnPolicy (verified by grep on the build). Answer blocks: several products sit under 40 words (Low; the script lists each one).

## Citability scorecard — guides (summary)
18 guides checked. 8 under 400 words (Medium), 9 without a cover image (Medium), 6 with unsubstantiated green-claim sentences (Medium, see the list in the script output). Two guides are marked merge in the migration data (asset #8), and two are 301s to /blogs/.

## Redirect coverage
95 `_redirects` lines in public/_redirects. Live sitemap URLs match the build. Known exception: the mixed-case hamper sitemap entry (Medium, above).

## Live probes (25 Oct)
- sitemap-index.xml 200; sitemap-0.xml has 79 URLs, identical to the origin build (same set).
- Visible text of /faq/, /shipping-and-returns/, /contact/ and /about/ matches the build exactly.
- AI crawlers (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot) all return 200 on /faq/.
- robots.txt allows all and points to sitemap-index.xml.
- llms.txt returns 200.
- FAQPage schema present on /faq/.
- WebSite schema present on the home page.
- MX query: no MX. TXT: google-site-verification only. _dmarc: NXDOMAIN.
- Hamper raw digits: confirmed on the live lowercase URL (2 occurrences).

## Git pipeline probe
Local main = origin/main = 10e32d5. 0 ahead, 0 behind. No .git/index.lock or HEAD.lock. Working tree: 9 modified, 1 untracked (privacy.md). Push: no GitHub credentials on this machine (unchanged from 22 Oct; not re-tested to avoid repeated failed pushes).

## Content-queue additions (written to growth/content-queue.md)
- DUE NOW (by 27 Oct): Diwali last order-by date answer on /faq/ (owner fact needed: cut-off date and lead time).
- DUE NOW (Children's Day 14 Nov, 20 days out; the 6-week refresh window has passed, so publish as soon as the copy is approved): Children's Day plastic-free gifts guide (content gap).
- Owner: Paddy Toran dispatch wording (7 days → 2–3 working days) — proposed edit, awaiting approval.

## What's already strong
Deploy is current and identical to origin. Every AI crawler tested returns 200. FAQPage, Product schema with merchant fields, and WebSite schema are all present. Shipping tiers and dispatch times agree across Shipping & Returns, FAQ and site.json. Git is clean and the build passes.

## Proposed edits (owner approval required; NOT applied)
1. Diwali hamper — before: "Message us on WhatsApp at +91 94220 62333 with the quantity you need" — after: "Message us on WhatsApp with the quantity you need" (link to https://wa.me/919422062333).
2. Paddy Toran — before: "It ships within 7 days." / "Within 7 days of your order." — after: "It dispatches within 2–3 working days of confirmation, and delivery takes 5–7 business days across India."
3. FAQ, new question — "When is the last day to order for delivery before Diwali?" — answer needs the owner's cut-off date and lead time before publishing.
4. Sitemap — keep only https://ecohappy.in/shop/ecohappydiwalihamper/ (lowercase) and drop the mixed-case entry.
5. Six Senses sentence in the luxury-resorts guide — remove or reword unless the client confirms in writing.

## Next-action recommendation
1. Owner: add MX/SPF/DMARC for ecohappy.in in Netlify DNS, or choose the published address. This is Critical and blocks enquiries before Diwali (3F/3G).
2. Owner: approve the hamper WhatsApp copy edit and the Paddy Toran dispatch wording (2A-2C / 3E). Both are live now.
3. Owner: give the Diwali last order-by date and the COD and international answers, so the FAQ can answer them before 8 Nov.

Audit complete. Reply with which report-only items to fix.
