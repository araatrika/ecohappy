---
name: ecohappy-local-dominance
description: >
  Weekly (Wednesday) local + entity + shopping-surface skill for Eco Happy (Araatrika), Pune.
  Owns the Google Business Profile ("Happy Pencils", kgmid /g/11f5d4c57t — rename decision
  pending), the review flywheel, the citation/directory ledger (Merchant Center first, then
  Bing/Apple, B2B directories, MSME/startup registries, Pune listings), the on-site
  LocalBusiness/Organization schema and the "made in Pune" answer block, and a rotating local
  rank check. Canonical NAP is byte-identical everywhere. Off-site = draft-only into
  growth/outbox/. Triggers: "local dominance", "GBP post", "review ask", "directory
  submission", "merchant center feed", "NAP check", or the scheduled Wednesday run.
---

# Eco Happy Local Dominance (weekly, Wednesday)

**Read `ecohappy-visibility-os` SKILL.md first.** Off-site = draft-only. Green-claims rule
applies to every GBP post and listing description. Ledger: `growth/local-citations.md`
(directory | status | URL | NAP used | last verified | notes).

**Canonical NAP (byte-identical everywhere — schema, footer, GBP, every directory):**

```
Eco Happy (Araatrika)
Gurudatta Niwas, 95/791, Lane next to Ambedkar School, Gajanan Maharaj Chowk,
Laxmi Nagar, Parvati Paytha, Pune, Maharashtra 411009, India
+91 94220 62333
```

Known drift today: `contact.md` (from Wix) has "Gurudatta niwas ,95/791," and "Parvati,
Laxmi Nagar, Parvati Paytha" — fix when `/contact/` is built. GBP name is "Happy Pencils";
LinkedIn is "Araatrika (Happy Pencils)". Until the rename lands, schema uses `name: Eco Happy`,
`legalName: Araatrika`, `alternateName: [Happy Pencils, Eco Happy by Araatrika]`.

**Open owner decisions this skill must not assume:** GBP rename to "Eco Happy" (do it *after*
cutover, once the website field points to ecohappy.in — a name change can trigger
re-verification; draft the change report-only and escalate) · walk-in / pickup at the
workshop (decides whether GBP shows the address and `openingHours`) · shipping policy
(decides `areaServed`, `shippingDetails`, Merchant Center shipping) · marketplace presence
(Amazon Karigar/Saheli, Flipkart Samarth — knowledge.md says "possibly, future").

## 1 — GBP content (every run)

