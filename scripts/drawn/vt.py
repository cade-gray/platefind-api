"""Vermont's special plates, drawn against the DMV's special plate pages
(dmv.vermont.gov, Dec 2026); references are in reference-images/vermont/.

The usual sheet is dark green with a white frame round the number, "Vermont"
and the maple tree above, a thin line of words below and a decal square; the
three conservation plates have a white rim, an orange sky over the Green
Mountains and a blue band."""

import clubs
import dies
import insignia as ins
import motifs
import ok_parks
from ct_orgs import fire_rescue
from kit import SANS, SERIF, circle, drawn, ellipse, g, line, path, rect, star, text
from lettering import lab
from newengland import INK, WHITE, blob, clip, loon_bust, put, shape, stack

VT = "Vermont"
GREEN, PANEL, PAPER = "#04603a", "#057343", "#eef2ee"
FLARE = "Optima,Candara,'Gill Sans','Trebuchet MS',sans-serif"
WIDE = "'Arial Black','Helvetica Neue',Arial,sans-serif"


def vt(design):
    return drawn(VT, design)


def maple(c="#d9e8de"):
    """A spreading maple in white line, 24 wide and 24 tall, centred."""
    o = path("M-1.2 12L-.8 2H.8L1.4 12Z", c) + path("M0 4L-6 -2M0 3L6 -3M0 1V-8M-2 2L-9 3M2 2L9 2M-1 -2L-5 -8M1 -2L5 -8", "none", stroke=c, sw=.9)
    return o + "".join(circle(x, y, r, c, opacity=.85) for x, y, r in ((-9, 2, 1.8), (-7, -3, 2.2), (-4, -7, 2.4), (0, -10, 2.4), (4, -8, 2.4), (7, -4, 2.3), (9.6, 1, 2), (-4, -2, 1.5), (3.6, -3, 1.5), (-1, -5, 1.6), (6.4, 1.6, 1.4), (-6, 1, 1.3), (-10.6, -1, 1.2), (2, -12, 1.4)))


def slots(k, y0=15, y1=137, xs=(64, 235), c="#f2f4f2"):
    k.over("".join(rect(x - 5, y - 3, 10, 6, c, rx=2.6, stroke="#8a9a90", sw=.5) for x in xs for y in (y0, y1)))


def sheet(k, below, w=154, art="", family=FLARE, size=17, weight="400", decal=True, fill="#eaf2ec"):
    """The green plate: frame, name, tree, bottom line and decal square."""
    k.face = k.lin([(0, "#07683f"), (.5, GREEN), (1, "#035632")])
    k.add(rect(3, 28, 294, 91, PAPER, rx=3), rect(9, 34, 282, 79, k.lin([(0, "#0a7c49"), (1, "#056a3d")]), rx=2), art)
    k.over(g(maple(), 38, 16, .96), lab(150, 24.4, "Vermont", 25, "#f4f7f4", 118, WIDE, "900"))
    k.over(lab(150, 141, below, size, fill, w, family, weight))
    if decal:
        k.over(circle(269, 135, 10, "#f0f3f0"), path("M263 129.6H275V133H270.8V142H267.2V133H263Z", GREEN))
    slots(k)


def nums(k, chars, x0, x1, y=41, h=66, s=7.6, fill="#f3f5f2", ratio=.78):
    k.over(g(dies.fit(chars, x0, x1, y, h, s, "#02432a", ratio), .9, .9, opacity=.6), dies.fit(chars, x0, x1, y, h, s, fill, ratio))


def trk(k, x):
    stack(k, "TRK", x, 40, 108, 11, 3.4, "#f3f5f2", ratio=.88)


def five(k):
    return "1" + k.number(4)


# ------------------------------------------------------------------ conservation

