"""Mississippi's health, children's, arts, faith and community plates, drawn
against the Department of Revenue's gallery. ms.py has the frame."""

import math

import emblems as em
import insignia as ins
import motifs as m
from kit import SANS, circle, g, line, path, poly, rect, star
from lettering import lab
from ms import BLK, BRUSHY, CONDENSED, FACE, HEAVY, MYRIAD, OLDSERIF, SERIF, SLABF, TAHOMA, WHITE, ms, panel

SMOKE = "#dde6ea"
SILVER = "#cfd4de"
BRUSH = "'Brush Script MT','Segoe Script',cursive"
KIDS = "'Chalkboard SE','Comic Sans MS',cursive"
FUTURA = "'Century Gothic','Futura','Avenir Next',sans-serif"
SMALL = "'Copperplate','Copperplate Gothic Light',Georgia,serif"




# ------------------------------------------------------------ children

@ms("4-H Club", cd="4H", x0=106, x1=234, sc=BLK, old=True, t="The Power of YOUth", ts=17, tw=148, tc="#1f9a5a", tf=SERIF, tb="600", tk=dict(style="italic"))
def four_h(k):
    k.add(g(m.clover("#1f9a50"), 22, 40, 1.14))


@ms("Children's Advocacy Center", cd="OV", cc="#e0383c", x0=108, x1=232, hc="#e8d04a", face="#dfe4ec", t="I PROTECT CHILDREN", ts=13, tw=104, tc="#3a86c8", tf=CONDENSED, tb="700", ty=131)
def advocacy(k):
    r = "#e2363a"
    panel(k, path("M0 0 L300 0 L300 30 C220 46 80 46 0 30 Z", "#3a72c4"))
    n, b, gr_, y, o = "#2f3f90", "#3a86d0", "#4aa85a", "#f3cf3a", "#f0903a"
    fan = ((-104, 17, n), (-72, 25, b), (-47, 29, gr_), (-22, 30, y), (2, 27, o))
    fingers = "".join(g(rect(-2.4, -q - 3, 4.8, q - 9, c, 2.4), 0, 0, rotate=a) for a, q, c in fan)
    palm = path("M-14 -4 C-14 -13 -6 -17 2 -15 C11 -14 16 -7 15 1 C14 12 7 18 -1 18 C-10 18 -14 8 -14 -4 Z", r)
    hollow = path("M0 10 C-9 4 -9 -6 -3 -6 C-1 -6 0 -4 0 -3 C0 -4 1 -6 4 -6 C9 -5 8 5 0 10 Z", "#dfe4ec")
    hand = fingers + palm + hollow
    k.add(g(hand, 41, 88, .98), g(hand, 71, 88, -.98, sy=.98), path("M51 77 C54 73 58 73 61 77", "none", stroke=o, sw=2.6, cap="round"), circle(52.6, 74, 1.2, "#7a1a1c"), circle(59.4, 74, 1.2, "#7a1a1c"), path("M52 80 C54 83 58 83 60 80", "none", stroke="#fbe6e6", sw=1.2, cap="round"))


@ms("Choose Life", cd="AD", x0=112, x1=242, sc="#1f55a8", hc="#1f55a8", co="#1f55a8", blk="#1f55a8", t="Choose Life", ts=23, tw=124, tc="#1f55a8", tf=KIDS, tb="600", ty=135)
def choose_life(k):
    c = "#1f55a8"
    k.add(path("M50 55 C40 40 16 40 13 58 M12 76 C20 88 36 98 50 105 C64 98 82 88 86 72 M88 60 C86 40 62 40 53 54", "none", stroke=c, sw=2.4, cap="round"))
    k.over(lab(50, 76, "ADOPTION", 16, c, 74, KIDS, "500"))


@ms("Friends of Children's Hospital", s="Q000", cd="CH", x0=110, x1=230, sc="#eef8fc", hc="#eef8fc", face="#8fc4d8", rim="#4a8aa4", t="MISSISSIPPI'S CHILDREN'S HOSPITAL", ts=8.6, tw=134, tc="#eef8fc", tf=CONDENSED, tb="600", ty=138, blk=WHITE, bink="#8fc4d8", co="#eef8fc", hole="#2f4a5a", month=False)
def childrens(k):
    halo = path("M22 58 C18 50 26 44 34 48 C42 42 54 42 60 48 C66 40 78 42 84 50 C92 56 90 68 88 76 C96 84 94 100 84 104 C62 112 36 112 18 106 C10 98 12 84 20 80 C16 72 18 64 22 58 Z", WHITE)
    sun = "".join(poly([(74, 64), (round(74 + 17 * math.cos(math.radians(a - 8)), 1), round(64 + 17 * math.sin(math.radians(a - 8)), 1)), (round(74 + 20 * math.cos(math.radians(a)), 1), round(64 + 20 * math.sin(math.radians(a)), 1)), (round(74 + 17 * math.cos(math.radians(a + 8)), 1), round(64 + 17 * math.sin(math.radians(a + 8)), 1))], "#f3a02c") for a in range(0, 360, 30)) + circle(74, 64, 13, "#fbd03a", stroke="#f3a02c", sw=1)
    bow = "".join(path(f"M{24 - i * 2.4} 84 C{26 - i * 1.6} {62 - i * 3.4} {44} {56 - i * 3.6} {60 - i * .4} {74 - i * 3.6}", "none", stroke=c, sw=3.4) for i, c in enumerate(("#8a4aa8", "#3a86d0", "#4ab05a", "#f0c83a")))
    k.add(halo, sun, bow, g(star(0, 0, 10, "#d8349a"), 30, 60, rotate=-12), circle(27.6, 58.6, 1.1, BLK), circle(32.4, 57.8, 1.1, BLK), path("M27 62.6 C29 64.6 32 64 33.4 61.6", "none", stroke=BLK, sw=.9), circle(70, 62, 1.2, BLK), circle(78, 62, 1.2, BLK), path("M69 67 C72 70.6 77 70.6 80 67", "none", stroke=BLK, sw=1))
    k.over(lab(50, 90, "Friends of", 9, "#3a3a44", 34, KIDS, "500"), lab(53, 102, "Children's Hospital", 13, "#2a2a34", 72, KIDS, "700"))
    k.over(lab(33, 138, "JAN", 15, "#eef8fc", 26, CONDENSED, "600"))


@ms("Le Bonheur Children's Hospital", cd="LB", x0=108, x1=236, sc="#4a4668", cc="#4a4a5a", hc="#33364a", t="", blk="#3a4a86")
def bonheur(k):
    r = "#e2302c"
    k.add(g(path("M36 64 C16 50 0 36 2 18 C4 2 26 -4 36 14 C46 -4 68 2 70 18 C72 36 56 50 36 64 Z", "#8a1a1c", .35), 21, 46, .98, rotate=-14), g(path("M36 64 C16 50 0 36 2 18 C4 2 26 -4 36 14 C46 -4 68 2 70 18 C72 36 56 50 36 64 Z", k.rad([(0, "#f25a4c"), (1, r)], .4, .3)) + path("M36 57 C20 46 7 34 8 19 C10 7 26 3 36 21 C46 3 62 7 64 19 C65 34 52 46 36 57 Z", "none", stroke="#fdf0ee", sw=2.2).replace("/>", ' stroke-dasharray="5 3.4"/>'), 18, 43, .98, rotate=-14))
    k.over(lab(137, 131, "Le B", 15, "#24242a", 27, SERIF, "500"), g(m.heart(r), 151, 121.6, .15), lab(180, 131, "nheur", 15, "#24242a", 36, SERIF, "500"), lab(158, 138.6, "Children's Hospital", 6, r, 58, SERIF, "500"))


