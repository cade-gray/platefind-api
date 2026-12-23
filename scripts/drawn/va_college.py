"""Virginia's college plates, American National to Piedmont Virginia, in the
DMV's order, drawn against the DMV plate search pages; va_campus.py holds the
rest of the alphabet. Virginia Tech, the University of Virginia, James Madison
and Radford also have a plate each in va.py.

School marks are drawn here as plain lettering in the school's colours, a ring
seal or a generic mascot; none is traced."""

import math

import insignia as ins
import varsity as v
from emblems import ellipse
from kit import SANS, SERIF, circle, g, line, path, poly, rect, text
from ok_college import ring
from va import (GOUDY, GREY, INK, MYRIAD, RED, ROMAN, WHITE, band, caps, clip, lab, tag)
from va import plate as college

AZURE = "#1f6cae"
ICE = "#dcf4f7"
OPT = "Optima,'Gill Sans','Trebuchet MS',sans-serif"
BODONI = "'Bodoni 72','Bodoni MT',Didot,'Times New Roman',serif"
FUT = "Futura,'Avenir Next','Century Gothic',Arial,sans-serif"
SLABF = "Rockwell,'Roboto Slab',Georgia,serif"
SCRIPT = "'Snell Roundhand','Apple Chancery','Monotype Corsiva',cursive"


# ------------------------------------------------------------------ A to C

@college("American National University", dots=True, face=lambda k: k.lin([(0, "#eef1f3"), (.45, "#f6f6f2"), (.75, "#efe6b8"), (1, "#ecd046")]), head="#2a3fb0", box="#3a4cb8")
def _(k):
    k.add(path("M12 79L25 57H33L38 79H30L28 72H21L18 79ZM24 66.6H27.6L27 62Z", "#3a2350"), path("M28 79V57H37L47 71V57H53V79H45L35 65V79Z", "#a583c8"), path("M46 57H54V68C54 74 62 74 62 68V57H70V69C70 82 46 82 46 69Z", "#e8b82a"),
          "".join(lab(41, y, s, 8, INK, 54, FUT) for y, s in ((89, "AMERICAN"), (98.6, "NATIONAL"), (108.2, "UNIVERSITY"))))
    tag(k, "A Degree of Difference Since 1886", "#1f1f3a", 13, 162, GOUDY, y=136, style="italic")


@college("Auburn University", dots=True, digits=INK, face="#fdfdf8", head="#2f3fd0", box="#3b46c8")
def _(k):
    n, o = "#17171b", "#e8401c"
    k.add(v.word("U", 15, 54, 56, 43, n, o, s=11, ew=2), v.word("A", 23, 47, 40, 38, n, o, s=9, ew=2),
          text(43, 113, "War Eagle!", 13, INK, "400", "'Brush Script MT','Segoe Script',cursive", style="italic", fit=52))
    wide = lambda x, y, body, size, sx: f'<g transform="translate({x} {y}) scale({sx} 1)">{text(0, 0, body, size, INK, "900", SLABF)}</g>'
    k.over(wide(83, 139, "A", 25, 1.75), wide(146, 131.5, "UBUR", 18, 1.95), wide(209, 139, "N", 25, 1.55), lab(147, 139, "UNIVERSITY", 7.4, o, 84, SANS, "900"))


@college("Averett University", digits="#16204e", head="#2430c8", box="#2f3fd0", face="#fdfdfe")
def _(k):
    b = "#3a4fd0"
    k.add("".join(rect(x, 57, 2.4, 9, b) for x in (35, 39.6, 44.2, 48.8)), path("M33 56C35 49 41 46 43 46C45 46 51 49 53 56Z", b), rect(33, 65, 20, 2, b), rect(13, 67.4, 18, 1, b), rect(55, 67.4, 18, 1, b),
          lab(43, 82, "Averett", 17, b, 54, SLABF, "400"), rect(13, 84, 60, .9, b), lab(43, 92.4, "UNIVERSITY", 8.4, b, 56, SLABF, "700"), rect(13, 94.4, 60, .9, b))
    tag(k, "AVERETT UNIVERSITY", "#3a4fd0", 17, 160, "'Times New Roman',serif", y=137.5, weight="600")


@college("Batten University", plain=True, face="#f4f5f7", head="#1c3350", box="#1c3350")
def _(k):
    n, gr = "#17405f", "#8d99a4"
    k.add(path("M23 88V57H71V88", "none", stroke=n, sw=4.4), path("M43 97L45 70H52L55 97L56 104C50 108 44 108 41 104Z", gr), path("M46.6 71H49V104H45Z", "#dfe4e8"), rect(43.6, 68, 10, 2.4, n), rect(45.4, 62.6, 6.4, 4.6, "#c9d2d8", stroke=n, sw=.7), path("M44.4 62.4L48.6 58.6L52.8 62.4Z", n),
          path("M17 86C26 92 36 92 42 87L41 99C32 102 22 97 17 86Z", n), path("M55 86C62 80 68 82 73 92C68 88 62 88 55 92Z", n), path("M56 98C62 86 72 88 78 97C70 94 64 98 57 102C46 110 34 108 26 99C36 104 48 104 56 98Z", gr), path("M29 105C44 112 58 108 71 96C68 108 58 116 47 120C39 116 33 111 29 105Z", n))
    tag(k, "BATTEN UNIVERSITY", n, 14.5, 134, GOUDY, y=135, weight="600")


@college("Blue Ridge Community College", mid=(17, 282, 113, 184), digits="#1f2f86", head="#2436b0", box="#2436b0")
def _(k):
    n = "#17296a"
    k.add(clip(k, "M121 80A27 27 0 0 1 175 80Z", rect(120, 50, 56, 32, "#fafbfd")), path("M122.4 80A25.8 25.8 0 0 1 173.6 80", "none", stroke=n, sw=2), path("M129 81L136 76L140 77L148 71L155 76L160 76L168 81Z", "#1f4a84"),
          clip(k, "M120.6 80H175.4C176 94 164 108.6 148 108.6C132 108.6 120 94 120.6 80Z", "".join(rect(118, y, 60, h, n) for y, h in ((83, 4), (89.4, 4), (95.4, 4), (102, 8)))))
    tag(k, "Blue Ridge Community College", "#26409a", 13, 152, MYRIAD, y=137)


@college("Bluefield University", low=False, sx=(76, 278), digits="#1f4a86", face="#f4f4f5", head="#1f6cb0", box="#1f74b4")
def _(k):
    n = "#16204e"
    k.add(rect(15, 40, 37, 72, n), path("M33.6 45L36.6 74H30.6Z", WHITE), path("M28 78C29 74 38 74 39 78V80H28ZM29.4 81.4H31.4V86H29.4ZM33 81.4H35V86H33ZM36.4 81.4H38.4V86H36.4ZM26 87.4H41V90H26ZM24 92H43V95H24Z", WHITE), path("M25.4 96.4H41.6V108H37.6V103C37.6 98.6 30.4 98.6 30.4 103V108H25.4Z", WHITE))
    band(k, n, 119, 25)
    tag(k, "BLUEFIELD UNIVERSITY", WHITE, 17, 164, GOUDY, y=138, weight="400")
    k.over(circle(60, 132, 2.8, WHITE), circle(240, 132, 2.8, WHITE))


