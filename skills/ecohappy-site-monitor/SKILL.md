---
name: ecohappy-site-monitor
description: >
  Daily health check for ecohappy.in (Astro on Netlify, Razorpay checkout) — dormant until a
  Netlify preview URL exists (Sprint 3), rehearsal mode against staging, then every 2 hours for
  72 hours from cutover (19 Nov 2026) and daily after. Checks page availability, the www→apex
  and happypencils.in→ecohappy.in redirects, all 71 Wix-URL redirects (sample daily, full
  weekly), images, the Razorpay order/verify/CDN chain, the contact form and WhatsApp link,
  SEO integrity of built HTML (Product schema price = visible price), sitemap hygiene, and a
  GSC/Merchant Center indexing tracker. Auto-fixes only mechanical SEO regressions; surfaces
  Critical/High prominently. Triggers: "site health", "is the site up", "check redirects",
  "cutover watch", "payments working?", or the scheduled run.
---

# Eco Happy Site Health Monitor

**Read `ecohappy-visibility-os` SKILL.md first** (autonomy rules 5–8 govern pushes and
privacy). Read `growth/config.md`: `LIVE_URL`, `PREVIEW_URL`, `LEGACY_URL`, `CUTOVER_DATE`,
`REPO_PATH`, `PAYMENT_CREATE_ORDER_PATH` (default `/api/create-order`),
`PAYMENT_VERIFY_PATH` (default `/api/verify-payment`), `TOP_PRODUCTS` (10 slugs; default = the
five "most popular" on the old home page + five bulk/hamper items).

**Mode by date:** no `PREVIEW_URL` and not live → report "dormant — nothing to probe" in one
line and stop. `PREVIEW_URL` set → **rehearsal**: run everything against it, including the
full redirect table, so cutover day has no surprises. From `CUTOVER_DATE`: **live**.

Script: `~/Documents/Araatrika/tools/ecohappy_health_check.py --base-url <url>
[--legacy https://www.happypencils.in] [--redirects <path>/netlify/_redirects --sample 15 | --all]
[--top-products slug,slug,…]` → JSON. Then the SEO checks below on `dist/` (or fetched HTML).

## 1 — Page availability (Critical if non-200; Warning if > 3,000 ms)

`/` · `/shop/` · the 8 category pages (`/shop/seed-pencils-and-pens/`,
`/shop/notebooks-diaries-and-planners/`, `/shop/calendars/`, `/shop/festive/`,
`/shop/home-and-travel/`, `/shop/upcycled-fabric/`, `/shop/kits-and-seeds/`,
`/shop/gift-hampers/`) · `TOP_PRODUCTS` (10) · `/learn/` · `/about/` · `/contact/` · `/faq/` ·
`/gifting/corporate/` · `/gifting/return-gifts/` · `/gifting/bulk-and-custom/` ·
`/sitemap-index.xml` · `/robots.txt` · `/404` returns 404 with the branded page.

## 2 — Redirect integrity

| Check | Expectation | Severity if wrong |
|---|---|---|
| `https://www.ecohappy.in/*` | 301 → `https://ecohappy.in/*` (one hop) | Critical |
| `https://www.happypencils.in/*` and apex | 301 → ecohappy.in (only once DNS points at Netlify; before that record "legacy still on Wix") | Critical post-swap |
| 71 Wix paths from `netlify/_redirects` (`/product-page/*` → `/products/*/`, `/post/*` → `/learn/*/`, pages) | 301 → final 200, ≤ 1 hop | High (404/500) · Medium (chain > 1 hop) |
| Retired product `desk-calendar-2024` | → `/products/desk-calendar-2026/` (2027 once it exists) | High |
| Trailing-slash / clean-URL variants | 200, or 301 to the canonical form; canonical tag matches | Medium |

Daily: `--sample 15` (rotating). Sundays, rehearsal runs and cutover day: `--all`.

## 3 — Images (Critical if non-200)

Logo (`/assets/brand/logo-eco-happy.png` or the built path), default OG image, home hero
flat-lay, first image of the first three `TOP_PRODUCTS`, `/favicon.ico` + the 180/192/512 icons.

## 4 — Payment workflow (Critical — a broken checkout is lost revenue)

Razorpay Standard Checkout via Netlify Functions (if the owner picks WooCommerce headless
instead, replace steps A–B with a `GET <store>/wp-json/wc/store/v1/products?per_page=1` →
200 probe and note the change in `growth/config.md`).

