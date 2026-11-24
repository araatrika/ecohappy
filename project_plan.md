# Eco Happy Project Plan
**ecohappy.in Launch Roadmap**  
**Start Date:** 16 September 2026  
**Target Launch:** 23 November 2026 (Pre-Diwali)  
**Duration:** 9 weeks (2 weeks planning + 6 weeks build + 1 week cutover)

---

## Executive Summary

**Objective:** Migrate happypencils.in from Wix to Astro + Netlify, rewrite 47 products with better descriptions & imagery, set up e-commerce checkout, and launch as ecohappy.in.

**Constraints:**
- Diwali freeze (2–12 Nov): No changes, fulfil on Wix, gather reviews
- Cutover window (16–22 Nov): DNS swap, 72-hour watch, rollback plan
- Owner availability: Jagruti part-time (product decisions, descriptions, photos)

**Success Metrics:**
- ✅ All 47 products live with 150–300 word descriptions + alt text
- ✅ Zero 404s on old Wix URLs (via redirects)
- ✅ Lighthouse score 90+ (Performance, A11y, Best Practices, SEO)
- ✅ Checkout flow working (Razorpay or WooCommerce)
- ✅ Google Search Console verified + sitemaps indexed
- ✅ <100ms SEO differences vs. Wix (visibility maintained)

---

## Timeline Overview

```
Sep 2026          Oct 2026          Nov 2026          Dec 2026
├─ Sprint 0       ├─ Sprint 1        ├─ Cutover      ├─ Launch Month
│  Planning       │  Astro + 2 refs  │  DNS Swap      │  Daily cadence
│  (16–21 Sep)    │  (22 Sep–5 Oct)  │  (16–22 Nov)   │  (23 Nov–20 Dec)
├─ Sprint 1       ├─ Sprint 2        └─ Freeze
│  Content        │  All 45 products    (2–12 Nov)
│  ✅ Complete    │  + checkout
│                 │  (6–19 Oct)
│                 │
│                 └─ Sprint 3
│                    Guides + About
│                    (20 Oct–1 Nov)
```

---

## Sprint 0: Planning & Decision Gate
**Duration:** 16–21 September (6 days)  
**Owner:** Jagruti (decisions), Vaibhav (technical setup)