@college("Bridgewater College", sx=(80, 262), digits="#33365f", face=GREY, head="#2f78bc", box="#3a86c4")
def _(k):
    r, t = "#b8263f", "#c2a35c"
    k.add(path("M52 59.4C56 58 63 59 67 62M52 103C57 105 63 104 67 101", "none", stroke=t, sw=5.6), path("M38 65C30 75 30 87 38 97", "none", stroke=t, sw=5.6),
          path("M17 58V104H40C54 104 56 86 44 81C54 77 53 58 40 58Z", "none", stroke=r, sw=5.4, join="miter"), path("M20 81H28M42 81H46", "none", stroke=r, sw=5.4), path("M52.6 59.4C56 58 63 59 67 62", "none", stroke=t, sw=5.6))
    k.over(text(149, 138, "BRIDGEWATER", 14.5, "#a8283f", "800", OPT, "end", fit=92), text(153, 138, "COLLEGE", 14.5, "#b8566a", "400", OPT, "start", fit=56))


@college("Christopher Newport University", digits="#1f4a90", face=lambda k: k.lin([(0, "#e6ebf1"), (.35, "#dfe8f2"), (.7, "#9dbbe4"), (1, "#2a5fc4")]), head="#2f62b8", box="#3a72c0")
def _(k):
    n, b = "#1c4a9c", "#2a64c0"
    k.add(path("M14 60C32 52 54 52 72 60L68 80H18Z", n), path("M17 62C34 55.4 52 55.4 69 62L66 78H20Z", "#f4f6f9"), v.word("CNU", 21, 60, 44, 15, "#c3cad3", n, s=4.6, ew=.9, foot=False),
          path("M22 80C30 70 48 68 56 74C60 72 66 72 69 70C68 78 62 84 54 84C54 92 48 98 41 98C36 92 34 86 34 84C28 86 24 84 22 80Z", b, stroke=n, sw=1.2), path("M36 84C42 82 50 82 54 80C50 88 46 90 42 88Z", "#f4f6f9"), path("M28 78C36 74 46 73 54 76", "none", stroke="#a8c4ea", sw=1.2),
          path("M14 88L24 90C36 96 50 96 62 90L72 88L69 97L73 103C54 112 32 112 13 103L17 97Z", "#f4f6f9", stroke=n, sw=1.2), path("M17 99C34 106 52 106 69 99L70 102.4C52 109.6 34 109.6 16 102.4Z", n), ins.arc_text("CAPTAINS", 62, 180, 6, WHITE, cx=43, cy=43.2, span=36, inside=True, family=SANS, weight="800"))
    caps(k, "CHRISTOPHER NEWPORT UNIVERSITY", 150, 137, 152, 12, WHITE, GOUDY, "600")


@college("Citadel University", digits="#1b2470", head="#2430b0", box="#2f3fc0", face="#fdfefe")
def _(k):
    c = "#3fb8ea"
    # two cadets shoulder to shoulder, in outline: a plumed shako and a garrison cap
    k.add(path("M31 58C27 50 30 42 33 40C37 44 38 52 35 60Z", c), path("M20 63C26 58 36 58 42 63L40 74H22ZM22 74C21 82 24 90 31 92C38 91 41 84 40 74M19 75H43", "none", stroke=c, sw=1.5),
          path("M44 70C46 62 58 60 64 70L62 77C56 74 50 74 45 77ZM46 77C46 86 48 92 54 94C60 92 63 84 62 77M44 78C50 74 58 74 66 79", "none", stroke=c, sw=1.5),
          path("M27 80H30M34 80H37M31 82V86M29 88H34M50 82H53M57 82H60M55 83V87M52 90H58", "none", stroke=c, sw=1.1),
          path("M26 90C18 94 15 100 14 112M38 90C44 94 46 100 46 114M30 92L33 100L36 92M33 100V114M49 93C52 98 58 98 61 92C68 96 71 102 71 114M47 100L62 114M54 98L66 110", "none", stroke=c, sw=1.5), "".join(circle(33, y, 1, c) for y in (103, 107, 111)),
          path("M14 104L21 97L28 104V109L21 102L14 109ZM14 111L21 104L28 111V116L21 109L14 116Z", "#d6e21c", stroke="#7a9a1c", sw=.6))
    tag(k, "T·H·E  C·I·T·A·D·E·L", "#3fb8ea", 17, 176, GOUDY, y=138)


@college("Clemson University", digits="#1a2470", head="#2436c0", box="#2f45c4", face="#fdfdfe")
def _(k):
    k.add(g(v.paw("#f0431c"), 42, 83, .68, rotate=-14))
    k.over("".join(lab(80 + i * 23.4, 137, c, 15, "#f0431c", None, ROMAN) for i, c in enumerate("CLEMSON")))


# ------------------------------------------------------------------ D to F

@college("Danville Community College", mid=(17, 282, 113, 184), digits="#1f2f90", head="#2a48b8", box="#2a48b8", face="#fbfcfe")
def _(k):
    t = "#1f8f8f"
    k.add(rect(123, 69, 52, 1.6, t), rect(123, 88.4, 52, 1.6, t), lab(149, 85.6, "DCC", 20, t, 46, SLABF),
          "".join(circle(149 + 21 * math.cos(math.radians(a)), 79.6 + 25 * math.sin(math.radians(a)), 1.5, "#d8b830") for a in range(0, 360, 30) if a % 180))
    tag(k, "Danville Community College", "#1f8f8f", 13.6, 158, GOUDY, y=137, style="italic")


@college("Duke University", dots=True, digits=INK, head="#2f3fd0", box="#3b46c8", face="#fdfdf8", sx=(76, 278))
def _(k):
    b = "#2430d0"
    ot = "'UnifrakturCook','Old English Text MT','Goudy Text MT','Lucida Blackletter',Georgia,serif"
    k.add(lab(42, 59, "Duke", 19, b, 44, ot), path("M22 64H62V97C62 105 50 110 42 114C34 110 22 105 22 97Z", b), path("M22 78H62M42 64V114", "none", stroke=WHITE, sw=3), path("M22 78H62M42 64V114", "none", stroke=b, sw=1),
          "".join(path(f"M{x} 84H{x + 5}V102C{x + 3} 103 {x + 1} 102 {x} 101Z", WHITE) for x in (30, 49)), "".join(path(f"M{x} 68H{x + 10}V74H{x}ZM{x + 5} 68V74", "none", stroke=WHITE, sw=1.1) for x in (27, 47)),
          path("M20 104C28 114 56 114 64 104L66 109C58 121 26 121 18 109Z", "#fdfdf8", stroke=b, sw=1), ins.arc_text("ERUDITIO ET RELIGIO", 40, 180, 3.6, b, cx=42, cy=76, span=50, inside=True))
    tag(k, "DUKE", b, 18, 70, GOUDY, y=138, weight="600")


