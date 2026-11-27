# Citability Audit — 2026-11-25

## Summary
Mode B on a clean cloud build of GitHub `main` (c15cf57) plus the 43 local-only files from the Mac's 8 unpushed commits (92 pages, 0 errors), with live probes against ecohappy.in. The automated script reports 0 Critical, 0 High, 61 Medium, 76 Low and 6 Info, the same counts as 24 Nov. Two items from yesterday are still open and one is worse: the public GitHub repository still exposes the private `growth/`, `knowledge.md`, `project_plan.md`, `skills/` and `tools/` folders (confirmed by an anonymous clone today), and six or more live festive pages still say "ships within 7 days" against a 2–3 working-day policy. Deploy probe: live matches GitHub `main`. Git: the push dry-run is refused by the git proxy (this session is not authorised for `araatrika/ecohappy`), so nothing can be pushed from automation. Nothing was pushed and nothing was auto-fixed this run.

## Escalations
1. **CRITICAL — private working files are still in the public repo.** `github.com/araatrika/ecohappy` clones without credentials today and contains `growth/`, `knowledge.md`, `project_plan.md`, `skills/`, `tools/` (added in commit `c15cf57`, author vaibhav-labs, 24 Nov). Owner action: make the repo private now in GitHub settings. Then remove those folders by commit, decide whether to rewrite history, and rotate any secret the owner believes was ever in them. The scan earlier found no live credential values, but the Netlify-account email, the owner's phone number and NIXI ticket references are visible.
2. **Owner fact needed — shipping time contradicts policy (High, live).** These live pages say "ships within 7 days" or "dispatched within 7 working days": `shop/paddy-toran/` (three places, including the FAQ answer), `shop/ecohappydiwalihamper/`, `shop/seed-rakhi-sunflower/`, `shop/seed-rakhi-lady-finger/`, `shop/seed-rakhi-evil-eye-band/`, `shop/seed-rakhi-pumpkin/`, `shop/seed-rakhi-spinach-and-bittergourd/`, `shop/seed-rakhi-festive-kit/`, `shop/plantable-kites-set-of-10/`, `shop/plantable-tricolour-flags-pack-of-30/`, `shop/festive-corporate-gifting/`, plus `blogs/maharashtras-flower-ban-and-wedding-return-gifts/`. The policy page and site.json say dispatch within 2–3 working days. The owner needs to say whether festive décor really takes 7 days. If yes, the policy page and FAQ must say so. If no, the template copy is corrected with owner-approved wording.
3. **Git divergence (blocks any push).** GitHub `main` is `c15cf57`, which carries rewritten copies of the Mac's `250be5b`, `a664936`, `69a6c61` and the growth commit. The Mac's `origin/main` ref is stale at `d48b831`, so `git status` shows "8 ahead" and hides the divergence. The Mac's commits include `83818b2` (Pune Diwali spike post) and `9a8e402` (Black Friday returns guide), neither live. Owner: reconcile (fetch, rebase, drop duplicates) and push once.
4. **Owner facts still needed (carried over):** cash on delivery; Diwali last order date; SKU for the Diwali hamper (Medium); safety wording in the seed-pencil and Children's Day FAQs; Paddy Toran dispatch (item 2).
5. **Seasonal push still pending.** The Christmas refresh (13 Nov target) and the Children's Day change are in the Mac's local commits only. Christmas is 30 days away.
6. **No MX/SPF/DMARC for ecohappy.in** (Medium while only contact@happypencils.in is published). DNS-over-HTTPS shows no MX answer today. Owner: set up hi@ecohappy.in mail or keep publishing the old address.
7. **Git proxy refused the push dry-run** (403, repository not in this session's authorised set). Automation cannot push to `araatrika/ecohappy` from this environment. Owner push from the Mac is the only route, after item 3.

## Auto-fixed this run
None. The Mac home volume has 0 bytes free, so a fix commit there would fail or stack onto diverged history, and item 1 must be settled by the owner first. Every finding below needs owner copy or a fact, so none is mechanical.

## Critical (1) / High (1) / Medium (61 script + 2 manual) / Low (76 script) / Info (6)
- **[Public repo exposes growth/, knowledge.md, project_plan.md, skills/, tools/]** — GitHub `main` c15cf57 — owner: make repo private, then remove files and decide on history — Sprint 0 / 3F
- **[Festive product and blog pages say "ships within 7 days" vs policy 2–3 working days]** — listed in Escalations item 2 — owner fact needed — 1C / 2A-2C
- **[No MX/SPF/DMARC for ecohappy.in]** — Medium while only contact@happypencils.in is published — owner — 3E
- **[Image alt missing on home, about, events]** — `index.html`, `about/`, `events/` — owner/template fix — 2F
- **[Images under 800 px shortest side]** — advanced and beginners mandala books (756 px), customised-seed-pencils-50 (720 px), mandala-book (690 × 630, 560 × 935), mandala-books-set (756 px) — photography — 2F
- **[Products with 1–2 images]** — ecohappydiwalihamper (1), mandala-book (2), multicolour-laptop-sleeve (2), upcycled-cloth-bags-set-of-5 (1) and others — photography — 2F
- **[SKU missing on the Diwali hamper]** — owner assigns — Sprint 0
- **[Thin guides and low stat density]** — 342 to 357 word guides and 120–288 word guides (kites, luxury resorts, zero-waste, labels) — 3A
- **[Unsubstantiated green-claim sentences]** — greenwashing guide (2), sustainable-gifts guide (4), luxury-resorts guide (2), zero-waste guide (5 flagged; most are questions, check manually), FAQ (1), terms (1) — wording needs owner review, not auto-editable — 3A
- **[Product descriptions outside 150–300 words]** — several products, mostly under 150 (bamboo toothbrush 82, hamper 64) or over 130 — 2A-2C
- **[Answer blocks outside 40–60 words]** — about 45 products, mostly 14–39 words — 2A-2C
- **[Single FAQ on 12+ products]** — 2G
- **[Wix-era voice "make a conscious choice"]** — seed-pens-100-bulk, seed-pens-set-of-10, upcycled-diary-a5 — 2A-2C
- **[H1 not recorded on six page templates (script)]** — about, gifting-corporate, gifting-return-gifts, home, learn, shop-home-and-travel. Checked by hand: the built home, about, events and shop pages each have exactly one H1, so this is a script-side gap, not a site defect — 1B
- **[Retired products still listed in TOP_PRODUCTS config]** — mandala-books-set-with-colour-pencils (config only; not in sitemap) — owner to name a replacement

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Shipping tiers (under ₹1,000 ₹100 · ₹1,000–1,500 ₹150 · above ₹1,500 free): agree on the policy page, FAQ and sampled product pages.
- Dispatch 2–3 working days: agree on the policy page, FAQ and most products ("usually within 3 working days"). Contradicted on the festive template pages listed in Escalations item 2.
- Delivery 5–7 business days across India: agree everywhere sampled.
- International: agree. The policy page and FAQ both say "priced by destination and weight, via WhatsApp". The FAQ's "Yes, we have sent orders abroad" matches the owner's 18 Oct answer; no contradiction left.
- GST invoice / GSTIN printed on the live policy page: owner to confirm the GSTIN is final.
- Contact: contact@happypencils.in is the published address (stopgap). No MX for ecohappy.in.
- Raw phone digits in visible text (owner rule): none found in the built HTML of the 92 pages.
- Owner fact needed: cash on delivery (not on policy page); Diwali last order date (not on any page).

## Question coverage
Not re-scored in full this run; the mapping from the previous run stands. The shipping, delivery and international questions are answered consistently on /faq/ and the policy page. "How soon will X be dispatched?" is answered wrongly on the festive product pages (see Escalations item 2).

## Bot reachability and deploy probe
- /faq/ returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot user agents.
- Live sitemap-0.xml lists 82 URLs. The cloud build has 92 HTML pages, including the two local-only posts (Pune Diwali spike, Black Friday returns guide). Live = GitHub `main` build, which is the expected state.
- FAQPage JSON-LD present on /faq/. Of 54 shop directories in the build, 47 product pages carry shippingDetails and hasMerchantReturnPolicy; the other 7 are collection pages, which correctly carry neither.
- The Maharashtra flower-ban blog post and the festive corporate gifting page carry the "7 days" wording; both are added to Escalations item 2.

## Content-queue additions
No edits written this run (the content-queue file was not read in full and the Mac volume is full). Queue entries to add next run: Christmas (25 Dec) refresh in the Mac commits, not yet live; Black Friday returns guide (local, 23 Nov) to publish after the push; festive dispatch wording (Escalations item 2) once the owner decides.

## Changes since yesterday (vs citability-2026-11-24)
- Still open, unchanged: the public-repo exposure (Critical), the 7-day shipping contradiction (High), the Mac-vs-GitHub divergence, no MX for ecohappy.in, the seasonal push.
- Expanded: the 7-day wording is now confirmed on two more live pages: the festive corporate gifting page and the Maharashtra flower-ban blog post.
- Unchanged counts: script 0 Critical / 0 High / 61 Medium / 76 Low / 6 Info. Live sitemap 82 URLs. Bots 200. No phone digits.
- New this run: the git proxy now refuses even the dry-run push (403, repo not authorised for this session). Previous runs were told "no credentials"; the cause is now explicit.

## What's already strong
Bots are all allowed and return 200. FAQ schema is present. Shipping tiers agree across the policy page, FAQ and site.json. The international line is stated consistently. No raw phone digits in visible text. Product schema carries merchant shipping and return fields on every product page. The "ships worldwide" overclaim no longer appears in the built site.

## Next-action recommendation
1. **Owner, today:** make `araatrika/ecohappy` private on GitHub and remove the growth, knowledge, project_plan, skills and tools folders from it (Escalations, item 1).
2. **Owner:** confirm festive-décor dispatch time (7 days vs 2–3) and approve the wording for the nine-plus pages (Escalations, item 2).
3. **Owner:** reconcile the Mac commits with GitHub (fetch, rebase, drop duplicates), then push once so the Christmas refresh, Black Friday guide and Pune Diwali post go live (Escalations, items 3 and 5).

Audit complete. Reply with which report-only items to fix.
