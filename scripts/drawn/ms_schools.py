"""Mississippi's college, school district and high school plates, drawn against
the Department of Revenue's gallery. ms.py has the frame; the mascots are
generic ones from varsity.py and mascots.py in each school's colours."""

import emblems as em
import insignia as ins
import mascots as mm
import varsity as v
from kit import SANS, circle, g, path, rect, star
from lettering import lab
from ms import BLK, BRUSHY, CONDENSED, CURSIVE, HEAVY, MYRIAD, OLDSERIF, SERIF, SLABF, TAHOMA, WHITE, ms, panel

LILAC = "#e6eaf3"        # the lilac white of the older scans
SMOKE = "#dde6ea"        # and their grey green
BRUSH = "'Brush Script MT','Segoe Script',cursive"
EUROPA = "Eurostile,'Arial Black',Arial,sans-serif"


def twice(k, x, y, body, size, fill, w, family, weight, edge, sw=2.4, **kw):
    """Lettering over its own outline."""
    k.over(lab(x, y, body, size, fill, w, family, weight, stroke=edge, sw=sw, **kw), lab(x, y, body, size, fill, w, family, weight, **kw))


# ------------------------------------------------------------ colleges

@ms("2022 National Championship Ole Miss Baseball", cd="HT", cc="#d0202e", x0=112, x1=242, hc="#1a2c5a", t="CHAMPIONS", ts=13.4, tw=127, tc="#1a2c5a", tf=EUROPA, tb="900", ty=133)
def champions(k):
    navy, red = "#1b2a4e", "#d0202e"
    bat = path("M-1.5 0 L1.5 0 L2 -40 L4 -62 C4.6 -74 6 -86 5 -92 C4 -96 -4 -96 -5 -92 C-6 -86 -4.6 -74 -4 -62 L-2 -40 Z", red, stroke=WHITE, sw=.8) + rect(-3, -1, 6, 3.4, red, 1.4, stroke=WHITE, sw=.6)
    k.add(g(bat, 25, 113, .98, rotate=39), g(bat, 81, 113, .98, rotate=-39))
    k.add(path("M53 36 C62 36 70 39 75 45 L90 46 L89 66 L94 80 L84 84 L82 101 L66 106 L53 118 L40 106 L24 101 L22 84 L12 80 L17 66 L16 46 L31 45 C36 39 44 36 53 36 Z", navy, stroke=WHITE, sw=1.4, join="round"),
          path("M20 76 L86 76", "none", stroke="#5a6a94", sw=.6), circle(53, 86.4, 6, WHITE), path("M49.6 82 C52 85 52 88 49.6 91 M56.4 82 C54 85 54 88 56.4 91", "none", stroke=red, sw=.9), path("M26 94 C42 99 64 99 80 94 L80 103 C64 108 42 108 26 103 Z", red, stroke=WHITE, sw=.8),
          ins.arc_text("BASEBALL", 80 - .72 * 6.4, 180, 6.4, WHITE, span=26, inside=True, cx=53, cy=26.4))
    twice(k, 53, 53, "Ole Miss", 15, red, 42, BRUSH, "400", WHITE, 1.6)
    k.over(lab(53, 63.4, "NATIONAL", 7.6, "#c9d2e4", 50, SANS, "700"), lab(53, 75, "CHAMPIONS", 12, WHITE, 70, HEAVY, "900"), lab(38, 90, "20", 9.4, WHITE, 14, SANS, "700"), lab(68, 90, "22", 9.4, WHITE, 14, SANS, "700"))


@ms("Alcorn State University", "00000", 110, 282, hc="#7a3a8a", t="KNOWLEDGE • CHARACTER", ts=10.4, tw=150, tx=154, tc="#6a4a78", tf=OLDSERIF, tb="600")
def alcorn(k):
    p, gold = "#7a3a8a", "#d99a2c"
    k.add(circle(56, 77, 36, "#8a5a2a"), circle(56, 77, 34.6, gold), circle(56, 77, 25.6, "#8a5a2a"), circle(56, 77, 24.4, "#fbf6ea"), ins.arc_text("ALCORN STATE UNIVERSITY", 27.2, 0, 6, "#5a2f14", span=216, family=OLDSERIF, cx=56, cy=77),
          ins.arc_text("LORMAN, MISSISSIPPI", 27 + .4, 180, 4.8, "#5a2f14", span=96, family=OLDSERIF, inside=True, cx=56, cy=77.6), path("M44 68 L56 62 L68 68 Z M43 69 L69 69 L69 71 L43 71 Z M43 82 L69 82 L69 84.6 L43 84.6 Z", p), "".join(rect(x, 71.6, 2.4, 10, p) for x in (45, 50, 55, 60, 65)),
          path("M56 62 L56 57 L61 58.6 L56 60", p, stroke=p, sw=.6), path("M46 90 C50 87 54 88 56 90 C58 88 62 87 66 90 L66 95 C62 92 58 93 56 95 C54 93 50 92 46 95 Z", WHITE, stroke=p, sw=.9))


@ms("Auburn University", cd="AU", x0=122, x1=230, sc="#2a6ab8", hc="#2a5aa8", old=True, tab="#2a5aa8", t="", sh=62)
def auburn(k):
    b, o = "#2a4f94", "#e0683a"
    k.add(v.word("U", 12, 54, 82, 54, b, WHITE, s=13, ew=1, edge2=o, ew2=1.8), v.word("A", 26, 42, 54, 52, b, WHITE, s=11, ew=1.2, edge2=o, ew2=1.6))
    twice(k, 151, 134.6, "AUBURN", 21, b, 100, OLDSERIF, "700", o, 1.2, style="italic")
    k.add(path("M104 139 L186 137.4 L200 139.6 L104 141.4 Z", o))


@ms("Belhaven University", "0B000", 116, 248, hc="#1f7a34", fat=True, low=(120, "#17702c"), t="BELHAVEN UNIVERSITY", ts=11.6, tw=142, tx=155, tc="#e4efe0", tf=OLDSERIF, tb="500", ty=138, blk=None, co=None)
def belhaven(k):
    gr, dk = "#2f8a3c", "#17551f"
    sword = path("M-1.8 0 L1.8 0 L1.8 -60 L0 -66 L-1.8 -60 Z", "#dfe8dc", stroke=dk, sw=.8) + path("M-8 0 C-4 -3 4 -3 8 0 L8 2.4 L-8 2.4 Z", gr, stroke=dk, sw=.8) + rect(-1.6, 2.4, 3.2, 9, dk) + circle(0, 12.6, 2.4, gr, stroke=dk, sw=.6)
    k.add(g(sword, 32, 50, 1.2, rotate=136), path("M50 48 L80 44 L90 58 L88 92 L70 108 L44 104 L34 90 L36 60 Z", gr, stroke=dk, sw=1.6, join="round"), path("M52 53 L77 50 L84 60 L82 89 L68 101 L47 98 L40 87 L42 63 Z", "none", stroke="#9fd08a", sw=1.6),
          path("M50 48 L56 58 M80 44 L74 57 M90 58 L78 64 M88 92 L77 86 M70 108 L68 96 M44 104 L51 93 M34 90 L46 84 M36 60 L48 66", "none", stroke=dk, sw=1), circle(62, 76, 17.4, dk), circle(62, 76, 15.8, "#1f7a34"))
    k.over(v.word("B", 53, 66, 18, 20, WHITE, s=4.8))


