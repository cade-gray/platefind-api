"""North Carolina's military and veteran plates: medals, campaign ribbons, the
one-ink service seals, the reserves, the National Guard and the VFW, all on the
First in Flight base (nc_base.flight). Emblems are drawn by eye in this file or
come from medals.py, insignia.py, honors.py and clubs.py."""

import math

import clubs
import dies
import honors as hon
import insignia as ins
import medals
from al_college import sm
from insignia import _mirror, arc_text, facet_star
from kit import OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab, width
from nc_base import BLUE, INK, RED, flight, nc

WHITE = "#ffffff"
BLACK = "#1b1d22"
NAVY = "#17406e"
VET = "#3a78ab"          # the lighter ink of the veteran seals
RET = "#46617f"          # the greyer ink of the reserve and retired seals
CAPTION = "#2f6d9c"


def blob(pts, fill, **kw):
    return path(sm(pts), fill, **kw)


def pen(pts, c, sw=1, close=False, **kw):
    return path(sm(pts, close=close), "none", stroke=c, sw=sw, cap="round", join="round", **kw)


def both(body):
    return body + g(body, s=-1, sy=1)


# ------------------------------------------------------------------ lettering

def base(k, x0, x1, letters=None, sx=281, w=21, h=31, y=40, gap=7.4, fill=INK, n=4, chars=None):
    """The First in Flight base with the number between x0 and x1 and the
    plate letters stacked round sx."""
    flight(k, chars=chars, x0=x0, x1=x1, n=n)
    for i, c in enumerate(letters or ""):
        ww = w * (1.16 if c in "MW" else .4 if c == "I" else 1)
        k.over(dies.run(c, sx - ww / 2, y + i * (h + gap), ww, h, 5.7, ww, fill))


def die(k, body, cx, y, w, h=11.5, s=2, fill=RED):
    """A caption in small plate dies, y its top."""
    k.over(dies.fit(body, cx - w / 2, cx + w / 2, y, h, s, fill, .74))


def rows(k, lines, cx, fill, size=9, anchor="middle", family=SANS, weight="700", **kw):
    """Caption lines, each (words, width, baseline)."""
    for body, w, y in lines:
        k.over(lab(cx, y, body, size, fill, w, family, weight, anchor, **kw))


def upright(k, body, x, y0, y1, size=8, fill=INK):
    """Letters set one under another between y0 and y1."""
    step = (y1 - y0 - size * .72) / (len(body) - 1)
    k.over("".join(lab(x, round(y0 + size * .72 + i * step, 1), c, size, fill, None, SANS, "800") for i, c in enumerate(body) if c != " "))


# ------------------------------------------------------------------ medals

def award(design, letters, x0, x1, sx, art, lines, fill=BLACK, size=8, weight="700"):
    """A medal over or beside its name; lines are (words, width, baseline, centre)."""
    @nc(design)
    def plate(k):
        base(k, x0, x1, letters, sx)
        k.add(art())
        for body, w, y, cx in lines:
            k.over(lab(cx, y, body, size, fill, w, SANS, weight))
    return plate


def drape(stripes, w, foot, h):
    """An open ribbon: a wide bar folding straight to a narrow foot."""
    return ins.ribbon(stripes, w, 0, .6, foot, h)


BRONZE_STRIPES = _mirror([(WHITE, .7), ("#24509c", .5), ("#df2430", 10), (WHITE, 1)], [("#1f4a9c", 3.2)])
SILVER_STRIPES = _mirror([("#123f74", 2.6), (WHITE, 1.4), ("#123f74", 8), (WHITE, 4)], [("#d8323a", 4.6)])
DFC_STRIPES = _mirror([("#124f8e", 2), (WHITE, 2.4), ("#124f8e", 9), (WHITE, 1)], [("#dc3a3c", 3.4)])


def bronze_star(v=False):
    o = drape(BRONZE_STRIPES, 38, 7.6, 20) + facet_star(0, 45.5, 17, "#8f7650", "#2f2418", "#cdb794", .42) + facet_star(0, 45.5, 5, "#7a6340", "#3a2c1a", "#d8c49e", .42)
    if v:
        o += path("M-4 3.4H-1.6L.1 10.6L1.8 3.4H4L1.1 15H-1.1Z", "#d9b45a", stroke="#3a2c10", sw=.5)
    return o


def silver_star():
    y = 45.4
    o = drape(SILVER_STRIPES, 41, 9, 21.6) + facet_star(0, y, 18.4, "#83877a", "#30342c", "#c5c8b8", .42)
    return o + g(medals.laurel(4.6, "#9fa392", "#3a3e34", 14, 1.7), 0, y) + facet_star(0, y, 2.8, "#d8dccf", "#3a3e34", WHITE, .42)


def flying_cross():
    """The four-bladed propeller over a square of rays under the cross."""
    y, c, dk, lt = 43, "#8f9a88", "#2f3a34", "#dfe5da"
    o = "".join(g(path("M4 -13L13 -13L13 -4L4 -4Z", c, stroke=dk, sw=.8) + path("M4 -4L13 -13M4 -7L10 -13M7 -4L13 -10", "none", stroke=lt, sw=.8), 0, y, rotate=a) for a in (0, 90, 180, 270))
    arm = path("M-2.6 -3L-3 -13L-6.4 -12.6L-6 -16.6L-2.6 -16.4L0 -19.4L2.6 -16.4L6 -16.6L6.4 -12.6L3 -13L2.6 -3Z", "#b9c2b2", stroke=dk, sw=.8, join="round") + path("M0 -3V-17", "none", stroke=WHITE, sw=1.2)
    o += "".join(g(arm, 0, y, rotate=a) for a in (0, 90, 180, 270))
    o += "".join(g(path("M0 0C-2.6 -4 -2 -8 0 -11C2 -8 2.6 -4 0 0Z", "#34423c"), 0, y, rotate=a) for a in (0, 90, 180, 270))
    return drape(DFC_STRIPES, 41, 9, 21) + line(0, 20, 0, 25, dk, 1.6) + o + circle(0, y, 1.9, lt, stroke=dk, sw=.6)


def legion_of_merit():
    """The five-armed white cross over gold arrows and a green wreath."""
    back = star(0, 47.6, 15, "#e6b040", .5, 90, stroke="#8a6420", sw=.5) + circle(0, 47.6, 7.6, "none", stroke="#1f6a40", sw=5)
    front = medals.medal("legion_of_merit", 0, 0, 1).replace("#94144f", "#a93072").replace("#b83238", "#b02a5c").replace("#2f8a45", "#e6b040").replace("#14481f", "#8a6420")
    return g(back + front, 46, 27, 1.08)


award("Air Medal Recipient", "AM", 103, 244, 270, lambda: g(medals.medal("air_medal", 0, 0, 1.25).replace("#0d6e9c", "#1d5a96").replace("#dc9a1c", "#ea9455"), 38, 27), [("AIR MEDAL", 58, 117.6, 38)], CAPTION, 8.6, weight="900")
award("Bronze Star Medal Recipient", "BS", 115, 250, 274, lambda: g(bronze_star(), 50, 44), [("BRONZE STAR", 56, 117, 50)], BLACK, 8.4)
award("Distinguished Flying Cross Medal", "FC", 114, 255, 280, lambda: g(flying_cross(), 64, 32.4, .92), [("DISTINGUISHED", 71, 100.4, 64), ("FLYING CROSS", 64, 110.4, 64)], BLACK, 9)
award("Distinguished Service Cross", "DC", 114, 253, 281, lambda: g(medals.medal("dsc", 0, 0, 1.3), 37, 34), [("DISTINGUISHED", 53, 65.5, 78.5), ("SERVICE", 33, 80.5, 78.5), ("CROSS", 25, 95, 78.5)], "#2a78b8", 9)
award("Legion of Merit Medal", "LM", 111, 253, 278, lambda: legion_of_merit(), [("LEGION", 29, 107.4, 46), ("OF MERIT", 38, 116.4, 46)], BLACK, 9.2)
award("Silver Star Medal", "SS", 106, 247, 280, lambda: g(silver_star(), 58, 32.6, .94), [("SILVER STAR", 51, 104, 58), ("FOR GALLANTRY", 71, 115, 58)], BLACK, 9)


