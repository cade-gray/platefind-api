"""Specialty plates of New Brunswick, Nova Scotia, Prince Edward Island and
Newfoundland and Labrador, drawn against each province's own images and
photographs of real plates (reference-images/<province>)."""

import math

import build_plate_svgs as bp
import dies
import fauna
import flora
import insignia as ins
import newengland as ne
from can import INK, RED, WHITE, aribbon, bands, cflag, circle, crown, ellipse, fd_cross, g, holes, lab, line, medic, mleaf, path, pol, poly, poppy, rect, rose
from kit import CONDENSED, SANS, SERIF, drawn, star
from newengland import blob

FRUTIGER = "Frutiger,'Myriad Pro','Segoe UI','Gill Sans',sans-serif"
ROMAN = "'Trajan Pro',Palatino,'Palatino Linotype',Georgia,serif"


def frame(k, c, x=4, w=1.4, r=10):
    k.over(rect(x, x, 300 - 2 * x, 150 - 2 * x, "none", r, stroke=c, sw=w))


# ------------------------------------------------------------ New Brunswick
NB = "New Brunswick"


def nb_mark(k, ship=RED, c="#1c5a48", hull="#2a6ab8", veteran=False):
    """The province's name in both languages under a small galley."""
    k.over(lab(122, 30, "New", 9, c, 17, SERIF, "500"), lab(173, 30, "Nouveau", 9, c, 34, SERIF, "500"), lab(151, 43, "Brunswick", 19, c, 90, SERIF, "700"), lab(151, 50, "CANADA", 6, c, 62, SERIF, "500", ls=5))
    if veteran:
        k.over(g(bp.galley(0, 0, 1, "#b8303a"), 134, 8, .2))
    else:
        k.over(path("M137 24C139 16 142 11 143 6C147 8 151 12 152 23C147 20 142 21 137 24Z", WHITE, stroke=ship, sw=1.6, join="round"), path("M141 13C145 12 148 14 151 17", "none", stroke=ship, sw=1.2), path("M136 27C141 24 148 30 155 27", "none", stroke=hull, sw=1.8, cap="round"))


def conservation(k, pic):
    k.face = "#fdfdfd"
    k.add(rect(0, 0, 300, 60, k.lin([(0, "#7fa8dc"), (.75, "#e6eff9"), (1, "#fdfdfd")])), path("M0 54C90 14 210 12 300 48V74H0Z", "#fdfdfd"))
    k.add(path("M0 50C90 12 210 10 300 40V53C210 22 90 20 0 53Z", "#f0b42c"), path("M80 27C160 12 240 22 300 42V47C230 26 160 20 80 27Z", "#f8d878"))
    nb_mark(k)
    r = "#a81f24"
    k.over(dies.fit("NNB" if k.slug.endswith("salmon") else dies.letters(k.slug), 15, 121, 53, 62, 8.6, r, .86), dies.fit(k.number(3), 180, 280, 53, 62, 8.6, r, .86))
    k.over(pic, lab(148, 139, "CONSERVATION", 13.6, "#1c5a48", 102, FRUTIGER, "700"))
    holes(k, ((61, 15), (240, 15), (61, 135), (240, 135)), "#1c4a3c", None, 6, 2.8)
    frame(k, "#1c6a50", .6, 1.4, 12)


@drawn(NB, "Conservation: Salmon")
def salmon(k):
    s, d = "#a8acb0", "#26282c"
    o = path("M17 -28C6 -32 -8 -22 -13 -6C-17 8 -12 20 2 26L-3 34L10 31L21 34L15 23C6 18 4 12 5 4C7 -8 12 -18 17 -28Z", s, stroke=d, sw=1.1, join="round")
    o += path("M17 -28C6 -32 -8 -22 -13 -6C-17 8 -12 20 2 26C-6 14 -8 2 -4 -8C0 -20 8 -26 17 -28Z", "#4a4e54") + path("M-12 -8L-20 0L-13 4Z", d) + path("M6 0L12 4L6 8Z", d) + path("M7 -14L13 -10L10 -5Z", d)
    o += "".join(circle(x, y, .9, d) for x, y in ((4, -24), (-2, -18), (-6, -10), (-8, -1), (-7, 8), (-3, 15), (0, -12), (-3, -4), (2, -18))) + circle(10, -25, 1.4, WHITE, stroke=d, sw=.8) + path("M17 -28L13 -23L15 -20", "none", stroke=d, sw=1)
    conservation(k, g(o, 150, 84))


@drawn(NB, "Conservation: Purple Violet")
def violet(k):
    o = path("M-6 6C-9 14 -9 22 -10 32", "none", stroke="#3a4a2a", sw=1.8) + path("M-10 4L-16 0L-14 8Z", "#5a7a3a")
    conservation(k, g(o + g(flora.violet("#8a4fc0", "#4a2478", "#b48ae0", "#fdfdfd"), 3, -5, 1.25, rotate=14), 150, 82))


@drawn(NB, "Conservation: Chickadee")
def chickadee(k):
    o = path("M-10 26V33M5 26V33M-14 33H-6M1 33H9", "none", stroke="#4a4038", sw=1.4) + path("M10 6C18 10 19 24 14 30L9 26Z", "#5a6470", stroke=INK, sw=.6)
    o += blob(((-10, -14), (-15, 0), (-14, 16), (-4, 26), (8, 24), (15, 10), (13, -8), (2, -18)), "#f4efe6", stroke="#8a8a88", sw=.8) + path("M-14 2C-16 14 -10 22 -5 25C-8 16 -9 8 -8 0Z", "#e0b070") + path("M13 -8C17 4 16 18 10 26C8 12 8 0 6 -8Z", "#8d97a4")
    o += blob(((-15, -20), (-8, -31), (4, -31), (13, -22), (13, -12), (0, -10), (-12, -13)), WHITE, stroke=INK, sw=.8) + path("M-16 -21C-12 -34 8 -35 14 -20C6 -23 -6 -24 -16 -21Z", INK) + path("M-13 -13C-6 -6 4 -6 9 -12C2 -14 -6 -15 -13 -13Z", INK) + path("M-15 -21L-21 -18L-15 -16Z", INK) + circle(-9, -21.6, 1.3, WHITE)
    conservation(k, g(o, 149, 83))


