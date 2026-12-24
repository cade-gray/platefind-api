"""New York's specialty plates: the shared Excelsior-era sheet (a navy band that
bows down at the edges, the name in gold, gold hairlines), plus the military,
veteran, first responder and professional plates. Drawn against the DMV's
picture and professional plate galleries (dmv.ny.gov/plates, Dec 2026).

Other New York plates are in ny_sports, ny_orgs and ny_scenes and build on the
helpers here: frame(), num(), side(), tag() and at()."""

import math

import badges
import clubs
import dies
import honors as hon
import insignia as ins
import mascots
import medals
import motifs
import ok_art
from build_plate_svgs import STATE_SHAPES
from clubs import both, pol
from kit import CONDENSED, OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, poly, rect, star
from lettering import lab

NY = "New York"
NAVY, GOLD, WHITE, INK, RED = "#022b5b", "#f6ac34", "#ffffff", "#1a1a1d", "#e3202c"
WIDE = "'Arial Black','Helvetica Neue',Arial,sans-serif"
IMPACT = "Impact,'Arial Narrow Bold','Arial Narrow',sans-serif"
HEAD = "'Friz Quadrata','ITC Friz Quadrata','Palatino Linotype',Palatino,Georgia,serif"
BLACKLETTER = "'Old English Text MT','UnifrakturMaguntia','Lucida Blackletter','Apple Chancery',serif"
BODY = "M2 42.4C60 35 110 33.6 150 33.6C190 33.6 240 35 298 42.4V142H2Z"
CX, CY = 57, 83


def ny(design):
    return drawn(NY, design)


def clip(k, body, d=BODY):
    i = k.id("c")
    k.defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
    return f'<g clip-path="url(#{i})">{body}</g>'


def slots(k, c="#9aa3b0"):
    k.over("".join(rect(x, y, 12.4, 6, "#eef0f3", rx=3, stroke=c, sw=.8) for x in (56, 230) for y in (12.4, 129.4)))


def frame(k, field=None, art="", band=NAVY, rule=GOLD, name=GOLD):
    """The state sheet: `field` is the colour under the serial, `art` a scene clipped to it."""
    k.face = band
    k.add(path(BODY, field or WHITE), clip(k, art) if art else "")
    k.add(path("M0 43.4C60 36 110 34.5 150 34.5C190 34.5 240 36 300 43.4", "none", stroke=WHITE, sw=2.4), path("M0 44.8C60 37.4 110 35.9 150 35.9C190 35.9 240 37.4 300 44.8", "none", stroke=rule, sw=1))
    k.add(rect(0, 141, 300, 2.4, WHITE), rect(0, 141, 300, 1, rule))
    k.over(lab(150, 30.6, "NEW YORK", 28, WHITE, 152, HEAD, "700", stroke=WHITE, sw=1.6), lab(150, 30.6, "NEW YORK", 28, name, 152, HEAD, "700", stroke=name, sw=.5))
    slots(k)


def num(k, chars, x0=104, x1=280, y=45.6, h=69, s=6.6, fill=NAVY, ratio=.8):
    k.over(dies.fit(chars, x0, x1, y, h, s, fill, ratio))


def side(k, letters, x, y0=46, y1=114, size=None, fill=NAVY, w=None):
    """Small bold letters stacked beside the number, spread from y0 to y1."""
    n = len(letters)
    size = size or (36 if n == 2 else 27 if n == 3 else 19)
    cap = size * .72
    step = (y1 - y0 - cap) / (n - 1)
    for i, c in enumerate(letters):
        k.over(lab(x, round(y0 + cap + i * step, 1), c, size, fill, w or round(size * (.26 if c == "I" else .8 if c in "MW" else .7), 1), SANS, "700", stroke=fill, sw=.9))


def tag(k, body, w, size=13.6, fill=NAVY, family=WIDE, weight="900", style=None, y=131.4, x=152, **kw):
    if family == CONDENSED and weight == "700":
        kw = {"stroke": fill, "sw": .55, **kw}
    k.over(lab(x, y, body, size, fill, w, family, weight, style=style, **kw))


def at(body, x=CX, y=CY, s=1.0, **kw):
    return g(body, x, y, s, **kw)


def oval(cx, cy, rx, ry, fill, **kw):
    return path(f"M{cx - rx} {cy}A{rx} {ry} 0 1 1 {cx + rx} {cy}A{rx} {ry} 0 1 1 {cx - rx} {cy}Z", fill, **kw)


def shape(cx, cy, w, fill, name=NY, **kw):
    """A state's outline, w wide, centred."""
    bw, bh, d = STATE_SHAPES[name]
    s = w / bw
    return g(path(d, fill, **kw), round(cx - w / 2, 2), round(cy - bh * s / 2, 2), round(s, 4))


def plate(design, suffix, art, line_=None, w=140, size=13.6, fill=NAVY, family=WIDE, weight="900", style=None, field=None, scene="", nums=3, x0=104, x1=280, where=(CX, CY, 1), y=131.4, ink=NAVY, **kw):
    """The usual plate: an emblem at the left, a six-character number, one line below."""
    @ny(design)
    def paint(k):
        frame(k, field(k) if callable(field) else field, scene(k) if callable(scene) else scene)
        pic = art(k) if callable(art) and art.__code__.co_varnames[:1] == ("k",) else art() if callable(art) else art
        k.add(at(pic, *where))
        num(k, k.number(nums) + (dies.letters(k.slug) if suffix is None else suffix), x0, x1, fill=ink)
        if line_:
            tag(k, line_, w, size, fill, family, weight, style, y=y, **kw)
    return paint


# ------------------------------------------------------------------ shared drawings

STARS = ((13, 52, 5.4), (30, 58, 5), (7, 67, 5), (22, 84, 5), (55, 86, 5), (13, 85, 5), (54, 59, 6), (45, 43, 4.4), (66, 50, 4), (88, 38, 4.6), (76, 62, 5.4), (100, 51, 5), (97, 67, 4.2), (107, 40, 5), (126, 43, 5), (117, 56, 4.4), (134, 60, 3.8), (107, 80, 4.2), (36, 100, 4), (6, 99, 4), (122, 74, 3.8), (143, 75, 3.6))


def flag(k):
    """A pale American flag rippling across the field."""
    red = k.lin([(0, "#e0262e"), (.3, "#f4a9a6"), (.62, "#f6bdb9"), (1, "#e2353a")], 0, 0, 1, 0)
    can = k.lin([(0, "#2a5bab"), (.32, "#7fa8d8"), (.6, "#b9d6ef"), (1, "#c3dcf2")], 0, 0, 1, 0)
    stripes = ("M140 44C166 32 205 32 252 38C236 42 214 40 196 38C174 38 158 46 146 52Z", "M150 66C186 42 240 50 300 41V55C250 63 204 52 160 80Z",
               "M164 88C204 68 250 78 300 67V81C250 90 210 80 170 94C152 102 132 106 116 100C132 96 148 94 164 88Z", "M0 119C40 107 70 122 110 104C150 90 190 108 240 96C265 90 285 90 300 85V99C270 105 240 111 200 112C160 114 130 105 96 118C60 131 30 124 0 136Z",
               "M28 142C60 124 90 132 120 122C160 110 200 127 240 122C270 118 285 114 300 110V124C280 130 250 138 215 136C180 134 150 126 120 136L104 142Z", "M172 142C200 131 230 141 262 138C280 136 290 134 300 130V142Z")
    out = "".join(path(d, red) for d in stripes) + path("M0 33H139C148 50 156 66 166 82C140 74 120 84 100 90C70 102 40 110 0 101Z", can)
    return out + "".join(star(x, y, r, WHITE, .4, rot=-90 + (i * 37) % 30 - 15) for i, (x, y, r) in enumerate(STARS))


