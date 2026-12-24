"""West Virginia's organization, first responder and college plates, drawn
against the WV DMV's plate posters (Dec 2026) on the sheets in wv.py.

Most are embossed: the emblem at the left, four tall dies, and the class
letters stacked after them. Logos are plain lettering or generic shapes."""

import math

import badges
import clubs
import insignia as ins
import motifs
import varsity
from clubs import both, pol
from kit import CONDENSED, OLDSERIF, SANS, SCRIPT, SLAB, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from wv import (INK, NAVY, PANEL, RED, WHITE, clip, crossed_flags, dies_, holes, pair, printed, sheet, standard, state, struck, tag, wv)

BLACKLETTER = "'Old English Text MT','UnifrakturMaguntia','Lucida Blackletter','Apple Chancery',serif"


def org(design, two, art, at=(40, 76, 1), body=None, x0=80, x1=230, base=139, size=16, y=40, *, left=False, fill=NAVY, name=None, dx=0, lx=None, extra=None, face="#fafafa", **kw):
    """An embossed organization plate: emblem, name, dies, letters and the bottom line."""
    @wv(design)
    def paint(k):
        k.face = face
        pic = art(k) if art.__code__.co_varnames[:1] == ("k",) else art()
        k.add(g(pic, *at))
        struck(k, name or fill)
        if extra:
            extra(k)
        if left:
            dies_(k, k.number(4), 123, 281, y, fill)
            pair(k, two, lx or 86, y, fill)
        else:
            dies_(k, k.number(4), 80 + dx, 238 + dx, y, fill)
            pair(k, two, lx or 251, y, fill)
        if body:
            tag(k, body, x0, x1, base, size, kw.get("ink", fill), kw.get("family", SANS), kw.get("weight", "700"), kw.get("style"))
        holes(k)
    return paint


def rules(k, c, x0, x1, top, low, sw=1.8):
    k.over(rect(x0, top, x1 - x0, sw, c), rect(x0, low, x1 - x0, sw, c))


def box(k, c, x0, x1, y, h):
    k.over(rect(x0, y, x1 - x0, h, c))


# ------------------------------------------------------------------ organizations

def _dispatch():
    """The state in gold on sky blue behind a radio tower lettered with the three services."""
    out = circle(0, 0, 34.6, "#49c0de", stroke=INK, sw=2.2) + state(0, 3, 56, "#e9b83a", stroke="#8a6a1c", sw=.6)
    out += path("M-11 28L-1 -23H1L11 28M-9 16H9M-7 6H7M-5 -4H5M-3 -13H3M-11 28L9 16M11 28L-9 16M-9 16L7 6M9 16L-7 6M-7 6L5 -4M7 6L-5 -4M-5 -4L3 -13M5 -4L-3 -13", "none", stroke=INK, sw=1.3)
    out += path("M-4 -25L-10 -30L-8 -26L-15 -28M4 -25L10 -30L8 -26L15 -28M-5 -21L-12 -20M5 -21L12 -20", "none", stroke="#e9b83a", sw=1.5)
    return out + lab(0, -8.6, "POLICE", 6.6, "#23408f", 24, SANS, "900") + lab(0, 3.4, "FIRE", 6.4, RED, 14, SANS, "900") + lab(0, 16, "EMS", 6.6, RED, 14, SANS, "900")


org("Enhanced 9-1-1 Council", "TC", _dispatch, (40, 76, 1.02), "TELECOMMUNICATOR", 69, 230, 140, 11.6, 40, fill="#1d3044", family=OLDSERIF)

org("Ancient, Free, and Accepted Masons", "MM", lambda: badges_compass("#c9925a", "#2a2a72"), (40, 73, 1), "A.F. & A.M.", 79, 225, 140, 24, 38.4, fill="#2a2a72", family=CONDENSED)


def badges_compass(gold, ink):
    """Square and compasses in ink with a thin gold edge."""
    leg = path("M-2 -27L4 -25L-13 8L-31 38L-24 6Z", ink, stroke=gold, sw=1.3, join="round") + path("M-3 -19L-15 2M-6.6 -17L-17 2", "none", stroke=gold, sw=.7) + path("M-22 14L-30 36L-19 16", "none", stroke=gold, sw=.6)
    sq = path("M0 38L-32 6L-26.6 .6L0 27L26.6 .6L32 6Z", ink, stroke=gold, sw=1.3, join="round")
    return sq + leg + clubs.flip(leg) + circle(0, -29, 5.6, ink, stroke=gold, sw=1.3) + circle(0, -29, 2.2, gold) + lab(0, 9, "G", 19, ink, 14, SLAB, "800")


@wv("Amateur Radio")
def amateur(k):
    k.face = "#fafafa"
    t = path("M-10 26L-1.4 -14H1.4L10 26M-8 17H8M-6 8H6M-4.4 0H4.4M-10 26L8 17M10 26L-8 17M-8 17L6 8M8 17L-6 8M-6 8L4.4 0M6 8L-4.4 0M-3 -7H3", "none", stroke=INK, sw=1.3)
    bolts = "".join(g(path("M0 -4L2.6 -10L-1.6 -12L1.4 -20", "none", stroke=RED, sw=1.5), 0, -15, rotate=a) for a in (-84, -52, -18, 18, 52, 84))
    dots = path("M-27 21H-23M-20 21H-18.6M-16 21H-12M-24 25H-22.6M-19 25H-15M12 21H13.4M16 21H20M12 25H16M19 25H20.4", "none", stroke=INK, sw=1.5) + path("M-18 32C-12 28 -8 36 -2 32S8 36 14 31M-13 37C-6 33 2 41 10 36", "none", stroke=INK, sw=1.6)
    k.add(g(bolts + t + dots + "".join(lab(x, y, c, 9, INK, None, SANS, "700") for c, x, y in (("C", -20, 4), ("Q", -20, 14), ("D", 19, 4), ("E", 19, 14))), 32, 80, 1.04))
    struck(k, "#1f3355")
    dies_(k, k.number(6), 81, 279, 51, "#1d3d50", s=6.2, ratio=.78)
    k.over(rect(74, 125, 150, 21, "#e0302c"))
    tag(k, "Amateur Radio", 97, 201, 141, 15, WHITE, "'Brush Script MT','Segoe Script',cursive", "400", "italic")
    holes(k)


