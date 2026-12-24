"""Maine's specialty, veteran and recognition plates, drawn against the Bureau of
Motor Vehicles' plate pages (maine.gov/sos/bmv, Dec 2026); references are in
reference-images/maine/. Each design has its own sheet, so each is drawn whole;
the plain frame, the MONTH and YEAR boxes and the number are shared."""

import math

import dies
import insignia as ins
import motifs
import varsity
from ct_orgs import heart_medal
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star, text
from lettering import lab
from newengland import INK, SHAPES, WHITE, clip, firs, loon_swimming, moose, pen, put, ribbon, shape, split, stack

ME = "Maine"
NAVY, RED = "#22286e", "#cc2230"
SLABF = "Rockwell,'Bodoni 72',Georgia,serif"
WIDE = "'Arial Black','Helvetica Neue',Arial,sans-serif"


def me(design):
    return drawn(ME, design)


def frame(k, fill="#f1f2ee", edge=INK, sw=2.6, holes="#d9dbd8"):
    k.face = fill
    k.over(rect(1.6, 1.6, 296.8, 146.8, "none", rx=9, stroke=edge, sw=sw))
    if holes:
        k.over("".join(circle(x, y, 3.2, holes, stroke="#9a9c9a", sw=.5) for x in (62, 236) for y in (14, 136)))


def name(k, fill, x=150, w=104, y=32, size=28, family=SLABF, weight="700", **kw):
    k.over(lab(x, y, "MAINE", size, fill, w, family, weight, **kw))


def boxes(k, fill="none", ink=INK, edge=None, at=((251, 9), (251, 121)), w=36, h=20, size=6):
    """The MONTH and YEAR sticker boxes."""
    for (x, y), t in zip(at, ("MONTH", "YEAR")):
        k.over(rect(x, y, w, h, fill, stroke=edge, sw=1.8 if edge else None), text(x + w / 2, y + h / 2 + size * .36, t, size, ink, "700", SANS))


def lot(k, series, x0, x1, fill=INK, y=41, h=71, s=8.6):
    """Three digits, a dot, three letters from the plate's own series."""
    split(k, "1" + k.number(2), series + dies.letters(k.slug, 1), x0, x1, y, h, s, fill, dot=3.6, lift=WHITE)


def six(k, chars, x0, x1, fill=INK, y=43, h=69, s=9, ratio=.82):
    k.over(g(dies.fit(chars, x0, x1, y, h, s, WHITE, ratio), -.9, -.9, opacity=.75), dies.fit(chars, x0, x1, y, h, s, fill, ratio))


@me("Conservation")
def conservation(k):
    frame(k, "#f6f7f4", NAVY, 2.4)
    k.add(path("M4 20C60 26 120 16 180 24C210 20 240 28 296 16V52C200 58 100 52 4 60Z", "#cfeeee"), path("M150 40C180 30 200 26 226 30C250 20 276 26 296 32V52H150Z", "#7cc0b4", opacity=.8), path("M200 50C230 34 262 34 296 44V54H200Z", "#5aa894", opacity=.8))
    k.add("".join(path(f"M{x} 56Q{x + 1} {40 - (x * 7 % 13)} {x + (x * 5 % 9) - 4} {26 + (x * 3 % 15)}L{x + 3} 56Z", c) for x, c in zip(range(6, 62, 2), ("#2f9a5a", "#5abf7a", "#1f7a4a") * 10)), "".join(path(f"M{x} 52Q{x + 1} {38 - (x * 7 % 11)} {x + (x * 5 % 9) - 4} {24 + (x * 3 % 13)}L{x + 3} 52Z", c) for x, c in zip(range(262, 296, 2), ("#2f8a5a", "#4aa57a") * 9)))
    k.add(path("M8 118C40 108 90 112 128 100C110 116 70 122 8 124Z", "#c4eaec"), g(loon_swimming(), 11, 62, 1.27))
    name(k, "#d2232c", 139, 124, 28.6, 27, WIDE, "900")
    for i, c in enumerate("CR"):
        k.over(lab(97, 76 + i * 25, c, 29, INK, 19, SANS, "700"))
    six(k, k.number(4).replace("0", "6"), 144, 275, "#262e80")
    boxes(k, RED, WHITE, at=((18, 121), (246, 121)), w=33, h=9.6, size=6)
    k.over(lab(150, 140.6, "A  NATURAL  TREASURE", 14, RED, 154, SANS, "700"))


