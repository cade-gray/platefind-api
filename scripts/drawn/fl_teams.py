"""Florida's team, sport and tourism-game plates: the pro clubs, golf, tennis,
NASCAR, the Olympic plate, swimming and cycling. Team marks are never traced:
each is a generic animal, ball, bolt or flag in the club's colours, or plain
lettering. The service-branch, police and fire plates are in fl_teams2.py."""

import math

import dies
from al_college import sm
from fauna import leaping_dolphin
from fl_base import INK, PAPER, decal, fl, slots
from flora import egret
from kit import OLDSERIF, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from newengland import clip
from sports import basketball
from tx_teams import golfer
from varsity import cat_profile

WHITE = "#ffffff"
SILVER = "#c3c6c8"
GREY = "#a4aaa8"             # the bolt slots of the plates photographed on a grey ground
HEAVY = "'Arial Black','Helvetica Neue',Arial,sans-serif"


def blob(pts, fill, **kw):
    return path(sm(pts), fill, **kw)


def pen(pts, c, sw=1, close=False, **kw):
    return path(sm(pts, close=close), "none", stroke=c, sw=sw, cap="round", join="round", **kw)


def polar(cx, cy, r, a):
    """The point r from (cx, cy) at a degrees clockwise from the top."""
    t = math.radians(a - 90)
    return round(cx + r * math.cos(t), 2), round(cy + r * math.sin(t), 2)


def panel(k, fill, x=6, y=8, w=288, h=135, rx=6, margin="#e4e6e4", stroke=None, sw=None):
    """A coloured field inside the plate's plain margin."""
    k.face = margin
    k.add(rect(x, y, w, h, fill, rx, stroke=stroke, sw=sw))


def face(k, head, num, x0=114, x1=284, y=42, h=74, s=8.8, hx=146, hw=119, hy=28.6, hs=25, body="FLORIDA", chars=None, split=False, slot=WHITE,
         edge="#b9bdb8", box="#26282a", ink="#d4d6d5", word="DECAL", tops=(56, 240), bottoms=(54, 238), at=(253, 14.5, 35, 11), nedge=None, **hkw):
    """The Florida frame with its lettering where this plate prints it: slots,
    DECAL box, the state name (centre hx, width hw) and the number."""
    slots(k, slot, edge, 1, tops, bottoms)
    if box:
        decal(k, box, ink, word, *at)
    if body:
        k.add(lab(hx, hy, body, hs, head, hw, **hkw))
    if split:
        a, b = chars or (dies.letters(k.slug, 3), k.number(2) + dies.letters(k.slug + "/2", 1))
        k.over(dies.fit(a, split[0], split[1], y, h, s, num, .84, edge=nedge), dies.fit(b, split[2], split[3], y, h, s, num, .84, edge=nedge))
    else:
        k.over(dies.fit(chars or dies.letters(k.slug, 3) + k.number(2), x0, x1, y, h, s, num, .82, edge=nedge))


def low(k, x, y, body, size, fill, w, **kw):
    """The bottom line."""
    k.over(lab(x, y, body, size, fill, w, **kw))


# ------------------------------------------------------------------ basketball

@fl("Miami Heat")
def heat(k):
    k.face, pink, blue = "#050506", "#d81e8c", "#2a8cca"
    # a round ball trailing flames up through a plain ring
    ring = "M14 66 A34 9.6 0 1 1 82 66 A34 9.6 0 1 1 14 66 Z"
    k.add(path(ring, "none", stroke="#d3d5d6", sw=4.6))
    tongues = "25,88! 26,76 36,71 38,58! 43,63 44,68! 46,58 44,50 52,42! 51,52 57,57 56,66! 60,63 61,57! 66,68 62,78 65,88!"
    k.add(blob(tongues, pink, stroke=k.face, sw=3.4), g(blob(tongues, blue), 10.6, 26, .76))
    k.add(g(basketball(22.6, blue, k.face, 2), 45, 97, rotate=-28), path("M24.6 104 A22 22 0 0 0 64 108 A25 25 0 0 1 24.6 104 Z", pink))
    k.add(clip(k, path(ring, "none", stroke="#d3d5d6", sw=4.6), "M8 64 H88 V80 H8 Z"))
    k.add(rect(8.6, 132.4, 7.4, 13.6, "none", 1.4, stroke="#d3d5d6", sw=.7), lab(12.3, 143.6, "NBA", 3, "#d3d5d6", 5.6))
    face(k, pink, WHITE, 116, 286, box="#c9cbca", ink="#8e9492", tops=(57, 242), bottoms=(57, 242))
    low(k, 149, 142, "KASEYA CENTER", 14.4, pink, 119, weight="400")


@fl("Orlando Magic")
def magic(k):
    k.face, blue, w = "#030304", "#26429c", "#d6d8da"
    # a plain ball and a loose trail of stars
    for x, y, r, rot in ((16, 62, 8, -80), (31, 72, 9.6, -100), (17, 88, 7.4, -70), (34, 95, 8.4, -95), (33, 52, 6.4, -85)):
        k.add(star(x, y, r + 2, "#3450b0", .4, rot), star(x, y, r, w, .4, rot))
    k.add(circle(72, 79, 28.6, "#4660c0"), g(basketball(26.6, blue, w, 2.6), 72, 79, rotate=14))
    face(k, SILVER, WHITE, 118, 288, y=43, h=74, hx=149, hw=121, box="#c9cbca", ink="#4a4e50", tops=(56, 242), bottoms=(56, 242))
    low(k, 149, 143.4, "ORLANDO MAGIC", 16, SILVER, 143, family="'Futura','Avenir Next','Helvetica Neue',Arial,sans-serif")


