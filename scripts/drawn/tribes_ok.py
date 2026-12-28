"""Plates issued by tribal nations in Oklahoma: Cherokee Nation, Citizen
Potawatomi Nation, Modoc Nation and Muscogee Nation, each drawn against the
nation's own flyers and tag office pages (Dec 2026; see scripts/drawn/README.md).
Nations' seals are redrawn as plain lettered rings with a simple device, and the
portrait on Modoc's sesquicentennial plate is an unnamed man."""

import math
import random

import clubs
import dies
import insignia as ins
import medals
import northwest as nw
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, poly, rect, star
from lettering import lab
from newengland import clip
from territories import HUMAN, INK, TRIBE, WHITE, holes, sticker

SLAB = "Rockwell,'Roboto Slab',Georgia,serif"
WIDE = "'Arial Black','Helvetica Neue',Arial,sans-serif"


def tribe(design):
    return drawn(TRIBE, design)


# ------------------------------------------------------------------ Cherokee Nation

BLUE, NAVY = "#1d4fc0", "#1f4a8c"


def seven(cx, cy, r, c=WHITE, dk="#aab0ba", rot=0):
    """A seven-pointed star with a shaded half to each point."""
    o = star(cx, cy, r, c, .34, -90 + rot, points=7)
    for i in range(7):
        a, b = math.radians(-90 + rot + i * 360 / 7), math.radians(-90 + rot + (i + .5) * 360 / 7)
        o += poly([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a)), (cx + r * .34 * math.cos(b), cy + r * .34 * math.sin(b))], dk)
    return o


def field(k, silver="#bfc3ca", bright=.8):
    k.face = silver
    pts = [(x * 37 + (18 if y % 2 else 0) + (x * 7 + y * 5) % 9 - 6, y * 27 + (x * 5) % 8 + 4) for y in range(6) for x in range(9)]
    k.add(g("".join(seven(x, y, 17 + (x + y) % 5, rot=(x * 3 + y * 7) % 51) for x, y in pts), opacity=bright))


def cherokee_seal(r=26):
    """A seven-pointed gold star in an oak wreath inside a lettered ring; radius 26."""
    o = circle(0, 0, 26, "#7a5a3a") + circle(0, 0, 24.4, "#fbfaf4") + circle(0, 0, 16.6, "#fbfaf4", stroke="#b8322c", sw=1.5)
    o += "".join(g(path("M0 -10.6C-2.6 -11.6 -2.8 -14.4 -.6 -15.4C1 -14 1.2 -12 0 -10.6ZM.6 -11C2.4 -12.6 3.6 -12.4 4 -11.6C3.2 -10.2 1.6 -10 .6 -11Z", "#79a63a"), rotate=a) for a in range(0, 360, 20))
    o += seven(0, 0, 9.4, "#f0d9a0", "#a87a4a")
    o += ins.arc_text("SEAL OF THE CHEROKEE NATION", 18.6, 0, 5, INK, span=262, family=SANS, weight="700") + ins.arc_text("SEPT. 6, 1839", 18.6, 180, 3.8, INK, span=66, inside=True, family=SANS)
    return g(o, s=r / 26)


def syllabary(k, c):
    # the nation's name for itself and for working together, in letters shaped like the syllabary's
    for x, t in ((34, "GWy"), (267, "SSy")):
        k.over(lab(x, 145, t, 16, c, 35, OLDSERIF, "700"))


def cn_head(k, c, box, ink=WHITE):
    k.over(lab(155, 37, "CHEROKEE NATION", 29, c, 162, OLDSERIF, "700", stroke=c, sw=.3))
    sticker(k, 15, 14, 30, 19, ("MONTH", "STICKER"), box, ink, 6)
    sticker(k, 255, 14, 30, 19, ("YEAR", "STICKER"), box, ink, 6)


def cn_veteran(k, label, chars, emblem, w=None):
    """The older veteran layout: an emblem at the left of a blue five-place number."""
    field(k, bright=.5)
    cn_head(k, BLUE, BLUE)
    k.add(emblem)
    k.over(dies.fit(chars, 78, 280, 50, 67, 9.4, BLUE, .78))
    k.over(lab(151, 143, label, 13.6, BLUE, w or min(150, len(label) * 9.4), SANS, "700"))
    syllabary(k, BLUE)
    holes(k, ((61, 13), (240, 13), (61, 137), (242, 137)), "#22262e")


def cn_seal(k, label, left, right, emblem, split=(52, 122, 176, 278), ground=None):
    """The newer layout: the seal splits the number, OKLAHOMA runs along the foot."""
    (ground or (lambda k: field(k, bright=1)))(k)
    k.add(rect(2, 2, 296, 146, "none", 7, stroke=WHITE, sw=4))
    cn_head(k, NAVY, NAVY)
    k.add(emblem)
    a, b, c, d = split
    k.over(dies.fit(left, a, b, 50, 65, 9.6, NAVY, .84), dies.fit(right, c, d, 50, 65, 9.6, NAVY, .84), g(cherokee_seal(), 149, 82))
    k.over(lab(151, 131, label, 11, NAVY, min(88, len(label) * 11.6), WIDE, "900"), lab(149, 144.6, "OKLAHOMA", 13.6, NAVY, 140, WIDE, "900"))
    syllabary(k, NAVY)
    holes(k, ((61, 13), (240, 13), (61, 137), (240, 137)), "#e9ebee")


