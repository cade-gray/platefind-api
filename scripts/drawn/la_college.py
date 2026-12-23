"""Louisiana's university and college plates (R.S. 47:463, OMV policy 33.00),
drawn against the OMV Special Plates Viewer. Each school's plate is the state's
frame in its colours: script or capitals across the top, often on a band, the
serial in heavy dies, an emblem at the left and the school's name below. School
marks are generic animals, block letters and seals in the right colours, never
traced."""

import math

import emblems as em
import insignia as ins
import mascots as m
import varsity as v
from kit import CONDENSED, OLDSERIF, SANS, SERIF, W, circle, g, line, path, poly, rect
from la import boot, caps, code, fleur, la, num, rim, script, slots
from lettering import lab

SLABF = "Rockwell,'Bookman Old Style',Georgia,serif"
BLK = "#1a1b1e"
PALE = "#f3f4f8"


def bands(k, face, top=None, low=None, inset=4, rx=9):
    """The plate's ground with a colour band across the top (down to y) and one
    along the bottom (from y), inside its rounded corners."""
    k.face = face
    cid = k.id("in")
    k.defs.append(f'<clipPath id="{cid}"><rect x="{inset}" y="{inset}" width="{W - 2 * inset}" height="{150 - 2 * inset}" rx="{rx}"/></clipPath>')
    out = ""
    if top:
        out += rect(0, 0, W, top[0], top[1])
        for i, (c, y, h) in enumerate(top[2:]):
            out += rect(0, y, W, h, c)
    if low:
        out += rect(0, low[0], W, 150 - low[0], low[1])
        for i, (c, y, h) in enumerate(low[2:]):
            out += rect(0, y, W, h, c)
    k.add(f'<g clip-path="url(#{cid})">{out}</g>')


def college(design, face=PALE, top=None, low=None, edge="#8f939c", digits=BLK, n=5, x0=96, x1=278, y=44, h=64, light=None, hole="#a9adb8", hf="#fdfdfe",
            low_holes=True, serial=True):
    def deco(fn):
        @la(design)
        def plate(k):
            bands(k, face, top, low)
            if edge:
                rim(k, edge, 1.6)
            slots(k, hf, hole, bottom=low_holes)
            fn(k)
            if serial:
                num(k, n, x0, x1, y, h, digits, light=light)
        return plate
    return deco


def ring_words(cx, cy, r, top, low, ink, size=17, st=170, sl=90, family=OLDSERIF, weight="700", rr=.78):
    """Words round a seal's ring, over the top and along the foot."""
    out = ins.arc_text(top, r * rr, 0, size * r / 100, ink, span=st, family=family, weight=weight, cx=cx, cy=cy)
    return out + (ins.arc_text(low, r * rr, 180, size * r / 100, ink, span=sl, family=family, weight=weight, inside=True, cx=cx, cy=cy) if low else "")


def balance(c, s=1, sw=2):
    """A pair of scales, 44 wide and 46 tall round the origin."""
    out = path("M0 -20 L0 18 M-18 -15 C-10 -18 10 -18 18 -15", "none", stroke=c, sw=sw, cap="round") + circle(0, -21, 2.4, c)
    out += path("M-9 21 C-8 16 -3 15 0 15 C3 15 8 16 9 21 Z", c)
    for x in (-18, 18):
        out += path(f"M{x} -15 L{x - 7} 6 M{x} -15 L{x + 7} 6", "none", stroke=c, sw=sw * .45) + path(f"M{x - 8.6} 6 L{x + 8.6} 6 C{x + 6} 12 {x - 6} 12 {x - 8.6} 6 Z", c)
    return g(out, s=s)


# ------------------------------------------------------------ two-year schools

@college("Baton Rouge Community", face="#eef0f4", top=(35, "#b4212c"), n=4, x0=133, x1=281, edge=BLK)
def brcc(k):
    script(k, "#f1f2f5", y=30)
    k.add(g(m.roaring_bear(), 14, 47, .9))
    k.over(rect(23, 90, 68, 24, BLK, 3), rect(24.6, 91.6, 64.8, 20.8, "#b4212c", 2.4), v.word("BRCC", 28, 94, 58, 16, "#f4f4f6", BLK, ew=1, foot=False),
           path("M101 70 L111 70 L108.4 82 L103.6 82 Z", "#b4212c"),
           line(12, 121.4, 130, 121.4, "#b4212c", 1.5), line(170, 121.4, 288, 121.4, "#b4212c", 1.5), lab(150, 123.6, "EST. 1998", 6, BLK, 32, SANS, "900"),
           lab(149, 138, "BATON ROUGE COMMUNITY COLLEGE", 11.4, BLK, 164, SANS, "900"))


@college("Bossier Parish Community", digits="#9a2830", x0=98, x1=281, edge="#b46068")
def bpcc(k):
    c = "#9a2a33"
    caps(k, c, 144, 27, 21, 126)
    k.add(rect(25.6, 41, 53, 56, c))
    for i, t in enumerate(("bp", "cc")):
        k.add(lab(52, 65 + i * 23.4, t, 33, "#f8f2f3", 43, "'Avenir Next','Century Gothic',Futura,sans-serif", "700"))
    k.over(line(27, 112.6, 276, 112.6, c, 1.4), line(27, 131, 276, 131, c, 1.4), lab(151, 127.4, "Bossier Parish Community College", 15, c, 247, OLDSERIF, "700"))


