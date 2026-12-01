# Owner action sheet — citability audit follow-ups (28 Nov 2026)
WHERE: owner only (GitHub settings, Mac terminal, Netlify, DNS, Razorpay-independent). Nothing here was done by automation.
WHY NOW: public repo exposes private files (Critical); shipping copy contradicts policy (High).

## 1. Make the GitHub repo private, then purge exposed files (Critical)
- GitHub → araatrika/ecohappy → Settings → Danger zone → Change visibility → Private.
- Purge history of growth/, reports/, knowledge.md, project_plan.md (e.g. git filter-repo) — this rewrites public history; confirm before doing it, because other clones must be re-cloned afterwards.
- Check author emails on commits (69a6c61 carries a private address per config.md).
- Automation status: the GitHub token in this session is invalid; visibility cannot be changed from here.

## 2. Reconcile and push the 8 local commits (High)
- Local main 9a8e402 (8 ahead of stale origin ref d48b831). GitHub main is 237956b and has its own "audit: fix 11 Nov site audit items" (607d622) that overlaps local a664936/69a6c61.
- Do NOT `git push` blindly. Steps: `git fetch origin`; compare `git log origin/main..HEAD` against GitHub; cherry-pick only what is missing; then one push.
- Clear any stale .git/*.lock first (none present at 28 Nov).

## 3. Shipping wording (High; owner fact needed first)
Canonical policy: dispatch 2–3 working days; delivery 5–7 business days (site.json and /shipping-and-returns/).
Owner question: is any festive item genuinely 7 days (made to order)? If not, apply:

| File | Before | After |
|---|---|---|
| src/content/products/paddy-toran.md (answer, line 36) | "…Ships from stock… within 7 working days" (full sentence, see file) | same sentence with "dispatched in 2–3 working days" |
| src/content/products/paddy-toran.md:48 (FAQ) | "Within 7 days of your order." | "Dispatched in 2–3 working days; delivery in 5–7 business days." |
| src/content/products/paddy-toran.md:80 (bullet) | "- Ships within 7 days" | "- Dispatched in 2–3 working days" |
| src/content/products/paddy-toran.md:84 (body) | "It ships within 7 days." | "It is dispatched in 2–3 working days." |
| src/content/guides/maharashtras-flower-ban-and-wedding-return-gifts.md | paddy toran paragraph mentions shipping | check and align the same way (line 51 has no shipping wording on the Mac copy) |

Also still on the live site (in the GitHub build, not found in the Mac content): festive collection pages, seed-rakhi products, plantable flags, plantable kites, the Diwali hamper, all-products list. Their source text is not in the Mac repo's content folder, so the GitHub repo copy must be edited, and FAQ schema text must match the visible text after the edit.
After any edit: rebuild, confirm schema text equals visible text, bump dateModified only on the pages whose prose changed.

## 4. /admin/ CMS page (Medium)
Decide: (a) lock it with Netlify Identity + Git Gateway, or (b) remove the admin route from the build until that is set up. Until decided it stays publicly reachable (noindex).

## 5. Email domain (Medium)
ecohappy.in has no MX and no SPF. Before any @ecohappy.in address is published, add MX (Netlify DNS or your DNS provider) and SPF/DMARC, then test by sending one message. Keep publishing contact@happypencils.in until then.

## 6. GSTIN (owner fact)
site.json and the footer show 27BSBPK1519C1Z8. Confirm it is the registered GSTIN; the brief still lists it as pending.

## 7. Housekeeping
- A stray empty file growth/.wtest_28 was created by the audit and has been deleted.
- Delete the iCloud duplicate tsconfig 2.json if still present.
