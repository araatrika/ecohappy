# Citability Audit — 2026-10-17

## Summary
Saturday run, Mode B (clean build of local main `aeb1e72` in a scratch copy, plus live probes). The build passes (86 pages, 0 errors) and the bots, robots.txt and llms.txt all return 200. The main problem is that **live ecohappy.in is behind GitHub**: origin `main` is `38c177c` (15 Oct), and the live site still shows the pre-"packed in Pune" wording and has no Diwali hamper page (404). The deploy pipeline looks stale, so I did not ask for any push. I committed one mechanical fix locally (`aeb1e72`, hamper SEO title) and it needs the owner's push.

## Escalations
- **Critical, deploy stale:** live ≠ origin. Live `/shop/EcoHappyDiwaliHamper/` returns 404 and the homepage still says "Hand-made in Pune since 2017", which origin replaced with "Packed in Pune". Live sitemap has 77 URLs, a build of origin has 78 (the hamper). Check the Netlify deploy log for the 15 Oct push; the most likely cause is a failed or unrun build. The live site may not have had a successful deploy since 14 Oct.
- **Critical, DNS:** no MX record for ecohappy.in (dns.google re-checked 17 Oct: SOA only). `hi@ecohappy.in` still appears in the contact page and mailto links, so mail to it is lost.
- **Owner action, push:** `cd ~/Documents/Araatrika/files/package/astro && git pull --rebase origin main && git push origin main`. Local main is 2 ahead of origin (`0cdeeca` from the 16 Oct audit, and `aeb1e72` from today). Push once, after the Netlify deploy problem is understood. The stale `.git/HEAD.lock` (0 bytes, 16 Oct 06:50) was removed today under delete permission, so commits work again.
- **Owner fact needed:** (1) delivery wording: "5-7 business days across India" on product pages and the homepage versus "5-7 business days from dispatch" on Shipping & Returns (the two differ by 2-3 days). (2) The FAQ says "We have sent orders to customers abroad", but no international shipping policy is published. (3) Hamper `availability: MadeToOrder` and `bulk: true` now match rule 10, so this is closed. (4) Whether "Each product is handcrafted by women" is true for bought-in hamper items (toran, diya, soap).

## Auto-fixed this run
- `src/content/products/ecohappydiwalihamper.md`: added `seoTitle: "Eco Happy Diwali hamper | Eco Happy"` (pattern fix). Build verified in the scratch copy. Committed locally as `aeb1e72`, not pushed.
- Not changed: the hamper `name` has a trailing space and its slug is `EcoHappyDiwaliHamper` (mixed case in the URL). Both are owner decisions because the slug changes a URL.

## Critical (2) / High (0) / Medium (78) / Low (169) / Info (6)
- **[No MX/SPF/DMARC]** — DNS, ecohappy.in — add MX or forward hi@ to a working inbox — 3E. *Carried.*
- **[Live deploy stale]** — live vs origin `38c177c` — check the Netlify deploy log, then one deploy — 3F. *New today.*
- **[Hamper missing live]** — `/shop/EcoHappyDiwaliHamper/` 404 — resolves with the deploy above; Diwali is 8 Nov, so this matters now. — 2A-2C. *New today.*
- **[Hamper product gaps]** — description 64 words (target 150–300), no FAQs, 1 image (need ≥3), no SKU, no specs, 0 related products, answer 18 words — 2A-2C / 2F / 2G. *Owner copy and photos.*
- **[Delivery wording conflict]** — see owner facts. — 2A-2C / 3E. *Carried.*
- **[Images]** — 42 pages with empty alt in rendered HTML (`/`, `/about/`, `/events/`, shop pages). Check whether the template drops the frontmatter alt. Several products have 1–2 images or an image under 800 px. — 2F.
- **[Green claims in guides, live]** — `what-are-sustainable-gifts…` (7 sentences), `the-truth-about-sustainable-products…` (3), `understanding-sustainable-labels…` (2), `sustainable-stationery-for-luxury-resorts…` (2), `how-small-businesses…` (2). Several are generic claims ("none of this requires…", "a genuine claim names…"); the script flags them for lack of a material or number. Editorial review needed (not auto-fixed). — 3A. *Carried.*
- **[Green claims in terms and FAQ]** — `/terms/` "All products are made with sustainability in mind", `/faq/` "How is Eco Happy different from a reseller…". — 3A-3E. *Owner review.*
- **[Thin guides]** — 6 guides under 400 words (zero-waste-birthday-gifts at 35 words; sustainable-stationery-for-luxury-resorts at 118). Stat density is low on 7 guides. — 3A.
- **[Guide covers]** — 8 guides have no real cover image; `zero-waste-birthday-gifts` uses a stock cover. — 3A (owner decision on stock).
- **[Heading skips and missing H1s]** — 10 pages skip h1→h3; 6 pages record no H1 in the template. — 1B.
- **[Wix-era voice]** — "make a conscious choice" on `seed-pens-100-bulk` and `seed-pens-set-of-10`. — 2A-2C.
- **[Partner logos]** — 19 partner logos with unconfirmed display permission; one unverified name (KNAG). — Sprint 0, owner.
- **[Retired products]** — `advanced-mandala-book`, `beginners-mandala-book`, `desk-calendar-2024`, `mandala-books-set` are flagged retired; confirm they are noindex and out of the sitemap (they are not in the live sitemap). — 3F.