| Step | Probe | Healthy | Broken |
|---|---|---|---|
| A — order creation | `POST {} → PAYMENT_CREATE_ORDER_PATH` | **400** (validation fired; credentials present) | 500 + "credentials"/"not configured" → env vars missing · 404 → function not deployed · 502/503 → Netlify |
| B — verification | `GET PAYMENT_VERIFY_PATH` | **405** (POST-only) | 404/500/502/503 |
| C — checkout script | `GET https://checkout.razorpay.com/v1/checkout.js` | 200 | anything else — modal cannot open |

Fix text for A-credentials: "Netlify → Site configuration → Environment variables → add
`RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` → Trigger deploy." Never probe with a real
amount; never touch the functions.

## 5 — Contact + inquiry paths (High)

`/contact/` HTML contains a form with `data-netlify="true"` (or the configured endpoint) and a
`name` attribute; the WhatsApp link `https://wa.me/919422062333` (or the business link
`wa.me/message/MWIAW4NCEF6VF1`) is present; `mailto:` points to the current address
(`contact@happypencils.in` until `hello@ecohappy.in` exists — flag the day it should change).

## 6 — SEO integrity (built HTML in `dist/`, or fetched live)

- **Every indexable page:** `<title>` 30–60 · description 120–160 · `<link rel="canonical">`
  to the `https://ecohappy.in/...` form · `og:image` + `width` + `height` + `alt` · one H1.
- **Home:** `Organization` + `LocalBusiness` JSON-LD with `telephone`, `geo`, `hasMap` and the
  canonical NAP string (byte-compare the street line).
- **Product pages:** `Product` JSON-LD with `name`, `image`, `sku`, `brand`, `offers.price`
  **equal to the visible price** (parse the first `₹` amount in the price block), `offers.
  availability` consistent with frontmatter, `priceCurrency` INR; `BreadcrumbList`. Price
  mismatch = **Critical**.
- **Guides:** `Article` (headline, datePublished, dateModified, author Person with `sameAs`,
  image, publisher) + `BreadcrumbList`.
- **Sitemap:** excludes `/terms/`, `/privacy/`, `/payment-request/`, thank-you/confirmation
  pages; includes every non-retired product and every non-draft guide; `lastmod` present.
- **robots.txt:** GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot,
  Google-Extended not Disallowed; sitemap line present.
- **Content drift:** compare today's title/description lengths to `growth/monitor-baseline.json`
  (write it on the first healthy live run); any regression is treated like an SEO issue.

## 7 — Indexing + Merchant Center tracker (from cutover)

Days since `CUTOVER_DATE`: **1–7** "Pending — crawl expected" · **8–14** "Warning — re-request
indexing for home, top-10 products, guides via GSC URL inspection; confirm sitemaps
submitted" · **15+** "High — authority-engine: prioritise mentions/links; check GSC for
'Page with redirect' anomalies and crawl errors." Merchant Center: approved / pending /
disapproved counts (human-supplied); any disapproval for "misrepresentation" or missing
shipping/returns → High, route to local-dominance.

## Fix vs report

**Auto-fix (Astro repo; commit `monitor: auto-fix SEO regression [YYYY-MM-DD]`; push only if
the deploy probe passes):** `seoTitle` empty → `<name> | Eco Happy` · title > 60 → drop the
suffix, never the name · missing `og:image:width/height/alt` from the image manifest ·
missing canonical · policy/thank-you pages leaking into the sitemap config · `rel=noopener`.
**Report only:** description length (editorial) · any 404/500 · image missing · redirect
broken · payment failures · slow responses · NAP drift in prose · schema price mismatch
(owner-owned field — flag, never edit) · indexing status.

## Report

Save to `~/Documents/Araatrika/growth/reports/site-health-YYYY-MM-DD[-HHMM].md` (never to
`audits/` inside the repo):

```
# Site Health — Eco Happy — YYYY-MM-DD HH:MM IST  (mode: dormant | rehearsal | cutover+N | live)
## Status: HEALTHY ✅ | ISSUES FOUND ⚠️ | CRITICAL ❌
## Summary (one sentence: checks run, what was found)
## Critical (N) / High (N) / Medium (N) — SEO / Warning (N)
## Auto-fixed (N)
## Checks passed (N/TOTAL)
## Full results — Pages | Redirects (incl. Wix sample: N/N ok) | Images | Payment (A/B/C) |
   Contact paths | SEO | Indexing + Merchant Center tracker
```

After the report: if auto-fixes were made, say so and confirm the push; if Critical/High
exist, surface them first and plainly; if everything is healthy, one line is enough. Always
end with the report path. During the 72-hour cutover watch, also append one line per run to
`growth/reports/cutover-log.md` (time, status, anything changed).
