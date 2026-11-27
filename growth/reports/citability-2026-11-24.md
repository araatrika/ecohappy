# Citability Audit — 2026-11-24

## Summary
Mode B on a clean cloud build of the owner's GitHub `main` plus the 44 local-only files (92 pages, 0 errors), with live probes against ecohappy.in. Live matches GitHub `main` (c15cf57), apart from the two newest blog posts that exist only on the Mac. The automated script reports 0 Critical, 0 High and 61 Medium / 76 Low / 6 Info, but the manual AEO checks found **one Critical** (the public GitHub repository now contains the private `growth/` folder, `knowledge.md`, the outbox drafts and reports) and **one High** (several live product pages say "ships within 7 days", which contradicts the shipping policy). Deploy probe: live is not stale relative to GitHub `main`. Git: GitHub `main` has moved on and the Mac's copy of `origin/main` is out of date. Nothing was pushed and nothing was auto-fixed this run.

## Escalations
1. **CRITICAL — private working files are in the public repo.** `github.com/araatrika/ecohappy` is readable without credentials. Commit `c15cf57` (author vaibhav-labs, 24 Nov 21:35 IST, "ops: add growth tracking, skills, tools, and knowledge docs") adds about 147 files: `growth/` (question bank, outreach log, outbox drafts, content queue, ~100 reports), `knowledge.md`, `project_plan.md`, `skills/`, `tools/`. Found by scan: no live credential values. The Razorpay variable names only, the owner's phone number, a Netlify-account email and NIXI ticket references are present. Owner action: make the repo private now (GitHub settings, owner-only). Then remove the working files with a commit and decide whether to rewrite history, because the files are already public and may be cached. Rotate any secret the owner believes was ever in these files.
2. **Owner fact needed — shipping time contradicts policy (High).** The live pages Paddy Toran (x2), Plantable Kites, Seed Rakhi Sunflower, Ecohappy Diwali Hamper and Plantable Flags say "ships within 7 days" (or "dispatched within 7 working days"). The policy and site.json say dispatch in 2–3 working days. Owner to confirm whether festive décor really takes 7 days. If yes, update the policy page and the FAQ; if no, correct the template copy (owner-approved wording).
3. **Git divergence (not an emergency, but a push will not work as-is).** GitHub `main` = `c15cf57`, which contains `d48b831` plus four commits (`55e46ba`, `7ce915c`, `607d622`, `c15cf57`). These are rewritten copies of the Mac's `250be5b`, `a664936`, `69a6c61` and the growth commit. The Mac's local `origin/main` ref still points at `d48b831`, so `git status` shows "8 ahead, 0 behind", which is misleading. Before any push the owner needs to reconcile (pull --rebase, check for duplicate content). The Mac commits also include `83818b2` (Pune Diwali post) and `9a8e402` (Black Friday guide), which are not live.
4. **Owner fact needed (carried over):** cash on delivery; Diwali last order date; Paddy Toran dispatch (item 2); safety wording in seed-pencil FAQs; SKU for the Diwali hamper (Medium).
5. **Push still needed for seasonal work:** the Christmas refresh (13 Nov) and the Children's Day change are in the Mac's commits but not on GitHub. Christmas is 31 days away. The owner would need to push after the reconciliation in item 3.

## Auto-fixed this run
None. Reasons: the Mac home volume reported 0 bytes free; a fix commit on the Mac would stack onto a diverged history; and item 1 must be resolved by the owner first. A local clean build was used to verify all content.

