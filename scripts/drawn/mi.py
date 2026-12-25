"""Michigan's plates, drawn against the Secretary of State's plate pages
(michigan.gov/sos, Dec 2026); references are in reference-images/michigan/. The
common sheet is pale grey with PURE MICHIGAN in thin blue letters, blue rounded
figures and an emblem at the left: `mi()` draws that. Service plates are in
mi_military.py."""

import math

import greek
from fitted import fit
from greatlakes import INK, NARROW, SCRIPT, WHITE, WIDE, cardinal_head, outline, ribbon, ring, rows, shield, spread
from insignia import wave
from kit import OLDSERIF, SANS, SERIF, SLAB, circle, drawn, ellipse, g, line, path, rect, star
from lettering import lab
from varsity import word

BLUE, NAVY = "#4a70bf", "#16254d"
PLAIN = "Eurostile,'Avenir Next','Helvetica Neue',Arial,sans-serif"
THIN = "'Gill Sans','Avenir Next','Trebuchet MS',sans-serif"
CX, CY = 46, 78


def michigan(design):
    return drawn("Michigan", design)


def pure(k, ink=BLUE, script=BLUE, x=148, y=31.4, s=1.13):
    """PURE MICHIGAN: thin capitals either side of a brushed M."""
    m = path("M-15 9C-9 8 -1 -4 2.4 -13C2 -5 1.4 0 1.6 4C5 -3 9 -8 13 -11C11.6 -4 10.6 2 11.4 5C12.2 7 14 6.4 16 5", "none", stroke=script, sw=1.7, cap="round", join="round")
    k.over(g(lab(-14, 0, "PURE", 11.6, ink, 30, THIN, "400", "end") + g(m, -1, -3) + lab(16, 0, "ICHIGAN", 11.6, ink, 50, THIN, "400", "start"), x, y, s))


def holes(k, c="#8d9198", edge="#c3c6cb", low=True):
    k.over("".join(circle(x, y, 2.3, c, stroke=edge, sw=.9) for x in (63, 238) for y in ((19, 134) if low else (19,))))


def number(k, chars, x0=98, x1=262, fill=BLUE, y=45, h=68, s=8, edge="#c9d3ea", **kw):
    spread(k, chars, x0, x1, y, h, s, fill, .7, edge=edge, edge_w=1.4, **kw)


def mi(design, art=None, words="", w=150, ink=NAVY, chars=None, x0=94, x1=258, size=9, family=SANS, weight="700", style=None, n=5, more=None, y=134.6, x=151):
    @michigan(design)
    def paint(k):
        k.face = k.lin([(0, "#f1f2f3"), (.5, "#e9eaec"), (1, "#eef0f1")])
        k.add(rect(5, 5, 290, 140, "none", rx=9, stroke="#c6c9ce", sw=1))
        if art:
            k.add(art(k) if callable(art) else art)
        pure(k)
        number(k, chars or (k.number(2, 3) if n == 5 else k.number(3, 3)), x0, x1)
        if words:
            k.over(lab(x, y, words, size, ink, w, family, weight, style=style))
        holes(k)
        if more:
            more(k)
    return paint


# ------------------------------------------------------------------ state designs

@michigan("Mackinac Bridge")
def mackinac(k):
    dk, sea = "#23211c", "#5fb4dc"
    k.face = k.lin([(0, "#ffffff"), (.24, "#fffdf2"), (.62, "#fbe36a"), (1, "#f5c52c")])
    tower = lambda x, top, w: rect(x - w, top, 3, 126 - top, dk) + rect(x + w - 3, top, 3, 126 - top, dk) + "".join(rect(x - w, y, w * 2, 2.4, dk) for y in range(top, 118, 15))
    cable = "M6 98Q12 96 16 82Q74 128 151 66Q212 134 296 110"
    k.add(path(cable, "none", stroke=dk, sw=1.5), "".join(line(x, y, x, 118, dk, .6) for x, y in ((26, 92), (36, 99), (46, 104), (56, 107), (66, 108), (76, 107.5), (86, 105), (96, 101), (106, 97), (116, 91), (126, 85), (136, 77), (166, 81), (178, 92), (190, 101), (202, 107), (214, 111), (226, 113), (240, 114), (254, 113))))
    k.add(tower(16, 80, 6), tower(151, 64, 7), rect(4, 117, 292, 4, dk), "".join(line(x, 121, x + 7, 128, dk, .9) + line(x + 7, 121, x, 128, dk, .9) for x in range(6, 292, 9)), line(4, 128, 296, 128, dk, 1.4))
    k.add(rect(4, 136, 292, 11, sea), rect(8, 128, 18, 14, "#3f5f74"), rect(140, 126, 24, 14, "#3f5f74"), rect(222, 122, 24, 18, "#6a8f9c"), rect(256, 126, 34, 14, "#4f6f7c"), path("M4 137Q40 134 80 137T160 137T240 137T296 137", "none", stroke=WHITE, sw=1))
    pure(k, INK, "#2f8ec4", s=1.25)
    spread(k, k.number(3), 32, 128, 46, 68, 8.4, INK, .74)
    spread(k, "BTK", 170, 266, 46, 68, 8.4, INK, .74)
    k.over(rows(152, ("THE MACKINAC BRIDGE", 143.6, 6, 78)))
    holes(k)