def lobster():
    """A red lobster climbing down over rocks, claws first; its box is (0, 0, 74, 100)."""
    r, d, hi = "#cf2a26", "#4a0c0c", "#f2a49c"
    o = "".join(path(f"M{18 + i * 3} {34 + i * 6}Q{4 + i} {36 + i * 7} {2 + i * 2} {48 + i * 7}M{36 + i * 2} {36 + i * 4}Q{52 + i * 2} {38 + i * 4} {54 + i} {48 + i * 5}", "none", stroke=d, sw=3.4) + path(f"M{18 + i * 3} {34 + i * 6}Q{4 + i} {36 + i * 7} {2 + i * 2} {48 + i * 7}M{36 + i * 2} {36 + i * 4}Q{52 + i * 2} {38 + i * 4} {54 + i} {48 + i * 5}", "none", stroke=r, sw=2) for i in range(4))
    o += path("M4 2C10 -2 18 0 24 6L40 26C46 34 48 44 46 54C44 60 38 62 32 60C24 56 18 48 14 38L2 14C0 8 1 4 4 2Z", r, stroke=d, sw=1.2) + path("M5 12L20 3M10 20L28 10M14 29L35 19M18 39C26 34 34 30 42 30", "none", stroke=d, sw=1) + path("M26 34C32 34 38 40 40 48", "none", stroke=hi, sw=1.4)
    o += path("M30 58C24 60 18 62 14 68M44 56C50 58 56 60 60 66", "none", stroke=d, sw=6.4) + path("M30 58C24 60 18 62 14 68M44 56C50 58 56 60 60 66", "none", stroke=r, sw=4.6)
    o += path("M10 66C18 64 26 68 32 74C38 80 42 88 42 92C38 92 34 88 30 86C34 92 38 96 36 99C28 102 16 98 11 90C6 82 6 72 10 66Z", r, stroke=d, sw=1.2, join="round") + path("M54 64C62 60 70 66 72 74C74 84 72 94 66 99C62 102 58 99 58 95L62 86C58 90 54 94 51 92C48 84 48 70 54 64Z", r, stroke=d, sw=1.2, join="round")
    return o + path("M14 74C16 82 20 88 26 92M66 70C68 78 67 86 64 92", "none", stroke=hi, sw=1.6) + path("M34 58C36 40 36 20 38 -6M42 56C38 50 24 48 16 52", "none", stroke=d, sw=.8) + circle(36, 56, 1.4, INK) + circle(41, 54, 1.4, INK)


@me("Lobster")
def lobster_plate(k):
    frame(k, k.lin([(0, "#dfe3e6"), (.5, "#b6cede"), (1, "#5f93b8")], 0, 0, .6, 1), "#2f3a6e", 3, holes="#7d8488")
    k.add(path("M4 150V60C20 58 30 70 44 82C60 96 80 108 92 122C100 132 108 142 112 150Z", "#c9c8c2", stroke=INK, sw=.8), path("M4 54L22 40L36 48H52L58 58H30L4 70Z", "#c9c8c2", stroke=INK, sw=.7))
    k.add(path("M4 134C24 124 44 132 60 146L40 150H4ZM66 128C84 122 98 134 108 148L86 146Z", "#2a4a38"), "".join(pen(((10 + i * 9, 118 + i % 3 * 7), (18 + i * 9, 120 + i % 3 * 7)), "#6a6a66", .8) for i in range(9)))
    k.add(firs(4, 26, 40, 14, 30, "#1f4a34", 5), path("M20 22L30 10H48L56 20V36H22Z", "#f2f2ee", stroke=INK, sw=.8) + path("M18 23L30 9H46L36 23Z", "#9ab4c4", stroke=INK, sw=.8) + rect(24, 26, 4, 10, RED, stroke=INK, sw=.5) + rect(40, 24, 5, 6, INK) + rect(31, 26, 4, 5, INK) + line(16, 37, 62, 37, INK, 1.4) + path("M28 37V52M38 37V52M48 37V52M58 37V52M28 48L38 38M48 48L58 38", "none", stroke=INK, sw=1))
    k.add(path("M66 35H98L95 39H70Z", RED, stroke=INK, sw=.5) + path("M80 30H90V35H80Z", WHITE, stroke=INK, sw=.5), g(lobster(), 3, 46, .84))
    k.add("".join(path(f"M{x} {y}l5 -4l2 4Z", RED, stroke=INK, sw=.4) for x, y in ((44, 60), (50, 70))), firs(214, 250, 26, 5, 13, "#1f4a34", 4), path("M208 26H252L244 29H214Z", "#8a8a84"), path("M4 0", "none"))
    name(k, NAVY, 150, 100, 33, 28, OLDSERIF)
    six(k, "1" + k.number(3) + dies.letters(k.slug, 2), 75, 277, "#262a66")
    k.over(lab(154, 140, "Lobster", 23, "#1c2050", 87, SLABF, "900"), g(path("M0 6L14 0L18 5L4 11Z", RED, stroke=INK, sw=.6) + path("M6 4L9 9", "none", stroke=WHITE, sw=2) + line(16, 2, 28, -3, INK, 1), 203, 130, .95))
    boxes(k, "#262a55", "#dfe3ea", at=((247, 11), (247, 120)), w=33, h=16)