@drawn(NB, "Conservation: Deer")
def nb_deer(k):
    conservation(k, ne.put(fauna.buck_profile("#8a7a62", "#2c2620", "#b98a5a", "#6a4a2c", "#d8ccb4"), (0, 0, 80, 100), 150, 84, h=64))


@drawn(NB, "Veteran")
def nb_veteran(k):
    k.face = "#eef0f0"
    r = "#b01f34"
    nb_mark(k, c="#1f6a5c", veteran=True)
    n = k.number(4)
    k.over(g(poppy(33, "#c8202a"), 55, 82), dies.fit("W" + dies.letters(k.slug, 1), 99, 167, 49, 67, 9, r, .9), dies.fit(n[:3], 178, 282, 49, 67, 9, r, .88))
    k.over(lab(149, 130, "VETERAN / ANCIEN COMBATTANT", 11, r, 150, FRUTIGER, "600"))
    holes(k, ((61, 15), (241, 15), (66, 141), (231, 141)), "#2c3034", None, 5.4, 2.6)
    frame(k, "#c4c9c9")


@drawn("Newfoundland and Labrador", "Veteran")
def nl_veteran(k):
    b = "#24488c"
    k.face = "#fdfbfb"
    k.over(cflag(84, 10, 30, 15, wave=False), lab(173, 23, "VETERAN", 15, b, 91, SANS, "700"))
    k.over(g(poppy(27), 41, 65), dies.fit("V" + k.number(4), 76, 256, 34, 68, 7.8, b, .8))
    k.over(g(bp.pitcher_plant(0, 0, 1, flower="#d8502c", leaf="#4f8a3a"), 140, 104, .17), lab(149, 127, "Newfoundland", 13, "#4a5c80", 68, SERIF, "500"), lab(149, 139, "Labrador", 13, "#4a5c80", 44, SERIF, "500"))
    holes(k, ((66, 16), (238, 16), (60, 132), (232, 132)), "#3a3c44", None, 4.6, 2.6)
    frame(k, "#d8d4d6")


# -------------------------------------------------------------- Nova Scotia
NS, NB_ = "Nova Scotia", "#24489c"


def ns_name(k, c=NB_, y=32, x=151, w=156, size=22, family=ROMAN, weight="700", **kw):
    k.over(lab(x, y, "NOVA SCOTIA", size, c, w, family, weight, **kw))


def ns_plain(k, face="#fdfdfd", c="#c4c8d0", box=True):
    k.face = face
    frame(k, c, 5, 1.2, 8)
    if box:
        k.over(rect(249, 9, 39, 32, "none", 1, stroke="#c9ccd4", sw=1))
    holes(k, ((62, 15), (237, 15), (62, 134), (237, 134)), "#ffffff", "#b4b9c0", 3.4)


def ns_boxed(k, c):
    """The blue-edged base with a sticker corner at each side of the name."""
    k.face = "#fafbfd"
    frame(k, c, 5, 3, 8)
    k.over(path("M47 5V37Q47 42 42 42H5M253 5V37Q253 42 258 42H295", "none", stroke=c, sw=2.4))


@drawn(NS, "Acadian Flag")
def acadian(k):
    ns_plain(k)
    k.over(lab(150, 19, "NOVA SCOTIA", 10.6, NB_, 79, ROMAN, "700"), line(92, 22, 208, 22, NB_, .7), lab(150, 37, "NOUVELLE-ÉCOSSE", 16, NB_, 149, ROMAN, "700"))
    o, off = bands(15, 48, 77, 56, (("#1a4a9c", 1), ("#f4f5f7", 1), ("#dc1f2c", 1)), amp=.1, cycles=.95, phase=.45, edge="#a8adb4")
    k.add(ellipse(56, 111, 38, 3, "#c9ccd2", opacity=.6), o, star(30, 66 + off(.2), 7, "#f4d83a", rot=-10))
    k.over(dies.fit("FA" + dies.letters(k.slug, 1) + k.number(2), 106, 268, 47, 64, 7, "#2a50a8", .8))


@drawn(NS, "Buy Local")
def buy_local(k):
    ns_plain(k, c="#5c6066")
    b = "#143a80"
    ns_name(k, b, 31, 153, 156)
    o = circle(1.6, 2, 36, "#26282c", opacity=.75) + circle(0, 0, 36, WHITE, stroke="#8a8f98", sw=.8) + circle(0, 0, 32, "none", stroke=b, sw=.8) + circle(0, 0, 21, "none", stroke="#c4c9d2", sw=.8)
    f = rect(-14, -8, 28, 16, WHITE, stroke="#8a93a4", sw=.6) + path("M-14 -8L14 8M14 -8L-14 8", "none", stroke="#2a5ab0", sw=3.4) + path("M-4 -5H4V1C4 4 1 5 0 6C-1 5 -4 4 -4 1Z", "#f0c22c", stroke="#c8202c", sw=1)
    o += g(f, 0, -27, 1.05) + path("M-37 13L-32 -4L36 -22L39 -14L33 1L-34 20Z", WHITE) + lab(0, 8, "Select", 27, b, 68, "'Brush Script MT','Snell Roundhand',cursive", "700", rotate=-14)
    k.over(g(o + ins.arc_text("NOVA SCOTIA", 23, 166, 7, b, span=104, family=SANS, inside=True), 51, 78))
    k.over(dies.fit(dies.letters(k.slug) + k.number(2), 101, 272, 44, 68, 8, b, .82), lab(150, 139, "Buy Local", 18, b, 73, FRUTIGER, "700"))


