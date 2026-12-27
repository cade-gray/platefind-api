"""Minnesota's state, cause, wildlife and team plates, drawn against the DVS
plate pages and brochure (dps.mn.gov, Dec 2026); references are in
reference-images/minnesota/. Most plates share the Explore Minnesota.com sheet
(`explore`); `habitat` draws the Reinvest in Minnesota paintings."""

import math

from build_plate_svgs import state_shape
from fitted import BOX, fit
from greatlakes import INK, NARROW, WHITE, WIDE, rows, spread
from insignia import arc_text, wave
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star
from lettering import lab
from newengland import blob, clip, firs, loon_bust, put
from ok_college import viking_profile

SOUV = "'Souvenir','Cooper Black','Bookman Old Style',Georgia,serif"
BLUE, TREES = "#1a5c92", "#1f8f78"
PANEL = "M14 7H286A6 6 0 0 1 292 13V137A6 6 0 0 1 286 143H14A6 6 0 0 1 8 137V13A6 6 0 0 1 14 7Z"


def mn(design):
    return drawn("Minnesota", design)


def mark(k, c, x=150, y=30, w=134, size=30, **kw):
    k.over(lab(x, y, "Minnesota", size, c, w, OLDSERIF, "700", **kw))


def boxes(k, c=INK, year=None, box=False, month="JAN", holes=True):
    """Month at the lower left, YEAR at the lower right, four bolt holes."""
    if box:
        k.over(rect(15, 117, 34, 23, WHITE, rx=3))
    k.over(lab(32, 136, month, 19, INK if box else c, 27, NARROW, "500"), lab(268, 130, "YEAR", 6.6, year or c, 19, SANS, "700"))
    if holes:
        k.over("".join(circle(x, y, 3.2, WHITE, stroke="#6a7078", sw=.7) for x in (63, 238) for y in (16, 135)))


def tag(k, words, c=INK, w=None, y=138.4, size=13.6, x=151, **kw):
    k.over(lab(x, y, words, size, c, w or min(160, len(words) * 7.6), kw.pop("fam", SOUV), "900", **kw))


def explore(k):
    """Sky, far shore, a canoe on the lake and pines at the right."""
    k.face = WHITE
    k.add(clip(k, rect(8, 7, 284, 34, k.lin([(0, "#8fd0ee"), (1, "#a5d9f2")])) + rect(8, 38, 284, 20, k.lin([(0, "#bfe4f6"), (1, "#ffffff")])) +
               path("M8 42C60 40 90 46 140 44S230 48 292 42V46C240 54 180 48 130 50S40 48 8 50Z", WHITE, opacity=.75) + rect(8, 116, 284, 28, k.lin([(0, WHITE), (.6, "#b4dcf2"), (1, "#7dc0e6")])) + ellipse(150, 118, 150, 7, WHITE, opacity=.85) +
               path("M8 39C40 35 70 36 100 37C130 34 160 35 190 36C220 33 250 34 292 33V39C230 41 90 41 8 40Z", TREES) + "".join(path(f"M{x} 40L{x + 4} {34 - (i * 5) % 3}L{x + 8} 40Z", TREES) for i, x in enumerate(range(90, 250, 6))) +
               firs(258, 292, 39, 12, 25, TREES, 5) + firs(262, 292, 39, 8, 18, "#17705f", 4) + path("M136 47.4C142 50 154 50 160 47.4L157 50.4H139Z", TREES) + path("M143 48V44M153 48V44M155 45L158 51", "none", stroke=TREES, sw=1), PANEL), path(PANEL, "none", stroke="#8a949c", sw=.7))
    k.over(lab(48, 30, "EXPLORE", 12, BLUE, 52, OLDSERIF, "700"), lab(147, 30, "Minnesota", 30, BLUE, 134, OLDSERIF, "700"), lab(235, 30, ".com", 19, BLUE, 38, OLDSERIF, "700"))


def serial(k, chars, x0=92, x1=286, c=INK, y=51, h=68, s=9.4, ratio=.8, **kw):
    spread(k, chars, x0, x1, y, h, s, c, ratio, **kw)


def plate(design, art, words, chars="4+2", x0=92, x1=286, wc=INK, ww=None, month="FEB", size=13.6, y=138.4):
    """An emblem on the Explore sheet; chars is '4+2' (numbers then letters), '2+4' or fixed."""
    @mn(design)
    def paint(k):
        explore(k)
        k.add(g(art(k) if callable(art) else art, 0, -6))
        body = {"4+2": lambda: k.number(4) + letters(k), "2+4": lambda: letters(k) + k.number(4), "0AA00": lambda: k.number(1) + letters(k) + k.number(3)[1:]}.get(chars, lambda: chars)()
        serial(k, body, x0, x1, y=46, s=6.6 if len(body) > 7 else 9.4)
        tag(k, words, wc, ww, y, size)
        boxes(k, month=month)
    return paint


def letters(k):
    """Two stable letters for the plate, from the number helper's own hash."""
    return k.number(3, 2)[:2]


# ------------------------------------------------------------------ plates on the Explore sheet

def rider(k):
    p, dk = "#8a3a6e", "#1d1a20"
    return g(circle(0, 32, 14, dk) + rect(-3.4, 22, 6.8, 30, "#3a3a42", rx=3) + rect(-1.4, 22, 2.8, 30, "#8d9096", rx=1.4) + path("M-14 8C-18 16 -16 26 -10 30L-6 20ZM14 8C18 16 16 26 10 30L6 20Z", p, stroke=dk, sw=1) + path("M-10 -14C-18 -10 -20 2 -20 10L-12 12L-8 4H8L12 12L20 10C20 2 18 -10 10 -14Z", p, stroke=dk, sw=1.2) + path("M-6 -12L-3 6M6 -12L3 6M-16 -2L-9 0M16 -2L9 0", "none", stroke="#d9a8c4", sw=1.6) +
             rect(-20, 9, 40, 3.6, dk, rx=1.8) + path("M-8 13H8L6 24H-6Z", p, stroke=dk, sw=1) + circle(0, 17, 4.6, "#f2ecd0", stroke=dk, sw=1) + path("M-10 -20C-10 -34 10 -34 10 -20C10 -14 6 -11 0 -11S-10 -14 -10 -20Z", "#f4f4f6", stroke=dk, sw=1.2) + path("M-8 -23H8V-18C4 -15 -4 -15 -8 -18Z", dk), 50, 84, .82)


plate("Start Seeing Motorcyclists", rider, "Start Seeing Motorcyclists", size=12)
plate("Remembering Victims of Impaired Drivers", lambda k: circle(50, 85, 33, WHITE, stroke=INK, sw=1) + circle(50, 85, 25, WHITE, stroke=INK, sw=1) + arc_text("REMEMBERING VICTIMS", 27, 0, 5.6, INK, span=176, family=SANS, cx=50, cy=85, weight="400") + arc_text("OF IMPAIRED DRIVERS", 27, 180, 5.6, INK, span=158, family=SANS, cx=50, cy=85, inside=True, weight="400") +
      path("M47 71C40 64 30 69 31 79C32 90 42 97 50 104L52 95L47 89L52 81L45 76ZM52 70C58 64 69 68 69 79C68 90 60 96 53 102L55 94L50 88L56 80L49 75Z", "#c5232e", stroke="#7a1018", sw=.8), "Save Lives", "2+4", month="JAN", size=16, ww=86)