@college("East Carolina University", digits="#30327a", dots=False, face="#eceef1", head="#2f5cb4", box="#3a62b8")
def _(k):
    p, gold, bone, dk = "#5a3a7c", "#e8ae2c", "#f7f5ef", "#1f1a24"
    b = path("M10 95C6 90 13 87 16 92L70 113C76 110 79 117 73 119C73 125 66 124 66 119L14 100C9 103 6 98 10 95Z", bone, stroke=dk, sw=1.1)
    k.add(b, f'<g transform="translate(82 0) scale(-1 1)">{b}</g>', path("M13 94C18 88 24 88 30 92L24 104L18 98L12 101Z", gold, stroke=dk, sw=.8),
          path("M19 92C22 84 25 74 26 62C26 55 32 50 36 52C38 57 42 58 45 50C52 52 60 60 64 70C68 80 74 84 77 92C70 97 62 96 58 92L30 84C26 90 22 94 19 92Z", p, stroke=gold, sw=2.4), path("M19 92C22 84 25 74 26 62C26 55 32 50 36 52C38 57 42 58 45 50C52 52 60 60 64 70C68 80 74 84 77 92C70 97 62 96 58 92L30 84C26 90 22 94 19 92Z", "none", stroke=dk, sw=.6),
          path("M28 78C36 70 54 70 58 82C60 90 58 96 54 98L53 108H33L32 99C26 96 24 86 28 78Z", bone, stroke=dk, sw=1.2), path("M28 78C36 70 54 70 58 82L57 85C50 76 36 75 27 82Z", gold, stroke=dk, sw=.8),
          path("M30 84L40 87C41 93 32 95 30 91ZM45 87L55 84C56 91 47 95 45 92Z", dk), path("M41 95L43 91L45 95Z", dk), path("M34 100H52M37 98V105M41 98V106M45 98V106M49 98V105", "none", stroke=dk, sw=.9),
          g(lab(0, 0, "ECU", 12, gold, 20, SLABF, "900"), 45, 69, 1, rotate=-5), circle(60.6, 91, 2.6, "none", stroke=gold, sw=1.4))
    k.layers[:] = [g("".join(k.layers), 3, 8, .9)]
    tag(k, "East Carolina University", "#6a5a90", 16, 152, ROMAN, y=137, weight="400")


@college("Eastern Mennonite University", sx=(20, 226), digits="#1f2a5c", dots=True, low=False, face=lambda k: k.lin([(0, "#e6f3f7"), (.28, "#f3f3ea"), (.6, "#ecd9a0"), (.85, "#e3bf6a")]), head="#2f3fc0", box="#4a58c0")
def _(k):
    c = "#4a55c0"
    ray = [(243, 42, 249, 72, 252, 42), (257, 42, 254, 76, 270, 42), (275, 42, 262, 80, 292, 44), (292, 50, 270, 84, 292, 64), (292, 70, 274, 90, 292, 80), (292, 86, 277, 96, 292, 94), (292, 99, 279, 102, 292, 107)]
    k.add("".join(poly([(a, b), (c1, d), (e, f)], c) for a, b, c1, d, e, f in ray), path("M4 122C30 114 60 118 90 119C140 124 180 122 206 121L226 115L240 122C258 128 280 126 296 128V146H4Z", "#1f6a4a"))
    caps(k, "EASTERN MENNONITE UNIVERSITY", 150, 138, 158, 12.4, "#eef3e4", GOUDY)


@college("Eastern Virginia Medical School", digits="#1f3a80", head="#2a45b0", box="#3a52b8", face="#eef2f7")
def _(k):
    b = "#2f47b8"
    loop = lambda x: path(f"M{x} 66C{x - 6} 66 {x - 6} 72 {x - 3} 75L{x + 9} 88C{x + 12} 92 {x + 11} 96 {x + 6} 96M{x + 6} 66C{x + 12} 66 {x + 12} 72 {x + 9} 75L{x - 3} 88C{x - 6} 92 {x - 5} 96 {x} 96", "none", stroke=b, sw=2.6)
    k.add(ring(41, 77, 28, b, "EASTERN VIRGINIA MEDICAL SCHOOL", "1973", "#f6f8fc", 5.4, .72, spans=(258, 34), family=SANS), g(loop(33) + loop(41) + loop(49), 41 * .36, 81 * .36, .64),
          lab(41, 112, "EASTERN VIRGINIA", 7.4, b, 56, ROMAN), lab(41, 119, "MEDICAL SCHOOL", 7.4, b, 54, ROMAN))
    caps(k, "EASTERN VIRGINIA MEDICAL SCHOOL", 150, 138, 160, 13, b, GOUDY)


@college("Emory & Henry University", plain=True, face="#f4f5f7", head=AZURE, box=AZURE)
def _(k):
    n, gold = "#26406c", "#d9ae3a"
    k.add(lab(42, 74, "E&H", 26, n, 50, BODONI), path("M25 81C36 78.6 48 78.6 59 81C59 96 53 105 42 110C31 105 25 96 25 81Z", "#fdfdfd", stroke=gold, sw=1.4), path("M27.6 83C37 81 47 81 56.4 83C56 95 51 102 42 106.6C33 102 28 95 27.6 83Z", n),
          lab(42, 89, "1836", 6, gold, 14, ROMAN), rect(32, 90.4, 20, 2.2, gold), circle(32, 93, 1.6, gold), circle(52, 93, 1.6, gold), "".join(rect(35 + i * 3.8, 93.4, 2, 8 + (2 if i in (1, 2) else 0), gold) for i in range(4)))
    k.over(text(114, 137, "EMORY", 13, n, "600", GOUDY, "end", fit=42), text(119.6, 137, "&", 10, n, "400", GOUDY, style="italic"), text(125, 137, "HENRY UNIVERSITY", 13, n, "600", GOUDY, "start", fit=102))


@college("Ferrum College", low=False, digits="#30368a", face="#f6f6f7", head="#3a5cb8", box="#3a62bc")
def _(k):
    y = "#f2b92e"
    k.add(lab(41, 54, "FERRUM", 12, INK, 57, SERIF), lab(41, 117, "COLLEGE", 11, INK, 58, SERIF),
          # a black panther springing over a gold F
          path("M22 94C14 86 13 72 20 66C25 61 33 62 36 58C44 56 50 60 58 60C64 61 68 66 65 71C61 70 56 71 52 74L45 79C47 84 44 88 40 88C36 84 32 82 30 86C27 80 22 84 26 96Z", INK), path("M24 90C19 84 19 74 26 70M34 62C38 66 44 66 48 63M58 63L62 66", "none", stroke="#8d9196", sw=1.2),
          path("M41 75C38 78 39 83 43 84L45 79Z", RED), circle(38.6, 73.6, 1.2, y),
          path("M41 76H62L59 87L54 84H48L47 90H53L51 97H45L44 103H48L47 109H27L29 103H33L39 82H35Z", y, stroke=INK, sw=2), path("M42 94L56 98L42 97Z", INK), path("M60 72C56 70 52 72 50 75", "none", stroke=INK, sw=2.4))
    band(k, "#f0b93a", 120, 24)
    k.over(rect(6, 118.6, 288, 1.4, INK), lab(30, 137, "1913", 12, INK, 30, SLABF), lab(268, 137, "2013", 12, "#5a4420", 30, SLABF, "400"), lab(150, 137, "In Historic Virginia", 14, "#4a3a18", 118, GOUDY, "400", style="italic"), circle(64, 132, 2.7, WHITE), circle(236, 132, 2.7, WHITE))


