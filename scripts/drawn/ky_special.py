"""Kentucky Special License Plates, the first part of KYTC's list: cities,
causes, fraternities, nature and horses. The shared fraternity crests come
from greek.py, the monarch from emblems.py."""

import math

import emblems as em
import greek as gk
import motifs as mo
from emblems import ellipse
from insignia import arc_text
from kit import BLOCK, OLDSERIF, SANS, SERIF, circle, g, line, path, rect, star, text
from ky import (COOPER, FUT, HAND, INK, STATE, WHITE, blob, clip, grass, ky_shape, lab, panel, pen, plate, sm, small_caps)

CHANCERY = "'Apple Chancery','Lucida Calligraphy','Monotype Corsiva',cursive"
GROT = "'Franklin Gothic Demi Cond','ITC Franklin Gothic','Arial Narrow','Helvetica Neue'," + SANS


def finest(k, c=WHITE):
    k.over(lab(150, 139.6, "Nature’s Finest", 21, c, 147, GROT, "800"))


def band(k, y, fill, h=60):
    k.add(panel(k, rect(0, y, 300, h, fill)))


# ------------------------------------------------------------------ the three full-bleed plates

@plate("Friends of Coal", "#050505", WHITE, full=True, sx=(96, 284), sy=44, sh=60)
def friends_of_coal(k):
    navy = "#1b2a63"
    k.add(ellipse(49.5, 75, 41, 26.6, WHITE), ellipse(49.5, 75, 39.2, 25, "none", stroke="#050505", sw=1), ellipse(49.5, 75, 38, 24, WHITE))
    k.add(path("M31 62.6 C18 72 16 88 38 92 C60 95 76 84 78 71 C70 84 54 90 40 88 C24 85.6 24 74 33 66 Z", "#0b0b0b"))
    k.add(lab(55.4, 69.2, "Friends", 13.4, navy, 48, SANS, "900"), lab(48.6, 82, "of Coal", 11, navy, 35, SANS, "900"))
    k.over(lab(150, 141, "Coal Keeps the Lights On!", 17, "#fff200", 151, COOPER, "900"))


@plate("University of Kentucky", "#12439b", WHITE, full=True, sx=(98, 284))
def uk(k):
    bl = "#12439b"
    u = "M8 45 L26 45 L26 53 L23 53 L23 72 C23 76 32 76 32 72 L32 53 L29 53 L29 45 L46 45 L46 53 L43 53 L43 74 C43 88 13 88 13 74 L13 53 L8 53 Z"
    kk = "M25 63 L46 63 L46 71 L42 71 L42 79 L52 71 L48.6 71 L48.6 63 L68 63 L68 71 L64 71 L53.6 80 L64.6 97 L70 97 L70 105 L49 105 L49 97 L51.6 97 L45.6 87 L42 90 L42 97 L46 97 L46 105 L25 105 L25 97 L30 97 L30 71 L25 71 Z"
    for d in (u, kk):
        k.add("".join(path(d, c, stroke=c if w else None, sw=w or None) for w, c in ((5.6, WHITE), (2.8, bl), (0, WHITE))))
    k.over(lab(150, 137.6, "GO BIG BLUE!", 19, WHITE, 104, GROT, "900", style="italic"))


def cardinal_head(red="#cf2027", w=WHITE, ink="#0b0b0b", beak="#e9a21f"):
    """An angry cardinal facing right, crest swept up and back; about 74 x 84."""
    o = path(sm("14,-42! 34,-24 48,-8 54,4! 62,12 64,24 56,36! 46,33 40,30! 38,40 44,46! 36,48 30,58! 12,44 2,34! -2,28 -4,20! -8,24 -14,22! -10,6 -4,-4! -6,-14 0,-18! 4,-10 8,-16 14,-42!"), w, stroke=w, sw=3)
    o += path(sm("14,-39! 32,-22 45,-7 50,5! 42,8 34,14 30,22 33,29! 36,36 36,42! 40,45 38,46! 32,47 28,54! 14,42 4,33! -1,26 -2,16! -6,20 -11,19! -8,8 0,-2! -3,-9 -1,-14! 4,-7 10,-14 14,-39!"), red, stroke=ink, sw=1.4)
    o += path(sm("50,5! 60,13 62,24 55.4,34! 46,31 38,28! 34,30 31,25 33,16 42,8 50,5!"), beak, stroke=ink, sw=1.4)
    o += path(sm("36,24! 44,20 54,20! 58,24 55,30! 46,29 36,24!"), w, stroke=ink, sw=1.2) + "".join(line(x, 20.6, x + 1, 29, ink, .9) for x in (42, 46, 50, 54)) + line(38, 24.6, 57, 24.8, ink, .9)
    o += path("M20 -2 C28 0 34 4 38 9 C30 14 23 10 20 -2 Z", w, stroke=ink, sw=1) + circle(31.4, 6.8, 2.3, ink) + path("M16 -6 C26 -5 36 0 42 8 C34 5 26 1 17 -1 Z", ink)
    o += pen("10,-26 8,-10 14,2", "#8e1218", 1.6) + pen("4,14 12,26 24,36", "#8e1218", 1.6) + pen("20,-22 20,-12", "#8e1218", 1.4)
    return o


@plate("University of Louisville", "#050505", "#c9242b", full=True, sx=(98, 284))
def uofl(k):
    k.add(g(cardinal_head(), 27.4, 72.6, 1.0))
    k.over(lab(157, 127, "UNIVERSITY OF LOUISVILLE", 11.8, "#c9242b", 146, "'Arial Black'," + SANS, "900"))


# ------------------------------------------------------------------ causes and organizations

@plate("Breast Cancer Awareness", lambda k: k.rad([(0, "#fdf1f1"), (.45, "#fbdcdd"), (1, "#f7bcc1")], .66, .45, .62), "#1c4675", decal=True, head_edge="#ffffff", ink="#1c4675")
def breast_cancer(k):
    c = "#f28a95"
    k.add(panel(k, blob("7,118 21,102 37,80 52,60 63,40 60,26 48,22 34,28 24,44 20,62 22,84 33,106 52,128 68,144! 50,146! 36,128 19,108 11,84 10,58 15,38 28,22 46,15 63,16 74,24 76,38 70,54 56,74 40,92 24,112 7,132", c)))
    k.add(panel(k, blob("7,132! 24,112 40,92 56,74 70,54 76,38 72,50 58,68 40,86 22,106 7,122!", "#f7a6af")), panel(k, pen("20,96 34,116 56,140", "#e87684", 1)))
    k.over(lab(150, 138, "Driving for a Cure", 17.4, "#ffffff", 151, SANS, "500", stroke="#ffffff", sw=2), lab(150, 138, "Driving for a Cure", 17.4, "#1c4675", 151, SANS, "500"))


@plate("Disabled Veteran", sx=(100, 284))
def disabled_veteran(k):
    from ky_military import sweep
    sweep(k)
    b = "#1c469e"
    chair = circle(63, 53.6, 5.6, b) + path("M59 62 L66 62 L67 71 L79 71 L79 75.6 L67.6 75.6 L68.4 82 L82 82 L89 99.6 L95 97.6 L96.6 102 L86.4 106 L79 87.4 L63 87.4 Z", b)
    ring = path("M60.4 75.6 C45 81 43 100 57 106.6 C67 111 78 105.6 80.4 95", "none", stroke=b, sw=5)
    k.add(g(chair + ring).replace(b, WHITE).replace("<path ", '<path stroke-linejoin="round" ').replace('stroke-width="5"', 'stroke-width="9.6"').replace(f'fill="{WHITE}"/>', f'fill="{WHITE}" stroke="{WHITE}" stroke-width="4.6"/>'), chair, ring)
    k.over(lab(150, 137.4, "DISABLED VETERAN", 14.6, INK, 144, SANS, "800"))