plate("Rotary International", fit("motifs.gear_wheel", 49, 85, h=70, gold="#f2a21f", dk=WHITE), "Service Above Self", size=15)
plate("Lions Club International", fit("clubs.lions", 50, 85, h=66), "We Serve", "4+2", x0=94, wc="#23409a", size=16, ww=74)
plate("Amateur Radio", "", "Amateur Radio", "KD0MNA", 34, 270, BLUE, 120, size=16)
plate("Citizens Band Radio", "", "Citizen Band", "KBAT4207", 14, 288, BLUE, 110, size=16)
plate("Honorary Consul", path("M10 82A38 22 0 0 1 86 82A38 22 0 0 1 10 82Z", WHITE, stroke=INK, sw=1.2) + lab(48, 91.6, "CC", 27, INK, 46, SANS, "400"), "Honorary Consul", "MCC 7", 94, 276, BLUE, 116, size=15)


# ------------------------------------------------------------------ full sheets

@mn("Blackout")
def blackout(k):
    k.face = "#060606"
    mark(k, WHITE, y=32, w=140, size=31)
    serial(k, "KTP", 14, 126, WHITE, 47, 72, 10)
    serial(k, k.number(3, 3)[3:], 174, 286, WHITE, 47, 72, 10)
    k.over(state_shape("Minnesota", 136, 68, 29, stroke=WHITE, sw=1.3))
    boxes(k, WHITE)
    tag(k, "10,000 lakes", WHITE, 114, 139, 18)


@mn("Collector")
def collector(k):
    k.face = "#fdfdfd"
    k.add(rect(8, 6, 284, 134, "none", rx=8, stroke=INK, sw=3))
    mark(k, INK, y=33)
    serial(k, k.number(4) + "27", 44, 256)
    k.over(lab(150, 135, "COLLECTOR", 15, INK, 120, SOUV, "900"), lab(148, 147, "WARNING RESTRICTED USE", 4.6, INK, 66, SANS, "700"), "".join(circle(x, y, 3.2, WHITE, stroke="#aab0b6", sw=.7) for x in (63, 237) for y in (15, 134)))


@mn("Minnesota 100 Club")
def hundred(k):
    k.face = "#3b3f40"
    k.add(g(wave(0, 0, 330, 122, .14, .5, 1.1, red="#2d3132", white="#686d6e", blue="#2f3334", stars=False), -10, 4), "".join(star(14 + i * 22 + (j % 2) * 11, 34 + j * 13, 5, "#c9cdce", opacity=.75) if i * 22 + j * 8 < 120 else "" for i in range(6) for j in range(3)))
    k.add(rect(0, 109, 300, 3.4, "#2a6ac0"), rect(0, 112.4, 300, 2.4, WHITE), rect(0, 114.8, 300, 3.4, "#d02a36"), rect(0, 118.2, 300, 32, "#33383a"))
    k.add(path("M24 44C34 46 42 44 49 40C56 44 64 46 74 44C76 58 80 66 76 80C72 92 60 98 49 103C38 98 26 92 22 80C18 66 22 58 24 44Z", "#2a3440", stroke="#c84a50", sw=1.4) + path("M27 47C36 48 43 47 49 43C55 47 62 48 71 47", "none", stroke="#6a9ad0", sw=1), rows(49, ("MINNESOTA", 58, 7, 36), ("100", 74, 18, 32), ("CLUB", 85, 11, 30), fill=WHITE, family=SANS), path("M12 88C30 92 68 92 86 88L84 98C66 101 32 101 14 98Z", "#2a3440", stroke="#c84a50", sw=1.2), lab(49, 96.6, "PROTECT THE PROTECTORS", 5, WHITE, 60, SANS, "700"))
    mark(k, WHITE, 154, 30, 142, 31)
    k.over(lab(7, 16, "Donate at:", 7.4, WHITE, 40, SANS, "400", anchor="start", style="italic"), lab(7, 25, "MN100Club.org", 7.4, WHITE, 62, SANS, "400", anchor="start", style="italic"))
    serial(k, k.number(1) + letters(k) + k.number(3), 90, 292, WHITE, 38, 68)
    boxes(k, WHITE, holes=False)
    k.over(rect(9, 121, 38, 24, "#111315", rx=3), lab(28, 141, "JAN", 20, WHITE, 28, NARROW, "500"), lab(151, 134, "SUPPORTING FIRST RESPONDERS", 11, WHITE, 162, SANS, "400", style="italic"))


@mn("Minnesota Vikings")
def vikings(k):
    p = "#4d2a86"
    k.face = "#fdfdfd"
    k.add(clip(k, rect(0, 0, 300, 36, k.lin([(0, p), (.45, "#d9d0e8"), (.6, "#d9d0e8"), (1, "#8d74b8")], 0, 0, 1, 0)), "M8 0H292A8 8 0 0 1 300 8V36H0V8A8 8 0 0 1 8 0Z"))
    k.add(path("M0 36V24H6V18H12V24H16V12H22V8H28V20H32V10L36 5V26H40V14H48V22H52V28L58 24L78 20L88 36Z", p), "".join(rect(x, y, 1.4, 2, "#e9e2f4") for x in range(4, 50, 4) for y in (28, 32)), path("M58 35L62 26L78 22L85 35Z", WHITE), firs(222, 296, 36, 12, 28, p, 7))
    k.add(put(viking_profile(p, "#1a1420", "#f0b932", "#f6f3ea"), BOX["ok_college.viking_profile"], 50, 86, h=80))
    mark(k, p, 156, 28, 124, 27)
    serial(k, k.number(3, 3), 90, 282, INK, 52, 64)
    k.over(lab(30, 141, "SEP", 24, INK, 32, NARROW, "500"), lab(155, 132, "MINNESOTA VIKINGS", 8.4, p, 98, SANS, "400"), lab(155, 142, "FOUNDATION", 6.4, p, 62, SANS, "400"))