@ms("Mississippi Children's Museum", cd="IM", cc="#d87a34", x0=116, x1=236, sc="#2fa070", hc="#d8844a", old=True, low=(116, "#f0a02c"), tab="#e08a4a", t="INSPIRE THE IMAGINATION", ts=12.6, tw=150, tc="#fdf3e2", tf=FUTURA, tb="700", ty=135, sy=43, sh=61)
def museum(k):
    b, dk = "#3a4a8a", "#5a4a3a"
    k.add(path("M23 56 C20 46 34 44 36 52 C36 60 26 60 28 54 C29 50 33 52 32 55", "none", stroke="#8a9a3a", sw=2, cap="round"), path("M30 78 C32 66 40 58 44 60 C48 64 40 76 44 78 C48 76 52 62 57 62 C61 64 54 76 58 78 C64 76 68 66 74 62", "none", stroke=b, sw=2.4, cap="round"), path("M74 62 L82 56 L85 60 L77 65 Z", "#e8842c", stroke=dk, sw=.6), path("M82 56 C86 50 92 50 94 46 C95 54 91 60 85 60 Z", "#d8402c"))
    k.over(lab(54, 90, "MISSISSIPPI", 8, dk, 50, KIDS, "500"), lab(54, 100.6, "CHILDREN'S", 10.4, dk, 56, KIDS, "700"), lab(54, 110, "MUSEUM", 8.6, dk, 42, KIDS, "500"))


@ms("Mississippi After School Alliance", cd="PV", cc="#7ac83a", x0=114, x1=234, hc="#4a9ad0", old=True, t="")
def afterschool(k):
    gr_, b = "#6ac04a", "#3a8ad0"
    k.over(ins.arc_text("AFTERSCHOOL", 27, 0, 12, gr_, span=196, family=HEAVY, weight="900", cx=52, cy=77))
    k.add(circle(52, 77, 24, "none", stroke=b, sw=1.4), "".join(line(52 + 20 * math.cos(math.radians(a)), 77 + 20 * math.sin(math.radians(a)), 52 + 23 * math.cos(math.radians(a)), 77 + 23 * math.sin(math.radians(a)), b, 1.4) for a in range(0, 360, 30)), path("M52 77 L52 62 M52 77 L63 82", "none", stroke=b, sw=2.2, cap="round"), circle(52, 77, 2, b),
          "".join(circle(x, y, 2.2, c) + path(f"M{x} {y + 3} l0 6 M{x - 3} {y + 5} l6 0 M{x} {y + 9} l-2.4 4 M{x} {y + 9} l2.4 4", "none", stroke=c, sw=1.3, cap="round") for x, y, c in ((36, 106, b), (48, 108, gr_), (60, 108, b), (72, 104, gr_))))
    k.over(lab(97, 134, "MS", 13, "#3a8ad0", 18, FUTURA, "600"), lab(140, 134, "Afterschool", 13, gr_, 60, FUTURA, "600"), lab(196, 134, "Alliance", 13, "#3a8ad0", 46, FUTURA, "600"))


@ms("Mississippi Toughest Kids Foundation", cd="TK", x0=112, x1=236, face=SILVER, hc="#33363e", t="SPECIAL NEEDS CAMP", ts=13, tw=142, tc="#24262c", tf=SANS, ty=133, co="#33363e", rim="#a5abb8")
def toughest(k):
    dk = "#2a1f1a"
    k.add(em.ellipse(56, 76, 39, 27, "#3a4a7a"), em.ellipse(56, 76, 37, 25, k.lin([(0, "#c8704a"), (1, "#d9a05a")])), path("M28 92 L28 74 L46 74 L46 92 M26 82 L48 82 M30 74 L30 66 L44 66 L44 74", "none", stroke=dk, sw=1.8), circle(37, 58, 3.4, dk), path("M33 62 L41 62 L41 74 L46 80 L43 82 L36 76 L33 76 Z", dk), path("M22 92 C40 88 72 88 90 90 C82 98 70 101 56 101 C42 101 30 98 22 92 Z", "#8a5a34"))
    k.over(lab(66, 68, "Mississippi's", 7, dk, 36, SERIF, "700"), lab(67, 76, "Toughest Kids", 7, dk, 40, SERIF, "700"), lab(67, 84, "Foundation", 7, dk, 32, SERIF, "700"))


@ms("St. Jude Children's Hospital", cd="SJ", x0=112, x1=246, fat=True, hc="#2a2a30", old=True, hole="#d8303c", tab="#3a3a42", t="", month=False, lowhole=False, sy=43, sh=62)
def st_jude(k):
    c = "#b0123a"
    panel(k, path("M0 116 C90 128 210 128 300 116 L300 150 L0 150 Z", c))
    k.add(g(m.child_prayer("#c41a40"), 24, 48, 1.2))
    k.over(lab(54, 98, "St. Jude Children's", 9, c, 68, SERIF, "600"), lab(54, 107, "Research Hospital", 9, c, 64, SERIF, "600"), lab(150, 138, "Finding cures. Saving children.", 14, "#fbeef1", 146, SERIF, "500", style="italic"), rect(14, 128, 29, 8.4, "#6a0a22", .8), lab(28.5, 134.3, "MONTH", 5.6, WHITE, 21, SANS, "700"))


@ms("Dyslexia Awareness", cd="DX", cc="#e2383a", x0=116, x1=232, hc="#e0504a", old=True, tab="#d8505a", low=(116, "#1f5a94"), t="Dyslexia Awareness", ts=15, tw=134, tc="#eef4fa", tf=KIDS, tb="600", ty=136, sy=43, sh=61)
def dyslexia(k):
    r, dk = "#e23a30", "#7a1a16"
    rays = "".join(line(round(56 + 26 * math.cos(math.radians(a)), 1), round(80 - 26 * math.sin(math.radians(a)), 1), round(56 + 32 * math.cos(math.radians(a)), 1), round(80 - 32 * math.sin(math.radians(a)), 1), "#e8b03a", 1.4) for a in range(20, 161, 14))
    k.add(rays, em.ellipse(58, 66, 15, 9, "#7a8a3a", stroke="#3a4418", sw=1), path("M46 66 C52 58 64 58 71 66 M54 59.6 L52 72 M62 59.6 L64 72", "none", stroke="#3a4418", sw=1), path("M45 64 C40 58 34 60 35 65 C36 70 42 70 46 69 Z", "#9aa84a", stroke="#3a4418", sw=1), circle(39, 63.4, 1.3, BLK), path("M36 67 C38 68 40 68 42 67", "none", stroke="#3a4418", sw=.8), path("M50 73 L48 79 L53 79 L55 74 Z M64 74 L66 79 L71 78 L68 72 Z", "#9aa84a", stroke="#3a4418", sw=.9),
          path("M56 84 C48 76 32 74 20 78 L20 108 C32 104 48 106 56 113 C64 106 80 104 92 108 L92 78 C80 74 64 76 56 84 Z", r, stroke=dk, sw=1.3, join="round"), path("M56 84 L56 113 M24 82 C34 79 46 81 53 87 M88 82 C78 79 66 81 59 87", "none", stroke=dk, sw=1.1), path("M20 78 C32 74 48 76 56 84 C64 76 80 74 92 78", "none", stroke="#fdf3ea", sw=1.6))
    k.over(ins.arc_text("TEACH ME TO READ", 35, 0, 6.6, "#2a5a94", span=120, family=SANS, cx=56, cy=82))