@plate("Alpha Kappa Alpha Sorority", lambda k: k.lin([(0, "#63b545"), (.17, "#66b548"), (.33, "#e3a0b8"), (.46, "#f27fb0"), (.62, "#f48fbb"), (1, "#f5a3c6")], 0, 0, 1, 0), INK, sx=(97, 284))
def aka(k):
    gn, tan = "#0a8359", "#d9ba7a"
    k.add(panel(k, "".join(rect(x, y, w, h, c, opacity=.5) for x, y, w, h, c in ((90, 44, 190, 6, "#f7b4d0"), (124, 66, 74, 30, "#f06fa8"), (90, 98, 150, 6, "#f7b9d3"), (70, 26, 220, 5, "#f8bdd6"), (90, 118, 190, 6, "#f9c4da")))))
    k.add(path("M12 79 L18 82 L19 93 L77 93 L78 82 L84 79 L82 92 L88 95 L83 102 C62 118 34 118 13 102 L8 95 L14 92 Z", tan, stroke=INK, sw=.7))
    sd = "M24 52 C28 51 30 50 31.6 48.6 C34 51 37 51.4 41 50.4 C44 50.4 46 49.6 48 49 C50 49.6 52 50.4 55 50.4 C59 51.4 62 51 64.4 48.6 C66 50 68 51 72 52 L71.6 62 C68 72 72 80 72 88 C72 96 64 97 58 97.4 C53 98 50 100 48 103 C46 100 43 98 38 97.4 C32 97 24 96 24 88 C24 80 28 72 24.4 62 Z"
    k.add(path(sd, gn, stroke=INK, sw=1.1), clip(k, sd, rect(41, 40, 14, 70, "#f79aa8", stroke=INK, sw=.9)))
    for i, ch in enumerate("AKA"):
        k.add(text(48, 63.6 + i * 15.6, ch, 13, INK, "700", OLDSERIF), circle(48, 67.4 + i * 15, .95, INK) if i < 3 else "")
    k.add(path("M36 40.6 L45 40 L49 42 L61 40 L63 46 L55 47 L49 48.4 L42 46 L35 46 Z", tan, stroke=INK, sw=.6), pen("45,41 50,44 54,46", INK, .5), pen("44,45 48,46.4", INK, .5))
    k.add(line(29, 55.6, 38, 55, tan, .9), pen("33.4,54 33.6,58", tan, .9), path("M27.6 61 L31 61 L29.4 56 Z M36.6 60 L40 60 L38.2 55 Z", "none", stroke=tan, sw=.7))
    k.add(blob("57.6,57 61,55.6 63,57 67,54.6! 66.6,57 70,57 67,60 62,60.4 58,58.6", tan, stroke=INK, sw=.4))
    k.add(path("M25.4 87 L33 84.6 L39 88 L32 91.6 Z M25.4 87 L25.4 89.4 L32 94 L39 90.6 L39 88", tan, stroke=INK, sw=.5), blob("29,82.6 32,81.4 35,82.6 38,81.6 35,85 31,85", tan, stroke=INK, sw=.4))
    k.add(circle(64, 78.6, 4.4, tan, stroke=INK, sw=.5), path("M59.6 78.6 L68.4 78.6 M64 74.2 L64 83 M61 75.6 C62.6 78 62.6 80 61 81.8 M67 75.6 C65.4 78 65.4 80 67 81.8", "none", stroke=INK, sw=.35),
          blob("62,83 65,83.4 65.6,87 67,90 66,93.6! 64.6,93.4 65,90 62.6,88 60,91 58,91.4! 60.6,87", tan, stroke=INK, sw=.4))
    k.add(arc_text("ΩΦΕΛΥΟΜΕΝ ΥΠΗΡΕΤΙΔΕΣ", 57, 180, 6, INK, span=62, family=OLDSERIF, weight="700", inside=True, cx=48, cy=50.6))
    k.over(lab(150, 135, "Alpha Kappa Alpha Sorority, Inc.", 9.6, INK, 121, CHANCERY, "500"))


@plate("Alpha Phi Alpha", lambda k: k.lin([(0, "#070606"), (.28, "#120e09"), (1, "#b98f3e")]), WHITE, sx=(97, 284), decal_ink=WHITE)
def alpha_phi_alpha(k):
    k.add(g(gk.alpha_crest(k), 45, 80, 1.02))
    k.over(lab(150, 139, "Alpha Phi Alpha", 20, INK, 149, CHANCERY, "500"))


@plate("Alzheimer's", "#cbb1d6", "#241a55", ink="#241a55", decal=True, sx=(18, 198))
def alzheimers(k):
    pet = k.lin([(0, "#5b4fae"), (.55, "#7d74c4"), (1, "#c4c8ea")])
    for rot, s, flip in ((-6, 1.02, 0), (62, 1, 0), (128, .98, 1), (208, 1.02, 1), (278, 1.02, 0)):
        k.add(g(path(sm("0,-5! -9,-14 -15.6,-26 -13,-36 -4,-41 6,-40 14,-34 14.6,-24 8,-13 0,-5!"), pet) + "".join(pen(f"0,-9 {x * .5},-22 {x},-34", "#d9dbf4", .5, opacity=.6) for x in (-9, -4, 1, 6, 10)), 251, 77, s, rotate=rot))
    k.add(circle(251, 77, 9.4, "#f0a21e"), circle(251, 77, 9.4, "none", stroke="#f6c84a", sw=1.2), star(251, 77, 6, "#4a1a14", .6), circle(251, 77, 2, "#1c0a0a"))
    k.over(lab(150, 137, "END ALZHEIMER’S", 13, "#241a55", 138, "'Arial Black'," + SANS, "900"))


@plate("Amateur Radio", lambda k: k.lin([(0, "#ffffff"), (.38, "#ffffff"), (.8, "#46c2f2"), (1, "#0db4ee")]), "#1b2f7a", ink="#1b2f7a")
def amateur_radio(k):
    c = "#0c0c0e"
    k.add(circle(45, 57.4, 2.6, c), "")
    k.add(line(45, 58, 34, 106, c, 2.2), line(45, 58, 56, 106, c, 2.2), circle(34, 106, 2, c), circle(56, 106, 2, c), circle(45, 57.4, 2.8, c))
    for y in (70, 80, 91, 101):
        w = (y - 58) * .229
        k.add(line(45 - w, y, 45 + w, y, c, 1.2))
    for a, b in ((70, 80), (80, 91), (91, 101)):
        u, v = (a - 58) * .229, (b - 58) * .229
        k.add(line(45 - u, a, 45 + v, b, c, 1), line(45 + u, a, 45 - v, b, c, 1))
    for r, sw in ((8, 2), (14, 2.2), (20, 2.5)):
        for s in (1, -1):
            dy, dx = r * .82, r * .57
            k.add(path(f"M{45 + s * dx * 1.0:.1f} {57.4 - dy:.1f} C{45 + s * r * 1.14:.1f} {57.4 - dy * .4:.1f} {45 + s * r * 1.14:.1f} {57.4 + dy * .4:.1f} {45 + s * dx:.1f} {57.4 + dy:.1f}", "none", stroke=c, sw=sw, cap="round"))
    k.over(lab(151, 138, "Amateur Radio Operator", 16, "#1b2f7a", 151, GROT, "800"))


