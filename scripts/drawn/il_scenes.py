"""Illinois's picture plates: landscapes, wildlife, roads and the Sporting
Series (see il.py for the frame)."""

import math

import insignia as ins
from fitted import fit
from greatlakes import INK, SCRIPT, WHITE, WIDE, outline, rows
from il import base, head, illinois, lincoln_small, low, num, pair
from insignia import wave
from kit import SANS, SERIF, circle, ellipse, g, line, path, rect, star
from lettering import lab
from ok_general import bison

NAVY = "#152c5c"


@illinois("America Remembers")
def remembers(k):
    b = "#24549c"
    sky = rect(0, 0, 300, 150, k.lin([(0, "#ffffff"), (.5, "#ffffff"), (.75, "#ece6ee"), (1, "#b9a4b8")]))
    flag = g(wave(0, 0, 330, 90, .3, .3, 1, red="#b05a64", white="#f0e8ec", blue="#4a5f96", canton=.38), 20, 92, rotate=-6)
    base(k, sky + flag + rect(0, 60, 300, 60, k.lin([(0, "#ffffff"), (.5, "#ffffff", .8), (1, "#ffffff", 0)])))
    k.over("".join(lab(19, 24 + i * 15.6, c, 18, b, None, SERIF, "700", style="italic") for i, c in enumerate("ILLINOIS")))
    k.over(lab(152, 29, "America Remembers...", 21, "#24549c", 172, SCRIPT, "700", style="italic", stroke="#24549c", sw=.6), path("M62 37C110 30 180 34 226 32C180 38 120 38 84 42Z", "#c8283c"))
    num(k, None, 78, 240)
    pair(k, "AR", INK, 270, 46)
    low(k, "September 11, 2001", WHITE, 120, 140, 13, SANS, 146, "800", "italic", "#3a3040")
    k.over(lab(268, 137, "Land of Lincoln", 6, INK, 40, SERIF, "700", style="italic"))


@illinois("Environmental")
def environmental(k):
    grass = "".join(path(f"M{x} 150C{x + 2} {110 - h} {x + d * .5} {80 - h} {x + d} {60 - h}", "none", stroke=c, sw=1.6) for x, h, d, c in ((24, 10, -10, "#c8a05c"), (32, 30, 6, "#b88a4c"), (44, 0, -16, "#d8b46c"), (60, 34, 14, "#c8a05c"), (70, 10, 34, "#b88a4c"), (92, 0, 30, "#d8b46c")))
    seed = "".join(path(f"M{x} {y}l-5 -16l3 -1l3 15l4 -15l3 1z", "#c88a4c") for x, y in ((16, 60), (40, 40), (28, 72), (76, 38), (104, 58), (120, 72)))
    base(k, rect(0, 0, 300, 150, k.lin([(0, "#7f9a4c"), (.5, "#a8b878"), (1, "#5f7a34")], x2=1, y2=1)) + ellipse(210, 60, 90, 50, "#c4d09c", opacity=.5) + grass + seed)
    r = "#d8202c"
    k.add(path("M88 6L98 24C104 32 100 42 92 46C88 66 78 86 62 98L54 130L44 128L50 92C52 70 58 54 70 42C74 34 78 26 82 22Z", r, stroke="#7a0f18", sw=1), path("M94 24L108 30L96 38Z", "#ee7a2c", stroke="#7a3a10", sw=.7), path("M84 24C90 22 96 24 96 28L95 38C90 42 84 36 84 24Z", INK), circle(89, 27, 1.6, WHITE), path("M70 50C60 66 56 80 54 96M78 54C70 72 64 84 58 94M50 100L48 126", "none", stroke="#8a1420", sw=1.8), path("M76 72L82 84M70 82L76 92", "none", stroke="#6a4a2c", sw=2))
    k.over(lab(168, 34, "Illinois", 32, WHITE, 112, SCRIPT, "500"), lab(152, 136, "Land of Lincoln", 15, WHITE, 104, SCRIPT, "500"))
    num(k, None, 84, 242, WHITE)
    pair(k, "EN", WHITE, 272)


