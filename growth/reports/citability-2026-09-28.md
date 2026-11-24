# Citability Audit — 2026-09-28

## Summary
**ecohappy.in is offline.** The .in registry put the domain on "serverHold" (registry record last changed 27 Sep 04:16 UTC, five days after it was bought through Spaceship on 22 Sep), so the name no longer resolves anywhere: shoppers, Google and every AI crawler get "domain not found", and no @ecohappy.in email can work. The site itself is healthy. Mode A (content collections) + Mode B ran on a fresh local build of `main` (80 pages, clean) and on the live Netlify origin (all 76 sitemap URLs fetched from https://ecohappy.netlify.app because ecohappy.in doesn't resolve). Deploy probe: the live origin is identical to the local build of commit c701a77 (every page, robots.txt, llms.txt and sitemaps; the only difference is a comment Netlify injects), so the deploy pipeline is fine and only the domain is broken. Git probe: 1 commit waiting (105cc56, this run's fixes), no lock files, pushing from the automation is impossible (no GitHub credentials). Rules check: RULES_LAST_VERIFIED (2026-08-29) turns 30 days old today, so the OS self-update research is due on tomorrow's run; no unfolded os-update file exists.

## Escalations
1. **Get the domain out of serverHold (owner, today).** Registrar: Spaceship, Inc. Registry: NIXI (.IN). "serverHold" is set by the registry, not the registrar. For new .in domains this is most often the NIXI registrant-verification (KYC) check. Steps: (a) search the inbox used to buy ecohappy.in (and spam) for a verification email from Spaceship or the .IN registry and complete it; (b) in Spaceship, make sure the registrant name, address, email and phone are correct and match your ID/business documents; (c) if there's no email, open a Spaceship support ticket: "ecohappy.in, registered 22 Sep 2026, shows serverHold since 27 Sep; what does the .IN registry need to lift it?" Registrars typically ask for ID proof (Aadhaar for an individual, or business registration/GST for a company) and may direct you to NIXI (support@nixi.in). Registry holds can take a few days to lift, so start today. Nothing needs to change on Netlify: the nameservers (NS1/Netlify DNS) are still set and will work once the hold is removed.
2. **hi@ecohappy.in cannot receive mail** (carried from 23 Sep, now worse because the domain has no DNS at all). It is printed in the footer of all 76 pages, the FAQ, Shipping & Returns, Contact and the Pawfect calendar page. Once the domain is back, add a mailbox or forwarding (Zoho Mail, Google Workspace or a forwarder) and its MX records in Netlify DNS.
3. **No Privacy Policy page exists**, but Terms section 10 says "Your personal information is handled as per our Privacy Policy", and checkout plus four enquiry forms collect name, email, phone and address. Razorpay's website checklist lists a privacy policy among the required pages. Owner to write or approve one (legal page, not auto-generated).
4. **Two policy statements contradict each other** (details under High): the returns window (Terms says 48 hours and refunds are possible; Shipping & Returns and FAQ say no refunds, 12 hours for missing items) and "made to order" vs "ships from stock".
5. **Owner facts needed** (questions buyers ask that no page can answer yet): cash on delivery yes/no · how long the seeds stay viable before planting · lead time for custom logo orders of 500+ units, including the sample · last order date for Diwali custom orders · bristle material of the bamboo toothbrush (and the travel-kit brush and straw cleaner) · ink-refill material of the seed pens · rakhi thread material · laptop-sleeve materials · seed-ball ingredients · packaging material for the desk calendar and Furbaby box · whether 2027 calendars/planners/hampers are coming.
6. **One file was deleted this run, and it was one this run created.** The run's first `git status` left an empty `.git/index.lock` at 03:54 UTC because the sandbox can't delete files by default. Left in place it would have blocked today's 04:00 UTC blog run and your own commits, so I asked for delete permission (the task's approval setting granted it) and removed only that empty lock. No other file was deleted.

## Auto-fixed this run (commit 105cc56, verified with a clean build, NOT pushed)
- `public/llms.txt`: the key-pages list now matches the live menu ("Learn" renamed to Blogs; Seasonal & Informal Gifting, Events and Shipping & Returns added). It also gets a "Key facts" block copied word-for-word in meaning from the Shipping & Returns and FAQ pages: shipping tiers from site.json, dispatch 2-3 working days, delivery 5-7 business days, international by quote, returns rule, Razorpay payment methods, GST invoice on request and the WhatsApp link. No email (it bounces), no raw phone digits.
- Blog post title for "What India's New Plastic Rules Mean for Corporate Gifting": 69 characters shortened to 57. The template now drops " | Eco Happy" only when the title would go over 60 characters, and this is the only post it affects.
- Category title for "Festive & Seasonal Corporate Gifting": 63 characters shortened to 48. The category template now uses "Name | Eco Happy" only when the long form goes over 60 characters, and this is the only category it affects.
- The 7-best-ways blog post signature linked to www.happypencils.in. It now links to the home page as "ecohappy.in" (host redirect mapping).
- In the built site, only these 3 pages and llms.txt changed.
- **Push needed** (nothing is live until you push; one push = one Netlify build): `cd ~/Documents/Araatrika/files/package/astro && git push origin main`. Pushing today is optional because the domain is down. It will update ecohappy.netlify.app, and ecohappy.in will show it once the hold lifts.

