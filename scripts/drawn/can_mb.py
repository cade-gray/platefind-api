"""Manitoba's specialty plates: the shared "Friendly Manitoba" header and the
19 designs on Manitoba Public Insurance's pages (reference-images/manitoba)."""

import random

import dies
import motifs
import newengland as ne
import sports
from can import INK, RED, WHITE, aribbon, cflag, circle, ellipse, florian, g, lab, line, medic, mleaf, path, pen, poly, poppy, rect
from kit import CONDENSED, SANS, SERIF, drawn
from newengland import blob

MB = "Manitoba"
HAND = "'Brush Script MT','Segoe Script',cursive"
SLAB_ = "Rockwell,'Roboto Slab',Georgia,serif"
NAME = "'Palatino Linotype',Palatino,Georgia,serif"


def mb(design):
    return drawn(MB, design)


def bison(x, y, s=1, c=INK, eye=WHITE):
    """The province's bison, head low and facing left; 52 wide, 32 tall."""
    o = path("M1 14C2 8 6 4 11 5C15 0 21 -1 26 3C32 7 41 5 47 9C52 13 52 20 51 27L48.6 21L47 18C47 22 49 27 49 32H45.6L43 24C38 22 32 24 28 23L27 31H23.6L22.6 24L19 23L17.6 30H14.6L14.4 22C11 23 8 22 6 19C4 20 1 18 1 14Z", c)
    return g(o + path("M7 6C5 4 5 2 6.4 .6C7 3 9 3.6 11 5Z", c) + circle(6.6, 11.6, .8, eye), x, y, s)


def header(k, c=INK, name=INK, buff=INK, leaf=RED, friendly=True):
    x = 171 if friendly else 150
    if friendly:
        k.over(lab(99, 34, "Friendly", 26, c, 62, HAND, "400", rotate=-7))
    k.over(lab(x, 33, "Manitoba", 32, name, 91, NAME, "700"), mleaf(x + 7, 10.4, 8, leaf), bison(253, 10, .62, buff, "#ffffff" if buff == INK else INK))


def base(k, chars, c=INK, x0=88, x1=286, y=46, h=62, s=7.8, border="#c9ced4", **kw):
    header(k, **kw)
    k.over(dies.fit(chars, x0, x1, y, h, s, c, .78))
    if border:
        k.over(rect(4, 4, 292, 142, "none", 10, stroke=border, sw=1.2))


def foot(k, body, c=INK, size=13, w=None, y=133, x=156, family=SANS, weight="700", **kw):
    k.over(lab(x, y, body, size, c, w, family, weight, **kw))


def fade(k, x0, c, stops=((0, 0), (1, 1)), y=0, h=150, w=None, down=False):
    """A colour coming in from the left edge x0 (or from the top y)."""
    f = k.lin([(o, c, a) for o, a in stops], *(("0", "0", "0", "1") if down else ()))
    return rect(x0, y, w or 300 - x0, h, f)


@mb("Veteran")
def veteran(k):
    k.face = "#fdfdfb"
    k.add("".join(path(f"M{x - w} 120L{x} {y}L{x + w} 120Z", c) for x, y, w, c in ((6, 52, 12, "#4a9a78"), (22, 66, 11, "#2f8262"), (38, 80, 9, "#5aa884"), (294, 52, 12, "#4a9a78"), (278, 66, 11, "#2f8262"), (262, 80, 9, "#5aa884"))))
    k.add(path("M0 112C70 106 120 118 170 110C220 104 260 112 300 108V130H0Z", "#a8d4ec"), path("M0 124C80 116 210 130 300 118V150H0Z", "#ecbe50"))
    k.add("".join(line(x, 150, x + 3, 134 + x % 5, "#c08a2a", 1.2) for x in range(4, 300, 9)))
    k.over(cflag(86, 14, 33, 16), lab(171, 34, "Manitoba", 32, "#1b4f94", 91, NAME, "700"), mleaf(178, 11.4, 8, RED), bison(253, 10, .62))
    k.over(dies.fit(dies.letters(k.slug), 18, 128, 42, 64, 8.4, "#17246a", .82), dies.fit(k.number(3), 170, 284, 42, 64, 8.4, "#17246a", .82), g(poppy(19), 149.5, 74))
    foot(k, "VETERAN", "#1b4f94", 20, 120, 137, 150, SANS, "800")
    k.over(rect(4, 4, 292, 142, "none", 10, stroke="#c9ced4", sw=1.2))