# ------------------------------------------------------------------ football

def skull():
    """A grinning skull from the front, 20 wide and 28 tall about 0, 0."""
    w, d, sh = "#e2e4e4", "#17181a", "#a7abae"
    o = blob("-9.8,-6 -7.6,-12.4 0,-15 7.6,-12.4 9.8,-6 9.4,-1 7.6,3! 7.4,8 5,12.4 0,14 -5,12.4 -7.4,8 -7.6,3! -9.4,-1", w, stroke=d, sw=2.4)
    o += blob("4,-13.4! 9,-9 9.4,-2 7.4,3! 7,9 4.6,12.4! 5.8,5 7,-1 7,-7", sh)
    side = blob("-7.4,-3.4! -4.4,-1.8 -1.8,.4! -2.4,3 -5,3.2 -7,1", d) + pen("-8,-5 -4.6,-3.6 -1.6,-1.6", d, .8) + pen("-7.4,5 -5.4,6.6", d, .8)
    o += side + g(side, s=-1, sy=1) + poly([(0, 2.6), (1.5, 5.8), (0, 5), (-1.5, 5.8)], d)
    o += blob("-5.6,7.4! 0,9 5.6,7.4! 4.4,10.8 0,12 -4.4,10.8", d)
    return o + path("M-4.6 8.2 L-4 10 H-2.6 V8.7 Z M-2 8.8 V10.6 H-.3 V9.2 Z M.3 9.2 V10.6 H2 V8.8 Z M2.6 8.7 V10 H4 L4.6 8.2 Z", w)


def sabre():
    """A curved sword, hilt at 0, 0 and point up at (0, -44)."""
    d = "#17181a"
    return (blob("-2,0! -2.6,-16 -1,-32 4,-44! 3.6,-30 2.8,-16 2.4,0!", "#c9ccce", stroke=d, sw=1.4) + pen("1,-2 .6,-18 2.4,-34", "#7e8488", .7) +
            blob("-5,-1.6! 0,.4 5,-1.6! 4.4,2.6 2,4 2.2,9 0,11.6 -2.2,9 -2,4 -4.4,2.6", "#8d9296", stroke=d, sw=1.4))


@fl("Tampa Bay Buccaneers")
def buccaneers(k):
    k.face, red, pew, blk = "#1c2224", "#c0203a", "#8b8f8a", "#0d0e0f"
    # a plain red flag flying left from a pole, skull and crossed sabres on it
    flag = ("99,42! 84,38 70,42 56,47 40,46 24,40 12,42! 17,50 12,57! 19,64 13,71! 19,78 12,86! 26,84 42,91 56,92 70,87 84,83 99,87!")
    k.add(line(101, 36, 101, 124, pew, 7.4), line(101, 36, 101, 124, blk, 5), line(101, 37, 101, 123, "#c6c9ca", 2.6), circle(101, 35, 3.6, "#c6c9ca", stroke=blk, sw=1.2))
    k.add(path(sm(flag), pew, stroke=pew, sw=6, join="round"), path(sm(flag), blk, stroke=blk, sw=3, join="round"), path(sm(flag), red))
    k.add(clip(k, pen("84,38 80,60 84,83", "#8f1428", 5, opacity=.45) + pen("40,46 35,66 42,91", "#8f1428", 5, opacity=.45), sm(flag)))
    k.add(g(sabre(), 78, 80, .86, rotate=-58), g(sabre(), 40, 82, .86, rotate=58), g(skull(), 59, 65, .98))
    face(k, SILVER, WHITE, 116, 285, y=41, h=75, hx=149, hw=118, box="#c9cbca", ink="#3a3e40", tops=(57, 240), bottoms=(56, 239))


@fl("Jacksonville Jaguars")
def jaguars(k):
    k.face, gold, teal, blk = PAPER, "#cf952c", "#1c7f9c", "#16181a"
    cat = cat_profile(blk, gold).replace("#c8505a", teal)
    k.add(g(cat, 56, 76, .78))
    k.add(rect(4, 121, 292, 25, "#26292b"))
    face(k, "#207f9e", INK, 119, 283, y=45, h=70, hx=149, hw=121, slot=GREY, edge="#8a908e", tops=(61, 239), bottoms=(61, 238))
    low(k, 150, 141, "JACKSONVILLE JAGUARS", 20, gold, 222, family="'Arial Narrow','Helvetica Neue',Arial,sans-serif")


@fl("Miami Dolphins")
def dolphins(k):
    aqua, orange, navy = "#0a8391", "#dc4a1e", "#0c4a86"
    panel(k, aqua)
    cx, cy = 59, 78
    rays = [polar(cx, cy, (30) if i % 2 == 0 else 23, i * 360 / 48 + 3) for i in range(48)]
    k.add(poly(rays, orange, stroke="#f0ece4", sw=1.4), poly(rays, orange), circle(cx, cy, 20.4, "#e8ebec"))
    k.add(g(g(leaping_dolphin("#12919f", navy, "#e8ebec"), -28, -34), 58, 78, 1.0, rotate=16))
    face(k, SILVER, WHITE, 118, 279, y=47, h=66, s=8.4, hx=149, hw=114, hy=35, hs=23, box="#d3d6d4", ink=aqua, tops=(62, 237), bottoms=(62, 238),
         at=(249, 22, 34, 10.5))
    low(k, 119, 135, "MIAMI", 11, orange, 55, family=HEAVY, style="italic")
    low(k, 179, 135, "Dolphins", 13.6, "#e4e6e6", 62, style="italic")


