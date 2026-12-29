"""Ontario's graphic plates for army regiments, teams and campuses. Regimental
badges, team marks and university arms are redrawn as plain devices."""

import clubs
import insignia as ins
import mascots
import newengland as ne
from can import INK, RED, WHITE, aribbon, bands, circle, crown, ellipse, g, lab, line, mleaf, path, pol, poly, poppy, rect, spray
from can_on import on
from emblems import scroll
from kit import OLDSERIF, SANS, SERIF, star

SILVER, STEEL = "#c4c8ce", "#565b63"
GOLD, BRONZE = "#d9a93a", "#6a4a14"


def strap(r, inner, c, ink, top="", bottom="", size=5.4, spans=(None, None), field=WHITE, edge=GOLD, family=OLDSERIF):
    return clubs.ring(top, bottom, r, inner, c, field, ink, rim=edge, sw=1.3, size=size, spans=spans, family=family, weight="700")


def rays(n, r, inner, c, dk, sw=.5):
    pts = []
    for i in range(n * 2):
        pts.append(pol(r if i % 2 == 0 else inner, i * 180 / n))
    return poly(pts, c, stroke=dk, sw=sw)


def horse(c=WHITE, dk="#8a8f96"):
    """A galloping horse in one colour, 24 wide, for the middle of a badge."""
    return path("M-12 1C-10 -4 -4 -5 2 -4C5 -8 8 -9 10 -8L13 -3L11 -1L8 -3C8 1 6 3 5 4L10 8L9 11L3 6C0 6 -3 6 -5 5L-9 11L-11 10L-9 4L-14 6C-14 4 -13 2 -12 1Z", c, stroke=dk, sw=.5)


@on("48th Highlanders")
def highlanders(k):
    b = "#24489c"
    o = circle(0, 2, 30, b, stroke=SILVER, sw=1.4) + circle(0, 2, 19.6, "#d8202c", stroke=SILVER, sw=1.6)
    o += ins.arc_text("DILEAS", 22.8, -78, 6, WHITE, span=74, cy=2) + ins.arc_text("GU BRATH", 22.8, 78, 6, WHITE, span=86, cy=2)
    o += lab(0, 6, "48", 19, WHITE, 21, SERIF, "700", stroke="#7a1420", sw=.6) + lab(0, 14, "HIGHLANDERS", 4.4, WHITE, 29, SANS, "700")
    o += path("M-11 -11C-12 -22 -7 -33 3 -34C9 -34 12 -30 14 -25L9 -26C8 -22 11 -17 12 -11C4 -14 -4 -14 -11 -11Z", SILVER, stroke=STEEL, sw=1) + circle(5, -29, 1.3, INK) + path("M-6 -14L-4 -24M0 -15L1 -25M6 -14L5 -23", "none", stroke=STEEL, sw=.8)
    return o + circle(0, 32, 3.6, SILVER, stroke=STEEL, sw=.8)


@on("Army Cadet League of Canada (Ontario)")
def cadets(k):
    o = mleaf(0, -6, 52, "#c49a4a", BRONZE, 1.6) + crown(0, -12, 18) + lab(0, 3, "RCAC", 14, "#2a2418", 32, SERIF, "700")
    o += scroll(0, 11, 38, 6, "", "#f0e4c4", BRONZE, INK, 4) + lab(0, 15.4, "ACER ACERPORI", 4, INK, 30, SANS, "700") + scroll(0, 22, 46, 7, "", "#c8242e", "#6a1218", WHITE, 4)
    return o + lab(0, 27, "CADET LEAGUE OF CANADA", 4.4, WHITE, 40, SANS, "700")


@on("Governor General's Horse Guards Association")
def horse_guards(k):
    b = "#2f3a72"
    o = rays(16, 26, 20, "#e8d9a4", BRONZE) + g(scroll(0, 14, 48, 8, "", b, GOLD, WHITE, 4), 0, 8) + path("M-30 0C-34 10 -30 20 -20 24L-17 18C-24 14 -26 8 -23 2ZM30 0C34 10 30 20 20 24L17 18C24 14 26 8 23 2Z", b, stroke=GOLD, sw=1)
    o += strap(22, 15, b, "#f0e2b4", "GOVERNOR GENERAL'S", "HORSE GUARDS", 4.2, (190, 128), "#c8202c") + g(horse(), 0, 1, .95) + crown(0, -20, 19)
    return g(o + rect(-4, 25, 8, 7, SILVER, 1, stroke=STEEL, sw=.8), 0, 2, .96)