@drawn(NS, "Conservation: Species at Risk")
def plover(k):
    b = "#1c34d0"
    ns_boxed(k, "#2a44c0")
    ns_name(k, b, 33, 152, 158)
    a, d = "#a08c70", "#3a3026"
    o = "".join(path(f"M{x} 62Q{x + l} 50 {x + l * 1.6} {y}", "none", stroke="#5a9a3a", sw=1.3) for x, l, y in ((36, -6, 46), (40, -3, 42), (44, 3, 44), (48, 6, 42), (52, 8, 48), (38, -9, 52)))
    o += path("M14 106C24 94 44 92 60 96C78 94 92 100 94 106C80 114 30 114 14 106Z", "#b98f64") + "".join(circle(x, y, .9, c) for x, y, c in ((24, 104, "#7a5a3c"), (36, 100, "#e0c098"), (50, 106, "#7a5a3c"), (66, 101, "#e0c098"), (78, 106, "#7a5a3c"), (44, 110, "#e0c098")))
    o += path("M46 86L42 101L37 102M56 85L60 97L66 99", "none", stroke="#d8702c", sw=2)
    o += path("M17 74C28 66 44 60 58 62C62 54 74 54 79 62L82 68C80 76 74 78 70 82C62 90 44 88 34 82C28 78 22 76 17 74Z", "#f6f3ec", stroke=d, sw=.9) + path("M17 74C30 66 44 60 58 62C66 66 66 74 58 78C46 82 30 78 17 74Z", a, stroke=d, sw=.7) + path("M17 74L34 72L30 78Z", d) + path("M60 62C64 54 76 54 79 62C72 61 66 62 60 64Z", a) + path("M59 68C64 74 72 76 76 72L74 78C66 80 60 76 57 72Z", d) + path("M80 64L87 68L80 70Z", "#e08a2c", stroke=d, sw=.5) + path("M85 67L87 68L85 69Z", d) + circle(75, 65, 1.3, INK)
    k.add(o)
    k.over(dies.fit("B" + k.number(4), 108, 274, 47, 63, 8, b, .8), lab(151, 129, "Conservation - Species at Risk", 12, b, 192, FRUTIGER, "500"))
    holes(k, ((59, 14), (238, 14), (59, 137), (238, 137)), "#ffffff", "#c4c8d4", 5.4, 2.6)


@drawn(NS, "Gaelic")
def gaelic(k):
    ns_plain(k)
    ns_name(k, y=30, x=152, w=164)
    b = NB_
    def arc(r, a0, a1, w):
        n = 26
        out, inn = [], []
        for i in range(n + 1):
            a = a0 + (a1 - a0) * i / n
            t = w * max(0, math.sin(math.pi * i / n)) ** .5
            out.append(pol(r + t / 2, a))
            inn.append(pol(r - t / 2, a))
        return poly(out + inn[::-1], b)
    o = arc(35, -115, 95, 4.6) + arc(35, 100, 238, 5.4) + arc(28, 60, 262, 5) + arc(28, -92, 52, 4.4) + arc(22, 150, 330, 3.4)
    fish = path("M17 -9C10 -20 -8 -20 -15 -6C-20 6 -12 18 2 18C8 18 13 15 14 10L15 2L20 -2L6 -1L2 3L9 5C9 10 4 12 0 11C-7 9 -9 1 -4 -5C2 -10 10 -8 17 -9Z", b) + circle(9, -12, 1.2, WHITE) + path("M4 -15C5 -12 4 -9 2 -8M-3 -17L2 -22L3 -16Z", b, stroke=WHITE, sw=.8)
    k.over(g(o + fish, 53, 79), dies.fit(dies.letters(k.slug) + k.number(2), 102, 269, 48, 63, 7.4, "#2a50a8", .8), lab(150, 137, "ALBA NUADH", 19, b, 153, ROMAN, "600"))


