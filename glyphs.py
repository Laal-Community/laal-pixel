# Laal Pixel — glyph bitmaps.
# Grid: 12 rows (0 = top, 11 = bottom). Row 8 sits on the baseline and carries
# the joining stroke. Left edge of a bitmap = side that joins the NEXT letter
# (Persian runs right-to-left), right edge = side that joins the PREVIOUS one.
# Each skeleton: dict row -> string ('#' ink, '.' empty), plus dot anchors:
#   'A' = (row, col) centre for dots above, 'B' = dots below, 'I' = dots inside.

def S(rows, **anchors):
    return {"rows": rows, **anchors}

SK = {}

# --- beh family -------------------------------------------------------------
SK["beh.isol"] = S({7: "#.....#", 8: "#######"}, A=(5, 3), B=(10, 3))
SK["tooth"] = S({6: "..#", 7: "..#", 8: "###"}, A=(4, 1), B=(10, 1))  # init/medi
SK["noon.isol"] = S({6: "#...#", 7: "#...#", 8: "#...#", 9: ".###."}, A=(4, 2))
SK["yeh.isol"] = S({6: "....##", 7: "...#..", 8: "#...##", 9: ".###.."})

# --- jeem family ------------------------------------------------------------
SK["jeem.isol"] = S({5: "#####.", 6: "...#..", 7: "..#...", 8: ".#....",
                     9: "#.....", 10: "#....#", 11: ".####."}, A=(3, 2), I=(9, 3))
SK["jeem.init"] = S({5: "####", 6: "..#.", 7: ".#..", 8: "#..."}, A=(3, 2), I=(10, 1))
SK["jeem.medi"] = S({5: "#####", 6: "..#.#", 7: ".#..#", 8: "#...#"}, A=(3, 2), I=(10, 2))
SK["jeem.fina"] = S({5: "######", 6: "...#.#", 7: "..#..#", 8: ".#...#",
                     9: "#.....", 10: "#....#", 11: ".####."}, A=(3, 2), I=(9, 3))

# --- seen / sad -------------------------------------------------------------
SK["seen.isol"] = S({6: "....#.#.#", 7: "#...#.#.#", 8: "#...#####", 9: ".###....."}, A=(3, 6))
SK["seen.init"] = S({6: "#.#.#", 7: "#.#.#", 8: "#####"}, A=(3, 2))
SK["sad.isol"] = S({5: ".....####", 6: "#...#...#", 7: "#...#...#", 8: "#...#####",
                    9: ".###....."}, A=(3, 6))
SK["sad.init"] = S({5: "..####", 6: ".#...#", 7: ".#...#", 8: "######"}, A=(3, 3))

# --- tah --------------------------------------------------------------------
SK["tah"] = S({1: "..#....", 2: "..#....", 3: "..#....", 4: "..#....", 5: "..####.",
               6: ".##...#", 7: ".#....#", 8: "#######"}, A=(3, 4))

# --- ain --------------------------------------------------------------------
SK["ain.isol"] = S({4: "..##", 5: ".#..", 6: ".#..", 7: "..##", 8: ".#..",
                    9: "#...", 10: "#..#", 11: ".##."}, A=(2, 2))
SK["ain.init"] = S({5: "..##", 6: ".#..", 7: ".#..", 8: "####"}, A=(3, 2))
SK["ain.medi"] = S({6: "#..#", 7: ".##.", 8: "####"}, A=(4, 1))
SK["ain.fina"] = S({6: ".##.", 7: "#..#", 8: ".###", 9: "#...", 10: "#..#", 11: ".##."}, A=(4, 1))

# --- feh / qaf --------------------------------------------------------------
SK["feh.isol"] = S({5: ".....###", 6: ".....#.#", 7: "#....###", 8: "########"}, A=(3, 6))
SK["feh.init"] = S({5: ".###", 6: ".#.#", 7: ".###", 8: "####"}, A=(3, 2))
SK["qaf.isol"] = S({5: "...###", 6: "...#.#", 7: "#..###", 8: "#....#", 9: ".####."}, A=(3, 4))

# --- kaf / gaf --------------------------------------------------------------
SK["kaf.isol"] = S({1: "......#", 2: ".....#.", 3: "....#..", 4: "...#...", 5: "....#..",
                    6: ".....#.", 7: "#.....#", 8: "#######"})
SK["gaf.isol"] = S({0: "....#..", 1: "...#..#", 2: ".....#.", 3: "....#..", 4: "...#...",
                    5: "....#..", 6: ".....#.", 7: "#.....#", 8: "#######"})
SK["kaf.init"] = S({2: "....#", 3: "...#.", 4: "..#..", 5: ".#...", 6: "..#..", 7: "...#.",
                    8: "#####"})
SK["gaf.init"] = S({0: "..#..", 1: ".#...", 2: "....#", 3: "...#.", 4: "..#..", 5: ".#...",
                    6: "..#..", 7: "...#.", 8: "#####"})

