"""The plates of the U.S. territories, the federal government and the State
Department's Office of Foreign Missions, drawn against each issuer's own images
where it publishes them and photographs of real plates where it doesn't (Dec
2026; see scripts/drawn/README.md). References are in reference-images/, one
folder per issuer. Seals and agency marks are redrawn as plain devices."""

import math

import dies
import insignia as ins
import medals
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, poly, rect, star
from lettering import lab
from newengland import blob, clip, pen

INK, WHITE = "#17181a", "#ffffff"
HUMAN = "'Gill Sans','Trebuchet MS','Helvetica Neue',Arial,sans-serif"
HEAVY = "'Arial Black','Helvetica Neue',Arial,sans-serif"
PR, GU, VI = "Puerto Rico", "Guam", "U.S. Virgin Islands"
NMI, AS = "Northern Mariana Islands", "American Samoa"
GOV, DIP, TRIBE = "U.S. Government", "Diplomatic", "Native American tribes"


def holes(k, at, c="#9aa0a4", r=3.4):
    k.over("".join(circle(x, y, r, c) for x, y in at))


def sticker(k, x, y, w, h, lines, fill, ink=WHITE, size=5):
    """A registration box: short lines of small lettering on a block."""
    step = h / (len(lines) + .35)
    k.over(rect(x, y, w, h, fill), "".join(lab(x + w / 2, round(y + step * (i + 1), 1), t, size, ink, min(w - 4, len(t) * size * .62)) for i, t in enumerate(lines)))


def spaced(x0, x1, y, body, size, fill, weight="700"):
    """Widely tracked lettering, set one letter at a time between two centres."""
    n = len(body) - 1
    return "".join(lab(round(x0 + (x1 - x0) * i / n, 1), y, c, size, fill, None, SANS, weight) for i, c in enumerate(body))


# ------------------------------------------------------------------ Puerto Rico

def garita(c="#b98a78", wash="#ead9d0"):
    """A domed stone sentry box on the corner of a fort wall; 78 wide, 118 tall."""
    o = path("M4 38H32V72L26 82H10L4 72Z", wash) + path("M26 82L30 54L78 48V118H22Z", wash, .55)
    o += path("M4 38V72L10 82H26L32 72V38M2 38H34M2 34H34M4 34C5 22 11 17 18 15C25 17 31 22 32 34M18 15V6M15 9H21M4 72H32M10 82L14 90H22L26 82", "none", stroke=c, sw=1.4, join="round")
    o += circle(18, 5, 2, c) + rect(18, 45, 9, 13, "none", stroke=c, sw=1.2) + path("M22.5 45V58M18 51H27M8 62H12M9 66H14", "none", stroke=c, sw=.8)
    rows = ((56, 34, 78, 0), (66, 33, 78, 6), (76, 31, 78, 0), (86, 27, 78, 6), (96, 24, 78, 0), (106, 22, 78, 6))
    for y, x0, x1, off in rows:
        o += path(f"M{x0} {y}H{x1}" + "".join(f"M{x} {y}V{y + 10}" for x in range(x0 + 6 + off, x1, 13)), "none", stroke=c, sw=1.1)
    return o + path("M34 50H46V46H56V50H64V46H78", "none", stroke=c, sw=1.3)


@drawn(PR, "Isla del Encanto")
def pr_standard(k):
    k.face = "#f5f5f3"
    k.add(g(garita(), 132, 16, .98))
    k.over(lab(151, 28, "PUERTO RICO", 19, INK, 142, SANS, "500"), lab(152, 138, "Isla Del Encanto", 19, INK, 152, SANS, "700"))
    k.over(dies.fit("JKR", 20, 124, 44, 64, 9.6, INK, .8), dies.fit("482", 176, 280, 44, 64, 9.6, INK, .8))
    holes(k, ((62, 17), (238, 17), (62, 134), (238, 134)))