@college("Centenary", face="#f1f0e4", digits="#6e2c28", x0=94, x1=278, edge="#7a3a34")
def centenary(k):
    c, d = "#6c2a26", "#1f3430"
    caps(k, c, 151, 27, 22, 144)
    k.add(rect(12, 18, 54, 86, "none", stroke=d, sw=1.6), rect(12.8, 85.6, 52.6, 18, c), lab(39, 98.6, "1 8 2 5", 12, "#efe6da", 40, OLDSERIF, "400"))
    k.add(rect(37.6, 22, 2.6, 8, c), path("M28 44 C28 32 34 27 39 27 C44 27 50 32 50 44 Z", c), path("M23 51 C26 44 52 44 55 51 L55 53 L23 53 Z", c, stroke="#f1f0e4", sw=.7),
          rect(26, 54, 26, 17, c), "".join(path(f"M{x} 71 L{x} 60 C{x} 56.6 {x + 5} 56.6 {x + 5} 60 L{x + 5} 71 Z", d) for x in (28, 36.5, 45)),
          "".join(rect(x, 53.6, 1.8, 18, "#f1f0e4") for x in (25, 34, 42.4, 51.4)), rect(22, 71.6, 34, 3.4, c), rect(17.6, 76.4, 43, 2.6, c), rect(14.6, 80.4, 49, 4, c))
    k.over(line(26, 109, 262, 109, d, 1.2), line(26, 128, 262, 128, d, 1.2), lab(90, 125, "CENTENARY", 19, c, 116, OLDSERIF, "400"), lab(219, 125, "COLLEGE", 19, c, 86, OLDSERIF, "400"))


@college("Delgado Community", digits="#16402e", n=4, x0=115, x1=259, edge="#24483a", low_holes=False)
def delgado(k):
    c = "#1b4632"
    script(k, c, 146, 30, .94, 2.6)
    k.add(circle(49, 72, 38.6, "#efb41c", stroke=BLK, sw=1.6))
    k.add(g(em.dolphin("#7d858c", "#2f363c", "#eef0f2"), 48, 73, -.98, sy=.98))
    k.add(path("M14 118 C10 112 16 110 20 113 C18 104 26 104 28 111 C30 102 36 106 38 111 C42 104 46 108 50 112 C54 104 60 104 62 111 C66 102 76 100 88 95 C82 102 76 108 74 113 C80 111 86 113 82 118 "
                "C74 122 66 119 60 123 C52 128 44 122 38 124 C30 126 20 124 14 118 Z", "#1a5a3c", stroke="#0f3a26", sw=1))
    k.over(lab(144, 127, "Delgado", 27, c, 86, OLDSERIF, "400"), rect(193, 116, 92, 1.8, c), rect(193, 118.4, 92, 3.4, "#e3b62e"),
           lab(115, 134, "COMMUNITY", 6, c, 37, SANS, "500"), lab(166, 134, "COLLEGE", 6, c, 28, SANS, "500"))


@college("Fletcher Community College", face="#0f4076", digits="#8b9099", x0=77, x1=257, light="#0a2c54", edge="#8fa6c4", hf="#17181c", hole="#5a6a80")
def fletcher(k):
    script(k, "#eab72c", 154, 35, .98, 3)
    c = "#a7adb8"
    k.add(path("M18 55 C28 52 38 54 44 62 L48 74 C42 66 30 62 18 60 Z M44 55 L67 53 C58 60 53 72 50 86 L46 76 C44 68 46 60 50 56 Z M54 74 C58 66 64 62 70 61 C62 68 58 78 56 90 L52 94 Z M53 98 L57 92 L59 108 Z", c))
    k.over(lab(156, 126, "FLETCHER TECHNICAL", 12.4, "#9aa2b0", 143, SANS, "700"), lab(156, 137.6, "COMMUNITY COLLEGE", 12.4, "#9aa2b0", 143, SANS, "700"))


@college("Northshore Technical Community", face="#d7dae2", top=(36, "#1c2270"), digits="#1c2468", n=4, x0=96, x1=243, edge=BLK)
def northshore(k):
    n, gr = "#1c2468", "#2e8a5a"
    k.over(lab(148, 29, "Louisiana", 27, "#3a9a66", 132, "'Segoe Print','Marker Felt','Bradley Hand',cursive", "400", style="italic"))

    def surf(x, y, s):
        return g(path("M0 18 C-2 6 8 -4 24 -4 C18 0 14 6 16 12 C18 17 24 18 28 17 C22 24 6 26 0 18 Z", gr) + path("M6 20 C0 12 6 4 16 4 C10 8 8 14 14 20 C12 22 8 22 6 20 Z", n), x, y, s)
    k.over(lab(30, 75, "N", 31, n, 21, OLDSERIF, "700"), surf(43, 56, .8), lab(41, 87, "NORTHSHORE", 10.6, n, 70, OLDSERIF, "700"),
           lab(41, 93, "TECHNICAL COMMUNITY COLLEGE", 4.4, n, 70, SANS, "600"), line(6, 95.6, 76, 95.6, gr, .8), lab(41, 101.4, "Building Futures", 4.8, n, 36, SANS, "600"))
    k.add(g(m.alligator("#2f8a57", "#1b5a38"), 76, 105, -.66, sy=.66))
    k.over(surf(269, 14, .84))
    for i, ch in enumerate("GATORS"):
        k.over(lab(289, 45 + i * 13.4, ch, 11.6, n, None, SANS, "800"))
    k.over(lab(150, 134, "NorthshoreCollege.edu", 16.4, "#1f7a4a", 152, OLDSERIF, "700"))