@on("Lincoln and Welland Regiment Foundation")
def lincoln_welland(k):
    t = "#2a8a9c"
    o = path("M-31 14C-30 26 -14 31 0 31C14 31 30 26 31 14L24 12C20 20 10 23 0 23C-10 23 -20 20 -24 12Z", "#c83a34", stroke=GOLD, sw=1.2) + ins.arc_text("NON NOBIS SED PATRIAE", 27, 180, 4.6, "#f8ecc8", span=112, inside=True, cy=-2, family=SERIF)
    o += strap(24, 16.4, t, "#f8ecc8", "LINCOLN & WELLAND", "", 5, (206, None), "#dfeff2")
    shell = path("M0 12C-6 12 -5 9 -8 7C-14 4 -13 -8 -7 -10C-4 -12 4 -12 7 -10C13 -8 14 4 8 7C5 9 6 12 0 12Z", WHITE, stroke="#8a8f96", sw=1) + "".join(line(0, 9, x, y, "#a4a9b0", .9) for x, y in ((-10, 1), (-8, -6), (-3, -9), (3, -9), (8, -6), (10, 1)))
    return o + shell + crown(0, -21, 22)


@on("Queens Own Rifles of Canada")
def queens_own(k):
    o = mleaf(0, 2, 60, SILVER, STEEL, 1.4) + "".join(line(0, 20, *pol(26, a, 0, 4), STEEL, .7) for a in (-70, -45, -20, 20, 45, 70))
    o += circle(0, 6, 15.4, SILVER, stroke=STEEL, sw=1.4) + circle(0, 6, 11, "#b81c2c", stroke=STEEL, sw=.8) + lab(0, 13, "2", 20, WHITE, None, SERIF, "700")
    return o + ins.arc_text("QUEEN'S OWN RIFLES", 11.8, 180, 3.8, "#33373d", span=250, inside=True, cy=6, family=SERIF) + crown(0, -9, 17, SILVER, "#b81c2c", STEEL)


@on("Queen's York Rangers")
def york_rangers(k):
    o = g(spray(27, 9, "#3f7a42", "#1f4426", 168, 30, 7, 12) + spray(27, 9, "#3f7a42", "#1f4426", -168, -30, 7, 12), 0, 3)
    o += "".join(circle(*pol(28, a, 0, 3), 2.8, c, stroke="#4a1c2c", sw=.5) for a, c in ((150, "#c8283a"), (-150, "#c8283a"), (105, "#a05a9c"), (-105, "#a05a9c"), (62, "#a05a9c"), (-62, "#a05a9c")))
    o += path("M-18 -16H18V8C18 18 8 24 0 28C-8 24 -18 18 -18 8Z", "#cfe6d6", stroke="#7a9a86", sw=1.4) + crown(0, -18, 18)
    f = OLDSERIF
    return o + "".join(lab(0, y, t, s, "#4a7a66", w, f, "700") for t, y, s, w in (("QUEEN'S", -7, 7.4, 27), ("RANGERS", 1, 7.4, 30), ("1ST", 9, 7, 11), ("AMERICAN", 16.4, 5.4, 24)))


@on("Royal Canadian Legion (Ontario Provincial Command)")
def legion(k):
    p = "#4a3a86"
    o = strap(25, 18, "#d8a83a", "#3a2a10", "MEMORIAM EORUM RETINEBIMUS", "", 4, (230, None), "#f4ead0", BRONZE) + mleaf(0, -2, 29, "#c8202c", "#6a1218", .8)
    o += path("M-29 9H29L26 21H-26Z", p, stroke=GOLD, sw=1.4) + lab(0, 18.4, "LEGION", 10, "#f4e4b0", 40, SERIF, "700")
    o += path("M-20 21H20C18 29 10 32 0 32C-10 32 -18 29 -20 21Z", "#d8a83a", stroke=BRONZE, sw=1) + "".join(g(poppy(4.6), x, 26) for x in (-9, 0, 9))
    return o + crown(0, -22, 19)