@tribe("Cherokee Nation")
def cn_standard(k):
    field(k, "#d2d2d6", .8)
    cn_head(k, BLUE, "#2f7fd8")
    k.over(dies.fit("528", 22, 116, 48, 80, 9.8, BLUE, .8), dies.fit("47D", 188, 284, 48, 80, 9.8, BLUE, .8), g(cherokee_seal(33), 152, 92, 1, 1.18))
    holes(k, ((61, 11), (240, 11)), "#4a4e58")


def script_field(k):
    """Loose rows of looping white handwriting, no real words."""
    k.face = "#a3a8b2"
    loops = ("M0 0C4 -12 10 -10 6 0C3 8 -2 6 2 0C6 -5 11 -4 13 1", "M0 -8C-4 2 4 8 8 0C10 -6 4 -8 5 -1C6 6 12 4 14 -2", "M6 -10C-2 -8 0 0 6 -2C12 -4 10 6 2 7C-2 7 -2 3 2 2",
             "M0 4C6 2 8 -8 5 -10C2 -10 3 2 7 5C10 6 12 2 13 -1", "M0 -4C4 -10 10 -8 8 -3C6 2 0 1 3 -3M8 -3C8 4 4 10 0 9", "M1 7C-3 0 4 -10 9 -8C13 -4 5 0 3 0C9 0 12 5 8 8C5 10 2 8 1 7")
    q = random.Random(11)
    k.add("".join(g(path(q.choice(loops), "none", stroke=WHITE, sw=1.2, cap="round", opacity=.85), round(9 + i * 21 + q.uniform(-3, 3), 1), round(17 + j * 24 + q.uniform(-2, 2), 1),
                    q.choice((-1.1, 1.1, 1.25)), q.choice((-1, 1.1, 1.2)), rotate=q.randint(-30, 30)) for j in range(6) for i in range(14)))


@tribe("Cherokee Nation Speaker")
def cn_speaker(k):
    em = circle(0, 0, 22, NAVY) + circle(0, 0, 20.4, "none", stroke="#a3a8b2", sw=.8)
    em += "".join(g(path("M-3 -17C-3 -20 3 -20 3 -17C3 -15 0 -15 0 -17", "none", stroke="#c3c8d2", sw=1), rotate=a) for a in range(0, 360, 30))
    em += circle(0, 0, 14.4, "#c3c8d2") + lab(0, -1, "GWy", 12.6, NAVY, 21, OLDSERIF, "700") + path("M-11 4C-4 0 4 0 11 4M-9 8C-3 4 3 4 9 8M-6 11.4C-2 8 2 8 6 11.4", "none", stroke=NAVY, sw=1.5)
    cn_seal(k, "SPEAKER", "25", "716", g(em, 30, 83), ground=script_field)


@tribe("Cherokee Nation Disabled American Veteran")
def cn_dav(k):
    cn_veteran(k, "DISABLED AMERICAN VET", "D4182", g(clubs.dav("#1d4a9c", field="#7fb0dc"), 40, 84, 1.04), 166)


@tribe("Cherokee Nation Bronze Star")
def cn_bronze(k):
    cn_veteran(k, "BRONZE STAR", "B0726", g(ins.medal("bronze_star", 0, 0), 34, 44, 1.42), 94)


@tribe("Cherokee Nation Purple Heart")
def cn_purple(k):
    cn_veteran(k, "PURPLE HEART", "P3051", g(ins.medal("purple_heart", 0, 0), 33, 42, 1.3), 98)


@tribe("Cherokee Nation Silver Star")
def cn_silver(k):
    cn_veteran(k, "SILVER STAR", "S1947", g(ins.medal("silver_star", 0, 0), 34, 44, 1.42), 88)


@tribe("Cherokee Nation Ex-Prisoner of War")
def cn_pow(k):
    cn_veteran(k, "EX PRISONER OF WAR", "X0318", medals.medal("pow", 33, 43, 1.34), 142)


@tribe("Cherokee Nation Veteran of Foreign War")
def cn_vfw(k):
    cn_veteran(k, "VET OF FOREIGN WAR", "V6290", g(clubs.vfw(), 38, 84, .98), 146)