# ------------------------------------------------------------------ hockey

def shield(cx, top, w, h, sag=5):
    """A crest with a domed top and straight-ish sides down to a point."""
    a, b = cx - w / 2, cx + w / 2
    return (f"M{a} {top + sag} C{cx - w * .25} {top - sag * .2} {cx + w * .25} {top - sag * .2} {b} {top + sag} "
            f"C{b + 2} {top + h * .5} {cx + w * .36} {top + h * .78} {cx} {top + h} C{cx - w * .36} {top + h * .78} {a - 2} {top + h * .5} {a} {top + sag} Z")


def palm(x, y, h, c, lean=0, s=1.0, **kw):
    """A palm in silhouette: foot at (x, y), crown h above."""
    tx, ty = x + lean, y - h
    o = path(f"M{x - 1.7 * s} {y} C{x - 1 * s + lean * .2} {y - h * .5} {tx - 1 * s} {ty + h * .3} {tx - .8 * s} {ty} L{tx + .8 * s} {ty} "
             f"C{tx + 1.6 * s} {ty + h * .3} {x + 2 * s + lean * .2} {y - h * .5} {x + 1.9 * s} {y} Z", c)
    for a, n in ((-172, 19), (-150, 22), (-122, 18), (-96, 16), (-66, 18), (-34, 22), (-8, 19), (14, 15), (168, 15)):
        t = math.radians(a)
        ex, ey = n * s * math.cos(t), n * s * math.sin(t) + n * s * .42
        mx, my = n * s * .55 * math.cos(t), n * s * .62 * math.sin(t) - 2.6 * s
        nx, ny = -(ey) / (n * s) * 2.6 * s, ex / (n * s) * 2.6 * s
        o += path(f"M{tx:.1f} {ty:.1f} Q{tx + mx - nx * .3:.1f} {ty + my - abs(ny):.1f} {tx + ex:.1f} {ty + ey:.1f} "
                  f"L{tx + ex * .8:.1f} {ty + ey * .72 + 2.2 * s:.1f} L{tx + ex * .7:.1f} {ty + ey * .5:.1f} L{tx + ex * .56:.1f} {ty + ey * .4 + 2.4 * s:.1f} "
                  f"L{tx + ex * .45:.1f} {ty + my * .4 + ey * .1:.1f} Z", c)
    return g(o, **kw)


def crest(cx, top, w, h):
    """A plain heater shield: a flat top, short straight sides, a curved taper."""
    a, b = cx - w / 2, cx + w / 2
    return f"M{a} {top} H{b} V{top + h * .42} C{b} {top + h * .7} {cx + w * .26} {top + h * .88} {cx} {top + h} C{cx - w * .26} {top + h * .88} {a} {top + h * .7} {a} {top + h * .42} Z"


def panther_head(tan="#b8965a", dk="#0a1428", lt="#efe6d2", hi="#d3b67e"):
    """A tan panther's face from the front, ears up, about 60 wide and 58 tall round 0, 0."""
    ear = blob("-10,-19! -16,-29 -27,-31! -30,-20 -25,-8!", tan, stroke=dk, sw=1.8) + blob("-15,-19! -18,-25 -24,-27! -26,-20 -22,-13!", dk)
    o = ear + g(ear, s=-1, sy=1)
    o += blob("0,-22 -12,-21 -23,-12 -27,1 -23,12 -15,19 -9,26 0,29 9,26 15,19 23,12 27,1 23,-12 12,-21", tan, stroke=dk, sw=2)
    side = blob("-2,-20! -9,-18 -18,-11! -12,-11 -5,-7 -2.6,2!", hi) + blob("-22,-6! -14,-7.6 -6,-1! -8,3 -15,3 -20,0!", dk) + blob("-18.6,-3.6! -13,-4.4 -8.4,-.4! -12,1.6 -16,.6!", "#f0d24a") + ellipse(-12.4, -1.6, 1.2, 2, dk)
    side += blob("0,9! -5,7 -12,10 -13,16 -8,20 -2,18 0,15!", lt, stroke=dk, sw=1) + "".join(circle(x, y, .8, dk) for x, y in ((-9, 13), (-6, 15.4), (-10, 16)))
    side += path("M-13 13 L-25 10 M-13 15.4 L-25 16 M-12 18 L-22 22", "none", stroke=lt, sw=.9) + pen("-26,-2 -20,4 -17,11", dk, 1.4) + pen("-5,-8 -5,2 -6,8", dk, 1.2)
    o += side + g(side, s=-1, sy=1) + blob("-6,5! 0,3.6 6,5! 3.6,9 0,11! -3.6,9", dk)
    # the jaw under the muzzle
    return o + blob("-9,20! -4,19.4 0,15.6! 4,19.4 9,20! 6,25 0,26.6 -6,25", dk) + blob("-5,23! 0,21.8 5,23! 3,26.4 0,27.4 -3,26.4", lt)


