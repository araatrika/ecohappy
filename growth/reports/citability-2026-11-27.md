# Citability Audit — 2026-11-27

## Summary
Mode B on a clean build of the Mac repo's working tree (92 pages, 0 errors, built in /tmp because the synced folder blocks node_modules). The automated script reports 0 Critical, 0 High, 61 Medium, 76 Low and 6 Info. The AEO structure is in good shape: FAQPage on /faq/, all 47 product pages carry Product schema with shippingDetails and hasMerchantReturnPolicy, the six AI crawler user agents get 200, no phone digits in visible text, and retired products are noindex. Two problems matter more than the script counts: (1) the public GitHub repo still serves private growth files (confirmed again today, Critical); (2) about 52 pages still tell shoppers "ships within 7 days / 7 working days" against the 2–3 working-day policy (High, live). Nothing was pushed, committed or auto-fixed this run because the repo cannot push from automation and no mechanical fix was needed.

## Escalations
1. **CRITICAL — private working files are public.** `https://raw.githubusercontent.com/araatrika/ecohappy/main/growth/config.md` and `/knowledge.md` return 200 with no login. Owner: make the repo private now. Also, the Araatrika root git repo has commit c15cf57 with 133 growth/ files tracked in HEAD. Do not push that repo. Remove growth/ from history and check author emails. Claude cannot change repo visibility.
2. **High — finished work is not live and cannot be pushed from here.** The Mac repo is 8 commits ahead of origin/main (10 Nov to 23 Nov, including the Black Friday returns guide 9a8e402 and the Diwali gift-wrap post 83818b2). `git push --dry-run` returns "could not read Username for https://github.com". No lock files. Owner: run `cd ~/Documents/Araatrika/files/package/astro && git push origin main` once today.
3. **High — shipping time contradicts policy (live).** 52 pages say "ships within 7 days" or "dispatched within 7 working days", including product FAQ schema text. Canonical facts (site.json and /shipping-and-returns/): dispatch 2–3 working days, delivery 5–7 business days. Owner fact needed: is any festive item genuinely 7 days (made to order)? If not, proposed edit for each product body and FAQ: "ships within 7 days" → "dispatched in 2–3 working days". Not auto-edited (product copy).
4. **Owner fact needed — 40+ product bodies say "dispatch usually within 3 working days"** (policy says 2–3). Low. Proposed: "within 3 working days" → "in 2–3 working days". Product copy, not auto-edited.
5. **Growth state unreadable on the Mac.** config.md, question-bank.md, content-queue.md and reports/citability-2026-11-26.md return "Resource deadlock avoided" (iCloud files not downloaded). I could not reconcile against the question bank or read the config. Owner: in Finder, right-click ~/Documents/Araatrika/growth → Download Now / Keep Downloaded.
6. **Housekeeping (owner).** A zero-byte test file `growth/.wtest` was created by this run and could not be removed without delete permission. Please delete it. The repo has an untracked iCloud duplicate `tsconfig 2.json`; delete it. The sandbox disk ran full in this run; another audit today reported the Mac disk as full.
7. **Owner fact to confirm.** site.json now carries GSTIN 27BSBPK1519C1Z8 and the footer says "GST invoice available on request". The brief still lists GSTIN as pending. Confirm this is the registered GSTIN before it stays live.

## Auto-fixed this run
None. No mechanical fix was needed or safe to make without pushing. Nothing committed.

