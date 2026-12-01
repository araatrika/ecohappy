# Eco Happy Knowledge Base
**Last Updated:** 16 September 2026  
**Project:** ecohappy.in (Wix → Astro migration)  
**Owner:** Jagruti Khabiya Jain  
**Status:** Migration complete, content enhancement phase

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Brand Identity](#brand-identity)
3. [Product Catalog](#product-catalog)
4. [Migration Details](#migration-details)
5. [Technical Architecture](#technical-architecture)
6. [Content Strategy](#content-strategy)
7. [Key Decisions](#key-decisions)
8. [Known Gaps](#known-gaps)

---

## Version Log

Daily log of what actually changed on the site and in content, in plain prose. Full detail lives in `growth/content-queue.md`; this is the short version.

### 2026-09-18

First entry in this log, so it covers everything since the Astro build started on 17 Sep 2026. Code and design: after the initial scaffold and admin CMS setup, fixes and features landed steadily: a product-grid layout bug and mobile image overflow were fixed, trust-badge icons and hover-to-zoom were added, a trademark mark and GST-invoice scaffolding went in (GSTIN itself still pending from the owner), the shop was rebuilt as category-first browsing with impact calculators, and the brand was redesigned twice, first to a forest-green Appointed/Brown Living palette with a new Customisation page and live testimonial marquee, then overnight into the 18th with a unified two-typeface system, a restructured nav, Gifting split into Corporate vs Seasonal & Informal, and rebuilt About, Events and Blogs pages. The About rebuild also removed a fabricated "Our Impact" numbers graphic in favour of an honest explainer, a judgement call (not an explicit instruction) that still needs the owner's sign-off. The build is clean at 78 pages with 0 errors, the citability audit sits at 235 findings with 0 Critical/High, and one new file (`src/data/instagram-posts.ts`) is currently uncommitted in the site repo.

Content: the 12 guides were reorganised into 3 blog categories with 4-5 FAQs added to each, testimonials now show a verified 4.8-star/157-review aggregate instead of unverifiable per-review star counts, a real @araatrika Instagram photo was added to the About and Events pages, roughly 591 stray em dashes were swept out sitewide, and a new weekly scheduled task now writes and audits one blog post every Monday (skipping weeks with nothing verified to publish), alongside this daily log task.

Still open with the owner: the photography list, the Google Business Profile rename plus a matching LinkedIn update, an unanswered point 5 from her 17 Sep message, creating the Netlify/Razorpay accounts and buying the domain (deliberately saved for last), sending the GSTIN, and signing off on three overnight judgement calls: the About page's impact-numbers removal, the Instagram photo choice, and the decision to skip stock photography entirely. A dedicated blank-space screenshot audit and extending the infographics-over-text pass to the remaining pages are also still open.

### 2026-09-19

Site and code: Friday's session (the 18th) closed with a real multi-post Instagram slider (three genuine @araatrika photos replacing the old single static photo on About and Events) plus compact "More on our Instagram" blocks on Home, Customisation, the Blogs index and both gifting pages, followed same-day by a fix for a layout bug where the slider's duplicate loop track wasn't set to display:contents. Next came enquiry forms and lead capture (Netlify Forms, no new accounts needed, activates once the site deploys) on Contact, Customisation and both gifting pages; a durable "orders" record on checkout; and a branded, printable HTML invoice that opens automatically after a verified Razorpay payment (still showing an honest "GST registration in progress" note until the owner sends the GSTIN). Checkout now also collects buyer name, email, phone and address before opening Razorpay, since nothing was collected before, and two real bugs found while building this (missing CSS on the new buyer-details form, a stale pre-rebrand green in the checkout's theme colour) were fixed in the same pass. Citability audit sits at 241 findings, still 0 Critical (the 2 "High" findings are the same pre-existing sandbox DNS artifact, not a real site issue). Today the local git history was connected to a real GitHub repo (araatrika/ecohappy) via a merge, and a Netlify account and team (araatrikamakes) now exist; the GitHub-to-Netlify auto-deploy connection is still in progress. The owner also agreed to a new standing rule: deploys are capped at once a day, with a day's changes batched, built and verified locally first, then pushed together, to conserve Netlify's free-tier build-minute limit.

Content: nothing new since the 18th. The weekly blog-writing task runs Mondays and hasn't fired again yet.

Still open with the owner: the photography list, the Google Business Profile rename plus a matching LinkedIn update, her unanswered point 5 from the 17th, the GSTIN, and sign-off on three judgement calls (the About page's impact-numbers removal, the Instagram photo choices, and skipping stock photography). Also now open: finishing the GitHub-to-Netlify connection before the site can actually deploy. In passing today, two of the owner's questions were answered: what happens if something breaks with no Claude session running (Netlify's own rollback UI and the GitHub commit history both work independently), and Netlify vs. Cloudflare Pages (staying on Netlify for now, since Cloudflare has no Forms equivalent and its Workers runtime isn't a drop-in for the existing Netlify Functions/Razorpay setup).

### 2026-09-20

Site and code: the rest of the 19th's session, after the GitHub merge and Netlify team setup already covered in the last entry, went into repo cleanup and a batch of smaller fixes. Two hygiene issues turned up from the GitHub push itself: the `claude-seo` skill folder had been committed as a broken git submodule reference and was untracked, and the `public/assets` symlink (which doesn't survive a real git push) was replaced with real committed image files. On the product side, the mandala books with colour pencils bundle was retired and colour pencils dropped from that line, a new "For Artists" category was added, and shipping now charges a real tiered rate. The impact calculator gained a no-JS fallback, and the homepage picked up real partner/client logos (Times of India, Marriott, Westin, TCS, Infosys, Google, Meta) plus honest trust stats, followed by quick fixes to the nav's active-link highlight (it read as a permanent tab pill) and to the partner logos' colour rendering. The footer logo and social icons were replaced with real assets and the visible phone number was removed from the footer. The owner's GSTIN was also added, along with an expanded return policy and review count. No new commits are dated today, and the repo has no uncommitted changes.

Content: nothing new; the weekly blog-writing task hasn't fired again since it was last logged.

Still open with the owner: the photography list, the Google Business Profile rename plus a matching LinkedIn update, her unanswered point 5 from the 17th, sign-off on the three earlier judgement calls (the About page's impact-numbers removal, the Instagram photo choices, and skipping stock photography), and finishing the GitHub-to-Netlify auto-deploy connection. The GSTIN item can now come off this list, since it was added today.

### 2026-09-21

No changes since 2026-09-20 — no new commits on the astro site (still at `2c2a8e4`, dated 19 Sep), no uncommitted changes in the repo, and no new entries in `growth/content-queue.md` or `growth/design-log.md` (both last touched 18 Sep). The same items remain open with the owner: the photography list, the Google Business Profile rename plus a matching LinkedIn update, her unanswered point 5 from the 17th, sign-off on the three earlier judgement calls (the About page's impact-numbers removal, the Instagram photo choices, and skipping stock photography), and finishing the GitHub-to-Netlify auto-deploy connection.

### 2026-09-22

Site and code: no new commits since 2026-09-20 — the repo is still at `2c2a8e4` (the mandala-books/shipping change logged previously), and git status shows nothing new except the draft described below.

Content: the weekly blog task ran sometime after the last daily check and drafted a new guide, "What India's New Plastic Rules Mean for Corporate Gifting" (dated 21 Sep, about 1,075 words, full FAQ block, cross-linked to the impact calculator and the corporate gifting range), and a citability-audit pass was run against it (a temp audit report for it sits in `growth/reports/`). Unlike previous weeks, though, the post was never committed to git or logged in `growth/content-queue.md` — it reads as a finished draft, but the automation stopped short of publishing it, so it needs a manual look to either finish shipping it or find out why that run didn't complete.

Still open with the owner: the photography list, the Google Business Profile rename plus a matching LinkedIn update, her unanswered point 5 from the 17th, sign-off on the three earlier judgement calls (the About page's impact-numbers removal, the Instagram photo choices, and skipping stock photography), and finishing the GitHub-to-Netlify auto-deploy connection. New today: deciding what to do with the uncommitted plastic-rules draft above.

### 2026-09-23

Site and code: nothing new on the design/feature side today — the repo's only new commit since the 20th is the content one below, and `git status` is clean with nothing uncommitted.

Content: yesterday's uncommitted plastic-rules draft is now finished and shipped. `66520d6`, "What India's New Plastic Rules Mean for Corporate Gifting," is committed and logged in `growth/content-queue.md`. It passed a fresh build (80 pages, 0 errors), the humanize-writing guardrails (scored 1/100 on the AI-likeness check, no em dashes or curly quotes), and the citability audit after one fix (added a concrete figure to an unsubstantiated "eco-friendly" claim in the opening); the only remaining flag is the same already-known "no cover image" gap shared with three other guides. The Monday-to-Tuesday delay turned out to be an extended connection drop to this Mac (roughly 18:00 UTC Mon 21 Sep to 08:25 UTC Tue 22 Sep) — the owner got two push notifications during the outage, and a stale `.git/index.lock` plus a Vite cache EPERM error were cleared before the commit went through. Not pushed to Netlify yet, per the standing once-a-day deploy policy.

Still open with the owner: the photography list, the Google Business Profile rename plus a matching LinkedIn update, her unanswered point 5 from the 17th, sign-off on the three earlier judgement calls (the About page's impact-numbers removal, the Instagram photo choices, and skipping stock photography), and finishing the GitHub-to-Netlify auto-deploy connection. Yesterday's open item about the uncommitted draft is now resolved.

### 2026-09-24

Site and code: one new commit landed since yesterday's entry, `e61cead`, made late on the 23rd (18:05 UTC) after that entry had already been logged. A live-site citability audit that afternoon (`growth/reports/citability-2026-09-23.md`) found 1 Critical and 5 High issues, and this commit fixed everything fixable in code: two product pages with shipping claims that contradicted the real policy ("free shipping pan India," "7-10 day delivery") were corrected, a duplicated paragraph removed, dead redirects to a retired product retargeted, FAQPage schema now generates from the visible FAQ text, the Terms page's lingering "Happy Pencils" name replaced with Eco Happy, retired products are noindexed and dropped from the sitemap, redirect chains shortened to point straight at `/blogs/`, product offers now carry `shippingDetails`/`hasMerchantReturnPolicy`, new FAQ answers were added (shipping cost, delivery time, international orders, seed varieties, sprouting time), and meta title/description lengths were fixed on 7 pages. Git status is clean.

Content: nothing new — `growth/content-queue.md` hasn't been touched since the 22nd's plastic-rules post.

Still open with the owner: two new items surfaced by Tuesday's audit couldn't be fixed in code and need her input — the Critical one is that hi@ecohappy.in has no MX record and cannot actually receive mail, despite being published on the FAQ, footer, schema and llms.txt (needs an email setup and an MX record in Netlify DNS); the other is that international shipping terms are undocumented even though international Razorpay payments were just enabled, so the site can't yet say whether, where or at what cost it ships abroad. Everything from previous days is still open too: the photography list, the Google Business Profile rename plus a matching LinkedIn update, her unanswered point 5 from the 17th, sign-off on the three earlier judgement calls (the About page's impact-numbers removal, the Instagram photo choices, and skipping stock photography), and finishing the GitHub-to-Netlify auto-deploy connection.

### 2026-09-26

Site and code: one commit landed since the last entry, `c701a77`, made on the morning of the 24th (09:18 UTC) — after that day's entry had already been logged, and no entry was logged on the 25th, so it is new to this log despite the date. It hardens the Razorpay checkout: orders under Rs 1 are now rejected with a clear error instead of an opaque failure (a guard against a bad catalogue price), a 401 from Razorpay (wrong or mixed test/live keys) now returns its own clear message instead of being lumped in with other failures, generic order-creation errors return 500 instead of 502, the payment-signature check now uses a constant-time comparison instead of a plain equality check (closes a timing side-channel), and cancelling the payment popup now shows a reassuring "payment cancelled, nothing was charged" message instead of silently clearing the status line. Nothing else has changed in the repo since — no further commits, and git status is clean.

Content: nothing new — `growth/content-queue.md` is still last touched on the 22nd and `growth/design-log.md` on the 18th; the weekly blog task hasn't fired again since the plastic-rules post.

Still open with the owner: the photography list, the Google Business Profile rename plus a matching LinkedIn update, her unanswered point 5 from the 17th, sign-off on the three earlier judgement calls (the About page's impact-numbers removal, the Instagram photo choices, and skipping stock photography), finishing the GitHub-to-Netlify auto-deploy connection, setting up an MX record so hi@ecohappy.in can actually receive mail, and documenting international shipping terms now that international Razorpay payments are enabled.

### 2026-09-27

No changes since 2026-09-26 — no new commits on the astro site (still at `c701a77`, dated 24 Sep), no uncommitted changes in the repo, and no new entries in `growth/content-queue.md` (last touched 22 Sep). The weekly blog task hasn't fired again since the plastic-rules post. The same items remain open with the owner: the photography list, the Google Business Profile rename plus a matching LinkedIn update, her unanswered point 5 from the 17th, sign-off on the three earlier judgement calls (the About page's impact-numbers removal, the Instagram photo choices, and skipping stock photography), finishing the GitHub-to-Netlify auto-deploy connection, setting up an MX record so hi@ecohappy.in can actually receive mail, and documenting international shipping terms now that international Razorpay payments are enabled.

### 2026-09-28

No changes since 2026-09-26 — no new commits on the astro site (still at `c701a77`, dated 24 Sep), no uncommitted changes in the repo, and no new entries in `growth/content-queue.md` (last touched 22 Sep). The weekly blog task hasn't fired again since the plastic-rules post, and the Claude Project brief hasn't been updated since 19 Sep. The same items remain open with the owner: the photography list, the Google Business Profile rename plus a matching LinkedIn update, her unanswered point 5 from the 17th, sign-off on the three earlier judgement calls (the About page's impact-numbers removal, the Instagram photo choices, and skipping stock photography), finishing the GitHub-to-Netlify auto-deploy connection, setting up an MX record so hi@ecohappy.in can actually receive mail, and documenting international shipping terms now that international Razorpay payments are enabled.

### 2026-10-01

Site and code: two commits turned out to be new to this log, both dated 28 Sep but made after that day's entry had already run. `105cc56` is that morning's citability-audit auto-fix (llms.txt refresh, two over-long titles shortened, one old-domain link corrected) and is still unpushed — the automation has no GitHub credentials, so the owner needs to push it herself. `959c52a` is the weekly blog post (see Content). Separately, the GitHub-to-Netlify connection that was "in progress" in recent entries is now confirmed live: `araatrika/ecohappy` (main) deploys straight to Netlify, matched exactly as of 28 Sep. Nothing has changed in the repo since `959c52a`.

Content: the weekly blog task published "The 70% Textile Recovery Number Behind Your Gift Bag" (Sustainability & Greenwashing Guides), built on the Ministry of Textiles finding that India recovers roughly 70% of its textile waste overall but a much lower share of post-consumer waste. Cross-linked to the impact calculator and the upcycled cloth bags page; clean 81-page build, citability-clean apart from the same no-cover-image gap several other guides already share. `content-queue.md` has nothing dated after 28 Sep.

Still open with the owner, most urgent first: ecohappy.in is on registry serverHold and isn't resolving (flagged by the 28 Sep audit) — the live site, robots.txt, sitemap, llms.txt and hi@ecohappy.in are all unreachable until she finishes Spaceship's .IN/NIXI verification, which also stops the overdue Diwali corporate-gifting guide (re-targeted for 3 Oct) from being visible anywhere once it's written. Also waiting: pushing `105cc56` to GitHub, two policy contradictions (the returns-window mismatch, and "made to order" vs "ships from stock"), a missing Privacy Policy page, a proposed 2-line fix for the homepage's broken "Dispatched in" line (needs approval, outside the audit's auto-fix scope), documenting international shipping terms, and some buyer-facing facts (COD, seed shelf life, bulk lead times, Diwali last-order date). Carried over: the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-02

Site and code: one commit turned out to be new to this log, `00bfac9`, dated 1 Oct (07:28 UTC) but made after that day's entry had already run. It's a small mechanical fix from the daily citability audit: the "For Araatrika" sign-off on the 2025 positive-environmental-news guide still linked to the old www.happypencils.in domain (now points home, the same fix already applied to another post on 28 Sep), and a stray trailing hyphen in that guide's title was removed. Verified with a clean 81-page build; not pushed to Netlify yet, per the standing once-a-day deploy policy. Git status is clean, nothing else uncommitted.

Content: no new blog post since the 28 Sep textile-recovery piece; the weekly task's next run is Monday 5 Oct. Later on 1 Oct (also after that day's entry), the audit's fuller manual read added a fresh batch of gaps to `content-queue.md` instead of auto-fixing them: the Pawfect Pet Desk Calendar page contradicts itself in several places (pre-order vs. ships-from-stock, two different paper-material claims, an unlinked "20% of sales" donation line, and a photo-submission instruction pointing at the still-unreachable hi@ecohappy.in); the 2027 calendar/planner stocking decision is now live since October is the ordering window; and roughly 20 more vague green-claim lines plus a handful of schema/template issues were written up as specific before/after proposals in `growth/reports/citability-2026-10-01.md` (proposals 12 and 20-38) for a future pass.

Still open with the owner, carried forward: ecohappy.in's registry serverHold (still blocks the live site and the overdue Diwali guide), the 2027 calendar/planner call, the Pawfect Pet Calendar contradictions above, the two policy contradictions (returns-window, made-to-order vs ships-from-stock), the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-03

Site and code: one commit turned out to be new to this log, `17b7dff`, dated 2 Oct (03:45 UTC) but made after that day's entry had already run. It's a mechanical fix from that morning's citability audit: the FAQ page's visible "Last updated: 23 September 2026" line is now also written into the FAQPage schema's dateModified field (previously blank), so the structured-data date matches what visitors see; no visible text changed. Verified with a clean 81-page build. Local main is now 4 commits ahead of GitHub (`105cc56`, `959c58a`, `00bfac9`, `17b7dff`) — still waiting on the owner to push, since the automation has no GitHub credentials. Git status is otherwise clean (a stale `.git/index.lock` was noticed in the repo during today's check and is worth clearing by hand before the next commit, though it didn't block anything today).

Content: no new blog post; the weekly task's next run is Monday 5 Oct. The 2 Oct citability audit (also after that day's entry) added a fresh batch of findings to `content-queue.md` rather than auto-fixing them: a "reforestation" overclaim and a duplicated-word typo on the plantable coasters page, six product descriptions still naming the "Home & Travel" category retired back on 17 Sep, the Christmas post's donation line (a dead charity link and a mismatched donation-percentage figure versus the Pawfect calendar page), and two product titles with stray spaces/hyphens — all written up as specific proposals for a future pass. One site-monitor alert (a WhatsApp link flagged as invalid on the Contact page) was checked and didn't reproduce. A new question-bank row was also added (the Diwali logo-order cutoff date).

Still open with the owner, most urgent first: ecohappy.in's registry serverHold, which began 27 Sep, is still unresolved as of the 2 Oct check — the live site, checkout and hi@ecohappy.in stay unreachable until she finishes Spaceship's verification, and Diwali (8 Nov) is about five weeks out. Also waiting: pushing the 4 queued commits once that's sorted, Children's Day content (due today, 3 Oct, not started — no owner facts needed, a candidate for Monday's blog run), the Christmas refresh (now inside its 6-week window), the 2027 calendar/planner stocking call, the Pawfect Pet Calendar contradictions, the returns-window and made-to-order/in-stock mismatches, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-04

Site and code: no changes since yesterday's entry — the astro repo is still at `17b7dff` (2 Oct), still 4 commits ahead of GitHub (`c701a77`, 24 Sep) with nothing new pushed, and git status is clean.

Content: no new blog post; `growth/content-queue.md` is still last touched 3 Oct, and the weekly blog task's next run is tomorrow, Monday 5 Oct.

Today's scheduled site audit (report-only, nothing deployed or changed) surfaced two new things on top of an otherwise unchanged picture: a leftover `.git/index.lock` file, left behind by yesterday's automated runs, now blocks every new commit on the Mac, including tomorrow's weekly blog post, until the owner deletes it; and the .IN registry's public WHOIS record now shows the registrant's state as Madhya Pradesh, worth checking against the owner's Aadhaar address since a state mismatch is exactly the kind of discrepancy NIXI originally flagged. Everything else the audit found matches recent days: ecohappy.in is still on registry hold (day 8), checkout still can't take payments because the Razorpay live keys were never added to Netlify, hi@ecohappy.in still has no mail records, and the 4 locally-committed-but-unpushed fixes are now 6 days old. A handful of already-known-category issues (a few more vague green claims, a missing Privacy Policy page, a Terms typo) were written up for the first time today, but none are new problems on the site, just newly noticed ones.

Still open with the owner, most urgent first: moving the NIXI/registry hold forward (now with the WHOIS state-mismatch to check), deleting the stale git lock before tomorrow's blog run, adding the Razorpay keys in Netlify and then pushing the 4 waiting commits, deciding the hi@ecohappy.in email fix, confirming whether tomorrow's post should be the overdue Children's Day guide, and a growing pile of copy decisions (packaging/plastic-free wording, the toothbrush bristle material, the pet-calendar donation claim, three products' "plantable" wording, the refund-window conflict, made-to-order vs in-stock, and the Privacy Policy page). Carried over unchanged: the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-05

Site and code: two commits landed since yesterday's entry, both dated 4 Oct but made after that entry ran, and both owner-approved responses to the 4 Oct site audit. `1a9d1a5` works through a long list of copy fixes: Paddy Toran, the Upcycled Diary A5 and the Travel Kit lose their "plantable, plastic-free" claims in favour of what each product actually is (the Travel Kit keeps planting help for its pencils only); the Pawfect calendar and Christmas post lose the unverified "20% of sales" donation claim, the dead adoptdontshop.in link, the donation ribbon and the "Pre-order" label; every "plastic-free packaging" claim comes out sitewide (44 product FAQs, homepage, About, key features, the plastic-rules post), since packaging only avoids plastic when it can, with the homepage and About now saying so plainly; a batch of other vague or unmeasured green claims (unspecified water and fabric savings, "zero trees cut," "100% biodegradable," "reforestation" and similar) are dropped from product pages, along with "plastic-free" specifically from the toothbrush, travel kit, seed pens, laptop sleeve and scrub pads; the Terms returns section now matches Shipping & Returns (no returns, refunds or exchanges except defects or missing items); Shipping & Returns now explains that some products ship from stock while bulk and customised orders are made to order; and Paddy Toran gets a real 7-day lead time. `57395e6` is a small follow-up that fixes a Terms typo ("Users gree" to "Users agree") and points the Terms contact line at `/contact/` instead of the old www.happypencils.in domain. Both verified on clean 81-page local builds. Local main is now even with GitHub, 0 ahead and 0 behind, so the commits that had been queued waiting on a push since early October are evidently through, and since today's two commits landed cleanly, the stale git lock flagged yesterday is evidently cleared too. Git status is otherwise clean.

Content: nothing new in `growth/content-queue.md` since the 28 Sep textile-recovery post. Today is Monday, when the weekly blog task runs at 04:00 UTC, but nothing from it has shown up in git or the content queue as of this morning's check; it may still be running, may skip the week, or may land later in the day as it has before.

Still open with the owner: today's commits resolve most of yesterday's copy-decision pile (packaging/plastic-free wording, the three products' plantable wording, the pet-calendar donation claim, the refund-window and made-to-order/in-stock conflicts, and the Terms typo are all done). Left from that list: the toothbrush bristle-material question and the still-missing Privacy Policy page. Carried forward unchanged: the ecohappy.in registry hold and its WHOIS state-mismatch, whether Razorpay's live keys have been added in Netlify, the hi@ecohappy.in mail/MX fix, whether today's blog post should take the Children's-Day-adjacent angle flagged yesterday, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-06

Site and code: two commits turned out to be new to this log, both dated 5 Oct but made after yesterday's entry had already run. `ec70dbf` (09:41 UTC) is that morning's citability-audit auto-fix, adding stock and packaging facts to llms.txt. `4a5ba7b` (17:23 UTC) is Monday's weekly blog post, which hadn't shown up yet when yesterday's entry was written and landed later in the day as that entry flagged it might. Local main is now 2 commits ahead of GitHub, held back pending the owner adding Razorpay's live keys to Netlify so one push can cover both. No new commits since, and git status is clean.

Content: the weekly blog task published "Can You Trust the 'Recycled' Claim on Your Diwali Gift?" (Sustainability & Greenwashing Guides), built on a Redseer festive-season retail-growth figure reported by The Week and Sunita Narain's Down To Earth column on how India's EPR plastic-recycling data resists outside verification. It argues buyers can't audit a "recycled content" claim on gift packaging, so the useful question this festive season is whether the packaging was ever plastic to begin with; cross-linked to the impact calculator, a bulk seed-pencils page, the corporate gifting page and the 22 Sep plastic-rules post. Verified on a clean 82-page build and passed the humanize-writing check at 0/100 AI-likeness; its own citability pass flagged only the familiar no-cover-image gap several other guides already share. The run hit the same known Vite-cache EPERM error seen before (cleared after requesting delete permission) and a brief MCP disconnect to the Mac that didn't require redoing any work.

Still open with the owner, most urgent first: ecohappy.in's registry serverHold is unchanged since 27 Sep (day 9 as of yesterday's audit) and still blocks the live site, checkout and hi@ecohappy.in; checkout still can't take real payments because Razorpay's live keys were never added to Netlify, which is also what's holding back the 2 queued commits above; and hi@ecohappy.in still has no MX record, with the stopgap of publishing contact@happypencils.in instead still unactioned. Yesterday's audit also turned up a fresh round of vague green-claim wording across several posts and pages plus a stock-wording mismatch on the Pawfect calendar, now written up as proposals awaiting a batch fix, and Diwali (8 Nov) is inside its five-week runway. Carried over unchanged: the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-07

Site and code: one commit turned out to be new to this log, `18f1348` (6 Oct, 14:06 UTC), made after yesterday's entry had already run — it's the second Diwali blog post (see Content). Local main is now 3 commits ahead of GitHub (`ec70dbf`, `4a5ba7b`, `18f1348`), still unpushed per the standing once-a-day deploy policy. No other commits since, and git status is clean.

Content: that commit is a second, user-requested Diwali post, "Diwali Gifts and Hampers: Why Eco-Friendly Matters" (`/blogs/diwali-gifts-and-hampers-why-eco-friendly-matters/`, Seasonal & Festive Gifting), asked for directly by the owner the day after the automated weekly post, covering eco-friendly gifting for both individuals and corporates. It argues that a packaging choice repeated across a corporate order moves from a personal decision to a regulatory one, grounded in Nagpur's post-Diwali waste-collection data, a Feb 2026 NITI Aayog municipal-waste report, and India's SEBI/BRSR and Companies Act CSR disclosure rules; cross-linked to the impact calculator, the Sunshine Hamper product, both gifting pages, the 22 Sep plastic-rules post and the earlier sustainable-gifts guide. Passed the humanize-writing check (1/100 AI-likeness) and the citability audit after fixing two flagged green-claim sentences by naming the material (seed paper); the only remaining finding is the familiar no-cover-image gap shared with other guides. Verified on a clean 83-page build.

Still open with the owner, carried forward unchanged: ecohappy.in's registry serverHold and the Razorpay live-keys/Netlify step needed before a real push, the hi@ecohappy.in MX record, the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-08

Site and code: one commit landed since yesterday's entry, `e8bb6eb` (7 Oct, 03:49 UTC) — the daily citability audit's own auto-fix, removing a Wix-leftover line on the Pencil Box product page claiming prices include pan-India shipping, which contradicted the real tiered shipping rates in site.json and the Shipping & Returns page. Verified on a clean 83-page build; git status is otherwise clean. The bigger news isn't from today's commits, though: the latest site-monitor audit shows the .IN registry's serverHold was actually lifted on 6 Oct at 18:50 IST, and the owner's own 19:15 IST push that evening put the llms.txt update and the 5 Oct blog post live, so ecohappy.in has actually been resolving for real visitors and crawlers since the day before yesterday's entry assumed otherwise. The second Diwali post (`18f1348`) and today's Pencil Box fix (`e8bb6eb`) were both made after that push and are still sitting locally, unpushed. Going live also turned a few known gaps into live problems: checkout still can't take real payments (Razorpay's live keys were never added to Netlify), hi@ecohappy.in still can't receive mail, Netlify doesn't yet appear to be collecting the enquiry-form submissions, the 5 Oct blog post mis-credits a cost figure to the CPCB instead of CSE, and two copies of the retired "Our Impact" graphic with fabricated numbers are still downloadable from the live site.

Content: nothing new — no blog post since the two Diwali guides already logged on 5 and 6 Oct. The weekly blog task's next run is Monday, 12 Oct; the content queue flags Children's Day (past its ideal publish-by date, needs no owner facts) as the likely pick.

Still open with the owner, most urgent first: Razorpay's live keys and the hi@ecohappy.in MX record (both now hitting real visitors, not a future live site), checking why Netlify Forms isn't collecting enquiries, the CPCB/CSE credit fix and deleting the two leftover "Our Impact" graphic files, then pushing the two waiting commits once that's sorted. Carried forward unchanged: the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-09

Site and code: no new commits since yesterday's entry; the astro repo is still at `e8bb6eb` (7 Oct). A fresh `git fetch` today confirms local main and GitHub main are identical (0 ahead, 0 behind), so the two commits described as "still sitting locally, unpushed" in yesterday's entry have in fact already gone out, and that item is resolved. Git status is clean: an initial check flagged LICENSE and netlify.toml as modified with "Resource deadlock avoided" read errors, but a retry showed no diff at all, so that was a passing filesystem hiccup, not a real change. The stale `.git/index.lock` first noticed in yesterday's audit is still sitting in the repo, now about a day old (created 8 Oct, 04:35 UTC); it did not block today's checks, but the owner should delete it before the next commit.

Content: nothing new in `growth/content-queue.md` since the second Diwali post logged 7 Oct. The weekly blog task's next run is Monday, 12 Oct; the content queue still points to Children's Day as the likely pick.

Still open with the owner, most urgent first: adding Razorpay's live keys in Netlify and fixing the hi@ecohappy.in MX/SPF record (both now affecting real visitors on the live site); yesterday's audit traced the Netlify-forms gap to form detection not being turned on in Netlify's dashboard, so that is now a concrete owner step rather than just "investigate why." Also still open: deleting the stale git lock, the CPCB-vs-CSE credit fix on the 5 Oct recycling post, and removing the two leftover "Our Impact" graphic files. Carried forward unchanged: the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-11

Site and code: no changes since the 9 Oct entry — the astro repo is still at `e8bb6eb` (7 Oct), a fresh fetch shows local main and GitHub main identical (0 ahead, 0 behind), and git status is clean. No daily audit or log activity of any kind appears to have run on 10 Oct, so this entry picks up straight from the 9th.

Content: no new blog post, but the 9 Oct citability audit itself landed in `content-queue.md` roughly fifteen minutes after that day's log entry was already written, so three findings never made it into this log until now. The Desk Calendar 2026 product page names two different papers in its own description ("tree-free agri-waste paper" vs "100% recycled newspaper and cotton pulp"), 21 live plantable products share one generic template answer that names no specific material or plantable part, and the Christmas and 2025-news posts are signed "For Araatrika, Abhishek Menon" while their author schema still credits Jagruti — all report-only findings, nothing auto-fixable, sitting as proposals in `citability-2026-10-09.md` awaiting the owner's facts.

Still open with the owner, most urgent first: Razorpay's live keys in Netlify and the hi@ecohappy.in MX/SPF fix (both affecting real visitors), the stale `.git/index.lock` from 8 Oct (now 3 days old and will block Monday's weekly blog commit until deleted), the CPCB-vs-CSE credit fix on the 5 Oct post, the two leftover "Our Impact" graphic files, who actually wrote the Christmas/2025-news posts (new today), the Desk Calendar material conflict (new today), the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-12

Two commits landed since the last entry, both dated 11 Oct. `fcc9c3a` ("Fix audit items, add payment result screens, rebuild contact page") adds dedicated `/payment/success/` and `/payment/failed/` screens for each Razorpay outcome, rebuilds the Contact page to replace the old broken Wix markdown, removes the sitewide hover-zoom that had been covering the address text, deletes the unverified "Our Impact" infographic and an unused About image, and fixes a batch of copy/data issues flagged in recent audits -- the Desk Calendar material conflict, the Christmas/2025-news post author sign-offs (now crediting Jagruti), CSE/CPCB wording on the 5 Oct recycling post -- plus assorted search/schema fixes. `b1f472d` reworks invoicing so a GST "Tax Invoice" is only issued when the buyer supplies their own well-formed GSTIN at checkout; everyone else gets a plain receipt. Both commits are now actually pushed -- `git fetch` shows local `main` and `origin/main` identical at `b1f472d` -- so the "committed locally, not pushed" status carried in the last two entries is resolved, and the stale `.git/index.lock` flagged since 8 Oct is gone too. Still uncommitted: an inline redirect added to `BaseLayout.astro` so Netlify Identity's invite/recovery/confirmation links (which land on the site root with the token in the URL hash) forward to `/admin/` with the hash intact.

Content: no new blog post; `growth/content-queue.md` is unchanged since the 6 Oct Diwali post. Today is the weekly blog automation's scheduled day (Mondays 04:00 UTC), which hadn't fired yet as of this check.

Still open with the owner, most urgent first: Razorpay's live keys and the hi@ecohappy.in MX/SPF/DMARC fix; sign-off on the 11 Oct batch's behaviour (payment-result screens, new Contact copy) and on the new GST-invoice logic; the GSTIN itself, still pending so the invoice and footer GST lines stay gated. Carried forward unchanged: the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-15

Site and code: four commits landed since the 12 Oct entry. `aa07b21` (12 Oct) is Monday's weekly blog post (see Content). `b6018ac` and `f9922cb` (13 Oct) are copy fixes — the Contact page now says "Call our Pune team" instead of showing raw phone digits, and the unverifiable blanket "hand-made by women-led team" claim was replaced sitewide with "packed in Pune." `b1451b3` (13 Oct) finishes the inline redirect flagged as uncommitted in the last entry, so Netlify Identity's invite/recovery links now land on `/admin/` correctly — and the admin panel then got real use: on 14 Oct a product was published straight to GitHub through the Decap CMS for the first time ("Eco Happy Diwali hamper," commit `8ad637a`, authored by the Netlify Identity account rather than made on the Mac). Commits through `b1451b3` are confirmed pushed to GitHub; `f9922cb` is still local-only. Because the CMS commit and the Mac's commit both branched from `b1451b3`, local main and GitHub main have now diverged by one commit each way and will need a merge before the next push. Today's citability audit also caught real problems on that new CMS product page: unquoted frontmatter dates that break the GitHub build, literal escaped markdown (`\*\*`, `\-`) showing on the page instead of bold text and bullets, an in-stock-vs-bulk conflict, and a "handcrafted by women" claim echoing the kind of unverifiable labour claim just removed sitewide two days earlier — all written up in `content-queue.md` as owner items. (`growth/design-log.md` could not be read this check — a recurring filesystem deadlock on this bridge, not a site issue.)

Content: the weekly blog task published "Children's Day Gifts That Go Beyond the Toy Aisle" (Seasonal & Festive Gifting), anchored on a PIB/Drishti IAS update on India's toy-export growth and BIS safety certification rather than a generic angle, cross-linked to five product pages, both gifting pages and the impact calculator. Passed the humanize-writing and citability checks after one green-claim fix, verified on a clean 85-page build, committed as `aa07b21`. The run also hit a 10+ minute on-device shell outage and the familiar Vite-cache/lightningcss install quirks, both cleared without affecting the post itself.

Still open with the owner, most urgent first: pushing commit `5802c5a` (see addendum below) so GitHub's build actually goes green; her call on delivery wording and the international-shipping FAQ claim (both due before 22 Oct); Razorpay's live keys and the hi@ecohappy.in MX/SPF/DMARC fix; sign-off on the 11 Oct batch (payment screens, Contact copy) and the new GST-invoice logic; the GSTIN itself. Carried forward unchanged: the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

Addendum, later the same day: the owner asked to fix the Diwali-hamper issues above right after this entry was written. Local main merged cleanly with the admin-panel commit `8ad637a` (no conflicts -- different files), then `5802c5a` quoted both dates, un-escaped the CMS's literal `\*\*`/`\-` markdown into real bold text and bullets, changed `availability` from InStock to MadeToOrder to match every other bulk/customisable product, and replaced "made with love by women artisans" / "handcrafted by women" with the same "packed in Pune by Eco Happy's women-led team" wording `f9922cb` already established sitewide. Also applied the citability auditor's two mechanical `--fix` suggestions (real image dimensions, `categoryName` aligned to site.json's canonical value) and added the product to `netlify/functions/data/products.json`, which had no entry for it at all, so checkout could not have looked up its price server-side until now. Verified clean on an 86-page build and a re-run of the audit, which now shows only ordinary new-product content gaps for this item (no SKU yet, no FAQs, only 1 image, a short description) -- real facts and photos still needed from the owner, nothing fabricated to fill them. Not pushed: this automation has no GitHub credentials, so `5802c5a` sits ready locally until the owner pushes it herself, same as every previous push in this project.

### 2026-10-16

Site and code: three commits landed on 15 Oct, after that day's log entry was already written, all generalizing the Diwali-hamper fix so future CMS-added products won't need the same hand-fixing. `c047b34` fixes the actual root cause: the content schema now accepts unquoted as well as quoted dates (Decap's datetime widget writes dates unquoted, which Astro's YAML parser had been turning into a `Date` object the schema rejected), name/slug/SKU are trimmed consistently end to end, and `/admin`'s config now validates slugs as lowercase-and-hyphens, offers categoryName as a dropdown of real category names, and edits product/guide bodies as raw markdown rather than the rich-text editor that had been escaping `**`/`-` into literal backslashes. `b879977` makes SKU, specs and description required fields in `/admin` with real guidance text -- the gap that let the hamper publish without any of them -- and adds FAQ auto-generation from each product's own existing facts (shipping tier, dispatch time, availability, bulk/customisable flags, material) wherever no hand-written FAQ already covers that topic, taking the hamper from zero FAQs to four. `38c177c` then cleaned up a duplication problem the audit would otherwise have flagged: identical FAQ answers (the returns line, a shipping tier, a WhatsApp reply) were repeating verbatim in structured data across dozens of pages; FAQ-building moved to a shared module that now emits only each product's unique answers in FAQPage schema and links the generic ones to the page that owns them, cutting schema FAQ items from 270 (88 distinct, up to 47x duplicated) to 78, all distinct, with the FAQs shoppers actually see unchanged. All three are confirmed pushed -- local main and origin/main are identical at `38c177c` -- so the "sits ready locally until the owner pushes" status on `5802c5a` noted in the 15 Oct entry is resolved. Git status is otherwise clean, nothing uncommitted.

Content: no new blog post or content-queue activity since the 15 Oct entry; the two owner decisions logged that day -- the delivery-wording call and the international-shipping FAQ claim, both due before 22 Oct -- are still open.

Still open with the owner, most urgent first: the delivery-wording and international-shipping decisions above; Razorpay's live keys and the hi@ecohappy.in MX/SPF/DMARC fix; sign-off on the 11 Oct batch (payment screens, Contact copy) and the GST-invoice logic; the GSTIN itself. Carried forward unchanged: the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-17

Site and code: one commit turned out to be new to this log, `0cdeeca` (16 Oct, 06:50 UTC), made after that day's entry had already run. It's a small accessibility fix from the daily audit: product-thumbnail images were rendering with an empty alt attribute even though the hero image and the JS image-swap already used the frontmatter alt text; thumbnails now use that same text, so every product image has a real text alternative. No copy, price or schema change. No further commits have landed since, and git status is clean.

Content: no new blog post or content-queue activity since the 15 Oct citability-audit entry; the two owner decisions logged that day -- the delivery-wording call and the international-shipping FAQ claim, both due before 22 Oct -- are still open.

Still open with the owner, most urgent first: the delivery-wording and international-shipping decisions above; Razorpay's live keys and the hi@ecohappy.in MX/SPF/DMARC fix; sign-off on the 11 Oct batch (payment screens, Contact copy) and the GST-invoice logic; the GSTIN itself. Carried forward unchanged: the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-18

Site and code: one commit landed since the 17 Oct entry, `aeb1e72` (17 Oct, 12:48 UTC) -- a mechanical fix from that day's citability audit, adding a missing SEO title to the Diwali hamper product (the same product that has had several rounds of admin-panel fixes). Verified on a clean 86-page build. Local `main` is now two commits ahead of `origin/main` (`0cdeeca` and `aeb1e72`), both still unpushed per the standing once-a-day deploy policy. Git status is otherwise clean, nothing uncommitted.

Content: no new blog post or content-queue activity since the 15 Oct entry.

Still open with the owner, most urgent first: the delivery-wording and international-shipping decisions (due before 22 Oct); Razorpay's live keys and the hi@ecohappy.in MX/SPF/DMARC fix; sign-off on the 11 Oct batch (payment screens, Contact copy) and the GST-invoice logic; the GSTIN itself. Carried forward unchanged: the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-20

Site and code: one commit landed since the 18 Oct entry, `3ed7a27` (19 Oct, 17:43 UTC) -- the weekly blog automation's new post (see Content below). Local `main` is now three commits ahead of `origin/main` (`0cdeeca`, `aeb1e72`, `3ed7a27`), still unpushed per the standing once-a-day deploy policy. One file sits modified but uncommitted: `ecohappydiwalihamper.md` -- a trailing space removed from the product name, four related products added (desk-calendar-2026, sunshine-planner-2026, paddy-toran, seed-rakhi-festive-kit), and `dateModified` bumped to 18 Oct. This is the partial result of the 18 Oct citability fix run, which the Mac bridge interrupted partway through; the rest of that run -- a delivery-wording fix to `site.json`, two FAQ edits, a full rewrite of the Diwali hamper's answer/body/FAQs, a one-line edit to the luxury-resorts guide, and a paper-description fix on the Pawfect Pet Calendar -- is still queued and has not been applied.

Content: the weekly blog automation published one new guide, "What India's Draft Ecomark Rules Mean for 'Eco' Paper," covering the government's 8 June 2026 draft Ecomark notification (recycled-content minimums and chemical bans for paper products), cross-linked to the impact calculator, the corporate-gifting page, the recycled-paper-notebook product and the older sustainable-labels guide. It passed the humanize-writing and citability checks (sitewide findings eased slightly, 193 to 192) and verified clean on an 87-page build.

Still open with the owner, most urgent first: she answered the delivery-wording, international-shipping, COD, hospitality-client and Pawfect-paper questions on 18 Oct, but those answers still need to be written into the site (see above); Razorpay's live keys and one live test order; the hi@ecohappy.in MX/SPF/DMARC fix; sign-off on the 11 Oct batch (payment screens, Contact copy) and the GST-invoice logic; the GSTIN itself. Carried forward unchanged: the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-21

Site and code: one commit landed since the 20 Oct entry, `10e32d5` (20 Oct, 18:39 UTC) — a real pricing bug, not a cosmetic one. Eleven products carried percentage-derived sale prices with paise (139.3, 374.25, 551.65...), so a product card could show a rounded-looking price while checkout silently charged the exact fractional amount behind it. The stored sale prices are now rounded to the nearest rupee, and all four places that render a price — ProductCard, the product-FAQ price helper, the payment-success screen, and the invoice — round instead of formatting to two decimals, so the page, the Razorpay charge and the invoice now always agree (verified: the bamboo toothbrush charges ₹139 + ₹100 shipping and its invoice prints 139/139/139/100/239; 0 decimal rupee amounts anywhere across the 87-page build). Separately, a git fetch today found local main and GitHub's origin/main both sitting at `10e32d5` — the four commits that had been piling up unpushed since mid-October (`0cdeeca`, `aeb1e72`, `3ed7a27`, `10e32d5`) are now all on GitHub, which this log hadn't caught until today. The `ecohappydiwalihamper.md` edit flagged as uncommitted in the last entry is still sitting exactly as it was — trailing space removed from the name, four related products linked, dateModified bumped to 18 Oct — the rest of that interrupted 18 Oct fix run (the delivery-wording fix to site.json, two FAQ edits, a full rewrite of the Diwali hamper's own answer/body/FAQs, a one-line luxury-resorts guide edit, and the Pawfect Pet Calendar paper-description fix) is still queued and hasn't been applied.

Content: no new blog post or content-queue activity since the 19 Oct weekly post already covered in the last entry.

Still open with the owner, most urgent first: the queued 18 Oct content fixes above still need to be written in; Razorpay's live keys and one live test order; the hi@ecohappy.in MX/SPF/DMARC fix; sign-off on the 11 Oct batch (payment screens, Contact copy) and the GST-invoice logic; the GSTIN itself. Carried forward unchanged: the toothbrush bristle-material question, the missing Privacy Policy page, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three earlier judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-22

No changes since 2026-10-21: no new commits landed (HEAD is still `10e32d5`, matching the last entry), content-queue.md has no entries past the 19 Oct weekly post, and the same `ecohappydiwalihamper.md` edit from the interrupted 18 Oct fix run remains the only uncommitted change. Three owner decisions — delivery wording, the international-shipping FAQ claim, and per-product MOQ confirmation — were due before today and are now overdue, alongside the rest of the standing open list: Razorpay live keys, the hi@ecohappy.in email fix, sign-off on the 11 Oct batch and GST-invoice logic, the GSTIN, photography, the GBP/LinkedIn rename, point 5 from 17 Sep, and the three earlier judgement-call sign-offs.

### 2026-10-23

No changes since 2026-10-22: HEAD is still `10e32d5` (0 ahead/0 behind `origin/main`), and the same `ecohappydiwalihamper.md` edit from the interrupted 18 Oct fix run remains the only uncommitted change. Yesterday's citability audit also added a due-now reminder list to the content queue that wasn't mentioned in that day's entry — a Diwali last-order-by date, a plastic-free Children's Day guide, a Christmas refresh, four thin evergreen guides needing expansion, and the 2027 calendar/planner call — all awaiting owner facts or a writer, nothing further added since.

Still open with the owner, now a day older: delivery wording, the international-shipping FAQ claim and per-product MOQ confirmation (all overdue), Razorpay live keys, the hi@ecohappy.in email fix, sign-off on the 11 Oct batch and GST-invoice logic, the GSTIN, photography, the GBP/LinkedIn rename, point 5 from 17 Sep, and the three earlier judgement-call sign-offs. (This check needed the Araatrika folder access re-granted and hit a brief device-workspace startup delay before the Mac's shell responded; both resolved on their own.)

### 2026-10-26

Site and code: the 25 Oct fix run's four commits (`3ea23f8`, `436ba38`, `f0e10f3`, `c2758e0`) landed — Critical/High items first (contact address moved from the MX-less `hi@ecohappy.in` to `contact@happypencils.in`, mailbox delivery untested; retired desk-calendar-2024 and mandala-book URLs now 301 instead of 404; a new `/privacy/` page added and linked from the footer, awaiting owner review), then Medium items (unverified "plastic-free" claims removed from 35 product pages, the Diwali hamper's raw phone number and a stale 48-hour returns window removed from product FAQs, several short meta descriptions lengthened, the sitewide price range corrected from ₹99 to ₹2,999 down to the accurate ₹75 to ₹1,600). The same batch also finally committed the `ecohappydiwalihamper.md` edit — trimmed name, related products, dateModified — that this log has carried as "the only uncommitted change" since 18 Oct; that thread is now closed. Verified on an 89-page build before committing. Separately, a fifth commit (`fad3af5`, 04:37 UTC today, a different automated session co-authored by Claude Haiku 5.5) added real cover photos — cut from existing product and founder photos already in the repo — to ten blog posts that had been showing a blank box or stock fallback image; one of the ten is still a draft and not yet built. On pushing: three of the four 25 Oct commits (`3ea23f8`, `436ba38`, `f0e10f3`) are now on GitHub's `origin/main`, so the owner pushed partway; local `main` sits 2 commits ahead (`c2758e0` and today's `fad3af5`), still unpushed under the once-a-day deploy policy. Git status is otherwise clean.

Content: no new blog post this week; the only content-queue activity since the 22 Oct due-now list is the 25 Oct citability-audit batch (below), nothing further added since.

Still open with the owner: newly due from the 25 Oct audit — a Diwali last-order-by date (needed by 27 Oct), the plastic-free Children's Day guide (due now), Paddy Toran's dispatch wording (7 days vs. the policy's 2 to 3), the pencil seed-capsule wording, the desk-calendar paper description (two conflicting versions on site), whether to add impact-ledger rows for the calculators or label them a named exception, cash-on-delivery and international-shipping facts, brand-level "plastic-free" wording still on About/gifting/calculator pages, the Six Senses client-name confirmation, and moving `rzp-key.csv` out of the synced folder if it holds live keys. Carried forward: Razorpay live keys and a live test order, sign-off on the 11 Oct payment screens and the Contact page's copy and new address, the GST-invoice logic and the GSTIN itself, confirming all 5 Netlify forms register plus one test enquiry, the dozen-odd products still under 3 photos or below 800px, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, per-product MOQ confirmation, and the three earlier judgement-call sign-offs (About page impact-numbers removal, Instagram photo choices, skipping stock photography). (This run needed the Araatrika folder access re-granted from scratch before the Mac's shell responded; granted immediately, no delay.)

### 2026-10-29

Site and code: no design or feature changes since the 26 Oct entry — HEAD is still `d48b831`, and git status is clean with nothing uncommitted. That one commit (26 Oct, 04:55 UTC) is itself the week's blog post (see Content below); it landed about two hours after that morning's log entry had already run, which is why it wasn't caught until now. Verified on an 89-page build, 0 errors, and nothing further has landed since.

Content: the weekly blog automation published "Maharashtra's Flower Ban and Your Wedding Return Gifts" (`/blogs/maharashtras-flower-ban-and-wedding-return-gifts/`, category Seasonal & Festive Gifting). It ties Maharashtra's plastic-flower-ban enforcement — banned since July 2025, with stricter enforcement announced Feb–Mar 2026 (fines, jail time for repeat offences, markets and decorators targeted directly) — to wedding season opening right after Diwali, when only four auspicious dates are left in November. The post is honest that the ban covers decor, not return gifts, while arguing the same "what's this actually made of" question still applies to favours. Five genuine FAQs, cross-linked to the impact calculator, the paddy toran product, the bulk newspaper-pencils and seed-pens products, the seasonal gifting page, and September's plastic-rules corporate-gifting post. Passed the humanize-writing guardrails (2/100 AI-likeness) and came back clean on the citability audit for this post, with the one sitewide fix taking findings from 184 to 183. Nothing further has landed in `growth/content-queue.md` since.

Still open with the owner, most urgent first: the Diwali last-order-by-date FAQ (needed by 27 Oct — now overdue) and the plastic-free Children's Day guide (due now) were both skipped again this week pending her input and carry forward; also carried from the 25 Oct audit: Paddy Toran's dispatch wording (7 days vs. the policy's 2–3), the pencil seed-capsule wording, the desk-calendar paper description (two conflicting versions on site), whether the impact calculators get their own impact-ledger rows or a named exception, cash-on-delivery and international-shipping facts, brand-level "plastic-free" wording on the About/gifting/calculator pages, the Six Senses client-name confirmation, and moving `rzp-key.csv` out of the synced folder if it holds live keys. Two edits still await her approval (Paddy Toran's dispatch copy, the Diwali hamper's WhatsApp line with raw digits). Carried forward unchanged: Razorpay live keys and a live test order, sign-off on the 11 Oct payment screens and the Contact page's copy/address, the GST-invoice logic and the GSTIN itself, confirming all 5 Netlify forms register plus one test enquiry, the dozen-odd products still under 3 photos or below 800px, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, per-product MOQ confirmation, and the three earlier judgement-call sign-offs (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-30

Site and code: no changes since the 26 Oct entry — HEAD is still `d48b831` and git status is clean; nothing has landed in the four days since.

Content: nothing new in `growth/content-queue.md` either since the 26 Oct weekly blog post. The next weekly run is not due until Monday, 2 Nov.

Still open with the owner, most urgent first: the Diwali last-order-by-date FAQ is now three days overdue (needed by 27 Oct, with Diwali itself only nine days out) and the plastic-free Children's Day guide remains due now; both are still unanswered. Also still carried, unchanged since 29 Oct: Paddy Toran's dispatch wording and the Diwali hamper's WhatsApp line (both edits drafted, awaiting her approval), the pencil seed-capsule wording, the desk-calendar paper description (two conflicting versions on site), whether the impact calculators get their own impact-ledger rows or a named exception, cash-on-delivery and international-shipping facts, brand-level "plastic-free" wording on the About/gifting/calculator pages, the Six Senses client-name confirmation, moving `rzp-key.csv` out of the synced folder if it holds live keys, Razorpay live keys and a live test order, sign-off on the 11 Oct payment screens and the Contact page's copy/address, the GST-invoice logic and the GSTIN itself, confirming all 5 Netlify forms register plus one test enquiry, the dozen-odd products still under 3 photos or below 800px, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, per-product MOQ confirmation, and the three earlier judgement-call sign-offs (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-10-31

No changes since 2026-10-30 — HEAD is still `d48b831` (26 Oct), git status is clean, and `growth/content-queue.md` hasn't been touched since 30 Oct. The backlog from the 30 Oct entry carries forward unchanged, and two items are now more urgent: the Diwali order-by-date FAQ (needed by 27 Oct) is four days overdue, and Diwali itself (8 Nov) is just over a week away, with the international-shipping FAQ still contradicting the India-only policy. Everything else — Razorpay live keys, the 11 Oct payment-screen/Contact-copy sign-off, the GSTIN, photography, the GBP/LinkedIn rename, point 5 from 17 Sep, and the rest — is unchanged from yesterday's entry.

### 2026-11-03

No changes since 2026-10-31, and no entries landed here for 1–2 Nov either — HEAD is still `d48b831` (26 Oct), git status is clean, and `growth/content-queue.md` hasn't picked up anything past the 30 Oct citability-audit note already captured in the 31 Oct entry. Two items are now more urgent: the Diwali order-by-date FAQ (needed by 27 Oct) is a week overdue, and Diwali itself (8 Nov) is five days out, with the international-shipping FAQ still contradicting the India-only policy. Everything else — Razorpay live keys, the 11 Oct payment-screen/Contact-copy sign-off, the GSTIN, photography, the GBP/LinkedIn rename, point 5 from 17 Sep, and the rest of the standing backlog — is unchanged from the 31 Oct entry. (This run needed the Araatrika folder access re-granted from scratch before the Mac's shell responded; granted immediately, no delay.)

### 2026-11-05

No changes since 2026-11-03, and no entry landed here for 11-04 either — HEAD is still `d48b831` (26 Oct) with a clean git status, and `growth/content-queue.md` hasn't picked up anything past the 30 Oct citability-audit note; the Monday 2 Nov weekly blog slot doesn't appear to have produced a new commit or log entry either. Diwali (8 Nov) is now three days out and the last-order-by-date FAQ is nine days overdue, with the international-shipping FAQ still contradicting the India-only policy. Everything else — Razorpay live keys, the 11 Oct payment-screen/Contact-copy sign-off, the GSTIN, photography, the GBP/LinkedIn rename, point 5 from 17 Sep, and the rest of the standing backlog — is unchanged from the 3 Nov entry.

### 2026-11-09

No changes since 2026-11-05 — HEAD is still `d48b831` (26 Oct), git status is clean, and nothing new has landed in `growth/content-queue.md`, the question bank, or the citability/site-audit reports since the 5 Nov run; today's Monday weekly-blog slot hasn't produced a commit either. Diwali (8 Nov) has now passed without the last-order-by-date FAQ ever being published, so that item is moot rather than overdue; Children's Day (14 Nov) is 5 days out and still unstarted, now 37 days past its 3 Oct publish-by date. Everything else — Razorpay live keys, the 11 Oct payment-screen/Contact-copy sign-off, the GSTIN, photography, the GBP/LinkedIn rename, point 5 from 17 Sep, the Christmas refresh, COD and international-shipping facts, and the rest of the standing backlog — is unchanged from the 5 Nov entry. (This run also needed the Araatrika folder access re-granted from scratch; granted immediately, no delay.)

### 2026-11-10

Site and code: no new commits since 26 Oct — HEAD is still `d48b831`. One new uncommitted file has shown up since the 9 Nov entry: a finished-looking draft guide, "What Diwali's Waste Count Leaves Out About Gift Wrap" (written 9 Nov afternoon UTC, after that day's log ran), citing exact post-Diwali waste tonnage reported by Chennai, Madurai and Tiruchirappalli with 5 sourced FAQs and a link to the foldable cloth bag product. It was never committed to git or logged in `growth/content-queue.md` — the same stall pattern seen on 22 Sep, where a draft got written but the run stopped short of publishing. Needs a manual look: finish shipping it, or find out why that run didn't complete.

Content and audits: also on 9 Nov, after that day's log, a citability audit (`growth/reports/citability-2026-11-09.md`) confirmed the live site unchanged since 5 Nov — 0 Critical, 1 High (the FAQ's "we ship abroad" line still contradicts the India-only shipping policy), 67 Medium, 171 Low. It noted Diwali (8 Nov) has now passed without ever getting a last-order-by-date FAQ, so that item is moot for this year, and that the Children's Day (14 Nov, 4 days out) guide is still not drafted, well past its 3 Oct publish-by date.

A second pass today, the scheduled citability audit (`growth/reports/citability-2026-11-10.md`, Mode A across all 47 products/20 guides/14 pages/104 redirects, Mode B against all 81 live sitemap URLs), ran after the above and confirmed the same picture: live, origin and local are all still `d48b831`, nothing to push and nothing auto-fixed. It sharpened the content-queue backlog with real due dates: the Children's Day expansion is due 12 Nov, the Christmas refresh by 13 Nov, and two further seasonal guides were queued for later (Sankranti by 3 Dec, Republic Day by 15 Dec); three thin evergreen guides (the kites, luxury-resorts and 2025 corporate-trends posts) were flagged for expansion; and the uncommitted Diwali-waste draft now has a specific owner ask attached — verify the Rs 349 price and the cited city figures before it's committed. One operational note worth flagging: the Mac had only about 9 MB free, so this audit's Mode B had to run against a cloud mirror instead of a local build.

Still open with the owner, unchanged: international shipping, cash-on-delivery, the GSTIN confirmation, the Six Senses client-name confirmation, two Wix colour-pencil 404 redirects, MX/SPF/DMARC for ecohappy.in, the photography list, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, Razorpay live keys plus a live test order, sign-off on the 11 Oct payment screens and Contact-page copy, and the three standing judgement-call sign-offs (About page impact-numbers removal, Instagram photo choices, skipping stock photography). Most time-sensitive now: the Children's Day guide (due 12 Nov, 2 days out), the Christmas refresh (due 13 Nov), and deciding what to do with the uncommitted Diwali-waste draft — plus the Mac's low disk space, which is worth clearing soon.

### 2026-11-11

Site and code: no new commits since yesterday afternoon — local main still sits at `a664936` (10 Nov, 16:39 UTC), two commits ahead of origin's `d48b831`, and git status is clean this morning. Both commits postdate yesterday's entry: `250be5b` is the Diwali-waste-tonnage guide that had been sitting as an uncommitted draft, finally committed later on the 10th; `a664936`, right after it, is a fix run working through the 10 Nov citability audit's mechanical and copy items — redirecting the two retired Wix colour-pencil URLs to `/shop/for-artists/`, pulling sitemap `lastmod` from each product's and guide's own `dateModified` instead of a fixed value, reading `og:image` width and height from the actual image at build time, changing product-card and home-value headings from h3 to h2 for correct heading order, filling related-product gaps for the furbaby gift box and the sunshine hamper, swapping the zero-waste birthday guide's stock cover for a real product photo, rewriting the home and shop meta descriptions with specific facts, and removing or replacing vague green wording across five guides and the upcycled patchwork fabric page (also fixing a typo and dropping "eco-chic" there). Verified with a clean 90-page build and a pixel check against the live pages; the citability audit improved (Medium 67 to 64, Low 171 to 76, unsubstantiated green-claim sentences 18 to 10). Neither commit is pushed — this session has no GitHub credentials, so the owner still needs to push both together, reviewing the Diwali guide first since it's `draft: false` and will go live on that push. Two things flagged yesterday are still true this morning: the stale `.git/HEAD.lock` the fix run left behind is still sitting in `.git/`, unremoved, and the Mac's shared session volume is still showing 0 space free.

Content: nothing beyond the Diwali-waste guide folded into `a664936` above — no further posts, and `growth/content-queue.md` has nothing dated after the 10th.

Still open with the owner: pushing the two queued commits together (reviewing the Diwali guide first); the international-shipping FAQ, which still says the site ships abroad against the India-only policy; MX/SPF/DMARC for ecohappy.in; `rzp-key.csv` sitting in the synced folder, which should move out and have its keys rotated if live; the pencil-material and desk-calendar-paper copy mismatches; cash-on-delivery messaging; the Paddy Toran dispatch-time mismatch; confirming the Six Senses client mention, the KNAG partner name and the Christmas guide's seed-ball species, and assigning the hamper SKU; the Christmas refresh due 13 Nov (also fixing its cutlery link, which currently points at the travel kit, and its "planet a better place" sign-off); the Children's Day expansion for `/blogs/zero-waste-birthday-gifts/`, due tomorrow (12 Nov); brand-level "plastic-free" and other vague green wording still used at scale; and the long-carried items — photography, the GBP/LinkedIn rename, her unanswered point 5 from 17 Sep, and sign-off on the three standing judgement calls (About page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-11-14

Site and code: the 11 Nov entry above only captured that morning's two commits (`a664936`, `250be5b`); four more landed later the same day and are still unpushed: `69a6c61` worked through a batch of 11 Nov audit items (international shipping, the two retired Wix colour-pencil redirects, Diwali wording, hamper FAQs, the zero-waste and kites guides); `d5186e3` expanded the zero-waste birthday guide into a full Children's Day piece, refreshed the Christmas guide with 2026 prices, corrected an interim "ships worldwide to all continents" overclaim down to the owner's actual answer, and fixed 16 product SEO descriptions that had been cut off mid-sentence; `efaab7a` and `df89d15` tightened pencil- and paper-composition wording (tree-free agri-waste paper on the Checkerboard and Sunshine planners; a softened no-plastic sentence in the FAQ and the Diwali recycled-claim FAQ). Local main now sits at `df89d15`, 6 commits ahead of origin's `d48b831`; nothing happened on the 12th or 13th. Today's scheduled citability audit (`growth/reports/citability-2026-11-14.md`) confirmed the same picture -- live unchanged, 6 commits still waiting (0 Critical/0 High/57 Medium/76 Low on the repo) -- and flagged it as time-sensitive, since Children's Day is today and the Christmas refresh was due yesterday, both stuck in the unpushed commits. It also surfaced two new items: the `69a6c61` commit's author is a personal email address that will show on GitHub once pushed, and `rzp-key.csv` is still sitting in the synced folder outside the repo.

Content: no new posts or drafts since the 11 Nov batch above -- the Children's Day and Christmas guides are written and build-verified, just waiting on the push.

Still open with the owner: push the six queued commits today (Children's Day and the Christmas refresh only go live with that push, and the Diwali-waste guide ships with it too, so worth a quick look first); decide on the `69a6c61` author identity before pushing; move `rzp-key.csv` out of the synced folder; cash-on-delivery wording; the Shipping & Returns page's silence on international shipping; the GSTIN confirmation; MX/SPF/DMARC for ecohappy.in; and the smaller standing items (Pawfect calendar paper, the "ribbons from offcuts" claim, the Six Senses line, the KNAG partner name, the hamper SKU, Paddy Toran dispatch time) plus the three long-standing sign-offs (About-page impact-numbers removal, Instagram photo choices, skipping stock photography).

### 2026-11-15

No changes since 14 Nov -- local main is still `df89d15`, six commits ahead of origin's `d48b831` (the Diwali-waste guide, the 11 Nov audit fixes, the Children's Day/Christmas guide refresh, and two wording fixes), git status is clean, and `growth/content-queue.md` has nothing dated after 11 Nov. Today's scheduled site audit (`growth/reports/site-audit-2026-11-15.md`) reconfirmed the same picture against the live site: 0 Critical, the same 5 High items as yesterday (unpushed commits, a missing Netlify form attribute, the international-shipping wording contradiction, four dead Wix colour-pencil links, and unconfirmed named-client mentions), 11 Medium groups, about 10 Low. One side effect to flag: the audit's own checkout probe left a new unpaid test Razorpay order (order_U0I9yoJnYrN0JS, Rs 299) for the owner to cancel or ignore. Children's Day (14 Nov) has now passed without the finished guide ever going live, the same pattern as Diwali on 8 Nov -- both are sitting ready in the unpushed commits.

Still open with the owner, unchanged: push the six queued commits (ships the Diwali, Children's Day and Christmas content together); decide the international-shipping wording and the named-client mentions; move `rzp-key.csv` out of the synced folder; cash-on-delivery wording, the GSTIN, and MX/SPF/DMARC for ecohappy.in; plus the smaller standing items and sign-offs carried from earlier entries (Pawfect calendar paper, the Six Senses/KNAG naming, the hamper SKU, Paddy Toran dispatch time, and the About-page/Instagram/stock-photography sign-offs).

### 2026-11-16

No changes to the site or content since 15 Nov -- local main is still `df89d15`, six commits ahead of origin's `d48b831` (the Diwali-waste guide, the 11 Nov audit fixes, the Children's Day/Christmas refresh, and two wording fixes), git status is clean, and `growth/content-queue.md` has nothing dated after 11 Nov. Today's scheduled site audit (`growth/reports/site-audit-2026-11-16.md`) rechecked all 81 live sitemap URLs (fast today, 0.4s slowest, no repeat of yesterday's 5s spikes) and counted 0 Critical, 3 High, 6 Medium, 6 Low -- nothing new broken, and the High count is down from yesterday's 5 only because two items were re-judged rather than fixed: the international-shipping wording moved from High to Medium now that the owner's 18 Oct confirmation is on record, and yesterday's "Netlify form attribute missing" flag turned out to be a misreading (Netlify strips that attribute at deploy time, so its absence is expected). It also recounted images with empty alt text at 28, across the homepage's partner logos and the About/Events Instagram photos, up from the 3 noted yesterday. One side effect: the audit's own checkout probe left another unpaid test Razorpay order (order_U0geZNWlA6s9vm, Rs 299), alongside yesterday's, both still waiting on the owner to cancel or ignore. The Mac's Cowork scratch space was full today, so the citability-audit script and a local build couldn't run; the audit checked the live HTML directly instead.

Still open with the owner, most urgent first: push the six queued commits (ships the Diwali, Children's Day and Christmas content, fixes the four dead Wix colour-pencil redirects, and adds the international-shipping line to Shipping & Returns); cancel or ignore the two stray test Razorpay orders left by the last two days' audits; confirm or remove the named clients on the homepage, About, Events and the Six Senses blog post; move `rzp-key.csv` out of the synced folder; cash-on-delivery wording, the GSTIN, and MX/SPF/DMARC for ecohappy.in; plus the smaller standing items and sign-offs carried from earlier entries (Pawfect calendar paper, the Six Senses/KNAG naming, the hamper SKU, Paddy Toran dispatch time, and the About-page/Instagram/stock-photography sign-offs).

### 2026-11-17

Site and code: the 16 Nov entry above only caught that morning's check, before the Monday weekly-blog-automation run executed later in the day. That run published a new guide, "Pune's Diwali Waste Spike Isn't About Firecrackers" (sourced to Punekar News' Pune Municipal Corporation waste-tonnage figures, cross-linked to the Plant Me Diary product and the 9 Nov gift-wrap post as a companion piece), verified with a clean 91-page build and a zero-finding citability check on the post itself. Committed locally as `83818b2`; not pushed. Local main is now 7 commits ahead of origin's `d48b831` (adds 83818b2 to the six already queued: 250be5b, a664936, 69a6c61, d5186e3, efaab7a, df89d15). Nothing further landed overnight, and git status is clean this morning. (This run also needed the Araatrika folder access re-granted from scratch; granted immediately, no delay.)

Today's scheduled citability and site audits (`growth/reports/citability-2026-11-17.md`, `growth/reports/site-audit-2026-11-17.md`) were both report-only -- nothing on the site was edited, committed or pushed. Both had to run from a cloud clone of the public GitHub repo rather than the Mac, because the Mac's local volume had no free space; live still matches origin exactly (`d48b831`, 26 Oct), confirmed text-identical to a fresh build on the 8 pages sampled, so none of the 7 queued commits are visible to visitors yet. The citability sweep found 0 Critical, 0 High, 67 Medium, 171 Low, 6 Info, nothing auto-fixed since every remaining item needs owner copy, facts or alt text; the live-site audit confirmed the same picture and flagged two regressions not seen yesterday -- 11 page titles now run 61-65 characters, over the 60-character target, and empty-alt images rose from 28 to 31 -- plus a third stray unpaid test Razorpay order left by its own checkout probe (`order_U18Erjq5TpWcqK`, Rs 299 + Rs 100 shipping), joining the two from the 15th and 16th. Content-queue also reconfirmed the Sankranti (by 3 Dec) and Republic Day (by 15 Dec) seasonal guide due-dates first queued on 10 Nov.

Still open with the owner, most urgent first: push the seven queued commits (ships the Diwali-waste-tonnage, Children's Day, Christmas and Pune-Diwali-post content, plus the Wix colour-pencil redirect fixes) -- automated pushes still aren't possible from here with no stored GitHub credentials, so this needs the owner's own push; cancel or ignore the three stray test Razorpay orders from the 15th, 16th and 17th; confirm or remove the named clients on the homepage, About, Events and the Six Senses post; move `rzp-key.csv` out of the synced folder; cash-on-delivery wording, the GSTIN confirmation, and MX/SPF/DMARC for ecohappy.in; the Sankranti (3 Dec) and Republic Day (15 Dec) guide due-dates; plus the smaller standing items and sign-offs carried from earlier entries (Pawfect calendar paper, the Six Senses/KNAG naming, the hamper SKU, Paddy Toran dispatch time, and the About-page/Instagram/stock-photography sign-offs).

### 2026-11-20

No changes to the site or content since 17 Nov -- local main is still `83818b2`, seven commits ahead of origin's `d48b831` (the Diwali-waste-tonnage guide, five 10-11 Nov audit and wording fixes, and the Pune-Diwali-waste-spike guide), git status is clean, and `growth/content-queue.md` has nothing dated after 17 Nov. `growth/reports/` has no file for 18 or 19 Nov, so no audit appears to have run those two days. Today's scheduled site audit (`growth/reports/site-audit-2026-11-20.md`) reconfirmed the same backlog against the live site: 0 Critical, 5 High, 7 Medium groups, 6 Low groups, with the same five High items as the 17th (the seven unpushed commits, now three-plus weeks behind live; the Paddy Toran dispatch-time mismatch; the international-shipping wording gap between the FAQ and the Shipping & Returns page; unconfirmed named clients on the homepage, About, Events and the Six Senses post; and contact@happypencils.in remaining the only working address while ecohappy.in itself still has no MX, SPF or DMARC). One new wrinkle: the audit's own checkout probe left another unpaid test Razorpay order (order_U2GopoLis3QuQW, Rs 299), and the Mac's home disk was reported full again during that run. (This run's own device bridge dropped partway through, after the research above but before the save; it reconnected on a scheduled retry about 30 minutes later with nothing else changed, and this entry was saved on that retry.)

Still open with the owner, most urgent first: push the seven queued commits so the Diwali-waste, Children's Day, Christmas and Pune-waste-spike content actually goes live; decide whether the daily checkout probe should keep running and clear its stray test orders; confirm or remove the named clients; settle Paddy Toran's dispatch time and the international-shipping wording; and set up mail (MX/SPF/DMARC) for ecohappy.in. The smaller standing items from recent entries -- alt text on 31 images, under-photographed/low-resolution product shots, thin guides, short product-answer paragraphs, the hamper SKU and the missing IndexNow key file -- are unchanged.

### 2026-11-21

No changes to the site or content since 20 Nov -- local main is still `83818b2`, seven commits ahead of origin's `d48b831` (the Diwali-waste-tonnage guide, five 10-11 Nov audit and wording fixes, and the Pune-Diwali-waste-spike guide), git status is clean, and `growth/content-queue.md` has nothing dated after 20 Nov. No `growth/reports/` file exists yet for 21 Nov, so today's scheduled site audit hadn't produced a report at the time of this check. The Mac's session disk is still completely full (0 bytes free, same condition as the 20th).

Still open with the owner, most urgent first: push the seven queued commits so the Diwali-waste, Children's Day, Christmas and Pune-waste-spike content actually goes live; decide whether the daily checkout probe should keep running and clear its stray test orders; confirm or remove the named clients; settle Paddy Toran's dispatch time and the international-shipping wording; and set up mail (MX/SPF/DMARC) for ecohappy.in. The smaller standing items from recent entries -- alt text on images, under-photographed/low-resolution product shots, thin guides, short product-answer paragraphs, the hamper SKU and the missing IndexNow key file -- are unchanged.

### 2026-11-22

No changes to the site or content since 20 Nov -- local main is still `83818b2`, seven commits ahead of origin's `d48b831` (the Diwali-waste-tonnage guide, five 10-11 Nov audit and wording fixes, and the Pune-Diwali-waste-spike guide), git status is clean, and `growth/content-queue.md` has nothing dated after 20 Nov. A site audit did run on 21 Nov (`growth/reports/site-audit-2026-11-21.md`), reconfirming the same backlog against the live site: 0 Critical, 4 High, 9 Medium groups, 6 Low groups, with two new wrinkles -- the Diwali hamper and its FAQ and blog copy are now stale since Diwali passed on 8 November, and four old colour-pencil redirect URLs 404 until the waiting push goes live. The audit's own checkout probe left a third straight day of an unpaid test Razorpay order (now order_U2jry6I4bM9DCp, Rs 299), and the Mac's session disk is still completely full (0 bytes free on /sessions), unchanged from the 20th and 21st. No audit report had been written yet for today as of this check.

Still open with the owner, most urgent first: push the seven queued commits so the Diwali-waste, Children's Day, Christmas and Pune-waste-spike content actually goes live; decide whether the daily checkout probe should keep running and clear its stray test orders; reword the now-dated Diwali hamper copy; settle Paddy Toran's and the Pawfect calendar's dispatch times and the international-shipping wording; confirm or remove the named clients (Six Senses, Marriott, Infosys); and set up mail (MX/SPF/DMARC) for ecohappy.in. The smaller standing items from recent entries -- alt text on images, under-photographed/low-resolution product shots, thin guides, short product-answer paragraphs, the hamper SKU and the missing IndexNow key file -- are unchanged.

### 2026-11-23

No changes to the site or content since 17 Nov -- local main is still `83818b2`, seven commits ahead of origin's `d48b831`, and git status is clean. `growth/content-queue.md`'s last dated entry is still the 22 Nov Sunday SERP sweep; nothing is dated 23 Nov. Yesterday's site and citability audits (`growth/reports/site-audit-2026-11-22.md`, `citability-2026-11-22.md`) finished after that entry was written, and both reconfirm the same backlog as the 20th and 21st: 0 Critical, 5 High, 9 Medium groups, 6 Low groups on the site audit; 0 Critical, 1 High, 61 Medium, 76 Low on the citability pass. The one new fact both flag is that Diwali (8 Nov) has now passed, so the Diwali hamper and its FAQ/blog copy read as dated on the live site. The checkout probe left a fourth straight day of an unpaid test Razorpay order (order_U3AlKTuP2sH5fD, Rs 299), and the Mac's session disk is still completely full (0 bytes free), unchanged since the 20th. The Sunday SERP sweep also logged four content gaps worth planning for: no guide for wedding return gifts (competitors chococraft, sirohi and instacuppastore rank there), no dedicated "do seed pencils grow" page (needs owner sprouting data in `growth/impact-ledger.md` first), no "who makes these pencils" manufacturer page (needs owner process facts), and seed-rakhi pages not yet cited for "plantable rakhi online India" (refresh due mid-June 2027). No audit report exists yet for today (23 Nov) as of this check.

Still open with the owner, most urgent first: push the seven queued commits so the Diwali-waste, Children's Day, Christmas and Pune-waste-spike content actually goes live; decide whether the daily checkout probe should keep running and clear its four stray test orders; settle Paddy Toran's dispatch time and reword the now-dated Diwali hamper copy; confirm or remove the named clients (Six Senses, Marriott, Infosys); and set up mail (MX/SPF/DMARC) for ecohappy.in. The Sankranti guide (due 3 Dec) and the Republic Day refresh (due 15 Dec) are both still not started. The smaller standing items from recent entries -- alt text on images, under-photographed/low-resolution product shots, thin guides, short product-answer paragraphs, the hamper SKU and the missing IndexNow key file -- are unchanged.

### 2026-11-24

Site and code: the 23 Nov entry above only caught that morning's check, before the Monday weekly-blog-automation run executed later that day. That run published a new guide, "What India's Black Friday Returns Say About Gifting" (Flipkart's 21-27 Nov sale dates set against published e-commerce return-rate data, cross-linked to the corporate gifting page, the Customised Seed Pencils product, and an earlier textile-recovery post as a companion piece), verified with a clean 92-page build (up from 91) and a zero-finding citability check. The same run also caught and fixed a real build-blocking bug: a clean `npm ci` reinstall exposed an astro/vite/rolldown resolver bug (`Tsconfig not found astro/tsconfigs/strict`) that broke the build outright, fixed by pointing Vite's tsconfig option directly at the project's own `tsconfig.json` (which now inlines astro's strict/base settings instead of extending the broken export). Both landed together as `9a8e402`; local main is now 8 commits ahead of origin's `d48b831`, still unpushed under the once-a-day deploy policy. One small loose end: a stray untracked duplicate, `tsconfig 2.json`, was left in the astro folder from that fix and is worth deleting next time the repo is touched.

Today's scheduled site audit (`growth/reports/site-audit-2026-11-24.md`) also caught up on yesterday's unlogged one (`site-audit-2026-11-23.md`): both found 0 Critical, and High dropped from 6 to 5 items as the Mac's full disk fell off the list (it's still full, 0 bytes free -- just not blocking today's run). A new wrinkle: the Paddy Toran page now contradicts itself in three places (intro, FAQ and another answer all say "ships within 7 days" while the policy and its own schema say 2-3 working days), with the same "7 days" wording carried across 13 pages in total (the seed-Rakhi range, kites, flags, the Diwali hamper, the festive-gifting page and others). The checkout probe left a sixth straight day of an unpaid test order (order_U3qvsqWIqTWcFQ, Rs 299); everything else -- the Razorpay key file, the unledgered Impact Calculator figures, the dated Diwali hamper copy, named clients, missing mail records for ecohappy.in -- is unchanged from recent entries.

Still open with the owner, most urgent first: push the eight queued commits; confirm real dispatch times so "ships within 7 days" can be fixed everywhere it's wrong, starting with the self-contradicting Paddy Toran page; decide on the Razorpay key file (move, delete or rotate) and whether the daily checkout probe should keep running; record an impact-ledger decision for the calculator's emission factors; confirm or remove the named clients (Six Senses, Marriott, Infosys); reword the dated Diwali hamper copy; and set up mail (MX/SPF/DMARC) for ecohappy.in. The Sankranti guide (due 3 Dec) and Republic Day refresh (due 15 Dec) are both still not started, and the Mac's disk is still completely full.

### 2026-11-25

No changes to the site or content since 24 Nov -- local main is still `9a8e402`, eight commits ahead of origin's `d48b831`, and git status is clean apart from the stray untracked `tsconfig 2.json` flagged yesterday (still not deleted). `growth/content-queue.md` has nothing dated after the 23 Nov weekly-blog-automation entry. No site-audit or citability report exists yet for today as of this check -- the most recent are still `site-audit-2026-11-24.md` and `citability-2026-11-24.md`, already reflected in yesterday's entry.

Still open with the owner, most urgent first: push the eight queued commits; confirm real dispatch times so "ships within 7 days" can be fixed everywhere it's wrong, starting with the self-contradicting Paddy Toran page; decide on the Razorpay key file (move, delete or rotate) and whether the daily checkout probe should keep running; record an impact-ledger decision for the calculator's emission factors; confirm or remove the named clients (Six Senses, Marriott, Infosys); reword the dated Diwali hamper copy; and set up mail (MX/SPF/DMARC) for ecohappy.in. The Sankranti guide (due 3 Dec) and Republic Day refresh (due 15 Dec) are both still not started, and the stray `tsconfig 2.json` duplicate from the 24th is still sitting in the astro folder.

### 2026-11-26

No changes to the site or content since 25 Nov -- local main is still `9a8e402`, eight commits ahead of origin's `d48b831`, and git status is clean apart from the stray untracked `tsconfig 2.json` flagged on the 24th (still not deleted). `growth/content-queue.md` has nothing dated after the 23 Nov weekly-blog-automation entry.

The live site did move, though. Yesterday's and today's audits (`growth/reports/site-audit-2026-11-25.md`, `site-audit-2026-11-26.md`) confirm the batch pushed on 24 Nov is actually live: the Diwali waste guide, the Christmas and Children's Day updates, the Diwali recycled-claim fix and the four old colour-pencil redirects are all up, and every page title is back in range. The Mac's local git still claims origin is at `d48b831` with 8 commits waiting, but that count is now unverified since the Mac hasn't actually checked GitHub -- what is confirmed is that the top commit, `9a8e402` (the Black Friday returns guide), is still not live. More urgently, today's audit raised a new Critical: the GitHub repo (araatrika/ecohappy) is public and readable without login, exposing the growth folder, knowledge.md, project_plan.md, the tools/skills folders and a personal email address on commit `c15cf57` -- the owner needs to make it private today; Claude cannot change repo visibility. The checkout probe also left its eighth straight stray unpaid Razorpay test order (`order_U4dzkIj5Vu8YtE`, Rs 299).

Still open with the owner, most urgent first: make the GitHub repo private and check commit author emails; confirm what's actually on GitHub and push the Black Friday guide once that's clear; move or delete the plaintext `rzp-key.csv` and rotate the key if it was ever shared; confirm real dispatch times so "ships within 7 days" (now wrong on about 13 pages) can be fixed; free up the Mac's still-full disk; decide whether the daily checkout probe should keep running and clear its eight stray orders; confirm or remove the named clients (Six Senses, Marriott, Infosys); record an impact-ledger decision for the calculator's emission factors; reword the dated Diwali hamper copy; and set up mail (MX/SPF/DMARC) for ecohappy.in. The Sankranti guide (due 3 Dec) and Republic Day refresh (due 15 Dec) are both still not started, and the stray `tsconfig 2.json` duplicate is still in the astro folder.

### 2026-11-27

No changes to the site or content since 26 Nov -- local main is still `9a8e402`, eight commits ahead of origin's `d48b831`, and git status is clean apart from the stray untracked `tsconfig 2.json` flagged on the 24th (still not deleted). The growth folder itself could not be read on the Mac today -- `content-queue.md` and the question bank/impact ledger all failed with an iCloud "Resource deadlock avoided" error, the same block today's site audit hit -- so nothing there could be confirmed directly, though nothing else suggests any content shipped this week beyond the 23 Nov Black Friday post already logged. Today's scheduled site audit (`growth/reports/site-audit-2026-11-27.md`) reconfirmed the same backlog as the 26th -- 1 Critical, the public GitHub repo, unchanged -- but High rose from 4 to 6 on real new information: a dry-run push from the automation finally confirmed why no scheduled run can push the eight queued commits ("could not read Username for https://github.com" -- no GitHub credentials are stored here, so only the owner's own Mac can push); two homepage CO2e stats ("~2.5 kg CO2e per kg plastic avoided", "45% less CO2e from recycled vs virgin paper") were flagged as unsourced against the still-empty impact ledger, serious enough to turn Critical if the owner can't name a source; and the missing mail records for ecohappy.in (no MX, SPF or DMARC) were bumped from Medium to High. The checkout probe left a ninth straight unpaid test Razorpay order (order_U52XANQLRNCNDK, Rs 299), and the Mac's disk is still completely full.

Still open with the owner, most urgent first: make the GitHub repo private and scrub the exposed growth/knowledge files and commit-author emails; push the eight queued commits from the owner's own Mac (confirmed today that no automated run can do this) after checking the Black Friday guide's draft setting, and delete the stray `tsconfig 2.json`; name a source for the two homepage CO2e stats or remove them; decide on the plaintext `rzp-key.csv` (move, delete or rotate the key) and whether the daily checkout probe should keep running (nine stray orders now); set up mail (MX/SPF/DMARC) for ecohappy.in; confirm real dispatch times so "ships within 7 days" (still wrong on 13 pages) can be fixed; confirm or remove the named clients (Six Senses, Marriott, Infosys); reword the dated Diwali hamper copy; and free up the Mac's disk, which is also blocking iCloud from syncing the growth folder. The Sankranti guide (due 3 Dec) and Republic Day refresh (due 15 Dec) are both still not started.

### 2026-11-28

No changes to the site or content since 27 Nov -- local main is still `9a8e402`, eight commits ahead of origin's `d48b831` (oldest 10 Nov, newest 23 Nov), and nothing in `growth/content-queue.md` is dated past 26 Nov. `git status` crashed with a filesystem error on every attempt today (the same class of iCloud-sync hiccup that has blocked reads on recent days); a timestamp check (no tracked file modified after the last commit) found no uncommitted changes instead. Today's scheduled site audit (`growth/reports/site-audit-2026-11-28.md`) reconfirmed the same backlog as the 27th and said so explicitly -- 1 Critical, 6 High, about 8 Medium and 6 Low, nothing new since the 27 Nov report. One genuine change: the Mac's disk, reported completely full on the 26th and 27th, is now writable again with about 15 GB free, so the local citability/health scripts (not run today) can run next time. The checkout probe left a tenth straight unpaid test Razorpay order (order_U5ees4AYCF5cQL). The stray untracked `tsconfig 2.json` duplicate is still present.

Still open with the owner, most urgent first: make the GitHub repository private and scrub the exposed growth/knowledge files and commit-author emails (still the one Critical); push the eight queued commits from the owner's own Mac -- confirmed again today that no automated run can do this -- and delete the stray `tsconfig 2.json`; name a source for the two homepage CO2e stats or remove them; decide on the plaintext `rzp-key.csv` and whether the daily checkout probe should keep running (ten stray orders now); set up mail (MX/SPF/DMARC) for ecohappy.in; confirm real dispatch times so "ships within 7 days" (still wrong on 13 pages) can be fixed; confirm or remove the named clients (Six Senses, Marriott, Infosys); and reword the dated Diwali hamper copy. The Sankranti guide (due 3 Dec) and Republic Day refresh (due 15 Dec) are both still not started.

### 2026-12-01

No changes to the site or content since 28 Nov -- local main is still `9a8e402`, eight commits ahead of origin's `d48b831` (oldest 10 Nov, newest 23 Nov), and `growth/content-queue.md` still has nothing dated past the 26 Nov citability-audit additions. A timestamp check (no file under `src/` or `public/` modified after the last commit) found no uncommitted changes, since `git status` again hit the same iCloud "Resource deadlock avoided" lock seen on recent days. No site-audit report exists for either 29 or 30 Nov -- the automation appears not to have run on those two days, and the Monday 30 Nov weekly-blog slot produced no new guide in `growth/content-queue.md` either, so the backlog has had three quiet days rather than one.

Today's scheduled site audit (`growth/reports/site-audit-2026-12-01.md`) reconfirmed most of the same backlog as the 28th: still 1 Critical (the GitHub repo `araatrika/ecohappy` remains public, exposing `growth/`, `knowledge.md` and commit-author emails). High moved from 6 items to 4, covering the same unpushed-commits and "ships within 7 days" (13 pages) problems plus two newly surfaced findings: the homepage's "45% less CO2e" and "~2.5 kg CO2e" figures have no visible source and need one from the owner before they risk becoming a fabrication issue, and `rzp-key.csv` was flagged still sitting in the synced Mac folder (not publicly exposed, but worth moving or rotating). A new Medium item: the old "Happy Pencils" name appears in three live Google-review quotes on the Customisation page (real quotes, so this is a wording choice, not an error). The checkout probe left an eleventh straight day of an unpaid test Razorpay order (`order_U6e7CysiSADP4V`). The Mac's session disk, which had freed up to about 15 GB on the 28th, is completely full again today (0 bytes free), which may block the next local build or commit. The stray `tsconfig 2.json` duplicate from 23 Nov is still sitting in the astro folder, untouched.

Still open with the owner, most urgent first: make the GitHub repository private and scrub the exposed growth/knowledge files and commit-author emails (the one Critical); push the eight queued commits from the Mac itself (confirmed on 27 Nov that no automated run can do this) and delete the stray `tsconfig 2.json`; name a source for the two homepage CO2e figures or remove them; decide on the plaintext `rzp-key.csv` and whether the daily checkout probe should keep running (eleven stray orders now); confirm real dispatch times so "ships within 7 days" (13 pages) can be fixed; decide whether to keep or reword the "Happy Pencils" name in the Customisation reviews; confirm or remove the named clients (Six Senses, Marriott, Infosys); set up mail (MX/SPF/DMARC) for ecohappy.in; and free up the Mac's disk again. The Sankranti guide is due in two days (3 Dec) and the Republic Day refresh on 15 Dec -- neither has been started.

---

## Project Overview

### Vision
Eco Happy is a sustainable stationery and eco-gifting brand founded by Jagruti Khabiya Jain. The company manufactures plantable pencils, seed paper products, upcycled fabric items, and eco-conscious gift hampers. All products are designed to reduce environmental impact while creating meaningful moments.

### Current Status
- **Legacy domain:** happypencils.in (Wix)
- **New domain:** ecohappy.in (Astro + Netlify)
- **Migration:** 47 products, 12 blog posts, 14 pages extracted and structured
- **Ready for:** Content enhancement, image optimization, deployment

### Business Model
- **B2C:** Direct-to-consumer e-commerce (Razorpay checkout)
- **B2B:** Corporate gifting, bulk orders (min. 50–100 units), custom branding
- **Channels:** Website, WhatsApp, email, possibly Amazon (future)

---

## Brand Identity

### Founder
**Jagruti Khabiya Jain**
- Location: Pune, Maharashtra (Laxmi Nagar, Parvati area)
- Phone: +91 94220 62333
- Email (current): contact@happypencils.in
- Email (new): hello@ecohappy.in (to be set up)
- Voice: Personal, grounded, conversational—no corporate jargon
- Authority: Workshop facilitator, sustainable product innovator, educator

### Brand Promise
"We turn waste into wonder. Every pencil you plant becomes a tree. Every gift you give keeps growing."

### Visual Identity

#### Logo
- **File:** `brand-kit/logo-eco-happy.png`
- **Dimensions:** 2285 × 2500 px (transparent PNG)
- **Design:** Lime-green circular splash, dark-green "Eco Happy" script, smile stroke, leaf on "o", ® mark
- **Status:** Raster only (no vector master found in Wix; commission SVG if print needed)

#### Colour Palette
| Role | Hex Code | RGB | Use Case | Contrast |
|---|---|---|---|---|
| **Deep Green** | `#005018` | 0, 80, 24 | Primary text, headings, CTAs, buttons | 9.72:1 on white ✅ |
| **Lime** | `#d0d870` | 208, 216, 112 | Backgrounds, badges, accents | 44.8% logo share |
| **Cream** | `#f0f0b8` | 240, 240, 184 | Page background, section fills | 23.7% logo share |
| **Olive** | `#c0c858` | 192, 200, 88 | Hover states, borders | ⚠️ Fails as text on white |

**Recommendation:** Use deep green (#005018) for all text. Lime and cream for surfaces only.

#### Typography (from Wix, not portable)
- **Headings:** Avenir LT W01 Light (replace with Figtree or Nunito Sans)
- **Body:** DIN Next W01 Light (replace with Inter or Barlow)
- **Buttons/Nav:** Raleway (available on Google Fonts)

#### Photography Style
- **Aesthetic:** Flat-lay, lifestyle, natural light, hands-in-action
- **Tone:** Educational, tactile, relatable (not sterile product shots)
- **Missing:** Workshop photos, founder portrait, team photos, process photos
- **Current:** 200 images from Wix (192 MB originals, 91 MB web-optimised)

---

## Product Catalog

### Categories & Counts

| Category | Count | Status | Notes |
|---|---|---|---|
| Seed Pencils & Pens | 9 | Live | Core product line |
| Festive (Rakhis, kites, flags, toran) | 9 | Live | Seasonal (Jan, Aug) |
| Kits & Seeds (mandala, seed balls, paper, grow-me) | 7 | Live | Gift bundles |
| Upcycled Fabric (bags, sleeves, bedsheet, fabric) | 6 | Live | Zero-waste line |
| Home & Travel (cutlery, brush, kit, coasters, scrub, tea) | 6 | Live | Everyday essentials |
| Notebooks, Diaries, Planners | 5 | Live | Stationery |
| Calendars | 3 | Live | Seasonal (Nov–Dec) |
| Gift Hampers | 2 | Live | Premium bundles |
| **TOTAL** | **47** | | |

### Product Characteristics

#### SKUs
- **Assigned:** 20 products
- **Missing:** 27 products (need Jagruti to assign)
- **Format:** Recommend `ESP###` (Eco Happy Seed Pencil), `EHF###` (Fabric), etc.

#### Pricing
- **Range:** ₹99–₹2,999
- **On Sale:** 20 products (20–40% discounts)
- **Average:** ₹350

#### Inventory
- **Tracked:** 24 products
- **Bulk products:** 4 (100 units, 50 units — require lead time)
- **Customisable:** 7 (with options or custom text fields)

#### Images
- **Total:** 155 product images (47 products × avg. 3.3 images each)
- **Quality issue:** 10 products have <3 images (need lifestyle/hero shots)
- **Alt text:** 0/155 written (critical for SEO + accessibility)
- **Formats:** JPG and PNG, various resolutions (extracted from Wix at original resolution)

#### Descriptions
- **Current state:** 40–70 words per product (Wix copy)
- **Target state:** 150–300 words per product in Jagruti's voice
- **Content:** Expand with use cases, benefits, sustainability angle, care instructions
- **Tone:** First-person, conversational, specific ("A pencil you can plant in your garden" not "Eco-friendly writing instrument")

#### FAQs
- **Current:** 9 generic corporate Q&As (from Wix FAQ app)
- **Need:** Product-specific FAQs (3–5 per product)
- **Examples:** "Do the seeds actually grow?" "How long does the pen write before planting?" "Can I customize with my company logo?"

#### Related Products
- **Current:** None assigned
- **Target:** 2–3 related items per product (e.g., seed-pencil-set + mandala-book + grow-me-kit)

### Key Products (by revenue potential)

1. **Seed Pencil Set** — Best seller, plantable, refillable lead
2. **Mandala Book + Seed Pencil Bundle** — Popular gift, high margin
3. **Gift Hampers** (Sunshine, Furbaby) — Premium price, corporate gifting
4. **Bulk Seed Pencils** — B2B, 100-unit minimum, custom branding
5. **Grow-Me Kit** — Innovative, high engagement, shareable on social

### Retired Products
- **Desk Calendar 2024** — Redirect to `desk-calendar-2026` (automated)

---

## Migration Details

### Source Data
- **Platform:** Wix (happypencils.in)
- **Export date:** 15 September 2026
- **Method:** Headless API extraction + browser automation
- **Assets extracted:** 47 products, 12 blog posts, 14 pages, 200 images, 19 partner logos

### Files Structure (at ~/Documents/Araatrika/files/)

```
package/
├── astro/src/content/
│   ├── products/            # 47 .md files (one per product)
│   ├── guides/              # 12 .md files (blog posts)
│   ├── pages/               # 14 .md files (static pages)
│   ├── data/
│   │   ├── site.json        # Brand info, founder, NAP, social links
│   │   ├── partners.json    # 19 client logos
│   │   └── faq.json         # 9 generic Q&As
│   └── content.config.ts    # Astro content schema
├── netlify/_redirects       # 75 old URLs → new URLs
├── brand-kit/
│   ├── logo-eco-happy.png
│   ├── favicons/
│   └── BRAND-KIT.md
├── assets/                  # 200 original images (192 MB)
├── assets-web/              # 200 web-optimised images (91 MB)
└── data/
    ├── products.csv         # All 47 products
    ├── posts.csv            # All 12 blog posts
    ├── pages.csv            # All 14 pages
    ├── redirects.csv        # URL mapping
    ├── partners.csv         # Client logos
    └── assets-manifest.csv  # Image inventory
```

### Key Extracted Data

#### Products (products.json)
Each product contains:
- `name`, `slug`, `sku`, `category`
- `price`, `salePrice`, `trackInventory`, `stockQuantity`
- `options` (e.g., pen size, color), `customTextFields`
- `images` (with Wix IDs, web paths to `/assets/`)
- `seoTitle`, `seoDescription`
- `wixCollections` (category mappings)
- `migration.todo` (checklist of work needed)

#### Blog Posts (posts.json)
- Title, slug, publish date, word count
- Cover image (1 stock photo on birthday post; 11 original photography)
- Body text (markdown converted from Wix Ricos)
- Tags, author

#### Pages (pages.json)
- Home, about, contact, FAQ, shop categories, press, impact
- Navigation paths (old `/shop-1` → new `/gifting/return-gifts/`)
- Forms (contact form, newsletter signup)

#### URLs & Redirects
- 47 product URLs: `/product-page/{old-slug}` → `/products/{new-slug}/`
- 12 blog URLs: `/post/{old-slug}` → `/learn/{slug}/`
- 14 page URLs: mapped with HTTP 301 status
- Domain alias: `www.ecohappy.in` → `ecohappy.in` (apex, 301)
- Legacy domain: `happypencils.in` → `ecohappy.in` (302, activate after DNS swap)

---

## Technical Architecture

### Stack
- **Frontend:** Astro (static site generation)
- **Hosting:** Netlify
- **CMS:** File-based (Markdown + YAML frontmatter)
- **Payment:** Razorpay (India-focused, UPI/cards/wallets)
- **Analytics:** Google Analytics 4
- **Search Console:** Google Search Console (GSC)
- **Email:** contact@happypencils.in → hello@ecohappy.in (forwarding)

### Domains
- **Canonical:** ecohappy.in (apex)
- **Alias:** www.ecohappy.in (301 to apex)
- **Legacy:** happypencils.in (302 to apex after cutover)
- **GBP:** "Happy Pencils" (kgmid `/g/11f5d4c57t`)

### SEO Architecture
- **Canonical NAP:** Gurudatt Niwas, 95/791, Lane next to Ambedkar School, Gajanan Maharaj Chowk, Laxmi Nagar, Parvati Paytha, Pune, Maharashtra 411009, India
- **Schema:** Organization, LocalBusiness, Person (Jagruti), Product (structured data per item)
- **Sitemaps:** products, guides, pages (auto-generated by Astro)
- **robots.txt:** Allow all; disallow: /admin
- **Meta:** UTF-8, viewport, og: tags, Twitter cards

### Performance Targets
- **Lighthouse:** 90+ (Performance, Accessibility, Best Practices, SEO)
- **Core Web Vitals:** LCP <2.5s, INP <200ms, CLS <0.1
- **Image optimization:** WebP + JPEG, max 1800px, lazy-load below fold
- **Asset size:** <300 KB per page (including images)

---

## Content Strategy

### Product Pages
Each product `.md` file has:

```yaml
---
name: "Product Name"
slug: "product-slug"
sku: "ESPXXX"           # ← Fill in
category: "category"
price: 199
salePrice: null
images:
  - src: "/assets/products/..."
    alt: ""             # ← Write alt text
features: []
faq:                    # ← Add 3–5 product-specific Q&As
  - q: "Do the seeds grow?"
    a: "Yes! Plant the entire pencil..."
relatedProducts: []     # ← Pick 2–3 related items
seoTitle: ""            # ← Keep or refresh
seoDescription: ""      # ← Keep or refresh
---

## [Your 150–300 word description here]
```

### Blog/Guides (12 posts)
Status breakdown:

| Post | Words | Action | Note |
|---|---|---|---|
| Zero Waste Birthday Gifts | 108 | Keep | Expand to return-gifts guide |
| Sustainable Stationery for Luxury Resorts | 118 | Keep | B2B hospitality angle |
| Eco-Friendly Corporate Gifting Trends 2025 | 585 | Keep | Refresh yearly |
| How Small Businesses Can Reduce Carbon Footprint | 658 | Keep | Rewrite with Araatrika's practices |
| International Zero Waste Day | 290 | Keep | Seasonal (30 Mar) |
| Plantable Kites Soaring High | 96 | Keep | Seasonal (Sankranti, Dec) |
| 5 Personalized Christmas Gifting Ideas | 638 | Keep | Refresh Nov each year |
| Truth About Sustainable Products | 307 | Merge | Merge into greenwashing guide |
| Understanding Sustainable Labels | 271 | Merge | Merge into greenwashing guide |
| What Are Sustainable Gifts | 657 | Keep | Solid base for explainer |
| Positive Environmental News 2025 | 430 | Redirect | 301 to `/learn/` |
| 7 Ways to Stay Motivated (Founder) | 658 | Redirect | 301 to `/learn/` |

### Static Pages (14)
- **Home:** Hero, impact, product range, testimonials, CTA
- **About:** Jagruti's story, mission, impact ledger, team, process
- **Shop:** All 47 products, filters by category/price
- **Gifting:** Return gifts, corporate, bulk, custom
- **Learn:** 12 guides (blog archive), seasonal updates
- **Contact:** Form, WhatsApp, email, address, map
- **FAQ:** 9 Q&As (to replace with customer-gathered ones)
- **Press:** Mentions, media kit, partner logos
- **Impact:** Real-time ledger (pencils made, newspaper diverted, women employed)
- **Shipping & Returns:** Policy text
- **Terms:** Legal
- **Privacy:** GDPR/data handling

### Voice & Tone

**Use Jagruti's actual voice:**
- First-person ("I started this because...")
- Grounded, not airy ("We plant trees" not "We're passionate about greenery")
- Educational, not preachy
- Specific examples ("A seed pencil writes for 5 km before you plant it" not "sustainable writing")
- Conversational ("Why not turn your trash into treasure?" not "Waste reduction is imperative")

**Examples from existing Wix copy (good patterns):**
- "The Tea Infuser Steel" — direct, tactile, benefit-first
- Product options: "Choose your pen size: 7mm (thicker, kids) or 5mm (precise, adults)"

---

## Key Decisions

### Domain Strategy
✅ **Both live:** ecohappy.in (canonical) + www.ecohappy.in (alias, 301 to apex)  
✅ **Legacy:** happypencils.in (302 to ecohappy.in after DNS swap, ~30 days)  
✅ **Email:** contact@happypencils.in → forward to hello@ecohappy.in

### Founder Attribution
✅ **Author:** Jagruti Khabiya Jain (all content, Reddit/press responses, social posts)  
✅ **Approval:** Jagruti to approve use of her name in guides + founder bio + schema

### Impact Ledger
⚠️ **Current:** Infographic says "100+ trees saved, 14+ badminton courts of waste, 0.5+ tonnes plastic avoided" (AI-generated, unverified)  
📋 **Action:** Replace with real data + dates + sources (e.g., "As of Sep 2026: X pencils made, Y kg newspaper diverted, Z women employed, W countries shipped to")

### Domain Status (checked 16 Sep 2026)
⚠️ **ecohappy.in is not registered yet** (RDAP: available). Register this week — see project_plan.md Sprint 0 "Purchases & Accounts".
- happypencils.in: GoDaddy, registrant Araatrika, expires 2029-04-21, nameservers ns6/ns7.wixdns.net, transfer/update locks on.
- ecohappy.co.in: available. ecohappy.com: held by an unrelated owner since 2006.

### Workshops & Events
✅ **In scope (16 Sep 2026):** the site will host bookable workshops (public / corporate / school / online) — `src/content/events/`, `/workshops/` hub, Event schema, Razorpay booking. Plan: project_plan.md Sprint 3H.

### Growth System
✅ ecohappy-* skill suite (visibility-os, citability-audit, authority-engine, local-dominance, citation-scoreboard, design-studio, site-monitor, learn-curriculum). Tools in `tools/`, state and reports in `growth/` (never deployed). First audit: `growth/reports/citability-2026-09-16.md`.

### Checkout Flow
**Option A (Razorpay only):** Simple, no shipping/tax logic  
**Option B (WooCommerce headless):** Complex, requires backend  
**Decision pending:** Jagruti to confirm based on order complexity

### Content Ownership
- **Products:** Jagruti (descriptions, FAQs, photos)
- **Blog:** Jagruti (guides, founder stories)
- **User-generated:** Customer photos, testimonials, reviews (future)

---

## Known Gaps

### Content (Needs Jagruti Input)
1. **Product descriptions:** Expand 40–70 words → 150–300 words (47 products)
2. **Alt text:** Write for all 155 product images
3. **Product FAQs:** 3–5 per product, specific to use case (replace generic 9 Q&As)
4. **SKUs:** Assign to 27 missing products
5. **Related products:** Pick 2–3 per product
6. **Brand statement:** Refresh opening paragraph (currently generic)
7. **Impact Ledger:** Real numbers with dates/sources
8. **Customer reviews:** Migrate from Wix if any; gather new ones

### Photography (Needs Google Drive Images)
1. **Workshop photos:** Newspaper rolling, pencil making, team in action
2. **Founder portrait:** Jagruti for `/about/` + Person schema
3. **Team photos:** 2–3 candid shots for `/about/team/`
4. **Process photos:** How products are made (1–2 hero shots)
5. **Product lifestyle:** Better shots for 10 products with <3 images
6. **Customer UGC:** Seed pencils planted, products in use

### Technical (Pending Developer)
1. **Astro setup:** Templates, layouts, component library
2. **Razorpay integration:** Checkout flow, payment confirmation
3. **Google Merchant feed:** Product feed for Google Shopping + AI Overviews
4. **Analytics:** GA4 setup, event tracking, conversion goals
5. **Email forwarding:** contact@happypencils.in → hello@ecohappy.in
6. **WhatsApp Business:** API integration for customer support
7. **Google Business Profile:** Verify ownership, update hours/photos

### Compliance & Admin
1. **GST number:** For footer (if B2B relevant)
2. **Privacy policy:** GDPR/CCPA compliance (currently inherited from Wix)
3. **Shipping policy:** Free pan-India? Threshold? International?
4. **Return policy:** Finalize (currently 30 days for seeds, unclear for others)
5. **Partner permissions:** Confirm display rights for 19 client logos

---

## FAQ for This Knowledge Base

**Q: Can I edit product descriptions directly in the MD files?**  
A: Yes. Each product is in `astro/src/content/products/{slug}.md`. Edit the body text below the YAML frontmatter.

**Q: Where do I add alt text?**  
A: In the YAML frontmatter of each product file, find the `images` array. Add alt text to each image's `alt` field.

**Q: How do I add a new related product?**  
A: In the `relatedProducts` array in the frontmatter, add the product slug (e.g., `seed-pencil-set`).

**Q: What if I find a product with no SKU?**  
A: Add it to the YAML `sku` field. Coordinate with Jagruti for the company's SKU convention.

**Q: How do I know which 27 products need SKUs?**  
A: Check `data/products.csv`. Any row with empty `sku` column needs one.

**Q: Do I need to replace all the Wix images?**  
A: No. Use existing images as-is, but enhance with alt text. If a product has <3 images, request better ones from Jagruti.

**Q: What's the difference between `assets/` and `assets-web/`?**  
A: `assets/` = originals (192 MB, higher resolution). `assets-web/` = optimized for web (91 MB, 1800px max). Use `assets-web/` for deployment.

---

## Version History

| Date | Version | Changes |
|---|---|---|
| 2026-09-15 | 1.0 | Initial extraction from Wix migration |
| 2026-09-16 | 1.1 | Added knowledge base structure |
| 2026-09-16 | 1.2 | Domain status, workshops scope, growth system, first audit |

---

**Last updated:** 16 September 2026  
**Next review:** 23 September 2026 (after Sprint 1 kickoff)
