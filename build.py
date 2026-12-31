"""Build Laal Pixel (MVP) from glyphs.py -> fonts/LaalPixel-Regular.ttf"""
import os
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from glyphs import SK, LETTERS, MARKS
from latin import LATIN
for _ch, _rows in LATIN.items():
    MARKS.setdefault(ord(_ch), _rows)

VERSION = "0.2.0"
PX = 100            # font units per pixel
UPM = 12 * PX       # 12-pixel em
BASE_ROW = 8        # row sitting on the baseline


def grid(rows):
    w = max(len(s) for s in rows.values())
    return {(r, c) for r, s in rows.items() for c, ch in enumerate(s) if ch == "#"}, w


def add_dots(cells, anchor, n, where):
    r, c = anchor
    if n == "H":                # hamza: small c shape
        pts = [(r - 2, c + 1), (r - 1, c), (r, c), (r, c + 1)]
    elif n == 1:
        pts = [(r, c)]
    elif n == 2:
        pts = [(r, c - 1), (r, c + 1)]
    elif where == "A":          # three above: one on top
        pts = [(r - 1, c), (r, c - 1), (r, c + 1)]
    else:                       # three below / inside: one under
        pts = [(r, c - 1), (r, c + 1), (r + 1, c)]
    return cells | set(pts)


def compose(sk_name, dots):
    sk = SK[sk_name]
    cells, w = grid(sk["rows"])
    if dots:
        where, n = dots
        cells = add_dots(cells, sk[where], n, where[0])
    # widen if dots spill outside
    minc = min(c for _, c in cells)
    if minc < 0:
        cells = {(r, c - minc) for r, c in cells}
        w -= minc
    w = max(w, max(c for _, c in cells) + 1)
    return cells, w


def outline(cells, width, lpad):
    pen = TTGlyphPen(None)
    rows = {}
    for r, c in cells:
        rows.setdefault(r, []).append(c)
    for r, cols in rows.items():
        cols.sort()
        runs, start, prev = [], cols[0], cols[0]
        for c in cols[1:]:
            if c != prev + 1:
                runs.append((start, prev)); start = c
            prev = c
        runs.append((start, prev))
        y0 = (BASE_ROW - r) * PX
        for a, b in runs:
            x0, x1 = (a + lpad) * PX, (b + 1 + lpad) * PX
            pen.moveTo((x0, y0)); pen.lineTo((x0, y0 + PX))
            pen.lineTo((x1, y0 + PX)); pen.lineTo((x1, y0)); pen.closePath()
    g = pen.glyph(); g.lsb_px = (min(c for _, c in cells) + lpad) * PX if cells else 0
    return g, (width + lpad) * PX


def main():
    glyphs, metrics, cmap = {}, {}, {}
    order = [".notdef", "space", "uni200C"]
    nd_cells = {(r, c) for r in range(1, 9) for c in range(4) if r in (1, 8) or c in (0, 3)}
    glyphs[".notdef"], adv = outline(nd_cells, 4, 1); metrics[".notdef"] = (adv, PX)
    glyphs["space"] = TTGlyphPen(None).glyph(); metrics["space"] = (3 * PX, 0); cmap[0x20] = "space"
    glyphs["uni200C"] = TTGlyphPen(None).glyph(); metrics["uni200C"] = (0, 0); cmap[0x200C] = "uni200C"
    cmap[0xA0] = "space"
    glyphs["uni200D"] = TTGlyphPen(None).glyph(); metrics["uni200D"] = (0, 0); cmap[0x200D] = "uni200D"; order.append("uni200D")

    features = {"isol": [], "init": [], "medi": [], "fina": []}
    for cp, forms in LETTERS.items():
        base = "uni%04X" % cp
        cmap[cp] = base
        for form, (sk, dots) in forms.items():
            name = base if form == "isol" else f"{base}.{form}"
            cells, w = compose(sk, dots)
            joins_left = form in ("init", "medi")
            g, adv = outline(cells, w, 0 if joins_left else 1)
            glyphs[name] = g; metrics[name] = (adv, 0)
            order.append(name)
            if form != "isol":
                features[form].append((base, name))
    for cp, rows in MARKS.items():
        name = "uni%04X" % cp
        cells, w = grid(rows)
        g, adv = outline(cells, w, 1)
        glyphs[name] = g; metrics[name] = (adv, 0); cmap[cp] = name; order.append(name)

    # combining hamza above (U+0654), positioned by the shaper's fallback
    hz = {(0, 1), (1, 0), (2, 0), (2, 1)}
    pen2 = TTGlyphPen(None)
    for r, c in hz:
        x0, y0 = (c - 2) * PX, (4 - r) * PX
        pen2.moveTo((x0, y0)); pen2.lineTo((x0, y0 + PX)); pen2.lineTo((x0 + PX, y0 + PX)); pen2.lineTo((x0 + PX, y0)); pen2.closePath()
    g = pen2.glyph(); g.lsb_px = -2 * PX
    glyphs["uni0654"] = g; metrics["uni0654"] = (0, 0); cmap[0x0654] = "uni0654"; order.append("uni0654")

    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    # left side bearing = xMin of glyph
    hm = {}
    for n in order:
        g = glyphs[n]
        hm[n] = (metrics[n][0], getattr(g, "lsb_px", 0))
    fb.setupHorizontalMetrics(hm)
    fb.setupHorizontalHeader(ascent=900, descent=-300)
    fb.setupNameTable({
        "familyName": "Laal Pixel", "styleName": "Regular",
        "uniqueFontIdentifier": f"LaalPixel-Regular-{VERSION}",
        "fullName": "Laal Pixel Regular", "psName": "LaalPixel-Regular",
        "version": f"Version {VERSION}",
        "copyright": "Copyright 2026 Laal Community",
        "licenseDescription": "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
        "licenseInfoURL": "https://openfontlicense.org",
    })
    fb.setupOS2(sTypoAscender=900, sTypoDescender=-300, sTypoLineGap=200,
                usWinAscent=1000, usWinDescent=300, fsType=0, achVendID="LAAL")
    fb.setupPost()
    from fontTools.misc.timeTools import timestampNow
    fb.setupHead(unitsPerEm=UPM, created=timestampNow(), modified=timestampNow(), fontRevision=float(VERSION.rsplit(".", 1)[0]))

    fea = ["languagesystem DFLT dflt;", "languagesystem arab dflt;"]
    for feat, pairs in features.items():
        if pairs:
            fea.append(f"feature {feat} {{")
            fea += [f"  sub {a} by {b};" for a, b in pairs]
            fea.append(f"}} {feat};")
    bases = [n for n in order if n not in (".notdef", "uni0654", "uni200C", "uni200D")]
    fea.append("table GDEF { GlyphClassDef [%s], , [uni0654], ; } GDEF;" % " ".join(bases))
    addOpenTypeFeaturesFromString(fb.font, "\n".join(fea))

    os.makedirs("fonts", exist_ok=True)
    fb.save("fonts/LaalPixel-Regular.ttf")
    try:
        fb.font.flavor = "woff2"; fb.font.save("fonts/LaalPixel-Regular.woff2")
    except Exception as e:
        print("woff2 skipped:", e)
    print("glyphs:", len(order), "chars:", len(cmap))


if __name__ == "__main__":
    main()
