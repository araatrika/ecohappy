# Site audit: 29 Oct 2026

Run: Thu 29 Oct 2026, scheduled, report-only. Nothing on the site, GitHub, Netlify, Razorpay or DNS was changed. No site files were edited, nothing was committed or pushed, and no API keys, passwords or tokens were read or entered. The live site was mirrored on the Mac and in the cloud (81 sitemap URLs). The citability audit script ran on the Mac against that mirror. The health-check script was not run, because its page list is out of date (see "Not run").

Note on the checkout probe: the create-order check was run as the task asks. The live function returned 200 and created one more unpaid live-mode order, order_TtchtFw3bPQJHf (₹299, buyer "Audit"). Nothing was charged. Please cancel that order and the earlier "Audit" test orders in the Razorpay dashboard.

Compared with the 26 Oct report, which is the most recent one in the folder (no reports exist for 27 or 28 Oct).

## Summary

The site is healthy and the owner's 25–26 Oct fixes are now live. Count today: 0 Critical, 1 High, 8 Medium and 6 Low. Since yesterday, the fix commit c2758e0 went live, so the unverified "plastic-free" line, the 48-hour damaged-goods wording, the raw phone digits, the scraped caption and the mixed-case hamper URL are gone, and the price range in the business data is corrected. The one High item left is named clients and partner logos that have not been verified.

## Critical (0)

None.

## High (1)

1. **Named clients and partner logos are shown without verification.** Where: the homepage "Teams we have made gifts for" block (Six Senses, Reliance, Springer Nature and others) and /blogs/sustainable-stationery-for-luxury-resorts-across-the-globe/, which says Eco Happy supplied Six Senses Hotels Resorts Spas and named properties. The brief's rule is that a named customer may only appear when it can be verified. Fix: the owner confirms each is a real past client who may be named, or the names and logos come off. Who: owner. Carried from 22 Oct.

## Medium (8)

1. **Test orders are being created on the live Razorpay account.** The daily create-order check creates a real live-mode unpaid order each time (today order_TtchtFw3bPQJHf, plus earlier "Audit" orders). Fix: owner cancels the test orders in the Razorpay dashboard. Claude can change the check to send an invalid body and expect a 400, which still proves the function is alive. Who: owner to cancel; owner to say whether Claude should switch the check. Carried from 25 Oct.
2. **Two buyer questions still have no answer on the live site:** whether cash on delivery is available, and the last order date for Diwali delivery. Diwali is 8 Nov, under two weeks away. Fix: owner gives both answers, then Claude adds them to /faq/ and /gifting/seasonal/. Who: owner, then Claude. Carried from 26 Oct, now more urgent.
3. **Impact figures on the homepage and in the Impact Calculator have no rows in growth/impact-ledger.md.** The ledger has no measured rows yet. They are labelled as published third-party factors, so they are not invented, but the rule is no number without a ledger row. Fix: owner accepts the calculator as a labelled exception, or Claude adds one ledger row per factor with its source. Who: owner decision. Carried.
4. **Product photos are under 800 px or there are fewer than three per product.** The script flagged the mandala books, the mandala book set, customised seed pencils 50, the tricolour flags pack, the recycled notebook set, the seed rakhi evil-eye, lady-finger, pumpkin and spinach-and-bittergourd items, and the mandala book itself (690×630 and 560×935). Fix: owner arranges photography at 800 px or more; Claude re-checks sizes afterwards. Who: owner, then Claude. Carried.
5. **Guides are thin or light on numbers.** The plantable kites guide is about 98 words and the zero-waste guide about 35. Several others have no measured figure or named source. Fix: Sprint 3A content work. Who: Claude drafts, owner approves. Carried.
6. **The SSL certificate now shows an expiry of 28 Nov 2026.** Yesterday's reading was 21 Dec 2026. This is not within the 14-day warning window, but the date moved earlier, which is unexpected for an auto-renewing certificate. Fix: owner checks Netlify → Domain management → HTTPS to confirm renewal is working. Who: owner. New today.
7. **The automation cannot push to GitHub.** A dry-run push returns "could not read Username for https://github.com", so no scheduled run can push. Nothing is waiting today (origin and local are identical), so this is not blocking anything now. Fix: when a fix needs deploying, the owner pushes from the Mac, or sets up GitHub credentials for automation. Who: owner. Carried.
8. **Buyer answers that depend on the Wix era.** The Diwali blog answers "Is Eco Happy's own packaging plastic-free?" with packaging details. These should be checked against the owner's own sourcing before the next festival push. Who: owner review. New today, low urgency.