@plate("American Saddlebred", lambda k: k.lin([(0, "#ffffff"), (.5, "#fdfefc"), (1, "#c9dcb4")]), decal=True, sx=(99, 284))
def saddlebred(k):
    fade = k.lin([(0, "#7ba86a", .75), (.55, "#a9c79a", .5), (1, "#ffffff", 0)], 0, 0, 1, 0)
    k.add(panel(k, blob("0,34! 20,30 46,36 72,34 96,48 100,74 96,96 0,100!", fade)))
    k.add(panel(k, "".join(g(mo.foliage(((8, 34, 62, 48, 26), (6, 48, 40, 62, 16), (8, 62, 18, 76, 6), (78, 50, 94, 64, 6)), c, sd), dx, dy, 1, opacity=o)
                             for c, sd, dx, dy, o in (("#8fb57e", 3, 2, -1, .45), ("#6f9a5e", 5, -2, 4, .42), ("#b9d2a6", 8, 1, -4, .4)))))
    k.add(panel(k, "".join(rect(x, 60, w, 46, "#8a7a68", 1, opacity=.35) for x, w in ((13, 2), (58, 1.4), (88, 1.6)))))
    k.add(panel(k, blob("190,143! 210,126 240,120 270,122 300,116! 300,143!", "#b9d39b", opacity=.6)))
    k.add(panel(k, blob("0,106! 40,100 92,104 130,116 150,146! 0,146!", "#e4e2b4", opacity=.9) + blob("0,122! 24,118 60,122 90,128 60,131 20,130 0,134!", "#8f86a0", opacity=.55)))
    c, hi = "#1c1a28", "#8d8aae"
    legs = blob("60,92 65,92 64.6,104 65.4,118 67,124! 62,124! 61.6,112 59.6,102", "#131220") + blob("29,88 42,86 38,98 34,108 34.6,124 38,131! 32,132! 31,120 30,104", "#131220")
    k.add(legs)
    k.add(blob("76,40! 74.6,35 77,39! 80,35 79.6,41! 84,44 88,49 91,53! 90.6,57 87,57.4 83,55 77,54.6! 74.6,60 75.6,67 78.4,77 77.6,84 74,91! 71.6,104 71,116 72,125! 66.6,125.6! 67.4,112 67,98 65,93! 52,95 42,91! "
               "34,96 28,102 22,113 19,128 20,134! 14,134! 14.6,120 18,106 21,94 20,80 21,72! 26,67.4 40,67.6 52,68.6 57.6,66.6! 59,56 64,46 70,41", c))
    k.add(blob("22,70 19,64 21,60.6 25,60.8 28,66 28.6,76 30,86 35,96 42,103! 33,101 26,94 21,84", "#0c0b14", stroke="#4a4766", sw=.5))
    k.add(pen("76,42 70,46 65,54 62,64", hi, 1), pen("70,48 66,58 64,66", hi, .6), pen("57,68 66,71 72,68", hi, .8), pen("66,72 69,82 67,92", hi, .8), pen("74,70 75.6,79 74,88", hi, .7),
          pen("35,74 41,76 42,84 38,92", hi, 1), pen("50,72 53,80 52,88", hi, .7), pen("80,43 85,49 88,54", hi, .7), circle(81, 45.6, .7, "#e9e7f4"), pen("89,53.4 90,54.6", "#0a0a12", .8), pen("69,96 69,112", hi, .5), pen("24,100 18,116 17,128", hi, .5))
    k.over(lab(150, 137.6, "AMERICAN SADDLEBRED", 14, INK, 144, "Lato,Carlito," + SANS, "900"))


PUZ = {"r": "#ee3124", "b": "#1b95d9", "g": "#3aa648", "y": "#e8b51a"}


def jig(x, y, s, c, rot=0, edge=WHITE):
    """A jigsaw piece, s across, tabs top and right, sockets left and bottom."""
    d = "M-30 -30 L-9 -30 C-3 -31 -12 -44 0 -45 C12 -44 3 -31 9 -30 L30 -30 L30 -9 C31 -3 44 -12 45 0 C44 12 31 3 30 9 L30 30 L9 30 C3 29 12 16 0 15 C-12 16 -3 29 -9 30 L-30 30 L-30 9 C-29 3 -16 12 -15 0 C-16 -12 -29 -3 -30 -9 Z"
    return g(path(d, c, stroke=edge, sw=5 if edge else 0, join="round"), x, y, round(s / 60, 3), rotate=rot)


def open_hands(skin="#f0bd9f", dk="#8c5444", lt="#f7d6c3", w=1):
    """Two cupped hands from above, about 78 wide, centred on x=50, y 56..122."""
    o = blob("8,54! 34,54! 40,66 36,72! 24,76 20,82! 16,72", skin, stroke=dk, sw=.7) + blob("92,54! 64,54! 62,66 68,74! 78,76 80,82! 84,72", skin, stroke=dk, sw=.7)
    o += blob("17,82 22,75.6 30,76 33.6,80! 33,86 36,90 46,90! 58,94 62,100 72,98 72,86 70,76! 76,70 84,78 86,92 83,108 74,116 60,121 44,120 32,112 20,104 17,94", skin, stroke=dk, sw=.9)
    o += blob("30,88 38,90 47,91 57,96 63,103 60,108! 48,103 36,102 30,97", lt, stroke=dk, sw=.7) + blob("24,102 34,101 48,104 60,110 72,112 75,117 71,120.6! 60,116 46,114 32,111", lt, stroke=dk, sw=.7)
    o += blob("38,112 50,113.6 62,117.6 70,121 66,123.4 52,122 42,119", skin, stroke=dk, sw=.7) + pen("22,80 27,86 31,97 28,102", dk, .8) + pen("80,82 76,94 72,104 63,104", dk, .8) + pen("40,94 46,96", dk, .5)
    return o


@plate("Appalachian Valley Autism", lambda k: k.lin([(0, "#fdfefb"), (.4, "#f3f7dc"), (1, "#bdd65a")]), None, sx=(98, 284))
def ava(k):
    from ky import NAME
    cols = ["#f2b51d", "#ee3124", "#3aa648", "#7b4aa8", "#f2b51d", "#ee3124", "#1b95d9", "#7b4aa8"]
    parts = [p if p.startswith("M") else "M" + p for p in NAME.split(" Z M")]
    k.add(panel(k, jig(20, 14, 20, PUZ["r"], 8) + jig(54, 10, 19, PUZ["b"], -20) + jig(255, 13, 21, PUZ["r"], 12) + jig(281, 26, 21, PUZ["b"], -6) + jig(294, 66, 18, PUZ["y"], 10) + jig(290, 108, 19, PUZ["r"], -8) +
                jig(288, 137, 18, PUZ["g"], 14) + jig(5, 116, 17, PUZ["y"], 8) + jig(24, 137, 21, PUZ["b"], 20)))
    k.add("".join(path(p if p.endswith("Z") else p + " Z", WHITE, stroke=WHITE, sw=2.6, join="round") for p in parts))
    k.add("".join(path(p if p.endswith("Z") else p + " Z", c, stroke="#24305e", sw=.7, join="round") for p, c in zip(parts, cols)))
    k.add(lab(29.6, 46.4, "AVA", 13, "#1d2a5b", 27, FUT, "800"), lab(66, 46.4, "Center", 13, "#1d2a5b", 40, FUT, "500"), lab(53, 53.4, "Appalachian Valley Autism Center", 4.6, "#1d2a5b", 67, SANS, "500", style="italic"))
    k.add(g(open_hands(), 0, 4, .98))
    k.add(g(jig(-9.4, -3, 17, PUZ["b"], 0, "#ffffff") + jig(7.8, -6, 17, PUZ["g"], 90, "#ffffff") + jig(-8, 12.4, 14, PUZ["y"], 180, "#ffffff") + jig(9.6, 11.4, 17, PUZ["r"], 0, "#ffffff"), 53, 77, 1, rotate=20))
    k.add(g(rect(-1.8, -19, 3.6, 38, WHITE) + rect(-14, -5, 28, 3.6, WHITE), 53, 77.6, 1, rotate=22))
    k.over(path("M98.8 123 L100.6 123 L100.6 127.6 L104 127.6 L103.6 129.4 L100.2 129.4 L98.6 140 L97 140 L98.6 129.4 L95.4 129.4 L95.8 127.6 L98.8 127.6 Z", "#d8262c"),
           lab(146, 132.2, "PIKEVILLE", 13, "#1d2a5b", 82, "'Arial Black'," + SANS, "900", style="italic"), lab(141, 139.8, "MEDICAL CENTER", 8, "#1d2a5b", 78, SANS, "800", style="italic"))