@college("Florida State University", digits="#1f4584", face="#f6f7f8", head="#1f6cae", box=AZURE)
def _(k):
    g_, gold, sk = "#7a2536", "#c8ae72", "#f6f1e8"
    # an anonymous profile in a garnet and black roundel, a plain feathered spear below
    k.add(circle(40, 76, 27, INK), path("M40 49A27 27 0 0 1 40 103Z", g_), circle(40, 76, 27, "none", stroke=gold, sw=2.2), circle(40, 76, 28.4, "none", stroke=INK, sw=1),
          path("M32 62C35 55 48 54 52 60C55 64 54 67 53 69L57 75L54 77C55 80 54 82 52 83C53 88 49 90 44 88L43 97C36 97 32 92 32 86C28 82 28 70 32 62Z", sk, stroke=INK, sw=1),
          path("M30 64C32 54 46 50 53 57C46 57 40 61 38 67L36 78C32 77 29 72 30 64Z", INK), path("M45 67C48 65 51 66 52 68M46 70H50", "none", stroke=INK, sw=1.4), path("M42 74L50 71M41.6 78L49.4 75.4", "none", stroke="#c8303a", sw=1.8), path("M47 84L53 83", "none", stroke=INK, sw=1),
          path("M22 82L56 100", "none", stroke=gold, sw=2.4), path("M26 82C36 82 48 90 60 103C46 102 34 96 26 82Z", "#a8424e", stroke=gold, sw=1.2), path("M28 84L56 101M36 86L38 92M43 89L46 97", "none", stroke="#f0e0b0", sw=.9), circle(22, 81.4, 4.4, "#b8604a", stroke=gold, sw=1.2))
    tag(k, "FLORIDA STATE", "#a23844", 15, 122, "'Copperplate','Rockwell Extra Bold',Rockwell,sans-serif", y=136)


# ------------------------------------------------------------------ G to H

def _gm(x, y, s):
    """Interlocked G and M in green with a gold inline."""
    gr, gold = "#1f5f3a", "#f2c02e"
    d = "M24 5C20 0 8 0 4 8C0 18 6 28 15 28C22 28 24 24 24 18H15M25 40V18L35 30L45 18V40"
    return g(path(d, "none", stroke=gr, sw=7, join="miter") + path(d, "none", stroke=gold, sw=2.4, join="miter"), x, y, s)


@college("George Mason Univ. Patriots (redesign)", plain=True, low=False, face="#fafafa", head="#1f6a44", box="#1f5a3a")
def _(k):
    y = "#fbe6ae"
    k.add(clip(k, "M6 6H294V119H6Z", path("M90 0C90 50 56 76 6 76", "none", stroke=y, sw=17) + path("M126 0C126 66 80 110 6 110", "none", stroke=y, sw=17) + path("M214 20H300M250 22V60M224 60L262 120M284 40L262 80L240 60M288 60V120", "none", stroke=y, sw=17)), _gm(18, 66, 1))
    band(k, "#1f5a3a", 119, 25)
    tag(k, "GEORGE MASON UNIVERSITY", "#f2c02e", 11, 128, FUT, y=136, weight="800")
    k.over(circle(64, 132, 2.7, WHITE), circle(236, 132, 2.7, WHITE))


@college("George Mason University (redesign)", plain=True, low=False, face="#fafafa", head="#f6c52c", box="#e9efe9", ink="#1f5a3a")
def _(k):
    gr = "#1f5a3a"
    band(k, gr, 6, 35)
    k.add(_gm(24, 52, .76), lab(42, 95, "GEORGE", 9.6, gr, 42, FUT, "900"), lab(42, 104.6, "MASON", 10.6, gr, 42, FUT, "900"), lab(42, 111.4, "UNIVERSITY", 6.4, gr, 42, FUT, "900"))
    band(k, gr, 119, 25)
    tag(k, "GEORGE MASON UNIVERSITY", "#f2c02e", 11, 128, FUT, y=136, weight="800")
    k.over(circle(64, 132, 2.7, WHITE), circle(236, 132, 2.7, WHITE))


@college("Georgetown University", dots=True, digits="#24307c", face=ICE, head="#2f45b8", box="#3a52bc")
def _(k):
    d = "#55586a"
    k.add(ellipse(42, 78, 25, 30, "#f4f8f8", stroke=d, sw=1.6), "".join(g(path("M-2 0C-2 -4 2 -4 2 0Z", d), 42 + 25.6 * math.cos(a * .262), 78 + 30.6 * math.sin(a * .262), .9, rotate=a * 15 + 90) for a in range(24)), ellipse(42, 78, 17.4, 22, "none", stroke=d, sw=1),
          ins.arc_text("COLLEGIUM GEORGIOPOLITANUM", 20, 0, 4.4, d, cx=42, cy=76, span=230),
          g(ins.eagle_up("#7d8092", "#3a3c4a", "#e4e8ea", "#7d8092", shield=True), 42, 76, .32), circle(35, 90, 4, "none", stroke=d, sw=1), path("M35 86V94M31 90H39M48 86V95M45 88H51M42 62V68M39 64.6H45", "none", stroke=d, sw=1.1), path("M26 106C34 112 50 112 58 106", "none", stroke=d, sw=2), lab(42, 118, "1789", 5, d, 14, ROMAN))
    caps(k, "GEORGETOWN UNIVERSITY", 150, 137, 152, 14.5, "#4a4e64", GOUDY)


@college("Georgia Tech", dots=True, digits="#2a3590", face=ICE, head="#2f45b8", box="#3a52bc")
def _(k):
    gold, n = "#e3c23c", "#1c1c28"
    k.add(v.word("T", 45, 84, 30, 24, gold, n, s=7, ew=1.5), path("M54 76V84C46 84 47 81 41 80C32 80 27 86 27 92C27 99 33 102 41 102C46 102 49 100 50 97V94H43V89H57V96C56 104 50 109 40 109C27 109 18 103 18 92C18 81 27 74 38 74C44 74 47 76 49 78L50 76Z", gold, stroke=n, sw=1.8, join="round"),
          v.word("T", 45, 86, 31, 25, gold, n, s=7, ew=1.5))
    tag(k, "GEORGIA TECH", "#2a3f9c", 15.5, 124, OPT, y=138)


@college("Germanna Community College", digits="#2a3568", sx=(78, 276), face=GREY, head="#3560a8", box="#3f6ab0")
def _(k):
    r = "#b3303a"
    k.add(rect(13, 57, 44, 57, r), clip(k, "M13 50H72V114H13Z", path("M29 58C17 62 12 72 14 84C16 100 27 109 41 108C49 107 54 104 57 100L62 103L70 95L56 72L31 83L36 92L46 88C44 94 40 96 35 95C27 93 24 84 26 77C27 73 29 71 32 70Z", "#201c20", stroke="#cfcdd0", sw=1.4)))
    k.over(lab(150, 133, "GERMANNA", 17, "#b03a44", 104, "Futura,'Century Gothic','Avenir Next',sans-serif", "500"), lab(150, 142.6, "COMMUNITY COLLEGE", 9.4, INK, 98, OPT))


@college("Hampden-Sydney College", sx=(22, 222), digits="#2a3590", dots=True, face=ICE, head="#2f45b8", box="#3a52bc")
def _(k):
    n, r, y = "#20243c", "#d02a34", "#e8c832"
    sh = "M237 56C250 51 270 51 283 56V76C283 92 272 104 260 111C248 104 237 92 237 76Z"
    k.add(clip(k, sh, rect(230, 48, 60, 66, "#f6fafa") + path("M230 60L252 82L230 100ZM290 60L268 82L290 100Z", y) + path("M236 52L288 112M284 52L232 112", "none", stroke=n, sw=14) + path("M236 52L288 112M284 52L232 112", "none", stroke=r, sw=11.4)), path(sh, "none", stroke=n, sw=2),
          path("M251 58C254 62 257 58 260 56C263 58 266 62 269 58L267 66L261 74H259L253 66Z", n), path("M254 98L252 92C256 88 264 88 268 92L266 98L260 106Z", n), path("M241 74L246 71L248 80L245 87L241 82ZM279 74L274 71L272 80L275 87L279 82Z", n),
          path("M252 77C255 74 258 75 260 77C262 75 265 74 268 77V88C265 86 262 86 260 88C258 86 255 86 252 88Z", WHITE, stroke=n, sw=1), path("M260 77V88M254 80H258M262 80H266M254 83H258M262 83H266", "none", stroke=n, sw=.7))
    tag(k, "HAMPDEN-SYDNEY", "#b8404a", 15, 142, GOUDY, y=137.5, weight="600")


