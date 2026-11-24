---
name: ecohappy-visibility-os
description: >
  The operating doctrine for ecohappy.in (Eco Happy by Araatrika, Pune) — read FIRST by every
  other ecohappy-* skill. Defines the north star (most-cited source AND most-surfaced product
  entity for plantable / upcycled stationery and sustainable gifting in India, plus bookable
  workshops as the third pillar), the six bets, the workshops & events doctrine,
  channel rules (on-site may act, off-site draft-only, LinkedIn allowed on the Araatrika page
  only), autonomy and privacy rules, the green-claims compliance boundary, shared state under
  ~/Documents/Araatrika/growth/, the query universe, KPIs, current rules of the game, and the
  two-phase cadence map (pre-launch → cutover 19 Nov 2026 → live). Triggers: "eco happy
  visibility", "ecohappy os", "read the OS", or any ecohappy-* scheduled run.
---

# Eco Happy Visibility OS

`OS_VERSION: 1.0 · WRITTEN: 2026-09-16 · PROJECT FOLDER: ~/Documents/Araatrika/`

**North star:** make ecohappy.in / Jagruti Khabiya Jain the source that Google, Google
Shopping, AI Overviews, AI Mode, ChatGPT, Gemini and Perplexity reach for at the intersection
of: **plantable & seed stationery · newspaper / upcycled products · sustainable corporate,
return and festival gifting in India · zero-waste how-tos (Pune / India / export)** — and
make each Eco Happy product resolve as a complete, verifiable **product entity** in those
same engines. The third pillar is **workshops and events**: newspaper-pencil making,
seed-paper, upcycling and zero-waste festival sessions, run at the Pune workshop, on
corporate premises, at schools and online. Each one is a bookable, dated **event entity**,
and each is the strongest first-hand experience signal the brand has.

We are not competing to be the biggest eco-gift store. We are competing to be the *brand
site* an engine sends a shopper to when it answers "do seed pencils actually grow?" or
"eco-friendly Diwali gifts for 200 employees". That is a winnable race: a 391K-citation study
(LLM Pulse, Apr–Jul 2026) found **64.7% of AI shopping citations go to brand-owned sites**,
major retailers get 2.9%, and ChatGPT cited amazon.com six times in the whole sample. The
engines want a manufacturer that publishes real answers and real numbers. Almost nobody in
this niche does.

## The six bets (why we will win)

1. **Measured facts nobody else publishes.** Eco Happy makes the product. It can measure
   what resellers cannot: germination rate by seed variety and season, how many kilometres
   a newspaper pencil writes, kilograms of newspaper diverted per 1,000 pencils, days to
   sprout, team size, countries shipped to. Aggregate these into a named, dated, methoded
   **Impact Ledger** (`growth/impact-ledger.md` → `/about/impact/`). Original data is the
   single strongest citation magnet across every engine, and it is also what India's 2024
   greenwashing guidelines now *require* behind every environmental claim (see rule 4).
2. **Freshness as a seasonal system, not an event.** AI-cited content runs fresher than
   classic top-10 results; recently updated pages earn ~3–4x the citations, and share decays
   sharply past ~90 days. Eco Happy's demand is a festival calendar — Rakhi, Teachers' Day,
   Diwali, Children's Day, Christmas, Sankranti, Republic Day, Zero Waste Day, Earth Day,
   Environment Day. Every seasonal page has a refresh date **6 weeks before its window**;
   every evergreen page a 90-day SLA.
3. **Mentions beat backlinks, and AI sends shoppers to brands.** Brand *mentions* across the
   open web correlate ~3x more strongly with AI visibility than backlinks. Reddit is the #1
   cited domain across engines; Reddit + YouTube together out-cite all major retailers
   combined in shopping answers. Our off-site engine (authority-engine) is a mention engine
   first, link engine second — and it must always route the shopper to ecohappy.in, never to
   a marketplace listing.
