# Citability Audit — 2026-10-18

## Summary
Sunday run, Mode B. Local main `aeb1e72` was built in a scratch copy (`npm run build`: 86 pages, 0 errors) and audited with the script plus live probes. The site is **not** being fixed by pushes right now: origin `main` is `38c177c` (15 Oct), yet live ecohappy.in is still on the pre-38c177c build (Diwali hamper page 404; live sitemap 77 URLs vs 78 in the build). The Netlify deploy from `38c177c` has not gone live, so the pipeline is stale and **nothing was pushed**. The domain still has no MX record, so the published contact email cannot receive mail. Diwali is 8 Nov (21 days out).

## Escalations
- **Critical, deploy stale:** live ≠ origin. Live `/shop/EcoHappyDiwaliHamper/` returns 404; the build and origin have it. Live sitemap 77 vs build 78 (diff = the hamper URL only). Check the Netlify deploy log for the 15 Oct and later builds. Unchanged since the 17 Oct run, so this is now at least 3 days old.
- **Critical, DNS:** no MX for ecohappy.in (dns.google re-checked 18 Oct: no answer, SOA only). `hi@ecohappy.in` appears on the contact page, in the JSON-LD `email`, and in mailto links.
- **Git pipeline (OS rule 6):** `HEAD...origin/main` = 2 ahead, 0 behind. Oldest waiting commit `0cdeeca` (16 Oct). No `index.lock` or `HEAD.lock` present. `git push --dry-run origin main` fails with "could not read Username for 'https://github.com'", so no scheduled run can push. Owner push command, once the Netlify issue is understood: `cd ~/Documents/Araatrika/files/package/astro && git pull --rebase origin main && git push origin main`.
- **Owner fact needed (delivery wording):** product pages and `site.json` say "5-7 business days across India"; Shipping & Returns says "5-7 business days from dispatch" (dispatch 2-3 days on top). The two read differently. Due before 22 Oct per the content queue.
- **Owner fact needed (international):** the live FAQ says "We have sent orders to customers abroad", but no international shipping policy is published in `site.json` or on Shipping & Returns. Yes/no and the policy wording are needed.
- **Owner fact needed (minimum order):** `plantable-kites-set-of-10` says "Minimum order: 10 units"; the FAQ says minimums are "50 and 100-unit sets" depending on product. Confirm the real MOQ per product.
- **Owner fact needed (COD, 2027 calendars, last Diwali order-by date):** still unanswered (see question bank).

## Auto-fixed this run
None. No file was changed this run. The Diwali hamper `seoTitle` fix from 17 Oct is already committed as `aeb1e72`.

## Critical (2) / High (0 real; script reported 5, all false positives) / Medium (105) / Low (169) / Info (7)
- **[No MX/SPF/DMARC]** — DNS, ecohappy.in — add MX or forward `hi@` to a working inbox — 3E. *Carried.*
- **[Live deploy stale]** — live vs origin `38c177c` — check the Netlify deploy log, then one deploy — 3F. *Carried, unchanged since 17 Oct.*
- **[Hamper 404 live]** — `/shop/EcoHappyDiwaliHamper/` — resolves with the deploy above; Diwali 8 Nov — 2A-2C. *Carried.*
- **[Script High, false positive] `_redirects:15` and `_redirects:47`** — the script reads the stale package file `files/package/netlify/_redirects`, which still points at `/shop/seed-colour-pencils-set-of-2-boxes/` and `/shop/colour-pencils-set-of-2-boxes/` (both gone). The deployed `astro/public/_redirects` (110 lines) does not contain those targets. Proposal: retire or regenerate the package `netlify/_redirects` so the script stops reporting them — 3F. *Owner/ops decision (not auto-edited).*
- **[Script High, false positive] Images for `EcoHappyDiwaliHamper.md` and `mandala-book.md`** — the files exist under `astro/public/assets/products/…` (img_5194.jpeg; mandala-book-1/2.jpg); the script only looked in the package `assets-web`. No action needed; fix the script path.
- **[Retired product still in content]** — `mandala-book.md` is `retired: false` but the config's TOP_PRODUCTS still lists the retired `mandala-books-set-with-colour-pencils` — owner to name a replacement — 2A-2C.
- **[Hamper product gaps]** — description short (64 words), no FAQs, 1 image (need ≥3), no SKU, 0 related products. Owner copy and photos — 2A-2C / 2F / 2G. *Carried.*
- **[Delivery wording conflict]** — see owner facts above — 2A-2C / 3E. *Carried.*
- **[Green claims in guides, live]** — generic sustainability sentences in `what-are-sustainable-gifts…`, `the-truth-about-sustainable-products…`, `understanding-sustainable-labels…`, `sustainable-stationery-for-luxury-resorts…`, `how-small-businesses…`. Owner review — 3A. *Carried.*
- **[Green claims in terms and FAQ]** — `/terms/` "All products are made with sustainability in mind"; `/faq/` "How is Eco Happy different from a reseller…". Owner review — 3A-3E. *Carried.*
- **[Images]** — several products have 1–2 images or an image under 800 px (Shopping bar). Photography list — 2F. *Carried.*
- **[Thin guides and description lengths]** — 6 guides under 400 words; product descriptions 110–148 words on about 15 products (target 150–300). — 3A / 2A-2C.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
- Dispatch "2-3 working days": `site.json`, Shipping & Returns, FAQ and product pages agree (product pages say "about 3 working days" for made-to-order; consistent with the upper end).
- Delivery "5-7 business days": FAQ, product pages and `site.json` agree on the number; Shipping & Returns says "from dispatch". **Contradiction in wording** — owner fact needed.
- Shipping charges (₹100 up to ₹1,000; ₹150 up to ₹1,500; free above ₹1,500): `site.json` tiers match FAQ and the description meta. No contradiction found.
- International: FAQ says "sent orders abroad"; no published policy. **Missing / owner fact needed.**
- Payment (Razorpay: cards, UPI, net banking): FAQ agrees. Checkout is now reporting "Razorpay keys present" (create-order returns 400 on a non-JSON body); not yet tested end to end.
- COD: not mentioned on any page; still "owner fact needed".
- GST invoice: footer and product pages say "available on request" (GSTIN pending per the brief). Consistent with the hidden GST line; GSTIN still owner-owned.
- Contact: WhatsApp and phone digits appear only in `href`s and JSON-LD (`telephone` allowed). No raw digits found in visible text on `/contact/` this run.