@college("Our Lady of The Lake", face="#e4e7ec", digits="#1d3570", x0=97, x1=279, edge="#1d3570")
def olol(k):
    c, r = "#20386f", "#6a4038"
    caps(k, BLK, 149, 28, 19.6, 128, OLDSERIF, "700")
    k.add(path(f"M{em.pt(46, 73, 26, 12)} A26 26 0 0 1 {em.pt(46, 73, 26, 62)} M{em.pt(46, 73, 26, 108)} A26 26 0 0 1 {em.pt(46, 73, 26, 158)}", "none", stroke=r, sw=2),
          path(f"M{em.pt(46, 73, 26, 202)} A26 26 0 0 1 {em.pt(46, 73, 26, 252)} M{em.pt(46, 73, 26, 298)} A26 26 0 0 1 {em.pt(46, 73, 26, 348)}", "none", stroke=r, sw=2))
    k.add(path("M42 45 L49 44.6 L49.4 57 L42.6 57.6 Z M16.6 62 L75.6 60.4 L75 74 L52.6 73.6 L55.4 107 L38 107.4 L40.8 73.8 L17 75 Z", c))
    k.over(lab(154, 130.6, "OUR LADY OF THE LAKE COLLEGE", 14.6, c, 264, "'Gill Sans','Trebuchet MS',Arial,sans-serif", "600"))


@college("River Parish Community", digits="#2c2d30", x0=93, x1=277, edge="#8f9ab0")
def river_parishes(k):
    c = "#33343a"
    caps(k, c, 147, 32, 20, 146, OLDSERIF, "700")
    k.add(lab(52, 62, "RPCC", 26, "#eadfd2", 60, OLDSERIF, "400"), rect(16, 61, 70, 42, c))
    k.add(path("M16 61 C24 66 34 62 42 66 C54 72 66 74 86 62 L86 58 C74 66 66 58 56 60 C46 62 40 57 30 60 C24 62 20 61 16 58 Z", PALE), path("M16 64.6 C30 70 44 66 54 71 C64 75 78 72 86 65", "none", stroke="#eadfd2", sw=2.4))
    for i, t in enumerate(("RIVER", "PARISHES", "COMMUNITY", "COLLEGE")):
        k.add(lab(18, 80.6 + i * 6.8, t, 6.6, "#f0f0f2", (29, 48, 64, 45)[i], "'Helvetica Neue',Arial,sans-serif", "500", "start"))
    k.over(lab(148, 129, "RIVER PARISHES COMMUNITY COLLEGE", 15.4, c, 258, CONDENSED, "700"))


# ---------------------------------------------------------------- universities

@college("Dillard University", digits="#26272a", x0=99, x1=277, edge="#3a3b40")
def dillard(k):
    c = "#3f4146"
    caps(k, "#2b2c31", 146, 26, 21, 141, "Optima,'Gill Sans',Candara,sans-serif", "800")
    pts = [(48 + (29.6 + .9 * (i % 2)) * math.cos(math.radians(i * 7.5)), 67 + (29.6 + .9 * (i % 2)) * math.sin(math.radians(i * 7.5))) for i in range(48)]
    k.add(poly([(round(a, 1), round(b, 1)) for a, b in pts], c), circle(48, 67, 28, PALE), circle(48, 67, 19, "none", stroke=c, sw=1))
    k.add(ring_words(48, 67, 30, "DILLARD UNIVERSITY", "LOUISIANA", c, 21, 210, 96, rr=.725), g(balance(c, .48, 2.6), 48, 65),
          path("M36 71 C40 80 56 80 60 71 L62 74 C57 84 39 84 34 74 Z M48 84 L45 79 L51 79 Z", c), lab(48, 103.6, "1869", 5.6, c, 14, OLDSERIF))
    k.over(lab(148, 128.6, "DILLARD UNIVERSITY", 23, "#3a3b40", 258, OLDSERIF, "700"))


@college("Grambling State", face="#25282a", top=(35, "#e9b52e"), digits="#f6f6f8", n=4, x0=112, x1=257, light="#0c0d0e", edge="#e9b52e", hf="#8a8c90", hole="#55585c")
def grambling(k):
    y = "#eab52e"
    script(k, BLK, 146, 30, .98, 3)
    k.add(em.ellipse(57, 75, 38, 26, "none", stroke=y, sw=2.6), em.ellipse(57, 75, 29, 17.6, y), em.ellipse(58, 75, 16.6, 7.8, "#25282a"))
    k.add(rect(66, 66, 22, 7.4, "#25282a"), rect(60, 73.4, 27, 6.6, y), path("M68 73.4 L86.6 73.4 C86 80 84 84 78 88 L69 80 Z", y))
    k.over(line(34, 112.6, 266, 112.6, "#caa14a", 1), line(34, 130, 266, 130, "#caa14a", 1), lab(150, 125.4, "GRAMBLING  STATE   UNIVERSITY", 11, "#f0f0f2", 228, OLDSERIF, "700"))