@on("Royal Hamilton Light Infantry")
def rhli(k):
    o = path("M-30 0C-24 24 24 24 29 0L31 -6L24 -3C20 14 -14 16 -19 -1Z", SILVER, stroke=STEEL, sw=1.3) + ellipse(-24, -1, 9, 4.6, "#e8ebee").replace("/>", f' stroke="{STEEL}" stroke-width="1.3"/>') + ellipse(-24, -1, 5, 2.2, "#8d939b")
    o += path("M-12 14C-6 0 -4 -6 0 -13C4 -6 6 0 12 14", "none", stroke="#8a9a3a", sw=2) + path("M0 -12C-10 -18 -10 -6 0 -11C10 -6 10 -18 0 -12Z", "none", stroke="#8a9a3a", sw=2) + path("M-10 13L-13 24M10 13L13 24", "none", stroke="#8a9a3a", sw=2.4)
    return o + lab(0, 10, "RHLI", 16, "#e8d08a", 33, SERIF, "700", stroke="#7a5a1a", sw=1.4) + crown(0, -17, 23)


@on("Royal Regiment of Canada")
def royal_regiment(k):
    o = rays(16, 31, 21, "#d8a83a", BRONZE) + rays(8, 27, 19, "#f0cf7a", BRONZE) + circle(0, 0, 17, "#26407e", stroke=GOLD, sw=1.4)
    o += ins.arc_text("NEC ASPERA TERRENT", 12.4, 0, 3.8, "#f0dfa8", span=250, family=SERIF) + circle(0, 0, 11, "#c8202c", stroke=GOLD, sw=1)
    o += "".join(g(path("M0 8C-4 2 -4 -5 0 -9C4 -5 4 2 0 8Z", WHITE, stroke="#8a8f96", sw=.5), 0, 0, rotate=a) for a in (-26, 26, 0)) + rect(-5, 4, 10, 3, GOLD, 1, stroke=BRONZE, sw=.5)
    o += scroll(0, 21, 50, 8, "", "#c8242e", "#6a1218", WHITE, 4) + lab(0, 27.4, "READY AYE READY", 4.6, "#f8ecc8", 38, SANS, "700")
    return o + crown(0, -20, 19)


@on("Royal Regiment of Canadian Artillery")
def artillery(k):
    o = rect(-36, -21, 72, 21, "#e8201c") + rect(-36, 0, 72, 21, "#17246a")
    y, d = "#e2c23a", "#4a3a0c"
    o += path("M-17 -4L-15 -7L18 1L24 9L20 11L8 5Z", y, stroke=d, sw=.8) + circle(0, 4, 8, "none", stroke=d, sw=3.6) + circle(0, 4, 8, "none", stroke=y, sw=2.2) + "".join(line(0, 4, *pol(8, a, 0, 4), y, 1) for a in range(0, 360, 45)) + circle(0, 4, 2, y, stroke=d, sw=.5)
    return o + scroll(0, 13, 32, 3.6, "", y, d, INK, 3) + scroll(0, -8.4, 18, 2.6, "", y, d, INK, 3) + crown(0, -8, 13, y, "#c8202c", d)


@on("Support Our Troops")
def troops(k):
    return aribbon(70, "#f6d670", "#c89a2c", 17, True, "Support Our Troops")


@on("Toronto Scottish Regiment")
def toronto_scottish(k):
    o = "".join(g(ne.path("M0 -6L3 0L0 6L-3 0Z", "#3a6a48", stroke="#17382a", sw=.5), *pol(28, a), rotate=a + 60) for a in range(0, 360, 12)) + star(0, 0, 31, SILVER, .62, points=4, stroke=STEEL, sw=1) + star(0, 0, 25, "#e4e7ea", .62, rot=-45, points=4, stroke=STEEL, sw=1)
    o += strap(22, 15.4, "#26407e", "#eef1f6", "TORONTO", "SCOTTISH", 5.2, (82, 92), WHITE, SILVER) + mleaf(0, 0, 27, "#c8202c", "#6a1218", .7)
    return o + path("M-6 11C-6 3 -8 0 -5 -6L-3 -11L-1 -7C5 -6 8 -1 10 3L7 6L3 3C2 6 4 8 5 11Z", WHITE, stroke="#565b63", sw=.9) + line(-3, -10, -7, -17, "#d8b04a", 1.3) + path("M-5 -5L-7 2M-6 0L-8 6", "none", stroke="#8a8f96", sw=1)


