# Citability Audit — 2026-10-26

## Summary
Full run, Mode A + Mode B, on a fresh build of local main (c2758e0) in a scratch copy outside the synced folder: 88 pages, 0 warnings, 80 sitemap URLs. Deploy probe: live serves origin/main (f0e10f3), and the live sitemap matches the build except for the mixed-case hamper URL that c2758e0 fixes. Git pipeline: 1 commit ahead (c2758e0), 0 behind, no lock files, push has no GitHub credentials (escalated again). Nothing auto-fixed and nothing committed this run; the one push needed is c2758e0, which carries the Medium fixes from 25 Oct. The Critical (no mail server for the published contact address) is still open, and Diwali (8 Nov) is 13 days out.

## Escalations
1. **Critical, DNS (owner):** dns.google returns no MX record for ecohappy.in and no SPF/DMARC; the Google site-verification TXT is present. Live pages no longer show hi@ecohappy.in (verified), so enquiries go to contact@happypencils.in, which is on Zoho (MX confirmed on the other domain). Mailbox delivery still untested: send a test enquiry.
2. **Push needed (owner):** `cd ~/Documents/Araatrika/files/package/astro && git push origin main` sends c2758e0. Until then the live Diwali hamper page still shows raw WhatsApp digits (2 occurrences), and live product pages still carry the 48-hour damaged-item line (checked on the mandala book) and the "plastic-free" wording (checked on the DIY keychain kit). The sitemap still lists the mixed-case hamper URL, which 301s today.
3. **Owner fact needed, Diwali order-by date:** still no page states the last day to order for delivery before 8 Nov. Proposed FAQ answer is in the 25 Oct report, waiting for the cut-off date and lead time.
4. **Owner fact needed, cash on delivery and international shipping:** still unanswered. The FAQ's "we have sent orders to customers abroad" conflicts with India-only delivery on the policy page.
5. **Owner fact needed, client claim:** the luxury-resorts guide names Six Senses as a supplier. It needs written confirmation from the client or a reword.
6. **Git escalation:** `git push --dry-run origin main` returns "could not read Username for 'https://github.com'". No scheduled run can push; pushes stay owner-run.

## Auto-fixed this run
None. Every open item is copy, data, DNS or a push the owner must approve. The only mechanical candidate, the stale package-level netlify/_redirects, is not deployed and produces false redirect findings; the deployed public/_redirects is the one to check.