@college("Louisiana Christian University", face="#e6e8f2", digits="#2047a6", x0=96, x1=275, edge="#2a52b0", y=46, h=61)
def lcu(k):
    b, r = "#2a52b0", "#b8303a"
    for t, x, y, sz, w_ in (("LOUISIANA", 177, 30, 15, 95), ("CHRISTIAN UNIVERSITY", 121, 121, 15, 207)):
        k.over(lab(x, y, t, sz, r, w_, SANS, "900", style="italic", stroke=r, sw=3), lab(x, y, t, sz, b, w_, SANS, "900", style="italic", stroke=b, sw=2),
               lab(x, y, t, sz, "#f4f5fa", w_, SANS, "900", style="italic"))
    k.add(v.word("LCU", 14, 24, 74, 31, "#f4f5fa", b, s=9, ew=2, foot=False, edge2=r, ew2=1.4, skew=10, lift=(0, 6, 12)))
    k.add(g(v.cat_profile(b, "#c9d4ec", "#f4f5fa"), 45, 86, .47))
    k.add(path("M22 78 C26 90 26 100 33 109 C23 105 19 92 22 78 Z", r))


@college("Louisiana Tech University", face="#e9ecf0", low=(118, "#1d2fa6"), digits="#1b2ba0", x0=96, x1=279, edge="#1f2a4a")
def la_tech(k):
    b, r = "#1d2fa6", "#b81d28"
    k.over(lab(148, 21.6, "LOUISIANA", 18, b, 116, SLABF, "900"), lab(147, 35.6, "TECH UNIVERSITY", 17, r, 191, SLABF, "900"))
    k.add(boot(21, 52, 1.62, b, b, .8))
    k.add(v.word("T", 16.6, 44, 56, 50, r, "#f4f5f8", s=13, ew=2.4))
    k.over(lab(150, 138.6, "BULLDOGS", 17.6, "#f4f5f8", 104, SLABF, "900"))


@college("Loyola University", top=(31, "#a2303a", ("#e6cf7a", 35.6, 1.8)), low=(120.6, "#a2303a", ("#e6cf7a", 116, 1.8)), digits="#bd323e", x0=95, x1=279, edge="#c88a90")
def loyola(k):
    c = "#a2383f"
    k.over(lab(151, 27, "LOUISIANA", 21, "#f8f4f4", 134, OLDSERIF, "700"))
    k.add(path("M12 80 L12 70 L16 68 L16 48 L17 44 L18 48 L20 47 L22 41 L24 47 L26 48 L26 60 L30 60 L30 57 L33 57 L33 60 L36 60 L36 51 L38 51 L38 48.6 L40.6 48.6 L40.6 51 L42 51 L42 48.6 L45 48.6 L45 51 L47 51 "
               "L47 58 L50 58 L50 54 L53 54 L53 51 L56 51 L56 54 L59 54 L59 58 L62 60 L62 68 L65 64 L68 70 L68 80 Z", c))
    k.add("".join(path(f"M{x} {y + h} L{x} {y + 2} C{x} {y} {x + w_} {y} {x + w_} {y + 2} L{x + w_} {y + h} Z", PALE) for x, y, w_, h in
                  ((19.4, 52, 3, 10), (19.4, 66, 3, 14), (38, 55, 2.2, 9), (42.6, 55, 2.2, 9), (39, 69, 4.6, 11), (30, 66, 2, 7), (52, 60, 2.2, 8), (56, 60, 2.2, 8), (52, 72, 5, 8), (64, 72, 2, 8), (14, 73, 2, 7))))
    k.add(lab(39, 93, "LOYOLA", 13, c, 55, OLDSERIF, "400"), lab(39, 101.4, "UNIVERSITY", 9, c, 55, OLDSERIF, "400"), lab(39, 109, "NEW ORLEANS", 8, c, 55, OLDSERIF, "400"))
    k.over(v.word("GO WOLF PACK!".replace("!", ""), 75, 125, 140, 12.6, "#a2303a", "#f0cf5a", s=2.5, ew=1), rect(219, 125, 3, 8.6, "#f0cf5a"), rect(219, 135, 3, 2.6, "#f0cf5a"))


@college("LSU", digits="#77408c", x0=94, x1=275, edge="#8a5a9c", hf="#4a4a50")
def lsu(k):
    p, y = "#5d2f7c", "#f0b429"
    script(k, y, 147, 32, .8, 3)
    k.add(circle(46, 76, 29.6, p), g(v.tiger_face(y, p, "#ffffff", "#fdf0b8"), 46, 76, .5))
    k.over(v.word("LSU", 113, 112, 78, 23, p, s=6.6, foot=False))