@mn("Missing and Murdered Indigenous Relatives")
def mmir(k):
    k.face = k.lin([(0, "#8d9296"), (.35, "#4a4f53"), (1, "#121416")], 0, 0, 1, 1)
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#101214", 0), (1, "#0c0e10", .8)])))
    band = lambda y, h, c: path(f"M228 {y + 20}C250 {y - 4} 262 {y + 12} 300 {y}V{y + h}C262 {y + h + 12} 250 {y + h - 4} 222 {y + h + 24}Z", c)
    k.add(band(0, 26, "#1b1d1f"), band(26, 14, "#8f9499"), band(40, 14, "#f2c52a"), band(54, 14, "#d0252c"), band(68, 14, "#8f9499"), band(82, 60, "#1b1d1f"))
    disc = circle(0, 0, 34, WHITE) + path("M2 -31A31 31 0 0 1 2 31C-4 24 2 18 8 14L4 -10Z", "#e0212c")
    woman = path("M-22 22C-30 6 -30 -18 -10 -28C2 -34 14 -28 15 -16L20 -4L15 -2L16 6C16 12 10 13 4 13L4 24C0 30 -8 32 -14 28Z", "#e8b08a") + path("M-24 20C-34 2 -30 -22 -10 -29C4 -34 14 -28 15 -18C6 -20 0 -14 0 -6C-4 -4 -6 0 -4 4L-14 14Z", "#17171a")
    braid = "".join(ellipse(-24 + i * 4.4, 12 + i * 4.6, 5, 3.4, "#17171a" if i % 2 else "#2f7a6a", rotate=48) for i in range(6))
    hand = path("M4 2C8 0 13 0 16 2L15 8C12 12 6 12 3 8ZM4 -4L8 2M9 -6L10 2M14 -5L13 2", "#d0252c", stroke="#d0252c", sw=2, cap="round")
    k.add(g(disc + woman + braid + hand + path("M9 -12C12 -14 14 -13 15 -11", "none", stroke=INK, sw=1.6) + circle(-7, 6, 2, "#f2c52a"), 45, 72, .98))
    mark(k, WHITE, y=31, w=140)
    serial(k, k.number(3) + letters(k) + "0", 86, 286, WHITE, 42)
    boxes(k, WHITE, box=True)
    k.over(lab(150, 126, "Missing and Murdered", 10.6, WHITE, 132, SOUV, "900"), lab(150, 137, "Indigenous Relatives", 10.6, WHITE, 126, SOUV, "900"))


def basin(k, c, y0=10, y1=42):
    return clip(k, rect(8, y0, 284, y1 - y0, c), f"M14 {y0}H286A6 6 0 0 1 292 {y0 + 6}V{y1}H8V{y0 + 6}A6 6 0 0 1 14 {y0}Z")


@mn("Minnesota Wild")
def wild(k):
    dk = "#17503a"
    k.face = "#fdfdfd"
    k.add(basin(k, k.lin([(0, "#c4d2ca"), (1, "#f2f5f3")]), 10, 40), firs(8, 66, 37, 14, 26, dk, 6), firs(270, 292, 37, 14, 24, dk, 6), path("M8 36C60 32 110 40 170 38S250 32 292 36V38C240 46 90 44 8 38Z", dk, opacity=.8), path("M212 44C230 38 280 38 292 44V48C270 52 230 50 212 44Z", "#b9c6c0"))
    skater = lambda x, s: g(circle(0, -10, 2.4, dk) + path("M-3 -8L4 -7L5 0L8 8H5L1 2L-4 9H-7L-3 0Z", dk) + path("M3 -5L10 6L14 6", "none", stroke=dk, sw=1.2), x, 32, s, abs(s))
    k.add(skater(243, 1), skater(256, -1))
    head = "M-34 6C-38 -6 -26 -14 -18 -16C-8 -24 14 -28 30 -20L36 -22L33 -12C34 -4 30 0 32 4L20 14C14 22 2 24 -8 22L-14 14L-26 14Z"
    k.add(g(path(head, "#1f5a40", stroke="#d8c48a", sw=2.4, join="round") + clip(k, rect(-40, -30, 80, 60, "#a02a34") + circle(8, -14, 9, "#f2b32c") + firs(-20, 34, 6, 10, 22, "#12382a", 6) + path("M-40 4H40V30H-40Z", "#1f5a40") + path("M-30 8C-10 2 6 14 26 6", "none", stroke="#e8dcb4", sw=3), head) + path("M-22 -6L-14 -4L-20 -2Z", WHITE), 44, 78, .98))
    mark(k, dk, y=33, w=134)
    serial(k, k.number(3, 3), 96, 280, INK, 53, 60)
    k.over(lab(150, 141, "STATE OF HOCKEY", 13, dk, 120, WIDE, "900"), "".join(circle(x, y, 3.2, WHITE, stroke="#8a9098", sw=.7) for x in (63, 238) for y in (17, 137)))


@mn("Twins")
def twins(k):
    navy, r = "#0c2340", "#d31f34"
    k.face = "#fdfdfd"
    k.add(rect(0, 0, 300, 30, navy), "".join(path(f"M{x} {y}L{x + 3} {y - 7}L{x + 5} {y - 2}L{x + 7} {y - 7}L{x + 10} {y}", "none", stroke="#2c4a6e", sw=1.2) for j, y in enumerate((11, 24)) for x in range(4 + j * 9, 296, 18)), rect(0, 118, 300, 32, r))
    k.add(path("M14 36H70V48H62L60 44H49V101L55 104V108H33V104L39 101V44H27L25 48H14Z", navy), path("M72 58V72H66C62 64 54 60 44 60C30 60 20 70 14 82C20 94 32 102 46 102C58 102 66 96 74 86L78 90C70 102 58 110 44 110C26 110 14 98 6 82C14 66 26 54 44 54C54 54 62 56 67 61L68 58Z", r, stroke=WHITE, sw=1.4))
    mark(k, WHITE, 150, 25, 138, 30)
    serial(k, k.number(3, 3), 94, 280, navy, 38, 72)
    k.over(lab(97, 139, "THIS IS", 15, WHITE, 46, SANS, "900"), lab(143, 139, "Twins", 19, WHITE, 36, "'Brush Script MT','Snell Roundhand',cursive", "700", style="italic"), lab(200, 139, "TERRITORY", 15, WHITE, 70, SANS, "900"))


def wolf(k):
    b, nv, gr = "#2f6fb4", "#0f2340", "#b4bec8"
    o = circle(0, 0, 29, nv, stroke="#1f9a56", sw=2.6) + circle(0, 0, 26, b, stroke=WHITE, sw=1.4) + path("M-25 -4C-14 -6 -8 -16 -6 -25M12 -23C8 -12 14 -4 25 -3", "none", stroke=nv, sw=1.4)
    head = path("M-15 28C-14 16 -10 8 -4 2C-2 -4 -4 -8 -7 -11L-1 -11L3 -15L8 -23L11 -21L10 -17L15 -19L14 -13L8 -5C10 0 13 4 13 10C14 16 17 22 18 28Z", WHITE, stroke=nv, sw=1.6, join="round")
    o += clip(k, path("M-28 28L-20 12L-14 18L-8 8L2 20L12 10L22 16L28 28Z", nv) + head + path("M-8 28L-4 14L-1 21L3 10L6 20L9 14L12 28Z", gr) + path("M4 -9L8 -12M9 -7L13 -14M-6 -10C-3 -9 0 -7 1 -4", "none", stroke=nv, sw=1.4) + path("M10 -21L14 -24L13 -19Z", nv), "M-26 0A26 26 0 0 1 26 0A26 26 0 0 1 -26 0Z")
    return o + star(-13, -13, 5, "#3fb66a", .3, points=4)