@plate("Autism Awareness", sx=(98, 284))
def autism_awareness(k):
    e = "#ffffff"
    k.add(panel(k, jig(22, 31, 42, "#1ba2ac", 90, e) + jig(22, 73, 42, "#17349b", 90, e) + jig(64, 73, 40, "#ee3a24", 180, e) + jig(26, 124, 41, "#f6ee12", 0, e) + jig(274, 14, 32, "#17349b", 180, e)))
    k.add(panel(k, blob("234,142! 236,137 248,137 250,131 247,126 251,121 258,121 262,126 259,131 270,136 284,138 284,142!", "#ee3a24")))
    k.over(small_caps(149, 135.4, "Autism Awareness", 16, "#1f3f9a", 151, low=.8))


@plate("Bardstown Community", "#c58350", "#c98a55", ink=INK, sx=(26, 274), sy=48, sh=60, chars=None, decal_ink=INK)
def bardstown(k):
    wood = k.lin([(0, "#b97946"), (.3, "#d99a5f"), (.5, "#f2b26e"), (.8, "#cd8c56"), (1, "#bb7a46")], .1, 0, 1, .2)
    k.add(panel(k, rect(0, 0, 300, 150, wood) + "".join(line(0, y, 300, y + (y % 3 - 1), "#a8683a", .25, opacity=.5) for y in range(8, 146, 3))))
    k.add(panel(k, "".join(path(f"M{a} {b} L{a + .8} {c}", "none", stroke="#1a120c", sw=1) for a, b, c in ((9, 84, 143), (43.6, 60, 143), (255, 60, 143), (289, 84, 143), (80, 118, 143), (219, 118, 143), (150, 36, 44), (115, 38, 46), (190, 38, 46)))))
    k.add(panel(k, path("M-4 96 C40 52 96 34 150 34 C204 34 260 52 304 96 L304 40 C260 6 208 2 150 2 C92 2 44 14 -4 44 Z", "#b97946") + path("M-4 91 C44 48 98 30.6 150 30.6 C202 30.6 256 48 304 91 L304 34 C258 2 206 -4 150 -4 C94 -4 42 2 -4 34 Z", "#0d0b0c")))
    k.add(panel(k, path("M7 7 L36 7 C24 14 14 22 7 29 Z M293 7 L264 7 C276 14 286 22 293 29 Z", "#0d0b0c") + path("M8 32 C24 18 40 10 58 6 L88 6 C60 10 34 24 20 42 L7 50 Z M292 32 C276 18 262 10 244 6 L214 6 C242 10 268 24 280 42 L293 50 Z", "#c58350") +
                path("M18 28 L21 46 M50 6 L52 16 M249 6 L250 16 M279 26 L276 42", "none", stroke="#1a120c", sw=1.2)))
    k.add(panel(k, path("M88 22 C66 24 44 28 24 33.6 C20 44 27 59.4 46 57.6 C64 51 80 44.4 96 40.6", "#0d0b0c", stroke="#c58350", sw=2.4) + rect(76, 8, 150, 26, "#0d0b0c", 3) +
                "".join(circle(x, y, 5.8, "#c58350", stroke="#0d0b0c", sw=.8) + circle(x, y, 5, "none", stroke="#7a4a26", sw=.8) for x, y in ((42.6, 42), (59, 34)))))
    k.add(panel(k, "".join(circle((i * 37) % 290 + 5, 10 + (i * 53) % 30, .35, "#c9b8a8") for i in range(60))))
    k.over(lab(150, 131, "BARDSTOWN", 9.6, INK, 80, FUT, "700"), rect(100, 126.8, 9.6, 1.6, INK), rect(190.6, 126.8, 9.6, 1.6, INK), lab(150, 139.4, "BOURBON CAPITAL OF THE WORLD", 7.4, INK, 136, FUT, "800"))


@plate("Be Kind", lambda k: k.lin([(0, "#ffffff"), (.35, "#ffffff"), (1, "#8fdaf8")]), sx=(99, 284))
def be_kind(k):
    k.add(panel(k, path("M0 0 L64 0 L97 150 L0 150 Z", "#06124a")), circle(50.6, 74, 39.6, "#1450ab"), circle(50.6, 74, 36, "none", stroke="#dfe8f6", sw=.8))
    k.add(lab(50.4, 77, "BE", 30, WHITE, 40, FUT, "800"), lab(51, 95.4, "KIND", 19, WHITE, 48, FUT, "700"), ky_shape(27, 98.6, 45, "#5ec8f4"))
    k.over(circle(111, 129, 10.2, "#1450ab"), lab(111, 133.6, "BE", 12.6, WHITE, 15.4, FUT, "800"), lab(175, 133.8, "THE DIFFERENCE", 13, INK, 101, FUT, "700"))


def mare(c="#08090c"):
    """A mare standing in profile facing right, native to plate 14's coordinates."""
    return blob("57.6,51.6! 58,46.6 60,50.6! 62,48.4 61.6,53! 65,58 68,64 72,69 71.4,73! 68,73.6 65,70.4 59,69.6! 55,73 52.6,80 52,88 50.6,94! 49,104 49.4,112 50.4,122! 45,122! 46,108 43.6,97! 38,97 34,96! 39,104 "
                "39,114 39.4,122! 34,122! 35,110 32,99 28,96! 22,96 19,100! 18.6,108 21,122! 15,122! 14.6,110 13.6,104! 15.4,97 13,92! 10.6,98 11,108 8,118! 7.4,104 9,92! 7,84 8.6,76 14,71.6 24,71 33,72! 40,66 48,58 57.6,51.6!", c)


def foal(c="#08090c"):
    return blob("86,84.6! 86.4,80 88.4,83.6! 90.6,79.6 91.4,84! 95,88 100.6,93.6 99.4,96.6! 96,97 92,94.6 89.6,95! 86.6,97 85,101! 83.6,106 83.4,113 84.4,122! 80.4,122! 80.4,110 79.6,103! 72,102 65,102! 61.6,107 "
                "59.4,112 60,122! 55.6,122! 55.6,112 58.6,104 56,98! 55,93 50.6,94! 55,89.6 62,88.4 70,89.4 78,90! 82,87.4 86,84.6!", c)


