#!/usr/bin/env python3
"""WCAG contrast checker for the Eco Happy token system.
  python3 contrast.py '#005018' '#f7f8ee'     -> ratio + AA/AAA verdicts
  python3 contrast.py --css path/to/tokens.css -> list every literal hex colour + lines
  python3 contrast.py --tokens                 -> verify the approved Eco Happy pairs
"""
import re, sys

PAIRS = [  # (fg, bg, min_ratio, label)
    ("#005018", "#ffffff", 4.5, "green ink on white"),
    ("#005018", "#f7f8ee", 4.5, "green ink on paper"),
    ("#005018", "#f0f0b8", 4.5, "green ink on cream"),
    ("#005018", "#d0d870", 4.5, "green ink on lime"),
    ("#1a1a1a", "#f7f8ee", 4.5, "body ink on paper"),
    ("#1a1a1a", "#f0f0b8", 4.5, "body ink on cream"),
    ("#ffffff", "#005018", 4.5, "white on green (primary button)"),
    ("#ffffff", "#2b5336", 4.5, "white on green-deep (hover/footer)"),
    ("#ffffff", "#3f7c51", 4.5, "white on green-mid (secondary button)"),
    ("#d0d870", "#005018", 4.5, "lime text on green"),
    ("#f0f0b8", "#2b5336", 4.5, "cream text on footer"),
    ("#005018", "#f7f8ee", 3.0, "focus ring on paper"),
    ("#005018", "#d0d870", 3.0, "focus ring on lime"),
    ("#c0c858", "#ffffff", 4.5, "lime-dark as text on white (MUST FAIL — never use)"),
]


def lum(h):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--tokens":
        bad = 0
        for fg, bg, need, label in PAIRS:
            r = ratio(fg, bg)
            ok = r >= need
            expect_fail = "MUST FAIL" in label
            verdict = ("PASS" if ok else "FAIL") + (" (expected)" if expect_fail and not ok else "")
            if ok == expect_fail:
                bad += 1
            print(f"{r:5.2f}:1  need {need}  {verdict:16} {fg} on {bg}  {label}")
        sys.exit(1 if bad else 0)
    if len(sys.argv) == 3 and sys.argv[1] == "--css":
        css = open(sys.argv[2], encoding="utf-8").read()
        colors = sorted(set(re.findall(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b', css)))
        print(f"{len(colors)} literal hex colors:")
        for c in colors:
            lines = [str(i + 1) for i, l in enumerate(css.splitlines()) if c in l][:3]
            print(f"  {c}  lines {','.join(lines)}")
        sys.exit(0)
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    fg, bg = sys.argv[1], sys.argv[2]
    r = ratio(fg, bg)
    print(f"{fg} on {bg} = {r:.2f}:1")
    print(f"  AA normal text (>=4.5):  {'PASS' if r >= 4.5 else 'FAIL'}")
    print(f"  AA large/UI  (>=3.0):    {'PASS' if r >= 3.0 else 'FAIL'}")
    print(f"  AAA normal   (>=7.0):    {'PASS' if r >= 7.0 else 'FAIL'}")
    sys.exit(0 if r >= 4.5 else 2)