def embossed(design, face, ink, head, low, two=None, chars=None, x0=48, x1=252, family=None):
    """The one-colour plates: MICHIGAN above, a line or two of words below."""
    @michigan(design)
    def paint(k):
        k.face = face
        k.add(rect(4.5, 4.5, 291, 141, "none", rx=9, stroke=WHITE, sw=.8, opacity=.28))
        if head:
            k.over(lab(150, 27, "MICHIGAN", 15, ink, 116 if head == 1 else 92, WIDE if head == 1 else SANS, "700"))
        else:
            pure(k, ink, ink)
        spread(k, chars or k.number(3, 3), x0, x1, 38 if two else 42, 62, 8.6, ink, .72)
        k.over(rows(150, (low, 120 if two else 130, 14, 9 * len(low)), *(((two, 138, 14, 9 * len(two)),) if two else ()), fill=ink, family=family or PLAIN, weight="600"))
        holes(k, WHITE, face)
    return paint


embossed("Water-Winter Wonderland", "#141c33", "#f0bd1f", 2, "WATER - WINTER", "WONDERLAND", family=SANS)
embossed("Water Wonderland", "#0f4032", WHITE, 0, "WATER WONDERLAND")
embossed("Great Lake State legacy", "#0a0a0b", WHITE, 1, "GREAT LAKE", "STATE")
embossed("Great Lakes legacy", "#14499c", WHITE, 1, "GREAT LAKES")


@michigan("Historical / authentic year")
def historical(k):
    k.face = "#4d120c"
    k.add(rect(4.5, 4.5, 291, 141, "none", rx=9, stroke="#c9837a", sw=.8))
    k.over(lab(26, 27, "19", 16, WHITE, 22, WIDE, "900"), lab(275, 27, "71", 16, WHITE, 22, WIDE, "900"), lab(150, 27, "MICHIGAN", 15, WHITE, 128, WIDE, "700"), rows(150, ("GREAT LAKE", 121, 14, 100), ("STATE", 139, 14, 48), fill=WHITE, family=PLAIN, weight="600"))
    spread(k, "KBR482", 46, 254, 39, 64, 8.6, WHITE, .72)
    holes(k, WHITE, "#4d120c")


@michigan("Semiquincentennial legacy")
def semi(k):
    k.face = "#b81d27"
    k.add(path("M12 3H73V147H12C6 147 3 144 3 138V12C3 6 6 3 12 3Z", "#241f55"), "".join(star(28, y, 9, WHITE) for y in (22, 44, 66, 88)))
    for x, y in ((56, 106), (56, 119)):
        k.add(path(f"M{x} {y}C110 {y - 6} 150 {y + 6} 192 {y + 2}C230 {y - 2} 262 {y - 4} 288 {y}V{y + 8}C262 {y + 4} 230 {y + 6} 192 {y + 10}C150 {y + 14} 110 {y + 2} {x} {y + 8}Z", WHITE))
    k.add(path("M14 114C16 104 30 104 29 114C28 121 18 124 16 132H27M42 112C36 108 30 124 33 136C38 146 46 136 42 129C38 124 33 128 33 134", "none", stroke=WHITE, sw=8, cap="round", join="round"), path("M14 114C16 104 30 104 29 114C28 121 18 124 16 132H27M42 112C36 108 30 124 33 136C38 146 46 136 42 129C38 124 33 128 33 134", "none", stroke="#241f55", sw=4.4, cap="round", join="round"))
    k.over(lab(150, 27, "MICHIGAN", 15, WHITE, 130, WIDE, "700"))
    spread(k, k.number(3, 3), 58, 270, 38, 62, 8.8, WHITE, .72)
    holes(k, WHITE, "#8a1820")


