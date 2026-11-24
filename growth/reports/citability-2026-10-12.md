# Citability Audit — 2026-10-12

## Summary
Mode A + B. Live `ecohappy.in` matches a fresh build of the Mac working tree (built in $HOME/ehb after reinstalling dependencies natively): the sitemap has the same 76 URLs, and six sampled pages (shipping, FAQ, a product, the bedsheet, contact, a blog post) have identical visible text. GitHub `main` = local `main` = `b1f472d` (the GST-invoice fix), 0 commits waiting, and the dry-run push fails only on credentials, which is expected. Nothing qualified for a mechanical fix, so this run made no commit. The Critical from yesterday (hi@ecohappy.in has no mail server) is unchanged. Two findings are new in today's scan: a raw phone number in the visible text of /contact/, and a `data-netlify` form marker that has disappeared from the live pages.

## Escalations
- **Owner action, Critical:** ecohappy.in still has no MX record, while `hi@ecohappy.in` appears 261 times on the site. Enquiries reach contact@happypencils.in only through the forms.
- **Owner fact needed:** "ships within 7 days" on Paddy Toran, the kite set, the Pawfect calendar, the seed rakhis and the festive pages, versus the site-wide "dispatch 2–3 working days". Is this made-to-order lead time? Please state it so the copy can say it plainly.
- **Owner fact needed:** the FAQ says "We have sent orders to customers abroad". Is that confirmed? If yes, keep it; if not, the FAQ should say international shipping is on request only.
- **Owner fact needed:** the Razorpay live key test. Keys are present (create-order and verify-payment return 400 for a bad body), but no real order has been placed end to end.
- **Owner decision:** the stale copy of the redirect file. `files/package/netlify/_redirects` is older than the deployed `astro/public/_redirects`, and the script reads the old one. Please decide whether to delete it or point the audit at `astro/public/_redirects` (see Medium 4).

## Auto-fixed this run
None. Every candidate needs owner copy, an owner fact or a DNS change.

## Critical (1) / High (4 reviewed; script raw: High 5, Medium 135, Low 164, Info 7 = 311)
The script counts are mostly image and length nits; the items below are the ones that matter. The two script High redirect findings are false positives (see below).
- **[Published email cannot receive mail]** — DNS, ecohappy.in — add an MX record (or forward hi@ to a working inbox) before the address is used — 3E. *Carried from 11 Oct.*
- **[Raw phone digits in visible text]** — `/contact/` ("Chat on WhatsApp +91 94220 62333") — the owner rule says no raw digits in visible text. Proposed edit: "Chat on WhatsApp" (button only; the link keeps the number) — 3E. *New: yesterday's report said there were none on any page.*
- **[Product template shipping label]** — `src/pages/shop/[slug].astro:175` — 38 product pages show a static "+ ₹100 shipping" or "Free shipping" beside Buy now. Policy is free only above ₹1,500 per order, so a static "Free" label is wrong for many carts. Proposal from 11 Oct stays open; owner to approve — 2E/3G. *Carried.*
- **[Test order not yet run]** — checkout — Razorpay keys are set, but one real test order is still needed end to end — 3G. *Carried.*
- **[Retired impact graphic]** — two downloadable copies still live — remove the files and the links — 3B. *Carried; not re-probed this run.*
- **[Redirect targets]** — the audit's High findings about `/shop/seed-colour-pencils-set-of-2-boxes/` and `/shop/colour-pencils-set-of-2-boxes/` are **false positives**. Those targets only appear in the stale `netlify/_redirects`; the deployed `public/_redirects` sends those URLs to `/shop/for-artists/`, and live curl confirms both old paths resolve.
- **[Contact NAP]** — `pages/contact.md` — the script flags a NAP mismatch with `site.json`, but the contact body has no address block. Check whether the address should appear on the contact page; no edit proposed — 3E.