Housekeeping outside the site (not deployed): (a) the audit script `tools/ecohappy_citability_audit.py` still assumed blog posts live at /learn/. It now uses /blogs/, which removes 21 false "redirect target would 404" alarms and switches the Article-schema checks back on for blog posts. Backup: `growth/backups/ecohappy_citability_audit.py.2026-09-28.bak`. (b) `growth/config.md` now has REPO_PATH, PREVIEW_URL (https://ecohappy.netlify.app) and the domain status. (c) `growth/question-bank.md` is seeded with 30 questions. (d) `growth/content-queue.md` has new seasonal and gap entries. Backups of all three growth files are in `growth/backups/`.

## Critical (2) / High (4) / Medium (10) / Low (11)
Script totals after this run's fixes: 267 findings (High 2, Medium 93, Low 165, Info 7). 42 of the 93 Mediums are "image missing/empty alt" false alarms: every one is a hidden duplicate in a scrolling strip or a gallery thumbnail inside a labelled button. The groups below are the real issues.

### Critical
- **Domain on registry serverHold, so the whole site is unreachable at ecohappy.in** · RDAP status "client transfer prohibited, server hold"; DNS answers NXDOMAIN at Google and Cloudflare · fix: Escalation 1 (owner) · 3F/3G
- **Published contact email cannot receive mail** · `src/data/site.json` email + footer + faq.md + shipping-and-returns.md + contact.md + pawfect-pet-desk-calendar-2026.md · fix: mailbox + MX once the domain is back, or temporarily publish a working address (owner decision) · 3E

### High
- **Unsubstantiated or absolute green claims on live pages (CCPA 2024 / ASCI 2024)** · the FAQ template "Is it really plastic-free? Yes, the product and its packaging are designed to be plastic-free, in keeping with how we make everything at Eco Happy." appears on 40 product pages, including products whose bristle or ink-refill material isn't stated anywhere (bamboo toothbrush, travel kit, seed pens) · `src/pages/index.astro:86` "no plastic, ever" and `:51` "Every product and its packaging are plastic-free, start to finish." · `src/pages/about/index.astro:14` "Every product and its packaging skips plastic entirely." · seed rakhis ×5 "100% biodegradable and environment friendly." · `seed-balls-set-of-10.md:92` "no chemicals" · `seed-paper-a4-set-of-4.md:201` "Saves trees" · `seed-pens-*.md:96` "reduce your daily carbon footprint" · `sunshine-hamper-2026.md:44,85,89,98` "100% Sustainable Seed Paper" · `furbaby-premium-gift-box.md:76` "doesn't harm the planet" · `desk-calendar-2026.md:103` "Fully biodegradable" packaging with no material named · fix: owner confirms materials, then product-specific wording (proposals below) · 2A-2C / 3B
- **Returns policy contradicts itself** · `pages/terms.md` section 5: "Returns or replacements are accepted only for damaged, defective, or incorrect products ... within 48 hours of delivery ... Refunds, if approved, will be processed to the original payment method" vs `pages/shipping-and-returns.md` "We do not offer a refund or exchange on the sold products ... Our Products are not eligible for a refund" (missing items: 12 hours) and `pages/faq.md` "Sold products are not eligible for refund or exchange." · Answer engines will quote whichever page they read first · fix: owner picks one policy (both options written out below; legal page) · 3A-3E
- **"Made to order" vs "ships from stock"** · `pages/shipping-and-returns.md` "every product is made to order ... rather than picked off a shelf" (the stated reason for no refunds) vs 38 product pages: "It ships from stock, with dispatch usually within 3 working days." · fix: owner decides which is true (options below) · 2A-2C
- **Crawlers and the audit's live probes fail on robots.txt, sitemap and every page** · same root cause as Critical 1 (GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, bingbot and Googlebot all get DNS failure at ecohappy.in; all get 200 at the Netlify origin, so there's no firewall or robots problem) · clears when the hold is lifted · 3F

