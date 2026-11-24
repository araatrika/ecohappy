# Citability Audit — 2026-10-15

## Summary
Thursday run, pre-launch mode B (live + build). Audited GitHub `main` at `8ad637a` (the newest commit, created by the CMS at 05:15 UTC today) in a cloud copy. **That commit breaks the build**: the new Diwali hamper's `datePublished` and `dateModified` are unquoted YAML dates, so Astro rejects the product and `npm run build` fails. Netlify will fail the same way, so the owner's hamper product cannot deploy until the two dates are quoted. A one-line fix was verified in the cloud copy (build 86 pages, 0 errors); I did not commit it because the commit is not in the Mac repo and I cannot push. Live `ecohappy.in` still matches the last good build, and every AI and search bot checked returns 200. The published email domain still has no MX record, so hi@ecohappy.in cannot receive mail.

## Escalations
- **Owner action (Critical), build break:** on GitHub main, `src/content/products/ecohappydiwalihamper.md`, change `datePublished: 2026-10-14` to `datePublished: "2026-10-14"` and `dateModified: 2026-10-14` to `dateModified: "2026-10-14"`. Verified in a cloud copy of `8ad637a`. Until this is done, the hamper cannot ship and Netlify deploys will fail.
- **Owner action (Critical), DNS:** no MX, SPF or DMARC for ecohappy.in (re-checked 15 Oct via dns.google: no MX answer, only the SOA). Carried from 11–13 Oct.
- **Owner action, push:** the Mac repo has one unpushed commit `f9922cb` ("packed in Pune" copy fix, 54 files). GitHub main has moved on to `8ad637a`, so the Mac needs to pull with rebase before pushing: `cd ~/Documents/Araatrika/files/package/astro && git pull --rebase origin main && git push origin main`. Pushing once today fits the deploy policy, but only after the hamper fix above.
- **Owner check, uncommitted Mac change from 13 Oct:** resolved. `b1451b3` pushed the admin token-forwarding change, and the BaseLayout diff is no longer in `git status`.
- **Owner facts still needed (not re-answered):** (1) delivery wording: product pages and the homepage say "5-7 business days across India" and "dispatched in 2-3 working days", while the Shipping & Returns page says "5-7 business days from dispatch"; the two readings differ by about 2-3 days. (2) The FAQ states "We have sent orders to customers abroad", but no international shipping policy is published. (3) The hamper's `availability: InStock` on a `bulk: true` item (rule 10). (4) Whether "handcrafted by women" is true for bought-in items in the hamper (toran, diya, soap).

## Auto-fixed this run
None committed. Candidate fixes were either on a commit the Mac does not have, or owner copy.

## Critical (2) / High (3) / Medium (117 script, grouped) / Low (170 script, grouped)
- **[Build break on GitHub main]** — `src/content/products/ecohappydiwalihamper.md` (frontmatter dates) — quote both dates — 3F deploy. *New today.*
- **[No MX / SPF / DMARC for the published email domain]** — DNS, ecohappy.in — add MX (or forward hi@ to a working inbox), then SPF and DMARC — 3E. *Carried, re-verified 15 Oct.*
- **[Hand-made claim still live]** — `/`, shop pages, `/shipping-and-returns/` ("small, handmade business: every product is made…"), about copy: "Hand-made in Pune since 2017", "Hand-made in Pune: Rolled and assembled…" — the fix is in unpushed local commit `f9922cb` ("packed in Pune"); needs the push above. Also the shipping policy line (owner-owned page; flag only). — 2A-2C. *Carried.*
- **[Delivery wording conflict]** — product pages (38+) "delivery in 5-7 business days across India" and `/shipping-and-returns/` "5-7 business days from dispatch" versus "dispatched in 2-3 working days" on the homepage — owner fact needed to pick one wording. — 2A-2C / 3E. *Carried.*
- **[Hamper page visible copy]** — `/shop/EcoHappyDiwaliHamper/` renders literal markdown: "**Hamper Includes:**", "**All for just ₹899!**" and "- " list markers, because the body uses backslash-escaped markdown. Also "Each product is handcrafted by women" (claim, owner to confirm). Proposed edit below. — 2A-2C. *New today.*
- **[Owner-owned field]** — hamper `availability: InStock` with `bulk: true`; rule 10 says bulk items are MadeToOrder. Flag only. — owner.
- **[FAQ international claim]** — `/faq/` "We have sent orders to customers abroad" with no published international policy — owner fact needed. — 2G. *Carried.*
- **Medium, script (117 grouped):** 78 og:image width/height/alt missing across pages (site template, carried; ok to defer); 42 product and page images with empty alt in the rendered HTML (`/`, `/about/`, `/events/`, most `/shop/*` pages) — check whether the template drops the frontmatter alt; 17 products with only 1 FAQ (target 3–5); 10 pages with heading skips h1→h3; 8 guides with no cover image (accepted no-stock policy); about 14 products with fewer than 3 images or an image under 800 px (Shopping bar); about 30 answers under 40 words; 27 descriptions under 150 words (editorial, owner).
- **Medium, hamper:** description 104 words (target 120–160); no SKU in Product schema; `categoryName` drift (script proposes "Festive & Seasonal Corporate Gifting"); image 1179×1162 OK.
- **Low (170 grouped):** answer length and FAQ count (as above); Wix-era voice phrases ("make a conscious choice", "eco-conscious") on about 5 product pages; em dashes none in this run.