def leatherback(c="#3c4a86", shell="#7a5a62", dk="#23305e", ridge="#c9a08c"):
    """A leatherback turtle from above, swimming up; 52 wide, 68 tall round the origin."""
    side = path("M8 -18C16 -24 24 -18 26 0C20 -8 14 -10 9 -8Z", c, stroke=dk, sw=.8)
    side += path("M6 21C12 24 14 30 13 35C8 33 4 29 3 25Z", c, stroke=dk, sw=.8)
    o = side + g(side, 0, 0, -1, 1)
    o += path("M0 -34C5 -33 7 -28 6 -21H-6C-7 -28 -5 -33 0 -34Z", c, stroke=dk, sw=.8)
    o += path("M0 -23C12 -22 15 -8 12 6C9 18 4 26 0 31C-4 26 -9 18 -12 6C-15 -8 -12 -22 0 -23Z", shell, stroke=dk, sw=1.2)
    return o + path("M0 -21V28M-4.6 -20C-7 -4 -5 14 -1.4 26M4.6 -20C7 -4 5 14 1.4 26M-9 -15C-11 0 -8 12 -4 20M9 -15C11 0 8 12 4 20", "none", stroke=ridge, sw=1.1)


@drawn(PR, "San Juan Bay Estuary")
def pr_estuary(k):
    sea, ink = "#8fdcf0", "#1d2430"
    k.face = "#f4fbfd"
    land = path("M8 48L46 40L92 52L140 47L176 66L214 72L250 70L292 88V142H232L206 128L186 134L160 116L132 122L116 108L78 118L62 100L34 104L8 92Z", "#eefafc")
    land += path("M88 60C104 56 120 66 116 78C104 86 90 78 88 60ZM190 96C206 90 228 96 232 108C220 118 196 114 190 96ZM30 60C40 56 52 60 54 70C46 78 32 74 30 60Z", "#aee6f3")
    land += path("M8 120L30 116L44 124V142H8Z", "#eefafc")
    k.add(rect(7, 7, 286, 136, sea, 8), clip(k, land + path("M150 47C152 58 148 66 152 78M186 134C200 126 220 130 236 118", "none", stroke="#6fbccd", sw=.8), "M7 7H293V143H7Z"))
    k.add(rect(7, 7, 286, 136, "none", 8, stroke=ink, sw=2.2))
    k.over(lab(150, 31, "PUERTO RICO", 20, ink, 116, "Rockwell,'Roboto Slab',Georgia,serif", "700", stroke=WHITE, sw=1.2))
    k.over(dies.fit("ABC", 19, 116, 44, 68, 7.4, ink, .76), dies.fit("123", 185, 282, 44, 68, 7.4, ink, .76))
    k.over(g(leatherback(), 151, 82, .98))
    k.over(lab(151, 141, "ISLA DEL ENCANTO", 16, ink, 122, "Rockwell,'Roboto Slab',Georgia,serif", "700", stroke=WHITE, sw=1.2))
    k.over(lab(72, 125, "BAHÍA DE SAN JUAN", 6, "#4d86a0", 58, SANS, "700"), lab(255, 126, "ESTUARIO.ORG", 6, "#1f4f78", 42, SANS, "700"))
    k.over(circle(28, 131, 7, "#4a4038"), circle(28, 131, 4.6, "none", stroke="#e8dcc0", sw=1.2), path("M14 118L20 122L15 126Z", "#d8408a"), path("M24 114L29 119L22 121Z", "#2a9ab8"), path("M12 130L18 129L16 135Z", "#e8a03a"))
    holes(k, ((62, 15), (238, 15), (62, 136), (240, 137)), "#26323c", 2.6)