@illinois("Illinois-Michigan Canal")
def canal(k):
    t, s = "#a8824c", "#8ac8e6"
    base(k, path("M0 80C10 66 24 64 34 72C50 70 60 80 80 78C130 88 180 98 220 100C250 108 280 108 300 112V130H0Z", "#d8c4a0") + path("M0 108C80 104 200 116 300 108V150H0Z", s) + path("M4 88H62C76 88 84 98 82 112H4Z", t, stroke="#7a5a30", sw=1) + "".join(rect(x, 92, 7, 12, "#f0e4c8") for x in (12, 26, 40, 54)) + path("M0 84H60", "none", stroke="#7a5a30", sw=2) + path("M84 96C110 92 160 104 236 100", "none", stroke="#c4a878", sw=5))
    head(k, "#2aa8e0", 134, 29, 24, SERIF)
    k.over(lab(152, 38, "Land of Lincoln", 7.4, INK, 60, SERIF, "700"), lab(152, 137, "Illinois & Michigan Canal", 11, WHITE, 154, SANS, "800", stroke="#5a5a5c", sw=.8))
    num(k, None, 76, 232, "#5f4a38")
    pair(k, "CA", "#5f4a38", 274)


@illinois("Retired Law Enforcement")
def retired(k):
    b = "#24508c"
    base(k, g(wave(-20, -14, 350, 180, .2, .3, 1, red="#d88a80", white="#f4ecec", blue="#6f8ac0", canton=.44), 0, 0) + rect(0, 0, 300, 150, "#ffffff", opacity=.18))
    c, d = "#d8b48c", "#8a6238"
    badge = lambda x, y, s: star(x, y, s, c, inner=.5, stroke=d, sw=1) + circle(x, y, s * .3, "#ecd4b4", stroke=d, sw=.7)
    k.add(path("M14 58C18 52 24 56 28 52C32 56 38 52 42 58C40 66 42 72 40 78C36 84 32 86 28 90C24 86 20 84 16 78C14 72 16 66 14 58Z", c, stroke=d, sw=1), circle(28, 70, 6, "#ecd4b4", stroke=d, sw=.7), badge(68, 48, 15), badge(66, 92, 15))
    k.over(ins.arc_text("RETIRED", 40, 0, 10, b, span=62, family=SERIF, cx=46, cy=70), ins.arc_text("LAW ENFORCEMENT", 44, 180, 9.4, b, span=116, family=SERIF, inside=True, cx=46, cy=72))
    head(k, b, 114, 29, 25, SERIF)
    low(k, "Land of Lincoln", b, 86, 139, 14, SERIF, style="italic", weight="500")
    num(k, None, 92, 250, b, n=5)
    pair(k, "RL", b, 279, 48, 32)


@illinois("State Police Memorial Park")
def state_police(k):
    t = "#1f5a5c"
    base(k, rect(0, 0, 300, 150, k.lin([(0, "#c9bca8"), (.5, "#e2d8c8"), (1, "#a8957c")], x2=1, y2=1)) + g(path("M-60 -30C-30 -44 10 -50 60 -44C40 -36 46 -30 30 -26C36 -20 24 -16 14 -14C16 4 6 24 -8 40C-14 30 -10 16 -8 4C-20 0 -26 -12 -18 -22C-34 -26 -48 -28 -60 -30Z", "#8a7a66"), 200, 72, 1.3, opacity=.6) + line(0, 40, 300, 40, t, 1.4))
    k.add(star(38, 84, 34, "#b9bcc2", inner=.56, points=6, rot=-90, stroke=INK, sw=1), "".join(circle(round(38 + 33 * math.cos(math.radians(a)), 1), round(84 + 33 * math.sin(math.radians(a)), 1), 2.6, "#d4d7dc", stroke=INK, sw=.7) for a in range(-90, 270, 60)), circle(38, 84, 17, "#dfe1e5", stroke=INK, sw=.8), rect(10, 79, 56, 10, INK), rows(38, ("ALWAYS REMEMBER", 86.6, 6, 50, WHITE), ("ILLINOIS", 76, 5.4, 22, INK), ("STATE POLICE", 96, 4.6, 26, INK)))
    head(k, t, 128, 25, 15, WIDE, 150)
    low(k, "State Police Heritage Foundation", t, 148, 138, 9, SERIF, 152)
    lincoln_small(k, t, 13, 18, 7, SERIF, ("Land", "of", "Lincoln"), 28)
    num(k, None, 78, 252, n=5)
    pair(k, "HF", t, 272, 48, 32)