@drawn(NS, "Mi'kmaw")
def mikmaw(k):
    c = "#2a2c30"
    ns_plain(k, "#d3dae6", "#aeb8ca")
    ns_name(k, y=31, x=151, w=152, family=SANS, weight="700")
    def seg(x1, y1, x2, y2):
        n = max(3, int(math.hypot(x2 - x1, y2 - y1) / 5))
        dx, dy = (y1 - y2) / math.hypot(x2 - x1, y2 - y1) * 1.3, (x2 - x1) / math.hypot(x2 - x1, y2 - y1) * 1.3
        o = path(f"M{x1 + dx:.1f} {y1 + dy:.1f}L{x2 + dx:.1f} {y2 + dy:.1f}M{x1 - dx:.1f} {y1 - dy:.1f}L{x2 - dx:.1f} {y2 - dy:.1f}", "none", stroke=c, sw=.7)
        return o + "".join(circle(round(x1 + (x2 - x1) * (i + .5) / n, 1), round(y1 + (y2 - y1) * (i + .5) / n, 1), .5, c) for i in range(n))
    o = ellipse(0, 0, 39, 35, "none").replace("/>", f' stroke="{c}" stroke-width=".9"/>') + ellipse(0, 0, 36.4, 32.4, "none").replace("/>", f' stroke="{c}" stroke-width=".9"/>') + "".join(circle(round(37.7 * math.cos(i * .14), 1), round(33.7 * math.sin(i * .14), 1), .5, c) for i in range(45))
    o += seg(-37, -8, 37, -6) + seg(-34, 13, 36, 9) + seg(-15, -30, -4, 32) + seg(16, -30, 6, 32) + seg(-26, -23, 22, 26) + seg(28, -21, -20, 27)
    o += circle(1, 2, 7, "#d3dae6", stroke=c, sw=1) + circle(1, 2, 4, "none", stroke=c, sw=.8) + path("M-3 -1L5 5M5 -1L-3 5", "none", stroke=c, sw=.8)
    o += "".join(path(f"M{x - 2.6} {y - 1}L{x + 2.6} {y + 1}M{x + 1} {y - 2.6}L{x - 1} {y + 2.6}", "none", stroke=c, sw=1.4) for x, y in ((0, -23), (-24, -15), (-28, 2), (-25, 17), (0, 25), (22, 19), (29, 2), (24, -14)))
    k.over(g(o, 59, 76), dies.fit("KRW" + k.number(2), 119, 287, 47, 64, 7, "#2a4a9c", .8))
    k.over(lab(119, 138, "MI'KMA'KI", 17, NB_, 90, SANS, "800"), lab(200, 130, "LAND OF THE", 7.6, NB_, 58, SANS, "700"), lab(200, 138, "MI'KMAQ", 7.6, NB_, 40, SANS, "700"))


@drawn(NS, "Support Our Troops")
def ns_troops(k):
    k.face = k.lin([(0, "#5a9ad4"), (.35, "#c4d8e4"), (.6, "#f4e4cc"), (.8, "#f0c49c"), (1, "#e8b088")])
    d = "#12302e"
    fl = path("M0 0H84C70 10 66 26 62 40C40 34 22 44 0 52Z", "#f4f6fa") + path("M-6 -8L40 34L58 44L66 34L20 -10ZM62 -8L0 60H-10V40L46 -8Z", "#2a62b4", opacity=.92) + path("M14 8L42 6C46 18 44 30 34 36C22 34 12 22 14 8Z", "#f2cc2c", stroke="#c8202c", sw=2) + path("M22 14C26 10 32 10 36 14C34 20 38 22 36 28C30 30 24 26 24 20Z", "none", stroke="#c8202c", sw=2.4)
    k.add(ne.clip(k, fl, "M0 0H86C70 12 64 28 62 42C40 36 20 46 0 54Z"), path("M0 112C40 118 80 122 120 118C160 112 200 116 300 112V150H0Z", d))
    for x, cap in ((20, "M-7 2C-8 -4 7 -5 8 1L9 4H-8Z"), (43, "M-6 3C-8 -4 4 -6 8 -1L7 3Z"), (67, "M-8 5C-9 -5 9 -5 8 5L10 7H-10Z")):
        k.add(g(path(cap, d) + ellipse(0, 6.4, 5, 6.4, d) + path("M-3 11H3L4 14C9 15 11 18 11 24V40L9 42V62H1L0 46L-1 62H-9V42L-11 40V24C-11 18 -9 15 -4 14Z", d), x, 51, .98))
    k.add(line(60, 74, 82, 92, d, 3))
    ns_name(k, "#1f4f9c", 28, 151, 152, 20, SANS, "700")
    k.over(dies.fit("AHR" + k.number(2), 84, 250, 47, 63, 7, "#1a4a94", .8), g(aribbon(70, "#f0b83a", "#a87818", 17, True, "Support Our Troops"), 271, 104))
    k.over(lab(150, 137, "SUPPORT OUR TROOPS", 14, WHITE, 153, SANS, "800"), circle(62, 134, 3.2, WHITE), circle(237, 134, 3.2, WHITE), circle(62, 15, 3.2, WHITE), circle(237, 15, 3.2, WHITE))
    frame(k, WHITE, 2.6, 4.6)


@drawn(NS, "Veteran")
def ns_veteran(k):
    b = "#1a70b4"
    ns_boxed(k, b)
    k.add(ellipse(58, 78, 50, 34, k.rad([(0, "#8fc0ea"), (.6, "#c4dff4"), (1, "#c4dff4", 0)])))
    ns_name(k, b, 37, 152, 162, 23)
    k.over(cflag(24, 57, 63, 36, amp=.09, phase=.3, pole="#6a9cc4"), dies.fit(dies.letters(k.slug) + k.number(2), 97, 288, 51, 65, 8, b, .82), lab(152, 137, "Veteran", 18, b, 74, FRUTIGER, "700"))


def ns_service(k, c, word, mark, stackd, chars, face="#ece9e2"):
    k.face = face
    f = "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif"
    ns_name(k, c, 34, 150, 152, 18, f, "600")
    k.over(g(mark, 47, 76), dies.fit(chars, 92, 232, 47, 61, 7, c, .8), lab(149, 130, word, 16, c, 134, f, "600"))
    ne.stack(k, stackd, 256, 47, 108, 15, 3.2, c)


@drawn(NS, "Firefighter")
def ns_fire(k):
    b = "#1f44b8"
    ns_service(k, b, "FIREFIGHTER", fd_cross(31, b, "#ece9e2"), "FF", dies.letters(k.slug) + k.number(1))
    k.over(path("M42 5V33Q42 38 37 38H5M250 5V33Q250 38 255 38H295", "none", stroke=b, sw=2))
    frame(k, b, 4.6, 2.2, 8)
    holes(k, ((58, 13), (237, 13), (58, 136), (240, 136)), "#3a3c40", None, 5.4, 2.6)