@mn("Timberwolves")
def timberwolves(k):
    gn = "#1f9a56"
    k.face = "#070809"
    k.add("".join(path("M{0} 13L{1} 20H{2}L{3} 27H{4}L{5} 36H{6}L{7} 27H{8}L{9} 20H{10}Z".format(x, x + 6, x + 3, x + 9, x + 4, x + 12, x - 12, x - 4, x - 9, x - 3, x - 6), gn) for x in (24, 44, 64, 236, 256, 276)), g(wolf(k), 47, 76))
    mark(k, gn, y=33, w=130, size=28)
    serial(k, k.number(3) + letters(k) + "0", 84, 286, WHITE)
    boxes(k, WHITE)
    k.over(lab(151, 139, "TIMBERWOLVES", 18, gn, 148, NARROW, "900"))


def bobcat(k):
    nv, gr, b = "#1b2f5a", "#a9b2bd", "#2a74b8"
    o = circle(0, 0, 32, b, stroke="#8d97a4", sw=2.4) + path("M-30 -6C-14 -8 -4 -18 -2 -31M-31 8C-20 10 -10 22 -8 31", "none", stroke=nv, sw=1.6) + star(-10, -20, 6, "#6ad04a", .3, points=4)
    return o + path("M-18 26C-22 8 -16 -8 -2 -14L6 -16L30 -30L24 -14C32 -8 34 0 30 6L20 8L12 6L8 10L18 14L22 20L14 28L2 26C-4 30 -12 30 -18 26Z", gr, stroke=nv, sw=2, join="round") + path("M-2 -14L8 -8L18 -10M8 -2L18 -4L14 1ZM30 4L24 0M14 7L16 12L18 7M16 22L17 16", "none", stroke=nv, sw=2) + path("M-14 10L-4 8M-14 18L-4 14M-8 -2L0 0", "none", stroke=nv, sw=1.8) + path("M24 -14L28 -24L18 -14Z", nv) + path("M10 8L20 12L18 18L10 14Z", nv)


@mn("Lynx")
def lynx(k):
    b, gn = "#1f66a8", "#7ac043"
    k.face = "#fdfdfd"
    k.add(basin(k, b, 7, 37), rect(8, 35, 284, 2.6, gn), path("M8 112H292V137A6 6 0 0 1 286 143H14A6 6 0 0 1 8 137Z", b), rect(8, 111, 284, 2.6, gn), "".join(path(f"M{x} {y}q6 -6 12 0t10 -2", "none", stroke="#185690", sw=2) for y in (14, 24, 122, 132) for x in range(12 + (y % 4) * 3, 280, 28)))
    k.add(g(bobcat(k), 44, 75, .98))
    mark(k, WHITE, y=31, w=136)
    serial(k, k.number(3) + letters(k) + "0", 82, 286, INK, 42, 65)
    boxes(k, WHITE)
    k.over(lab(151, 128, "THE MINNESOTA", 8.4, WHITE, 70, SANS, "700"), lab(151, 138, "FASTBREAK FOUNDATION", 8.4, WHITE, 110, SANS, "700"))


@mn("Minnesota United FC")
def united(k):
    aq = "#9fe3e6"
    k.face = "#25292b"
    k.add("".join(path(d, c) for d, c in (("M60 40L150 0H190L40 90Z", "#3f4649"), ("M40 110L250 0H300V20L60 130Z", "#50585b"), ("M80 140L300 40V70L130 150Z", "#3f4649"), ("M180 150L300 90V120L240 150Z", "#50585b"))), "".join(path(d, "none", stroke="#141718", sw=3) for d in ("M50 60L160 0", "M44 100L230 0", "M70 134L300 26", "M150 150L300 76")))
    k.add(path("M16 58L40 48L64 58V106L40 118L16 106Z", "#8d9699", stroke=WHITE, sw=1.2), path("M16 82L64 62V74L16 96Z", aq), path("M26 98C28 88 36 86 40 78C36 66 40 52 56 46C62 58 60 74 52 86C48 94 40 96 34 100L28 108Z", "#111416"), "".join(path(f"M{42 + i * 2} {78 - i * 5}L{57 - i * .4} {70 - i * 5}", "none", stroke="#8d9699", sw=1.2) for i in range(5)), circle(29, 95, 1, "#e0303c"), lab(42, 112.6, "MNUFC", 6, WHITE, 24, SANS, "700"), star(22, 46, 6.4, "#c9d0d2", .4, points=6))
    mark(k, aq, y=32, w=134)
    serial(k, k.number(3) + letters(k) + "0", 78, 286, WHITE)
    boxes(k, WHITE)
    k.over(lab(148, 139, "UNITED", 14, aq, 96, WIDE, "900"))


@mn("Minnesota Golf")
def golf(k):
    k.face = k.lin([(0, "#eef3ea"), (.45, "#d9e2dc"), (.7, "#c2cfa2"), (1, "#7e9a4a")])
    k.add("".join(ellipse(x, y, w, h, WHITE, opacity=.55) for x, y, w, h in ((70, 40, 60, 12), (220, 54, 70, 14), (150, 76, 60, 9))), path("M0 104C40 98 70 104 100 100L150 104C200 96 250 100 300 98V108H0Z", "#6d8450", opacity=.7), path("M0 112C80 104 160 122 300 108V150H0Z", "#8aa554", opacity=.9), ellipse(232, 122, 50, 6, "#e6e0c0", opacity=.8), "".join(ellipse(x, 98, w, 9, "#5b7446", opacity=.6) for x, w in ((112, 12), (140, 9), (270, 20), (292, 12))))
    k.add(fit("motifs.golfer", 48, 82, h=74, c="#111411"))
    k.over(lab(43, 30, "PLAY GOLF", 11, BLUE, 56, OLDSERIF, "700"), lab(122, 31, "Minnes", 30, BLUE, 98, OLDSERIF, "700"), circle(180, 23, 8, k.rad([(0, "#ffffff"), (1, "#a9b0b4")])), "".join(circle(180 + dx, 23 + dy, .7, "#9aa2a8") for dx, dy in ((-4, -3), (0, -4), (4, -3), (-5, 1), (-1, 0), (3, 1), (-2, 4), (2, 4))), lab(205, 31, "ta", 30, BLUE, 30, OLDSERIF, "700"))
    serial(k, letters(k) + k.number(4), 84, 286)
    boxes(k, box=True)
    k.over(lab(151, 138, "The Game For A Lifetime", 13, WHITE, 160, SOUV, "900", stroke="#4a5a2a", sw=1))


