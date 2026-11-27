# Citability Audit — 2026-11-26

## Summary
Mode B on a clean cloud build of GitHub `main` (c15cf57) with the 45 unpushed local files overlaid (92 pages, 0 build errors), plus live probes against ecohappy.in. The script reports 0 Critical, 0 High, 61 Medium, 76 Low and 6 Info, the same counts as 25 Nov. The two manual findings matter more than the counts: the public GitHub repo still publishes private working folders (Critical), and 12 live festive pages plus one blog post still say "ships within 7 days" against the 2–3 working-day policy (High). Deploy probe: the live sitemap (82 URLs) matches the GitHub `main` build. Git: no push credentials (`could not read Username`). The Mac home volume has 0 bytes free, so nothing was auto-fixed, committed or pushed on the Mac.

## Escalations
1. **CRITICAL — private working files are public.** `github.com/araatrika/ecohappy` clones and `ls-remote`s without credentials today. Main (c15cf57) still contains `growth/`, `knowledge.md`, `project_plan.md`, `skills/`, `tools/`. Owner: make the repo private now, then remove those folders by commit, decide whether to rewrite history, and review whether anything in them needs rotating (the Netlify-account email, owner phone and NIXI ticket references are visible).
2. **HIGH — shipping time contradicts policy (live).** Confirmed live today: `shop/paddy-toran/` (FAQ "Within 7 days of your order." and body), `shop/seed-rakhi-sunflower/`, `shop/ecohappydiwalihamper/`, `shop/festive-corporate-gifting/`, `blogs/maharashtras-flower-ban-and-wedding-return-gifts/`. Also in the build, still to confirm live: `shop/seed-rakhi-festive-kit/`, `shop/seed-rakhi-lady-finger/`, `shop/seed-rakhi-evil-eye-band/`, `shop/seed-rakhi-pumpkin/`, `shop/seed-rakhi-spinach-and-bittergourd/`, `shop/plantable-kites-set-of-10/`, `shop/plantable-tricolour-flags-pack-of-30/`, `shop/all-products/`. Policy page and site.json say dispatch within 2–3 working days, delivery 5–7 business days. **Owner fact needed:** does festive décor really take 7 working days? If yes, the policy page and FAQ must say so. If no, use the wording in Proposed edits A.
3. **Git divergence blocks any push.** The Mac's `origin/main` ref is stale at d48b831, so `git status` shows "8 ahead" and hides the split. Mac `main` (9a8e402) carries 8 unpushed commits. GitHub `main` (c15cf57) carries rewritten copies of several of them. Owner: from the Mac, fetch, rebase or drop duplicates, then push once: `cd ~/Documents/Araatrika/files/package/astro && git fetch origin && git rebase origin/main` (review first), then `git push origin main`.
4. **Time-sensitive content waiting on that push.** Live today (404): the Pune Diwali-spike post (16 Nov) and the Black Friday returns guide (23 Nov). Also unpublished: the Christmas refresh (d5186e3, due 13 Nov; Christmas is 29 days out), the Children's Day zero-waste expansion (d5186e3), and the Black Friday guide attribution fix (Proposed edits B).
5. **Owner facts still needed (carried over):** cash on delivery; Diwali last order date; SKU for the Diwali hamper (Medium); safety wording in the seed-pencil and Children's Day FAQs; 2027 editions decision (Desk Calendar, Sunshine and Checkerboard planners); Pawfect calendar paper; GSTIN confirmation; festive dispatch time (item 2).
6. **No MX/SPF/DMARC for ecohappy.in.** DNS-over-HTTPS MX query for ecohappy.in returned no MX answer today. Still Medium while only contact@happypencils.in is published. Owner: set up hi@ecohappy.in mail, or keep publishing the old address.
7. **Mac storage.** Home volume at 0 bytes free. No local build or local commit is possible from automation. Owner: free space on the Mac so the next run can build and commit locally. Also still in the synced folder: `rzp-key.csv` (flagged in earlier runs, not opened here).

