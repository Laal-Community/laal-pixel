"""Convert the Laal Pixel bitmap sources (glyphs.py, latin.py, latin_ext.py)
into a UFO (sources/LaalPixel-Regular.ufo), which fontmake builds.

The bitmap tables are the true sources; the UFO is regenerated from them and
committed so the standard Google Fonts toolchain can build the font.
Pixels are merged into one outline per connected shape (no overlaps).
"""
import os
import shutil
import sys

import ufoLib2
from fontTools.agl import UV2AGL

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from glyphs import SK, LETTERS, MARKS  # noqa: E402
from latin import LATIN  # noqa: E402
from latin_ext import EXT, COMBINING, combining_rows  # noqa: E402

VERSION = (1, 0)         # 1.000 (Google Fonts needs >= 1.000)
PX = 100                 # units per pixel
UPM = 12 * PX
BASE_ROW = 8             # row that sits on the baseline
ASC, DESC = 1200, -300   # rows -3 .. 11 (GF: total >= 120% of UPM)
REPO = "https://github.com/Laal-Community/laal-pixel"


# ---------------------------------------------------------------- bitmaps
def grid(rows):
    if not rows:
        return set(), 3
    w = max(len(s) for s in rows.values())
    return {(r, c) for r, s in rows.items() for c, ch in enumerate(s) if ch == "#"}, w


def add_dots(cells, anchor, n, where):
    r, c = anchor
    if n == "H":
        pts = [(r - 2, c + 1), (r - 1, c), (r, c), (r, c + 1)]
    elif n == 1:
        pts = [(r, c)]
    elif n == 2:
        pts = [(r, c - 1), (r, c + 1)]
    elif where == "A":
        pts = [(r - 1, c), (r, c - 1), (r, c + 1)]
    else:
        pts = [(r, c - 1), (r, c + 1), (r + 1, c)]
    return cells | set(pts)


def compose(sk_name, dots):
    sk = SK[sk_name]
    cells, w = grid(sk["rows"])
    if dots:
        where, n = dots
        cells = add_dots(cells, sk[where], n, where[0])
    minc = min(c for _, c in cells)
    if minc < 0:
        cells = {(r, c - minc) for r, c in cells}
        w -= minc
    return cells, max(w, max(c for _, c in cells) + 1)


# ---------------------------------------------------------------- outlines
def trace(cells, dx):
    """Merge pixel cells into closed contours (clockwise outer, TrueType style)."""
    edges = {}
    def add(a, b):
        if (b, a) in edges:
            del edges[(b, a)]
        else:
            edges[(a, b)] = True
    for r, c in cells:
        x0, y0 = c + dx, BASE_ROW - r
        x1, y1 = x0 + 1, y0 + 1
        add((x0, y0), (x0, y1)); add((x0, y1), (x1, y1))
        add((x1, y1), (x1, y0)); add((x1, y0), (x0, y0))
    out = {}
    for a, b in edges:
        out.setdefault(a, []).append(b)
    contours = []
    while out:
        start = next((k for k, v in out.items() if len(v) == 1), next(iter(out)))
        pts, cur, prev_dir = [start], start, None
        while True:
            nexts = out[cur]
            if len(nexts) == 1:
                nxt = nexts[0]
            else:  # pinch point: turn right so diagonal pixels stay separate shapes
                def score(p):
                    d = (p[0] - cur[0], p[1] - cur[1])
                    right = (prev_dir[1], -prev_dir[0])
                    return 0 if d == right else (1 if d == prev_dir else 2)
                nxt = min(nexts, key=score)
            nexts.remove(nxt)
            if not nexts:
                del out[cur]
            prev_dir = (nxt[0] - cur[0], nxt[1] - cur[1])
            cur = nxt
            if cur == start:
                break
            pts.append(cur)
        # drop collinear points
        simp = []
        n = len(pts)
        for i, p in enumerate(pts):
            a, b = pts[i - 1], pts[(i + 1) % n]
            if (p[0] - a[0]) * (b[1] - p[1]) - (p[1] - a[1]) * (b[0] - p[0]) != 0:
                simp.append(p)
        contours.append([(x * PX, y * PX) for x, y in simp])
    return contours


def draw(glyph, cells, width, lpad):
    pen = glyph.getPen()
    if not cells:
        glyph.width = 0
        return
    for contour in trace(cells, lpad):
        pen.moveTo(contour[0])
        for p in contour[1:]:
            pen.lineTo(p)
        pen.closePath()
    glyph.width = (width + lpad) * PX


def gname(cp):
    n = UV2AGL.get(cp)
    if n and not n.startswith("afii") and 0x0600 > cp or (n and 0x2000 <= cp < 0x2200 and not n.startswith("afii")):
        return n
    return "uni%04X" % cp


