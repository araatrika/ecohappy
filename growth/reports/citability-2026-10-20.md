# Citability Audit — 2026-10-20

## Summary
Tuesday run, Mode B (plus Mode A on the content collections). Built origin-equivalent local `main` in `$HOME/ehb` with `npm run build` (87 pages, 0 errors; the first copy hit iCloud "Resource deadlock" on offloaded files in `claude-seo/` and `.git/`, which do not affect the build). The live site is still on the pre-`38c177c` build, five days after origin moved: the Diwali hamper page 404s, and the live sitemap has 77 URLs against 79 in the build. No Git lock files. `git push --dry-run` fails for lack of GitHub credentials, so nothing can be pushed from here. Diwali is 8 Nov, 19 days away. Two Critical items carry over: the deploy is stale, and `ecohappy.in` still has no MX record. No auto-fixes were needed or made, and nothing was committed.

## Escalations
- **Critical, deploy stale (day 5):** origin `main` = `38c177c` (15 Oct); live = the pre-`38c177c` build. Live `/shop/EcoHappyDiwaliHamper/` returns 404; the build has it. Live sitemap 77 vs build 79 (the two missing URLs are the hamper and the 19 Oct Ecomark post). Owner: check the Netlify deploy log for builds after 15 Oct, then trigger one deploy of `main`. Before that, the owner must decide on the uncommitted hamper edit (see below).
- **Critical, DNS:** `dns.google` MX query for `ecohappy.in` returns no MX answer (SOA only), re-checked 20 Oct ~03:35 UTC. `hi@ecohappy.in` is still on the live contact page and in mailto links. Owner: add MX records, forward `hi@` to a working inbox, or name a different address.
- **Git pipeline (OS rule 6):** `HEAD...origin/main` = 3 ahead, 0 behind. Oldest waiting commit `0cdeeca` (16 Oct). No `index.lock` or `HEAD.lock` present. `git push --dry-run origin main` fails with "could not read Username for 'https://github.com'", so no scheduled run can push. Owner push, after the deploy check: `cd ~/Documents/Araatrika/files/package/astro && git pull --rebase origin main && git push origin main`.
- **New, High, owner copy (raw phone digits):** the hamper page's visible text contains "+91 94220 62333" ("Message us on WhatsApp at +91 94220 62333 with the quantity…"). Owner rule (19 Sep): no raw phone digits in visible text. Proposed edit (not applied, it is copy): "Message us on WhatsApp at +91 94220 62333 with the quantity…" → "Message us on WhatsApp (button below) with the quantity…", keeping the `wa.me` link. Owner to approve.
- **Uncommitted edit in the Mac repo (not made this run):** `src/content/products/ecohappydiwalihamper.md` — name whitespace fix, four `related` products added, `dateModified` 2026-10-14 → 2026-10-18. Same as 19 Oct. Owner decision: commit with the next push, or discard. Note: `dateModified` moved without a substance change in the rendered copy — it should move only if the related links count as substance (OS rule 9).
- **New, owner check (Ecomark post, `3ed7a27`, 19 Oct, unpushed):** the guide states "our newspaper pencils and recycled paper notebooks are made from 100% recycled material, with nothing else blended in." That is a product-material claim with a number but no ledger row or certificate on file. Owner to confirm it is accurate and provable before it goes live. Separately, a web check confirms a draft Ecomark notification for paper and paperboard exists (June 2026); the exact G.S.R. number, the 8 June date and the 7 Aug comment-close date were not confirmed in the snippets returned. Owner or editor to check the primary notification before the post ships.
- **Owner fact needed (delivery wording):** `site.json` "5–7 business days across India" vs Shipping & Returns "5–7 business days from dispatch" (dispatch 2–3 working days on top). Carried from 18 Oct.
- **Owner fact needed (international):** FAQ "We have sent orders to customers abroad"; no international shipping policy published. Carried.
- **Owner fact needed (minimum order):** `plantable-kites-set-of-10` "Minimum order: 10 units" vs FAQ MOQ 50/100. Carried.
- **Owner fact needed (Diwali order-by date):** suggested Fri 23 Oct; owner to confirm the logo-order cut-off. Carried.
- **Owner fact needed (pencil material):** FAQ says "100% recycled newspaper … seed capsule"; the Desk Calendar 2026 page says "tree-free agri-waste paper". Still contradicted. Carried.