@michigan("Spectacular Peninsulas")
def peninsulas(k):
    gr, sea = "#58bb4c", "#a9c9ec"
    k.face = k.lin([(0, "#ffffff"), (.14, "#62c054"), (.3, "#9fd896"), (.48, "#ffffff"), (1, "#ffffff")])
    sky = "M3 3H297V34H3Z"
    k.add(path(sky, "#eef8ec"), path("M3 34V20H14V16H24V22H32V15L36 11L40 15V24H50V16H56V9H64V18H70V12H78V20H86V26H100L120 30H180L196 26L200 18L206 27L212 14L218 26L224 16L230 26L238 12L246 26L252 16L260 27L268 10L278 27L286 14L297 28V36H3Z", gr), rect(3, 34, 294, 2, gr))
    k.add(ellipse(140, 64, 16, 7, sea, rotate=-14), ellipse(139, 84, 6, 17, sea, rotate=10), ellipse(159, 78, 7, 12, sea, rotate=-24), ellipse(166, 97, 9, 4, sea, rotate=-24), ellipse(176, 89, 6, 3, sea, rotate=-10), outline("Michigan", 147, 82, 40, WHITE))
    k.add(path("M3 108C60 96 120 112 170 114C220 116 260 102 297 108V147H3Z", sea), path("M3 126C70 118 140 130 200 128C240 126 270 122 297 126V147H3Z", "#cfe2f5"), path("M3 138C70 130 160 142 297 134V147H3Z", "#8db6e2"))
    k.add(g("".join(path(f"M{x - 4} 0L{x - 2} -40H{x + 2}L{x + 4} 0", "none", stroke="#7da6d8", sw=1.8) + line(x - 3, -14, x + 3, -14, "#7da6d8", 1.4) + line(x - 3, -28, x + 3, -28, "#7da6d8", 1.4) for x in (-19, 19)) + path("M-52 -4Q-28 -10 -19 -40Q0 0 19 -40Q28 -10 52 -4M-54 -6H54", "none", stroke="#7da6d8", sw=1.5), 136, 140))
    k.over(lab(150, 31, "MICHIGAN", 15, INK, 108, SERIF, "700"))
    spread(k, k.number(3), 30, 126, 45, 66, 9, INK, .74)
    spread(k, "BKW", 174, 272, 45, 66, 9, INK, .74)
    k.over(lab(236, 131, "Spectacular Peninsulas", 12, INK, 100, SCRIPT, "400", style="italic"))
    holes(k)


# ------------------------------------------------------------------ causes and teams

def farm():
    o = circle(58, 50, 13, "#f7c62c") + path("M8 52C26 38 62 38 82 48V96C60 74 30 74 8 118Z", WHITE)
    o += "".join(path(f"M8 {52 + i * 11}C{26 + i} {38 + i * 9} {56 + i * 2} {40 + i * 8} 82 {49 + i * 6}", "none", stroke="#2f9c4c", sw=4.4) for i in range(6))
    return o + path("M32 74L52 58L72 74V104H32Z", "#d8232e", stroke=WHITE, sw=1.4) + path("M30 76L52 58L74 76", "none", stroke=INK, sw=3) + rect(46, 84, 13, 20, WHITE, stroke=INK, sw=1) + rect(48, 66, 8, 8, WHITE, stroke=INK, sw=1) + rect(66, 62, 11, 42, "#e9ebee", stroke=INK, sw=1) + path("M66 62C66 53 77 53 77 62Z", INK) + "".join(line(66, y, 77, y, INK, .6) for y in range(68, 104, 5)) + path("M36 108C56 104 60 112 46 114S30 118 44 121", "none", stroke="#f0b92c", sw=1.6)


mi("Agricultural Heritage", farm(), "AGRICULTURAL HERITAGE", 154, "#2f9c4c", family=SERIF)
mi("Breast Cancer Awareness", ribbon(48, 80, 76, "#e2569c", "#b83478", "#f3a3c8"), "EARLY DETECTION SAVES LIVES", 164, INK, family=SERIF, x0=92, x1=272)


