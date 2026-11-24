# Citability Audit — 2026-10-19

## Summary
Monday run, Mode B. Local `main` (`aeb1e72`, plus the uncommitted hamper edit described below) was built in a scratch copy at `$HOME/ehb` (`npm run build`: 86 pages, 0 errors) and audited with the script, live probes and a fact sweep. The live site is still on the pre-`38c177c` build, so the Diwali hamper page 404s and the live sitemap has 77 URLs against 78 in the build. Origin `main` has not moved since 15 Oct, and no push can happen from this machine. Two Critical items carry over: the deploy is stale for at least four days, and `ecohappy.in` still has no MX record, so the published contact address cannot receive mail. Diwali is 20 days away (8 Nov), so the hamper deploy is now urgent.

## Escalations
- **Critical, deploy stale (day 4):** live ≠ origin. Live `/shop/EcoHappyDiwaliHamper/` returns 404 (also `/assets/products/img_5194.jpeg`, which is in `astro/public`). Live sitemap 77 vs build 78; the only difference is the hamper URL. Owner: check the Netlify deploy log for builds after 15 Oct, then trigger one deploy of `main`.
- **Critical, DNS:** no MX answer for `ecohappy.in` (dns.google re-checked 19 Oct). `hi@ecohappy.in` appears 5 times on the live contact page and in mailto/JSON-LD. Owner: add MX records, or forward `hi@` to a working inbox, or name a different address.
- **Git pipeline (OS rule 6):** `HEAD...origin/main` = 2 ahead, 0 behind. Oldest waiting commit `0cdeeca` (16 Oct). No `index.lock` or `HEAD.lock`. `git push --dry-run origin main` fails with "could not read Username for 'https://github.com'", so no scheduled run can push from here. Owner push, after the deploy check: `cd ~/Documents/Araatrika/files/package/astro && git pull --rebase origin main && git push origin main`.
- **Uncommitted edit in the Mac repo (not made this run):** `src/content/products/ecohappydiwalihamper.md` has a name-whitespace fix, three `related` products added (`desk-calendar-2026`, `sunshine-planner-2026`, `paddy-toran`, `seed-rakhi-festive-kit`) and `dateModified` moved to 2026-10-18. The related links are a sensible fix, but they are not committed, so they are not in the build the owner reviewed. Owner decision: commit with the next push, or discard.
- **Owner fact needed (delivery wording):** `site.json` says "5-7 business days across India"; Shipping & Returns says "5-7 business days from dispatch" (dispatch takes 2-3 working days on top). Carried from 18 Oct, due before 22 Oct.
- **Owner fact needed (international):** FAQ says "We have sent orders to customers abroad"; no international shipping policy is published. Carried.
- **Owner fact needed (minimum order):** `plantable-kites-set-of-10` says "Minimum order: 10 units"; the FAQ says minimums are 50 and 100 units. Carried.
- **Owner fact needed (Diwali order-by date):** the 2025 corporate guide says "before the last week of October". The working date is Fri 23 Oct. Owner to confirm the logo-order cut-off. Carried.

## Auto-fixed this run
None. No file was changed and nothing was committed. The script's High items were false positives (see below), and every other finding is editorial, a fact, or a deploy issue.

## Critical (2) / High (0 real; script reported 5, all false positives) / Medium (105) / Low (168) / Info (7)
- **[No MX/SPF/DMARC]** — DNS, ecohappy.in — add MX or forward `hi@` — 3E. *Carried.*
- **[Live deploy stale]** — live vs origin `38c177c` — check the Netlify deploy log, then one deploy — 3F. *Carried, day 4.*
- **[Hamper 404 live]** — `/shop/EcoHappyDiwaliHamper/` — resolves with the deploy above; Diwali 8 Nov — 2A-2C. *Carried.*
- **[Script High, false positive] `_redirects:15` and `:47`** — the script reads the stale package file `files/package/netlify/_redirects`, which points at two removed `colour-pencils-set-of-2-boxes` targets. The deployed `astro/public/_redirects` does not contain them. The two remaining deployed flags are a query-string rule (`/shop/?sale=1`) and a wildcard (`/blogs/:splat`), both fine. Proposal: retire the package copy and point the script at `astro/public/_redirects` — 3F.
- **[Script High, false positive] hamper and mandala-book images** — the files exist under `astro/public/assets/products/…`; the script only looked in the package `assets-web`. Proposal: fix the script path — no site action.
- **[Retired product still in TOP_PRODUCTS]** — `mandala-books-set-with-colour-pencils` is retired; owner to name a replacement — 2A-2C.
- **[Hamper product gaps]** — 64-word description, no FAQs, 1 image (need ≥3), no SKU. The uncommitted edit adds related products only. Owner copy and photos — 2A-2C / 2F / 2G. *Carried.*
- **[Alt text]** — home, /about/, /events/ images have empty or missing alt. Alt text is owner copy, so this is listed, not fixed — 2F. *Carried.*
- **[Guide thinness and stat density]** — six guides under 400 words; several with 0 stats per 100 words; 7 cover images missing. Owner or writer work — 3A. *Carried.*
- **[Green-claim sentences, unsubstantiated]** — about 15 sentences in 5 guides (e.g. "A sustainable gift is one that doesn't end up in a landfill within a month", "We've supplied sustainable stationery to Six Senses…" with no named source). Rewrite needs an owner source or ledger row — 3A. *Carried.*

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Shipping tiers (Rs 100 up to Rs 1,000; Rs 150 up to Rs 1,500; free above Rs 1,500): **agree** on live Shipping & Returns and /faq/. Product `shippingDetails` on 47/47 product pages matches.
- Dispatch 2-3 working days: **agree** (Shipping & Returns, /faq/, site.json).
- Delivery 5-7 business days: **differ** in wording ("across India" vs "from dispatch"). Owner fact needed.
- Returns, refunds, exchanges: **agree** (Shipping & Returns, /faq/, /terms/ section 5). Unchanged since 4 Oct.
- Contact: `hi@ecohappy.in` on every live contact surface; no MX. Owner fact (address and MX) needed.
- Pencil body material: /faq/ says "100% recycled newspaper … seed capsule"; the Desk Calendar 2026 page says "tree-free agri-waste paper". Still contradicted across pages (carried).