def conservation(design, art, x0, x1, truck=None):
    @vt(design)
    def paint(k):
        k.face = "#e9edec"
        k.add(rect(6, 6, 288, 23, k.lin([(0, "#e8902c"), (1, "#f6d8a4")])), path("M6 25C30 22 50 27 70 22C84 18 96 26 116 25C150 22 180 27 200 25C216 24 224 21 236 19L250 13L262 17C272 22 282 24 294 25V30H6Z", "#0a6a40"), rect(6, 28, 288, 3, "#0a6a40"))
        k.add(rect(9, 36, 282, 79, k.lin([(0, "#0a7c49"), (1, "#056a3d")]), rx=2), clip(k, art(k), "M9 28H291V115H9Z"))
        k.add(rect(6, 120, 288, 25, "#1b57c0"))
        k.over(lab(150, 21, "Green Mountain State", 14.6, "#0b5a36", 142, SERIF, "700"), lab(150, 141, "Vermont", 25, "#f3f5f8", 146, WIDE, "900"))
        slots(k, 16, 134, (64, 237))
        nums(k, "6" + k.number(4), x0, x1, y=42)
        if truck:
            trk(k, truck)
    return paint


def trout(k):
    d = "#1d2f1c"
    o = path("M8 118C14 96 22 78 36 62C46 50 58 42 70 38C76 36 80 38 80 43C80 48 76 53 71 56C66 66 58 76 48 86C38 96 32 106 28 118Z", k.lin([(0, "#2f5a30"), (.5, "#6a7a34"), (.68, "#d8923c"), (.86, "#ecc890"), (1, "#f2efe4")], .1, .1, .8, .8), stroke="#f2f4f2", sw=2.4, join="round")
    o += path("M8 118C14 96 22 78 36 62C46 50 58 42 70 38C58 48 46 58 36 72C26 86 18 100 14 118Z", "#2f5a34", opacity=.85) + path("M62 41C56 48 56 56 62 60C68 58 72 56 75 53M68 52Q74 52 79 46", "none", stroke=d, sw=1.2) + circle(70, 43, 2.4, d) + circle(69.4, 42.4, .8, WHITE)
    o += path("M42 68L58 62L56 70L46 74Z", "#e4642c", stroke=WHITE, sw=.7) + path("M28 98L36 88L38 96L31 106ZM40 90L44 96L38 102Z", "#e4642c", stroke=WHITE, sw=.7)
    return o + "".join(circle(x, y, 1.2, c) for x, y, c in ((40, 62, "#e8dc7a"), (46, 56, "#e8dc7a"), (34, 72, "#e8dc7a"), (28, 82, "#e8dc7a"), (22, 94, "#e8dc7a"), (18, 106, "#e8dc7a"), (38, 74, "#d8402c"), (32, 86, "#d8402c"), (26, 98, "#d8402c"), (24, 110, "#e8dc7a"), (48, 64, "#d8402c"), (52, 54, "#e8dc7a"), (30, 78, "#e8dc7a"), (20, 100, "#d8402c")))


conservation("Conservation plate, Loon design", lambda k: g(loon_bust(), 12, 42, .9), 101, 272)
conservation("Other conservation designs", trout, 102, 272)


conservation("Conservation plate, Deer design", lambda k: put(ok_parks.buck(), (1920, 588, 405, 472), 46, 75, h=82), 106, 281, truck=93)

# ------------------------------------------------------------------ clubs and services


def plate(design, art, below="Green Mountain State", w=152, x0=22, x1=205, chars=five, white=None, truck=None, **kw):
    """`white` is the (x0, x1) of a pale panel inside the frame, `truck` the x of a stacked TRK."""
    @vt(design)
    def paint(k):
        o = rect(white[0], 34, white[1] - white[0], 79, "#eceff0") if white else ""
        sheet(k, below, w, o + (art(k) if callable(art) else art), **kw)
        if truck:
            trk(k, truck)
        if chars:
            nums(k, chars(k) if callable(chars) else chars, x0, x1)
    return paint