def trout_leap():
    """A brook trout curled out of the water; its box is (0, 0, 40, 56)."""
    d = "#1f3a2c"
    return path("M36 0C22 4 6 14 2 30C0 42 6 50 14 54L10 56H32L30 51C22 52 14 46 14 36C15 26 24 16 36 10L38 5Z", "#3f6a4a", stroke=d, sw=1) + path("M36 10C24 16 15 26 14 36C14 46 22 52 30 51L26 47C20 44 19 38 21 32C24 24 30 18 36 14Z", "#c8504a") + path("M4 24L-3 30L2 34ZM22 26L32 26L24 32ZM18 42L28 42L22 47Z", "#e2624a", stroke=d, sw=.6) + circle(33, 5, 1.1, WHITE) + "".join(circle(x, y, .9, "#e8dc9c") for x, y in ((22, 9), (14, 15), (9, 22), (6, 30), (7, 38), (11, 45), (18, 14), (12, 26)))


@me("Sportsman")
def sportsman(k):
    frame(k, "#eceeed")
    k.add(rect(3, 3, 294, 26, "#dfe6ea"), "".join(path(f"M{4 + (i * 41) % 60} {7 + i * 3}Q{100 + i * 9} {3 + i * 3} {180 + i * 6} {8 + i * 3}T296 {6 + i * 3}", "none", stroke=c, sw=.9) for i, c in enumerate(("#8a9aa6", "#5f6f7a", "#a6b4bc", "#74848e", "#98a6b0", "#5f6f7a", "#a6b4bc"))))
    k.add(clip(k, g(moose("#7a4a34", "#2a140c", "#a86a48", "#9a6a4a"), -36, 2, 1.14) + path("M0 92C20 88 36 92 56 90L48 96H0Z", "#b9d8e2"), "M3 3H62V98H3Z"))
    k.add(path("M8 132C20 124 44 128 58 130C48 140 20 142 8 138Z", "#a4d2de"), g(trout_leap(), 17, 84, .9))
    name(k, "#22222a", 151, 102, 27, 25, OLDSERIF)
    lot(k, "AK", 66, 285)
    boxes(k, "none", "#55585c", INK, ((251, 9), (251, 121)), 34, 20)
    k.over(lab(150, 139.6, "SUPPORT  WILDLIFE", 12.6, INK, 126, SANS, "700"))


@me("Breast Cancer Awareness")
def breast(k):
    frame(k, "#f0ecec", "#e58aa6", 3)
    k.add(shape(ME, 39, 72, 58, "#a81e5c"), put(ribbon("#eba6c4", "#dc86ac", "#f8d4e2"), (-19, -38, 38, 76), 40, 81, h=82))
    name(k, "#5a2a6e", 151, 120, 32, 30, OLDSERIF, "400")
    lot(k, "AL", 68, 288, "#ea5a92")
    boxes(k, "#f4f1f0", INK, INK, ((251, 10), (251, 123)), 34, 20)
    k.over(lab(152, 139, "early detection saves lives", 18, "#6a2f7e", 166, "'Zapfino Extra','Lucida Calligraphy','Apple Chancery','Monotype Corsiva',cursive", "400", style="italic"))