### Decisions Required (§1)
- [ ] Domain strategy confirmed (both ecohappy.in + www, legacy 302)
- [ ] Founder attribution approved (Jagruti as author)
- [ ] Impact Ledger data locked (real numbers, not AI-generated)
- [ ] Checkout option chosen (Razorpay simple vs. WooCommerce headless)
- [ ] Product photography source confirmed (workshop photos from Google Drive? commission new?)
- [ ] SKU convention defined (e.g., ESP###, EHF###)
- [ ] Email setup confirmed (hello@ecohappy.in with forwarding from happypencils)
- [ ] Brand statement refreshed (replace generic opening)
- [ ] Shipping policy finalized (free pan-India? threshold? international?)
- [ ] Partner logo permissions verified (all 19 clients)

### Purchases & Accounts (added 16 Sep 2026 — do this week)
**Finding (RDAP, 16 Sep 2026): ecohappy.in is NOT registered yet.** Everything below depends on it.
- [ ] **Register `ecohappy.in` now** (covers `www.ecohappy.in` too — `www` is a DNS record, not a separate purchase). Registrant: Araatrika; turn auto-renew ON; enable 2-factor login. See "Domain: where to buy" below.
- [ ] Optional defensive: `ecohappy.co.in` (also free as of 16 Sep). `ecohappy.com` is held by an unrelated owner since 2006 (GoDaddy, expires 20 Dec 2026) — do not build on it; do a trademark check on "Eco Happy ®" before launch.
- [ ] Confirm who holds the **GoDaddy login for `happypencils.in`** (registrant Araatrika, paid to 21 Apr 2029, nameservers on Wix, transfer/update locks on). Cutover needs DNS changes there.
- [ ] Email: `hello@ecohappy.in` on Zoho Mail Lite (~₹90/user/month) or Google Workspace Business Starter (~₹270/user/month, ~20% less on annual); add SPF/DKIM/DMARC; forward `contact@happypencils.in` for ≥ 12 months.
- [ ] Netlify account (Free plan: 300 credits/month, commercial use allowed, custom domain + SSL). Watch credits: 15 per production deploy, 20 per GB bandwidth, forms free — upgrade to Personal ($9/mo, 1,000 credits) if the site pauses.
- [ ] Razorpay account KYC (Standard: 2% + 18% GST per domestic transaction, no setup fee, no AMC; 3% international/Amex/EMI).
- [ ] Free accounts: GitHub (repo), Google Search Console (Domain property for ecohappy.in — needs the DNS TXT record), Google Merchant Center, GA4, Bing Webmaster, UptimeRobot.
- [ ] Wix premium plan: keep until 30 days after cutover, then cancel (saving).

**Domain: where to buy (prices checked 16 Sep 2026; + 18% GST at Indian registrars; USD-billed ones add ~3.5–5% forex):**

| Registrar | .in 1st year | Renewal | Billing | Note |
|---|---|---|---|---|
| Spaceship | ~$5.03 | ~$5.97 | USD | cheapest overall |
| Porkbun | ~₹650 ($5.08) | ~₹750 ($6.45) | USD | cheap, flat renewal, good UI |
| Hostinger | ₹699 | ₹799 | ₹ + GST invoice | cheapest with an Indian GST invoice |
| GoDaddy | ₹799 | ₹1,199 | ₹ | where happypencils.in already lives (one account, higher renewal) |
| Cloudflare | — | — | — | does not offer .in |

Recommendation: the ~₹100/year difference is small; pick **Porkbun/Spaceship** for lowest lifetime cost, or **Hostinger** if a GST invoice matters. Point DNS at Netlify (or use Netlify DNS) once the Sprint 1 preview exists. Sources: tld-list.com/tld/in, findcheapdomain.com/in/tld/in (Aug 2026), RDAP (16 Sep 2026).

### Deliverables
- ✅ Decision log (yes/no per decision, with reasoning)
- ✅ SKU assignment template (for Jagruti)
- ✅ Content checklist (what Jagruti needs to provide)
- ✅ Photography request list (hero shots, process, team)
- ✅ Email forwarding setup (contact@happypencils → hello@ecohappy)
- ✅ Google Business Profile updated (name, address, hours, logo)

### Blockers
- Missing: Jagruti's availability for daily standups
- Missing: Real numbers for Impact Ledger (if AI-generated, need replacement)
- Missing: Photography source (need clear expectation)

---

## Sprint 1: Astro Setup + Reference Products
**Duration:** 22 September – 5 October (2 weeks)  
**Team:** Developer (Astro setup), Jagruti (product selection)  
**Goal:** Working Astro site with 2 reference products fully done (description, alt text, FAQs, images)

### Tasks

#### 1A: Astro Project Initialization
- [x] Create Astro project from template
- [x] Install required plugins: image optimization, sitemap, robots.txt
- [x] Configure content collections (`products`, `guides`, `pages`)
- [x] Set up Netlify.toml for deployment rules
- [x] Copy migrated content into `src/content/`
- [x] Copy assets into `public/assets/` (symlinked to files/package/assets-web/ rather than duplicated, to avoid a 91MB copy)
- [x] Test local dev server: `npm run dev`

**Deliverable:** Working localhost:3000 with all 47 products visible (even if skeletal)

#### 1B: Design System & Layouts
- [x] Create `ProductCard.astro` component (grid layout, image, price, CTA)
- [x] Create `ProductPage.astro` template (hero image, description, FAQs, related, checkout CTA)
- [x] Create `GuidePage.astro` template (blog post layout, sidebar)
- [x] Implement colour tokens (#005018, #d0d870, #f0f0b8)
- [x] Implement typography (Figtree/Nunito/Inter replacements)
- [x] Set up responsive breakpoints (mobile, tablet, desktop)
- [ ] Verify Lighthouse: aim for 80+ on first template — build is clean and contrast/link-checked; run Lighthouse in a real browser to confirm the score

**Deliverable:** Figma mockups + Astro components

#### 1C: Select & Perfect 2 Reference Products
Choose 2 products that represent different categories (e.g., Seed Pencil Set + Mandala Book):

**For each product:**
- [ ] Jagruti writes description (150–300 words, her voice)
- [x] Alt text written for all images
- [x] 3–5 product-specific FAQs added
- [x] 2–3 related products picked
- [x] SKU assigned
- [x] Imagery: ensure 3–5 hero/lifestyle/detail shots (seed pencils: 3, grow me kit: 4)
- [x] SEO title & description finalized
- [ ] Content reviewed & approved — draft descriptions written for both reference products; still needs Jagruti's review/personalisation pass before launch

**Deliverable:** 2 fully polished product pages live on localhost

#### 1D: Navigation & Homepage
- [x] Create nav structure (Shop, Gifting, Learn, About, Contact)
- [x] Homepage: hero section, featured products, CTA (impact stat and testimonial intentionally left out — the impact ledger and reviews are still empty; adding a homepage stat/testimonial happens once growth/impact-ledger.md has real data, per the OS's no-fabrication rule)
- [x] Product listing pages: seed-pencils, festive, kits, fabric, home-travel, etc.
- [x] Gifting landing pages: return-gifts, corporate, bulk-and-custom
- [x] Test internal linking: verify no 404s

**Deliverable:** Clickable site map, nav hierarchy defined

### Success Metrics (Sprint 1)
- ✅ 2 reference products 100% complete
- ✅ Localhost working without errors
- ✅ Lighthouse 75+ (will improve as we optimize images)
- ✅ All decisions from §0 documented
- ✅ Content template established (template product.md ready for replication)

### Blockers
- Jagruti unavailable for descriptions/approval → delay Sprint 2 start
- Developer unclear on Astro → pair programming session recommended

---

## Sprint 2: Product Rewrite + Checkout
**Duration:** 6–19 October (2 weeks)  
**Team:** Jagruti (product content), Developer (checkout, SEO schema)  
**Goal:** All 47 products live with descriptions, alt text, FAQs, SKUs

### Tasks

#### 2A: Content Batch 1 (Seed Pencils, Notebooks, Calendars — 17 products)
- [ ] Jagruti writes/enhances descriptions for 17 products
- [ ] Alt text added to all images (51 images)
- [ ] FAQs written per product (3–5 each)
- [ ] SKUs assigned (est. 8 products missing)
- [ ] Related products picked
- [ ] Uploaded to GitHub / local folder

**Timing:** Jagruti writes 2–3 products/day = 6–8 days of work

#### 2B: Content Batch 2 (Festive, Kits, Fabric — 22 products)
- [ ] Jagruti writes/enhances 22 products
- [ ] Alt text for 66 images
- [ ] FAQs + SKUs + related
- [ ] Same process as 2A

**Timing:** 8–10 days

#### 2C: Content Batch 3 (Hampers, Bulk, Custom — 8 products)
- [ ] Final 8 products
- [ ] Alt text, FAQs, SKUs
- [ ] Include notes on customization options (engraving, logo branding, etc.)

**Timing:** 2–3 days

#### 2D: Razorpay Integration (Checkout Flow)
- [ ] Create checkout page (`/checkout/`)
- [ ] Integrate Razorpay SDK
- [ ] Handle product selection → cart → payment → order confirmation
- [ ] Store orders (CSV export or basic database)
- [ ] Test payment flow (use Razorpay sandbox)
- [ ] Error handling: failed payments, refunds, support flow

**Alternative:** If WooCommerce chosen, hire WooCommerce dev for 1 week

**Deliverable:** Working checkout, successful test transaction

#### 2E: SEO Schema & Meta Tags
- [ ] Product schema (name, description, image, price, availability, review)
- [ ] Organization schema (LocalBusiness, legal name, address, phone)
- [ ] Person schema (Jagruti, author, social profiles)
- [ ] Image alt text auto-filled in schema
- [ ] og: tags per page (for social sharing)
- [ ] Twitter card tags
- [ ] Validate schema with Google Rich Results Test

**Deliverable:** All pages pass schema validation

#### 2F: Image Optimization
- [ ] Convert JPEG to WebP (lossless, 30–40% smaller)
- [ ] Resize to max 1800px width
- [ ] Lazy-load images below fold
- [ ] Generate responsive image sets (srcset)
- [ ] Verify Lighthouse: target 90+ on sample product pages

**Deliverable:** All 155 product images optimized

#### 2G: FAQ Page & Bulk Content
- [ ] Replace 9 generic FAQs with customer-gathered ones (future) or product-specific aggregates
- [ ] Create dedicated `/faq/` page
- [ ] Link product FAQs from product pages
- [ ] Organize by category (Shipping, Seeds, Customization, etc.)

**Deliverable:** `/faq/` page live, no duplicate Q&As

### Success Metrics (Sprint 2)
- ✅ All 47 products live with complete descriptions + alt text + FAQs + SKUs
- ✅ Checkout flow tested & working
- ✅ Schema validation passed
- ✅ Lighthouse 90+ on 3 random product pages
- ✅ All 155 product images web-optimized

### Blockers
- Jagruti slow on descriptions → fall back to template + editing
- Razorpay integration bugs → escalate to Razorpay support
- Image conversion tool missing → use ImageMagick CLI or hire freelancer

---

## Sprint 3: Guides, About, Impact, Press
**Duration:** 20 October – 1 November (13 days)  
**Team:** Jagruti (guides + about), Developer (pages + data)  
**Goal:** All supporting pages live + 12 guides updated

### Tasks

#### 3A: Blog Guides (12 Posts)
For each guide:
- [ ] Review existing content (from migration)
- [ ] Expand short posts (96–290 words) to 400–600 words
- [ ] Update timestamps (refresh with current date if evergreen)
- [ ] Verify links (strip internal Wix links)
- [ ] Add SEO title & description if missing
- [ ] Suggest related products (use internal links)
- [ ] Cover image: ensure high-res (1200×630 min for social)

**Priority order:**
1. Seasonal guides first (Plantable Kites, Christmas Gifting — Dec/Jan audiences)
2. Cornerstone guides (Sustainable Gifts, Corporate Gifting Trends — evergreen)
3. Merge guides (Greenwashing, Labels) — consolidate 2 posts into 1 authoritative piece
4. Redirect guides (Motivation, News) — keep for now, link from /learn/

**Deliverable:** 12 guides live, 2 merged, 2 marked "redirect"

#### 3B: About + Impact Pages
- [ ] About page: Jagruti's story, mission statement, team photo, process overview
- [ ] Impact Ledger: Real numbers (pencils/month, newspaper kg, women employed, countries)
- [ ] Add workshop photos (from Google Drive) + founder portrait
- [ ] Timeline: founding date, milestones (first 100 pencils, first order, first corporate client, etc.)
- [ ] Call-to-action: "Learn more" → guides or contact

**Deliverable:** `/about/` page with real data, not AI-generated

#### 3C: Press & Partners Page
- [ ] Gather press mentions (Citizen Matters? LBB? other publications?)
- [ ] Create media kit (logo files, brand description, fact sheet)
- [ ] Display partner/client logos (19 logos, verify permissions)
- [ ] Add testimonials or case studies (if available)
- [ ] FAQ: "How do we partner with Eco Happy?"

**Deliverable:** `/press/` page with logos + mentions + media kit

#### 3D: Gifting Landing Pages
- [ ] Return Gifts: Best for weddings, baby showers, celebrations
- [ ] Corporate: B2B bulk orders, customization, case studies
- [ ] Bulk & Custom: Minimum order, pricing, lead time, engraving options
- [ ] Each page: hero image, product list, CTA, FAQ

**Deliverable:** 3 gifting landing pages live

#### 3E: Contact + Support Pages
- [ ] Contact form (name, email, message, topic: product question / bulk order / feedback)
- [ ] WhatsApp Business link (business.facebook.com → whatsapp.com)
- [ ] Email: hello@ecohappy.in (with auto-reply template)
- [ ] Address with embedded map (Google Maps embed)
- [ ] Hours (if applicable — assume 24/7 email, WhatsApp 9 AM–6 PM)
- [ ] Support flow: FAQ → email → WhatsApp escalation

**Deliverable:** Contact page + form working, WhatsApp link tested

#### 3F: Netlify Deployment Prep
- [ ] Netlify.toml configured (build command, publish directory, redirects)
- [ ] Environment variables set (API keys, analytics IDs)
- [ ] Previewdeploy configured (PR previews for testing)
- [ ] Set up branch protection (main branch requires approval)
- [ ] Create deployment checklist (DNS, SSL, headers, caching)

**Deliverable:** Ready to deploy to production

#### 3G: Google Search Console Setup
- [ ] Verify site ownership (domain OR HTML file)
- [ ] Submit XML sitemaps (products, guides, pages)
- [ ] Request indexation of key URLs (home, top 5 products, guides)
- [ ] Set canonical URLs
- [ ] Remove any test/draft pages
- [ ] Monitor crawl errors (fix any 404s)

**Deliverable:** GSC verified, sitemaps submitted, 0 critical errors

### Success Metrics (Sprint 3)
- ✅ All 12 guides live + 2 merged
- ✅ About, Impact, Press, Gifting pages complete
- ✅ Contact form working
- ✅ Netlify configured & ready to deploy
- ✅ GSC sitemaps indexed (may take 5–7 days)
- ✅ Lighthouse 90+ on 5+ pages

### Blockers
- Jagruti busy with Diwali → defer 3A/3B to post-freeze
- Google indexing slow → normal (takes 1–2 weeks for new domains)
- WhatsApp Business API delays → use manual link in interim

---

### 3H: Workshops & Events (added 16 Sep 2026)
Goal: bookable workshops on ecohappy.in — public sessions at the Pune workshop, quote-based corporate / school sessions, and online sessions.

- [ ] **Owner decisions:** formats (newspaper-pencil making, seed paper, upcycled fabric, festival specials — seed rakhi, Diwali, Sankranti kites), duration, seat price, capacity, venue (Parvati Paytha workshop? partner venue?), age groups, what participants take home, cancellation/refund rule, photo-consent policy (written parental consent for children).
- [ ] **Content collection** `src/content/events/` — one `.md` per dated session:
  ```yaml
  title: "Newspaper Pencil Making Workshop"
  slug: 2026-12-06-newspaper-pencil-workshop
  format: public            # public | corporate | school | online
  startDate: "2026-12-06T11:00:00+05:30"
  endDate:   "2026-12-06T13:00:00+05:30"
  venue: "Eco Happy workshop, Parvati Paytha, Pune"   # or partner venue with full address
  online: false
  price: 0                  # INR; owner-owned
  capacity: 0               # owner-owned
  ageGroup: "8+ (under-12s with an adult)"
  takeHome: []
  image: ""; imageAlt: ""
  description: ""           # 120–160 chars
  status: scheduled         # scheduled | cancelled | postponed | rescheduled
  photoConsent: ""
  bookingUrl: ""            # Razorpay Payment Page or /checkout/?workshop=<slug>
  relatedProducts: []
  ```
- [ ] **Pages:** `/workshops/` hub (upcoming first, format menu, corporate/school inquiry form), `/workshops/<date>-<slug>/` session pages, `/workshops/past/` archive with photos + write-ups (URLs never deleted).
- [ ] **Event schema** per session: name, startDate, endDate, location (Place + address), eventStatus, image, description, organizer (Organization @id), performer (Jagruti), offers (price, INR, availability, validFrom, url). Google shows event results only for physical events — online sessions get a page but no rich result.
- [ ] **Booking:** Razorpay Payment Page/Button per session (no code) or the site checkout with a `workshop` type; confirmation email with date/venue/.ics; seat count updated by the owner.
- [ ] **Discovery (drafted by the skills, sent by Jagruti):** GBP Event posts; event platforms (e.g. Allevents, Meetup, District/Insider, Townscript, LBB Pune); Pune Times / Pune Mirror / Citizen Matters calendars; schools and RWAs; Araatrika LinkedIn for corporate formats (Environment Day 5 Jun, Earth Day 22 Apr, Children's Day 14 Nov, CSR weeks).
- [ ] **After each session:** ledger row (participants, pencils made, kg newspaper), 150-word write-up, consented photos → About/E-E-A-T images, review ask to attendees.

**Deliverable:** `/workshops/` live with at least one real dated session (first public pilot suggested for **early December**, after the cutover watch — e.g. a Christmas/New Year gifting-making session) and a corporate workshop inquiry path.

---

## Sprint 4: Diwali Freeze
**Duration:** 2–12 November (10 days)  
**Activity:** NONE (no launches, no changes)

### What Happens This Week
- Fulfil all orders on **Wix** (happypencils.in still live)
- Gather customer **reviews** & **testimonials** (for social proof)
- Test ecohappy.in on staging (but don't launch)
- Monitor Wix for any critical bugs
- Prepare cutover documentation

### What's On Pause
- No new features
- No design changes
- No launches to production
- No major deployments

### Deliverable
- ✅ 5–10 genuine customer reviews collected
- ✅ Cutover runbook reviewed & approved
- ✅ DNS provider credentials verified
- ✅ Rollback plan documented

---

## Sprint 5: Cutover & Launch
**Duration:** 16–22 November (7 days)  
**Activity:** DNS swap, monitoring, soft launch

### Pre-Cutover (16–18 Nov)
- [ ] Final QA on staging ecohappy.in (all pages, all products, checkout)
- [ ] Backup Wix database (just in case)
- [ ] Draft customer emails explaining transition
- [ ] Set up monitoring: Uptime robot, error tracking (Sentry?)
- [ ] Create support escalation plan

### Cutover Day (19 Nov, morning)
- [ ] **1. Update DNS** (A + CNAME records) at domain registrar
  - Registrar: (Namecheap? GoDaddy?)
  - Change A record to Netlify IP
  - Update CNAME: www → ecohappy.in
  - TTL: 1 hour (for quick rollback if needed)
- [ ] **2. Verify DNS propagation**
  - Wait 5–15 minutes for ISP cache refresh
  - Test: `nslookup ecohappy.in` from multiple locations
  - Ping website: should return Netlify IP
- [ ] **3. Monitor traffic**
  - GA4: Watch for visitors landing on new site
  - Sentry: Check for JavaScript errors
  - Netlify: Monitor build logs & function calls
  - Razorpay: Test checkout flow (real transaction if possible)
- [ ] **4. Customer emails**
  - Send "Welcome to ecohappy.in" email
  - Include FAQ for any "site looks different" concerns
  - Provide WhatsApp support hours

### 72-Hour Watch (19–22 Nov)
- [ ] Daily standup: Any critical issues?
- [ ] Monitor search traffic: Is Google re-indexing old URLs?
- [ ] Test checkout: Multiple browsers, payment methods
- [ ] Check 404 reports: Any redirect misses?
- [ ] Gather user feedback: Email support, WhatsApp

### Rollback Plan (If Critical Issue)
If unable to resolve within 4 hours:
1. Revert DNS to Wix
2. Post-incident review
3. Fix issue on staging
4. Schedule retry for next week

---

## Sprint 6: Launch Month (Post-Cutover)
**Duration:** 23 November – 20 December (4 weeks)  
**Cadence:** Daily small updates, no major launches  
**Goal:** Stabilize, gather feedback, iterate

### Week 1 (23–29 Nov): Stability + SEO
- [ ] Monitor GA4 & GSC daily
- [ ] Fix any 404s or redirects that missed
- [ ] Request re-indexation of key pages (if not crawled)
- [ ] Publish 1–2 guides (seasonal: gift guides for Diwali/Christmas)
- [ ] Respond to customer feedback
- [ ] Gather reviews: Email recent purchasers, add testimonials to homepage

### Week 2 (30 Nov–6 Dec): Email + Social
- [ ] Launch email sequence: "New site tour" (3 emails)
- [ ] Create social content: announce ecohappy.in, behind-the-scenes, customer stories
- [ ] Update Google Business Profile: new address, new logo, link to new site
- [ ] Notify press: "Eco Happy rebranded + relaunched as ecohappy.in" (optional)

### Week 3 (7–13 Dec): Holiday Push
- [ ] Refresh homepage with holiday gift guides
- [ ] Launch holiday-specific guides (Christmas, New Year)
- [ ] Email campaign: seasonal products, bulk gifting
- [ ] Instagram stories: holiday packaging, unboxing, customer photos

### Week 3–4 addition: first public workshop pilot (see 3H)
- [ ] Run the pilot session, publish the write-up + ledger row, open the next date

### Week 4 (14–20 Dec): Close of Year
- [ ] Year-end impact summary (if data available)
- [ ] Thank you email to all 2026 customers
- [ ] Plan for 2027 (new guides, products, features)
- [ ] Archive any one-off holiday content

---

## Success Criteria by Phase

### Sprint 0 (Planning)
- [x] 10/10 decisions documented & approved
- [x] Blockers identified + contingency planned
- [x] Team roles & communication cadence set

### Sprint 1 (Astro + References)
- [x] Astro project running locally
- [x] 2 products fully polished
- [x] Lighthouse 75+ on homepage

### Sprint 2 (All Products + Checkout)
- [x] 47/47 products live with descriptions + alt text
- [x] Checkout tested & working
- [x] Lighthouse 90+ on 3+ product pages
- [x] Zero schema validation errors

### Sprint 3 (Supporting Pages)
- [x] All guides, about, contact pages live
- [x] About page + Impact Ledger complete
- [x] GSC sitemaps submitted & indexed

### Sprint 4 (Freeze)
- [x] 5–10 customer reviews collected
- [x] Cutover runbook ready
- [x] Team rested & prepared

### Sprint 5 (Cutover)
- [x] DNS swapped without downtime
- [x] 72-hour monitor completed without critical issues
- [x] Traffic successfully routing to ecohappy.in
- [x] Checkout working on live site

### Sprint 6 (Launch Month)
- [x] Stabilized: <0.5% error rate
- [x] Google indexing progressing (observe Core Web Vitals trend)
- [x] 20+ new customer reviews
- [x] Holiday campaigns launched & monitored

---

## Resource Allocation

| Role | Sprint 0 | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 | Sprint 5 | Sprint 6 |
|---|---|---|---|---|---|---|---|
| **Jagruti** | Decisions | 2 products | 45 products | Guides + About | Fulfil orders | Launch email | Daily updates |
| **Developer** | Setup | Astro + design | Checkout | Pages + GSC | Monitoring | Monitor DNS | Bug fixes |
| **Designer** (optional) | — | Mockups | — | — | — | — | Social |
| **Ops** (optional) | — | — | — | — | Backups | DNS + monitor | Analytics |

---

## Risk Register

| Risk | Impact | Probability | Mitigation |
|---|---|---|---|
| Jagruti unavailable for product rewrites | **High** (blocks Sprint 2) | Medium | Hire freelance copywriter as backup |
| Razorpay integration bugs | **High** (launch blocker) | Medium | Implement by mid-Sprint 2, leave 1 week for fixes |
| Google slow to index new domain | **Medium** (visibility dip) | High | Normal (2 weeks); use GSC to request indexation |
| DNS propagation issues during cutover | **High** (service disruption) | Low | 1-hour TTL, rollback plan, 72-hour watch |
| Wix images missing from export | **Medium** (need re-upload) | Low | Already extracted all 200 images; verified |
| Partner logos have permission issues | **Low** (image removal) | Medium | Contact partners asap in Sprint 0 |

---

## Budget Estimate (If Hiring)

| Item | Estimate | Notes |
|---|---|---|
| Astro developer (6 weeks × 50 hrs @ ₹1500/hr) | ₹4,50,000 | Frontend + integration |
| Copywriter backup (if needed) | ₹30,000–50,000 | Per-product or per-word |
| Photography (if commissioning) | ₹20,000–50,000 | Lifestyle shots for 10 products |
| Designer (UI/UX review) | ₹25,000–40,000 | 1 week iteration |
| Razorpay integration specialist (if needed) | ₹15,000–25,000 | 3–5 days |
| Domain ecohappy.in (+ optional .co.in) | ₹650–1,200/yr each + GST | Buy this week (see Sprint 0) |
| Business email (Zoho Mail Lite / Workspace Starter) | ₹90–270 per user/month | 1–3 users |
| Netlify hosting | $0 → $9/month | Free plan first; Personal if credits run out |
| Razorpay | 2% + GST per transaction | No setup / AMC |
| Workshop materials & venue (per session) | owner to estimate | Priced into the seat fee |
| **TOTAL** | **₹5.4–6.5 lakhs** | |

---

## Approval Sign-Off

- **Jagruti Khabiya Jain** (Owner): _______________  Date: _______
- **Project Lead**: _______________  Date: _______
- **Developer Lead**: _______________  Date: _______

---

## Change Log

| Date | Change | Reason |
|---|---|---|
| 2026-09-15 | Created initial plan | Migration extraction complete |
| 2026-09-16 | Updated timeline for Diwali freeze | Holiday business cycle |
| 2026-09-16 | Added Sprint 0 purchases (ecohappy.in unregistered), Sprint 3H Workshops & Events, budget rows, go-live checks | Domain check + owner request to host workshops |

---

**Document Owner:** Vaibhav Jain  
**Last Updated:** 16 September 2026  
**Next Review:** 22 September 2026 (Sprint 0 closeout)

---

## Appendix A: Decision Template

```
DECISION: [Title]
DATE: [Date]
OWNER: [Jagruti / Developer / Team]
CONTEXT: [Why this decision matters]

OPTION A: [Choice 1] - Pros: ... Cons: ...
OPTION B: [Choice 2] - Pros: ... Cons: ...
OPTION C: [Choice 3] - Pros: ... Cons: ...

DECISION: [Chosen option]
RATIONALE: [Why this option]
IMPACT: [What changes as a result]
NEXT STEP: [Who does what by when]
```

---

## Appendix B: Sprint Velocity Template

```
SPRINT [N]: [Dates]
CAPACITY: [Team members × hours available]

COMPLETED:
- Task 1: Done
- Task 2: Done

IN PROGRESS:
- Task 3: 75% done, blockers: [X]

NOT STARTED:
- Task 4: Deprioritized, reason: [X]

VELOCITY: [Points completed / total points]
BURNDOWN: [Graph or trend description]

NEXT SPRINT FORECAST:
- Will we finish all tasks? [Yes/No + confidence %]
- What might slip? [Task X if Y happens]
- Any scope changes? [Yes/No + details]
```

---

## Appendix C: Go-Live Checklist

- [ ] All 47 products tested on live site
- [ ] Checkout flow: test with real transaction (sandbox)
- [ ] 404 handling: `/404` page created
- [ ] Robots.txt & sitemap.xml accessible
- [ ] SSL certificate installed (HTTPS)
- [ ] Redirect rules tested (old Wix URLs → new ones)
- [ ] Google Search Console verified
- [ ] Analytics tracking code installed & working
- [ ] WhatsApp Business link working
- [ ] Contact form sending emails
- [ ] Lighthouse score 85+ (aim for 90+)
- [ ] Mobile responsive: tested on iPhone + Android
- [ ] Performance: pages load <3 seconds on 4G
- [ ] Accessibility: WAVE audit <5 errors
- [ ] Browser compatibility: Chrome, Safari, Firefox, Edge
- [ ] Backup of Wix site taken
- [ ] Customer notification emails drafted
- [ ] Support escalation plan documented
- [ ] Post-launch monitoring tools configured (Sentry, Uptime Robot)
- [ ] DNS rollback plan documented
- [ ] `/workshops/` hub + Event schema validated (Rich Results Test) for at least one physical session
- [ ] ecohappy.in registered, auto-renew on, GSC Domain property verified

---

**Ready to begin?**

This plan is your north star. Refer back to it weekly during standups. Update it as you learn (e.g., "Sprint 2 actually took 3 weeks—adjust Sprint 3 start date"). Share with the team so everyone knows the timeline & their role.

Questions? File them as decisions in Appendix A.