@tribe("Cherokee Nation Delaware Tribe of Indians")
def cn_delaware(k):
    red = "#c3131c"
    k.face = red
    k.add(rect(0, 36, 78, 96, "#0c0b0c"))
    s = circle(0, 0, 33, WHITE) + ins.arc_text("DELAWARE TRIBE OF INDIANS", 26.4, 0, 6, INK, span=232, family=SANS, weight="700") + ins.arc_text("LENAPE", 26, 180, 6.4, INK, span=58, inside=True, family=SANS, weight="700")
    s += path("M-6.6 -15C-3 -18 3 -18 6.6 -15V-5C6 1 3 5 0 7C-3 5 -6 1 -6.6 -5Z", red, stroke=INK, sw=.8) + path("M0 -17.2C3 -17.4 5 -16.4 6.6 -15V-5C6 1 3 5 0 7Z", INK) + path("M-4.4 -8H-1.6M1.6 -8H4.4M-2 1H2", "none", stroke=WHITE, sw=1)
    s += path("M-15 -14V-4M-18 -11H-12", "none", stroke=INK, sw=1.1) + path("M10 -6L18 -16M14 -16H18V-12M12 -13L17 -6", "none", stroke=INK, sw=1)
    s += ellipse(-14, 5, 3.2, 2.7, red) + "".join(circle(x, y, 1.1, red) for x, y in ((-17.6, 1.8), (-15.2, .2), (-12.6, .2), (-10.4, 1.8)))
    s += path("M9 6C12 3 16 4 18 2L17 6L13 9L10 8Z", red) + ellipse(0, 14, 4.2, 5, red) + circle(0, 7.8, 1.5, red) + path("M-3 10.4L-6 8.6M3 10.4L6 8.6M-3 17.6L-5.6 20M3 17.6L5.6 20", "none", stroke=red, sw=1.7, cap="round")
    s += path("M-23 -8L-24 0M-22.6 7L-20 13M23 -8L24 0M22.6 7L20 13", "none", stroke=INK, sw=1.2)
    k.add(g(s, 39, 84))
    cn_head(k, INK, INK)
    k.over(dies.fit("D206", 116, 256, 50, 67, 10.6, "#0c0b0c", .8), lab(150, 145, "OKLAHOMA", 14.6, INK, 146, WIDE, "900"))
    syllabary(k, INK)
    holes(k, ((58, 11), (242, 11), (58, 139), (242, 139)), WHITE, 4)


@tribe("Cherokee Nation Army")
def cn_army(k):
    em = star(0, -4, 21, "#e8c22c", .5) + star(0, -4, 17.6, INK, .48) + star(0, -4, 15.4, "#e8c22c", .46) + star(0, -4, 11, WHITE, .42) + lab(0, 21, "U.S. ARMY", 8.6, NAVY, 38, WIDE, "900")
    cn_seal(k, "ARMY", "AR", "318", g(em, 30, 81))


@tribe("Cherokee Nation Navy")
def cn_navy(k):
    cn_seal(k, "NAVY", "NA", "504", ins.seal("navy", 30, 83, 21))


@tribe("Cherokee Nation Marine")
def cn_marine(k):
    cn_seal(k, "MARINE", "MA", "162", ins.seal("marine", 30, 83, 21), (54, 124, 176, 278))


@tribe("Cherokee Nation Air Force")
def cn_air(k):
    cn_seal(k, "AIR FORCE", "AF", "740", g(medals.af_wings("#16365e", "#16365e", "#16365e"), 29, 82, .6))


@tribe("Cherokee Nation Coast Guard")
def cn_coast(k):
    cn_seal(k, "COAST GUARD", "CG", "935", g(medals.coast_ring(NAVY), 30, 83, .66))


# ------------------------------------------------------------------ Citizen Potawatomi Nation

@tribe("Citizen Potawatomi Nation")
def potawatomi(k):
    red, purple = "#d2383c", "#4a3f9e"
    k.face = "#e6e8ea"
    k.add(rect(5, 5, 290, 140, "none", 8, stroke=red, sw=2.4), path("M8 14C8 10 10 8 14 8H286C290 8 292 10 292 14V33H8Z", purple), rect(8, 35, 284, 1.6, purple))
    s = circle(0, 0, 39, "#2a1c1a") + circle(0, 0, 37.4, "none", stroke=red, sw=1) + circle(0, 0, 28, "#e8e6e2", stroke=red, sw=1.4)
    s += ins.arc_text("GREAT SEAL OF THE CITIZEN POTAWATOMI NATION", 30.6, 0, 4.9, red, span=250, family=SANS) + ins.arc_text("PEOPLE OF THE PLACE OF THE FIRE", 30.6, 180, 4.6, red, span=150, inside=True, family=SANS)
    s += path("M-22 -2L14 -22L16 -19L-20 1Z", "#d8a03c", stroke=INK, sw=.8) + path("M-18 -20L20 0", "none", stroke="#5a3a24", sw=2.6) + path("M15 -6C19 -8 23 -6 24 -2C21 0 18 0 14 -1Z", "#5a6a7a", stroke=INK, sw=.7)
    s += "".join(path(f"M{x} {y}C{x - 3} {y + 5} {x - 3} {y + 9} {x - 1} {y + 13}C{x + 2} {y + 9} {x + 2} {y + 5} {x} {y}Z", c, stroke=INK, sw=.5) for x, y, c in ((-18, 1, "#f4f0e6"), (-14, -1, "#e8b43a"), (18, 1, "#f4f0e6"), (15, 1, red)))
    s += path("M-9 14C-13 4 -7 0 -6 -8C-3 -4 -3 -2 -2 0C-2 -8 2 -10 2 -15C7 -9 5 -4 6 0C7 -2 8 -4 8 -6C12 2 12 8 9 14Z", "#e8482c") + path("M-5 14C-7 8 -3 4 -2 0C1 4 2 2 3 -2C6 4 7 10 5 14Z", "#f4b43a")
    s += "".join(ellipse(x, 15.4, 3.4, 2.2, "#4a342a", rotate=None) for x in (-11, -6, 0, 6, 11)) + lab(0, 23, "NISHNABE", 5, red, 18, SANS, "700")
    k.add(g(s, 48, 82))
    k.over(lab(152, 28, "Citizen Potawatomi", 21, WHITE, 142, HUMAN, "400"), lab(152, 140, "Nation", 20, purple, 50, HUMAN, "400"))
    sticker(k, 247, 17, 29, 14, ("YEAR", "STICKER"), "#e6e8ea", purple, 5.6)
    k.over(dies.fit("C2704", 105, 274, 53, 61, 7.6, red, .78))
    holes(k, ((58, 15), (236, 17), (60, 135), (238, 134)), "#4a4440", 3.2)