GO = dict(chars="GOTEAM", x0=85, at=(48, 74))


@on("Hamilton Tiger-Cats", **GO)
def ticats(k):
    y = "#f4a81c"
    o = circle(6, -3, 27, WHITE, stroke=INK, sw=2) + ins.arc_text("TIGER-CATS", 19.6, 14, 7.6, INK, span=130, family=SANS, weight="800", cx=6, cy=-3) + ins.arc_text("FOOTBALL", 19.8, 132, 5.4, INK, span=74, family=SANS, inside=True, cx=6, cy=-3)
    return o + g(mascots.tiger_crouch(), -35, -19, .82)


@on("Ottawa Redblacks", **GO)
def redblacks(k):
    pts = []
    for i in range(30):
        pts += [pol(33, i * 12), pol(29.4, i * 12 + 9)]
    o = poly(pts, INK) + circle(0, 0, 27, "#c8202c") + circle(0, 0, 24.4, INK)
    return o + path("M-13 15L-9 -14H9C17 -14 18 -3 10 0L15 15H6L2 2H-1L-3 15ZM0 -4H6C9 -4 9 -8 6 -8H1Z", WHITE).replace("/>", ' fill-rule="evenodd"/>')


@on("Ottawa Senators", **GO)
def senators(k):
    r, gd = "#c8202c", "#c2a25a"
    o = path("M-10 -28C-2 -36 16 -30 22 -20L6 -14C-6 -12 -10 0 -8 14L-14 28C-26 16 -20 -6 -10 -28Z", r, stroke=INK, sw=1.6, join="round")
    o += path("M-32 -12C-26 -12 -20 -8 -18 0L-16 12C-24 10 -31 0 -32 -12Z", INK, stroke=INK, sw=1) + path("M-12 -20C0 -28 18 -26 22 -10L24 2L18 4L18 -4L8 -4L10 14L-2 26C-10 14 -14 0 -12 -20Z", INK, stroke=gd, sw=1.6, join="round")
    o += path("M9 -3H18L20 5L23 9L19 11L20 17L14 24L8 22L4 12Z", "#e4c48c", stroke=INK, sw=1.1, join="round") + path("M12 1H17M15 14H19", "none", stroke=INK, sw=1.4) + path("M-8 -12C2 -18 12 -18 20 -11", "none", stroke=gd, sw=2)
    return g(o, 3, 2)


@on("Toronto Argonauts", **GO)
def argonauts(k):
    n, l = "#16264a", "#7fa8d4"
    o = path("M-26 -26C-10 -32 14 -24 31 -30L26 -6C10 -2 -10 -8 -24 -2C-22 -10 -22 -18 -26 -26Z", WHITE, stroke=n, sw=2.4, join="round") + path("M-14 -4L-5 -25H4L8 -6L11 -5V-2H-1V-5L1 -6L0 -10H-7L-9 -6L-6 -5V-2H-17V-5ZM-5 -14H0L-1 -20Z", n).replace("/>", ' fill-rule="evenodd"/>')
    o += path("M-32 4C-22 -2 14 -2 30 6L34 2L31 16C22 30 -18 30 -28 16Z", n) + path("M-26 8C-12 4 12 4 26 10", "none", stroke=l, sw=1.6)
    return o + "".join(line(x, 9, x - 4, 25, WHITE, 1.8) for x in (-10, -3, 4, 11)) + path("M-20 14C-6 11 8 12 20 15", "none", stroke=WHITE, sw=1.8) + path("M-30 24C-18 32 10 33 28 24", "none", stroke=l, sw=2.6)


@on("Toronto Blue Jays", **GO)
def blue_jays(k):
    return g(mascots.jay("#1f58b0", "#16264e", WHITE), -33, -26, .92) + mleaf(20, -14, 21, RED, WHITE, 1)


