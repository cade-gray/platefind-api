"""New York's cause, club and organization plates."""

import badges
import clubs
import motifs
import shapes as sh
import varsity
from clubs import both, pol, ring
from insignia import arc_text
from kit import CONDENSED, OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from ny import BLACKLETTER, CX, HEAD, INK, NAVY, RED, WHITE, WIDE, at, frame, num, ny, oval, plate, rib, shape, tag

TYPE = "'American Typewriter','ITC American Typewriter',Rockwell,'Courier New',serif"
GILL = "'Gill Sans','Trebuchet MS',Verdana,sans-serif"
HEART = "M0 10C-4 6 -11 1 -11 -5C-11 -10 -4 -12 0 -6C4 -12 11 -10 11 -5C11 1 4 6 0 10Z"


def heart(x, y, s, c=RED, **kw):
    return g(path(HEART, c, **kw), x, y, s)


def loveny(k, body, w, y=132, x0=76, size=17, fill=INK, glow=WHITE):
    """The one-line I [heart] NY tag, ending in `body`."""
    def run(c, **kw):
        return lab(x0 + 3, y, "I", size, c, 6, TYPE, "700", **kw) + lab(x0 + 22 + w / 2, y, body, size, c, w, TYPE, "700", **kw)
    k.over(run(glow, stroke=glow, sw=3, opacity=.8) + heart(x0 + 14, y - 5.6, .72, WHITE, stroke=WHITE, sw=3) + run(fill) + heart(x0 + 14, y - 5.6, .72))


@ny("I Love NY")
def i_love_ny(k):
    frame(k)
    k.add(at(lab(-28, -6, "I", 44, INK, 19, TYPE, "700") + heart(12, -20, 1.94) + lab(-19, 33, "N", 44, INK, 42, TYPE, "700") + lab(21, 33, "Y", 44, INK, 40, TYPE, "700"), 57, 80))
    num(k, k.number(3) + "LUV")


# ------------------------------------------------------------------ causes

def cow(c=INK, w=WHITE):
    """A Holstein standing side on, facing left, 44 wide."""
    d = "M2 6L-1 2L4 3L7 1L9 4C14 4 34 4 40 5C43 6 43 12 42 18L43 34H40L39 24L36 20C28 23 20 23 15 21L15 34H12L10 20C8 18 7 15 6 12L1 14C-1 12 0 8 2 6Z"
    return path(d, w, stroke=c, sw=1.1, join="round") + path("M9 4H18C18 10 14 14 10 12ZM24 4.4H35C36 12 28 16 25 11ZM39 6C42 8 42 14 40 17C37 14 37 8 39 6ZM18 21C18 17 24 16 26 21ZM2 6L6 4L5 10L2 9Z", c) + path("M42 7C45 10 44 18 45 22", "none", stroke=c, sw=1) + path("M27 21L29 25L32 21Z", "#e8a0a0")


def _agr(k):
    out = path("M-38 6C-38 -40 38 -40 38 6Z", "#f8d24a") + path("M-34 6C-34 -34 34 -34 34 6Z", "#fbe48a") + arc_text("KEEP NY GROWING", 34, -34, 6.6, INK, span=106, family=SANS, cy=4)
    barn = path("M4 6V-14C6 -28 34 -28 36 -14V6Z", "#d8482c", stroke="#7a1a10", sw=1) + path("M4 -14C6 -28 34 -28 36 -14", "none", stroke="#8a2a1a", sw=2.4) + rect(16, -20, 7, 6, "#5a1a10") + path("M12 6V-6H28V6Z", "#8a2a1a")
    trees = "".join(path(f"M{x} {-20 + d}L{x + 6} {-8 + d}H{x + 3}L{x + 8} {4 + d}H{x - 8}L{x - 3} {-8 + d}H{x - 6}Z", "#2f7a3a", stroke="#1c4a24", sw=.6) for x, d in ((-14, 4), (-4, 0)))
    horn = path("M-40 26C-42 14 -34 6 -24 8C-14 10 -10 18 -14 26C-20 32 -36 32 -40 26Z", "#a8702c", stroke="#5a3410", sw=1) + "".join(circle(x, y, r, c, stroke="#5a2a10", sw=.5) for x, y, r, c in ((-22, 22, 5, "#e8782a"), (-13, 24, 4.6, "#d8302a"), (-17, 14, 4, "#f0b02c"), (-9, 17, 3.4, "#7a3a8a"), (-28, 27, 4, "#8ab03a"), (-7, 26, 3.6, "#e8a03a"), (-26, 15, 3.6, "#c8402a")))
    return out + trees + barn + path("M-34 30C-16 24 20 24 40 30L36 34H-30Z", "#7ab83a") + horn + g(cow(), -4, -2, .98)


@ny("Agriculture in the Classroom")
def agriculture(k):
    frame(k)
    k.add(at(_agr(k), 57, 82, 1.02))
    num(k, k.number(3) + "AGR")
    k.over(lab(79, 131.6, "I", 14, INK, 5, TYPE, "700"), heart(88, 127, .62), lab(161, 131.6, "NY AGRICULTURE", 14, INK, 133, TYPE, "700"))


USA = ("M-36 -20C-26 -17 -12 -15 2 -15L8 -12L14 -10L17 -6L20 -9L24 -11L30 -17L33 -20L36 -15L33 -11L30 -7L29 -3L30 1L26 6L23 10L25 16L27 22L24 22L20 15L14 14L9 14L6 17L4 16L-1 15L-6 20L-6 24L-10 21L-13 16L-17 17L-21 12L-28 11L-33 7L-37 1L-39 -6L-37 -12Z")


@ny("America's 250th Anniversary")
def america250(k):
    frame(k)
    f = k.lin([(0, "#3a5fa8"), (.36, "#2a4488"), (.42, "#e8d9de"), (.5, "#c8202c"), (.6, "#f0c9c9"), (.72, "#d8303a"), (1, "#a81820")])
    stars_ = "".join(star(x, y, r, WHITE if y > -13 else "#2a5ab0") for x, y, r in ((-30, -12, 1.8), (-23, -9, 2), (-15, -11, 1.8), (-7, -8, 2), (1, -11, 1.8), (8, -7, 2), (14, -5, 1.6), (4, -20, 1.8), (11, -18, 2), (18, -21, 1.8), (22, -16, 2.2), (25, -25, 1.8), (17, -28, 1.6), (31, -29, 2.2), (9, -25, 1.4), (-18, -19, 1.6)))
    k.add(at(path(USA, f) + path("M-37 -2C-20 -5 0 1 30 -2M-32 6C-14 2 8 9 25 5M-14 13C0 10 12 13 22 12", "none", stroke=WHITE, sw=.9, opacity=.7) + stars_, 57, 78))
    num(k, k.number(3) + "ANV")
    k.over(lab(137, 130, "United States of America", 9.6, INK, 114, OLDSERIF, "700"), lab(208, 130, "250", 9.6, "#c8202c", 18, OLDSERIF, "900"))


