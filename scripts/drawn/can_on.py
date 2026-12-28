"""Ontario's graphic licence plates: the shared frame, then the charity, club,
environment, flag, heritage and novelty designs, and the green vehicle plate.
Drawn against ServiceOntario's own images (reference-images/ontario)."""

import badges
import clubs
import dies
import insignia as ins
import motifs
import newengland as ne
from can import INK, RED, WHITE, aribbon, cflag, circle, crown, ellipse, flat_crown, florian, g, holes, lab, line, mleaf, path, pen, pol, poly, poppy, rect, trillium
from kit import SANS, SERIF, drawn
from newengland import blob

ON = "Ontario"
BLUE = "#0a7ec4"
HUMAN = "'Gill Sans','Trebuchet MS','Helvetica Neue',Arial,sans-serif"
ROMAN = "'Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif"


def frame(k, chars, c=BLUE, tag="YOURS TO DISCOVER", x0=94, border="#c4c9ce"):
    k.face = "#fdfdfd"
    k.add(rect(5.5, 5.5, 289, 139, "none", 11, stroke=border, sw=1.2 if border[1] == "c" else 2.4))
    k.over(lab(103.5, 33, "O", 27, c, 22, ROMAN, "500"), lab(160.5, 33, "NTARIO", 20.5, c, 90, ROMAN, "500"))
    k.over(dies.fit(chars, x0, 288, 41, 66, 7.8, c, .78))
    k.over(lab(151, 131.5, tag, 12.4, c, 137, ROMAN, "700"), flat_crown(273.5, 136, 20, c, "#fdfdfd"))
    if border[1] == "c":
        holes(k, ((60, 18), (241, 18), (60, 130), (241, 130)), "#fdfdfd", "#a9afb5", 3.6)
    else:
        holes(k, ((61, 14), (241, 14), (61, 135), (241, 135)), "#2c3034", None, 3.2)


def on(design, chars=None, x0=94, at=(52, 75), s=1):
    """Register an Ontario graphic plate: the function returns the picture, about 64 across round the origin."""
    def deco(fn):
        @drawn(ON, design)
        def plate(k):
            body = fn(k)
            frame(k, chars or k.number(3) + dies.letters(k.slug), x0=x0)
            k.add(g(body, *at, s))
        return plate
    return deco


@on("Ontario Square and Round Dance Federation")
def square_dance(k):
    c = "#d8142c"
    o = circle(-13, -26, 5.4, c) + path("M-19 -28C-22 -34 -14 -36 -10 -32L-8 -26ZM-20 -24L-25 -20L-21 -18Z", c)
    o += path("M-16 -20C-10 -23 -5 -20 -5 -14L-3 -4L6 4L22 10C14 18 -2 18 -10 15C-18 18 -26 14 -29 8C-22 6 -17 0 -16 -6L-20 -12Z", c)
    o += path("M-8 -17L6 -13L16 -8L14 -4L2 -7L-9 -11Z", c) + path("M-15 12L-20 26L-26 28L-25 31L-16 30L-9 14ZM-2 14L2 26L-4 31L6 31L8 26L6 13Z", c)
    o += circle(19, -28, 5, c) + path("M13 -30C14 -36 26 -35 25 -28L23 -30Z", c) + path("M14 -20C20 -23 27 -20 28 -13L25 0L24 8L12 7L12 -4L4 -10L6 -14L14 -11Z", c)
    return o + path("M12 5L4 17L-6 27L-4 32L8 23L17 11L22 22L14 31L26 31L30 22L24 5Z", c)


@on("Breast Cancer Society of Canada")
def bcsc(k):
    return g(aribbon(66, "#f4a9bc", "#e08aa4", 19), 0, -7) + mleaf(6, 16, 6, "#8c6a70") + lab(0, 35, "WWW.BCSC.CA", 6.4, "#3a3f45", 50, SANS, "400")


@on("Canadian Tire Jumpstart Charities")
def jumpstart(k):
    c = "#e0382c"
    o = circle(0, -28, 5.4, "none", stroke=c, sw=2) + pen(((-19, -14), (-11, -21), (0, -17), (11, -21), (19, -14)), c, 2.4)
    o += path("M0 -22V-10M0 -10L-8 -7L-14 -12L-16 -5M0 -10L8 -7L14 -12L16 -5", "none", stroke=c, sw=2.4, cap="round", join="round")
    o += path("M-10 -1C-3 -5 3 -5 10 -1C9 6 3 12 0 16C-3 12 -9 6 -10 -1Z", c, stroke=c, sw=2, join="round") + mleaf(0, 3, 7, WHITE)
    return o + lab(0, 30, "Jumpstart", 14, c, 60, "Rockwell,'Roboto Slab',Georgia,serif", "700")


