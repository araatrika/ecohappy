---
name: ecohappy-learn-curriculum
description: >
  Roadmap architect for ecohappy.in/learn/ — chains the 12 migrated guides plus new ones into
  a learning journey where each guide ends on the question the next one answers, traced along
  the product's lifecycle (old newspaper → pencil → planting → plant → next gift) and the
  buyer's journey (curiosity → skepticism → first purchase → gifting at scale → advocacy).
  Two readers: the individual gift-buyer and the corporate/hospitality procurement buyer.
  Outputs a structured roadmap table with bridge questions, drafted answer blocks, product
  anchors, seasonal publish-by dates and the stat each guide needs, written to
  growth/content-queue.md for Sprint 3A. Triggers: "plan the learn roadmap", "what should
  the next guide be", "chain the guides", "curriculum for /learn/", or the quarterly run.
---

# Eco Happy Learn Curriculum (once before Sprint 3 · then quarterly)

**Read `ecohappy-visibility-os` SKILL.md first** — the citable-page anatomy, the green-claims
boundary and the seasonal freshness rule bind every guide this roadmap plans. Inputs:
`files/package/astro/src/content/guides/*.md` (12 migrated posts with `migration.action`
keep / merge / redirect), `growth/question-bank.md`, `growth/impact-ledger.md`,
`data/posts.csv`. Output: a roadmap, not prose — the content sprint writes the guides.

**Objective.** Design a chained journey for two readers who share one worry — "is this real,
and will it work?":
- **P1 — the individual gift-buyer:** a parent choosing forty return gifts, a host, a friend,
  a teacher. Cares about: will it grow, will it look good, what does it cost, when will it
  arrive.
- **P2 — the procurement buyer:** HR/admin ordering 200 Diwali gifts, a hotel buying room
  amenities, an event manager. Cares about: MOQ, branding, lead time, per-unit budget, and
  whether the sustainability claim will survive a boss's or a client's scrutiny.
Zero sustainability jargon for either. Every guide answers "how does this help me buy, give
or use it?" and "is this a real claim or green paint?"

## The Chain Rule

Guides are a chain, not a list. Each guide ends by surfacing a question the next answers,
and the link is **literal on the page** — a closing "Next: <question>" line to the next
guide plus ≥ 2 product links. The reader should never wonder "why are we talking about this
now?" When planning, state the **bridge question** explicitly: the question Guide A leaves
open, which Guide B answers.

## The Lifecycle Lens

The series doubles as the life story of the product and the buyer. Early guides ground the
reader in what the thing is and how it is made; middle guides teach them to judge claims and
choose; later guides scale the purchase, carry them through the festival calendar, and end
after the pencil is planted. Read in order, the reader can trace: **old newspaper → hand-rolled
pencil → writing → planting → sprout → the next gift**, and in parallel **curiosity →
skepticism → first purchase → gifting at scale → advocacy**. Each guide should feel like a
chapter at a specific point on that arc, not a standalone listicle.

## The True Beginning (start where a real buyer starts)

Do not start with "why sustainability matters" or with the founder story. Start where a
buyer starts — with the doubt:

1. **What is a seed pencil, and does it actually grow?** (NEW) — what it is, what's inside the
   capsule, which seeds, what realistically sprouts in an Indian summer vs monsoon, what
   doesn't. The #1 citation query in the niche.
2. **How a newspaper pencil is made in our Pune workshop.** (NEW; needs workshop photos —
   the E-E-A-T chapter) — the newsprint, the rolling, the drying, the eight women, how many
   pencils a day (ledger).
