# Laal Pixel — GF Latin Core extension: accented letters, extra letters, symbols.
# Same grid as latin.py. Rows may go above 0 (negative) for accents on capitals.
from latin import LATIN, cap, low

def _cells(rows):
    return {(r, c) for r, s in rows.items() for c, ch in enumerate(s) if ch == "#"}

def _rows(cells):
    if not cells:
        return {}
    w = max(c for _, c in cells) + 1
    out = {}
    for r in sorted({r for r, _ in cells}):
        out[r] = "".join("#" if (r, c) in cells else "." for c in range(w))
    return out

def _width(rows):
    return max(len(s) for s in rows.values())

# accent bitmaps: list of rows (top to bottom)
ACC = {
    "grave": ["#.", ".#"],
    "acute": [".#", "#."],
    "circumflex": [".#.", "#.#"],
    "caron": ["#.#", ".#."],
    "tilde": [".#.#", "#.#."],
    "dieresis": ["#.#"],
    "macron": ["###"],
    "breve": ["#.#", ".#."],
    "dotaccent": ["#"],
    "ring": [".#.", "#.#", ".#."],
    "hungarumlaut": [".#.#", "#.#."],
}
BELOW = {  # (rows, align) placed under the baseline
    "cedilla": ([".#", "#."], "center"),
    "ogonek": (["#.", ".#"], "right"),
    "commabelow": ([".#", "#."], "center"),
}

def compose(base_rows, accent, lower):
    cells = _cells(base_rows)
    w = _width(base_rows)
    top = min(r for r, _ in cells)
    if accent in ACC:
        a = ACC[accent]
        aw = len(a[0])
        x0 = (w - aw + 1) // 2
        r0 = top - 1 - len(a)          # one empty row between accent and letter
        for i, row in enumerate(a):
            for j, ch in enumerate(row):
                if ch == "#":
                    cells.add((r0 + i, x0 + j))
    else:
        a, align = BELOW[accent]
        aw = len(a[0])
        bottom = max(r for r, _ in cells)
        r0 = 9 if bottom <= 8 else bottom + 1
        if accent == "commabelow":
            r0 = 10 if bottom <= 8 else bottom + 2
        x0 = (w - aw) // 2 if align == "center" else w - aw
        for i, row in enumerate(a):
            for j, ch in enumerate(row):
                if ch == "#":
                    cells.add((r0 + i, x0 + j))
    return _rows(cells)

EXT = {}
# extra base letters
EXT["ı"] = low("#", "#", "#", "#", "#")
EXT["ȷ"] = low("..#", "..#", "..#", "..#", "..#", "..#", "##.")
EXT["Æ"] = cap(".####", "#.#..", "#.#..", "#####", "#.#..", "#.#..", "#.###")
EXT["æ"] = low(".##.#", "...#.#"[:5], ".####", "#.#..", ".#.##")
EXT["æ"] = low("##.#.", "..#.#", ".####", "#.#..", ".#.##")
EXT["Œ"] = cap(".####", "#.#..", "#.#..", "#.###", "#.#..", "#.#..", ".####")
EXT["œ"] = low(".#.#.", "#.#.#", "#.###", "#.#..", ".#.##")
EXT["Ø"] = cap(".###.", "#..##", "#.#.#", "#.#.#", "#.#.#", "##..#", ".###.")
EXT["ø"] = low(".###.", "#..##", "#.#.#", "##..#", ".###.")
EXT["ß"] = low(".##.", "#..#", "#.#.", "#..#", "#..#", "#..#", "#.#.", top=2)
EXT["ẞ"] = cap("####.", "#...#", "#..#.", "#.#..", "#..#.", "#...#", "#.##.")
EXT["Þ"] = cap("#....", "####.", "#...#", "#...#", "####.", "#....", "#....")
EXT["þ"] = low("#....", "#....", "####.", "#...#", "#...#", "#...#", "####.", "#....", "#....", top=2)
EXT["Ð"] = cap(".###.", ".#..#", ".#..#", "####.#"[:5], ".#..#", ".#..#", ".###.")
EXT["Ð"] = cap("####.", ".#..#", ".#..#", "###.#", ".#..#", ".#..#", "####.")
EXT["ð"] = low("#.#..", ".#...", "#.#..", "...#.", ".####", "#...#", ".###.", top=2)
EXT["Đ"] = EXT["Ð"]
EXT["đ"] = low("...#", "..####"[:5], ".###", "#..#", "#..#", "#..#", ".###", top=2)
EXT["đ"] = low("....#.", "...###", ".####.", "#...#.", "#...#.", "#...#.", ".####.", top=2)
EXT["Ħ"] = cap("#...#", "#####", "#...#", "#####", "#...#", "#...#", "#...#")
EXT["ħ"] = low(".#...", "###..", ".####", ".#..#", ".#..#", ".#..#", ".#..#", top=2)
EXT["Ł"] = cap(".#...", ".#...", ".#.#.", ".##..", "##...", ".#...", ".####")
EXT["ł"] = low(".#.", ".#.", ".##", "##.", ".#.", ".#.", "..#", top=2)