@college("LSU - Alexandria", top=(32, "#6f4488"), low=(120, "#6f4488", ("#f0b93a", 128, 5.4)), digits="#7a4a92", x0=96, x1=277, edge="#5a3470", hf="#55555c")
def lsua(k):
    p = "#6f4488"
    script(k, "#f0b93a", 147, 30, .72, 3)
    k.add(g(m.hound("#ffffff", p), 21, 40, .74), lab(43, 104, "LSUA", 15.4, p, 54, "'Arial Black',Impact,sans-serif", "900", style="italic"),
          lab(43, 112, "GENERALS", 7.6, p, 50, "'Arial Black',Impact,sans-serif", "900", style="italic"))
    k.over(rect(91, 125, 122, 11, p), lab(152, 134.6, "LSU OF ALEXANDRIA", 11, "#f0b93a", 112, SANS, "800"), lab(148, 142.6, "www.lsua.edu", 7, "#f4f0f8", 62, SANS, "500"))


@college("LSU - Eunice", face="#dfe2e6", top=(34, "#584a68"), low=(127, "#584a68"), digits="#2c2d32", x0=96, x1=287, edge="#3a3a42", hf="#8a8c94")
def lsue(k):
    d, y = "#33363c", "#c9992e"
    k.over(lab(151, 28, "LOUISIANA", 20, "#e6e4ec", 132, OLDSERIF, "700"))
    k.add(circle(47, 79, 36, "none", stroke=y, sw=1.3), circle(47, 79, 24.6, "none", stroke=d, sw=1), ring_words(47, 79, 36, "LOUISIANA STATE UNIVERSITY", "EUNICE", d, 20, 226, 74, rr=.75))
    k.add(path("M30 90 L62 90 L62 93 L30 93 Z M46 88 L50 84 L56 84 L60 88 Z", "#f4f4f6", stroke=d, sw=.7), "".join(rect(x, 88.4, 1.2, 3.6, d) for x in (48, 51, 54, 57)))
    k.add(g(m.jaguar_crouch("#d9a53a", d, "#f4ecd8"), 30, 64, .37), rect(27, 42, 4.4, 50, "#e9ebee", stroke=d, sw=.9), path("M29.6 43 L29.6 91", "none", stroke=d, sw=.5),
          path("M24 98 C34 92 56 92 70 96", "none", stroke=d, sw=.9))
    k.over(lab(157, 124.6, "LSU at EUNICE", 18, "#5a4a6c", 158, OLDSERIF, "700"), lab(154, 139, "Where futures begin!", 12, "#e2b23a", 102, "'Marker Felt','Bradley Hand','Segoe Print',cursive", "400", style="italic"))


@college("LSU - Shreveport", top=(35, "#6f4488"), low=(118, "#f0bb3c"), digits="#7a4a92", x0=96, x1=279, edge="#8a6a9a")
def lsus(k):
    p, y = "#6a4286", "#f0b838"
    script(k, y, 149, 31, .82, 3.2)
    k.add(g(m.anchor(p, PALE), 44, 77, .88))
    s = "M60 56 L60 51 L38 51 C28 51 28 62 36 66 L54 77 C62 82 60 90 52 90 L34 90 L34 84"
    k.add(path(s, "none", stroke=p, sw=8.6, join="round"), path(s, "none", stroke=y, sw=5.4, join="round"), rect(41.4, 60, 5.2, 9, p))
    k.over(lab(150, 135.4, "LSU SHREVEPORT", 15.4, p, 143, SLABF, "900"))


@college("LSU School of Dentistry", face="#d9d9de", top=(39, "#5d2c74"), low=(120, "#5d2c74"), digits="#5a2a6e", x0=96, x1=277, edge="#7a7a84", hf="#26262a")
def lsu_dentistry(k):
    y, d = "#e6b422", "#3f4046"
    k.over(lab(154, 32, "LOUISIANA", 25, y, 143, SANS, "800"))
    k.add(circle(47, 77, 29.4, y, stroke="#8a6a1c", sw=1), circle(47, 77, 20.6, "#cfcfd4", stroke="#6a5210", sw=1),
          ring_words(47, 77, 29.4, "LOUISIANA STATE UNIVERSITY", "SCHOOL OF DENTISTRY", "#5a3f08", 18, 216, 118, rr=.78, family=SANS))
    wing = path("M1 -13 C6 -17 12 -16 15 -11 L14 -7 L12 -8 L12 -3 L9.6 -5 L9 1 L6.6 -2 L5 3 L1 -4 Z", "#f4f4f6", stroke=d, sw=.7)
    k.add(g(wing + g(wing, s=-1, sy=1) + line(0, -15, 0, 17, d, 1.6) + circle(0, -16, 1.8, "#c9a02c", stroke=d, sw=.5) +
            path("M0 14 C-7 10 -6 5 0 3 C5 1 5 -3 0 -5 M0 14 C7 10 6 5 0 3 C-5 1 -5 -3 0 -5", "none", stroke=d, sw=1.2), 47, 77, 1.05))
    k.over(lab(151, 138, "LSU School of Dentistry", 17.6, y, 152, CONDENSED, "700"))