def fire_base(k, pre):
    b = "#14568c"
    header(k, b, b)
    k.over(dies.fit(pre + k.number(4), 88, 286, 44, 62, 7.8, b, .78), rect(4, 4, 292, 142, "none", 10, stroke="#d8b8b8", sw=1.2))


def fire(k, pre):
    k.face = k.lin([(0, "#f4f5f9"), (.3, "#f6e4e2"), (.7, "#dc6a5e"), (1, "#c8302c")])
    k.add(ne.clip(k, "".join(path(f"M{x} 150C{x - 16} 120 {x + 20} 100 {x} 70C{x + 22} 96 {x + 4} 118 {x + 24} 150Z", "#e0423c", opacity=.16) for x in range(150, 300, 26)), "M0 0H300V150H0Z"))
    c, y = "#c81e2a", "#f2cf5a"
    o = path(florian(33), c, stroke=INK, sw=1.6, join="round") + path(florian(29.6), "none", stroke=y, sw=.9)
    o += circle(0, 0, 14, "#fbfbfb", stroke=INK, sw=1.4) + path("M-9 5C-8 -7 8 -7 9 5L13 7H-13Z", c, stroke=INK, sw=.8) + path("M-2 -5H2L3 5H-3Z", y) + line(-9, 10, 9, -10, "#8a5a2a", 1.4)
    o += lab(0, -21, "FIRE", 8, WHITE, 15, SANS, "800") + lab(0, 27.4, "RESCUE", 6.4, WHITE, 23, SANS, "800") + mleaf(-24, 0, 9, WHITE) + mleaf(24, 0, 9, WHITE)
    k.over(g(o, 48, 77))
    fire_base(k, pre)
    foot(k, "SERVING OUR COMMUNITY", WHITE, 13.4, 156, 134, 153, CONDENSED)


@mb("Winnipeg Firefighter")
def winnipeg_fire(k):
    fire(k, "WF")


@mb("Manitoba Firefighter")
def manitoba_fire(k):
    fire(k, "FF")


@mb("Paramedic")
def paramedic(k):
    k.face = k.lin([(0, "#ffffff"), (.4, "#ffffff"), (.72, "#b8c6e0"), (1, "#3a4f8c")])
    k.over(g(medic(31), 52, 75))
    base(k, k.number(5) + "P", x0=92)
    k.over(path("M0 121H88L94 114L99 121H108L112 126L119 102L126 131L130 121H300", "none", stroke="#d8202c", sw=1.8, join="round"))
    k.over(lab(74, 138, "PARAMEDICS", 11.4, WHITE, 86, SANS, "800"), path("M124 137C119 133 118 129 121 128C123 127 124 129 124 130C124 129 125 127 127 128C130 129 129 133 124 137Z", "#d8202c"), lab(207, 138, "RESPONDING FOR LIFE", 11.4, WHITE, 148, SANS, "800"))


@mb("Winnipeg Sea Bears")
def sea_bears(k):
    k.face = k.rad([(0, "#f0f8f9"), (.45, "#b8dde2"), (1, "#2a7c90")])
    k.add("".join(poly(((x, y), (x + 13, y - 5), (x + 22, y + 4), (x + 8, y + 10)), WHITE, opacity=o) for x, y, o in ((90, 50, .22), (140, 100, .3), (190, 46, .2), (232, 88, .3), (268, 44, .24), (110, 122, .24), (12, 122, .3), (212, 124, .22), (60, 40, .18), (160, 72, .2), (256, 122, .24))))
    t = "#2fb4bc"
    half = path("M0 -30C-8 -31 -14 -29 -18 -25C-24 -31 -33 -25 -29 -15C-32 -4 -31 8 -26 16L-14 25L0 32Z", WHITE) + path("M0 -30C-8 -31 -14 -29 -18 -25C-24 -31 -33 -25 -29 -15C-32 -4 -31 8 -26 16L-14 25L0 32", "none", stroke=INK, sw=2.8, join="round") + path("M-26 -17C-28 -23 -22 -26 -19 -21Z", t) + path("M-31 2C-24 6 -20 12 -14 24L-26 16Z", t) + path("M-17 -8L-7 -4L-9 -.6L-15 -2Z", INK) + pen(((-11, 6), (-9, 14), (0, 18)), "#b9dfe3", 1.6)
    k.over(g(half + g(half, 0, 0, -1, 1) + path("M-7 4H7L5 11L0 14L-5 11Z", INK) + path("M0 13V18M-8 21C-4 23 -2 21 0 18C2 21 4 23 8 21", "none", stroke=INK, sw=1.8), 47, 78))
    header(k, INK, INK)
    k.over(dies.fit("BK" + k.number(4), 88, 286, 46, 62, 7.8, INK, .78))
    foot(k, "GUARD THE DEN", INK, 15, 136, 135, 156, SANS, "800")
    k.over(g(sports.basketball(10.5), 278, 128))