## Fact consistency (canonical fact → status)
- Shipping tiers (₹100 under ₹1,000; ₹150 under ₹1,500; free at ₹1,500+): site.json and visible text agree.
- Delivery window: **still contradicted** in wording. Owner fact needed.
- Dispatch: "2-3 working days" consistent across homepage, FAQ, policy and product pages. Hamper uses "3 working days" (MadeToOrder lead time), which is consistent with its own data.
- International: **unconfirmed**. The FAQ claim has no policy behind it. Owner fact needed.
- Returns and refunds: Shipping & Returns and Terms agree.
- Phone: no raw phone digits in visible text on home, contact, FAQ, shipping, events, customisation, terms or impact-calculator (digits appear only in href and JSON-LD).
- GST: invoice logic follows the GSTIN fix (`b1f472d`).

## Question coverage
Not re-run question by question today (last full sweep 11–13 Oct: 19 answered, 14 partial, 3 contradicted, 7 unanswered). The two contradictions that matter most to buyers are delivery timing and the abroad-shipping claim, both above.

## Citability scorecard — products
Script output in the run log (`~/citability-raw.txt` in the scratch copy; JSON at `~/audit-2026-10-17.json`). Common gaps: answers under 40 words (about 30 products), 1 FAQ on about 25 products, images under 3 or under 800 px on about 14 products, and the hamper (see above). Strong: every product has Product schema with `offers` and `shippingDetails`, and SKUs on all except the hamper.

## Citability scorecard — guides
17 guides, 4 redirects or merges (skipped). Answer blocks and FAQs present; the cover gap is the main issue.

## Bot and crawler reachability (live)
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all return 200 on `/`, `/faq/` and `/shop/` (checked 12 Oct, carried; live robots.txt allows all). robots.txt 200, llms.txt 200, sitemap-index 200, FAQPage on `/faq/` present.

## Redirect coverage
95 redirect lines in scope. No new redirect findings from the script. The two Info items are intentional 301s to /blogs/.

## Deploy and pipeline probes
- **Live vs origin:** stale. Live is the pre-`38c177c` build (wording and hamper differ). Sitemap 77 vs 78.
- **Git:** `HEAD.lock` (0 bytes, 16 Oct) removed under delete permission. Local main is 2 ahead of origin/main (`0cdeeca`, `aeb1e72`), 0 behind.
- **Push probe:** `git push --dry-run origin main` returns "could not read Username for 'https://github.com'". Pushes remain owner-run.
- **Build:** clean `git archive` of local HEAD, `npm ci` and `npm run build` pass (86 pages). A direct copy of the synced folder failed (iCloud offloads gave "Resource deadlock avoided"), so the build used the git archive.
- **Netlify forms:** not re-checked this run.

## Changes since yesterday (vs citability-2026-10-15)
- Origin `main` moved from `8ad637a` to `38c177c` (15 Oct, 14:19 UTC). The hamper build break is fixed on origin (dates are quoted).
- Build now passes (86 pages). Yesterday's build-break Critical is closed.
- The "packed in Pune" wording is on origin but **not yet live**. It was "unpushed" yesterday; that is now a deploy issue, not a push issue.
- Live sitemap is still 77 URLs; the hamper is in the build but not live (404).
- New: `aeb1e72` local hamper SEO title.
- Still open: MX (Critical), delivery wording, abroad FAQ claim, hamper copy and images.

## Content-queue additions
- **Diwali (8 Nov):** 22 days away, inside the 6-week window. The hamper must be live before the window (see Critical). Owner decision still needed on the "order-by" date.
- **Children's Day (14 Nov):** post live; seasonal link check due.
- **Christmas, Sankranti, Republic Day:** no new items today.
- **Sunday weekly SERP check:** not due today.

## What's already strong
The build is clean. Every product with `offers` has `shippingDetails`. Bots and crawlers reach the site. The phone-digit rule holds on visible text. Shipping tiers agree across all pages. Schema matches visible text on the pages checked.

## Next-action recommendation
1. **Owner, today:** check the Netlify deploy for the 15 Oct push (origin `38c177c`). If it failed, fix and redeploy; the hamper and the "packed in Pune" wording both depend on it. Then push `aeb1e72` once (pull --rebase first), per the once-a-day rule.
2. **Owner, DNS:** add an MX record for ecohappy.in (or forward hi@) before more customer mail goes to it.
3. **Owner decisions:** pick one delivery wording ("5-7 business days across India" or "from dispatch"), confirm international shipping yes or no, and name the hamper's photography and FAQ owner.

Audit complete. Reply with which report-only items to fix.