def _aoh(k):
    gr, dk = "#1f7a3a", "#14351c"
    flags = g(path("M-33 -36C-24 -30 -16 -26 -6 -20L-4 20C-16 24 -28 20 -33 12C-36 0 -30 -20 -33 -36Z", WHITE, stroke="#7a8290", sw=.8) + "".join(path(f"M{-33 + i * 5} {4 + (i % 2)}L{-28 + i * 5} {-26 + i * 3}", "none", stroke=RED, sw=2.2) for i in range(1, 6)) + path("M-33 -36C-26 -31 -20 -28 -13 -24L-14 -2C-22 -4 -28 -8 -33 -14C-32 -22 -32 -30 -33 -36Z", "#1f3f8a") + "".join(star(x, y, 1.5, WHITE) for x, y in ((-29, -27), (-23, -23), (-18, -19), (-28, -19), (-22, -14), (-17, -10))))
    flags += path("M33 -36C24 -30 16 -26 6 -20L4 20C16 24 28 20 33 12C36 0 30 -20 33 -36Z", WHITE, stroke="#7a8290", sw=.8) + path("M33 -36C28 -33 24 -30 19 -27L16 20C6 21 5 20 4 20L6 -20C16 -26 24 -30 33 -36Z", gr) + path("M34 2C36 8 34 12 33 12C28 20 20 23 13 23L16 -2C22 6 30 6 34 2Z", "#f08a2c")
    sham = "".join(circle(x, y, 5, "#3fae4a", stroke=dk, sw=.8) for x, y in ((0, -32), (-6, -26), (6, -26)))
    sh_ = path("M-19 -20H19V4C19 20 8 26 0 30C-8 26 -19 20 -19 4Z", "#e8d9a0", stroke=dk, sw=1.4) + path("M-19 -20H19V-6H-19Z", "#f4f0dc", stroke=dk, sw=.8) + lab(0, -9.6, "AOH", 9.6, dk, 25, OLDSERIF, "700") + path("M-6 16C-10 4 -4 0 6 -2C8 6 4 12 -2 16ZM-6 16L-7 0M-3 14L-2 1M1 12L2 -1", "none", stroke="#a8741c", sw=1.8)
    return flags + sham + sh_ + path("M-13 22L-4 32M13 22L4 32", "none", stroke=dk, sw=5) + path("M-13 22L-4 32M13 22L4 32", "none", stroke="#e8b48a", sw=3.4) + rect(-3, 30, 6, 10, WHITE, stroke=RED, sw=.8) + path("M-3 34H3M-3 37H3", "none", stroke=RED, sw=1)


plate("Ancient Order of Hibernians", None, _aoh, "Ancient Order of Hibernians", 149, 15.4, "#1f8a3a", BLACKLETTER, "400", where=(CX, 82, 1), y=132)


PUZZLE = badges.puzzle_ribbon([(17, 36), (6, 14), (-7, -8), (-9, -22), (0, -32), (9, -22), (7, -8), (-6, 14), (-17, 36)], 11, edge=INK)
plate("Autism Society of America", "ASA", g(PUZZLE, 1, 8, .8) + arc_text("Autism Society of America", 33, 0, 10.4, INK, span=214, family=SANS, weight="700", cy=6), "www.autism-society.org", 146, 15.4, "#e0202c", CONDENSED, "700", where=(CX, 81, 1), y=132)


def _ama():
    r, b = "#d8202c", "#1f3f94"
    ltr = "".join(lab(x, 6, c, 34, col, w, WIDE, "900", style="italic", stroke=s, sw=1) for c, x, w, col, s in (("A", -26, 30, b, b), ("A", 27, 30, b, b), ("M", 0, 36, r, WHITE)))
    return lab(0, 13.6, "AMERICAN MOTORCYCLIST ASSOCIATION", 5, r, 78, SANS, "700") + ltr


@ny("American Motorcyclist Association")
def ama(k):
    frame(k)
    k.add(at(_ama(), 57, 84))
    num(k, k.number(3) + "BYK")
    for t, x, w, c in (("AMERICAN", 97, 38, "#d8303c"), ("MOTORCYCLIST", 147, 58, "#1f3f94"), ("ASSOCIATION", 202, 47, "#d8303c")):
        k.over(lab(x, 130, t, 8, c, w, SANS, "400"))


def _knightcop():
    b = "#2a2f8a"
    s = path("M-15 -14C-8 -14 -4 -17 0 -20C4 -17 8 -14 15 -14C16 0 14 12 0 20C-14 12 -16 0 -15 -14Z", WHITE, stroke=b, sw=1.6)
    kn = path("M-6 8C-10 2 -8 -8 -2 -12C4 -14 9 -10 9 -4L7 0C10 4 9 9 5 12H-3Z", "#5aa0d8", stroke=b, sw=1) + path("M1 -7H9L8 -3H2ZM-8 -10C-12 -8 -12 0 -9 6", WHITE, stroke=b, sw=1) + circle(-4, 9, 3.6, WHITE, stroke=b, sw=1.4) + circle(6, 11, 2.8, WHITE, stroke=b, sw=1.2)
    return g(s, 0, -1) + g(kn, 0, -2, .9)


plate("Blue Knights", None, ring("Blue Knights.", "LAW ENFORCEMENT MOTORCYCLE CLUB, INC.", 40, 25, WHITE, WHITE, "#2a2f8a", "#2a2f8a", sw=2, size=6.6, spans=(88, 236), body=_knightcop()) + arc_text("INTERNATIONAL", 21, 180, 4.6, "#2a2f8a", span=112, family=SANS, inside=True), "Blue Knights", 104, 20, "#2a2f8a", BLACKLETTER, "700", where=(CX, 83, .97), y=133)