## Fact consistency (canonical fact → status)
- Shipping tiers (₹100 under ₹1,000; ₹150 under ₹1,500; free at ₹1,500+): site.json and visible text agree; the bedsheet's "Free shipping" at ₹1,599 is consistent.
- Delivery window: **still contradicted** in wording (see High). Owner fact needed.
- Dispatch: "2-3 working days" consistent across homepage, FAQ and policy.
- International: **unconfirmed**, FAQ claim contradicts the absence of a policy (owner fact needed).
- Returns and refunds: Shipping & Returns and Terms agree with each other (no returns on sold products, defect exception). Owner to confirm wording, since this is a legal/policy page.
- Phone: no raw phone digits in visible text on any built page (fixed by `b6018ac`). JSON-LD `telephone` only.
- GST: invoice logic follows the 12 Oct GSTIN fix (`b1f472d`).

## Question coverage
Carried forward from the 11–13 Oct full sweeps (43 questions: 19 answered, 14 partial, 3 contradicted, 7 unanswered). Not re-run question by question today. The two contradictions most likely to affect buyers are the delivery-time wording and the abroad-shipping claim, both above.

## Citability scorecard — products
Summarised (47 live products + the new hamper). Script output in the run log. Common gaps: answers under 40 words (about 30), products with 1–2 FAQs (about 25), images under 3 or under 800 px (about 14), empty image alt in rendered HTML (42 pages). Strong: every product has Product schema with offers, `shippingDetails` (47 of 47 product pages; the 7 missing are category and collection pages, not products), and a SKU, except the new hamper.

## Citability scorecard — guides
17 guides; 4 are redirects or merges (skipped). The Children's Day post (`aa07b21`) is now live (200). Guides have answer blocks and FAQs; cover gap accepted.

## Bot and crawler reachability (live)
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot each returned 200 on `/`, `/faq/` and `/shop/`. robots.txt 200 and llms.txt 200 (live). FAQPage schema present on `/faq/`.

## Redirect coverage
95 redirect lines in the audit scope. No redirect findings from the script this run (the two Info items are intentional 301s to /blogs/).

## Deploy and pipeline probes
- **Live vs build:** live sitemap has 77 URLs, identical to the build of `8ad637a` except the new hamper (not live). Live matches the last good build.
- **Git (Mac):** no `index.lock` or `HEAD.lock`. Local main is 1 ahead of origin/main (`f9922cb`), 0 behind on the Mac's stale ref. GitHub main is `8ad637a`, which the Mac has not fetched.
- **Push probe:** `git push --dry-run origin main` returns "could not read Username for 'https://github.com'". Pushes remain owner-run.
- **Build:** the Mac synced folder could not be built (iCloud offloads and EPERM). A cloud copy of GitHub main was built instead; that failed on the hamper dates, and passed with the one-line fix.
- **Netlify forms:** not re-checked this run.

## Changes since yesterday (vs citability-2026-10-13)
- GitHub main moved from `b1451b3` to `8ad637a`: new hamper product (build-breaking), created by the CMS at 05:15 UTC today.
- The owner pushed `b6018ac` (contact page phone fix) and `b1451b3` (admin token forwarding); both are live or pending in the expected way. The phone-digit finding is closed.
- `aa07b21` (Children's Day post) is now live (was 404 on 13 Oct).
- Live sitemap 77 URLs (was 76).
- The "packed in Pune" fix (`f9922cb`) is still unpushed.
- MX still missing. Delivery wording and abroad FAQ still open.

## Content-queue additions
- **Diwali (8 Nov):** 24 days away, inside the 6-week window. Open items: hamper product ready once the build is fixed; copy for the under-₹500 proposal (76); "Diwali order-by" date needs an owner decision.
- **Children's Day (14 Nov):** post is live; add a check at 6 weeks before (2 Oct passed), confirm the seasonal link from the homepage.
- **Christmas, Sankranti, Republic Day:** no new items today beyond the existing queue.
- **Sunday weekly SERP check:** not due today (Thursday).

## What's already strong
Every live product and guide has schema that matches visible text. The bot and crawler checks are clean. Green-claim wording is mostly specific. The phone-digit rule is now met. Live sitemap and build agree.

## Next-action recommendation
1. **Owner, today:** quote the two dates in the hamper file on GitHub main, so Netlify builds again. Then pull-rebase and push `f9922cb` once, under the once-a-day rule (Jagruti or Vaibhav).
2. **Owner, DNS:** add MX for ecohappy.in before any more customer-facing email goes to hi@ (3E).
3. **Owner decisions:** pick one delivery wording ("5-7 business days across India" vs "from dispatch") and confirm international shipping yes/no; then the FAQ and product pages can be made consistent in one pass.

Audit complete. Reply with which report-only items to fix.
