# Citability Audit — 2026-11-28

## Summary
Mode B on a clean cloud build of the public GitHub main (237956b, 90 pages, 0 errors) plus a live-site check of ecohappy.in (82 sitemap URLs, all 200). The script reports 0 Critical, 0 High, 64 Medium, 76 Low and 6 Info. Two things need the owner today, and neither is a site-copy issue: the public GitHub repo still publishes growth/ files (now including the daily reports), and the Mac repo has 8 finished commits that cannot be pushed from automation and may now conflict with GitHub. Nothing was pushed, committed or auto-fixed this run. Live shipping copy still says "within 7 days" on the Paddy Toran page and the flower-ban post, against a 2–3 working-day dispatch policy (High, owner fact needed).

## Escalations
1. **CRITICAL — private working files are public (worse than yesterday).** `https://raw.githubusercontent.com/araatrika/ecohappy/main/growth/config.md`, `/knowledge.md` and `/project_plan.md` return 200 to an anonymous client. GitHub main is now 237956b, which adds "daily citability/site-audit reports and growth log updates (Nov 24–27)", so the reports are public too. Owner: make araatrika/ecohappy private today, remove growth/, reports and knowledge.md from the repo and its history, and check the author emails on the commits. Claude cannot change repo visibility.
2. **HIGH — finished work is not live and may not reconcile.** Mac local main = 9a8e402, 8 commits ahead of the stale `origin/main` ref (d48b831). GitHub main (237956b) does not contain 9a8e402 (`git cat-file` fails in the public clone), and GitHub's own history has a different "audit: fix 11 Nov site audit items" commit (607d622) that overlaps the local a664936/69a6c61 work. A plain `git push` will probably conflict. Owner: do not push until the two histories are reconciled; the safest route is to review the 8 commits against GitHub main and cherry-pick only what is missing. Push dry-run from automation: no credentials (escalated, as before).
3. **HIGH — shipping time contradicts policy on live pages (owner fact needed).** Live `/shop/paddy-toran/` says "ships from stock, usually dispatched within 7 working days" and "Within 7 days of your order" (FAQ schema). Live `/blogs/maharashtras-flower-ban-and-wedding-return-gifts/` says "it ships within 7 days". The canonical policy on `/shipping-and-returns/` and site.json is dispatch 2–3 working days. The build contains 14 pages with this wording (festive collection, seed-rakhi products, plantable flags, kites, hamper, all-products list). Owner: confirm whether any festive item is genuinely 7 days (made to order). If not, proposed edit for each product body, FAQ answer and schema text: "ships within 7 days" → "dispatched in 2–3 working days". Not auto-edited (product copy and owner fact).
4. **MEDIUM — public admin page.** `https://ecohappy.in/admin/` returns 200 (Decap CMS login). It is noindex, but anyone can open it. Until Netlify Identity and Git Gateway are set up and the page is either locked or removed from the build, owner should decide whether to keep it reachable.
5. **MEDIUM — no mail server for ecohappy.in.** DNS MX for ecohappy.in returns no MX records, and no SPF TXT record. No live page publishes an @ecohappy.in mailbox (the site uses contact@happypencils.in, which is valid), so nothing breaks today. Keep it that way until MX is set, and do not switch addresses before then.
6. **Housekeeping (owner).** This run created an empty test file `growth/.wtest_28` on the Mac by mistake and could not delete it; a delete permission request follows in this run. The device volume is now 15 GB free (it was 0 bytes on 27 Nov), so a local build is possible again.
7. **Owner fact still open.** GSTIN 27BSBPK1519C1Z8 is in site.json and printed in the footer; the brief still lists GSTIN as pending. Confirm it is the registered number.

## Auto-fixed this run
None. The only mechanical candidates were already correct (redirects resolve, retired products are noindex and absent from the sitemap, robots and AI-bot access are open). Nothing committed.