def _bmw():
    out = "".join(lab(-38 + w / 2, y, t, 9, c, w, SANS, wt) for t, y, c, w, wt in (("BMW Car Club", -28, INK, 55, "700"), ("of America", -17.6, INK, 42, "700"), ("New York Chapter", -7.2, "#7a7e88", 66, "400")))
    crown = "".join(g(path("M-2 -13L0 -24L2 -13Z", INK), -20, 20, 1, rotate=a) for a in (-75, -50, -25, 0, 25, 50, 75))
    face = path("M-33 22C-33 10 -28 6 -20 6C-12 6 -7 10 -7 22C-8 30 -13 35 -20 37C-27 35 -32 30 -33 22Z", INK) + path("M-27 20C-24 18 -22 19 -21 21M-13 20C-16 18 -18 19 -19 21M-20 20V28M-24 31C-21 33 -19 33 -16 31M-30 14C-24 10 -16 10 -10 14", "none", stroke=WHITE, sw=1.3)
    sky = path("M-4 36V24H0V30H3V20H8V28H10V24H13V32H16V16H18L19 12L20 16H22V28H25V22H30V30H33V36Z", "#1f5a94") + path("M-4 36V33H36V36Z", "#0f8ac8")
    return out + crown + face + sky


plate("BMW Car Club of America", None, _bmw, "BMW Car Club of America", 139, 12, "#1c6ab8", WIDE, "900", "italic", where=(59, 82, 1))
M = "#a81f34"
plate("Cayuga Nation", None, path("M-13 -38C-10 -34 10 -34 13 -38C18 -38 22 -34 24 -30C20 -26 24 -22 28 -20C32 0 20 22 0 38C-20 22 -32 0 -28 -20C-24 -22 -20 -26 -24 -30C-22 -34 -18 -38 -13 -38Z", WHITE, stroke=M, sw=1.4) + lab(0, -25, "CAYUGA", 6, M, 22, SANS, "700") + lab(0, 26, "NATION", 6, M, 20, SANS, "700") +
      path("M-3 -16C1 -19 6 -17 7 -12L10 -10L6 -9C6 -5 4 -2 0 -1L5 4L9 16H-9L-7 4C-9 -2 -8 -12 -3 -16ZM-2 -11C0 -12 2 -11 3 -9M-9 2C-14 6 -14 14 -12 17M9 4C14 8 14 14 12 17M-4 5H5M-5 9H6M-7 13H8", WHITE, stroke=M, sw=1.1), "CAYUGA NATION", 108, 14.6, M, WIDE, where=(59, 83, 1), y=132)


@ny("Cure Childhood Cancer")
def childhood_cancer(k):
    frame(k)
    a, dk = "#c08a3e", "#7a5420"
    k.add(g(path("M-8 38C-16 30 -12 10 2 -8C8 -18 8 -28 2 -30C-6 -30 -8 -22 -4 -12C2 4 18 18 40 22L36 28L40 38C20 34 -4 14 -12 -6C-18 -22 -14 -40 2 -41C16 -40 18 -24 10 -8C2 6 0 22 4 42Z", a, stroke=dk, sw=.8), 34, 80, .92))
    for i, (t, w) in enumerate((("CURE", 23), ("CHILDHOOD", 47), ("CANCER", 34))):
        k.add(lab(50 + w / 2, 65 + i * 11, t, 11.4, NAVY, w, CONDENSED, "700"))
    num(k, k.number(3) + "CCK")
    tag(k, "CURE CHILDHOOD CANCER", 151, 16.6, "#c08a3e", CONDENSED, "700", y=133)


def _kidstar():
    fig = lambda x, y, s, c, r=0: g(circle(0, -9, 3, c) + path("M-3 -5H3V5L1.6 12H-1.6L-3 5Z", c), x, y, s, rotate=r)
    r2 = g(path("M7 14L-5 -6C-9 -12 -4 -16 0 -16", "none", stroke="#f0b02c", sw=5) + path("M-7 14L5 -6C9 -12 4 -16 0 -16", "none", stroke="#3a6ab8", sw=5), 13, 0, .95)
    return fig(-17, 6, .95, "#d8302c") + fig(-9, -2, 1.05, NAVY) + fig(-1, -8, .95, "#d8302c") + fig(1, 10, .8, "#d8302c") + r2


plate("Down Syndrome Awareness", None, ring("DOWN SYNDROME", "AWARENESS", 39, 27, NAVY, WHITE, WHITE, "#d8302c", sw=1.8, size=9.4, spans=(176, 126), family=SANS, weight="700", body=_kidstar()), "DOWN RIGHT PERFECT", 150, 15, "#d8202c", SANS, "400", where=(CX, 83, 1), y=132)


def _nasturtium():
    o, y, r = "#e8781c", "#f4b41c", "#a83a14"
    out = path("M10 6C20 16 30 28 34 40M8 8C18 14 34 16 42 12", "none", stroke="#e8c02c", sw=3, cap="round") + path("M9 4C20 6 34 8 42 12C30 16 16 14 6 10Z", y, stroke=r, sw=.6)
    pet = (("M4 6C-10 0 -14 -18 -6 -30C4 -36 16 -30 18 -20C18 -10 12 0 4 6Z", o), ("M4 4C-10 -8 -26 -10 -32 0C-34 12 -24 20 -14 18C-6 14 0 10 4 4Z", y), ("M4 6C-6 10 -14 22 -10 32C-2 36 8 30 10 20C10 14 8 8 4 6Z", o), ("M6 4C14 -8 24 -14 30 -8C32 0 24 8 14 10Z", y))
    out += "".join(path(d, c, stroke=r, sw=.9) for d, c in pet)
    return out + path("M4 4C0 -6 0 -16 4 -26M4 4C-4 -4 -14 -4 -24 2M4 6C0 14 -2 22 -3 28M4 2C2 -6 -2 -14 -5 -20M2 3C-6 2 -16 6 -22 12M8 -2C10 -10 12 -14 12 -22", "none", stroke=r, sw=1.1) + circle(4, 4, 3.4, "#7a1a10")


plate("Drive for the Cure", "DRV", g(_nasturtium(), -6, -8, .92) + lab(-3, 25, "Conquer", 9.6, INK, 34, OLDSERIF, "400", style="italic", stroke=WHITE, sw=0) + lab(-3, 34, "Cancer", 9.6, INK, 28, OLDSERIF, "400", style="italic"), "DRIVE FOR THE CURE", 150, 14.4, "#a8303a", OLDSERIF, "400", where=(57, 80, 1), y=132)