## Question coverage (summary; full mapping in growth/question-bank.md)
Re-checked today: the contradiction sweep, shipping, returns, the pencil-material question and the Diwali order-by question. Other statuses carried from 18 Oct. Open: "what are the pencils made from" (CONTRADICTED), "delivery time" (PARTIAL, owner fact), "international" (PARTIAL, owner fact), "last Diwali order date" (PARTIAL, owner fact).

## Citability scorecard — products
Summary only (the full table is in the script JSON). Products: 47. Most common gaps: answers 35–37 words (target 40–60) on 10+ seed rakhi and cloth-bag products; single-FAQ products (upcycled-bedsheet, upcycled-cloth-bags-set-of-5/10, upcycled-patchwork-fabric); alt text empty on home/about/events. No new product-level regressions since 18 Oct.

## Citability scorecard — guides
Summary: 17 guides. Thin (under 400 words): 6. Low stat density: 8. Missing cover: 7. Green-claim sentences: 4 guides. The 4 guides marked for merge or redirect are unchanged.

## Redirect coverage
Deployed `astro/public/_redirects` (110 lines): no dead targets; the two wildcard/query rules are intentional. Package `netlify/_redirects` is stale and produces the false Highs above.

## Bots and reachability (live, 19 Oct)
- GPTBot: `/`, `/faq/`, `/shipping-and-returns/`, `/contact/` all 200.
- OAI-SearchBot, PerplexityBot, ClaudeBot, bingbot: `/faq/` 200.
- robots.txt: 200, `Allow: /`, sitemap-index listed.
- llms.txt: 200.
- FAQPage JSON-LD on /faq/: present.
- Raw phone digits on /contact/ visible text: none (the 12 Oct issue is gone).

## Content-queue additions
- Diwali 8 Nov: 20 days out. Order-by date 23 Oct. The hamper is missing from the live site, so the Diwali window depends on the deploy. Already in queue.
- Children's Day 14 Nov: the guide is live (12 Oct). Its FAQ and date are current.
- Next seasonal refresh due in the 6-week window (by 30 Nov): Christmas gifting guide, which needs a fresh date check. Added to growth/content-queue.md.

## What's already strong
- Shipping and returns policy is consistent across the live site, and the Product `shippingDetails` and `hasMerchantReturnPolicy` fields are on every product.
- The /faq/ FAQPage markup is live and matches the visible text.
- Every AI bot tested gets 200. robots.txt allows crawlers and lists the sitemap.
- No raw phone digits in visible text on /contact/.
- The build is clean (86 pages, 0 errors) and the local tree matches yesterday's.

## Next-action recommendation (3 items)
1. **Owner: check the Netlify deploy log and trigger one deploy of `main`** (3F). This puts the hamper live before Diwali and clears the stale-deploy Critical. Then the owner runs the single push for the 2 waiting commits plus the hamper edit, if approved.
2. **Owner: add MX records for ecohappy.in, or forward `hi@ecohappy.in`** (3E). Until then the contact address the site publishes cannot receive mail, which is Critical for both enquiries and Diwali orders.
3. **Owner: answer the three delivery and MOQ facts (delivery wording, international, minimum order) and the Diwali order-by date** (3A/2A-2C). These are the open answers most often asked by buyers, and each contradicts something live.

## Changes since yesterday (vs citability-2026-10-18)
- No change to live state: deploy still stale (hamper 404; 77 vs 78 sitemap), no MX, no push possible.
- Unchanged origin `38c177c`; local still 2 ahead (`0cdeeca`, `aeb1e72`).
- New: an uncommitted diff in the hamper product file (related products + dateModified 18 Oct) was found and reported; not committed.
- Diwali is now 20 days out (was 21).
- The script's High count is still 5, all false positives, now identified with the exact deployed-file check.
- Fact sweep: no new contradictions. Shipping consistent.

Audit complete. Reply with which report-only items to fix.