Draft ONE Google Business Profile post into `growth/outbox/YYYY-MM-DD-gbp-post.md`: 60–120
words, plain voice, one idea per post, rotating: a seasonal product with link → a guide → a
measured fact from `growth/impact-ledger.md` (**skip this slot while the ledger is empty**) →
a workshop / behind-the-scenes photo → a festival lead-time note for bulk buyers ("Diwali
orders with logo printing close 10 Oct"). No urgency mechanics; a sale post is fine if it
states the real regular and sale price. Include a suggested photo from existing site assets
(`assets-web/...` path) and its alt text. Link target is always ecohappy.in (pre-cutover:
happypencils.in, and note the date to swap every link in GBP on cutover day).

**Workshops:** when a public session is published in `src/content/events/`, draft a GBP
**Event** post (title, dates, IST time, booking link) instead of the rotation slot, and
one listing each for up to two event platforms (for example Allevents, Meetup,
District/Insider, Townscript, LBB Pune events) into the outbox, all linking back to the
ecohappy.in event page. After the session, draft a GBP photo post (with consent) and a
review ask for attendees, using the same no-incentive rules as below.

## 2 — Review flywheel (every run)

- Reviews may only be requested from genuine customers after delivery, never incentivised,
  never scripted verbatim. Draft ONE gentle review-request message (WhatsApp shape, ≤ 70
  words, plus an email variant) into the outbox for Jagruti to send to a customer she picks.
  Rotate the wording weekly. Suggested ask: what they bought + what happened (did it sprout?
  how did the recipient react?) — specifics carry local ranking, conversion and Shopping
  weight. Use the review link `https://g.page/r/CXWlZa1tKwciEB0/review`.
- **Sprint 4 (2–12 Nov) target: 5–10 genuine reviews.** In the last October run, draft the
  batch (5 personalised openers Jagruti can adapt) and a one-line insert for order
  confirmations.
- Check for new public reviews (web search the Maps listing). If any: draft an owner reply —
  grateful, brief, no order details, never argue with a negative (acknowledge, offer to
  continue on WhatsApp). Privacy is absolute; never name a corporate client in a reply.

## 3 — Citations, directories and the Merchant Center feed (one move per run, rotate)

Rotation, ordered by value for this niche:
1. **Google Merchant Center** — the #1 "directory" for an e-commerce brand. Draft the feed
   mapping from the content collections: `id` = sku · `title` = name (+ pack size) ·
   `description` = `answer` + first body paragraph · `link` = ecohappy.in product URL ·
   `image_link` = first image ≥ 800 px · `price` in INR · `availability` from frontmatter
   (bulk → `preorder`/`backorder`, never `in_stock`) · `brand` Eco Happy · `condition` new ·
   `gtin` or `identifier_exists: false` · `product_type` = category · `shipping` pending the
   policy decision. Draft-only until the developer wires it (Sprint 2E/3F); afterwards the
   feed is generated from content and **any diff to price/availability is human-approved**.
   Track approved / pending / disapproved counts in the ledger.
2. **Bing Places + Apple Business Connect** (import from GBP; identical NAP).
3. **B2B directories** — IndiaMART, TradeIndia, ExportersIndia: real bulk-buyer channels for
   seed pencils and corporate kits; listing links to `/gifting/corporate/`.
4. **Local** — JustDial, Sulekha.
5. **Entity trust registries** — Startup India, Udyam (MSME), NITI Aayog WEP, SHEROES;
   LinkedIn company page completeness (with authority-engine).
6. **Pune listings** — LBB (featured 2021; request an update), Pune Mirror / Pune Times
   directories, Citizen Matters (featured 2024).
7. **Marketplaces (only if the owner opts in)** — Amazon Karigar / Saheli, Flipkart Samarth:
   brand-registered listings whose brand story points to ecohappy.in. A marketplace is a
   channel, never the entity (OS bet 3).

Each run: **verify one existing entry** (NAP drift? old domain? old email?) AND **draft one new
submission** into the outbox with the exact fields the directory asks for. On cutover day
(19 Nov), produce the master list of every listing whose website/email must change.

## 4 — On-site local layer (may auto-fix schema + push if deploy healthy)

- `Organization` + `LocalBusiness` share one `@id` and the canonical NAP: `name`, `legalName`,
  `alternateName`, `foundingDate` 2017, `founder` (Person, `sameAs` to the press URLs),
  `address`, `geo`, `hasMap` (GBP URL), `telephone`, `email`, `priceRange` "₹99–₹2,999",
  `areaServed` (India; add export only when the shipping policy says so), `openingHours`
  only if walk-ins are allowed, `sameAs` → GBP + key directory profiles + socials,
  `hasMerchantReturnPolicy` / shipping details once the policies are decided.
- `geo.placename` Pune / `geo.region` IN-MH meta present; contact-page map is a static
  facade (design-studio).
- **One localized citable block:** a "Made in Pune" answer passage on `/about/` (what is made,
  where — the Parvati Paytha workshop, by whom — the eight-women team, how to buy — online
  pan-India, bulk by WhatsApp) and a "corporate gifts from Pune" passage on
  `/gifting/corporate/` (MOQ, lead time, branding options, delivery). Engines answering "seed
  pencils Pune" need an extractable local passage. Prose drafts are report-only; schema fixes
  may auto-fix.

## 5 — Local + shopping rank check (every run)

Web-search 3 rotating queries — "seed pencils Pune", "eco friendly gifts Pune", "corporate
gifts Pune", "plantable pencils manufacturer India", "return gifts Pune eco friendly",
"stationery manufacturer Pune" — and note whether ecohappy.in / happypencils.in / the GBP
listing appears, roughly where, whether a Shopping unit shows an Eco Happy product, and who
is above us (review count, marketplace or brand). Log the trend in `growth/local-citations.md`.

## Report

`growth/reports/local-YYYY-MM-DD.md`: GBP draft ready, review ask drafted, new reviews +
reply drafts, citation move done (verified + new), Merchant Center status, NAP drift found,
rank-check trend, next week's rotation item, escalations (rename, policy decisions blocking
schema/feed fields). Notification: "GBP post + review ask in outbox; citation ledger updated."