@nc("Bronze Star Combat Valor")
def bronze_v(k):
    base(k, 82, 254, chars=k.number(4) + "V")
    k.add(g(bronze_star(True), 44, 41, .97))
    rows(k, (("BRONZE STAR", 61, 38.4),), 44.5, BLACK, 8.6, family=OLDSERIF, weight="900")
    rows(k, (("WITH COMBAT “V”", 58, 112),), 44.5, BLACK, 7.4, family=OLDSERIF, weight="900")
    k.over("".join(lab(279, 46 + i * 16.6, c, 14.5, INK, None, SANS, "800") for i, c in enumerate("VALOR")))


@nc("Congressional Medal of Honor")
def medal_of_honor(k):
    base(k, 203, 277, n=2)
    for body, w, y in (("MEDAL", 74, 38), ("OF", 27, 65), ("HONOR", 80, 91.5)):
        k.over(dies.fit(body, 51 - w / 2, 51 + w / 2, y, 20, 3.3, "#122c54", .72))
    k.add(g(medals.medal("moh_army", 0, 0, 1.42).replace("#58a84a", "#c9c3a8").replace("#1f5a24", "#5a5030").replace("#2f47a0", "#1f3f80"), 125, 38))


@nc("Desert Storm Veteran")
def desert_storm(k):
    base(k, 111, 250, "GV", 271)
    cream, y = "#eeeab4", "#e0b024"
    stripes = _mirror([(BLACK, 1.8), (cream, 4.4), ("#2a5a9c", 1.8), (WHITE, 1.4), ("#d8404a", 2), (cream, 6)], [("#0f4a38", 6.4)])
    o = ins.ribbon(stripes, 35, 0, 22, 8, 36) + path("M-6 35C-6 41 6 41 6 35", "none", stroke="#8a6a14", sw=2.2) + path("M-6 35C-6 41 6 41 6 35", "none", stroke="#f0cc50", sw=1)
    o += circle(0, 58, 16.4, y, stroke="#7a5a10", sw=1) + circle(-3, 54, 11, "#f2d670", .5) + circle(0, 58, 14.6, "none", stroke="#9a7416", sw=.5)
    # tanks and helicopters over the desert, a ship and aircraft over the sea, the shield below
    dk = "#6a4c0c"
    o += path("M-14 57H14M-13.6 61C-9 59.6 -5 62.4 0 61C5 59.6 9 62.4 13.6 61", "none", stroke=dk, sw=.7)
    o += path("M-12 56V53.6H-9.6L-9 51.6H-5.6L-5 53.6H-2.6V56ZM-5.6 52L-1.4 51.4V52.4H-5.6Z M2 60.6L3 58.6H11L10 60.6ZM5 58.6V56.4H8V58.6Z", dk)
    o += path("M-8 48L-4 47L1 47.6L1.6 48.8L-4 49.2Z M-7 46.4H2 M5 50L11 47L9 50.4L11.6 52L7 51.4Z", dk, stroke=dk, sw=.4)
    o += path("M-3 65H3V69C3 71 1 72 0 72.6C-1 72 -3 71 -3 69Z", "#f2d670", stroke=dk, sw=.6) + pen("-10,66 -7,69 -4.4,70", dk, .8) + pen("10,66 7,69 4.4,70", dk, .8)
    k.add(g(o, 45, 36))


@nc("Purple Heart Recipient")
def purple_heart(k):
    base(k, 100, 242)
    y, c, dk = 58, "#a99566", "#4a3c20"
    p = "#5a479c"
    o = ins.ribbon([("#e9e4f4", 3), (p, 30), ("#e9e4f4", 3)], 34, 0, 22, 9, 35) + circle(0, 37.4, 3, "none", stroke=dk, sw=2.2) + circle(0, 37.4, 3, "none", stroke=c, sw=1.1)
    heart = "0,82! -8,75 -15,66 -17,57 -14,48.6 -8,45.6 -2.6,47 0,50! 2.6,47 8,45.6 14,48.6 17,57 15,66 8,75"
    o += blob(heart, c, stroke=dk, sw=1) + g(blob(heart, "none", stroke="#e4d6ac", sw=1.2), 0, 60, .9).replace("translate(0 60)", "translate(0 6.2)")
    o += g(blob(heart, p, stroke=dk, sw=1), 0, 11.6, .8)
    o += path("M-7.4 41.4H7.4V46L4.4 47.4H-4.4L-7.4 46Z", "#6f7a42", stroke=dk, sw=.6) + path("M-3.4 41H3.4V46.4C3.4 48.4 1.4 49.4 0 50C-1.4 49.4 -3.4 48.4 -3.4 46.4Z", "#f4f0ec", stroke=dk, sw=.5) + rect(-3, 43.6, 6, 1.2, "#d0343c") + rect(-3, 46, 6, 1.2, "#d0343c")
    # the profile in the middle
    o += blob("-4.6,72! -4,68 -5,64 -5,59 -2,55 2,55 4,58! 4.4,61 5.6,63.4! 4,64.4 4.2,66.4 2.4,67.4! 2.4,69.4 4.6,72! 0,73.6", c, stroke=dk, sw=.6) + pen("-4.4,60 -1.4,58.4 2.4,58.8", dk, .6) + pen("-3.6,64 -1.6,66 -2,69", dk, .6) + circle(2.4, y + 3.2, .5, dk)
    k.add(g(o, 32, 28))
    b = "#1650b4"
    for i, ch in enumerate("PH"):
        k.over(dies.run(ch, 68, 38 + i * 38.6, 23, 34.4, 6.4, 23, b))
    for body, w, yy in (("PURPLE", 32, 41), ("HEART", 26, 55), ("VETERAN", 39, 69), ("COMBAT", 36, 94.5), ("WOUNDED", 46, 108)):
        k.over(lab(270, yy, body, 8, "#5b569c", w, SANS, "700"))
    k.over("".join(circle(270 + d, 79.4, 1.2, "#5b569c") for d in (-9, 0, 9)))


def access(x, y, w, h, c):
    """The wheelchair symbol as these plates print it, w by h from its top left."""
    o = circle(15.6, 6, 6, c) + path("M15.6 14L17.4 33.6H31.4L38.6 50L43.6 47.4", "none", stroke=c, sw=5, cap="round", join="round") + line(17, 25.4, 28, 25.4, c, 4.4)
    o += path("M9 24.6A17.4 17.4 0 1 0 31.8 46.8", "none", stroke=c, sw=4.4)
    return g(o, round(x, 1), round(y, 1), round(w / 46, 3), round(h / 59, 3))


@nc("Disabled Veteran")
def disabled(k):
    base(k, 114, 254, "DV", 278)
    k.add(access(9, 33, 58, 79, "#1f52b6"))
    upright(k, "DISABLED", 77, 37, 111, 9.4, NAVY)
    upright(k, "VETERAN", 97, 41, 106, 9.4, NAVY)


@nc("Partially Disabled Veteran")
def partially(k):
    base(k, 139, 274)
    k.add(access(17, 33, 56, 79, "#1c2f9c"))
    for i, ch in enumerate("PD"):
        k.over(dies.run(ch, 86, 53 + i * 31, 20, 27, 5, 20, "#15264e"))
    upright(k, "VETERAN", 118, 45, 116, 9, "#15264e")