def _diab():
    b, r = "#1f3f94", "#d8203c"
    out = rect(-36, -38, 72, 76, WHITE, stroke=INK, sw=.9) + lab(0, -28, "DRIVE OUT", 8, r, 48, SANS, "900") + lab(0, 36, "DIABETES", 8, r, 46, SANS, "900") + lab(-28, 4, "RESEARCH", 8, b, 50, SANS, "900", rotate=-90) + lab(28, -4, "EDUCATION", 8, b, 52, SANS, "900", rotate=90) + "".join(rect(x, y, 3.4, 3.4, "#1fa0d8") for x in (-32, 28.6) for y in (-35, 31))
    for x, y, c in ((-22, -24, "#8ac43a"), (1, -24, "#f4e02c"), (-22, 1, "#2a9ad8"), (1, 1, "#e8303c")):
        out += rect(x, y, 21, 23, c, stroke=INK, sw=1.2) + rect(x + 1.4, y + 1.4, 18.2, 20.2, "none", stroke=WHITE, sw=.8)
    hand = path("M-6 7C-8 2 -7 -2 -8 -6L-6 -6L-5 -1L-4 -8L-2 -8L-1.4 -1L0 -9L2 -9L2 -1L4 -7L6 -6L5 1L8 -2L9 0L5 7Z", INK) + oval(-.4, 3, 3.4, 2, WHITE) + circle(-.4, 3, 1.2, INK)
    foot = path("M-3 8C-7 6 -6 1 -3 -1C-3 -5 2 -7 4 -4C6 -1 2 2 2 5C2 8 -1 9 -3 8Z", INK) + "".join(circle(x, y, 1.1, INK) for x, y in ((-1, -7), (2, -8), (5, -7.4), (7, -5.4)))
    micro = path("M-6 8H7V6H2C6 3 6 -2 2 -4L4 -8L1 -9L-4 1L-1 2L1 -1C3 1 2 5 -2 6H-6Z", INK)
    return out + g(hand, -11.5, -12.4, .92) + g(foot, 11, -12) + g(micro, -11.5, 12.6) + heart(11.5, 13, .74, WHITE, stroke=INK, sw=1.4)


plate("Drive Out Diabetes", "DBT", _diab, "DRIVE OUT DIABETES", 143, 12.6, "#d8203c", WIDE, where=(CX, 83, 1), y=132)
DU = "#3f6a1c"
plate("Ducks Unlimited", None, g(motifs.duck_line(DU), -20, -30, .54) + lab(0, 14, "DUCKS", 15.6, DU, 48, OLDSERIF, "400") + lab(0, 28, "UNLIMITED", 15.6, DU, 79, OLDSERIF, "400"), "Wetlands Conservation", 149, 17, DU, OLDSERIF, "400", where=(CX, 80, 1), y=132)


def _surv():
    p = "#4a3a94"
    return "".join(g(path(d, c), 15, -10, .5) for d, c in (("M17 40L-6 -8C-14 -24 -8 -34 2 -36L6 -28C-2 -26 -2 -18 4 -8L26 34Z", "#5aa0c8"), ("M-17 40L8 -8C16 -24 10 -34 0 -36L-4 -28C4 -26 4 -18 -2 -8L-26 34Z", p)))


@ny("End Domestic Violence")
def domestic(k):
    frame(k, k.lin([(0, "#c3a8c4"), (.5, "#dcc4cc"), (1, "#f0d8c0")]))
    k.add(shape(54, 73, 68, k.lin([(0, "#f4b83a"), (1, "#f8d68a")]), stroke="#e8a02c", sw=1), g(_surv(), 54, 77, 1.0))
    for i, (t, w) in enumerate((("END", 14), ("DOMESTIC", 33), ("VIOLENCE", 33))):
        k.add(lab(32 + w / 2, 104 + i * 7, t, 6.6, "#3a3a7a", w, SANS, "400"))
    num(k, k.number(3) + "SVR")
    tag(k, "New York State Supports Survivors", 150, 9.6, "#3a2f8a", GILL, "400", y=130)


@ny("Erie Canal Bicentennial")
def erie_canal(k):
    frame(k)
    r = "#8a1c1c"
    d = "M-20 -26C-14 -27 -8 -30 0 -36C8 -30 14 -27 20 -26C26 -26 28 -22 28 -18V18C26 26 12 30 0 36C-12 30 -26 26 -28 18V-18C-28 -22 -26 -26 -20 -26Z"
    scene = rect(-39, -10, 78, 19, "#a9d4ee", stroke=INK, sw=1.6) + path("M-38.4 -2C-20 -6 10 -6 38.4 -2V3H-38.4Z", "#4a8a4a") + rect(-38.4, 2, 76.8, 6.4, "#3a7ab8") + path("M-32 4L-34 -3H8L11 4Z", "#f4e8c8", stroke=INK, sw=.7) + "".join(rect(-30 + i * 5, -1.4, 3, 2.8, "#5a3a1a") for i in range(7)) + line(11, 0, 24, -1, INK, .6) + g(sh.horse_walking(INK), 22, -6, .13)
    k.add(at(path(d, r, stroke=INK, sw=2.6) + g(path(d, "none", stroke="#e8c88a", sw=1), 0, 0, .92) + lab(0, -23, "The", 8, "#f4e4b8", 13, BLACKLETTER, "400") + lab(0, -13, "ERIE CANAL", 8.6, WHITE, 41, OLDSERIF, "700") + scene + lab(0, 19.4, "1825-2025", 9.4, "#f4c84a", 43, OLDSERIF, "700") + path("M-6 26C-2 23 2 29 6 26", "none", stroke="#e8c88a", sw=1), CX, 82, 1))
    num(k, k.number(3) + "ECB")
    k.over(lab(97, 131, "200", 13.6, "#a81f2c", 26, OLDSERIF, "400"), lab(118, 131, "TH", 10, "#a81f2c", 15, OLDSERIF, "400"), lab(177, 131, "ANNIVERSARY", 13.6, "#a81f2c", 97, OLDSERIF, "400"))


def _kids(k):
    sk = lambda x, c, r: circle(x, -14, 8, c, stroke=INK, sw=1.1) + path(f"M{x - 9} -5H{x + 9}L{x + 7} 11H{x - 7}Z", "#e0302c", stroke=INK, sw=1) + path(f"M{x - 7} 11H{x + 7}V20H{x + 1}V14H{x - 1}V20H{x - 7}Z", "#2a5ab0", stroke=INK, sw=1) + path(f"M{x - 4} 20V32H{x - 8}M{x + 4} 20V32H{x + 8}M{x - 8} -3L{x - 16} 8M{x + 8} -3L{x + 16} 8", "none", stroke=INK, sw=1.3) + path(f"M{x - 3} -11C{x - 1} -9 {x + 1} -9 {x + 3} -11", "none", stroke=INK, sw=.9) + circle(x - 3, -16, .9, INK) + circle(x + 3, -16, .9, INK) + heart(x, 3, .42, "none", stroke="#f4e04a", sw=2)
    out = sk(-18, "#a87a5a", 0) + sk(18, "#f0c4b4", 1)
    out += path("M-25 -18C-24 -26 -12 -26 -11 -18M-24 -21L-25 -25M-20 -23V-27M-16 -23L-15 -27", "none", stroke=INK, sw=1.1) + path("M9 -13C6 -16 10 -18 8 -20C10 -24 14 -24 18 -25C22 -24 26 -24 28 -20C26 -18 30 -16 27 -12M11 -20C14 -18 14 -22 18 -21C22 -22 22 -18 25 -20", "none", stroke="#d8402c", sw=1.6)
    grass = "".join(path(f"M{x} 34L{x + 1.6} 30L{x + 3} 34L{x + 5} 29L{x + 6} 34", "none", stroke="#5aa83a", sw=1.1) for x in (-38, -4, 30))
    return out + grass + arc_text("KEEP KIDS DRUG FREE", 46, 0, 8, INK, span=112, family="'Comic Sans MS','Chalkboard SE','Marker Felt',cursive", weight="700", cy=14)