@plate("Beautify the Bluegrass", lambda k: k.lin([(0, "#ffffff"), (.3, "#ffffff"), (.36, "#8ec6e6"), (.46, "#1f6f99"), (.62, "#0a3a55"), (1, "#072f47")], 0, .4, 1, .5), WHITE, decal=True, sx=(105, 284))
def beautify(k):
    sky = k.lin([(0, "#bfe2f4"), (1, "#5aa6cf", 0)], 0, 0, 1, 0)
    k.add(panel(k, rect(0, 0, 150, 150, sky)))
    red, w = "#c0203a", "#eef0f4"
    k.add(panel(k, blob("0,2! 40,4 80,6 124,4! 96,20 70,26 54,48 38,66 0,68!", w) + "".join(path(f"M0 {y} L42 {y - 1} C44 {y - 1} 43 {y + 5} 40 {y + 5.6} L0 {y + 6} Z", red) for y in (33.6, 47.6, 61)) +
                path("M41 32 C52 28 58 16 72 14 C92 12 104 8 116 6 L108 14 C92 18 80 20 70 24 C56 34 52 52 34 66 C40 56 42 44 41 32 Z", "#d9bcc4") +
                "".join(path(d, "none", stroke=red, sw=3) for d in ("M44 40 C54 30 60 20 74 18 C90 16 104 11 114 8", "M40 58 C48 48 54 34 66 27 C80 21 92 18 104 16")) + path("M0 0 L64 0 C60 12 52 24 40 29.6 L0 29.6 Z", "#24316f")))
    k.add(panel(k, "".join(star(11 + c * 9.6 + (4.8 if r % 2 else 0), 11 + r * 5.6, 2.4, WHITE) for r in range(4) for c in range(5) if 11 + c * 9.6 + 4.8 * (r % 2) < 58 - r * 4)))
    k.add(panel(k, path("M0 104 C30 108 60 116 90 121 L90 130 L0 130 Z", "#5f8f4a")), panel(k, g(foal()) + g(mare())), panel(k, path("M0 121 C60 123 200 118 300 116 L300 150 L0 150 Z", "#060a0e")))
    k.add(panel(k, grass(4, 296, 124, 12, "#060a0e", 1.5, 1, 3)), panel(k, grass(4, 90, 122, 8, "#39602f", 5, .7, 9)))
    k.over(lab(151, 137.4, "Beautify the Bluegrass", 13.4, WHITE, 138, "Baskerville,Palatino," + SERIF, "600").replace(" the ", ' <tspan font-style="italic" font-size="11">the</tspan> '))


@plate("Blackout", "#050505", WHITE, sx=(20, 280), sy=46, sh=60, decal_ink=WHITE, edge="#050505")
def blackout(k):
    k.add(path(STATE, "#2b2829"))
    finest(k)


def bobcat(coat="#c9a788", ink="#2b2320", pale="#ece3d8"):
    """A bobcat sitting on a rock, looking at the viewer; native to plate 16."""
    body = "29,38 27.6,48 28.4,62 30,74 30.4,86 28.6,94! 26,97 27,99.6 33,99.6 37,97 38.4,92! 39.4,82 41.6,76! 44,82 43.4,90! 41,94 43,96.4 48,97 51,95! 51.6,88 53,82! 55,92 57.6,100 61,108 65,117 66,124 63.6,128! 65,131.6 72,132 75,130! 78,121 80,110 82,102! 84.6,98 85.4,88 82,76 74.6,64 66,54 58,46 51.6,37! 40,41"
    d = sm(body)
    o = blob("79,102 86,98 88.6,101.6 85,105 79,106", pale, stroke=ink, sw=.6) + path(d, coat, stroke=ink, sw=.9)
    o += blob("31,48 37,50 39,62 36,78 32,74 30,60", pale, opacity=.85) + blob("46,72 52,74 53,80 58,96 63,108 60,106 54,92", pale, opacity=.8) + blob("30,87 34,86 37,91 33,95", pale, opacity=.6)
    spots = ((34, 44, 2, .8, 30), (40, 45, 2.2, .8, -10), (46, 44, 2, .8, 40), (51, 45, 2, .8, 60), (42, 50, 1.8, .9, 20), (48, 51, 2, .8, 50), (54, 50, 2, .8, 60), (59, 54, 1.8, .8, 50), (43, 57, 1.8, .9, 0), (49, 58, 1.9, .9, 40),
             (55, 57, 1.9, .9, 60), (61, 60, 1.9, .9, 50), (66, 60, 1.6, .7, 50), (44, 64, 1.7, 1, 0), (50, 65, 1.8, 1, 20), (57, 65, 1.9, 1, 50), (63, 67, 1.9, 1, 60), (69, 67, 1.7, .8, 50), (74, 71, 1.6, .8, 60), (48, 71, 1.5, .9, 0),
             (56, 73, 1.8, 1, 60), (62, 75, 1.8, 1, 60), (68, 75, 1.8, 1, 70), (74, 78, 1.7, .9, 70), (79, 79, 1.5, .8, 70), (58, 81, 1.6, 1, 70), (64, 83, 1.8, 1, 70), (70, 83, 1.8, 1, 80), (76, 86, 1.7, .9, 80), (82, 87, 1.4, .8, 80),
             (61, 90, 1.6, 1, 70), (67, 91, 1.8, 1, 80), (73, 93, 1.8, 1, 80), (79, 94, 1.6, .9, 80), (64, 99, 1.6, 1, 70), (70, 101, 1.8, 1, 80), (76, 102, 1.7, 1, 80), (67, 108, 1.6, .9, 70), (73, 110, 1.7, 1, 80), (78, 108, 1.2, .8, 80),
             (69, 116, 1.5, .8, 80), (75, 118, 1.5, .8, 80), (33, 80, 1.3, .6, 10), (36, 84, 1.3, .6, 10), (46, 80, 1.3, .6, 10), (49, 86, 1.3, .6, 10), (47, 90, 1.2, .6, 0), (33, 88, 1.1, .5, 0), (32, 67, 1.3, .6, 60), (37, 70, 1.2, .6, 40))
    o += "".join(ellipse(x, y, a, b, ink, rotate=r) for x, y, a, b, r in spots)
    o += pen("30,97 30.6,99", ink, .5) + pen("33,97 33.4,99", ink, .5) + pen("45,94.6 45.4,96.6", ink, .5) + pen("48,94.6 48,96.6", ink, .5) + pen("67,129 67,131.6", ink, .5) + pen("70,129 70.4,131.6", ink, .5) + pen("53,82 52,74", ink, .7)
    # head: tufted ears, ruffs, striped brow
    o += path(sm("28.6,24! 27.6,16 30,11.6! 34,14 37.4,19! 40,18 43.6,19! 46.6,15.4 50,14! 50.6,19 49,25! 51,30 50.6,35 47,40! 44,38.6 42,41 39.6,43! 36.6,41 34.6,39 31,40.6! 26,36 25.4,30 28.6,24!"), coat, stroke=ink, sw=.9)
    o += blob("29.8,22 29.6,16 30.6,14 34.6,18.6", pale, stroke=ink, sw=.4) + blob("48.6,22.6 49,18 48.6,16.4 45,19.6", pale, stroke=ink, sw=.4) + pen("30,11.6 29.6,9", ink, .9) + pen("50,14 50.8,11.4", ink, .9)
    o += blob("31,31 34,29.6 38.6,31.4 43,30 46.6,31.6 46,36 42,39.6 39,41 35.6,39 32,36", pale)
    o += pen("36,20 36.6,24", ink, .7) + pen("38.8,19.6 39,24", ink, .7) + pen("41.6,20 41.4,24.4", ink, .7) + pen("33.4,21.6 34.6,24.6", ink, .6) + pen("44.6,21.4 43.8,24.8", ink, .6)
    o += blob("32,26.8 34.6,25.4 37,27.6 34.4,28.4", "#e9d43a", stroke=ink, sw=.7) + blob("46.2,27.6 43.6,26 41,28 43.6,29", "#e9d43a", stroke=ink, sw=.7) + circle(34.7, 27, .75, ink) + circle(43.5, 27.5, .75, ink)
    o += path("M37.2 31 L41 31.4 L39.2 34 Z", "#b56a52", stroke=ink, sw=.5) + pen("39.2,34 39,35.6 36,36.6", ink, .6) + pen("39,35.6 42.4,37", ink, .6) + pen("28,28 31,30 30,34 32,37", ink, .7) + pen("49.6,28 47.6,31 48.4,34 46.6,38", ink, .7)
    o += "".join(pen(p, "#ffffff", .35) for p in ("35,34 29,33.6", "35,35 29.6,37", "43,35 49,35", "43,36 48.6,38.6"))
    return o