@ms("Delta State University", "00000", 114, 246, hc="#1f8a58", fat=True, t="Go Statesmen", ts=15, tw=108, tx=150, tc="#2f8a5c", tf=SERIF, blk=None, co=None)
def delta_state(k):
    c = "#128a52"
    panel(k, path("M0 0 L68 0 C84 22 98 50 98 75 C98 100 84 128 68 150 L0 150 Z", c))
    k.over(lab(48, 73, "DELTA", 21, WHITE, 70, OLDSERIF, "600"), lab(48, 92, "STATE", 21, WHITE, 74, OLDSERIF, "600"), rect(22, 124, 32, 9, WHITE, 1), rect(252, 24, 32, 9, BLK, 1), rect(252, 124, 32, 9, BLK, 1), circle(61, 15, 3.4, WHITE), circle(61, 137, 3.4, WHITE))


@ms("East Central Attendance Center", cd="JC", x0=110, x1=238, hc="#5a1f2c", low=(121, "#b9bbbf"), t="HORNETS", ts=16, tw=122, tx=144, tc="#6a1a28", tf=EUROPA, tb="900", ty=140, tk=dict(style="italic"))
def east_central(k):
    m = "#6a2230"
    k.add(v.word("E", 14, 44, 38, 46, m, "#3a1016", s=10, ew=.7), v.word("C", 51, 64, 38, 46, m, WHITE, s=10, ew=1.2, edge2="#3a1016", ew2=.8))


@ms("Holmes Community College", cd="HC", x0=112, x1=236, hc="#b02a3c", t="No Place Like Holmes", ts=12, tw=130, tx=160, tc="#3a2a2c", tf="'Chalkboard SE','Comic Sans MS',cursive", tb="700", ty=130)
def holmes(k):
    r = "#c0283a"
    k.add(v.word("H", 30, 44, 58, 68, r, s=17), g(v.paw(r), 88, 126, .15))
    k.over(lab(56, 86, "Holmes", 32, WHITE, 88, BRUSH, "400", stroke=WHITE, sw=3.4, rotate=-12), lab(56, 86, "Holmes", 32, BLK, 88, BRUSH, "400", rotate=-12), lab(150, 140, "holmescc.edu", 5.8, r, 40, SANS, "700"))


@ms("Jackson State University", "00000", 108, 278, "#1b2f56", hc=WHITE, top=(42, "#13294f"), low=(112, "#2aa3dc"), t="THEE I LOVE", ts=15, tw=130, tc=WHITE, tf=MYRIAD, tb="500", ty=134, sy=47, sh=60, co=WHITE)
def jackson(k):
    n = "#1f3158"
    k.over(lab(53, 79, "JSU", 41, n, 58, OLDSERIF, "500"), rect(44, 87, 20, .8, n), lab(53, 96, "JACKSON STATE", 7.2, n, 70, OLDSERIF, "600"), lab(53, 104, "UNIVERSITY", 5.4, n, 50, OLDSERIF, "600"))


@ms("Louisiana State University", "00000", 120, 268, hc="#5a3a8c", old=True, low=(110, "#f0b92e"), t="GEAUX TIGERS", ts=15, tw=164, tc="#4a3a6a", tf=EUROPA, tb="800", ty=126, tab="#5a3a8c", sy=42, sh=61, blk=None)
def lsu(k):
    k.add(g(mm.tiger_crouch("#f0b03a", "#2f1f3a"), 38, 32, .98))
    k.over(v.word("LSU", 26, 85, 70, 21, "#5a2d82", WHITE, s=6.4, ew=1.4))


@ms("Millsaps College", "0P000", 118, 246, "#453a80", hc="#4a5088", fat=True, face=LILAC, old=True, tab="#4a5088", t="MILLSAPS", ts=23, tw=114, tc="#4f5a8c", tf=OLDSERIF, tb="500", ty=135)
def millsaps(k):
    c, w = "#5a6296", "#f7f7fb"
    k.add(path("M22 42 C34 32 78 32 90 42 L87 52 C76 44 36 44 25 52 Z", w, stroke=c, sw=1.1), ins.arc_text("AD EXCELLENTIAM", 74, 0, 5, c, span=44, family=OLDSERIF, cx=56, cy=117), path("M30 52 C40 56 48 54 56 50 C64 54 72 56 82 52 L80 80 C78 94 68 102 56 108 C44 102 34 94 32 80 Z", w, stroke=c, sw=2),
          path("M56 50 L56 108 M32 78 L80 78", "none", stroke=c, sw=1.4), path("M36 58 L52 58 M36 62 L52 62 M36 66 L52 66 M36 70 L52 70 M36 74 L52 74", "none", stroke=c, sw=.8), path("M58 58 L78 76 L71 77 L58 65 Z M66 55 L79 66 L79 59 L74 54 Z", "#3d3a86"),
          star(45, 87, 4.6, c), star(48, 97, 3, c), path("M60 92 C62 86 72 86 74 82 C75 88 70 94 64 97 Z M60 82 L68 82 L64 86 Z", c), path("M26 100 C36 110 46 114 56 114 C66 114 76 110 86 100 L84 108 C76 116 66 120 56 120 C46 120 36 116 28 108 Z", w, stroke=c, sw=1), lab(56, 119, "1890", 5, c, 16, OLDSERIF, "700"))


@ms("Mississippi College", x0=108, x1=230, sc="#2a4a86", hc="#3a62a0", face="#d9e1ec", co="#3a62a0", blk="#2f62b0", t="Mississippi College", ts=19, tw=152, tx=163, tc="#4a5a4c", tf=OLDSERIF, tb="500", ty=132, rim="#b8c2cf")
def mississippi_college(k):
    n, gold = "#1f4a86", "#e6dc4e"
    k.add(rect(23, 38, 60, 74, n, 28), rect(25, 40, 56, 70, "none", 26, stroke=gold, sw=1.2), rect(33.4, 48, 39, 54, gold, 18), path("M43 80 L64 80 L64 96 L43 96 Z M41 78 L66 78 L66 80 L41 80 Z M45 72 C45 62 62 62 62 72 L62 77 L45 77 Z M51 60 L56 60 L56 65 L51 65 Z M53 53 L54.4 53 L54.4 60 L53 60 Z", "#fbf6c0", stroke=n, sw=.9),
          "".join(rect(x, 82, 2.4, 13, n) for x in (45, 49.6, 55, 59.6)), path("M36 97 C44 94 62 94 70 97", "none", stroke=n, sw=1.2), path("M36 88 q3 -5 5 0 M66 88 q3 -5 5 0", "none", stroke=n, sw=1), ins.arc_text("MISSISSIPPI", 23.4, 0, 5.2, "#eef2f8", span=128, family=SANS, cx=53, cy=68), ins.arc_text("COLLEGE 1826", 23.6, 180, 5, "#eef2f8", span=136, family=SANS, inside=True, cx=53, cy=82))


@ms("Mississippi State University", x0=108, x1=230, sc="#7a2a40", hc="#3f3a44", face="#dfe3ec", co="#9a4a5c", blk="#4a3a5c", t="", rim="#b8c2cf")
def msu(k):
    m = "#a02a48"
    k.add(v.word("M", 22, 46, 68, 54, m, s=16), v.banner(56, 73, 80, 22, "STATE", m, "#f3f4f8", "#f3f4f8", 17))
    k.over(lab(152, 129, "MISSISSIPPI STATE", 14.6, m, 142, OLDSERIF, "600"), lab(152, 139.4, "UNIVERSITY", 7.4, "#4a3a44", 88, OLDSERIF, "700"))