ACCENTED = {
    "À": ("A", "grave"), "Á": ("A", "acute"), "Â": ("A", "circumflex"), "Ã": ("A", "tilde"),
    "Ä": ("A", "dieresis"), "Å": ("A", "ring"), "Ç": ("C", "cedilla"),
    "È": ("E", "grave"), "É": ("E", "acute"), "Ê": ("E", "circumflex"), "Ë": ("E", "dieresis"),
    "Ì": ("I", "grave"), "Í": ("I", "acute"), "Î": ("I", "circumflex"), "Ï": ("I", "dieresis"),
    "Ñ": ("N", "tilde"), "Ò": ("O", "grave"), "Ó": ("O", "acute"), "Ô": ("O", "circumflex"),
    "Õ": ("O", "tilde"), "Ö": ("O", "dieresis"), "Ù": ("U", "grave"), "Ú": ("U", "acute"),
    "Û": ("U", "circumflex"), "Ü": ("U", "dieresis"), "Ý": ("Y", "acute"),
    "à": ("a", "grave"), "á": ("a", "acute"), "â": ("a", "circumflex"), "ã": ("a", "tilde"),
    "ä": ("a", "dieresis"), "å": ("a", "ring"), "ç": ("c", "cedilla"),
    "è": ("e", "grave"), "é": ("e", "acute"), "ê": ("e", "circumflex"), "ë": ("e", "dieresis"),
    "ì": ("ı", "grave"), "í": ("ı", "acute"), "î": ("ı", "circumflex"), "ï": ("ı", "dieresis"),
    "ñ": ("n", "tilde"), "ò": ("o", "grave"), "ó": ("o", "acute"), "ô": ("o", "circumflex"),
    "õ": ("o", "tilde"), "ö": ("o", "dieresis"), "ù": ("u", "grave"), "ú": ("u", "acute"),
    "û": ("u", "circumflex"), "ü": ("u", "dieresis"), "ý": ("y", "acute"), "ÿ": ("y", "dieresis"),
    "Ā": ("A", "macron"), "ā": ("a", "macron"), "Ă": ("A", "breve"), "ă": ("a", "breve"),
    "Ą": ("A", "ogonek"), "ą": ("a", "ogonek"), "Ć": ("C", "acute"), "ć": ("c", "acute"),
    "Ċ": ("C", "dotaccent"), "ċ": ("c", "dotaccent"), "Č": ("C", "caron"), "č": ("c", "caron"),
    "Ď": ("D", "caron"), "Ē": ("E", "macron"), "ē": ("e", "macron"),
    "Ė": ("E", "dotaccent"), "ė": ("e", "dotaccent"), "Ę": ("E", "ogonek"), "ę": ("e", "ogonek"),
    "Ě": ("E", "caron"), "ě": ("e", "caron"), "Ğ": ("G", "breve"), "ğ": ("g", "breve"),
    "Ġ": ("G", "dotaccent"), "ġ": ("g", "dotaccent"), "Ģ": ("G", "commabelow"), "ģ": ("g", "acute"),
    "Ī": ("I", "macron"), "ī": ("ı", "macron"), "Į": ("I", "ogonek"), "į": ("i", "ogonek"),
    "İ": ("I", "dotaccent"), "Ķ": ("K", "commabelow"), "ķ": ("k", "commabelow"),
    "Ĺ": ("L", "acute"), "ĺ": ("l", "acute"), "Ļ": ("L", "commabelow"), "ļ": ("l", "commabelow"),
    "Ń": ("N", "acute"), "ń": ("n", "acute"), "Ņ": ("N", "commabelow"), "ņ": ("n", "commabelow"),
    "Ň": ("N", "caron"), "ň": ("n", "caron"), "Ő": ("O", "hungarumlaut"), "ő": ("o", "hungarumlaut"),
    "Ŕ": ("R", "acute"), "ŕ": ("r", "acute"), "Ř": ("R", "caron"), "ř": ("r", "caron"),
    "Ś": ("S", "acute"), "ś": ("s", "acute"), "Ş": ("S", "cedilla"), "ş": ("s", "cedilla"),
    "Š": ("S", "caron"), "š": ("s", "caron"), "Ť": ("T", "caron"),
    "Ū": ("U", "macron"), "ū": ("u", "macron"), "Ů": ("U", "ring"), "ů": ("u", "ring"),
    "Ű": ("U", "hungarumlaut"), "ű": ("u", "hungarumlaut"), "Ų": ("U", "ogonek"), "ų": ("u", "ogonek"),
    "Ŵ": ("W", "circumflex"), "ŵ": ("w", "circumflex"), "Ŷ": ("Y", "circumflex"), "ŷ": ("y", "circumflex"),
    "Ÿ": ("Y", "dieresis"), "Ź": ("Z", "acute"), "ź": ("z", "acute"), "Ż": ("Z", "dotaccent"),
    "ż": ("z", "dotaccent"), "Ž": ("Z", "caron"), "ž": ("z", "caron"),
    "Ș": ("S", "commabelow"), "ș": ("s", "commabelow"), "Ț": ("T", "commabelow"), "ț": ("t", "commabelow"),
    "Ĕ": ("E", "breve"), "ĕ": ("e", "breve"), "Ĭ": ("I", "breve"), "ĭ": ("ı", "breve"),
    "Ŏ": ("O", "breve"), "ŏ": ("o", "breve"), "Ō": ("O", "macron"), "ō": ("o", "macron"),
    "Ŭ": ("U", "breve"), "ŭ": ("u", "breve"), "Ǿ": ("Ø", "acute"), "ǿ": ("ø", "acute"),
    "Ǧ": ("G", "caron"), "ǧ": ("g", "caron"), "Ǩ": ("K", "caron"), "ǩ": ("k", "caron"),
    "Ȟ": ("H", "caron"), "ȟ": ("h", "caron"), "Ǎ": ("A", "caron"), "ǎ": ("a", "caron"),
    "Ǔ": ("U", "caron"), "ǔ": ("u", "caron"), "Ŝ": ("S", "circumflex"), "ŝ": ("s", "circumflex"),
    "Ţ": ("T", "cedilla"), "ţ": ("t", "cedilla"), "Ŗ": ("R", "commabelow"), "ŗ": ("r", "commabelow"),
    "Ǯ": ("Ʒ", "caron"), "ǯ": ("ʒ", "caron"), "Ẽ": ("E", "tilde"), "ẽ": ("e", "tilde"),
    "Ĩ": ("I", "tilde"), "ĩ": ("ı", "tilde"), "Ũ": ("U", "tilde"), "ũ": ("u", "tilde"),
    "Ĝ": ("G", "circumflex"), "ĝ": ("g", "circumflex"), "Ĥ": ("H", "circumflex"), "ĥ": ("h", "circumflex"),
    "Ĵ": ("J", "circumflex"), "ĵ": ("ȷ", "circumflex"), "Ĉ": ("C", "circumflex"), "ĉ": ("c", "circumflex"),
    "Ẁ": ("W", "grave"), "ẁ": ("w", "grave"), "Ẃ": ("W", "acute"), "ẃ": ("w", "acute"),
    "Ẅ": ("W", "dieresis"), "ẅ": ("w", "dieresis"), "Ỳ": ("Y", "grave"), "ỳ": ("y", "grave"),
}