@mn("Agriculture")
def agriculture(k):
    k.face = k.lin([(0, "#5a6a86"), (.3, "#a9a3a8"), (.55, "#e8c08a"), (.72, "#f6d58a"), (.8, "#b88a52"), (1, "#8a5f34")])
    k.add("".join(ellipse(x, y, w, h, c, opacity=.45) for x, y, w, h, c in ((230, 22, 80, 10, "#3f4c66"), (180, 44, 90, 8, "#d9b8a8"), (270, 58, 60, 8, "#6a6a80"), (120, 26, 50, 8, "#c9c4cc"))), circle(170, 106, 12, "#fff2c0", opacity=.8), path("M0 116C60 110 240 110 300 114V150H0Z", "#9a7440"), "".join(path(f"M{150 + (x - 150) * .3:.0f} 114L{x} 150", "none", stroke="#7a5528", sw=1.6) for x in range(0, 301, 20)))
    s, sd = "#c98a62", "#7a4526"
    k.add(path("M22 0H42L50 34L38 40ZM64 0H84L70 40L60 36Z", s, stroke=sd, sw=.8), path("M4 62C14 54 26 60 36 66L48 72L64 70L78 60C84 62 84 72 78 80L64 94C52 102 40 98 32 92L4 90Z", s, stroke=sd, sw=1), path("M34 74C40 82 50 86 60 82M40 90C48 94 58 92 66 84", "none", stroke=sd, sw=1.4), path("M32 66C34 56 70 54 74 64C74 74 66 80 54 80C42 80 32 76 32 66Z", "#3a2417"), "".join(circle(36 + (i * 7) % 36, 62 + (i * 5) % 14, 1.4, "#6a4a30") for i in range(16)))
    leaf = lambda x, y, r: g(path("M0 0C-8 -4 -8 -14 0 -18C8 -14 8 -4 0 0Z", "#6fae3a", stroke="#3f7a24", sw=.8) + line(0, -1, 0, -14, "#3f7a24", .7), x, y, rotate=r)
    k.add("".join(line(x, 60, x2, 40, "#8ac04a", 2) for x, x2 in ((46, 40), (54, 54), (62, 68))), "".join(leaf(x, y, r) for x, y, r in ((40, 44, -50), (40, 44, 20), (54, 42, -20), (54, 42, 50), (68, 44, -10), (68, 44, 60), (47, 52, -70), (62, 52, 80))))
    mark(k, WHITE, 150, 31, 120, 27)
    serial(k, k.number(1) + letters(k) + k.number(3), 82, 286)
    boxes(k, WHITE, box=True)
    k.over(lab(150, 135, "Supporting Agriculture for All", 11.6, WHITE, 158, SOUV, "900", stroke="#5a3a1c", sw=.8))


@mn("Support Our Troops")
def troops(k):
    k.face = "#f6f2f2"
    k.add(clip(k, path("M0 0H110C90 30 100 60 70 90L0 150Z", "#7a86b8", opacity=.8) + "".join(star(x, y, r, WHITE) for x, y, r in ((50, 16, 13), (88, 22, 11), (30, 40, 10))) + path("M96 8C150 -8 220 22 300 4V34C230 52 170 20 104 40Z", "#c8583e", opacity=.85) + path("M88 60C150 44 220 76 300 56V74C230 96 160 62 90 82Z", "#e2a493", opacity=.6) + path("M60 118C130 92 220 128 300 100V150H50Z", "#c8583e", opacity=.9), "M0 0H300V150H0Z"))
    k.add(fit("va_military.bald_eagle", 30, 84, h=116))
    mark(k, "#1f4f9a", 150, 32, 134)
    serial(k, k.number(4) + letters(k), 84, 288)
    boxes(k, box=True)
    tag(k, "SUPPORT OUR TROOPS", "#1f4f9a", 162, 138, 14.6, stroke="#f6d9d0", sw=1.2)


@mn("State Parks and Trails")
def parks(k):
    k.face = "#fdfdfd"
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#8fd0ee"), (.5, "#ffffff"), (1, "#6fb8e2")])), ellipse(180, 82, 120, 46, WHITE, opacity=.9))
    k.add(firs(180, 300, 46, 16, 36, "#b9dff2", 7), firs(200, 300, 132, 12, 34, "#a5d4ee", 8))
    k.add(blob([(-10, 34), (60, 34), (100, 46), (84, 70), (96, 96), (70, 124), (-10, 128)], k.lin([(0, "#3f9fd0"), (.7, "#6fc0e2"), (1, "#a9dcf2", 0)], 0, 0, 1, 0)), "".join(path(f"M0 {y}C24 {y - 5} 46 {y + 5} {w} {y - 2}", "none", stroke="#c9eaf6", sw=1.6) for y, w in ((50, 80), (60, 70), (74, 30), (88, 24))))
    k.add("".join(blob([(x, 38), (x + 2, 20 + (i * 7) % 10), (x + 9, 12 + (i * 5) % 9), (x + 17, 22), (x + 18, 38)], c) for i, (x, c) in enumerate(((-6, "#e2702c"), (8, "#f0a42c"), (20, "#c8502a"), (34, "#f0c23a"), (48, "#e2842c"), (62, "#7a9a4a")))))
    k.add(path("M50 150L58 124C62 104 46 92 40 80C36 70 42 62 54 60L58 64C50 68 48 74 54 80C68 92 82 106 82 124L88 150Z", "#d9b45a", stroke="#7a5a1c", sw=1), "".join(line(*p, "#8a6420", 1.1) for p in ((42, 71, 49, 70), (41, 79, 53, 79), (46, 88, 61, 85), (53, 97, 71, 93), (58, 107, 78, 104), (59, 118, 82, 116), (56, 130, 84, 128))))
    k.add(path("M0 100C20 108 38 106 52 96C50 112 34 120 16 120L0 118Z", "#d8402c", stroke="#6a1c10", sw=1), path("M0 104C20 111 38 109 50 101", "none", stroke="#f2d23a", sw=2))
    k.add(path("M0 26C20 30 44 44 70 48M0 58C14 56 30 60 44 70", "none", stroke="#6a4322", sw=2.6), "".join(line(x, y, x + ln * math.cos(math.radians(a)), y + ln * math.sin(math.radians(a)), ("#1f6a4a", "#3f9a5a", "#2a7a9a")[(i + s0) % 3], 1.3) for s0, (x, y, ln) in enumerate(((8, 26, 15), (24, 32, 16), (42, 40, 16), (60, 46, 16), (72, 49, 14), (12, 57, 13), (28, 61, 14), (44, 69, 12))) for i, a in enumerate(range(-110, 150, 13))))
    mark(k, INK, 150, 32, 134)
    serial(k, k.number(1) + letters(k) + k.number(3), 80, 288)
    boxes(k, box=True)
    tag(k, "STATE PARKS AND TRAILS", INK, 154, 137, 12.6)