def _elks():
    """A clock face behind an elk's head, inside a navy lettered ring."""
    out = circle(0, 0, 33, "#1f3470", stroke="#a8843a", sw=2) + circle(0, -3, 22, WHITE, stroke="#a8843a", sw=1.2)
    out += "".join(lab(round(17.4 * math.sin(math.radians(a)), 1), round(-1 - 17.4 * math.cos(math.radians(a)), 1), t, 6, INK, None, OLDSERIF, "700") for a, t in ((-90, "IX"), (-60, "X"), (-30, "XI"), (0, "XII"), (30, "I"), (60, "II"), (90, "III")))
    out += line(0, -3, -4, -20, RED, 1.6) + line(0, -3, 0, -18, RED, 1.2) + star(0, -28.4, 4.4, RED)
    rack = "M-4 3C-9 0 -16 0 -20 -7C-22 -12 -21 -16 -19 -19M-16 -2C-19 -3 -24 -3 -26 -7M-10 0C-12 -5 -12 -10 -10 -14"
    out += "".join(g(path(rack, "none", stroke=c, sw=w, cap="round"), s=s, sy=1) for c, w in (("#3a2414", 3.2), ("#c49a5a", 1.7)) for s in (1, -1))
    out += path("M-7 2C-4 -1 4 -1 7 2C8 8 6 14 5 20C10 24 13 28 13 31C5 34 -5 34 -13 31C-13 28 -10 24 -5 20C-6 14 -8 8 -7 2Z", "#8a5a34", stroke="#3a2414", sw=.9) + both(path("M7 4C11 1 15 1 18 3C15 7 11 8 7 7Z", "#8a5a34", stroke="#3a2414", sw=.7) + circle(3.6, 7, 1.2, INK)) + path("M-3 16C-2 14 2 14 3 16L0 19Z", INK)
    return out + "".join(lab(x, y, c, 9, "#d9b04a", None, OLDSERIF, "700", rotate=r) for c, x, y, r in (("B", -27, 6, -80), ("P", -19, 24, -42), ("O", 19, 24, 42), ("E", 27, 6, 80)))


org("Benevolent Protective Order of Elks", "WE", _elks, (41, 71, 1), "E L K S", 88, 217, 135, 26, 38.4, ink=RED, family=SLAB, weight="900")


def _shrine(c="#c8282a"):
    return path("M-28 -22C-26 -28 -20 -30 -16 -26L-13 -22C2 -18 18 -18 33 -23C28 -10 14 -5 -2 -8L-14 -12L-17 -8L-20 -14C-24 -14 -28 -16 -28 -22Z", c) + circle(-27, -27, 3.4, c) + path("M-3 -8C-2 -4 2 -2 5 -3L6 2C-2 3 -10 10 -12 18C-14 28 -6 34 4 34C15 34 23 27 22 17C21 10 16 5 11 3L12 -7C20 -3 28 6 28 18C28 33 17 42 4 42C-9 42 -21 33 -21 18C-21 6 -13 -4 -3 -8Z", c) + star(4, 20, 11.6, c)


org("Beni Kedem Temple", "BK", _shrine, (40, 72, 1), "BENI  KEDEM", 66, 232, 140, 24, 38.4, ink="#b82a2a", family=CONDENSED)


def _bowler():
    pin = path("M-5 -18C-5 -23 5 -23 5 -18C5 -13 2.6 -9 3.4 -4C5 4 9 10 9 20C9 28 6 34 4 37H-4C-6 34 -9 28 -9 20C-9 10 -5 4 -3.4 -4C-2.6 -9 -5 -13 -5 -18Z", WHITE, stroke=INK, sw=2.2) + path("M-3.2 -8.6H3.2L4.4 1.4H-4.4Z", "#e0502c", stroke=INK, sw=1.4)
    return g(pin, -14, -22, .92, rotate=-16) + g(pin, 16, -22, .92, rotate=16) + circle(2, 25, 26, INK) + "".join(circle(x, y, 2.7, WHITE) for x, y in ((-2, 14), (7, 14.6), (3, 22.6)))


org("WV Bowler's Association", "XX", _bowler, (43, 71, 1), "BOWLER", 96, 210, 137, 27, 38.4, family=SLAB, weight="900", fill="#22305a")


def _state_seal(words=("", ""), ring="#d79a2c", ink=INK, outer=None):
    """A seal: a farmer and a miner either side of a rock on green, in a lettered ring."""
    out = circle(0, 0, 21, "#f0c23a", stroke=INK, sw=1) + circle(0, 0, 14, WHITE, stroke=INK, sw=.8) + path("M-13.4 4C-6 1 6 1 13.4 4C12 11 6 14 0 14C-6 14 -12 11 -13.4 4Z", "#3f8a3a")
    man = circle(0, -8, 1.8, INK) + path("M-2.4 -6H2.4L3 1L1.8 8H-1.8L-3 1Z", INK)
    return out + g(man, -7, 0) + g(man, 7, 0) + path("M-4 6C-4 0 -2 -3 0 -3C2 -3 4 0 4 6Z", "#8a8a8a", stroke=INK, sw=.6) + ins.arc_text("STATE OF WEST VIRGINIA", 15.8, 0, 3.4, INK, span=250, family=SANS)


@wv("Certified Firefighter")
def certified(k):
    standard(k, None, bars=((6, 72), (230, 249)), band="#dc2430", name="#f0b428")
    k.add(g(clubs.ring("CERTIFIED", "FIREFIGHTER", 34, 24, "#e0a02c", "#e0a02c", INK, size=8.6, sw=1.4, body=_state_seal()), 45, 86, 1))
    dies_(k, k.number(4), 122, 279, 51, INK, s=6)
    pair(k, "CF", 85, 51, INK, s=3.6)
    tag(k, "Certified Firefighter", 74, 229, 139, 16.6, NAVY, OLDSERIF, "400")
    holes(k)