@illinois("Law Enforcement Torch Run")
def torch_run(k):
    o = "#f29a1c"
    flames = path("M20 96C50 74 90 56 130 74C170 90 210 60 262 66C230 80 210 100 170 100C130 104 90 88 60 100C40 108 20 116 8 128Z", "#f7b82c") + path("M40 104C80 84 110 92 150 104C190 114 230 90 292 84C250 108 220 128 170 122C120 116 90 108 40 124Z", o) + circle(48, 88, 24, "#f7c62c") + "".join(g(path("M-2 -27L0 -38L2 -27Z", "#f7a82c"), 48, 88, 1, rotate=a) for a in range(-100, 101, 22)) + path("M6 122C30 110 60 124 78 118V150H6Z", "#d8262e")
    base(k, flames)
    k.add(circle(32, 88, 4, INK), "".join(g(circle(0, -10, 3, INK) + path("M-3 -6L3 -6L2 4L-2 4Z", INK), 32, 98, .8, rotate=a) for a in range(0, 360, 72)), rows(30, ("Special", 119, 9, 36, INK), ("Olympics", 128, 9, 42, INK), ("Illinois", 137, 7, 26, INK)), rect(10, 14, 44, 28, "#2a7ac0"), rows(32, ("TORCH RUN", 34, 7, 40, WHITE)), path("M14 26C26 16 38 28 50 18V24C38 32 26 22 14 30Z", "#f7b82c"))
    head(k, "#d8263c", 120, 31, 25, SANS, 152, "700")
    b = "#1f5a9c"
    k.over(lab(152, 41, "Land of Lincoln", 8, "#d8263c", 64, SANS, "500"), lab(152, 131, "LAW ENFORCEMENT TORCH RUN", 8.6, "#c8202e", 138, SANS, "700"), rect(80, 133.6, 142, 8.6, b), lab(151, 140.6, "FOR SPECIAL OLYMPICS ILLINOIS", 7, WHITE, 132, SANS, "700"))
    num(k, None, 62, 246, b, n=5)
    pair(k, "SO", b, 272, 46, 34)


@illinois("Park District Youth Program")
def parks(k):
    streak = "".join(path(f"M{-20 + i * 34} 150L{90 + i * 40} 0H{104 + i * 40}L{10 + i * 34} 150Z", WHITE, opacity=.45) for i in range(8))
    base(k, rect(0, 0, 300, 150, k.lin([(0, "#6aaade"), (.4, "#b8daf0"), (1, "#f4f9fd")])) + streak)
    bow = lambda x, y, c, r: g(path("M0 0L-7 -4V4ZM0 0L7 -4V4Z", c), x, y, 1, rotate=r)
    k.add(path("M56 100C70 126 96 138 120 128M200 96C214 68 232 60 244 78C250 100 262 112 284 104", "none", stroke="#2f3f7a", sw=1), path("M22 48L48 18L74 58L56 100Z", "#d8662c", stroke="#5a2a10", sw=1), path("M48 18L74 58L46 56Z", "#5a8a4c"), path("M22 48L46 56L56 100Z", "#e8a83c"), path("M46 56L74 58L56 100Z", "#8a4a6c"), path("M48 18L46 56L56 100M22 48L74 58", "none", stroke="#5a2a10", sw=1), "".join(bow(*b) for b in ((66, 116, "#6a4a9c", 30), (84, 128, "#d85a2c", 10), (104, 132, "#4a9a5c", -20), (212, 72, "#6a4a9c", -50), (228, 66, "#d85a2c", 0), (246, 86, "#4a9a5c", 70), (262, 107, "#d83c6a", 20), (280, 104, "#6a4a9c", -20))))
    head(k, NAVY, 92, 26, 15, SERIF, 152)
    k.over(lab(152, 37, "Land of Lincoln", 8.6, NAVY, 58, SERIF, "700", style="italic"), lab(152, 129, "PARK DISTRICTS", 10, NAVY, 88, WIDE, "900"), lab(168, 139, "Benefit Youth", 9, NAVY, 54, SANS, "500"))
    num(k, None, 88, 236, "#1a3a74")
    pair(k, "YP", "#1a3a74", 270)