plate("Keep Kids Drug Free", "DFK", _kids, where=(CX, 83, .98))
plate("Kiwanis International", None, clubs.kiwanis("#1f3f7a", "#8a7a4a"), "Kiwanis", 90, 19, "#1f3f7a", "Verdana,'DejaVu Sans',Geneva,sans-serif", "700", where=(CX, 83, 1.32), y=133)
plate("Knights of Columbus", None, clubs.knights_of_columbus("#f0b02c", "#1f4a94", "#d8302c"), where=(CX, 82, 1.3))


def _survey(k):
    b = "#1f3f94"
    return clubs.ring("NEW YORK STATE ASSOCIATION OF", "PROFESSIONAL LAND SURVEYORS", 40, 31, WHITE, "#f4e23a", b, b, size=5.6, sw=1, spans=(170, 176), body=path("M-31 0H31M0 -31V31", "none", stroke=b, sw=1) + "".join(path(f"M{x} -2V2M-2 {x}H2", "none", stroke=b, sw=.8) for x in (-24, -18, 18, 24)) + shape(0, -2, 46, "#1f3fa4") + lab(-13, 17, "Founded 1965", 3.6, b, 17, OLDSERIF, "700", style="italic"))


plate("Land Surveyors", None, _survey, where=(CX, 83, 1))
plate("Life... Pass It On", None, g(clubs.donate_life("#7ab4dc", "#8ac43a", INK, 46), 0, -4, 1.42) + rect(-32.6, 26, 65.2, 11, INK) + lab(0, 35, "PASS IT ON", 8.6, "#8ac43a", 52, SANS, "700"), "BE AN ORGAN & TISSUE DONOR", 150, 14.4, INK, CONDENSED, "700", where=(CX, 82, .98))
plate("Lions Club", None, clubs.lions("#e8b82c", "#1f3f7a"), "We Serve", 106, 18, "#2a3f94", SANS, "900", "italic", where=(CX, 84, 1.2), y=133)


def _library():
    globe = circle(0, 0, 29, "#c3dcec", stroke="#8ab0c8", sw=.6) + path("M-26 -10C-16 -22 -4 -20 2 -12C0 -2 -12 6 -20 4ZM8 -20C20 -18 28 -4 24 8C16 4 10 -8 8 -20Z", "#9ab88a")
    bk = "".join(g(rect(0, 0, w, h, c, rx=.8, stroke=INK, sw=.8) + rect(1, 5, w - 2, 1.6, "#e8c86a") + rect(1, h - 9, w - 2, 1.6, "#e8c86a") + rect(2, 10, w - 4, 6, "#f0e0b0"), x, y) for x, y, w, h, c in ((-24, -16, 10, 32, "#1f6a8a"), (-12, -21, 13, 37, "#a81f2c"), (2, -20, 12, 36, "#5a3a2a"), (15, -14, 8, 30, "#1f6a4a")))
    key = path("M-39 18L28 14L38 24L-32 32Z", "#e6e2d6", stroke=INK, sw=1) + "".join(path(f"M{-35 + r * 2} {20.6 + r * 3.2}L{26 + r * 3} {16.8 + r * 2.4}", "none", stroke="#5a5a5a", sw=2, cap="butt").replace("<path", '<path stroke-dasharray="3 1"') for r in range(4)) + path("M34 14C38 12 42 16 40 20C37 22 33 18 34 14Z", "#e6e2d6", stroke=INK, sw=.8)
    return globe + bk + key + arc_text("LOVE YOUR LIBRARY", 32, 0, 8, INK, span=170, family=SANS, weight="700")


@ny("Love Your Library")
def library(k):
    frame(k)
    k.add(at(_library(), CX, 82))
    num(k, k.number(3) + "BKS")
    tag(k, "READ•LEARN•EXPLORE", 151, 13.4, "#1f6a4a", HEAD, "700", y=132)


def _purple_wing(k):
    p = k.lin([(0, "#3a1f7a"), (.5, "#7a3ab0"), (1, "#4a7ad0")], 0, 0, 1, 1)
    up = "M12 14C6 0 -8 -28 -30 -38C-32 -26 -28 -8 -20 4C-12 14 0 18 12 14Z"
    lo = "M12 16C0 14 -14 12 -26 20C-34 28 -30 36 -20 34C-14 38 -4 36 2 30C8 26 12 22 12 16Z"
    vein = path("M12 14C-2 0 -16 -18 -26 -30M10 13C-4 6 -16 -4 -24 -14M8 14C-4 10 -14 4 -20 -2M10 17C0 18 -12 22 -22 30M10 18C2 22 -6 28 -10 34", "none", stroke="#17102a", sw=1.2)
    return path(lo, p, stroke="#17102a", sw=2, join="round") + path(up, p, stroke="#17102a", sw=2.4, join="round") + vein + "".join(circle(x, y, 1.1, "#c9d8f4") for x, y in ((-28, -30), (-27, -20), (-25, -10), (-21, -2), (-28, 24), (-24, 32), (-14, 34))) + path("M10 8C13 6 16 8 15 12L14 22C13 26 10 26 10 22Z", "#17102a") + circle(13.6, 6.4, 2.4, "#17102a") + path("M14 5C18 0 20 -8 24 -12M15 6C20 2 24 -4 28 -5", "none", stroke="#17102a", sw=.9)