@wv("Contractors Association of WV")
def contractors(k):
    sheet(k, "", "#f4d81e")
    hat = path("M-34 22C-36 -8 -14 -26 6 -24C28 -22 36 -4 36 16C40 18 46 20 49 24C36 22 24 20 8 22C-8 24 -20 24 -34 22Z", "#f4d81e", stroke=INK, sw=2.6, join="round")
    hat += path("M-33 18C-14 14 14 14 35 16M12 -24C24 -14 26 2 25 15M22 -19C30 -10 32 4 31 14", "none", stroke=INK, sw=1.7) + path("M8 22C24 20 36 22 49 24C40 25 26 25 20 26Z", INK)
    hat += path("M-20 3C-20 -8 -4 -12 2 -6M-20 3C-18 9 -8 9 2 1C8 -5 14 -9 14 -2V8M-20 14H14", "none", stroke="#d8322c", sw=4.6, join="round") + path("M-20 3C-20 -8 -4 -12 2 -6M-20 3C-18 9 -8 9 2 1C8 -5 14 -9 14 -2V8", "none", stroke="#2f3f9a", sw=1.6, join="round")
    k.add(g(hat, 54, 58, .98), lab(58, 105.6, "HARD", 33, INK, 88, "Impact,'Arial Black',sans-serif", "900"), lab(58, 122.6, "AT WORK", 20, INK, 88, "Impact,'Arial Black',sans-serif", "900"))
    printed(k, INK, 78, 222, 29)
    dies_(k, k.number(4), 119, 251, 47, INK, s=6.8)
    pair(k, "CA", 258, 47, INK, flat=True, w=27)
    tag(k, "Contractors Association", 73, 226, 139, 12, INK, "'Arial Black',Arial,sans-serif", "900")
    holes(k)


def _deputy():
    star6 = "".join(circle(*pol(21, a), 2, WHITE, stroke=INK, sw=.8) for a in range(0, 360, 60)) + star(0, 0, 20, WHITE, .577, points=6, stroke=INK, sw=1)
    body = star6 + circle(0, 0, 9.4, WHITE, stroke=INK, sw=1) + ins.arc_text("SHERIFF'S", 6.2, 0, 2.8, INK, span=170, family=SANS) + path("M-4 -2C-3 4 3 4 4 -2C2 -5 -2 -5 -4 -2Z", INK) + lab(0, -11, "DEPUTY", 3.6, INK, 11, SANS)
    return clubs.ring("WEST VIRGINIA", "DEPUTY SHERIFF", 36, 25.6, WHITE, INK, INK, size=7.6, sw=1.6, body=body, dots=True)


def _deputy_tag(k):
    k.over(lab(150, 119.6, "Protecting Mountaineers", 15.6, "#2a2a30", 148, BLACKLETTER, "400") + lab(148, 138.4, "Since 1863", 15.6, "#2a2a30", 74, BLACKLETTER, "400"))


org("Deputy Sheriffs Association", "DS", _deputy, (39, 71, 1), y=38.2, extra=_deputy_tag, fill="#22306a")


@wv("Distinguished Medal of Valor")
def valor(k):
    sheet(k, "", "#2a3f86")
    sun = "".join(g(poly([(0, -30), (3.4, -16), (-3.4, -16)], "#c98a2a", stroke="#6a4414", sw=.6), rotate=a) for a in range(0, 360, 30)) + star(0, 0, 25, "#d9a03a", .62, points=8, stroke="#6a4414", sw=.8) + circle(0, 0, 13.6, "#b87a24", stroke="#6a4414", sw=1) + circle(0, 0, 9.6, "#8a5a1c", stroke="#f0cc7a", sw=.8) + state(0, 0, 13, "#f0cc7a")
    k.add(poly([(243, 34), (252, 34), (266, 58), (259, 62)], "#e0952c", stroke="#7a4c14", sw=.7), poly([(285, 34), (276, 34), (262, 58), (269, 62)], "#f0b04a", stroke="#7a4c14", sw=.7), g(sun, 264, 86, .98))
    printed(k, "#c9d2e6", 82, 219, 30, size=26)
    dies_(k, k.number(4), 70, 199, 44, "#dfe6f2", h=62, s=6, ratio=.76)
    pair(k, "MV", 35, 44, "#dfe6f2", h=62, s=4.6)
    tag(k, "MEDAL OF VALOR", 82, 217, 139.4, 15.6, "#c9d2e6")
    k.over("".join(circle(x, y, 2.6, WHITE) for x, y in ((63, 16), (238, 16), (63, 135), (238, 135))))


@wv("Emergency Medical Services")
def ems(k):
    k.face = "#fafafa"
    k.add(clip(k, PANEL, rect(0, 114, 300, 40, "#ee7c26")), g(motifs.star_of_life("#1f62b0", WHITE), 11, 38, .92))
    struck(k)
    dies_(k, k.number(4), 125, 281, 39.4)
    pair(k, "ES", 87, 39.4)
    k.over(lab(150, 128, "EMERGENCY  MEDICAL", 14.6, INK, 165, SANS, "700") + lab(145, 143.6, "SERVICES", 14.6, INK, 74, SANS, "700"))
    holes(k)


def _pha_rules(k):
    for y in (115, 141.6):
        k.over(rect(68, y, 163, 1.7, "#4a2a72"), rect(68, y + 2.4, 163, 1.7, "#c9984a"))


org("F. & A.M. P.H.A.", "GL", lambda: badges_compass("#c9925a", "#4a2a72"), (40, 71, 1), "F. & A.M. P.H.A.", 71, 229, 138, 21, 39.4, ink="#4a2a72", family="'Arial Black',Arial,sans-serif", weight="900", style="italic", extra=_pha_rules)