@mn("Law Enforcement Memorial (Design 1)")
def lema1(k):
    k.face = k.lin([(0, "#f0cf7a"), (.35, "#f6e2ae"), (.7, "#d3def0"), (1, "#a9c4e8")])
    k.add("".join(ellipse(x, y, w, h, c, opacity=.5) for x, y, w, h, c in ((60, 30, 60, 20, "#e8b84a"), (240, 60, 50, 30, "#f2d27a"), (130, 110, 70, 26, "#b8cdea"), (30, 96, 40, 18, "#6f8fb8"), (270, 20, 40, 20, "#fbf0cc"))), rect(0, 74, 80, 12, "#7a93b4", opacity=.7))
    fig = lambda c, s, x, y, o=1: g(path("M-14 -40C-14 -50 14 -50 14 -40L11 -36H-11ZM-8 -36H8V-28C8 -20 -8 -20 -8 -28ZM-20 40V-6C-20 -18 -8 -18 0 -18S20 -18 20 -6V40Z", c), x, y, s, opacity=o)
    k.add("".join(fig("#f4f8fc", .95 + i * .12, 118 + i * 48, 104 + i * 2, .8) for i in range(4)))
    k.add(g(path("M-8 -30C-8 -38 8 -38 8 -30L6 -27H-6Z", "#2f3d58") + circle(0, -23, 5, "#b89a7a") + path("M-11 -16C-6 -19 6 -19 11 -16L10 10L8 14L7 46H1L0 18L-1 46H-7L-8 14L-10 10Z", "#3a4a6a", stroke="#26324a", sw=.8) + path("M9 -10L6 2L10 4M12 -34L8 8", "none", stroke="#26324a", sw=2), 34, 76, 1.02))
    mark(k, "#1f5a9a", 150, 31, 132)
    serial(k, k.number(4) + letters(k), 84, 288)
    boxes(k, box=True)
    k.over(lab(151, 128, "“Blessed Are The Peacemakers”", 7, BLUE, 108, SOUV, "900"), lab(151, 137, "Law Enforcement Memorial Association", 7.6, BLUE, 156, SOUV, "900"))


@mn("Law Enforcement Memorial (Design 2)")
def lema2(k):
    k.face = "#0d0f12"
    k.add(rect(0, 0, 300, 32, "#c2c5c9"), path("M0 32V18H10V12H18V20H26V8H34V16H44V22H54V14H60V22H70V28H232V18H240V10H248V20H256V6H264V16H274V12H282V22H292V16H300V32Z", "#8f9499"), firs(0, 300, 34, 3, 8, "#3a3e42", 5), path("M0 34H300V37H0Z", "#4a86c0"), path("M70 44C130 38 190 48 300 42V54C200 60 140 50 90 56Z", "#4a4f54", opacity=.7))
    k.add(rect(3, 40, 78, 66, "#1d2a4a"), "".join(rect(x, 66, 7, 34, k.lin([(0, "#3a3a4a"), (1, "#f0b84a")])) for x in range(5, 80, 11) if not 28 < x < 50), rect(6, 42, 70, 22, "#4a5474", stroke="#8a94b4", sw=.6), rows(41, ("Blessed are the peacemakers,", 48.4, 4.2, 54), ("for they shall be called", 54, 4.2, 44), ("the children of God.", 59.6, 4.2, 40), fill="#f0c87a", family=OLDSERIF, weight="400"), path("M34 66H48V112H34Z", "#26407e"), path("M36 100L20 118H64L46 100Z", "#2a5ab0", opacity=.9), rect(39, 66, 4, 50, "#5a9ae8"))
    mark(k, WHITE, 150, 28, 138, stroke="#6a86b8", sw=1.4)
    serial(k, k.number(4) + letters(k), 80, 290, WHITE, 40, 70)
    k.over(rect(7, 115, 40, 27, "#bfc3c6", rx=4), lab(150, 126, "Law Enforcement Memorial Association", 9.6, WHITE, 188, SANS, "700"), rect(56, 128, 188, 1, WHITE), lab(151, 141, "mnlema.org", 13, "#5a9ae8", 74, SANS, "700"))


@mn("Gold Star Family")
def gold_star(k):
    k.face = k.lin([(0, "#b9bfd8"), (.3, "#eceef6"), (.6, "#fbfbfd"), (1, "#a9b2d2")])
    k.add("".join(ellipse(x, y, w, h, WHITE, opacity=.75) for x, y, w, h in ((60, 40, 60, 16), (160, 64, 90, 22), (260, 40, 50, 14), (80, 118, 70, 14), (220, 124, 70, 12), (20, 80, 40, 20))), "".join(ellipse(x, y, w, h, "#8d97c4", opacity=.35) for x, y, w, h in ((110, 26, 40, 6), (280, 64, 30, 8), (150, 140, 60, 7), (26, 134, 30, 8))))
    k.add("".join(star(x, 22, 10, "#d99a5a", stroke="#8a5424", sw=.8) + star(x, 22, 5, "#f0c89a") for x in (29, 278)))
    k.add(circle(47, 82, 32, WHITE, stroke=INK, sw=1.6), arc_text("SOME GAVE ALL", 26.6, 0, 5.4, INK, span=116, family=SANS, cx=47, cy=82), arc_text("FREEDOM IS NOT FREE", 26, 180, 5, INK, span=140, family=SANS, cx=47, cy=82, inside=True), clip(k, wave(20, 58, 56, 46, .1, .3, 1), "M23 82A24 24 0 0 1 71 82A24 24 0 0 1 23 82Z"), fit("varsity.eagle_head", 49, 84, w=42, c="#3a4258", white=WHITE, grey="#aeb6c4", beak="#f0b32a"))
    mark(k, INK, 150, 31, 134)
    serial(k, k.number(4) + "GS", 84, 290)
    boxes(k, month="")
    tag(k, "GOLD STAR FAMILY", INK, 136, 138, 14)


# ------------------------------------------------------------------ Critical Habitat

def reinvest(k, c=INK, mc=None, x=152, w=132, r=True):
    if r:
        k.over(lab(50, 31, "REINVEST IN", 9.6, c, 58, SOUV, "900"))
    k.over(lab(x, 31, "Minnesota", 29, mc or c, w, OLDSERIF, "700"))


def habitat(design, lead, bg, art, c=INK, tagc=None, more=None, x0=94, sc=INK):
    @mn(design)
    def paint(k):
        bg(k)
        k.add(art(k))
        reinvest(k, c)
        serial(k, lead + letters(k) + k.number(3), x0, 288, sc)
        boxes(k, tagc or INK, box=True)
        k.over(lab(151, 138, "CRITICAL HABITAT", 11.4, tagc or c, 116, SOUV, "900"))
        if more:
            more(k)
    return paint


def glow(k, x=190, y=86, rx=120, ry=44, o=.9):
    k.add(ellipse(x, y, rx, ry, k.rad([(0, WHITE, o), (.55, WHITE, o * .75), (1, WHITE, 0)])))


@mn("Critical Habitat")
def deer(k):
    tan, br, gn = "#f4e6c8", "#a8712f", "#3f8a45"
    k.face = tan
    k.add(circle(158, 40, 13, "#f09a2c"), path("M0 38C20 34 40 36 70 38C120 40 170 36 262 38V40H0Z", gn), firs(8, 30, 38, 8, 18, gn, 5), "".join(path(f"M{x} 39L{x + 5} {33 - (i * 3) % 5}L{x + 10} 39Z", gn) for i, x in enumerate(range(78, 250, 7))), path("M256 143C262 130 276 126 292 118V137L286 143Z", gn), path("M8 122C20 116 40 126 60 136H8Z", gn))
    stand = "M8 94C14 86 26 83 39 83C44 79 46 71 47 64L43 59C46 56 50 56 53 57C58 58 63 61 65 64C64 67 59 67 56 67C56 77 59 84 55 92C52 98 50 100 50 105L52 143H46L42 113C34 115 24 113 18 111L16 143H8Z"
    antler = "M50 57C44 52 41 47 41 41M45 52L38 49M42 47L37 44M54 57C59 52 61 47 60 40M58 52L65 48M60 47L66 43M52 56C51 50 50 47 51 43"
    graze = "M52 106C62 100 76 101 84 110C90 117 98 122 104 128L108 136C104 140 98 138 94 134L84 126C80 133 76 134 72 133L72 143H66L63 130L56 128L54 143H50Z"
    k.add(path(stand, br), path(antler, "none", stroke=br, sw=2.6, cap="round"), path(graze, br), path("M94 124L104 118L99 127Z", br), ellipse(110, 139, 12, 2.4, "#7a9a7a", opacity=.7), path("M84 143C90 132 88 130 82 124", "none", stroke=gn, sw=2))
    reinvest(k, "#1f5a96", x=148)
    serial(k, "1" + letters(k) + k.number(3), 98, 288)
    boxes(k, year=WHITE, box=True)
    k.over(lab(158, 138, "CRITICAL HABITAT", 11.4, "#1f5a96", 116, SOUV, "900"))