@drawn(PR, "America 250")
def pr_250(k):
    red, navy = "#c8202e", "#22408e"
    k.face = WHITE
    sky = k.lin([(0, "#3f78c4"), (.6, "#8fb4e2"), (1, "#ffffff")])
    fade = k.lin([(0, WHITE, 0), (.75, WHITE, .25), (1, WHITE, 1)])
    k.add(rect(0, 0, 300, 56, sky), g(ins.wave(60, -22, 190, 72, .14, .4, .9, "#d87a8c", "#f4f0f4", "#5f7cbc", .36), opacity=.55), rect(0, 0, 300, 57, fade))

    def flagribbon(pts, w, canton):
        """A ribbon along `pts` cut lengthwise into stripes, its canton at one end."""
        o = ""
        for i in range(7):
            d = (i - 3) * w / 7
            o += pen([(x, y + d) for x, y in pts], red if i % 2 == 0 else WHITE, w / 7 + .3)
        cx, cy = canton
        return o + path(f"M{cx - 6} {cy - w / 2 - .6}L{cx + 6} {cy - w / 2 + 1}V{cy + 2.4}L{cx - 6} {cy + .8}Z", navy) + "".join(circle(cx - 4 + i * 2.7, cy - w / 2 + 2.6 + j * 2.4 + i * .3, .6, WHITE) for i in range(4) for j in range(3))
    k.add(flagribbon(((6, 26), (18, 22), (36, 26), (58, 34), (78, 34), (92, 26)), 14, (17, 24)), path("M88 20L98 25L90 40L96 45C86 42 80 38 78 34Z", "#a81a28"))
    k.add(flagribbon(((294, 26), (282, 22), (264, 28), (244, 36), (224, 32), (206, 16)), 14, (266, 27)))
    two = "M108 20C112 6 130 6 130 17C130 28 112 32 101 44C114 38 126 46 140 40"
    five = "M166 10H147L141 25C152 20 162 25 159 34C156 44 142 45 134 39"
    zero = "M181 9C195 9 197 21 192 32C187 43 172 47 167 38C162 28 168 9 181 9Z"
    for d, c in ((two, navy), (five, red), (zero, red)):
        k.add(path(d, "none", stroke=WHITE, sw=10.6, cap="round", join="round"), path(d, "none", stroke=c, sw=8, cap="round", join="round"))
    k.add(path("M103 43C114 38 126 46 139 40", "none", stroke=red, sw=8), path("M103 43C114 38 126 46 139 40M147 12L166 12M160 34C156 42 144 43 136 39", "none", stroke=WHITE, sw=2))
    k.add(path("M180 9C194 8 198 20 192 32", "none", stroke=navy, sw=8), star(192, 20, 4.4, WHITE), path("M165 32C164 40 174 44 183 38", "none", stroke=WHITE, sw=2.2))
    k.add("".join(star(x, y, 1.5, WHITE) for x, y in ((109, 17), (114, 12.4), (121, 11), (127, 15), (127.6, 21), (122, 27), (115, 31), (108, 36))))
    k.over(lab(137, 54, "AMERICA", 7.4, INK, 36, SANS, "500"), star(160, 51.4, 2.4, navy), lab(170, 54, "PR", 7.4, INK, 10, SANS, "500"))
    k.over(lab(66, 106, "ABC", 58, "#0c0c0e", 116, HEAVY, "900"), lab(243, 106, "250", 58, "#0c0c0e", 100, HEAVY, "900"))
    k.over(g(medals.borinqueneer(), 159, 86, .98))
    k.over(lab(81, 132, "ISLA DEL ENCANTO", 11.6, INK, 116, HUMAN, "400"), line(150, 123, 150, 134, INK, .8), lab(218, 132, "IN GOD WE TRUST", 11.6, INK, 112, HUMAN, "400"))


# ------------------------------------------------------------------ Guam

def guam_mark(c="#23262a"):
    """The small round sign Guam prints in a corner: a palm on a shore; 20 across."""
    return circle(0, 0, 9.4, "none", stroke=c, sw=1.4) + path("M-1 5C0 0 0 -2 1 -4M1 -4C-3 -7 -6 -5 -7 -2M1 -4C4 -7 7 -5 7 -2M1 -4C-1 -2 -4 0 -4 2M1 -4C4 -2 5 0 5 2", "none", stroke=c, sw=1.5, cap="round") + path("M-8 6C-4 4 -2 8 2 6C5 4 7 7 8 5M-6 8.6H6", "none", stroke=c, sw=1.2)