def _tools_cross(fill, ink, edge=None, dot=WHITE):
    """A firefighters' cross with a helmet in the middle and a tool on each arm."""
    out = clubs.fire_union(fill, ink, fill, ("", "", "", ""), ink, "", edge, 1.2, pointed=False)
    helm = path("M-9 3C-9 -6 -3 -9 2 -9C8 -8 11 -3 11 2L14 5C6 7 -6 7 -13 5Z", dot, stroke=ink, sw=1) + path("M-3 3C-3 -3 -1 -7 2 -9M4 3C5 -2 4 -6 2 -9", "none", stroke=ink, sw=.8)
    tools = path("M-8 -23C-4 -26 6 -27 9 -22L5 -21C2 -23 -2 -22 -8 -19Z", dot, stroke=ink, sw=.7) + path("M21 -6H25V6H21ZM19 -4H27M19 0H27M19 4H27", "none", stroke=dot, sw=1.4) + path("M-26 5V-3C-26 -7 -20 -7 -20 -3V5ZM-28 5H-18M-28 0H-18", dot, stroke=ink, sw=.6)
    return out + helm + tools + path("M-5 26C-9 20 -3 19 -4 15C1 17 0 21 2 22C4 20 3 18 4 17C8 21 7 25 4 27Z", dot, stroke=ink, sw=.6)


org("Fire Fighter", "FF", lambda: _tools_cross("#f29a2c", "#d8302c", dot="#f8c86a"), (42, 73, 1.12), "Fire Fighter", 76, 227, 135, 22, 50, left=True, family=SCRIPT, weight="700", style="italic", ink="#d8302c")


def _fop():
    """A blue lodge star on a gold disc."""
    out = circle(0, 0, 31, "#f2c42a", stroke=NAVY, sw=1.4) + circle(0, 0, 27.6, "none", stroke=NAVY, sw=.8) + star(0, 0, 27, "#f2c42a", .42, stroke=NAVY, sw=2.4) + star(0, 0, 21, "none", .42, stroke=NAVY, sw=.9)
    out += circle(0, 1, 9.4, "#f2c42a", stroke=NAVY, sw=1.4) + path("M-5 -3H5V2C5 6 2 8 0 9C-2 8 -5 6 -5 2Z", NAVY) + circle(-2, 0, 1.1, "#f2c42a") + circle(2, 0, 1.1, "#f2c42a") + path("M-6 -5C-3 -8 3 -8 6 -5Z", NAVY)
    out += lab(-13, 4, "F", 7, NAVY, None, SANS, "800") + lab(0, -11, "O", 7, NAVY, None, SANS, "800") + lab(13, 4, "P", 7, NAVY, None, SANS, "800")
    return out + ins.arc_text("MEM", 21.6, -36, 5.4, NAVY, span=32, family=SANS) + ins.arc_text("BER", 21.6, 36, 5.4, NAVY, span=32, family=SANS)


def _fop_box(k):
    box(k, NAVY, 66, 229, 122.4, 20)


org("Fraternal Order of Police", "LE", _fop, (38, 79, 1), "FRATERNAL ORDER OF POLICE", 70, 225, 137, 12, 48, ink="#e8b83a", extra=_fop_box)


@wv("Gas & Oil Association of WV")
def gas(k):
    land = path("M0 60C40 52 70 74 110 66C160 56 220 54 300 62V150H0Z", "#c3dbf2") + path("M0 78C50 66 110 86 160 78C210 68 260 70 300 76V150H0Z", "#9cc7de") + path("M0 100C60 96 120 108 180 98C230 92 270 96 300 100V150H0Z", "#cfeade") + path("M80 150C96 126 84 116 110 104C140 92 200 96 300 84V150Z", "#a9dcc4") + path("M84 150C98 128 92 118 112 106C130 98 160 96 190 94C150 102 124 108 118 122C114 134 124 142 128 150Z", "#8fd0dc")
    k.face = "#fdfdfd"
    k.add(clip(k, "M4 4H296V146H4Z", rect(0, 0, 300, 150, k.lin([(0, "#ffffff"), (.45, "#ffffff"), (1, "#eef8f4")])) + land))
    flame = path("M4 -44C10 -34 14 -28 8 -18C2 -8 -20 0 -20 18C-20 32 -8 42 6 42C20 42 24 30 20 20C18 12 10 10 8 2C6 -4 14 -10 14 -20C14 -30 8 -38 4 -44Z", k.lin([(0, "#e8e03a"), (.3, "#4fb8d8"), (.6, "#1f78c8"), (1, "#1c4a9a")]), stroke="#1c4a9a", sw=.8) + path("M2 8C-8 14 -12 22 -6 32C-2 38 8 38 12 32C16 24 6 20 2 8Z", "#bfe6f6") + path("M8 -28C10 -20 4 -12 -4 -6", "none", stroke="#eaf8fc", sw=2.4)
    k.add(g(flame, 48, 82, 1))
    printed(k, "#1c3f7a", 71, 227, 33.4, size=28)
    dies_(k, k.number(4), 138, 274, 49.6, INK, h=61, s=7.4)
    pair(k, "GO", 102, 49.6, INK, w=18, h=61, s=5)
    tag(k, "Natural Gas - Leading Our Future", 78, 225, 138, 11.6, "#1c3f7a", SANS, "700", "italic")