@ms("Autism Awareness", cd="AA", x0=116, x1=234, old=True, low=(116, "#141416"), t="", tab="#24242a", sy=43, sh=61)
def autism(k):
    k.add(rect(21, 41, 70, 66, "#101012", 10))
    cols = ("#e2383a", "#f0903a", "#f3d03a", "#5ab84a", "#3a8ad8", "#8a5ac0", "#e05aa0", "#f3d03a")
    k.add("".join(g(circle(0, -27, 3.4, c) + path("M-2.4 -22 L2.4 -22 L2 -13 L-2 -13 Z M-2 -20 C-6 -20 -9 -23 -10 -26 M2 -20 C6 -20 9 -23 10 -26", c, stroke=c, sw=1.8, cap="round"), 56, 69, .8, rotate=i * 45) for i, c in enumerate(cols)), "".join(circle(x, 64, 2, WHITE) + path(f"M{x} 66.4 L{x} 71 M{x - 3} 68 L{x + 3} 68 M{x} 71 L{x - 1.8} 74.4 M{x} 71 L{x + 1.8} 74.4", "none", stroke=WHITE, sw=1.4, cap="round") for x in (50.6, 56, 61.4)))
    k.over(lab(56, 103.4, "TEAAM", 9.6, "#c8c8d0", 44, FUTURA, "600"))
    twist = lambda x, body, w: lab(x + 6, 136, body, 14, "#f3f3f5", w, SERIF, "500", style="italic")
    k.over(lab(82, 136.6, "A", 20, "#d8303a", 16, BRUSH, "400"), twist(107, "UTISM", 38), lab(149, 136.6, "A", 20, "#d8303a", 16, BRUSH, "400"), twist(186, "WARENESS", 62))


# ------------------------------------------------------------ health

@ms("Alzheimer's Awareness", cd="JR", cc="#2a7ab0", x0=116, x1=226, fat=True, hc="#8ac83a", face="#fbfbfb", t="STOP ALZHEIMER'S", ts=14, tw=136, tc="#9ad04a", tf=SANS, tb="600", ty=135, co=None, blk=None, sy=47, sh=61, cx=262, rim=BLK)
def alzheimers(k):
    gr_ = "#8ac83a"
    panel(k, path("M0 0 L300 0 L300 36 C200 32 90 40 0 50 Z M0 150 L300 150 L300 116 C200 116 90 112 0 122 Z", BLK), path("M300 36 C200 32 90 40 0 50 M300 116 C200 116 90 112 0 122", "none", stroke=gr_, sw=1.6))
    k.add(rect(22, 32, 62, 60, BLK, stroke=WHITE, sw=2))
    for ch, x, y, c, w in (("M", 40, 60, "#8ac83a", 25), ("I", 66, 60, "#e23a34", 5), ("N", 37, 87, "#3a8ad8", 19), ("D", 66, 87, "#f0b03a", 20)):
        k.over(lab(x, y, ch, 31, c, w, "'Gill Sans','Optima',sans-serif", "300"))
    k.add(path("M31 96 C25 102 25 112 32 112 C39 112 39 102 33 98 M38 98 C44 103 43 112 36 113", "none", stroke="#2a7ab0", sw=1.8, cap="round"))
    k.over(lab(64, 106, "UMMC", 10.4, "#2a5a8a", 34, SERIF, "500"), lab(64, 112, "The MIND Center", 4.4, "#5a6a7a", 32, SANS, "500"))


@ms("Breast Cancer Awareness", cd="BA", x0=112, x1=236, hc="#e0508a", t="Promise • Hope • Cure", ts=17, tw=184, tx=146, tc="#1f1f24", tf=FUTURA, tb="600", ty=133, rim="#e8a0bc", sy=43, sh=61)
def breast(k):
    p = "#f07ab0"
    panel(k, path("M0 0 L300 0 L300 36 C230 38 160 46 100 64 L0 90 Z", k.lin([(0, "#f7a6cb"), (1, p)])), path("M300 36 C230 38 160 46 100 64", "none", stroke="#fbd3e4", sw=3), path("M50 40 C48 62 34 92 14 124 L30 138 C46 108 58 76 60 46 Z", k.lin([(0, "#d92f7c"), (.5, "#f060a2"), (1, "#f58abb")])),
          path("M8 34 C10 58 30 84 72 122 L88 104 C54 78 34 56 32 38 Z", k.lin([(0, "#f58abb"), (.5, "#ee5a9c"), (1, "#f79ac6")])), path("M8 34 C8 10 58 8 60 46 L50 40 C46 28 34 28 32 38 C24 34 14 32 8 34 Z", k.lin([(0, "#fdeaf3"), (1, "#f79ac6")])), path("M12 36 C16 60 40 84 80 113 M54 50 C52 74 40 100 22 131", "none", stroke="#fdeaf3", sw=1.4, opacity=.7))


@ms("Colon Cancer Prevention", cd="CR", x0=108, x1=242, hc="#2a7ab4", t="", old=True, tab="#2a3a4a", rim="#2a7ab4", sy=48, sh=58, sc="#1f2226")
def colon(k):
    b, dk = "#1f78b8", "#15588c"
    panel(k, path("M0 104 C60 122 130 108 190 96 C230 90 270 92 300 98 L300 150 L0 150 Z", b))
    k.add(path("M54 60 L64 84 L92 86 L70 100 L80 122 L54 108 L28 122 L38 100 L14 86 L44 84 Z", FACE, stroke=b, sw=4.4, join="miter"), path("M50 46 C56 60 52 76 40 86 C32 92 22 94 12 94 L12 84 C24 84 36 78 40 66 C42 56 38 48 40 40 C42 30 54 24 62 28 C70 34 66 46 56 48 L54 40 C60 40 61 35 57 35 C52 34 48 40 50 46 Z", b, stroke=dk, sw=.8), path("M58 42 C70 48 82 48 94 40 C90 54 74 60 60 54 Z", b, stroke=dk, sw=.8))
    k.over(lab(150, 126, "PREVENT COLON CANCER...", 11.4, WHITE, 152, FUTURA, "700"), lab(150, 139, "GET SCREENED!", 12.4, WHITE, 98, HEAVY, "900"))