@college("Hampton University", dots=True, digits=INK, head="#2430d0", box="#2f3fd0", face="#fdfdfe")
def _(k):
    b = "#2430c8"
    k.add("".join(circle(42 + 27 * math.cos(i * math.pi / 14), 78 + 27 * math.sin(i * math.pi / 14), 3.4, b) for i in range(28)), circle(42, 78, 28, b), circle(42, 78, 19.6, WHITE),
          ins.arc_text("HAMPTON UNIVERSITY", 21.4, 0, 5.6, WHITE, cx=42, cy=78, span=214, family=SANS, weight="800"), ins.arc_text("1868", 21.4, 180, 5.6, WHITE, cx=42, cy=78, span=36, inside=True, family=SANS, weight="800"),
          clip(k, "M42 59A19 19 0 1 0 42.1 59Z", path("M22 82H62V100H22Z", b) + path("M26 80C30 72 36 70 42 72C50 68 56 74 60 80Z", b) + path("M24 86H60M26 90H58M30 94H54", "none", stroke=WHITE, sw=1.4) + path("M32 82V74H36V70L41 66L46 70V74H52V82Z", WHITE, stroke=b, sw=1) + path("M36 76V80M41 72V80M47 76V80", "none", stroke=b, sw=1.4) + "".join(line(42 + 9 * math.cos(math.radians(a)), 74 + 9 * math.sin(math.radians(a)), 42 + 15 * math.cos(math.radians(a)), 74 + 15 * math.sin(math.radians(a)), b, 1) for a in range(200, 341, 20))))
    tag(k, "HAMPTON UNIVERSITY", b, 15, 156, "'News Gothic MT','Gill Sans',Arial,sans-serif", y=138)


@college("Hollins University", dots=True, digits="#17205a", head="#2430b8", box="#3a45b8", face="#fafbfc")
def _(k):
    y, n = "#f2e024", "#1f2470"
    k.add(ellipse(50, 78, 22.6, 31, n), ellipse(50, 78, 21.8, 30.2, y), ellipse(50, 78, 16, 24, n), clip(k, "M34.8 78A15.2 23.2 0 1 0 65.2 78A15.2 23.2 0 1 0 34.8 78Z",
          rect(30, 50, 40, 60, "#f8fafc") + path("M32 71C38 66 44 68 50 65C56 67 62 66 68 71V78H32Z", "#2436a8") + rect(30, 77, 40, 34, "#4f8a4a") + path("M34 96L50 79L66 96", "none", stroke=n, sw=6.4) + path("M34 96L50 79L66 96", "none", stroke=y, sw=4.6) + path("M42 100C44 97 48 97 50 99C52 97 56 97 58 100L57 104C54 102 52 102 50 104C48 102 46 102 43 104Z", WHITE, stroke=n, sw=.7)),
          lab(50, 63, "1842", 4.6, n, 11, ROMAN), ins.arc_text("HOLLINS UNIVERSITY", 17.4, 0, 4.4, n, cx=50, cy=69.4, span=190), "".join(circle(x, y1, .8, n) for x, y1 in ((36, 98), (42, 104), (50, 106), (58, 104), (64, 98))))
    tag(k, "Hollins University", "#25272e", 16.6, 120, GOUDY, y=137.5, weight="400")


# ------------------------------------------------------------------ J to M

@college("J. Sargeant Reynolds Community", digits="#1f4584", head="#17181c", box="#2a2c32", face="#fafcfe")
def _(k):
    b = "#1f66d0"
    k.add(path("M38 63V96C38 104 35 109 30.6 113M41 119.6C48 114 51 108 51 98V66C51 57 55 52 60 48M64 112V72C64 66 66 63 69.6 60.6", "none", stroke=b, sw=6.4))
    tag(k, "J. S. Reynolds Community College", "#25272e", 14, 164, "'Arial Narrow','Helvetica Neue Condensed',Arial,sans-serif", y=138)


@college("James Madison University Seal", sx=(78, 284), digits="#24386c", face=lambda k: k.lin([(0, "#553688"), (.18, "#8d7ab4"), (.38, "#e6e2ec"), (.55, "#efe8cc"), (.8, "#dcbc4a"), (1, "#d2a92c")]), head="#f1eef6", box="#e4e0ee", ink="#6a5a90", low=False)
def _(k):
    p = "#5a4688"
    k.add(ring(41, 80, 27.4, p, "JAMES MADISON UNIVERSITY", "1908", "#f1eee8", 5.4, .7, spans=(236, 36)), circle(41, 80, 16.6, "none", stroke=p, sw=.7),
          path("M31 74H51V84C51 90 46 93 41 95C36 93 31 90 31 84Z", "#e2dcec", stroke=p, sw=1.1), path("M31 74L51 90M51 74L31 90", "none", stroke=p, sw=1), path("M33 74C31 68 36 66 41 70C46 66 51 68 49 74M41 64V70M38 66H44", "none", stroke=p, sw=1.2), path("M37 86C38 82 44 82 45 86C44 90 38 90 37 86Z", p))
    k.over(lab(29, 137, "1908", 15, "#4a3a5e", 36, OPT, "600"), lab(270, 137, "2008", 15, "#4a3a5e", 36, OPT, "600"), lab(150, 136, "JAMES MADISON UNIVERSITY", 11.6, "#4a3a5e", 158, OPT, "600"))


@college("Jefferson Col of Health Sci", digits="#24407c", head="#2a62d0", box="#2f6fd4", face="#fdfdfe")
def _(k):
    b, n = "#1f4fd8", "#8a92a4"
    k.add(path("M28 50C32 46 38 49 42 47C48 45 52 49 56 51C62 53 60 59 62 64C64 70 60 74 57 78C54 83 48 81 43 84C37 85 33 82 29 80C23 78 24 72 22 67C20 61 24 58 25 54C26 52 26 51 28 50Z", b), circle(42, 65.6, 13.4, "none", stroke="#5f86ea", sw=1),
          text(42, 72, "Jc", 20, WHITE, "400", SCRIPT, style="italic"), lab(42, 94, "JEFFERSON COLLEGE", 6.2, n, 54, GOUDY, "400"), lab(42, 101, "of HEALTH SCIENCES", 6.2, n, 54, GOUDY, "400"))
    k.over(rect(86, 117, 128, .9, "#3a4458"), lab(150, 126.6, "JEFFERSON COLLEGE", 11, "#3a4458", 126, GOUDY, "400"), lab(150, 137, "of HEALTH SCIENCES", 11, "#3a4458", 126, GOUDY, "400"), rect(86, 139.6, 128, .9, "#3a4458"))


