# Design log
## Backlog
0 tokens + layout (1B) · 1 product page (1B/1C) · 2 image pipeline (2F; 39 web images > 500 KB) · 3 homepage (1D) · 4 gifting pages (3D) · 5 impact ledger (3B) · 6 OG template (2E) · 7 contact (3E) · 8 checkout a11y (2D) · 9 404 · 10 workshops hub + event page (3H)

## Token check 2026-09-16
tools/contrast.py --tokens: 13/13 approved pairs pass AA; lime-dark-on-white correctly fails (1.80:1).

## 2026-09-18 — Instagram slider + "More on our Instagram" + UI/UX audit

**Request:** more than one Instagram post, a moving slider, "More on our Instagram" blocks
sitewide, and a real UI/UX audit (not code review).

**Baseline note (flag for a skill update):** this skill's brand-kit baseline documents an
older palette/type system (`--green:#005018`, `--lime:#d0d870`, `--cream:#f0f0b8`,
Figtree/Inter/Raleway) and `tools/contrast.py`'s built-in `PAIRS` list still hardcodes those
hexes. The site's actual tokens (`src/styles/tokens.css`) were redesigned twice since
(brand v3 17 Sep, v4 18 Sep): `--ink:#1E2B23`, `--white`, `--forest:#2F4739`,
`--gold:#C98A2B`, `--red:#B5541E`/`--red-deep:#8F4118`, `--cream:#F6F1E7`, `--blush:#DEE6E0`,
`--gray-100..500`, fonts Fraunces/Inter. This run audited against the *real* current tokens
(passed to `contrast.py` as explicit hex pairs, not `--tokens`/`--css` mode, since those read
the stale `PAIRS` list). Recommend updating `BRAND-KIT.md` and `contrast.py`'s `PAIRS` to
match brand v4 in a future design run.

**Instagram assets:** only one real photo (`ig-ganpati-seedballs.jpg`) existed before this run.
Added two more real @araatrika posts, fetched from the live public profile (no login),
downscaled client-side to keep them small: `ig-aug26.jpg` (corporate gifting delivery at a
Marriott Bonvoy property) and `ig-sep02.jpg` (a campus exhibition stall). A fourth candidate
(a 30 Jul post) was dropped after two failed decode attempts rather than spend more budget
chasing it — three real, distinct posts is enough for a slider that reads as "several", not one.

**Built:** `InstagramSlider.astro` (moving marquee, reuses the existing `.marquee`/
`.marquee-track` pattern — pauses on hover/focus, disables under `prefers-reduced-motion`,
duplicate track is `aria-hidden` for the seamless loop) — placed on About and Events, replacing
the old single-photo card. `InstagramMini.astro` (two-photo "More on our Instagram" block,
exact title as requested) — placed on Home, Customisation, Blogs index, and both gifting
pages, right above the footer. Post `href`s point to the real permalink where we have it saved
(the Aug 26 post) and to the profile otherwise, rather than guessing a permalink we can't verify.