## Auto-fixed this run
None. Every remaining finding is copy, a fact, a photo, or a deploy/DNS issue, which the rules keep out of the auto-fix list. Nothing committed.

## Critical (2) / High (1 new + 1 carried) / Medium (78) / Low (169) / Info (6)
- **[No MX/SPF/DMARC]** — DNS, ecohappy.in — add MX or forward `hi@` — 3E. *Carried, day 9+.*
- **[Live deploy stale]** — live vs origin `38c177c` — one deploy of `main` after checking the Netlify log — 3F. *Carried, day 5.*
- **[Raw phone digits in visible text]** — `/shop/EcoHappyDiwaliHamper/` (build) — proposed copy edit above — 2A-2C. *New.*
- **[Hamper 404 live]** — `/shop/EcoHappyDiwaliHamper/` — resolves with the deploy above; Diwali 8 Nov — 2A-2C. *Carried.*
- **[Hamper product gaps]** — 64-word description, no FAQs, 1 image (need ≥3), no SKU, `seoDescription` empty, 116-char description. Owner copy and photos — 2A-2C / 2F / 2G / Sprint 0. *Carried.*
- **[Ecomark guide, new]** — `guides/what-indias-draft-ecomark-rules-mean-for-eco-friendly-paper.md` — cover missing; owner verification of the "100% recycled" product claim and the draft-notification facts before publish — 3A. *New, not yet live.*
- **[Alt text]** — home, /about/, /events/ images empty or missing alt. Owner copy — 2F. *Carried.*
- **[Guide thinness and stat density]** — six guides under 400 words; several with 0 stats per 100 words; seven cover images missing. Writer or owner work — 3A. *Carried.*
- **[Green-claim sentences, unsubstantiated]** — about 15 sentences across 5 guides plus the FAQ and terms (script Medium). Rewrite needs an owner source or ledger row — 3A. *Carried.*
- **[Answer length, FAQ count]** — several product answers 15–37 words; upcycled bedsheet, cloth bags (5 and 10) and upcycled patchwork have a single FAQ. — 2A-2C / 2G. *Carried.*
- **[Retired product still in TOP_PRODUCTS]** — `mandala-books-set-with-colour-pencils` — owner to name a replacement — config. *Carried.*

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Shipping tiers (Rs 100 up to Rs 1,000; Rs 150 up to Rs 1,500; free above Rs 1,500): agree on live Shipping & Returns and /faq/. Product `shippingDetails` in the build matches.
- Dispatch 2–3 working days: agree.
- Delivery 5–7 business days: differ in wording. Owner fact needed.
- Returns, refunds, exchanges: agree (Shipping & Returns, /faq/, /terms/).
- Contact: `hi@ecohappy.in` on every live contact surface; no MX. Owner fact needed.
- Pencil body material: /faq/ "100% recycled newspaper … seed capsule" vs Desk Calendar 2026 "tree-free agri-waste paper". Still contradicted. Owner fact needed.
- New: Ecomark post's "100% recycled material" for pencils and notebooks: not yet contradicted anywhere live; needs owner confirmation before it ships.

## Question coverage (summary; full mapping in growth/question-bank.md)
Carried from 19 Oct, with the Ecomark guide added as a candidate answer for "what is 'eco-friendly' paper" once it ships. Open: "what are the pencils made from" (CONTRADICTED), "delivery time" (PARTIAL, owner fact), "international" (PARTIAL, owner fact), "last Diwali order date" (PARTIAL, owner fact), "Diwali hamper" (live 404 until deploy).