@college("Laurel Ridge Community College (formerly Lord Fairfax Community College)", plain=True, low=False, face="#f6f6f7", head="#1f3f5c", box="#1f3a5c")
def _(k):
    gr, n = "#6cb545", "#1f3a60"
    band(k, gr, 6, 35)
    band(k, n, 118, 26)
    leaf = lambda x, y, r, s=1: g(path("M0 0C-6 -6 -6 -14 1 -21C7 -13 7 -5 0 0Z", gr), x, y, s, rotate=r)
    k.add(path("M34 126C34 114 40 108 46 102C54 92 58 78 54 60", "none", stroke="#f6f6f7", sw=5.4), path("M34 126C34 114 40 108 46 102C54 92 58 78 54 60", "none", stroke=gr, sw=3), g(path("M0 2C-9 -6 -8 -16 1 -25C9 -15 9 -5 0 2Z", gr, stroke="#f6f6f7", sw=1.4), 54, 62, .9, rotate=-10),
          leaf(56, 72, 34), leaf(56, 74, -36), leaf(57, 86, 48), leaf(53, 90, -50), leaf(48, 100, 72), leaf(42, 104, -30, .85))
    k.over(text(158, 133, "Laurel", 17, "#f2f5f7", "600", GOUDY, "end", fit=50), text(171, 133, "Ridge", 17, "#f2f5f7", "600", GOUDY, "start", fit=44), g(leaf(0, 0, 20, .4) + leaf(0, 5, -30, .4) + leaf(1, 9, 40, .4), 164, 130), lab(165, 140, "COMMUNITY COLLEGE", 6, "#c9d4de", 98, FUT, "400"))


@college("Liberty University", low=False, digits="#2c3a80", head="#2f55b0", box="#3a62b8", face="#f3f3f5")
def _(k):
    n, r = "#26336c", "#d8262e"
    k.add(v.word("L", 13, 63, 27, 29, r, WHITE, s=9, ew=1.2, edge2=n, ew2=1.4, skew=-10), v.word("U", 34, 74, 30, 31, r, WHITE, s=9, ew=1.2, edge2=n, ew2=1.4, skew=-10),
          path("M14 62C24 50 42 46 54 52C62 56 68 60 71 72C66 68 60 66 56 68C52 72 44 72 38 68C32 66 24 62 14 62Z", WHITE, stroke=n, sw=1.8), path("M22 60C32 54 44 54 50 58M30 63C38 59 46 60 50 62", "none", stroke=n, sw=1.4), path("M52 57L58 60L53 61Z", n), path("M57 61C62 62 67 66 70 71C65 68 60 67 57 68Z", "#e8ebf2", stroke=n, sw=1))
    band(k, "#2447a8", 119, 18, 10, 276)
    tag(k, "LIBERTY UNIVERSITY", WHITE, 14.6, 156, GOUDY, y=133, weight="600")


@college("Longwood University (redesign)", plain=True, face="#f6f7f8", head=AZURE, box=AZURE)
def _(k):
    n = "#1c3350"
    k.add(circle(41, 78, 25.6, "none", stroke=n, sw=2.6), clip(k, "M41 52.6A25.4 25.4 0 1 0 41.1 52.6Z", path("M14 71L41 62L68 71M14 75.4H68M14 79.4H68", "none", stroke=n, sw=2) + "".join(rect(x, 83, 8.6, 24, "none", stroke=n, sw=1.8) for x in (23, 50.4)) + path("M35.6 108V83H46.4V108M37.6 92L41 89.4L44.4 92V108", "none", stroke=n, sw=1.8)))
    tag(k, "LONGWOOD UNIVERSITY", n, 15, 158, GOUDY, y=137, weight="600")


@college("Lynchburg College", digits="#1f2f80", head="#2436b8", box="#2f45bc", face="#eef2f6")
def _(k):
    r = "#c8203a"
    k.add(path("M53 48L56 66H50ZM49 67H57L59 76H47Z", r), path("M27 76C28 68 38 68 39 76Z", r), path("M18 88L33 77L46 86L53 78L70 88V91H18Z", r), lab(33, 109, "100", 21, r, 32, BODONI), path("M50 109V94C50 88 58 88 58 94V109ZM60 92H63V109H60ZM65 92H68V109H65Z", r),
          rect(16, 111.6, 56, 1, INK), lab(44, 121, "1903-2003", 9, INK, 52, GOUDY, "400"))
    tag(k, "LYNCHBURG COLLEGE", "#d0505e", 12.6, 154, GOUDY, y=138, weight="600", ls=1)


@college("Marshall University", digits="#1f2f58", head="#17181c", box="#24262c", face="#fafcfd")
def _(k):
    gr, t = "#1f6a3a", "#d8a35c"
    k.add(v.word("M", 13, 63, 54, 41, gr, WHITE, s=11, ew=1.4, edge2=INK, ew2=1.4), path("M24 54C18 52 16 46 19 41C21 46 25 47 29 48ZM56 54C62 52 64 46 61 41C59 46 55 47 51 48Z", "#f4f0e6", stroke=INK, sw=1.2),
          path("M27 58C25 48 32 42 40 42C48 42 55 48 53 58C55 62 53 67 50 70C49 78 45 84 40 90C35 84 31 78 30 70C27 67 25 62 27 58Z", t, stroke=INK, sw=1.6), path("M29 57L38 63M51 57L42 63", "none", stroke=INK, sw=2.2), path("M30 60L37 64L32 65ZM50 60L43 64L48 65Z", WHITE, stroke=INK, sw=.6), path("M34 74C36 70 44 70 46 74C44 78 36 78 34 74Z", "#4a2c16"), circle(37.4, 74, 1, INK), circle(42.6, 74, 1, INK), path("M36 80H44M32 50C36 46 44 46 48 50", "none", stroke="#8a5a2a", sw=1.3))
    tag(k, "Marshall University", INK, 20, 162, "'Times New Roman Condensed','Times New Roman',serif", y=138.5, weight="500")


@college("Mary Baldwin University", digits="#2a3f80", face=GREY, head="#3a62b8", box="#4a6ebc")
def _(k):
    y, gr = "#f2b63a", "#77706c"
    k.add(path("M15 58H23L32 80L40 58H49L44 74V88H39V70L31 89H29L19 66V86L21 88H14L16 86V60Z", y), path("M50 58H58C69 58 69 71 60 72C72 73 72 88 59 88H42L45 78L50 62ZM56 61V70C62 70 62 61 56 61ZM56 74V85C64 85 64 74 56 74Z", gr),
          lab(42, 98, "MARY BALDWIN", 8.6, gr, 56, "'Avenir Next Condensed','Gill Sans',sans-serif", "600"), lab(42, 106.6, "UNIVERSITY", 7.6, gr, 56, "'Avenir Next Condensed','Gill Sans',sans-serif", "400"))
    tag(k, "MARY BALDWIN UNIVERSITY", "#6f6a68", 14.5, 162, "'Avenir Next Condensed','Gill Sans',sans-serif", y=139, weight="600")