@drawn(NS, "Volunteer Firefighter")
def ns_volunteer(k):
    r = "#c43444"
    ns_service(k, r, "VOLUNTEER", fd_cross(30, r, "#ece9e2"), "VFF", dies.letters(k.slug) + k.number(1))
    frame(k, "#cfcac0", 5, 1.6)
    holes(k, ((62, 15), (238, 15), (62, 137), (238, 137)), "#4a4c50", None, 3)


@drawn(NS, "Volunteer Ground Search and Rescue")
def ns_search(k):
    r = "#b8262e"
    ns_service(k, r, "VOLUNTEER", rose(27, r, "#ece9e2"), "SAR", dies.letters(k.slug) + k.number(1))
    frame(k, "#cfcac0", 5, 1.6)
    holes(k, ((62, 15), (238, 15), (62, 137), (238, 137)), "#4a4c50", None, 3)


def ns_retired(k, c, mark, word, w, x, mx, x0):
    ns_plain(k, "#d3d9e2", "#9aa2b0")
    ns_name(k, c, 33, 150, 156, 18, "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif", "700")
    k.over(g(mark, mx, 78), dies.fit(dies.letters(k.slug) + k.number(2), x0, x0 + 166, 46, 63, 8, c, .82), lab(x, 126, word, 12.6, c, w, "'DIN Alternate','Barlow','Helvetica Neue',Arial,sans-serif", "600"))


@drawn(NS, "Retired Volunteer Firefighter")
def ns_retired_fire(k):
    c = "#cf2a32"
    ns_retired(k, c, fd_cross(30.5, c, "#d3d9e2"), "RETIRED VOLUNTEER FIREFIGHTER", 236, 151, 63, 103)


@drawn(NS, "Retired Volunteer Ground Search and Rescue")
def ns_retired_search(k):
    c = "#dc3c48"
    ns_retired(k, c, rose(27, c, "#d3d9e2"), "RETIRED VOLUNTEER SEARCH AND RESCUE", 268, 149, 54, 102)


# ----------------------------------------------------- Prince Edward Island
PE = "Prince Edward Island"
PEG = "#0b7a4e"
DIN = "'DIN Alternate','Barlow','Helvetica Neue',Arial,sans-serif"


def island_shield():
    """The Island's shield: a gold lion on red over an oak and three saplings; 48 wide, 60 tall."""
    d, y = "M-24 -30H24V6C24 18 12 26 0 30C-12 26 -24 18 -24 6Z", "#f0c02c"
    o = path(d, WHITE) + path("M-24 -30H24V-10H-24Z", "#c8202c")
    o += path("M-19 -14C-17 -18 -15 -20 -16 -23C-15 -27 -10 -28 -8 -25L-7 -21C0 -23 8 -22 13 -21C17 -23 17 -27 20 -27C21 -24 19 -20 16 -18L17 -13H14L12 -17C6 -16 0 -16 -5 -17L-7 -13H-10L-11 -17L-15 -13Z", y, stroke="#5a1a0c", sw=.8) + circle(-12, -24, .8, "#5a1a0c")
    o += path("M-20 14C-10 9 12 9 20 14C16 19 8 23 0 23C-8 23 -16 19 -20 14Z", "#7fae6c") + rect(8, 4, 2.6, 9, "#7a4a2c") + blob(((9, -8), (16, -5), (17, 2), (11, 6), (4, 5), (1, 0), (4, -6)), "#3f8a50", stroke="#1f4a2c", sw=.8)
    o += "".join(rect(x - .7, 5, 1.4, 8, "#7a4a2c") + blob(((x, -3), (x + 3, 1), (x + 2, 6), (x - 2, 6), (x - 3, 1)), "#4f9a5c", stroke="#1f4a2c", sw=.7) for x in (-14, -9, -4))
    return o + path(d, "none", stroke="#2c2a28", sw=1.6)


def pe(k, c=PEG, face="#fdfdfd", foot=None, fw=None, fc=None, flag=True, ink=None, crest=(151, 74, 42), fx=152):
    """The bordered base: name at the top, shield in the number, flag at the left foot."""
    k.face = face
    ink = ink or c
    frame(k, c if face != c else WHITE, 6, 3 if face != c else 1.6, 9)
    k.over(lab(149, 32, "PRINCE EDWARD ISLAND", 16, ink, 188, DIN, "700"), rect(251, 11, 38, 26, "none", 1, stroke="#c9ced0" if face != c else WHITE, sw=.9))
    if crest:
        x, y, s = crest
        k.over(g(island_shield(), x, y, round(s / 60, 3)))
    if flag:
        k.over(cflag(17, 117, 29, 14.5, wave=False))
    if foot:
        k.over(lab(fx, 131, foot, 17, fc or ink, fw, DIN, "700"))
    holes(k, ((62, 15), (238, 15), (62, 135), (238, 135)), "#ffffff", "#a4aaa8" if face != c else None, 3.4)


@drawn(PE, "Electric Vehicle")
def pe_ev(k):
    c = "#174a36"
    pe(k, c, c, "ELECTRIC VEHICLE", 150, WHITE, ink=WHITE)
    k.over(dies.fit(k.number(3), 14, 112, 43, 65, 7.6, WHITE, .82), dies.fit(k.number(4)[-1] + "EV", 190, 288, 43, 65, 7.6, WHITE, .82))


@drawn(PE, "Canada's Food Island")
def food_island(k):
    pe(k, flag=False)
    k.over(dies.fit(k.number(3), 12, 110, 41, 67, 7, PEG, .82), dies.fit(dies.letters(k.slug), 190, 289, 41, 67, 7, PEG, .82))
    k.over(lab(145, 123, "Canada's", 16, PEG, 65, "'Snell Roundhand','Brush Script MT',cursive", "700"), mleaf(187, 118, 16, RED), lab(149, 138, "FOOD ISLAND", 14.6, INK, 86, SANS, "800"), lab(171, 142.6, "PRINCE EDWARD ISLAND", 3.8, PEG, 45, SANS, "700"))