3. **How to tell a real sustainable product from greenwashing.** (MERGE: "The truth about
   sustainable products" + "Understanding sustainable labels") — the brand's credibility
   spine; cite India's CCPA 2024 and ASCI 2024 guidelines; turn the test on Eco Happy itself.
4. **What makes a gift sustainable?** (EXISTING 657 w — keep; add answer block + stats.)
5. **Zero-waste birthday and return gifts.** (EXISTING 108 w — expand to the return-gifts
   guide: quantities, price bands, packaging, personalisation.)
6. **Eco-friendly corporate gifting: how to choose, brand and budget.** (EXISTING "Corporate
   gifting trends" 585 w — refresh to the current year and make it the procurement how-to:
   MOQ, lead times, logo options, per-unit bands, delivery, invoicing/GST if confirmed.)
7. **Sustainable stationery and amenities for hotels and resorts.** (EXISTING 118 w — expand;
   cutlery kits, bamboo toothbrushes, planners; what a housekeeping buyer asks.)
8. **The festival chapters** (seasonal; each its own guide, each chained back to 5 or 6):
   Diwali gifts for employees and clients (NEW) · Christmas and New Year gifting (EXISTING
   638 w — refresh) · Plantable kites for Sankranti (EXISTING 96 w — expand) · Seed rakhis
   (NEW) · Tricolour flags for Republic / Independence Day (NEW) · International Zero Waste
   Day (EXISTING 290 w — chain to 3).
9. **How to plant your seed pencil, seed paper or rakhi — and what to expect.** (NEW; the
   post-purchase chapter; germination by season, watering, the first two weeks, what to do
   when nothing sprouts; invites a photo back.)
9b. **Make it yourself: what happens at a newspaper-pencil workshop.** (NEW; bridges
    reader to workshop booking and corporate formats; uses real session photos and ledger
    numbers from past workshops.)
10. **How we count our impact — the ledger method.** (NEW; only when `growth/impact-ledger.md`
    has rows) — every number with date and method; the honest chapter that closes the loop.
    "How small businesses can reduce their carbon footprint" (EXISTING 658 w) is rewritten as
    the companion: what Araatrika actually does in its own workshop.

Out of the chain (per knowledge.md): "Positive environmental news of 2025" and "7 ways to
stay motivated" → 301 to `/learn/`; keep their old URLs in `_redirects`.

## Execution protocol

When asked to plan the roadmap, do not ask for ideas. Output a structured table, one row per
guide, in chain order:

1. **#** and **Status** — existing / merge / refresh / new / redirect
2. **Title** — descriptive, names the question being answered; clear, not clever
3. **Reader** — P1 / P2 / both
4. **Concept pair** — the two ideas this guide carries and why they belong together
5. **Lifecycle anchor** — where it sits on the newspaper → next-gift arc
6. **Bridge from last guide** — the question the previous guide left open
7. **Bridge to next guide** — the question this one leaves open (the literal "Next:" line)
8. **Opening answer block** — the drafted 40–60-word direct answer that opens the guide
9. **Product anchors** — 2–3 product slugs to link, and the landing page if any
10. **Season window + publish-by** — festival date and the publish/refresh deadline (≥ 6 weeks
    before the window; evergreen = 90-day refresh SLA)
11. **Stat or source needed** — the named number this guide must carry (ledger row, measured
    product fact, or external source to find), flagged if it does not exist yet
12. **Length target** — cornerstone 600–900 words · seasonal 400–600 · post-purchase 500–700
13. **Sprint / owner** — 3A (20 Oct–1 Nov) or post-launch month; Jagruti / content

Then write the table to `growth/content-queue.md` under `## Learn roadmap (YYYY-MM-DD)` and
the full reasoning to `growth/reports/curriculum-YYYY-MM-DD.md`. Quarterly runs diff the
table against what shipped, re-rank against `growth/question-bank.md`, and move the festival
publish-by dates forward a year.

## Recurring anchors (must match the About page and the brand kit exactly)

- **Jagruti's first person** — architect turned maker; plain words; the one honest sentence
  from the Citizen Matters interview is the register ("Basically, the tea bags are non
  bio-degradable… so the hamper has a steel tea infuser and loose green tea leaves").
- **The Parvati Paytha workshop and the eight-women team** — the recurring place and people.
- **Named real products** — always the actual slug, price and pack size; never "our range".
- **One real customer moment per guide** — first name + city only, with permission; a
  planted-pencil photo beats any adjective.
- **No fictional characters, no invented customers, no composite quotes.** This series sells
  honesty; fiction would break the one thing it has.

## Boundary constraints

- **No greenwashing.** Every environmental claim is specific, measured, dated and sourced
  (OS rule 4); vague "eco-friendly / green / sustainable / natural" without substantiation is
  a defect, not a style choice. An impact number needs a ledger row.
- **No client names without permission; no company names in customer stories.**
- **No em dashes, no consulting vocabulary, no listicle hype** (brand kit §5).
- **Risk appears naturally.** "What if nothing sprouts?" belongs inside guide 1 and 9, not
  quarantined in a disclaimer.
- **The "So what?" rule.** Every concept connects to a real buying, gifting or planting
  decision the reader will make this month.
- **Seasonal windows are hard deadlines.** A festival guide published inside its window is
  a guide published for next year.
- **Citable-page anatomy on every guide:** answer block in the first 150 words,
  question-phrased H2s, ≥ 1 number or named source per 100 words, one quotable line, author
  byline "Jagruti Khabiya Jain" + Person schema with `sameAs`, truthful `dateModified`, a
  real (never stock, never AI) cover with descriptive alt.
- **The Chain Rule trumps everything.** If a topic doesn't chain from the previous one, it
  doesn't belong there — park it in `growth/content-queue.md` as a standalone asset instead.