def angler_bg(k):
    k.face = k.lin([(0, "#f2a72c"), (.2, "#f8cf6a"), (.4, "#fdf0d0"), (.62, "#f2e6da"), (1, "#c49a72")])
    glow(k)
    k.add(firs(236, 300, 36, 14, 30, "#4a2410", 6), path("M0 36C60 32 200 36 300 34V40H0Z", "#5a2f14"), "".join(ellipse(x, y, w, 1.2, "#b07a4a", opacity=.5) for x, y, w in ((60, 104, 50), (140, 116, 70), (240, 124, 50), (90, 126, 50), (30, 112, 30))))


def angler(k):
    boat = path("M10 88H96L88 104C60 108 30 106 16 102Z", "#0f0d0e") + rect(8, 84, 10, 14, "#0f0d0e", rx=2) + path("M22 88V80H30V88", "none", stroke="#0f0d0e", sw=2)
    man = lambda x: circle(x, 62, 3.6, "#0f0d0e") + path(f"M{x - 4} 67H{x + 4}L{x + 5} 78L{x + 3} 89H{x - 4}L{x - 5} 78Z", "#0f0d0e")
    return man(28) + man(73) + boat + path("M76 72L98 60M98 60L100 82M24 72L14 66", "none", stroke="#0f0d0e", sw=1.2)


habitat("Critical Habitat: Angler", "3", angler_bg, angler, more=lambda k: k.over(circle(184, 25, 6.2, WHITE, stroke="#26407e", sw=.8), path("M177.8 25A6.2 6.2 0 0 0 190.2 25Z", "#d0252c"), rect(182.8, 14, 2.4, 6, "#26407e")))


def moose_bg(k):
    k.face = k.lin([(0, "#8ec6ea"), (.3, "#dcecf4"), (.6, "#f6f8f8"), (1, "#a9c8e2")])
    glow(k)
    k.add("".join(rect(x, 0, w, 150, c, opacity=.5) for x, w, c in ((8, 5, "#dfe6e0"), (22, 4, "#c9d2cc"), (60, 6, "#e6ebe6"), (78, 4, "#cdd6d2"), (92, 5, "#e0e6e2"))), firs(0, 100, 60, 10, 30, "#8fae9c", 9), "".join(path(f"M{x} {y}l3 2l3 -2", "none", stroke="#3a4a5a", sw=1) for x, y in ((214, 26), (226, 30), (238, 24), (250, 32), (262, 26), (274, 32), (244, 36))), ellipse(60, 132, 80, 12, "#e4ebe0"))


habitat("Critical Habitat: Moose", "8", moose_bg, lambda k: fit("newengland.moose", 50, 86, h=88))


def buck_bg(k):
    k.face = k.lin([(0, "#dfe2b0"), (.35, "#f6f6e6"), (.7, "#eceacb"), (1, "#a8a268")])
    glow(k)
    k.add(path("M60 128C140 116 220 126 300 114V150H50Z", "#a39c60", opacity=.7), firs(150, 300, 44, 4, 12, "#c2c68e", 6))


habitat("Critical Habitat: Buck", "6", buck_bg, lambda k: fit("ky_causes.buck_head", 47, 82, h=122, c="#a88458", horn="#c9a878", tip="#f0e2c0"))


def slipper_bg(k):
    k.face = k.lin([(0, "#f0a9b8"), (.4, "#fbe6ea"), (.7, "#fdf4f5"), (1, "#eeb0bf")])
    glow(k)


def slipper(k):
    gn, dk = "#5a9a4a", "#2f6a34"
    leaves = path("M20 60C10 80 16 110 34 122C38 98 34 74 20 60Z", gn, stroke=dk, sw=.8) + path("M62 143C62 124 76 108 96 98C98 118 88 134 76 143Z", gn, stroke=dk, sw=.8) + path("M42 60C36 48 38 28 48 16C54 32 52 48 48 62Z", gn, stroke=dk, sw=.8) + path("M44 58C46 90 44 120 48 143", "none", stroke=dk, sw=3) + path("M22 66C26 84 30 104 34 118M90 104C80 116 72 130 68 142", "none", stroke="#a9cc94", sw=1)
    petals = path("M56 62C52 46 60 36 70 36C78 44 74 56 66 66Z", "#f4eef6", stroke="#b9a4c4", sw=.8) + path("M58 66C44 58 32 62 26 74C38 80 52 78 60 72Z", "#f4eef6", stroke="#b9a4c4", sw=.8) + path("M68 66C80 56 92 60 98 72C88 80 76 78 68 72Z", "#f4eef6", stroke="#b9a4c4", sw=.8)
    pouch = path("M54 72C50 88 56 106 70 106C86 106 90 88 82 74C74 66 60 64 54 72Z", "#d98ac0", stroke="#8f4a84", sw=1) + path("M60 74C66 80 74 80 80 74C76 68 64 68 60 74Z", "#fbeef6", stroke="#8f4a84", sw=.8) + path("M60 84C60 92 62 98 66 102M68 84V102M76 84C78 92 76 98 72 102", "none", stroke="#f4d0e6", sw=1.2)
    return leaves + petals + pouch


habitat("Critical Habitat: Lady Slipper", "5", slipper_bg, slipper)


def pheasant_bg(k):
    k.face = k.lin([(0, "#dda24c"), (.3, "#f2d9a8"), (.55, "#fbf4e6"), (1, "#d9b98a")])
    glow(k)
    k.add(path("M0 118C80 108 200 124 300 112V150H0Z", "#e9dcc4"), "".join(line(x, 150, x + (i * 3) % 7 - 3, 126 - (i * 5) % 14, "#b08a54", 1) for i, x in enumerate(range(4, 300, 9))))


