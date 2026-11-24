#!/usr/bin/env python3
"""Eco Happy citability audit — ecohappy.in (Astro content collections + built HTML).

Mode A (always): audits the content collections (products / guides / pages), data JSON,
netlify/_redirects and web assets. Works on the migration package
(~/Documents/Araatrika/files/package) or on the Astro repo (src/content, src/data, public/).
Mode B (--dist): audits built HTML in dist/ the way a classic technical audit would, plus
Product-schema-vs-visible-price checks. --base-url adds a few live probes (robots, sitemap).

Pure stdlib. Uses PyYAML if installed (else a small frontmatter parser) and Pillow only to
read dimensions of images whose frontmatter lacks them.

Emits evidence lines:  SEVERITY | location | message | sprint
The skill applies judgment on top — this script gathers facts, it does not decide.

Usage:
  python3 ecohappy_citability_audit.py --package ~/Documents/Araatrika/files/package
  python3 ecohappy_citability_audit.py --package <repo> --dist <repo>/dist --base-url https://ecohappy.in
  options: --scorecard (markdown tables)  --json out.json  --fix (mechanical fixes only, logs each)
"""
import argparse, csv, glob, html, json, os, re, sys, urllib.request
from collections import defaultdict

try:
    import yaml  # type: ignore
except Exception:  # pragma: no cover
    yaml = None

TITLE_MIN, TITLE_MAX = 30, 60
DESC_MIN, DESC_MAX = 120, 160
ANSWER_MIN, ANSWER_MAX = 40, 60
PRODUCT_WORDS_MIN = 150
GUIDE_WORDS_MIN = 400
IMG_MIN_SIDE = 800          # Google Shopping eligibility bar used in the brand kit
ASSET_MAX_BYTES = 500 * 1024
BRAND_SUFFIX = " | Eco Happy"
OLD_HOSTS = ("happypencils.in", "wixstatic.com", "wixsite.com", "wix.com")
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended"]

# Vague environmental terms that India's CCPA (2024) / ASCI (2024) guidelines say need substantiation.
VAGUE_RE = re.compile(
    r"\b(eco[- ]?friendly|environment(?:ally)?[- ]friendly|planet[- ]friendly|earth[- ]friendly|"
    r"green(?!\s+(tea|leaf|leaves|foliage|colou?r|chill?i|pepper|salad|space|room))|sustainable|"
    r"sustainability|natural(?!\s+(light|dye|fibre|fiber|colou?r))|biodegradable|compostable|"
    r"carbon[- ]neutral|zero[- ]waste|conscious|guilt[- ]free)\b", re.I)
SPECIFIC_RE = re.compile(
    r"(\d|newspaper|newsprint|recycled paper|post-consumer|cotton|steel|stainless|bamboo|seed|jute|"
    r"coconut|coir|fabric|upcycled|kraft|wood|clay|neem|compost|soil|paper|plastic[- ]free|packaging|"
    r"handmade|hand[- ]rolled|rolled|stitched|made in|pune|women|team|certified|iso |fsc|gots|"
    r"terracotta|glass|brass|cloth|patchwork|bedsheet|saree|sari|paddy|rice[- ]stalk|"
    r"tulsi|marigold|newsprint)", re.I)
WIX_VOICE = ["make a conscious choice", "beacon of sustainability", "sustainable luxury",
             "blossomed into", "purpose-driven", "eco-conscious", "conscious lifestyle"]
STAT_RE = re.compile(
    r"(\d+(?:[.,]\d+)?\s?(%|per ?cent|percent|kg|km|g\b|gram|tonnes?|tons?|crore|lakh|million|billion|"
    r"litres?|liters?|days?|weeks?|months?|years?|hours?|units?|pieces?|trees?|rupees|₹|inr)|"
    r"₹\s?\d|\b(19|20)\d{2}\b|\baccording to\b|\bstudy\b|\bsurvey\b|\breport(?:ed)?\b|\bresearch\b|"
    r"\buniversity\b|\binstitute\b|\bministry\b|\bgovernment\b|\bUNEP\b|\bWHO\b|\bIPCC\b|\bCPCB\b|"
    r"\bMoEFCC\b|\bCCPA\b|\bASCI\b|\bFSC\b)", re.I)

SEV_ORDER = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3, "Info": 4}


