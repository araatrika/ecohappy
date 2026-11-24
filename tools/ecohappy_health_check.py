#!/usr/bin/env python3
"""Eco Happy site health checker — availability, redirects (incl. the Wix URL map), images,
Razorpay chain, contact paths, events. Outputs JSON. Pure stdlib.

Usage:
  python3 ecohappy_health_check.py --base-url https://ecohappy.in \
      [--legacy https://www.happypencils.in] \
      [--redirects ~/Documents/Araatrika/files/package/netlify/_redirects --sample 15 | --all] \
      [--top-products seed-pencils-set-of-4-boxes,grow-me-kit,...] \
      [--create-order /api/create-order --verify /api/verify-payment] [--skip-payments]
Use --base-url <netlify preview URL> for rehearsal runs (host redirects are then skipped).
"""
import argparse, http.client, json, random, re, ssl, time
from datetime import datetime, timezone
from urllib.parse import urlparse

CTX = ssl.create_default_context()
UA = {"User-Agent": "ecohappy-monitor/1.0"}
SLOW_MS = 3000
BAD = {None, 404, 410, 500, 502, 503, 504}

PAGES = ["/", "/shop/", "/shop/seed-pencils-and-pens/", "/shop/notebooks-diaries-and-planners/",
         "/shop/calendars/", "/shop/festive/", "/shop/home-and-travel/", "/shop/upcycled-fabric/",
         "/shop/kits-and-seeds/", "/shop/gift-hampers/", "/learn/", "/about/", "/contact/", "/faq/",
         "/gifting/corporate/", "/gifting/seasonal/",
         "/workshops/", "/robots.txt", "/sitemap-index.xml"]
OPTIONAL = {"/workshops/"}  # only required once the events section ships
DEFAULT_TOP = ["desk-calendar-2026", "plant-me-diary-a5", "bamboo-toothbrush-set-of-2", "travel-kit",
               "seed-pencils-set-of-4-boxes", "customised-seed-pencils-100-bulk", "sunshine-hamper-2026",
               "grow-me-kit", "seed-pens-set-of-10", "mandala-books-set-with-colour-pencils"]
RAZORPAY_CDN = "https://checkout.razorpay.com/v1/checkout.js"


def req(url, method="GET", body=None, follow=False, timeout=12, read=0):
    start = time.time()
    hops = 0
    try:
        while True:
            p = urlparse(url)
            C = http.client.HTTPSConnection if p.scheme == "https" else http.client.HTTPConnection
            kw = {"context": CTX} if p.scheme == "https" else {}
            conn = C(p.netloc, timeout=timeout, **kw)
            headers = dict(UA)
            if body is not None:
                headers["Content-Type"] = "application/json"
            conn.request(method, (p.path or "/") + (("?" + p.query) if p.query else ""), body=body, headers=headers)
            r = conn.getresponse()
            loc = r.getheader("Location", "")
            data = r.read(read) if read else b""
            status = r.status
            conn.close()
            if follow and status in (301, 302, 303, 307, 308) and loc and hops < 6:
                if loc.startswith("/"):
                    loc = f"{p.scheme}://{p.netloc}{loc}"
                url, hops = loc, hops + 1
                continue
            return {"status": status, "location": loc, "final": url, "hops": hops,
                    "ms": int((time.time() - start) * 1000), "body": data.decode("utf-8", "replace")}
    except Exception as e:
        return {"status": None, "error": str(e), "ms": int((time.time() - start) * 1000), "hops": hops}