@drawn(PE, "Mi'kmaq")
def pe_mikmaq(k):
    t = "#0f5e60"
    k.face = "#dfe5ef"
    frame(k, "#1a7468", 5, 2.4, 9)
    k.over(lab(147, 25, "EPEKWITK", 18, t, 84, CONDENSED, "800"), lab(147, 35, "HOME OF THE MI'KMAQ", 7, t, 66, DIN, "800"), rect(248, 10, 40, 26, "none", 1, stroke="#c4ccd6", sw=.9))
    k.over(dies.fit(k.number(3), 13, 110, 42, 63, 7, t, .82), dies.fit(dies.letters(k.slug), 189, 288, 42, 63, 7, t, .82))
    s = "M138 43C142 54 141 72 137 82C133 92 124 99 118 97C113 93 121 86 132 84C148 80 162 82 172 88C184 95 183 104 175 102C166 100 161 90 158 80C156 70 158 54 164 43M140 59C132 63 119 60 118 53C119 47 131 47 139 61M158 63C160 50 170 45 172 50C173 56 164 61 158 60"
    k.over(path(s, "none", stroke=INK, sw=2.8, cap="round", join="round"))
    k.over(cflag(17, 116, 27, 14, wave=False), lab(153, 128, "PRINCE EDWARD ISLAND", 11.4, t, 148, DIN, "700"), g(island_shield(), 270, 125, .4))
    holes(k, ((56, 15), (234, 15), (62, 135), (238, 136)), "#eef1f6", "#a4aab4", 3.2)


@drawn(PE, "Veteran")
def pe_veteran(k):
    c = "#1f6a38"
    k.face = "#fdfdfd"
    frame(k, "#cfd4d2", 3, 1.2)
    k.over(lab(150, 37, "Prince Edward Island", 23, c, 282, "Garamond,'Palatino Linotype',Palatino,Georgia,serif", "700", ls=1), dies.fit(dies.letters(k.slug, 2) + k.number(1), 11, 110, 45, 66, 7.6, c, .84), dies.fit(k.number(4)[1:], 190, 290, 45, 66, 7.6, c, .84))
    k.over(cflag(125, 59, 53, 34, amp=.12, phase=.2), mleaf(25, 130, 29, RED), g(poppy(9.4), 31, 133), lab(149, 139, "Veteran", 22, c, 102, SANS, "700"))
    holes(k, ((59, 10), (240, 10), (59, 137), (240, 137)), "#ffffff", "#b4bab6", 3.4)


def heritage(k, sub=None, house=True):
    """The 2013 base: sepia shading, maple leaves, flags in the lower corners."""
    k.face = k.lin([(0, "#cfc4b2"), (.28, "#ece7de"), (.5, "#fdfdfc"), (.72, "#efe9e0"), (1, "#cdbfa9")])
    if house:
        s, d, m = "#cbbba0", "#4a3c30", "#a08c70"
        o = path("M4 28L42 48V136H4Z", s, stroke=d, sw=.8) + path("M4 28L42 48V53L4 34Z", m) + path("M42 48L62 50V136H42Z", "#7a6650")
        o += "".join(poly(((x, 44 + x * .5 + dy), (x + 7, 47.5 + x * .5 + dy), (x + 7, 59.5 + x * .42 + dy), (x, 57 + x * .42 + dy)), d) for x in (8, 19, 30) for dy in (0, 26, 52))
        o += path("M44 56L70 47L79 59V66L45 66Z", s, stroke=d, sw=.9) + path("M50 61L69 52L75 61Z", m) + "".join(rect(x, 66, 4.4, 47, "#e6dac4", stroke=d, sw=.6) for x in (47, 55.4, 63.6, 72)) + rect(45, 112, 35, 4, s, stroke=d, sw=.6) + "".join(rect(x, 116, 5, 24, m, stroke=d, sw=.6) for x in (46, 56, 66, 74)) + path("M45 116H80V140H45Z", d, opacity=.35)
        k.add(o)
    k.add("".join(mleaf(x, y, w, "#d8202c", rotate=a) for x, y, w, a in ((15, 12, 8, -10), (34, 15, 12, 12), (49, 24, 6.6, 0), (34, 32, 11, -8), (62, 34, 17, 14))))
    k.add(path("M4 108C30 124 60 136 96 144V150H4Z", "#f8f6f4"), path("M4 108C14 116 24 121 32 126L18 150H4Z", RED), ne.clip(k, mleaf(54, 148, 34, RED, rotate=8), "M20 116L96 144V150H16Z"), path("M96 146L74 139L70 150H100Z", RED))
    k.add(path("M206 150C236 140 270 124 298 108V150Z", "#f6f2ec"), path("M206 150C236 140 270 124 298 108V134C276 136 250 142 232 150Z", "#d8202c"), path("M226 147C242 140 250 143 262 134C272 131 284 126 297 118M240 148C256 142 270 140 284 131", "none", stroke="#f0c02c", sw=3.2, cap="round"), path("M252 150C256 143 270 142 280 150Z", "#1f7a3c"))
    c = "#2c2622"
    k.over(lab(154, 27 if sub else 26, "Prince Edward Island", 13.4, c, 130, SERIF, "500"))
    if sub:
        k.over(lab(154, 41, sub, 13.4, c, 95, SERIF, "600"))
    k.over(lab(130, 128, "Birthplace", 14, c, 71, SERIF, "500", stroke="#f6f2ec", sw=1.6), lab(175, 128, "of", 10, c, 10, SERIF, "500", style="italic"), lab(154, 141.4, "Confederation", 14, c, 97, SERIF, "500", stroke="#f6f2ec", sw=1.6))
    holes(k, ((63, 15), (237, 15), (63, 135), (237, 135)), "#fdfdfc", "#a89c8a", 3.4)
    frame(k, "#fbfaf7", 2.4, 4)