### Medium
- **Homepage hero shows "Dispatched in" with nothing after it, and its "Shipping & returns" link goes nowhere** · `src/pages/index.astro:93,95` read `site.shipping.dispatchDays` and `site.shipping.policySource`, which were dropped from site.json on 19 Sep (commit 2c2a8e4). Broken since then · fix: 2-line data fix below · 1B/2E
- **No Privacy Policy page** (Escalation 3) · 3E
- **Contact page shows leftover Wix markdown** · the text "[ hi@ecohappy.in ](mailto: hi@ecohappy.in ?subject=...)" appears twice on the page; 6 images have file-name alt text ("5.jpg", "google-logo-9808", "4202011_email_gmail_mail_logo_social_icon", "3_edited.jpg"...) and no width/height; there is no WhatsApp text link · `src/content/pages/contact.md` · fix: rewrite below; alt text needs the owner's descriptions · 3E
- **Orphan FAQ answers pasted into 5 product descriptions** · cutlery-kit.md:87, diy-animal-keychain-kit.md:95, foldable-cloth-bag.md, recycled-paper-notebook-set-of-2.md, upcycled-bedsheet.md: "Yes, the product and its packaging are designed to be plastic-free, in keeping with how we make everything at Eco Happy. Yes, message us on WhatsApp for bulk pricing and lead times." (answers with no questions, added 18 Sep in ac5f2be) · fix: delete the paragraph · 2A-2C
- **Buyer questions with no answering page (5) or only a partial answer (6)** · see Question coverage · 2G
- **Corporate Gifting page has no answer text** · `/gifting/corporate/` is a product grid and a form, with nothing on minimum order, lead time, Diwali order-by date, GST invoice or samples. This is the page that should win "sustainable corporate gifts India" · fix: FAQ block once the facts exist · 2G/3A
- **Terms still points customers to the old domain** · `pages/terms.md:83` "please contact us via the details provided on [www.happypencils.in](/)"; also `:63` typo "Users gree not to misuse" · legal page, owner approval · 3A-3E
- **Thin blog posts (under 400 words): 8** · zero-waste-birthday-gifts (35), plantable-kites-soaring-high (111), sustainable-stationery-for-luxury-resorts (118), international-zero-waste-day (230), understanding-sustainable-labels (287), the-truth-about-sustainable-products (302), embracing-sustainability-2025 (342), how-small-businesses-can-reduce (359). Low stat density on 8 posts; 4 posts have no cover photo and 1 uses a stock photo · 3A
- **Short product descriptions (under 150 words): 4** · bamboo-toothbrush-set-of-2 (94), mandala-book (139), cutlery-kit (147), diy-animal-keychain-kit (147) · 2A-2C
- **Photography** · 8 live products have fewer than 3 photos (mandala-book, multicolour-laptop-sleeve, paddy-toran, plantable-kites-set-of-10, seed-rakhi-festive-kit, seed-rakhi-sunflower, upcycled-cloth-bags-set-of-10 and -set-of-5); 8 live products have a photo under Google Shopping's 800 px minimum (customised-seed-pencils-50, mandala-book, plantable-tricolour-flags-pack-of-30, recycled-paper-notebook-set-of-2, 4 seed rakhis) · 2F