def flying(k):
    br, dk = "#a8622e", "#3a1c0e"
    tail = path("M34 92L2 60L14 62L8 50L28 66L46 84Z", "#8a5a30", stroke=dk, sw=.8) + path("M8 54L34 82M14 62L36 84", "none", stroke=dk, sw=.8)
    wing = path("M56 82C42 90 24 106 10 126L22 122L20 132L34 122L36 130L48 116L54 120L66 98L72 86Z", "#c49a66", stroke=dk, sw=1, join="round") + path("M56 88L22 122M60 92L36 122M64 96L50 116", "none", stroke="#6a4322", sw=1.1)
    far = path("M60 76C66 66 76 60 92 62L84 70L94 72L80 80L70 84Z", "#8a5a30", stroke=dk, sw=.8)
    body = path("M34 88C40 74 58 66 72 64C78 62 82 66 80 74C76 86 60 96 44 96C38 96 34 94 34 88Z", br, stroke=dk, sw=1) + "".join(ellipse(x, y, 1.6, 1.2, dk) for x, y in ((48, 82), (56, 78), (62, 84), (68, 74), (54, 88), (44, 88)))
    head = path("M70 66C74 56 82 52 88 54C92 58 90 64 84 66L78 74Z", "#1f5a56", stroke=dk, sw=.8) + ellipse(86, 59, 3.8, 3.2, "#d2232c") + path("M90 58L98 60L90 62Z", "#e6d29a", stroke=dk, sw=.6) + circle(86.6, 58, 1, dk) + path("M71 66L79 73", "none", stroke=WHITE, sw=2.4)
    return g(tail + far + body + head + wing, 4, -2, .98) + g(tail + body + head + wing, -2, 40, .22)


habitat("Critical Habitat: Pheasant", "7", pheasant_bg, flying)


def chick_bg(k):
    k.face = k.lin([(0, "#9fc4a4"), (.35, "#e2efe2"), (.65, "#f6faf5"), (1, "#8fb894")])
    glow(k)
    k.add(firs(0, 110, 60, 14, 40, "#b4d2b6", 10), "".join(line(20 + 26 * math.cos(math.radians(a)) * .2, 128, 20 + 34 * math.cos(math.radians(a)), 128 - 24 * math.sin(math.radians(a)), "#5f9468", 1.2) for a in range(0, 181, 10)))


def chickadee(k):
    dk, gr = "#17171a", "#8d8a84"
    branch = path("M0 128C30 122 60 124 90 112", "none", stroke="#6a4a30", sw=3) + "".join(line(x, y, x + dx, y - 12, "#4f8a58", 1.4) for x, y, dx in ((20, 124, -4), (26, 124, 4), (70, 119, -3), (78, 117, 5), (86, 114, 8), (12, 126, -8)))
    tail = path("M26 100L4 134L14 136L36 108Z", "#5a5a5e", stroke=dk, sw=.8)
    body = path("M30 92C34 70 46 52 64 46C78 44 86 54 82 66C80 84 74 104 58 112C44 116 28 110 30 92Z", "#f0e6d8", stroke="#7a6f62", sw=.8) + path("M32 94C36 78 46 66 56 62C60 76 54 96 34 108C30 104 30 98 32 94Z", gr, stroke=dk, sw=.8) + path("M38 98L52 70M36 102L54 80", "none", stroke="#d9d6d0", sw=1.4) + path("M66 100C74 92 78 84 80 74", "none", stroke="#e2c8a4", sw=4)
    head = path("M48 56C48 40 58 32 70 34C80 36 86 42 86 50L80 50C70 46 58 50 48 56Z", dk) + path("M52 56C62 48 74 48 82 50L80 58C72 64 60 64 52 62Z", "#fbfbfa") + path("M66 60C72 56 80 54 86 54C86 62 80 70 72 68C68 66 66 64 66 60Z", dk) + path("M85 48L95 50L86 54Z", "#2c2c30") + circle(78, 47, 1.4, WHITE)
    return branch + tail + body + head + path("M56 112V120M64 110V118", "none", stroke="#5a4a40", sw=1.8)


habitat("Critical Habitat: Chickadee", "4", chick_bg, chickadee)


def loon_bg(k):
    k.face = k.lin([(0, "#7fa8c8"), (.24, "#c9dce8"), (.42, "#f4f4f0"), (.62, "#cddde8"), (1, "#2f527a")])
    k.add(path("M0 44H300V54H0Z", "#8a9a6a"), "".join(blob([(x, 54), (x + 5, 54 - h), (x + 12, 48 - h * .3), (x + 16, 54)], c) for i, x in enumerate(range(96, 300, 9)) for h, c in ((12 + (i * 7) % 14 + max(0, x - 210) * .3, ("#e2702c", "#f0a42c", "#c8402a", "#7a8a3a")[i % 4]),)), "".join(ellipse(x, y, w, 1.4, "#9ab8d0", opacity=.6) for x, y, w in ((150, 104, 60), (240, 112, 50), (120, 118, 40), (200, 124, 60))))
    glow(k, 190, 80, 110, 34, .75)


habitat("Critical Habitat: Loon", "2", loon_bg, lambda k: put(loon_bust(), (0, 0, 76, 78), 50, 92, h=104), tagc=WHITE)


def poll_bg(k):
    k.face = k.lin([(0, "#8fd0ee"), (.24, "#e2f2e2"), (.5, "#fbfdf6"), (1, "#a8d04a")])
    glow(k)
    ball = lambda x, y, r, c, c2: "".join(circle(x + r * .7 * math.cos(i * 2.4) * (i % 4 + 1) / 4, y + r * .7 * math.sin(i * 2.4) * (i % 4 + 1) / 4, r * .26, (c, c2)[i % 2]) for i in range(26))
    k.add(path("M10 150C20 120 14 70 22 30M40 150C44 130 40 100 34 80M70 150C70 140 66 130 64 120", "none", stroke="#4a8a3a", sw=3), ball(20, 24, 18, "#4f9a5a", "#7ab86a"), ball(20, 72, 20, "#8a4ab0", "#b87ad0"), ball(46, 96, 15, "#4f9a5a", "#8ac07a"), ball(64, 122, 20, "#8a4ab0", "#b87ad0"), ball(24, 118, 18, "#a05ac0", "#c890dc"))


habitat("Critical Habitat: Pollinator", "9", poll_bg, lambda k: fit("motifs.bee_side", 68, 64, w=54, gold="#e6c02c") + fit("emblems.monarch", 262, 26, h=26) + fit("emblems.monarch", 226, 32, h=15, flip=True))


def turkey_bg(k):
    k.face = k.lin([(0, "#c98a4a"), (.25, "#f0dcc0"), (.6, "#fbf3e8"), (1, "#b0824a")])
    glow(k)
    k.add("".join(path(d, "none", stroke="#7a5230", sw=w) for d, w in (("M300 10C270 14 240 8 214 16", 2), ("M280 12C270 20 262 24 250 26", 1.4), ("M250 12C240 20 232 24 222 24", 1.2))), "".join(circle(200 + (i * 37) % 100, 8 + (i * 13) % 24, 2.2, ("#d8702c", "#e2a03a", "#b8502a")[i % 3], ) for i in range(34)), "".join(line(x, 150, x + (i * 3) % 7 - 3, 132 - (i * 5) % 10, "#8a6434", 1) for i, x in enumerate(range(100, 300, 8))))


habitat("Critical Habitat: Turkey", "9", turkey_bg, lambda k: fit("motifs.strutter", 46, 86, h=106))