@plate("Bobcat", "#a9c9ee", WHITE, decal=True, sx=(98, 284), head_edge="#33363c")
def bobcat_plate(k):
    k.add(panel(k, rect(0, 0, 300, 150, k.lin([(0, "#bfe2f6"), (.5, "#cfdcf2"), (1, "#c9cfe6")])) + blob("0,64! 60,66 130,44 200,34 250,12 300,4! 300,150! 0,150!", "#9cc0ec", opacity=.8) +
                blob("0,90! 50,84 110,62 180,64 240,50 300,44! 300,150! 0,150!", "#b9c4ea", opacity=.8) + blob("0,110! 60,100 130,104 210,110 300,100! 300,150! 0,150!", "#c3c6e6")))
    k.add(panel(k, blob("190,150! 206,132 226,128 238,120 262,126 300,116! 300,150!", "#8f8e94") + pen("226,128 232,140", "#5f5e66", .7) + pen("262,126 268,146", "#5f5e66", .7)))
    stem = "#6c5a4a"
    k.add(panel(k, pen("8,112 16,84 22,62 27,46", stem, 1) + pen("18,78 10,66 8,52", stem, .8) + pen("20,70 28,60", stem, .8) + "".join(g("".join(blob("0,0 3,-3 9,-1.6 3,1.6", "#7fae7a", stroke="#3f5f40", sw=.4).replace("<path ", f'<path transform="rotate({a})" ')
                                                                                                                                           for a in range(-170, 30, 34)), x, y, s) for x, y, s in ((26, 48, .95), (9, 56, .9), (18, 66, .95), (10, 78, .8), (20, 88, .8), (88, 120, .9), (92, 106, .7)))))
    k.add(panel(k, blob("4,150! 8,128 18,108 30,100 44,98 50,98 60,120 66,136 72,150!", "#8d8b8c", stroke="#55545a", sw=.7) + blob("27,99 45,96 52,101 45,106 34,107", "#c9c7c4", stroke="#55545a", sw=.6) +
                blob("45,106 52,101 60,120 66,136 70,150! 52,150!", "#b3b1b0", stroke="#55545a", sw=.6) + pen("34,107 30,126 24,146", "#55545a", .6)))
    k.add(panel(k, bobcat()))
    for x, y in ((14, 126), (22, 118), (28, 132), (36, 124), (20, 138), (38, 140), (10, 114), (46, 134), (54, 142), (30, 144)):
        k.add(panel(k, "".join(g(blob("0,0 -2.2,-2.4 0,-4.6 2.2,-2.4", "#e49ab4", stroke="#8a4a62", sw=.35), x, y, 1, rotate=a) for a in range(0, 360, 72)) + pen(f"{x},{y + 1} {x + 1},{y + 9}", stem, .5)))
    k.over(lab(150, 139.6, "Nature’s Finest", 21, "#5a5f6a", 147, GROT, "800", stroke="#5a5f6a", sw=1.6))
    finest(k)


@plate("Breeders' Cup", "#46276b", WHITE, sx=(97, 284))
def breeders_cup(k):
    w = WHITE
    k.add("")
    for d, sw in (("50,46.4 40,47 30,50.6 21,49.6", 1.5), ("21,49.6 13,54 10.6,64 12,74 17,82", 2), ("46,49 36,51 25,54 17,60 15,70 18,82 24,85", 1.7), ("36,52 33,60 34,66 38,71", 1.6), ("40,61 28,62 23,70 24,80", 1.5), ("44,49 50,52 52,56", 1.4),
                  ("50,46.4 47,48.4 52,51 55,54.6 62,57.4 69,62.6 72.6,67", 1.5), ("72.6,67 72.4,71 69,73.6 64,71.4 57,68.4 52,69.4 46,69.6 40,67.6", 1.5), ("51,54 57,57 63,62.4 69,65.6", 1), ("49,58 53,59 55,62", 1)):
        k.add(pen(d, w, sw))
    k.add(circle(70, 67.4, .9, w), blob("50,46! 43,45.6 38,48! 45,48", w), blob("10.6,66! 9.4,58 13,53! 12.6,60", w))
    k.add(small_caps(53, 85, "Breeders’", 14.6, w, 53, "Optima," + OLDSERIF), line(28, 87.6, 41, 87.6, w, .8), line(65, 87.6, 78, 87.6, w, .8), small_caps(53, 98, "Cup", 14, w, 22, "Optima," + OLDSERIF))


def meadow_blades(k, x0, x1, y, h, cols, step=2.4, seed=5):
    out, x, i = "", x0, seed
    while x < x1:
        i = (i * 73 + 41) % 997
        t = h * (.5 + (i % 50) / 90)
        b = (i % 9 - 4) * .9
        out += path(f"M{x - 1:.1f} {y} Q{x + b * .2 - .4:.1f} {y - t * .6:.1f} {x + b:.1f} {y - t:.1f} Q{x + b * .4 + 1:.1f} {y - t * .5:.1f} {x + 1.2:.1f} {y} Z", cols[i % len(cols)], stroke="#23301a", sw=.25)
        x += step * (.6 + (i % 60) / 90)
    return out


@plate("Butterfly", lambda k: k.lin([(0, "#8fbcd6"), (.3, "#d9ebf4"), (.42, "#ffffff"), (.68, "#f4f5ee"), (1, "#8a8f66")]), WHITE, decal=True, sx=(97, 284), head_edge="#7aa3bd", ink=INK)
def butterfly(k):
    k.add(panel(k, blob("0,50! 30,51 56,49 90,54 140,56! 120,72 0,74!", "#6a6a30", opacity=.95) + blob("0,72! 60,70 110,74 150,96 120,146! 0,146!", "#8b8d62", opacity=.8)))
    k.add(panel(k, rect(70, 24, 260, 100, k.rad([(0, "#ffffff", 1), (.6, "#ffffff", .9), (1, "#ffffff", 0)], .55, .5, .5))))
    # blazing-star stalks at the edge
    for x, y0, y1 in ((12, 24, 128), (20, 30, 110), (24, 62, 118)):
        k.add(panel(k, pen(f"{x},{y0} {x + 1},{(y0 + y1) / 2} {x - 1},{y1}", "#3a2c28", .8) + "".join(blob("0,0 2.4,-1.4 4.4,-.4 2,1", "#b99a90", stroke="#3a2c28", sw=.35).replace("<path ", f'<path transform="translate({x} {y0 + i * 3}) rotate({-60 if i % 2 else -130})" ') for i in range(7))))
    k.add(pen("60,142 63,120 62,100", "#2f6a3a", 1.8), blob("52,100! 48,108 54,118 62,120! 62,108", "#1f6a40", stroke="#123a22", sw=.5), blob("70,120! 74,108 84,110 92,118! 82,122", "#2f8f5c", stroke="#123a22", sw=.5))
    pk = ("#d3206a", "#e23a80", "#b81a58")
    pts = [(38, 90), (44, 97), (52, 101), (62, 103), (72, 101), (80, 96), (85, 88), (82, 78), (74, 73), (64, 71), (54, 74), (46, 81), (50, 90), (58, 94), (68, 94), (76, 88), (70, 81), (60, 82)]
    for i, (x, y) in enumerate(pts):
        a0 = math.degrees(math.atan2(y - 88, x - 62))
        k.add(g("".join(g(blob("0,0 -1.9,-3.4 0,-7.4 1.9,-3.4", pk[(i + j) % 3], stroke="#5e0a2c", sw=.35), 0, 0, 1, rotate=j * 72 + a0) for j in range(5)) + circle(0, 0, 1.5, "#f4c6d8", stroke="#8a2048", sw=.3), x, y, 1.02))
    for x, y, r in ((18, 96, -20), (26, 106, 10), (36, 102, 40), (14, 106, -50), (30, 114, 80)):
        k.add(g(blob("0,4 -5,-2 -6,-10! -2.4,-6 0,-12! 2.4,-6 6,-10! 5,-2", "#5560c8", stroke="#22286a", sw=.6) + pen("0,2 0,-7", "#a9b0ee", .6), x, y, 1, rotate=r))
    k.add(g(em.monarch(), 55, 55, .86, rotate=-14))
    k.add(panel(k, meadow_blades(k, 6, 296, 146, 24, ("#5f7a2c", "#7f9a3a", "#3f5a2c", "#6f7468", "#4a6a2a"))))
    finest(k)