def stick(skin, shirt, low, girl=False):
    """A crayon child, arms out; about 34 wide and 48 tall, from its top left."""
    e = "#16241c"
    o = path("M16 16L4 22M20 16L30 8M4 22L1 20M4 22L2 25M30 8L29 5M30 8L33 7", "none", stroke=e, sw=2.2, cap="round") + path("M14 34L11 44M20 34L24 44", "none", stroke=e, sw=2.4) + ellipse(9, 45, 4, 2.4, "#2a3a8a", rotate=-10) + ellipse(26, 45, 4, 2.4, "#2a3a8a", rotate=10)
    o += path("M12 14H22L28 34H8Z" if girl else "M11 14H23L22 27H12Z", shirt, stroke=e, sw=1.6, join="round") + ("" if girl else path("M12 26H22L25 35H18L17 31L15 35H9Z", low, stroke=e, sw=1.4, join="round"))
    o += circle(17, 7, 6.6, skin, stroke=e, sw=1.6) + "".join(line(17 + dx * .7, 1.6, 17 + dx, -2.6, e, 1.3) for dx in (-6, -3, 0, 3, 6))
    return o + circle(14.8, 6, .9, e) + circle(19.4, 6, .9, e) + path("M14 9Q17 12 20 9", "none", stroke="#c8283c", sw=1)


@vt("Building Bright Futures")
def bright(k):
    y = "#c8dc2c"
    sheet(k, "Building Bright Futures", 151, family="'Comic Sans MS','Chalkboard SE',cursive", size=15.6, fill=y)
    k.add(rect(9, 34, 64, 79, "#03683e"), g(stick("#f0c8b0", "#f0dc2c", "#d8282c"), 12, 54, .96), g(stick("#a8683c", "#f0dc2c", "", True), 37, 63, .88))
    k.over("".join(line(271 + 8 * c, 16 + 8 * s, 271 + 12 * c, 16 + 12 * s, y, 1.7) for c, s in ((1, 0), (.71, .71), (0, 1), (-.71, .71), (-1, 0), (-.71, -.71), (0, -1), (.71, -.71))), path("M272 17C274 14 269 12 267 15C265 19 269 22 273 21C278 19 277 12 272 10.6C266 9 262 14 263.6 19", "none", stroke=y, sw=1.6, cap="round"))
    for i, (c, col) in enumerate((("C", "#2f6fd0"), ("B", "#ecd02c"), ("A", "#d8302c"))):
        x, yy, r = ((274, 55, 8), (274, 71, -5), (274, 87, -12))[i]
        k.add(g(rect(-6.6, -6.6, 13, 13, col, stroke=INK, sw=.8) + path("M-6.6 -6.6L-3.6 -9H9L6.4 -6.6ZM6.4 -6.6L9 -9V4L6.4 6.4Z", col, stroke=INK, sw=.7) + lab(0, 4, c, 11, INK, 7.4), x, yy, 1, rotate=r))
    nums(k, "5" + k.number(4), 88, 258)


def antenna(k):
    b = "#4a5cc4"
    return path("M262 40H282L272 51ZM272 40V60C264 60 264 67 272 67C279 67 279 61 271 61C263 62 264 74 272 74C279 74 279 68 271 68C263 69 264 81 272 81C279 81 279 75 271 75C265 76 268 86 272 86V98M264 98H280M266.6 102H277.4M269 106H275", "none", stroke=b, sw=2, join="round")


plate("Amateur Radio Operator", antenna, chars=lambda k: k.number(1).replace("0", "5") + k.number(5)[1:], white=(249, 291), x0=46, x1=214, decal=False)


def ems(k):
    r = "#c8323a"
    return put(motifs.star_of_life("#1f4f94", "#dfe8f0"), (0, 0, 72, 72), 256, 74, w=56) + lab(256, 43, "EMERGENCY", 8, r, 47) + lab(232, 98, "MEDICAL", 7.6, r, 34, rotate=50) + lab(281, 98, "SERVICES", 7.6, r, 36, rotate=-52)


plate("Emergency Medical Services", ems, chars=lambda k: "2" + k.number(4), white=(218, 291), x0=27, x1=198)


def ski(k):
    b, r = "#1f2f8a", "#d8282c"
    o = path("M14 36H53V74C52 84 44 88 38 92C34 94 32 98 30 101L14 90Z", b)
    o += "".join(path(d, "none", stroke=c, sw=4.8) for d, c in (("M61 35V80C58 92 46 94 41 102C39 105 38 108 37 111", r), ("M71 35V84C67 98 54 100 49 107C47 110 46 112 46 113", r)))
    o += "".join(lab(16, y, t, 10.4, WHITE, w, "'Arial Narrow',Arial,sans-serif", "700", anchor="start") for t, y, w in (("NATIONAL", 47, 34), ("SKI", 63, 13), ("PATROL", 78, 25)))
    return o + path("M33 58H38V53H43V58H48V63H43V68H38V63H33Z", WHITE)


