# Citability Audit — 2026-10-13

## Summary
Mode A + B (fresh build of committed HEAD `aa07b21` in $HOME/ehb, 85 pages, 0 errors; live probed directly). Live ecohappy.in still serves the `b1f472d` build, which is the expected state: `aa07b21` (Children's Day blog post) is committed locally and waiting for the owner's push. The live sitemap has 76 URLs, which matches the build minus noindex pages and the unpushed post. All 18 AI and search crawler checks returned 200, robots.txt allows crawling, and llms.txt is live. The one Critical finding is unchanged: ecohappy.in still has no MX record, so hi@ecohappy.in cannot receive mail. Nothing qualified for a mechanical auto-fix, so this run made no commit.

## Escalations
- **Owner action (Critical), DNS:** no MX, SPF or DMARC for ecohappy.in (checked via dns.google at run time). hi@ecohappy.in appears in the site's mailto links and the Organization schema. Until the record exists, enquiries reach contact@happypencils.in through forms only.
- **Owner action, git push:** one commit waiting: `aa07b21` "content: add blog post on Children's Day gifts beyond the toy aisle" (weekly automation, Mon 12 Oct). Please run `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. Children's Day is 14 Nov, and the post currently 404s live. Pushing this once today fits the once-a-day deploy policy.
- **Owner check, uncommitted Mac change:** `src/layouts/BaseLayout.astro` has an uncommitted 13-line inline script that forwards Netlify Identity invite/recovery tokens from the home page to /admin/. It is not from the audit. Please review, then commit or discard it. It is not included in this audit.
- **Owner action, live payments:** Razorpay keys are present (create-order answers 400 "Invalid request body" to a non-JSON probe, which is the correct response when keys are set). No real order has been placed end to end yet. The live test order should be done by the owner.
- **Owner facts still needed (carried from 11–12 Oct, not re-answered):** "ships within 7 days" on Paddy Toran, the kite set, the Pawfect calendar, the seed rakhis and festive pages, versus "dispatch 2–3 working days" site-wide; the FAQ claim "We have sent orders to customers abroad"; the desk-calendar paper; COD; seed shelf life; Diwali order-by dates; plus which under-Rs 500 items to feature in the corporate Diwali answer (proposal 76).

## Auto-fixed this run
None. Every candidate needs owner copy, an owner fact, or a DNS change. No commit was made.

## Critical (1) / High (2 real, 1 script false positive) / Medium / Low
- **[Published email cannot receive mail]** — DNS, ecohappy.in — add an MX record (or forward hi@ to a working inbox), then SPF and DMARC — 3E. *Carried from 11 Oct; re-verified 13 Oct.*
- **[Raw phone digits in visible text]** — `/contact/` — the visible label of the "Pune workshop" phone card reads "+91 94220 62333" (`tel:+919422062333` link). Owner rule of 19 Sep is no raw digits in visible text (JSON-LD telephone is allowed). Proposed change, owner to approve: link text `+91 94220 62333` → `Call our Pune team`; keep the `tel:` href. File: `src/pages/contact/index.astro`. — 3E. *New to the rule; carried from 12 Oct.*
- **[Script false positive — NAP]** — audit script flags `pages/contact.md` "NAP does not match site.json". `contact.md` has no address block. The visible address on /contact/ and the footer match the canonical identity block byte-for-byte. Fix the script, not the page. — audit tooling.
- **[Redirect Highs]** — the script's two redirect Highs come from the stale `files/package/netlify/_redirects`. The deployed file is `astro/public/_redirects` and is the one that matters. — tooling, carried from 12 Oct.
- **Medium (108 script findings, grouped):** 27 product descriptions are 112–149 words against a 150–300 target (Jagruti's voice, editorial). About 14 products have fewer than 3 images or an image under 800 px (Shopping bar). About 30 product answers are 15–39 words against a 40–60 target. Many products carry 1–2 FAQs against a 3–5 target. These are copy and photography items for the owner. None were auto-fixed.
- **Low (165 script findings):** mostly the same answer-length and FAQ-count items, plus "Wix-era voice" phrasing on about 5 product pages (e.g. "make a conscious choice", "eco-conscious") and retired-product workflow notes. Editorial, not auto-fixed.

## Deploy and pipeline probes
- **Deploy freshness:** live sitemap 76 URLs. The build has 85 pages; the difference is 9 noindex/utility pages (admin, payment result, thank-you, 4 retired shop pages, and desk-calendar-2024) plus the one unpushed post. Live carries the expected `noindex,nofollow` on the retired pages. Not stale.
- **Netlify forms:** live `data-netlify` markers are gone from /contact/ and a product page (0 found this run), so the forms appear registered. Confirm with one test enquiry from /contact/ (owner-approved).
- **Git pipeline:** `.git/index.lock` and `HEAD.lock` absent. HEAD is 1 ahead of origin/main, 0 behind, with 1 uncommitted file on the Mac (BaseLayout, see Escalations). The dry-run push was not re-run because the owner pushes manually; it failed on credentials in earlier runs.
- **Crawler reachability:** GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot each got 200 on /, /faq/ and /shop/.
- **robots.txt:** `User-agent: *` / `Allow: /`, sitemap listed. **llms.txt:** 200.
- **Checkout:** create-order answers 400 to a non-JSON body (keys set). No valid body was sent, so no Razorpay order was created.
- **Merchant fields:** sampled product offers carry `shippingDetails` and `hasMerchantReturnPolicy`.
- **FAQ schema:** /faq/ has a FAQPage block.

## Fact consistency (canonical facts → status)
- Shipping tiers (Rs 100 to 1,000, Rs 150 to 1,500, free above) — pages agree with site.json. Not re-swept in full this run.
- Delivery: "5–7 business days across India" on 38 product pages versus "dispatch 2–3 working days" in the FAQ and Shipping & Returns — **still contradicted**, owner fact needed.
- "Ships within 7 days" on five product and seasonal pages — **still contradicted**, owner fact needed.
- International shipping: FAQ says orders have been sent abroad — **unconfirmed**, owner fact needed.
- Contact email: hi@ecohappy.in — **published but no MX** (Critical).
- Phone: WhatsApp and tel link agree on +91 94220 62333 — **visible digits on /contact/** (High, above).
- GST: visible GSTIN in the footer and invoice logic agree with the 12 Oct fix.

Full-sweep caveat: this run carried the fact table and question coverage forward from the 11–12 Oct full sweeps; it did not re-read all 43 question-bank rows.

## Question coverage
Carried forward from 11 Oct (43 questions · 19 answered · 14 partial · 3 contradicted · 7 unanswered). Not re-run this morning. The two contradictions most likely to affect buyers are the delivery-time and the international-shipping questions above.

## Citability scorecard — products
Summarised. Script output is in `citability-2026-10-13-raw.txt`. Verdicts: 46 products audited. Common gaps: answer length (about 30 under 40 words), FAQ count (about 25 with 1–2), images (about 14 under 3 or under 800 px). Strong: all products have a SKU, Product schema with offers, and shippingDetails.

## Citability scorecard — guides
17 guides. 4 are marked redirects or merges (Info, no content check). Cover gap on guides is the accepted no-stock-photo policy. The new Children's Day post passed the script's green-claim and length checks.

## Redirect coverage
95 redirect lines on the script. Fixed-path redirects 83/83 resolve to 301 → 200 (11 Oct probe; not re-run in full today). Dead targets: none flagged after excluding the stale netlify/_redirects file.

## Content-queue additions
- Diwali (8 Nov) is 26 days away and inside the 6-week window. Open items: 63a ("a little over four weeks away", now stale), 56k ("a little over a month away", stale since 8 Oct), 70 and 68 (facts), 76 (under-Rs-500 items). Owner picks needed.
- Children's Day (14 Nov): post committed in `aa07b21`, awaiting push.
- Wedding guide due 31 Oct; Christmas refresh by 13 Nov (51 and 74 first); Sankranti look-ahead from 22 Oct.

## Changes since yesterday (vs citability-2026-10-12)
- Live origin unchanged at b1f472d; no new deploy since 12 Oct.
- One new local commit: aa07b21 (Children's Day post; build 85 pages, 0 errors).
- Critical unchanged (MX). High unchanged (visible phone digits). One new script false positive (contact.md NAP).
- Checkout keys still present; no end-to-end test yet.
- Crawler and robots checks unchanged (all 200).
- Script raw count 280 (12 Oct: 311), mainly from the removed "Our Impact" and stale items.

## What's already strong
Bot access is clean on every AI crawler. Sitemap is in sync with the build. Organization, Product and FAQ schema are present and match visible text where checked. Merchant shipping and return fields are present on products. Retired products are noindexed. The identity block is consistent across footer, schema and the contact page.

## Next-action recommendation
1. Owner: run `git push origin main` once today so the Children's Day post (aa07b21) goes live before the 14 Nov window. Tie: 3F.
2. Owner: add the MX record for ecohappy.in (or forward hi@ to a working inbox), then SPF and DMARC. Tie: 3E. Critical until done.
3. Owner: answer the delivery-time and international-shipping facts so the FAQ, Shipping & Returns and 38 product pages can say one thing. Tie: 2G and 3E.

Audit complete. Reply with which report-only items to fix.

## Fix-all pass (same day, after owner request "fix all")
- **Fixed:** `/contact/` visible label changed from raw digits to "Call our Pune team" (tel: link kept). Commit `b6018ac` (audit:). Verified: 0 raw digits in visible text; scratch build clean (85 pages).
- **Fixed:** audit script NAP check no longer flags contact.md for a missing address (the address is rendered from site.json by the template). Script High count now 0. Backup of the old script at $HOME/audit-backup.py.
- **Repo state:** owner has since pushed (origin/main = `b1451b3`, which includes `b6018ac` and the BaseLayout Netlify Identity forwarder). Local `f9922cb` (copy change: "hand-made by women-led team" → "packed in Pune") is 1 commit ahead, owner-authored, not pushed.
- **Stale .git/HEAD.lock** from my commit removed after the owner approved delete permission for the Araatrika folder. No lock present now.
- **Not fixed, needs owner:** MX/SPF/DMARC for ecohappy.in (DNS, Critical); delivery-time and international-shipping facts (FAQ and 38 product pages contradict site-wide dispatch text); Razorpay live test order; Medium/Low copy items (description length, answer length, image count, FAQ count, Wix-era phrasing) need owner-approved wording and photos, not guesses.