def pe_nature(k, pic):
    heritage(k, "Conservation")
    k.over(dies.fit(dies.letters(k.slug), 103, 203, 48, 63, 8, "#1b1a1c", .82), pic)


@drawn(PE, "Conservation: Trout")
def pe_trout(k):
    d = "#3a3a2c"
    o = path("M-38 -3C-30 -12 -10 -15 10 -12L28 -7L38 -14C36 -6 37 2 39 10L28 3C10 10 -16 14 -30 7C-34 5 -37 2 -38 -3Z", "#5f8474", stroke=d, sw=.9) + path("M-37 0C-20 6 8 6 28 1C10 10 -16 14 -30 7C-34 5 -37 3 -37 0Z", "#d86a3c")
    o += path("M-6 -14L2 -23L10 -20L8 -12Z", "#a89a5a", stroke=d, sw=.8) + path("M-20 9L-16 17L-9 10ZM4 9L8 16L14 7ZM18 5L24 11L26 3Z", "#d8502c", stroke=d, sw=.7) + path("M28 -7L38 -14C36 -6 37 2 39 10L28 3Z", "#b8703c", stroke=d, sw=.8)
    o += "".join(circle(x, y, 1, c) for x, y, c in ((-18, -7, "#f0dc8a"), (-10, -9, "#f0dc8a"), (-2, -7, "#f0dc8a"), (6, -9, "#f0dc8a"), (14, -6, "#f0dc8a"), (22, -4, "#f0dc8a"), (-13, -3, "#e0483a"), (-4, -2, "#e0483a"), (6, -3, "#e0483a"), (16, -1, "#e0483a"))) + circle(-31, -4, 1.7, INK) + path("M-37 1L-30 2M-26 -9C-23 -4 -23 2 -26 6", "none", stroke=d, sw=.9)
    pe_nature(k, g(o, 254, 78))


@drawn(PE, "Conservation: Fox")
def pe_fox(k):
    c, d, w = "#b8702c", "#2a2018", "#f0e6d6"
    o = path("M14 -14C28 -14 38 0 41 14C34 18 24 10 18 -2Z", "#a8703a", stroke=d, sw=.6) + path("M36 6C40 10 41 13 41 15C36 16 32 13 30 10Z", "#4a3a2c")
    o += path("M-8 0L-15 14L-12 15L-3 3ZM-14 -2L-26 9L-23 12L-8 5ZM10 0L6 16H10L16 2ZM16 -4L24 14H28L22 -6Z", d)
    o += path("M-26 -18C-18 -16 -10 -18 0 -18C10 -19 18 -18 22 -10C24 -2 20 4 14 4C4 2 -6 6 -14 4C-20 2 -22 -4 -26 -8Z", c, stroke=d, sw=.7) + path("M-22 -4C-12 2 0 0 10 2C2 6 -8 6 -14 4C-18 2 -20 0 -22 -4Z", w)
    o += path("M-25 -21L-28 -28L-22 -23ZM-31 -21L-36 -27L-28 -24Z", d) + path("M-24 -20C-28 -25 -34 -24 -35 -19L-40 -11C-40 -9 -37 -8 -34 -9L-24 -7Z", c, stroke=d, sw=.7) + path("M-40 -11L-35 -14L-29 -10L-33 -8Z", w) + circle(-39.6, -11, 1.3, d) + circle(-33, -17, 1, d)
    pe_nature(k, g(o, 252, 81))


@drawn(PE, "Conservation: Goose")
def pe_goose(k):
    b, d = "#8a7860", "#1c1b1c"
    o = path("M-2 20L-1 30L-6 31H4M8 19L8 29L3 30H13", "none", stroke=d, sw=2) + path("M30 14C20 4 6 -2 -4 0C-14 2 -17 10 -10 17C-2 23 14 22 22 17Z", b, stroke=d, sw=.8) + path("M32 15L18 12L22 18Z", d) + path("M-14 8C-10 16 0 20 10 20C2 24 -10 20 -14 14Z", "#ded2bc") + path("M0 6C10 4 20 8 28 13M2 11C10 9 18 12 24 15", "none", stroke="#c9b898", sw=1.3)
    o += path("M-15 9C-20 -4 -14 -18 -16 -26C-18 -34 -30 -32 -28 -26L-34 -25L-28 -22C-22 -20 -24 -8 -22 4C-20 8 -17 10 -15 9Z", d) + path("M-20 -26C-18 -30 -22 -32 -24 -29C-24 -25 -21 -22 -19 -22Z", WHITE)
    pe_nature(k, g(o, 254, 81))