@on("Toronto Maple Leafs", **GO)
def maple_leafs(k):
    half = "M0 -34L5 -24L12 -29L13 -20L24 -25L22 -13L33 -12L27 -3L32 5L24 6L25 15L15 14L13 21L4 18L3 32H0Z"
    c = "#1b4490"
    o = path(half, c) + g(path(half, c), 0, 0, -1, 1) + path("M0 -31V-14M0 -20L6 -25M0 -20L-6 -25M14 -14L21 -21M-14 -14L-21 -21M20 -4L29 -10M-20 -4L-29 -10M20 5L28 3M-20 5L-28 3", "none", stroke="#8fb0e0", sw=.9)
    return o + "".join(lab(0, y, t, 8.4, WHITE, w, SANS, "800") for t, y, w in (("TORONTO", -5, 41), ("MAPLE", 4, 31), ("LEAFS", 13, 28)))


@on("Toronto Raptors", **GO)
def raptors(k):
    o = circle(0, 0, 32, INK, stroke="#c8202c", sw=1.8) + ins.arc_text("TORONTO", 21.6, 0, 9, WHITE, span=140, family=SANS, weight="800") + ins.arc_text("RAPTORS", 21.8, 180, 9, WHITE, span=140, family=SANS, weight="800", inside=True)
    ball = circle(0, 0, 18, "#b4b9bf") + path("M-18 2C-8 -4 8 -4 18 2M-2 -18C-6 -6 -6 6 -2 18M-13 -13C-4 -8 6 -9 13 -13M-14 12C-6 7 6 7 14 12", "none", stroke=INK, sw=1.4)
    claw = "".join(path(f"M{x} -20C{x + 8} -8 {x + 6} 6 {x - 6} 20C{x + 1} 6 {x + 2} -8 {x - 2} -18Z", INK) for x in (-6, 4, 14))
    return o + ne.clip(k, ball + claw, "M-18 0A18 18 0 1 1 18 0A18 18 0 1 1 -18 0Z")


def wolf(c="#8d949c", lt="#eceff2", dk=INK):
    """A wolf's face from the front; 44 wide, 48 tall."""
    half = path("M0 -14L-8 -18L-18 -26L-19 -10L-22 2L-17 6L-18 12L-11 14L-6 22L0 24Z", c, stroke=dk, sw=1) + path("M0 -4C-6 -4 -10 2 -14 6L-11 13L-6 20L0 23Z", lt) + path("M-16 -21L-16 -11L-10 -15Z", dk) + path("M-13 -3L-5 0L-6 3L-12 1Z", dk) + circle(-8, .6, 1.2, "#f0c23a") + path("M-19 0L-14 1M-16 8L-12 8M-4 -12L-3 -5", "none", stroke=dk, sw=.9)
    return half + g(half, 0, 0, -1, 1) + path("M-4 11H4L2 15L0 16L-2 15Z", dk) + path("M0 16V19M-4 20C-2 19 2 19 4 20", "none", stroke=dk, sw=1)


@on("Lakehead University")
def lakehead(k):
    n, y = "#1f3f74", "#e0b42c"
    u = "M-31 -23H-13V-17H-16V6C-16 18 16 18 16 6V-17H13V-23H31V-17H28V8C28 34 -28 34 -28 8V-17H-31Z"
    return path(u, n, stroke=y, sw=3) + path(u, n, stroke=INK, sw=.6) + g(wolf(), 0, 6, .96) + lab(0, -27, "Lakehead", 11.6, n, 57, SERIF, "500")


@on("George Brown College", at=(52, 72))
def george_brown(k):
    o = rect(-36, -18, 72, 36, "#1464a8") + "".join(rect(28, -18 + i * 5.15, 8, 5.2, c) for i, c in enumerate(("#8a62b0", "#4a90d0", "#7cc4e8", "#f0a03a", "#f4cf4a", "#8ac45a", "#3aa89c")))
    o += path("M20 -8C6 -16 -26 -12 -30 0C-32 10 -10 14 8 9C-8 11 -26 8 -25 1C-23 -8 0 -12 20 -8Z", WHITE)
    return o + lab(-2, -1, "GEORGE", 9.6, WHITE, 38, SERIF, "700") + lab(1, 7.6, "BROWN", 9.6, WHITE, 36, SERIF, "700") + lab(16, 13, "COLLEGE", 4.4, WHITE, 18, SERIF, "600")