## Auto-fixed this run
None. The script's `--fix` set has nothing mechanical left to apply (no redirect findings across 108 redirect lines, no dateModified mismatch, no categoryName drift, no missing alt that the frontmatter can fill). Every remaining finding needs owner copy, a photo, or an owner fact.

## Proposed edits (not applied; for owner approval)
- **A. Festive dispatch wording (only if the owner confirms 2–3 working days).** Paddy Toran FAQ: before "Within 7 days of your order." → after "We dispatch within 2 to 3 working days of confirmation, then delivery takes 5 to 7 business days across India." The body sentence "It ships within 7 days" on the same pages takes the same change. If the owner confirms 7 working days, the policy page and FAQ must say so instead.
- **B. Black Friday guide attribution (`src/content/guides/what-indias-black-friday-returns-say-about-gifting.md`).** Line 19: before "Yes. Flipkart's own site listed its Black Friday sale as running from 21 to 27 November 2026" → after "Yes. A retail roundup at zoutons.com lists Flipkart's Black Friday sale as running from 21 to 27 November 2026". The sentence cites zoutons.com, not Flipkart, so the attribution needs to match the source. Line 33 link text: before "[Flipkart's Black Friday sale](https://zoutons.com/...)" → after "[Flipkart's Black Friday sale, per zoutons.com](https://zoutons.com/...)".
- **C. Green claims (owner wording review, carried over).** Sustainable-stationery luxury-resorts guide: "We've supplied sustainable stationery to Six Senses Hotels Resorts Spas…" needs a dated, specific basis or softer phrasing. Greenwashing guide: "A brand that says 'eco-friendly' without saying what makes it so…" is fine as a general statement, but check each adjective-only sentence against the naming rule.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Shipping tiers (under ₹1,000 ₹100 · ₹1,000–1,500 ₹150 · above ₹1,500 free): agree on the policy page, FAQ and sampled product pages.
- Dispatch 2–3 working days: agrees on the policy page, FAQ and about 37 pages with matching wording. **Contradicted** (7 working days) on the 12 pages in Escalations item 2 and one blog post.
- Delivery 5–7 business days across India: agrees everywhere sampled.
- Returns: the policy (no refund or exchange except a genuine defect or missing item, reported within 12 hours) agrees with the Black Friday guide's summary.
- Price: Plant Me Diary ₹329 with sale ₹296 matches the product frontmatter (used in the Pune post).
- International: agrees. Priced by destination and weight, via WhatsApp.
- Raw phone digits in visible text (owner rule): none. The only occurrences are `wa.me` link targets.
- GST / GSTIN: printed on the live policy page; owner to confirm it is final.

## Question coverage (partial re-check; full re-score not run)
- "How soon does it ship?" is now CONTRADICTED on the festive product pages and the Maharashtra blog post (7 days vs 2–3 working days policy). Previously ANSWERED.
- Shipping cost, delivery time, returns, payments, bulk minimum, logo printing: ANSWERED, no change.
- International: ANSWERED on the live FAQ, consistent with the policy page.
- Cash on delivery and Diwali last order date: UNANSWERED (owner facts).
- Question→URL mapping updated in `growth/question-bank.md` (run note 2026-11-26).

## Bot reachability and deploy probe
- `/faq/` returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot user agents.
- Live `sitemap-0.xml` lists 82 URLs. The build has 92 HTML pages, the difference being the two unpublished posts and non-sitemap pages (404, admin, thank-you, payment). Live matches the GitHub `main` build, as on 25 Nov.
- The Black Friday guide and Pune post are 404 live, as expected.
- Git push dry-run: `could not read Username for 'https://github.com'`. No credentials are available to automation, so no scheduled run can push.