def guam_flag(x, y, w):
    """Guam's flag: a blue field edged in red and the sling-stone seal with its palm."""
    h = w * .62
    o = rect(x, y, w, h, "#c8283a") + rect(x + w * .05, y + w * .05, w * .9, h - w * .1, "#22408e")
    cx, cy, r = x + w / 2, y + h / 2, h * .36
    o += path(f"M{cx} {cy - r}C{cx + r * .9} {cy - r * .3} {cx + r * .9} {cy + r * .3} {cx} {cy + r}C{cx - r * .9} {cy + r * .3} {cx - r * .9} {cy - r * .3} {cx} {cy - r}Z", "#9ed0ea", stroke="#c8283a", sw=.7)
    return o + path(f"M{cx - r * .5} {cy + r * .45}H{cx + r * .5}", "none", stroke="#d8b06a", sw=1.4) + path(f"M{cx} {cy + r * .45}V{cy - r * .3}M{cx - r * .4} {cy - r * .2}L{cx} {cy - r * .4}L{cx + r * .4} {cy - r * .2}", "none", stroke="#2f7a3c", sw=.9)


def guam_frame(k, face="#f1f3f4", head=(154, 26, 132)):
    k.face = face
    x, y, w = head
    k.over(lab(x, y, "GUAM U.S.A.", 20, INK, w, SANS, "400"), lab(151, 140, "TANO Y CHAMORRO", 18, INK, 150, SANS, "400"))


def bougainvillea(c="#c22c40", dk="#8a1a2c"):
    o = "".join(g(path("M0 0C-9 -4 -10 -14 0 -20C10 -14 9 -4 0 0Z", c, stroke=dk, sw=.7) + path("M0 -1V-16M0 -7L-4 -11M0 -7L4 -11", "none", stroke=dk, sw=.5), rotate=a) for a in (0, 122, 238))
    return o + "".join(circle(1.8 * math.cos(a), 1.8 * math.sin(a), 1.5, "#f6e9d6", stroke=dk, sw=.4) for a in (.4, 2.5, 4.6))


@drawn(GU, "Tano Y Chamorro")
def gu_standard(k):
    guam_frame(k, "#eef1f3", (149, 27, 132))
    k.add(path("M128 35H168C167 47 162 54 158 58H138C134 54 129 47 128 35Z", "#c3c7ca"), path("M139 58H157L161 104H135Z", "#cfd3d5"), path("M129 39C140 43 156 43 167 39M146 62L144 100", "none", stroke="#b2b6ba", sw=1.2))
    k.add(g(bougainvillea(), 150, 78, 1.1), g(bougainvillea(), 134, 104, 1.04, rotate=-18), g(bougainvillea(), 167, 104, 1.04, rotate=20))
    k.over(dies.fit("TM", 24, 94, 44, 68, 7.4, "#1f2a30", .82), dies.fit("4186", 134, 284, 44, 68, 7.4, "#1f2a30", .8))
    k.over(g(guam_mark(), 27, 25, .98), rect(247, 9, 36, 27, "none", stroke="#4a5054", sw=.9), lab(265, 21, "MONTH", 7, "#4a5054", 26), lab(265, 31, "YEAR", 7, "#4a5054", 20))
    holes(k, ((60, 17), (234, 17), (60, 132), (236, 132)), "#6a7278", 4)


@drawn(GU, "Veteran")
def gu_veteran(k):
    guam_frame(k, "#f4f4f1", (155, 26, 128))
    k.over(spaced(88, 218, 41, "VETERAN", 17, INK))
    k.over(ins.wave(50, 27, 26, 15, .02, 0, 1), guam_flag(229, 26, 24))
    k.over(dies.fit("AF", 28, 100, 48, 66, 8, "#2563c4", .84), dies.fit("614", 182, 284, 48, 66, 8, "#2563c4", .8))
    k.over(g(guam_mark(), 22, 132, 1.02), rect(257, 11, 34, 28, "none", stroke="#4a5054", sw=.9))
    holes(k, ((66, 17), (244, 17), (64, 132), (241, 131)))