@fl("Florida Panthers")
def panthers(k):
    dk, tan, red, w = "#0a1428", "#a98a4e", "#c1121f", "#f2f2f0"
    k.face = k.lin([(0, "#a80f1f"), (.35, "#c41626"), (1, "#a30e1c")])
    for x, y, h, ln, s in ((20, 150, 116, 6, 1.6), (62, 150, 128, -8, 1.5), (128, 150, 120, 6, 1.7), (196, 150, 128, 4, 1.6), (246, 150, 112, -6, 1.8), (290, 150, 126, -8, 1.5)):
        k.add(palm(x, y, h, "#780a16", ln, s, opacity=.42))
    k.add(path(crest(58, 42, 66, 77), dk, stroke="#c9cbd2", sw=1.8, join="round"), path(crest(58, 45.4, 59, 69.6), "none", stroke=tan, sw=1.8),
          rect(29.6, 46.4, 56.8, 13, red), rect(29.6, 59.4, 56.8, 1.8, tan), lab(58, 56.6, "FLORIDA", 10.4, w, 46, "'Arial Narrow','Helvetica Neue',Arial,sans-serif"))
    k.add(g(panther_head(), 58, 85, .72))
    face(k, SILVER, WHITE, 115, 283, y=43, h=74, hx=149, hw=117, box="#d3d6d4", ink="#c4434e", tops=(57, 239), bottoms=(57, 239), at=(252, 17, 34, 11))
    low(k, 122, 142, "FLORIDA", 12.4, WHITE, 40, family=HEAVY, style="italic")
    low(k, 170, 142, "PANTHERS", 12.4, "#111111", 49, family=HEAVY, style="italic")
    cat = blob("0,3! 4,.6 10,1 15,0 19,1.6 21,4! 17,5 15,5.4! 17,8! 14,7 11,5.4 7,5.6 3,8! .6,8 3,5", tan, stroke="#111111", sw=.7)
    k.over(g(cat, 77, 133.4), g(cat, 219, 133.4, s=-1, sy=1))


@fl("Tampa Bay Lightning")
def lightning(k):
    k.face, w = "#0a2a94", "#dfe1e2"
    # a plain zigzag bolt across a ring
    k.add(circle(42, 81, 30, "none", stroke=w, sw=4.6))
    bolt = [(56, 40), (24, 84), (40, 84), (28, 122), (62, 74), (46, 74)]
    k.add(poly(bolt, "#0a2a94", stroke="#0a2a94", sw=7), poly(bolt, w))
    face(k, SILVER, WHITE, 105, 284, y=43, h=76, hx=139, hw=126, hy=30, box="#d3d6d4", ink="#0a2a94", tops=(44, 239), bottoms=(43, 239), at=(252, 15, 36, 11))


# ------------------------------------------------------------------ baseball

@fl("Miami Marlins")
def marlins(k):
    k.face, blue, red, w = "#040506", "#2a9ad8", "#d63a34", "#b9bfc4"
    # a marlin leaping to the right over the city's name
    fish = "84,38! 70,45 62,49! 64,53 58,60 48,68 38,78 30,90 27,99! 18,104 11,103! 18,97 21,91! 15,86 12,79! 20,82 26,83! 30,70 38,58 47,49 57,44 68,42!"
    k.add(blob(fish, "#0c3f63", stroke=blue, sw=1.5), blob("62,49! 64,53 58,60 48,68 38,78 30,90! 34,76 43,64 53,55!", w))
    k.add(blob("53,45! 48,34 40,29! 40,37 35,41 33,49! 30,53 29,60 28,68! 36,58 44,50!", blue), blob("50,64! 54,72 52,80! 46,75 44,70!", red), pen("52,48 47,56 48,63", red, 1.2),
          circle(59, 48, 1.3, WHITE), pen("62,49 67,46.6", red, .9))
    word = dict(family="'Avenir Next Condensed','Arial Narrow','Helvetica Neue',Arial,sans-serif", weight="800")
    k.add(g(lab(43, 108, "Miami", 31, "#04527e", 79, stroke=blue, sw=3.2, **word) + lab(43.7, 108.7, "Miami", 31, "#040506", 79, stroke="#e06a78", sw=1.2, **word) +
          lab(43, 108, "Miami", 31, "#040506", 79, **word), 24, 0).replace('translate(24 0)', 'translate(24 0) skewX(-13)', 1))
    k.add(rect(0, 122.6, 141, 1.8, blue), rect(141, 122.6, 159, 1.8, red))
    face(k, SILVER, WHITE, 106, 284, y=41, h=70, hx=140, hw=125, box="#d3d6d4", ink="#3a3e40", tops=(43, 236), bottoms=(43, 236), at=(251, 15.6, 35, 10.6))
    low(k, 140, 138, "MIAMI MARLINS", 13, blue, 140, weight="600")