# ─────────────────────────────── helpers ───────────────────────────────
def read(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()


def split_frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
    if not m:
        return "", text
    return m.group(1), m.group(2)


def _scalar(v):
    v = v.strip()
    if v == "" or v in ("null", "~"):
        return None
    if v in ("true", "false"):
        return v == "true"
    if (v.startswith('"') and v.endswith('"')) or (v.startswith("'") and v.endswith("'")):
        return v[1:-1]
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if re.fullmatch(r"-?\d+\.\d+", v):
        return float(v)
    if v == "[]":
        return []
    if v == "{}":
        return {}
    return v


def mini_yaml(src):
    """Minimal YAML subset parser (fallback when PyYAML is absent): maps, lists of scalars,
    lists of maps, nested maps. Good enough for the content-collection frontmatter."""
    lines = [l.rstrip("\n") for l in src.splitlines() if l.strip() and not l.strip().startswith("#")]

    def parse_block(i, indent):
        result = None
        while i < len(lines):
            line = lines[i]
            ind = len(line) - len(line.lstrip(" "))
            if ind < indent:
                break
            s = line.strip()
            if s.startswith("- "):
                if result is None:
                    result = []
                item = s[2:]
                if ":" in item and not item.startswith(('"', "'")):
                    k, _, v = item.partition(":")
                    d = {}
                    if v.strip():
                        d[k.strip()] = _scalar(v)
                        i += 1
                    else:
                        i += 1
                        sub, i = parse_block(i, ind + 2)
                        d[k.strip()] = sub
                    # continuation keys of the same list item
                    while i < len(lines):
                        l2 = lines[i]
                        ind2 = len(l2) - len(l2.lstrip(" "))
                        if ind2 == ind + 2 and not l2.strip().startswith("- "):
                            k2, _, v2 = l2.strip().partition(":")
                            if v2.strip():
                                d[k2.strip()] = _scalar(v2)
                                i += 1
                            else:
                                i += 1
                                sub, i = parse_block(i, ind2 + 2)
                                d[k2.strip()] = sub
                        else:
                            break
                    result.append(d)
                else:
                    result.append(_scalar(item))
                    i += 1
            else:
                if result is None:
                    result = {}
                k, _, v = s.partition(":")
                if v.strip():
                    result[k.strip()] = _scalar(v)
                    i += 1
                else:
                    i += 1
                    sub, i = parse_block(i, ind + 2)
                    result[k.strip()] = sub if sub is not None else None
        return result, i

    out, _ = parse_block(0, 0)
    return out or {}


class FrontmatterError(Exception):
    pass


def parse_fm(src):
    """Returns the parsed frontmatter. Raises FrontmatterError when the YAML is invalid
    (Astro's content loader would fail the build on the same file)."""
    if not src.strip():
        return {}
    if yaml:
        try:
            return yaml.safe_load(src) or {}
        except Exception as e:
            err = str(e).splitlines()[0]
            try:
                data = mini_yaml(src)
            except Exception:
                data = {}
            raise FrontmatterError((err, data))
    try:
        return mini_yaml(src)
    except Exception as e:
        raise FrontmatterError((str(e), {}))


def md_text(body):
    """Strip markdown to visible text."""
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", body)          # images
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)           # links → text
    t = re.sub(r"<[^>]+>", " ", t)                           # inline html
    t = re.sub(r"[#>*_`~|]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def wc(s):
    return len(re.findall(r"\b\w[\w'’-]*\b", s or ""))


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+|\n+|•|(?<=\S)\s[-–]\s", text)
    return [p.strip() for p in parts if p and p.strip()]


def green_claim_hits(text):
    hits = []
    for s in sentences(text):
        if VAGUE_RE.search(s) and not SPECIFIC_RE.search(s):
            hits.append(s[:110])
    return hits


def old_links(text):
    return [m.group(0) for m in re.finditer(r"https?://[^\s)\"']+", text) if any(h in m.group(0) for h in OLD_HOSTS)]


def url_path(u):
    u = re.sub(r"^https?://[^/]+", "", u or "")
    return u or "/"


def norm_nap(s):
    s = re.sub(r"\s*,\s*", ", ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def img_dims(path):
    try:
        from PIL import Image  # type: ignore
        with Image.open(path) as im:
            return im.size
    except Exception:
        return None


# ─────────────────────────────── layout ────────────────────────────────
def locate(package):
    """Support both the migration package layout and an Astro repo layout."""
    cands = {
        "content": ["astro/src/content", "src/content"],
        "data": ["astro/src/data", "src/data", "data"],
        "redirects": ["public/_redirects", "netlify/_redirects", "_redirects"],  # deployed file first (18 Oct fix)
        "assets_web": ["public/assets", "assets-web", "public"],  # deployed Astro assets first (18 Oct fix)
        "manifest": ["data/assets-manifest.csv", "assets-manifest.csv"],
        "faq_json": ["data/faq.json", "src/data/faq.json", "astro/src/data/faq.json"],
    }
    found = {}
    for k, opts in cands.items():
        for o in opts:
            p = os.path.join(package, o)
            if os.path.exists(p):
                found[k] = p
                break
    return found


# ─────────────────────────────── Mode A ────────────────────────────────
class Audit:
    def __init__(self, package, fix=False):
        self.package = package
        self.paths = locate(package)
        self.fix = fix
        self.findings = []
        self.fixes = []
        self.products, self.guides, self.pages = {}, {}, {}
        self.site = {}
        self.categories = {}
        self.redirects = []          # (src, dst, status, lineno)
        self.redirect_map = {}
        self.manifest = {}
        self.score_products, self.score_guides = [], []

    def F(self, sev, loc, msg, sprint=""):
        self.findings.append((sev, loc, msg, sprint))

    # ---- loading
    def load(self):
        c = self.paths.get("content")
        if not c:
            self.F("Critical", self.package, "no content collection found (astro/src/content or src/content)")
            return
        for kind, store in (("products", self.products), ("guides", self.guides), ("pages", self.pages)):
            for p in sorted(glob.glob(os.path.join(c, kind, "*.md"))):
                raw = read(p)
                fm_src, body = split_frontmatter(raw)
                try:
                    fm = parse_fm(fm_src)
                except FrontmatterError as fe:
                    err, fm = fe.args[0]
                    fm = fm if isinstance(fm, dict) else {}
                    if not fm:  # salvage the flat scalar keys so later checks still run
                        for line in fm_src.splitlines():
                            mm = re.match(r"^([A-Za-z_]\w*):\s*(.+)$", line)
                            if mm:
                                fm[mm.group(1)] = _scalar(mm.group(2))
                    self.F("Critical", f"{kind}/{os.path.basename(p)}",
                           f"invalid YAML frontmatter — Astro build will fail: {err}", "1A")
                slug = fm.get("slug") or os.path.splitext(os.path.basename(p))[0]
                store[slug] = {"path": p, "raw": raw, "fm_src": fm_src, "fm": fm, "body": body}
        d = self.paths.get("data")
        sj = os.path.join(d, "site.json") if d else None
        if sj and os.path.exists(sj):
            try:
                self.site = json.load(open(sj, encoding="utf-8"))
                for cat in self.site.get("categories", []):
                    self.categories[cat["slug"]] = cat["name"]
            except Exception as e:
                self.F("Critical", "site.json", f"invalid JSON: {e}")
        r = self.paths.get("redirects")
        if r:
            for n, line in enumerate(read(r).splitlines(), 1):
                s = line.strip()
                if not s or s.startswith("#"):
                    continue
                parts = s.split()
                if len(parts) >= 2:
                    src, dst = parts[0], parts[1]
                    status = parts[2] if len(parts) > 2 else "301"
                    self.redirects.append((src, dst, status, n))
                    key = src if src.startswith("http") else url_path(src)
                    if key in self.redirect_map:
                        self.F("Medium", f"_redirects:{n}", f"duplicate redirect source {src}")
                    self.redirect_map[key] = dst
        m = self.paths.get("manifest")
        if m:
            try:
                for row in csv.DictReader(open(m, encoding="utf-8")):
                    wp = row.get("web_path") or ""
                    if wp:
                        self.manifest["/" + wp.lstrip("/").replace("assets-web/", "assets/")] = row
                        self.manifest[wp] = row
            except Exception as e:
                self.F("Low", "assets-manifest.csv", f"could not read manifest: {e}")

    # ---- fix helpers (targeted text edits — never re-dump YAML)
    def _write(self, entry, new_raw, note):
        if new_raw != entry["raw"]:
            if self.fix:
                with open(entry["path"], "w", encoding="utf-8") as f:
                    f.write(new_raw)
                entry["raw"] = new_raw
            self.fixes.append(("APPLIED" if self.fix else "PROPOSED", os.path.relpath(entry["path"], self.package), note))

    def fix_scalar_line(self, entry, key, new_value_literal, note):
        raw = entry["raw"]
        pat = re.compile(rf'^({re.escape(key)}:)[ \t]*.*$', re.M)
        m = pat.search(raw)
        if not m:
            return
        # only touch the frontmatter block
        fm_end = raw.find("\n---", 3)
        if m.start() > fm_end:
            return
        new_raw = raw[:m.start()] + f"{key}: {new_value_literal}" + raw[m.end():]
        self._write(entry, new_raw, note)

    def fix_image_dims(self, entry, src, w, h):
        raw = entry["raw"]
        idx = raw.find(f"src: {src}")
        if idx < 0:
            return
        # find the alt line of this image entry
        seg_end = raw.find("\n  - src:", idx + 1)
        seg = raw[idx: seg_end if seg_end > 0 else raw.find("\nwixCollections:", idx)]
        if "width:" in seg and "height:" in seg:
            return
        alt_m = re.search(r"\n(\s+)alt:.*", seg)
        if not alt_m:
            return
        insert_at = idx + alt_m.end()
        indent = alt_m.group(1)
        add = ""
        if "width:" not in seg:
            add += f"\n{indent}width: {w}"
        if "height:" not in seg:
            add += f"\n{indent}height: {h}"
        new_raw = raw[:insert_at] + add + raw[insert_at:]
        self._write(entry, new_raw, f"image dims {w}x{h} for {os.path.basename(src)}")

    def fix_old_links(self, entry, kind, slug):
        """Rewrite old-domain URLs in the BODY only (never frontmatter migration.oldUrl).
        Each URL is matched as a whole token, so a root URL never clobbers a longer one."""
        raw = entry["raw"]
        body = entry["body"]
        head = raw[: len(raw) - len(body)] if body and raw.endswith(body) else None
        if head is None:
            return

        def target_for(u):
            path = url_path(u.rstrip("/")) or "/"
            if path in ("/", ""):
                return "/"
            if path in self.redirect_map:
                t = self.redirect_map[path]
                return None if t.startswith("http") else t
            if path == "/shop":
                return "/shop/"
            if path == "/blog":
                return "/blogs/"
            return None  # unmapped (e.g. /blog/hashtags/*) stays for a human

        pat = re.compile(r"https?://(?:www\.)?(?:happypencils\.in|[\w.-]*wix(?:static|site)?\.com)[^\s)\"'<>\]]*")
        changed = []

        def sub(m):
            u = m.group(0)
            t = target_for(u)
            if t:
                changed.append(u)
                return t
            return u

        new_body = pat.sub(sub, body)
        if changed:
            self._write(entry, head + new_body, f"rewrote {len(changed)} old-domain link(s) in body to new paths")

    # ---- product checks
    def check_products(self):
        valid_slugs = set(self.products)
        for slug, e in self.products.items():
            fm, body = e["fm"], e["body"]
            loc = f"products/{slug}.md"
            sc = {"product": slug}
            name = fm.get("name") or slug
            retired = bool(fm.get("retired"))
            sprint_content = "2A-2C"

            ans = (fm.get("answer") or "").strip()
            if not ans:
                self.F("Medium", f"{loc}:answer", "no answer block (40–60 words: what · material · use · who-for)", "1C/" + sprint_content)
                sc["answer"] = "—"
            else:
                n = wc(ans)
                sc["answer"] = f"{n}w"
                if not ANSWER_MIN <= n <= ANSWER_MAX:
                    self.F("Low", f"{loc}:answer", f"answer is {n} words (target {ANSWER_MIN}–{ANSWER_MAX})", sprint_content)

            words = wc(md_text(body))
            sc["words"] = words
            if words < PRODUCT_WORDS_MIN and not retired:
                self.F("Medium", loc, f"description {words} words (target 150–300 in Jagruti's voice)", sprint_content)

            imgs = fm.get("images") or []
            sc["imgs"] = len(imgs)
            if not imgs:
                self.F("High", f"{loc}:images", "no images", "2F")
            else:
                if len(imgs) < 3 and not retired:
                    self.F("Medium", f"{loc}:images", f"only {len(imgs)} image(s) — need ≥3 (hero / in-use / detail)", "2F")
                no_alt = [i for i in imgs if not (i.get("alt") or "").strip()]
                sc["alt"] = f"{len(imgs)-len(no_alt)}/{len(imgs)}"
                if no_alt:
                    self.F("Medium", f"{loc}:images.alt", f"{len(no_alt)}/{len(imgs)} images without alt text (object + material + context)", sprint_content)
                small, nodim = [], []
                aw = self.paths.get("assets_web")
                for i in imgs:
                    src = i.get("src") or ""
                    w, h = i.get("width"), i.get("height")
                    fpath = os.path.join(aw, src.lstrip("/").replace("assets/", "", 1)) if aw else None
                    if fpath and not os.path.exists(fpath):
                        alt_path = os.path.join(aw, src.lstrip("/"))
                        if os.path.exists(alt_path):
                            fpath = alt_path
                        else:
                            self.F("High", f"{loc}:images", f"image file missing in assets-web: {src}", "2F")
                            fpath = None
                    if not w or not h:
                        row = self.manifest.get(src)
                        dims = None
                        if row and row.get("web_width") and row.get("web_height"):
                            dims = (int(float(row["web_width"])), int(float(row["web_height"])))
                        elif fpath:
                            dims = img_dims(fpath)
                        if dims:
                            w, h = dims
                            self.fix_image_dims(e, src, w, h)
                        else:
                            nodim.append(src)
                    if w and h and min(int(w), int(h)) < IMG_MIN_SIDE:
                        small.append(f"{os.path.basename(src)} {w}x{h}")
                if nodim:
                    self.F("Low", f"{loc}:images", f"{len(nodim)} image(s) without width/height", "2F")
                if small:
                    self.F("Medium", f"{loc}:images", f"{len(small)} image(s) under {IMG_MIN_SIDE}px shortest side (Shopping bar): " + "; ".join(small[:3]), "2F")
                sc["800px"] = "✗" if small else "✓"

            t = (fm.get("seoTitle") or "").strip()
            d = (fm.get("seoDescription") or "").strip()
            if not t:
                proposed = f"{name}{BRAND_SUFFIX}" if len(name) + len(BRAND_SUFFIX) <= TITLE_MAX else name
                self.F("Medium", f"{loc}:seoTitle", f'empty — auto-fix pattern "{proposed}"', "2E")
                self.fix_scalar_line(e, "seoTitle", json.dumps(proposed, ensure_ascii=False), f'seoTitle → "{proposed}"')
            elif not TITLE_MIN <= len(t) <= TITLE_MAX:
                self.F("Medium", f"{loc}:seoTitle", f"title length {len(t)} (target {TITLE_MIN}–{TITLE_MAX})", "2E")
            if not d:
                self.F("Medium", f"{loc}:seoDescription", "empty (editorial — 120–160 chars answering the buyer's worry)", "2E")
            elif not DESC_MIN <= len(d) <= DESC_MAX:
                self.F("Medium", f"{loc}:seoDescription", f"description length {len(d)} (target {DESC_MIN}–{DESC_MAX})", "2E")
            sc["seo"] = ("T" if t else "–") + "/" + ("D" if d else "–")

            faq = fm.get("faq") or []
            sc["faq"] = len(faq)
            if not faq and not retired:
                self.F("Medium", f"{loc}:faq", "no FAQs (need 3–5 visible, product-specific; FAQPage schema must match)", "2G")
            elif 0 < len(faq) < 3:
                self.F("Low", f"{loc}:faq", f"only {len(faq)} FAQ(s) (target 3–5)", "2G")

            rel = fm.get("related") or []
            if not retired:
                if len(rel) < 2:
                    self.F("Low", f"{loc}:related", f"{len(rel)} related product(s) (target 2–3)", sprint_content)
                for r in rel:
                    if r not in valid_slugs:
                        self.F("High", f"{loc}:related", f"related slug does not exist: {r}", sprint_content)

            sku = (fm.get("sku") or "").strip()
            sc["sku"] = "✓" if sku else "—"
            if not sku:
                self.F("Medium", f"{loc}:sku", "SKU missing (owner: assign per convention, e.g. ESP###)", "Sprint 0")

            price, sale = fm.get("price"), fm.get("salePrice")
            if price is None or (isinstance(price, (int, float)) and price <= 0):
                self.F("High", f"{loc}:price", "price missing or zero", "owner")
            if sale is not None and price is not None and float(sale) >= float(price):
                self.F("High", f"{loc}:salePrice", f"salePrice {sale} ≥ price {price}", "owner")
            if fm.get("bulk") and fm.get("availability") == "InStock":
                self.F("Medium", f"{loc}:availability", "bulk item marked InStock (schema/feed should say MadeToOrder/PreOrder)", "2E")

            if retired:
                new_url = f"/products/{slug}/"
                if new_url not in self.redirect_map:
                    self.F("Low", f"{loc}:retired",
                           f"retired: exclude from the build (retired: true filter) and add {new_url} → successor as a safety net", "3F")

            dp, dm = str(fm.get("datePublished") or ""), str(fm.get("dateModified") or "")
            if dp and dm and dm < dp:
                self.F("Low", f"{loc}:dateModified", f"dateModified {dm} earlier than datePublished {dp}", "2E")
                self.fix_scalar_line(e, "dateModified", json.dumps(dp), f"dateModified → {dp}")

            exp = self.categories.get(fm.get("category"))
            if exp and fm.get("categoryName") != exp:
                self.F("Low", f"{loc}:categoryName", f'"{fm.get("categoryName")}" ≠ site.json "{exp}"', "2E")
                self.fix_scalar_line(e, "categoryName", json.dumps(exp, ensure_ascii=False), f"categoryName → {exp}")

            if not fm.get("specs"):
                self.F("Low", f"{loc}:specs", "no specs (material, size, pack, madeIn, madeBy)", sprint_content)

            ol = old_links(body)
            if ol:
                self.F("Medium", loc, f"{len(ol)} old-domain link(s) in body (auto-fix via redirects map)", "3F")
                self.fix_old_links(e, "products", slug)

            gc = green_claim_hits(md_text(body) + " " + ans)
            sc["green"] = len(gc)
            if gc:
                self.F("Medium", loc, f"{len(gc)} unsubstantiated green-claim sentence(s) (CCPA/ASCI: name the material/number): "
                       + " | ".join(f'"{h}"' for h in gc[:2]), sprint_content)
            if "—" in body:
                self.F("Low", loc, "em dash in body (brand kit: none)", sprint_content)
            wv = [w for w in WIX_VOICE if w in body.lower()]
            if wv:
                self.F("Low", loc, "Wix-era voice: " + ", ".join(f'"{w}"' for w in wv), sprint_content)

            # verdict
            gaps = sum([sc.get("answer") == "—", words < PRODUCT_WORDS_MIN, len(imgs) < 3,
                        sc.get("alt", "0/0").split("/")[0] == "0", not faq, not sku, not t or not d])
            sc["verdict"] = "ready" if gaps == 0 else ("close" if gaps <= 2 else "needs work")
            self.score_products.append(sc)

    # ---- guide checks
    def check_guides(self):
        for slug, e in self.guides.items():
            fm, body = e["fm"], e["body"]
            loc = f"guides/{slug}.md"
            mig = fm.get("migration") or {}
            action = (mig.get("action") or "keep").lower()
            sc = {"guide": slug[:48], "action": action}
            text = md_text(body)
            words = wc(text)
            sc["words"] = words
            if action == "redirect":
                self.F("Info", loc, "marked redirect → 301 to /blogs/ (keep old URL in _redirects; skip content checks)", "3A")
                self.score_guides.append({**sc, "answer": "n/a", "stats": "n/a", "desc": "n/a", "cover": "n/a", "verdict": "redirect"})
                continue
            first150 = " ".join(text.split()[:150])
            has_answer = first150.count(".") + first150.count("?") >= 2
            sc["answer"] = "✓" if has_answer else "✗"
            if not has_answer:
                self.F("Medium", loc, "no self-contained answer in the first 150 words (answer block)", "3A")
            stats = len(STAT_RE.findall(text))
            density = (stats / words * 100) if words else 0
            sc["stats"] = f"{density:.1f}/100w"
            if words and density < 0.5:
                self.F("Medium", loc, f"low stat density: {stats} number/source signals in {words} words (target ≥1 per 100)", "3A")
            elif words and density < 1.0:
                self.F("Low", loc, f"stat density {density:.1f}/100w (target ≥1/100w)", "3A")
            if words < GUIDE_WORDS_MIN:
                self.F("Medium", loc, f"thin: {words} words (Sprint 3A target 400–600; merge/expand per migration.action)", "3A")
            d = (fm.get("description") or "").strip()
            if not d:
                self.F("Medium", f"{loc}:description", "empty", "3A")
                sc["desc"] = "—"
            else:
                sc["desc"] = str(len(d))
                if not DESC_MIN <= len(d) <= DESC_MAX:
                    self.F("Medium", f"{loc}:description", f"length {len(d)} (target {DESC_MIN}–{DESC_MAX}) — looks auto-truncated from the body", "3A")
                if not re.search(r"[.!?]\"?$", d) or "…" in d or "⸻" in d:
                    self.F("Low", f"{loc}:description", "description does not end cleanly (write a real one)", "3A")
            cover = (fm.get("cover") or "").strip()
            sc["cover"] = "stock" if fm.get("coverIsStock") else ("✓" if cover else "—")
            if not cover:
                self.F("Medium", f"{loc}:cover", "no cover image (1200×630 min; real photo, descriptive alt)", "3A")
            if fm.get("coverIsStock"):
                self.F("Low", f"{loc}:cover", "stock cover (design rule: real photography only)", "3A")
            if not fm.get("author"):
                self.F("Medium", f"{loc}:author", "no author (byline + Person schema)", "3A")
            for k in ("datePublished", "dateModified"):
                if not fm.get(k):
                    self.F("Medium", f"{loc}:{k}", "missing", "3A")
            ol = old_links(body)
            if ol:
                self.F("Medium", loc, f"{len(ol)} old-domain link(s) in body", "3F")
                self.fix_old_links(e, "guides", slug)
            gc = green_claim_hits(text)
            if gc:
                self.F("Medium", loc, f"{len(gc)} unsubstantiated green-claim sentence(s): " + " | ".join(f'"{h}"' for h in gc[:2]), "3A")
            if "—" in body:
                self.F("Low", loc, "em dashes in body (brand kit: none)", "3A")
            if action == "merge":
                self.F("Info", loc, f"marked merge: {mig.get('note','')}", "3A")
            gaps = sum([not has_answer, density < 1.0, words < GUIDE_WORDS_MIN, not d or not DESC_MIN <= len(d) <= DESC_MAX, not cover])
            sc["verdict"] = "ready" if gaps == 0 else ("close" if gaps <= 2 else "needs work")
            self.score_guides.append(sc)

    # ---- page checks
    def check_pages(self):
        for slug, e in self.pages.items():
            fm, body = e["fm"], e["body"]
            loc = f"pages/{slug}.md"
            t = (fm.get("title") or "").strip()
            d = (fm.get("description") or "").strip()
            if not t:
                self.F("High", f"{loc}:title", "missing title", "3A-3E")
            elif not TITLE_MIN <= len(t) <= TITLE_MAX:
                self.F("Medium", f"{loc}:title", f"title length {len(t)} (target {TITLE_MIN}–{TITLE_MAX})", "3A-3E")
            if slug not in ("terms", "payment-request"):
                if not d:
                    self.F("Medium", f"{loc}:description", "empty", "3A-3E")
                elif not DESC_MIN <= len(d) <= DESC_MAX:
                    self.F("Medium", f"{loc}:description", f"length {len(d)} (target {DESC_MIN}–{DESC_MAX})", "3A-3E")
            ol = old_links(body)
            if ol:
                self.F("Medium", loc, f"{len(ol)} old-domain link(s) in body", "3F")
                self.fix_old_links(e, "pages", slug)
            if not fm.get("h1") and not re.search(r"^# ", body, re.M) and slug not in ("terms", "payment-request", "sale"):
                self.F("Low", loc, "no H1 recorded (define in the Astro template)", "1B")
            gc = green_claim_hits(md_text(body))
            if gc:
                self.F("Medium", loc, f"{len(gc)} unsubstantiated green-claim sentence(s): " + " | ".join(f'"{h}"' for h in gc[:2]), "3A-3E")
            if any(k in body for k in ("AI-GENERATED", "gemini-generated")):
                self.F("High", loc, "references a retired AI-generated image (must not ship)", "1D/3B")
            wv = [w for w in WIX_VOICE if w in body.lower()]
            if wv:
                self.F("Low", loc, "Wix-era voice: " + ", ".join(f'"{w}"' for w in wv), "3A-3E")

    # ---- data checks
    def check_data(self):
        if not self.site:
            self.F("High", "site.json", "missing — the canonical NAP/entity record", "2E")
            return
        a = self.site.get("address", {})
        canonical = norm_nap(f'{a.get("streetAddress","")}, {a.get("addressLocality","")}, {a.get("addressRegion","")} {a.get("postalCode","")}')
        contact = self.pages.get("contact")
        if contact:
            body = contact["body"]
            m = re.search(r"Address(.*?)(?:\[|mailto:)", body, re.S)
            if not m and canonical.lower() not in norm_nap(md_text(body)).lower():
                # Contact page address is rendered from site.json by the template, not stored in contact.md.
                # NAP is checked on the built page instead (Mode B), so no finding here.
                pass
            else:
                blob = norm_nap(md_text(m.group(1))) if m else norm_nap(md_text(body))
            if not m and canonical.lower() not in norm_nap(md_text(body)).lower():
                blob = None
            if blob is None:
                pass
            elif canonical.lower() in blob.lower():
                if canonical not in blob:
                    self.F("High", "pages/contact.md", "NAP drift vs site.json (case/punctuation) — use the canonical block byte-identically", "3E")
            else:
                self.F("High", "pages/contact.md", f"NAP does not match site.json ({canonical[:60]}…)", "3E")
            if "Happy Pencils" in body:
                self.F("Medium", "pages/contact.md", 'legacy name "Happy Pencils" shown as the business name (entity: Eco Happy · legalName Araatrika)', "3E")
        if self.site.get("email_new_TODO"):
            self.F("Info", "site.json", f"email TODO: {self.site['email_new_TODO']}", "Sprint 0")
        fj = self.paths.get("faq_json")
        if fj:
            try:
                faqs = json.load(open(fj, encoding="utf-8"))
                legacy = sum(1 for q in faqs if "Happy Pencils" in json.dumps(q))
                if legacy:
                    self.F("Medium", "faq.json", f'{legacy}/{len(faqs)} FAQs name "Happy Pencils" and plug products generically — replace with buyer questions per product/category', "2G")
            except Exception as e:
                self.F("High", "faq.json", f"invalid JSON: {e}", "2G")
        d = self.paths.get("data")
        pj = os.path.join(d, "partners.json") if d else None
        if pj and os.path.exists(pj):
            try:
                partners = json.load(open(pj, encoding="utf-8"))
                unv = [p["name"] for p in partners if "verify" in p.get("name", "").lower()]
                if unv:
                    self.F("Low", "partners.json", "unverified partner name(s): " + ", ".join(unv), "Sprint 0")
                self.F("Info", "partners.json", f"{len(partners)} partner logos — display permission unconfirmed for all (Sprint 0 decision)", "Sprint 0")
            except Exception as e:
                self.F("High", "partners.json", f"invalid JSON: {e}", "3C")

    # ---- redirect checks
    def check_redirects(self):
        if not self.redirects:
            self.F("Critical", "_redirects", "no redirects file — every Wix URL will 404 at cutover", "3F")
            return
        valid_targets = {"/", "/shop/", "/blogs/", "/gifting/", "/about/", "/contact/", "/faq/"}  # guides live at /blogs/ since 18 Sep 2026 (was /learn/)
        for s, e in self.products.items():
            valid_targets.add(f"/shop/{s}/")
        for s, e in self.guides.items():
            valid_targets.add(f"/blogs/{s}/")
        for s, e in self.pages.items():
            nu = e["fm"].get("newUrl")
            if nu:
                valid_targets.add(nu)
        for c in self.site.get("categories", []):
            valid_targets.add(c.get("url"))
        # coverage
        cov = {"products": [0, 0], "guides": [0, 0], "pages": [0, 0]}
        for kind, store in (("products", self.products), ("guides", self.guides), ("pages", self.pages)):
            for slug, e in store.items():
                mig = e["fm"].get("migration") or {}
                old = mig.get("oldUrl")
                if not old:
                    continue
                cov[kind][1] += 1
                p = url_path(old).rstrip("/") or "/"
                if p == "/" and kind == "pages":
                    cov[kind][0] += 1  # host rule covers root
                    continue
                if p in self.redirect_map or (p + "/") in self.redirect_map:
                    cov[kind][0] += 1
                    dst = self.redirect_map.get(p) or self.redirect_map.get(p + "/")
                    expected = {"products": f"/shop/{slug}/", "guides": f"/blogs/{slug}/", "pages": e["fm"].get("newUrl")}[kind]
                    if kind == "products" and e["fm"].get("retired"):
                        expected = None  # successor is fine
                    if expected and dst != expected and not (kind == "guides" and (mig.get("action") == "redirect")):
                        self.F("Medium", f"_redirects ({p})", f"redirects to {dst}, content says {expected}", "3F")
                else:
                    sev = "High" if kind in ("products", "guides") else "Medium"
                    self.F(sev, f"{kind}/{slug}.md", f"old URL {p} has no redirect line", "3F")
        self.coverage = cov
        # targets + chains
        sources = set(self.redirect_map)
        for src, dst, status, n in self.redirects:
            if dst.startswith("http"):
                continue
            base = dst.split("?")[0]
            if ":splat" in base or "*" in base:
                pass  # wildcard target, cannot be resolved statically
            elif base not in valid_targets:
                sev = "High" if base.startswith(("/shop/", "/blogs/")) else "Medium"
                self.F(sev, f"_redirects:{n}", f"target {dst} not found in content collections (would 404)", "3F")
            if base in sources and self.redirect_map.get(base) != base:
                self.F("Medium", f"_redirects:{n}", f"redirect chain: {src} → {dst} → {self.redirect_map.get(base)}", "3F")
            if status.rstrip("!") not in ("301", "302", "200", "404"):
                self.F("Low", f"_redirects:{n}", f"unusual status {status}", "3F")

    # ---- assets
    def check_assets(self):
        aw = self.paths.get("assets_web")
        if not aw:
            self.F("Medium", "assets-web", "no web assets folder found", "2F")
            return
        big = []
        for root, _, files in os.walk(aw):
            for f in files:
                if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".avif")):
                    p = os.path.join(root, f)
                    sz = os.path.getsize(p)
                    if sz > ASSET_MAX_BYTES:
                        big.append((sz, os.path.relpath(p, aw)))
        if big:
            big.sort(reverse=True)
            self.F("Medium", "assets-web", f"{len(big)} web image(s) > 500 KB — largest: " + "; ".join(f"{p} ({s//1024} KB)" for s, p in big[:4]), "2F")
        prod_dir = os.path.join(aw, "products")
        if os.path.isdir(prod_dir):
            for slug, e in self.products.items():
                folder = os.path.join(prod_dir, slug)
                if os.path.isdir(folder):
                    n_files = len([f for f in os.listdir(folder) if not f.startswith(".")])
                    n_fm = len(e["fm"].get("images") or [])
                    if n_files != n_fm:
                        self.F("Low", f"products/{slug}.md:images", f"{n_fm} images in frontmatter vs {n_files} files in assets-web", "2F")
        for bad in ("home-banner-AI-GENERATED-gemini", "home-impact-infographic-gemini-generated"):
            hits = glob.glob(os.path.join(aw, "**", bad + "*"), recursive=True)
            if hits:
                self.F("Info", "assets-web", f"retired AI-generated asset still in package: {os.path.basename(hits[0])} (never ship)", "1D/3B")

    # ---- events (workshops) — only when the collection exists
    def check_events(self):
        c = self.paths.get("content")
        files = sorted(glob.glob(os.path.join(c, "events", "*.md"))) if c else []
        if not files:
            self.F("Info", "events/", "no events collection yet (workshops — Sprint 3H)", "3H")
            return
        from datetime import date
        today = date.today().isoformat()
        for p in files:
            raw = read(p)
            fm_src, body = split_frontmatter(raw)
            loc = f"events/{os.path.basename(p)}"
            try:
                fm = parse_fm(fm_src)
            except FrontmatterError as fe:
                self.F("Critical", loc, f"invalid YAML frontmatter: {fe.args[0][0]}", "3H")
                continue
            sd, ed = str(fm.get("startDate") or ""), str(fm.get("endDate") or "")
            if not sd:
                self.F("High", loc, "no startDate (required for Event schema)", "3H")
            elif "+05:30" not in sd and "T" in sd:
                self.F("Medium", f"{loc}:startDate", "no +05:30 offset (IST) on startDate", "3H")
            if sd and not ed:
                self.F("Low", f"{loc}:endDate", "missing endDate", "3H")
            status = str(fm.get("status") or "scheduled").lower()
            if sd and sd[:10] < today and not fm.get("past") and status == "scheduled":
                self.F("Medium", loc, f"startDate {sd[:10]} is past but session still listed as upcoming", "3H")
            if fm.get("online"):
                self.F("Info", loc, "online session: page is fine, but no Google event rich result expected", "3H")
            elif not (fm.get("venue") or fm.get("location")):
                self.F("High", loc, "no venue/location (Event schema requires a physical Place)", "3H")
            if fm.get("price") is None:
                self.F("Medium", f"{loc}:price", "no price (use 0 for free; owner-owned)", "3H")
            if not fm.get("capacity"):
                self.F("Low", f"{loc}:capacity", "no capacity (seat count is owner-owned)", "3H")
            if not fm.get("image"):
                self.F("Medium", f"{loc}:image", "no image", "3H")
            elif not (fm.get("imageAlt") or "").strip():
                self.F("Medium", f"{loc}:imageAlt", "image without alt", "3H")
            d = (fm.get("description") or "").strip()
            if not DESC_MIN <= len(d) <= DESC_MAX:
                self.F("Medium", f"{loc}:description", f"description length {len(d)} (target {DESC_MIN}–{DESC_MAX})", "3H")
            aud = " ".join(str(x) for x in (fm.get("audience") or [])) + " " + str(fm.get("ageGroup") or "")
            if re.search(r"kid|child|school|student|\b\d{1,2}\s*[-–]\s*\d{1,2}\b", aud, re.I) and not fm.get("photoConsent"):
                self.F("Medium", loc, "session involves children: add photoConsent note (written parental consent)", "3H")
            gc = green_claim_hits(md_text(body))
            if gc:
                self.F("Medium", loc, f"{len(gc)} unsubstantiated green-claim sentence(s)", "3H")

    def run(self):
        self.load()
        if not self.paths.get("content"):
            return
        self.check_events()
        self.check_products()
        self.check_guides()
        self.check_pages()
        self.check_data()
        self.check_redirects()
        self.check_assets()