plate("Lupus Awareness", "LPK", _purple_wing, "LUPUS AWARENESS", 149, 17, "#4a2f8a", CONDENSED, "700", where=(57, 83, 1), y=133)
plate("Masons", None, clubs.freemason("#3a3a3c"), "MASONIC MEMBER", 150, 13.4, INK, SANS, "900", where=(CX, 81, 1.28), y=131.4)
LG = "#8ac43a"
plate("Mental Health Awareness", None, g(rib(LG, 11, "#6aa02a"), 0, 6, .9) + arc_text("Support Mental Health Awareness", 37, 0, 6.6, INK, span=196, family=SANS, weight="400", cy=6), "HEALTHY MINDS, HEALTHY NEW YORK", 149, 11.4, "#1f3f7a", CONDENSED, "400", where=(CX, 81, 1))


@ny("National Multiple Sclerosis Society")
def ms(k):
    frame(k)
    o = "#f0782a"
    k.add(at(lab(3, -4, "MS", 42, o, 62, WIDE, "900") + path("M-41 -10C-20 -14 0 -16 14 -20C24 -22 34 -26 41 -30C36 -22 28 -16 16 -13C0 -8 -22 -6 -41 -10Z", INK), 57, 80))
    for i, (t, w) in enumerate((("National", 27), ("Multiple Sclerosis", 61), ("Society", 25))):
        k.add(lab(27 + w / 2, 94 + i * 9.4, t, 8.4, INK, w, GILL, "400"))
    num(k, k.number(3) + "MSS")
    tag(k, "1-800-FIGHT MS", 151, 16, o, WIDE, y=133)


def _iuoe():
    r, b = "#d8303c", "#2a4a94"
    g_ = "".join(line(*pol(15, a), *pol(17.6, a), b, .7) for a in range(-130, 131, 13))
    return circle(0, 0, 40, WHITE, stroke=r, sw=1.8) + circle(0, 0, 31, WHITE, stroke=b, sw=1.2) + circle(0, 0, 22, WHITE, stroke=b, sw=1.2) + arc_text("INTERNATIONAL UNION OF OPERATING ENGINEERS", 33, 0, 5.4, r, span=306, family=SANS) + arc_text("ORGANIZED DEC. 7, 1896", 24.6, 0, 5.4, b, span=196, family=SANS) + arc_text("LABOR OMNIA VINCIT", 24.6, 180, 5, b, span=134, family=SANS, inside=True) + g_ + path("M-14 8L12 -7L10 -4Z", r, stroke=r, sw=1) + circle(0, 0, 2, r) + star(-4, 35.5, 2, r) + star(4, 35.5, 2, r)


plate("New York State Conference of Operating Engineers", None, _iuoe, "We Build and Maintain", 149, 15, "#1f2f6a", SANS, "900", where=(CX, 83, 1), y=132)


def masks(k1, k2, lx=-7, rx=9):
    com = lambda c, frown: path("M-9 -10C-4 -8 4 -8 9 -10C11 2 8 11 0 14C-8 11 -11 2 -9 -10Z", c, stroke=INK, sw=1.2) + path("M-6 -3C-4 -6 -2 -5 -1.4 -3ZM1.4 -3C2 -5 4 -6 6 -3Z", INK) + path("M-5 8C-3 3 3 3 5 8C2 6 -2 6 -5 8Z" if frown else "M-6 3C-3 10 3 10 6 3C3 5 -3 5 -6 3Z", INK)
    return g(com(k1, True), lx, 0, 1, rotate=-12) + g(com(k2, False), rx, -2, 1, rotate=12)


def _museums():
    out = path("M-26 8V-8C-26 -46 26 -46 26 -8V8Z", "#f4c84a", stroke=INK, sw=1.6) + path("M-20 6V-8C-20 -36 20 -36 20 -8V6Z", "#e8782a", stroke=INK, sw=.8) + arc_text("NEW YORK STATE", 24, 0, 6, INK, span=128, family=SANS, cy=-10)
    clef = path("M-32 14C-38 14 -38 6 -32 5C-26 6 -26 14 -31 16C-40 18 -42 6 -36 0C-30 -6 -28 -14 -32 -18C-36 -12 -34 0 -30 20C-30 24 -36 24 -36 21", "none", stroke="#d8307a", sw=2.8, cap="round")
    pal = path("M30 -14C40 -14 42 -4 38 6C34 12 28 10 28 4C22 4 22 -12 30 -14Z", "#3a9ad8", stroke=INK, sw=1.2) + "".join(circle(x, y, 1.8, c) for x, y, c in ((32, -9, "#f4e04a"), (37, -5, "#e8302c"), (36, 2, WHITE), (29, -4, "#5ab83a")))
    ven = path("M9 -26C13 -26 13 -20 11 -18C15 -14 14 -8 12 -4L14 8H6L7 -4C5 -10 6 -15 8 -18C6 -21 7 -26 9 -26Z", "#f4dca8", stroke=INK, sw=1)
    city = path("M-28 38V14H-24V8H-20V14H-16V4L-13 0L-10 4V12H-4V6H2V12H8V4H13V10H18V2L20 -2L22 2V12H28V38Z", "#e8a02c", stroke=INK, sw=.8) + rect(-33, 14, 66, 24, "#1f3f94", stroke=INK, sw=1.2)
    return out + g(masks(WHITE, "#f0d04a"), -8, -3, .72) + ven + city + clef + pal + "".join(lab(0, y, t, 6.4, WHITE, w, SANS, "900") for t, y, w in (("ARTS • MUSEUMS", 21.4, 55), ("& CULTURAL", 28.8, 42), ("INSTITUTIONS", 36, 47)))


plate("New York State Cultural Institutions and Museums", "ART", _museums, where=(57, 82, 1))


def _arts(k):
    pen = lambda sx: g(path("M-4 -24H4V16L0 26L-4 16Z", "#d8402c" if sx > 0 else "#f0b02c", stroke=INK, sw=1) + path("M-4 16L0 26L4 16Z", "#f4dcb0", stroke=INK, sw=.8) + path("M-1 23L0 26L1 23Z", INK) + rect(-4, -28, 8, 5, "#e8a0a8", stroke=INK, sw=.8), 13 * sx, 10, 1.05, rotate=32 * sx)
    staff = "".join(path(f"M-40 {-14 + i * 3}C-30 {-20 + i * 3} -22 {-10 + i * 3} -10 {-18 + i * 3}", "none", stroke=INK, sw=.6) for i in range(5)) + "".join(ellipse(x, y, 2.2, 1.6, INK) + line(x + 2, y, x + 2, y - 9, INK, .8) for x, y in ((-34, -8), (-27, -11), (-19, -7)))
    dancer = path("M13 -36C15 -38 17 -36 16 -33C18 -30 18 -26 16 -22L28 -10C22 -8 12 -6 4 -8L10 -20C10 -26 11 -30 13 -32Z", "#bfe0f4", stroke="#4a6a8a", sw=.8) + path("M15 -32C22 -36 26 -40 32 -40M12 -30C6 -32 2 -28 -2 -30", "none", stroke="#4a6a8a", sw=1.4) + path("M22 -13C30 -14 38 -20 42 -28", "none", stroke="#e8a8b0", sw=1.8)
    return staff + dancer + pen(1) + pen(-1) + g(masks("#c3cdd8", "#f4ecd8", -8, 9), 0, 6, 1) + path("M-14 22C-4 18 6 24 16 20L18 30C6 34 -4 28 -12 32Z", "#f4dca8", stroke=INK, sw=1) + lab(2, 29, "the arts", 7.4, INK, 22, "'Brush Script MT',cursive", "400", style="italic")