@college("Marymount University", digits="#2430a4", head="#2a45c4", box="#2f4fc8", face="#f6f8fe")
def _(k):
    b, y = "#2436b0", "#e8c83a"
    k.add(circle(38, 78, 27, b), circle(38, 78, 20, "#fafbfe"), ins.arc_text("MARYMOUNT UNIVERSITY", 21.6, 0, 5.4, WHITE, cx=38, cy=78, span=214, family=SANS), ins.arc_text("DIRIGE DOMINE DEUS", 21.6, 180, 3.8, WHITE, cx=38, cy=78, span=112, inside=True, family=SANS),
          path("M28 70H48V84C48 90 42 92 38 96C34 92 28 90 28 84Z", b), path("M30.6 72.6H45.4V83C45.4 88 41 90 38 92.6C35 90 30.6 88 30.6 83Z", WHITE), path("M33 73V82L38 78V88M38 73V78L43 74V83", "none", stroke=b, sw=2), circle(43.6, 76, 1.6, RED), path("M31 85L37 90", "none", stroke="#3fa86a", sw=1.6),
          path("M38 60V70M29 66H47M38 96V101", "none", stroke="#8a6a1c", sw=3.8), path("M38 60V70M29 66H47M38 96V101", "none", stroke=y, sw=2.6))
    tag(k, "MARYMOUNT UNIVERSITY", "#2a3f9c", 13.6, 160, GOUDY, y=137, weight="600")


@college("Mountain Empire Community Coll", digits="#1f2f58", head="#1f2f62", box="#1f2f62", face="#f3f5f8", low=False)
def _(k):
    t = "#1f8f72"
    k.add(path("M14 104L43 55L49 66L45 72L51 66L55 74L52 79L56 75L72 104H62L54 91L46 104L36 86L25 104Z", t), path("M6 122C26 122 34 116 50 119C66 124 78 118 92 122C108 126 116 112 130 113C146 114 150 125 166 123C180 121 186 112 200 113C216 115 226 122 240 121C256 119 276 117 294 121V142H6Z", k.lin([(0, "#1f8f72"), (.35, "#8fcdb8"), (.75, "#f0f5f5")])))
    k.over(lab(150, 131, "MOUNTAIN EMPIRE", 13, "#1f3f80", 150, "'Copperplate','Bookman Old Style',Georgia,serif"), text(150, 143, "Community College", 13, "#1f3f80", "700", "'Brush Script MT','Apple Chancery',cursive", style="italic", fit=122), circle(64, 132, 2.7, WHITE, stroke="#c3cbd4", sw=.6), circle(236, 132, 2.7, WHITE, stroke="#c3cbd4", sw=.6))


# ------------------------------------------------------------------ N to P

@college("NC State University", low=False, digits="#30386c", face=GREY, head="#3f62b0", box="#4a6cb4")
def _(k):
    r = "#c62a2c"
    d = "M22 49H58L67 58V75H52V65H28V72L33 77H58L68 87V108L58 119H22L12 108V96H27V104H53V95L48 90H22L12 80V58Z"
    k.add(path(d, INK, stroke=INK, sw=6, join="miter"), path(d, WHITE, stroke=WHITE, sw=3.4, join="miter"), path(d, r), v.word("N", 28, 62, 25, 17, r, WHITE, s=5.4, ew=1.1, foot=False), path("M53 99V95L50 91H31L27 95V107L31 111H50L53 107V103M53 91V97M53 103V111", "none", stroke=WHITE, sw=8), path("M53 99V95L50 91H31L27 95V107L31 111H50L53 107V103M53 91V97M53 103V111", "none", stroke=r, sw=5))
    band(k, "#c8322c", 124, 20)
    k.over(text(152, 139, "NC STATE", 15, WHITE, "800", "'Avenir Next Condensed','Gill Sans',sans-serif", "end", fit=62), text(156, 139, "UNIVERSITY", 15, WHITE, "400", "'Avenir Next Condensed','Gill Sans',sans-serif", "start", fit=72), circle(66, 133, 2.7, WHITE), circle(242, 133, 2.7, WHITE))


@college("Norfolk State University", dots=True, digits="#2a3460", head="#2436b0", box="#3a4cb4", face="#eefaf9")
def _(k):
    t, n = "#3fb88a", "#3a4a5a"
    k.add(ring(42, 77, 31, n, "NORFOLK STATE UNIVERSITY", "SPARTANS", "#f4fbfa", 5.6, .76, ink=t, spans=(214, 62), family=SANS),
          path("M24 74C22 60 34 54 46 56C58 57 62 64 66 62C62 70 56 70 52 70L50 76C44 66 32 66 28 78Z", "#f0e3a4", stroke="#8a9a2c", sw=1.4), path("M26 68C34 58 48 58 58 64M27 73C34 64 44 63 52 67", "none", stroke="#8a9a2c", sw=1.2),
          path("M28 78C30 68 42 66 50 74L52 84L54 88L51 90L51 95C46 98 42 94 40 90C36 92 30 88 28 78Z", "#8fd8b8", stroke=t, sw=1.3), path("M40 90L42 80L51 84M44 76L51 78", "none", stroke="#2a8a62", sw=1.4), path("M27 84C26 94 34 102 42 104M30 88C34 96 42 98 48 98M36 92L38 104", "none", stroke=t, sw=1.3))
    tag(k, "Norfolk State University", "#2a45b0", 14.4, 154, GOUDY, y=137.6)


@college("Norfolk State University - Tower", low=False, digits="#363a68", face=lambda k: k.lin([(0, "#e8b02c"), (.18, "#ecc668"), (.3, "#e3e4e6"), (.72, "#dfe2e2"), (.86, "#6ab08a"), (1, "#1f8a5a")]), head="#2a3a70", box="#4a5680")
def _(k):
    t, y = "#2a7a58", "#e0a83c"
    k.add(path("M30 88L32 58H38L40 88V97H28Z", t), path("M29 55L36 50L43 55L42 58H31ZM32 60H38M41 56L45 60", t, stroke=t, sw=1), rect(33, 52.6, 5, 4, "#e9eeea"), path("M42 74L46 76V97H42ZM43 84L48 86V97H43Z", t), path("M31.6 97V92C31.6 89 36.4 89 36.4 92V97Z", "#dfe5e1"), path("M18 99C30 95 44 95 58 99C46 99 38 104 30 102Z", y), lab(39, 111, "NORFOLK STATE", 7.6, t, 56, MYRIAD, "800"), lab(39, 118, "UNIVERSITY", 6, "#3a3f42", 32, MYRIAD, "600"))
    k.over(lab(150, 130, "NORFOLK STATE UNIVERSITY", 12.6, INK, 166, FUT, "700"), lab(150, 141.6, "We see the future in you.", 10.4, "#e9f2ec", 112, FUT, "400"), circle(62, 137, 2.7, WHITE), circle(238, 137, 2.7, WHITE))


@college("Northern Virginia Com College", digits="#1f3090", head="#2a62c8", box="#2f6fcc", face="#fdfdfe", low=False)
def _(k):
    gr, y = "#1f6a3c", "#e9d79a"
    k.add(rect(12, 45, 54, 68, gr), lab(39, 59, "NOVA", 16, y, 48, ROMAN, "700"), "".join(g(path("M0 -3L3 0L0 4L-3 0Z", y), 39 + 20.6 * math.cos(math.radians(a)), 86 + 20.6 * math.sin(math.radians(a)), .8, rotate=a) for a in range(-60, 241, 15)),
          circle(39, 86, 15.4, "none", stroke=y, sw=1.4), circle(39, 86, 13, y), circle(39, 86, 9.6, gr), path("M32 88C34 80 44 80 46 88L39 92ZM35 82L39 76L43 82", y), ins.arc_text("NORTHERN VIRGINIA", 10.8, 0, 3, gr, cx=39, cy=86, span=220, family=SANS, weight="800"))
    k.over(lab(150, 129, "NORTHERN VIRGINIA COMMUNITY COLLEGE", 14, "#2a6a44", 252, "'Times New Roman Condensed','Times New Roman',serif", "600"), circle(64, 140, 2.4, WHITE, stroke="#d0d6dc", sw=.6), circle(236, 140, 2.4, WHITE, stroke="#d0d6dc", sw=.6))


