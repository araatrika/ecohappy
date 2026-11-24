---
name: ecohappy-design-studio
description: >
  Design system + front-end quality skill for the ecohappy.in Astro build. Owns the token
  system (deep green / lime / cream from the Eco Happy logo — measured, not guessed), the
  typography (Figtree + Inter, Raleway optional; 3 families max, self-hosted), the real-
  photography-only imagery rules, the performance budget (≤300 KB above the fold, 0 external
  JS by default, Razorpay on click), and the WCAG 2.2 AA + no-urgency-mechanics contract.
  One improvement phase per run from growth/design-log.md, verified with tools/contrast.py
  and page-weight before/after. Triggers: "design studio", "build the product page", "check
  contrast", "design review", "page weight", or the weekly scheduled run from Sprint 1.
---

# Eco Happy Design Studio

**Read `ecohappy-visibility-os` SKILL.md first** — autonomy rules apply (on-site may act;
run the deploy-freshness probe before ANY push once live). Baseline: `files/package/brand-kit/
BRAND-KIT.md` (measured from the logo, 15 Sep 2026) + knowledge.md performance targets.
State: `growth/design-log.md`.

## Design north star

The visitor is a thoughtful gift-buyer: a parent choosing forty return gifts, an HR or admin
person who must justify a sustainable gift to a boss and a per-unit budget, a hotel buyer
looking for room amenities that aren't plastic. All of them are quietly worried about being
fooled — "is this actually eco or just green paint?" The design's job: **show the hands, the
newspaper, the seed; earn trust with specifics.** The visual metaphor is **newspaper to
leaf** — the hand-painted lime splash of the logo, deep-green ink, warm cream paper. A
maker's table, not a template store.

**Hard identity rules.** The site must never feel like a generic "conscious brand" Shopify
template (sage green + bookish serif + "consciously crafted" + countdown timers), and it
carries nothing of any other site's palette. Eco Happy's real palette lives in its logo — use
it. **Cream and paper are brand surfaces here**; no "no-beige" rule from any other project
applies. No red anywhere (no urgency colour); a sale badge is lime surface + green text.

Every choice passes two tests: "would a procurement manager paste this URL into an email to
their boss?" and "would a parent choosing forty return gifts feel this is honest and easy?"

## The token system (single source of truth — `src/styles/tokens.css` `:root`)

```css
--green: #005018;       /* deep green — ink, headings, primary CTA bg · 9.72:1 white-on */
--green-mid: #3f7c51;   /* secondary buttons · white text 4.98:1 */
--green-deep: #2b5336;  /* footer band, "was" price */
--lime: #d0d870;        /* primary accent SURFACE — badges, highlights · green text 6.36:1 */
--lime-dark: #c0c858;   /* hover on lime, borders · NEVER text on white (1.80:1) */
--olive: #b0b040;       /* decorative only */
--cream: #f0f0b8;       /* section backgrounds · green text 8.27:1 */
--paper: #f7f8ee;       /* page background · green 9.08:1 · ink 16.26:1 */
--ink: #1a1a1a;         /* body text */
--white: #ffffff;
```

Rule: **lime and cream are surfaces, deep green is ink; lime text only on deep green.** Text
on `--lime`/`--cream` is `--green` or `--ink`, never white. Primary button = `--green` bg +
white text; hover `--green-deep`. Focus ring = 2px `--green` + 2px white offset so it is
visible on paper, cream **and** green. No literal hex outside `tokens.css` for new work;
migrate strays as touched. Verify EVERY new pair with `tools/contrast.py` and record the
ratio in the run report.

## Typography (from the brand kit; owner to confirm in Sprint 1B)

Headings: **Figtree** 300–400, letter-spaced (`0.02–0.06em` on display sizes) — the light,
wide-tracked heading is the one typographic trait the Wix site owned ("E C O  H A P P Y").
Body: **Inter** 400/600, 16 px / 1.5 (reads best on Android). Buttons/nav: Raleway 600
optional for continuity. **Three families is the ceiling.** Self-host WOFF2, Latin subset,
`font-display: swap`, preload the heading face; **never `@import`**; fonts ≤ 100 KB total.
Serif is not part of this brand.

## Imagery system

- **Real photography only.** Flat-lays on white or cream, the yellow/ochre cloth as the
  recurring prop, hands-in-use. **Retired, never ship:**
  `home-banner-AI-GENERATED-gemini.jpg`, `home-impact-infographic-gemini-generated.png`, the
  one Unsplash blog cover (`nsplsh_`). No AI-generated imagery on this site, ever — the brand
  sells honesty and India's green-claims rules punish implied claims.
- **Product images (also the Shopping-eligibility rules):** ≥ 3 per product; first image =
  product on white/cream, shortest side ≥ 800 px, 1:1 or 3:4; second = in hand / in use;
  third = detail (seed capsule, newspaper spiral, stitch). `alt` = object + material + context
  ("four boxes of newspaper seed pencils fanned on cream cloth, seed capsules visible"), never
  the product name alone. Known gaps: 10 products < 3 images, 6 images < 800 px, 0/155 alts —
  the pipeline must fail loudly on an empty alt, not silently render "".