@wv("Hoops Family Children's Hospital")
def hoops(k):
    cols = ("#d8392e", "#e8902c", "#e8c83a", "#4aa04a", "#3a8ac8", "#8a4aa8")
    cloud = "".join(ellipse(x, y, a, b, WHITE, .75) for x, y, a, b in ((24, 22, 16, 5), (34, 18, 10, 6), (262, 24, 20, 5), (252, 19, 10, 6)))
    hill = path("M0 134C50 112 130 104 210 120C250 128 280 122 300 114V150H0Z", "#5cb85a") + path("M60 128C110 112 160 114 210 124", "none", stroke="#8ad07a", sw=5, opacity=.7)
    trees = "".join(circle(x, y, r, c) + rect(x - 1, y + r - 1, 2, 8, "#7a5a34") for x, y, r, c in ((22, 126, 8, "#e0702c"), (202, 112, 12.6, "#4aa84a"), (252, 108, 8.4, "#d85a2c"), (283, 107, 6, "#e8902c"), (272, 112, 5, "#4a9a4a")))

    def kid(x, y, c, h):
        return circle(x, y, 2.8, "#e0a880") + path(f"M{x - 3} {y - 1}C{x - 3} {y - 5} {x + 3} {y - 5} {x + 3} {y - 1}Z", h) + path(f"M{x - 2.4} {y + 3}H{x + 2.4}L{x + 3} {y + 9}H{x - 3}Z", c) + path(f"M{x - 1.6} {y + 9}V{y + 13}M{x + 1.6} {y + 9}V{y + 13}M{x - 2.4} {y + 4}L{x - 6} {y + 2}M{x + 2.4} {y + 4}L{x + 6} {y + 2}", "none", stroke="#3a3a4a", sw=1.2)
    kids = kid(44, 122, "#3a8ac8", "#4a2a1c") + kid(268, 98, "#d8392e", "#1c1a1c") + kid(218, 126, "#e8c83a", "#7a4a1c") + kid(60, 126, "#8a4aa8", "#c88a3a")
    sheet(k, cloud + hill + trees + kids, k.lin([(0, "#a9cfd4"), (.6, "#c5dcd2"), (1, "#a8d09a")]))
    arms = "".join(g(path("M-7 -26H7V-14C7 -11 5 -9 3 -8L0 -3L-3 -8C-5 -9 -7 -11 -7 -14Z", c, stroke=WHITE, sw=1.4) + circle(0, -20, 3, WHITE) + path("M-4 -10C-4 -16 4 -16 4 -10Z", WHITE), rotate=a) for a, c in ((0, "#d8392e"), (90, "#8a4aa8"), (180, "#e8b02c"), (270, "#2f8ac8")))
    fill = "".join(g(rect(4, -26, 20, 20, c, rx=3), rotate=a) for a, c in ((0, "#8a3f9a"), (90, "#e8c02c"), (180, "#3a9ad0"), (270, "#d8392e")))
    k.add(g(circle(0, 0, 36, WHITE, .55) + g(fill, s=.86) + g(arms, s=.86) + ins.arc_text("HOOPS FAMILY CHILDREN'S HOSPITAL", 29.4, 0, 4.9, "#1c5a3a", span=230, family=SANS) + ins.arc_text("CABELL HUNTINGTON HOSPITAL", 29.4, 180, 4.1, "#1c5a3a", span=108, family=SANS, inside=True), 53, 73, .98))
    for i, ch in enumerate("WEST VIRGINIA"):
        if ch != " ":
            k.over(lab(round(80 + i * 11.6, 1), 27, ch, 17, cols[i % 6], 10.4 if ch != "I" else 3.4, SANS, "700", stroke=WHITE, sw=1))
    k.over(path("M72 16C74 12 78 13 79 18M226 26C230 29 235 27 236 22", "none", stroke="#d8392e", sw=1.5, cap="round"))
    dies_(k, "0250", 104, 228, 45, "#2a3a72", h=62, s=6)
    pair(k, "CH", 235, 45, "#2a3a72", w=22, h=62, s=4.4)
    k.over(lab(150, 139, "Right Size Care", 15, "#e0702c", 108, "'Comic Sans MS','Marker Felt',sans-serif", "700", stroke=WHITE, sw=1))


org("Knights of Columbus", "KC", lambda: badges.kc_emblem("#c9a04a", "#24305f", "#c8322c", WHITE), (43, 73, .96), "KNIGHTS OF COLUMBUS", 78, 222, 139, 15.4, 50, ink="#d8302c", name=INK, family=CONDENSED)


def _postmasters():
    body = path("M-13 -9L10 -13L14 9L-8 14Z", WHITE, stroke="#2f4a9a", sw=1.2) + path("M-13 -9C-16 -4 -13 11 -8 14M10 -13C15 -11 17 5 14 9", "none", stroke="#2f4a9a", sw=1.2) + lab(1, 3, "U.S.M.", 6.4, "#2f4a9a", 16, SANS, "800", rotate=-10)
    flag = g(ins.wave(0, 0, 24, 13, .1, .5, 1), -14, -17, rotate=-6)
    return clubs.ring("NATIONAL LEAGUE OF POSTMASTERS", "OF THE UNITED STATES", 33, 23, WHITE, WHITE, "#2f4a9a", "#d84a3a", size=4.8, sw=1.6, spans=(210, 116), body=flag + body) + circle(0, 0, 33, "none", stroke="#d84a3a", sw=2.2)


org("League of Postmasters", "PM", _postmasters, (39.6, 77, 1), "Postmaster", 72, 223, 142, 25, 50, ink="#d8302c", family=OLDSERIF)


@wv("Lions International")
def lions(k):
    standard(k, None, bars=((6, 78), (217, 247)))
    k.add(g(clubs.lions("#d9b43a", "#24408a"), 52, 84, 1.02))
    dies_(k, k.number(4), 104, 229, 51, "#2a4a8a", s=5.6)
    pair(k, "LC", 239, 51, "#2a4a8a", w=25, s=3.6)
    box(k, NAVY, 77, 222, 125, 19)
    tag(k, "WE SERVE", 105, 197, 140.4, 16.6, "#f0c83a", OLDSERIF)
    holes(k)


org("Osiris Shriner", "OS", lambda: badges.scimitar("#d8302c", "#8a3030", "#c9a03c", "#3a2414", "#c9a03c"), (40, 75, 1.08), "OSIRIS SHRINER", 68, 233, 138, 20, 40, ink="#c8302c", family=CONDENSED)


def _iaff():
    flags = g(ins.wave(0, 0, 26, 16, .13, .6, .9), -34, -42, rotate=-10) + line(-7, -46, -2, -22, INK, 1.4) + path("M6 -44C14 -47 20 -41 31 -43L29 -25C21 -24 15 -29 4 -25Z", "#8a6a3a", stroke="#3a2a14", sw=.8) + line(5, -46, 1, -22, INK, 1.4) + state(18, -35, 9, "#3a4a72")
    return flags + g(clubs.fire_union("#d42a32", NAVY, "#d42a32", ("F", "A", "", "I"), NAVY, "F", None, 1.3, ring_words="INTERNATIONAL ASSOCIATION OF FIRE FIGHTERS", size=9, family=SANS, pointed=False, foot=("AFL-CIO", "CLC")), 0, 10, 1.02)