### Low
- FAQ answers outside 40-60 words: 10 of 13 (shortest: "How do I pay?" 11 words, "How do I reach a real person?" 10 words); 43 product `answer` fields under 40 words · 2G / 2A-2C
- No WebSite schema on the home page (Organization @id exists, so it's a 1-block addition; JSON below) · 2E
- `/thank-you/` is marked noindex but is listed in the sitemap (one-line filter below) · 3F
- og:image width/height missing sitewide (known, deferred until image-size is added) · 2E
- No IndexNow key; no search-engine verification tags for ecohappy.in in the HTML (may be DNS-verified; can't check while the domain is on hold) · 3G
- No visible "Last updated" on About, Terms or Contact; FAQ and Shipping & Returns show one (23 Sep) but carry no dateModified in schema · 3B
- SKU '100' on recycled-paper-notebook-set-of-2 looks like a placeholder · 2A
- A zero-waste-birthday-gifts FAQ still says "see our Return Gifts page" (renamed Seasonal & Informal Gifting on 18 Sep; the link itself works) · 3A
- Wix-era phrasing on 4 products ("make a conscious choice", "eco-conscious"); "EMBEDED" typo on seed paper · 2A-2C
- Heading skips h1 to h3 on 10 pages; 6 pages with no H1 recorded in frontmatter · 1B
- Unverified partner name "KNAG" in partners.json · Sprint 0

## Fact consistency (canonical fact → pages that agree / contradict / missing)
| Canonical fact (source) | Agree | Contradict | Missing / owner fact |
|---|---|---|---|
| Shipping Rs 100 up to Rs 1,000 · Rs 150 up to Rs 1,500 · free above (site.json + Shipping & Returns) | FAQ; the 38 buy-now product pages show their charge (37 "+ Rs 100 shipping", bedsheet "Free shipping"); Product schema shippingDetails on all 42; llms.txt (new) | none | homepage, Corporate Gifting; the 4 made-to-order bulk pages (quoted on WhatsApp) |
| Delivery 5-7 business days in India (site.json + S&R) | FAQ; the 38 buy-now product pages; schema transitTime 5-7 on all 42 | none | none |
| Dispatch 2-3 working days (S&R) | FAQ; schema handlingTime 2-3; 38 product pages "usually within 3 working days" | none | homepage hero shows "Dispatched in" with no value |
| Stock status: "every product is made to order" (S&R) | guides; made-to-order bulk SKUs (MadeToOrder in schema) | 38 product pages "It ships from stock" (+ InStock in schema) | owner decides |
| Returns: no refund/exchange; defective via support; missing items within 12 h (S&R) | FAQ; schema MerchantReturnNotPermitted | Terms section 5 (48 h; replacements and refunds possible) | owner decides |
| International: priced by destination and weight, confirm on WhatsApp (FAQ) | Customisation page (export orders) | none | S&R page doesn't mention international |
| Payment: Razorpay cards, UPI, net banking (FAQ) | Terms ("confirmed only after successful payment") | none | cash on delivery not stated anywhere |
| Bulk minimum: depends on product; 50- and 100-unit sets (FAQ) | product pages (50/100 units; kites "Minimum order: 10 units" = the set of 10) | none | Corporate Gifting page |
| Custom lead time: about 3 days after WhatsApp confirmation (made-to-order product pages) | guides ("a few days longer than in-stock items") | none | large runs (500+) and sample time |
| GST invoice on request, GSTIN 27BSBPK1519C1Z8 (site.json, footer) | product pages; llms.txt (new) | none | no FAQ question |
| Contact: WhatsApp (all links use the same number); email hi@ecohappy.in | every page | none | the email doesn't work (Critical) |
| Brand: Eco Happy (legal name Araatrika; also known as Happy Pencils) | schema, footer, llms.txt | Terms contact line points to www.happypencils.in | GBP still named "Happy Pencils" (known, owner action) |

## Question coverage (30 questions: 15 answered · 6 partial · 4 contradicted/unsubstantiated · 5 unanswered)
The question → URL map is in `growth/question-bank.md`.
- **Contradicted or unsubstantiated (4):** return/refund policy; damaged or missing item window; in stock vs made to order; "are your products really plastic-free?"
- **Unanswered (5):** cash on delivery; seed shelf life; eco-friendly Diwali gifts for employees; sustainable wedding return gifts; plastic-free Children's Day gifts.
- **Partial (6):** GST invoice (no question heading); how to plant a seed pencil (inside another answer); what seed paper is made of (body text only); custom-order lead time (no heading, no large-run figure); samples before bulk orders (no heading); kids' birthday return gifts (post is only 35 words).
- Answered well: shipping cost, delivery time, international, payment, seeds grow, which seeds, sprouting time, safe for children, pencil material, no sprout, minimum order, logo printing, corporate quote, Christmas gifts for colleagues, Sankranti kites.

## Citability scorecard — products
| Product | Answer | Words | Imgs | Alt | ≥800px | FAQ | SKU | SEO title/desc | Green-claim | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| advanced-mandala-book-with-colour-pencils | 28w | 155 | 2 | 2/2 | ✗ | 2 | ✓ | T/D | ok | retired (noindex, not in sitemap) |
| bamboo-toothbrush-set-of-2 | 17w | 94 | 4 | 4/4 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template; bristle material not stated | needs owner fact |
| beginners-mandala-book-with-colour-pencils | 28w | 157 | 2 | 2/2 | ✗ | 2 | ✓ | T/D | ok | retired (noindex, not in sitemap) |
| checkerboard-planner-2026 | 35w | 183 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template | ready |
| customised-seed-pencils-100-bulk | 40w | 182 | 4 | 4/4 | ✓ | 5 | ✓ | T/D | plastic-free FAQ template | ready |
| customised-seed-pencils-50 | 37w | 192 | 3 | 3/3 | ✗ | 5 | ✓ | T/D | plastic-free FAQ template | ready |
| cutlery-kit | 18w | 147 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template | close · orphan FAQ text in body |
| desk-calendar-2024 | 35w | 50 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | ok | retired (noindex, not in sitemap) |
| desk-calendar-2026 | 35w | 181 | 5 | 5/5 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template; "Fully biodegradable" packaging, material unnamed | needs owner fact |
| diy-animal-keychain-kit | 16w | 147 | 4 | 4/4 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template | close · orphan FAQ text in body |
| foldable-cloth-bag | 26w | 169 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template | ready · orphan FAQ text in body |
| furbaby-premium-gift-box | 16w | 186 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template; "doesn't harm the planet" | needs owner fact |
| grow-me-kit | 41w | 206 | 4 | 4/4 | ✓ | 5 | ✓ | T/D | pot material not in the FAQ answer | needs owner fact |
| mandala-book | 33w | 139 | 2 | 2/2 | ✗ | 4 | ✓ | T/D | plastic-free FAQ template | close |
| mandala-books-set-with-colour-pencils | 18w | 161 | 2 | 2/2 | ✗ | 2 | ✓ | T/D | ok | retired (noindex, not in sitemap) |
| multicolour-laptop-sleeve | 15w | 191 | 2 | 2/2 | ✓ | 3 | ✓ | T/D | plastic-free FAQ template; materials not stated | needs owner fact |
| newspaper-pencil-box-set-of-2 | 21w | 169 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template | ready |
| newspaper-pencils-100-bulk | 21w | 151 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template | ready |
| paddy-toran | 34w | 188 | 2 | 2/2 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template | close |
| pawfect-pet-desk-calendar-2026 | 37w | 208 | 3 | 3/3 | ✓ | 5 | ✓ | T/D | plastic-free FAQ template | ready |
| plant-me-diary-a5 | 37w | 151 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template | ready |
| plantable-coasters-30-units | 36w | 166 | 3 | 3/3 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template | ready |
| plantable-kites-set-of-10 | 38w | 163 | 2 | 2/2 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template | close |
| plantable-tricolour-flags-pack-of-30 | 37w | 155 | 5 | 5/5 | ✗ | 4 | ✓ | T/D | plastic-free FAQ template | ready |
| recycled-paper-notebook-set-of-2 | 24w | 167 | 3 | 3/3 | ✗ | 2 | ✓ | T/D | plastic-free FAQ template | ready · orphan FAQ text in body · SKU '100' looks like a placeholder |
| reusable-tea-infuser | 26w | 154 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template | ready |
| scrub-pads-set-of-4 | 25w | 158 | 3 | 3/3 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template | ready |
| seed-balls-set-of-10 | 38w | 174 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template; "no chemicals" | needs owner fact |
| seed-paper-a4-set-of-4 | 39w | 220 | 3 | 3/3 | ✓ | 5 | ✓ | T/D | plastic-free FAQ template; "Saves trees" | needs owner fact |
| seed-pencils-set-of-4-boxes | 50w | 236 | 3 | 3/3 | ✓ | 5 | ✓ | T/D | ok | ready |
| seed-pens-100-bulk | 39w | 219 | 3 | 3/3 | ✓ | 5 | ✓ | T/D | plastic-free FAQ template; ink refill not stated; "reduce your carbon footprint"; "help save the environment" | needs owner fact |
| seed-pens-set-of-10 | 37w | 220 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template; ink refill not stated; "reduce your carbon footprint" | needs owner fact |
| seed-rakhi-evil-eye-band | 36w | 170 | 4 | 4/4 | ✗ | 4 | ✓ | T/D | plastic-free FAQ template; "100% biodegradable and environment friendly" | needs owner fact |
| seed-rakhi-festive-kit | 37w | 152 | 1 | 1/1 | ✓ | 5 | ✓ | T/D | plastic-free FAQ template | close |
| seed-rakhi-lady-finger | 36w | 163 | 3 | 3/3 | ✗ | 4 | ✓ | T/D | plastic-free FAQ template; "100% biodegradable and environment friendly" | needs owner fact |
| seed-rakhi-pumpkin | 35w | 158 | 3 | 3/3 | ✗ | 4 | ✓ | T/D | plastic-free FAQ template; "100% biodegradable and environment friendly" | needs owner fact |
| seed-rakhi-spinach-and-bittergourd | 36w | 161 | 3 | 3/3 | ✗ | 4 | ✓ | T/D | plastic-free FAQ template; "100% biodegradable and environment friendly" | needs owner fact |
| seed-rakhi-sunflower | 35w | 158 | 2 | 2/2 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template; "100% biodegradable and environment friendly" | needs owner fact |
| sunshine-hamper-2026 | 35w | 175 | 3 | 3/3 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template; "100% Sustainable Seed Paper" | needs owner fact |
| sunshine-planner-2026 | 35w | 183 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template | ready |
| travel-kit | 34w | 181 | 5 | 5/5 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template; bristle material not stated | needs owner fact |
| upcycled-bedsheet | 25w | 165 | 4 | 4/4 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template | ready · orphan FAQ text in body |
| upcycled-cloth-bags-set-of-10 | 29w | 161 | 1 | 1/1 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template | close |
| upcycled-cloth-bags-set-of-5 | 29w | 161 | 1 | 1/1 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template | close |
| upcycled-diary-a5 | 36w | 190 | 4 | 4/4 | ✓ | 4 | ✓ | T/D | plastic-free FAQ template | ready |
| upcycled-patchwork-fabric | 15w | 296 | 5 | 5/5 | ✓ | 2 | ✓ | T/D | plastic-free FAQ template | ready |

Every live product's Product schema price matches the visible price, carries availability (MadeToOrder on the 4 bulk/custom SKUs), shippingDetails that match the site.json tiers, and a MerchantReturnPolicy. No aggregateRating is published, which is correct: there are no on-site reviews.

## Citability scorecard — guides
| Guide | Answer block | Words | Stats/100w | Desc | Cover | Verdict |
|---|---|---|---|---|---|---|
| 5-personalized-gifting-ideas-for-this-christmas | ✓ | 478 | 0.4 | 138 | ✓ | close (refresh for Christmas 2026 by 13 Nov) |
| 7-best-ways-to-stay-motivated-as-a-small-business-owner | n/a | 649 | n/a | n/a | n/a | marked "redirect" in the migration plan but live at /blogs/ (owner call) |
| embracing-sustainability-top-eco-friendly-corporate-gifting-trends-for-2025 | ✓ | 342 | 0.0 | 123 | — | needs work |
| how-small-businesses-can-reduce-their-carbon-footprint | ✓ | 359 | 0.0 | 130 | ✓ | close |
| international-zero-waste-day | ✓ | 230 | 0.4 | 122 | ✓ | close |
| plantable-kites-soaring-high | ✓ | 111 | 0.9 | 137 | ✓ | close |
| positive-environmental-news-of-2025 | n/a | 346 | n/a | n/a | n/a | marked "redirect" but live (owner call) |
| sustainable-stationery-for-luxury-resorts-across-the-globe | ✓ | 118 | 0.0 | 133 | — | needs work |
| the-truth-about-sustainable-products-what-s-real-vs-greenwashing | ✓ | 302 | 1.0 | 139 | ✓ | close (merge candidate) |
| understanding-sustainable-labels-materials-and-marketing-claims-as-a-consumer | ✓ | 287 | 0.0 | 125 | ✓ | close (merge candidate) |
| what-are-sustainable-gifts-why-they-matter-more-than-ever | ✓ | 736 | 0.3 | 129 | — | close |
| what-indias-2026-plastic-rules-mean-for-corporate-gifting | ✓ | 748 | 3.5 | 145 | — | close (title fixed this run) |
| zero-waste-birthday-gifts | ✓ | 35 | 0.0 | 140 | stock | close (expand for Children's Day) |

All 13 posts carry Article + BreadcrumbList + FAQPage schema, with an author Person linked by sameAs.

## Redirect coverage (45/45 products · 12/12 guides · 13/13 pages · 0 chains · 0 dead targets)
Spot-checked on the live origin: old Wix product, post, /blog, /learn/, /gifting/return-gifts/, /gifting/bulk-and-custom/, /shipping-returns and /terms-conditions URLs all return a single 301 to the right page. Retired products serve a "no longer available" page with noindex and are not in the sitemap. The growth/ and audits folders are not reachable on the site (404).

## Proposed edits waiting for your OK (exact before → after)
Reply with the numbers you approve. Items marked [fill in] need a fact from you first.

1. **Homepage hero (data fix).** `src/data/site.json`, inside `"shipping"`, add `"dispatchDays": "2 to 3 working days"` and `"policySource": "/shipping-and-returns/"`.
   Before (on the page): "Dispatched in" [blank] · "Shipping & returns" (dead link) → After: "Dispatched in 2 to 3 working days" · "Shipping & returns" linking to /shipping-and-returns/.
2. **Returns, pick one version.**
   Option A (Terms follows Shipping & Returns). In `pages/terms.md` section 5, before: "Returns or replacements are accepted only for damaged, defective, or incorrect products, subject to verification. Requests must be raised within 48 hours of delivery with clear images/videos. Refunds, if approved, will be processed to the original payment method within a reasonable timeframe." → After: "Sold products are not eligible for refund or exchange, as set out on our Shipping & Returns page. If a product arrives defective, contact customer support and send the item to the address we provide. If an item is missing from your package, send us a photo of the package within 12 hours of delivery."
   Option B (Shipping & Returns and FAQ follow Terms). S&R bullets, before: "We do not offer a refund or exchange on the sold products. / Our Products are not eligible for a refund. / In case of defect, buyer can contact customer support and send the item to the provided address." → After: "We don't accept change-of-mind returns. If a product arrives damaged, defective or incorrect, tell us within 48 hours of delivery with clear photos or a video; once we've verified it, we'll replace it or refund you to the original payment method." FAQ answer, before: "Sold products are not eligible for refund or exchange. If an item arrives defective, contact us and we'll take it from there, full details on Shipping & Returns." → After: "We don't accept change-of-mind returns. If an item arrives damaged, defective or incorrect, message us within 48 hours of delivery with photos or a video and, once verified, we'll replace it or refund you. Full details are on Shipping & Returns." (Also choose one window for missing items: 12 or 48 hours.)
3. **Stock vs made to order, pick one.**
   Option A (most items are kept in small stock). S&R, before: "every product is made to order, in small batches, by our Pune-based team" and "Because each order is made specifically once it's placed, rather than picked off a shelf, we're not able to offer refunds or exchanges on it." → After: "every product is made in small batches by our Pune-based team" and "Because everything is handmade in small batches, we're not able to offer refunds or exchanges."
   Option B (everything is made to order). 38 product pages, before: "It ships from stock, with dispatch usually within 3 working days." → After: "It's made in small batches in Pune and usually dispatched within 2 to 3 working days."
4. **Plastic-free FAQ template (40 products).** Before: "Yes, the product and its packaging are designed to be plastic-free, in keeping with how we make everything at Eco Happy." → After, per product: "Yes. It's made from [materials] and ships in [packaging], with no plastic in either." Where a part is plastic (for example toothbrush bristles or a pen refill): "Mostly. The [handle/body] is [bamboo/recycled newspaper] and the packaging is [paper], but the [bristles/ink refill] are [material]." [fill in materials per product]
5. **Homepage and About plastic claims.** `index.astro:86` before: "Write with it, plant it, watch it grow, no plastic, ever." → After: "Write with it, plant it, watch it grow." `index.astro:51` before: "Every product and its packaging are plastic-free, start to finish." → After: "Our seed pencils, seed paper and hampers are packed in paper and cloth, not plastic." (This matches the site's own plastic-rules post.) About card "Plastic-free, start to finish" / "Every product and its packaging skips plastic entirely." → "Packed in paper and cloth" / "Seed pencils, seed paper, plantable rakhis and kites, upcycled diaries and bags, packed in paper and cloth rather than plastic." (Keep the absolute versions only if every component of every product is confirmed plastic-free.)
6. **Seed rakhis ×5.** Before: "100% biodegradable and environment friendly." → After: delete the line, or "Thread: [material]. The seed-paper centre can be planted after Raksha Bandhan." [fill in thread material]
7. **Seed balls.** Before: "- Eco-Friendly: 100% natural materials, no plastic, no chemicals." → After: "- Made from: [ingredients, e.g. clay and compost] with native seeds; no plastic in the ball or its packaging." [fill in]
8. **Seed paper.** Before: "A great solution to regular paper. Saves trees and grow your own, post consumption of Seed paper." → After: "Once you've used it, plant it and grow Tulsi or Marigold." Also fix "TULSI SEED EMBEDED PAPER" to "TULSI SEED EMBEDDED PAPER".
9. **Seed pens ×2.** Before: "- Zero Waste: Fully plastic-free body helping you reduce your daily carbon footprint." → After: "- Body: rolled from recycled newspaper; ink refill: [material]." Delete "Switch to sustainable stationery today and reduce your carbon footprint" (both pens) and "Save on packaging and help help save the environment in return!!" (100-pack). [fill in refill material]
10. **Sunshine Hamper.** Before: "100% Sustainable Seed Paper" (spec, key features and 2 body lines) → After: "Seed paper with [seed] seeds". [fill in]
11. **Furbaby box / Desk Calendar 2026 packaging.** Before: "- Zero-Waste Ethos: Fully plastic-free packaging that ensures your gift doesn't harm the planet." / "- Zero Waste: Fully biodegradable and plastic-free packaging." → After: "- Packaging: [material], no plastic." [fill in]
12. **Orphan FAQ text in 5 descriptions** (cutlery-kit, diy-animal-keychain-kit, foldable-cloth-bag, recycled-paper-notebook-set-of-2, upcycled-bedsheet). Before: "Yes, the product and its packaging are designed to be plastic-free, in keeping with how we make everything at Eco Happy. Yes, message us on WhatsApp for bulk pricing and lead times." → After: delete the paragraph.
13. **Terms.** Before (line 83): "please contact us via the details provided on [www.happypencils.in](/) ." → After: "please contact us through our [Contact page](/contact/)." Before (line 63): "Users gree not to misuse" → After: "Users agree not to misuse".
14. **Contact page body.** Before: the raw "[ hi@ecohappy.in ](mailto: ...)" lines, the three icon images and "If you have questions or special inquiries, you're welcome to contact me or fill out this form". After: "## Where is Eco Happy? / Eco Happy (Araatrika), Gurudatta Niwas, 95/791, Lane next to Ambedkar School, Gajanan Maharaj Chowk, Laxmi Nagar, Parvati Paytha, Pune, Maharashtra 411009, India. / ## How do I reach Eco Happy? / WhatsApp is the fastest way: [message us on WhatsApp](https://wa.me/919422062333). You can also use the enquiry form below, or [read our Google reviews](https://g.page/r/CXWlZa1tKwciEB0/review)." Photo alt text [fill in: what do photos 5, 3_edited and 4_edited show?]. Add the email back once its mailbox works.
15. **New and longer FAQ answers (facts already on the site).** Add "Can I get a GST invoice?" with "Yes. Eco Happy is GST-registered (GSTIN 27BSBPK1519C1Z8), and a GST invoice is available on request. Ask for it when you place your order, or message us on WhatsApp." "How do I pay?", before: "Checkout is handled through Razorpay, supporting cards, UPI and net banking." → After (49 words): "Checkout on ecohappy.in is handled by Razorpay, so you can pay by card, UPI or net banking. Your order is confirmed once the payment goes through. For bulk or corporate orders, message us on WhatsApp first and we'll quote before you pay; a GST invoice is available on request." "How do I reach a real person?", before: "WhatsApp is the fastest way: message us, or email hi@ecohappy.in." → After: "WhatsApp is the fastest way to reach us: message us with your order or product name. You can also send an enquiry through the form on our Contact, Customisation or Corporate Gifting page, and we'll get back to you." (This drops the email until it works.)
16. **Zero-waste birthday post FAQ.** Before: "Yes, see our Return Gifts page for bulk, budget-friendly options for kids' or adult birthday parties." → After: "Yes, see our Seasonal & Informal Gifting page for bulk, budget-friendly options for kids' or adult birthday parties."
17. **WebSite schema on home (mechanical, no new facts):** `{"@context":"https://schema.org","@type":"WebSite","@id":"https://ecohappy.in/#website","url":"https://ecohappy.in/","name":"Eco Happy","alternateName":["Happy Pencils","Eco Happy by Araatrika"],"inLanguage":"en-IN","publisher":{"@id":"https://ecohappy.in/#organization"}}`
18. **Sitemap:** in `astro.config.mjs`, before: `filter: (page) => !retiredPaths.some((p) => page.endsWith(p))` → After: `filter: (page) => !retiredPaths.some((p) => page.endsWith(p)) && !page.endsWith('/thank-you/')`
19. **SKU for recycled-paper-notebook-set-of-2:** '100' → [fill in real SKU].

## Content-queue additions (written to growth/content-queue.md)
- Diwali (8 Nov) is **overdue** (publish-by was 27 Sep): a Diwali 2026 employee/client gifting guide with budget bands from real prices, order-by dates worked out from the policy, minimum order, logo options and GST invoice, plus an FAQ block on /gifting/corporate/. Target 3 Oct; needs the owner facts in Escalation 5.
- Children's Day (14 Nov), publish by 3 Oct: expand the 35-word zero-waste-birthday post into a kids' return-gift and Children's Day guide.
- Christmas (25 Dec), publish by 13 Nov: refresh the 2025 Christmas post.
- Owner decision: 2027 editions of the Desk Calendar, Sunshine Planner, Checkerboard Planner and Sunshine Hamper? (The 2026 editions are still listed In Stock.)
- Wedding return gifts guide (target 31 Oct); a "Do seed pencils actually grow?" long-form answer backed by Eco Happy's own germination trial; new FAQ questions once facts exist; outreach drafts for the corporate-gifting and Diwali lists (below).

## Weekly competitor scan (catch-up: Sunday 27 Sep's run didn't happen)
10 buyer queries checked (web search results are US-based, so treat positions as directional):
- "plantable seed pencils India": IndiaMART, Bombay Greens, Tikitoro, Seed Paper India, Newgenn, Sow and Grow, seedballs.in, For Earth's Sake. **Why they rank:** big catalogues and category pages built around the exact phrase.
- "sustainable corporate gifts India": Sirohi, Bombay Greens, Cocoatrait, Chococraft, House of September, Dwij ("11 Best Sustainable Corporate Gifting Brands in India"), Clan Earth, Packmate. **Why:** dedicated corporate collections plus long blog guides. The Dwij list is an outreach target.
- "eco friendly Diwali gifts for employees 2026": tapwell.in, thegoodroad.in, luxeartisanship, ninetofive.in, corporategiftstkc, loopify.world. **Why:** every one is a year-stamped "2026" list. Eco Happy has no Diwali 2026 page.
- "eco friendly return gifts India": Shumee, Sirohi, Chococraft, Wedtree, Athulyaa, seedballs.in ("Top 10 Birthday Return Gifts for Kids"), Scrapshala.
- "sustainable wedding return gifts": Chococraft (4 posts), WeddingWire India, Giftex, Aegle Sriphal.
- "plantable pencils bulk order with logo": Printstop, Suspire, IndiaMART, ideagifts, Sow and Grow.
- "do seed pencils actually grow": seedballs.in (2 results), Sheedo Studio, Plan A Plant, kids-activity blogs. Brand how-to posts win this query, and measured germination data would beat them.
- "eco friendly gifts Pune newspaper pencils": **happypencils.in appears (#9)**, alongside IndiaMART Pune, Pune Handmade Papers and seedballs.in. The old Wix domain still carries this query, so keep it live and redirected after cutover. A UK shop lists "Eco Friendly Happy Pencils - 2B - Pack of 5" (theplasticfreeshop.co.uk; couldn't be opened). If it's your stock, ask them to link to ecohappy.in.
- "seed paper India A4": Etsy, bluecatpaper, Devraaj, Seed Paper India.
- "Children's Day eco gifts for kids": The Better India (editorial list, a PR target), Bombay Greens, Sow and Grow, seedballs.in.

## Changes since the last report (23 Sep; no reports were saved 24-27 Sep)
- **New:** the domain went on registry hold (27 Sep), so the site is offline at ecohappy.in (Critical). The email problem is now worse.
- **Fixed since 23 Sep and live on the origin (e61cead, 23 Sep):** the 2 dead redirects (both Highs), FAQPage schema on /faq/, the "FREE SHIPPING PAN INDIA" and "7-10 days" contradictions, shippingDetails and MerchantReturnPolicy on every product, retired products noindexed and out of the sitemap, the /blog and /post redirect chains, 7 meta lengths, 5 new FAQ answers, and the Happy Pencils name removed from Terms. Also live: c701a77 (24 Sep, Razorpay checkout hardening).
- **Fixed this run (105cc56, waiting for a push):** llms.txt, 2 over-long titles, 1 old-domain link.
- **Newly found (all older than 23 Sep, missed then):** the returns-window contradiction in Terms; "made to order" vs "ships from stock"; the plastic-free template and other absolute green claims (the script's green-claim check doesn't recognise "plastic-free", "biodegradable" or "saves trees", which is worth extending); the homepage "Dispatched in" blank and dead link (since 19 Sep); orphan FAQ text in 5 products (since 18 Sep); no privacy policy; the Terms old-domain line.
- **Question bank:** was empty, now 30 questions mapped (15 answered).
- **Script totals:** 291 on 23 Sep (High 2, Medium 113, Low 169, Info 7) → 290 at the start of today's run (High 2, Medium 116, Low 165, Info 7) → 267 after this run (High 2, Medium 93, Low 165, Info 7). The 23 Sep Highs were the dead redirects (fixed). Today's 2 Highs are the real live-domain failures. This run's fixes removed 23 Mediums: 21 false alarms dropped by the script fix and the 2 titles.

## What's already strong
The deploy pipeline works: the Netlify origin matches the repo exactly. Every page has valid JSON-LD. Organization + LocalBusiness with the canonical address and sameAs is on all 76 pages. All 42 live products carry complete Product schema with prices matching what's on the page, shipping details and a return policy. /faq/ has FAQPage schema that matches the visible text word for word (apostrophe style aside). All 13 posts carry Article + Breadcrumb + FAQ schema with author sameAs. robots.txt is open to every AI crawler, and every crawler user agent gets 200 at the origin. There are no raw phone digits in page text, and all WhatsApp links use the same number. The redirect map sends every old Wix URL to a live page in one hop (script check), and the spot-checked URLs 301 correctly on the live origin. The shipping, delivery, international, payment, bulk-minimum and seed questions are answered plainly, in two sentences, under question headings.

## Next-action recommendation
1. **Owner, today:** lift the serverHold through Spaceship/NIXI (Escalation 1), then set up the hi@ecohappy.in mailbox and MX. Nothing else matters for visibility while the domain doesn't resolve. (3F/3G/3E)
2. **Owner, this week:** answer the facts in Escalation 5 and pick options for proposals 2, 3 and 4-11 (returns, stock vs made to order, materials). Claude then applies every approved edit in one batched commit, and you push once. (2A-2C / 3A-3E)
3. **Claude + owner, by 3 Oct:** Diwali 2026 corporate/employee gifting guide and an FAQ block on /gifting/corporate/ (needs the last order date, the 500+ unit lead time and price bands). Then the Children's Day guide. (3A / 2G)

Audit complete. Reply with which report-only items to fix.