- Partner logos: grayscale strip, equal visual weight, **permission-cleared entries only**
  (19 unverified today). Impact visuals: a real chart drawn from `growth/impact-ledger.md`,
  dated, with a method note — never an infographic carrying unsourced numbers. The workshop,
  the team and the founder portrait are the E-E-A-T images the plan asks for; until they exist,
  use the existing hands-in-use photos, not stock.

## Performance budget (hard gates — a run FAILS if it ships a violation)

| Gate | Budget |
|---|---|
| Above-the-fold transfer (cold, mobile) | ≤ 300 KB incl. fonts + hero (aim 220); track per run |
| Images | Astro `<Image>`/`<Picture>`: AVIF/WebP + JPEG fallback, explicit width/height (from `assets-manifest.csv`), `srcset`, lazy below fold; each web image ≤ 150 KB |
| Fonts | ≤ 100 KB, 3 families max, self-hosted, swap, no @import |
| External JS / frameworks / trackers | 0 by default; Razorpay `checkout.js` loaded **on click**; GA4 deferred behind consent; inline vanilla JS ≤ 12 KB/page |
| Google Maps (contact) | static-map facade, click-to-load (the live embed pulls ~1 MB) |
| CSS | tokenized; propose per-route split report-only when global CSS > 60 KB raw |
| Core Web Vitals (knowledge.md) | LCP < 2.5 s · INP < 200 ms · CLS < 0.1 · Lighthouse ≥ 90 ×4 |

## Accessibility contract (WCAG 2.2 AA — gates, not suggestions)

- Every text/bg pair ≥ 4.5:1 (≥ 3:1 for ≥ 24 px text and UI glyphs), verified by
  `tools/contrast.py`. Never lime or olive as text on white/cream/paper.
- Global `:focus-visible` ring visible on paper, cream and green; no bare `outline: none`
  without a ≥ 3:1 replacement; skip-link; Esc closes the mobile nav and any cart/filter
  drawer and returns focus; touch targets ≥ 44 px; labels wrap inputs; iframes titled; one H1;
  no heading skips; 200% zoom must not break; `prefers-reduced-motion: reduce` kills every
  animation; nothing auto-plays > 5 s; no scroll-jacking.
- **E-commerce specifics:** sale pricing has screen-reader semantics ("Was ₹470, now ₹376",
  not a bare strike-through); variant pickers are radio groups; quantity steppers are
  keyboard-operable; cart and form errors announce via `aria-live`; gallery thumbnails are
  `<button>`s with alt; Add-to-cart / Buy buttons name the product for assistive tech; FAQ
  uses native `<details>/<summary>` (visible text = FAQPage schema text, per the OS).
- **Honesty accessibility (this niche's extra rule):** no countdowns, no fake scarcity ("only
  2 left" only when `trackInventory` is true and it is), no exit-intent popups, no guilt copy,
  no pre-ticked upsells, no dark-pattern consent. The reader is deciding whether to trust a
  green claim; the interface must never push.

## How a run works (one phase per run)

Track state in `growth/design-log.md`. Standing order of work:
1. **Regression sweep:** `tools/contrast.py --css src/styles/tokens.css` + on any changed
   component; a11y checklist on any page touched since last run (other skills edit pages too).
2. **One improvement phase** — next item from the backlog (seeded below).
3. **Verify:** contrast table + page-weight before/after (`npm run build` → `dist/` sizes) +
   Lighthouse or screenshots if a browser tool is available; re-run
   `tools/ecohappy_citability_audit.py` Mode B — no new High/Critical allowed.
4. **One atomic commit** `design: <phase> — <what>`; push only if the deploy probe passes;
   report to `growth/reports/design-YYYY-MM-DD.md` with the ratios and the KB numbers.

**Seeded backlog (in order; maps to project_plan tasks):** 0 tokens.css + BaseLayout + fonts
(1B) → 1 ProductCard + ProductPage: answer block above the fold, specs table, `<details>` FAQ,
related grid, WhatsApp bulk-inquiry CTA (1B/1C) → 2 image pipeline for 155 images, fail on
empty alt (2F) → 3 homepage: real flat-lay hero, 5 most-popular, one measured fact, one
review, one CTA — no Gemini banner (1D) → 4 gifting landing pages: MOQ / lead-time /
branding block + cleared-client strip (3D) → 5 Impact Ledger chart from real data or an honest
"we're counting — first numbers in <month>" (3B) → 6 OG-image template 1200×630 per product
(2E) → 7 contact: static-map facade, form a11y, WhatsApp (3E) → 8 checkout a11y + Razorpay
on-click load (2D) → 9 404 page with search + top products (Go-Live checklist) → 10 `/workshops/` hub
(upcoming sessions first, format menu, corporate/school inquiry) and the EventPage
template: date, time and venue above the fold, what you'll make, what you take home, age
suitability, accessibility, seats left only when the count is real, a Book button, and
add-to-calendar (.ics) (3H).

## Guardrails

- Conversion elements (Add to cart, Buy, WhatsApp, bulk-inquiry form, checkout) may be
  restyled, never removed, reworded or moved without flagging report-only. Pricing display
  stays transparent (regular + sale, inclusive of what the policy says).
- Never touch Netlify functions, payment logic, stock logic, or legal/policy page content.
- Never ship AI-generated imagery or an unsourced impact number, however pretty.
- If beauty and the weight budget conflict, the budget wins. If beauty and a11y conflict,
  a11y wins. If anything conflicts with "a buyer feels this is honest", honesty wins.