@college("McNeese State University", top=(40, "#2f4a86"), digits="#33507e", x0=98, x1=275, edge="#33507e")
def mcneese(k):
    b, y = "#2f4a86", "#eebc34"
    script(k, y, 148, 34, .87, 3.4)
    k.add(g(m.bronc_rider(b), 22, 46, .74), v.word("M", 27, 73, 28, 20, y, PALE, s=5.8, ew=1.4))
    k.over(lab(150, 133, "McNEESE", 17, b, 116, SERIF, "900"))
    for x0, x1 in ((5, 76), (222, 295)):
        k.over(rect(x0, 122.6, x1 - x0, 1.6, b), rect(x0, 125.4, x1 - x0, 2.6, "#8a7a3a"), rect(x0, 129.4, x1 - x0, 1.4, b))


@college("Mississippi State University", face="#dee2e6", digits=BLK, n=4, x0=143, x1=288, edge="#4a4a50")
def msu(k):
    c = "#5c1f26"
    k.over(lab(158, 28, "LOUISIANA", 20, "#6a1f26", 154, SLABF, "900"))
    k.add(v.word("M", 21, 49, 63, 47, c, s=14.4), v.banner(52, 71, 74, 19, "STATE", "#f2f3f6", c, c, 16.4))
    code(k, "UNV", 111, 13.6, 39, 106, BLK, "800", 5)
    k.over(lab(163, 135, "MISSISSIPPI STATE UNIVERSITY", 17, "#6a2a2e", 170, "Copperplate,'Arial Narrow',Arial,sans-serif", "600"))


@college("Nicholls State", face="#121315", top=(36, "#a51d29"), digits="#f6f6f8", n=4, x0=134, x1=278, light="#000000", edge="#b9343f", hf="#6a6c72", hole="#44464c")
def nicholls(k):
    r, gy = "#b81d2a", "#b4b8be"
    script(k, "#d9dbe0", 151, 32, .87, 3)
    k.add(line(19, 73, 117, 73, gy, 4), line(19, 73, 117, 73, "#3a3c42", 1), path("M112 69.6 L121 73 L112 76.4 Z", gy), path("M20 73 C20 62 28 60 33 64 M20 73 C20 84 28 86 33 82", "none", stroke=gy, sw=2.4, cap="round"), circle(18, 73, 3.4, gy, stroke="#3a3c42", sw=.8), rect(31, 60.6, 3.4, 24.8, gy, 1.6, stroke="#3a3c42", sw=.8))
    k.add(v.word("N", 40, 51, 51, 45, r, "#17181b", s=11.6, ew=2.2, edge2=gy, ew2=1.5))
    k.over(line(36, 109.4, 268, 109.4, r, 1.6), line(36, 129, 268, 129, r, 1.6), lab(152, 124, "NICHOLLS STATE  UNIVERSITY", 12.4, "#eef0f3", 228, SANS, "600"))


@college("Northwestern State University", digits="#7c4a92", n=4, x0=134, x1=272, edge="#8a6a9a", hf="#55555c", low_holes=True)
def northwestern(k):
    p, r = "#7a4a90", "#e03a44"
    cid = k.id("in")
    k.add(f'<g clip-path="url(#{cid})">' + path("M0 0 L300 0 L300 30 C230 36 150 40 100 56 C60 68 24 72 0 76 Z", p) + path("M300 31 C230 37 150 41 100 57 L74 65", "none", stroke="#a9a9b2", sw=2) + "</g>")
    script(k, "#f7f5fa", 151, 32, .72, 2.8)
    k.add(boot(25, 42, 1.82, PALE, "#5a2f74", 1.5))
    k.add(path("M34 96 C26 84 32 74 36 70 C36 60 42 54 44 48 C46 54 50 56 52 48 C54 54 60 54 60 47 C64 54 68 62 68 74 L68 98 Z", r),
          path("M14 74 C18 66 24 66 28 60 C30 66 34 68 38 70 L38 84 C28 86 16 88 10 86 C16 82 12 78 14 74 Z", r), path("M12 78 L36 76 M14 84 L36 80", "none", stroke="#5a2f74", sw=1.4))
    k.add(v.word("N", 37, 63, 31, 34, p, PALE, s=8.4, ew=1.8))
    k.over(rect(74, 126, 9, 7.6, p), "".join(rect(x, 127, .9, 5.6, PALE) for x in (76, 78, 80.4)), line(86, 125, 86, 135, p, .8), lab(156, 133, "NORTHWESTERN STATE", 12, p, 133, OLDSERIF, "700"))


@college("Southeastern", face="#0d4c36", digits="#f6f6f8", x0=79, x1=281, light="#06281c", edge="#17302a")
def southeastern(k):
    y = "#e2bb20"
    cid = k.id("in")
    k.add(f'<g clip-path="url(#{cid})">' + rect(0, 0, 29, 150, y) + "</g>", g(m.lion_face("#0d4c36", y), 38, 74, .7))
    k.over(lab(137, 27, "LOUISIANA", 21.6, y, 164, SLABF, "900"), lab(139, 138, "SOUTHEASTERN", 17.4, y, 166, SLABF, "900"))