@mb("Brandon Wheat Kings")
def wheat_kings(k):
    k.face = k.lin([(0, "#ffffff"), (.45, "#fdf3d4"), (1, "#eeb42c")])
    y = "#f0b428"
    for x in (18, 32, 46):
        k.add(path(f"M{x} 14C{x + 6} 50 {x + 12} 96 {x + 10} 134", "none", stroke="#dca024", sw=1.4), "".join(g(path("M0 0C-5 -2 -5 -7 -3 -10C-1 -7 0 -4 0 0ZM0 0C5 -2 5 -7 3 -10C1 -7 0 -4 0 0Z", y, stroke="#b8801a", sw=.5), x + 1 + i * 1.3, 22 + i * 6, rotate=-10) for i in range(6)))
    k.over(path("M24 66L22 54L30 60L36 51L43 59L52 52L54 62L78 60L74 74L78 92L62 90L20 104L12 100L20 78Z", INK, stroke=WHITE, sw=1.4, join="round"), path("M26 64L25 58L31 63L36 55L42 62L50 56L51 63Z", y))
    k.over(lab(52, 73, "WHEAT", 9.6, WHITE, 42, SANS, "800"), lab(46, 94, "Kings", 25, y, 56, HAND, "700", rotate=-9))
    base(k, "WK" + k.number(4), x0=92)
    foot(k, "WHEAT KINGS", INK, 16, 128, 134, 158, SANS, "800")


@mb("Curl Manitoba")
def curl(k):
    y = "#f4c62c"
    k.face = "#fdfdfb"
    k.add(path("M0 108C60 128 240 128 300 106V150H0Z", y, opacity=.3), path("M0 122C70 138 230 138 300 120V150H0Z", y, opacity=.75), path("M28 146C80 132 230 132 280 146", "none", stroke=WHITE, sw=2.4))
    o = ellipse(0, 11, 31, 14, "#8f949a", None) + path("M-31 -2C-34 10 -28 20 0 20C28 20 34 10 31 -2Z", "#a4a8ad", stroke=INK, sw=1.4) + ellipse(0, -4, 31, 11, "#7c1c2c").replace("/>", f' stroke="{INK}" stroke-width="1.4"/>')
    o += ellipse(0, -5, 24, 7.6, y) + path("M-8 -5V-18C-8 -22 -4 -23 0 -23H20C26 -23 26 -16 20 -16H4V-5Z", "#7c1c2c", stroke=INK, sw=1.4, join="round") + path("M-30 6C-14 13 14 13 30 6", "none", stroke="#d8dbde", sw=2)
    k.over(g(o, 48, 82))
    base(k, "CM" + k.number(4), x0=90)
    foot(k, "curlingforlife.com", "#5a1a20", 14.6, 128, 134, 156)


@mb("Madox's Warriors")
def madox(k):
    k.face = "#fdfdfd"
    k.add(path("M0 104C50 92 90 118 140 106C190 96 240 112 300 92V150H0Z", k.lin([(0, "#2a9ade"), (.5, "#3a5ad0"), (1, "#7a3ab8")])))
    k.add("".join(circle(x, y, r, c, opacity=.85) for x, y, r, c in ((20, 100, 3, "#2a9ade"), (46, 90, 2, "#2a9ade"), (76, 99, 3.4, "#3a7ad8"), (112, 98, 2.2, "#3a5ad0"), (150, 96, 3, "#4a4ac8"), (186, 90, 2, "#5a48c4"), (214, 96, 3.2, "#6a40c0"), (286, 84, 2.6, "#7a3ab8"))))
    k.over(g(aribbon(66, "#c8a01c", "#4a3a0c", 17), 262, 76))
    header(k, "#1b4f94", "#1b4f94")
    k.over(dies.fit("MW" + k.number(4), 14, 222, 44, 60, 7.8, INK, .78))
    foot(k, "CURE CHILDHOOD CANCER", "#f0c02c", 15, 150, 134, 148, CONDENSED, "800", stroke=INK, sw=1.6)
    k.over(rect(4, 4, 292, 142, "none", 10, stroke="#c9ced4", sw=1.2))