@ms("Diabetic", cd="DD", cc="#5a6068", x0=118, x1=236, face="#ccd4dc", hc="#4a505a", old=True, tab="#4a505a", t="DEFEAT DIABETES", ts=13.6, tw=132, tc="#4a7aa8", tf=OLDSERIF)
def diabetic(k):
    tl = "#2f9a98"
    berries = lambda x, y, a: g("".join(g(em.ellipse(0, -8, 3, 6.4, "#eef6f6"), dx, dy, rotate=r_) for dx, dy, r_ in ((0, 0, -40), (0, 0, 0), (0, 0, 40))), x, y, .9, rotate=a)
    k.add(rect(26, 38, 60, 78, "#d6dde4", stroke="#8a98a4", sw=1), rect(33, 43, 46, 46, tl), path("M56 89 C56 74 52 62 44 52 M56 78 C60 70 66 64 74 60 M55 72 C48 68 42 68 37 70", "none", stroke="#eef6f6", sw=1.8), berries(44, 54, -24), berries(70, 62, 50), berries(62, 54, 10), berries(41, 72, -70), berries(68, 78, 70))
    k.over(*[lab(56, 96.4 + i * 6, t, 5.8, tl, w, SANS, "700") for i, (t, w) in enumerate((("DIABETES", 44), ("FOUNDATION OF", 46), ("MISSISSIPPI", 44)))])


@ms("Down Syndrome Awareness", "00000", 106, 242, cd="DA", cc="#d8383a", old=True, t="Down Syndrome Awareness", ts=14, tw=150, tc="#c0504a", tf=OLDSERIF, tb="600", cx=267)
def down(k):
    r = "#d8302f"
    k.add(em.ellipse(56, 72, 14, 11.6, r), path("M47 68 C52 62 62 62 66 69 C64 76 52 78 47 72 M52 70 C56 66 62 68 62 72 M44 74 C48 82 64 82 68 74", "none", stroke="#fbe6e6", sw=1.7, cap="round"), path("M42 84 C48 92 64 92 70 84 C68 96 62 100 59 102 L60 110 L66 114 L46 114 L52 110 L53 102 C50 100 44 96 42 84 Z", r), path("M34 98 A28 28 0 1 1 78 98", "none", stroke=r, sw=2.6, cap="round"))
    k.over(ins.arc_text("changing hearts - changing minds", 32, 0, 6.4, r, span=218, family=SANS, weight="600", cx=56, cy=80))


@ms("Fannie Lou Hamer Cancer Foundation", cd="TO", cc="#2fa8bc", x0=110, x1=234, hc="#3aa0c4", t="CURE CANCER NOW", ts=13, tw=100, tc="#2f9ab8", tf=TAHOMA, ty=136, co="#3aa0c4", blk="#2fa0c0")
def hamer(k):
    tl, p = "#2fa4b8", "#e0408a"
    panel(k, rect(0, 112, 300, 38, k.lin([(0, "#fbfbfb"), (1, "#f07ab0")])))
    k.add(path("M42 46 C46 38 60 38 64 48 C68 60 60 80 44 106 L30 98 C46 78 54 62 52 54 C50 50 46 52 42 46 Z", tl, stroke="#1a7484", sw=.9), path("M64 46 C60 38 46 38 42 48 C38 60 50 82 70 108 L82 96 C64 78 54 64 55 54 C56 50 60 52 64 46 Z", p, stroke="#a01a5a", sw=.9), rect(20, 74, 74, 14, "#9a2438"))
    k.over(lab(81, 69, "FLH", 17, "#8a92a0", 32, SERIF, "500"), lab(57, 80.4, "FANNIE LOU HAMER", 6.4, "#fbeef0", 66, SANS, "700"), lab(57, 86.4, "CANCER FOUNDATION", 5, "#fbeef0", 58, SANS, "700"))


def swoops(top, low):
    return path("M0 0 L300 0 L300 34 C200 50 100 50 0 34 Z", top) + path("M0 150 L300 150 L300 120 C200 108 100 108 0 120 Z", low)


@ms("Juvenile Diabetes", cd="T1", cc="#1b2a6a", x0=114, x1=242, hc=WHITE, co="#0f2f7a", t="Leading the movement to cure type 1 diabetes (T1D)", ts=9, tw=158, tc=WHITE, tf=SERIF, tb="500", ty=132.6, tx=152, sy=50, sh=58)
def breakthrough(k):
    n = "#1b2a6a"
    panel(k, swoops("#1d4fa8", "#17225e"))
    k.add("".join(line(round(33 + 10 * math.cos(math.radians(a)), 1), round(76 + 10 * math.sin(math.radians(a)), 1), round(33 + q * math.cos(math.radians(a)), 1), round(76 + q * math.sin(math.radians(a)), 1), "#2a62c8", 1.9) for a, q in ((-86, 24), (-106, 18), (-126, 22), (-146, 18), (-163, 20), (180, 17), (163, 20), (146, 18), (126, 22), (106, 18), (86, 24))))
    k.over(lab(66, 78, "Breakthrough", 13, n, 68, MYRIAD, "700"), lab(66, 91, "T1D", 13, n, 24, MYRIAD, "700"), lab(66, 100, "Formerly JDRF", 6.4, n, 36, SANS, "500"))


@ms("Juvenile Diabetes Research Foundation", cd="T1", cc="#1f7ac0", x0=114, x1=242, hc=WHITE, co="#0f4a7a", t="", sy=50, sh=58, rim="#1f7ac0")
def jdrf(k):
    b = "#1f7ac0"
    panel(k, swoops(b, b))
    k.over(lab(60, 88, "JDRF", 34, b, 88, SANS, "700", style="italic"), lab(150, 126.6, "IMPROVING LIVES. CURING TYPE 1 DIABETES.", 7.6, WHITE, 152, SANS, "700"), lab(150, 136.4, "www.jdrf.org", 7.6, WHITE, 44, SANS, "700"))


@ms("Mississippi Blood Services", cd="BL", cc="#d8303a", x0=116, x1=236, sc="#e0303a", old=True, t="Mississippi Blood Services", ts=13, tw=142, tc="#24262c", tf=TAHOMA, tb="600", ty=131)
def blood(k):
    b, r = "#3a9ac8", "#e0303a"
    fig = circle(-14, -21, 4.6, b) + path("M-19 -15 C-28 -18 -32 -23 -34 -28 L-30.6 -30 C-26 -22 -20 -19 -14 -19 C-8 -20 -3 -25 0 -31 L0 -25 C-2 -20 -6 -16 -10 -13 C-18 -2 -14 10 0 18 L0 22 C-18 20 -26 2 -19 -15 Z", b)
    k.add(g(fig, 55, 72, .9), g(fig.replace(b, r), 55, 72, -.9, sy=.9))
    k.over(lab(55, 101, "MISSISSIPPI", 7.4, b, 50, SERIF, "500"), lab(55, 111.4, "BLOOD", 12, r, 48, OLDSERIF, "700"), lab(55, 118.4, "SERVICES", 7, b, 46, SERIF, "500"))