@drawn(GU, "Veteran Purple Heart")
def gu_purple_heart(k):
    k.face = "#f5f8fa"
    k.over(lab(150, 16, "GUAM U.S.A.", 14, INK, 80, SANS, "400"), spaced(100, 200, 34, "VETERAN", 16, "#2f3a48"))
    k.over(ins.wave(57, 19, 21, 14, .02, 0, 1), guam_flag(221, 19, 20))
    k.over("".join(lab(57, 58 + i * 9.6, c, 9, "#3a4a5e", None) + lab(103, 64 + i * 9.6, d, 9, "#3a4a5e", None) for i, (c, d) in enumerate(zip("PURPLE", "HEART "))))
    k.over(g(ins.medal("purple_heart", 0, 0), 80, 48, 1.08))
    k.over(dies.fit("07", 156, 218, 42, 70, 8, "#2f84d8", .8))
    k.over(lab(144, 128, "COMBAT WOUNDED VETERAN", 11, INK, 148, SANS, "400"), lab(143, 142, "TANO Y CHAMORRO", 14, INK, 146, SANS, "400"))
    k.over(g(guam_mark(), 14, 134, .8), rect(251, 7, 37, 26, "none", stroke="#4a5054", sw=1.2))
    holes(k, ((60, 11), (236, 11), (52, 134), (234, 136)))


# ------------------------------------------------------------------ U.S. Virgin Islands

def raised_fist(c="#8a4a2a", dk="#1d1a1c"):
    """An unnamed man blowing a conch, one arm high; 40 wide, 52 tall."""
    o = path("M6 52C4 40 8 32 16 29C22 27 26 26 28 22L31 6L37 7L36 25C35 32 32 36 30 40L32 52Z", c, stroke=dk, sw=1)
    return o + path("M30 6L31 0H37L38 6L36 8H31Z", c, stroke=dk, sw=.9) + circle(17, 22, 6.4, c, stroke=dk, sw=.9) + path("M11 19C12 14 22 13 23.6 19Z", dk) + path("M10 24L0 21L2 28L10 27Z", "#f3dcb4", stroke=dk, sw=.8) + path("M14 34C10 32 6 30 5 27", "none", stroke=dk, sw=1.6)


@drawn(VI, "175th Emancipation")
def vi_standard(k):
    teal, gold, or_ = "#1c9c98", "#f3d13a", "#f5a634"
    k.face = "#fbfbfa"
    k.add(rect(0, 0, 300, 38, teal), rect(0, 117, 300, 33, or_))
    k.over(g(ins.eagle_up(gold, "#5a4a14", gold, "#5a4a14"), 30, 22, .38), lab(15, 25, "V", 10, "#7fd0c8", None, OLDSERIF), lab(46.6, 25, "I", 10, "#7fd0c8", None, OLDSERIF))
    k.over(lab(150, 24, "VIRGIN ISLANDS", 19.5, WHITE, 152, HUMAN, "700"), lab(150, 34, "OF THE UNITED STATES", 8, WHITE, 118, HUMAN, "700"))
    k.over(circle(273, 21, 13, gold), circle(273, 21, 12, "#1d5a78"), circle(273, 21, 8, gold), circle(273, 21, 7.2, "#2f86a8"), path("M267 24C270 21 276 21 279 24V26H267ZM270 20L273 15L276 20Z", gold), ins.arc_text("GOVERNMENT OF THE", 9.2, 0, 2.6, gold, span=150, cx=273, cy=21), ins.arc_text("VIRGIN ISLANDS", 9.2, 180, 2.6, gold, span=130, inside=True, cx=273, cy=21))
    k.over(dies.fit("CBD", 22, 126, 47, 63, 9.6, INK, .8), dies.fit("417", 176, 278, 47, 63, 9.6, INK, .8))
    k.over(lab(150, 61.4, "VIRGIN ISLANDS", 6, "#1d3f6e", 41, HUMAN, "700"))
    k.over(lab(134.6, 78.6, "1", 21, "#f0a02c", None, HEAVY, "900"), lab(146, 78.6, "7", 21, "#ee7a2c", None, HEAVY, "900"), lab(158.6, 78.6, "5", 21, "#e2502c", None, HEAVY, "900"))
    k.over(circle(158, 87, 10, "#e2602c"), g(raised_fist(), 145, 65, .62), lab(138, 86.4, "1848", 6, "#1d3f6e", 13, SANS, "700"), lab(138, 92.6, "2023", 6, "#1d3f6e", 13, SANS, "700"), ins.arc_text("EMANCIPATION", 13.4, 132, 5, "#1d3f6e", span=140, inside=True, cx=157, cy=82, family=HUMAN))
    k.over(lab(89, 136, "175", 16, WHITE, 28, HUMAN, "700"), lab(108.6, 131, "TH", 8, WHITE, 10, HUMAN, "700"), lab(174, 136, "EMANCIPATION", 16, WHITE, 116, HUMAN, "700"))
    holes(k, ((60, 16), (240, 16), (60, 133), (244, 133)), "#6f9c94", 3.4)