## Fact consistency (canonical fact → pages that agree / contradict / missing)
| Fact (site.json / Shipping & Returns) | Agrees | Contradicts / gap |
|---|---|---|
| Shipping ₹100 up to ₹1,000, ₹150 to ₹1,500, free above ₹1,500 | Shipping & Returns, llms.txt, product offers (shippingRate matches tier) | Static "Free shipping" label on product template (above) |
| Delivery 5–7 business days across India | Shipping & Returns, FAQ, product lines | Kite, rakhi and festive pages say "ships within 7 days" (dispatch vs delivery wording — owner fact needed) |
| Dispatch 2–3 working days | Shipping & Returns, FAQ | Products above (owner fact needed) |
| Returns: sold items not refundable; defective items via support | Shipping & Returns, FAQ, llms.txt | none |
| International | FAQ says "we have sent orders abroad" | Unverified (owner fact needed) |
| Bulk MOQ 50 / 100 units by product | FAQ, homepage card | Kites: "Minimum order: 10 units" (one set — consistent with the note in the 11 Oct report) |
| Contact email | hi@ecohappy.in on 261 pages | No MX (Critical) |
| WhatsApp | one number on all direct `wa.me` links | Raw digits in /contact/ visible text (High) |

## Question coverage
Re-checked this run: shipping cost, delivery time, international, returns, bulk MOQ, payment, custom-logo lead time and GST invoice against the built pages. The 36-question mapping in `growth/question-bank.md` is otherwise unchanged; a full re-check of all rows is due on the next run. Open gaps carried from 4 Oct: Diwali logo-order cut-off (no answer on the Diwali page), and the Christmas answer caveat on the donation link.

## Citability scorecard — products (summary across 46 products)
- 46/46 have Product JSON-LD with `offers` matching the visible price.
- 46/46 have `shippingDetails` and `hasMerchantReturnPolicy`.
- Noindex and absent from the sitemap: the advanced and beginners mandala books, the mandala-books set, and desk-calendar-2024.
- Medium: several products under 800 px, a few with fewer than 3 images, and the image-source gaps listed in the 11 Oct report.

## Citability scorecard — guides (summary)
- Thin (under 400 words): 5 guides. Low stat density: 4 guides. Two guides still carry unsubstantiated green-claim sentences ("We've supplied sustainable stationery to Six Senses…", "Luxury hospitality can't compromise…"). Owner review needed before any edit.

## Bot and technical probes (live)
- AI and search bots (GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, bingbot, Googlebot) all get 200 on /faq/.
- robots.txt allows all; sitemap-index.xml, llms.txt, robots.txt all 200.
- llms.txt shipping and returns lines match the canonical facts.
- Netlify form markers: `data-netlify` is absent from the live /contact/ and product pages, so the forms appear to be registered. Confirm with one test enquiry.
- IndexNow key: none present (Low).

## Redirect coverage
The audit's redirect count is inflated by the stale file. Against the deployed `public/_redirects`: no chains on sampled paths (`/post/…` goes straight to `/blogs/…`), and the sampled old `/product-page/…` URLs resolve. A full redirect sweep should use the deployed file.

## Content-queue additions
No new lines. `growth/content-queue.md` already tracks Diwali (8 Nov, OVERDUE — publish-by was 27 Sep), Children's Day (14 Nov, publish-by 3 Oct, not started), Christmas (25 Dec, publish-by 13 Nov), Sankranti (14 Jan, publish-by 3 Dec) and Republic Day (26 Jan, publish-by 15 Dec).

## Changes since yesterday (vs the 11 Oct report)
- **Git:** GitHub `main` moved to `b1f472d` (owner pushed the GST-invoice fix). Live pages match the build; yesterday's `e8bb6eb` is no longer the deployed commit.
- **Forms:** `data-netlify` markers are gone from live pages (was 79/79 on 11 Oct). Forms appear registered; a test enquiry will confirm.
- **New finding:** raw phone digits in /contact/ visible text (yesterday's report said none).
- **Still open:** the MX Critical; the product-template shipping label; the test order; the retired impact graphic; Diwali overdue.
- **Uncommitted change in the Mac repo:** `src/layouts/BaseLayout.astro` (13 lines added), not from this run. Not committed here; the owner should review it.
- **Tooling:** the stale `netlify/_redirects` file, which produces false redirect Highs.

## Next-action recommendation
1. **Owner (3E, today):** add an MX record for ecohappy.in or forward hi@ to a working inbox, then confirm with a test enquiry. Until then the email on every page is a dead address.
2. **Owner (2E/3G, this week):** approve the product-template shipping label fix and the /contact/ phone-digit removal; both are in the proposals.
3. **Owner (3A, due before Diwali):** the Diwali post is overdue. Confirm the Diwali logo-order cut-off so the answer can be written.

Audit complete. Reply with which report-only items to fix.