def parse_redirects(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split()
            if len(parts) >= 2 and parts[0].startswith("/") and "*" not in parts[0]:
                rows.append((parts[0], parts[1], parts[2] if len(parts) > 2 else "301", n))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", required=True)
    ap.add_argument("--legacy", default="")
    ap.add_argument("--redirects", default="")
    ap.add_argument("--sample", type=int, default=15)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--top-products", default=",".join(DEFAULT_TOP))
    ap.add_argument("--create-order", default="/api/create-order")
    ap.add_argument("--verify", default="/api/verify-payment")
    ap.add_argument("--skip-payments", action="store_true")
    a = ap.parse_args()
    base = a.base_url.rstrip("/")
    host = urlparse(base).netloc
    is_prod = host in ("ecohappy.in", "www.ecohappy.in")
    issues = {"critical": [], "high": [], "medium": [], "warning": []}
    out = {"checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "base": base,
           "mode": "live" if is_prod else "rehearsal", "pages": [], "redirects": [], "wix_redirects": [],
           "images": [], "payments": {}, "contact": {}, "events": {}, "issues": issues}
    checks = 0

    # Pages + top products
    tops = [f"/products/{s.strip()}/" for s in a.top_products.split(",") if s.strip()]
    for path in PAGES + tops:
        r = req(base + path, follow=True)
        checks += 1
        ok = r["status"] == 200
        out["pages"].append({"path": path, "status": r["status"], "ms": r["ms"], "hops": r["hops"], "ok": ok})
        if not ok:
            if path in OPTIONAL and r["status"] == 404:
                out["pages"][-1]["note"] = "events section not shipped yet"
                continue
            issues["critical"].append({"type": "page_unavailable", "path": path, "status": r["status"], "error": r.get("error", "")})
        elif r["ms"] > SLOW_MS:
            issues["warning"].append({"type": "slow", "path": path, "ms": r["ms"]})
        elif r["hops"]:
            issues["medium"].append({"type": "page_redirects", "path": path, "hops": r["hops"], "final": r["final"]})

    # 404 page
    r = req(base + "/this-page-should-not-exist-ecohappy/")
    checks += 1
    out["pages"].append({"path": "/<random-404>", "status": r["status"], "ok": r["status"] == 404})
    if r["status"] != 404:
        issues["high"].append({"type": "soft_404", "status": r["status"]})

    # Host redirects (production only)
    if is_prod:
        for src, want in (("https://www.ecohappy.in/", "https://ecohappy.in/"),
                          ("https://www.ecohappy.in/shop/", "https://ecohappy.in/shop/")):
            r = req(src)
            checks += 1
            ok = r["status"] == 301 and r["location"].rstrip("/") == want.rstrip("/")
            out["redirects"].append({"from": src, "status": r["status"], "location": r["location"], "ok": ok})
            if not ok:
                issues["critical"].append({"type": "www_redirect", "from": src, "status": r["status"], "location": r["location"]})
    if a.legacy:
        r = req(a.legacy.rstrip("/") + "/")
        checks += 1
        loc = r.get("location", "")
        swapped = "ecohappy.in" in loc
        out["redirects"].append({"from": a.legacy, "status": r["status"], "location": loc, "ok": swapped,
                                 "note": "legacy DNS already on Netlify" if swapped else "legacy still served by Wix (expected before cutover)"})
        if not swapped and is_prod:
            issues["high"].append({"type": "legacy_not_redirecting", "from": a.legacy, "status": r["status"], "location": loc})

    # Wix URL redirect table
    if a.redirects:
        rows = parse_redirects(a.redirects)
        pick = rows if a.all else random.sample(rows, min(a.sample, len(rows)))
        ok_n = 0
        for src, dst, st, n in pick:
            r1 = req(base + src)
            checks += 1
            first_ok = r1["status"] in (301, 308) and r1["location"].split("?")[0].rstrip("/").endswith(dst.rstrip("/"))
            r2 = req(base + src, follow=True)
            final_ok = r2["status"] == 200
            ok = first_ok and final_ok and r2["hops"] <= 1
            ok_n += ok
            out["wix_redirects"].append({"line": n, "from": src, "to": dst, "first": r1["status"], "location": r1.get("location", ""),
                                         "final": r2["status"], "hops": r2["hops"], "ok": ok})
            if r2["status"] in BAD or r1["status"] in BAD:
                issues["high"].append({"type": "wix_redirect_broken", "from": src, "expected": dst, "first": r1["status"], "final": r2["status"]})
            elif not first_ok:
                issues["high"].append({"type": "wix_redirect_wrong", "from": src, "expected": dst, "got": r1["status"], "location": r1.get("location", "")})
            elif r2["hops"] > 1:
                issues["medium"].append({"type": "redirect_chain", "from": src, "hops": r2["hops"]})
        out["wix_redirects_summary"] = f"{ok_n}/{len(pick)} ok ({'all' if a.all else 'sample'} of {len(rows)})"

    # Images: favicon + home og:image + first product image
    home = req(base + "/", follow=True, read=400000)
    body = home.get("body", "")
    imgs = ["/favicon.ico"]
    m = re.search(r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"', body)
    if m:
        imgs.append(m.group(1))
    for s in re.findall(r'<img[^>]+src="([^"]+)"', body)[:3]:
        imgs.append(s)
    for src in dict.fromkeys(imgs):
        url = src if src.startswith("http") else base + ("" if src.startswith("/") else "/") + src
        r = req(url, follow=True)
        checks += 1
        ok = r["status"] == 200
        out["images"].append({"url": url, "status": r["status"], "ok": ok})
        if not ok:
            issues["critical"].append({"type": "image_unavailable", "url": url, "status": r["status"]})

    # Payments
    if not a.skip_payments:
        r = req(base + a.create_order, method="POST", body="{}", read=512)
        checks += 1
        b = (r.get("body") or "").lower()
        if r["status"] == 400:
            note, ok = "credentials present — validation fired on empty body", True
        elif r["status"] == 500 and ("credential" in b or "not configured" in b):
            note, ok = "RAZORPAY_KEY_ID / RAZORPAY_KEY_SECRET missing in Netlify env", False
            issues["critical"].append({"type": "razorpay_credentials_missing", "fix": "Netlify → Site configuration → Environment variables → add both keys → Trigger deploy"})
        elif r["status"] in BAD:
            note, ok = f"function unreachable (HTTP {r['status']})", False
            issues["critical"].append({"type": "create_order_unavailable", "status": r["status"], "error": r.get("error", "")})
        else:
            note, ok = f"HTTP {r['status']} (unexpected; review)", True
            issues["warning"].append({"type": "create_order_unexpected", "status": r["status"]})
        out["payments"]["A_create_order"] = {"status": r["status"], "ok": ok, "note": note}
        r = req(base + a.verify)
        checks += 1
        ok = r["status"] == 405 or (r["status"] not in BAD and r["status"] != 200)
        out["payments"]["B_verify"] = {"status": r["status"], "ok": ok, "note": "GET → 405 expected"}
        if not ok:
            issues["critical"].append({"type": "verify_unavailable", "status": r["status"]})
        r = req(RAZORPAY_CDN, follow=True)
        checks += 1
        ok = r["status"] == 200
        out["payments"]["C_cdn"] = {"status": r["status"], "ok": ok}
        if not ok:
            issues["critical"].append({"type": "razorpay_cdn_unavailable", "status": r["status"]})

    # Contact paths
    c = req(base + "/contact/", follow=True, read=400000)
    cb = c.get("body", "")
    checks += 1
    form = bool(re.search(r"<form[^>]*(data-netlify|netlify|action=)", cb, re.I))
    wa = "wa.me/919422062333" in cb or "wa.me/message/MWIAW4NCEF6VF1" in cb
    mail = re.findall(r"mailto:([^\"?]+)", cb)
    out["contact"] = {"form": form, "whatsapp": wa, "mailto": mail}
    if c["status"] == 200 and not form:
        issues["high"].append({"type": "contact_form_missing"})
    if c["status"] == 200 and not wa:
        issues["high"].append({"type": "whatsapp_link_missing"})

    # Events (only if the section exists)
    w = req(base + "/workshops/", follow=True, read=600000)
    if w["status"] == 200:
        wb = w.get("body", "")
        links = sorted(set(re.findall(r'href="(/workshops/[^"#?]+/)"', wb)))[:10]
        out["events"]["listed"] = len(links)
        now = datetime.now(timezone.utc).date().isoformat()
        for link in links:
            r = req(base + link, follow=True, read=600000)
            checks += 1
            eb = r.get("body", "")
            has_schema = '"Event"' in eb or '"EducationEvent"' in eb
            start = re.search(r'"startDate"\s*:\s*"([^"]+)"', eb)
            status = re.search(r'"eventStatus"\s*:\s*"([^"]+)"', eb)
            avail = re.search(r'"availability"\s*:\s*"([^"]+)"', eb)
            row = {"path": link, "status": r["status"], "schema": has_schema,
                   "startDate": start.group(1) if start else None,
                   "eventStatus": status.group(1) if status else None,
                   "availability": avail.group(1) if avail else None}
            out["events"].setdefault("pages", []).append(row)
            if r["status"] != 200:
                issues["high"].append({"type": "event_page_unavailable", **row})
            elif not has_schema:
                issues["medium"].append({"type": "event_schema_missing", "path": link})
            elif start and start.group(1)[:10] < now and "Past" not in wb and "past" not in link:
                issues["medium"].append({"type": "past_event_still_listed_as_upcoming", "path": link, "startDate": start.group(1)})
            if start and not avail:
                issues["medium"].append({"type": "event_offer_availability_missing", "path": link})

    out["summary"] = {"checks": checks, **{k: len(v) for k, v in issues.items()},
                      "status": "CRITICAL" if issues["critical"] else ("ISSUES" if issues["high"] or issues["medium"] else "HEALTHY")}
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