# ─────────────────────────────── Mode B ────────────────────────────────
def visible_text(h):
    body = h[h.find("<body"):] if "<body" in h else h
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip()


def check_html(dist, base_url, F, shop_category_slugs=None):
    pages = sorted(glob.glob(os.path.join(dist, "**", "*.html"), recursive=True))
    nap_street = None
    for p in pages:
        rel = "/" + os.path.relpath(p, dist).replace(os.sep, "/")
        rel = rel.replace("/index.html", "/") if rel.endswith("/index.html") else rel
        h = read(p)
        noindex = bool(re.search(r'<meta\s+name=["\']robots["\']\s+content=["\'][^"\']*noindex', h, re.I))
        if noindex:
            continue
        m = re.search(r"<title>(.*?)</title>", h, re.S)
        if not m:
            F("High", rel, "missing <title>", "1B")
        else:
            t = html.unescape(m.group(1).strip())
            if not TITLE_MIN <= len(t) <= TITLE_MAX:
                F("Medium", rel, f"title length {len(t)} (target {TITLE_MIN}–{TITLE_MAX})", "2E")
        m = re.search(r'<meta\s+name=["\']description["\']\s+content="(.*?)"', h, re.S)
        if not m:
            F("High", rel, "missing meta description", "2E")
        else:
            d = html.unescape(m.group(1).strip())
            if not DESC_MIN <= len(d) <= DESC_MAX:
                F("Medium", rel, f"description length {len(d)} (target {DESC_MIN}–{DESC_MAX})", "2E")
        if not re.search(r'<link\s+rel=["\']canonical["\']', h):
            F("High", rel, "missing canonical", "1B")
        if "og:image" in h and not all(x in h for x in ("og:image:width", "og:image:height", "og:image:alt")):
            F("Low", rel, "og:image missing width/height/alt", "2E")
        if "og:title" not in h:
            F("Medium", rel, "missing OpenGraph tags", "2E")
        n_h1 = len(re.findall(r"<h1[\s>]", h))
        if n_h1 != 1:
            F("High", rel, f"expected exactly one H1, found {n_h1}", "1B")
        prev = 0
        for x in re.finditer(r"<h([1-6])[\s>]", h):
            lv = int(x.group(1))
            if prev and lv > prev + 1:
                F("Low", rel, f"heading skips h{prev}->h{lv}", "1B")
            prev = lv
        text = visible_text(h)
        types, blobs = set(), []
        for b in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            try:
                data = json.loads(b.group(1))
            except Exception as ex:
                F("Critical", rel, f"invalid JSON-LD: {ex}", "2E")
                continue
            blob = json.dumps(data)
            blobs.append(data)
            for tt in re.findall(r'"@type"\s*:\s*"([^"]+)"', blob):
                types.add(tt)
            for tt_arr in re.findall(r'"@type"\s*:\s*\[([^\]]*)\]', blob):
                types.update(re.findall(r'"([^"]+)"', tt_arr))
        SHOP_CATEGORY_SLUGS = shop_category_slugs or set()
        shop_seg = rel[len("/shop/"):].strip("/") if rel.startswith("/shop/") else ""
        is_product = rel.startswith("/shop/") and rel != "/shop/" and shop_seg not in SHOP_CATEGORY_SLUGS
        is_guide = rel.startswith("/blogs/") and rel != "/blogs/"
        if is_product:
            if "Product" not in types:
                F("High", rel, "product page without Product schema", "2E")
            else:
                for data in blobs:
                    blob = json.dumps(data)
                    if '"Product"' not in blob:
                        continue
                    for fld in ("name", "image", "offers", "sku", "brand", "description"):
                        if f'"{fld}"' not in blob:
                            F("High" if fld in ("name", "image", "offers") else "Medium", rel, f"Product schema missing {fld}", "2E")
                    prices = re.findall(r'"price"\s*:\s*"?([\d.]+)"?', blob)
                    vis = re.findall(r"₹\s?([\d,]+(?:\.\d+)?)", text)
                    if prices and vis:
                        sp = float(prices[0])
                        vp = [float(v.replace(",", "")) for v in vis[:4]]
                        if sp not in vp:
                            F("Critical", rel, f"Product schema price {sp} not among visible prices {vp}", "owner")
                    if '"availability"' not in blob:
                        F("High", rel, "Product offers missing availability", "2E")
            if "BreadcrumbList" not in types:
                F("Medium", rel, "missing BreadcrumbList", "2E")
        if is_guide:
            if "Article" not in types:
                F("High", rel, "guide without Article schema", "2E")
            else:
                for data in blobs:
                    blob = json.dumps(data)
                    if '"Article"' in blob:
                        for fld in ("headline", "datePublished", "dateModified", "author", "image", "publisher"):
                            if f'"{fld}"' not in blob:
                                F("High" if fld != "dateModified" else "Medium", rel, f"Article schema missing {fld}", "2E")
                        if '"author"' in blob and '"sameAs"' not in blob:
                            F("Low", rel, "author Person lacks sameAs", "2E")
            if "BreadcrumbList" not in types:
                F("Medium", rel, "missing BreadcrumbList", "2E")
        if rel.startswith("/workshops/") and rel not in ("/workshops/", "/workshops/past/"):
            if not ({"Event", "EducationEvent"} & types):
                F("High", rel, "workshop page without Event schema", "3H")
            else:
                blob = json.dumps(blobs)
                for fld in ("name", "startDate", "location"):
                    if f'"{fld}"' not in blob:
                        F("High", rel, f"Event schema missing required {fld}", "3H")
                for fld in ("offers", "eventStatus", "image", "organizer", "endDate"):
                    if f'"{fld}"' not in blob:
                        F("Medium", rel, f"Event schema missing recommended {fld}", "3H")
                if '"offers"' in blob and '"validFrom"' not in blob:
                    F("Low", rel, "Event offers missing validFrom", "3H")
        if rel == "/":
            if not ({"Organization", "LocalBusiness", "Store", "OnlineStore"} & types):
                F("High", rel, "home without Organization/LocalBusiness schema", "2E")
            for fld in ("telephone", "geo", "hasMap", "address"):
                if not any(f'"{fld}"' in json.dumps(b) for b in blobs):
                    F("Medium", rel, f"LocalBusiness schema missing {fld}", "2E")
        for im in re.finditer(r"<img\b[^>]*>", h, re.I):
            tag = im.group(0)
            alt = re.search(r'alt="(.*?)"', tag)
            if "alt=" not in tag or (alt and not alt.group(1).strip()):
                F("Medium", rel, "image missing/empty alt", "2F")
                break
        for a in re.finditer(r'<a\b[^>]*href="https?://[^"]*"[^>]*>', h, re.I):
            tag = a.group(0)
            if "ecohappy.in" in tag:
                continue
            if 'target="_blank"' in tag and "noopener" not in tag:
                F("Medium", rel, "external target=_blank missing rel=noopener", "1B")
                break
        head = h[:h.find("</head>")]
        for s in re.finditer(r'<script\b[^>]*src="[^"]*"[^>]*>', head, re.I):
            if "async" not in s.group(0) and "defer" not in s.group(0) and "type=\"module\"" not in s.group(0):
                F("Low", rel, "render-blocking script in <head>", "design")
        if "checkout.razorpay.com" in head:
            F("Medium", rel, "Razorpay checkout.js loaded in <head> (design rule: load on click)", "design")
        if any(k in h for k in ("AI-GENERATED", "gemini-generated")):
            F("High", rel, "ships a retired AI-generated image", "1D/3B")
    rb = os.path.join(dist, "robots.txt")
    if os.path.exists(rb):
        r = read(rb)
        for block in re.split(r"(?=User-agent:)", r):
            ua = re.search(r"User-agent:\s*(\S+)", block)
            if ua and ua.group(1) in AI_BOTS and re.search(r"Disallow:\s*/\s*$", block, re.M):
                F("High", "robots.txt", f"AI search bot {ua.group(1)} is Disallowed", "3F")
        if "Sitemap:" not in r:
            F("Low", "robots.txt", "no Sitemap: line", "3F")
    else:
        F("High", "robots.txt", "missing from dist/", "3F")
    if not (os.path.exists(os.path.join(dist, "sitemap-index.xml")) or os.path.exists(os.path.join(dist, "sitemap.xml"))):
        F("High", "sitemap", "no sitemap-index.xml / sitemap.xml in dist/ (enable @astrojs/sitemap)", "3F")
    if not os.path.exists(os.path.join(dist, "llms.txt")):
        F("Low", "llms.txt", "missing (harmless, aids agent discovery)", "3F")
    if base_url:
        for path in ("/robots.txt", "/sitemap-index.xml"):
            try:
                with urllib.request.urlopen(base_url.rstrip("/") + path, timeout=10) as r:
                    if r.status != 200:
                        F("High", path, f"live returns {r.status}", "3F")
            except Exception as ex:
                F("High", path, f"live fetch failed: {ex}", "3F")
    return len(pages)