@college("Ohio State University", dots=True, digits="#1a2348", head="#2a36b8", box="#4a50b0", face="#f8fbfa")
def _(k):
    r, gr = "#d0244c", "#1f7a34"
    lf = lambda x, y, x1, y1, w: (lambda dx, dy, L: path(f"M{x} {y}C{x + dx * .3 - dy / L * w:.1f} {y + dy * .3 + dx / L * w:.1f} {x + dx * .7 - dy / L * w * .8:.1f} {y + dy * .7 + dx / L * w * .8:.1f} {x1} {y1}C{x + dx * .7 + dy / L * w * .8:.1f} {y + dy * .7 - dx / L * w * .8:.1f} {x + dx * .3 + dy / L * w:.1f} {y + dy * .3 - dx / L * w:.1f} {x} {y}Z", gr, stroke="#0f4a1c", sw=.9))(x1 - x, y1 - y, ((x1 - x) ** 2 + (y1 - y) ** 2) ** .5)
    k.add(v.word("O", 17, 52, 46, 64, r, WHITE, s=12, ew=1, edge2="#e88aa0", ew2=.7), lf(33, 74, 50, 46, 5.4), lf(33, 75, 66, 70, 4.6), lf(33, 77, 68, 86, 5.4), lf(33, 78, 56, 112, 7), lf(33, 78, 34, 120, 6.4),
          path("M33 76C28 72 24 68 16 62", "none", stroke=INK, sw=2.4), circle(19, 74, 5, INK), circle(26, 78, 4.4, INK), circle(18, 73, 1.6, "#a86a3a"), circle(25.6, 77.4, 1.4, "#a86a3a"))
    tag(k, "OHIO STATE", "#c02a50", 20, 170, ROMAN, y=139, weight="600")


def _crown(cx, y, s, c, lt):
    return g(path("M-13 -10C-17 -4 -14 4 -10 9H-6C-10 4 -12 -4 -9 -9ZM-5 -13C-8 -4 -6 4 -4 9H-1.4V-13ZM13 -10C17 -4 14 4 10 9H6C10 4 12 -4 9 -9ZM5 -13C8 -4 6 4 4 9H1.4V-13Z", c) + rect(-10, 11.6, 20, 2.4, lt) + rect(-10, 15.4, 20, 1.4, lt) + circle(0, -16.4, 1.7, lt), cx, y, s)


@college("Old Dominion University", low=False, digits="#1f2f58", head="#1f2f58", box="#1f2f58", face="#fdfdfd")
def _(k):
    n = "#1f2f5c"
    k.add(_crown(45, 66, .92, n, "#8fc4dc"), lab(45, 103, "ODU", 26, n, 55, "'Trajan Pro','Times New Roman',serif", "700"))
    k.over(rect(8, 122.4, 284, 1.2, n), path("M8 142C100 138 200 138 292 139V140.6C200 140 100 140 8 144Z", n))
    tag(k, "OLD DOMINION UNIVERSITY", n, 12, 158, "'Trajan Pro','Times New Roman',serif", y=135.4)


@college("Paul D Camp Community College", mid=(14, 280, 110, 182), low=False, digits="#232c84", head="#2436b8", box="#2f4fc0", face="#fdfdfe")
def _(k):
    gr, o = "#1f5c3a", "#e8b88a"
    blobs = ((124, 76, 6), (131, 71, 7), (139, 67, 6.4), (148, 65, 7), (156, 69, 7), (164, 67, 6.4), (170, 73, 6), (134, 79, 7), (144, 76, 8), (154, 78, 8), (164, 78, 7), (127, 82, 5), (172, 80, 4.6), (148, 84, 6), (139, 85, 5), (158, 85, 5))
    leaves = "".join(circle(round(x + r * .9 * math.cos(i * 1.05), 1), round(y + r * .9 * math.sin(i * 1.05), 1), round(r * .34, 1), gr) for x, y, r in blobs for i in range(6))
    k.add("".join(ellipse(x, y, r * .8, r * .62, gr) for x, y, r in blobs), leaves, path("M128 82V91M136 84V88M148 82V95M162 84V91", "none", stroke=gr, sw=1.3))
    k.over(rect(14, 115, 78, 1.8, gr), rect(208, 115, 74, 1.8, gr), rect(14, 120, 78, 1.4, o), rect(208, 120, 74, 1.4, o), lab(101, 131, "P", 24, gr, 15, GOUDY, "400"), g(text(0, 0, "AUL D. CAM", 14, gr, "400", GOUDY), 150, 124.6), lab(199, 131, "P", 24, gr, 15, GOUDY, "400"), lab(148, 133, "COMMUNITY COLLEGE", 7.6, o, 82, GOUDY, "600"),
           circle(62, 134, 2.4, WHITE, stroke="#d0d6dc", sw=.6), circle(236, 134, 2.4, WHITE, stroke="#d0d6dc", sw=.6))


@college("Penn State University", dots=True, digits="#2a3380", face=ICE, head="#2f45b8", box="#3a52bc")
def _(k):
    b, m = "#2f4aa0", "#6c96e8"
    k.add(path("M21 62C19 54 26 50 32 55C40 58 50 58 58 55C64 50 71 54 69 62C68 66 66 68 65 72C68 82 66 92 60 98C58 104 52 109 45 109C38 109 32 104 30 98C24 92 22 82 25 72C24 68 22 66 21 62Z", "#e8f8fb", stroke=b, sw=1.7),
          path("M28 74C32 71 38 73 40 78C36 82 30 81 28 78ZM62 74C58 71 52 73 50 78C54 82 60 81 62 78Z", m, stroke=b, sw=1), path("M38 95C40 91 50 91 52 95C50 100 47 101 45 102C43 101 40 100 38 95Z", m, stroke=b, sw=1), path("M40 80L40 92M50 80V92M45 102V105M36 104C40 107 43 106 45 105C47 106 50 107 54 104", "none", stroke=b, sw=1.4), path("M25 84C28 86 31 90 32 97M65 84C62 86 59 90 58 97", m, stroke=b, sw=1), path("M32 56L36 62M58 56L54 62M26 58L30 64M64 58L60 64", "none", stroke=m, sw=1.4))
    tag(k, "PENN STATE", "#2a45a0", 17, 112, GOUDY, y=138, weight="600")


@college("Piedmont Virginia Community College", digits="#1f4078", head="#2a5cb8", box="#2f62bc", face="#eef1f5")
def _(k):
    r, b = "#b8263c", "#3a62b0"
    k.add(path("M14 66C26 52 52 50 70 62C52 54 30 56 16 67Z", "#1f4a94"), lab(43, 87, "PVCC", 25, r, 56, SANS, "900", style="italic"), lab(43, 94.6, "PIEDMONT  VIRGINIA", 6, b, 57, FUT, "500"), lab(43, 101.4, "COMMUNITY COLLEGE", 6, b, 57, FUT, "500"), rect(14, 103.6, 58, .7, "#d08a90"), lab(43, 109, "Opportunity. Access. Excellence.", 4.4, b, 56, GOUDY, "400"))
    tag(k, "WWW.PVCC.EDU", "#b0303f", 16, 106, "'Avenir Next Condensed','Gill Sans',sans-serif", y=138.5)