## Low (6)

1. "Happy Pencils" still appears as a visible label on /customisation/ ("4.8 ★ from 157 Google reviews for Happy Pencils (Eco Happy)"). Who: owner decides the public name, then Claude.
2. One em dash remains, on /impact-calculator/. Who: Claude, with the next push.
3. /favicon-32x32.png returns 404. Nothing on the site links to it, so this affects only browsers that request it directly. Fix: add the file or ignore it. Who: Claude.
4. /admin/ loads publicly. It is set to noindex, and sign-in is not configured yet. Who: owner confirms this is intended until Netlify Identity is set up.
5. The "Was ₹X" strike-through prices appear on 18 pages. Who: owner confirms each is a real recent price.
6. ecohappy.in itself still has no mail record (no MX). The site publishes contact@happypencils.in, which has a working mail record, so nothing bounces today. This matters before any hello@ecohappy.in or hi@ecohappy.in address goes live. Who: owner, in Netlify DNS, when that address is ready.

Also Low: several product answers are 34–36 words against a 40-word target, a few products carry only one FAQ, and a few older product pages still use Wix-era phrases ("make a conscious choice", "eco-conscious"). Who: Claude drafts, owner approves.

## Fixed since last report (live)

- Commit c2758e0 is live (origin/main is now d48b831). The price range in the business data reads ₹75 to ₹1,600 instead of ₹99 to ₹2,999.
- The "damaged or incorrect items … within 48 hours" wording is gone from product pages, so product pages no longer contradict the Shipping & Returns policy.
- The "plastic-free product" template line is gone from product pages. It remains only in the About page's "claims we can stand behind" explanation and in two blog posts, where it is explained rather than asserted.
- The scraped social-media caption is gone from the plantable kites guide.
- The mixed-case Diwali hamper URL no longer appears anywhere in the live sitemap or pages.
- No phone digits remain in visible text. The only occurrences are in structured data, which is allowed.

## What's healthy

Availability: all 81 sitemap URLs return 200. The cloud check timed out once on /shop/seed-rakhi-pumpkin/, but the Mac check returned 200 for the same page, so this looks transient; it will be re-checked tomorrow. No page took longer than 3 seconds. The sitemap index, robots.txt and llms.txt all return 200. A missing URL returns the branded 404 page.

Redirects: www.ecohappy.in goes to the apex in one 301 hop. The deployed _redirects file has 70 unique targets; all return 200 except one that is a wildcard pattern (/blogs/:splat), which is a false alarm, because that pattern is only ever a target of a matching rule.

Checkout: the Razorpay script returns 200. create-order returns an order with the live key. verify-payment rejects a bad signature with 400.

AI crawlers: /faq/ returns 200 for GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and bingbot. robots.txt allows all of them and points to the sitemap index.

Shipping and returns: the Shipping & Returns page says dispatch in 2 to 3 working days, delivery in 5 to 7 days, shipping from ₹100, and free above ₹1,500. That matches the canonical facts. The bedsheet's "free shipping" line is correct at its ₹1,599 price.

Structure: every checked page has one H1 and a title within length. The FAQ page carries FAQPage markup.

Mail: the published contact domain, happypencils.in, has a working mail record (Zoho).

Git pipeline: origin/main and local main are both d48b831, with 0 commits waiting. No stale .git/index.lock.

## Not run or only partly run

The health-check script was not run, because yesterday's report says its page list still probes old /products/ and /workshops/ paths and produces false 404s. The payment step was run by hand, as described at the top. The Netlify deploy log and form registration cannot be read from here. The Wix-era sample of old redirects was not re-checked today beyond the deployed file's target list. A hidden temporary JSON file was left in the reports folder by the citability script (.audit-tmp-2026-10-29.json); it is harmless, and can be deleted.

## Top 3 actions for today

1. Owner: confirm or remove the Six Senses mention and the partner logos on the homepage and the sustainable-stationery guide. (High 1)
2. Owner: cancel the unpaid test orders in Razorpay, including order_TtchtFw3bPQJHf, and say whether Claude should switch the daily create-order check to a no-order test. (Medium 1)
3. Owner: answer the cash-on-delivery and Diwali last-order-date questions, since Diwali is 8 Nov, and check the SSL renewal date in Netlify. (Medium 2, Medium 6)