plate("National Ski Patrol", ski, white=(9, 74), chars=lambda k: k.number(5).replace("0", "3"), x0=100, x1=272, decal=False)




def iaff_vt():
    y, r = "#d8b45c", "#c8342c"
    arm = "M-12 -10C-13 -20 -17 -27 -22 -31C-10 -36 10 -36 22 -31C17 -27 13 -20 12 -10Z"
    o = "".join(g(path(arm, y, stroke=INK, sw=1.8), 0, 0, 1, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 19, INK) + circle(0, 0, 16, r, stroke=y, sw=1.2) + lab(0, 8, "F", 23, INK, 14, "Rockwell,Georgia,serif", "900")
    return g(o + lab(0, -21, "A", 14, INK, 11, weight="900") + lab(-27, 5, "I", 14, INK, 4.4, weight="900") + lab(27, 5, "F", 14, INK, 9, weight="900") + lab(0, 31, "VT", 13, INK, 17, weight="900"), 51, 73.6, .98)


plate("Professional Firefighters of Vermont", lambda k: iaff_vt(), x0=95, x1=272, chars=lambda k: "2" + k.number(4))
plate("Vermont State Firefighters Association", lambda k: g(fire_rescue(k).replace("#dc3a24", "#b8323c"), -4, 0), white=(218, 291), chars=lambda k: "1" + k.number(4), x0=26, x1=198)
plate("American Legion", lambda k: put(clubs.american_legion(), (-30, -30, 61, 61), 57, 74, w=67), x0=100, x1=269, chars=lambda k: "1" + k.number(4))


def mason(k):
    rays = "".join(path(f"M254 72L{254 + 32 * c:.0f} {72 + 36 * s:.0f}L{254 + 32 * c + 2 * s:.1f} {72 + 36 * s - 2 * c:.1f}Z", "#dcc88c", stroke="#dcc88c", sw=.8) for c, s in ((0, -1), (.8, -.75), (-.8, -.75), (1, 0), (-1, 0), (.85, .8), (-.85, .8), (0, 1)))
    return rect(213, 34, 78, 79, "#f4ecd8") + rays + put(clubs.freemason("#26357c"), (-30, -30, 60, 61), 254, 75, h=58)


plate("Freemasons", mason, x0=27, x1=200, chars=lambda k: k.number(5).replace("0", "8"))
plate("Lions Club International", lambda k: put(clubs.lions("#e8c42c", "#16285c"), (-34, -28, 68, 56), 57, 74, w=71), x0=102, x1=272, chars=lambda k: "1" + k.number(4))
plate("Rotary International", lambda k: put(motifs.gear_wheel(), (-36, -36, 72, 72), 254, 74, w=66), white=(214, 291), x0=28, x1=200, chars=lambda k: "1" + k.number(4))

# ------------------------------------------------------------------ medals and veterans


def hung(name, label=None, w=44, panel=None, plate_="#d8b56a", ink="#4a3414", s=1.12, x=43, **kw):
    """A medal in the number panel over a small gold name bar."""
    def art(k):
        o = rect(9, 34, 76, 79, panel) if panel else ""
        o += g(ins.medal(name, 0, 0, s, **kw), x, 37)
        if label and plate_:
            o += path(f"M{x - 34} 104H{x - 20}C{x - 16} 100 {x + 16} 100 {x + 20} 104H{x + 34}V113H{x - 34}Z", plate_) + lab(x, 111.6, label, 8, ink, w, SANS, "700")
        elif label:
            o += lab(x, 110.6, label, 11, "#f3f5f2", w, SANS, "700")
        return o
    return art


VET = dict(below="United States Veteran", w=146, size=18)
plate("Air Medal", hung("air", "AIR MEDAL", 38), truck=93, x0=108, x1=281, chars=lambda k: k.number(5).replace("0", "4"), **VET)
plate("Bronze Star", hung("bronze_star", "BRONZE STAR", 50), truck=93, x0=108, x1=281, chars=lambda k: k.number(5).replace("0", "6"), **VET)
plate("Gold Star Family", star(56, 77, 41, "#f4b83c", .38) + "".join(path(f"M56 77L{56 + 41 * c:.1f} {77 + 41 * s:.1f}L{56 + 15.6 * c2:.1f} {77 + 15.6 * s2:.1f}Z", "#d8901c", opacity=.7) for c, s, c2, s2 in ((0, -1, .588, -.809), (.951, -.309, .951, .309), (.588, .809, 0, 1), (-.588, .809, -.951, .309), (-.951, -.309, -.588, -.809))),
      "GOLD STAR FAMILY", 152, x0=108, x1=279, chars=lambda k: k.number(5).replace("0", "2"), decal=False, size=16)


def kin_pin(k):
    y, d = "#c8a02c", "#3a2c0c"
    o = "".join(g(blob(((-14, -34), (0, -37), (14, -34), (18, -22), (0, -14), (-18, -22)), y, stroke=d, sw=1.4) + path("M-10 -30Q0 -24 10 -30M-12 -25Q0 -18 12 -25", "none", stroke=d, sw=1), 0, 0, 1, rotate=a) for a in (45, 135, 225, 315))
    o += "".join(g(ellipse(0, -25, 11, 7, y) + path("M-9 -27Q0 -33 9 -27M-7 -23Q0 -28 7 -23", "none", stroke=d, sw=1), 0, 0, 1, rotate=a) for a in (0, 90, 180, 270))
    return g(o + circle(0, 0, 22, d) + circle(0, 0, 20, y) + circle(0, 0, 16.6, "#6a5214") + star(0, 1, 15, "#ecd06a", stroke=d, sw=.8), 54, 74, .98)


plate("Next of Kin", kin_pin, "Next of Kin Family", 136, x0=100, x1=272, chars=lambda k: "2" + k.number(4), decal=False, size=18)


def eagle_card(k):
    b = "#8a6a2c"
    return rect(127, 38, 42, 72, "#f1f1ee", rx=2) + g(path("M-12 -12C-6 -10 0 -6 4 -2L10 -4C14 -5 17 -2 17 1L13 2C10 6 6 8 2 10L-4 15L-9 13L-4 8C-10 4 -14 -4 -12 -12Z", b, stroke="#4a3410", sw=.8) + path("M-6 16L8 14L12 18L-2 20Z", "#c8323a"), 146, 72, .92) + ins.arc_text("PEARL HARBOR SURVIVOR", 17, 0, 4, "#4a5a9a", cx=148, cy=73, family=SANS, span=170) + ins.arc_text("DECEMBER 7, 1941", 17, 180, 4, "#4a5a9a", cx=148, cy=73, family=SANS, span=110, inside=True)


@vt("Pearl Harbor Survivor")
def pearl(k):
    sheet(k, "Pearl Harbor Survivor", 156, eagle_card(k), size=16.6, decal=False)
    nums(k, "PHS", 20, 118, ratio=.8)
    nums(k, "1" + k.number(1), 194, 262)


@vt("P.O.W.")
def pow_(k):
    sheet(k, "Ex-Prisoner of War", 154, rect(129, 38, 44, 72, "#f1f1ee", rx=2) + rect(134, 38, 34, 24, INK) + rect(137, 38, 2, 24, WHITE) + rect(163, 38, 2, 24, WHITE) + path("M136 62L144 68H158L166 62Z", INK) + circle(151, 88, 17.6, "#a88a4c", stroke="#5a4418", sw=1.2) + circle(151, 88, 14.6, "none", stroke="#5a4418", sw=.7) + path("M143 96C144 86 146 80 151 78C156 80 158 86 159 96M147 84L141 80M155 84L161 80M151 78V97", "none", stroke="#5a4418", sw=1.5), size=18, decal=False)
    nums(k, "POW", 19, 118, ratio=.84)
    nums(k, k.number(3).replace("0", "1"), 180, 281)


@vt("Purple Heart")
def purple(k):
    sheet(k, "Combat Wounded Veteran", 156, rect(106, 38, 44, 72, "#f1f1ee", rx=2) + g(ins.medal("purple_heart", 0, 0, 1.0), 128, 41), size=17, decal=False)
    trk(k, 24)
    nums(k, "PH", 39, 92, h=46, s=6.6)
    nums(k, k.number(3), 166, 270)


plate("U.S. Veteran", lambda k: g(ins.wave(0, 0, 62, 42, .1, .3, 1.1, red="#c8323c", blue="#2a3f8c"), 15, 50, 1, rotate=4), white=(9, 84), x0=106, x1=278, chars=lambda k: "V" + k.number(4), **VET)


def guard(k):
    o = rect(214, 34, 77, 79, "#f3e6cc") + shape(VT, 243, 74, 34, "none", stroke=INK, sw=2.2)
    o += "".join(text(220, 48 + i * 8, c, 6.4, INK, "700") for i, c in enumerate("NATIONAL")) + lab(245, 110, "GUARD", 7, INK, 28) + lab(243, 66, "AIR", 6, INK, 10) + "".join(text(238, 72 + i * 6, c, 6, INK, "700") for i, c in enumerate("RMY"))
    y, gr, b = "#ecc02c", "#1f7a4c", "#5a2c1c"
    m = path("M-4 34H1L2 48L4 52H-6L-5 48ZM5 34H10L10 48L14 52H4L5 48Z", y, stroke=INK, sw=.6) + path("M-6 16H11L12 36H3L2 26L1 36H-7Z", b, stroke=INK, sw=.7) + path("M-7 -4C-2 -8 7 -8 12 -4L16 8L10 12V18H-5V12L-11 8Z", gr, stroke=INK, sw=.7) + path("M-4 -4L10 16M12 -2L-4 16", "none", stroke=y, sw=2.6)
    m += path("M-12 6L16 6L16 11L-12 11Z", "#f3e4d4", stroke=INK, sw=.6) + circle(3, -12, 5.4, "#f0c8a4", stroke=INK, sw=.6) + path("M-4 -14C-4 -21 10 -21 10 -14L7 -15L-1 -15Z", y, stroke=INK, sw=.6) + path("M6 -2L10 50", "none", stroke="#8a4a24", sw=2)
    return o + g(m, 270, 58, 1.0)


plate("Vermont National Guard", guard, x0=30, x1=198, chars=lambda k: k.number(5).replace("0", "7"))
plate("Veterans of Foreign Wars", lambda k: lab(254, 48, "VFW", 14, "#22357c", 40, SANS, "900") + put(clubs.vfw(), (-30, -30, 60, 60), 254, 79, w=50), white=(217, 291), x0=28, x1=200, chars=lambda k: "1" + k.number(4))
plate("Vietnam Veterans of America", lambda k: circle(251, 74, 34, "#eef0ee") + put(clubs.vva(ink="#eef0ee", paper="#16244e"), (-30, -30, 60, 60), 251, 74, w=66), x0=30, x1=198, chars=lambda k: k.number(5).replace("0", "9"))
plate("Afghanistan Veteran", hung("campaign", "AFGHANISTAN", 58, ribbon_name="afghanistan"), truck=94, x0=108, x1=281, chars=lambda k: "4" + k.number(4), decal=False, **VET)
plate("Gulf War Veteran", hung("campaign", "GULF WAR", 50, ribbon_name="southwest_asia"), truck=93, x0=107, x1=280, chars=lambda k: "4" + k.number(4), decal=False, **VET)
plate("Iraq War Veteran", hung("campaign", "IRAQ", 32, ribbon_name="iraq"), x0=100, x1=273, chars=lambda k: "4" + k.number(4), **VET)
plate("Korean War Veteran", hung("campaign", "KOREA", 48, panel="#04884e", plate_=None, x=48, ribbon_name="korea"), x0=101, x1=273, chars=lambda k: "4" + k.number(4), **VET)
plate("Vietnam War Veteran", hung("campaign", "VIETNAM", 42, ribbon_name="vietnam"), truck=94, x0=107, x1=280, chars=lambda k: "4" + k.number(4), decal=False, **VET)
plate("World War II Veteran", hung("campaign", "WORLD WAR II", 66, panel="#04884e", plate_=None, x=48, ribbon_name="ww2"), x0=100, x1=272, chars=lambda k: "4" + k.number(4), **VET)
