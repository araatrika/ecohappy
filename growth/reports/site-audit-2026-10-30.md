# Site audit: 30 Oct 2026

Run: Fri 30 Oct 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site files were edited, nothing was committed or pushed, and no API keys, passwords or tokens were read or entered. The live site was mirrored in the cloud (81 sitemap URLs) and checked there. The Mac was reachable, so the git state and content were read from the Mac repo.

Note on the checkout probe: the create-order check was run as the task asks. The live function returned 200 and created one more unpaid live-mode order, order_Tu1WEIfq1phSWB (₹299, buyer "Audit"). Nothing was charged. Please cancel that order and the earlier "Audit" test orders in the Razorpay dashboard.

Note on the certificate: the cloud shell sees a sandbox proxy certificate rather than the site's own, so the HTTPS expiry date could not be read reliably this run. Yesterday's reading from the Mac (28 Nov 2026) is the last trusted value, and it was not re-checked today.

Compared with the 29 Oct report, the most recent one in the folder. Nothing has been pushed since 26 Oct, so the live site is unchanged.

## Summary

The site is healthy and matches the repo exactly (origin, local and live are all d48b831, with nothing waiting to push). Count today: 0 Critical, 2 High, 5 Medium and 4 Low. Nothing new since yesterday; the two High items are the same as before, and the Diwali deadline (8 Nov, nine days out) makes the two open buyer answers more urgent.

## Critical (0)

None.

## High (2)

1. **FAQ says Eco Happy has shipped abroad, which contradicts the India-only delivery policy.** Where: /faq/, the question "Do you ship outside India?" and its FAQPage schema. The page says "We have sent orders to customers abroad", while the Shipping & Returns policy and llms.txt say delivery is within India. Fix: owner states the real international position in writing. Then Claude rewrites the answer to match, or removes the question if the answer is no. Who: owner decides, Claude edits.

2. **Named clients are shown without verification.** Where: the homepage "Teams we have made gifts for" block (Six Senses, Reliance, Springer Nature and others), and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/, which says Eco Happy supplied Six Senses Hotels Resorts Spas. Carried from 29 Oct. The brief's rule is that a named customer may appear only when it can be verified and the customer has agreed. Fix: owner confirms each name has permission and a source, or the logos and names come off the page. Who: owner decides, Claude edits.

## Medium (5)

1. **Diwali buyer questions still unanswered.** Cash on delivery and the last order date for Diwali delivery are not on any page. Diwali is 8 Nov. Fix: owner gives both answers, then Claude adds them to /faq/ and /gifting/seasonal/. Who: owner, then Claude.

2. **Test orders are being created on the live Razorpay account.** The daily create-order check creates a real live-mode unpaid order each time. Fix: owner cancels the "Audit" test orders in the Razorpay dashboard. Claude can switch the check to an invalid body that expects a 400, which still proves the function is alive. Who: owner to cancel; Claude to change the probe.

3. **Scheduled runs cannot push to GitHub.** A dry-run push returns "could not read Username for https://github.com", so no automated run can publish a fix. Nothing is waiting today, so nothing is blocked. Fix: owner pushes from the Mac, or sets up GitHub credentials for automation. Who: owner.

4. **Paddy Toran says it ships within 7 days.** The product page says "ships within 7 days", which is longer than the 2 to 3 working day dispatch on the rest of the site. It may be a deliberate exception. Fix: owner confirms; if it is an exception, it is fine as written. Who: owner.

5. **Some images have no alt text, and one product has no SKU.** Images with empty alt: the homepage, /about/ and /events/. Product schema missing sku: /shop/ecohappydiwalihamper/. Fix: Claude adds alt text to the three pages; owner supplies the hamper's SKU so Claude can add it. Who: Claude (alt), owner (SKU).

## Low (4)

1. **Hamper and collection pages have no Product schema or BreadcrumbList.** Pages: /shop/client-gift-hampers/, /shop/corporate-bulk-and-branding/, /shop/employee-welcome-kits/, /shop/everyday-desk-essentials/, /shop/festive-corporate-gifting/, /shop/for-artists/. These are landing pages with no buy button, so they are probably collections, not products. Fix: owner confirms they are not sold items; Claude adds BreadcrumbList. Who: owner confirms, Claude edits.

2. **Heading levels skip from H1 to H3 on several pages.** Homepage, /gifting/corporate/, /gifting/seasonal/, /shop/all-products/, /shop/client-gift-hampers/, /shop/corporate-bulk-and-branding/. Fix: Claude changes the H3 to H2 where it is a section heading. Who: Claude.

3. **"Happy Pencils" still shows as a visible label.** Found on /customisation/ and in several Google review quotes. Fix: owner decides the public name, then Claude updates the label. Quotes can stay as written because they are verbatim. Who: owner.

4. **Retired product still listed in the monitor's product list.** The monitor's TOP_PRODUCTS list still includes mandala-books-set-with-colour-pencils, which is retired and 301s to /shop/mandala-book/. Fix: owner names a replacement; Claude updates the config. Who: owner, then Claude.

## Fixed since last report

Nothing. No new commits have gone live since 26 Oct.

## What's healthy

- **Availability:** all 81 sitemap URLs return 200, the slowest in about 0.6 s. The branded 404 page works.
- **Redirects:** www.ecohappy.in goes to ecohappy.in in one 301. Retired product URLs 301 to their replacements, not 404. The /sale link goes to the shop with a sale filter. Sampled Wix redirects each resolve in one hop.
- **Checkout:** the Razorpay checkout script returns 200. The create-order function returns 200 (and creates the unpaid test order above). The verify-payment function correctly rejects an invalid signature with 400.
- **AI and search access:** every AI crawler checked (GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, bingbot) gets 200 on /faq/. robots.txt allows all of them and lists the sitemap. The sitemap index is live.
- **SEO basics:** all 81 pages have a title of 30 to 60 characters, a description of 120 to 160, one H1 and a canonical tag. No live page is set to noindex. The retired product is absent from the sitemap.
- **Product schema:** the schema price matches the visible sale price on every product with a price block, checked across the shop. Availability matches the made-to-order and in-stock labels.
- **Policy consistency:** the shipping tiers in llms.txt match the Shipping & Returns page. Delivery and dispatch wording is consistent on product and FAQ pages, apart from the Paddy Toran exception and the international answer above.
- **Contact:** the only published email is contact@happypencils.in, which has a working mail record. Every WhatsApp link uses the same number, and no raw phone digits appear in visible text.
- **Content rules:** no em dashes in visible text. Impact figures on the calculator are labelled as published third-party factors, not Eco Happy's own numbers.
- **Repo:** origin, local and live all at d48b831. No stale git lock. Nothing waiting to push.

## Top 3 actions for today

1. **Owner:** answer the international-shipping question in writing (High 1), and confirm or remove the named clients (High 2). Both are visible to shoppers before Diwali.
2. **Owner:** answer cash on delivery and the Diwali last order date (Medium 1), and cancel the test orders in Razorpay (Medium 2).
3. **Claude, next run:** switch the checkout probe to an invalid body so it stops creating live orders, and add alt text to the homepage, about and events images.

Script notes for the tools: the health check tests product paths under /products/, which do not exist on the site (products live under /shop/), so it reports false 404s. The citability script needs the Mac-side content folder to read the product files; the cloud run could only check the built HTML.