# ------------------------------------------------------------------ Modoc Nation

BROWN, GREEN, SKY = "#7a4a34", "#0f6a3c", "#8fdcf8"


EAGLE = ("M-13 -7L-9.6 -5.4L-10.4 -9L-6.4 -5.6L-6 -9.6L-2 -4C0 -3 1.6 -3 3 -2L4.4 -9.6L6.6 -6.6L8.6 -11.4L10 -7.6L13 -10.4C12.6 -4 10 0 6.6 2C9 1.6 11.4 2.4 13.4 4.8"
         "L10.6 5C8 6.6 5 6.6 2.6 6.4L-2.6 11L-3.6 8.8L-7 10.4L-5 5.4C-9.6 3.4 -12 -1 -13 -7Z")


def soaring(c="#4a2f22", hi=None):
    """An eagle gliding to the right, wings raised, tail spread; 26 wide, 22 tall."""
    o = path(EAGLE, c)
    return o + (path("M-9 -3L-3 2M-5 -4L-1 2M8 -6L4 1M10 -5L6 1", "none", stroke=hi, sw=.7) if hi else "")


def modoc_seal(k, cx, cy, r=18, sky="#e8f6fb", land=BROWN, water="#8fd2ea", bird="#4a2f22", ring="#33302e"):
    """An eagle over a lake shore in a ring hung with feathers."""
    o = circle(0, 0, 18, sky) + clip(k, path("M-20 4C-10 0 -4 4 2 8C8 10 14 6 20 4V20H-20Z", water) + path("M-20 -2C-12 -4 -4 0 2 6C-6 10 -14 8 -20 10Z", land), "M-18 0A18 18 0 1 1 18 0A18 18 0 1 1 -18 0Z")
    o += circle(0, 0, 18, "none", stroke=ring, sw=1.4) + g(soaring(bird), 0, -5, .92)
    for i in range(9):
        a = math.radians(158 - i * 17)
        x, y = 18 * math.cos(a), 18 * math.sin(a)
        o += line(round(x, 1), round(y, 1), round(x, 1), round(y + 6, 1), ring, .7) + ellipse(round(x, 1), round(y + 9.4, 1), 1.5, 4.2, WHITE if sky != WHITE else "#e6e2da") + ellipse(round(x, 1), round(y + 12.2, 1), 1.3, 2, ring)
    return g(o, cx, cy, r / 18)


def shasta(x, y, s, snow=WHITE, shade="#9fd0ea", base="#d6eef8"):
    """A broad snow-covered volcano with a shoulder peak; 130 wide, 44 tall."""
    o = path("M0 44L14 34L26 22L34 16L42 20L52 8L60 2L68 4L80 16L96 28L112 36L130 44Z", base) + path("M10 37L26 22L34 16L42 20L52 8L60 2L68 4L80 16L96 28L112 36L96 35L86 30L80 36L72 27L66 38L58 26L50 38L44 27L36 36L28 30L20 37Z", snow)
    o += path("M62 3L68 4L80 16L96 28L110 35L92 31L78 21L72 25L70 14L64 11ZM35 17L42 20L46 16L42 28L38 26ZM52 9L54 16L48 26L50 18Z", shade)
    return g(o + path("M0 44L14 34L26 22L34 16L42 20L52 8L60 2L68 4L80 16L96 28L112 36L130 44", "none", stroke=shade, sw=1), x, y, s)


def firline(x0, x1, y, h, c, seed=5):
    d, x, i = f"M{x0} {y}", x0, 0
    while x < x1:
        t = h * (.45 + ((i * seed * 7) % 11) / 18)
        w = t * .46 + 1.4
        d += f"L{x:.1f} {y - 3:.1f}L{x + w * .3:.1f} {y - t * .45:.1f}L{x + w * .2:.1f} {y - t * .45:.1f}L{x + w * .5:.1f} {y - t:.1f}L{x + w * .8:.1f} {y - t * .45:.1f}L{x + w * .7:.1f} {y - t * .45:.1f}L{x + w:.1f} {y - 3:.1f}"
        x += w
        i += 1
    return path(d + f"L{x1} {y}Z", c)