@on("Farley Foundation")
def farley(k):
    b, d, w = "#3f6fae", "#1f3f74", "#eef3fa"
    o = blob(((-4, -12), (-14, -4), (-20, 8), (-20, 20), (-8, 24), (12, 24), (16, 10), (10, -6)), b, stroke=d, sw=1.2)
    o += blob(((-2, -10), (8, -8), (13, 4), (12, 22), (6, 24), (0, 12)), w, stroke=d, sw=1) + path("M4 6V24M-6 24C-8 16 -14 14 -18 18", "none", stroke=d, sw=1.2)
    o += blob(((-8, -30), (4, -36), (14, -30), (22, -23), (23, -17), (15, -14), (6, -11), (-6, -14)), w, stroke=d, sw=1.2) + blob(((-6, -33), (-15, -28), (-17, -14), (-11, -7), (-5, -14), (-3, -24)), b, stroke=d, sw=1.1)
    o += blob(((4, -36), (12, -33), (14, -27), (7, -26)), b) + circle(9, -25, 1.7, d) + ellipse(21.6, -20.4, 2.8, 2.2, d) + pen(((20, -16), (15, -14.6), (10, -16)), d, 1) + path("M-14 2L-10 -2M-17 9L-12 3M-18 15L-12 9", "none", stroke=w, sw=1)
    return g(o, 0, -7, .86) + lab(-21, 15, "the", 5, d, 7, HUMAN, "400") + lab(0, 25, "Farley", 17, d, 48, HUMAN, "700") + lab(1, 32.4, "Foundation", 7.6, d, 40, HUMAN, "400")


@on("Kinsmen Club of Goderich")
def kinsmen(k):
    c = "#e2323a"
    o = "".join(mleaf(*pol(27, a), 11, "#fdf4f4", c, 1, rotate=a) for a in range(-130, 131, 26))
    o += circle(0, 0, 20.6, WHITE) + path("M0 -22L22 0L0 22L-22 0Z", c, stroke=WHITE, sw=2) + path("M-15.5 6.5L6.5 -15.5L15.5 -6.5L-6.5 15.5Z", WHITE)
    o += "".join(lab(x, y, t, 9, c, None, SANS, "800") for t, x, y in (("K", -7, 9.6), ("I", 0.4, 3), ("N", 7, -3.2)))
    return o + rect(-20, 21, 40, 9.6, WHITE, 2, stroke=c, sw=1) + lab(0, 28.6, "CANADA", 8, c, 33, SANS, "700")


@on("MADD Canada (Mothers Against Drunk Driving)")
def madd(k):
    return lab(-3, 5, "MADD", 21, "#101114", 61, "'Arial Black','Helvetica Neue',Arial,sans-serif", "900") + mleaf(31, -8, 6, RED)


@on("St. John Ambulance")
def sja(k):
    o = mleaf(0, 1, 68, "#d8202c", "#141416", 2.4) + circle(0, 2, 22, "#141416")
    return o + "".join(g(path("M0 0L-8.6 -19L0 -14L8.6 -19Z", WHITE, stroke="#141416", sw=.6), 0, 2, rotate=a) for a in (0, 90, 180, 270))


@on("Association of Canadian Distillers")
def distillers(k):
    c = "#d8342a"
    o = path("M-22 -14H-4C-4 -2 -8 2 -11 3V16H-5V19H-21V16H-15V3C-18 2 -22 -2 -22 -14Z", INK) + path("M4 4H20V19H4ZM20 7H25V15H20", INK, stroke=INK, sw=1.6)
    o += circle(6, -17, 5, "none", stroke=INK, sw=2.2) + path("M4 -13L-2 -3L1 -1L3 -4L6 -2L8 -11ZM9 -13L14 0L17 -1L16 -5L19 -6L13 -15Z", INK) + path("M6 8V16M10 8V16M14 8V16", "none", stroke="#fdfdfd", sw=1)
    return o + circle(0, 0, 29, "none", stroke=c, sw=3.4) + line(-20.5, -20.5, 20.5, 20.5, c, 3.4)