@on("Queen's University")
def queens(k):
    o, off = bands(-31, -27, 62, 27, (("#26408c", 1), ("#f0c22c", 1), ("#c8202e", 1)), amp=.13, cycles=.8, phase=.1, skew=.05)
    o += crown(-22, -14, 10, "#f0c22c", "#26408c", "#17264e")
    return o + ne.lines(1, (("QUEEN'S", 16, 11.4, 53), ("ALUMNI", 28, 11.4, 50)), "#26407c", "'Gill Sans','Trebuchet MS',Arial,sans-serif", "500")


@on("University of Toronto")
def u_of_t(k):
    n = "#26346c"
    o = clubs.rope_ring(31, "#8f98b8", n, 2.6, 52) + clubs.ring("UNIVERSITY", "OF TORONTO", 28.6, 19.4, WHITE, WHITE, n, size=6.4, spans=(138, 146), family=SERIF, weight="700")
    o += path("M-8 -4H8V6C8 11 3 14 0 16C-3 14 -8 11 -8 6Z", WHITE, stroke=n, sw=1.3) + path("M-8 1H8V6C8 11 3 14 0 16C-3 14 -8 11 -8 6Z", n) + rect(-6, -2.6, 4.4, 2.6, n) + rect(1.6, -2.6, 4.4, 2.6, n) + crown(0, 9, 8, WHITE, WHITE, n)
    return o + blob_tree(n)


def blob_tree(c):
    """A small round tree, the crest over a shield."""
    return ne.blob(((0, -17), (7, -14), (6, -8), (0, -7), (-6, -8), (-7, -14)), c) + line(0, -9, 0, -4, c, 1.6)


@on("University of Waterloo")
def waterloo(k):
    y, r = "#f0c22c", "#c8202c"
    o = clubs.ring("UNIVERSITY OF WATERLOO", "CONCORDIA CUM VERITATE", 32, 21.6, INK, WHITE, WHITE, rim=INK, size=5.2, spans=(172, 150), family=SERIF, weight="700")
    lion = path("M-4 4C-5 0 -2 -1 0 -3C0 -6 4 -6 4 -3L2 -2C5 0 4 3 5 5L2 3L-1 2L-3 5ZM-4 1L-7 -3L-5 -4L-3 0Z", r)
    d = "M-16 -16H16V2C16 11 7 16 0 20C-7 16 -16 11 -16 2Z"
    o += path(d, y, stroke=INK, sw=1.2) + ne.clip(k, path("M-18 9L0 -4L18 9V16L0 3L-18 16Z", INK) + path("M-18 11.6L0 -1.4L18 11.6V13.4L0 .6L-18 13.4Z", WHITE), d)
    return o + g(lion, -8, -8, .98) + g(lion, 9, -8, .98) + g(lion, 0, 12, .9)


@on("Wilfrid Laurier University")
def laurier(k):
    p = "#9a7ac0"
    o = clubs.ring("WILFRID LAURIER", "UNIVERSITY", 32, 21.4, p, WHITE, WHITE, rim="#7a5aa8", size=7, spans=(158, 104), family=SERIF, weight="700")
    s = "#c87a34"
    o += path("M-11 -9H11V4C11 10 5 13 0 15.6C-5 13 -11 10 -11 4Z", WHITE, stroke=s, sw=1.2) + path("M-11 -9H11V-3H-11Z", "#e8a04a") + mleaf(0, 5, 12, "#7a4aa8") + path("M-7 -6H-2M2 -6H7", "none", stroke=WHITE, sw=1.6)
    return o + path("M-14 9C-18 2 -17 -6 -13 -10M14 9C18 2 17 -6 13 -10", "none", stroke=s, sw=2.2) + path("M-15 13C-6 20 6 20 15 13L13 18C5 23 -5 23 -13 18Z", "#f0d8b4", stroke=s, sw=.8) + crown(0, -9, 10, "#e8c07a", p, s)