def pinwheel():
    sail = path("M0 0L-4 -22L20 -26L6 -14Z", WHITE)
    return "".join(g(sail.replace(WHITE, c), 46, 68, 1, rotate=a) for c, a in (("#f2a53c", 0), ("#1f8a94", 90), ("#223a6c", 180), ("#ee6a3c", 270))) + rows(46, ("Children Trust", 101, 9, 68, "#223a6c"), ("MICHIGAN", 110.4, 8, 56, "#ee6a3c"), family="Rockwell,Georgia,serif")


mi("Children Trust Michigan", pinwheel(), "Strength Through Abuse Prevention", 150, "#1f7a84", size=8, x0=98, x1=274)


def lion(c="#1f78b8"):
    """A leaping lion in one colour, mane streaming."""
    return g(path("M-34 -4C-40 -10 -36 -18 -32 -14C-33 -10 -30 -6 -26 -4C-18 -8 -8 -10 0 -14L6 -26L14 -24L20 -30L26 -26L32 -26L36 -18L34 -12L30 -10L26 -4L20 2L28 6L34 14L28 16L18 10L8 6L10 14L18 22L12 24L2 14L-6 8L-16 8L-22 16L-30 20L-28 26L-36 22L-34 14L-26 4Z", c, stroke=WHITE, sw=1.4, join="round") + path("M6 -20L14 -14L10 -8L18 -6L14 2M27 -20L30 -19", "none", stroke=WHITE, sw=1.6), CX, CY, 1.02)


mi("Detroit Lions", lion(), "DETROIT  LIONS", 150, "#1f78b8", size=10, style="italic")
mi("Detroit Pistons", circle(48, CY, 37, "#1f4a9c") + circle(48, CY, 34, WHITE) + circle(48, CY, 32, "#d8203c") + path("M18 66C34 74 62 74 78 66M18 90C34 82 62 82 78 90M48 46V110", "none", stroke=WHITE, sw=1.6) + rect(24, 66, 48, 25, "#d8203c") + rows(48, ("DETROIT", 77, 11, 44, WHITE), ("PISTONS", 89, 11, 44, WHITE), family=WIDE), "DETROIT BASKETBALL", 156, "#1f4a9c", family=WIDE)


def winged_wheel(c="#d8202e"):
    feathers = "".join(path(f"M{30 + i * 4} {74 + i * 6}C{50 + i * 2} {62 + i * 7} {70 - i * 2} {54 + i * 10} {84 - i * 7} {52 + i * 11}C{76 - i * 6} {66 + i * 9} {56 - i} {76 + i * 6} {34 + i * 4} {84 + i * 5}Z", c, stroke=WHITE, sw=1.4) for i in range(4))
    return feathers + circle(30, 90, 18, c, stroke=WHITE, sw=1) + circle(30, 90, 13, WHITE) + "".join(g(line(0, -4, 0, -13, c, 1.6), 30, 90, rotate=a) for a in range(0, 360, 30)) + circle(30, 90, 4.4, c)


mi("Detroit Red Wings", winged_wheel(), "DETROIT RED WINGS", 146, "#d8202e", family=WIDE, x0=92, x1=256)


def fraktur_d(c=NAVY):
    """A black-letter capital D, drawn generically."""
    return path("M20 44C34 38 58 42 68 56C78 72 74 98 56 110C44 117 28 116 18 110L24 104C30 108 38 108 40 102V54C34 50 26 50 20 54L16 50Z", c) + path("M50 53V105C62 98 64 66 50 53Z", "#eceef0") + path("M28 58V98L22 92V64ZM46 46V112M36 72L56 84", "none", stroke=c, sw=3)


mi("Detroit Tigers", fraktur_d(), "DETROIT TIGERS", 146, NAVY, size=11, family=WIDE, weight="900")
mi("Donate Life", fit("clubs.donate_life", 48, 79, h=66), "Be an Organ, Eye & Tissue Donor", 148, INK, size=9, family=NARROW, x0=92, x1=274)
mi("Ducks Unlimited", fit("motifs.duck_line", 47, 92, w=68, c="#5a8a3a"), "Ducks Unlimited", 140, "#3f7a34", size=13, family=OLDSERIF, weight="400", x0=92, x1=274)


def save_lights():
    return circle(48, 72, 32, "#d8262e", stroke="#1f3f7a", sw=2.4) + path("M40 50H56L63 96C54 104 42 104 33 96Z", WHITE) + rect(41, 42, 14, 14, "#1f3f7a") + path("M38 43L48 34L58 43Z", "#1f3f7a") + "".join(rect(x, 45, 2, 9, WHITE) for x in (44, 47.4, 50.8)) + path("M18 82C28 92 68 92 78 82V104H18Z", "#eceef0") + rows(48, ("SAVE OUR", 102, 10, 62, "#1f3f7a"), ("LIGHTS", 114, 12, 62, "#d8262e"), family=THIN)