@on("Canadian Blood Services")
def blood(k):
    r, d, t = "#cf2036", "#8c1c30", "#5ab8b4"
    o = path("M0 -7C-8 -18 -18 -21 -24 -14C-29 -8 -27 2 -19 3C-11 4 -5 -2 0 -7", "none", stroke=r, sw=8.4) + path("M0 -7C8 4 18 6 24 0C29 -7 27 -16 18 -17C10 -18 4 -12 0 -7", "none", stroke=t, sw=8.4)
    o += path("M-7 -14C-3 -10 3 -2 9 1.6", "none", stroke=t, sw=8.4) + path("M-9 1C-3 -3 3 -11 9 -15.6", "none", stroke=d, sw=8.4)
    return o + lab(0, 23, "BLOOD.CA", 10, r, 48, SANS, "700")


@on("Elmer the Safety Elephant", "7RULES")
def elmer(k):
    c, d = "#b9bdc3", "#26282c"
    o = blob(((-12, -12), (-28, -14), (-31, 4), (-24, 18), (-12, 14), (-8, 4)), c, stroke=d, sw=1.6) + blob(((10, -10), (18, -14), (21, -4), (15, 4)), c, stroke=d, sw=1.4)
    o += blob(((-14, -14), (2, -18), (13, -8), (17, 0), (27, 0), (32, -5), (33, 1), (26, 7), (14, 8), (9, 17), (-6, 18), (-14, 6)), c, stroke=d, sw=1.6)
    o += path("M-13 -15C-10 -19 10 -19 14 -12L16 -9C6 -14 -8 -13 -16 -11Z", "#f0b428", stroke=d, sw=1.2) + path("M-8 -17C-9 -30 9 -30 9 -16C4 -18 -4 -18 -8 -17Z", "#f0b428", stroke=d, sw=1.2)
    o += ellipse(1, -5, 3, 4.4, WHITE) + ellipse(10, -5, 2.6, 4, WHITE) + circle(2, -4, 1.7, d) + circle(10.6, -4, 1.6, d) + pen(((-2, 6), (4, 11), (11, 9)), d, 1.5)
    return o + path("M-9 17C-2 21 6 20 10 16L12 21L6 24L13 32L3 29L-2 33L-3 25L-9 23Z", "#d8202c", stroke=d, sw=1)


@on("Girl Guides of Canada")
def guides(k):
    c = "#1f4fd0"
    o = rect(-21, -32, 37, 32, c, 7) + rect(-18.6, -29.6, 32.2, 27.2, "none", 5.4, stroke=WHITE, sw=1.5) + g(motifs.trefoil(WHITE), -15, -28, .42)
    return o + "".join(lab(-21, y, t, 7, c, w, HUMAN, "700", anchor="start") for t, y, w in (("Girl Guides", 11, 42), ("of Canada", 18, 39), ("Guides", 27.4, 26), ("du Canada", 34.4, 40)))


@on("Grand Lodge A.F. & A.M. of Canada")
def masons(k):
    gold = "#e8bc4a"
    return mleaf(0, 0, 66, "#a81c24", gold, 2.6) + g(clubs.freemason(gold, "G", "#8c1620"), 0, -1, .74)


@on("Grand Lodge of Ontario, Independent Order of Odd Fellows")
def odd_fellows(k):
    o = "".join(ellipse(x, -28, 11, 5.6, "none") .replace("/>", f' stroke="{c}" stroke-width="2.6"/>') for x, c in ((-14, "#8aa8e0"), (0, "#9db4ea"), (14, "#d8202c")))
    o += "".join(lab(x, -25.4, t, 7, "#26305c", None, SANS, "700") for x, t in ((-14, "F"), (0, "L"), (14, "T")))
    o += rect(-26, -18, 52, 50, "#35226e", stroke="#d8283a", sw=2.2)
    return o + ne.lines(0, (("Odd", -6, 9.6, 15), ("Fellows", 4.4, 9.6, 31), ("&", 14.4, 9.6, 6), ("Rebekahs", 25, 9.6, 43)), WHITE)


@on("Knights of Columbus", s=1.02)
def knights(k):
    return g(badges.kc_emblem("#e8a828", "#24408c", "#c83a24"), 0, 0, .98)