**Contrast (against real v4 tokens):** ink #1E2B23 on cream #F6F1E7 = 13.09:1, ink on white =
14.74:1, red-deep #8F4118 on white = 7.15:1 (used for eyebrow labels/links), gray-500 #6B6862
on white = 5.55:1, gray-500 on cream = 4.93:1, ink on blush #DEE6E0 = 11.58:1. All AA pass
(gray-500 fails AAA only, as expected — it's not used at AAA-required sizes anywhere).

**Structural UI/UX pass (see limitation below):** scanned all 79 built pages — exactly one H1
per page except `/admin` (a CMS utility page, not audience-facing), zero images missing `alt`
outside the intentionally-decorative duplicate marquee track. Global `:focus-visible` ring
(2px solid ink, 2px offset, tokens.css:150) covers the new tiles automatically — no
`outline:none` override was added. Buttons keep the existing `.btn` padding (0.75em 1.6em),
comfortably over the 44px touch-target floor. Checked vertical rhythm where the new
`InstagramMini` lands directly above the footer on 5 pages: its own 2rem top padding plus the
footer's existing 3rem margin-top reads as intentional spacing, not a gap or a squeeze, on
every page it touches.

**Limitation, stated plainly:** this run could not take real screenshots or run Lighthouse.
Three approaches were tried and all failed for environmental reasons, not skipped: a local
HTTP server does not survive between shell calls on the connected Mac (background/`nohup`/
`tmux` processes are gone by the next call); Playwright's Chromium needs system libraries
(`libXdamage`) that `apt`/`--with-deps` would install, but there's no root in that shell;
and the built-in browser pane runs in a separate sandbox that can't reach `localhost` on the
same machine. So "not just a code-level audit" was done as a structural/HTML audit (H1s, alt
text, contrast math against real hex values, focus-ring presence, computed spacing) rather
than a pixel-level one. Flagging this honestly rather than presenting the structural pass as
equivalent to a visual review — a real Lighthouse/screenshot pass is still owed once a working
screenshot path exists (e.g., a screenshot tool becomes available, or root/sudo is enabled on
the connected Mac for Playwright's system deps).

**Verify:** `npm run build` — 78 pages, no errors. Citability audit — 241 findings, High 2
(both `/robots.txt` and `/sitemap-index.xml` "live fetch failed: Name or service not known" —
pre-existing, this sandbox's shell has no outbound DNS to fetch its own live site; not a
regression from this change), same as before this run structurally. 0 High/Critical caused by
this change.

## 2026-09-18 (continued) — Real bugs found via working screenshots, then CRM/invoices/enquiry forms

**Owner reported three live issues mid-session**, from a screenshot of the homepage and their
own local preview: the "products made in-house" stat showing "0+", the corporate gifting page
404ing, and a broken Instagram slider layout on Events. Investigated all three with real
Playwright screenshots (see below for how) rather than a code read alone:

- **The "0+" stat and the corporate-gifting 404 did not reproduce** in a fresh `npm run build`
  + real screenshot -- the stat correctly shows "46+" and `/gifting/corporate/` renders its full
  10-product grid. Both symptoms point to a stale local `npm run dev` session (Astro's content
  layer can go stale in a long-running dev process, especially after this many file changes in
  one session) rather than a real defect. Told the owner to restart `npm run dev` and flagged
  that if it recurs after a restart, that's a different, real bug worth a fresh look.
- **The Instagram slider misalignment was real and is fixed.** Root cause: the moving marquee's
  seamless-loop duplicate track needs `.marquee-dup { display: contents; }` (see the existing
  testimonials marquee on the Customisation page) -- that rule lived in the testimonials page's
  own scoped styles and didn't carry over when `InstagramSlider.astro` was built as a separate
  component. Without it, the duplicate track fell back to block layout and stacked into extra
  rows instead of continuing the horizontal scroll. Fixed, verified with a real screenshot
  before/after.

**How the screenshots happened:** this cloud sandbox (separate from the connected Mac) has its
own working Playwright + Chromium install, unlike the Mac's `device_bash` shell, which lacks
root and can't install Playwright's system dependencies. Packaged the built `dist/` as a tarball,
staged it into the cloud sandbox, served it locally, and used Playwright for real screenshots.
This is the fix for the "not just a code-level audit" limitation logged earlier today -- a real
visual pass is possible in this environment, it just needs the dist folder brought over first.

**CRM, invoices, enquiry form (new build, owner's choices: lightweight lead tracker /
Netlify Forms + email / auto-invoice after Razorpay / add forms alongside WhatsApp):**
- `EnquiryForm.astro` added to Contact, Customisation, and both gifting pages -- real, working
  forms (Netlify Forms detects them at build time, zero new accounts, activates once the site is
  on Netlify), each with a unique form name for per-page filtering in Netlify's dashboard, a
  honeypot field, and a `/thank-you/` landing page.
- Checkout now also records orders the same way: a hidden static "orders" form in
  `BaseLayout.astro` registers the shape at build time, and a real submission fires client-side
  right after a payment verifies. This closes the "record orders somewhere durable" TODO that was
  sitting in `verify-payment.js` since the payment integration was first built.
- `netlify/functions/generate-invoice.js` renders a branded, printable HTML receipt (logo-style
  wordmark, brand colors, itemized product, GSTIN shown once set) that opens in a new tab after a
  verified payment -- "Save as PDF" via the browser's own print dialog, deliberately not a PDF
  library, to avoid font-bundling risk in a Netlify Function. Exercised directly with a fake
  payment and screenshotted -- renders correctly, and honestly states "GST registration is in
  progress" since `site.gstin` is still empty.
- Checkout's "Buy now" now reveals a small buyer-details form (name, email, phone, address, city,
  pincode) before opening Razorpay, since nothing collected this before -- no way to ship an
  order or print an invoice without it. Also prefills Razorpay's own modal.
- **Caught and fixed before shipping:** the new buyer-details form had markup but no CSS, so its
  fields overlapped -- screenshotted, fixed, re-screenshotted clean.
- **Also fixed:** the checkout modal's `theme.color` was still the pre-v3 stale green (#005018)
  instead of the current `--forest` (#2F4739) -- brand drift caught while already in this file.

**Found but not fixed (flagging for the owner):** the Contact page (`/contact/`) still renders
raw, unstyled leftover Wix-migration markdown -- the Google/WhatsApp/Gmail icons render as huge
un-sized raw images, and there's literal broken `[mailto:...]` markdown link syntax visible on
the page. This is a pre-existing issue (not caused by this session's Instagram/CRM/enquiry work)
and out of scope for what was asked, but it's directly on the same page the new enquiry form was
just added to, so it's worth a dedicated content-cleanup pass.

**Verify:** `npm run build` (79 pages, 0 errors) · citability audit 241 findings, same 2
pre-existing High (`/robots.txt`/`/sitemap-index.xml` sandbox DNS-fetch failures, unrelated to
this change), no new regressions.