# ------------------------------------------------------------------ Northern Mariana Islands

@drawn(NMI, "Hafa Adai")
def nmi_standard(k):
    navy, blue, sky = "#1f1c72", "#2a60b0", "#4b9bd8"
    k.face = WHITE
    k.add(rect(11, 4, 280, 142, "none", 6, stroke="#2a3a94", sw=2.4))
    cx, cy = 144, 77
    wreath = circle(cx, cy, 38, "none", stroke="#4a5a9a", sw=7.4) + circle(cx, cy, 38, "none", stroke=WHITE, sw=6)
    for i in range(44):
        a = math.radians(i * 360 / 44)
        x, y = round(cx + 38 * math.cos(a), 1), round(cy + 38 * math.sin(a), 1)
        wreath += circle(x, y, 2.1, ("#f4f0e4", "#e8b43a", "#f4f0e4", "#b87ab0", "#f4f0e4", "#6f9a4a")[i % 6], stroke="#5a5a8a", sw=.4)
    wreath += circle(cx, cy, 33.4, "none", stroke="#a87a4a", sw=1.6)
    wreath += "".join(g(circle(0, 0, 2.4, "#8a4a9a") + circle(-2, 2, 1.6, "#d8703a") + circle(2, 1.6, 1.6, "#e8c23a"), round(cx + 37 * math.cos(math.radians(a)), 1), round(cy + 37 * math.sin(math.radians(a)), 1)) for a in (-88, -62, -34, -8, 20))
    latte = path("M132 53H156C158 60 155 66 152 68L154 90C160 94 161 104 158 112H130C127 104 128 94 134 90L136 68C133 66 130 60 132 53Z", sky)
    k.add(wreath, latte)
    k.over(dies.fit("ABT", 19, 109, 42, 64, 11, navy, .84), dies.fit("263", 196, 282, 42, 64, 11, navy, .84))
    k.over(star(144, 78, 19, "#1d3f8e", .4), star(144, 78, 16, WHITE, .4))
    k.over(lab(156, 26, "HAFA ADAI", 20, blue, 112, HUMAN, "500"), lab(149, 138, "C.N.M.I.-U.S.A.", 20, blue, 134, HUMAN, "500"))
    holes(k, ((66, 17), (234, 17), (66, 134), (234, 134)), "#c2c6cc", 4)


# ------------------------------------------------------------------ American Samoa