plate("State of the Arts", "COA", _arts, "The State of the Arts", 149, 15, "#d8202c", "'Lucida Handwriting','Segoe Print','Bradley Hand',cursive", "700", "italic", where=(56, 81, .98), y=132)


@ny("New York State Fair")
def fair(k):
    b = "#6ab0dc"
    wheel = lambda x, y, r: circle(x, y, r, "none", stroke=b, sw=1.8) + "".join(line(x, y, *pol(r, a, x, y), b, .9) + circle(*pol(r, a, x, y), 2.2, b) for a in range(0, 360, 30)) + path(f"M{x} {y}L{x - 9} 142M{x} {y}L{x + 9} 142", "none", stroke=b, sw=1.8)
    burst = lambda x, y, r: "".join(line(*pol(r * .3, a, x, y), *pol(r, a, x, y), "#8ec4e8", 1.1) for a in range(0, 360, 18))
    tents = "".join(path(f"M{x} 142V{126 - h}L{x + 9} {116 - h}L{x + 18} {126 - h}V142Z", b) + line(x + 9, 116 - h, x + 9, 110 - h, b, 1) for x, h in ((72, 0), (200, 0), (222, 6), (262, 0)))
    art = burst(20, 62, 16) + burst(150, 60, 22) + burst(262, 66, 22) + burst(228, 54, 14) + wheel(38, 120, 20) + wheel(188, 92, 16) + tents + path("M96 142C100 120 110 112 122 116C134 120 136 134 148 130C160 126 164 118 176 122V142Z", b, opacity=.8) + rect(0, 134, 300, 10, b)
    frame(k, k.lin([(0, "#f08a1c"), (.55, "#fbd06a"), (1, "#fdeeb8")]), art)
    gr = "#1f6a3a"
    d = "M-36 -24L-20 -28L-18 -34H18L20 -28L36 -24L33 -8L37 26C20 20 -20 20 -37 26L-33 -8Z"
    tx = lambda c, sw=0: "".join(lab(0, y, t, s, c, w, "Rockwell,'Roboto Slab',Georgia,serif", "900", stroke=c if sw else None, sw=sw or None) for t, y, s, w in (("THE", -14, 18, 34), ("FAIR", 12, 32, 60)))
    k.add(at(path(d, gr, stroke="#f8d04a", sw=2.4, join="round") + tx("#f8d04a", 4.4) + tx("#7a1a10", 2) + tx("#e8402c") + arc_text("THE GREAT NEW YORK STATE FAIR", 150, 0, 5.2, WHITE, span=25, family=SANS, cy=169.6), 56, 82))
    num(k, k.number(3) + "FRK")
    loveny(k, "NY", 38, 133, 112, 21)


@ny("NYS Association of Realtors, Inc.")
def realtors(k):
    frame(k)
    k.add(at(g(clubs.realtor("#1c6ab4"), 0, 0, 1.62), 57, 82))
    num(k, k.number(3) + "RLT")
    tag(k, "New York State Association of REALTORS®", 153, 8.4, "#1c6ab4", SANS, "400", y=130)


def _pets(k):
    out = rect(-39, -38, 78, 76, "#e8203c") + lab(0, -29, "OUR BEST FRIENDS", 7, WHITE, 70, SANS, "900") + rect(-38, -26, 37.4, 31, k.lin([(0, "#f8e23a"), (1, "#5ac8e8")])) + rect(.6, -26, 37.4, 31, k.lin([(0, "#e85aa0"), (1, "#f8c04a")])) + rect(-38, 6, 37.4, 31, k.lin([(0, "#f8e23a"), (1, "#8ad05a")])) + rect(.6, 6, 37.4, 31, k.lin([(0, "#f8e23a"), (1, "#f08a3a")]))
    dog = lambda ear, patch, long_: path("M-8 14C-8 8 -6 6 -4 4H4C6 6 8 8 8 14Z", WHITE, stroke=INK, sw=.8) + path("M-7 -8C-4 -12 4 -12 7 -8C9 -2 6 6 0 8C-6 6 -9 -2 -7 -8Z", WHITE, stroke=INK, sw=.9) + path("M-7 -8C-4 -12 -1 -11 -1 -8C-1 -3 -3 -1 -7 -2ZM7 -8C4 -12 1 -11 1 -8C1 -3 3 -1 7 -2Z", patch) + both(path("M6 -9C12 -9 13 0 11 8C8 9 7 4 7 -2Z" if long_ else "M5 -10C8 -14 13 -10 12 -4C10 -3 8 -5 7 -7Z", ear, stroke=INK, sw=.8)) + circle(-3.4, -3.6, 1.2, INK) + circle(3.4, -3.6, 1.2, INK) + oval(0, 2, 2.4, 1.7, INK) + path("M0 4V5.6M-3 5C-1 7 1 7 3 5", "none", stroke=INK, sw=.8)
    cat = lambda c: path("M-9 14C-9 6 -5 5 0 5C5 5 9 6 9 14Z", WHITE, stroke=INK, sw=.8) + path("M-9 -2L-10 -13L-4 -9C-2 -10 2 -10 4 -9L10 -13L9 -2C9 5 4 8 0 8C-4 8 -9 5 -9 -2Z", c, stroke=INK, sw=.9) + path("M0 -8C2 -3 4 0 5 4C3 8 -3 8 -5 4C-4 0 -2 -3 0 -8Z", WHITE) + both(oval(-4.4, -2.6, 1.7, 1.5, "#d8d23a", stroke=INK, sw=.5) + rect(-4.7, -4, .7, 2.8, INK)) + path("M-1.4 1.4H1.4L0 3Z", "#e88a9a", stroke=INK, sw=.5) + path("M0 3V4.4M-2.4 5.4C-1 6 0 5 0 4.4C0 5 1 6 2.4 5.4M-4 3L-13 1.6M-4 4L-13 5M4 3L13 1.6M4 4L13 5", "none", stroke=INK, sw=.5)
    return out + g(dog("#7a4a24", "#a8703a", False), -19, -9) + g(cat("#4a4a50"), 19, -9) + g(cat("#3a3a40"), -19, 23) + g(dog("#5a3420", "#5a3420", True), 19, 23)