@me("Agriculture")
def agriculture(k):
    frame(k, k.lin([(0, "#dc4a1c"), (.2, "#f08a24"), (.42, "#f4cc2c"), (1, "#f2e03c")]))
    s = "#15160f"
    k.add(path("M3 82C24 76 44 84 62 104C80 122 100 130 150 126C190 122 230 122 297 134V150H3Z", "#1f7a34"), path("M150 122C180 108 220 106 262 122L297 132V150H120Z", "#164a24"), rect(70, 128, 230, 20, "#1a3a5c", opacity=.85), path("M150 124C190 108 230 112 262 128H150Z", "#1c5a2c"))
    k.add(path("M23 52C22 45 27 42 31 42C34 42 37 44 36 47L38 48L36 49C36 53 34 55 33 56C40 58 45 62 47 72L48 88L44 96L42 76L40 92L38 128H31L30 98L27 128H20L18 92L16 76L11 92L8 88L12 66C14 60 19 58 25 56Z", s), path("M44 94C43 89 46 86 49 86C52 86 54 89 54 92L56 98L54 99C58 102 59 108 60 116L58 118L56 108V122H53L52 140H49V122H47V140H44L43 122H41L42 106L39 114L36 112C38 104 41 100 46 98Z", s))
    k.add(path("M252 126L262 118H280L288 126V138H252Z", s) + path("M255 129H262V138H255ZM268 130H284V133H268Z", "#8a7a2a"), path("M244 138C260 134 280 136 297 138V150H244Z", "#1f7a34"))
    name(k, INK, 150, 130, 30, 28, SLABF, "900", stroke="#d8661c", sw=.6)
    lot(k, "AG", 64, 283)
    boxes(k, "#5a1f10", "#e0703a", at=((14, 9), (250, 9)), w=34, h=17)
    k.over(lab(149, 139, "Support Local Agriculture", 15, "#eef0ea", 142, "'Apple Chancery','Monotype Corsiva',cursive", "400", style="italic"))


@me("Animal Welfare")
def welfare(k):
    frame(k, "#f1f1f0")
    k.add(rect(3, 114, 294, 34, "#ef9a26"), clip(k, shape(ME, 291, 36, 62, "#b81f22", stroke=INK, sw=1.6), "M3 3H297V120H3Z"))
    e = INK
    k.add(g(path("M258 86C264 84 270 86 272 92L278 92C276 96 274 98 272 100C274 108 280 114 280 122V138H272L270 128L266 138H252C250 132 252 124 256 118C258 110 258 102 257 98L254 102L252 96Z", e), -13, 0))
    k.add(path("M233 106L236 109L241 106L243 112L240 118C246 124 248 134 246 138H232L236 132L226 138C216 140 204 142 200 138C210 138 212 130 220 126L230 120L229 111Z", "#c8262a", stroke=e, sw=1), path("M270 102C272 99 277 100 278 104C282 104 292 106 298 107V108.6C290 108.6 282 109 278 110C274 112 271 108 270 102Z", "#d8482c", stroke=e, sw=.8), path("M266 128L261 121L270 125L272 119L276 125C284 126 290 132 290 138H270C266 136 265 132 266 128Z", WHITE, stroke=e, sw=1))
    name(k, "#a81c20", 150, 116, 30, 28, SLABF, "900", stroke=INK, sw=1.4)
    lot(k, "AM", 18, 238)
    boxes(k, "none", INK, INK, ((14, 9), (250, 9)), 34, 20)
    k.over(lab(12, 134, "respect. love.", 16.6, INK, 100, SANS, "400", anchor="start"), lab(118, 134, "adopt.", 25, INK, 67, SANS, "400", anchor="start"))


def bear_grey():
    """The shared bear's face in the plate's greys."""
    return varsity.bear_face("#3a3b3f", "#85888e", "#a81e24").replace("#f2b83c", "#c9ccd2")


@me("Black Bear")
def bear(k):
    frame(k, k.lin([(0, "#dfe4ea"), (.45, "#c4d4e6"), (.76, "#86aed4"), (1, "#6f9ccc")]), holes="#3a3d42")
    k.add(rect(3, 117, 294, 31, "#5a92cc"), put(bear_grey(), (-43, -45, 86, 97), 40, 68, h=62))
    name(k, "#7ab0e2", 150, 106, 33, 28, SLABF, "900", stroke="#1c2f5a", sw=2)
    six(k, k.number(3) + dies.letters(k.slug), 80, 283)
    boxes(k, "#8a2a34", "#e8d4d6", at=((18, 124), (249, 124)), w=34, h=11)
    k.over(lab(151, 140, "The University of Maine", 18, WHITE, 157, OLDSERIF, "700", stroke=INK, sw=2.2))