# --- lam / meem / heh -------------------------------------------------------
SK["lam.isol"] = S({1: "....#", 2: "....#", 3: "....#", 4: "....#", 5: "....#", 6: "....#",
                    7: "#...#", 8: "#...#", 9: ".###."})
SK["lam.init"] = S({1: ".#", 2: ".#", 3: ".#", 4: ".#", 5: ".#", 6: ".#", 7: ".#", 8: "##"})
SK["meem.isol"] = S({6: "..###", 7: "..#.#", 8: ".####", 9: ".#...", 10: ".#...", 11: ".#..."})
SK["meem.init"] = S({6: ".###", 7: ".#.#", 8: "####"})
SK["meem.medi"] = S({8: "#####", 9: ".#.#.", 10: ".###."})
SK["heh.isol"] = S({5: ".##.", 6: "#..#", 7: "#..#", 8: ".##."})
SK["heh.init"] = S({5: ".##.", 6: "#..#", 7: "#.##", 8: "####"})
SK["heh.medi"] = S({6: "..#..", 7: ".#.#.", 8: "#####", 9: ".#.#.", 10: "..#.."})
SK["heh.fina"] = S({5: "..#.", 6: ".#.#", 7: "#..#", 8: ".###"})

# --- right-joining ----------------------------------------------------------
SK["alef.isol"] = S({r: "#" for r in range(2, 9)})
SK["alef.fina"] = S({**{r: "#." for r in range(2, 8)}, 8: "##"})
SK["alefmadda.isol"] = S({0: "###", **{r: ".#." for r in range(2, 9)}})
SK["alefmadda.fina"] = S({0: "###.", **{r: ".#.." for r in range(2, 8)}, 8: ".###"})
SK["dal"] = S({5: "..#.", 6: "...#", 7: "...#", 8: "####"}, A=(3, 2))
SK["reh"] = S({6: "...#", 7: "...#", 8: "...#", 9: "..#.", 10: "##.."}, A=(4, 2))
SK["waw"] = S({6: "..###", 7: "..#.#", 8: "..###", 9: "...#.", 10: "###.."})

SK["alefhamza.isol"] = S({0: ".#", 1: "#.", 2: "##", **{r: "#." for r in range(4, 9)}})
SK["alefhamza.fina"] = S({0: ".#.", 1: "#..", 2: "##.", **{r: "#.." for r in range(4, 8)}, 8: "###"})
SK["heh.isol"]["A"] = (3, 1)
SK["heh.fina"]["A"] = (3, 2)
SK["yeh.isol"]["A"] = (4, 4)
SK["waw"]["A"] = (4, 3)
SK["dal"]["A"] = (3, 2)

# Letters: char -> {form: (skeleton, dots)}; dots = (where, count) or None.
# Forms: isol, init, medi, fina. Right-joining letters have only isol/fina.
def dual(isol, init, medi, fina, d_isol=None, d_init=None, d_medi=None, d_fina=None):
    return {"isol": (isol, d_isol), "init": (init, d_init),
            "medi": (medi, d_medi), "fina": (fina, d_fina)}

def same_dots(isol, init, medi, fina, dots):
    return dual(isol, init, medi, fina, dots, dots, dots, dots)

def right(isol, fina, dots=None):
    return {"isol": (isol, dots), "fina": (fina, dots)}