@ms("Mississippi University for Women", "00000", 104, 272, "#3a4068", hc="#3a3f66", t="LONG BLUE LINE", ts=14, tw=138, tx=150, tc="#4a4f70", tf=OLDSERIF, tb="500", ty=134, blk="#3a4a86", co="#3a3f66")
def the_w(k):
    c = "#3d4270"
    panel(k, path("M0 0 L62 0 C78 18 90 46 90 75 C90 104 78 132 62 150 L0 150 Z", c))
    k.over(lab(42, 85, "W", 53, WHITE, 60, OLDSERIF, "600"), lab(18, 48, "THE", 7, "#c9cde4", 14, OLDSERIF, "500"), lab(42, 105, "muw.edu", 13, "#e6e8f4", 58, SANS, "500"), circle(61, 15, 3.4, WHITE), circle(61, 137, 3.4, WHITE))


@ms("Mississippi Valley State University", "00V00", 116, 252, "#b0283c", hc="#b03a4c", fat=True, face=SMOKE, old=True, tab="#b03a4c", tink="#f3e8ea", t="")
def valley(k):
    c = "#5a7a44"
    k.add(circle(52, 77, 33, "none", stroke=c, sw=3), circle(52, 77, 28, "none", stroke=c, sw=1.4), g(em.torch(34, c, "#3a5230", "#5a7a44", "#8fae70"), 52, 72, 1), path("M40 94 L64 94 M43 98 L61 98", "none", stroke=c, sw=2))
    k.over(lab(53, 87, "Valley", 32, SMOKE, 76, BRUSH, "400", stroke=SMOKE, sw=5), lab(53, 87, "Valley", 32, "#4a6a38", 76, BRUSH, "400"), path("M20 94 C38 89 62 89 86 91 C64 92 40 93 20 98 Z", "#4a6a38"))
    k.over(lab(152, 126, "MISSISSIPPI VALLEY", 11.4, "#a0384a", 112, SANS, "500", style="italic"), lab(152, 138.4, "STATE UNIVERSITY", 11.4, "#a0384a", 104, SANS, "500", style="italic"), rect(92, 128, 120, .9, c), rect(92, 140.2, 120, .9, c))


@ms("MSU Baseball Championship", cd="NC", cc=WHITE, x0=100, x1=230, sc="#ece4e4", hc="#f4eeee", face="#56121f", low=(118, "#d9dee0"), co="#f4eeee", rim="#3d0a14", t="2021 NATIONAL CHAMPIONS", ts=12.6, tw=150, tc="#5a1622", tf=SLABF, tb="700", ty=135, lowhole=False, sy=48, sh=62)
def msu_baseball(k):
    w = "#f3eeee"
    k.add(v.word("S", 18, 48, 64, 52, w, s=9.6), v.word("M", 27, 42, 46, 64, w, "#56121f", s=9, ew=2.2))
    k.over(lab(50, 114.6, "DAWGS WIN AGAIN", 5, "#e8d8da", 56, SANS, "700"))


@ms("Ole Miss Welcome Home", cd="OM", x0=102, x1=230, sc="#24407a", hc="#2f5590", face="#e3eaf4", co="#2f5590", blk="#24407a", t="WELCOME HOME", ts=12, tw=134, tx=156, tc="#3a5a8a", tf=EUROPA, tb="800", ty=131)
def welcome_home(k):
    n, r = "#24407a", "#c8344a"
    cid = k.id("miss")
    k.defs.append(f'<clipPath id="{cid}">{lab(60, 103, "Miss", 44, WHITE, 66, BRUSH, "400")}</clipPath>')
    k.add(lab(38, 70, "Ole", 41, n, 46, BRUSH, "400", stroke=n, sw=3), lab(38, 70, "Ole", 41, n, 46, BRUSH, "400"), "".join(circle(x, y, 1, WHITE) for x, y in ((22, 58), (25, 50), (31, 47), (24, 66), (33, 67), (36, 58), (45, 50), (43, 62), (49, 43), (54, 66), (58, 62))),
          lab(60, 103, "Miss", 44, r, 66, BRUSH, "400", stroke=r, sw=3), f'<g clip-path="url(#{cid})">' + rect(20, 66, 80, 46, "#fbf6f6") + "".join(rect(20, y, 80, 3, r) for y in range(67, 112, 6)) + "</g>")


@ms("Rust College", "0R000", 110, 248, "#2f58a0", hc="#3a5490", fat=True, face=SMOKE, old=True, tab="#3a5490", t="RUST COLLEGE", ts=20, tw=150, tc="#5a6e9a", tf=OLDSERIF, tb="500", ty=135)
def rust(k):
    c = "#2a4a80"
    k.add(path("M55 34 L56.6 34 L56.6 42 L55 42 Z M49 52 C49 42 62.6 42 62.6 52 Z M48 52 L63.6 52 L63.6 55 L48 55 Z M50 55 L61.6 55 L61.6 66 L50 66 Z M46 66 L65.6 66 L65.6 70 L46 70 Z M45 70 L66.6 70 L66.6 82 L45 82 Z M38 84 L55.8 77 L73.6 84 L73.6 114 L38 114 Z M34 114 L77.6 114 L77.6 118 L34 118 Z", c),
          "".join(rect(x, 57, 2.4, 8, SMOKE, 1.2) for x in (52, 57.4)), "".join(rect(x, 72, 3, 8, SMOKE, 1.4) for x in (48, 54.4, 60.6)), "".join(rect(x, y, 3.4, 8, SMOKE, .6) for y in (87, 101) for x in (41.6, 47.4, 60.6, 66.4)), path("M53 114 L53 102 C53 98 58.6 98 58.6 102 L58.6 114 Z", SMOKE), circle(55.8, 48.6, 1.8, SMOKE))
    k.over("".join(lab(27, 48 + i * 7.4, ch, 7, "#c0504c", 6, OLDSERIF, "700") for i, ch in enumerate("RUST 1866") if ch != " "))


@ms("Tougaloo College", "0T000", 116, 250, "#22427e", hc="#3a5a90", fat=True, face=SMOKE, old=True, tab="#3a5a90", t="TOUGALOO COLLEGE", ts=14, tw=164, tc="#4a6a94", tf=OLDSERIF, tb="500", ty=131)
def tougaloo(k):
    r = "#c4553c"
    arch = "".join(g(rect(-3.4, -38, 6.8, 11, r, .6) + path("M-1.6 -36 L1.6 -36 M-1.6 -32 L1.6 -32", "none", stroke=SMOKE, sw=.8), 46, 80, rotate=a) for a in range(-90, 91, 15))
    k.add(arch, path("M46 80 m-25 0 A25 25 0 0 1 71 80", "none", stroke=r, sw=1.4), path("M7 82 L20 82 L20 86 L18 86 L18 112 L22 112 L22 116 L6 116 L6 112 L9 112 L9 86 L7 86 Z M72 82 L85 82 L85 86 L83 86 L83 112 L87 112 L87 116 L70 116 L70 112 L74 112 L74 86 L72 86 Z", r), g(path("M0 6 C4 0 10 -2 16 0 C18 -6 22 -10 28 -10 C27 -4 24 1 20 4 L26 8 C20 11 14 10 9 8 C6 9 2 9 0 6 Z", r), 74, 42, .74, rotate=-24))
    k.over(lab(47, 94, "Where History", 10.6, SMOKE, 58, CURSIVE, "700", stroke=SMOKE, sw=3.4), lab(47, 94, "Where History", 10.6, "#3a5a90", 58, CURSIVE, "700"), lab(52, 104, "Meets the Future", 10.6, SMOKE, 66, CURSIVE, "700", stroke=SMOKE, sw=3.4), lab(52, 104, "Meets the Future", 10.6, "#3a5a90", 66, CURSIVE, "700"))