org("Professional Firefighter", "PF", _iaff, (43, 72, 1), "Professional Firefighter", 66, 232, 138, 19, 48, ink="#d8302c", family=CONDENSED)


def _bus():
    body = g(path("M-15 -4L6 -9L15 -4V5L-9 8L-15 4Z", "#2f5a9a", stroke=INK, sw=1) + path("M-13 -3L4 -7V-1L-13 2Z", WHITE) + circle(-9, 7, 2.6, INK) + circle(9, 4, 2.6, INK), -3, -2) + state(8, -8, 26, "none", stroke=INK, sw=1.4) + lab(0, 14, "We Drive for Excellence", 4.6, INK, 34, SCRIPT, "700", style="italic")
    return clubs.ring("WEST VIRGINIA PUPIL", "TRANSPORTATION", 31.6, 21.6, "#f0a82c", WHITE, "#22305a", size=6.6, sw=1.7, body=body, spans=(176, 120))


def _navy_box(x0, x1, y=122, h=21, c=NAVY):
    return lambda k: box(k, c, x0, x1, y, h)


org("Pupil Transportation", "PT", _bus, (42, 76, 1), "PUPIL TRANSPORTATION", 74, 224, 138, 12.4, 40, ink="#f0b83a", extra=_navy_box(69, 229))

org("Rotary International", "RI", lambda: motifs.gear_wheel("#c9a64a", "#2f4a8a"), (40, 78, .9), "Rotary", 92, 207, 135, 30, 40, family=OLDSERIF)


@wv("Volunteer Firefighter")
def volunteer(k):
    k.face = "#fafafa"
    k.add(clip(k, PANEL, rect(0, 116, 300, 40, "#d3222a")), g(_tools_cross("#d3222a", WHITE, "#d3222a", "#f6d8d6"), 45, 74, 1.16))
    struck(k, INK)
    dies_(k, k.number(4), 121, 278, 43, INK)
    pair(k, "VF", 84, 43, INK, s=4)
    tag(k, "Volunteer Fire Fighter", 69, 231, 136.4, 17.6, WHITE, OLDSERIF, style="italic")
    holes(k)


@wv("West Virginia Realtors Association")
def realtors(k):
    sheet(k, "", "#1d2558")
    k.add(rect(23, 46, 44, 44, "#dfe4ee"), path("M31 52H49C58 52 60 57 60 62C60 68 57 71 52 72L62 84H52L44 73H40V84H31ZM40 58V67H47C50 67 51 65 51 62.4C51 60 50 58 47 58Z", "#1d2558"), lab(45, 100, "REALTOR", 9, "#dfe4ee", 47, SANS, "400"))
    k.over(lab(150, 28, "WEST VIRGINIA", 18, "#dfe4ee", 146, SANS, "400") + path("M75 16C77 13 81 13 82 17M224 27C229 30 234 28 236 23", "none", stroke="#dfe4ee", sw=1.3, cap="round"))
    dies_(k, k.number(4), 138, 269, 50, "#e6ebf4", h=62, s=6)
    pair(k, "RE", 105, 50, "#e6ebf4", w=25, h=62, s=4.6)
    tag(k, "ASSOCIATION OF REALTORS", 78, 224, 135, 9.4, "#dfe4ee")
    k.over("".join(circle(x, y, 2.6, WHITE) for x, y in ((63, 17), (238, 17), (63, 132), (238, 132))))


@wv("Wounded in the Line of Duty")
def wounded(k):
    k.face = "#fafafa"
    ghost = "".join(g(badges.police_shield("#c3c4c8", "#eeeef0"), x, y, 1.15) for x, y in ((118, 50), (182, 50), (118, 104), (182, 104)))
    k.add(ghost)
    s = circle(0, 0, 25, "#f0dc8a", stroke=INK, sw=1) + g(_state_seal(), s=1.16)
    k.add(g(s + ins.arc_text("LAW ENFORCEMENT", 28.4, 0, 7.6, INK, span=196, family=SANS) + ins.arc_text("PURPLE HEART", 28.2, 180, 7.6, "#6a3a9a", span=132, family=OLDSERIF, inside=True), 41, 79, .98))
    struck(k, INK)
    dies_(k, k.number(3), 121, 214, 54, INK, s=7)
    pair(k, "LE", 86, 54, INK, w=27)
    k.over(g(crossed_flags(), 226, 56, .86))
    tag(k, "Wounded in the Line of Duty", 73, 226, 136, 13, INK, OLDSERIF)
    holes(k)


def _chiro():
    body = path("M0 -16V16", "none", stroke="#a8743a", sw=2) + path("M-7 14C6 10 7 4 0 0C-7 -4 -6 -10 0 -12M7 14C-6 10 -7 4 0 0C7 -4 6 -10 0 -12", "none", stroke="#8a5a2a", sw=1.8) + both(path("M1 -11C6 -16 13 -16 19 -12C15 -11 14 -9 11 -8.6C8 -8 4 -8 1 -9Z", "#c98a4a", stroke="#6a4420", sw=.7)) + circle(0, -16, 3, "#c98a4a", stroke="#6a4420", sw=.7)
    return clubs.ring("WEST VIRGINIA", "CHIROPRACTIC SOCIETY", 31, 22, "#dba96a", WHITE, "#2f4a8a", size=6.4, sw=1.3, body=body, spans=(120, 190))


def _double(c, x0, x1, top, low, sw=1.8):
    return lambda k: rules(k, c, x0, x1, top, low, sw)


org("WV Chiropractic Society", "DC", _chiro, (40, 71, 1), "CHIROPRACTIC", 75, 223, 139, 24, 49, extra=_double(NAVY, 74, 225, 117, 142.6), family="Impact,'Arial Black',sans-serif", weight="400")