def vet_shield():
    """A small striped shield over a gold ribbon marked VETERAN."""
    d = "M-14 -14C-9 -14 -4 -15 0 -17C4 -15 9 -14 14 -14C13 -4 12 6 0 12C-12 6 -13 -4 -14 -14Z"
    out = path(d, WHITE, stroke="#c9ccd2", sw=1.6) + "".join(rect(-12 + abs(i - 2) * .6, -5 + i * 3.4, 24 - abs(i - 2) * 1.2, 1.8, "#c8343a") for i in range(4)) + path("M-13 -13C-8 -13 -4 -14 0 -15.6V-5H-12.4Z", "#2a3f7a") + path("M0 -15.6C4 -14 8 -13 13 -13L12.4 -5H0Z", "#c8343a") + "".join(rect(0, -11.6 + i * 3.4, 12.6, 1.6, WHITE) for i in range(2))
    out += "".join(circle(-10.6 + (i % 4) * 2.9, -11 + i // 4 * 2.6, .6, WHITE) for i in range(8))
    return out + path("M-19 6C-6 3 6 3 19 6L17 9L19 12C6 9.4 -6 9.4 -19 12L-17 9Z", "#e3a02c", stroke="#7a4c10", sw=.5) + ins.arc_text("VETERAN", 88, 0, 4.8, INK, span=16, family=SANS, cy=97.4)


def rib(c, w=10.4, edge=None, back=None):
    """An awareness ribbon, 74 tall, looped once with crossed tails."""
    a, b = "M17 37L-8 -9C-16 -23 -8 -34 0 -34", "M-17 37L8 -9C16 -23 8 -34 0 -34"
    out = ""
    for d, col in ((a, back or c), (b, c)):
        if edge:
            out += path(d, "none", stroke=edge, sw=w + 1.8)
        out += path(d, "none", stroke=col, sw=w)
    return out


def wings(fill, edge):
    """One pair of outspread feathered wings, 86 across."""
    d = "M3 -28C10 -36 22 -38 42 -39C41 -33 38 -29 34 -27C36 -23 32 -20 28 -20C28 -16 24 -14 20 -14.6C19 -11 15 -10 12 -11C9 -8 5 -9 3 -12Z"
    return both(path(d, fill, stroke=edge, sw=1.3, join="round") + path("M34 -27C27 -26 18 -26 9 -24M28 -20C21 -20 15 -20 9 -19M20 -14.6C15 -15 12 -15 8 -15", "none", stroke=edge, sw=1))


def caduceus(k, c1="#1b86c8", c2="#dcedf9", c3="#1c7fc0", edge=NAVY, wing=None):
    """The winged staff with two snakes, 86 wide and 82 tall, centred."""
    body = k.lin([(0, c1), (.45, c2), (1, c3)])
    out = wings(wing or k.lin([(0, c1), (1, "#a9d2ee")]), edge) + path("M-2 -30H2L1.4 40H-1.4Z", body, stroke=edge, sw=1) + circle(0, -36, 5, wing or c1, stroke=edge, sw=1.3)
    amp = (12, 11, 9.4, 8, 6.4, 4.4)
    ys = (-20, -8, 4, 15, 25, 33, 40)
    for sgn in (1, -1):
        d, s = f"M{sgn * -9} -17", sgn
        for i in range(6):
            x = s * amp[i]
            d += f"C{x:.1f} {ys[i] + 1:.1f} {x:.1f} {ys[i + 1] - 1:.1f} 0 {ys[i + 1]}" if i else f"C{s * 2:.1f} -22 {x * 1.25:.1f} -13 0 -8"
            s = -s
        out += path(d, "none", stroke=edge, sw=6, cap="round") + path(d, "none", stroke=c2, sw=3.8, cap="round")
    return out + path("M-2 -16H2L1.4 40H-1.4Z", body, stroke=edge, sw=.9) + both(oval(-10, -17.4, 4, 2.6, c2, stroke=edge, sw=1) + circle(-11, -18, .7, edge)) + path("M-3 39L0 46L3 39Z", c3, stroke=edge, sw=1)


def life_star(k):
    """The blue star of life with its white rod and snake, 80 tall."""
    d = "M-13 -40H13V-22.5L28.2 -31.3L41.2 -8.8L26 0L41.2 8.8L28.2 31.3L13 22.5V40H-13V22.5L-28.2 31.3L-41.2 8.8L-26 0L-41.2 -8.8L-28.2 -31.3L-13 -22.5Z"
    snake = "M1 -29C-8 -30 -9 -20 -2 -16C6 -12 8 -6 1 -2C-7 2 -8 8 -1 12C6 16 5 22 -2 25"
    return path(d, WHITE, stroke="#1b3f7a", sw=1.4) + g(path(d, k.rad([(0, "#1f9ae0"), (1, "#0f5cae")])), 0, 0, .94) + path("M-2.6 -31H2.6L1.4 36H-1.4Z", WHITE) + path(snake, "none", stroke="#0f6abf", sw=5.4, cap="round") + path(snake, "none", stroke=WHITE, sw=3.6, cap="round") + ellipse(2.4, -29, 3.4, 2.2, WHITE)


# ------------------------------------------------------------------ veterans

def service(design, kind, line_, w):
    @ny(design)
    def paint(k):
        frame(k, None, flag(k))
        k.add(ins.seal(kind, CX, CY, 40) if kind != "coast" else at(medals.coast_ring("#1a86c4"), s=1.32))
        k.add(g(vet_shield(), 266, 20, .94))
        num(k, k.number(3) + dies.letters(k.slug))
        tag(k, line_, w)
    return paint


service("U.S. Army Veteran", "army", "US ARMY VETERAN", 148)
service("U.S. Marine Corps Veteran", "marine", "US MARINE CORPS VETERAN", 150)
service("U.S. Navy Veteran", "navy", "US NAVY VETERAN", 149)
service("U.S. Air Force", "air", "US AIR FORCE VETERAN", 150)
service("Coast Guard Veteran", "coast", "US COAST GUARD VETERAN", 150)


@ny("U.S. Veteran")
def us_veteran(k):
    frame(k, None, flag(k))
    k.add(lab(57, 88, "Veteran", 25, WHITE, 78, OLDSERIF, "700", stroke=WHITE, sw=3), lab(57, 88, "Veteran", 25, NAVY, 78, OLDSERIF, "700", stroke=NAVY, sw=.5))
    num(k, k.number(3) + "VUS")


def words(design, lines, y0, step, size, widths, cx=55, star_=False, fill=NAVY, field=True):
    @ny(design)
    def paint(k):
        frame(k, None, flag(k) if field else "")
        if star_:
            k.add(star(56, 84, 28, "#f6bd62", .42, stroke="#fbe0b0", sw=1.4))
        for i, (t, w) in enumerate(zip(lines, widths)):
            k.add(lab(cx, y0 + i * step, t, size[i] if isinstance(size, tuple) else size, fill, w, WIDE, "900"))
        num(k, k.number(3) + dies.letters(k.slug))
    return paint


words("Congressional Medal of Honor", ("CONGRESSIONAL", "MEDAL", "OF HONOR"), 73, 13.6, (10.4, 14, 14), (84, 50, 74))
words("Gold Star Mother", ("GOLD STAR", "MOTHER"), 79, 14.4, 14.4, (81, 61), 57, True)
words("Jewish War Veterans of America", ("JEWISH WAR", "VETERANS", "OF AMERICA"), 74, 13, 12.6, (80, 66, 78), 57)
words("Pearl Harbor Survivor", ("PEARL", "HARBOR", "SURVIVOR"), 71, 15.8, 16, (52, 67, 82), 56)


@ny("Former Prisoner of War")
def former_pow(k):
    frame(k)
    for i, (t, w) in enumerate((("FORMER", 74), ("PRISONER", 88), ("OF WAR", 68))):
        k.add(lab(56, 71 + i * 21.6, t, 20, "#d8262c", w, SANS, "900"))
    num(k, k.number(3) + dies.letters(k.slug))


@ny("Gold Star Family")
def gold_star_family(k):
    frame(k, None, flag(k))
    k.add(rect(36, 46, 40, 76, "#d2123c"), rect(46, 60, 20, 48, WHITE), star(56, 84, 6, "#f4dc2c", .4, stroke="#a8861a", sw=.5))
    num(k, k.number(3) + dies.letters(k.slug))
    tag(k, "GOLD STAR FAMILY", 148, 15.4, "#c01c3a", OLDSERIF, "400")


@ny("Vietnam Veteran")
def vietnam_veteran(k):
    frame(k)
    bar = rect(-40, -11, 80, 22, "#f7d60a") + rect(-40, -11, 5, 22, "#2aa05a") + rect(35, -11, 5, 22, "#2aa05a") + "".join(rect(x, -11, 3, 22, "#b8242c") for x in (-14.6, -1.5, 11.6)) + rect(-40, -11, 80, 22, "none", stroke=INK, sw=2)
    k.add(at(lab(0, -13, "VIETNAM", 17.4, INK, 80, OLDSERIF, "400") + bar + lab(0, 24, "VETERAN", 17.4, INK, 80, OLDSERIF, "400"), 57, 80))
    num(k, k.number(3) + "VVN")


@ny("War on Terror Veteran")
def war_on_terror(k):
    frame(k)
    out = rect(-34, -32, 68, 10.6, "#35598f") + "".join(star(x, -26.6, 3.4, WHITE) for x in (-25, -12.5, 0, 12.5, 25)) + "".join(rect(-34 + i * 10.2, -20.4, 6.9, 40.6, RED) for i in range(7))
    k.add(at(lab(0, -34.6, "WAR ON TERROR", 11.4, INK, 68, CONDENSED, "700") + out + lab(0, 33.8, "VETERAN", 15.4, INK, 67, CONDENSED, "700"), 57, 85))
    num(k, k.number(3) + "WTR")


@ny("9/11 Remembrance")
def remembrance(k):
    frame(k, rule="#c81e3a", name=GOLD)
    k.add("".join(star(x, y, 2.6, "#2a5a94") for x, y in ((14, 14), (30, 26), (10, 31), (44, 14), (47, 29), (254, 14), (268, 27), (284, 14), (290, 31), (249, 29))))
    crowd = ""
    for i, (h, w) in enumerate(((19, 6.4), (20, 6), (18, 6), (19, 6), (20, 6.2), (18, 6), (19, 6), (21, 6.4), (20, 6.4), (19, 7))):
        x = -36 + i * 8
        crowd += circle(x, 30 - h, 2.4, NAVY) + path(f"M{x - w / 2} {33 - h}H{x + w / 2}L{x + w / 2 + .6} {43 - h}L{x + 2} {43 - h}L{x + 2.4} 34H{x + .4}L{x} {46 - h}L{x - .4} 34H{x - 2.4}L{x - 2} {43 - h}L{x - w / 2 - .6} {43 - h}Z", NAVY)
        if i in (0, 7, 8, 9):
            crowd += path(f"M{x - 3.6} {29.4 - h}H{x + 3.6}L{x + 2} {27 - h}H{x - 2}Z", NAVY)
    us = "".join(rect(-38, -5 + i * 1.62, 76, 1.62, "#c81e3a" if i % 2 == 0 else WHITE) for i in range(7)) + rect(-38, -5, 16, 6.6, NAVY)
    k.add(at(lab(0, -23, "9-11-01", 23, NAVY, 77, SANS, "700") + lab(0, -11, "NEVER FORGET", 9.6, "#c81e3a", 77, SANS, "900") + us + g(crowd, 0, 1, 1, sy=.86), 57, 84))
    num(k, k.number(3) + dies.letters(k.slug))
    tag(k, "United We Stand", 146, 21, "#c81e3a", "'Brush Script MT','Segoe Script',cursive", "400", "italic", y=134, x=155)


# ------------------------------------------------------------------ guard and reserve

def guardsman():
    """A colonial minuteman with a musket and plough, under nine gold stars."""
    pts = ((-31, -3), (-30, -16), (-23, -27.4), (-13, -35), (1.5, -39), (16, -35), (26, -27.4), (33, -16), (34, -3))
    out = "".join(star(x, y, 4.6, GOLD, .42, stroke="#5a4420", sw=.7) for x, y in pts)
    stump = path("M9 26C14 24 20 24 23 28C24 38 26 48 31 58H2C8 48 8 34 9 26Z", "#3a2c22", stroke=INK, sw=.8) + path("M13 31C15 40 13 50 10 57M18 30C19 40 21 50 24 57", "none", stroke="#7a5a40", sw=1.6)
    return out + stump + g(hon.minuteman("#6a6d74", "#eab08e", "#8d9096", "#c9ccd2", "#8a5a34", INK), -2, 10, 1.13)


def guard(design, line_, w, suffix=None, digits=None, x=152):
    @ny(design)
    def paint(k):
        frame(k)
        k.add(at(guardsman(), 53, 83))
        num(k, k.number(4), 132, 248) if digits else num(k, k.number(3) + suffix)
        tag(k, line_, w, 12.6, x=x)
    return paint


guard("Air Force Reserve", "AIR FORCE RESERVE", 146, "AFR", x=153)
guard("Army Reserve", "ARMY RESERVE", 116, "ARR")
guard("Coast Guard Reserve", "COAST GUARD RESERVE", 147, "CGR", x=154)
guard("Marine Corps Reserve", "MARINE CORPS RESERVE", 147, "MCR", x=154)
guard("Navy Reserve", "NAVY RESERVE", 112, "NVY")
guard("Air National Guard", "AIR NATIONAL GUARD", 147, digits=True, x=154)
guard("Army National Guard", "ARMY NATIONAL GUARD", 150, digits=True, x=154)
guard("Naval Militia", "NAVAL MILITIA", 107, digits=True)
guard("State Guard", "STATE GUARD", 101, digits=True)


# ------------------------------------------------------------------ badges and veterans' groups

def stacked(design, letters, lx, x0, x1, art, line_=None, w=140, size=13.6, fill=NAVY, family=WIDE, weight="900", style=None, n=4, where=(CX, CY, 1), y0=46, y1=114, lsize=None, y=131.4):
    """An emblem, a short number and class letters stacked beside it."""
    @ny(design)
    def paint(k):
        frame(k)
        if art:
            pic = art(k) if callable(art) and art.__code__.co_varnames[:1] == ("k",) else art() if callable(art) else art
            k.add(at(pic, *where))
        num(k, k.number(n), x0, x1)
        side(k, letters, lx, y0, y1, lsize)
        if line_:
            tag(k, line_, w, size, fill, family, weight, style, y=y)
    return paint


stacked("American Legion", "AL", 241, 122, 208, clubs.american_legion("legion", "#d9a62c", "#14305f", "#6e2a2a", "#4a3010"), "AMERICAN LEGION", 137, 16, family=CONDENSED, weight="700", n=3, where=(CX, 82, 1.3))
stacked("Combat Infantrymen", "GI", 248, 120, 206, ok_art.cib(), "COMBAT INFANTRYMEN", 148, 16, family=CONDENSED, weight="700", n=3, where=(CX, 78, 1.26))
stacked("Disabled American Veteran", "DAV", 137, 168, 252, clubs.dav("#17478a", "#e8d24a", "#7ab0dc", "#22303a"), "DISABLED AMERICAN VETERANS", 148, 14, RED, CONDENSED, "700", n=3, where=(CX, 82, 1.32))
stacked("Fraternal Order of Police", "FOP", 121, 153, 268, badges.fop_star("#eb9f2e", "#0f2f66", "#f3f5fb"), "EMPIRE STATE LODGE", 148, 16, family=CONDENSED, weight="700", where=(CX, 80, 1.14))
stacked("Veterans of Foreign Wars", "VFW", 127, 148, 262, clubs.vfw(), "VETERANS OF FOREIGN WARS", 147, 15.6, INK, CONDENSED, "700", where=(CX, 82, 1.34))
stacked("Marine Corps League", "MCL", 257, 110, 225, clubs.ring("MARINE CORPS LEAGUE", "SEMPER FIDELIS", 40, 28, "#17478a", "#e0302c", WHITE, "#f0c82c", size=8, sw=1.4, spans=(218, 120), dots=True, body=g(ins.egA(0, 0, .46, "#e0b83a", "#4a3408", "#f0f0f2", "#c9ccd6"), 0, 0)), "Leathernecks", 136, 20, RED, OLDSERIF, "700", "italic", where=(CX, 82, 1))


def _subs():
    band = "M-41 0A41 29 0 1 1 41 0A41 29 0 1 1 -41 0Z"
    out = path(band, "#1f3f9a", stroke="#8a93b0", sw=1.6) + path("M-40 -4C-20 -12 20 -12 40 -4V8C20 15 -20 15 -40 8Z", "#17307a") + path("M-34 -16C-20 -9 20 -9 34 -16M-34 18C-20 11 20 11 34 18", "none", stroke="#c9d0e4", sw=1)
    return out + g(medals.dolphins(False), 0, 1, 1.2) + ins.arc_text("UNITED STATES", 47, 0, 7.4, "#e6eaf4", span=60, family=SANS, cy=30) + ins.arc_text("SUBMARINE VETERANS", 45, 180, 6.4, "#e6eaf4", span=74, family=SANS, inside=True, cy=-23)


stacked("Submarine Veterans", "SS", 138, 167, 253, _subs, "SILENT SERVICE", 133, 17, "#d21c4a", CONDENSED, "700", n=3, where=(CX, 82, 1))


def _purple():
    arch = path("M-41 -18C-14 -36 14 -36 41 -18L38 -2C14 -17 -14 -17 -38 -2Z", GOLD, stroke="#4a3a10", sw=1.2) + ins.arc_text("COMBAT WOUNDED", 57, 0, 9.4, NAVY, span=72, family=SANS, cy=30)
    rib_ = path("M-17 -40H17V-14L6 -5H-6L-17 -14Z", "#46307e", stroke="#241a4a", sw=.8) + rect(-17, -40, 3, 24, WHITE) + rect(14, -40, 3, 24, WHITE)
    drop = rect(-5, -4, 10, 7, "#3f8a3a", stroke="#2a4a1a", sw=.6) + ins.heart(18, 1.06, "#e8bf3a", "#7a5a10", .8) + ins.heart(18.4, .82, "#5a3a94") + g(ins._bust(0, 1, "#f0d060", "#7a5a10"), 0, 18.6, .92)
    return rib_ + arch + drop + lab(-27, 10, "1782", 9.4, "#b8242c", 20, OLDSERIF, "700") + lab(27, 10, "1932", 9.4, "#b8242c", 20, OLDSERIF, "700")


stacked("Purple Heart Recipient", "PH", 266, 114, 228, _purple, "PURPLE HEART", 146, 18, "#33206a", where=(CX, 84, 1))
plate("AMVETS", None, clubs.laurel_arc(37, "#e2b52c", "#c9961c", 186, 352, 13, 5, 10) + clubs.laurel_arc(37, "#e2b52c", "#c9961c", 8, 174, 13, 5, 10) + circle(0, 0, 28.6, "#1f4fa0") + path("M-28.6 -4A28.6 28.6 0 0 1 28.6 -4Z", "#d8242c") + ins.arc_text("AMERICAN VETERANS", 21.6, 0, 6.4, WHITE, span=150, family=SANS) + path("M-17 -3V-6H-9V-10H-7C-7 -16 -3 -17.6 0 -18.6C3 -17.6 7 -16 7 -10H9V-6H17V-3Z", WHITE) + path("M-6 -10V-4M-3 -10V-4M0 -10V-4M3 -10V-4M6 -10V-4M-14 -5V-3M-11 -5V-3M11 -5V-3M14 -5V-3", "none", stroke="#1f3f8a", sw=1) + rect(-.7, -21, 1.4, 3, WHITE) + rect(-28.4, -3, 56.8, 11, WHITE) + lab(0, 5.8, "AMVETS", 10.6, INK, 48, WIDE, "900") + "".join(star(x, 16, 4, WHITE) for x in (-11, 0, 11)), "VETERANS SERVING VETERANS", 151, 10.6, RED, where=(CX, 82, 1.06))


def _airborne(k):
    au, dk = "#c9a03a", "#4a3408"
    w = both(path("M4 -8C10 -26 26 -34 38 -32C42 -20 34 -8 18 -4Z", au, stroke=dk, sw=1) + path("M37 -29C26 -26 14 -18 8 -8M39 -24C30 -22 20 -16 13 -7M38 -18C31 -17 24 -13 18 -6M35 -12C30 -12 26 -9 22 -6", "none", stroke=dk, sw=1))
    chute = path("M-15 -26C-13 -42 13 -42 15 -26C12 -29 8 -29 5 -26C3 -29 -3 -29 -5 -26C-8 -29 -12 -29 -15 -26Z", "#d9b85a", stroke=dk, sw=1) + path("M-15 -26L0 -4L15 -26M-5 -26L0 -4L5 -26", "none", stroke=dk, sw=.8)
    low = both(path("M4 10C14 6 30 8 38 14C36 26 24 34 8 34Z", au, stroke=dk, sw=1) + path("M37 16C26 14 14 16 8 22M36 21C28 19 16 21 9 27M32 27C26 25 16 27 9 32", "none", stroke=dk, sw=1))
    heli = rect(-30, 17.6, 60, 2, "#e6cf8a", stroke=dk, sw=.4) + path("M-6 12C-6 9 6 9 6 12V28C6 32 -6 32 -6 28Z", "#2a2418", stroke="#e6cf8a", sw=1) + rect(-4, 13, 8, 6, "#f0e6c0") + path("M-14 36H14", "none", stroke=dk, sw=2)
    return w + chute + low + heli + rect(-37, -8, 74, 17, INK, rx=8.5, stroke=au, sw=1.4) + lab(0, 5, "AIRBORNE", 13.6, WHITE, 64, SANS, "900")


plate("Airborne", "AIR", _airborne, where=(CX, 82, 1.04))
plate("Catholic War Veterans of America", None, "".join(g(path("M-12 -39H12L7 -13H-7Z" if a != 180 else "M-12 -39H12L8 -13H-8Z", "#f2e23a", stroke=NAVY, sw=1.6) + path("M-8 -36H8L5 -15H-5Z", "#8ab8e0" if a in (0, 90, 270) else "#cfd84a", stroke=NAVY, sw=.7), 0, -3 if a != 180 else 0, 1, rotate=a) for a in (0, 90, 180, 270)) + circle(0, -3, 21, "#2a6ab8", stroke=INK, sw=1) + clubs.laurel_arc(17, "#e8902c", "#a8541c", 200, 520, 14, 5, 9).replace("translate(", "translate(") + circle(0, -3, 13, "#d86a2c", stroke=INK, sw=.8) + circle(0, -3, 7.4, "#7a1c24", stroke="#f2e23a", sw=.8) + lab(0, 0, "US", 7.6, "#f2e23a", 9, SANS) + "".join(lab(x, y, c, 12, WHITE, None, WIDE, "900", stroke=NAVY, sw=.6) for c, x, y in (("C", 0, -28), ("W", -27, 1.4), ("V", 27, 1.4))) + path("M0 34V20M0 32C-5 30 -5 26 -5 24M0 32C5 30 5 26 5 24M0 27C-4 25 -4 22 -4 20M0 27C4 25 4 22 4 20", "none", stroke="#2f7a3a", sw=1.2),
      "CATHOLIC WAR VETERANS OF AMERICA", 148, 11.6, "#4a86c8", CONDENSED, "400")
plate("Vietnam Veterans of America", "VVA", clubs.vva(("#2f9a4a", "#f7d60a", "#d8242c"), "#17509a"), where=(CX, 83, 1.36))


def _ww2():
    e, d = "#e2a02c", "#4a3410"
    return circle(0, 6, 31, NAVY, stroke=e, sw=1.6) + circle(0, 6, 21, "#2a7ac8", stroke=e, sw=.8) + ins.arc_text("WW II", 23.4, 0, 9, WHITE, span=62, family=OLDSERIF, cy=6) + g(medals.spread_eagle(2.6, e, d), 0, 5) + ins.arc_text("VETERAN", 23, 180, 9, WHITE, span=104, family=OLDSERIF, cy=6, inside=True) + "".join(star(x, y, 4.2, e, .42, stroke=d, sw=.6) for x, y in ((-22, -28), (-12, -34), (0, -37), (12, -34), (22, -28)))


plate("World War II Veterans", "WW2", _ww2, "WW II VETERAN", 143, 15, NAVY, OLDSERIF, stroke=NAVY, sw=.5, where=(CX, 83, 1.04))


def medal(rib_, disc, c="#c9963a", dk="#5a3f10", s=1.0):
    return g(ins.ribbon(rib_, 34, 0, 22, 12, 33) + ins._loop(34, c, dk), 0, 0, s) + g(disc, 0, 53, s)


_kor = circle(0, 0, 17, "#c9963a", stroke="#5a3f10", sw=1) + circle(0, 0, 14.6, "none", stroke="#5a3f10", sw=.6) + ins.arc_text("KOREAN SERVICE", 10.8, 0, 3.6, "#4a3008", span=250, family=SANS) + path("M-7 -4H7L6 -6.4H-6ZM-6 -3H6V7H3V1C3 -1.6 -3 -1.6 -3 1V7H-6ZM-8 7H8V8.8H-8Z", "#6a4a14")
plate("Korean War Veterans", "KWV", medal([("#2f86c0", 10), (WHITE, 2.4), ("#2f86c0", 10)], _kor), "KOREAN WAR VETERAN", 147, 16.4, "#2a7ab8", CONDENSED, "700", where=(CX, 45, 1.04))
_gulf = circle(0, 0, 15.6, "#b8862c", stroke="#5a3f10", sw=1) + path("M-11 5H11M-9 1C-5 -3 2 -3 4 0L10 1V4H-9ZM-3 -3L8 -5M-10 -7L-4 -9M2 -9L8 -8M-9 9C-3 7 3 11 9 8", "none", stroke="#5a3f10", sw=1.3)


@ny("Persian Gulf Veteran")
def persian_gulf(k):
    frame(k)
    t = "#e6d8b0"
    k.add(at(medal([(INK, 1), (t, 4), ("#d8242c", 1.4), (t, 1), ("#1f8a4a", 3), (t, 2), (INK, 2), (t, 2), ("#1f8a4a", 3), (t, 1), ("#d8242c", 1.4), (t, 4), (INK, 1)], g(_gulf, 0, 4)) + rect(-25, 3.6, 50, 14.6, WHITE) + lab(0, 9.6, "PERSIAN GULF", 7.4, RED, 47, OLDSERIF) + lab(0, 17, "VETERAN", 7.4, RED, 31, OLDSERIF), 52, 45, 1.02))
    num(k, k.number(3) + dies.letters(k.slug), 106)
    tag(k, "Persian Gulf Veteran", 145, 16, "#1f6a3a", OLDSERIF, "700", "italic")


def _eighth():
    y = "#f4c82c"
    out = path("M-30 -36H30C28 -20 30 0 24 14C18 26 8 32 0 36C-8 32 -18 26 -24 14C-30 0 -28 -20 -30 -36Z", "#1f4fa0", stroke=y, sw=1.8)
    w = both(path("M7 -6C12 -10 18 -12 24 -18C25 -13 24 -10 22 -8C24 -8 23 -4 20 -3C21 -1 18 2 14 2L7 2Z", y))
    eight = circle(0, -13, 8, "none", stroke=y, sw=4.2) + circle(0, 2, 9.6, WHITE, stroke=y, sw=4.2) + star(0, 2, 6.6, "#1f4fa0") + circle(0, 2, 2.4, RED)
    scroll = path("M-40 2C-38 -2 -32 -2 -31 3C-28 20 -14 30 0 38C14 30 28 20 31 3C32 -2 38 -2 40 2C36 4 36 8 36 10C34 26 16 38 0 47C-16 38 -34 26 -36 10C-36 8 -36 4 -40 2Z", WHITE, stroke=y, sw=1.2)
    text = "".join(lab(x, yy, t, 7.2, NAVY, w_, SANS, "700", rotate=r) for t, x, yy, w_, r in (("EIGHTH", -23, 28, 26, 40), ("AIR", 0, 42, 11, 0), ("FORCE", 22, 29, 23, -40)))
    return out + w + eight + scroll + text


plate("Eighth Air Force Historical Society", None, _eighth, "EIGHTH AIR FORCE", 149, 16.4, "#1f4fa0", OLDSERIF, "700", where=(CX, 80, 1))


def _naval_guard():
    globe = circle(0, 0, 33, "#4ab0e0", stroke=NAVY, sw=1) + path("M-33 0H33M-29 -16H29M-29 16H29M0 -33V33M-16 -29C-24 -10 -24 10 -16 29M16 -29C24 -10 24 10 16 29", "none", stroke="#1f7ab0", sw=.7)
    eagle = g(mascots.eagle_strike("#7a4a26", "#2a1a10", "#f6f6f4", "#f0b42c"), -41, -38, .9)
    sc = path("M-40 26C-30 26 -28 32 -26 38C-10 34 10 34 26 38C28 32 30 26 40 26C38 34 34 44 28 47C10 42 -10 42 -28 47C-34 44 -38 34 -40 26Z", "#f4dc7a", stroke=NAVY, sw=.9)
    return globe + ins.arc_text("WW-II", 27, 0, 6, NAVY, family=SANS) + lab(-21, 9, "ARMED", 5, NAVY, 14, SANS) + lab(-21, 15, "GUARD", 5, NAVY, 14, SANS) + eagle + sc + ins.arc_text("WE AIM - TO DELIVER", 118, 0, 5.4, NAVY, span=25, family=SANS, cy=161)


plate("Naval Armed Guard", "NVL", _naval_guard, "U.S. NAVAL ARMED GUARD", 149, 12.4, "#1f5fa8", CONDENSED, "700", where=(CX, 77, .92), x=156)
def _cg_aux():
    """The Auxiliary seal with its anchors in pewter."""
    a, b = medals.cg_auxiliary().split("<circle cx=\"0\" cy=\"0\" r=\"22.4\"", 1) if "r=\"22.4\"" in medals.cg_auxiliary() else ("", medals.cg_auxiliary())
    return a.replace("#26307c", "#8a909c") + ("<circle cx=\"0\" cy=\"0\" r=\"22.4\"" if a else "") + b


plate("Coast Guard Auxiliary", None, _cg_aux, "U.S. COAST GUARD AUXILIARY", 150, 12, "#1f3f94", OLDSERIF, "700", where=(CX, 82, 1.28))


def _forty():
    hz = "M-39 -29H39L0 40Z"
    out = path(hz, "#f4e02c", stroke=INK, sw=1.4, join="round")
    out += "".join(path(f"M{-36 + i * 9.6:.1f} -29L{-30 + i * 9.6:.1f} -21H{-25 + i * 9.6:.1f}L{-31 + i * 9.6:.1f} -29Z", INK) for i in range(8))
    for i in range(7):
        t = i / 7 + .05
        for s in (1, -1):
            x, y = s * (39 - 39 * t), -29 + 69 * t
            out += line(round(x, 1), round(y, 1), round(x - s * 7, 1), round(y - 1.4, 1), INK, 4)
    return out + path("M-27 -21H27L0 27Z", "#1f8ac8", stroke=INK, sw=1) + lab(0, -5, "40", 14, "#f4f02c", 21, SANS, "400") + line(-11, -2.4, 11, -2.4, "#f4f02c", 1.3) + lab(0, 10.4, "8", 14, "#f4f02c", 8, SANS, "400") + lab(0, -32, "La Société", 14.4, INK, 60, "'Lucida Calligraphy','Apple Chancery',cursive", "400")


plate("40 & 8", "GNY", _forty, "Voyageur Militaire", 144, 17, INK, "'Lucida Calligraphy','Apple Chancery',cursive", "400", where=(CX, 85, .98))


# ------------------------------------------------------------------ first responders

def _vff(k):
    au, r = "#e8a83a", "#c8202a"
    arm = "M-9 -14C-10 -24 -16 -30 -24 -33C-14 -43 14 -43 24 -33C16 -30 10 -24 9 -14Z"
    out = "".join(g(path(arm, r, stroke=INK, sw=3) + path(arm, r, stroke=au, sw=1.2), rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 21, INK, stroke=au, sw=1.8)
    out += path("M-14 -10L10 12M-12 -13L13 10M14 -12L-12 13", "none", stroke="#c9ced6", sw=2) + path("M-8 13L-3 -2H3L8 13Z", au, stroke=INK, sw=.8) + path("M-11 1C-10 -8 10 -8 11 1L14 3H-14Z", r, stroke=au, sw=.8)
    out += "".join(path(d, au, stroke=INK, sw=1) for d in ("M-29 -23C-14 -33 14 -33 29 -23L25 -15C12 -24 -12 -24 -25 -15Z", "M-29 23C-14 33 14 33 29 23L25 15C12 24 -12 24 -25 15Z"))
    out += ins.arc_text("VOLUNTEER", 38, 0, 7.6, INK, span=70, family=SANS, cy=11.6) + ins.arc_text("FIREFIGHTER", 38, 180, 7.6, INK, span=74, family=SANS, cy=-11.6, inside=True)
    return out + lab(-31, 5.6, "F", 16, "#f4d04a", None, WIDE, "900") + lab(31, 5.6, "D", 16, "#f4d04a", None, WIDE, "900")


@ny("Volunteer Firefighter")
def volunteer_firefighter(k):
    frame(k)
    k.add(at(_vff(k), CX, 82, 1.0))
    num(k, k.number(5), 135, 280, s=6.2)
    side(k, "VF", 116, 46, 114, 32)
    tag(k, "VOLUNTEER FIREFIGHTER", 151, 15.6, RED, CONDENSED, "700")


stacked("Volunteer Ambulance Service", "VAS", 142, 173, 257, life_star, "VOLUNTEER AMBULANCE SERVICE", 150, 13, family=CONDENSED, weight="700", n=3, where=(CX, 82, 1))
stacked("Emergency Medical Technician", "EMT", 267, 117, 231, life_star, "EMERGENCY MEDICAL TECHNICIAN", 152, 12.4, family=CONDENSED, weight="700", where=(CX, 82, 1))
stacked("Emergency Medical Technician Paramedic", "EMTP", 268, 117, 231, life_star, "PARAMEDIC", 120, 16, where=(CX, 82, 1), lsize=17)


def _ufa():
    r, b = "#d8262c", "#1f3f94"
    arm = "M-10 -16L-26 -31L-14 -40H14L26 -31L10 -16Z"
    out = "".join(g(path(arm, r, stroke=b, sw=3.6, join="round") + path(arm, r, stroke=WHITE, sw=1.4, join="round"), rotate=a) for a in (0, 90, 180, 270))
    out += circle(0, 0, 25.6, b, stroke=WHITE, sw=1) + circle(0, 0, 17.6, "#f0902c", stroke=WHITE, sw=.8) + ins.arc_text("UNIFORMED", 19.6, 0, 5, WHITE, span=96, family=SANS) + ins.arc_text("FIREFIGHTERS ASSOCIATION", 19.4, 180, 4.8, WHITE, span=204, family=SANS, inside=True)
    out += lab(0, 7.4, "UFA", 20, r, 29, SANS, "900") + lab(0, -28.4, "F.D.", 11.4, WHITE, 22, OLDSERIF, "900") + lab(0, 36, "N.Y.C.", 10.6, WHITE, 27, OLDSERIF, "900")
    ladder = path("M-37 -12L-29 12M-32 -13L-24 11M-36 -7L-31 -8.4M-34 -1L-29 -2.4M-32 5L-27 3.6M-30 10L-25.6 9", "none", stroke=WHITE, sw=1.3)
    hyd = path("M28 12V-5C28 -10 36 -10 36 -5V12ZM26 -2H38M26 4H38M27 12H37", WHITE, stroke=WHITE, sw=1.6)
    return out + ladder + hyd


plate("Uniformed Firefighter - Firefighter", None, _ufa, "FIREFIGHTER", 127, 17, RED, OLDSERIF, stroke=RED, sw=.5)
plate("Uniformed Firefighter - Retired Firefighter", None, _ufa, "RETIRED FIREFIGHTER", 147, 12, RED, OLDSERIF, stroke=RED, sw=.4)


def _fasny():
    b, o = "#2a2f86", "#e8902c"
    arm = "M-11 -20C-10 -28 -16 -33 -24 -34C-14 -42 14 -42 24 -34C16 -33 10 -28 11 -20Z"
    out = "".join(g(path(arm, b, stroke=o, sw=1.8), rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 26, WHITE, stroke=o, sw=1.6)
    out += ins.arc_text("FIREFIGHTERS ASSOCIATION OF THE STATE OF NEW YORK", 20.4, 0, 4, b, span=292, family=SANS) + ins.arc_text("ORG. 1872", 20.4, 180, 3.8, b, span=50, family=SANS, inside=True) + "".join(g(path("M0 -17L2.4 -12L-2.4 -12Z", o), rotate=a) for a in range(0, 360, 20)) + circle(0, 0, 13, o, stroke="#7a3a10", sw=.8) + circle(0, 0, 9, "#c83a2c", stroke="#f4c86a", sw=1)
    out += path("M-6 5C-6 -5 6 -5 6 5ZM-8 5H8V6.6H-8ZM-1 -6L0 -9L1 -6Z", "#f4c86a", stroke="#7a3a10", sw=.5)
    return out + lab(0, -31, "EDUCATING", 4.6, "#f4c86a", 24, SANS) + lab(0, 35, "SINCE 1872", 4.6, "#f4c86a", 24, SANS) + lab(-31, 0, "INFORMING", 4.6, "#f4c86a", 24, SANS, rotate=-90) + lab(31, 0, "TRAINING", 4.6, "#f4c86a", 24, SANS, rotate=90)


plate("Firefighter's Association of the State of New York", None, _fasny, "WWW.FASNY.COM", 104, 15, family=CONDENSED, weight="700")


def _burst_shield(k):
    au, dk = "#c9a02c", "#2a1a08"
    rays = "".join(g(poly([(-3, -26), (0, -36), (3, -26)], au, stroke=dk, sw=.8), 0, 8, rotate=a) for a in range(0, 360, 12))
    out = rays + circle(0, 8, 28, au, stroke=dk, sw=1) + circle(0, 8, 22, "#c8202a", stroke="#f0dc7a", sw=1) + circle(0, 8, 14.6, "#c8202a", stroke="#f0dc7a", sw=.8) + ins.arc_text("HONORARY CHIEF", 16.6, 0, 5, "#f8e88a", span=150, family=SANS, cy=8) + ins.arc_text("STATE FIRE FIGHTER", 16.2, 180, 5, "#f8e88a", span=166, family=SANS, cy=8, inside=True)
    out += path("M-7 2H7V9C7 14 0 17 0 17C0 17 -7 14 -7 9Z", "#e8c84a", stroke=dk, sw=.7) + circle(0, 7, 3, "#5a86b8")
    return g(out, 0, 3, .94) + g(ins._small_eagle(0, 1.5, au, dk), 0, -25)


plate("New York Honorary Fire Chiefs Association", None, _burst_shield, "NYSHFCA CHIEF", 129, 15.6, RED, WIDE, where=(CX + 2, 81, 1.02))


def badge_shield(fill, edge, body, d="M-30 -32C-24 -33 -20 -36 -16 -40H16C20 -36 24 -33 30 -32C28 -24 32 -14 33 -4C34 16 20 32 0 41C-20 32 -34 16 -33 -4C-32 -14 -28 -24 -30 -32Z"):
    return path(d, fill, stroke=edge, sw=1.6, join="round") + body


def _npdf(k):
    gd = k.lin([(0, "#f4dc92"), (.5, "#c99a3a"), (1, "#8a6420")], 0, 0, 1, 1)
    disc = circle(0, 3, 23.4, "#0f3a34", stroke="#4a3408", sw=1) + circle(0, 3, 15, "#e0c268", stroke="#4a3408", sw=.8) + ins.arc_text("NATIONAL POLICE", 17.4, 0, 5, "#f4e6b0", span=140, family=SANS, cy=3) + ins.arc_text("DEFENSE FOUNDATION", 17, 180, 5, "#f4e6b0", span=164, family=SANS, cy=3, inside=True)
    return badge_shield(gd, "#4a3408", ins.arc_text("MEMBER", 60, 0, 9, "#3a2808", span=36, family=WIDE, cy=36, weight="900") + disc + g(ins._small_eagle(0, 1.05, "#8a6420", "#2a1a08"), 0, 2) + rect(-9, 9.4, 18, 4.6, "#f6f0dc", stroke="#4a3408", sw=.5))


plate("National Police Defense Foundation", None, _npdf, "888-SAFE COP", 137, 15, RED, WIDE)


def _pba(k):
    sil = k.lin([(0, "#7d8490"), (.5, "#e9ebee"), (1, "#7d8490")], 0, 0, 1, 1)
    curl = "M0 -20C-3 -26 -11 -26 -11 -20C-11 -15 -4 -15 -4 -20M0 -20C-8 -14 -18 -16 -22 -22"
    return rect(-38, -35, 76, 70, sil, rx=5, stroke=NAVY, sw=2.4) + both(path(curl, "none", stroke=NAVY, sw=1.3) + g(path(curl, "none", stroke=NAVY, sw=1.3), 0, 0, 1, sy=-1)) + lab(0, 10.6, "PBA", 29, NAVY, 62, OLDSERIF, "900", stroke=NAVY, sw=.8)


plate("Police Benevolent Association", "PBA", _pba, where=(CX, 80, 1))


def _psba(k):
    b = "#24389a"
    sh = g(badge_shield(k.lin([(0, "#3a3d44"), (.5, "#aab0ba"), (1, "#3a3d44")], 0, 0, 1, 1), "#e6e8ee", lab(0, -22, "POLICE SURGEONS", 6, WHITE, 44, SANS) + lab(0, -13, "BENEVOLENT", 5.6, WHITE, 32, SANS) + poly([pol(12, a) for a in range(22, 360, 45)], "#e8c878", stroke=INK, sw=.8) + line(0, -9, 0, 9, INK, 1.6) + path("M-4 6C4 4 4 0 0 -1C-4 -2 -4 -6 3 -7", "none", stroke=INK, sw=1.4) + lab(0, 23, "MEMBER", 6.6, WHITE, 26, SANS) + lab(0, 31, "N.Y.", 5.4, WHITE, 11, SANS)), 0, 0, .66)
    return clubs.ring("POLICE SURGEONS BENEVOLENT ASSOCIATION", "", 40, 29, WHITE, b, b, size=7.4, sw=1.8, spans=(276, None), body=sh) + "".join(star(*pol(34.4, a), 3, b) for a in (150, 165, 180, 195, 210))


plate("Police Surgeon's Benevolent Association", None, _psba, "Serving Those Who Serve", 147, 15, "#1f3f94", CONDENSED, "700", "italic")


def _chiefs(k):
    r, b = "#a8242c", "#1f4a94"
    d = "M-29 -26C-24 -27 -20 -28 -16 -30H16C20 -28 24 -27 29 -26C27 -18 31 -8 31 4C31 18 18 28 0 34C-18 28 -31 18 -31 4C-31 -8 -27 -18 -29 -26Z"
    out = path(d, r, stroke="#e8c86a", sw=1.2) + g(path(d, b, stroke="#e8c86a", sw=1.2), 0, 0, .88)
    out += "".join(lab(0, y, t, s, WHITE, w, SANS) for y, t, s, w in ((-13, "NEW YORK STATE", 5, 36), (-5.6, "ASSOCIATION OF", 6, 42), (1.6, "CHIEFS of POLICE", 6, 44))) + circle(0, 14, 10.6, b, stroke="#e8c86a", sw=1) + shape(0, 14, 14, "#f2dc8a") + lab(-18, 16, "INC.", 4.4, WHITE, 9, SANS) + lab(18, 16, "1901", 4.4, WHITE, 9, SANS)
    out += both(path("M4 -30C12 -40 22 -42 31 -40C29 -34 26 -28 18 -26L5 -24Z", "#c9ccd2", stroke=INK, sw=.8) + path("M28 -37C20 -36 12 -32 7 -27M25 -31C19 -31 13 -29 9 -25", "none", stroke=INK, sw=.7)) + path("M-5 -24C-6 -34 -3 -39 1 -39C5 -39 6 -35 8 -33L4 -31L5 -24Z", "#a8783a", stroke=INK, sw=.8)
    return out + "".join(path(dd, r, stroke="#e8c86a", sw=.8) + ins.arc_text(t, rr, m, 5, "#f8ecc8", span=sp, family=SANS, cy=cy, inside=ins_) for dd, t, rr, m, sp, cy, ins_ in (("M-33 -38C-14 -47 14 -47 33 -38L31 -32C14 -40 -14 -40 -31 -32Z", "COURAGE, LEADERSHIP", 72, 0, 44, 31, False), ("M-33 26C-14 42 14 42 33 26L32 34C14 48 -14 48 -32 34Z", "PROFESSIONALISM", 40, 180, 74, 1, True)))


plate("Association of Chiefs of Police", "CHF", _chiefs, "ASSOC. OF CHIEFS OF POLICE", 152, 14, family=CONDENSED, weight="700", where=(CX, 81, .92))


def _troopers():
    c, dk, p = "#d9a05a", "#6a3f14", "#5a2f86"
    out = poly([pol(40, a) for a in range(22, 360, 45)], c, stroke=dk, sw=1.4) + poly([pol(36.4, a) for a in range(22, 360, 45)], "none", stroke=dk, sw=.6) + circle(0, 0, 19, "#e6b470", stroke=dk, sw=1)
    out += ins.arc_text("ASS'N OF FORMER", 25, 0, 7.4, p, span=126, family=SANS) + ins.arc_text("STATE TROOPERS", 24.4, 180, 7.4, p, span=126, family=SANS, inside=True) + lab(-28.6, 6, "N", 15, p, None, OLDSERIF, "700") + lab(28.6, 6, "Y", 15, p, None, OLDSERIF, "700")
    return out + path("M-14 -5C-8 -9 8 -9 14 -5C8 -3 -8 -3 -14 -5ZM-7 -7C-7 -16 -3 -14 0 -13C3 -14 7 -16 7 -7Z", "#8a5a24", stroke=INK, sw=.8) + path("M-6 -4C-6 4 -3 8 1 8C5 8 7 3 7 -4", "#ecc48a", stroke=INK, sw=.8) + path("M-3 0H-1M3 0H5M0 4H4", "none", stroke=INK, sw=.9) + path("M-14 17C-12 10 -6 8 -3 8L1 13L5 8C9 8 13 11 14 17Z", "#7a4a1c", stroke=INK, sw=.8)


plate("Association of Former NYS Troopers, Inc.", "AFT", _troopers, "PROUDLY SERVED", 149, 14, "#5a2f86", OLDSERIF, "900", stroke="#5a2f86", sw=.6, where=(CX, 81, 1))


def _survivors(k):
    b = k.lin([(0, "#5aa0e0"), (1, "#2a6ab8")])
    d = "M-26 -33L-19 -36C-10 -32 10 -32 19 -36L26 -33C24 -26 30 -14 32 -6C35 16 18 28 0 36C-18 28 -35 16 -32 -6C-30 -14 -24 -26 -26 -33Z"
    return path(d, b, stroke=INK, sw=2.4) + rect(-31, -17, 62, 16, INK) + line(-29, -17, 29, -17, WHITE, .9) + line(-31, -.6, 31, -.6, WHITE, .9) + lab(0, -21, "SURVIVORS", 9, WHITE, 46, OLDSERIF, "700") + lab(0, 10, "of the", 9, WHITE, 23, OLDSERIF, "400") + lab(0, 21.4, "SHIELD", 13, WHITE, 45, OLDSERIF, "700")


plate("Survivors of the Shield", None, _survivors, where=(CX, 82, 1))


def _ileoa(k):
    r = "".join(g(rect(-3.4, -39.4, 6.8, 6.4, c) + rect(-3.4, -39.4, 2.2, 6.4, c2), rotate=a) for a, (c, c2) in zip(range(0, 360, 12), (("#d8242c", "#1f3f94"), ("#f4c82c", "#1f8a4a"), (WHITE, "#d8242c"), ("#1f3f94", WHITE), ("#2a9a5a", "#f4c82c"), ("#d8242c", WHITE)) * 5))
    out = r + circle(0, 0, 40, "none", stroke="#c9a03c", sw=1.6) + circle(0, 0, 32.4, "#1f3f86", stroke="#c9a03c", sw=1) + circle(0, 0, 24.6, k.rad([(0, "#a9c4e8"), (1, "#2a4a94")]), stroke="#dfe4f0", sw=.6)
    out += ins.arc_text("INTERNATIONAL LAW ENFORCEMENT OFFICERS ASSOCIATION", 26.6, 0, 4.4, WHITE, span=240, family=SANS) + path("M-16 -12C-8 -18 0 -14 -2 -8C-8 -4 -10 2 -14 -2ZM4 -14C12 -18 20 -10 16 -4C12 2 6 -2 6 -6Z", "#e6eef8", .8)
    return out + g(badges.sheriff_star("#5a6474", "#c3cad6", 7), 0, 12, 1.1) + g(medals.spread_eagle(1.6, "#aeb8c8", "#2a3240"), 0, -7)


plate("International Law Enforcement Officers Association", None, _ileoa, "UNITING OFFICERS AND EMPOWERING COMMUNITIES", 150, 6.4, NAVY, WIDE, where=(CX, 82, .98), y=129)


def _surgeons():
    return shape(0, 0, 74, "#2a2f86") + poly([(8 + 11.4 * math.cos(math.radians(a)), -16 + 11.4 * math.sin(math.radians(a))) for a in range(22, 360, 45)], "#d9a83a", stroke="#6a4a14", sw=1) + circle(8, -16, 6.4, "#e8c878", stroke="#6a4a14", sw=.7) + path("M-24 -1H-14L-12 -5L-10 3L-8 -1H-2", "none", stroke=RED, sw=.9) + g(motifs.heart(RED), 0, -2, .1) + lab(-10, 6.6, "NEW YORK STATE POLICE", 4, WHITE, 41, SANS) + lab(-10, 11.4, "INVESTIGATORS ASSOCIATION", 4, WHITE, 41, SANS) + lab(-14, 17, "SURGEONS GROUP", 4.4, RED, 30, SANS)


plate("New York State Police Investigators Association - Surgeons Group", None, _surgeons, "NYSPIA Surgeons Group", 133, 15, RED, CONDENSED, "700", where=(CX + 1, 80, .98))


@ny("Water Rescue Team")
def water_rescue(k):
    frame(k)
    k.add(at(rect(-39, -24, 78, 48, RED, stroke=NAVY, sw=1.4) + poly([(-38.4, -23.4), (-24, -23.4), (38.4, 16), (38.4, 23.4), (26, 23.4), (-38.4, -16)], WHITE) + lab(0, -27.4, "NEW YORK STATE", 9.4, NAVY, 78, SANS, "900") + lab(0, 34, "WATER RESCUE", 10, NAVY, 78, SANS, "900"), 57, 79))
    num(k, k.number(3) + "DRT")
    tag(k, "WATER RESCUE", 147, 16.4, "#e8202a", WIDE, "900", "italic", y=132)


# ------------------------------------------------------------------ professions

def med(design, letters, lx, x0, x1, line_, w, size=13.6, family=WIDE, weight="900"):
    stacked(design, letters, lx, x0, x1, caduceus, line_, w, size, family=family, weight=weight, where=(CX, 81, 1))


med("Acupuncturist", "ACU", 267, 117, 232, "ACUPUNCTURIST", 143)
med("Podiatrist", "DPM", 267, 117, 232, "PODIATRIST", 123, 15)
med("Registered Nurse", "RN", 263, 111, 225, "REGISTERED NURSE", 151)
med("Visiting Nurse", "VN", 264, 112, 225, "VISITING NURSE", 141)
med("Physical Therapist", "PT", 128, 164, 277, "PHYSICAL THERAPIST", 147, 16, CONDENSED, "700")
med("Psychologist", "PSY", 129, 163, 276, "PSYCHOLOGIST", 147)
stacked("Chiropractor DCH", "DCH", 77, 112, 225, None, "CHIROPRACTOR", 147)
stacked("New York Press", "NYP", 82, 112, 225, None, "EMPIRE STATE", 149, 16, family=OLDSERIF, weight="700")
stacked("Professional Engineer", "PE", 74, 119, 232, None, "ENGINEER", 100, 15.4)
stacked("Registered Architect", "AR", 91, 135, 220, None, "ARCHITECT", 109, 15.4, n=3)
stacked("Optometrist/Ophthalmic Dispenser/Optician", "OD", 219, 61, 174, None, "VISION SPECIALIST", 149, 13)


def initialled(design, a, b, line_, w, size=16, chars=None, gold=False, x0=104, family=CONDENSED, weight="700"):
    @ny(design)
    def paint(k):
        frame(k)
        k.add(at(caduceus(k, "#e8a03a", "#fbe6bc", "#e8a03a", "#5a3a14", "#f2b45c") if gold else caduceus(k), CX, 81))
        k.add(lab(29, 96 if not gold else 97, a, 34, NAVY, 25, SANS, "700"), lab(86, 96 if not gold else 97, b, 34, NAVY, 25, SANS, "700"))
        num(k, k.number(3) + dies.letters(k.slug), x0)
        if line_:
            tag(k, line_, w, size, family=family, weight=weight)
    return paint


initialled("Medical Doctor", "M", "D", "PHYSICIAN", 113, 16, gold=True, x0=113, family=WIDE, weight="900")
initialled("Nurse Practitioner", "N", "P", "NURSE PRACTITIONER", 149)
initialled("Physician Assistant", "P", "A", None, 0)


def _mortar(k):
    b = k.lin([(0, "#0f6abf"), (.5, "#1fc0f4"), (1, "#0f6abf")])
    return circle(16, -31, 8, "#1a7ac8", stroke=INK, sw=1.5) + path("M12 -24L14 -18H20L21 -25Z", "#1a7ac8", stroke=INK, sw=1.3) + rect(-28, -23, 56, 6, "#1a7ac8", rx=3, stroke=INK, sw=1.5) + path("M-23 -14H25C18 -2 16 14 23 34C23 37 21 37 20 37H-20C-22 37 -23 36 -22 34C-15 14 -16 -2 -23 -14Z", b, stroke=INK, sw=1.7)


stacked("Pharmacist", "RX", 257, 106, 220, _mortar, "PHARMACIST", 125, 15)


def _dent():
    tri = "M0 -41L38 26H-38Z"
    out = circle(0, 0, 33, "#8a5ab4", stroke="#e8a03a", sw=4) + both(path("M4 14C14 14 22 8 26 0", "none", stroke="#e8a03a", sw=1.6) + "".join(clubs.leaf(*pol(24, a, 2, -8), 4, 8, a - 60, "#e8a03a") for a in (104, 118, 134, 150, 166))) + path(tri, "none", stroke="#e8a03a", sw=8, join="miter") + path(tri, "none", stroke=INK, sw=5.4, join="miter")
    snake = "M4 -18C-6 -22 -8 -12 0 -8C8 -4 8 4 0 7C-9 10 -8 20 2 22C12 24 20 18 24 28C18 36 10 34 6 30"
    return out + path("M0 -30L3 -24H1.6V36H-1.6V-24H-3Z", INK, stroke="#e8a03a", sw=.6) + path(snake, "none", stroke=INK, sw=6, cap="round") + path(snake, "none", stroke=WHITE, sw=4, cap="round")


stacked("Doctor of Dental Surgery", "DDS", 133, 161, 276, _dent, "DENTIST", 88, 16, where=(CX, 85, .98))


def _vetmed(k):
    au = "#f2ac3c"
    v = path("M-28 -8H-13L0 24L13 -8H28L8 42H-8Z", NAVY, stroke=au, sw=2.6, join="round") + path("M-28 -8H-13L0 24L13 -8H28L8 42H-8Z", "none", stroke=NAVY, sw=1)
    snake = "M8 -20C-8 -24 -14 -10 0 -6C12 -2 10 8 0 11C-9 14 -6 24 1 26C7 28 5 34 0 36"
    return wings(au, "#5a3a14") + v + path("M-2 -30H2L1.2 42H-1.2Z", au, stroke="#5a3a14", sw=.8) + circle(0, -36, 5, au, stroke="#5a3a14", sw=1.2) + path(snake, "none", stroke="#5a3a14", sw=5.6, cap="round") + path(snake, "none", stroke=au, sw=3.6, cap="round")


stacked("Veterinarian", "DVM", 128, 162, 277, _vetmed, "VETERINARIAN", 139, 14.4, where=(CX, 81, 1))


def _nysca():
    b, au = NAVY, "#e8ac4a"
    out = clubs.ring("NEW YORK STATE", "CHIROPRACTIC   ASSOCIATION", 40, 27, b, "#9cc4ea", WHITE, GOLD, size=6.6, sw=1.4, spans=(86, 200)) + shape(2, -1, 44, "#c83a3a")
    w = both(path("M4 -14C14 -24 28 -28 42 -26C40 -20 34 -14 28 -13C24 -8 14 -6 5 -4Z", au, stroke="#5a3a14", sw=1) + path("M36 -22C26 -20 14 -16 7 -10M28 -14C20 -13 13 -10 7 -7", "none", stroke="#5a3a14", sw=.8))
    body = circle(0, -15.4, 3.6, "#f4dcb0", stroke="#5a3a14", sw=.8) + path("M-20 -13C-14 -13 -8 -13 -5 -13H5C8 -13 14 -13 20 -13V-9.6H6L4 4L5 16L3 36H.6L0 20L-.6 36H-3L-5 16L-4 4L-6 -9.6H-20Z", "#f4dcb0", stroke="#5a3a14", sw=.8)
    wrap = path("M-9 2C2 6 12 8 10 14C6 20 -10 18 -10 26C-9 32 2 32 6 36", "none", stroke="#8a4a24", sw=4.4) + path("M-9 2C2 6 12 8 10 14C6 20 -10 18 -10 26C-9 32 2 32 6 36", "none", stroke="#e0a05a", sw=2.8)
    return out + w + body + wrap + rect(-11, -26, 22, 7, "#a83a2c", rx=1, stroke="#e8c86a", sw=.7) + lab(0, -20.8, "HEALTH", 5.4, WHITE, 18, SANS)


stacked("Chiropractor NYSCA", "DC", 260, 106, 222, _nysca, "CHIROPRACTOR", 140, 14)


def _cap():
    y = "#f0a83a"
    sh = path("M-29 -37C-20 -35 -10 -38 0 -38C10 -38 20 -35 29 -37L31 -27C26 -18 30 -4 27 8C24 20 10 26 0 32C-10 26 -24 20 -27 8C-30 -4 -26 -18 -31 -27Z", "#1f5cae", stroke=y, sw=2)
    tri = path("M0 -31L23 12H-23Z", WHITE) + "".join(g(path("M0 0C-4 -6 -4 -16 0 -21C4 -16 4 -6 0 0Z", "#e02a2c"), 0, -3, .9, rotate=a) for a in (0, 120, 240)) + circle(0, -3, 2.4, "#e02a2c")
    sc = path("M-40 -2C-38 -6 -31 -5 -30 0C-28 18 -12 26 0 34C12 26 28 18 30 0C31 -5 38 -6 40 -2C36 0 36 4 36 7C34 24 14 36 0 44C-14 36 -34 24 -36 7C-36 4 -36 0 -40 -2Z", WHITE, stroke=y, sw=1.4)
    return sh + tri + sc + "".join(lab(x, yy, t, 7.6, "#1f4a94", w, SANS, "700", rotate=r) for t, x, yy, w, r in (("CIVIL", -22.6, 24, 20, 40), ("AIR", -3, 38.6, 11, 12), ("PATROL", 20, 28, 27, -38)))


stacked("Civil Air Patrol", "CAP", 243, 125, 213, _cap, "CIVIL AIR PATROL", 147, 13.4, n=3, where=(CX, 81, 1))


@ny("Certified Public Accountant")
def cpa(k):
    frame(k)
    k.add(at(rect(-38, -32, 76, 64, "#bcd9f2") + rect(-38, -37, 76, 3, "#5a8ec8") + rect(-38, 34, 76, 3, "#5a8ec8") + lab(0, 21, "CPA", 57, k.lin([(0, "#1f86c8"), (.5, NAVY), (1, "#1f9ad8")]), 70, IMPACT, "700"), 57, 82))
    num(k, k.number(3) + "CPA")


@ny("Ham Radio Operator")
def ham(k):
    frame(k)
    disc = circle(0, 4, 28, k.rad([(0, "#f8a02c"), (1, "#e0381c")])) + clip(k, shape(2, 3, 62, WHITE), "M-28 4A28 28 0 1 1 28 4A28 28 0 1 1 -28 4Z")
    tower = path("M-13 34L-1.4 -12H1.4L13 34M-10.6 25H10.6M-8 16H8M-5.6 7H5.6M-3.6 -1H3.6M-13 34L10.6 25M13 34L-10.6 25M-10.6 25L8 16M10.6 25L-8 16M-8 16L5.6 7M8 16L-5.6 7M-5.6 7L3.6 -1M5.6 7L-3.6 -1", "none", stroke=INK, sw=1.2)
    waves = both("".join(path(f"M{6 + i * 4} -18C{10 + i * 4.6} -14 {10 + i * 4.6} -6 {6 + i * 4} -2", "none", stroke=WHITE if i < 3 else INK, sw=3.2) + path(f"M{6 + i * 4} -18C{10 + i * 4.6} -14 {10 + i * 4.6} -6 {6 + i * 4} -2", "none", stroke=INK, sw=1.8) for i in range(4))) + circle(0, -11, 1.8, INK)
    k.add(at(disc + waves + tower + ins.arc_text("AMATEUR RADIO", 32.4, 0, 11, NAVY, span=196, family=SANS, cy=4), 57, 78))
    k.add(path("M24 118H31M34 118H37M40 118H43M24 124H27M30 124H33M36 124H43M53 118H56M59 118H66M69 118H72M75 118H82M85 118H88", "none", stroke=NAVY, sw=3))
    num(k, "K2" + dies.letters(k.slug, 2) + k.number(2), 104, 280)
    tag(k, "AMATEUR RADIO", 146, 14, "#e0341c", SANS, "700")


@ny("Midwife")
def midwife(k):
    frame(k)
    hand = path("M16 16C18 6 24 2 20 -8L15 -21C13 -23 11 -20 12 -17L15 -7L8 -23C6 -25 3 -23 4 -20L11 -6L4 -18C2 -19 0 -17 1 -14L9 2C6 0 3 1 4 4C6 8 10 10 11 16Z", WHITE, stroke=NAVY, sw=1.4, join="round")
    k.add(at(both(g(hand, 3, -4, .92)) + path("M0 13C-8 6 -13 0 -9 -5C-6 -8 -2 -7 0 -3C2 -7 6 -8 9 -5C13 0 8 6 0 13Z", WHITE, stroke=NAVY, sw=1.3) + path("M-6 -2C0 -6 7 -3 6 2C4 6 -4 4 -6 -2Z", "#f2b42c") + lab(-31, 12, "L", 19, NAVY, 11, SANS, "700") + lab(31, 12, "M", 19, NAVY, 17, SANS, "700") + lab(0, 34, "MIDWIFE", 15, NAVY, 76, SANS, "700"), 57, 74))
    num(k, k.number(3) + dies.letters(k.slug))


@ny("New York State Dental Association")
def nysda(k):
    frame(k)
    b = "#3f5f9a"
    k.add(at(lab(0, 6, "NYSDA", 25, b, 75, SANS, "400") + path("M-15 -13C-20 -20 -13 -23 -14 -31C-8 -27 -6 -21 -9 -17C-9 -14 -11 -12 -13 -12C-15 -15 -12 -18 -13 -21C-16 -18 -16 -16 -15 -13Z", "#2a86c8") + lab(0, 19, "DDS/DMD", 13, b, 53, SANS, "400"), 57, 85))
    num(k, k.number(3) + dies.letters(k.slug))
    tag(k, "DOCTOR OF DENTISTRY", 146, 11.6, b, SANS, "400")


@ny("New York State United Teachers (NYSUT)")
def nysut(k):
    frame(k)
    k.add(at(rect(-31, -15, 62, 40, NAVY, rx=3) + g(motifs.apple("#e02a2c", "#f8c0bc", "#1a1a1d", "#8ac43c", INK), 0, -29, .92) + "".join(lab(0, y, t, s, WHITE, w, WIDE, "900") for t, y, s, w in (("PROUD", -3.4, 13, 54), ("PUBLIC", 9.6, 13, 53), ("EDUCATOR", 20.6, 9.6, 54))) + lab(1, 34, "nysut", 9.6, NAVY, 23, SANS, "700", style="italic") + line(-10, 27.4, 12, 27.4, NAVY, .7), 57, 83))
    num(k, k.number(3) + dies.letters(k.slug))
    tag(k, "NYSUT.ORG", 123, 18, y=132)


@ny("Respiratory Therapist")
def respiratory(k):
    frame(k)
    au = "#e8a83a"
    k.add(at(clubs.ring("RESPIRATORY", "THERAPIST", 40, 27, NAVY, "#23408a", WHITE, "#b8c4e0", size=9.6, sw=1.4, spans=(170, 128), family=OLDSERIF, weight="900", body=g(caduceus(k, au, "#fbe0a8", au, "#5a3a14", au), 0, -1, .5) + lab(-15, 7, "R", 20, WHITE, 14, OLDSERIF, "700") + lab(15, 7, "T", 20, WHITE, 14, OLDSERIF, "700")) + "".join(path(f"M{x - 4} -1.4H{x - 1.4}V-4H{x + 1.4}V-1.4H{x + 4}V1.4H{x + 1.4}V4H{x - 1.4}V1.4H{x - 4}Z", WHITE) for x in (-33.4, 33.4)), CX, 82))
    num(k, k.number(3) + dies.letters(k.slug))
    tag(k, "#RTSTRONG", 145, 17, family=SANS, weight="700", ls=None)