EXT["Ŋ"] = cap("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#..##")
EXT["Ŋ"][9] = "...#."
EXT["ŋ"] = low("####.", "#...#", "#...#", "#...#", "#...#", "....#", "..##.")
EXT["Ŧ"] = cap("#####", "..#..", "..#..", ".###.", "..#..", "..#..", "..#..")
EXT["ŧ"] = low(".#..", ".#..", "####", ".#..", "###.", ".#..", "..##", top=2)
EXT["Ʒ"] = cap("#####", "...#.", "..#..", ".###.", "....#", "#...#", ".###.")
EXT["ʒ"] = low("#####", "...#.", "..#..", ".###.", "....#", "#...#", ".###.")
EXT["Ǥ"] = cap(".###.", "#...#", "#....", "#.###", "#..##", "#.###", ".####")
EXT["ǥ"] = low(".####", "#...#", "#...#", "#..##", ".####", "...##", ".###.")
EXT["Ŀ"] = cap("#....", "#....", "#....", "#..#.", "#....", "#....", "#####")
EXT["ŀ"] = low("#...", "#...", "#...", "#.#.", "#...", "#...", ".#..", top=2)
EXT["Ĳ"] = cap("###.###", ".#...#.", ".#...#.", ".#...#.", ".#...#.", ".#.#.#.", "###.#..")
EXT["ĳ"] = low("#..#", "....", "#..#", "#..#", "#..#", "#..#", "#..#", "...#", ".##.", top=2)
EXT["ſ"] = low("..##", ".#..", ".#..", ".#..", ".#..", ".#..", ".#..", top=2)
EXT["ʻ"] = {2: ".#", 3: "#.", 4: "##"}

def base_rows(ch):
    return EXT.get(ch) or LATIN[ch]

for ch, (b, a) in ACCENTED.items():
    EXT[ch] = compose(base_rows(b), a, b.islower())