@ms("University of Alabama", cd="CT", x0=114, x1=222, sy=42, sh=62, hc="#a02c44", old=True, tab="#c9808f", low=(118, "#8f1f38"), t="ROLL TIDE", ts=15, tw=140, tc="#fbeef0", tf=SERIF, tb="600", ty=136)
def alabama(k):
    k.add(lab(58, 108, "A", 100, "#a8203c", 62, BRUSH, "400", stroke="#a8203c", sw=2.6))


@ms("University of Memphis", cd="MU", x0=118, x1=232, hc="#2f4a80", old=True, tab="#24407a", t="", sy=42, sh=63)
def memphis(k):
    n, b = "#142448", "#2a5aa8"
    panel(k, path("M0 113 L78 113 L98 150 L0 150 Z M300 113 L222 113 L202 150 L300 150 Z", n), path("M0 113 L78 113 L81 118 L0 118 Z M300 113 L222 113 L219 118 L300 118 Z", b))
    k.add(v.word("M", 20, 54, 54, 50, b, WHITE, s=13, ew=1.2, edge2=n, ew2=1.4), g(mm.leaping_tiger("#7f9ac8", "#16305f"), 20, 35, .92))
    k.over(lab(151, 122, "THE UNIVERSITY OF", 6.4, "#5a6a8a", 60, OLDSERIF, "600"), lab(151, 136, "MEMPHIS", 16, "#24407a", 80, OLDSERIF, "500"))


@ms("Ole Miss", "0A00R", 112, 274, "#24356e", hc="#24356e", t="HOTTY TODDY", ts=13.4, tw=134, tc="#c8202e", tf=EUROPA, tb="900", ty=131, blk="#24407a", co="#24356e")
def ole_miss(k):
    r = "#c8202e"
    k.add(lab(40, 68, "Ole", 43, r, 48, BRUSH, "400", stroke=r, sw=1.8), lab(65, 107, "Miss", 47, r, 72, BRUSH, "400", stroke=r, sw=1.8))


@ms("Southern Miss", "00000", 114, 282, low=(122, "#121214"), t="SOUTHERN MISS", ts=15.6, tw=148, tc="#f0b93a", tf=EUROPA, tb="900", ty=141, tk=dict(style="italic"), blk="#3a3032")
def southern_miss(k):
    k.add(g(mm.swept_eagle("#eeb11c"), 55, 82, .84))


@ms("William Carey University", "000000", 106, 284, face=LILAC, t="CAREY", ts=23, tw=100, tc="#d0707a", tf=OLDSERIF, tb="500", ty=139, blk="#2f4a86", hc="#3a4a70", co="#3a4a70", sy=45, sh=60)
def carey(k):
    c = "#5a6274"
    cols = "".join(path(f"M{x} {54 + i * 1.6} L{x + 5} {54.4 + i * 1.6} L{x + 5.4} {100 - i * 2.6} L{x - .4} {101 - i * 2.6} Z", "#eef0f6", stroke=c, sw=1) + path(f"M{x + 1.8} {56 + i * 1.6} L{x + 1.8} {99 - i * 2.6} M{x + 3.6} {56 + i * 1.6} L{x + 3.6} {98.6 - i * 2.6}", "none", stroke=c, sw=.5) + rect(x - 1.4, 51.6 + i * 1.6, 8, 2.6, c) for i, x in enumerate((24, 40, 56, 72)))
    k.add(path("M16 48 L52 30 L90 52 L88 56 L18 52 Z", "#f3f4f8", stroke=c, sw=1.4, join="round"), path("M26 46 L52 34 L78 50 Z", "none", stroke=c, sw=.8), cols, path("M14 104 L90 92 M12 108 L92 95", "none", stroke=c, sw=1), path("M12 114 C34 106 60 102 92 99 M20 117 C42 109 66 106 86 104", "none", stroke="#d0707a", sw=1.2), path("M88 56 C92 62 92 72 90 80", "none", stroke=c, sw=.9))


# ------------------------------------------------------------ school districts

@ms("Biloxi Public School District", cd="BR", low=(119, "#d3263c"), t="BILOXI  INDIANS", ts=15, tw=150, tc="#f8ecee", tf=SLABF, ty=137, x0=106, x1=236)
def biloxi(k):
    r = "#d3263c"
    k.add(path("M13 57 L23 60 L27 65 L31 61 L29 54 L38 55 L50 53 L64 59 L78 66 L95 78 L79 89 L64 97 L50 103 L38 101 L29 102 L31 95 L27 91 L23 96 L13 99 L18 88 L16 78 L18 68 Z", "#f6f6f8", stroke=BLK, sw=2.4, join="round"),
          path("M20 72 l5 1 M20 84 l5 -1 M35 58 l3 5 M46 57 l1 5 M58 60 l-1 4 M70 67 l-3 3 M80 76 l-5 1 M74 87 l-3 -3 M62 94 l-2 -4 M48 97 l0 -4 M36 98 l2 -4", "none", stroke="#8a8c94", sw=1.4), v.word("B", 40, 67, 32, 23, r, WHITE, s=5.6, ew=1))


@ms("Booneville School District", cd="BO", x0=108, x1=234, sc="#2f6aa8", hc="#2f6aa8", low=(119, "#1f5490"), t="BOONEVILLE SCHOOLS", ts=14, tw=148, tc="#e0e08a", tf=TAHOMA, tb="600", ty=137, blk="#2f6aa8", co="#2f6aa8")
def booneville(k):
    k.add(g(mm.devil(), 28, 44, 1.02))


@ms("Columbia School District", cd="CS", x0=108, x1=234, hc=WHITE, cc="#2a52a0", top=(38, "#27409e"), low=(120, "#f0b43a"), t="COLUMBIA SCHOOL DISTRICT", ts=11.6, tw=152, tc="#5a4a2c", tf=TAHOMA, tb="600", ty=137, co=WHITE)
def columbia(k):
    panel(k, rect(0, 38, 300, 2.4, "#f0b43a"))
    k.add(g(mm.wildcat_swept("#2350a4"), 10, 34, 1.02))
    k.over(lab(54, 101, "WILDCATS", 13, "#f0b43a", 84, EUROPA, "900", stroke="#f0b43a", sw=2.6), lab(54, 101, "WILDCATS", 13, "#1d2338", 84, EUROPA, "900"))


@ms("Columbus Municipal School District", cd="FS", cc="#4a3a94", x0=108, x1=236, hc="#453a80", t="")
def columbus(k):
    p, y = "#453a94", "#f3e03a"
    panel(k, "".join(path(f"M0 {a} L{b} {a} L{b + 4} {a + 10.6} L0 {a + 10.6} Z M300 {a} L{300 - b} {a} L{296 - b} {a + 10.6} L300 {a + 10.6} Z", c) for a, b, c in ((111, 84, p), (121.6, 88, y), (132.2, 92, p))))
    k.add(g(mm.falcon_mark(), 11, 43, 1.0), v.word("C", 30, 55, 20, 19, WHITE, "#17122c", s=5, ew=1, skew=-12))
    k.over(lab(136, 128, "C", 18, "#6a5a9a", 12, OLDSERIF, "600"), lab(146, 128, "M", 18, "#d0a040", 14, OLDSERIF, "600"), lab(157, 128, "S", 18, "#6a5a9a", 9, OLDSERIF, "600"), lab(167.4, 128, "D", 18, "#d0a040", 13, OLDSERIF, "600"), lab(150, 134.4, "COLUMBUS MUNICIPAL", 4.6, "#3a3a4a", 50, SANS, "700"), lab(150, 140, "SCHOOL DISTRICT", 4.6, "#3a3a4a", 40, SANS, "700"))