mi("Lighthouse Preservation", save_lights(), "PRESERVE MICHIGAN LIGHTHOUSES", 154, "#24508a", size=8, weight="500", x0=92, x1=274)
mi("Michigan 4-H", fit("motifs.clover", 48, 78, h=74, c="#1f9a54"), "MICHIGAN 4-H", 98, "#1f9a54", size=10, family=WIDE, n=6, x0=94, x1=284, chars="7KBR42")
mi("Olympic Education", rows(47, ("USA", 72, 27, 58, "#c8202e"), family=WIDE, weight="900") + "".join(circle(x, y, 9.6, "none", stroke=c, sw=2) for x, y, c in ((23, 88, "#1f7fc0"), (47, 88, INK), (71, 88, "#d8202e"), (35, 98, "#f0b92c"), (59, 98, "#2f9c4c"))), "GO TEAM USA", 124, "#c8202e", size=12, family=WIDE, weight="900", x0=92, x1=274)


def flag_state():
    o = outline("Lower Michigan", 54, 86, 66, "#1f4f8f") + outline("Upper Michigan", 38, 53, 27, "#1f4f8f")
    return o + g(wave(0, 0, 56, 30, .16, .3, 1, red="#d8262e", blue="#2a4a94"), 9, 58, rotate=8)


mi("Patriotic", flag_state(), "Proud To Be American", 148, "#c8202e", size=11, family=SERIF, x0=94, x1=274)
mi("Sickle Cell Awareness", ribbon(48, 72, 62, "#5f1824", "#2a0a10", "#8a2a38") + "".join(path(f"M{x} {y}c3 -1 5 1 5 4c-2 -2 -3 -2.6 -5 -4z", "#d8525f") for x, y in ((38, 50), (52, 46), (56, 56), (42, 64), (50, 74), (38, 84), (56, 88), (60, 96), (34, 95))) + rows(48, ("SCDAAMI.ORG", 114, 7, 56, INK), family=WIDE), "SICKLE CELL AWARENESS", 142, "#c8202e", family=WIDE, n=6, x0=90, x1=284, chars="4KTB82")


def veteran_v():
    n, r = "#1c2f5c", "#c8202e"
    return path("M18 66L20 60H76L78 66L50 114H46Z", n) + path("M34 78H48V108ZM52 78H64L52 100Z", WHITE) + "".join(path(f"M{36 + i * 5} 78h2.6l{8 - i * 3} {24 - i * 7}l-1 2z", r) for i in range(3)) + "".join(line(53, y, 63 - (y - 80) * .5, y - 5, r, 2) for y in (84, 90, 96)) + path("M30 48C36 42 42 44 46 38C52 32 60 38 56 44L66 48V58H30Z", n) + rect(14, 57, 68, 15, WHITE) + rows(48, ("veteran", 69, 16, 64, n), family="Rockwell,Georgia,serif") + "".join(star(x, 53, 2, WHITE) for x in (36, 43, 50, 57))


mi("Support Michigan Veterans", veteran_v(), "Support Michigan Veterans", 146, NAVY, size=9.6, x0=92, x1=272)


def dog_tags():
    tag = path("M-11 -20C-11 -26 11 -26 11 -20V20C11 26 -11 26 -11 20Z", "#c9ccd2", stroke="#7b7f87", sw=1.4) + circle(0, -19, 2, WHITE, stroke="#7b7f87", sw=.8)
    t = "".join(line(x, -10, x, 16, "#5a5e66", 1.4) for x in (-5, 0, 5))
    return circle(47, 56, 9, "none", stroke="#a08a4c", sw=1.3) + g(tag + t, 56, 84, rotate=-12) + g(tag + t, 41, 85, rotate=10)


mi("Veterans Memorial", dog_tags(), "LEST WE FORGET", 144, "#c8202e", size=11, family=SERIF, x0=92, x1=272)
mi("Water Quality", circle(75, 45, 6, "#ee6a2c") + path("M8 52C18 44 26 54 36 48C46 42 58 52 70 50C76 50 80 54 83 58V118H8Z", "#2f56b4") + path("M44 50L46 100H24C36 88 44 70 44 50ZM50 60C62 72 66 86 64 100H50ZM20 104H70L62 114H28Z", "#d8262e") + path("M8 104C24 98 30 106 44 102S72 104 83 100", "none", stroke=WHITE, sw=1.6), "Protecting Our Waters", 158, INK, size=11, family=SERIF, x0=96, x1=274)