## Critical (1) / High (2) / Medium (64 script + 5 manual) / Low (76 script)
- **Public repo exposes growth/, reports and knowledge.md** — github.com/araatrika/ecohappy — owner makes private and purges history — Ops
- **Shipping "within 7 days" on live product and blog pages** — /shop/paddy-toran/, /blogs/maharashtras-flower-ban-and-wedding-return-gifts/, and 12 other built pages — align to 2–3 working days after owner check — 2E / 2G / 3A
- **8 local commits unpushed and possibly diverged from GitHub** — astro repo — reconcile, then one push — Deploy
- **/admin/ publicly reachable (noindex)** — 3F
- **No MX/SPF for ecohappy.in** — DNS — Medium while only contact@happypencils.in is published — 3E
- **Image alt missing on /, /about/, /events/** (script) — 2F
- **Product schema missing sku on /shop/ecohappydiwalihamper/** (script) — owner assigns SKU — 2E
- **Under-800px product images** on the three mandala-book products (script) — 2F
- **Green-claim sentences without a named source** on the Six Senses guide, the greenwashing guides, the zero-waste guide and two terms/FAQ lines (script, Medium; the guide quotes are probable false positives, the Six Senses client claim needs a source) — 3A
- **Low/Medium script findings:** 14 product answers outside 40–60 words, 5 products with one FAQ, 7 guides under 400 words with low stat density, 2 products with "make a conscious choice" Wix-era voice — 2A-2C / 2G / 3A

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Dispatch 2–3 working days: agrees on /shipping-and-returns/, home and the payment screens. Contradicted by the 14 pages above (7 days).
- Delivery 5–7 business days: agrees on /faq/ and /shipping-and-returns/.
- International: /faq/ and /shipping-and-returns/ say priced by destination and weight, confirmed on WhatsApp. Consistent.
- Refunds and returns: /shipping-and-returns/, /terms/ and the Black Friday returns guide agree.
- Contact: visible email contact@happypencils.in. Phone digits on the live contact page appear only in JSON-LD `telephone` and in wa.me and tel: links, which the owner rule allows. No raw digits in visible text.
- Payment: Razorpay, cards, UPI, net banking. No COD anywhere. Consistent.

## Question coverage (question bank, 43 entries)
ANSWERED 43 · PARTIAL 21 · CONTRADICTED 17 · UNANSWERED 21 (status counts are the bank's own tags; not re-verified item by item this run). New contradiction from this run: "how soon does it ship" (Paddy Toran FAQ, 7 days vs 2–3 working days). Unanswered by heading: payment methods (Low).

## Citability scorecard — products (summary; full rows in the script output)
47 products scanned. Gaps: 14 answers outside 40–60 words, 5 with a single FAQ, 3 retired products noindex (correct), 1 missing SKU (hamper), 3 mandala products with an image under 800 px.

## Citability scorecard — guides
20 guides scanned (script). Thin under 400 words: 7. Low stat density: 7. Covers and authors pass. Merge candidates still open: the two sustainable-labels/greenwashing guides.

## Redirect coverage
108 redirect lines; the script reports no dead targets. Live: /shop/desk-calendar-2024/ and /shop/mandala-books-set-with-colour-pencils/ return 301 (retired, intended).

## Live probes (ecohappy.in, from cloud, 28 Nov)
- sitemap-index 200; sitemap-0 has 82 URLs, all 200.
- Build has 90 pages; the 8 build-only URLs are /admin/, /payment/success/, /payment/failed/, /thank-you/ (all noindex, correctly off the sitemap) and retired products (noindex).
- /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot.
- /robots.txt allows all and lists the sitemap index.
- Deploy probe: live matches GitHub main build (82 sitemap URLs). Local main is 8 ahead and is not live.
- The Diwali gift-wrap post (250be5b) is live (200). The Pune Diwali-waste-spike post (83818b2) and the Black Friday returns guide (9a8e402) are in the local commits only; check their slugs against the Mac repo before probing.

## Content-queue additions
- Children's Day (14 Nov) and Christmas (13 Nov) refreshes were due before those dates; the owner push that carries them is still outstanding. Record as overdue in content-queue.
- Sankranti (14 Jan 2027): kites guide expansion, proposal due 3 Dec. Republic Day (26 Jan): tricolour flags, proposal due 15 Dec.
- Fix the 7-day shipping wording before the next festive push.

## What's already strong
FAQPage on /faq/. Product JSON-LD on all 47 product pages with shippingDetails and hasMerchantReturnPolicy. Six AI crawler user agents get 200. Retired products are noindex. No raw phone digits in visible text. Build clean at 90 pages. Consistent refund and returns policy across three pages.

## Next-action recommendation
1. Owner today: make github.com/araatrika/ecohappy private, purge growth/, reports and knowledge.md from history, and check the author emails.
2. Owner this week: reconcile the 8 local commits with GitHub main (do not push blindly), then push once. Confirm the 2–3 working-day policy so the 7-day wording fix ships in the same push.
3. Owner this week: decide on /admin/ (lock or remove), set MX/SPF for ecohappy.in before any ecohappy.in mailbox is published, and confirm the GSTIN.

## Changes since yesterday
Compared with the 27 Nov report. Repo: GitHub main moved from c15cf57 to 237956b and now also publishes daily reports (Critical, worse). Live: unchanged at 82 URLs. Shipping wording: the 27 Nov report counted about 52 pages using a broader pattern; a stricter case-insensitive check today finds 14 built pages (live spot checks confirm Paddy Toran and the flower-ban post). Device: 15 GB free (was 0), no lock files, growth files readable, 8 local commits still unpushed. New: /admin/ publicly reachable (noindex). Script counts: 0 Critical, 0 High, 64 Medium, 76 Low (27 Nov: 61 Medium, 76 Low).

Audit complete. Reply with which report-only items to fix.