## Citability scorecard — products
Summary (full table in the script JSON at `$HOME/audit-2026-10-20.json` on the device, not saved to growth). Products: 47. Most common gaps: answers 15–37 words on upcycled bedsheet, upcycled cloth bags (5 and 10), upcycled patchwork; one FAQ each on those four. Photos under 800 px on 8 products (mandala books, customised seed pencils 50, mandala book). No new product-level regressions since 19 Oct.

## Citability scorecard — guides
Summary: 18 guides (one new since 19 Oct: the Ecomark post, 1,077 words, stat density in range). Thin (under 400 words): 6. Low stat density: 7. Missing cover: 8 (includes the new Ecomark post). Green-claim sentences: 4 guides.

## Redirect coverage
Deployed `astro/public/_redirects`: no dead targets. The script's two redirect Highs from the stale package `netlify/_redirects` did not appear this run. Package copy still stale; retire it (3F).

## Bots and reachability (live, 20 Oct, cloud probe)
- GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot: `/faq/` all 200.
- `/`, `/faq/`, `/shipping-and-returns/`, `/contact/`, `/blogs/`: 200. `/shop/EcoHappyDiwaliHamper/`: 404 (deploy stale).
- robots.txt 200, llms.txt 200.
- MX for ecohappy.in: none.

## Build and deploy checks
- Build: `$HOME/ehb` (from the working tree, which includes the uncommitted hamper edit): 87 pages, 0 errors.
- Live sitemap 77 URLs; build 79. Diff: hamper and Ecomark post.
- Live vs build visible text on sampled pages: differs as expected (stale origin).
- Phone digits: none in live visible text; one occurrence in the build's hamper page (above).

## Content-queue additions
- Diwali 8 Nov: 19 days out. Hamper live-404 until deploy. Order-by date suggested 23 Oct (owner to confirm). Already in queue (overdue since 27 Sep).
- Children's Day 14 Nov: publish-by 3 Oct, still no page (per queue). Carry.
- No new queue entries added this run; no new seasonal window opened inside 6 weeks other than those above.

## What's already strong
Bot access is open on every AI crawler tested. Shipping and returns facts agree across the live site and the build. The new Ecomark guide is well-sourced and specific. The contact page shows no raw phone digits live. Redirects on the deployed file are clean. The build is green.

## Changes since yesterday (vs citability-2026-10-19.md)
- Origin main unchanged at `38c177c` (15 Oct). Live unchanged, still the pre-`38c177c` build. Deploy stale: day 5 (was day 4).
- New local commit `3ed7a27` (19 Oct, Ecomark guide), unpushed. Local main now 3 ahead of origin (was 2).
- Hamper uncommitted edit unchanged (dateModified 18 Oct); now flagged for the `dateModified` substance question.
- New High: raw phone digits on the hamper page (build only).
- New owner checks: Ecomark "100% recycled" claim; Ecomark draft-notification details.
- Script totals: Medium 78 (was 105), Low 169 (was 168), Info 6 (was 7). Medium count fell because the script now reads the right path for images and the stale-redirect false positives no longer appear.
- Not due: weekly SERP scan (Sundays). The citability cadence is Mon + Thu pre-launch; this Tuesday run is on the daily cadence set after the site went live.

## Next-action recommendation
1. Owner: check the Netlify deploy log and trigger one deploy of `main` (`38c177c` plus, if approved, the hamper edit). This is the single biggest item: it puts the hamper live 19 days before Diwali and clears the 404. Owner: 3F.
2. Owner: add MX records for ecohappy.in, or forward `hi@` to a working inbox, or name a different address. Owner: 3E.
3. Owner: approve or reject the hamper phone-digit copy edit and the hamper `dateModified` change; then do the `git pull --rebase && git push` once, so the Ecomark post and the hamper fix go live together. Owner: 2A-2C.

Audit complete. Reply with which report-only items to fix.