@me("Support Your Troops")
def troops(k):
    frame(k, "#f0f1ef")
    body = rect(0, 0, 80, 130, "#5f5136") + "".join(ellipse(8 + (i * 23) % 54, 28 + (i * 17) % 80, 8, 4, c, rotate=i * 37) for i, c in enumerate(("#2c2a1c", "#a08a5a", "#3f4a2c", "#c4a868", "#2c2a1c", "#7a6a42", "#a08a5a", "#2c2a1c", "#3f4a2c", "#c4a868", "#2c2a1c")))
    bw, _, d = SHAPES[ME]
    s = 54 / bw
    k.add(g(clip(k, g(body, 0, 0, round(1 / s, 3)), d), 7, 25, round(s, 4)), put(ribbon("#e8b84a", "#b8862a", "#f8e2a0"), (-19, -38, 38, 76), 31, 78, h=58))
    k.add(firs(3, 297, 150, 22, 34, "#26332a", 7), rect(3, 128, 294, 20, "#26332a"))
    name(k, INK, 150, 130, 30, 27, SLABF, "900")
    lot(k, "AJ", 66, 284, y=43, h=70)
    boxes(k, "#f4f4f2", "#5a5c5e", INK, ((252, 9), (252, 121)), 34, 20)
    k.over(lab(150, 138, "We Support Our Troops", 14, "#ecc94a", 146, WIDE, "900", style="italic"))


@me("University of Maine System")
def ums(k):
    b = "#1f3f98"
    frame(k, "#eef0f0", b, 3, holes="#5a6070")
    k.add(rect(3, 116, 294, 32, k.lin([(0, "#6cc4ea"), (.5, "#2f9ad4"), (1, "#1f86c4")])), circle(46, 81, 32, b, stroke=WHITE, sw=1.4), circle(46, 81, 33.6, "none", stroke=b, sw=1.4), shape(ME, 46, 80, 38, "#f4f6f8"))
    name(k, "#e2b12c", 150, 148, 36, 34, OLDSERIF, "700", stroke="#5a4a1c", sw=1)
    for i, c in enumerate("UMS"):
        k.over(lab(94, 66 + i * 23.4, c, 28, b, 19 if c != "M" else 22, SANS, "700"))
    six(k, k.number(3) + dies.letters(k.slug, 2), 111, 281, b)
    boxes(k, b, "#cfe4f4", at=((18, 125), (247, 125)), w=33, h=10)
    k.over(lab(150, 141, "UNIVERSITY", 22, "#f2f8fc", 134, OLDSERIF, "700"))


@me("Barbara Bush Children's Hospital")
def bbch(k):
    k.face = "#ffffff"
    d = "M22 9H278Q287 9 287 18V132Q287 141 278 141H22Q13 141 13 132V18Q13 9 22 9Z"
    st = "".join(star(x, y, r, WHITE, .4, rot=a) for x, y, r, a in ((57, 20, 15, -80), (24, 27, 5, -100), (31, 20, 4.4, -80), (233, 14, 14, -100), (214, 28, 4.6, -80), (44, 130, 21, -96), (22, 127, 5, -70), (89, 132, 6.6, -90), (235, 104, 17, -80), (219, 128, 4, -90)))
    k.add(clip(k, rect(0, 0, 300, 150, k.lin([(.05, "#6fc7a4"), (.4, "#8fcfbc"), (.7, "#b4c8e2"), (1, "#c6c4ea")])) + st, d), path(d, "none", stroke="#5a5f64", sw=.7))
    b = "#6f86cc"
    k.add(ellipse(55, 50, 6.4, 8, b, rotate=8), path("M31 47L47 58L72 60L56 71L60 95L46 84L20 98L38 76Z", b), star(48, 74, 13.6, WHITE, .4, rot=-88), path("M13 100C28 96 44 94 59 94L60 99C44 99 28 101 13 105Z", "#1fa47c"))
    name(k, INK, 150, 100, 32, 25, OLDSERIF, "600")
    k.over(dies.fit(k.number(2).replace("0", "7") + dies.letters(k.slug, 4), 85, 278, 41, 69, 9.6, INK, .84))
    boxes(k, WHITE, INK, INK, ((244, 15), (244, 118)), 31, 18)
    k.over("".join(circle(x, y, 3.6, WHITE, stroke="#5a5f64", sw=.6) for x in (67, 233) for y in (19, 132)))
    k.over(lab(69, 124, "The Barbara Bush Children's Hospital", 8, "#c8203c", 97, OLDSERIF, "700", anchor="start"), g(path("M31 47L47 58L72 60L56 71L60 95L46 84L20 98L38 76Z", b), 162, 107, .2), lab(178, 124, "At Maine Medical Center", 6.6, "#2a3a5a", 53, OLDSERIF, "400", anchor="start", style="italic"))