@illinois("Route 66")
def route66(k):
    base(k, rect(0, 0, 300, 150, k.lin([(0, "#2f3f8c"), (.35, "#8a94c4"), (.6, "#ffffff"), (1, "#f0903c")])) + path("M0 124L34 116L58 84H66L76 74L96 92L130 120C190 132 250 130 300 136V150H0Z", INK) + path("M6 0H34C44 26 62 50 74 76L66 84C46 60 20 30 6 0Z", INK) + path("M20 0C36 30 54 52 70 78", "none", stroke=WHITE, sw=1.6))
    k.add(path("M12 36C22 42 30 40 42 32C54 40 62 42 72 36C68 48 78 56 74 68C68 80 50 80 42 90C34 80 16 80 10 68C6 56 16 48 12 36Z", WHITE, stroke=INK, sw=2.4), line(12, 62, 73, 62, INK, 0), rows(42, ("ILLINOIS", 51, 7, 32, INK), ("U.S. ROUTE", 59, 6.4, 38, INK), ("66", 80, 22, 26, INK)), rows(28, ("Land of", 104, 7, 26, INK), ("Lincoln", 112, 7, 26, INK)))
    head(k, WHITE, 150, 32, 26, SANS, 154, "900", edge=INK, sw=1.4, style="italic")
    low(k, "Where the Road Begins", WHITE, 134, 138, 11, SANS, 154, "800", "italic")
    num(k, None, 106, 250)
    pair(k, "SS", INK, 274)


@illinois("Saluting Agriculture")
def agriculture(k):
    s, b = "#a9b9d8", "#2a74bc"
    silo = lambda x, w, y: rect(x, y, w, 134 - y, s, stroke="#7f92b8", sw=.8) + path(f"M{x} {y}L{x + w / 2} {y - 10}L{x + w} {y}Z", "#8a9cc4") + "".join(line(x, yy, x + w, yy, "#8a9cc4", .6) for yy in range(int(y) + 6, 134, 6))
    base(k, rect(0, 118, 300, 32, k.lin([(0, "#ffffff"), (1, "#a8cca8")])) + silo(52, 36, 98) + silo(92, 14, 104) + rect(106, 112, 40, 22, "#c4d0e6") + line(26, 134, 26, 44, s, 3) + path("M26 48L6 96M26 48L70 90M26 48L98 100M20 134L26 60L32 134M22 76H30M21 96H31M20 114H32", "none", stroke=s, sw=1.6))
    k.add(g(wave(0, 0, 26, 24, .14, .3, .9, stars=False), 26, 10, rotate=12), line(26, 8, 28, 48, "#6a7a9c", 1.2), path("M8 116C10 110 26 110 32 112L38 114L36 122L30 122V134H27V124H14V134H11V122ZM36 126C40 120 50 120 54 126L52 134H50V130H42V134H39Z", "#7a2f24"))
    head(k, b, 118, 28, 21, SANS, 150, "900")
    k.over(lab(150, 38, "Land of Lincoln", 8.6, b, 88, SANS, "800"))
    low(k, "Saluting Agriculture", b, 114, 138, 10, SANS, 150, "800")
    num(k, None, 92, 232)
    pair(k, "AG", INK, 275)


def rider(c=WHITE):
    return (circle(-26, 40, 19, "none", stroke=c, sw=2.6) + circle(30, 40, 19, "none", stroke=c, sw=2.6) + path("M-26 40L-12 14H20L4 40ZM-12 14L4 40M20 14L30 40M20 14L24 4H32M-16 10H-6", "none", stroke=c, sw=2.4) +
            path("M-14 8C-18 -12 -8 -30 10 -36L16 -28C12 -20 12 -14 22 -4L30 2L27 7L10 -4L4 -14C2 -4 4 4 6 10L16 22L8 40L2 38L6 24L-10 14Z", c) + circle(18, -42, 8, c) + path("M8 -44C10 -54 26 -54 28 -44Z", c))