@nc("Silver Star Disabled Veteran")
def silver_disabled(k):
    base(k, 122, 262)
    k.add(g(drape(_mirror([("#8f9fb0", 2.4), (WHITE, 1.4), ("#8fa6bc", 7.6), (WHITE, 4)], [("#ee8a80", 5)]), 46, 9, 24), 44, 35))
    k.add(access(25, 35, 44, 62, "#1c4f82"))
    k.add(g(star(0, 0, 18.6, "#c4c8b0", .42, opacity=.86, stroke="#7c8272", sw=.7) + facet_star(0, 0, 18.6, "#aeb39c", "#7c8272", "#dcdfcc", .42), 45, 86.5, opacity=.8))
    k.over(lab(44, 110.5, "Silver Star", 8.8, "#2c6a9a", 37, SANS, "700"))
    for i, ch in enumerate("SD"):
        k.over(dies.run(ch, 77, 41 + i * 37, 19.5, 30, 5.2, 19, NAVY))


@nc("Ex-Prisoner of War")
def ex_pow(k):
    base(k, 151, 292)
    k.over(dies.run("PO", 46, 40, 28, 73, 6.6, 34.6, "#1d50b6"), dies.run("W", 115.6, 40, 31, 73, 7, 31, "#1d50b6"))
    upright(k, "PRISONER", 17, 29, 113, 9.6, NAVY)
    upright(k, "OF", 35.4, 40, 56.4, 9.6, NAVY)
    upright(k, "WAR", 35.4, 73, 104, 9.6, NAVY)


# ------------------------------------------------------------------ campaign ribbons

def campaign(design, letters, x0, x1, sx, box, stripes, words, edge=None, fill=RED):
    """box is the ribbon's x, y, w, h; words are (line, width, top, height)."""
    @nc(design)
    def plate(k):
        base(k, x0, x1, letters, sx)
        x, y, w, h = box
        k.add(ins.bar(x, y, w, h, stripes, edge or "none", .8))
        for body, ww, top, hh in words:
            die(k, body, x + w / 2, top, ww, hh, hh * .165, fill)
    return plate


SKYB, NVY, GRN = "#64bdea", "#0f4f96", "#3f8a4e"
campaign("Afghanistan Veteran", "AV", 114, 256, 283, (10.5, 53, 89, 30),
         _mirror([("#3aa05e", 5), ("#d83c50", 12.6), (BLACK, 9.4), (WHITE, 12.6), ("#c0405c", 1.6), (WHITE, 1.4)], [("#20407c", 2.6)]),
         (("AFGHANISTAN", 89, 35, 12.6), ("VETERAN", 74, 89, 12.6)), None, "#cf2f3e")
campaign("Iraq Veteran", "IV", 110, 252, 276, (11.5, 62, 88, 27),
         _mirror([("#f04a3e", 11), (WHITE, 2.6), (GRN, 1.6), (WHITE, 1), (GRN, .8), (WHITE, 3), (BLACK, 10)], [("#b9bd9c", 27)]),
         (("IRAQ", 44, 40, 13.6), ("VETERAN", 73, 98, 13)), None, "#dd3340")
campaign("Korean Conflict Veteran", "KV", 112, 253, 281, (8.5, 59, 92.6, 27.6), _mirror([("#f2fafd", 3.6), ("#1badea", 35)], [("#e6f1f7", 14)]),
         (("KOREAN", 65, 37, 14), ("VETERAN", 74, 95.6, 13)), "#1b8fc0")
campaign("Vietnam Veteran", "VV", 111, 253, 283, (13.5, 60, 92.6, 29.6),
         _mirror([(GRN, 6.4), ("#fbc94c", 20), ("#ee4e34", 6), ("#fbc94c", 11)], [("#ee4e34", 6)]), (("VIETNAM", 75, 37, 12.6), ("VETERAN", 72, 100, 12.6)), None, "#e23c3a")
campaign("War on Terror Veteran", "WT", 114, 254, 281, (10.5, 62, 97, 28),
         _mirror([(SKYB, 11), (NVY, 6), (WHITE, 5), (NVY, 6), (SKYB, 4), ("#f7f03a", 5), (SKYB, 5)], [("#dc2c44", 13)]),
         (("WAR ON TERROR", 93, 39, 13), ("VETERAN", 72, 100, 12.8)), None, "#dc3a44")


@nc("World War II Veteran")
def ww2(k):
    base(k, 119, 261, "WV", 280)
    bow = [("#17406e", 5), ("#3c8a5a", 1.8), ("#f2de3a", 3), ("#ef7a2c", 2.4), ("#e0402c", 1.8), ("#ef7a2c", 2.4), ("#f2de3a", 3), ("#3c8a5a", 1.8), ("#17406e", 2.6), ("#5a4a9c", 1.4), (WHITE, 5)]
    k.add(ins.bar(10.5, 93, 94, 20.6, _mirror(bow, [("#c93c30", 36)]), "#1b2430", 1.4))
    k.over(dies.run("WW", 26, 32, 18.6, 19.6, 4, 22.6, NAVY), rect(74, 32, 3.7, 19.6, NAVY), rect(82, 32, 3.7, 19.6, NAVY))
    die(k, "VETERAN", 57.6, 63, 93, 19, 3.1, NAVY)


# ------------------------------------------------------------------ service seals in one ink