def warbler():
    gy, y = "#6f7a84", "#f2cf2c"
    pinesprig = lambda x, yy, s: "".join(line(x, yy, x + 11 * s * math.cos(a), yy + 11 * s * math.sin(a), "#3f7a44", 1.3) for a in (i * .42 for i in range(15)))
    return (path("M10 88C28 96 44 104 60 122", "none", stroke="#6a4a2c", sw=4) + pinesprig(18, 62, 1) + pinesprig(12, 78, .8) + pinesprig(64, 106, 1.1) + path("M46 50C54 46 62 52 60 62C62 76 56 92 44 98C34 98 32 86 36 74C38 66 40 56 46 50Z", y, stroke="#3a3a34", sw=1) +
            path("M46 49C54 44 64 50 62 58C54 56 50 60 46 68C40 80 34 92 28 112L22 110C26 92 32 70 40 56Z", gy, stroke="#2f343a", sw=1) + path("M42 66L32 98M46 66L38 92", "none", stroke="#2f343a", sw=1.6) + path("M61 54L70 55L61 58Z", INK) + circle(56, 53, 1.7, INK) + "".join(circle(a, b, 1, INK) for a, b in ((54, 70), (56, 77), (52, 84), (55, 64))) + path("M44 97V104M49 96L51 104", "none", stroke=INK, sw=1.6))


mi("Wildlife Habitat", warbler(), "Conserve Wildlife Habitat", 150, "#4a4d52", size=10, x0=92, x1=274)

# ------------------------------------------------------------------ universities

G = "#18563f"
mi("Central Michigan University", word("C", 30, 55, 42, 42, "#7a1f3a", "#f2b84c", s=11, skew=12, ew=1.6) + path("M14 73H34V77H14ZM10 82H32V86H10ZM18 98H66V101H18Z", "#7a1f3a"), "CENTRAL MICHIGAN UNIVERSITY", 158, "#7a1f3a", size=9, family=NARROW, weight="800")
mi("Eastern Michigan University", word("E", 14, 46, 60, 66, "#0f7a44", s=19, ew=0), "EASTERN MICHIGAN UNIVERSITY", 162, "#0f7a44", size=9, family=NARROW, weight="800", x0=94)
mi("Ferris State University", path("M24 90C28 108 64 108 70 90", "none", stroke="#c8202e", sw=8) + "".join(path(f"M{x} {y}l3 7l-6 0z", WHITE, stroke=INK, sw=.6) for x, y in ((32, 94), (42, 98), (54, 98), (63, 94))) + g(fit("varsity.bulldog_face", 0, 0, h=54).replace("#ffffff", "#f5d21c"), 48, 70) + path("M26 92C34 104 62 104 70 92L72 99C60 111 36 111 24 99Z", "#c8202e", stroke=INK, sw=1) + circle(48, 112, 6, "#f5d21c", stroke=INK, sw=1) + rows(48, ("F", 115, 8, 5, INK)), "Ferris State University", 156, INK, size=11, family=SERIF, chars="KRB03")
mi("Grand Valley State University", g(word("GV", -31, -19, 58, 38, "#2a5cc0", "#17171b", s=9.4, skew=12, ew=2.2, edge2="#ffffff", ew2=1.4), 44, 78), "GRAND VALLEY STATE UNIVERSITY", 160, INK, size=8, family=SERIF, n=6, x0=94, x1=286, chars="3KRT58")
mi("Lake Superior State University", fit("mascots.anchor", 52, 78, h=72, c="#f0c92c", white="#f0c92c") + lab(48, 78, "Lakers", 21, "#2a2f86", 68, OLDSERIF, "700", rotate=-42), "Lake Superior State University", 154, "#2a2f86", size=10, family=OLDSERIF)
mi("Michigan State University", fit("varsity.spartan", 47, 78, h=70, c=G), "MICHIGAN STATE UNIVERSITY", 154, G, size=9, family=NARROW, weight="700", x0=94)