@drawn(AS, "Motu O Fiafiaga")
def as_standard(k):
    k.face = k.lin([(0, "#4a86b4"), (.3, "#6fb0d0"), (.6, "#c3dce4"), (.68, "#6fabc6"), (.8, "#3f90b8"), (1, "#2a6a94")])
    k.add("".join(ellipse(x, y, rx, ry, "#dfeaf0", .35) for x, y, rx, ry in ((40, 58, 46, 6), (110, 72, 52, 7), (70, 86, 60, 5), (270, 66, 40, 6), (200, 40, 36, 4))))
    k.add(path("M0 100C14 96 26 97 44 101C60 98 74 102 90 103H0Z", "#4f7d92"), rect(0, 103, 300, 47, "#2a7ba6", opacity=.55))
    k.add("".join(line(x, y, x + w, y, "#8fc6da", .8, .5) for x, y, w in ((8, 112, 50), (80, 118, 60), (30, 126, 70), (228, 114, 50), (250, 124, 40), (110, 132, 60))))
    q = [(178, 26), (196, 16), (214, 22), (230, 18), (246, 34), (252, 56), (262, 78), (264, 98), (256, 110), (176, 112), (166, 98), (170, 76), (164, 58), (172, 44)]
    k.add(blob(q, "#24451f"))
    # tufts of leaves, lit from the upper left, spilling past the outline
    for i in range(230):
        a, r = i * 2.399, (i / 230) ** .5
        x, y = 213 + 47 * r * math.cos(a), 62 + 47 * r * math.sin(a)
        tone = ("#1d3a1a", "#2c5424", "#3a6428", "#4a7830", "#6c9440", "#8aaa50")[max(0, min(5, int(3.2 - (x - 213) / 22 - (y - 62) / 24 + (i * 7) % 3 - 1)))]
        k.add(path(f"M{x - 4:.1f} {y + 2:.1f}L{x - 2:.1f} {y - 2.4:.1f}L{x:.1f} {y - .6:.1f}L{x + 1.6:.1f} {y - 3.4:.1f}L{x + 4:.1f} {y + 1.4:.1f}Z", tone))
    k.add(path("M168 98L186 92L204 98L222 94L244 98L264 96L262 112L240 116L200 113L172 114Z", "#7f8a6a"), path("M172 104L190 100L200 108L226 102L246 108L258 104", "none", stroke="#4a5542", sw=1.6), path("M162 114H268", "none", stroke="#bfe0e8", sw=1.2, opacity=.7))
    palm = path("M273 108C274 92 276 78 270 58L274 57C281 76 279 94 280 108Z", "#17222a")
    for d in ("M272 58C264 48 252 46 246 54C256 52 264 54 272 60", "M272 57C262 54 252 60 250 70C258 62 266 60 273 60", "M272 57C274 46 284 42 293 48C284 50 278 54 273 60", "M272 57C282 54 291 58 293 68C286 62 280 60 273 60", "M272 57C268 48 268 44 272 38C276 46 276 52 273 60"):
        palm += path(d + "Z", "#17222a", stroke="#6fa8c0", sw=.7)
    k.add(palm, path("M262 110C268 105 286 105 292 110Z", "#17222a"))
    k.over(dies.fit("6283", 14, 166, 43, 63, 9.6, "#101418", .8))
    for x, y, t, w in ((150, 30, "MOTU O FIAFIAGA", 172), (150, 139, "AMERICAN SAMOA", 160)):
        k.over(lab(x, y, t, 20, "#0f1418", w, SANS, "700", stroke="#a8d0e0", sw=1))
    holes(k, ((60, 16), (240, 16), (60, 135), (240, 135)), "#e8eef0", 4)


# ------------------------------------------------------------------ the federal government

@drawn(GOV, "For Official Use Only")
def gov_standard(k):
    navy = "#17398a"
    k.face = "#fdfdfd"
    k.add(rect(4, 4, 292, 142, "none", 7, stroke="#c8404c", sw=1.4))
    k.add(g(ins.wave(66, 28, 172, 88, .09, .2, .9, "#f3b8b0", "#fffafa", "#93a0d4", .44), opacity=.5))
    k.add("".join(lab(94 + i * 75, 126, "U.S. GOVERNMENT", 9, "#e6e4ee", 68, SANS, "700") for i in range(2)), lab(214, 126, "U.S.", 9, "#e6e4ee", 16, SANS, "700"))
    k.over(lab(150, 21, "U.S. GOVERNMENT", 18, navy, 137, SANS, "700", stroke=navy, sw=.5))
    k.over(dies.fit("G10", 14, 107, 43, 64, 8.6, navy, .76), dies.fit("B2657", 125, 287, 43, 64, 8.6, navy, .76))
    k.over(lab(12.6, 141, "A", 22, navy, 10, SANS, "700"), rect(20, 119, 33, 23, navy), lab(36.6, 136, "GSA", 14.6, WHITE, 28, SANS, "700"))
    k.over(lab(149, 141, "FOR OFFICIAL USE ONLY", 17, navy, 138, SANS, "700", stroke=navy, sw=.4))
    x, bars = 231, ""
    for i in range(30):
        w = (.7, 1.3, .6, 1.8, .9)[(i * 7) % 5]
        bars += rect(round(x, 1), 118, w, 13, "#26262a")
        x += w + (.7, 1.1, .6)[i % 3]
    k.over(bars)
    holes(k, ((58, 11), (240, 11), (58, 139), (240, 139)), "#d3d4d8", 4)