@drawn(PE, "Conservation: Blue Jay")
def pe_jay(k):
    b, d, w = "#4a7ac0", "#1c2844", "#eef1f4"
    o = path("M-4 14L-2 20L-10 21M4 14L8 19L2 21", "none", stroke="#33363c", sw=1.4) + path("M10 0L42 4L42 7L12 10Z", b, stroke=d, sw=.7) + "".join(line(x, 3, x - 1, 7.6, d, 1.1) for x in (18, 23, 28, 33, 38))
    o += path("M-24 -4C-24 6 -14 15 0 15C10 14 16 8 14 2C6 -4 -8 -8 -18 -10Z", w, stroke="#8a93a4", sw=.7) + path("M-18 -8C-6 -10 8 -4 18 4C10 12 -4 8 -12 2Z", b, stroke=d, sw=.8) + path("M-8 0C0 -1 8 2 14 5M-4 5C2 5 6 6 10 7", "none", stroke=w, sw=1.6) + path("M-4 -3L-2 3M3 -2L4 4M9 1L9 6", "none", stroke=d, sw=1)
    o += path("M-24 -5C-32 -8 -34 -16 -28 -20L-24 -26C-16 -24 -12 -16 -16 -8Z", b, stroke=d, sw=.8) + path("M-31 -10C-28 -14 -22 -14 -18 -9C-20 -3 -27 -4 -31 -10Z", w) + path("M-26 -5C-22 -1 -16 -3 -15 -10", "none", stroke=d, sw=1.8) + path("M-31 -14L-38 -11L-31 -9Z", "#26282c") + circle(-27, -15, 1.3, INK)
    pe_nature(k, g(o, 254, 74, .98))


@drawn(PE, "Conservation: Lady Slipper")
def pe_slipper(k):
    gr, dk = "#5fae3a", "#2f7a24"
    o = path("M4 30C4 10 6 -4 7 -14", "none", stroke="#4f9a30", sw=2) + path("M3 31C-14 22 -18 4 -14 -8C-4 -2 6 12 3 31Z", gr, stroke=dk, sw=.8) + path("M2 28C-6 16 -10 6 -13 -6", "none", stroke=dk, sw=.8)
    o += path("M7 -22C4 -28 6 -36 14 -38C16 -32 14 -26 10 -21ZM8 -22C0 -26 -8 -22 -12 -14C-4 -13 4 -16 9 -20ZM10 -22C18 -26 26 -22 27 -14C20 -14 13 -17 9 -20Z", "#6a4a2c", stroke="#3a2a18", sw=.7) + path("M7 -20C0 -14 1 -2 9 0C18 0 21 -10 14 -18C12 -20 9 -21 7 -20Z", "#f0a8c8", stroke="#b8587c", sw=.9) + path("M10 -17C12 -12 12 -6 10 -2M6 -14C5 -10 6 -6 8 -3", "none", stroke="#d87aa0", sw=.8)
    pe_nature(k, g(o, 252, 80))


@drawn(PE, "Paramedic")
def pe_paramedic(k):
    pe(k, foot="PARAMEDIC", fw=93, fc="#2c2f80", crest=(133, 75, 31), fx=151)
    k.over(dies.fit(k.number(3), 16, 111, 42, 65, 7.4, PEG, .84), dies.fit(dies.letters(k.slug, 2), 157, 216, 42, 65, 7.4, PEG, .86), g(medic(25, "#b02a34", "#2c2f80", WHITE, -.55), 263, 80))


@drawn(PE, "Amateur Radio")
def pe_radio(k):
    pe(k, foot="AMATEUR RADIO", fw=132, crest=None, fx=152)
    k.over(dies.fit("VY2" + dies.letters(k.slug, 2), 66, 238, 42, 65, 7.6, PEG, .82))


def pe_service(k, mark, n, end):
    heritage(k, house=False)
    b = "#1b1a1c"
    k.over(mark, dies.fit(n, 84, 147, 48, 63, 7.6, b, .86), dies.fit(end, 189, 288, 48, 63, 7.6, b, .84))
    arms = path("M-9 10H9L6 6H-6Z", "#1f6a4c") + path("M-3.6 -3H3.6V3C3.6 6 1 7 0 8C-1 7 -3.6 6 -3.6 3Z", WHITE, stroke="#1f3a2c", sw=.6) + path("M-3.6 -3H3.6V-.6H-3.6Z", "#c8202c") + path("M-9 8L-7 0L-4.4 1V8ZM9 8L7 0L4.4 1V8Z", "#24302c") + path("M-3 -5L0 -10L3 -5Z", "#1f8a8a")
    k.over(g(arms, 168, 79, 1.35))


@drawn(PE, "Canadian Coast Guard Auxiliary")
def pe_ccga(k):
    b = "#1f4f9c"
    o = ellipse(0, 0, 15.6, 21, WHITE) + ne.clip(k, rect(0, -22, 17, 44, b), "M0 -19A13.6 19 0 0 1 0 19Z") + "".join(circle(round(15.4 * math.cos(i * math.pi / 14), 1), round(20.8 * math.sin(i * math.pi / 14), 1), 1, WHITE, stroke="#4a5264", sw=.6) for i in range(28))
    o += mleaf(-6.6, 0, 11, RED) + "".join(path(f"M3 {y}C5 {y - 4} 9 {y - 3} 11 {y - 1}L12 {y + 2}C9 {y + 1} 5 {y + 3} 3 {y}Z", WHITE) for y in (-6, 6)) + crown(0, -21, 22, "#d8a83a", "#d8202c", "#5a1a1c")
    o += path("M-21 21L-16 23C-8 28 8 28 16 23L21 21L20 28L16 29C8 33 -8 33 -16 29L-20 28Z", WHITE, stroke="#33363c", sw=.9) + lab(0, 29.6, "AUXILIARY", 3.6, INK, 24, SERIF, "700")
    pe_service(k, g(o, 45, 81), k.number(2), k.number(3)[-1] + "CG")


@drawn(PE, "Ground Search and Rescue")
def pe_gsr(k):
    pe_service(k, g(rose(26, INK, "#f6f3ee"), 48, 79), k.number(2), "GSR")


@drawn(PE, "Volunteer Firefighter")
def pe_vff(k):
    pe_service(k, g(fd_cross(30.5, INK, "#f6f3ee"), 46, 79), k.number(2), k.number(3)[-1] + "FF")