## Critical (1) / High (1) / Medium (61 script + 2 manual) / Low (76 script)
- **[Public repo exposes growth/, knowledge.md, skills/, tools/]** — GitHub `main` c15cf57 — owner: make repo private, then remove files — Sprint 0 / 3F
- **[Shipping time "within 7 days" on 6 live product pages vs policy 2–3 working days]** — `shop/paddy-toran/`, `shop/plantable-kites-set-of-10/`, `shop/seed-rakhi-sunflower/`, `shop/ecohappydiwalihamper/`, `shop/plantable-tricolour-flags-pack-of-30/` (and the same template on other festive pages) — owner fact needed — 1C / 2A-2C
- **[No MX/SPF/DMARC for ecohappy.in]** — Medium while only contact@happypencils.in is published — owner: set up hi@ecohappy.in mail or keep the old address — 3E
- **[Script Medium: image alt missing on home, about, events; 800 px shortest-side images on 6 products; 2–3 images on 10 products; SKU missing on the Diwali hamper]** — 2F / Sprint 0
- **[Script Medium: stat density and thin word counts on 9 guides; unsubstantiated green-claim sentences in 5 guides, FAQ and terms]** — green-claim wording needs owner review (not auto-editable) — 3A
- **[Script Low: answer blocks 14–36 words on 15+ products; 1 FAQ on 3 products]** — 2A-2C / 2G

## Fact consistency (canonical fact → pages)
- Shipping tiers (under ₹1,000 ₹100 · ₹1,000–1,500 ₹150 · above ₹1,500 free): **agree** on Shipping & Returns, site.json and the shop pages sampled.
- Dispatch 2–3 working days: **agree** on Shipping & Returns, FAQ and most product pages ("usually within 3 working days"). **Contradicted** on the festive-décor template pages ("ships within 7 days").
- Delivery 5–7 business days across India: **agree** everywhere sampled.
- International: **agree**. Shipping page and FAQ both say "priced by destination and weight, via WhatsApp". The 11 Nov gap is closed.
- GST invoice / GSTIN 27BSBPK1519C1Z8: printed on the live Shipping & Returns page. Owner to confirm the GSTIN is final.
- Contact: `contact@happypencils.in` used on the live policy page (stopgap). No MX for ecohappy.in.
- Raw phone digits in visible text (owner rule): **none** found in the built HTML.

## Question coverage
Not re-scored this run (question-bank file not re-read in full; the previous run's mapping stands). Live FAQ answers shipping, international and delivery questions consistently with the canonical facts. The festive product pages answer "how soon will X be dispatched?" with a fact that contradicts policy (see Escalations, item 2).

## Bot reachability and deploy probe
- `/faq/` returns 200 to GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot and a browser UA.
- robots.txt allows all; sitemap-index references sitemap-0.xml. llms.txt returns 200.
- Live sitemap = 82 URLs. Cloud build = 84 URLs. Difference = the two newest posts (Pune Diwali spike, Black Friday returns), which are local-only. Live = GitHub `main` build.
- FAQPage JSON-LD present on /faq/. Product pages carry shippingDetails + hasMerchantReturnPolicy on all product pages; the 7 non-product collection pages correctly carry none.
- Retired `mandala-books-set-with-colour-pencils` is not in the sitemap (OK), but the TOP_PRODUCTS config still lists it.

## Content-queue additions
Christmas (25 Dec) refresh is in local commits only: not on the live site. Children's Day (14 Nov) passed. New Black Friday/returns guide (local) and Pune Diwali-spike post (local) are unpublished. Owner push needed after reconciliation (Escalations, item 5).

## What's already strong
Bots are all allowed, FAQ schema is present, shipping tiers are consistent across site.json and the policy page, the international line is now stated, no raw phone digits are in visible text, the Christmas guide no longer carries the "ships worldwide" overclaim, and live product schema carries merchant return and shipping fields.

## Next-action recommendation
1. **Owner, today:** make `araatrika/ecohappy` private on GitHub, and confirm what else should be removed from it (Escalations, item 1).
2. **Owner:** confirm festive-décor dispatch time (7 days vs 2–3), then approve wording (Escalations, item 2).
3. **Owner:** after items 1–2, reconcile Mac commits with GitHub (`git fetch`, `pull --rebase`, check duplicates), then push once so the Christmas refresh and the Black Friday/Pune posts can go live (Escalations, items 3 and 5).

Audit complete. Reply with which report-only items to fix.