def husky():
    return rect(12, 40, 62, 75, INK) + rect(14, 42, 58, 58, "#f8c91c") + path("M24 88C26 74 30 68 40 66C46 60 48 56 50 48L54 53L58 47L60 54L68 58L66 63L58 64C58 72 56 78 56 90H50L48 78L38 78L34 90H28L30 78C28 82 28 86 26 90Z", INK) + path("M14 100C30 90 54 92 72 96V100Z", INK) + lab(43, 111.6, "1885", 10.4, "#f8c91c", 42, WIDE, "700")


mi("Michigan Technological University", husky(), "MICHIGAN TECHNOLOGICAL UNIVERSITY", 158, INK, size=7.6, n=6, x0=86, x1=284, chars="6BKR29")
mi("Northern Michigan University", fit("varsity.cat_profile", 52, 66, h=50, c="#0f5a3c", mid="#f2b82c") + lab(40, 108, "NMU", 30, "#f2b82c", 62, SLAB, "900", style="italic", stroke="#f2b82c", sw=3) + lab(40, 108, "NMU", 30, "#0f5a3c", 62, SLAB, "900", style="italic"), "NORTHERN MICHIGAN UNIVERSITY", 160, "#0f5a3c", size=8, family=WIDE, style="italic", x0=94)
mi("Oakland University", fit("varsity.bear_face", 47, 78, h=58, c="#4a3a22"), "OAKLAND UNIVERSITY", 154, INK, size=10.4, family=SERIF)
mi("Saginaw Valley State University", g(cardinal_head("#d8202e", "#1f2f5c", "#1f2f5c"), 50, 66, .66) + rows(47, ("SVSU", 116, 24, 66, "#d8202e"), family=OLDSERIF), "SAGINAW VALLEY STATE UNIVERSITY", 162, "#d8202e", size=8, family=OLDSERIF, n=6, x0=92, x1=286, chars="8TKR35")


def block_m(low, *lines):
    return rect(10, 41, 70, 74, NAVY) + word("M", 19, 48, 52, 34 if len(lines) > 1 else 38, "#f8c91c", s=13, ew=0) + rows(45, *lines, fill=WHITE, family=OLDSERIF)


mi("University of Michigan", block_m(1, ("UNIVERSITY OF", 95, 7.4, 52), ("MICHIGAN", 106, 11.6, 54)), "GO BLUE", 70, NAVY, size=12, family=OLDSERIF)
mi("University of Michigan–Dearborn", block_m(1, ("DEARBORN", 101, 10, 54)), "UNIVERSITY OF MICHIGAN-DEARBORN", 160, NAVY, size=8, family=OLDSERIF, x0=96)
mi("University of Michigan–Flint", block_m(1, ("FLINT", 106, 17, 52)), "University of Michigan-Flint", 160, NAVY, size=11, family=OLDSERIF)
mi("Wayne State University", shield(48, 76, 74, 70, "#f2c62c", "#0f5a44", 1.6, shield(0, 0, 63, 59, "#0f5a44") + word("W", -19, -17, 38, 30, WHITE, s=8, ew=0)), "WAYNE STATE UNIVERSITY", 158, "#0f5a44", size=9.6, weight="500")
mi("Western Michigan University", circle(47, 78, 34, "#4a2a16", stroke="#e8b43c", sw=2) + word("W", 25, 61, 44, 34, "#e8b43c", s=10, ew=0), "Western Michigan University", 158, "#4a2a16", size=10, family=SANS, weight="800", style="italic")

# ------------------------------------------------------------------ amateur radio, organizations, fraternities


def mast():
    c, o = "#1f3f94", "#ee8a2c"
    bolts = "".join(g(path("M-4 -10L4 -3L0 -1L5 9L-5 1L-1 -1Z", o), x, y, rotate=r) for x, y, r in ((24, 47, 10), (64, 47, 80), (22, 80, -60), (68, 80, 150)))
    return bolts + path("M45 58L33 112M45 58L57 112M41 76H49M38 90H52M36 102H54M41 76L52 90L36 102M49 76L38 90L54 102M27 113H63", "none", stroke=c, sw=2) + circle(45, 57, 2.4, c)


mi("Amateur Radio Operator", mast(), "AMATEUR RADIO OPERATOR", 166, "#24489c", size=10, weight="500", chars="W8KTRB", x0=90, x1=284)
mi("Freemasonry", fit("clubs.freemason", 46, 78, h=76, c="#2f4fa8"), "FREEMASONRY", 88, "#2f5fb8", size=10, x0=108, x1=270)
mi("Fraternal Order of Police", fit("badges.fop_star", 48, 78, h=70), "FRATERNAL ORDER OF POLICE", 148, "#1f2f6c", size=8.4, x0=108, x1=270)