@ms("Enterprise School District", cd="EB", x0=110, x1=238, t="Enterprise School District", ts=12, tw=150, tc="#2c2c30", tf=TAHOMA, tb="700", ty=131)
def enterprise(k):
    k.add(em.ellipse(55, 77, 41, 27, BLK), em.ellipse(55, 77, 38.4, 24.4, "#fbfbfb"), em.ellipse(55, 77, 35.6, 21.6, BLK), v.word("E", 36, 64, 38, 26, "#fbfbfb", s=6.6))


@ms("George County School District", cd="RP", cc="#6a1a2a", x0=108, x1=236, hc="#5a1f2c", low=(119, "#6a1426"), t="GO REBELS!!", ts=14, tw=98, tc="#f4eaec", tf=TAHOMA, ty=137)
def george_county(k):
    m = "#6a1a2e"
    k.over(lab(33, 78, "G", 54, m, 40, OLDSERIF, "600"), lab(64, 106, "C", 54, "#fbfbfb", 38, OLDSERIF, "600", stroke="#fbfbfb", sw=4), lab(64, 106, "C", 54, m, 38, OLDSERIF, "600"))


@ms("Gulfport School District", cd="GA", x0=106, x1=236, sc=BLK, hc="#2f58a0", face="#dfe5ee", old=False, fat=False, low=(119, "#1f4a94"), t="Gulfport School District", ts=14, tw=158, tc="#e6d6a0", tf=TAHOMA, tb="600", ty=137, co=BLK, blk="#1f3a74")
def gulfport(k):
    n = "#1f4a94"
    k.add(em.ellipse(56, 81, 40, 22, "#f4ead0", stroke=n, sw=2), em.ellipse(56, 81, 36.6, 18.8, n), path("M80 72 C74 64 40 62 30 74 C22 86 34 97 56 97 C70 97 80 93 83 86 L83 79 L56 79 L56 85 L70 85 C66 90 44 91 40 83 C37 74 62 70 72 76 Z", "#f4ead0"))
    k.over(*[lab(56, 41 + i * 5.6, b, 4.8, "#4a6aa4", w, SANS, "700") for i, (b, w) in enumerate((("EVERY STUDENT", 44), ("EVERY CLASSROOM", 50), ("EVERY DAY", 32)))])


@ms("Hattiesburg School District", cd="HG", cc="#5a3a7c", x0=112, x1=238, hc="#5a3a78", t="SUPPORTING HATTIESBURG PUBLIC SCHOOLS", ts=8.4, tw=160, tx=152, tc="#6a4a88", tf=SANS, tb="700", tk=dict(style="italic"), ty=133)
def hattiesburg(k):
    d = "M-40 -26 L-10 -29 L-12 -12 L-14 -6 L14 -6 L12 -12 L10 -29 L40 -26 C38 -16 34 -6 30 0 C28 14 22 24 10 32 C14 22 14 12 13 5 L-13 5 C-14 12 -14 22 -10 32 C-22 24 -28 14 -30 0 C-34 -6 -38 -16 -40 -26 Z"
    k.add(g(path(d, "#d9b04a", stroke="#d9b04a", sw=3.4, join="round") + path(d, "#17131c", stroke="#17131c", sw=1.4) + path("M-34 -22 L-15 -24 L-17 -11 L-19 -4 L-19 0 L-25 0 C-28 -8 -32 -14 -34 -22 Z M34 -22 L15 -24 L17 -11 L19 -4 L19 0 L25 0 C28 -8 32 -14 34 -22 Z M-19 5 L-25 5 C-24 14 -20 20 -16 24 C-18 16 -19 10 -19 5 Z M19 5 L25 5 C24 14 20 20 16 24 C18 16 19 10 19 5 Z", "#5a2f86"), 57, 78, .98))


@ms("Lafayette County School District", cd="LS", x0=108, x1=236, sc="#cf3a3a", hc="#cf4a3c", low=(120, "#dcae3a"), t="Lafayette School District", ts=13, tw=152, tc="#c8442c", tf=TAHOMA, tb="600", ty=138)
def lafayette(k):
    twice(k, 55, 86, "Dores", 38, "#d8462c", 80, BRUSH, "400", "#a82a1c", 2)


@ms("Laurel School District", cd="LL", cc="#a82c44", x0=108, x1=236, hc="#a0303c", low=(119, "#8f1230"), t="LAUREL TORNADOES", ts=13, tw=150, tc="#e8c070", tf=OLDSERIF, tb="700", ty=137, blk="#a82c44", co="#7a5a2c")
def laurel(k):
    y, r = "#f5b930", "#8f1f34"
    panel(k, path("M0 0 L300 0 L300 38 C220 28 150 36 90 46 C60 52 30 60 0 68 Z", y), path("M300 38 C220 28 150 36 90 46 C60 52 30 60 0 68", "none", stroke=r, sw=2.4))
    k.add(circle(52, 78, 35, r), circle(52, 78, 32.6, "#fbf0dc"), circle(52, 78, 25.4, r), circle(52, 78, 23.8, y), ins.arc_text("LAUREL SCHOOL DISTRICT", 26.6, 0, 5.4, r, span=212, family=SANS, cx=52, cy=78),
          path("M34 66 C44 60 62 60 72 66 C70 71 66 72 67 76 C66 81 60 82 60 87 C59 92 56 95 53 100 C53 94 48 92 46 88 C44 83 38 82 38 77 C38 72 34 71 34 66 Z", "#f08a2c", stroke=r, sw=1.6, join="round"), path("M35 67 C44 71 60 71 71 67 M38 77 C46 80 58 80 66 77 M46 88 C50 90 56 90 60 87", "none", stroke=r, sw=1.4),
          path("M43 71 L50 74 M62 71 L55 74", "none", stroke=BLK, sw=1.8), circle(47, 75.4, 1.4, BLK), circle(58, 75.4, 1.4, BLK), path("M46 83 C50 81 56 81 60 83", "none", stroke=BLK, sw=1.5), path("M34 74 C28 74 27 80 31 83 M71 74 C77 74 78 80 73 83", "none", stroke="#f08a2c", sw=3.4, cap="round"), circle(31.6, 83.6, 2.6, "#f08a2c", stroke=r, sw=.8), circle(72.6, 83.6, 2.6, "#f08a2c", stroke=r, sw=.8))


@ms("Meridian Public School District", cd="MD", x0=108, x1=236, sc="#24304c", hc="#2a3a5a", face=[(0, "#fdfdfe"), (.5, "#dfe6f4"), (1, "#8fa9d8")], t="MERIDIAN PUBLIC SCHOOLS", ts=11, tw=148, tc="#1f2b48", tf=SANS, ty=131)
def meridian(k):
    b = "#1f62b4"
    k.add(v.word("M", 23, 48, 64, 54, b, WHITE, s=15, ew=1.2, edge2=b, ew2=1))
    k.over(lab(55, 82, "Cats", 32, b, 56, BRUSH, "400", stroke=b, sw=5, rotate=-6), lab(55, 82, "Cats", 32, WHITE, 56, BRUSH, "400", rotate=-6), path("M34 92 C48 87 64 86 80 84 C66 89 50 91 36 95 Z", WHITE))


@ms("Oxford School District", cd="OX", x0=112, x1=238, sc="#2a4270", hc="#2f4a80", t="Oxford School District", ts=16, tw=156, tc="#2f4a78", tf=SERIF, tb="600", tk=dict(style="italic"), ty=133, blk="#2a4a86")
def oxford(k):
    n, gold = "#2a4270", "#f0c83a"
    k.add(v.word("O", 27, 44, 50, 60, n, WHITE, s=13.4, ew=1.4, edge2=n, ew2=1.2), path("M93 42 L64 62 L70 65 L52 80 L59 83 L46 98 L74 82 L67 79 L84 66 L77 62 Z", gold, stroke=n, sw=1.6, join="round"), path("M37 104 L46 104 L40 110 L45 111 L27 122 L34 113 L30 112 Z", "#8f98ac", stroke=n, sw=.8))