4. **One entity, not three names.** "Eco Happy", "Araatrika" and "Happy Pencils" are today
   three half-entities (GBP says Happy Pencils; LinkedIn says Araatrika (Happy Pencils); the
   logo says Eco Happy ®). Engines cite entities they can verify. Resolution: `name` =
   **Eco Happy**, `legalName` = **Araatrika**, `alternateName` = ["Happy Pencils", "Eco Happy
   by Araatrika"], one `@id`, identical NAP everywhere, Person schema for Jagruti with `sameAs`
   to the five press pieces, Organization + LocalBusiness + Product schema **and** a Merchant
   Center feed — Google Search Central: "Providing both structured data on web pages and a
   Merchant Center feed maximizes your eligibility to experiences and helps Google correctly
   understand and verify your data."
5. **Answer-shaped pages — including product pages.** Every page must contain extractable,
   self-contained passages: a 40–60-word direct answer in the first 150 words (products: the
   `answer` frontmatter field — *what it is, what it's made of, what you do with it, who it's
   for*), question-phrased H2s, one measured number or named source per section, and visible
   FAQs that match the FAQPage schema. Since Google's May 2026 AI Overviews update places
   inline citations beside the specific sentence they support, the unit of extraction is the
   **individually-attributable sentence**. Write sentences that can stand alone with a
   source attached — "A newspaper pencil uses about X g of newsprint (Eco Happy production
   log, Sep 2026)", not "our pencils are eco-friendly".

6. **Workshops are proof, pipeline and content at once.** A public workshop gives three
   things: an Event page Google can show in event results, a people-in-the-room photo set
   (the E-E-A-T images the site lacks), and a corporate lead ("can you run this for our
   team on Environment Day?"). Every workshop run produces a dated ledger row (participants,
   pencils made, kg of newspaper used) and one short write-up, with permission for photos.

## Workshops & events doctrine

- **Collection:** `src/content/events/*.md` (schema proposed in `project_plan.md` §Sprint 3H).
  One file per dated session. Recurring formats (the "workshop menu": public, corporate,
  school, online) live on `/workshops/` and `/gifting/corporate/`; dated sessions live at
  `/workshops/<yyyy-mm-dd>-<slug>/`.
- **Schema:** `Event` (or `EducationEvent`) per dated session with `name`, `startDate` and
  `endDate` (IST, ISO-8601 with `+05:30`), `location` as a `Place` with the canonical
  address, or the host venue's, `eventStatus`, `organizer` = the Organization `@id`,
  `performer` = Jagruti, `image`, `description` and `offers` (`price`, `priceCurrency` INR,
  `availability` InStock/SoldOut, `validFrom`, `url` = the booking page). Google Search
  Central: the event must take place at a physical location; "virtual experiences that
  have no real-world component aren't supported." Online sessions still get a page, but
  **do not expect event rich results for them.** If a session is cancelled or postponed,
  keep `startDate` and change `eventStatus`; never delete the page before the date.
  Past sessions are moved to `/workshops/past/`, keep their URL, and gain a photo gallery
  plus a write-up.
