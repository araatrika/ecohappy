# Citability Audit — 2026-10-23

## Summary
Partial run. The Mac shell (device_bash) was unavailable for the whole run ("Workspace still downloading"), so there was no repo build, no git probes, no `$HOME/ehb` copy and no commit. Audit ran in the cloud on staged copies of the 47 product pages, 18 guides, 8 page files, `_redirects`, `llms.txt` and `robots.txt`. Images were not staged, so the 146 "image file missing" High findings are a staging artifact and were discarded. Live probes ran directly against ecohappy.in. Live sitemap has 79 URLs, which matches yesterday's build; AI bots get 200; llms.txt is 200; the MX problem is unchanged. Nothing was auto-fixed or committed.

## Escalations
1. **Critical, DNS (owner action, unchanged 3 days):** dns.google returns no MX record for ecohappy.in at 23 Oct run time. `hi@ecohappy.in` appears 6 times in the content and cannot receive mail. Add MX/SPF/DMARC in Netlify DNS or change the published address.
2. **Shell unavailable this run:** the Mac environment never finished downloading, so git status, `index.lock`, `git push --dry-run`, local build and the uncommitted hamper edit could not be checked. Re-check on the next run; the push credential problem from 22 Oct is not re-verified.
3. **Owner fact needed, shipping:** staged Paddy Toran content still says "ships within 7 days" while the canonical dispatch line is 2–3 working days. Product "+ ₹100 shipping" copy still to be aligned to the tiers in site.json (not re-counted this run).
4. **Owner fact needed, international / Six Senses / 100% recycled claim:** still present in staged content (`sustainable-stationery-for-luxury-resorts…` names Six Senses; `what-indias-draft-ecomark-rules…` and `can-you-trust-the-recycled-claim…` carry the 100%-recycled wording; FAQ carries "sent orders abroad"). Owner must source, reword or remove.

## Auto-fixed this run
None. No edits, no commit.

## Critical (1) / High (0 verified) / Medium (72) / Low (77)
- **[No MX record for published contact email]** — DNS — owner — 3F/3G
- Medium: 72 items in the cloud script run, almost all product description word counts (target 150–300), product image counts/Shopping-bar sizes (staging-limited, re-check on Mac), empty `seoDescription` on EcoHappyDiwaliHamper, missing SKU on the hamper, 1-FAQ products, and 8 guides under 400 words with 0–2 stats — 2A-2C / 2F / 3A
- Medium: unsubstantiated green-claim sentences in 4 guides, `pages/faq.md` ("How is Eco Happy different from a reseller…") and `pages/terms.md` ("All products are made with sustainability in mind…") — 3A-3E
- Low: 77 items, mainly product `answer` blocks under 40 words, "Wix-era voice" phrasing, 1-FAQ products, one `related` short, `retired:` markers on 5 products (for redirect check) — 2A-2G

## Fact consistency
- Dispatch 2–3 working days, delivery 5–7 business days, shipping tiers: live Shipping & Returns page matches site.json. Paddy Toran staged copy contradicts (7 days). Product "+ ₹100 shipping" line still needs the owner's confirmation of wording.
- Returns: live Shipping & Returns still says no refunds or exchanges on sold products; consistent with terms.
- International and COD: owner facts still needed.

## Question coverage
Not re-run in full this session (question-bank.md was staged but not re-mapped). Carry over yesterday's status: unanswered = COD, seed viability window, 2027 calendars/planners, Children's Day plastic-free gifts, wedding return gifts, Diwali order-by date.

## Live probes (23 Oct)
- sitemap-index.xml 200; sitemap-0.xml 79 `<loc>` entries (matches yesterday)
- /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot; FAQPage present
- robots.txt: allows all, points to sitemap-index
- /llms.txt 200; /shipping-and-returns/ 200
- Homepage title and canonical correct
- /shop/EcoHappyDiwaliHamper/: raw WhatsApp digits not found in today's fetch (reported High yesterday — re-check on Mac before closing)
- /contact/: no raw `[mailto` Wix markdown in today's fetch

## Redirect coverage
`_redirects` staged (95 lines per yesterday's count); not re-validated this run.

## Content-queue additions
Diwali is 16 days out; Children's Day is 22 days out. Due-now items (Children's Day, Diwali order-by date) carried over from yesterday. Not written to content-queue.md this run because the Mac folder was unavailable for write-back of that file (report written here instead).

## What's already strong
Live deploy still serves the 79-URL sitemap; every AI crawler tested returns 200; llms.txt and FAQPage present; policy copy agrees on dispatch and delivery numbers.

## Changes since yesterday (vs citability-2026-10-22)
- Shell unavailable this run: git, build and hamper-edit checks not performed (no change could be confirmed either way).
- Live sitemap, bot access, llms.txt and MX status: unchanged (MX still missing).
- Hamper raw-digit High from 22 Oct: not reproduced in today's live fetch; keep open until verified on the Mac.
- Product/guide content: no new cloud-side findings beyond yesterday's list.

## Proposed edits (owner approval required; NOT applied)
Carried over from 22 Oct, unchanged (see that report): hamper WhatsApp sentence; Instagram photo alt text on /about/ and /events/; "100% recycled" sentence; Six Senses sentence; product shipping line.

## Next-action recommendation
1. Owner: add MX/SPF/DMARC for ecohappy.in (or switch the published address). Critical, blocks enquiries.
2. Owner: open the Mac and confirm the shell can run again so the next run can complete the git, build and hamper checks; if the push credential issue persists, push once from the Mac with `cd ~/Documents/Araatrika/files/package/astro && git push origin main`.
3. Owner: confirm shipping wording, Paddy Toran stock, and the 100%-recycled / Six Senses / international claims.

Audit complete. Reply with which report-only items to fix.