@ms("Pearl School District", cd="FP", x0=120, x1=234, sc=BLK, hc="#4a4478", low=(114, "#f0bf5a"), old=True, tab="#f8f2e4", tink="#2a2620", t="Pearl Public Schools", ts=19, tw=150, tc="#3a3022", tf=BRUSHY, tb="500", ty=135, sy=42, sh=62, blk=None)
def pearl(k):
    k.add(g(mm.pirate_hat(), 16, 42, .96))


@ms("Petal School District", cd="SP", x0=102, x1=230, low=(117, "#d8322c"), old=True, tab="#24242a", hole="#24242a", t="PETAL SCHOOLS", ts=17, tw=148, tc="#fbeceb", tf=EUROPA, tb="900", tk=dict(style="italic"), ty=138, sy=44, sh=60)
def petal(k):
    k.add(g(mm.split_panther(), 53, 76, .82))


@ms("Poplarville Public School District", cd="HN", x0=106, x1=236, face=[(0, "#c8a878"), (.34, "#f6efe4"), (.5, "#fbfaf6"), (.7, "#dfe6e2"), (1, "#2f5a48")], t="", sy=48, sh=60)
def poplarville(k):
    k.add(g(mm.hornet_strike(), 11, 38, 1.0))
    k.over(lab(143, 118.6, "P O P L A R V I L L E", 7.4, "#2a2c2a", 112, OLDSERIF, "600"), lab(144, 136.6, "Hornet Nation", 20, WHITE, 94, CURSIVE, "500"))


@ms("Rankin County School District", cd="RD", cc="#3a5a6c", x0=108, x1=234, face="#dbe3ea", t="RANKINCOUNTYSCHOOLS", ts=10.6, tw=146, tc="#2c3a44", tf=SANS, tk=dict(style="italic"), ty=132)
def rankin(k):
    import math
    import random
    r = random.Random(6)
    leaves = ""
    for ring, n, rr in ((0, 9, 14), (1, 14, 22), (2, 19, 29)):
        for i in range(n):
            a = math.radians(-196 + 212 * i / (n - 1))
            x, y = 53 + rr * 1.08 * math.cos(a), 78 + rr * .98 * math.sin(a)
            leaves += g(path("M0 5 C-3.4 1 -2.6 -4 0 -7 C2.6 -4 3.4 1 0 5 Z", ("#2f9a4c", "#1f7a38", "#5ab85c")[r.randrange(3)]), round(x, 1), round(y, 1), .92, rotate=round(math.degrees(a) + 90))
    k.add(circle(54, 75, 34, "#f3f7f6", stroke="#9fb8ae", sw=1.4), path("M46 102 C51 96 51 88 50 82 L42 72 L44 71 L51 78 L51 66 L54 66 L55 78 L63 70 L65 72 L57 83 C57 90 58 97 63 102 Z", "#5a3a24"), leaves)
    k.over(lab(54, 109, "RANKIN COUNTY", 7.4, "#7a9488", 66, OLDSERIF, "600"), lab(54, 116, "SCHOOL DISTRICT", 6.4, "#7a9488", 66, OLDSERIF, "600"))


@ms("South Panola School District", "00000", 102, 238, "#2f86bc", cd="EF", cc="#3a78a8", hc="#3a80b0", old=True, tab="#3a80b0", t="South Panola", ts=21, tw=150, tc="#3a80b0", tf="'Chalkboard SE','Comic Sans MS',cursive", tb="500", ty=135, cx=268)
def south_panola(k):
    r, b = "#d0404c", "#2f6aa4"
    k.add(em.ellipse(53, 64, 27, 32, r), em.ellipse(53, 64, 18.4, 22.6, "#f6e6e8"), em.ellipse(53, 63, 14.4, 17.6, b), path("M39 59 C46 55 60 55 67 59 M39 68 C46 72 60 72 67 68 M53 45.4 L53 80.6 M46 47 C42 57 42 69 46 79 M60 47 C64 57 64 69 60 79", "none", stroke="#dfe9f4", sw=1),
          "".join(path(f"M{53 + 20 * c:.1f} {64 + 25 * s_:.1f} L{53 + 25 * c:.1f} {64 + 30 * s_:.1f}", "none", stroke="#f6d8dc", sw=1.4) for c, s_ in ((1, 0), (.87, .5), (.5, .87), (0, 1), (-.5, .87), (-.87, .5), (-1, 0), (-.87, -.5), (-.5, -.87), (0, -1), (.5, -.87), (.87, -.5))))
    k.over(lab(53, 104, "Foundation", 8, r, 48, OLDSERIF, "700"), lab(53, 111, "for", 7, b, 10, OLDSERIF, "700"), lab(53, 118.6, "Public Education", 8, b, 70, OLDSERIF, "700"))


@ms("Stone County School District", cd="GO", cc="#33406e", x0=108, x1=232, rim="#33365c", low=(120, "#3a3c78"), t="STONE COUNTY", ts=14, tw=130, tc="#f0f0f8", tf=EUROPA, tb="800", ty=138)
def stone_county(k):
    k.add("".join(g(v.paw("#efd9d4"), x, y, s, rotate=a) for x, y, s, a in ((226, 38, .16, 10), (118, 72, .15, -20), (170, 58, .15, 20), (110, 106, .16, 30), (196, 108, .14, -10), (92, 100, .13, 0))), g(mm.tomcat(), 15, 56, .98))
    k.over(lab(58, 48, "Tomcats", 17, "#24304a", 54, SERIF, "700", style="italic", rotate=-4))


@ms("Tupelo Public School District", cd="TS", cc="#5a5a94", x0=108, x1=236, sc="#4a4c88", hc="#4a4a74", low=(118, "#f0df38"), t="Tupelo Public Schools", ts=13.4, tw=146, tc="#4a4a5c", tf=TAHOMA, tb="700", ty=137, blk="#5a5a86")
def tupelo(k):
    n, y = "#2a3a6a", "#f0d83a"
    k.add(path("M12 112 C12 80 16 54 38 44 C60 36 84 46 92 60 C86 60 84 62 86 68 C80 62 76 64 77 71 C70 64 64 66 62 72 C54 74 54 86 60 96 C66 104 76 110 90 112 Z", n), path("M14 74 C18 56 30 46 46 45 C64 43 82 50 90 58 C84 57 80 59 80 64 C74 58 68 60 68 66 C60 60 52 64 50 72 C40 66 24 66 14 74 Z", y, stroke=n, sw=1.2),
          path("M20 64 C28 54 40 50 52 52 M28 66 C36 58 48 55 60 58 M38 66 C44 61 52 59 58 61 M56 47 C66 48 74 51 82 56", "none", stroke=n, sw=1.1), path("M58 80 C62 96 74 106 88 110 M52 78 C54 96 62 106 72 111", "none", stroke="#8f9cc4", sw=1.1), v.word("T", 23, 70, 36, 39, y, n, s=10, ew=1.6))


# ------------------------------------------------------------ high schools

@ms("Gentry High School", cd="GH", cc="#8a3044", x0=112, x1=238, hc="#f0e6ea", top=(41, "#842c3e"), low=(119, "#a886a0"), t="Mighty Mighty Rams", ts=11.6, tw=112, tc="#f6eef4", tf=HEAVY, tb="800", ty=135, blk="#9a3448", co="#d8b8c0", rim="#842c3e", sy=47, sh=61)
def gentry(k):
    k.add(g(v.ram("#8f8c98", "#f2f2f4", "#3a3a44", "#24242a"), 51, 73, .66))
    k.over(lab(54, 113, "Gentry High", 11.6, "#8f2438", 62, HEAVY, "900"))


