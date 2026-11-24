# Citability Audit — 2026-09-23

## Summary
Mode A (src/content) + Mode B run against the LIVE site (79 sitemap URLs fetched; local `npm run build` blocked by the synced-folder EPERM on node_modules/.vite, so live HTML was audited instead). Live ≈ origin (local main is 1 commit ahead, unpushed blog post). AI crawlers (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot) all get 200. The bigger problems are factual: several pages give answers that contradict the current shipping policy, and the contact email has no mail server.

## Escalations
- **hi@ecohappy.in cannot receive mail**: ecohappy.in has no MX record (Netlify DNS zone). It is published on the FAQ, footer, LocalBusiness schema and llms.txt. Owner to set up email (e.g. Zoho/Google Workspace/forwarding) and add MX in Netlify DNS.
- **International shipping undocumented**: international payments were just enabled in Razorpay, but no page says whether/where/at what cost Eco Happy ships abroad. Owner fact needed.

## Critical (1)
- **Contact email bounces** — site.json:181 + faq.md + schema — add MX / working mailbox — 3E

## High (5)
- **"FREE SHIPPING PAN INDIA"** — products/bamboo-toothbrush-set-of-2.md:87 — contradicts ₹100/₹150/free>₹1500 policy; delete line — 2A-2C
- **"Delivery within 7-10 days"** — products/cutlery-kit.md:82 — contradicts 5–7 business days; delete — 2A-2C
- **Redirect to deleted product (404)** — _redirects:15, :47 — retarget to /shop/for-artists/ — 3F
- **/faq/ has no FAQPage schema** — FAQ template — add FAQPage JSON-LD built from the visible Q&As — 2E/2G
- **Terms page still names "Happy Pencils" as the responsible party** — pages/terms.md — legal page, owner to approve brand-name correction — 3A-3E

## Medium (key ones; 110+ total, full list in audit.txt)
- FAQ missing the questions AI engines get asked most: shipping cost, delivery time (only dispatch is answered), international shipping, which seeds/plants, how long to sprout, bulk lead time, GST invoice — 2G
- Product schema lacks `shippingDetails` + `hasMerchantReturnPolicy` (Google merchant listings / AI shopping) — 2E
- Retired products (3 mandala+pencils, desk-calendar-2024) still in sitemap and indexable — add noindex + drop from sitemap — 3F
- Redirect chains /blog → /learn/ → /blogs/ (4) — point straight at /blogs/ — 3F
- 1 duplicated "It ships from stock" paragraph — bamboo-toothbrush-set-of-2.md:91/95 — 2A-2C
- Thin guides: zero-waste-birthday-gifts (35 w), plantable-kites (111 w), luxury-resorts (118 w), zero-waste-day (230 w) — 3A
- 4 guides without cover image; low stat density on 7 guides — 3A
- Images under 800 px / fewer than 3 images on ~18 products (incl. new mandala-book) — 2F
- Meta lengths: /blogs/, /shop/all-products/, /shipping-and-returns/, /terms/, /impact-calculator/, /shop/ — 2E

## Low
- ~40 product `answer` blocks under 40 words; ~17 products with only 2 FAQs — 2A-2C / 2G
- Gallery thumbnails use alt="" (acceptable only if the wrapping button is labelled — verify) — 2F
- og:image width/height/alt missing site-wide; h1→h3 skips on category pages — 2E / 1B
- No IndexNow key (Bing feeds ChatGPT search) — 3G
- question-bank.md is empty, so there is no tracked list of target questions — Sprint 0

## What's already strong
Organization+LocalBusiness schema with sameAs on every page; Product + FAQPage + Breadcrumb on product pages; Article + FAQPage on guides; llms.txt present and accurate; robots.txt open; static HTML (no JS needed to read answers).

## Next actions
1. Owner: set up hi@ecohappy.in (or change the published address) and confirm international shipping yes/no + rates.
2. Claude: fix the shipping contradictions, dead redirects, FAQ schema + new FAQ answers, retired-page noindex, merchant schema fields — one batched deploy.
3. Seed growth/question-bank.md with the top 30 buyer questions and map each to a page.