def _dancers(c="#a82a24"):
    """A couple dancing, in silhouette: a tall man and a woman in a full skirt."""
    man = circle(-13, -43, 7.2, c) + path("M-22 -33C-16 -36 -8 -36 -4 -32C2 -28 8 -26 14 -28L15 -23C8 -20 0 -21 -4 -24L-5 -2C-3 14 -4 30 -7 46L-10 52H-17L-14 44C-14 30 -14 18 -14 10C-17 22 -20 34 -21 46L-24 53H-31L-28 44C-27 28 -26 12 -25 0C-26 -12 -27 -24 -22 -33Z", c)
    woman = circle(15, -38, 6.8, c) + circle(20, -44, 4, c) + path("M10 -30C15 -32 20 -31 23 -27C25 -20 22 -14 20 -9C28 -3 38 6 42 16C38 20 32 18 28 22C24 18 20 24 16 21C12 23 8 18 4 20C2 10 5 0 10 -8C8 -14 7 -24 10 -30Z", c) + path("M23 -26C28 -22 31 -16 28 -10L24 -8L25 -13C25 -17 22 -20 20 -21ZM10 20C10 30 8 38 5 44L1 48H8L13 38L16 21ZM20 21C22 30 22 38 20 46L18 50H26L26 40L26 22Z", c)
    return man + woman


org("WV Square and Round Dance Federation", "SD", _dancers, (40, 73, .88), "SQUARE - ROUND - CLOG", 69, 227, 142, 12.4, 44, ink="#c8302c", dx=-2, lx=248)


# ------------------------------------------------------------------ colleges

def _alderson():
    return lab(-1, 3, "AB", 46, NAVY, 54, OLDSERIF, "400", style="italic") + lab(1, 14.6, "ALDERSON", 9.6, NAVY, 58, SANS, "400") + lab(1, 25, "BROADDUS", 9.6, NAVY, 59, SANS, "400") + rect(-29, 27.6, 60, .8, NAVY) + lab(1, 37, "COLLEGE", 8.6, NAVY, 58, SANS, "400", ls=1)


org("Alderson-Broaddus College", "AB", _alderson, (36, 70, 1), "Alderson-Broaddus College", 72, 226, 142, 19, 48, family=CONDENSED, fill="#22335f")


def _lion(c="#7a1f3f", w=WHITE):
    """A mountain lion's head snarling to the right."""
    out = path("M-35 10C-37 -2 -31 -12 -24 -17C-27 -24 -22 -29 -16 -27C-12 -25 -10 -22 -8 -19C0 -23 11 -21 18 -15C24 -12 31 -9 33 -4C33 0 30 3 26 3C27 6 26 8 24 10L23 18C22 26 17 31 10 30C4 29 1 25 -2 20C-6 27 -12 30 -18 30C-26 26 -33 20 -35 10Z", c)
    out += path("M12 2C17 3 23 3 27 2C25 7 24 12 22 18C18 20 13 17 11 12C10 8 10 5 12 2Z", "#f0d2d8") + path("M25.6 2.6L23.6 9.4L21 3ZM17 3.4L15.4 7.6L13.4 3ZM14 19L15.4 12.6L18 19.6ZM21 19L21.6 14L23 18Z", w)
    out += path("M27 -8C30 -8 33 -6 32 -3C30 -1 27 -2 25 -4Z", c, stroke=w, sw=1)
    out += path("M9 -10C13 -11 17 -9 19 -6C15 -5 11 -6 9 -10Z", w) + circle(14.6, -7.6, 1.3, c)
    out += path("M-21 -23C-18 -22 -16 -19 -15 -16M4 -16C10 -16 16 -14 21 -10M12 -1C17 -3 22 -2 27 0M-4 -13C0 -11 4 -7 6 -2C7 4 6 10 8 15M-12 -12C-8 -8 -5 -3 -4 3M-21 -8C-16 -5 -12 0 -10 6M-29 -2C-23 0 -18 4 -15 10M-31 9C-25 10 -20 13 -16 18M-24 20C-19 20 -14 21 -9 19M8 21C11 26 15 27 19 24", "none", stroke=w, sw=1.7, cap="round")
    return out + path("M20 1L38 -4M21 2.6L38 3M20 4L36 9", "none", stroke=c, sw=.9)


org("Concord College", "CC", _lion, (40, 75, .98), "Concord College", 79, 222, 137, 17.4, 38, ink="#7a1f3f", family=OLDSERIF, extra=_double("#7a1f3f", 66, 234, 117.6, 140.6))


@wv("Davis and Elkins")
def davis(k):
    ridge = path("M0 104C40 92 90 98 140 90C190 86 240 94 300 86V150H0Z", "#d9925a", .75) + path("M0 112C60 98 120 108 180 100C230 96 270 104 300 98V150H0Z", "#8a6a44", .9) + path("M0 108C20 100 30 112 60 112C100 116 200 122 300 108V150H0Z", "#1f1c16") + "".join(circle(x, y, r, "#24241a") for x, y, r in ((8, 108, 9), (22, 112, 8), (40, 116, 9), (62, 120, 7), (282, 112, 9), (296, 106, 9), (264, 118, 8)))
    sheet(k, ellipse(120, 26, 60, 40, "#fdf0b0", .5) + ridge, k.lin([(0, "#f0bc3a"), (.5, "#f4c84a"), (1, "#d98a34")]))
    s = clubs.ring("Davis & Elkins College", "FOUNDED 1904", 36, 25, "#d3242c", WHITE, WHITE, INK, size=7.6, sw=1.3, spans=(224, 84), family=OLDSERIF, weight="700") + lab(-10, 8, "D", 25, INK, 19, OLDSERIF) + lab(12, 8, "E", 25, INK, 17, OLDSERIF) + lab(1, 10, "&", 32, "#d3242c", 24, OLDSERIF)
    k.add(g(s, 48.6, 77, 1))
    printed(k, INK, 75, 224, 30)
    dies_(k, k.number(4), 103, 228, 47, INK, s=6)
    pair(k, "DE", 236, 47, INK, w=25, s=4)
    tag(k, "Davis&Elkins", 84, 215, 137, 21, WHITE, OLDSERIF, stroke=INK, sw=1.6)
    holes(k)