@me("Lighthouse Trust")
def lighthouse_trust(k):
    frame(k, "#eff0f0", INK, 3)
    stripes = "".join(path(f"M56 {38 + i * 20}C120 {30 + i * 21} 200 {42 + i * 18} 300 {30 + i * 20}V{41 + i * 20}C200 {53 + i * 18} 120 {41 + i * 21} 56 {48 + i * 20}Z", c) for i, c in enumerate(("#f0aca4", "#eea69e", "#ec9e96", "#e8837a", "#d8342c")))
    k.add(rect(0, 0, 120, 92, "#22418e"), rect(44, 12, 80, 80, "#a9b0d4"), rect(120, 0, 180, 36, "#c9d2de"), stripes, path("M0 92H58V110H0Z", "#e8837a"), path("M52 128C120 120 200 136 300 116V150H52Z", "#d8342c"), path("M52 140C120 134 200 146 300 130V136C200 150 120 140 52 146Z", "#f4f0ee"))
    k.add("".join(star(x, y, 4.4, WHITE) for x, y in ((8, 16), (20, 8), (5, 36), (6, 58), (18, 48), (12, 76), (3, 88))), "".join(star(x, y, 3.8, "#e4e6f2") for x, y in ((62, 42), (76, 50), (92, 44), (106, 52), (64, 60), (80, 70), (96, 64), (110, 74), (66, 82), (92, 84))))
    k.add(path("M19 32H42L56 147H9L14 80Z", "#c9d2d4", stroke="#7a868c", sw=.9), path("M34 32H42L56 147H42Z", "#a4b0b4", opacity=.7), path("M15 26L19 34H43L46 26Z", INK), rect(20, 17, 22, 10, "#2c3438", stroke=INK, sw=1), path("M18 18C22 12 27 10 31 9C35 10 40 12 44 18Z", INK), circle(31, 8, 2, INK), path("M15 26H46M20 22H42", "none", stroke="#8a969a", sw=.7), rect(32, 80, 7, 11, INK, stroke="#4a5a54", sw=1), rect(43, 110, 5, 11, INK, stroke="#4a5a54", sw=1))
    k.add(path("M3 108L12 106L24 118V122H3Z", "#3a4440"), rect(3, 121, 18, 27, "#b4bebe"), rect(6, 124, 7, 13, INK, stroke="#4a5a54", sw=1))
    k.add(line(46, 22, 246, 26, INK, .8))
    name(k, INK, 148, 108, 28, 26, OLDSERIF, "600")
    six(k, k.number(4) + dies.letters(k.slug, 2), 76, 285, y=37, h=71)
    boxes(k, "#eef0ee", INK, INK, ((249, 9), (249, 121)), 34, 19)
    k.over(lab(148, 139, "LIGHTHOUSE TRUST", 12.6, INK, 144, OLDSERIF, "700", style="italic", stroke="#f0d8d4", sw=1.6))


@me("Wabanaki Recognition")
def wabanaki(k):
    frame(k, k.lin([(0, "#eeeeec"), (.6, "#e4e5e3"), (1, "#c4ccc8")]), INK, 3)
    r = "#7a1c26"
    k.add(path("M3 134C40 126 80 128 110 112C140 104 170 112 200 118C240 124 270 124 297 128V150H3Z", "#7f9eac"), path("M3 140C60 132 120 138 170 134C220 130 260 136 297 134V150H3Z", "#5a7f56"), path("M10 74C50 66 90 66 140 62M30 70L60 80M100 64L150 58", "none", stroke="#a8c4cc", sw=1.4, opacity=.7))
    w = path("M8 8L26 28M8 28L26 8M28 6V30M30 8L48 28M30 28L48 8", "none", stroke=r, sw=1.8) + "".join(circle(x, y, 1.5, r) for x in (8, 48) for y in (8, 28)) + rect(4, 5, 48, 26, "#e8a4ac", opacity=.18)
    k.add(w)
    name(k, "#8a1f2a", 151, 138, 29, 27, SLABF, "900", stroke=WHITE, sw=1)
    lot(k, "AF", 41, 265)
    boxes(k, "none", "#9ab0b4", "#9ab0b4", ((251, 9), (251, 121)), 34, 19)
    k.over(lab(148, 139, "WABANAKI", 23, "#6e1a24", 157, SLABF, "900", stroke="#eef0ee", sw=2))