## Citability scorecard (summary from the script; per-page table in raw output)
Products (47): answer block outside 40–60 words on 42 findings (mostly 14–38 words, so the answer is too short rather than too long); description outside 150–300 words on 16; image under 800 px shortest side on 11; only 1–2 images on 9; fewer than 3 FAQs on 18 (single FAQ on most); missing SKU on the Diwali hamper; "make a conscious choice" Wix-era voice on 3. Photography is the largest single fix (owner).
Guides (22): thin (under 400 words) on 7; low stat density on 7; unsubstantiated green-claim sentences on 6 across 5 pages; no answer-block or description failures.
Pages: no title, description or H1 failures. Home, about and events have 3 images with missing or empty alt text.

## Redirect coverage
108 redirect lines in scope; 0 findings. Deployed `public/_redirects` is the one checked (package `netlify/_redirects` is stale).

## Content-queue additions (written to growth/content-queue.md)
- **Sankranti (14 Jan 2027), due 3 Dec:** kites guide expansion (`plantable-kites-soaring-high.md` is about 205 words with no stat) and the kites set product page (2 images, "ships within 7 days" pending owner fact). Enters the 6-week window now.
- **Republic Day (26 Jan 2027), due 15 Dec:** tricolour flags guide. The flags pack has 3 images under 800 px, and its page still says "ships within 7 days" (owner fact). Photo replacements are owner work.
- **Christmas (25 Dec):** refresh is written but unpushed; overdue since 13 Nov. Owner push.
- **Wedding season (target 31 Oct):** likely covered by the 26 Oct Maharashtra flower-ban post; queue item to mark done or keep open.

## What's already strong
Bots are all allowed and return 200. FAQ schema is present. Shipping tiers agree across the policy page, FAQ and site.json. The international line is consistent. No raw phone digits in visible text. Product schema carries merchant shipping and return fields on every product page. The Black Friday guide's statistics each carry a named source and link. The Pune post's figures are attributed to PMC and Punekar News, and its product price matches the product page.

## Next-action recommendation
1. **Owner, today:** make `araatrika/ecohappy` private on GitHub and remove `growth/`, `knowledge.md`, `project_plan.md`, `skills/` and `tools/` from it (Escalations item 1).
2. **Owner:** confirm the festive dispatch time (7 working days or 2–3) and approve Proposed edits A (Escalations item 2).
3. **Owner:** reconcile the Mac commits with GitHub and push once, so the Christmas refresh, Children's Day guide, Pune post and Black Friday guide go live before the Christmas window (Escalations items 3–4).

Audit complete. Reply with which report-only items to fix.

## Changes since yesterday (vs citability-2026-11-25)
- Unchanged: public-repo exposure (Critical), no MX, the Mac-vs-GitHub divergence, Christmas refresh unpushed, owner facts carried over.
- Expanded: the 7-day wording is now confirmed live on five pages and in the build on 12 product/festive pages plus one blog post (same set as 25 Nov; the set is stable).
- New since 25 Nov: none on the live site. Two local-only posts (Pune Diwali, 16 Nov; Black Friday returns, 23 Nov) are checked in the build and fact-checked here, and they are not live.
- Counts: script 0 Critical / 0 High / 61 Medium / 76 Low / 6 Info, unchanged. Live sitemap 82 URLs, unchanged. Bots 200, unchanged. No phone digits in visible text, unchanged.
- Git push: now reported as "no credentials" (`could not read Username`), not the 403 from 25 Nov.
- Storage: Mac home still 0 bytes free.

## Ways to win AEO this week (not auto-actioned)
- Once the owner pushes, the Black Friday returns guide is the strongest new citable asset: it has sourced, dated numbers and a clear gifting-returns answer. Fix Proposed edits B before the push so the first version an engine sees is attributed correctly.
- Add a direct two-sentence answer to the top of the Sankranti and Republic Day pages before 3 Dec and 15 Dec, since answer engines pull the first plain answer on seasonal queries.
- Replace the 7-day wording in one change, not page by page, so the engines do not see two dispatch times for the same product family.