@fl("Tampa Bay Rays")
def rays(k):
    k.face, navy, sky = PAPER, "#16264a", "#8fbce6"
    f = dict(family=OLDSERIF, weight="700")

    def word(c, dx=0, dy=0):
        return (lab(23 + dx, 88 + dy, "R", 50, c, 27, **f) + lab(71.4 + dx, 85 + dy, "AYS", 34, c, 66, **f) +
                blob(" ".join(f"{x + dx},{y + dy}{m}" for x, y, m in ((26, 70, "!"), (31, 82, ""), (39, 93, ""), (52, 97.4, ""), (66, 95, ""), (74, 88, "!"),
                                                                    (68, 97.6, ""), (54, 101.6, ""), (38, 98, ""), (28, 87, ""), (21, 71, "!"))), c))
    k.add(word(sky, 1.4, 1.3), word(navy))
    k.add(poly([polar(33.4, 66, r, a) for a, r in ((0, 9), (24, 2), (45, 4.6), (66, 2), (90, 9), (114, 2), (135, 4.6), (156, 2), (180, 9), (204, 2),
                                                   (225, 4.6), (246, 2), (270, 9), (294, 2), (315, 4.6), (336, 2))], "#f0c24a"), circle(33.4, 66, 1.6, "#fdf0c4"))
    face(k, None, "#2c2e86", 118, 279, y=44, h=67, s=8.4, body=None, box=navy, ink="#9fb0cc", slot=PAPER, edge=PAPER, at=(250, 17, 32, 9.6))
    for x, y in ((63, 14), (238, 14), (63, 134), (238, 133)):
        k.add(circle(x, y, 3.6, "#6e7678"))
    k.add(lab(151.2, 31.2, "FLORIDA", 25, sky, 113), lab(150, 30, "FLORIDA", 25, navy, 113))
    low(k, 150, 135.4, "raysbaseball.com", 16.4, navy, 138)


# ------------------------------------------------------------------ soccer

@fl("Orlando City Soccer")
def orlando_city(k):
    k.face = k.lin([(0, "#52168a"), (1, "#460f74")])
    gold, pur, w = "#c4a24c", "#4b1280", "#dcd6e6"
    k.add(path(shield(149, 41, 58, 69, 7), pur, stroke="#8f6cb4", sw=3), path(shield(149, 41, 58, 69, 7), pur, stroke=pur, sw=1.8),
          path(shield(149, 42.4, 54, 65, 6.6), "none", stroke=w, sw=1.8))
    cx, cy = 149, 71
    mane = [polar(cx, cy + (1 if math.cos(math.radians(i * 9)) < 0 else 0), 23 if i % 2 == 0 else 16.6, i * 9 + 2 * (i % 2)) for i in range(40)]
    k.add(poly(mane, gold))
    head = "137,66! 137,61 141,58 149,57 157,58 161,61 161,66! 160,74 157,80 154,86 149,89 144,86 141,80 138,74"
    k.add(blob(head, gold, stroke=pur, sw=2.4))
    ear = blob("136.4,63! 135,58 139,56 142,58.4!", gold, stroke=pur, sw=1.2)
    half = (blob("139.6,67! 144,68 147,70.6! 143.6,71.6 141,70!", pur) + pen("140,64 145,65 147.4,68 146.8,75", pur, 1.2) + pen("142,76 143.4,82 147,85.4", pur, 1) +
            path("M137 77 L132.6 76.4 M137.6 80 L133.4 80.6", "none", stroke=pur, sw=1) + ear)
    k.add(half, g(half, 2 * cx, 0, -1, 1), blob("145.4,75! 149,74.4 152.6,75! 150.6,78 149,79! 147.4,78", pur), pen("149,79 149,81", pur, 1), pen("144.6,82.6 149,80.8 153.4,82.6", pur, 1.2),
          path("M149 58.6 V64 M146.4 59 L147.4 63 M151.6 59 L150.6 63", "none", stroke=pur, sw=.9))
    k.add(rect(0, 128.6, 149, 2, w), rect(149, 128.6, 151, 2, gold))
    face(k, "#d6d2dc", WHITE, y=40, h=75, s=9, split=(8.6, 112, 185, 288), hx=149, hw=130, hy=28.4, family="'Futura','Avenir Next','Helvetica Neue',Arial,sans-serif", style="italic",
         box="#d3d6d4", ink="#4a4e50", tops=(55, 241), bottoms=(55, 241), at=(256, 12.6, 35, 10.6))
    low(k, 149, 146.4, "ORLANDO CITY", 12, "#d6d2dc", 101, family="'Futura','Avenir Next','Helvetica Neue',Arial,sans-serif", weight="600")


@fl("Inter Miami CF")
def inter_miami(k):
    k.face, pink, w = "#040405", "#c87a94", "#dfe2e4"
    # two standing egrets back to back, a sun between them
    bird = egret(k.face, w, "#b9c2c8")
    legs = path("M16 70 V103 H22 M26 70 V103 H32", "none", stroke=pink, sw=2.6, cap="round")
    one = g(legs + bird, 54.6, 44, .66)
    k.add(circle(53, 50, 6, pink), "".join(poly([polar(53, 50, 11.4, a), polar(53, 50, 7.4, a - 9), polar(53, 50, 7.4, a + 9)], pink) for a in range(0, 360, 30)), one, g(one, 106, 0, -1, 1))
    face(k, pink, WHITE, 118, 287, y=42, h=74, hx=148, hw=120, hy=30, box="#d3d6d4", ink="#3a3e40", tops=(55, 239), bottoms=(56, 239), at=(253, 15.4, 35, 10.6))
    low(k, 148, 140, "INTER MIAMI CF", 13, pink, 145, family="'Avenir Next','Futura','Helvetica Neue',Arial,sans-serif")


# ------------------------------------------------------------------ racing, golf, tennis