@on("Ottawa Valley Adventure Playground", at=(53, 72))
def ottawa_valley(k):
    y = "#f0b428"
    o = path("M-14 -11C-8 -26 14 -26 20 -11", "none", stroke=y, sw=2.4) + "".join(line(*pol(21, a, 3, -10), *pol(27, a, 3, -10), c, 2.6) for a, c in ((-50, "#e8702c"), (-18, "#6a4ab0"), (14, "#d8408a"), (46, "#5ab04a")))
    o += pen(((-2, 6), (8, -2), (18, 5), (25, -5), (35, -8)), "#3f9ad8", 2) + pen(((12, 12), (20, 6), (30, 3)), "#6ab8e8", 1.4)
    f = "'Bradley Hand','Segoe Script','Comic Sans MS',cursive"
    return o + lab(-8, 5, "Ottawa", 17, INK, 50, f, "700", rotate=-6) + lab(1, 23, "Valley", 17, INK, 40, f, "700", rotate=-6)


@on("Radio Amateurs of Canada")
def radio(k):
    c = "#d82440"
    d = "M-14 -34L2 0L-14 34L-30 0Z"
    o = path(d, WHITE) + ne.clip(k, rect(-30, -34, 8, 68, c) + rect(-6, -34, 9, 68, c) + mleaf(-14, 0, 24, c), d) + path(d, "none", stroke=INK, sw=2.2)
    return o + line(-14, -20, -14, 24, INK, 1.2) + lab(16, 7, "RAC", 18, INK, 32, "Rockwell,'Roboto Slab',Georgia,serif", "800")


@on("Rotary International")
def rotary(k):
    b = "#1f6cb8"
    o = "".join(g(path("M-3 -29L-2.2 -35L2.2 -35L3 -29Z", b), rotate=i * 15) for i in range(24)) + circle(0, 0, 30.6, b) + circle(0, 0, 18.6, "#fdfdfd")
    o += "".join(g(path("M-1.4 -5L-2.6 -19H2.6L1.4 -5Z", b), rotate=i * 60) for i in range(6)) + circle(0, 0, 7, b) + circle(0, 0, 3.4, "#fdfdfd")
    return o + ins.arc_text("ROTARY", 21.6, 0, 7.4, WHITE, span=86, family=SANS, weight="800") + ins.arc_text("INTERNATIONAL", 21.6, 180, 7, WHITE, span=164, family=SANS, weight="800", inside=True)


@on("Trillium Gift of Life Network")
def gift_of_life(k):
    c = "#1f9a6c"
    o = path("M4 -28C-12 -16 -14 4 -4 14C6 22 18 24 28 30L24 34C10 30 -4 26 -12 14C-20 0 -14 -20 4 -28Z", c) + path("M8 14C-4 16 -20 20 -32 28L-24 32C-14 24 0 20 12 20Z", c)
    return o + g(trillium(12, "#eaf4fc", "#7ab4e0"), 4, -22) + lab(16, 1, "Gift of Life", 9.4, "#3a4046", 44, SANS, "400")


@on("Scouts Canada")
def scouts(k):
    o = path("M-3 -34L-26 14L-20 14L2 -30ZM3 -34L26 14L20 14L-2 -30Z", INK) + mleaf(0, -2, 32, RED)
    o += path("M0 -13C4 -8 3 -3 0 1C-3 -3 -4 -8 0 -13ZM-1.4 1C-3 -5 -9 -5 -8.6 -1C-6 -2 -5 1 -1.4 4ZM1.4 1C3 -5 9 -5 8.6 -1C6 -2 5 1 1.4 4ZM-5 4.4H5V6.6H-5ZM-1.6 7H1.6L0 11Z", WHITE)
    return o + lab(0, 25, "SCOUTS CANADA", 7.6, INK, 53, SANS, "800")


@on("Shriners International")
def shriners(k):
    return g(badges.scimitar("#c4cad0", "#d9a82e", "#e8d9a0", "#5a5230", "#e2b42e"), 1, 1, 1.08)


@on("Ducks Unlimited")
def ducks(k):
    return g(motifs.duck_line("#5cb430"), -26, -34, .62) + ne.lines(-24, (("DUCKS", 13, 9.4, 28), ("UNLIMITED", 23, 9.4, 50)), "#4a4e54", SANS, "600", anchor="start")


@on("Ontario Federation of Anglers and Hunters")
def ofah(k):
    b = "#2a62a8"
    sky = k.lin([(0, "#7fb2e0"), (.55, "#cfe4f4"), (.56, "#5a94cc"), (1, "#3a72b0")])
    o = ellipse(0, 0, 33, 25, b) + ellipse(0, 0, 32, 24, WHITE) + ellipse(0, 0, 31, 23, b) + ellipse(0, 0, 25, 16, sky)
    o += ne.put(ne.loon_swimming(), (0, 0, 74, 50), 1, 1, w=40)
    s = .72
    return o + g(ins.arc_text("ONTARIO FEDERATION", 26.6, 0, 6.2, WHITE, span=132, family=SANS) + ins.arc_text("ANGLERS AND HUNTERS", 26.4, 180, 6, WHITE, span=136, family=SANS, inside=True), 0, 0, 1.08, s)