@ms("Germantown High School", cd="GT", cc="#b86a70", x0=108, x1=234, sc="#1c1c20", hc="#3f444c", face="#c6cad0", low=(116, "#9f3a4a"), t="MAVERICKS", ts=16.6, tw=144, tc="#ecdcdf", tf=OLDSERIF, tb="600", ty=136, rim="#aab0b8", co="#3f444c", blk="#3a3440")
def germantown(k):
    r, d = "#a03a48", "M37 44 C20 56 14 84 30 104 C42 114 64 114 76 104 C92 84 86 56 69 44 L60 50 C72 64 74 82 64 94 C58 99 48 99 42 94 C32 82 34 64 46 50 Z"
    k.add(path(d, r, stroke="#6a1f2c", sw=1.6, join="round"), "".join(rect(-1.5, -3.4, 3, 6.8, "#ead0d4", 1).replace("<rect", f'<rect transform="translate({x} {y}) rotate({a})"') for x, y, a in ((33, 62, 24), (27.6, 76, 6), (31, 92, -24), (41, 101.6, -58), (73, 62, -24), (78.4, 76, -6), (75, 92, 24), (65, 101.6, 58))))


@ms("Lanier High School", cd="NA", cc="#b04a60", x0=114, x1=238, sc="#b0485e", hc="#b0445a", face="#e8ebf1", t="LANIER HIGH SCHOOL", ts=17, tw=150, tc="#b04458", tf=CONDENSED, tb="600", ty=135, blk="#a83a50", co="#b0445a")
def lanier(k):
    k.over(*[lab(x, y, c, 20, "#c03a50", 11, SANS, "500", style="italic") for c, x, y in (("L", 19, 54), ("H", 19, 82), ("S", 19, 110))])
    k.add(g(mm.bulldog_running(), 27, 52, .92))


@ms("Madison Jaguars", cd="MJ", cc="#e8904a", x0=124, x1=234, sc=BLK, hc="#3a72a8", old=True, low=(116, "#2f72b4"), tab="#e07a3a", t="JAGUARS", ts=16, tw=100, tc="#e8813a", tf=EUROPA, tb="900", tk=dict(style="italic"), ty=137, sy=43, sh=61)
def madison(k):
    k.add(g(v.paw("#ee8038"), 55, 77, .84))


@ms("Magnolia Heights School", cd="MH", x0=106, x1=236, hc=WHITE, top=(39.6, "#1b2b4e"), low=(117, "#1b2b4e"), t="MAGNOLIA HEIGHTS SCHOOL", ts=13.6, tw=150, tc=WHITE, tf=OLDSERIF, tb="600", ty=135, blk=WHITE, bink="#24242a", co=WHITE, sy=47, sh=61, rim="#1b2b4e")
def magnolia_heights(k):
    r, n = "#a8283c", "#24406c"
    panel(k, rect(0, 39.6, 300, 2.6, "#c8384c"), rect(0, 114.4, 300, 2.6, "#c8384c"))
    k.add(v.word("M", 21, 46, 46, 36, r, WHITE, s=11, ew=1.2, edge2=n, ew2=1), v.word("H", 35, 73, 46, 36, n, WHITE, s=11, ew=1.2, edge2=n, ew2=1))


@ms("Neshoba Central Rockets", cd="ON", x0=112, x1=240, sc="#1f74b8", hc="#1f74b8", low=(116, "#e8242c"), t="NESHOBA CENTRAL ROCKETS", ts=15, tw=164, tc=WHITE, tf=SLABF, tb="700", ty=135, blk=WHITE, bink="#24242a", co="#1f74b8", sy=45, sh=61)
def neshoba(k):
    b, r = "#2272b8", "#d8242c"
    rocket = path("M0 0 C10 -7 26 -9 44 0 C26 9 10 7 0 0 Z", b, stroke=r, sw=1.7) + path("M3 -3.6 L-6 -11 L10 -7 M3 3.6 L-6 11 L10 7 M-2 0 L-15 0 M0 -2 L-11 -4.4 M0 2 L-11 4.4", "none", stroke=r, sw=1.5, join="round") + circle(26, 0, 2.6, WHITE, stroke=r, sw=1) + path("M34 -4.6 C32.6 -2 32.6 2 34 4.6", "none", stroke=r, sw=1.2)
    k.add(v.word("C", 16, 45, 70, 56, b, r, s=17, ew=1.4), g(rocket, 38, 82, 1.16, rotate=-30))


@ms("Oak Grove School", cd="OG", x0=124, x1=232, low=(117, "#dbbd6c"), old=True, tab="#4a3a28", t='"OAK GROVE SCHOOLS"', ts=13, tw=132, tc="#5a4a24", tf=TAHOMA, tb="600", ty=136, sy=43, sh=62)
def oak_grove(k):
    gold, dk = "#d9a83a", "#33281c"
    feathers = "".join(g(path("M0 0 C-4 -6 -4 -18 0 -25 C4 -18 4 -6 0 0 Z", c, stroke=dk, sw=.7) + path("M-2.6 -18 C-2 -22 -1 -24 0 -25 C1 -24 2 -22 2.6 -18 Z", dk) + path("M0 0 L0 -22", "none", stroke=dk, sw=.5), x, y, .8, rotate=a) for x, y, a, c in ((60, 66, 28, "#f7f0e0"), (64, 71, 50, "#e9d9b8"), (66, 76, 72, "#f7f0e0"), (66, 82, 94, "#e9d9b8"), (64, 88, 116, "#f7f0e0"), (54, 62, 6, "#e9d9b8"), (48, 61, -16, "#f7f0e0")))
    k.add(circle(55, 74, 34, dk), circle(55, 74, 32.6, gold), circle(55, 74, 24.6, dk), circle(55, 74, 23.6, "#f3e2b4"), ins.arc_text("OAK GROVE", 26, 0, 7.4, dk, span=150, family=HEAVY, weight="900", cx=55, cy=74), g(feathers, 9.4, 13, .84),
          path("M46 66 C52 63 60 65 63 71 C65 78 63 84 60 88 L62 96 L48 97 L48 91 C44 91 43 88 44 86 L42 84 L44 82 L40 79 C43 76 44 72 46 66 Z", "#b8703a", stroke=dk, sw=1, join="round"), path("M45 68 L63 72 L62.6 76 L44.4 72 Z", "#a82c2c", stroke=dk, sw=.7), path("M60 77 C66 84 66 92 64 97 L58 97 C60 90 59 84 57 78 Z", dk), path("M46 76.4 L50.6 76 M44.6 85.4 L49 85", "none", stroke=dk, sw=1.1), rect(23, 99, 64, 11, dk, 1), lab(55, 107.8, "WARRIORS", 9, "#f3e2b4", 58, HEAVY, "900"))


@ms("Ocean Springs Athletic Foundation", cd="OS", cc="#b9bdc4", x0=124, x1=232, hc="#4a90c0", old=True, tab="#24303c", t="GREYHOUNDS", ts=12.6, tw=114, tc="#4a90b8", tf=SLABF, tb="700", ty=130)
def ocean_springs(k):
    b, dk = "#4aa0d8", "#1f4a74"
    k.add(v.word("S", 19, 53, 70, 50, b, WHITE, s=9, ew=1.2, edge2=dk, ew2=.9), v.word("O", 36, 44, 36, 68, b, WHITE, s=8.4, ew=1.2, edge2=dk, ew2=.9), path("M58 73.4 L74 73.4 L74 82.6 L58 82.6 Z", b))