plate("Our Best Friends", "PTZ", _pets, "OUR BEST FRIENDS", 149, 14.6, "#e0203c", GILL, "700", where=(57, 83, 1), y=132)


def _paws(k):
    b, r = "#1f3f94", "#d8202c"
    out = circle(0, 0, 40, b) + circle(0, 0, 25, WHITE) + arc_text("PAWS OF WAR", 28, 0, 9.4, WHITE, span=138, family=SANS) + arc_text("Help A Vet ★ Save A Pet", 28.6, 180, 6, WHITE, span=150, family=SANS, inside=True)
    out += both("".join(path(f"M24 {-14 + i * 6}L40 {-10 + i * 6}L40 {-6 + i * 6}L24 {-10 + i * 6}Z", r if i % 2 == 0 else WHITE) for i in range(4)))
    paw = "".join(oval(x, y, 3.4, 4.6, r) for x, y in ((-13, -8), (-5, -15), (5, -15), (13, -8))) + path("M-15 12C-15 0 -6 -6 0 -6C6 -6 15 0 15 12C12 18 -12 18 -15 12Z", b)
    return out + paw + path("M-10 12C-9 4 -5 1 -1 3C1 6 4 4 6 5C10 6 11 10 10 13H5L4 10L0 13H-4L-3 9L-6 13Z", WHITE)


plate("Paws of War", None, _paws, "PAWS OF WAR", 118, 16.4, "#1f3f94", GILL, "700", where=(CX, 83, 1), y=132.4)
R2 = "#d8202c"
plate("People for the Ethical Treatment of Animals", None, poly([pol(38.6, a) for a in (22.5, 67.5, 112.5, 157.5, 202.5, 247.5, 292.5, 337.5)], R2) + poly([pol(36, a) for a in (22.5, 67.5, 112.5, 157.5, 202.5, 247.5, 292.5, 337.5)], "none", stroke=WHITE, sw=1.3) + "".join(lab(0, y, t, 9.6, WHITE, w, "Verdana,'DejaVu Sans',sans-serif", "700") for t, y, w in (("RESPECT", -14, 41), ("ALL", -3.4, 17), ("ANIMALS", 7.2, 44))) + g(varsity.paw(WHITE), 0, 22, .2),
      "REJECT SPECIESISM", 148, 16, R2, CONDENSED, "700", where=(CX, 83, 1), y=132.4)
plate("Rotary International", None, motifs.gear_wheel("#1c6ab8", WHITE), "Service Above Self", 144, 16, "#1c5fa8", GILL, "700", where=(CX, 84, 1.1), y=132.4)


def _proctors():
    m = "#a81f6a"
    d = "M-28 -11C-20 -14 -12 -14 -8 -16C-10 -22 -6 -26 0 -29C6 -26 10 -22 8 -16C12 -14 20 -14 28 -11C38 -10 40 -4 40 0C40 6 38 11 28 12C20 14 12 14 8 16C10 22 6 24 0 28C-6 24 -10 22 -8 16C-12 14 -20 14 -28 12C-38 11 -40 6 -40 0C-40 -4 -38 -10 -28 -11Z"
    inner = "M-30 -8C-20 -11 20 -11 30 -8C38 -6 38 6 30 8C20 11 -20 11 -30 8C-38 6 -38 -6 -30 -8Z"
    return lab(0, -32.6, "HISTORIC", 9, INK, 51, OLDSERIF, "900") + path(d, m) + path(inner, WHITE, stroke=m, sw=.8) + lab(0, 2, "PROCTOR'S", 14, m, 66, OLDSERIF, "700") + lab(0, 9, "THEATRE", 6.4, m, 40, SANS, "700") + circle(0, -19, 5.4, WHITE) + path("M-3 -21C-1 -23 2 -22 3 -19C1 -16 -2 -16 -3 -18Z", m) + circle(0, 18, 4.6, WHITE) + lab(0, 20, "1926", 4.6, m, 7.6, SANS, "700") + lab(0, 38, "SCHENECTADY", 9, INK, 78, OLDSERIF, "900")


plate("Schenectady/Proctor's Theatre", "PRC", _proctors, where=(CX, 83, 1))


def _fez():
    return path("M26 -32C36 -24 30 -6 40 28C34 34 22 34 12 32L20 -30Z", INK) + path("M-26 -34C-10 -40 14 -40 28 -33C30 -14 32 10 32 32C16 38 -20 38 -36 31C-32 8 -28 -14 -26 -34Z", "#a81f24", stroke="#5a0f14", sw=1) + path("M-26 -34C-10 -29 14 -29 28 -33", "none", stroke="#c8484c", sw=1) + path("M0 -38C10 -36 22 -36 28 -30C34 -22 30 -10 36 4", "none", stroke=INK, sw=2) + g(badges.scimitar(WHITE, WHITE, WHITE, "#a81f24", WHITE), -3, 2, .62)


plate("Shriners", None, _fez, "SHRINER", 111, 21, INK, OLDSERIF, "700", where=(58, 81, 1), y=134)


@ny("Tesla Owners Club of New York State")
def tesla(k):
    k.face = WHITE
    r = "#e01e36"
    k.add(rect(3.4, 3.4, 293.2, 143.2, "none", rx=8, stroke=INK, sw=2), shape(212, 81, 118, "#cfd0d2"))
    k.over(lab(152, 30.6, "NEW YORK", 24, INK, 150, HEAD, "700"))
    k.over("".join(rect(x, y, 12.4, 6, WHITE, rx=3, stroke="#6a6e76", sw=.8) for x in (56, 230) for y in (12.4, 129.4)))
    k.add(at(circle(0, 0, 38.4, r) + arc_text("TESLA OWNERS", 28, 0, 7, WHITE, span=104, family=SANS, weight="700") + arc_text("NEW YORK STATE", 28, 180, 7, WHITE, span=116, family=SANS, weight="700", inside=True) + path("M-13 -10C-5 -13.6 5 -13.6 13 -10L11 -6.4C8 -7.6 6 -8 3.4 -8L0 14L-3.4 -8C-6 -8 -8 -7.6 -11 -6.4Z", WHITE), 57, 83))
    n = k.number(3)
    num(k, "TLK" + n, fill=INK)
    tag(k, "TESLA OWNERS CLUB NEW YORK STATE", 150, 7, INK, WIDE, y=131)