def cross(fill, edge, ink, letters, hub):
    arm = path("M-11 -14C-13 -25 -20 -31 -26 -33C-14 -39 14 -39 26 -33C20 -31 13 -25 11 -14Z", fill, stroke=edge, sw=1.4)
    o = "".join(g(arm, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 17, hub, stroke=edge, sw=1.4)
    t, r, b, l_ = letters
    return g(o + rows(0, (t, -23, 8, 7 * len(t), ink), (b, 31, 8, 7 * len(b), ink)) + rows(-27, (l_, 3, 8, 6 * len(l_), ink)) + rows(27, (r, 3, 8, 6 * len(r), ink)), 48, 78, .88)


mi("Professional Fire Fighter", cross("#d8232e", INK, WHITE, ("A", "F", "F", "I"), WHITE) + circle(48, 78, 11.6, "#d8232e") + outline("Michigan", 48, 78, 16, WHITE), "PROFESSIONAL FIRE FIGHTER", 158, "#c8202e", size=9, x0=108, x1=270)
mi("Firefighter", cross("#f6f7f9", "#3a5aa8", "#3a5aa8", ("STATE", "", "1875", ""), "#c8202e") + circle(48, 78, 10, WHITE) + fit("badges.fire_helmet", 48, 78, w=15) + rows(48, ("FIREMEN'S", 66, 5, 22, "#c8202e"), ("ASSOCIATION", 93, 5, 26, "#c8202e")), "FIREFIGHTER", 116, "#c8202e", size=13, family=OLDSERIF, weight="500", x0=108, x1=270)
mi("Police Officers Association of Michigan", ring(48, 78, 37, "#8cc4e8", "#5fa8d8", "#f7e02c", "POAM", "THE CHOICE OF PROFESSIONALS", inner=28, size=7.4, rim="#f2d21c", sw=2, spans=(70, 190), body=outline("Michigan", 0, 3, 42, "#1f4a94")), "THE CHOICE OF PROFESSIONALS", 150, "#1f4f9c", size=9, family=NARROW, x0=108, x1=270)
mi("Alpha Phi Alpha", lambda k: g(greek.alpha_crest(k), 48, 80, .98), "ALPHA PHI ALPHA", 78, INK, size=8.4, y=131, more=lambda k: k.over(rows(151, ("FRATERNITY, INC.", 139, 7.4, 74), weight="500")), x0=108, x1=270)
mi("Delta Sigma Theta", fit("greek.delta_crest", 47, 80, h=62), "Delta Sigma Theta", 88, "#c8262e", size=10.4, family=OLDSERIF, weight="500", y=131, more=lambda k: k.over(rows(151, ("Sorority, Inc.", 141, 10, 60, "#c8262e"), family=OLDSERIF, weight="500")), x0=108, x1=270)
mi("Kappa Alpha Psi", rows(47, ("NORTHERN PROVINCE", 45, 5.4, 52, "#c8202e")) + fit("greek.kappa_crest", 47, 78, h=60), "Kappa Alpha Psi", 80, "#c8202e", size=10, family=NARROW, weight="800", y=130, more=lambda k: k.over(rows(151, ("Fraternity, Inc.", 141, 10, 70, "#c8202e"), family=NARROW, weight="800")), x0=108, x1=270)
mi("Phi Beta Sigma", ring(48, 78, 31, "#1f5a9c", "#eef2f8", WHITE, "PHI BETA SIGMA FRATERNITY", "INC.", inner=23, size=5.6, rim="#1f5a9c", spans=(240, 40), body=fit("greek.sigma_crest", 0, 0, h=38, c="#1f5a9c")), "PHI BETA SIGMA FRATERNITY, INC.", 152, "#1f4f94", size=8, x0=108, x1=270)
mi("Zeta Phi Beta", fit("greek.zeta_crest", 47, 80, h=64, c="#24489c"), "Zeta Phi Beta Sorority, Incorporated", 142, "#24489c", size=11, family=SCRIPT, weight="500", y=130, more=lambda k: k.over(rows(151, ("•Scholarship•Service•Sisterhood•Finer Womanhood•", 140, 6, 138, "#24489c"))), x0=108, x1=270)