# caron on tall lowercase: apostrophe-style mark to the right
def _apos(rows):
    cells = _cells(rows)
    w = _width(rows)
    cells |= {(2, w + 1), (3, w + 1)}
    return _rows(cells)
EXT["ď"] = _apos(LATIN["d"])
EXT["Ľ"] = _apos(LATIN["L"])
EXT["ľ"] = _apos(LATIN["l"])
EXT["ť"] = _apos(LATIN["t"])

# symbols and punctuation
SYM = {
    "¢": low("..#..", ".####", "#.#..", "#.#..", ".####", "..#..", top=3),
    "£": cap("..##.", ".#..#", ".#...", "####.", ".#...", ".#...", "#####"),
    "¥": cap("#...#", ".#.#.", "..#..", "#####", "..#..", "#####", "..#.."),
    "§": cap(".###", "#...", ".##.", "#..#", ".##.", "...#", "###."),
    "©": cap(".###.", "#...#", "#.#.#"[:5], "##..#", "#.#.#", "#...#", ".###."),
    "®": cap(".###.", "#...#", "##.##", "#.#.#", "##.##", "#...#", ".###."),
    "°": {2: ".#.", 3: "#.#", 4: ".#."},
    "¶": cap(".####", "###.#", "###.#", ".##.#", "..#.#", "..#.#", "..#.#"),
    "×": {4: "#...#", 5: ".#.#.", 6: "..#..", 7: ".#.#.", 8: "#...#"},
    "÷": {4: "..#..", 6: "#####", 8: "..#.."},
    "€": cap("..###", ".#...", "####.", ".#...", "####.", ".#...", "..###"),
    "™": {2: "###.#.#", 3: ".#.###"[:6] + "#", 4: ".#.#.#."[:7]},
    "−": {6: "#####"},
    "¡": {2: "#", 4: "#", 5: "#", 6: "#", 7: "#", 8: "#"},
    "·": {5: "#"},
    "¿": {2: "..#..", 4: "..#..", 5: ".#...", 6: "#....", 7: "#...#", 8: ".###."},
    "–": {6: "####"},
    "—": {6: "########"},
    "‘": {2: ".#", 3: "#."},
    "’": {2: ".#", 3: "#."},
    "‚": {8: ".#", 9: "#."},
    "“": {2: ".#.#", 3: "#.#."},
    "”": {2: ".#.#", 3: "#.#."},
    "„": {8: ".#.#", 9: "#.#."},
    "•": {5: "##", 6: "##"},
    "…": {8: "#.#.#"},
    "‹": {5: ".#", 6: "#.", 7: ".#"},
    "\u2028": {}, "\u2029": {},
    "◌": {2: "..#..", 4: "#...#", 6: "..#..", 8: "#...#"},
    "›": {5: "#.", 6: ".#", 7: "#."},
    "ª": {2: ".##", 3: "..#", 4: "###", 6: "###"},
    "º": {2: ".#.", 3: "#.#", 4: ".#.", 6: "###"},
    # spacing accents
    "¨": {2: "#.#"}, "¯": {2: "###"}, "´": {2: ".#", 3: "#."}, "¸": {9: ".#", 10: "#."},
    "ˆ": {2: ".#.", 3: "#.#"}, "ˇ": {2: "#.#", 3: ".#."}, "˘": {2: "#.#", 3: ".#."},
    "˙": {2: "#"}, "˚": {1: ".#.", 2: "#.#", 3: ".#."}, "˛": {9: "#.", 10: ".#"},
    "˜": {2: ".#.#", 3: "#.#."}, "˝": {2: ".#.#", 3: "#.#."},
}
SYM["™"] = {2: "###.#...#", 3: ".#..##.##", 4: ".#..#.#.#"}
SYM["©"] = cap(".#####.", "#.....#", "#..##.#", "#.#...#", "#..##.#", "#.....#", ".#####.")
SYM["®"] = cap(".#####.", "#.....#", "#.##..#", "#.#.#.#", "#.##..#", "#.#.#.#", ".#####.")
EXT.update(SYM)

# combining marks (zero width): accent rows, drawn above a lowercase letter
COMBINING = {
    0x0300: "grave", 0x0301: "acute", 0x0302: "circumflex", 0x0303: "tilde", 0x0304: "macron",
    0x0306: "breve", 0x0307: "dotaccent", 0x0308: "dieresis", 0x030A: "ring",
    0x030B: "hungarumlaut", 0x030C: "caron", 0x0326: "commabelow", 0x0327: "cedilla", 0x0328: "ogonek",
}

def combining_rows(name):
    if name in ACC:
        a = ACC[name]
        top = 3 - len(a)           # sits on lowercase letters (x-height top row 4)
        return {top + i: r for i, r in enumerate(a)}
    a, _ = BELOW[name]
    r0 = 10 if name == "commabelow" else 9
    return {r0 + i: r for i, r in enumerate(a)}