@illinois("Share the Road")
def share_road(k):
    y = "#f7c21c"
    base(k, rect(0, 0, 300, 150, k.lin([(0, "#2aa4dc"), (.4, "#b8e2f4"), (.55, "#e4f4fb"), (1, "#5abce6")], x2=1, y2=0)) + g(rider(), 224, 70, 1.05, opacity=.85) + rect(0, 124, 300, 26, INK))
    k.add(rect(42, 100, 4, 28, INK), path("M44 16L74 48L44 80L14 48Z", y, stroke=INK, sw=2), path("M26 50C27 42 30 40 36 40H42C46 40 48 44 49 50V56H26ZM30 48H45L43 43H32Z", INK), circle(31, 57, 3, INK), circle(44, 57, 3, INK), circle(58, 42, 2.6, INK), path("M56 46H60L62 56H54Z", INK), rect(22, 78, 44, 22, y, rx=2, stroke=INK, sw=1.6), rows(44, ("SHARE", 87.5, 7, 28, INK), ("THE ROAD", 95.6, 7, 36, INK)))
    head(k, INK, 104, 27, 18, SANS, 152, "700")
    k.over(lab(152, 37, "LAND OF LINCOLN", 7.4, INK, 70, SANS, "500"))
    low(k, "SAME RIGHTS, SAME RULES", y, 136, 138, 10, SANS, 152, "700")
    num(k, None, 84, 244)
    pair(k, "BK", INK, 272)


@illinois("Support Youth Golf")
def youth_golf(k):
    grass = "".join(path(f"M{x} 140l1.6 -{5 + (x * 7) % 5}l1.8 {5 + (x * 7) % 5}z", INK) for x in range(4, 300, 4))
    base(k, rect(0, 0, 300, 150, k.lin([(0, "#5a6aa8"), (.35, "#a88a94"), (.6, "#f2a03c"), (1, "#f7b83c")])) + outline("Illinois", 268, 70, 124, "#c87a3c", opacity=.7) + rect(0, 138, 300, 12, INK) + grass)
    k.add(fit("motifs.golfer", 52, 80, h=118, c=INK))
    head(k, WHITE, 118, 30, 24, SERIF, 152, "700")
    k.over("".join(lab(9, 97 + i * 12, t, 10.6, WHITE, None, SERIF, "700", "start", style="italic") for i, t in enumerate(("Support", "Youth", "Golf"))), lab(150, 136, "Land of Lincoln", 12, WHITE, 98, SERIF, "700"))
    num(k, None, 90, 232, WHITE)
    pair(k, "YG", WHITE, 274)


@illinois("Wildlife Prairie Park")
def prairie_park(k):
    gr, br = "#0f5a44", "#8a4f1c"
    k.defs.append(f'<clipPath id="{k.id("sun")}"><circle cx="46" cy="78" r="36"/></clipPath>')
    base(k, f'<g clip-path="url(#{k.id("sun")})">' + rect(8, 40, 76, 78, k.lin([(0, "#2a62b4"), (.4, "#5ab4dc"), (.7, "#f7c24c"), (1, "#f7a83c")])) + "</g>", "#ede2c4")
    k.add(path("M10 106C30 100 60 100 82 106C60 110 30 110 10 106Z", gr), g(bison("#5f3414", "#4a2810", "#3a1f0c", "#7a4a24"), 16, 58, .6))
    k.over(lab(46, 118, "PEORIA", 10, br, 70, WIDE, "700"), lab(152, 21, "ILLINOIS", 14, gr, 158, WIDE, "900"), lab(152, 36, "Wildlife Prairie Park", 14, br, 182, SCRIPT, "700", style="italic"), lab(152, 138, "Land of Lincoln", 12, gr, 86, SCRIPT, "700", style="italic"))
    num(k, None, 96, 250, gr)
    pair(k, "WP", gr, 276, 45, 33, weight="700")


# ------------------------------------------------------------------ the Sporting Series

TAN, CREAM, G, B = "#ead4ac", "#fbf6ee", "#0f5a44", "#7f4a1c"


def sporting(design, face, ink, side, title, title_c, series, art, letters, tagc, x0=100, x1=246):
    @illinois(design)
    def paint(k):
        base(k, "", face)
        k.add(rect(6.5, 26, 287, 17, k.lin([(0, series), (.4, series), (.85, series, 0), (1, series, 0)], x2=1, y2=0)))
        k.add(art(k) if callable(art) else art)
        k.over(lab(152, 23, "ILLINOIS", 18, title_c, 158, SERIF, "700", style="italic"))
        if title:
            k.over(lab(10, 38.4, "Sporting Series", 12, WHITE, 148, SERIF, "700", "start", style="italic"))
        num(k, None, x0, x1, ink)
        pair(k, letters, side, 274)
        k.over(lab(152, 138, "Land of Lincoln", 9, tagc, 68, SERIF, "700"))
    return paint


