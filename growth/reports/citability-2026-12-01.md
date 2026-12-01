# Citability Audit — 2026-12-01

## Summary
Mode B on a clean cloud build of the public GitHub main (237956b, 90 pages, 0 build errors), plus live probes of ecohappy.in (82 sitemap URLs, all 200, identical to the build's sitemap). The script reports 0 Critical, 0 High, 64 Medium, 76 Low and 6 Info; the manual checks add one Critical and two High. The Critical is the same as the last four days: the public GitHub repo still serves growth/, knowledge.md, project_plan.md, skills/ and tools/ to anonymous clients. Nothing was committed, pushed or auto-fixed this run: the Mac home volume reports 0 bytes free, the local repo has 8 unpushed commits that do not reconcile with GitHub main, and there is no push credential from automation. Deploy probe: live sitemap matches the GitHub main build (no drift).

## Escalations
1. **CRITICAL — private working files are public (unchanged, now day 4+).** Anonymous clone of github.com/araatrika/ecohappy succeeds, and raw URLs for growth/config.md, knowledge.md and project_plan.md return content. Owner: make the repo private today, remove growth/, reports/, knowledge.md, project_plan.md, skills/ and tools/ by commit, then decide whether history needs rewriting and whether the owner email, phone and NIXI references in those files need rotating. Claude cannot change repo visibility.
2. **HIGH — local work is not live and does not reconcile.** Mac local main = 9a8e402, 8 commits ahead of the stale origin ref (d48b831). GitHub main (237956b) does not contain them, and it has a different "audit: fix 11 Nov site audit items" commit (607d622) that overlaps local a664936 and 69a6c61. A plain push will probably conflict. Owner: do not push until the histories are reconciled (review the 8 commits against GitHub main and cherry-pick what is missing). Push dry-run from automation: no credentials.
3. **HIGH — shipping time contradicts the policy on live pages (owner fact needed to confirm wording).** The canonical policy on /shipping-and-returns/ and in the site data is dispatch in 2 to 3 working days. Live pages still say otherwise: /shop/paddy-toran/ ("usually dispatched within 7 working days", "Within 7 days of your order" in the FAQ schema), /blogs/maharashtras-flower-ban-and-wedding-return-gifts/ ("it ships within 7 days"). The built site has 13 pages with "within 7 days" or "7 working days" wording, including seed-rakhi-sunflower, seed-rakhi-festive-kit, seed-rakhi-lady-finger, seed-rakhi-evil-eye-band, seed-rakhi-pumpkin, seed-rakhi-spinach-and-bittergourd, plantable-kites-set-of-10, plantable-tricolour-flags-pack-of-30, ecohappydiwalihamper, festive-corporate-gifting and the all-products list.
4. **HIGH — unevidenced claim on live pages.** /shipping-and-returns/ and /faq/ say "we ship worldwide and have shipped to all seven continents". The owner's 18 Oct answer was "priced by destination and weight"; the all-continents claim has no source. Local commits 69a6c61 and d5186e3 already remove it, but they are not on GitHub main.
5. **Environment:** Mac home volume 0 bytes free. No local build (cloud build used), no local commit, no report write to the Mac unless the device commit succeeds (see run output).

## Auto-fixed this run
None. Reasons: no writable disk on the Mac, no push path, and the open fixes are all either owner-approved wording or a history reconciliation.

## Critical (1) / High (3) / Medium (64 script) / Low (76 script)
- **[Public repo serves private working files]** — github.com/araatrika/ecohappy main — make private and remove by commit — Ops (owner)
- **[Shipping time contradicts policy]** — shop/paddy-toran, the festive and seed-rakhi product pages, blogs/maharashtras-flower-ban… — change "within 7 days" to "dispatched within 2 to 3 working days" — Sprint 2A/2G (owner approves wording)
- **[Unevidenced "all seven continents" claim]** — shipping-and-returns, faq — delete the claim (already done locally in 69a6c61/d5186e3) — Sprint 3B
- **[Local work unpushed and diverged]** — repo — reconcile 9a8e402 against 237956b before any push — Sprint 3F
- **[Image alt text missing]** — home, /about/, /events/ — add alt text (owner/editorial) — Sprint 2F
- **[Product schema missing sku]** — shop/ecohappydiwalihamper — add SKU — Sprint 2E
- **[Thin guides and low stat density]** — five guides under 400 words (embracing-sustainability-…-2025 342w, how-small-businesses-…-carbon-footprint 357w, international-zero-waste-day 230w, plantable-kites-soaring-high 205w, sustainable-stationery-for-luxury-resorts 120w) plus stat-light guides — expand with sourced numbers — Sprint 3A
- **[Named-client claim needs evidence]** — sustainable-stationery-for-luxury-resorts-across-the-globe — "We've supplied sustainable stationery to Six Senses Hotels Resorts Spas…" needs the owner to confirm the client relationship or remove it — Sprint 3B (owner fact)
- **[Green-claim sentences]** — the-truth-about-sustainable-products… (quoted greenwashing examples, likely acceptable) and the Six Senses guide — check the wording against ASCI/CCPA — Sprint 3A

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Dispatch time (2–3 working days): policy page agrees. Contradicted by paddy-toran, the seed-rakhi products, festive pages, ecohappydiwalihamper and the flower-ban post (High, above).
- Delivery across India (5–7 business days): agrees across shipping page and FAQ.
- International shipping ("priced by destination and weight"): agrees. Contradicted by the "all seven continents" claim (High, above).
- Contact: no raw phone digits in visible text on any of the 90 built pages (passes). MX record for ecohappy.in: none (published contact is still contact@happypencils.in, so Medium).
- Owner fact needed: cash on delivery, Diwali last order date, Pawfect calendar paper line, safety wording in the seed-pencil and Children's Day FAQs.

## Question coverage (not fully re-scored this run)
The shipping, delivery and international questions were checked against the canonical facts above. The full question-bank re-score (43 entries) was not run this session. Carry the open items into the next full run.

## Citability scorecard — products (summary)
Products: 47. Medium-level gaps are concentrated in alt text on the home/about/events images, a missing SKU on the Diwali hamper, and the shipping wording above. Build and schema checks: Product schema present on product pages; offers match frontmatter in the spot checks.

## Citability scorecard — guides
Five guides under 400 words; several with 0–2 sourced numbers per 100 words; the answer blocks were not re-checked line by line this run.

## Redirect coverage
108 redirect lines in the package; the deployed /_redirects is the one to check (the package copy is stale). No dead targets found in the deployed file in the last run. Not re-verified this run.

## Live probes (ecohappy.in, 1 Dec 2026, from cloud)
- sitemap-index.xml 200; sitemap-0.xml 82 URLs; live URL list identical to the GitHub main build's sitemap (deploy probe passes).
- AI crawlers on /faq/: GPTBot 200, OAI-SearchBot 200, ClaudeBot 200, PerplexityBot 200, Google-Extended 200, bingbot 200.
- robots.txt 200, allows all, points to sitemap-index.xml. llms.txt 200. /faq/ serves FAQPage JSON-LD.
- MX for ecohappy.in: none (DNS-over-HTTPS query returns no MX answer).
- GitHub main = 237956b (unchanged since 28 Nov). Local main = 9a8e402, 8 ahead of stale origin ref, 0 behind.
- Git locks: a 0-byte .git/objects/maintenance.lock (20 Nov) is still present; not removed.

## Changes since yesterday (vs citability-2026-11-28)
- No change to GitHub main (237956b) or local main (9a8e402).
- Critical (public repo) and High (shipping wording, reconciliation) still open. Nothing newly resolved.
- Script counts unchanged in kind: 0 Critical, 0 High in the script; 64 Medium (was 64), 76 Low, 6 Info.
- New in this run: the "all seven continents" claim is confirmed live on /shipping-and-returns/ and /faq/ and is recorded as its own High.

## Content-queue additions
- Christmas and Children's Day refreshes are already committed locally (d5186e3) but not live; they need the owner push after reconciliation.
- Seasonal: Diwali is past (8 Nov); Christmas and New Year gifting windows open in December. Check the Christmas guide is live from GitHub main, not only from the local commit.

## What's already strong
- All six AI crawlers get 200. robots.txt allows all bots.
- Sitemap and build are in parity; the live site serves the GitHub main build.
- No raw phone digits in visible text on any built page.
- Build passes with 0 errors (90 pages).

## Next-action recommendation
1. Owner: make araatrika/ecohappy private today, remove growth/, knowledge.md, project_plan.md, skills/ and tools/ by commit, and check whether anything needs rotating (Critical).
2. Owner: approve the shipping wording change (2–3 working days) for the seven or so live pages named above, then reconcile the 8 local commits with GitHub main before any push (High).
3. Owner: confirm or remove the Six Senses client claim and the "all seven continents" line; add a sourced number to each of the five thin guides (Sprint 3A).

Audit complete. Reply with which report-only items to fix.