@on("Don't Drink and Drive")
def dont_drink(k):
    c = "#d8202c"
    o = path("M-19 -14H15L-2 5Z", "none", stroke=INK, sw=2.4, join="round") + path("M-13 -8H9L-2 4Z", INK) + path("M-2 4V20M-10 20.6H6", "none", stroke=INK, sw=2.4) + circle(1, -10, 2.4, "#c8342c")
    o += circle(13, -15, 4.6, "none", stroke=INK, sw=2) + path("M11 -11L7 0L9.6 1L11 -2L13.4 -1L15 -10ZM15 -12L21 -1L23 -2L22 -5L24.4 -6L18 -14Z", INK)
    return o + circle(0, 0, 27, "none", stroke=c, sw=3.6) + line(-19, -19, 19, 19, c, 3.6)


@on("Ontario Flag")
def ontario_flag(k):
    r, b = "#c8202e", "#24408c"
    o = rect(-34, -20, 68, 40, r) + rect(-34, -20, 34, 20, b)
    o += ne.clip(k, path("M-34 -20L0 0M0 -20L-34 0", "none", stroke=WHITE, sw=4.4) + path("M-34 -20L0 0M0 -20L-34 0", "none", stroke=r, sw=1.6) + path("M-17 -20V0M-34 -10H0", "none", stroke=WHITE, sw=6.6) + path("M-17 -20V0M-34 -10H0", "none", stroke=r, sw=3.8), "M-34 -20H0V0H-34Z")
    o += path("M10 -11H25V2C25 9 20 13 17.5 14.6C15 13 10 9 10 2Z", "#1f7a3c", stroke="#17382a", sw=.6) + path("M10 -11H25V-4H10Z", WHITE) + path("M17.5 -11V-4M10 -7.6H25", "none", stroke=r, sw=1.8)
    return o + "".join(mleaf(x, y, 6, "#ecc23a") for x, y in ((14.2, 0), (20.8, 0), (17.5, 7)))


@on("Road Safety")
def road_safety(k):
    f = "'Lucida Grande',Verdana,'Helvetica Neue',Arial,sans-serif"
    o = lab(0, -13, "Road Safety", 11, INK, 66, f, "700") + rect(-33, -8.4, 66, 31, "#1c6a36", 1.6) + rect(-31.4, -6.8, 62.8, 27.8, "none", 1, stroke="#e6efe6", sw=.8)
    return o + lab(0, 4.4, "It starts", 10.6, WHITE, 43, f, "700") + lab(0, 16.4, "with you", 10.6, WHITE, 43, f, "700")


@on("Anishinabek Nation")
def anishinabek(k):
    o = path("M-9 26C-28 18 -34 -4 -22 -19C-10 -33 12 -33 23 -19C33 -6 29 12 22 18", "none", stroke=INK, sw=2.2)
    o += path("M0 -24L5 -20L4 -13L11 -15L25 -8L28 0L24 -2L22 4L18 0L15 5L12 0L5 0L8 10L14 14H-14L-8 10L-5 0L-12 0L-15 5L-18 0L-22 4L-24 -2L-28 0L-25 -8L-11 -15L-4 -13L-4 -19L-9 -19L-4 -23Z", INK)
    return o + path("M0 -12L6 -5L0 3L-6 -5Z", "#fdfdfd") + rect(-28, 14.6, 57, 16, "#fdfdfd") + lab(1, 21.4, "ANISHINABEK", 7.6, INK, 53, SANS, "800") + lab(13, 29, "NATION", 7.6, INK, 28, SANS, "800")


@on("Canadian Flag")
def canadian_flag(k):
    return cflag(-28, -20, 57, 35, amp=.06, cycles=.9, phase=.05, pole="#9aa0a6") + circle(-28, -24, 2, "#b8bec4")


@on("Franco-Ontarian Flag")
def franco(k):
    c = "#149a48"
    o = rect(-35, -20, 70, 40, WHITE, stroke=c, sw=1.2) + rect(-35, -20, 35, 40, c) + motifs.tall_fleur(-17.5, 0, 24, WHITE)
    for a in (0, 120, 240):
        o += g(path("M0 0C-9 -3 -8 -10 0 -14C8 -10 9 -3 0 0Z", "none", stroke=c, sw=2), 17.5, 1, rotate=a + 60)
    return o