# ------------------------------------------------------------------ the diplomatic corps

def diplomatic(k, chars, title):
    k.face = k.lin([(0, "#a6d6ee"), (1, "#8cc4e6")])
    k.add(path("M0 0H300V37C210 18 90 18 0 37Z", "#c3203a"))
    if title:
        k.over(spaced(148 - (len(title) - 1) * 8.7, 148 + (len(title) - 1) * 8.7, 22.6, title, 15, WHITE))
    s = circle(0, 0, 14.4, WHITE, stroke="#2a3a5e", sw=.8) + circle(0, 0, 10, "#f4f1e6", stroke="#8a7a3a", sw=.8) + g(ins.eagle_up("#5a4426", "#2a1e10"), 0, 0, .2)
    k.over(g(s + ins.arc_text("DEPARTMENT OF STATE", 10.8, 0, 3, "#2a3a5e", span=190) + ins.arc_text("UNITED STATES", 10.8, 180, 3, "#2a3a5e", span=110, inside=True), 26, 21))
    k.over(lab(275, 22.6, "FM", 11.4, "#f3d3da", 18, SANS, "700"), circle(258, 18.6, 4.4, "none", stroke="#f3d3da", sw=1.4), path("M250 19.6H262L259 17", "none", stroke="#f3d3da", sw=1.1))
    k.over(lab(77, 109, chars[:3], 90, "#121316", 90, OLDSERIF, "700", stroke="#121316", sw=.5), lab(207, 109, chars[3:], 90, "#121316", 132, OLDSERIF, "700", stroke="#121316", sw=.5))
    k.over(rect(17, 124, 34, 12, "#c3203a", 1), lab(34, 132.4, "MO - YR", 6.4, WHITE, 27))
    k.over(lab(149, 131, "Issued By And Property Of The", 4.2, "#26323e", 48, SANS, "500"), lab(149, 136, "UNITED STATES DEPARTMENT OF STATE", 4.2, "#26323e", 66, SANS, "700"))
    holes(k, ((62, 17), (238, 17), (62, 133), (236, 133)), "#33434e", 3.4)


@drawn(DIP, "Diplomat")
def diplomat(k):
    diplomatic(k, "DBB2046", "DIPLOMAT")


@drawn(DIP, "Consul")
def consul(k):
    diplomatic(k, "CBB0573", "CONSUL")


@drawn(DIP, "Embassy and Consular Staff")
def staff(k):
    diplomatic(k, "SBB3918", "")


# ------------------------------------------------------------------ any tribe's plate

@drawn(TRIBE, "Tribal plates")
def tribal(k):
    """Stands for the plate of any nation without its own row, so it copies
    nobody's seal: a plain woven band above and below the words."""
    ink, red, blue, gold = "#33291c", "#b03a2a", "#22507e", "#dca63a"
    k.face = "#f4ecd9"
    for y in (0, 127):
        k.add(rect(0, y, 300, 23, blue if y else red))
        k.add("".join(poly([(x, y + 11.5), (x + 10, y + 3), (x + 20, y + 11.5), (x + 10, y + 20)], gold) + poly([(x + 5, y + 11.5), (x + 10, y + 7.2), (x + 15, y + 11.5), (x + 10, y + 15.8)], "#f4ecd9") + poly([(x + 21, y + 11.5), (x + 25, y + 8), (x + 29, y + 11.5), (x + 25, y + 15)], "#f4ecd9") for x in range(0, 300, 30)))
    k.over(lab(150, 42, "TRIBAL NATION", 17, ink, 154, SANS, "700"))
    k.over(dies.fit("TN", 42, 104, 52, 62, 8.6, ink, .82), dies.fit("4071", 126, 260, 52, 62, 8.6, ink, .8))