def flower(cx, cy, c, leaf, edge):
    """An eight-lobed blossom with stepped leaf sprays either side."""
    o = g("".join(g(path("M1 0C3 -4.6 9 -5 9.4 -1.4L8.6 0L9.4 1.4C9 5 3 4.6 1 0Z", c, stroke=edge, sw=.5), rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 1.6, edge), cx, cy)
    for s in (-1, 1):
        for dy in (-7, 7):
            o += path(f"M{cx + s * 8} {cy + dy * .5}H{cx + s * 12}L{cx + s * 15} {cy + dy}", "none", stroke=edge, sw=.6)
            o += "".join(path(f"M{cx + s * (15 + j * 4.6):.1f} {cy + dy}L{cx + s * (20 + j * 4.6):.1f} {cy + dy - 3.6}V{cy + dy + 3.6}Z", leaf) for j in range(3))
    return o


def basket(k, x, y, c, paper, word, flip=False):
    """A stepped, woven end block holding a sticker box; 42 wide, 26 tall."""
    o = path("M0 0H34V6H38V18H34V26H0Z", c) + "".join(rect(3 + i * 4, 2.2, 2.4, 2.4, paper) + rect(3 + i * 4, 21.4, 2.4, 2.4, paper) for i in range(8)) + rect(3, 7, 28, 11, paper)
    k.over(g(o, x + (42 if flip else 0), y, -1 if flip else 1, 1), lab(x + (25 if flip else 17), y + 15.4, word, 7, c, 24, SANS, "700"))


def modoc_frame(k, edge, face, ink=INK):
    k.face = edge
    k.add(rect(7, 6, 286, 138, face, 5, stroke=ink, sw=.7))


def foot_band(k, c, paper, body="OKLAHOMA", w=64):
    """The dotted woven rule along the foot, broken for a word."""
    k.over(rect(8, 131, 284, 9, c), "".join(rect(48 + i * 4, 134.4, 2.4, 2.4, paper) for i in range(17)), "".join(rect(184 + i * 4, 134.4, 2.4, 2.4, paper) for i in range(17)), rect(150 - w / 2 - 4, 131, w + 8, 9, c), lab(150, 138.8, body, 9.4, paper, w, SLAB, "700"))


SLOTS = ((62, 16), (237, 16), (62, 135), (237, 135))


def slots(k, c=WHITE, edge="#4a4a4a"):
    k.over("".join(rect(x - 7, y - 3.4, 14, 6.8, c, 3.4, stroke=edge, sw=.5) for x, y in SLOTS))


@tribe("Modoc Nation Mount Shasta")
def modoc_shasta(k):
    modoc_frame(k, SKY, k.lin([(0, "#8fd8f6"), (.35, "#d8f0fa"), (.6, WHITE), (1, "#eef8f4")]))
    k.add(shasta(9, 50, .96, shade="#8cc6e6", base="#bfe2f2"), firline(8, 292, 113, 36, "#a9d6c0"), firline(8, 292, 114, 22, "#c9e6d8", 3), rect(7.4, 112, 285, 31, "#f4faf8"))
    k.over(lab(150, 14, "CULTURE · HERITAGE · FAMILY", 7, WHITE, 142, SANS, "700", stroke="#5fb4d8", sw=.7), flower(40, 22, "#f2cf2c", "#a9d6c0", "#6a5a24"), flower(259, 22, "#f2cf2c", "#a9d6c0", "#6a5a24"))
    k.over(lab(150, 36, "MODOC NATION", 20, INK, 150, SLAB, "700", stroke=INK, sw=.6))
    k.over(dies.fit("4", 70, 104, 44, 62, 8, GREEN, 1), dies.fit("318", 156, 274, 44, 62, 8, GREEN, .82), modoc_seal(k, 130, 78, 19))
    k.over(lab(150, 128, "MO'DOKNI", 17, GREEN, 84, SLAB, "700", stroke=GREEN, sw=.4), lab(65, 126, "1873", 10, BROWN, 22, SLAB, "700"), lab(232, 126, "1978", 10, BROWN, 22, SLAB, "700"))
    foot_band(k, BROWN, WHITE)
    basket(k, 9, 112, BROWN, WHITE, "MONTH")
    basket(k, 249, 112, BROWN, WHITE, "YEAR", True)
    slots(k)


@tribe("Modoc Nation Bison")
def modoc_bison(k):
    modoc_frame(k, SKY, k.lin([(0, WHITE), (.18, "#f4fcff"), (.4, "#9fe2fa"), (.62, "#c9eefb"), (.8, "#8fdcae"), (1, "#3fae6c")]))
    k.add(g(nw.bison("#f4fbfe"), 128, 42, -1.16, 1.04))
    k.over(lab(150, 24, "MODOC NATION", 20, INK, 146, SLAB, "700", stroke=INK, sw=.6))
    k.over(rect(8, 30, 284, 7.6, "#9fe2fa"), "".join(rect(x, 32.6, 2.4, 2.4, WHITE) for x in list(range(52, 112, 4)) + list(range(188, 248, 4))), lab(150, 37.4, "MO'DOKNI", 9.6, WHITE, 66, SLAB, "700", stroke="#5fb8dc", sw=.6))
    basket(k, 10, 11, "#8fd8f4", "#eafaff", "MONTH")
    basket(k, 248, 11, "#8fd8f4", "#eafaff", "YEAR", True)
    k.over(dies.fit("7", 70, 104, 44, 62, 8, GREEN, 1), dies.fit("205", 154, 274, 44, 62, 8, GREEN, .82), modoc_seal(k, 129, 74, 19))
    dk = "#17623c"
    k.over(rect(7.4, 122, 285, 21, "#3fae6c"), rect(7.4, 122, 285, 4, dk), poly([(128, 126), (174, 126), (151, 138)], dk), rect(7.4, 139.6, 285, 3, dk))
    for x, t, w in ((33, "OKLAHOMA", 36), (99, "1873", 24), (205, "1978", 24)):
        k.over(rect(x - w / 2 - 4, 128, w + 8, 10.4, dk), lab(x, 136.4, t, 8.8, "#8fdcae", w, SLAB, "700"))
    k.over(g(path("M0 18L10 12L18 8L24 2L30 0L38 7L48 12L60 18Z", dk), 230, 122))
    slots(k)


def portrait(c="#2a2622", paper="#e6dfca", mid="#8a7f6c"):
    """An unnamed man with chin-length hair, facing out, in an engraver's line; 76 wide, 78 tall."""
    o = path("M0 78C2 60 12 54 26 52L30 44H46L50 52C64 54 74 60 76 78Z", paper, stroke=c, sw=.8) + "".join(path(f"M{x} 78C{x + 1} 68 {x + (38 - x) * .15:.0f} 60 {x + (38 - x) * .3:.0f} 55", "none", stroke=mid, sw=.8) for x in range(4, 76, 6))
    o += path("M20 34C15 18 22 1 38 0C54 1 61 18 56 34C55 38 51 39 49 36L50 22H26L27 36C25 39 21 38 20 34Z", c) + path("M25 20C25 8 51 8 51 20C52 32 49 41 44 46C41 49 35 49 32 46C27 41 24 32 25 20Z", "#c9bda4", stroke=c, sw=.6)
    o += path("M24 24C24 12 30 6 38 5C46 6 52 12 52 24C50 16 45 11 38 9.6C31 11 26 16 24 24Z", c) + path("M38 0V8", "none", stroke="#8a7f6c", sw=.8) + path("M29.6 25C31.6 23.6 34 24 35.4 25.4M40.6 25.4C42 24 44.4 23.6 46.4 25", "none", stroke=c, sw=1.4) + circle(32.6, 27.6, 1.1, c) + circle(43.4, 27.6, 1.1, c)
    return o + path("M38 27L36.4 34.6H39.8M33.4 39.4C36 38.4 40 38.4 42.6 39.4M29.4 31L31.6 37M46.6 31L44.4 37", "none", stroke=c, sw=.9)


@tribe("Modoc Nation Sesquicentennial")
def modoc_150(k):
    dark, sand, rust = "#2f2d2b", "#c9c0a6", "#8a5036"
    modoc_frame(k, dark, sand)
    k.add(rect(7.4, 6.4, 285, 30, dark))
    k.over(lab(150, 14.6, "CAPTAIN JACK'S BAND OF MODOC INDIANS", 7, sand, 148, SANS, "500"), lab(150, 34.6, "MO'DOKNI", 21, sand, 148, WIDE, "900"))
    k.over(flower(40, 22, "#e6dfca", rust, "#c9c0a6"), flower(259, 22, "#e6dfca", rust, "#c9c0a6"))
    k.add(ellipse(172, 88, 40, 26, "#a89e86", .5), g(portrait(), 132, 41, .94, .86))
    k.over(dies.fit("26", 68, 142, 43, 63, 8.4, "#121110", .84), dies.fit("81", 200, 278, 43, 63, 8.4, "#121110", .84), modoc_seal(k, 35, 66, 21, sand, rust, "#17150f", "#17150f", "#17150f"))
    k.add(g(nw.bison(rust), 48, 108, .25), g(nw.bison(rust), 252, 108, -.25, .25))
    k.over(lab(59, 120, "1873", 7.4, sand, 15, SANS, "700"), lab(240, 120, "2023", 7.4, sand, 15, SANS, "700"), lab(150, 123.6, "SESQUICENTENNIAL", 15, "#121110", 142, WIDE, "900"))
    foot_band(k, "#17150f", sand, "MODOC NATION of OK", 112)
    basket(k, 9, 112, "#17150f", sand, "MONTH")
    basket(k, 249, 112, "#17150f", sand, "YEAR", True)
    slots(k)


@tribe("Modoc Nation Veteran")
def modoc_veteran(k):
    dark, olive, sand = "#464c36", "#6a7154", "#cdbd90"
    modoc_frame(k, dark, "#5c6348")
    k.add(clip(k, ins.wave(4, 34, 300, 100, .1, .4, .9, "#6d7457", "#555c42", "#4d543b", .42, False) + "".join(star(20 + (i * 26) % 104 + (i // 4) * 5, 52 + (i // 4) * 17, 5, "#737a5e") for i in range(16)), "M7.4 6.4H292.6V143H7.4Z"))
    k.add(firline(8, 292, 130, 30, "#363c2a"), shasta(120, 101, .7, sand, "#5c6348", "#a89a72"), firline(8, 292, 132, 14, "#363c2a", 3))
    k.over(flower(40, 20, sand, sand, "#363c2a"), flower(259, 20, sand, sand, "#363c2a"))
    k.over(lab(150, 25, "MODOC NATION", 20, WHITE, 152, SLAB, "700", stroke=WHITE, sw=.6), lab(150, 38.6, "ARMED FORCES VETERAN", 9.6, sand, 130, SLAB, "700"))
    k.over(dies.fit("VET", 24, 128, 44, 62, 9, WHITE, .84), dies.fit("27", 172, 238, 44, 62, 9, WHITE, .84), lab(150, 56, "U S", 12, WHITE, 23, SLAB, "700"), g(ins.eagle_up(WHITE, "#3a402c", WHITE, "#3a402c"), 150, 76, .44), modoc_seal(k, 265, 74, 17, sand, "#3a402c", "#5c6348", "#3a402c", sand))
    k.over(rect(8, 131, 284, 9, "#7d7a58"), "".join(rect(x, 134.4, 2.4, 2.4, "#3a402c") for x in list(range(72, 80, 4)) + list(range(104, 114, 4)) + list(range(186, 196, 4)) + list(range(224, 230, 4))))
    k.over(lab(91, 139, "1873", 8.4, "#2c3122", 18, SLAB, "700"), lab(150, 139, "OKLAHOMA", 9.4, "#2c3122", 64, SLAB, "700"), lab(210, 139, "1978", 8.4, "#2c3122", 18, SLAB, "700"))
    basket(k, 13, 113, sand, "#5c6348", "MONTH")
    basket(k, 245, 113, sand, "#5c6348", "YEAR", True)
    slots(k)


# ------------------------------------------------------------------ Muscogee Nation

def muscogee_seal(k, cx, cy, r=33, band="#5a9a3c", ink="#1c3a1c"):
    """A plow and a sheaf of wheat in a field under clouds, in a lettered green ring."""
    o = circle(0, 0, 33, "#c9b03c") + circle(0, 0, 32, band) + circle(0, 0, 23, "#8fc0e0", stroke=ink, sw=.8)
    body = "".join(ellipse(x, y, rx, ry, "#f4f8fb") for x, y, rx, ry in ((-10, -9, 9, 6), (0, -13, 9, 7), (10, -9, 10, 6))) + path("M-24 -2C-10 -6 10 -5 24 -1V24H-24Z", "#8fae3c") + path("M-24 6C-8 2 10 3 24 7V24H-24Z", "#6a4426")
    body += "".join(path(f"M-24 {10 + i * 4}C-8 {6 + i * 4} 10 {7 + i * 4} 24 {11 + i * 4}", "none", stroke="#43280f", sw=1) for i in range(4))
    o += clip(k, body, "M-23 0A23 23 0 1 1 23 0A23 23 0 1 1 -23 0Z")
    o += path("M-15 1C-8 4 -2 6 4 6L13 -2M4 6L2 11L-5 10L-1 6M4 6L15 1", "none", stroke="#2c1a10", sw=1.8, cap="round") + path("M7 5C5 -1 8 -7 6 -11C10 -9 11 -9 14 -11C12 -5 15 0 12 5Z", "#e3bb3a", stroke="#6a4a14", sw=.7)
    o += ins.arc_text("GREAT SEAL OF THE", 25, 0, 5.4, ink, span=136, family=SANS) + ins.arc_text("MUSCOGEE NATION I.T.", 25, 180, 5.4, ink, span=150, inside=True, family=SANS)
    return g(o, cx, cy, round(r / 33, 3))


@tribe("Muscogee Nation Classic Red")
def muscogee_red(k):
    red = "#c0063c"
    k.face = "#d9dadc"
    k.add(rect(4, 5, 292, 142, WHITE, 8), rect(8, 9, 284, 134, red, 6))
    sticker(k, 21, 21, 28, 18, ("MONTH", "STICKER"), "#2a0a12", "#e0a0ac", 5.6)
    sticker(k, 247, 21, 28, 18, ("YEAR", "STICKER"), "#2a0a12", "#e0a0ac", 5.6)
    k.over(lab(153, 32, "MUSCOGEE NATION", 17, WHITE, 146, SANS, "700"), lab(147, 138, "OKLAHOMA", 16, WHITE, 86, SANS, "700"))
    k.add(muscogee_seal(k, 53, 82, 35))
    k.over(dies.fit("M4207", 108, 268, 52, 58, 9.6, WHITE, .8))
    holes(k, ((63, 22), (231, 22), (63, 135), (231, 135)), WHITE, 3.4)


@tribe("Muscogee Nation Hesci")
def muscogee_hesci(k):
    k.face = k.lin([(0, "#f0dcb8"), (.5, "#ecd2a0"), (1, "#e8cc9c")])
    k.add("".join(ellipse((i * 67) % 300, (i * 41) % 150, 30, 6, "#f8ecd4", .4) for i in range(16)))
    zz = lambda x0, w: "M" + " L".join(f"{x0 + (w if i % 2 else 0)} {-10 + i * 21}" for i in range(9))
    band = "".join(path(zz(x, 24), "none", stroke=c, sw=9) for x, c in ((-26, "#2f7a4a"), (-10, "#6fb878"), (4, "#3f9a5c"), (18, "#8fcc8c"), (28, "#c9e2b4")))
    k.add(clip(k, band, "M0 0H64V150H0Z"))
    k.add(rect(0, 0, 300, 150, "none", stroke="#8fc08c", sw=6))
    sticker(k, 18, 20, 28, 18, ("MONTH", "STICKER"), "#1c2a1c", "#b8c8a8", 5.6)
    sticker(k, 252, 20, 28, 18, ("YEAR", "STICKER"), "#1c2a1c", "#b8c8a8", 5.6)
    k.over(lab(148, 40, "Hesci!", 34, "#a8283c", 80, "'Brush Script MT','Snell Roundhand',cursive", "700", rotate=-4), path("M112 47C134 43 160 41 186 40", "none", stroke="#a8283c", sw=2, cap="round"))
    k.over(dies.fit("H1938", 68, 226, 54, 66, 10.6, "#151310", .8))
    k.add(muscogee_seal(k, 262, 80, 25))
    k.over(rect(46, 127, 200, 14, "#2c3a2a", 7), lab(146, 138.6, "MUSCOGEE NATION", 14, "#e9dcb8", 158, WIDE, "900"))
    k.over("".join(poly([(x - 5, 134), (x, 129.6), (x + 5, 134), (x, 138.4)], "#c9b03c") for x in (57, 236)))


@tribe("Muscogee Nation Scholarship Foundation")
def muscogee_scholar(k):
    dk, green = "#0f3a3c", "#2f8a44"
    k.face = "#f6c558"
    rays = "".join(path(f"M150 96L{150 + 260 * math.cos(math.radians(a)):.0f} {96 + 260 * math.sin(math.radians(a)):.0f}L{150 + 260 * math.cos(math.radians(a + 8)):.0f} {96 + 260 * math.sin(math.radians(a + 8)):.0f}Z", "#ee9a2c") for a in range(-188, 10, 16))
    k.add(clip(k, rays, "M0 0H300V150H0Z"), star(150, 104, 58, "#f2a21c", .62, points=11), star(150, 104, 46, "#f7b93a", .62, points=11), circle(150, 104, 24, "none", stroke="#f2a21c", sw=3), circle(150, 104, 14, "none", stroke="#f2a21c", sw=3))
    crowd = rect(0, 138, 300, 12, dk)
    for i in range(20):
        x, y = 4 + i * 15.6, 122 + (i * 7) % 11
        crowd += ellipse(round(x, 1), y, 4.6, 5.8, dk) + path(f"M{x - 11:.1f} 150C{x - 12:.1f} {y + 12} {x - 8:.1f} {y + 8} {x - 2:.1f} {y + 7}V{y + 3}H{x + 2:.1f}V{y + 7}C{x + 8:.1f} {y + 8} {x + 12:.1f} {y + 12} {x + 11:.1f} 150Z", dk)
        if i % 3 != 1:
            d = 1 if i % 2 else -1
            crowd += path(f"M{x + d * 8:.1f} {y + 14}L{x + d * 10:.1f} {y - 2}L{x + d * 7:.1f} {y - 13}", "none", stroke=dk, sw=3.2, cap="round", join="round") + circle(round(x + d * 7, 1), y - 14, 2.2, dk)
    for x, y, lean in ((62, 98, 6), (96, 104, -5), (128, 108, 4), (178, 106, -4), (214, 98, 8), (238, 106, -6)):
        crowd += path(f"M{x - lean} 132L{x} {y}", "none", stroke=dk, sw=4.4, cap="round") + path(f"M{x - 8} {y - 4}L{x + 1} {y - 8}L{x + 9} {y - 3}L{x} {y + 1}Z", dk) + path(f"M{x + 6} {y - 3}V{y + 4}", "none", stroke=dk, sw=.9)
    k.add(crowd)
    k.over(rect(57, 13, 186, 15, "#1c1a18", 7.5), rect(57, 13, 186, 15, "none", 7.5, stroke="#a8322c", sw=1), lab(150, 24.6, "MUSCOGEE NATION", 12, WHITE, 136, WIDE, "900"))
    k.over("".join(path(f"M{x - 4} 20.5H{x + 4}M{x} 16V25M{x - 3} 17.6H{x + 3}M{x - 3} 23.4H{x + 3}", "none", stroke="#e8dcc0", sw=1) for x in (66, 234)))
    k.over(rect(12, 9, 40, 24, "none", stroke="#8a6a2c", sw=.7), rect(247, 9, 40, 24, "none", stroke="#8a6a2c", sw=.7))
    k.over(g(path("M0 0H7V2H17V9C14 8 11 9 8 7L7 3H0Z", "#fbe6b0", stroke="#5a4a1c", sw=.6), 20, 37), lab(33, 44, "OK", 4.4, INK, 6))
    s = circle(0, 0, 28, "#f8f2e4", stroke="#2a1414", sw=1) + circle(0, 0, 19, "#7a1c22", stroke="#2a1414", sw=1) + circle(0, 0, 13, "#f8f2e4") + path("M-19 0H19M0 -19V19", "none", stroke="#f8f2e4", sw=3) + circle(0, 0, 13, "none", stroke="#2a1414", sw=.8)
    s += path("M-9 13C-6 0 2 -9 14 -13C15 -4 8 6 -4 9L-8 15Z", "#17181a") + path("M-8 14L10 -9M-2 6L-2 0M2 2L3 -4M5 -2L10 -3", "none", stroke="#f8f2e4", sw=.8)
    s += ins.arc_text("MUSCOGEE (CREEK) NATION", 21, 0, 5, "#2a1414", span=172, family=SANS) + ins.arc_text("SCHOLARSHIP FOUNDATION", 21, 180, 4.4, "#2a1414", span=140, inside=True, family=SANS)
    k.over(dies.fit("SF2C7", 72, 234, 44, 70, 9.6, "#121213", .8))
    k.over(muscogee_seal(k, 32, 80, 27), g(s, 268, 82))
    k.over(rect(29, 124, 242, 15, green, 7.5, stroke="#1c4a2a", sw=.8), lab(150, 130.6, "EXERCISING SOVEREIGNTY", 6.6, WHITE, 122, SLAB, "700"), lab(150, 137, "THROUGH TRADITIONAL GIFT-GIVING", 6.6, WHITE, 168, SLAB, "700"))
    k.over("".join(circle(x, 131.4, 5.4, "none", stroke="#1c4a2a", sw=1.2) + circle(x, 131.4, 2.4, "none", stroke="#1c4a2a", sw=1.2) for x in (39, 261)))
    holes(k, ((60, 143), (240, 143)), WHITE, 3)