@on("Garden River First Nation Ketegaunseebee")
def garden_river(k):
    d = "M-28 -24C-10 -33 10 -33 28 -24V20L0 33L-28 20Z"
    o = path(d, "#7cc0e4") + ne.clip(k, "".join(poly(((0, 8), pol(46, a - 5, 0, 8), pol(46, a + 5, 0, 8)), "#f0862c", stroke="#7a3a14", sw=.6) for a in range(-80, 81, 20)) + rect(-30, 8, 60, 28, "#e8762c"), "M-26 -8C-10 -14 10 -14 26 -8V18L0 31L-26 18Z")
    o += path("M-2 -8L-15 16H15L2 -8L4 -13M-2 -8L-4 -13", INK, stroke=INK, sw=1.4) + path("M-3 16L0 8L3 16Z", "#e8762c") + path(d, "none", stroke="#4a5a62", sw=2.2)
    o += path("M-20 -13C-12 -18 -6 -17 0 -14C6 -17 12 -18 20 -13", "none", stroke="#c8502c", sw=2.4)
    return o + ins.arc_text("KETEGAUNSEEBEE", 58, 0, 5.6, INK, span=44, family=SANS, cx=0, cy=33.6) + lab(0, -17.6, "GARDEN RIVER", 5.6, INK, 42, SANS, "700") + lab(0, 23, "First Nation", 5, "#5a1c10", 24, SANS, "600")


@on("Loon")
def loon(k):
    d = "M-31 -25H31V24H-31Z"
    o = rect(-31, -25, 62, 49, "#a9bccc") + "".join(pen(((x, y), (x + 9, y - 1), (x + 17, y)), c, 1.4) for x, y, c in ((-30, 14, "#4a7ab0"), (-8, 18, "#4a7ab0"), (10, 13, "#7aa4c8"), (-27, 21, "#2f8a6a"), (12, 21, "#4a7ab0"), (-30, 7, "#7aa4c8"), (4, 22, "#7aa4c8")))
    return o + ne.clip(k, ne.put(ne.loon_swimming(), (0, 0, 74, 50), 0, -4, w=58), d)


@on("Nishnawbe Aski Nation")
def nan(k):
    c = "#d8202c"
    o = ellipse(0, -2, 19, 27, c) + "".join(circle(x, y, 4.6, WHITE) for x, y in ((0, -22), (0, 18), (-12, -13), (12, -13), (-12, 9), (12, 9)))
    o += ellipse(0, -2, 11, 13, WHITE, None) + path("M0 -14V10M-8 -8H8M-9 -3H9M-9 2H9M-7 7H7M-8 -8V7M8 -8V7", "none", stroke=INK, sw=1.4) + circle(0, -12, 2.6, INK)
    return o + ins.arc_text("UNITY·STRENGTH·SUCCESS", 29, 180, 5.6, INK, span=196, family=SANS, inside=True, cy=-2)


@on("Trillium")
def trillium_plate(k):
    return g(trillium(37, "#f4f8fe", "#8fb0dc", "#a9c878", "#6a9a4a"), 0, -6, rotate=180)


@drawn(ON, "Veteran")
def veteran(k):
    frame(k, k.number(3) + "VET")
    k.add(g(g(poppy(27), 0, -7) + ins.arc_text("VETERAN", 31, 180, 10.6, INK, span=104, family=SERIF, inside=True, cy=-10), 52, 74))


@on("United Empire Loyalists' Association of Canada")
def loyalists(k):
    gold, d = "#d8a030", "#6a4a14"
    o = "".join(mleaf(*pol(25, a), 13, "#d8702c" if i % 3 else "#e8a03a", "#8a3a14", .7, rotate=a) for i, a in enumerate(range(10, 171, 20)))
    o += "".join(g(blob(((0, -7), (4, -4), (3, -1), (5, 2), (2, 5), (0, 7), (-2, 5), (-5, 2), (-3, -1), (-4, -4)), "#6a8a3a" if i % 2 else "#8a9a3c", stroke="#3a4a1c", sw=.6), *pol(25, -a), rotate=-a) for i, a in enumerate(range(10, 171, 20)))
    o += crown(0, -24, 15) + circle(0, 27, 3.4, "#a8202c")
    f = "'Snell Roundhand','Apple Chancery',Georgia,serif"
    return o + lab(-3, 9, "G", 30, gold, None, f, "700", stroke=d, sw=1) + lab(6, 11, "R", 24, gold, None, f, "700", stroke=d, sw=1) + lab(2, -5, "III", 8, gold, 8, SERIF, "700", stroke=d, sw=.6)