@me("Emergency Medical Services")
def ems(k):
    b = "#1676bf"
    k.face = b
    k.add(path("M0 34C60 26 110 24 150 24S240 26 300 34V112C240 122 190 126 150 126S60 122 0 112Z", WHITE), put(motifs.star_of_life(b, WHITE), (0, 0, 72, 72), 45, 74, w=77))
    k.over(lab(151, 20.6, "MAINE", 22, WHITE, 111, OLDSERIF, "600", ls=None), lab(150, 146, "EMS", 24, WHITE, 53, OLDSERIF, "600"))
    six(k, k.number(3) + dies.letters(k.slug), 96, 269, y=48, h=51, s=8.4)
    k.over("".join(circle(x, y, 2.4, WHITE) for x, y in ((76, 10), (229, 10), (78, 141), (231, 141))), rect(247, 6, 31, 16, "#a9abae"), rect(247, 129, 31, 16, "#a9abae"))


@me("Purple Heart")
def purple(k):
    p = "#6a2fae"
    frame(k, "#eeefee", INK, 2.6, holes="#6a6d70")
    k.add(put(heart_medal(k), (246, 36, 48, 112), 47, 74, h=88))
    k.add(rect(24, 31, 46, 5, "#eeefee"))
    for i, (a, b) in enumerate(zip("PURPLE", "HEART ")):
        k.over(lab(21, 53 + i * 11.4, a, 10, p, 6.6), lab(75, 53 + i * 13.4, b, 10, p, 6.6) if b != " " else "")
    k.over(lab(97, 77, "P", 33, p, 17), lab(97, 107, "H", 33, p, 17))
    name(k, p, 149, 126, 29, 27, WIDE, "900")
    six(k, "2" + k.number(3), 127, 262)
    boxes(k, p, "#d8c8ee", at=((17, 125), (247, 122)), w=35, h=10)
    k.over(lab(151, 139, "COMBAT  WOUNDED", 15, p, 152, SANS, "700"))


def pole_flag(x, y, w, h, rot=8):
    return rect(x - 1.6, y - 3, 1.8, h * 2 + 6, "#6a6d74") + circle(x - .8, y - 4, 2.2, "#8a8d94") + g(ins.wave(0, 0, w, h, .1, .3, 1.1, red="#d23a40", blue="#2a3a80"), x, y, 1, rotate=rot)


@me("Disabled Veteran")
def disabled(k):
    frame(k, "#eff1f2", "#26407e", 2.6, holes="#4a5060")
    k.add(pole_flag(40, 32, 66, 47, 12))
    name(k, "#cc2a30", 151, 126, 29, 27, WIDE, "900")
    k.over(dies.fit("D" + k.number(3), 130, 259, 40, 70, 8.6, "#2c4c98", .8), lab(151, 138, "DISABLED  VETERAN", 13.6, "#cc3a40", 146, SANS, "700"))


@me("Medal of Honor")
def moh(k):
    frame(k, "#dcdfe2", "#1f2a5c", 2.6, holes="#2a2d34")
    k.over(dies.fit("MAINE", 106, 217, 5, 17, 3.8, "#2f3a5c", .78))
    six(k, k.number(3) + dies.letters(k.slug), 48, 275, "#1f2a5c", y=39, h=54)
    k.over(lab(158, 114, "CONGRESSIONAL  MEDAL", 14, "#b8343c", 246, SANS, "700"), lab(158, 131, "OF  HONOR", 14, "#b8343c", 102, SANS, "700"))