@plate("Child Victims", "#9accee", sx=(14, 200))
def child_victims(k):
    for w, c, x0, y0, x1, y1, n in (("CHILD", "#e8252a", 208, 57, 276, 38, 34), ("VICTIMS’", "#f47d20", 208, 74, 294, 48, 50), ("TRUST", "#f6ea1c", 208, 90, 281, 71, 36), ("FUND", "#1f9a4a", 208, 106, 274, 90, 30)):
        a = math.degrees(math.atan2(y1 - y0, x1 - x0)) * .95
        k.add(g(path(sm("0,0! 6,-1.2 12,-1.4 24,-6! 26,3.6! 13,1 6,1.6 0,0!"), c) + path("M25 -6 L27 -6.4 L29 4 L27 4.4 Z M28 -6.4 L29.6 -6.8 L31.6 3.4 L30 3.8 Z", c) + lab(33, 3.4, w, 15.4, c, n, BLOCK, "900", anchor="start"), x0, y0, 1, rotate=a))
    k.over(lab(150, 137, "I Care About Kids", 16, "#e02028", 144, HAND, "700"))


def curls(k, pts, c, hole):
    """Scribbled curls: a dark mass of loops with the face colour showing through."""
    out = "".join(circle(x, y, 3.1, c) for x, y in pts)
    return out + "".join(ellipse(x + dx, y + dy, 1 + (i % 3) * .2, .7, hole, rotate=i * 47 % 180) for i, (x, y) in enumerate(pts) for dx, dy in ((-1.2, -.9), (1.3, .9)))


@plate("Choose Life", "#f0e085", "#c0144a", sx=(97, 284))
def choose_life(k):
    b, y = "#174a72", "#efcd2e"
    k.add(blob("13,62 16,50 26,46 38,46 48,50 51,62 49,78 41,89 30,91.6 20,87 14,76", y, stroke=b, sw=1.1))
    hair = [(x, yy) for x, yy in ((13, 63), (12.6, 58.6), (15, 55), (13.6, 60), (17, 51), (17, 56), (20, 47.6), (21, 52), (24.6, 44), (25, 48.6), (29, 42.6), (29.6, 47), (33.6, 42.4), (34, 47), (38, 43.6), (38.4, 48), (42.4, 45.6), (42.6, 50), (46.6, 48.6),
                                 (46.6, 53), (50.4, 52), (50, 57), (53.6, 56.4), (52.6, 61.4), (56, 60.6), (15.6, 66), (54.6, 65), (50.6, 66))]
    k.add(curls(k, hair, b, y))
    k.add(blob("52,82 56,74 66,71 77,74 81,84 80,95 73,102 64,103.6 56,100 52,92", y, stroke=b, sw=1.1))
    side = [(48.6 + (i % 2) * 3 - (.9 if i > 5 else 0), 70 + i * 3.6) for i in range(9)] + [(84 + (i % 2) * 3 + i * .3, 66 + i * 3.8) for i in range(10)] + [(55, 73), (59, 71.6), (78, 70.6), (81, 73)]
    k.add(curls(k, side, b, y))
    k.add("".join(pen(f"{x},{102} {x + d},{106}", b, 1) for x, d in ((46, -3), (48, -1), (50, 0), (52, 1), (86, -1), (89, 0), (91, 2))))
    k.add(blob("58,71 58.4,60 60,53 65,53.6 69,59.6! 75,56 81,55 83.6,58 80,63 77,67 76,72 71,72 68.6,66.6! 64,70.6", "#c0144a", stroke="#8a0a34", sw=.8))
    k.add(ellipse(28, 62, 1.9, 2.5, b), ellipse(40.6, 65, 1.9, 2.5, b), circle(28.6, 61, .6, y), circle(41.2, 64, .6, y), pen("32,68 29.6,70.4 31.6,73", b, .9), pen("23,75.6 28,81 36,81.6 40,77", b, 1.1), pen("22,77 24.4,74.8", b, .9), pen("39,75.8 41,78", b, .9))
    k.add(pen("55.6,81.4 58,79.4 61,80.6", b, 1), pen("67,82 70,81 72.6,83", b, 1), pen("64,83.6 61,86 62,88.6 65,88", b, .9), pen("56,91 61,96 68,96.4 74,91.6", b, 1.1))
    k.over(lab(151, 137, "Choose life", 24, "#c0144a", 131, HAND, "500"))


@plate("Colon Cancer Prevention", sx=(97, 284), decal=True)
def colon_cancer(k):
    c = "#0f59ae"
    band(k, 116, c)
    k.add(blob("38.6,20.4 31.6,20.6 28.4,26 30,33 36,41 44,51! 55,53.6 68,51 76,45! 84.6,49! 86,45.6! 82,42 86,37.6! 74,40.6 62,45 51,46 47,43! 51,34 50,26 45,21", c))
    k.add(blob("38.6,24.6 35,26 34.6,31 39,38! 44,33 45.6,28 43,25", WHITE), path("M47.6 47.6 L41.6 45 C34 54 30 62 28.4 70 L13.4 80 L12.8 83.6 L33 92.6 L38.4 116 L43 117.4 L59 94.6 L83 98.4 L87.4 93 L73.6 73 L84 53 L77 55.4 L66 73.6 L78 91.4 L56.4 87.8 "
              "L42.6 107.4 L38 88.6 L22 82.4 L34 74.4 C36 64 40 56 47.6 47.6 Z", c))
    k.over(lab(150, 129, "PREVENT COLON CANCER…", 9.4, WHITE, 140, FUT, "500"), lab(150.6, 138.6, "GET SCREENED!", 9.8, WHITE, 85, FUT, "900"))