HEART = "M0 30C-6 14 -29 4 -29 -12C-29 -26 -8 -32 0 -15C8 -32 29 -26 29 -12C29 4 6 14 0 30Z"


@on("Heart")
def heart(k):
    return path(HEART, "#e0104c")


@on("I Heart")
def i_heart(k):
    return path(HEART, "#e0104c") + path("M-7 -16H7V-11H3V11H7V16H-7V11H-3V-11H-7Z", WHITE)


@on("Ontario Association of Fire Chiefs")
def fire_chiefs(k):
    c = "#c81c40"
    o = path(florian(27), c, stroke="#6a1424", sw=1.6, join="round") + path(florian(24), "none", stroke="#f0d8dc", sw=.6) + circle(0, 0, 12, "#8c1c30", stroke="#f0d8dc", sw=.8)
    o += line(-8, 8, 7, -8, "#e8c23a", 1.8) + line(8, 8, -7, -8, "#c4cad0", 1.8) + path("M4 -10L10 -7L6 -4ZM-10 -9L-5 -10L-5 -5Z", "#d4d9de") + rect(-1.4, -10, 2.8, 20, "#e8c23a", 1)
    o += path("M-8 4C-7 -5 7 -5 8 4L12 6H-12Z", "#f4f4f2", stroke="#33363a", sw=.8) + lab(0, -18, "FIRE", 6, WHITE, 11, SANS, "800") + lab(0, 22.4, "RESCUE", 5, WHITE, 17, SANS, "800")
    return g(o, 0, -7) + lab(0, 32, "PROUD to SERVE", 7.4, "#23262a", 52, SERIF, "700")


@on("Ontario Paramedic Association")
def paramedics(k):
    c = "#2a3a94"
    o = g(motifs.star_of_life(c, "#f0c23a"), -19, -19, 19 / 36) + mleaf(0, 8, 19, RED) + path("M0 -14C5 -10 -4 -6 0 -2C4 2 -4 5 0 9", "none", stroke="#f0c23a", sw=2.2) + line(0, -16, 0, 14, "#f0c23a", 1.6)
    return o + ins.arc_text("ONTARIO", 26, 0, 7, c, span=78, family=SANS) + ins.arc_text("PARAMEDIC ASSOCIATION", 26, 180, 6.6, c, span=212, family=SANS, inside=True) + "".join(line(*pol(29, a), *pol(29, a + 12), c, 2.6) for a in (-72, 60))


@on("Ontario Professional Fire Fighter Association")
def opffa(k):
    o = clubs.fire_union("#e2a63a", "#17181b", "#c8202a", ("", "", "", ""))
    ring = "'Rockwell','Georgia',serif"
    return g(o, 0, 0, .96) + lab(0, -21, "A", 11, INK, None, ring, "800") + lab(-24, 4, "I", 12, INK, None, ring, "800") + lab(24, 4, "F", 12, INK, None, ring, "800") + lab(0, 25, "ONTARIO", 5.6, INK, 24, ring, "800")


@on("Professional Engineers Ontario")
def engineers(k):
    o = ""
    for i in range(6):
        x, y = -31 + i * 8.6, 2 + i * 5
        o += poly(((x, y), (x + 5.6, y + 3.4), (x + 27, y - 14), (x + 21.4, y - 17.4)), "#2a6a94" if i % 2 else "#1f4a74") + line(x + 23, y - 17.6, x + 34 - i * 2.4, y - 26.6 + i * 2, "#4a94a8", 1.8, cap="butt")
    return g(o, 0, 3)


@on("Equine Canada")
def equine(k):
    c = "#d8202c"
    d = "M-18 26C-34 10 -30 -28 0 -29C30 -28 34 10 18 26"
    o = path(d, "none", stroke=c, sw=12) + path(d, "none", stroke="#fdfdfd", sw=9) + path("M-20 23C-32 8 -28 -25 0 -26C28 -25 32 8 20 23", "none", stroke=c, sw=1)
    o += "".join(rect(-1.6, -3, 3.2, 6, c).replace("<rect", f'<rect transform="translate({x} {y}) rotate({r})"') for x, y, r in ((-25, 8, -12), (-26, -4, 4), (-22, -15, 34), (25, 8, 12), (26, -4, -4), (22, -15, -34)))
    return o + mleaf(0, 0, 36, c)