@ms("Mississippi Family Physicians", cd="LH", cc="#2a8a5a", x0=108, x1=236, hc="#2a7a50", t="Live Healthy", ts=18, tw=110, tc="#2a7a50", tf=TAHOMA, tb="700", ty=135)
def physicians(k):
    cid = k.id("sign")
    d = "M20 44 C36 38 48 40 60 45 C72 50 80 48 86 45 L86 116 L20 116 Z"
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    tree = lambda x, y, s_, c: g(rect(-1.4, 0, 2.8, 13, "#6a4a2c") + em.ellipse(0, -5, 6, 9, c), x, y, s_)
    k.add(f'<g clip-path="url(#{cid})">' + rect(16, 34, 74, 86, "#cfe8f4") + circle(40, 74, 15, "#f3cf4a") + "".join(line(round(40 + 17 * math.cos(math.radians(a)), 1), round(74 - 17 * math.sin(math.radians(a)), 1), round(40 + 23 * math.cos(math.radians(a)), 1), round(74 - 23 * math.sin(math.radians(a)), 1), "#f3cf4a", 2) for a in range(10, 171, 20)) + path("M16 84 C34 70 56 74 90 86 L90 120 L16 120 Z", "#8ac04a") + path("M16 90 C40 82 62 82 90 92 L90 120 L16 120 Z", "#1f7a50") + tree(68, 70, 1, "#4a9a4a") + tree(79, 72, .9, "#2f6a9a") + tree(58, 74, .7, "#6ab04a") + "</g>", path(d, "none", stroke="#1f7a50", sw=2.2))
    k.over(lab(50, 101, "Live", 16, WHITE, 28, TAHOMA, "700"), lab(53, 114, "Healthy", 15, WHITE, 58, TAHOMA, "700"))


@ms("Mississippi Organ Donor", cd="OT", x0=118, x1=234, sc="#2c2f34", hc="#4a8a5a", old=True, tab="#3a3f44", t="Be An Organ and Tissue Donor", ts=11.4, tw=148, tc="#3f8a4a", tf=HEAVY, tb="800", ty=133)
def donor(k):
    dk = "#1f2a24"
    k.add(rect(20, 42, 70, 66, "#8ab43a", stroke=dk, sw=2.4), rect(21.2, 43.2, 67.6, 30, k.lin([(0, "#5a9ac4"), (1, "#c4dfec")])), path("M21.2 74 C36 66 46 80 60 73 C70 68 80 70 88.8 74 L88.8 78 L21.2 78 Z", "#8ab43a"), path("M21.2 74 C36 66 46 80 60 73 C70 68 80 70 88.8 74", "none", stroke=dk, sw=1.6))
    k.over(lab(55, 65, "DONATE", 17, dk, 60, HEAVY, "900"), lab(55, 103, "LIFE", 30, dk, 60, HEAVY, "900"))


# ------------------------------------------------------------ animals, homes and roads

@ms("Friends of Jackson County Animal Shelter", cd="FJ", cc="#2a72b0", x0=116, x1=240, sc="#2a7ab4", hc="#2a72b0", t="Adopt or Foster Today", ts=14.4, tw=142, tc="#d05040", tf=SLABF, tb="700", ty=133, blk="#2a72b0", co="#2a72b0", cx=265)
def shelter(k):
    b = "#3a6aa8"
    dog = path("M0 34 C-1 22 2 14 8 9 L6 3 L11 5 L16 3 C20 4 22 7 25 10 L24 13 L18 14 C19 20 20 26 22 32 L22 34 Z", b)
    cat = path("M30 34 C32 24 30 16 24 11 L25 2 L20 5 L15 5 L10 2 L11 10 C9 16 8 26 6 34 Z M28 34 C36 32 36 24 33 20 L31 22 C33 26 32 29 28 30 Z", b)
    k.add(g(dog, 20, 53, .94), g(cat, 64, 54, .9), path("M12 86 C32 82 80 82 100 86 L100 88 L12 88 Z", b), g(m.heart("#e0383a"), 45, 47, .25))
    k.over(lab(56, 97, "Friends of Jackson County", 7.4, "#2a2f3a", 86, SERIF, "700"), lab(56, 105, "Animal Shelter Pets", 7.4, "#2a2f3a", 68, SERIF, "700"))


@ms("I Care for Animals", cd="CD", x0=108, x1=234, face=SMOKE, fat=True, old=True, tab="#24242a", t="I CARE FOR ANIMALS", ts=13, tw=132, tc="#c84448", tf=SANS, ty=132)
def animals(k):
    r = "#d2383c"
    heart = path("M0 24 C-14 14 -18 6 -17 -2 C-15 -11 -4 -12 0 -3 C4 -12 15 -11 17 -2 C18 6 14 14 0 24 Z", r)
    dog = path("M-10 -26 C-14 -36 -8 -44 0 -44 C8 -44 14 -36 10 -26 C8 -20 4 -17 0 -17 C-4 -17 -8 -20 -10 -26 Z M-8 -42 C-15 -42 -18 -34 -15 -27 C-11 -28 -9 -34 -6 -40 Z M8 -42 C15 -42 18 -34 15 -27 C11 -28 9 -34 6 -40 Z", r) + path("M4 -46 C10 -50 14 -54 12 -58", "none", stroke=r, sw=2.4, cap="round")
    cat = path("M-13 -30 L-13 -46 L-6 -41 L6 -41 L13 -46 L13 -30 C12 -20 6 -16 0 -16 C-6 -16 -12 -20 -13 -30 Z", r) + path("M-14 -29 L-20 -31 M-14 -26 L-20 -25 M14 -29 L20 -31 M14 -26 L20 -25", "none", stroke=r, sw=1.2)
    eyes = lambda y: circle(-4.4, y, 1.6, SMOKE) + circle(4.4, y, 1.6, SMOKE) + path(f"M-2 {y + 5} L2 {y + 5} L0 {y + 7.6} Z", SMOKE) + path(f"M0 {y + 7.4} C-1 {y + 10} -4 {y + 10} -5 {y + 8} M0 {y + 7.4} C1 {y + 10} 4 {y + 10} 5 {y + 8}", "none", stroke=SMOKE, sw=1)
    k.add(g(heart + dog + eyes(-33), 33, 92, .98), g(heart + cat + eyes(-32), 75, 92, .98))


@ms("Bicycle Share the Road", cd="BW", x0=120, x1=234, old=True, tab="#24242a", t="Share the Road", ts=17, tw=132, tc="#c83a40", tf=SANS, ty=135)
def share(k):
    k.add(g(em.cyclist("#c8d43a"), 104, 44, -.72, sy=.72), g(em.cyclist("#4aa83c"), 97, 44, -.72, sy=.72), g(em.cyclist("#2a72b4"), 86, 42, -.8, sy=.8))


# ------------------------------------------------------------ faith