@me("Former Prisoner of War")
def pow_(k):
    frame(k, "#eceeed", INK, 2.4, holes="#5a6068")
    b, r = "#1f3f98", "#d3232c"
    k.add(rect(3, 3, 24, 144, b), "".join(star(14.4, y, 8, WHITE) for y in (22, 48, 75, 101, 128)), "".join(rect(269, y, 28, 12, r) for y in (14, 39, 64, 90, 115)))
    name(k, r, 152, 126, 28, 27, WIDE, "900")
    k.over(dies.fit("P" + k.number(2), 103, 201, 41, 66, 8.6, b, .8), lab(150, 136, "FORMER  P O W", 13, r, 109, SANS, "700"))


@me("Pearl Harbor Survivor")
def pearl(k):
    b = "#2c4488"
    frame(k, "#f0f3f6", "#26407e", 2.6, holes="#4a5a7a")
    k.over(dies.fit("MAINE", 101, 201, 12, 19, 3.6, "#3a4c80", .76))
    k.over("".join(lab(22, y, t, 20, "#cc2f3a", w, SANS, "700", anchor="start") for t, y, w in (("PEARL", 63, 83), ("HARBOR", 85, 108), ("SURVIVOR", 106, 129))))
    k.over(dies.fit(dies.letters(k.slug, 1) + k.number(2), 168, 267, 40, 69, 8.6, b, .8), dies.fit("VACATIONLAND", 74, 229, 118, 19, 3.6, "#3a4c80", .74))


@me("Special Veteran")
def veteran(k):
    r, b = "#d3302f", "#2c86c4"
    frame(k, "#eceded", INK, 3)
    k.add(rect(3, 6, 294, 30, r), rect(3, 6, 76, 30, b), "".join(star(x, 21, 8, WHITE) for x in (15, 41, 67)), rect(3, 111, 294, 33, r))
    name(k, "#f2f2f0", 150, 130, 30, 27, WIDE, "900")
    k.over(lab(150, 136, "VETERAN", 25, "#f2f2f0", 136, WIDE, "900"))
    six(k, k.number(4) + dies.letters(k.slug, 2), 79, 287, "#1f2560", y=39, h=70, s=9.6)
    boxes(k, "#cfe0ea", "#3a5a7a", at=((252, 16), (252, 120)), w=34, h=10)


@me("Gold Star Family")
def gold(k):
    frame(k, "#eef0ef", INK, 2.6)
    k.add(path("M3 3H110C104 30 100 50 88 70L3 82Z", "#8fa4cc"), "".join(star(x, y, 5.4, "#f2f5fa") for x, y in ((16, 14), (34, 10), (52, 16), (70, 10), (90, 14), (24, 28), (44, 30), (62, 26), (82, 30), (12, 44), (72, 46), (90, 48), (80, 62))))
    k.add("".join(path(d, "#eeb4ae", opacity=.85) for d in ("M3 88C40 76 80 96 120 70C150 50 170 20 190 3H214C190 30 170 62 134 84C90 106 40 90 3 104Z", "M3 118C50 100 90 118 134 98C170 80 196 40 226 3H246C214 50 190 90 150 112C104 130 50 114 3 134Z")), path("M60 142C110 134 170 116 200 78C190 116 160 138 120 148H60Z", "#f2c8c4", opacity=.7))
    k.add(circle(47, 70, 31, "#e2a82c"), "".join(circle(47 + 30 * c, 70 + 30 * s_, 3.6, "#e2a82c", stroke="#a8761c", sw=.6) for c, s_ in ((round(math.cos(a * .3142), 3), round(math.sin(a * .3142), 3)) for a in range(20))), circle(47, 70, 25, "#5a2a80", stroke="#8a5a14", sw=.8), star(47, 70, 19, "#f0c040", stroke="#8a5a14", sw=.8))
    k.add(ins.arc_text("Gold Star Family", 37, 180, 10, "#4a4a4c", cx=47, cy=70, family=OLDSERIF, span=110, inside=True))
    name(k, "#2a2624", 151, 126, 31, 27, SLABF, "900")
    stack(k, "GS", 112, 41, 111, 26, 6.6, INK, ratio=.86)
    six(k, k.number(4), 150, 281)
    boxes(k, "#f0f2f0", "#4a4c4e", INK, ((248, 9), (248, 121)), 34, 19)
    k.over(lab(151, 128, "Land of the Free", 11.6, "#4a4442", 96, OLDSERIF, "700"), lab(151, 139, "Because of the Brave", 11.6, "#4a4442", 120, OLDSERIF, "700"))