## Question coverage (summary; full mapping updated in growth/question-bank.md)
43 questions tracked · 19 answered · 14 partial · 3 contradicted/unsubstantiated · 7 unanswered (unchanged from 11 Oct; no page changed since then on the live site). Open gaps: COD, 2027 calendars, last Diwali order-by date, sustainable wedding return gifts, Children's Day gifts, seed viability window, and the 500+ unit lead time.

## Citability scorecard — products
Mode B (live build) checks: all 47 product pages carry Product schema with `shippingDetails` and `hasMerchantReturnPolicy` (47/47). Offer price equals visible price on the sampled pages. Individual product-level scores are in the JSON run output; the main gaps are the Medium image and description counts above.

## Citability scorecard — guides
Guides: 17 scanned. 6 under 400 words (zero-waste-birthday-gifts at 35 words is the lowest). Stat density low on 7 guides. Answer blocks present on most guides; a few exceed the 40–60 word target.

## Redirect coverage
Deployed `astro/public/_redirects`: 110 lines; no dead targets found in the deployed file. The package `netlify/_redirects` (99 lines) has 2 dead targets (not deployed). Chains: none found.

## Bots and reachability (live, 18 Oct)
GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot all return 200 on `/faq/`. robots.txt allows all and lists the sitemap. `llms.txt` returns 200. `sitemap-index.xml` present; live sitemap-0 has 77 URLs.

## Content-queue additions
Diwali 8 Nov is 21 days out. Two round-up gaps (SERP check 18 Oct): "sustainable corporate Diwali gifts India 2026" (top results: Zaggle, Enkash, Ugaoo, HelpUsGreen, Bombay Sweet Shop, Giftpack; no Eco Happy presence seen) and "eco friendly return gifts India wedding 2026" (top results: Nestasia, DigiRake, Venuelook, Reign Green, GlobalLinker; no Eco Happy presence seen). Both logged in content-queue.md.

## Weekly competitor scan (Sunday, 18 Oct)
- Plantable pencils India: brownliving.in (pack of 10; pack of 4 pen + 6 pencils), sadhguru/Isha Life (pen set of 2), hunarsetu (pack of 5), vibecity, globallinker. Eco Happy is not in the top results. Gap to close: a comparison-led product answer with a measured germination/writing figure (ledger-gated), and a Brown Living reference only as a neutral competitor, never as a claim.
- Corporate Diwali sustainable gifts: round-ups by Zaggle, Enkash, Ugaoo, HelpUsGreen, Bombay Sweet Shop dominate. These are round-up pages, so the authority-engine should pitch Eco Happy into a 2026 round-up (draft-only).
- Eco-friendly wedding return gifts: Nestasia, DigiRake, Venuelook, Reign Green. Content gap: "sustainable wedding return gifts" is still unanswered on our site.

## What's already strong
Organization, Product and FAQPage schema are present and consistent; all 47 products carry merchant shipping/return fields; the AI crawlers all return 200; the Diwali hamper's build break is fixed on main; and the bank of answered buyer questions is growing (19 answered, up from 15 on 28 Sep).

## Next-action recommendation
1. Owner: check the Netlify deploy log for `38c177c` and trigger one deploy, since live is stale and the Diwali hamper 404s (3F; before 22 Oct). Then push the 2 local commits after `git pull --rebase`.
2. Owner: add an MX record for ecohappy.in or forward `hi@` (3E; Critical). Then one live test enquiry.
3. Owner: answer the 4 owner facts (delivery wording, international shipping, MOQ per product, COD), so the FAQ and product pages can be made consistent.

Audit complete. Reply with which report-only items to fix.

## Changes since yesterday (vs citability-2026-10-17)
- Git: origin main unchanged at 38c177c; local main unchanged at aeb1e72 (no new commits, nothing pushed). Still 2 ahead.
- Live: still the pre-38c177c build; hamper 404 unchanged; sitemap 77 vs 78 unchanged.
- DNS: still no MX (unchanged, Critical).
- Script totals: 0 Critical / 5 High / 105 Medium / 169 Low / 7 Info. The 5 Highs are false positives (2 from the stale package `_redirects`, 3 from images the script couldn't find in the package `assets-web`). Yesterday's report counted 2 Critical and 0 High under the older rules.
- New: weekly SERP scan (Sunday) with two Diwali and wedding round-up gaps added to content-queue; question bank coverage line for 18 Oct; config.md note.