@ms("Diocese of Biloxi", cd="JM", cc="#2f2f74", x0=106, x1=234, hc="#24245a", t="PROTECT LIFE", ts=18, tw=148, tc="#2a2a64", tf=OLDSERIF, tb="600", tk=dict(style="italic"), ty=136, blk=None)
def biloxi(k):
    from ms import sticker
    navy, blue, gold, skin, red, dk = "#1c2a54", "#2f5a94", "#d9a83a", "#f0c49a", "#b8302c", "#2a1a14"
    k.add(circle(52, 80, 38, "#e8c46a"), path("M14 82 C12 60 26 34 46 34 C58 33 66 42 68 54 C82 60 92 74 92 90 C92 108 74 122 52 122 C28 122 14 106 14 82 Z", navy, stroke=dk, sw=1.2), path("M30 60 C34 46 42 40 50 42 C58 44 62 52 60 62 C70 70 86 72 90 92 C88 108 72 120 54 120 C36 118 28 100 28 84 Z", red, stroke=dk, sw=1),
          path("M22 80 C18 58 30 38 46 37 C56 37 63 44 65 54 C58 46 48 44 42 50 C34 58 32 74 34 92 C28 92 23 88 22 80 Z", blue, stroke=dk, sw=1), path("M18 98 C22 110 34 120 50 121 C42 112 34 104 33 92 C28 92 22 94 18 98 Z", blue, stroke=dk, sw=.9))
    # Mary's face bent toward the child
    k.add(path("M41 50 C46 44 57 45 60 52 C62 58 60 66 55 69 C50 71 44 68 42 62 C40 58 40 54 41 50 Z", skin, stroke=dk, sw=.9), path("M41 54 C44 46 54 44 60 52 C54 49 47 50 42 59 Z", "#5a3420"), path("M46 58 C47.6 59.4 49.4 59.4 51 58 M54.4 58 C55.6 59.2 57.4 59 58.4 57.6 M52.4 58 L53.4 62.4 L51.4 62.8 M49.6 65 C51.4 66 53.4 66 55 65", "none", stroke=dk, sw=.8))
    # the child, held close
    k.add(path("M36 88 C34 82 40 78 48 80 C58 80 68 86 70 96 C68 106 56 110 44 108 C36 104 34 96 36 88 Z", "#f7ead2", stroke=dk, sw=.9), path("M32 72 C32 64 42 62 47 67 C51 72 49 80 44 82 C38 84 32 80 32 72 Z", skin, stroke=dk, sw=.9), path("M31 73 C29 64 40 59 47 65 C49 67 49.6 69 49 71 C44 67 37 68 33 76 Z", "#a8682c", stroke=dk, sw=.6), path("M37 74 C38 75 39.4 75 40.4 74 M43.6 73.6 C44.6 74.6 46 74.4 46.8 73.4 M39.6 78.6 C41 79.6 43 79.4 44 78.4", "none", stroke=dk, sw=.7),
          path("M48 84 C54 82 58 78 60 72 L64 74 C62 82 56 88 50 90 Z", skin, stroke=dk, sw=.8), path("M62 98 C70 98 76 102 80 108 L74 111 C70 106 64 104 60 104 Z", skin, stroke=dk, sw=.8), path("M70 88 C62 90 54 94 48 100 C46 103 49 105 52 103 C60 98 68 97 74 96 Z", skin, stroke=dk, sw=.8), path("M70 86 C78 84 86 86 90 92 C88 100 80 102 74 98 Z", blue, stroke=dk, sw=.9), path("M42 88 C48 92 56 96 58 106 M50 84 C56 88 62 92 64 98", "none", stroke="#cbb48a", sw=1), path("M24 70 C22 58 32 42 46 40 M20 96 C22 108 34 118 46 119", "none", stroke=gold, sw=1.1))
    sticker(k, None, "#2a2a30")


@ms("Sunflower County Ministerial Alliance", cd="TF", cc="#e8383f", x0=114, x1=240, sc="#e8383f", hc="#e8383f", t="", ty=133)
def ministerial(k):
    r = "#e8383f"
    k.add(rect(23, 40, 74, 72, r))
    # two hands pressed together, cuffs below
    k.add(path("M46 45 C48 42 51 44 52 47 C55 45 58 48 59 51 C64 60 68 72 71 82 L74 90 L62 98 C56 88 47 80 43 70 C40 62 41 52 43 48 C43 46 45 44 46 45 Z", WHITE),
          path("M43 70 C46 80 45 88 42 94 C38 100 40 107 47 108 C54 108 58 104 60 99 L62 98 C56 88 47 80 43 70 Z", WHITE), path("M47 46 C50 58 54 66 58 76 M52 47 C56 58 60 66 63 76 M44 54 C46 64 50 70 54 79 M58 76 C60 82 62 86 64 88 M46 94 C48 97 53 97 55 93", "none", stroke=r, sw=1.4, cap="round"),
          path("M43 70 C49 80 58 88 62 98", "none", stroke=r, sw=1.2), path("M62 99 L76 89 L83 91 L78 109 L66 110 C67 105 65 102 62 99 Z", WHITE), path("M40 100 C36 104 38 112 46 111 L58 109 L60 103 C54 108 42 108 40 100 Z", WHITE))
    k.over(lab(121, 131, "CONTEND", 12.6, "#d8383f", 50, OLDSERIF, "600"), lab(151, 131, "4", 12.6, "#2a2f5a", 7, OLDSERIF, "600"), lab(165, 131, "THE", 8, "#2a2f5a", 18, OLDSERIF, "600"), lab(182, 131, "FAI", 12.6, "#d8383f", 18, OLDSERIF, "600"), rect(195, 117, 1.7, 14.4, "#2a2f5a"), rect(191.4, 120.6, 9, 1.7, "#2a2f5a"), lab(206, 131, "H", 12.6, "#d8383f", 10, OLDSERIF, "600"))


@ms("Support Teachers", cd="ED", cc="#d8404a", x0=118, x1=234, sc="#2a6ab0", old=True, tab="#24242a", t="SUPPORT TEACHERS", ts=13.4, tw=134, tc="#c8404a", tf=SLABF, tb="700", ty=133)
def teachers(k):
    k.add(g(m.apple("#c8303a", "#f0a8a4"), 25, 38, 2.3))
    k.add(path("M12 72 L30 70 L30 88 L14 90 L20 81 Z M98 84 L80 80 L80 96 L97 100 L91 92 Z", "#1f4a86", stroke="#12305a", sw=.8), path("M24 74 C40 66 68 72 86 80 L86 98 C68 90 40 84 24 92 Z", "#2a62b0", stroke="#12305a", sw=1, join="round"))
    k.add(path("M32 78.6 C46 75 62 78.6 78 84.4 M34 85 C48 82 62 85.4 76 90.6", "none", stroke="#dfe8f4", sw=2.2).replace("/>", ' stroke-dasharray="7 2.4 3.4 2.4"/>'))


# ------------------------------------------------------------ state pride

@ms("Blackout", "", cd="", hc=WHITE, face="#1d1b1c", rim="#f3f3f3", t="LAUDERDALE", ts=18, tw=152, tc=WHITE, tf=SANS, tb="600", ty=136, co=None, blk="#1d1b1c", tx=150, hole=WHITE)
def blackout(k):
    from ms import serial
    serial(k, "000", 14, 112, WHITE, 45, 66, 6.8)
    serial(k, "AAA", 190, 288, WHITE, 45, 66, 6.8)


@ms("God Bless America", "T00", 194, 268, "#2a4480", hc="#2a4480", face=SMOKE, fat=True, old=True, tab="#2a4480", t="Sunflower School", ts=16, tw=100, tc="#3a4a7a", tf=BRUSHY, tb="500")
def bless(k):
    r = "#a8343c"
    k.add(ins.wave(14, 12, 38, 22, amp=.06))
    k.over(lab(98, 77, "GOD BLESS", 36, r, 160, OLDSERIF, "600"), lab(98, 112, "AMERICA", 36, r, 140, OLDSERIF, "600"))