@fl("NASCAR")
def nascar(k):
    panel(k, "#eceded", margin="#dfe1e1", rx=7)
    bars = ((25, 32, "#dba51c"), (34.5, 40, "#dba51c"), (43, 54.6, "#b8121c"), (57.4, 66, "#b8121c"), (72, 90.6, "#1553a4"))
    k.add(clip(k, "".join(poly([(a, 8), (b, 8), (b - 36, 143), (a - 36, 143)], c) for a, b, c in bars), "M12 8 H288 V143 H14 Q8 143 8 137 V14 Q8 8 14 8 Z"))
    face(k, INK, INK, 120, 281, y=45, h=66, s=8.4, hx=151, hw=113, hy=33, hs=22.6, tops=(65, 239), bottoms=(65, 239), at=(251, 20, 33, 10))
    low(k, 151, 137.6, "NASCAR", 20, INK, 80, family=HEAVY, style="italic")


@fl("Golf Capital of the World")
def golf(k):
    k.face = k.lin([(0, "#d8e2e6"), (.45, "#dde6e6"), (.62, "#f0e9a8"), (.76, "#c9d482"), (.86, "#7da04c"), (1, "#4f7d42")])
    for x, h, ln, s in ((32, 112, 10, 2.1), (250, 114, 12, 2.1)):
        k.add(palm(x, 150, h, "#a9c5b6", ln, s, opacity=.75))
    dome = "M107 92 V54 C112 34 128 27 146 27 C164 27 179 34 185 54 V92 Z"
    k.add(path(dome, k.rad([(0, "#e6dc8c"), (.55, "#e8cc4a"), (1, "#eabf24")], .5, .6, .62)), rect(107, 92, 78, 26, "#93ae9e"), rect(107, 91.4, 78, .9, "#7d8f58"))
    k.add(path("M0 108 C40 112 74 116 107 117 C130 119 165 119 186 117 C224 116 262 112 300 108 V130 H0 Z", k.lin([(0, "#a8bd5a"), (1, "#6e9440")])),
          path("M0 124 C60 128 240 128 300 124 V150 H0 Z", "#4f7f45"))
    # grass and low palmettos along the ground
    k.add(path("".join(f"M{x} {122 + (x * 7) % 9} l{(x * 5) % 3 - 1.4:.1f} {-5 - (x * 3) % 5}" for x in range(4, 298, 4)), "none", stroke="#8fae4c", sw=.8, cap="round"))
    for cx, cy, r, c in ((38, 118, 17, "#7f9f86"), (62, 124, 15, "#a3b356"), (88, 114, 13, "#86a07c"), (214, 116, 13, "#8fa870"), (240, 124, 16, "#a3b356"), (268, 117, 18, "#7f9f86")):
        k.add("".join(poly([(cx - 1, cy), polar(cx, cy, r, a), (cx + 1.4, cy + .4)], c) for a in range(-84, 85, 14)))
    man = golfer("#241c1a").replace(SILVER, "#241c1a")
    k.add(g(man, 107.6, -7.4, .92))
    face(k, None, INK, y=46, h=66, s=8.4, split=(14.6, 106, 186, 277), body=None, slot=GREY, edge="#8a908e", tops=(54, 235), bottoms=(54, 235), at=(248, 19, 33, 9.6))
    k.add(lab(145, 20.6, "Golf Capital of the World", 13.4, "#54824c", 144, family="'Gill Sans','Trebuchet MS','Helvetica Neue',Arial,sans-serif"))
    low(k, 149, 142.4, "FLORIDA", 19, "#eef2ec", 131, family=OLDSERIF)


@fl("Play Tennis")
def tennis(k):
    grad = k.lin([(0, "#1c50a8"), (.2, "#2468a8"), (.42, "#4f9a94"), (.58, "#7cc470"), (1, "#66c04e")])
    panel(k, grad, 7, 4, 284, 140, 8, "#d5dcd9")
    w = "#dcebe0"
    # racket, head up and to the left, handle running off the lower right
    d = "M170 39 C190 26 218 38 234 62 C246 80 246 100 234 106 C218 114 192 104 178 82 C167 64 160 46 170 39 Z"
    strings = "".join(line(120 + i * 6, 20, 196 + i * 6, 130, w, .7) for i in range(-6, 22)) + "".join(line(150, 20 + i * 7 + 30, 260, i * 7 - 22, w, .7) for i in range(0, 22))
    k.add(clip(k, strings, d), path(d, "none", stroke=w, sw=3.2))
    k.add(path("M216 111 C230 114 244 116 258 124 C250 112 244 104 240 98", "none", stroke=w, sw=3), path("M256 119 L262 116 L291 135 V144 H284 Z", w))
    # the net
    net = "".join(line(x, 82, x - 1, 144, w, 1.6) for x in range(17, 190, 14)) + path("M7 107 L184 127 M7 123 L184 139", "none", stroke=w, sw=2)
    k.add(clip(k, net, "M7 86 L186 112 V144 H15 Q7 144 7 136 Z"), path("M7 85 L186 112", "none", stroke=w, sw=4))
    ball = "M19 70 C18 50 34 34 54 33.6 C74 33.6 91 49 91 70 C91 91 75 106 55 106 C35 106 20 91 19 70 Z"
    k.add(path(ball, k.rad([(0, "#eae67e"), (.7, "#dfdc72"), (1, "#c9c85e")], .45, .4, .66)))
    k.add(clip(k, "".join(pen(s, c, sw) for s in ("60,30 57,46 45,51 32,53 20,68", "94,58 80,60 71,72 71,90 64,110") for c, sw in (("#b7b65c", 4), ("#e6ebdc", 2.8))), ball))
    face(k, "#6cd04e", INK, 118, 279, y=45, h=66, s=8.6, hx=151, hw=113, hy=25.6, box="#e2dc78", ink="#5a7a4a", slot=GREY, edge="#7f8a86", tops=(64, 237), bottoms=(64, 237),
         at=(248, 15, 32, 9.8))
    low(k, 149, 134, "Play Tennis!", 18.6, "#1f4f8c", 118, weight="500")