def leaper(k):
    line_ = path("M88 34C120 14 150 36 180 48C220 56 250 16 288 14", "none", stroke=INK, sw=.9)
    return rect(6.5, 26, 287, 17, k.lin([(0, G), (.24, G), (.36, "#f2b83c"), (.7, "#f7d89c"), (1, "#f7d89c", 0)], x2=1, y2=0)) + rows(40, ("Sporting", 34, 8, 42, WHITE), ("Series", 42, 8, 30, WHITE), family=SERIF, style="italic") + line_ + g(fit("fauna.bass_leap", 0, 0, h=80), 50, 88)


sporting("Bass", CREAM, G, G, False, G, "#0f5a44", leaper, "SF", G)
sporting("Deer", CREAM, B, B, True, G, "#7a4a14", fit("fauna.buck_standing", 48, 84, h=84, c="#8a4a24", dk="#2f1a0e", hi="#b87a4c"), "SW", G)
sporting("Duck", TAN, B, B, True, G, G, fit("fauna.mallard_rising", 48, 90, h=84), "SD", G)


def geese():
    wing = "#6a4a34"
    one = path("M44 -30C36 -32 32 -26 26 -20C16 -14 4 -12 -8 -8C-24 -4 -34 4 -40 14L-26 12C-14 14 0 10 10 2C20 -4 28 -12 34 -22L46 -26Z", "#b89a78", stroke=INK, sw=1) + path("M10 -10C4 -30 -10 -48 -30 -58C-28 -48 -34 -44 -30 -38C-34 -32 -28 -28 -30 -20C-24 -14 -14 -8 -4 -4Z", wing, stroke=INK, sw=1) + path("M26 -20C32 -27 36 -32 44 -31L47 -26L36 -22L30 -14Z", INK) + path("M36 -26L42 -25L38 -22Z", WHITE) + path("M-26 -46L-2 -14M-30 -34L-6 -10M-28 -22L-10 -8", "none", stroke="#c9a988", sw=1.4) + path("M-40 14L-30 6L-24 12Z", WHITE, stroke=INK, sw=.8)
    return g(one, 40, 84, .86) + g(one, 58, 116, .56)


sporting("Goose", TAN, G, G, True, G, INK, geese(), "SG", G)


def pheasant():
    r = "#8a4a24"
    return (path("M62 92L142 118L144 121L56 108Z", "#a8683a", stroke=INK, sw=.9) + "".join(line(74 + i * 9, 97 + i * 2.8, 72 + i * 9, 105 + i * 1.8, INK, .9) for i in range(7)) + path("M28 52C36 50 40 58 42 66C56 72 68 84 74 100C66 114 46 120 32 116C18 110 12 92 18 76C22 68 26 60 28 52Z", r, stroke=INK, sw=1.2) +
            path("M24 58C22 48 28 40 36 40C44 40 46 48 42 54L43 64C36 70 28 68 24 62Z", "#1f6a54", stroke=INK, sw=1) + path("M30 44C36 40 44 44 42 52C36 54 30 52 30 44Z", "#d8202e") + path("M44 46L53 50L43 52Z", "#e8d8a0", stroke=INK, sw=.8) + circle(38, 46, 1.6, WHITE) + path("M24 64C30 70 38 70 43 65", "none", stroke=WHITE, sw=3) +
            path("M36 116L32 134M46 114L48 134M26 135H38M42 135H54", "none", stroke="#8a7a5a", sw=2) + "".join(path(f"M{x} {y}q4 3 7 0", "none", stroke="#3a1c0c", sw=1.2) for x, y in ((22, 80), (32, 78), (42, 80), (24, 92), (36, 90), (48, 92), (30, 104), (44, 104), (56, 100))))


sporting("Pheasant", TAN, B, B, True, G, "#d8263c", pheasant(), "SP", "#d8263c", 112, 250)
sporting("Turkey", TAN, B, B, True, B, "#1f4f9c", fit("fauna.gobbler", 48, 86, h=88), "SY", B)