def mmiwg(k):
    k.face = k.lin([(0, "#fdfdfd"), (.6, "#fdfdfd"), (.74, "#f6b49c"), (.88, "#ec2a28"), (1, "#e81c24")], 0, 0, 1, 0)
    base(k, "MM" + k.number(4), INK, 88, friendly=False)
    foot(k, "M M I W G 2 S", "#e01f28", 14, 122, 133, 150, SANS, "800")


@mb("MMIWG2S (Red Dress)")
def red_dress(k):
    mmiwg(k)
    c, d = "#cc1f2a", "#8c1018"
    o = path("M32 10C36 14 48 14 53 9L67 14L75 48L63 48L59 34L61 72C60 92 58 118 55 142C48 146 24 138 9 134L10 112C20 88 28 62 31 40L28 40L20 34L24 14Z", c, stroke=INK, sw=1.6, join="round")
    o += path("M31 40C28 62 20 88 10 112L9 134L22 137C26 106 34 74 36 48Z", d) + path("M40 60C36 84 32 112 30 138M52 62C50 88 48 116 47 142M33 20L36 40M58 22L59 34M32 10C36 17 48 17 53 9", "none", stroke=INK, sw=1.1)
    k.over(o)


@mb("MMIWG2S (Red Handprint)")
def red_hand(k):
    mmiwg(k)
    c = "#cc1f2a"
    o = path("M8 72C18 66 36 68 46 76C54 84 46 96 38 98C32 108 40 118 50 122L46 130C34 130 24 136 8 136Z", c)
    o += "".join(g(path(f"M-4 {l / 2}C-6 6 -5.6 {-l / 2 + 2} 0 {-l / 2}C5.6 {-l / 2 + 2} 6 6 4 {l / 2}C2 {l / 2 + 3} -2 {l / 2 + 3} -4 {l / 2}Z", c), x, y, rotate=a) for x, y, a, l in ((9, 42, -8, 42), (32, 43, 14, 50), (52, 49, 27, 46), (66, 65, 42, 44), (64, 118, 70, 34)))
    o += path("M2 88C16 84 32 86 44 82M4 104C16 98 26 100 36 104M26 58L42 62M56 58L62 62M44 38L54 43M30 40L39 42M66 54L73 60M62 111L66 121", "none", stroke="#fbe3e2", sw=1.3, opacity=.85)
    k.over(ne.clip(k, o, "M5 5H300V145H5Z"))


@mb("Ride For Dad")
def ride_for_dad(k):
    k.face = "#eeefed"
    k.add(rect(0, 88, 300, 62, k.lin([(0, "#cdd8a4"), (1, "#a4b878")])), path("M0 89L40 86L90 88L140 86L200 88L260 85L300 87V91H0Z", "#8c9478"), path("M166 90H184L300 132V150H40Z", "#c9cccb"), path("M174 92H176L182 118H170Z", WHITE))
    b = "#5a5f64"
    k.add(path("M70 150C74 128 110 134 130 124L150 120H200L220 124C240 134 276 128 280 150Z", "#9a9fa2", opacity=.8), path("M84 128L132 132L150 140H200L218 132L266 128", "none", stroke=b, sw=5, cap="round"))
    k.add("".join(circle(x, 111, 13, "#d4d8da", stroke=b, sw=3) + circle(x, 111, 6, "#f6f7f7", stroke="#8d9296", sw=1) for x in (158, 192)))
    y, s = "#e8a02c", "#8f959a"
    w = path("M-10 -4C-18 -9 -26 -9 -35 -8C-31 -5 -30 -4 -31 -1C-26 -1 -25 1 -26 4C-20 4 -14 6 -9 8Z", s, stroke=INK, sw=1.1, join="round") + path("M-29 -5C-20 -6 -14 -3 -9 0M-24 1C-19 1 -14 3 -9 4", "none", stroke=INK, sw=.7)
    k.over(g(w + g(w, 0, 0, -1, 1) + path("M-13 -14H13L15 6C12 16 6 20 0 24C-6 20 -12 16 -15 6Z", "#6a7076", stroke=INK, sw=1.4, join="round") + path("M-2 8H2L6 20H-6Z", "#c9cdd0") + path("M-14 -14C-10 -22 10 -22 14 -14Z", y, stroke=INK, sw=1.2) + rect(-22, -8, 44, 12, s, 2, stroke=INK, sw=1) + lab(0, 1.4, "RIDE FOR DAD", 8, INK, 40, SANS, "800"), 47, 66))
    base(k, "RD" + k.number(4), x0=88)
    foot(k, "Fighting Prostate Cancer", "#f0a030", 13, 146, 134, 151, SANS, "800", stroke="#1b1c20", sw=2.4, style="italic")