# ─────────────────────────────── output ────────────────────────────────
def print_scorecards(a):
    print("\n## Citability scorecard — products")
    print("| Product | Answer | Words | Imgs | Alt | ≥800px | FAQ | SKU | SEO T/D | Green | Verdict |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for s in a.score_products:
        print(f"| {s['product']} | {s.get('answer','—')} | {s.get('words',0)} | {s.get('imgs',0)} | {s.get('alt','—')} | "
              f"{s.get('800px','—')} | {s.get('faq',0)} | {s.get('sku','—')} | {s.get('seo','–/–')} | {s.get('green',0)} | {s.get('verdict','')} |")
    print("\n## Citability scorecard — guides")
    print("| Guide | Action | Answer block | Words | Stats | Desc len | Cover | Verdict |")
    print("|---|---|---|---|---|---|---|---|")
    for s in a.score_guides:
        print(f"| {s['guide']} | {s.get('action','')} | {s.get('answer','')} | {s.get('words',0)} | {s.get('stats','')} | "
              f"{s.get('desc','')} | {s.get('cover','')} | {s.get('verdict','')} |")
    if hasattr(a, "coverage"):
        c = a.coverage
        print(f"\n## Redirect coverage: products {c['products'][0]}/{c['products'][1]} · guides {c['guides'][0]}/{c['guides'][1]} · pages {c['pages'][0]}/{c['pages'][1]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--package", required=True, help="migration package root or Astro repo root")
    ap.add_argument("--dist", help="built site (Mode B)")
    ap.add_argument("--base-url", default="", help="live site for a few probes (Mode B)")
    ap.add_argument("--scorecard", action="store_true")
    ap.add_argument("--json")
    ap.add_argument("--fix", action="store_true", help="apply mechanical fixes (seoTitle pattern, image dims, dateModified, categoryName, old links)")
    args = ap.parse_args()

    a = Audit(os.path.abspath(os.path.expanduser(args.package)), fix=args.fix)
    a.run()
    n_html = 0
    if args.dist:
        # Non-category shop listing pages (not products, not category pages) live here.
        # Update this set if a new /shop/<slug>/ listing page is added that is not a product.
        SHOP_LISTING_SLUGS = {"all-products"}
        n_html = check_html(
            os.path.abspath(os.path.expanduser(args.dist)), args.base_url, a.F,
            set(a.categories.keys()) | SHOP_LISTING_SLUGS,
        )

    a.findings.sort(key=lambda x: (SEV_ORDER.get(x[0], 9), x[1]))
    counts = defaultdict(int)
    for sev, loc, msg, sprint in a.findings:
        counts[sev] += 1
        print(f"{sev} | {loc} | {msg} | {sprint}")
    print(f"\nTOTAL: {len(a.findings)} findings — " + ", ".join(f"{k} {counts[k]}" for k in SEV_ORDER if counts[k]))
    print(f"Scope: {len(a.products)} products · {len(a.guides)} guides · {len(a.pages)} pages · {len(a.redirects)} redirect lines"
          + (f" · {n_html} built HTML pages" if args.dist else ""))
    if a.fixes:
        label = "APPLIED" if args.fix else "PROPOSED (re-run with --fix to apply)"
        print(f"\nMechanical fixes {label}: {len(a.fixes)}")
        for state, path, note in a.fixes[:60]:
            print(f"  {state} {path}: {note}")
        if len(a.fixes) > 60:
            print(f"  … and {len(a.fixes)-60} more")
    if args.scorecard:
        print_scorecards(a)
    if args.json:
        out = {"findings": [dict(zip(("severity", "location", "message", "sprint"), f)) for f in a.findings],
               "fixes": [dict(zip(("state", "path", "note"), f)) for f in a.fixes],
               "scorecard_products": a.score_products, "scorecard_guides": a.score_guides,
               "coverage": getattr(a, "coverage", {}), "counts": dict(counts)}
        with open(os.path.expanduser(args.json), "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1, ensure_ascii=False)
    print("Reminder: run the deploy-freshness + git-pipeline probes and the manual checks (skill STEP 0/2).")


if __name__ == "__main__":
    sys.exit(main())