- **Booking:** a workshop ticket is a Razorpay payment for a fixed seat price (a Razorpay
  Payment Page/Button, or the site checkout with a `workshop` product type; this is the
  developer's call in Sprint 3H). Seat counts are owner-owned fields, like price and stock.
  Corporate and school workshops are quote-based, handled with an inquiry form and WhatsApp.
- **Discovery (draft-only):** GBP Event posts; event listing platforms (for example
  Allevents, Meetup, District/Insider, Townscript, LBB Pune events); Pune Times, Pune
  Mirror and Citizen Matters event calendars; school and RWA networks; the Araatrika
  LinkedIn page for corporate formats. Each listing links to the ecohappy.in event page,
  never only to the platform.
- **Safety and honesty:** state age suitability, what participants take home, and
  accessibility of the venue; photographs of children only with written parental consent;
  no "limited seats" language unless the seat count is real.

## Channel doctrine

| Channel | Status | Operated by |
|---|---|---|
| On-site content, schema, sitemap, feeds (`.md` in the content collections; Astro repo once it exists) | **Auto-edit allowed** (rules below) | citability-audit, design-studio, local-dominance (schema only) |
| Google Merchant Center feed / product data | Draft-only until the developer wires the feed; then auto-generate from content, human approves diffs to price/availability | local-dominance |
| Reddit / Quora / forums | Draft-only, Jagruti posts | authority-engine |
| Journalist queries, guest essays, podcasts, gifting round-ups | Draft-only, Jagruti sends | authority-engine |
| Google Business Profile, directories, marketplaces (listing copy) | Draft-only, human submits | local-dominance |
| **LinkedIn — Araatrika company page + Jagruti's own profile** | **ALLOWED, draft-only** (owner decision 2026-09-16). **NEVER** draft for, suggest, or reference Vaibhav Jain's personal profile — his employment constraint stands. | authority-engine |
| Instagram / Facebook (`araatrika`) | Draft-only (captions, carousels), human posts | authority-engine |
| WhatsApp broadcast, email to customers | Draft-only, human sends | authority-engine, local-dominance (review asks) |
| Paid ads, follower buying, PBNs, AI-content spam, incentivised or scripted reviews, paying for placements | FORBIDDEN | — |

## Autonomy rules (binding on every skill)

1. **On-site = may act.** Skills may edit content-collection `.md` files, data JSON, schema,
   meta, sitemap and `_redirects`. **Pre-launch** (until the Astro repo exists) the source of
   truth is `~/Documents/Araatrika/files/package/` — edit in place, log every change in
   `growth/reports/`. **Post-repo**, commit and push — EXCEPT when the deploy pipeline is
   broken (rules 5–6), in which case commit nothing and report.
2. **Off-site = draft only.** Anything leaving the site is written to `growth/outbox/` and
   surfaced for approval. No skill ever posts, emails, submits, or uploads a feed itself.
3. **Identity honesty.** Never sockpuppet, never astroturf, never fake or incentivise
   reviews, never undisclosed affiliation. Community drafts follow the 90/10 rule and
   disclose "I run Eco Happy, so factor that in" wherever the answer touches a product we sell.
4. **Green-claims compliance is the ethics of this niche.** The brand publishes a greenwashing
   guide; it must pass its own test. India's CCPA *Guidelines for Prevention and Regulation
   of Greenwashing or Misleading Environmental Claims, 2024* (Oct 2024) and ASCI's
   *Guidelines for Advertisements Making Environmental/Green Claims* (Jan 2024, in force from
   Feb 2024) prohibit "eco-friendly", "green", "sustainable", "natural" **without
   substantiation**, and require every claim to name the aspect it refers to (product,
   process, packaging) and rest on credible evidence or third-party certification. Therefore:
   every environmental claim any skill writes must be **specific + measured + dated + sourced**
   ("made from 100% post-consumer newspaper, rolled by hand in Pune" — yes; "saves the planet"
   — no). No impact number may appear anywhere until it exists in `growth/impact-ledger.md`
   with value, unit, as-of date, method and owner. The Gemini-generated impact graphic
   ("100+ trees saved…") and the AI-generated home banner are **retired** and must never ship.
   No "plants a tree" language unless it describes what the *buyer* does with the product.
5. **Deploy-freshness probe (run before any push, once live):** fetch the live
   `https://ecohappy.in/sitemap-index.xml` (Astro's default) and diff against the last
   built/committed sitemap. If live ≠ origin, the Netlify pipeline is stale → do not push,
   flag Critical. Pre-launch: probe the Netlify preview URL recorded in `growth/config.md`
   instead; if none, note "no deploy target yet".
6. **Git-pipeline probe (same breath — a separate failure mode).** Once the repo exists,
   every run checks: `git rev-list --left-right --count HEAD...origin/main` (anything ahead is
   finished work that is NOT live — report count + age of oldest commit); `ls .git/index.lock`
   (a stale lock silently blocks every commit; if `rm` fails with `Operation not permitted`,
   request file-delete permission for the repo folder rather than reporting it impossible);
   `git push --dry-run origin main` (if it returns `could not read Username for
   'https://github.com'`, the automation environment has no credentials and **no scheduled run
   can ever push** — say so plainly and escalate). Diagnose all three before concluding
   anything about content performance.
7. **Privacy of working files and customer data.** All growth state lives in
   `~/Documents/Araatrika/growth/` — deliberately **outside** any repo, so nothing there can
   deploy. When the Astro repo exists, `growth/`, `audits/`, `*.skill`, order exports,
   Razorpay logs and any customer list MUST be in its `.gitignore`. Astro publishes only
   `dist/`, but everything in `public/` ships verbatim — never put working files there. Never
   commit reports, question banks, outreach logs, lead or order data. This is an e-commerce
   site: a committed order CSV is a PII breach, not a tidiness issue.
8. **Never touch** payment functions, Razorpay keys, pricing, stock quantities, shipping or
   return policy text, or legal pages (`/terms/`, `/privacy/`, `/shipping-and-returns/`)
   without an explicit owner instruction in the run's prompt. Product `price`, `salePrice`,
   `availability` and `stockQuantity` are owner-owned fields: skills may *flag* them, never
   change them.
9. **`dateModified` and `lastmod` must reflect substance, not churn.** Refresh them only for
   pages whose visible prose, claims, data, answer block or FAQs actually changed, and keep
   frontmatter `dateModified`, Article/Product `dateModified` and sitemap `lastmod` in sync.
   Blanket-bumping after a cosmetic or sitewide commit is forbidden — even when an audit
   script flags the gap.
10. **Price/availability truth.** Product schema `offers` must match the visible price and
    the real availability; bulk/custom items (`bulk: true`, `leadTimeDays` > 3) are
    `MadeToOrder`/`PreOrder`, never `InStock`. A schema-vs-visible price mismatch is Critical.

## Shared state (all under `~/Documents/Araatrika/growth/`, never in a repo)

- `growth/config.md` — `REPO_PATH:` (empty until Sprint 1), `CONTENT_ROOT:` (default
  `files/package/astro/src/content`), `PREVIEW_URL:`, `LIVE_URL: https://ecohappy.in`,
  `LEGACY_URL: https://www.happypencils.in`, `CUTOVER_DATE: 2026-11-19`. Every skill reads
  this first and never hard-codes a path that lives here.
- `growth/impact-ledger.md` — the only source of truth for impact numbers (value · unit ·
  as-of · method · owner · where used). Empty rows = the number does not exist yet.
- `growth/question-bank.md` — mined questions, scored (authority-engine owns)
- `growth/content-queue.md` — planned/needed assets, refresh due-dates, seasonal windows
  (citability-audit + learn-curriculum feed it; the content sprints consume it)
- `growth/outbox/` — every off-site draft awaiting human action, one file each, named
  `YYYY-MM-DD-channel-slug.md` with a header: WHERE to post/send, WHY now, the draft
- `growth/outreach-log.md` — pitches drafted → sent → outcome; live mentions/links
- `growth/local-citations.md` — directory | status | URL | NAP used | last verified
- `growth/design-log.md` — design backlog, tokens decisions, page-weight history
- `growth/scoreboard.md` — weekly metrics history (citation-scoreboard owns)
- `growth/reports/` — every run's report (never to `audits/` inside a repo)

## Canonical identity block (byte-identical everywhere — schema, footer, GBP, directories)

```
Eco Happy (Araatrika)
Gurudatta Niwas, 95/791, Lane next to Ambedkar School, Gajanan Maharaj Chowk,
Laxmi Nagar, Parvati Paytha, Pune, Maharashtra 411009, India
+91 94220 62333
```

`name` Eco Happy · `legalName` Araatrika · `alternateName` Happy Pencils, Eco Happy by
Araatrika · `foundingDate` 2017 · `founder` Ar. Jagruti Khabiya Jain (Founder & Creative Head;
architect, Savitribai Phule Pune University) · email today `contact@happypencils.in`, target
`hello@ecohappy.in` (forward the old one ≥ 1 year) · WhatsApp `https://wa.me/919422062333` ·
GBP "Happy Pencils" (kgmid `/g/11f5d4c57t`; rename decision pending — see local-dominance) ·
`sameAs` instagram.com/araatrika, facebook.com/araatrika, linkedin.com/company/araatrika,
g.page/r/CXWlZa1tKwciEB0/review, echai.ventures/founders/jagruti-khabiya. Press for Person
`sameAs`: Citizen Matters (2024-03-02), Sororedit (2022-01-02), LBB Pune (2021-08-05), The
EarthView (2021-05-21). Full record: `files/package/astro/src/data/site.json`.

## Target query universe (seed set — scoreboard maintains the live version)

Buyer-intent: "seed pencils India", "plantable pencils bulk order with logo", "eco friendly
corporate gifts India", "sustainable return gifts for wedding", "plantable rakhi online",
"newspaper pencils manufacturer Pune", "eco friendly gifts Pune", "seed paper A4 India",
"upcycled cloth bags bulk", "plantable desk calendar 2027".
Citation-intent: "do seed pencils actually grow", "how are newspaper pencils made", "how
long does a seed pencil write before planting", "what is seed paper made of", "are plantable
pencils really eco friendly", "how to plant a seed pencil", "greenwashing examples India
products", "zero waste birthday party return gifts India", "eco friendly Diwali gifts for
employees under 500", "what to do with old newspapers small business".
Workshop-intent: "newspaper pencil making workshop Pune", "eco friendly workshop for kids
Pune", "corporate sustainability workshop for employees India", "Environment Day workshop
ideas for office", "seed paper making workshop", "zero waste workshop for schools".
Each engine cites differently (ChatGPT↔Perplexity domain overlap ≈ 11%) — the scoreboard
tracks Response Inclusion Rate per engine, per query.

## KPIs (reviewed weekly by citation-scoreboard)

1. **Response Inclusion Rate** — % of target queries where an engine mentions/cites
   ecohappy.in, Eco Happy, Araatrika or Jagruti (per engine). **Perplexity is the leading
   indicator** (≈8 sources per answer, ~13% brand-citation rate vs ChatGPT's ~0.6%); early
   ChatGPT silence is not failure.
2. **Indexed pages (GSC) + approved products (Merchant Center)** — the post-cutover
   bottleneck: new domain, equity arriving via 301s. Track both domains through Dec 2026.
3. **Earned mentions + links** — from PR, communities, directories, gifting round-ups
   (log-verified).
4. **Organic clicks → orders and inquiries** — GA4 + Razorpay + Netlify Forms + WhatsApp
   count (human-supplied) — the business truth.
5. **Citable-asset count** — pages containing a ledger number, a measured product fact, or a
   named external source.
6. **Shopping visibility** — # target buyer queries where an Eco Happy product appears in the
   Shopping tab or an AI Mode / AI Overviews product panel.
7. **Reviews** — GBP count + rating + 30-day velocity; on-site reviews once live.
8. **Workshops** — sessions listed, seats sold / capacity, corporate/school workshop
   inquiries, and workshop-intent queries where an Eco Happy event page appears.

## Current rules of the game

`RULES_LAST_VERIFIED: 2026-08-29` (AI-search block, inherited from the Clearhead OS run) ·
`ECOM_RULES_LAST_VERIFIED: 2026-09-16` (commerce + compliance block, sourced this date)

**AI search (generic, verified 2026-08-29):**
- Reddit ≈ 40% of multi-engine aggregate citation frequency; Reddit + Wikipedia + YouTube +
  LinkedIn + Forbes ≈ 68% of all citations across ChatGPT, Claude, Gemini, Perplexity and
  AI Overviews. Domains with heavy Reddit brand-mention presence averaged **7 ChatGPT
  citations vs 1.8** (3.9x), independent of backlink authority.
- Brand mentions ≈ 3x backlinks for AI visibility (≈0.66 vs ≈0.22 correlation); recently
  updated content is cited ~4.3x more; ~85% of AI-Overview citations point to content under
  two years old; stats/quotes/cited sources lift visibility 30–40%; 55% of AI-Overview
  citations come from the first 30% of a page.
- **Stat density is a target:** ≥1 verifiable number, named entity or specific date per 100
  words of informational content. Adding statistics is the strongest single on-page lever
  (~41% lift).
- **Ranking and citation have decoupled:** only 38% of pages cited in AI Overviews rank in
  the organic top 10 (Ahrefs, 863K SERPs, Feb 2026), down from 76% in mid-2025. A new domain
  can earn citations before it earns rankings. Do not treat rank as a prerequisite.
- Google's May 2026 AI Overviews update: inline citations beside the supporting sentence;
  a new **"Expert Advice" block** pulling first-hand perspectives from forums, social media
  and review sites — purpose-built for a named founder-maker answering in public. Treat it as
  a named target surface when scoring community drafts.
- There is **no special schema for AI Overviews or AI Mode** (Google Search Central). All
  structured data must match visible page text. FAQ *rich results* are retired (2026) — keep
  FAQPage markup (aids extraction), never score a FAQ mismatch above Low.
- Evidence-weighted GEO factor ranking (Zyppy/Shepard meta-analysis, May 2026): technical
  accessibility and off-site brand signals carry the strongest evidence; on-page formatting
  tactics merely "good". Shift marginal effort toward mentions and entity work.
- Title 30–60 chars; description 120–160; one canonical; one H1; `datePublished` +
  `dateModified` on every article and product; sitemap lastmod truthful; AI crawlers
  (GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended) never
  Disallowed. llms.txt: keep one, expect no measurable effect.

**Commerce + compliance (verified 2026-09-16):**
- **Brand sites win AI shopping answers.** LLM Pulse (391,073 citations, 1,468 non-branded
  shopping queries, Apr–Jul 2026, US): brand/manufacturer sites 64.7%, Google properties
  11.3%, Reddit + YouTube 10.4%, review/editorial 7.4%, major retailers 2.9%. Retailer share
  by engine: ChatGPT 6.05%, Perplexity 3.73%, AI Mode 2.14%, AI Overviews 1.92%, Gemini 0.92%.
  Implication: a marketplace listing is a channel, never the entity; ecohappy.in is.
- **Google's Shopping Graph (50B+ listings) is fed by Merchant Center** and powers the
  Shopping tab, AI Mode product panels, AI Overviews shopping results and Gemini-app
  shopping; agentic checkout (UCP) is US-only so far. Google's stated optimisation levers:
  complete required + recommended attributes, GTIN/MPN identifiers, on-page Product schema,
  clear titles, descriptions with contextual use cases, high-resolution neutral-background
  images from multiple angles, and customer reviews. Eco Happy's gaps against that list are
  known (first audit, 2026-09-16): 0/155 alt texts, 10 products with an image under 800 px,
  10 products with < 3 images, 27 products without SKUs, 42/47 without SEO descriptions,
  0/47 answer blocks or FAQs.
- Google Search Central: "Providing both structured data on web pages and a Merchant Center
  feed maximizes your eligibility." Merchant listing experiences also read shipping and
  return policy data (Offer `shippingDetails`, `hasMerchantReturnPolicy`, or
  organisation-level / Search Console / Merchant Center settings) — the shipping-policy
  decision (knowledge.md, open) blocks this.
- **India green-claims law is the boundary:** CCPA 2024 guidelines (issued 15 Oct 2024) and
  ASCI's environmental-claims guidelines (in force 15 Feb 2024). Vague terms need
  substantiation; the claim must name its aspect; evidence or certification must exist and be
  disclosed with methodology. Every skill treats an unsourced environmental claim on a live
  page as **High** and an unsourced impact number as **Critical**.
- **Domain migration (Wix → Netlify):** every old URL 301s to its new URL (71 mapped in
  `netlify/_redirects`); expect 2–8 weeks of ranking fluctuation; keep the 5 custom Wix SEO
  descriptions; verify the new domain in GSC *before* cutover and submit sitemaps on day one;
  legacy-domain forwarding stays ≥ 12 months.

**Sourcing caution.** Citation-share and lift percentages come from SEO-industry and vendor
studies of varying rigour, not peer-reviewed work; the Google Search Central quotes, the
CCPA/ASCI texts and the LLM Pulse method are the documented items. Treat the numbers as
directional for internal strategy and never quote them as fact in published site content
without checking the primary source.

### Self-update protocol
If today > 30 days after either `*_LAST_VERIFIED` date, whichever skill notices runs 2–4 web
searches ("AI search citation ranking factors <year>", "Google AI Mode shopping merchant
center changes", "GEO ecommerce best practices <year>", "CCPA greenwashing guidelines
update") and writes proposed rule edits to `growth/reports/os-update-YYYY-MM-DD.md` for the
human to fold into this file. **Before writing, check whether an unfolded `os-update-*.md`
already exists** — if so, add confirmatory or contradicting evidence to the run report instead
of a second file. When folded in, mark the file `STATUS: FOLDED IN on YYYY-MM-DD`. Folding an
older proposal does NOT re-verify the rules — only fresh research moves the dates.

## Cadence map

**Phase A — pre-launch (16 Sep → 18 Nov 2026).** The Wix site is live; the new site is being
built. Skills work on the content collections and on the *existing* off-site footprint.

| Skill | Cadence | Job in one line |
|---|---|---|
| citability-audit | Mon + Thu | audit the content collections + data + redirects; fix mechanical gaps; feed content-queue |
| authority-engine | Tue + Fri | Diwali/Christmas gifting round-ups are being written **now**; press for the relaunch; community answers; one LinkedIn (Araatrika page) draft/week |
| local-dominance | Wed | GBP is live today under "Happy Pencils" — posts, review flywheel, citations, Merchant Center prep |
| design-studio | weekly from Sprint 1 (22 Sep) | tokens, layouts, image pipeline, a11y + weight gates on the Astro build |
| citation-scoreboard | Sun | **baseline happypencils.in this week** — without a pre-migration baseline the cutover's SEO effect is unmeasurable |
| learn-curriculum | once before Sprint 3 (20 Oct), then quarterly | chain the 12 guides + new ones into a journey with seasonal windows |
| site-monitor | dormant → Netlify preview from Sprint 3 (3F) | rehearse the 71 redirects + payment probes against staging |

**Diwali freeze (2–12 Nov):** no production changes; drafting, reviews and staging tests
continue. **Cutover (19 Nov):** site-monitor runs every 2 hours for 72 hours (human-triggered),
scoreboard captures day-0/day-7/day-30 snapshots of both domains.

**Phase B — live (from 19 Nov).** citability-audit daily · site-monitor daily · authority-engine
Mon/Wed/Fri · local-dominance weekly (Wed) · design-studio weekly · citation-scoreboard
weekly (Sun) · learn-curriculum quarterly (first run of Jan/Apr/Jul/Oct).

## Owner decisions log

- **2026-09-16 · Direction:** build the ecohappy-* suite, then run the first citability audit.
- **2026-09-16 · LinkedIn:** allowed, draft-only, for the Araatrika company page and Jagruti's
  profile. Never Vaibhav Jain's personal profile.
- **2026-09-16 · Workshops/events:** in scope. The site will host bookable workshops
  (Sprint 3H); the skills treat events as the third pillar alongside products and guides.
- **2026-09-16 · Domain:** ecohappy.in was found unregistered (RDAP). Registration is an owner
  action this week; happypencils.in sits at GoDaddy (registrant Araatrika, expires
  2029-04-21, Wix nameservers).
- **OPEN (owner: Jagruti; from knowledge.md / project_plan.md Sprint 0):** domain strategy
  sign-off · founder attribution · Impact Ledger real numbers · checkout option (Razorpay
  vs WooCommerce) · photography source · SKU convention (27 missing) · hello@ecohappy.in ·
  brand statement · shipping policy (free pan-India? threshold? international?) · partner-logo
  display permissions (19) · GBP rename to "Eco Happy". **Skills must not assume answers to
  open decisions**; where a task depends on one, produce the draft both ways or stop and flag.

## Escalate to the human (top of the run report) when

deploy broken · git commits/pushes failing · GSC indexing or Merchant Center approvals
regress · a placement or a review lands (celebrate + log) · any old Wix URL 404s after
cutover · any environmental or impact claim without a ledger row or source · a rules change
is material · any action would touch a FORBIDDEN channel or an owner-owned field.