@wv("Marshall University")
def marshall(k):
    k.face = "#fafafa"
    gr = "#2f9a4a"
    k.add(clip(k, PANEL, path("M0 122C20 116 40 126 70 122C100 118 130 122 170 121C200 122 230 116 262 118C276 120 288 116 300 118V150H0Z", gr)))
    bison = path("M0 20C6 14 16 14 24 18C32 22 38 22 44 26C46 34 40 40 42 46C48 48 56 40 57 28C58 20 56 14 52 9C62 16 67 30 64 42C61 54 52 60 44 62C48 68 50 72 48 76C44 74 40 74 36 72C40 80 42 86 40 92C36 88 32 86 28 84C30 94 32 102 28 112C26 122 18 132 10 140L0 144Z", WHITE, stroke=INK, sw=3, join="round")
    bison += path("M30 60C34 58 38 60 40 62C36 66 31 66 28 64Z", gr, stroke=INK, sw=1.6) + path("M22 52C28 50 34 52 38 56M8 112C14 108 22 110 24 116C20 122 12 122 8 118ZM6 30C12 26 18 28 22 32M2 42C8 40 14 42 16 46M22 74C24 84 22 92 18 98M10 60C12 70 12 78 8 86M0 128C6 132 12 130 16 126", "none", stroke=INK, sw=2.6, cap="round") + path("M9 113C13 110 20 111 22 116C18 120 12 120 9 117Z", INK)
    k.add(clip(k, PANEL, g(bison, 4, 5, .92)))
    k.add(path("M68 56H78L85 67L92 56H102V63H99V81H102V88H89V81H91.6V71L85 81L78.4 71V81H81V88H68V81H71V63H68Z", gr, stroke=INK, sw=1.2, join="round"), rect(62, 68.6, 46, 8, INK), lab(85, 75.4, "MARSHALL", 7, WHITE, 40, OLDSERIF))
    printed(k, INK, 78, 224, 30)
    dies_(k, k.number(4), 118, 249, 41, INK, s=6.6)
    pair(k, "MU", 259, 41, INK, flat=True, w=29)
    tag(k, "MARSHALL UNIVERSITY", 70, 229, 136.6, 11, WHITE, SLAB)
    holes(k)


def _puma(c="#2f3a8a", w=WHITE):
    """A cat's face from the front in one heavy line, shaded eyes."""
    half = path("M0 -30C8 -30 14 -28 18 -24C22 -32 30 -32 32 -26C34 -18 30 -10 28 -4C28 6 24 14 20 20C18 28 12 36 0 38Z", w) + path("M0 -30C8 -30 14 -28 18 -24", "none", stroke=c, sw=4) + path("M18 -24C22 -32 30 -32 32 -26C34 -18 30 -10 28 -4C28 6 24 14 20 20C18 28 12 36 0 38", "none", stroke=c, sw=4, join="round") + path("M6 -4C12 -8 20 -8 25 -4C22 4 14 6 8 4C7 10 8 14 10 20L4 14C2 8 3 2 6 -4Z", c) + path("M0 18H7C6 24 3 26 0 27ZM0 27C4 32 10 31 14 28C12 33 6 35 0 34Z", c)
    return both(half)


org("Penn State Alumni", "PS", _puma, (43.6, 74, .98), "PENN STATE ALUMNI", 74, 229, 138, 16, 48, family=CONDENSED, fill="#2a2f7a")


def _vt():
    c = "#8f2a3a"
    return varsity.word("VT", -32, -18, 64, 38, c, "#c9824a", 8.6, 1.4) + lab(0, 38, "HOKIES", 17, c, 54, OLDSERIF, "400")


org("Virginia Tech", "VT", _vt, (37, 58, 1), "VIRGINIA TECH", 65, 222, 138.6, 23, 46, family=OLDSERIF, weight="400", ink="#a02f38", extra=_double("#a02f38", 63, 225, 118.6, 141.6, 1.2), lx=252, dx=2)

org("Wesleyan College", "WC", lambda: varsity.paw("#ec5a2a", NAVY), (41, 74, .84), "Wesleyan College", 74, 228, 139, 19, 40, family=OLDSERIF, weight="900", extra=_double("#e8562a", 63, 239, 114.8, 143, 1.9), fill="#1f2f55")


def _state_tower():
    gd = "#c98f3a"
    body = path("M-7 18V-12L-4 -16H4L7 -12V18Z", gd, stroke=INK, sw=.8) + "".join(rect(x, y, 2, 4, INK) for x in (-4.6, -1, 2.6) for y in (-10, -3, 4, 11)) + path("M-16 18V8H-7V18ZM7 18V6H17V18Z", gd, stroke=INK, sw=.8) + rect(-18, 18, 36, 2, gd)
    return circle(0, 0, 36, gd) + clubs.ring("West Virginia State College", "A Land-Grant Institution", 33.6, 22.6, INK, INK, gd, gd, size=6.4, sw=1, spans=(196, 142), family=OLDSERIF, weight="700", body=body)


org("West Virginia State College", "SC", _state_tower, (41, 77, 1), "WEST VIRGINIA STATE COLLEGE", 74, 227, 141, 13, 50, ink="#3a2a1a", weight="400", extra=_navy_box(68, 232, 128.4, 16, "#c98f3a"))


def _wvu():
    """The school's initials in plain block letters."""
    return varsity.word("WV", -31, -24, 60, 40, "#1f2a63", "#c98f2c", 8.4, 1.8)


org("West Virginia University", "WV", _wvu, (41, 76, 1), "WVU Mountaineers", 69, 232, 135, 18, 48, family=SLAB, weight="900", ink="#22284f", extra=_navy_box(66, 234, 117.6, 21, "#d29a34"))


def _tech():
    return rect(-34, -26, 68, 53, "#f3bb2c") + path("M-34 -26H16L8 -15H-6L-15 18H-8L-11 27H-34V20H-26L-16 -14H-34Z", NAVY) + lab(20, -11, "WV", 13, NAVY, 20, SANS, "800", style="italic") + lab(10, 4.6, "TECH", 13, NAVY, 34, SANS, "800", style="italic")


org("WV Tech", "WT", _tech, (39, 76, .94), "TECH", 123, 183, 138, 20, 40, family=SLAB, ink=WHITE, extra=_navy_box(109, 197, 119.6, 23))