LETTERS = {
    0x0627: right("alef.isol", "alef.fina"),
    0x0622: right("alefmadda.isol", "alefmadda.fina"),
    0x0628: same_dots("beh.isol", "tooth", "tooth", "beh.isol", ("B", 1)),
    0x067E: same_dots("beh.isol", "tooth", "tooth", "beh.isol", ("B", 3)),
    0x062A: same_dots("beh.isol", "tooth", "tooth", "beh.isol", ("A", 2)),
    0x062B: same_dots("beh.isol", "tooth", "tooth", "beh.isol", ("A", 3)),
    0x062C: same_dots("jeem.isol", "jeem.init", "jeem.medi", "jeem.fina", ("I", 1)),
    0x0686: same_dots("jeem.isol", "jeem.init", "jeem.medi", "jeem.fina", ("I", 3)),
    0x062D: same_dots("jeem.isol", "jeem.init", "jeem.medi", "jeem.fina", None),
    0x062E: same_dots("jeem.isol", "jeem.init", "jeem.medi", "jeem.fina", ("A", 1)),
    0x062F: right("dal", "dal"),
    0x0630: right("dal", "dal", ("A", 1)),
    0x0631: right("reh", "reh"),
    0x0632: right("reh", "reh", ("A", 1)),
    0x0698: right("reh", "reh", ("A", 3)),
    0x0633: same_dots("seen.isol", "seen.init", "seen.init", "seen.isol", None),
    0x0634: same_dots("seen.isol", "seen.init", "seen.init", "seen.isol", ("A", 3)),
    0x0635: same_dots("sad.isol", "sad.init", "sad.init", "sad.isol", None),
    0x0636: same_dots("sad.isol", "sad.init", "sad.init", "sad.isol", ("A", 1)),
    0x0637: same_dots("tah", "tah", "tah", "tah", None),
    0x0638: same_dots("tah", "tah", "tah", "tah", ("A", 1)),
    0x0639: same_dots("ain.isol", "ain.init", "ain.medi", "ain.fina", None),
    0x063A: same_dots("ain.isol", "ain.init", "ain.medi", "ain.fina", ("A", 1)),
    0x0641: same_dots("feh.isol", "feh.init", "feh.init", "feh.isol", ("A", 1)),
    0x0642: same_dots("qaf.isol", "feh.init", "feh.init", "qaf.isol", ("A", 2)),
    0x06A9: same_dots("kaf.isol", "kaf.init", "kaf.init", "kaf.isol", None),
    0x0643: same_dots("kaf.isol", "kaf.init", "kaf.init", "kaf.isol", None),   # Arabic kaf -> same shapes
    0x06AF: same_dots("gaf.isol", "gaf.init", "gaf.init", "gaf.isol", None),
    0x0644: same_dots("lam.isol", "lam.init", "lam.init", "lam.isol", None),
    0x0645: same_dots("meem.isol", "meem.init", "meem.medi", "meem.isol", None),
    0x0646: dual("noon.isol", "tooth", "tooth", "noon.isol", ("A", 1), ("A", 1), ("A", 1), ("A", 1)),
    0x0648: right("waw", "waw"),
    0x0647: same_dots("heh.isol", "heh.init", "heh.medi", "heh.fina", None),
    0x06CC: dual("yeh.isol", "tooth", "tooth", "yeh.isol", None, ("B", 2), ("B", 2), None),
    0x064A: dual("yeh.isol", "tooth", "tooth", "yeh.isol", ("B2", 2), ("B", 2), ("B", 2), ("B2", 2)),  # Arabic yeh
}
LETTERS.update({
    0x0623: right("alefhamza.isol", "alefhamza.fina"),
    0x0624: right("waw", "waw", ("A", "H")),
    0x0626: same_dots("yeh.isol", "tooth", "tooth", "yeh.isol", ("A", "H")),
    0x0629: right("heh.isol", "heh.fina", ("A", 2)),
    0x06C0: right("heh.isol", "heh.fina", ("A", "H")),
})
# Arabic yeh isolated dots sit under the bowl.
SK["yeh.isol"]["B2"] = (11, 2)

# Non-joining marks (digits, punctuation): char -> rows
MARKS = {
    0x06F0: {5: ".#.", 6: "#.#", 7: ".#."},
    0x06F1: {3: "#.", 4: ".#", 5: ".#", 6: ".#", 7: ".#", 8: ".#"},
    0x06F2: {3: "#.#", 4: "###", 5: "#..", 6: "#..", 7: "#..", 8: "#.."},
    0x06F3: {3: "#.#.#", 4: "#####", 5: "#....", 6: "#....", 7: "#....", 8: "#...."},
    0x06F4: {3: "..##", 4: ".#..", 5: "..##", 6: ".#..", 7: "#...", 8: "#..."},
    0x06F5: {3: ".#..", 4: "#.#.", 5: "#..#", 6: "#..#", 7: "#..#", 8: ".##."},
    0x06F6: {3: "##.", 4: "..#", 5: "..#", 6: "..#", 7: ".#.", 8: "#.."},
    0x06F7: {3: "#...#", 4: "#...#", 5: ".#.#.", 6: ".#.#.", 7: "..#..", 8: "..#.."},
    0x06F8: {3: "..#..", 4: "..#..", 5: ".#.#.", 6: ".#.#.", 7: "#...#", 8: "#...#"},
    0x06F9: {3: ".##", 4: "#.#", 5: ".##", 6: "..#", 7: "..#", 8: "..#"},
    0x0621: {6: "##", 7: "#.", 8: "##"},                       # ء
    0x060C: {6: ".#", 7: "#.", 8: "#."},                       # ، Persian comma
    0x061B: {4: ".#", 5: "#.", 6: "##", 8: "#."},              # ؛
    0x061F: {2: ".##", 3: "#..", 4: "#..", 5: ".#.", 6: ".#.", 8: ".#."},  # ؟
    0x0021: {2: "#", 3: "#", 4: "#", 5: "#", 6: "#", 8: "#"},  # !
    0x002E: {8: "#"},                                          # .
    0x003A: {5: "#", 8: "#"},                                  # :
    0x002D: {6: "###"},                                        # -
    0x00AB: {5: ".#.#", 6: "#.#.", 7: ".#.#"},                 # «
    0x00BB: {5: "#.#.", 6: ".#.#", 7: "#.#."},                 # »
    0x0028: {2: ".#", 3: "#.", 4: "#.", 5: "#.", 6: "#.", 7: "#.", 8: ".#"},  # (
    0x0029: {2: "#.", 3: ".#", 4: ".#", 5: ".#", 6: ".#", 7: ".#", 8: "#."},  # )
}