@fl("U.S. Olympic Spirit")
def olympic(k):
    k.face = PAPER
    k.add(lab(60, 76.6, "USA", 41, "#d8262e", 72, family="Impact,'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900"))
    # five plain, separate discs stand where the rings' mark is printed
    k.add("".join(circle(x, y, 10.2, c) + circle(x, y, 6, WHITE, .28) for x, y, c in ((31.4, 93.4, "#2a72b8"), (60.4, 93.4, "#1c1c1e"), (89.4, 93.4, "#cf3340"), (45.9, 109.6, "#e8a02c"), (74.9, 109.6, "#2c8a4e"))))
    face(k, "#232c48", INK, 119, 287, y=43, h=69, s=8.6, hx=151, hw=125, slot=GREY, edge="#8a908e", tops=(61, 243), bottoms=(61, 243), at=(255, 16, 34, 9.8))
    low(k, 150, 136, "GO TEAM USA", 13.4, "#232c48", 118, weight="800")


# ------------------------------------------------------------------ swimming and cycling

def frond(x, y, r, a0, a1, n, c, droop=.5):
    """Drooping palm leaflets fanned from (x, y)."""
    o = ""
    for i in range(n):
        a = a0 + (a1 - a0) * i / (n - 1)
        rr = r * (.86 + .14 * ((i * 7) % 3))
        ex, ey = polar(x, y, rr, a)
        ey += rr * droop * .5
        mx, my = polar(x, y, rr * .55, a)
        o += path(f"M{x} {y} Q{mx:.1f} {my - 2:.1f} {ex:.1f} {ey:.1f} Q{mx + 1.5:.1f} {my + 3.4:.1f} {x} {y + 1.6} Z", c)
    return o


@fl("Swim for Life")
def swim(k):
    blk = "#0b090a"
    k.face = k.lin([(0, "#35123c"), (.24, "#4c1a3e"), (.37, "#6a1e30"), (.46, "#9a3420"), (.56, "#a83c18"), (1, "#a83c18")])
    k.add(blob("70,20! 92,12 120,14 140,20 170,17 196,16! 214,20 190,25 160,24 130,29 100,27", "#7c4a78", opacity=.8), blob("200,34! 214,30 226,24 236,28 244,26 243,31! 222,36", "#8a5a84"),
          path("M100 53 L172 55 L180 58 L96 60 Z M20 50 L70 52 L66 58 L14 58 Z M210 50 L300 48 V56 L216 58 Z", "#93454c", .7))
    k.add(circle(148, 59, 19, k.lin([(0, "#c98a3c"), (.5, "#d0902c"), (1, "#bf6c14")])))
    k.add(rect(0, 82, 300, 8, "#2f7f84"), rect(0, 89, 300, 40, "#8d8a8a"),
          path("M26 90 L204 90 L250 128 L-6 128 V104 Z", k.lin([(0, "#2f9e9e"), (.4, "#1f9494"), (1, "#127c94")])), path("M200 92 L212 101 L212 108 L238 128 L250 128 L204 90 Z", "#1a6f7c"),
          rect(0, 128, 300, 22, "#7d7d7f"), path("M0 132.4 H300 M0 140 H300", "none", stroke="#66666a", sw=.7), rect(0, 127.4, 300, 1.4, "#a09d9c"))
    # planter and loungers
    k.add(blob("212,80! 212,72 216,68! 217,72 220,69! 222,74 221,80!", "#2f7a3a"), path("M208.6 79.4 H225 C224 88 222 93 217 93 C212 93 210 88 208.6 79.4 Z", "#dfe0da"), path("M217 79.4 H225 C224 88 222 93 217 93 Z", "#d08a3c"))
    for dx, dy, s in ((0, 0, 1), (26, 14, 1.06)):
        k.add(g(path("M0 0 C10 6 24 5 36 6 L52 -14 L60 -14 L46 12 L4 10 Z", "#d07a1e") + path("M0 0 C10 6 24 5 36 6 L52 -14 L55 -14 L38 8 C24 8 10 8 0 3 Z", "#f0dcc0") +
                path("M6 10 L46 12 L60 -12 M14 11 L20 17 M40 12 L46 18", "none", stroke="#2a2524", sw=1.6), 229 + dx, 93 + dy, s))
    # palms leaning in from both corners
    k.add(path("M10 30 C34 46 46 66 45 96 L40 100 C40 74 28 54 4 42 Z", blk), blob("0,0! 74,0 62,14 54,24 60,38 36,40 14,38 0,46!", blk),
          frond(46, 34, 44, 84, 196, 15, blk, .55), frond(6, 40, 34, 110, 176, 8, blk))
    k.add(blob("300,0! 236,0 246,14 240,26 236,38 262,40 300,46!", blk), frond(252, 34, 46, 176, 280, 14, blk, .6), frond(292, 44, 48, 184, 262, 11, blk, .5))
    # the swimmer, arms out along the edge
    k.add(ellipse(148, 114, 5.3, 6.6, blk), blob("145,118! 151,118! 152,122 160,122.6 172,122 175,125 172,127.6! 124,127.6! 121,125 124,122 136,122.6 144,122", blk))
    face(k, "#cfcfd2", WHITE, y=40, h=75, s=9, split=(13, 111, 184, 283), chars=("BVJ", "42L"), hx=148, hw=117, hy=28.6, weight="500", box="#d3d6d4", ink="#3a3e40", tops=(58, 242), bottoms=(58, 242), at=(253, 14.6, 34, 10.6))
    for ch, x in zip("SWIMFORLIFE", (71, 88, 101.6, 114.6, 138.6, 151.6, 165, 188, 200, 210, 224)):
        low(k, x, 143, ch, 11.6, "#d3d4d6", None, stroke="#4a4a4e", sw=.9)