@mb("Snoman")
def snoman(k):
    b = "#2a6ab8"
    k.face = k.lin([(0, "#f4f7fa"), (1, "#dce7f0")], "0", "0", "0", "1")
    o = path("M-30 6C-20 2 -10 4 -2 6L12 -2C22 0 28 6 31 12L22 15H-22L-32 11Z", b) + path("M12 -2L6 -12L10 -13", "none", stroke=b, sw=2.4) + circle(-7, -23, 5.6, b) + path("M-12 -17C-18 -10 -20 0 -14 5H-2L-5 -4L6 -8L5 -11L-4 -11L-5 -16Z", b)
    o += path("M-30 20H12L18 16M8 21H30C33 21 34 18 32 16", "none", stroke=b, sw=2.6, cap="round") + path("M-38 0C-44 4 -42 12 -36 16M-34 -4L-40 -8", "none", stroke="#8ab4dc", sw=1.8, cap="round")
    k.over(g(o, 52, 70, .88), lab(49, 107, "SNOMAN", 14, b, 64, SANS, "800", style="italic"))
    base(k, "SW" + k.number(4), "#3a5078", 92, name="#1f4a84")
    foot(k, "RIDE SAFE", "#1f4a84", 18, 112, 135, 158, SANS, "800", style="italic")


@mb("Support Our Troops")
def troops(k):
    k.face = "#fdfdfd"
    k.add(rect(0, 90, 300, 60, k.lin([(0, "#7c8a58", 0), (.4, "#7c8a58", .9), (1, "#5a6a3c")], "0", "0", "0", "1")))
    r = random.Random(4)
    for _ in range(34):
        x, y = r.uniform(-6, 300), r.uniform(114, 152)
        k.add(blob(((x, y), (x + 9, y - 4), (x + 21, y - 1), (x + 25, y + 5), (x + 12, y + 7), (x + 3, y + 5)), r.choice(("#3a4a26", "#a49a62", "#6a5a38", "#2c3a20")), opacity=.75))
    k.over(g(aribbon(76, "#f4e02c", "#a89420", 17, True, "Support Our Troops"), 50, 80))
    base(k, k.number(5), x0=88)
    foot(k, "Support Our Troops", WHITE, 15.4, 148, 137, 170, SANS, "700", stroke="#2c3a20", sw=2)


@mb("University of Winnipeg")
def u_winnipeg(k):
    r = "#c4202c"
    k.face = "#fdfdfd"
    x = 0
    for i, (w, h) in enumerate(((14, 26), (10, 40), (16, 32), (12, 52), (18, 36), (10, 60), (16, 44), (14, 30), (20, 50), (12, 38), (16, 58), (10, 34), (18, 46), (14, 28), (16, 54), (12, 40), (18, 32), (14, 48), (20, 36), (20, 26))):
        k.add(rect(x, 116 - h, w - 1, h, "#e2e5e9"))
        x += w
    k.add(rect(0, 116, 300, 34, r))
    o = path("M-22 -28H22V4C22 18 12 26 0 32C-12 26 -22 18 -22 4Z", r, stroke="#8c1018", sw=1.4) + path("M-18 -24H18V4C18 15 10 22 0 27C-10 22 -18 15 -18 4Z", "none", stroke=WHITE, sw=1)
    o += path("M-13 -16C-8 -19 -3 -18 0 -15C3 -18 8 -19 13 -16V-4C8 -7 3 -6 0 -3C-3 -6 -8 -7 -13 -4Z", WHITE) + line(0, -15, 0, -3, r, 1) + path("M-14 6L-7 0L0 6L7 0L14 6V11L7 5L0 11L-7 5L-14 11Z", WHITE) + mleaf(0, 17, 10, WHITE)
    k.over(g(o, 46, 76))
    base(k, "UW" + k.number(4), x0=88)
    foot(k, "DISCOVER · ACHIEVE · BELONG", WHITE, 12.6, 206, 136, 156, SANS, "700")