## Critical (1) / High (3) / Medium (61 script + 2 manual) / Low (76 script + 2 manual)
- **Public repo exposes growth/ and knowledge.md** — github.com/araatrika/ecohappy — owner makes private, purge history — Ops
- **8 finished commits not on GitHub; push needs owner credentials** — astro repo — owner pushes once today — Deploy
- **"ships within 7 days" on ~52 live pages** — products, FAQ schema, blogs/maharashtras-flower-ban… — align to 2–3 working days after owner check — 2E / 2G / 3A
- **Product schema missing sku** — shop/ecohappydiwalihamper — owner assigns SKU — 2E
- **Image alt missing on /, /about/, /events/** — 2F
- **Low/Medium script findings:** 42 products with answer outside 40–60 words; 18 with fewer than 3 FAQs; 16 with SEO description outside 120–160; 9 with fewer than 3 images; 7 guides thin (<400 words) with low stat density; 1 green-claim sentence on the Six Senses guide needs a source — "We've supplied sustainable stationery to Six Senses Hotels Resorts Spas" — owner to confirm the client relationship is true and citable (Medium). The greenwashing guide's quoted words are a probable false positive.
- **"Payment methods" question has no question-phrased heading** (answer exists in FAQ: Razorpay, cards, UPI, net banking) — Low

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Delivery 5–7 business days: agrees on /shipping-and-returns/ and product pages (free-shipping line is computed: free at ₹1,500 and above, matches site.json). Contradicted by ~52 pages ("7 days").
- Dispatch 2–3 working days: agrees on home, /shipping-and-returns/, /payment/success/. Product bodies say "within 3 working days" (Low).
- International: /faq/ says priced by destination and weight, WhatsApp for quote; /shipping-and-returns/ says orders have been sent abroad. Consistent.
- Refunds and returns: /shipping-and-returns/, /terms/ and the Black Friday guide agree (no refunds except defect or missing item).
- Payment: Razorpay, cards, UPI, net banking (FAQ). No COD mention anywhere (not offered).
- Contact: visible email contact@happypencils.in (289 occurrences). happypencils.in MX is Zoho (valid). ecohappy.in has no MX, but no page publishes an ecohappy.in mailbox, so no contact breaks today. Keep it that way until MX is set.

## Question coverage (11/12 seed questions answered · 0 contradicted · 1 unanswered by heading)
Answered (question-phrased heading on /faq/ or a guide): shipping cost, delivery time, international, do seed pencils grow, which seeds, sprouting time, safe for kids, custom logo lead time, GST invoice, minimum order, returns. Unanswered by heading: payment methods. The growth question bank could not be read, so the 30-question mapping was not updated (see escalation 5).

## Citability scorecard — products (summary; full rows in citability-2026-11-27-script-output.txt)
47 products scanned. Main gaps: answer length (42 outside 40–60 words), FAQ count (18 with fewer than 3), SEO description (16 outside 120–160), image count (9 with fewer than 3), SKU (1 missing), 3 retired products still need redirect safety net. Retired products carry noindex,nofollow and are absent from the sitemap, which is correct.

## Citability scorecard — guides
22 guides scanned. Thin (<400 words): 7. Low stat density: 7. Cover and author checks passed in the script run. Merge candidates (already marked in migration): the two sustainable-labels/greenwashing guides.

## Redirect coverage
Not re-run this session (the script covers it; 108 redirect lines, no failures reported). 

## Live probes (ecohappy.in, from cloud, 27 Nov)
- sitemap-index 200; sitemap-0 has 82 URLs, latest lastmod 2026-11-11 (deploy has not moved since 11 Nov).
- /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot.
- /robots.txt allows all; /llms.txt 200.
- Deploy probe: live = origin/main (11 Nov). Local work is 8 commits ahead; the build used for this audit is that local work.

## Content-queue additions
Not written: the content queue could not be read (iCloud). Add when readable: (a) fix shipping-time wording before Diwali/Christmas gifting pages get more traffic; (b) "payment methods" FAQ heading; (c) Six Senses claim source; (d) GSTIN confirmation.

## What's already strong
FAQPage schema on /faq/. 47/47 product pages with Product JSON-LD including shippingDetails and hasMerchantReturnPolicy. AI crawlers and robots open. No visible phone digits (wa.me links only). Retired products noindexed. Build clean (92 pages). Seasonal guides and the Black Friday returns guide are published with real figures.

## Next-action recommendation
1. Owner today: make github.com/araatrika/ecohappy private, then remove growth/ and private files from history (Critical).
2. Owner today: push the 8 commits once from the Mac; confirm the "7 days" wording owner decision before pushing so the fix ships in the same push.
3. Owner this week: replace "ships within 7 days" on the listed pages, add a question heading for payment methods, and source the Six Senses claim or remove it.

## Changes since yesterday
Compared with 25 Nov (26 Nov report unreadable on the Mac). Script counts unchanged (0 Critical, 0 High, 61 Medium, 76 Low, 6 Info). Repo still public (Critical unchanged). 7-day shipping wording still live, count now 52 pages. Retired products confirmed noindex (new check). ecohappy.in MX absent but no page uses that domain for mail (new note). Local-only commits still 8.

Audit complete. Reply with which report-only items to fix.