@ms("I Love Mississippi", "00N", 196, 278, "#8a2a40", hc="#8a3448", face=SMOKE, fat=True, old=True, tab="#8a3448", t="Sunflower School", ts=16, tw=100, tc="#8a4a58", tf=BRUSHY, tb="500")
def love(k):
    c, gr_ = "#8a2a40", "#5a9a4a"
    k.over(lab(22, 74, "I", 34, c, 8, OLDSERIF, "500"), lab(89, 74, "LOVE", 34, c, 74, OLDSERIF, "500"), lab(98, 113, "MISSISSIPPI", 36, c, 168, OLDSERIF, "500"))
    petal = "M0 2 C-5 -2 -5 -9 0 -13 C5 -9 5 -2 0 2 Z"
    k.add(g("".join(g(path("M0 0 C-5 -6 -5 -15 0 -20 C5 -15 5 -6 0 0 Z", gr_, stroke="#2f6a2c", sw=.6), rotate=a) for a in (-110, -40, 40, 110, 180)) + "".join(g(path(petal, "#fbf8e8", stroke="#8aa06a", sw=.6), rotate=a) for a in range(0, 360, 60)) + circle(0, 0, 3.2, "#e8d04a", stroke="#a8902c", sw=.5), 34, 27, .82))


@ms("Hearing Impaired", "0000DF", 104, 268, "#24463c", hc="#33554a", face=SMOKE, fat=True, old=True, tab="#33554a", t="HEARING IMPAIRED", ts=14.6, tw=148, tc="#4a5a58", tf=SANS, tb="500", ty=135)
def hearing(k):
    d, w = "#1f4a3c", "#eef4f2"
    k.add(rect(12, 42, 76, 72, d), path("M28 72 C26 52 44 44 58 50 C74 57 74 74 65 84 C59 91 60 98 54 104 C48 110 40 106 40 100 M39 74 C38 62 48 57 55 61 C63 66 60 76 54 80 C50 83 50 88 52 91", "none", stroke=w, sw=6, cap="round"), path("M12 114 L86 42 L88 42 L88 46 L20 114 Z", w))


@ms("Historic Natchez", cd="3C", cc="#2f3f7a", x0=112, x1=236, hc="#3a4a84", t="Historic Natchez Est. 1716", ts=14, tw=158, tc="#3a4468", tf=OLDSERIF, tb="600", ty=133, co="#3a4a84")
def natchez(k):
    hall = "".join(path(f"M{x} 26 L{x + 7} 26 L{x + 7} 108 L{x} 108 Z", "#d3d2e4", .55) for x in range(96, 290, 26)) + path("M84 16 L300 16 L300 26 L84 26 Z M84 108 L300 108 L300 118 L84 118 Z", "#d3d2e4", .55) + path("M88 60 L296 60 L296 64 L88 64 Z", "#d3d2e4", .4)
    panel(k, hall)
    cid = k.id("disc")
    k.defs.append(f'<clipPath id="{cid}"><circle cx="55" cy="77" r="35"/></clipPath>')
    art = rect(18, 40, 74, 74, k.lin([(0, "#3a1a34"), (.4, "#c8502c"), (.6, "#f3a03a"), (.64, "#24506a"), (1, "#123a4c")])) + path("M18 50 C30 46 50 52 92 44 M18 58 C40 54 60 60 92 54", "none", stroke="#f08a4a", sw=1.6, opacity=.6)
    boat = path("M28 90 L80 90 L86 96 L82 100 L26 100 Z", "#14141c") + rect(32, 82, 46, 8, "#e9e4d8") + rect(35, 75, 38, 7, "#e9e4d8") + rect(40, 69, 22, 6, "#e9e4d8") + path("M34 82 L78 82 M36 75 L74 75 M36 90 L36 82 M42 90 L42 82 M48 90 L48 82 M54 90 L54 82 M60 90 L60 82 M66 90 L66 82 M72 90 L72 82", "none", stroke="#14141c", sw=.8) + rect(64, 58, 3, 17, "#14141c") + rect(70, 58, 3, 17, "#14141c") + path("M63 57 L68 57 M69 57 L74 57", "none", stroke="#14141c", sw=1.4) + circle(29, 90, 7, "none", stroke="#c8302c", sw=2) + path("M22 90 L36 90 M29 83 L29 97 M24 85 L34 95 M34 85 L24 95", "none", stroke="#c8302c", sw=1.1) + path("M68 54 C74 48 82 50 88 46", "none", stroke="#5a4a5a", sw=3, cap="round")
    k.add(f'<g clip-path="url(#{cid})">' + art + boat + path("M20 104 C36 100 60 106 92 102", "none", stroke="#5aa0b4", sw=1.4) + "</g>", circle(55, 77, 35, "none", stroke="#24306a", sw=1.4))
    k.over(lab(54, 56, "Natchez", 15, "#fbe6c0", 46, BRUSH, "400"))


@ms("Mississippi Home of the Blues", cd="BU", cc="#3a3a94", x0=120, x1=234, sc=BLK, hc="#3a3a8a", old=True, tab="#3a3a8a", t="MSBluesTrail.org", ts=10.6, tw=72, tc="#2a2a5a", tf=SANS, ty=133)
def blues(k):
    b, gold = "#2a2580", "#e8b85a"
    panel(k, rect(0, 0, 90, 150, k.lin([(0, b), (.84, b), (1, FACE)], x2=1, y2=0)))
    guitar = path("M0 0 C-4 -8 6 -14 13 -10 C18 -7 22 -9 27 -10 C34 -11 38 -5 38 0 C38 5 34 11 27 10 C22 9 18 7 13 10 C6 14 -4 8 0 0 Z", gold, stroke="#6a3a14", sw=1.2) + circle(22, 0, 4.4, "#3a1f10") + rect(24, -1.8, 40, 3.6, "#6a3a1c") + path("M64 -3 L74 -4 L75 4 L64 3 Z", "#8a5a2c", stroke="#3a1f10", sw=.6) + path("M66 -5 l1 -2 M70 -5.4 l1 -2 M66 5 l1 2 M70 5.4 l1 2", "none", stroke=gold, sw=1.2) + rect(7, -4, 2.4, 8, "#3a1f10") + path("M8 -.8 L64 -.8 M8 .8 L64 .8", "none", stroke="#f3e6c8", sw=.4)
    k.add(g(guitar, 11, 101, .92, rotate=-5))
    k.over(lab(48, 50, "MISSISSIPPI", 6.6, "#f0eaf6", 44, SANS, "600"), lab(48, 68, "BLUES", 19, "#f3e9d4", 58, SMALL, "700"), lab(48, 85, "TRAIL", 19, "#f3e9d4", 58, SMALL, "700"), rect(14, 128, 29, 8.4, "#4a46a0", .8), lab(28.5, 134.3, "MONTH", 5.6, WHITE, 21, SANS, "700"))