@mb("Winnipeg Blue Bombers")
def bombers(k):
    k.face = k.lin([(0, "#1f3f96"), (1, "#14296c")], "0", "0", "0", "1")
    s, d = "#c9ced6", "#5c646e"
    o = path("M-11 -31H11C11 -20 7 -14 0 -12C-7 -14 -11 -20 -11 -31Z", s, stroke=d, sw=1) + path("M-11 -28C-19 -30 -18 -18 -7 -17M11 -28C19 -30 18 -18 7 -17", "none", stroke=s, sw=2) + rect(-3, -13, 6, 6, s)
    o += path("M-13 -7H13L15 4H-15ZM-17 5H17L20 17H-20ZM-22 18H22L24 31H-24Z", s, stroke=d, sw=1) + lab(0, -20, "W", 9, "#1f3f96", None, SERIF, "800") + lab(0, 2.4, "107", 9, "#1f3f96", 18, SANS, "800") + lab(0, 14, "GREY CUP", 7, "#1f3f96", 30, SANS, "800") + lab(0, 27.6, "CHAMPIONS", 7, "#1f3f96", 38, SANS, "800")
    k.over(g(o, 48, 78))
    header(k, WHITE, WHITE, WHITE)
    k.over(dies.fit("B" + k.number(5), 88, 286, 46, 62, 7.8, WHITE, .78), rect(4, 4, 292, 142, "none", 10, stroke="#d8b45a", sw=1.4))
    foot(k, "BLUE BOMBERS", WHITE, 16, 142, 135, 160, SANS, "800")


@mb("Winnipeg Goldeyes")
def goldeyes(k):
    k.face = k.lin([(0, "#ffffff"), (.45, "#fdf3d0"), (1, "#eeb22a")])
    r, y = "#c4202c", "#f0bc34"
    o = path("M-32 -22H-20L-14 12L-4 -16H4L14 12L20 -22H32L20 30H8L0 6L-8 30H-20Z", r, stroke=INK, sw=2, join="round")
    o += blob(((-14, -6), (0, -20), (16, -18), (25, -6), (20, 4), (4, 6), (-8, 4)), y, stroke=INK, sw=1.4) + path("M-12 -4L-26 -14L-22 0L-27 8Z", y, stroke=INK, sw=1.4, join="round") + path("M0 -20C2 -29 12 -29 15 -19Z", r, stroke=INK, sw=1.2)
    o += circle(15, -9, 4.4, WHITE, stroke=INK, sw=1) + circle(16.4, -9, 1.8, INK) + pen(((13, 0), (19, 1), (24, -3)), INK, 1.4) + line(-2, 6, 22, 24, "#b8803a", 4) + line(-2, 6, 4, 10, "#8a5a24", 3)
    k.over(g(o, 48, 76, .96))
    base(k, "G" + k.number(5), "#3a5078", 90, name="#1f3a6c")
    foot(k, "GOLDEYES", r, 19, 112, 137, 168, SLAB_, "800", stroke=INK, sw=1.4)
    k.over(g(ne.baseball(), 88, 131, .46), path("M20 134H70M30 128H72M30 140H72", "none", stroke="#c88a1c", sw=1.4))