## Critical (1) / High (2) / Medium (about 100) / Low (about 170)
- **[Critical] No MX, SPF or DMARC for ecohappy.in** — DNS (Netlify DNS) — add mail records or choose the published address — 3E
- **[High] Live Diwali hamper shows raw WhatsApp digits; live product pages carry a 48-hour damaged-item line the policy page does not support** — `shop/ecohappydiwalihamper`, product FAQs — push c2758e0 (already fixed in commit) — 2A-2C / 3E
- **[High] Six Senses named as a client in the luxury-resorts guide** — `guides/sustainable-stationery-for-luxury-resorts-across-the-globe.md` — owner confirms in writing or rewords — 3A
- **[Medium] Hamper sitemap and canonical use a mixed-case slug** — fixed in c2758e0 (live 301s today) — 3F
- **[Medium] Missing image alt text on home, about and events** — templates `src/pages/index.astro`, `about`, `events` — add alt from frontmatter — 2F
- **[Medium] Images under the 800 px Shopping bar on 10+ products** (e.g. mandala-book 560×935 and 690×630, seed-rakhi-pumpkin 562×1000, recycled-paper-notebook 720×720) — owner photography — 2F
- **[Medium] Products with only 1–2 images (need 3)** — owner photography list (see content-queue) — 2F
- **[Medium] Guides under 400 words with 0 stats** (plantable kites 98 words, zero-waste birthday gifts 35 words, sustainable-stationery 118 words, carbon-footprint 359 words, Ecomark-era guides) — 3A
- **[Medium] Guides with no cover image** (about 9 guides) — owner photography — 3A
- **[Medium] Product descriptions outside 150–300 words** (about 25 products) — editorial, owner approval — 2A-2C
- **[Medium] Unsubstantiated green-claim sentences in guides** — the greenwashing-explainer guides use "eco-friendly" and "planet-friendly" as examples of vague wording, so these are definitional; the script cannot tell the two apart. Review by hand; no change made — 3A
- **[Medium] SKU missing on the Diwali hamper** — owner assigns (ESP###) — Sprint 0
- **[Medium] Diwali hamper has no product FAQs and one image** — owner-supplied copy and photos — 2G / 2F
- **[Medium] /_redirects (stale package file) false positives** — not deployed; no action on the live site — 3F
- **[Low] Product answer blocks 14–38 words (target 40–60)** on most products; FAQ count 1–2 on ~20 products — editorial — 2A-2C / 2G
- **[Low] og:image missing width/height/alt on /faq/ and /shipping-and-returns/** — template — 2E
- **[Low] Wix-era phrases** ("make a conscious choice", "eco-conscious") on 4 product pages — editorial — 2A-2C

## Live and build probes (26 Oct)
- Live homepage, sitemap-index, sitemap-0, robots.txt, llms.txt, /faq/, /shipping-and-returns/, /contact/, /privacy/: all 200.
- AI crawlers on /faq/ (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot): all 200.
- Live sitemap: 80 URLs, same set as the build apart from the mixed-case hamper URL.
- Deployed redirects: 106 lines; 99 targets checked; 1 non-page target (`/sale` → `/shop/?sale=1`, query target, harmless). Old-URL checks: /shop/desk-calendar-2024 and /shop/mandala-books-set-with-colour-pencils both 301 correctly.
- Build: 88 pages, FAQPage schema present on /faq/.

## Fact consistency
Carried forward from 25 Oct; not re-run in full this pass. Shipping tiers and dispatch windows agree across Shipping & Returns, FAQ and site.json (c2758e0 extends the agreement to product FAQs). Contact email: site.json and policy pages now use contact@happypencils.in on live. Open owner facts: COD, international shipping, Diwali order-by date, GSTIN.

## Question coverage
Carried forward from 25 Oct (not re-scored this pass): 34 of 34 questions have a page, 2 unanswered (Diwali order-by date, COD/international), 1 partial (product returns, now corrected by c2758e0 pending push).

## Changes since yesterday (vs citability-2026-10-25)
- Origin moved from 10e32d5 to f0e10f3: the owner pushed the three 25 Oct fix commits. Live now serves them: /privacy/ returns 200, hi@ecohappy.in is gone from live pages, desk-calendar-2024 and mandala retired URLs 301 correctly.
- Still unpushed: c2758e0 (hamper digits, 48-hour line, plastic-free removal from 35 product pages, priceRange ₹75–₹1,600, hamper slug lowercase, meta lengths). Build verified.
- Yesterday's "1 uncommitted privacy.md + 9 modified" is no longer reported: the working tree is clean in this run.
- Critical MX finding unchanged. Diwali is now 13 days out (was 14).
- Deployed redirects: the only dead-looking target yesterday's probe would have flagged is resolved in this run's check.

## Content-queue additions
Carried forward: Diwali order-by date FAQ (due now, owner fact); Children's Day 14 Nov plastic-free gifts guide (6-week window passed, publish once copy is approved). No new seasonal item. Weekly SERP scan skipped (Sundays only; today is Monday).

## What's already strong
Deploy is current. Every AI crawler tested returns 200. FAQPage, Product schema with merchant fields and WebSite schema are present. Redirect coverage for the retired products is live. The privacy page is live. Build is clean with zero warnings.

## Next-action recommendation
1. Owner: push c2758e0 once (one push today) so the hamper digits, 48-hour line and mixed-case URL are fixed live.
2. Owner: add MX/SPF/DMARC for ecohappy.in in Netlify DNS, or confirm contact@happypencils.in as the published address; then send a test enquiry.
3. Owner: give the Diwali last order-by date, COD and international answers, and the Six Senses confirmation, so the FAQ can answer before 8 Nov.

Audit complete. Reply with which report-only items to fix.