@fl("Share the Road")
def share_the_road(k):
    panel(k, k.lin([(0, "#3a9ad8"), (.4, "#63b4e2"), (.8, "#cfe8f2")]), 7, 5, 285, 142, 9, "#dfe6e4")
    blk = "#0e0e10"
    inner = "M16 5 H283 Q292 5 292 14 V138 Q292 147 283 147 H16 Q7 147 7 138 V14 Q7 5 16 5 Z"
    art = circle(62, 80, 53, k.rad([(0, "#f4e05a"), (1, "#ecca30")], .5, .4, .6))
    art += path("M0 80 C20 74 60 68 80 70 C130 80 200 104 300 112 V150 H0 Z", "#a9dcae")                     # far verge
    art += path("M0 74 L40 70 L82 70 C130 86 200 116 300 122 V150 H0 Z", "#8c908f")                          # road
    art += path("M82 70 C130 85.4 200 114.6 300 120.6 V124.4 C200 118 130 88.4 76 70 Z", WHITE)
    art += path("M0 78 C18 82 30 98 32 150 H0 Z", WHITE) + path("M0 83 C14 86 26 102 27 150 H0 Z", "#7ccf86")
    art += "".join(pen(f"{4 + i * 2.6},{88 + i * 5} {9 + i * 2},{93 + i * 6}", "#b9ecb8", 1) for i in range(7))
    art += "".join(poly(p, WHITE) for p in (((68, 84), (72, 84), (80, 90), (77, 90.4)), ((80, 95), (85, 95), (97, 103.6), (92, 104)), ((102, 109), (108, 109), (128, 120), (120, 120))))
    # the car behind
    art += blob("10,74! 9,66 12,61 17,58 26,58 30,61 38,62 40,66 39,71!", blk) + path("M10 72 H16 V76 H11 Z M32 70 H37 V73 H32 Z", blk) + rect(21, 63.4, 6, 2, "#e8eaea", .8) + rect(33.6, 63, 4, 1.8, "#e8eaea", .7)
    k.add(clip(k, art, inner))
    # rider and bicycle from the front quarter
    k.add(path("M53 100 C49 108 51 118 54 118 C57 116 57 106 56 100", "none", stroke=blk, sw=1.6))
    k.add(ellipse(61.4, 107, 5.4, 22, blk), ellipse(61.4, 107, 3.7, 20, "#8c908f"), path("M58 107 H65 M61.4 88 V128 M59 95 L64 120 M64 95 L59 120", "none", stroke=blk, sw=.8))
    k.add(blob("57,34 62,32 68,34 70,40 68,46 65,48! 72,52 76,60 77,68 78,76 75,79 72,76 72,69! 70,62 67,58! 67,68 70,76 70,85 66,88! 62,82 60,76 59,84 58,96 57,103 50,103 "
               "51,97! 50,84 49,74 50,68! 48,74 45,70 44,62 46,54 51,49 58,46! 56,40", blk))
    k.add(pen("50,76 74,74", blk, 2.2), path("M61 74 L58.6 104 M61 74 L64.6 100", "none", stroke=blk, sw=2), pen("49,104 57,104", blk, 2))
    face(k, None, INK, 118, 280, y=46, h=66, s=8.6, body=None, slot=GREY, edge="#7f8a86", tops=(61, 237), bottoms=(61, 237), at=(248, 16.6, 33, 9.6), box="#16181a")
    arch = [(91, 36.6, -5), (109.4, 34.6, -4), (129.6, 33.2, -2), (151.6, 32.4, 0), (167.4, 32.6, 1), (184.4, 33.6, 3), (205.4, 35.6, 5)]
    for c, sw in ((blk, 3), (None, 0)):
        for ch, (x, y, a) in zip("FLORIDA", arch):
            k.add(lab(x, y, ch, 24, WHITE if c is None else blk, None, OLDSERIF, "700", rotate=a, stroke=c, sw=sw or None))
    for x, body, w in ((32, "www", 38), (150, "ShareTheRoad", 147), (264, "org", 32)):
        k.over(lab(x, 140, body, 15.6, blk, w, HEAVY, "900", stroke=blk, sw=2.6), lab(x, 140, body, 15.6, "#f0d82c", w, HEAVY, "900"))