@mb("Winnipeg Humane Society")
def humane(k):
    p = "#5a2f86"
    k.face = k.lin([(0, "#fdf6ec"), (.4, "#f9c98a"), (1, "#f08a24")])
    for i, (x, y) in enumerate(((100, 52), (132, 118), (168, 44), (206, 112), (240, 52), (276, 114), (286, 62), (152, 88), (222, 80), (112, 90))):
        k.add(g(motifs.paw_print("#e07a1c") if i % 2 else path("M-9 -3C-14 -8 -14 2 -9 -1L9 -1C14 2 14 -8 9 -3C14 -8 10 -12 8 -6H-8C-10 -12 -14 -8 -9 -3Z", "#e07a1c"), x, y, .5 if i % 2 else .9, rotate=i * 23 - 40, opacity=.28))
    o = path("M-20 14V-6L-25 -18L-15 -14C-11 -17 -6 -17 -2 -14L6 -19L3 -6V14Z", "#f08a24", stroke=p, sw=1.8, join="round") + circle(-15, -6, 1.8, p) + circle(-6, -6, 1.8, p) + path("M-12 -1H-8L-10 1.6Z", p) + path("M-22 1L-14 2M0 1L-7 2", "none", stroke=p, sw=.9)
    o += path("M4 14V-10C4 -19 12 -23 20 -20C26 -18 28 -10 28 -2L23 0L22 14Z", WHITE, stroke=p, sw=1.8, join="round") + path("M22 -20C30 -20 32 -8 28 0C24 0 22 -10 22 -20Z", p) + circle(12, -9, 1.8, p) + ellipse(9, -2, 3, 2.2, p)
    k.over(g(o, 46, 70), rect(13, 86, 68, 23, p, 3), lab(28, 103.4, "125", 15, WHITE, 26, SANS, "800"), lab(60, 102, "YEARS", 11, WHITE, 34, SANS, "700"))
    base(k, "HS" + k.number(4), x0=90)
    foot(k, "SHELTER · WELFARE · DIGNITY", p, 12.6, 198, 134, 156, SANS, "800")


JET = "M-4 -26L-1 -34L2 -26L3 -12L24 4V10L4 4L3 17L11 24V28L-1 25L-13 28V24L-5 17L-6 4L-26 10V4L-5 -12Z"


@mb("Winnipeg Jets")
def jets(k):
    n = "#14264e"
    k.face = k.lin([(0, "#ffffff"), (.4, "#e6eef8"), (.85, "#3a78c4"), (1, "#2a62b0")])
    o = circle(0, 0, 33, WHITE, stroke=n, sw=1.4) + circle(0, 0, 29, WHITE, stroke=n, sw=5.4) + mleaf(0, 0, 50, "#c8202e") + g(path(JET, "#8e98a4", stroke=n, sw=1.6, join="round"), 1, 0, .84, rotate=45)
    k.over(g(o, 48, 76))
    base(k, "A" + k.number(5), n, 90, name="#1f3a6c")
    k.over(lab(124, 134, "FUELLED", 15, WHITE, 74, SANS, "800"), lab(171, 133, "by", 11, WHITE, 13, SERIF, "400", style="italic"), lab(220, 134, "PASSION", 15, WHITE, 76, SANS, "800"))


@mb("Winnipeg Jets Heritage")
def jets_heritage(k):
    b, r = "#1f3f94", "#c8202e"
    k.face = "#f3f5f8"
    k.add("".join(rect(x, y, 44, 3.4, c) for x in (9, 247) for y, c in ((122, r), (127.4, b), (132.8, r))))
    o = circle(0, 0, 33, r) + circle(0, 0, 31, WHITE) + circle(0, 0, 29.4, b)
    o += circle(-14, -14, 8, r, stroke=WHITE, sw=1.2) + path("M-19 -14H-9M-14 -19V-9M-17.6 -17.6L-10.4 -10.4M-10.4 -17.6L-17.6 -10.4", "none", stroke=WHITE, sw=1)
    o += path("M-24 1C-12 -4 4 -14 14 -25L20 -21C10 -10 2 -4 -4 -1L-8 9C-10 14 -20 15 -23 10Z", WHITE) + lab(9, 9, "ETS", 17, WHITE, 32, SANS, "800", style="italic") + lab(1, 21, "WINNIPEG", 7.4, "#f07a80", 36, SANS, "800")
    k.over(g(o, 48, 74))
    header(k, b, b, b)
    k.over(dies.fit("JH" + k.number(4), 90, 286, 44, 60, 7.8, b, .78), lab(150, 135, "Honour the Past", 22, b, 146, HAND, "400"))