@plate("Congenital Heart Disease", lambda k: k.lin([(0, "#8fd2f4"), (.35, "#e4f4fc"), (.6, "#ffffff"), (1, "#f4f9fd")]), "#d8203a", sx=(97, 284))
def congenital_heart(k):
    b, r = "#2449a4", "#e0203c"
    k.add(panel(k, blob("0,110! 60,114 120,104 172,94 220,94 300,100! 300,108! 220,103 176,103 130,114 70,126 0,121!", "#f3b9bd") + blob("0,124! 60,130 130,116 180,103 230,103 300,110! 300,117! 230,111 186,112 130,126 60,140 0,134!", "#c9cfea") +
                blob("60,143! 150,120 230,122 300,136! 300,141! 230,131 160,131 100,146!", "#f3b9bd") + blob("160,120 220,112 300,123! 300,128! 230,118 170,124", "#cfe6f6")))
    heart = "M48 65 C44 54 30 52 23 60 C16 69 22 82 32 92 C38 98 44 101 48 106 C52 101 58 98 64 92 C74 82 79 69 72 60 C66 52 52 54 48 65 Z"
    k.add(path(heart, b), pen("27,80! 33,80! 34.6,74! 36.6,86! 39,69! 41.6,92! 44,72! 46,83! 48,79! 53,79!", WHITE, 1.1))
    k.add(path("M56 75 C55 63 66 56 73 63 C80 72 72 88 58 102 L51 99 C64 87 72 76 68 69 C65 64 61 69 62 76 C64 88 76 98 91 103 L83 105.6 L82 113 C67 104 57 91 56 75 Z", WHITE, stroke=WHITE, sw=2.4),
          path("M56 75 C55 63 66 56 73 63 C80 72 72 88 58 102 L51 99 C64 87 72 76 68 69 C65 64 61 69 62 76 Z", b, stroke=WHITE, sw=.5), path("M56 75 C55.6 66 60 61 65 61 C68 61 71 63 72 65 C68 63.6 61 66 62 76 C64 88 76 98 91 103 L83 105.6 L82 113 C67 104 57 91 56 75 Z", r))
    k.add(arc_text("CONGENITAL HEART DISEASE", 37, 0, 6.3, INK, span=198, family=SANS, weight="800", cx=47.6, cy=79.6))
    k.over(rect(74, 121.6, 152, 19, WHITE, 9.5), lab(150, 136.6, "TOGETHER WE FIGHT", 15, b, 138, GROT, "800"))


@plate("Crusade for Children", lambda k: k.lin([(0, "#cfd0d6"), (.35, "#eeeef1"), (.7, "#ffffff"), (1, "#e4e6ea")]), "#164072", decal=True, sx=(99, 284))
def crusade(k):
    k.add(panel(k, path("M0 86 C60 122 160 130 300 132 L300 150 L0 150 Z", k.lin([(0, "#2f8fd8"), (.5, "#3fb0e8"), (1, "#2f7fc0")], 0, 0, 1, 0)) + path("M0 94 C60 126 160 134 300 134 L300 150 L0 150 Z", "#163d70")))
    k.add(circle(48.6, 77, 42.4, WHITE))
    head = k.lin([(0, "#0a6fc0"), (.5, "#0a57a4"), (1, "#122a56")], .1, 0, .9, .9)
    k.add(blob("33,66! 32,61 35,56 42,53.4 51,53 60,54 66.6,57 69,62 69.6,70 67,79 60,87 58.6,92 60.6,98! 54,101 45,109! 41.6,103 38,101! 41,98 41,92.4! 34,92.4 31.6,89 32.4,86.4! 31,85 32,83! 31.4,80.6 33.4,79! 30.6,76.6 33.4,71", head), pen("65,57 68,58.6 69.4,56", "#0a57a4", .8))
    k.add(arc_text("WHAS CRUSADE", 34, 0, 11, "#17509a", span=140, family="Optima," + SANS, weight="800", cx=48.6, cy=77), arc_text("FOR CHILDREN", 31, 180, 10.4, "#17509a", span=138, family="Optima," + SANS, weight="800", inside=True, cx=48.6, cy=77))
    k.over(lab(150, 141, "WHASCRUSADE.ORG", 12, WHITE, 117, SANS, "600"))


def handprint(c, heart_c=None):
    """A child's painted hand, palm at the origin, fingers up; about 22 x 28."""
    o = blob("-6,-2 -3,-5 0,-4.4 4,-5 7,-2 7.4,4 4,9 -2,9.6 -6,6", c) + "".join(g(rect(-1.4, -11, 2.8, 4.4, c, 1.4) + rect(-1.5, -6.2, 3, 5.4, c, 1.5), x, y, 1, rotate=r) for x, y, r in ((-5.4, -4.6, -24), (-1.6, -6, -6), (2.4, -6, 8), (6, -4, 26)))
    o += g(rect(-1.6, -9.6, 3.2, 9, c, 1.6), 7, 4, 1, rotate=62)
    if heart_c:
        o += path("M0 5.6 C-5 1.6 -3.6 -2 0 .2 C3.6 -2 5 1.6 0 5.6 Z", heart_c)
    return o


@plate("Curing Childhood Cancer", lambda k: k.lin([(0, "#fffdf6"), (.45, "#fff0cc"), (1, "#fdd27a")]), "#0f63ae", decal=True, sx=(97, 284))
def childhood_cancer(k):
    y = "#f9bf46"
    k.add(circle(35, 67.4, 7.4, "none", stroke=y, sw=1.8), *(line(a, b, c, d, y, 1.8, cap="round") for a, b, c, d in ((29.6, 60, 19, 49), (37, 58.6, 39, 43), (42.6, 63, 56, 56), (43, 69.6, 60, 73), (39.6, 74, 47, 82), (33, 75, 29, 86), (28, 71, 13, 82), (27.4, 66, 10, 64))))
    k.add(ky_shape(12.6, 68, 75, "#0f63ae"))
    k.add(g(handprint(y, "#0f63ae"), 50, 97, 1.02, rotate=-16), g(handprint(y, "#0f63ae"), 75.4, 82, 1.06, rotate=6))
    k.over(lab(151, 134.6, "Curing Childhood Cancer", 17, INK, 151, HAND, "500"))


@plate("Delta Sigma Theta", "#ab1f2b", WHITE, sx=(82, 284))
def delta_sigma_theta(k):
    r = "#ab1f2b"
    k.add(rect(9.6, 27, 60, 94, WHITE), g(gk.delta_crest(r), 39.6, 70, .84), lab(39.6, 117, "ΔΣΘ", 17, r, 36, OLDSERIF, "700"))
    k.over(lab(150, 125, "Delta Sigma Theta Sorority, Inc.", 11, WHITE, 150, CHANCERY, "500"), lab(150, 136.4, "Sisterhood, Scholarship, Service", 7.6, WHITE, 113, CHANCERY, "500"))


@plate("Down Syndrome Kentucky", head="#1b2f86", ink="#1b2f86", sx=(63, 200), sy=48, sh=50)
def down_syndrome(k):
    b, y = "#1764ab", "#fdd013"
    for i in range(3):
        k.add(path(f"M42 {12.6 + i * 23.4} L61 {29 + i * 23.4} L61 {38 + i * 23.4} L42 {23 + i * 23.4} L23 {38 + i * 23.4} L23 {29 + i * 23.4} Z", "#fdeeb0"))
    k.add(path("M233 46 L233 37 C233 23.6 256 23.6 256 37 L256 67.6 L228 67.6 C211 67.6 211 46 228 46 Z", b), path("M258 46 L267 46 C280 46 280 67.6 267 67.6 L258 67.6 Z", y), path("M234 69.6 L256 69.6 C256 73 256 76 254.6 78.6 C250 88 240 88 235.6 78.6 C234 76 234 73 234 69.6 Z", y))
    k.add(path("M267 40 C254 31 256 18 263 20 C265 20.6 266.6 22 267 24 C267.4 22 269 20.6 271 20 C279 18 280 31 267 40 Z", "#1fb2e6"), text(267, 31.6, "21", 8.4, WHITE, "800", SANS))
    k.add(lab(242, 99.6, "DOWN SYNDROME", 8.6, b, 76, FUT, "800"), lab(240, 109, "AWARENESS", 6.6, b, 46, FUT, "500"))
    k.add(panel(k, path("M0 118.6 L249 118.6 L249 137 L0 137 Z M279 118.6 L300 118.6 L300 137 L279 137 Z", b)))
    k.over(lab(151, 131.6, "downsyndromeky.org", 12.4, WHITE, 121, FUT, "700"))