@ms("Olive Branch High School", cd="OB", cc="#3a62a0", x0=122, x1=232, sc="#3a5a9a", hc="#3a5a9a", old=True, tab="#3a5a9a", t="OLIVE BRANCH HIGH SCHOOL", ts=9.4, tw=136, tc="#5a6a8c", tf=OLDSERIF, tb="600", ty=132)
def olive_branch(k):
    y, dk = "#f5e02c", "#4a4530"
    sword = path("M0 0 C14 -3 34 -13 52 -31 C46 -11 28 4 4 7 Z", "#cfcda8", stroke=dk, sw=1) + path("M6 3 C22 0 36 -8 47 -22", "none", stroke=dk, sw=.6) + path("M4 -5 C0 -2 0 9 4 12 M2 3 L-9 9", "none", stroke=dk, sw=2.4, cap="round") + path("M-3 1 C-9 0 -13 6 -9 11", "none", stroke=dk, sw=1.3)
    k.add(rect(17, 40, 74, 70, y), g(sword, 30, 98, 1.0), g(g(sword, 0, 0, -1, sy=1), 78, 98), path("M22 107 L86 107", "none", stroke=dk, sw=.7), v.word("O", 41, 45, 19, 25, y, dk, s=4.4, ew=1.3), v.word("B", 50, 57, 21, 27, y, dk, s=4.6, ew=1.3))


@ms("Ridgeland High School", "00000", 104, 236, cd="RS", cc="#3f4a78", hc="#3f4a6c", old=True, tab="#4a5478", t="RIDGELAND TITANS", ts=13.4, tw=142, tc="#3a4468", tf=MYRIAD, tb="600", ty=133, cx=268)
def ridgeland(k):
    n, gy = "#35548a", "#a9afb9"
    k.add(path("M49 58 L59 58 L60 96 L54 117 L48 96 Z", gy, stroke="#4a5260", sw=1.2, join="round"), path("M54 58 L54 114", "none", stroke="#e8ebf0", sw=1.4), path("M34 56 C42 52 48 56 54 56 C60 56 66 52 74 56 L72 62 C66 60 60 62 54 62 C48 62 42 60 36 62 Z", "#8d95a3", stroke="#4a5260", sw=1), rect(51, 46, 6, 10, "#5a6272", 1, stroke="#39404c", sw=.8), circle(54, 44, 3.4, gy, stroke="#39404c", sw=.9), path("M51 50 L57 48.6 M51 54 L57 52.6", "none", stroke="#c9ced6", sw=.8))
    k.over(ins.arc_text("RIDGELAND", 38, 0, 8.4, "#4a5478", span=88, family=OLDSERIF, cx=54, cy=77), lab(54, 88, "TITANS", 18, WHITE, 66, SLABF, "900", stroke=n, sw=4.4), lab(54, 88, "TITANS", 18, n, 66, SLABF, "900", stroke=WHITE, sw=1.8), lab(54, 88, "TITANS", 18, n, 66, SLABF, "900"))


@ms("St. Martin High School", cd="YJ", cc="#24407a", x0=108, x1=234, face="#dbe3ec", hc="#33406a", low=(115, "#eede3a"), t="St. Martin", ts=23, tw=132, tc="#3a4a6c", tf=OLDSERIF, tb="600", tk=dict(style="italic"), ty=138)
def st_martin(k):
    k.add(g(mm.stinger("#f0d53a", "#1f3564"), 30, 47, .7))
    k.over(ins.arc_text("Yellow", 34, 0, 14, "#2a3a64", span=68, family=SERIF, cx=52, cy=76), ins.arc_text("Jackets", 42 - .72 * 14, 180, 14, "#2a3a64", span=66, family=SERIF, inside=True, cx=52, cy=72))


@ms("St. Patrick High School", cd="ST", x0=110, x1=236, t="Fighting Irish", ts=17, tw=136, tc="#2f5a40", tf="'Luminari','Papyrus','Apple Chancery',serif", tb="700", ty=133)
def st_patrick(k):
    c = "#2f5244"
    k.add(v.word("S", 26, 38, 42, 50, c, s=10.6), v.word("P", 47, 58, 42, 52, c, WHITE, s=10.6, ew=1.4), path("M78 40 L83 40 L83 46 L89 46 L89 51 L83 51 L83 62 L78 62 L78 51 L72 51 L72 46 L78 46 Z", "#f6f2e6", stroke="#c9a24a", sw=1.3))


@ms("Starkville-Oktibbeha Football", cd="SO", cc="#f4c050", x0=110, x1=236, face=[(0, "#f8cf78"), (.6, "#fae6b4"), (1, "#f5b440")], ce="#9a6a1c", t="Starkville Oktibbeha Schools", ts=11.6, tw=150, tc="#2a2418", tf=TAHOMA, tb="700", ty=130, rim="#d9a850")
def starkville(k):
    k.add(circle(56, 76, 36, "#f9d684", stroke="#2a2418", sw=1.4), circle(56, 76, 33.4, "none", stroke="#2a2418", sw=.8), g(mm.hornet_strike("#f2b838"), 27, 45, .8))


@ms("Vancleave Home Run Club", cd="VB", cc="#2f72c0", x0=108, x1=236, hc="#3a78b8", face="#dfe7ef", t="VANCLEAVE", ts=20, tw=140, tc="#5a8ab8", tf=OLDSERIF, tb="500", ty=135, blk="#2f72c0", co="#3a78b8")
def vancleave(k):
    b = "#2f72c0"
    k.add(v.word("V", 19, 41, 74, 66, b, WHITE, s=19, ew=1.2, edge2="#1f4f8c", ew2=.8), g(mm.bulldog_lying(), 32, 76, .98))


@ms("West Jones High School", cd="WJ", cc="#f0c43a", ce="#1f5a30", x0=118, x1=236, sc="#1f6a38", hc="#2a5a38", low=(116, "#145428"), t="WEST JONES MUSTANGS", ts=14, tw=150, tc="#e8c43a", tf=SLABF, tb="700", ty=136, blk="#10301a", co=BLK)
def west_jones(k):
    k.add(g(mm.mustang("#e6d24a", "#e6d24a"), 14, 46, .98), g(mm.mustang("#1f6a34", "#17502a"), 14, 46, .98))


@ms("West Lauderdale Knights", cd="KN", x0=112, x1=236, low=(121, "#e8303a"), t="WEST LAUDERDALE KNIGHTS", ts=11.6, tw=156, tc="#fbe6e6", tf=OLDSERIF, tb="700", ty=139, rim="#d8a8ac")
def west_lauderdale(k):
    k.add(path("M55 38 C62 43 74 45 86 43 C88 58 88 74 84 88 C78 100 66 106 55 114 C44 106 32 100 26 88 C22 74 22 58 24 43 C36 45 48 43 55 38 Z", BLK), path("M55 41 C63 46 73 47.6 83.4 46 C85 59 85 74 81.4 86.6 C76 97 65 103 55 110.4 C45 103 34 97 28.6 86.6 C25 74 25 59 26.6 46 C37 47.6 47 46 55 41 Z", "#fbfbfb"),
          path("M55 44 C63 48.6 72 50 81 48.6 C82.4 60 82 74 79 85.6 C74 94.6 64 100 55 107 C46 100 36 94.6 31 85.6 C28 74 27.6 60 29 48.6 C38 50 47 48.6 55 44 Z", "#e2323c"), v.word("W", 37, 62, 38, 28, BLK, s=8, skew=-8), path("M32 90 L82 58 L84 62 L36 94 Z", "#fbfbfb", stroke=BLK, sw=.8), path("M38 82 L45 93 M33 93 L27 97", "none", stroke=BLK, sw=2.6, cap="round"))