@college("Southern - Baton Rouge", face="#f4f5f9", top=(28, "#232a5e", ("#d2b25a", 28, 1.4)), low=(127, "#232a5e", ("#d2b25a", 124.6, 1.6)), digits="#252c62", x0=97, x1=283, edge="#232a5e", y=41, h=62)
def southern_br(k):
    n, y = "#242b62", "#c99a45"
    k.over(lab(150, 22, "LOUISIANA", 19, "#eef0f6", 129, OLDSERIF, "700"))
    k.add(v.word("SU", 14, 72, 64, 33, "#f8f8fb", n, s=8.4, ew=1.6, foot=False, edge2=y, ew2=1.4, skew=12), g(m.jaguar_crouch(y, n), 8, 40, .8))
    k.over(lab(150, 121, "SOUTHERN UNIVERSITY AND A&M COLLEGE", 9.6, n, 232, OLDSERIF, "700"), lab(150, 141, "GO JAGUARS", 14, "#eef0f6", 119, OLDSERIF, "700"))


@college("Southern - New Orleans", digits="#2a2622", x0=97, x1=274, edge="#4a4a4c")
def suno(k):
    c = "#2c2722"
    caps(k, c, 147, 28, 22.6, 141, "Optima,'Gill Sans',Candara,sans-serif", "800")
    k.add(g(m.knight_charging("#cf9038", "#5a3410"), 10, 37, .8))
    k.over(rect(6, 109.6, 285, 1.6, "#cf9a4a"), rect(6, 128.4, 285, 1.6, "#cf9a4a"), lab(149, 124.4, "SOUTHERN  UNIVERSITY AT NEW ORLEANS", 12.6, c, 280, "Optima,'Gill Sans',Candara,sans-serif", "800"))


@college("Southern - Shreveport", digits="#2a2622", x0=97, x1=279, edge="#4a4a4c")
def susla(k):
    c = "#33302c"
    caps(k, c, 147, 26, 20, 137, OLDSERIF, "700")
    k.add(g(m.jaguar_walk(), 9, 30, .92))
    for y in (112, 127.6):
        k.over(rect(31, y, 240, 1.3, c), rect(31, y + 1.8, 240, 1.4, "#cf9a4a"))
    k.over(lab(151, 124.6, "Southern  University  at  Shreveport", 12, c, 240, OLDSERIF, "700"))


@college("Southern Law Center", face="#e9f1fa", digits="#3f77b8", x0=94, x1=275, edge="#8ab0dc")
def southern_law(k):
    b, y = "#3f77b4", "#e0a24a"
    k.over(lab(147, 31, "SOUTHERN UNIVERSITY LAW CENTER", 14, b, 251, OLDSERIF, "400"), lab(145, 136, "LOUISIANA", 23, b, 149, OLDSERIF, "700"))
    k.add(em.laurel(43, 72, 29, y, "#c98a30", 168, 20, 13, 1.2), em.laurel(43, 72, 29, y, "#c98a30", 192, 340, 13, 1.2), boot(37, 96, .32, y, y, .4), g(balance(b, .74, 2.6), 43, 71))


@college("Southern Miss Alumni", face="#dfe2e7", low=(118, "#141416"), digits="#141416", n=4, x0=144, x1=290, edge="#4a4a50")
def southern_miss(k):
    script(k, BLK, 158, 31, 1, 3)
    k.add(g(m.swept_eagle(), 52, 77, .84))
    code(k, "UAA", 118, 17, 48, 101, BLK, "800", 4)
    k.over(lab(148, 136.6, "SOUTHERN MISS", 18.6, "#e8b12a", 158, "'Arial Black',Impact,sans-serif", "900", style="italic"))


@college("Tulane University", digits="#29302e", n=4, x0=97, x1=243, edge="#8a96a6")
def tulane(k):
    gr, n = "#2f6a44", "#23405c"
    script(k, "#cf3a4a", 151, 32, .92, 2.8)
    k.add(path("M14 86 C6 60 20 38 46 36 C64 35 78 42 80 54 C70 48 58 50 48 52 C34 55 26 62 26 74 C26 84 30 92 36 98 C26 98 18 94 14 86 Z", gr, stroke=n, sw=1.8, join="round"),
          path("M20 80 C16 62 28 46 48 43 C58 42 68 44 74 49 M24 60 C30 52 40 48 52 47 M22 84 C24 90 27 93 30 95", "none", stroke="#e9f2ec", sw=1.5, cap="round"))
    k.add(v.word("T", 20, 55, 62, 57, BLK, "#f6f7f9", s=14, ew=2.2, edge2=n, ew2=1.6, skew=9))
    k.over(lab(152, 130, "TULANE UNIVERSITY", 17.4, "#3f4a42", 200, "'Gill Sans','Helvetica Neue',Arial,sans-serif", "400"), rect(263, 121, 12.6, 6, "#c4161e"))


@college("Univ. of Mississippi Alumni", face="#19244c", digits="#f6f6f8", n=4, x0=131, x1=274, light="#0b1230", edge="#f0f2f6", hf="#f4f5f8")
def ole_miss(k):
    r = "#c22a35"
    k.over(lab(149, 24.6, "LOUISIANA", 17, "#d9dde6", 128, SANS, "800"), lab(147, 134, "HOTTY TODDY", 14, "#d9dde6", 141, SANS, "800"))
    for t, x, y, w_ in (("Ole", 35, 66, 40), ("Miss", 54, 98, 60)):
        for c, sw in (("#f4f5f8", 3.4), (r, 1)):
            k.add(lab(x, y, t, 41, c, w_, "'Brush Script MT','Segoe Script',cursive", "700", stroke=c, sw=sw, rotate=-4))
    code(k, "UMO", 107, 18, 43, 102, "#e4e7ee", "800", 6)