def mix(a, b, t):
    """The colour t of the way from a to b."""
    pa, pb = ([int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (a, b))
    return "#" + "".join(f"{round(u + (v - u) * t):02x}" for u, v in zip(pa, pb))


def spokes(r0, r1, n, c, sw):
    """Short ticks round a ring: the milled or roped rim of a seal."""
    d = ""
    for i in range(n):
        a = math.radians(i * 360 / n)
        b = a + math.radians(220 / n)
        d += f"M{r0 * math.cos(a):.1f} {r0 * math.sin(a):.1f}L{r1 * math.cos(b):.1f} {r1 * math.sin(b):.1f}"
    return path(d, "none", stroke=c, sw=sw)


def band(ink, top, foot, fill=WHITE, spans=(170, 150), size=15.5, inner=72, rope=False, dots=True, letter=None):
    """The lettered ring of a seal, radius 100, laid over whatever is inside it."""
    mid, letter = (inner + 97) / 2, letter or ink
    o = circle(0, 0, mid, "none", stroke=fill, sw=97 - inner) + circle(0, 0, 97, "none", stroke=ink, sw=4.6) + circle(0, 0, inner, "none", stroke=ink, sw=2.4)
    if rope:
        o = circle(0, 0, mid, "none", stroke=fill, sw=97 - inner) + circle(0, 0, 94, "none", stroke=mix(ink, WHITE, .6), sw=11) + spokes(88.6, 99.4, 64, ink, 2.6)
        o += circle(0, 0, 99.4, "none", stroke=ink, sw=1.8) + circle(0, 0, 88.6, "none", stroke=ink, sw=1.8) + circle(0, 0, inner, "none", stroke=ink, sw=2.4)
        mid = (inner + 88) / 2
    r = mid - size * .36
    o += arc_text(top, r, 0, size, letter, span=spans[0], family=SANS, weight="700")
    if foot:
        o += arc_text(foot, r, 180, size, letter, span=spans[1], family=SANS, weight="700", inside=True)
    return o + ("".join(star(x, 6, 4.4, letter) for x in (-mid, mid)) if dots else "")


def air_seal(ink, ring=WHITE, letter=None):
    """Eagle before its cloud over the shield with the winged bolt, thirteen stars round it."""
    lt, md = mix(ink, WHITE, .8), mix(ink, WHITE, .4)
    o = circle(0, 0, 80, WHITE) + "".join(star(round(61 * math.cos(math.radians(a)), 1), round(61 * math.sin(math.radians(a)), 1), 5.4, ink) for a in [-90 + i * 22.6 for i in range(-6, 7)])
    o += blob("-19,-18 -25,-26 -20,-34 -20,-44 -10,-52 0,-54 10,-52 20,-44 20,-34 25,-26 19,-18", lt)
    # shield: sky above, a nebuly line, white below; the bolt with its wings
    sh = "M-25 -8H25L33 0C28 10 31 22 30 34C28 46 12 50 0 57C-12 50 -28 46 -30 34C-31 22 -28 10 -33 0Z"
    o += path(sh, WHITE) + path("M-25 -8H25L33 0C28 10 30 18 30.6 28C26 33 21 33 17 29C13 25 8 25 4 29C1 32 -1 32 -4 29C-8 25 -13 25 -17 29C-21 33 -26 33 -30.6 28C-30 18 -28 10 -33 0Z", lt, stroke=ink, sw=1.6)
    o += path("".join(f"M0 10L{20 * math.cos(math.radians(a)):.1f} {10 + 15 * math.sin(math.radians(a)):.1f}" for a in range(15, 360, 30)), "none", stroke=md, sw=1.4)
    bolt = path("M2 8C8 2 16 0 26 1C24 8 16 13 3 13Z", md, stroke=ink, sw=1.5) + path("M8 8L23 3M8 10.6L19 8", "none", stroke=ink, sw=1.1)
    o += both(bolt) + path("M-2.6 -2H3L1.4 7H4L-1.6 24L0 12H-3Z", ink) + path(sh, "none", stroke=ink, sw=3, join="round")
    o += path("M-14 41C-6 44 6 44 14 41M-9 47C-4 49 4 49 9 47", "none", stroke=md, sw=1.6)
    o += rect(-25, -16, 50, 6, WHITE, 2.4, stroke=ink, sw=1.6) + path("M-19 -16L-15 -10M-9 -16L-5 -10M1 -16L5 -10M11 -16L15 -10", "none", stroke=ink, sw=1.6)
    # the eagle, wings raised, standing on the twisted bar
    wing = path("M5 -34C12 -42 22 -46 47 -58C46 -50 43 -46 39 -44C39 -39 35 -36 31 -34C29 -29 23 -26 17 -26C13 -22 9 -22 6 -23Z", md, stroke=ink, sw=2, join="round")
    o += both(wing + path("M12 -36L41 -52M12 -32L36 -43M13 -28.6L29 -35", "none", stroke=ink, sw=1.7))
    o += path("M-5 -20L-7 -16H-2L-2.4 -21ZM5 -20L7 -16H2L2.4 -21Z", ink) + blob("-7,-38! 0,-41 7,-38! 7.6,-29 4,-20 0,-17.6 -4,-20 -7.6,-29", md, stroke=ink, sw=2) + pen("-3,-34 0,-32 3,-34", ink, 1.3) + pen("-3,-28 0,-26 3,-28", ink, 1.3)
    o += path("M-6 -38C-7 -48 -3 -52 3 -51C7 -50 8 -48 8 -46L14 -43L7 -41.6L6 -38Z", WHITE, stroke=ink, sw=1.9, join="round") + circle(3, -47, 1.4, ink)
    return o + band(ink, "DEPARTMENT OF THE AIR FORCE", "UNITED STATES OF AMERICA", ring, (196, 146), 14.4, letter=letter, dots=False)


def army_seal(ink, ring=WHITE, letter=None):
    """Two flags on crossed staffs, cap and scroll, the cuirass among cannon, drum and shot."""
    lt, md = mix(ink, WHITE, .8), mix(ink, WHITE, .42)
    o = circle(0, 0, 80, WHITE) + path("M-58 -36L-6 12M56 -40L6 12M-22 -46L-4 2M26 -48L6 2", "none", stroke=ink, sw=2.6)
    o += path("M-54 -34L-17 1C-22 12 -34 14 -40 24C-46 30 -56 28 -62 24C-58 10 -60 -10 -54 -34Z", ink, stroke=ink, sw=1.6, join="round")
    o += path("M-32 -12C-36 2 -48 8 -58 12M-25 -5C-30 8 -42 14 -52 25", "none", stroke=lt, sw=3) + "".join(star(x, y, 2.4, WHITE) for x, y in ((-50, -22), (-53, -12), (-45, -14), (-54, -2), (-46, -4), (-39, -8)))
    o += path("M52 -36L18 0C24 10 36 8 44 15C52 20 58 16 63 12C58 0 60 -16 52 -36Z", lt, stroke=ink, sw=1.8, join="round") + blob("34,-6 42,-14 52,-12 56,-3 50,5 40,6", md, stroke=ink, sw=1.2) + pen("38,-4 45,-1 52,-6", WHITE, 1.6)
    o += path("M0 -34V4", "none", stroke=ink, sw=3) + blob("-9,-30! -10,-40 -4,-48 4,-48 6,-44! 10,-40 9,-30! 0,-27", md, stroke=ink, sw=1.8)                   # the liberty cap
    o += blob("-30,-50! -20,-60 0,-61 18,-60 32,-50! 24,-49 18,-52! 6,-55 -10,-54 -18,-50!", lt, stroke=ink, sw=1.7) + pen("-14,-56.6 2,-58 18,-55.6", ink, 1.3)
    o += path("M-60 40L-22 16L-16 24L-38 38L-54 47Z", md, stroke=ink, sw=1.8, join="round") + path("M60 40L24 14L17 23L38 37L55 47Z", md, stroke=ink, sw=1.8, join="round")
    o += "".join(circle(x, y, 9, WHITE, stroke=ink, sw=2.2) + path(f"M{x - 9} {y}H{x + 9}M{x} {y - 9}V{y + 9}M{x - 6} {y - 6}L{x + 6} {y + 6}M{x + 6} {y - 6}L{x - 6} {y + 6}", "none", stroke=ink, sw=1.1) for x, y in ((-37, 37), (38, 37)))
    o += path("M-18 -4C-10 5 10 5 18 -4L22 8C16 16 15 26 20 38H-20C-15 26 -16 16 -22 8Z", md, stroke=ink, sw=2.2, join="round") + pen("-15,9 0,16 15,9", ink, 1.6) + pen("-13,18 0,25 13,18", ink, 1.6) + path("M0 5V37", "none", stroke=ink, sw=1.4)
    o += path("M-24 38H24V45H-24Z", lt, stroke=ink, sw=1.6) + "".join(circle(x, y, 3.8, ink) for x, y in ((-22, 53), (-14, 53), (14, 53), (22, 53), (-18, 47.4), (18, 47.4)))
    o += lab(0, 60, "1775", 13, ink, 26, OLDSERIF, "700")
    return o + band(ink, "DEPARTMENT OF THE ARMY", "UNITED STATES OF AMERICA", ring, (164, 164), 15, letter=letter)


def navy_seal(ink, ring=WHITE, letter=None):
    """A ship under sail behind an eagle spreading over an anchor."""
    lt, md = mix(ink, WHITE, .78), mix(ink, WHITE, .4)
    o = circle(0, 0, 80, WHITE)
    o += path("M-34 -8C-20 -2 24 -2 40 -12L34 6H-28Z", md, stroke=ink, sw=2) + path("M-20 -8V-58M2 -6V-66M24 -8V-56M-34 -10L-50 -20", "none", stroke=ink, sw=2.2)
    for x, y, w in ((-20, -54, 8), (-20, -40, 11), (-20, -25, 13), (2, -62, 8), (2, -47, 11.6), (2, -30, 14), (24, -52, 7), (24, -39, 10), (24, -25, 11)):
        o += path(f"M{x - w * .8} {y}H{x + w * .8}C{x + w} {y + 5} {x + w} {y + 8} {x + w} {y + 11}C{x + w * .4} {y + 8.6} {x - w * .4} {y + 8.6} {x - w} {y + 11}C{x - w} {y + 8} {x - w} {y + 5} {x - w * .8} {y}Z", lt, stroke=ink, sw=1.5)
    o += path("M-70 6C-56 0 -46 8 -34 4C-22 0 -10 8 4 4C18 0 28 8 42 4C54 1 62 6 70 4L60 40C30 66 -30 66 -60 40Z", mix(ink, WHITE, .88)) + pen("-66,14 -50,10 -40,15", md, 1.6) + pen("66,14 50,10 40,15", md, 1.6)
    # anchor lying across, its flukes at the left and ring at the right
    o += path("M-44 46L48 34", "none", stroke=ink, sw=8.4) + path("M-44 46L48 34", "none", stroke=lt, sw=4.6) + circle(54, 33, 6.6, "none", stroke=ink, sw=3.4) + path("M38 24L42 46", "none", stroke=ink, sw=5.4)
    o += path("M-40 26C-54 34 -54 58 -34 64L-38 55L-24 60L-32 72C-58 70 -66 42 -48 22L-54 20L-36 14L-32 32Z", md, stroke=ink, sw=2, join="round")
    wing = blob("7,14! 18,10 24,-2 30,-14 42,-24 62,-30! 60,-20! 61,-12 55,-5! 55,2 48,9! 47,16 39,21! 36,27 24,30 10,30!", md, stroke=ink, sw=2.2) + "".join(pen(p, ink, 1.7) for p in ("22,8 36,-8 57,-22", "24,14 38,0 54,-8", "24,20 38,9 48,6", "22,25 32,18 40,17"))
    o += both(wing) + path("M-8 36L-14 58L-5 54L0 61L5 54L14 58L8 36Z", md, stroke=ink, sw=2, join="round") + path("M-4 40V54M4 40V54", "none", stroke=ink, sw=1.4)
    o += blob("-11,8 0,2 11,8 11,26 0,42 -11,26", lt, stroke=ink, sw=2.2) + pen("-7,16 0,20 7,16", ink, 1.5) + pen("-7,23 0,27 7,23", ink, 1.5) + pen("-5,30 0,33 5,30", ink, 1.5)
    o += blob("-7,10! -7,0 -9,-6 -3,-14 5,-12 7,-4 7,10!", WHITE, stroke=ink, sw=2) + path("M-7 -10L-17 -7L-15 -1L-7 -3Z", ink) + circle(-1.6, -7.4, 1.6, ink)
    return o + band(ink, "DEPARTMENT OF THE NAVY", "UNITED STATES OF AMERICA", ring, (164, 164), 15, letter=letter)


def coast_seal(ink, ring=WHITE, rope=True):
    """Two crossed anchors behind the lettered life ring and shield."""
    lt, md = mix(ink, WHITE, .78), mix(ink, WHITE, .45)
    if rope:
        o = circle(0, 0, 97, WHITE) + circle(0, 0, 94, "none", stroke=mix(ink, WHITE, .5), sw=9) + spokes(89, 99, 72, ink, 2.4) + circle(0, 0, 99, "none", stroke=ink, sw=1.8) + circle(0, 0, 89, "none", stroke=ink, sw=1.8)
    else:
        o = circle(0, 0, 95, ring, stroke=ink, sw=8) + circle(0, 0, 86, "none", stroke=ink, sw=1.4)
    if not rope:
        lt = WHITE
    fluke = "M-5 -62H5V54C13 53 18 49 21 42L14 43L26 27L33 46L27 44C24 58 14 65 0 70C-14 65 -24 58 -27 44L-33 46L-26 27L-14 43L-21 42C-18 49 -13 53 -5 54Z"
    one = path(fluke, lt, stroke=ink, sw=2.8, join="round") + rect(-23, -56, 46, 9, lt, 3, stroke=ink, sw=2.6) + circle(0, -69, 7.4, WHITE, stroke=ink, sw=3.6) + "".join(circle(x, -51.5, 5.2, md, stroke=ink, sw=2) for x in (-23, 23))
    o += g(one, 0, 0, 1.06, rotate=44) + g(one, 0, 0, 1.06, rotate=-44)
    o += circle(0, 0, 44, WHITE, stroke=ink, sw=3) + circle(0, 0, 25.4, WHITE, stroke=ink, sw=2.4)
    o += arc_text("UNITED STATES COAST GUARD", 30.4, 0, 11.6, ink, span=262, family=SANS, weight="800") + arc_text("1790", 30.4, 180, 11.4, ink, span=44, family=SANS, weight="800", inside=True)
    o += path("M-16 -17C-8 -14 8 -14 16 -17V3C15 13 7 17 0 21C-7 17 -15 13 -16 3Z", WHITE, stroke=ink, sw=2) + path("M-16 -17C-8 -14 8 -14 16 -17V-6H-16Z", ink)
    return o + "".join(rect(x, -6, 3.4, 21 - abs(x + 1.7) * .5, ink) for x in (-15, -8.4, -1.7, 5, 11.6))


def marine_seal(ink, foot, dark=False):
    """Eagle, globe and anchor in a roped ring with SEMPER FIDELIS."""
    field = ink if dark else mix(ink, WHITE, .9)
    bird = ins.egA(0, 0, 1, WHITE if dark else mix(ink, WHITE, .5), mix(ink, "#000000", .25), WHITE, mix(ink, WHITE, .3))
    return circle(0, 0, 90, field) + g(bird, 5, -6, .82) + band(ink, "SEMPER FIDELIS", foot, WHITE, (128, 74), 17, 62, True)


SEAL = {"AIR FORCE": air_seal, "ARMY": army_seal, "NAVY": navy_seal, "COAST GUARD": coast_seal}


def service(design, letters, x0, x1, sx, who, status, at, w1, w2, y1, ink=VET, cap=None):
    """A small seal at (x, y, r) over US <branch> and its status in serif capitals."""
    @nc(design)
    def plate(k):
        base(k, x0, x1, letters, sx)
        x, y, r = at
        if who == "COAST GUARD":
            art = coast_seal(ink, mix(ink, WHITE, .86), False)
        else:
            art = SEAL[who](ink, mix(ink, WHITE, .8 if ink == VET else .92))
        k.add(g(art, x, y, round(r / 100, 3)))
        for body, w, yy in (("US " + who, w1, y1), (status, w2, y1 + 9)):
            k.over(lab(x, yy, body, 8.6, cap or mix(ink, "#103050", .3), w, SERIF, "700"))
    return plate


service("Air Force Veteran", "VF", 107, 247, 270, "AIR FORCE", "VETERAN", (48, 61, 27), 64, 43, 98)
service("Army Veteran", "VA", 106, 245, 267, "ARMY", "VETERAN", (53, 63, 28.6), 47, 43, 101.5)
service("Coast Guard Veteran", "VC", 115, 255, 271, "COAST GUARD", "VETERAN", (70, 65, 26.5), 79, 44, 101.5)
service("Navy Veteran", "VN", 108, 247, 268, "NAVY", "VETERAN", (57, 61, 31), 44, 45, 102.5)
service("Retired Air Force", None, 135, 262, 0, "AIR FORCE", "RETIRED", (57, 68, 26), 62, 41, 104, RET)
service("Retired Army", None, 135, 262, 0, "ARMY", "RETIRED", (56, 67, 27.6), 46, 46, 105, RET)
service("Retired Coast Guard", None, 134, 262, 0, "COAST GUARD", "RETIRED", (54, 68, 25.6), 75, 38, 104, RET)
service("Retired Navy", None, 133, 261, 0, "NAVY", "RETIRED", (55, 64, 30), 42, 44, 105, RET)


@nc("Marine Corps Veteran")
def marine_veteran(k):
    base(k, 107, 250, "VM", 273)
    k.add(g(marine_seal("#33618e", "VETERAN"), 51, 72, .395))


@nc("Retired Marine Corps")
def marine_retired(k):
    base(k, 135, 262)
    k.add(g(marine_seal("#3c4f68", "RETIRED"), 57, 73, .37))


def reserve(design, code, x0, x1, art, cx, w, lines, size=9.4):
    """Seal, the two plate letters over the branch, and three figures."""
    @nc(design)
    def plate(k):
        base(k, x0, x1, n=3)
        k.add(g(art(), 50, 76, .395))
        k.over(dies.fit(code, cx - w / 2, cx + w / 2, 51, 28, 4.8, NAVY, .82))
        rows(k, lines, cx, NAVY, size)
    return plate


reserve("Air Force Reserve", "AF", 162, 257, lambda: air_seal("#4b6c93"), 126, 46, (("AIR FORCE", 45, 91), ("RESERVE", 37, 102)))
reserve("Army Reserve", "AR", 162, 256, lambda: army_seal("#57789c", mix("#57789c", WHITE, .8)), 124, 47, (("ARMY", 30, 91), ("RESERVE", 45, 102)))
reserve("Coast Guard Reserve", "CG", 163, 257, lambda: coast_seal("#41648c"), 125, 53, (("COAST GUARD", 60, 91), ("RESERVE", 35, 102)))
reserve("Marine Corps Reserve", "MC", 162, 256, lambda: marine_seal("#1d4a7c", "RESERVE", True), 122, 47, (("MARINE CORPS", 48, 91), ("RESERVE", 29, 101)), 8)
reserve("Naval Reserve", "NR", 160, 255, lambda: navy_seal("#5a7494"), 121, 50, (("NAVAL", 30, 91), ("RESERVE", 41, 102)))


# ------------------------------------------------------------------ units and organizations

def garland(rx, ry, c, dk, gap=26, n=19):
    """Laurel round an oval, open at the top and tied at the foot."""
    half = ""
    for i in range(n):
        t = math.radians(8 + (172 - gap) * i / (n - 1))
        x, y = rx * math.sin(t), ry * math.cos(t)
        a = -math.degrees(t) + 90
        for off, tilt in ((-2, -26), (2, 26)):
            half += clubs.leaf(round(x + off * math.sin(t), 1), round(y + off * math.cos(t), 1), 4, 8, round(a + tilt, 1), c, dk, .7)
    return both(half) + "".join(line(x, ry - 4.4, x, ry + 4.4, dk, 1.1) + line(x + 1.3, ry - 4.4, x + 1.3, ry + 4.4, c, 1.2) for x in (-7.4, -4.6, -1.8, 1, 3.8, 6.6))


@nc("82nd Airborne")
def airborne(k):
    base(k, 110, 238, "AA", 269, 23, 32, 38, 7)
    b, r = "#1f62ae", "#de2a32"
    o = circle(0, 0, 36, WHITE) + garland(36.4, 35, "#3f8a62", "#17452f")
    o += arc_text("82ND AIRBORNE DIVISION ASSOC.", 27.2, 0, 4.7, b, span=116, family=SANS, weight="800") + arc_text("AMERICA'S GUARD OF HONOR", 26.6, 180, 4.7, "#c8323a", span=126, family=SANS, weight="800", inside=True)
    o += path("M-14.4 -19C-5 -23.6 5 -23.6 14.4 -19V-9.4C5 -13.6 -5 -13.6 -14.4 -9.4Z", b) + arc_text("AIRBORNE", 41, 0, 6.6, WHITE, span=33, family=SANS, weight="800", cy=26)
    o += rect(-14.6, -8, 29.2, 29, r, stroke="#8a1a20", sw=.5) + circle(0, 6.6, 11.8, b)
    a = "M1.7 16V-2.6C6 -2.4 8.8 1.4 8.8 6V11.6M1.7 7.4H8.8"
    o += both(path(a, "none", stroke=WHITE, sw=2.3))
    k.add(g(o, 57, 73))


@nc("U.S. Army Special Forces")
def special_forces(k):
    base(k, 128, 269)
    s, dk = "#c9ccd2", "#22242a"
    k.over("".join(dies.run(c, 86, 40 + i * 40, 22, 35, 6, 22, BLUE) for i, c in enumerate("UA")))
    u = "M-13 -34C-21 -36 -23.4 -30 -22.6 -20C-24 -8 -23.6 2 -22.6 9C-20 24 -11 32 0 32C11 32 20 24 22.6 9C23.6 2 24 -8 22.6 -20C23.4 -30 21 -36 13 -34"
    o = path(u, "none", stroke=dk, sw=13, join="round") + path(u, "none", stroke=s, sw=11.8, join="round") + path(u, "none", stroke="#0d0d10", sw=10.2, join="round")
    curl = blob("-20,-40! -10,-41 -4.6,-36 -5,-30 -9,-26.6 -14,-29! -12,-32 -14,-36", "#0d0d10", stroke=s, sw=.9) + blob("-17,-8! -14.6,-3 -10.6,0 -10,4.6 -13,7.6 -17.4,7", "#0d0d10", stroke=s, sw=.9)
    o += both(curl)
    for sx in (1, -1):
        arrow = path("M-33 -28.6L-15.4 -28.2L-20.6 -23.4L-18 -17Z", s, stroke=dk, sw=1) + path("M-31 -27.4L-19.6 -22", "none", stroke=dk, sw=.7)
        arrow += path("M-24 -23.4L30 1.6", "none", stroke=dk, sw=2.8) + path("M-24 -23.4L30 1.6", "none", stroke=s, sw=1.5)
        arrow += path("M20 -7.6L34 -3L32.6 .4L36 2.6L33.4 5L34.4 8.6L19.6 3L16.4 -1.6L20.6 -3.6Z", s, stroke=dk, sw=.9, join="round") + path("M21 -5.4L31.4 -1.6M20.6 .8L32.6 5M24 -4.4L22.4 1M27.6 -3L26 2.4M31 -1.8L29.4 3.6", "none", stroke=dk, sw=.6)
        o += g(arrow, s=sx, sy=1)
    o += path("M0 -39.6L2.2 -34L1.9 -2H-1.9L-2.2 -34Z", s, stroke=dk, sw=1) + line(0, -36, 0, -3, dk, .7)
    o += path("M-9 -4C-5 -2.4 5 -2.4 9 -4L9.4 .4C5 -.4 -5 -.4 -9.4 .4Z", s, stroke=dk, sw=.9) + blob("-2,0! -3.1,8 -2.8,16 -1.4,20.6! 1.4,20.6! 2.8,16 3.1,8 2,0!", "#2c2f36", stroke=s, sw=.8) + "".join(line(-2.2, y, 2.2, y, s, .8) for y in (3.4, 6.4, 9.4, 12.4, 15.4)) + path("M-2 20.6H2L1 24.6H-1Z", s, stroke=dk, sw=.6)
    o += arc_text("DE OPPRESSO LIBER", 23.2, 180, 6.2, s, span=126, family=SANS, weight="600", inside=True, cy=8)
    k.add(g(o, 45, 82, 1.02))


@nc("Gold Star Lapel Button")
def gold_star(k):
    base(k, 116, 257, "GS", 282)
    c, dk, lt = "#a9ac34", "#3f4010", "#dcdc6a"
    o = circle(0, 0, 24.6, "none", stroke=dk, sw=9) + circle(0, 0, 24.6, "none", stroke=c, sw=7.4)
    for i in range(26):
        a = i * 360 / 26
        flip = 1 if a < 180 else -1
        for r, t in ((22.4, 62), (27.2, 118)):
            x, y = clubs.pol(r, a)
            o += clubs.leaf(x, y, 4, 8.4, round(a - flip * (90 - t) + 90, 1), lt if t > 90 else c, dk, .6)
    o += circle(0, 0, 19.6, "#8a5cae", stroke=lt, sw=1.4) + circle(0, 0, 20.4, "none", stroke=dk, sw=.6)
    o += facet_star(0, .8, 12.4, "#a3a436", dk, "#e2e07c", .46) + "".join(g(path("M0 -2.6C2.2 -5 2 -8.6 0 -11C-2 -8.6 -2.2 -5 0 -2.6Z", c, stroke=dk, sw=.6), 0, .8, rotate=i * 72) for i in range(5)) + circle(0, .8, 2.2, "#22351c")
    k.add(g(o, 62, 61))
    k.over(lab(60, 111.6, "Gold Star", 21, "#c9cc48", 84, SERIF, "700", stroke="#7d8028", sw=1))


@nc("Legion of Valor")
def legion_of_valor(k):
    base(k, 155, 292.4)
    n = "#1d3a5c"
    sh = "M-29.6 -26C-20 -23.4 -9 -26 0 -32C9 -26 20 -23.4 29.6 -26C30.4 -4 26 14 0 33C-26 14 -30.4 -4 -29.6 -26Z"
    clip = k.id("lv")
    k.defs.append(f'<clipPath id="{clip}"><path d="{sh}"/></clipPath>')
    # laurel up both sides, with a lettered scroll between it and the shield
    curve = [(12, 32), (19, 27.6), (25.6, 21.4), (31, 14), (35.4, 5.6), (38.4, -3.4), (39.8, -12.6), (39.6, -21.6), (38, -29.6)]
    leaves = ""
    for i, (x, y) in enumerate(curve):
        a = 58 - i * 8.4
        leaves += clubs.leaf(x + 3, y + .4, 7, 14.6, a + 20, "#e9eff4", "#4c6780", .8) + clubs.leaf(x - .4, y - .6, 7, 14.6, a - 14, "#bfcddb", "#4c6780", .8)
    o = both(leaves)
    o += both(path("M31 -29.6L38 -28.4C39.4 -6 34 14 17 28.4L12 22.4C27 9 32 -8 31 -29.6Z", WHITE, stroke=n, sw=.9) + path("M10 22L20 20.4L22.4 28L12.6 31Z", "#1c4f86", stroke=n, sw=.7))

    def along(u):
        """The middle of the right-hand scroll, u from its top to its foot, and its slope."""
        p = [(34.6, -28), (36, -6), (30, 12), (15, 25)]
        c = [(1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3]
        d = [3 * (1 - u) ** 2, 6 * u * (1 - u), 3 * u * u]
        dx, dy = (sum(d[i] * (p[i + 1][j] - p[i][j]) for i in range(3)) for j in (0, 1))
        return sum(q * w[0] for q, w in zip(c, p)), sum(q * w[1] for q, w in zip(c, p)), math.degrees(math.atan2(dy, dx))
    for word, side in (("LEGION", -1), ("ROLAV FO", 1)):
        for i, ch in enumerate(word):
            x, y, turn = along(.1 + .7 * i / (len(word) - 1))
            if ch != " ":
                th = math.radians(turn)
                x, y = x + 1.5 * math.sin(th), y - 1.5 * math.cos(th)
                rot = 180 - turn if side < 0 else turn + 180
                o += lab(round(side * x, 1), round(y, 1), ch, 5, n, None, SANS, "800", rotate=round(rot, 1))
    fld = rect(-32, -34, 64, 70, WHITE) + rect(-32, -34, 11, 70, "#ee5a56") + rect(21, -34, 11, 70, "#ee5a56") + rect(-20.6, -12, 13, 48, "#e8f0f4") + rect(7.6, -12, 13, 48, "#e8f0f4") + rect(-7, -34, 14, 70, "#12508c")
    fld += rect(-32, -34, 64, 21.4, "#2a7dc0") + "".join(star(x, y, 1.9, WHITE) for y, xs in ((-21.4, range(-22, 23, 9)), (-16, range(-26, 27, 9))) for x in xs)
    fld += line(-32, -12.6, 32, -12.6, n, 1.2) + "".join(line(x, -12.6, x, 36, n, .9) for x in (-21, -7, 7, 21))
    o += f'<g clip-path="url(#{clip})">{fld}</g>' + path(sh, "none", stroke=n, sw=2.2, join="round")
    k.add(g(o, 47, 67, .96))
    for body, w, y in (("LEGION", 48, 43), ("OF", 16, 62), ("VALOR", 44, 81)):
        die(k, body, 125, y, w, 12.4, 2.1, NAVY)


def stooping_eagle(c, paper=WHITE):
    """An eagle dropping to strike, wings swept up behind, facing right; about 52 wide and 60 tall."""
    lt, md = mix(c, WHITE, .75), mix(c, WHITE, .35)
    o = blob("3,-6! 5,-13 11,-17.4 18,-17 24,-12 26,-5! 21.6,-7.4 17,-9.6 11,-8.4 8,-3!", md, stroke=c, sw=1)                                         # far wing over the back
    o += blob("-1,5! -7,10 -14,11.6 -20,11! -17.4,14.4 -21,15.6! -17,17.6 -18.6,20.4! -12.4,20.4 -11,23.6! -5,19 1,14 6,10!", md, stroke=c, sw=1)          # tail
    o += pen("-16,14 -8,13.4 -2,9.6", WHITE, .9) + pen("-14,18.4 -7,16.4 0,11.6", WHITE, .9)
    o += blob("2,-6! 9,-9 15,-7.6 18,-3 17,3 12,8.6 5,12.4! 0,12 -3,7 -3,0", lt, stroke=c, sw=1.2)                                                       # breast
    o += "".join(pen(p, c, .8) for p in ("9,-3 11,-1.4 10.6,.6", "13,-3 14.4,-1 13.6,1.4", "7,1 9,2.6 8.4,5", "11,3 12,4.6 10.8,6.4", "3,5 5,6.6 4.4,8.8"))
    o += blob("9,8! 14.6,5 17,8.6 16,14! 12.4,15.4 9.6,12.6", lt, stroke=c, sw=1.1) + blob("1,11! 6.6,8.8 8.6,13 6.6,18.4! 3.4,18.8 .8,15.4", lt, stroke=c, sw=1.1)       # legs
    o += "".join(pen(p, c, 1.6) for p in ("15,14 19.6,14.6 21,17.4", "14.6,14.4 18,17 17.6,20", "14,14.6 14.6,18 13,20.4", "5.6,18.4 10,19.6 11,22.4", "5,18.6 7.4,21.8 6.4,24.6", "4.4,18.6 4,22 1.8,24"))
    # near wing: a bent leading edge and long parted primaries
    o += blob("11,-5! 5,-12 -1,-19.4 -9,-24 -18,-31 -26,-37.6! -25,-31.6 -22.6,-28! -27,-29.6 -26,-24 -22.4,-20.8! -26,-21 -24,-15.8 -20,-13.6! -22.6,-12 -19.6,-8 -15.6,-7.4! -16.6,-4.4 -12,-1.8 -8.4,-2.4! -6,2 0,4.6 6,3.4!", paper, stroke=c, sw=1.3)
    o += blob("11,-5! 5,-12 -1,-19.4 -9,-24! -8,-18 -4,-13 0,-9 4,-4.6 6,3.4!", md, stroke=c, sw=.9)
    o += "".join(pen(p, c, .9) for p in ("-23,-29 -15,-23.6 -8,-17", "-23,-21.6 -14,-17 -5,-10.4", "-20.6,-14 -11,-10 -1,-5", "-16,-8 -8,-5 2,-.6", "-20,-31 -14,-26.6 -8,-21.6"))
    # white head low and forward, heavy hooked beak
    o += blob("11,-11! 15,-14.6 20,-14 23.4,-10.6! 20,-3.4 15,-.4! 13.6,-3 11,-4.6", WHITE, stroke=c, sw=1.2) + pen("12.6,-5 14.6,-7", c, .7) + pen("14.4,-2.8 16.6,-5", c, .7)
    o += blob("22,-12! 26,-11 28.4,-7.4 27.4,-2.6! 26,-5.2 23.4,-6 20.8,-5!", md, stroke=c, sw=1.1) + circle(20, -9.4, 1.1, c) + pen("17.4,-11.6 22,-10.8", c, 1)
    return o


@nc("Pearl Harbor Survivor")
def pearl_harbor(k):
    base(k, 155, 293)
    c = "#2c5a88"
    o = circle(0, 0, 41, WHITE, stroke=c, sw=.9) + circle(0, -1, 30.6, WHITE, stroke=c, sw=1.5)
    o += arc_text("PEARL HARBOR SURVIVORS", 32.6, 0, 7.2, c, span=176, family=SANS, weight="800") + arc_text("DEC. 7, 1941", 32.8, 180, 7, c, span=78, family=SANS, weight="800", inside=True)
    o += "".join(circle(*clubs.pol(36, a), .9, c) for a in (-104, 104))
    k.add(g(o + g(stooping_eagle(c), .4, 4.4, .92), 46, 77))
    rows(k, (("PEARL", 38, 65), ("HARBOR", 51, 90), ("SURVIVOR", 62, 114)), 91, NAVY, 12, "start", weight="600")


@nc("Coast Guard Auxiliary")
def cg_auxiliary(k):
    base(k, 126, 276, chars=k.number(4)[0] + "-" + k.number(4)[1:])
    rows(k, (("COAST", 41, 67.6), ("GUARD", 44, 88.4), ("AUXILIARY", 63, 109.4)), 46, "#1c3354", 11.6, weight="800")
    for i, c in enumerate("CG"):
        k.over(dies.run(c, 86.6, 49 + i * 36.4, 22, 30, 5.2, 22, "#17355e"))


@nc("Marine Corps League")
def mc_league(k):
    base(k, 110, 243, "AF", 266)
    o = circle(0, 0, 28, "#2f241c") + circle(0, 0, 26, WHITE) + circle(0, 0, 18.8, "#e2222a", stroke="#5a1a14", sw=.6)
    o += arc_text("MARINE CORPS LEAGUE", 20.4, 0, 5.2, "#2a201a", span=158, family=SANS, weight="800") + arc_text("SEMPER FIDELIS", 20.4, 180, 5.1, "#2a201a", span=104, family=SANS, weight="800", inside=True)
    o += "".join(circle(x, 2, 1.1, "#2a201a") for x in (-22.4, 22.4)) + ins.egA(1.6, -1, .262, "#d3a748", "#3f3426", "#e9e9e6", "#8f8f8c")
    k.add(g(o, 51, 75, 1.3, 1.46))


def militiaman(ink):
    """The Minute Man statue on its plinth, in one ink."""
    lt = mix(ink, WHITE, .72)
    return hon.minuteman(ink, WHITE, lt, mix(ink, WHITE, .25), mix(ink, WHITE, .5), ink) + ellipse(4, 40, 25, 3, ink)


@nc("Retired National Guard")
def guard_retired(k):
    base(k, 137, 264)
    n = "#17365c"
    k.add(g(militiaman(n), 31, 73, .79))
    k.over(dies.run("NC", 72, 41, 24, 33, 6, 29.6, n))
    rows(k, (("NATIONAL", 57, 86.4), ("GUARD", 39, 98.6), ("RETIRED", 48, 111)), 99, n, 9.6, weight="800")


def missile(c):
    """A slim jet climbing away, seen from below."""
    return path("M0 -14C1.6 -10 1.8 -6 1.8 -2L7 5V7L1.8 5L1.6 9L5 12.6V14L0 12.6L-5 14V12.6L-1.6 9L-1.8 5L-7 7V5L-1.8 -2C-1.8 -6 -1.6 -10 0 -14Z", c, stroke=c, sw=.5, join="round")


@nc("Unassigned National Guard")
def guard_unassigned(k):
    base(k, 131, 264, "NG", 284, 17, 28, 44, 7)
    n = "#2c4870"
    k.add(g(militiaman(n), 74, 81, .69), g(missile(n), 66, 54.6, .82, rotate=28), g(missile(n), 93, 79.6, .82, rotate=28))
    rows(k, (("National", 44, 76), ("Guard", 33, 92)), 38, "#5a6a80", 12.4, family=SERIF, weight="600")


# North Carolina from the longitudes and latitudes of its corners, 100 wide
NC_LINE = "0,21.3! 3,15.8 9.3,13.5 13.8,10.7 19.4,7 26.2,5.9 29.8,0! 95.4,0! 98,8 99.2,17.9! 94,20.4 88,26.9! 81.5,26.2 75.9,30.3 71.9,37.2! 65.3,37! 52.5,24.1! 39.7,23.8! 37,19.3! 22.8,18.6! 13.8,21.3!"


@nc("U.S. Navy Submarine Veteran")
def submarine(k):
    base(k, 113, 240, "SV", 270)
    n = "#1f4468"
    o = path("M-43 0A43 28.6 0 1 1 43 0A43 28.6 0 1 1 -43 0Z", "#f3f5f7", stroke="#3a4046", sw=1.5)
    # the words follow the oval, spaced by the length of its edge
    for body, sgn, half in (("UNITED STATES NAVY", -1, 60), ("SUBMARINE VETERAN", 1, 62)):
        a, b = (36, 21) if sgn < 0 else (39.4, 25)
        steps = [math.radians(-half + i * half / 100) for i in range(201)]
        pts = [(a * math.sin(u), sgn * b * math.cos(u)) for u in steps]
        run = [0]
        for p, q in zip(pts, pts[1:]):
            run.append(run[-1] + math.dist(p, q))
        wide = [width(c, 6.4) for c in body]
        at, total = wide[0] / 2, sum(wide)
        for i, ch in enumerate(body):
            j = min(range(201), key=lambda n_: abs(run[n_] - run[-1] * at / total))
            turn = math.degrees(math.atan2(-sgn * b * math.sin(steps[j]), a * math.cos(steps[j])))
            if ch != " ":
                o += lab(round(pts[j][0], 1), round(pts[j][1], 1), ch, 6.4, "#33383e", None, SANS, "700", rotate=round(turn, 1))
            at += (wide[i] + (wide[i + 1] if i + 1 < len(body) else 0)) / 2
    o += g(path(sm(NC_LINE), n, stroke="#e0b93c", sw=1.6, join="round"), -31, -10, .62)
    for side, gold, x in (("l", False, -40), ("r", True, 0)):
        cid = k.id("d" + side)
        k.defs.append(f'<clipPath id="{cid}"><rect x="{x}" y="-20" width="40" height="40"/></clipPath>')
        o += f'<g clip-path="url(#{cid})">{g(medals.dolphins(gold), 1, -2.6, 1.02)}</g>'
    k.add(g(o, 59, 82))


@nc("Veterans of Foreign Wars")
def vfw(k):
    base(k, 111, 240, "FW", 263)
    n, r, gy = "#1c3352", "#e8202c", "#aeb6bc"
    ray = poly([(-7, -12), (-9.6, -21), (-6, -21), (-6.4, -25.6), (-2.6, -24.4), (0, -29), (2.6, -24.4), (6.4, -25.6), (6, -21), (9.6, -21), (7, -12)], gy, stroke="#4c5a66", sw=.8)
    ray += path("M-4 -13L-5.6 -23M-1.4 -13V-25M1.4 -13V-25M4 -13L5.6 -23", "none", stroke="#6c7984", sw=.7)
    arm = path("M-9 -11L-14.6 -30C-9 -28.6 -4 -28 0 -26C4 -28 9 -28.6 14.6 -30L9 -11Z", r, stroke=n, sw=1.1, join="miter") + path("M-4 -14L-7.4 -23.6C-4.4 -23 -2 -22.4 0 -21.4C2 -22.4 4.4 -23 7.4 -23.6L4 -14Z", WHITE, stroke=n, sw=.8)
    o = clubs.spin(g(ray, s=1.06), 4, 45) + clubs.spin(arm, 4) + circle(0, 0, 16.4, "#23476f", stroke=n, sw=1) + circle(0, 0, 11.4, WHITE, stroke=n, sw=.8)
    o += arc_text("VETERANS OF FOREIGN WARS", 12.6, 0, 3.6, WHITE, span=206, family=SANS, weight="800") + arc_text("OF THE UNITED STATES", 12.6, 180, 3.4, WHITE, span=126, family=SANS, weight="800", inside=True)
    o += g(ins.eagle_up(n, n, "#dfe6ec", n, True), 0, 2, .235) + circle(0, -7.4, 1.9, WHITE, stroke=n, sw=.7)
    k.add(g(o, 56, 78, 1.24))