@ms("Tupelo Elvis Presley Fan Club", "00000", 108, 236, cd="E1", cc=BLK, cfam=SLABF, old=True, tab="#24242a", hc="#2a2c30", t="CREATE FOUNDATION", ts=14, tw=122, tc="#2a2c30", tf=OLDSERIF, tb="700", tx=146, ty=134, sy=45, sh=62)
def fan_club(k):
    wash = path("M84 22 L262 16 L286 40 L290 112 L240 122 L96 118 L80 80 Z", "#d9dcd2", .8) + path("M100 40 L140 34 L142 70 L104 74 Z M196 30 L250 28 L252 60 L200 64 Z M120 84 L170 80 L174 112 L124 114 Z M214 76 L268 72 L272 104 L218 108 Z", "#c3c9bc", .7) + path("M90 60 C130 50 170 70 210 56 C240 48 266 56 288 50", "none", stroke="#aab2a2", sw=1.4)
    panel(k, wash)
    ink, skin = "#1c1c20", "#d9d3cc"
    # a hunched singer in a dark suit bent over his guitar, knees knocked in
    k.add(em.ellipse(54, 120, 34, 4, "#8a8e88", .7), path("M44 86 L38 104 L46 116 L38 120 L52 121 L54 114 L50 102 L56 92 Z M58 84 L68 102 L64 116 L62 121 L76 121 L74 115 L78 100 L70 82 Z", ink, stroke=ink, sw=1, join="round"), path("M40 58 C46 48 64 46 72 54 C78 64 76 78 72 90 L44 92 C40 80 38 68 40 58 Z", ink), path("M50 52 L58 52 L54 66 Z", "#f3f2ee"), path("M33 40 C33 32 44 28 50 34 C54 40 51 48 45 52 C41 55 36 54 34 50 L31 47 L33 44 Z", skin, stroke=ink, sw=.9),
          path("M31 38 C28 28 38 22 48 25 C58 28 60 38 55 47 C52 49 50 46 50 42 C46 42 44 36 38 36 C35 36 33 36 31 38 Z", ink), path("M35 43 L39 44 M36 50 L39.4 49.6", "none", stroke=ink, sw=1.1))
    k.add(g(path("M0 0 C-3 -9 8 -15 16 -10 C20 -8 24 -9 28 -9 C36 -8 38 8 28 9 C24 9 20 8 16 10 C8 15 -3 9 0 0 Z", "#7a7670", stroke=ink, sw=1.4) + circle(20, 0, 4, ink) + rect(24, -1.8, 42, 3.6, ink) + path("M66 -3 L75 -4 L75 4 L66 3 Z", "#4a4844"), 72, 84, -.92, sy=.92, rotate=16), path("M70 58 C80 66 78 80 66 84 L62 80 C70 76 70 68 64 62 Z M42 60 C32 62 24 66 20 72 L24 76 C30 72 38 72 46 70 Z", ink, stroke="#5a5a60", sw=.7), circle(63.4, 82, 3.4, skin, stroke=ink, sw=.8), circle(20.6, 73.4, 3.2, skin, stroke=ink, sw=.8))


@ms("Volunteer Service", cd="VS", cc="#2f6aa4", x0=116, x1=234, sc="#2f72ac", hc="#2f6aa4", old=True, tab="#3a7ab0", t="", sy=43, sh=62)
def volunteer(k):
    r, b = "#d0343c", "#2f62a4"
    k.over(lab(56, 56, "Volunteer", 15, r, 74, OLDSERIF, "700"), lab(50, 90, "Y'all", 40, b, 66, OLDSERIF, "700"), lab(93, 90, "!", 44, b, 9, OLDSERIF, "700"), lab(56, 110, "www.MCVS.org", 8.6, r, 62, TAHOMA, "700"), lab(150, 121, "MS Commission For", 8.6, "#c04a50", 78, SANS, "700"), lab(150, 135.6, "Volunteer Service", 15, r, 144, SANS, "800"))


@ms("Youth Soccer Association", "000", 124, 208, BLK, cd="SA", cc="#4a4048", hc="#4a4a52", face="#dbe2e0", fat=True, old=True, tab="#4a5054", t="SOCCER", ts=17, tw=84, tc="#d0453c", tf=SANS, ty=136)
def soccer(k):
    r, w = "#d2423a", "#fbf4f0"
    k.add(circle(54, 77, 35, "#24242a"), circle(54, 77, 25.6, r), ins.arc_text("MISSISSIPPI YOUTH", 27.4, 0, 6.8, w, span=176, family=SANS, cx=54, cy=77), circle(66, 66, 6, "none", stroke=w, sw=2.4), path("M52 70 C46 66 40 60 38 54 M52 70 C50 62 48 58 47 53 M52 70 C54 64 56 60 57 55 M46 84 C50 76 54 72 58 74 C64 78 60 86 54 90 C48 92 42 94 38 100 M58 84 C64 88 70 90 76 90", "none", stroke=w, sw=3, cap="round"), rect(19, 97, 70, 11, "#24242a"), rect(19, 97, 70, 11, "none", stroke="#dbe2e0", sw=.8), rect(19, 108, 70, 8, "#dbe2e0"))
    k.over(lab(54, 105.8, "SOCCER", 9, w, 56, HEAVY, "900"), lab(54, 115, "ASSOCIATION", 7, "#3a3a40", 64, SANS, "700"))


@ms("Gulfport Police Athletic League", cd="GP", cc="#2f6aa8", x0=116, x1=234, sc="#2f6eac", hc="#2f5a9a", old=True, tab="#3a6aa4", t="PLAYGROUNDS NOT PRISONS", ts=11, tw=142, tc="#4a5a7a", tf=OLDSERIF, tb="600", ty=131)
def league(k):
    gold, dk, b = "#d2a83a", "#5a3f10", "#2f4a80"
    k.add(path("M36 66 L76 66 C80 74 78 92 72 102 C66 110 60 112 56 118 C52 112 46 110 40 102 C34 92 32 74 36 66 Z", gold, stroke=dk, sw=1.4), path("M41 70 L71 70 C73 80 71 92 66 98 C62 103 58 105 56 109 C54 105 50 103 46 98 C41 92 39 80 41 70 Z", "#e6ecf4", stroke=dk, sw=1), path("M14 48 C26 52 40 42 56 40 C72 42 86 52 98 48 L95 68 C82 72 70 64 56 63 C42 64 30 72 17 68 Z", gold, stroke=dk, sw=1.4, join="round"), path("M50 74 L62 74 M56 74 L56 78", "none", stroke=b, sw=1.2))
    k.over(ins.arc_text("GULFPORT", 105, 0, 12, dk, span=36, family=SLABF, weight="900", cx=56, cy=165), lab(56, 91, "PAL", 14, b, 24, SERIF, "700"))


@ms("Civil Air Patrol", cd="CA", cc="#4a6aa0", x0=118, x1=234, sc="#3f62a4", hc="#3a5a94", old=True, tab="#5a7ab0", face=[(0, "#fbfbfd"), (.5, "#eef2f9"), (1, "#a9c0e2")], t="CIVIL AIR PATROL", ts=14, tw=136, tc="#2a4f9a", tf=SANS, tb="800", ty=135)
def cap(k):
    b, r = "#1f5a94", "#d8303a"
    prop = "".join(g(path("M0 0 C-4 -6 -4 -14 0 -20 C4 -14 4 -6 0 0 Z", r), rotate=a) for a in (0, 120, 240))
    k.add(circle(54, 80, 30, b), path("M54 52 L80 94 L28 94 Z", "#fbfbfd"), g(prop + circle(0, 0, 2.4, "#fbfbfd"), 54, 81, .98), path("M24 58 C36 38 72 38 84 58 L78 64 C68 48 40 48 30 64 Z", r, stroke="#fbfbfd", sw=1), path("M29 98 C40 112 68 112 79 98 L82 104 C70 120 38 120 26 104 Z", b, stroke="#fbfbfd", sw=1))
    k.over(ins.arc_text("CIVIL AIR PATROL", 30.6, 0, 5.4, WHITE, span=88, family=SANS, cx=54, cy=79.6), ins.arc_text("USAF AUX", 34.4, 180, 6, WHITE, span=52, family=SANS, inside=True, cx=54, cy=75.6))

