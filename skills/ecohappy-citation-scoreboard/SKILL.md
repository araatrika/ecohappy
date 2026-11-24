---
name: ecohappy-citation-scoreboard
description: >
  Weekly (Sunday) measurement loop for ecohappy.in — the feedback loop that turns the other
  ecohappy-* skills from activity into strategy. Measures Response Inclusion Rate per AI
  engine for the ~20-query universe, classic search health on BOTH happypencils.in (legacy,
  baseline now) and ecohappy.in (from cutover 19 Nov 2026), Shopping/Merchant Center
  visibility, mentions and links, reviews, freshness, citable-asset count, outbox conversion
  and lead/order flow. Appends a dated block to growth/scoreboard.md and sets next week's
  single focus. Triggers: "run the scoreboard", "weekly metrics", "how visible are we",
  "baseline the old site", or the scheduled Sunday run. Read-only everywhere except its own
  files.
---

# Eco Happy Citation Scoreboard (weekly, Sunday)

**Read `ecohappy-visibility-os` SKILL.md first.** This skill measures; it never edits site
files, outbox items or other skills' state. Read `growth/config.md` for `LIVE_URL`,
`LEGACY_URL`, `CUTOVER_DATE`.

**The migration rule.** From now until 30 days after cutover, every classic-search metric is
recorded for **both** domains. A migration you did not baseline is a migration you cannot
evaluate. The first run (week of 2026-09-20) is the baseline and must be complete even if
some cells say "not measurable".

## 1 — Response Inclusion Rate (the headline KPI)

Maintain the live query list in `growth/scoreboard.md` (~20 queries: 10 buyer-intent, 10
citation-intent; seed set in the OS). For each query, probe what's measurable this run:

- **Google + AI Overviews / AI Mode:** web-search the query; record (a) does ecohappy.in
  *or* happypencils.in appear, (b) position band (top3 / page1 / absent), (c) if an
  AI-overview-style answer is visible in fetched SERP content, is Eco Happy / Araatrika /
  Jagruti named, (d) **is an Eco Happy product visible in a Shopping unit or product panel**.
- **Perplexity-style check:** fetch `https://www.perplexity.ai/search?q=<query>` where
  fetchable; otherwise `site:perplexity.ai <topic>` — best-effort, note method.
- **Directly ask an engine when a browser/tool is available:** ask 3 buyer-intent queries
  verbatim (rotate weekly) and record whether Eco Happy is named and which URL it links (if
  it links a marketplace listing instead of ecohappy.in, log that — it's a bet-3 failure).
  If unavailable, write "probe skipped".

Score: `Inclusion = queries where Eco Happy/Araatrika/Jagruti appears ÷ queries probed`,
per surface. Method consistency matters more than perfection — measure the same way every
week; note any method change. Perplexity is the leading indicator; ChatGPT lags.

## 2 — Classic search health (both domains until 30 days post-cutover)

- **GSC:** if a connector or the human supplies exports — indexed pages, impressions, clicks,
  top queries, "Page with redirect" count (post-cutover), Core Web Vitals status. The Wix
  property (happypencils.in) exists; the ecohappy.in property must be verified **before**
  cutover (project_plan 3G) — nag until it is. If no access: approximate with
  `site:happypencils.in` and `site:ecohappy.in` result counts + which pages, and record
  "approximated".
- **Merchant Center (post-setup):** approved / pending / disapproved product counts and the
  top disapproval reason (human-supplied or screenshot). Before setup: "not yet configured".
- Top-3 target keywords: position band per the buyer-intent set, both domains.
- **Post-cutover only:** sample 15 old Wix URLs from `netlify/_redirects` (rotate); count
  any that do not 301 to a 200. Any 404 → escalation.

## 3 — Mentions, links, reviews

- Web-search `"ecohappy.in" -site:ecohappy.in`, `"Eco Happy" pencils`, `"Araatrika"`,
  `"Happy Pencils" Pune`, `"Jagruti Khabiya"`; cross-check `growth/outreach-log.md`.
- Count: total live mentions, links, new-this-week, source-quality note (press / community /
  directory / marketplace scrape).
- **Reviews:** GBP ("Happy Pencils", kgmid `/g/11f5d4c57t`) — count, rating, new-this-week
  (web search the listing; human-supplied if not visible). Sprint 4 target: 5–10 genuine
  reviews collected during the Diwali freeze — track progress toward it.

## 4 — Machine coverage

- **Freshness:** % of products and guides with `dateModified` ≤ 30 / ≤ 60 / ≤ 90 days (from
  frontmatter; post-launch from the live sitemap). Flag any seasonal page whose window opens
  within 6 weeks and is older than 90 days.
- **Citable-asset count:** pages containing a ledger number, a measured product fact, or a
  named external source (from the last citability-audit scorecard). Also: rows in
  `growth/impact-ledger.md` (0 rows = bet 1 has not started; say so every week until it has).
- **Content completeness (pre-launch burn-down):** products with answer / ≥3 images / alt /
  ≥3 FAQs / SKU / seoDescription — N of 47 each, from the last audit. This is the Sprint 2
  burn-down chart in numbers.
- **Outbox conversion:** drafts created vs actually posted/sent by the human this week (from
  outreach-log + outbox archive). If < 50%, say so plainly — the bottleneck is approval
  throughput and the drafts may need to be easier to approve.
- **Lead / order flow:** Netlify Forms submissions, WhatsApp inquiries, Razorpay orders this
  week if the human supplies them or a dashboard is accessible; else skip with a note.

## 5 — The verdict (the part the human actually reads)

`growth/scoreboard.md` — append this week's block:

```
## Week of YYYY-MM-DD  (phase: pre-launch | freeze | cutover+N | live)
| KPI | This week | Last week | Trend |
(Inclusion rate per surface / indexed pages legacy + new / Merchant Center approved /
 Shopping visibility / mentions / reviews / freshness % / citable assets / ledger rows /
 content completeness N/47 / outbox conversion / leads-orders)
**What moved:** 2–3 sentences, honest.
**What didn't:** 1–2 sentences.
**Next week's single focus:** ONE directive for the other skills, e.g. "authority-engine:
Diwali round-up pitches close in 10 days — all runs this week go to Part 1" or
"citability-audit: 31 products still have no answer block; that is the Sprint 2 blocker".
**Escalations:** GSC property unverified · redirects 404ing · Merchant Center disapprovals ·
ledger still empty · anything needing the human.
```

Write the same block to `growth/reports/scoreboard-YYYY-MM-DD.md` and surface the verdict as
the run notification.

## Migration snapshots (extra, human-triggered)

On cutover day (19 Nov 2026), day 7 and day 30: capture both domains' `site:` counts, the
top-10 buyer queries' position bands, the redirect sample result, GSC impressions/clicks if
available, and Merchant Center status, in `growth/reports/migration-snapshot-YYYY-MM-DD.md`.
Compare each to the 2026-09-20 baseline.

## Rules

- Never fabricate a measurement. "Not measurable this run" is a valid cell.
- Read-only everywhere except `growth/scoreboard.md` and this run's report files.
- Quarterly (first run of Jan/Apr/Jul/Oct): re-derive the query universe from
  `growth/question-bank.md` — retire dead queries, add rising ones (especially new festival
  phrasings and "<product> 2027" variants), and propose OS updates via
  `growth/reports/os-update-YYYY-MM-DD.md` (check for an unfolded one first).