@college("University of Louisiana at Monroe", face="#dfe2e6", top=(38, "#a8203a"), low=(118, "#c69a52"), digits="#a01a32", x0=95, x1=275, edge="#8a2030", hf="#7a5a60")
def ulm(k):
    r, y = "#93202e", "#d3a04e"
    k.over(lab(147, 30, "LOUISIANA", 22, "#f2e9ec", 155, SANS, "600"))
    k.add(lab(21, 85, "U", 31, r, 24, OLDSERIF, "700"), lab(69, 85, "M", 31, r, 25, OLDSERIF, "700"))
    k.add(path("M36 54 L36 90 L31 90 L31 96 L57 96 L60 84 L52 90 L45 90 L45 62 Z", r, stroke=y, sw=1))
    k.add(path("M38 60 L44 65 M38 65 L44 70 M38 70 L44 75 M38 75 L44 80 M38 80 L44 85", "none", stroke=y, sw=1.6), path("M46 74 C54 72 57 79 54 86 C52 82 49 82 46 84 Z", y, stroke=r, sw=1.1), circle(51, 78, .8, r))
    k.over(lab(147, 134.6, "UNIVERSITY OF LOUISIANA MONROE", 12, "#8a1c2a", 160, CONDENSED, "700"))


@college("University of Louisiana at Lafayette", face="#e6e4e4", top=(35, "#b51f22"), low=(117.6, "#b51f22"), digits="#a82a2e", x0=92, x1=271, edge="#d6c8c6")
def ul_lafayette(k):
    k.over(lab(150, 28, "LOUISIANA", 19, "#f4eeee", 126, SANS, "900"))
    k.add(fleur(43, 75, 55, "#b5262b", BLK, 1.6), g(path("M0 -46 C6 -34 11 -26 9 -10 C8 0 3 6 2 13 L0 13 Z M30 -14 C38 -14 42 -8 38 -2 C36 1 33 1 32 -1 C37 -4 36 -10 30 -14 Z M-30 -14 C-24 -16 -18 -8 -16 4 "
                                                         "C-20 -2 -24 -10 -32 -8 Z", "#7a1216"), 43, 75, .55))
    k.over(lab(150, 114.4, "UNIVERSITY OF LOUISIANA AT LAFAYETTE", 7, BLK, 170, SANS, "600"), lab(149, 136.6, "Geaux Cajuns", 18, "#f6f0f0", 141, "Verdana,'Arial Black',Arial,sans-serif", "800"))


@college("University of New Orleans", face="#eff2fb", digits="#3f55c0", x0=97, x1=278, edge="#3f5fc8", hf="#7a7c84")
def uno(k):
    b, r = "#3f55c4", "#c2333f"
    k.over(lab(152, 27, "LOUISIANA", 21.4, r, 143, OLDSERIF, "700"))
    k.add(g(m.privateer(), 48, 72, .68), fleur(23.6, 126, 14.6, r), fleur(280, 125, 14.6, r))
    k.over(lab(152, 131.4, "UNIVERSITY OF NEW ORLEANS", 16, b, 228, OLDSERIF, "700"))


@college("Xavier University", digits="#2b2c30", x0=95, x1=278, edge="#8f939c")
def xavier(k):
    y, d = "#d99a35", "#3a2c18"
    caps(k, "#26272b", 153, 28, 23, 156)
    k.add(circle(49, 63, 36.6, y, stroke=d, sw=1), circle(49, 63, 25, d), ring_words(49, 63, 36.6, "XAVIER UNIVERSITY", "OF LOUISIANA", d, 21, 196, 106, rr=.74),
          lab(17.6, 74, "+", 9, d), lab(80.6, 74, "+", 9, d))
    sh = "M33 47 L65 47 L65 62 C65 74 57 81 49 86 C41 81 33 74 33 62 Z"
    k.add(path(sh, y, stroke="#f0d9a8", sw=.8), path("M33 51 L49 48 M33 55 L49 52 M33 59 L49 56 M33 63 L49 60 M34 67 L49 64 M35 71 L49 68 M37 75 L49 72 M41 79 L49 76", "none", stroke=d, sw=1.5),
          path("M53 72 L55 66 L53 60 L56 56 L55 52 L59 50 L62 53 L60 56 L63 58 L60 61 L62 67 L59 73 L58 68 L56 70 Z", d), path("M43 43.6 L55 43.6 L54 46 L44 46 Z", y))
    for y0 in (112, 131):
        k.over(rect(26, y0, 252, 1.2, "#d9b05a"), rect(26, y0 + 2, 252, .9, "#8a8a90"))
    k.over(lab(152, 128, "XAVIER UNIVERSITY OF LOUISIANA", 14.4, "#26272b", 252, OLDSERIF, "700"))