# ---------------------------------------------------------------- build
def main():
    ufo = ufoLib2.Font()
    order, cats, fea_pairs = [], {}, {"isol": [], "init": [], "medi": [], "fina": []}

    def new(name, cp=None):
        g = ufo.newGlyph(name)
        if cp is not None:
            g.unicodes = [cp] if isinstance(cp, int) else cp
        order.append(name)
        return g

    nd = {(r, c) for r in range(1, 9) for c in range(4) if r in (1, 8) or c in (0, 3)}
    draw(new(".notdef"), nd, 4, 1)
    new("space", [0x20, 0xA0]).width = 3 * PX
    new("uni200C", 0x200C).width = 0
    new("uni200D", 0x200D).width = 0

    # Arabic letters with contextual forms
    for cp, forms in LETTERS.items():
        base = "uni%04X" % cp
        for form, (sk, dots) in forms.items():
            name = base if form == "isol" else f"{base}.{form}"
            cells, w = compose(sk, dots)
            draw(new(name, cp if form == "isol" else None), cells, w, 0 if form in ("init", "medi") else 1)
            cats[name] = "base"
            if form != "isol":
                fea_pairs[form].append((base, name))

    # Persian digits / punctuation, Latin, extensions
    tables = list(MARKS.items())
    tables += [(ord(ch), rows) for ch, rows in LATIN.items() if ord(ch) not in MARKS]
    tables += [(ord(ch), rows) for ch, rows in EXT.items()]
    seen = set()
    for cp, rows in tables:
        if cp in seen:
            continue
        seen.add(cp)
        name = gname(cp)
        cells, w = grid(rows)
        draw(new(name, cp), cells, w, 1)
        cats[name] = "base"

    # combining marks: zero width, drawn over the preceding letter (5 px wide + 1 px gap)
    for cp, acc in COMBINING.items():
        rows = combining_rows(acc)
        cells, w = grid(rows)
        name = "uni%04X" % cp
        dx = -6 + 1 + (5 - w + 1) // 2
        if acc == "ogonek":
            dx = -6 + 1 + 5 - w
        draw(new(name, cp), cells, w, dx)
        ufo[name].width = 0
        cats[name] = "mark"
    # Arabic hamza above (U+0654)
    hz = {(0, 1), (1, 0), (2, 0), (2, 1)}
    g = new("uni0654", 0x0654)
    draw(g, {(r + 2, c) for r, c in hz}, 2, -2)
    g.width = 0
    cats["uni0654"] = "mark"

    # ---- features
    fea = ["languagesystem DFLT dflt;", "languagesystem arab dflt;", "languagesystem latn dflt;", ""]
    for feat, pairs in fea_pairs.items():
        fea.append(f"feature {feat} {{")
        fea += [f"    sub {a} by {b};" for a, b in pairs]
        fea.append(f"}} {feat};")
    top = [n for n, cp in ((f"uni{c:04X}", c) for c in COMBINING) if cp not in (0x0326, 0x0327, 0x0328)]
    fea += ["", "@SoftDotted = [i j];", "@Dotless = [dotlessi uni0237];", "@TopMarks = [%s];" % " ".join(top),
            "feature ccmp {", "    sub @SoftDotted' @TopMarks by @Dotless;", "} ccmp;"]
    ufo.features.text = "\n".join(fea) + "\n"
    ufo.lib["public.openTypeMeta"] = {"dlng": ["Arab", "Latn"], "slng": ["Arab", "Latn"]}
    ufo.lib["public.glyphOrder"] = order
    ufo.lib["public.openTypeCategories"] = cats

    # ---- font info
    i = ufo.info
    i.familyName = "Laal Pixel"
    i.styleName = "Regular"
    i.styleMapFamilyName = "Laal Pixel"
    i.styleMapStyleName = "regular"
    i.versionMajor, i.versionMinor = VERSION
    i.unitsPerEm = UPM
    i.ascender, i.descender = ASC, DESC
    i.xHeight, i.capHeight = 5 * PX, 7 * PX
    i.copyright = f"Copyright 2026 The Laal Pixel Project Authors ({REPO})"
    i.openTypeNameDesigner = "Laal Community"
    i.openTypeNameDesignerURL = "https://github.com/Laal-Community"
    i.openTypeNameManufacturer = "Laal Community"
    i.openTypeNameManufacturerURL = "https://github.com/Laal-Community"
    i.openTypeNameLicense = ("This Font Software is licensed under the SIL Open Font License, Version 1.1. "
                             "This license is available with a FAQ at: https://openfontlicense.org")
    i.openTypeNameLicenseURL = "https://openfontlicense.org"
    i.openTypeNameDescription = "Pixel font for Persian, Dari and Latin, drawn on a 12 px grid."
    i.openTypeOS2VendorID = "NONE"
    i.openTypeOS2Type = []
    i.openTypeOS2WeightClass = 400
    i.openTypeOS2WidthClass = 5
    i.openTypeOS2Selection = [7]          # USE_TYPO_METRICS
    i.openTypeOS2TypoAscender, i.openTypeOS2TypoDescender, i.openTypeOS2TypoLineGap = ASC, DESC, 0
    i.openTypeHheaAscender, i.openTypeHheaDescender, i.openTypeHheaLineGap = ASC, DESC, 0
    i.openTypeOS2WinAscent, i.openTypeOS2WinDescent = ASC, -DESC
    i.openTypeGaspRangeRecords = [{"rangeMaxPPEM": 65535, "rangeGaspBehavior": [0, 1, 2, 3]}]
    i.postscriptUnderlinePosition, i.postscriptUnderlineThickness = -100, 100
    i.postscriptIsFixedPitch = False

    path = os.path.join(HERE, "LaalPixel-Regular.ufo")
    if os.path.exists(path):
        shutil.rmtree(path)
    ufo.save(path)
    print("glyphs:", len(order), "->", path)


if __name__ == "__main__":
    main()