@on("International Ch'ang-Hon Taekwon-Do Federation")
def taekwondo(k):
    b = "#2a6ab0"
    o = clubs.ring("INTERNATIONAL CH'ANG-HON", "TAEKWON-DO FEDERATION", 31, 23, WHITE, "#5a9ad4", "#26303c", size=5, spans=(168, 156), body="")
    o += path("M-23 0H23M-20 -11H20M-20 11H20M0 -23V23", "none", stroke=b, sw=.8) + ellipse(0, 0, 11, 23, "none").replace("/>", f' stroke="{b}" stroke-width=".8"/>')
    o += path("M-21 -8L-14 -12L-10 -5L-17 -1ZM-19 4L-12 2L-9 9L-16 11Z", "#c8342c", None)
    return o + circle(-1, -14, 3.4, INK) + path("M-4 -10L4 -11L6 -2L20 -13L22 -10L8 5L4 7L3 20H-2L-3 6L-6 -1L-11 3L-13 0L-8 -7Z", INK) + path("M2 -9L10 -12L11 -9L4 -5Z", INK)


@on("Ontario Federation of Snowmobile Clubs")
def ofsc(k):
    t, b = "#17a89a", "#2464b0"
    o = rect(-21, -34, 42, 46, t) + "".join(ne.g(path("M0 -30L3 -22L1.6 -22L6 -13L3 -13L9 -3L4 -3L12 8H-12L-4 -3L-9 -3L-3 -13L-6 -13L-1.6 -22L-3 -22Z", WHITE), x, y, s) for x, y, s in ((-9, 3, .95), (10, 4, .66), (1, 6, .5)))
    o += path("M-21 6C-10 0 10 4 21 -1V12H-21Z", WHITE)
    o += path("M-14 9C-12 2 -2 2 1 8L10 11C16 11 21 15 25 20L20 23H-14L-18 17Z", b) + circle(-6, 4, 4.6, b) + circle(-6, 4, 5.4, "none", stroke=WHITE, sw=.8) + path("M-17 24L-10 20H14L19 25L28 25L30 23", "none", stroke=b, sw=2.4, cap="round") + path("M-19 27H20M2 12L12 14", "none", stroke=b, sw=1.6) + path("M-2 10L8 13L4 17H-12", "none", stroke=WHITE, sw=1.2)
    return o


@on("Ontario Lacrosse Association")
def lacrosse(k):
    gold = "#e0a020"
    o = path("M17 32C20 12 24 0 22 -10C18 -16 16 -26 22 -30C30 -33 34 -26 31 -14", "none", stroke=INK, sw=2.6, cap="round") + path("M22 -10L31 -14M19 -16L32 -19M19 -21L32 -24M21 -12L27 -29M25 -13L31 -28", "none", stroke=gold, sw=1)
    f = "'Avenir Next Condensed','Arial Narrow',Arial,sans-serif"
    return o + lab(18, -8, "ONTARIO", 8, INK, 32, f, "800", anchor="end") + lab(17, 1.6, "LACROSSE", 10.4, gold, 50, f, "800", anchor="end") + lab(17, 9, "HALL OF FAME", 6.4, INK, 39, f, "700", anchor="end") + mleaf(-28, 6.8, 6, INK)


@drawn(ON, "Green Vehicle")
def green_vehicle(k):
    c = "#0f6e4c"
    k.add(rect(5.5, 5.5, 289, 139, "none", 9, stroke=c, sw=2.6))
    k.face = "#f8faf9"
    k.over(lab(103.5, 34, "O", 27, c, 22, ROMAN, "500"), lab(160.5, 34, "NTARIO", 20.5, c, 90, ROMAN, "500"))
    k.over(g(trillium(17, "#f6faff", "#9db8d8", "#7ab05a", "#3f7a30"), 164, 73))
    k.over(dies.fit("GV" + dies.letters(k.slug, 2), 14, 146, 42, 66, 7.4, c, .8), dies.fit(k.number(3), 188, 286, 42, 66, 7.4, c, .8))
    k.over(lab(151, 134, "GREEN VEHICLE", 12.6, c, 116, SERIF, "700"), flat_crown(268, 137, 20, c, "#f8faf9"))
    holes(k, ((62, 14), (241, 14), (62, 135), (241, 135)), "#c9d0cd", None, 3.2)
