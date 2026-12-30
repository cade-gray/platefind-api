"""Florida's service, veterans', police, sheriff and firefighter plates, drawn on
fl_teams.py's frame. Seals and lodge emblems come from insignia.py, clubs.py and
honors.py; the people on the plates are anonymous figures."""

import insignia as ins
from clubs import american_legion
from fl_base import INK, PAPER, fl
from fl_teams import GREY, HEAVY, SILVER, WHITE, blob, face, low, pen, polar
from honors import crossed_anchors
from insignia import arc_text
from kit import OLDSERIF, SANS, SCRIPT, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from newengland import clip, shape

SLOT = dict(slot=GREY, edge="#8a908e", tops=(61, 238), bottoms=(61, 238))
NARROW = "'Arial Narrow','Helvetica Neue',Arial,sans-serif"


# ------------------------------------------------------------------ the service branches

def sash(k, edge, bars, y0=8, y1=143, lean=29, sw=1.6, face_="#e9ecea"):
    """The branch plates' field: a ruled edge and a slanted ribbon, whose bars are
    (left, right, colour) measured along the top."""
    k.face = face_
    k.add("".join(poly([(a, y0), (b, y0), (b - lean, y1), (a - lean, y1)], c) for a, b, c in bars))
    k.add(rect(6.4, 7.4, 287.4, 136.2, "none", 7, stroke=edge, sw=sw))


@fl("U.S. Army")
def army(k):
    gold = "#d3a03c"
    sash(k, gold, ((56, 107, INK), (57, 68.4, gold), (70, 95, "#121213"), (96.4, 106, gold)))
    k.add(ins.seal("army", 67, 77, 38.6), circle(67, 77, 38.6, "none", stroke="#2a2210", sw=1.2))
    face(k, INK, INK, 121, 280, y=46, h=66, s=8.6, hx=172, hy=31.6, hs=24, weight="900", at=(250, 18.6, 33, 9.6), **SLOT)
    low(k, 153.6, 135, "U.S. ARMY", 14.4, INK, 83, weight="900")


@fl("U.S. Navy")
def navy(k):
    gold, nv = "#d3a03c", "#2a3a8c"
    sash(k, gold, ((54, 110, gold), (56, 64.6, nv), (98, 106.6, nv)))
    k.add(ins.seal("navy", 66, 77, 39))
    face(k, nv, nv, 121, 280, y=46, h=66, s=8.6, hx=172, hy=32.4, hs=24, weight="900", at=(250, 18.6, 33, 9.6), box=nv, ink="#aab4dc", **SLOT)
    low(k, 154, 134.6, "U.S. NAVY", 14.4, nv, 81, weight="900")


@fl("U.S. Air Force")
def air_force(k):
    bl, gr = "#2a429c", "#c2cbd0"
    sash(k, "#a9b5ac", ((52, 106, bl), (60, 63.4, gr), (92.6, 96, gr)), sw=1.2)
    seal = ins.seal("air", 0, 0, 40)
    for a, b in (("#e8813a", "#7a4a26"), ("#8a4a1c", "#3c2210"), ("#0e62ae", "#2a429c"), ("#a9cfe0", "#dfe4da"), ("#d9a92e", "#a8863c")):
        seal = seal.replace(a, b)
    # the plate's own wording on the white ring
    ring = circle(0, 0, 34, "none", stroke="#fbfcfb", sw=6.6) + arc_text("DEPARTMENT OF THE AIR FORCE", 31.9, 0, 6, "#1f3550", span=196) + \
        arc_text("UNITED STATES OF AMERICA", 32, 180, 5, "#1f3550", span=122, inside=True) + circle(0, 0, 30, "none", stroke="#c9a94a", sw=.8)
    k.add(g(seal + ring, 64, 77))
    face(k, bl, bl, 121, 280, y=46, h=66, s=8.6, hx=169, hw=121, hy=36, hs=24, weight="900", at=(250, 22, 33, 9.6), box="#2f52ac", ink="#aab4dc", **SLOT)
    low(k, 154.4, 137.4, "U.S. AIR FORCE", 14.4, bl, 123, weight="900")


@fl("U.S. Coast Guard")
def coast_guard(k):
    red, bl = "#d8322e", "#2a429c"
    sash(k, bl, ((43, 112, red), (116, 125, bl)), sw=2.2)
    light = "#5a9cba"
    k.add(g(crossed_anchors(light, ("#2a3f8c", red), "#edf2f2", False), 64, 77, 1.0),
          g(circle(0, 0, 21.4, "#edf2f2", stroke=light, sw=1) + arc_text("UNITED STATES COAST GUARD", 14.4, 0, 5, red, span=262, family=SANS, weight="800") +
            arc_text("1790", 14.2, 180, 5, red, span=40, family=SANS, weight="800", inside=True) + circle(0, 0, 11.6, "#f6f8f8", stroke=light, sw=.9) +
            ins.shield_us(0, -8, 7.6, 16), 64, 77, 1.06))
    face(k, None, bl, 121, 280, y=46, h=66, s=8.6, body=None, at=(249, 20, 33, 9.6), box=bl, ink="#aab4dc", **SLOT)
    k.add(lab(148, 34.6, "FLORIDA", 24, "#eef1ef", 119, weight="900", stroke="#eef1ef", sw=3), lab(148, 34.6, "FLORIDA", 24, red, 119, weight="900"))
    low(k, 149.6, 134.6, "U.S. COAST GUARD", 14.4, "#eef1ef", 152, weight="900", stroke="#eef1ef", sw=2.6)
    low(k, 149.6, 134.6, "U.S. COAST GUARD", 14.4, red, 152, weight="900")


def eagle_globe_anchor(c="#d9ae2a", dk="#4e3c0c", lt="#f0cf62", globe="#eef0ef", sea="#6a6f78"):
    """A feathered eagle standing on a globe with a fouled anchor behind; x -66 to 62, y -56 to 70."""
    o = path("M42 -24 L-30 46", "none", stroke=dk, sw=8.6) + path("M42 -24 L-30 46", "none", stroke=c, sw=6)
    o += path("M30 -31 L50 -9", "none", stroke=dk, sw=8) + path("M31 -30 L49 -10", "none", stroke=c, sw=5.4)
    o += circle(47, -29, 5.6, "none", stroke=dk, sw=5.4) + circle(47, -29, 5.6, "none", stroke=c, sw=3.2)
    o += path("M-60 8 C-62 34 -42 58 -6 60 L-2 69 L15 54 L-6 45 L-6 51 C-30 50 -45 34 -46 12 L-37 13 L-50 -8 L-66 11 Z", c, stroke=dk, sw=1.8, join="round")
    o += circle(0, 22, 28, globe, stroke="#4a4e60", sw=2) + path("M-24 8 H24 M-27.6 16 H27.6 M-28 24 H28 M-26.6 32 H26.6 M-22 40 H22", "none", stroke=sea, sw=1.6)
    o += blob("-18,3 -8,-3 2,0 4,6 -3,9 -6,16 -8,21! -14,17 -19,11", c, stroke=dk, sw=1) + blob("0,20 8,17 18,22 19,29 12,36 8,44! 3,39 2,31 -2,26", c, stroke=dk, sw=1)
    # wings: a stepped trailing edge, then the feathers
    wing = path("M3 -35 C10 -43 20 -47 31 -44 C43 -41 53 -35 61 -27 L50 -28 L54 -22 L43 -24 L46 -17.6 L35 -20 L36.6 -13.6 L27 -16.4 L27 -10 L19 -13.6 L17 -7.6 L11 -12 L5 -8 Z",
                c, stroke=dk, sw=1.6, join="round")
    wing += path("M9 -36 C20 -41 34 -38 47 -31 M8 -30 C18 -34 28 -32 38 -27", "none", stroke=dk, sw=1.1) + path("M11 -40 C20 -44 31 -42 41 -38", "none", stroke=lt, sw=1.8)
    wing += "".join(line(a, b, x, y, dk, 1) for a, b, x, y in ((38, -34, 50, -28), (31, -31, 43, -24), (25, -30, 35, -20), (19, -30, 27, -16.4), (13, -30, 19, -13.6), (9, -28, 11, -12),
                                                               (16, -38, 17, -32), (22, -39, 24, -32), (28, -39, 31, -31), (34, -37, 37, -31)))
    o += wing + g(wing, s=-1, sy=1)
    # legs, tail, body, head
    o += path("M-8 -14 L-9 -4 M8 -14 L9 -4", "none", stroke=dk, sw=6, cap="round") + path("M-8 -14 L-9 -5 M8 -14 L9 -5", "none", stroke=c, sw=3.6, cap="round")
    o += path("M-5 -14 L-7 1 L-2.4 -1 L0 3 L2.4 -1 L7 1 L5 -14 Z", c, stroke=dk, sw=1.2, join="round")
    o += blob("-6,-40! -9,-32 -9,-22 -5,-12 0,-9 5,-12 9,-22 9,-32 6,-40!", c, stroke=dk, sw=1.5)
    o += path("M-5 -31 q2.5 3 5 0 q2.5 3 5 0 M-6 -25 q3 3 6 0 q3 3 6 0 M-4.6 -19 q2.3 3 4.6 0 q2.3 3 4.6 0", "none", stroke=dk, sw=.9)
    o += blob("-6,-38! -7,-45 -4,-51 2,-52 7,-49! 13,-47 14,-42.6! 10,-44 7,-43! 7,-40 6,-37! 0,-35", lt, stroke=dk, sw=1.5) + circle(3, -47, 1.3, dk) + path("M7 -46 L12.6 -45", "none", stroke=dk, sw=.7)
    return o


@fl("U.S. Marine Corps")
def marines(k):
    k.face, red = PAPER, "#d8322e"
    k.add(g(eagle_globe_anchor(), 68, 73.6, .68))
    # the motto ribbon over the eagle's head
    k.add(path("M48 32 C54 28 61 33 67 31 C73 28.6 79 33 87 29 L88 33.6 C81 37.4 75 33.6 69 35.8 C62 38 55 33 49 36.8 Z", "#d9ae2a", stroke="#4e3c0c", sw=.9))
    face(k, None, INK, 121, 281, y=46.6, h=66, s=8.6, body=None, at=(251, 18, 34, 9.8), **SLOT)
    for i, ch in enumerate("FLORIDA"):
        k.add(lab((114.4, 127.4, 141.6, 155.6, 165.6, 175.4, 188.4)[i], 29, ch, 19, red, (10, 9.6, 12, 11, 4.4, 11, 11.4)[i], HEAVY, "900"))
    low(k, 150, 140, "MARINE CORPS", 26, red, 152, family="Impact,'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900")


# ------------------------------------------------------------------ troops and veterans

def camo(k, d, base, tones, box, seed=3, n=70):
    """A blotched pattern clipped to an outline."""
    import random
    r = random.Random(seed)
    x0, y0, x1, y1 = box
    o = path(d, base)
    for i in range(n):
        x, y, a = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(1.4, 3)
        o += path(f"M{x - a:.1f} {y:.1f} l{a:.1f} {-a * .7:.1f} l{a * .9:.1f} {a * .2:.1f} l{a * .5:.1f} {a:.1f} l{-a:.1f} {a * .5:.1f} l{-a:.1f} {-a * .3:.1f} Z", tones[i % len(tones)], .8)
    return clip(k, o, d)


@fl("American Legion")
def american_legion_plate(k):
    k.face = k.lin([(0, "#6f9cc4"), (.35, "#9dbad0"), (.62, "#c3ced2"), (.68, "#8f9182"), (.86, "#6d6c58"), (1, "#5a5c56")])
    k.add(path("M0 60 C40 52 70 62 120 58 C90 68 50 66 0 74 Z M60 40 C100 34 130 42 170 36 C140 48 100 48 60 50 Z M66 80 C90 74 110 80 130 78 C110 88 84 86 66 90 Z", "#e2e8ea", .5))
    k.add(path("".join(f"M{x} {104 + (x * 7) % 18} l{(x * 3) % 3 - 1} -5" for x in range(2, 300, 4)), "none", stroke="#8c8a6c", sw=.8, opacity=.6),
          path("M66 150 C100 134 150 126 210 124 L230 150 Z", "#6a7480", .8))
    # the flag fading in from the right
    fade = k.lin([(0, "#9aa2ac", 0), (.3, "#a8a6ac", .75), (1, "#a09aa2", .85)], x2=1, y2=0)
    k.add(path("M150 0 H300 V56 C250 52 200 78 160 100 C150 60 140 30 150 0 Z", fade))
    rd, wh = k.lin([(0, "#c4606c", 0), (.35, "#c8505c", .75), (1, "#cc4652", .95)], x2=1, y2=0), k.lin([(0, "#e8dcdc", 0), (.4, "#ece2e2", .7), (1, "#f0e8e8", .95)], x2=1, y2=0)
    for i in range(6):
        y = 22 + i * 24
        for dy, c in ((0, rd), (12, wh)):
            k.add(path(f"M150 {y + 52 + dy} C200 {y + 48 + dy} 240 {y + 14 + dy} 300 {y + dy} V{y + 12 + dy} C240 {y + 26 + dy} 200 {y + 60 + dy} 150 {y + 64 + dy} Z", c))
    k.add("".join(star(x, y, r, "#eef0f2", rot=-70, opacity=.55) for x, y, r in ((206, 12, 6), (232, 34, 7), (194, 40, 7), (216, 58, 6), (180, 64, 6), (252, 12, 6), (178, 18, 5))))
    # the soldier, head bowed, a flag held to the chest
    tones, base = ("#6e7068", "#b0aea2", "#5a5c56", "#8a8678"), "#94938a"
    legs = "M20 108 C19 122 24 134 23 150 H57 C58 134 60 120 58 104 Z"
    coat = "M33 41 C40 38 48 41 55 43 C61 47 65 56 65 66 C64 80 62 92 60 104 C50 109 34 109 26 106 C27 88 27 66 30 52 Z"
    k.add(camo(k, legs, "#85847a", tones, (18, 104, 60, 150), 5, 60), path("M40 112 C41 126 40 138 41 150", "none", stroke="#4c4d48", sw=1.4, opacity=.7),
          camo(k, coat, base, tones, (25, 38, 66, 108), 8, 90))
    k.add(pen("52,56 55,68 52,82 46,94 42,102", "#4a4b46", 1.5, opacity=.8), pen("36,48 37,66 36,84 37,104", "#55564f", 1, opacity=.7), path("M39 58 H48 V66 H39 Z", "none", stroke="#55564f", sw=.8, opacity=.8))
    k.add(blob("40,102! 47,102 48,107 45,110 41,109 39,106", "#c08a70"))
    k.add(blob("23,34 26,40 29,43 34,43 40,39 41,30! 34,28 25,30", "#c28e74"), blob("35,29! 41,28 41,36 38,40! 36,35", "#6a4a3a"), pen("25,36.4 28,37", "#7a4a3a", .8))
    k.add(blob("22,31! 21,24 26,19.4 34,18 40,21 42,29! 34,31 28,31", base, stroke="#6a6b62", sw=.7), blob("28,30! 23,31 17,34.6! 23,36 29,33!", "#6a6a60"), pen("23,24 30,21 38,22", "#6e7068", .9))
    fl_ = "M31 45 C24 45 14 50 11 58 L20 60 C18 74 16 84 13 92 C11 100 10 106 11 110 L16 107 L20 110 L25 106 C27 92 27 68 33 50 Z"
    k.add(clip(k, rect(8, 42, 28, 70, "#eeeae6") + path("M8 42 H36 L24 84 H8 Z", "#2c4590") + path("M29 44 C24 60 23 84 21 110 H26 C28 84 28 66 34 48 Z", "#c62f36") +
               path("M15 86 C14 94 13 102 12 112 H8 V86 Z M19 86 C19 94 18 102 17 112 H20 C21 102 22 94 22 86 Z", "#c62f36") +
               "".join(star(x, y, 1.5, WHITE) for x, y in ((16, 53), (21, 50), (24, 56), (17, 76), (20, 70), (15, 82), (21, 78))), fl_), path(fl_, "none", stroke="#38405a", sw=.5))
    k.add(blob("17,60! 21,58 27,59 28,62 24,66 18,67!", "#c08a70", stroke="#7a4a3a", sw=.4))
    k.add(g(american_legion().replace("#1c5a7a", "#27306a"), 88, 83, .75))
    face(k, None, INK, 121, 281, y=46, h=66, s=8.6, body=None, at=(251, 19.6, 32, 9.6), **SLOT)
    k.add(lab(152, 32.4, "FLORIDA", 27, "#30343a", 148, stroke="#30343a", sw=2.6), lab(152, 32.4, "FLORIDA", 27, "#f2f4f4", 148))
    for body, y, w, size, c in (("THE AMERICAN LEGION", 131.4, 146, 11.4, "#d8a83c"), ("FLORIDALEGION.ORG", 141.6, 121, 9.6, "#f2f4f4")):
        f = OLDSERIF if size > 10 else SANS
        low(k, 150.6, y, body, size, "#22231f", w, family=f, stroke="#22231f", sw=1.8)
        low(k, 150.6, y, body, size, c, w, family=f)


def hornet():
    """A blue and gold twin-tailed jet banking up to the right; x 1 to 77, y 30 to 104."""
    b, d, y, lt = "#1c3596", "#111a3c", "#e2ae26", "#6f8fc4"
    o = blob("25,66! 23.6,46 34,36! 38,47 45,54! 36,62", b) + blob("24,46! 34,36! 35.4,38.6 25,48!", y) + blob("28,60! 30,50 36,47! 40,52 34,60!", lt, opacity=.7)
    o += blob("24,66! 13,62.6 4,64! 1.4,68 11,71 21,75!", b, stroke=d, sw=.5) + blob("4.4,63.8! 7,63.2 3.6,69 1.4,68!", y)
    o += blob("9,76! 8,70 13,71 20,75!", b) + blob("16,80! 14,92 7,104! 12,102.6 21,92 27,80!", b, stroke=d, sw=.5) + blob("8.4,101! 7,104! 12,102.6 13.6,100!", y)
    o += blob("38,66! 37,80 31,98! 23,100! 22,90 24,78!", b) + blob("32,95.6! 31,98.4! 23,100.4! 23,98!", y) + blob("36,72! 34,84 30,95! 28,88 30,78!", lt, opacity=.45)
    o += blob("77,30! 69,33 60,39 50,46.6 40,52 30,62 21,73 9,79! 3,83 6,86 14,85! 18,90 24,84! 34,78 42,72! 41,67 52,58 62,47 71,38!", d)
    o += pen("66,38 52,48.6 38,56 27,68 20,77", y, 2) + blob("64,38! 58,41 52,46! 56,47 62,42!", "#a8a488", stroke="#3a3a30", sw=.5)
    return o + pen("70,38 58,50 44,62 34,72", b, 1.8) + blob("3,82! 9,79 13,82! 8,85 4,85!", "#4a4436")


@fl("Blue Angels")
def blue_angels(k):
    k.face = k.lin([(0, "#1f6fae"), (.3, "#3c9cc4"), (.62, "#8fcbd8"), (.79, "#b4dadd"), (.8, "#2f93a4"), (1, "#7fc4c4")])
    y = "#ecd21e"
    k.add(path("M0 96 C20 92 44 98 66 104 C50 112 24 112 0 118 Z", "#dfe9ea", .6), rect(0, 117.6, 300, 2.4, "#2a7f9c"))
    for i, (yy, c, op) in enumerate(((123, "#dff0ee", .75), (130, "#f0f8f6", .8), (138, "#cfe8e4", .7), (145, "#f0f8f6", .8))):
        k.add(path(f"M0 {yy} " + " ".join(f"q{8 + (j * 5 + i * 3) % 7} {-3 if j % 2 else 2.6} {20 + (j * 7 + i * 5) % 9} {(-1) ** j * .6:.1f}" for j in range(13)) +
                   f" L300 {yy + 2.6} " + " ".join(f"q-{10 + (j * 3) % 6} {2.4 if j % 2 else -1.6} -{22 + (j * 5) % 8} 0" for j in range(12)) + " Z", c, op))
    k.add(path("M0 122 C16 112 30 116 38 121 C26 124 12 126 0 130 Z", "#eef6f4", .85))
    # four jets in formation, the leader nearest
    for x, yy, s, r in ((78, 63, .72, 12), (38, 67, 1, None), (40, 94, .52, 14), (82, 91, .6, 14)):
        k.add(g(g(hornet(), -39, -67), x + 1, yy, s, rotate=r))
    face(k, None, INK, 115, 284, y=42, h=74, s=9, body=None, at=(253, 16, 34, 11), box="#141618", tops=(58, 240), bottoms=(56, 239))
    k.add(lab(148.6, 30.6, "FLORIDA", 25, "#1a4a5c", 117), lab(148, 30, "FLORIDA", 25, y, 117))
    for dx, c in ((.7, "#2a4a3c"), (0, y)):
        low(k, 113.4 + dx, 134.6 + dx, "HOME OF THE", 14, c, 101)
        low(k, 201 + dx, 135 + dx, "Blue Angels", 19, c, 59, family=SCRIPT)


@fl("Support Our Troops")
def support_troops(k):
    k.face, red, bl = PAPER, "#c8242e", "#2f3f9c"
    band = "M7 6 H293 V38 C262 44 226 43 194 36 C150 26 100 20 40 20 C28 20 16 20.6 7 21.6 Z"
    k.add(path("M7 22.4 C28 21 100 20.8 194 37.4 C226 44.4 262 45.4 293 39.4", "none", stroke="#8f9698", sw=1.6), clip(k, rect(0, 0, 300, 50, k.lin([(0, "#cfe0f0"), (.3, "#5f92cc"), (.5, "#3f74bc"), (.66, "#f0f4f6"), (.8, "#5f92cc"), (1, "#26509c")], x2=1)) +
                                             path("M0 11 C60 11 130 13 190 27 C226 35 262 34 300 27 V50 H0 Z", k.lin([(0, "#f8ecea"), (.16, "#f0b4b0"), (.4, "#e05a56"), (.6, "#d8322e"), (.76, "#f6e4e2"), (.9, "#d8322e"), (1, "#c8242e")], x2=1)), band))
    k.add("".join(star(x + .7, y + .9, r, "#5a5f64", rot=-80) + star(x, y, r, "#f4f6f6", rot=-80) for x, y, r in ((222, 19.6, 6.6), (237, 32, 4.6), (218.6, 36, 4.4), (201.6, 37, 4), (187, 37, 3.6), (172, 36, 3.2))))
    pic = rect(14, 46, 68, 60, "#eef1f0") + "".join(path(d, "#c8303a") for d in (
        "M56 45 H82 V48.6 C74 49 66 49.6 58 50.6 Z", "M60 60 C68 58.6 76 57 82 55.4 V64 C74 65.6 66 67 60 67.6 Z", "M45 84 C54 78 68 76 82 71.6 V79.6 C68 83 58 87 48 87.6 Z",
        "M48 94 C54 93.4 60 94 67 94.6 L66 98.6 C60 99 54 99 48 98.6 Z", "M80 90 L82 89 V98 L74 97.6 Z", "M77 101 H82 V107 H77 Z", "M14 76 C18 77 24 79 27 82 L22 84 C20 82 17 81 14 80 Z", "M14 86 L18 86.6 V91 L14 91 Z", "M14 98 H16.6 V107 H14 Z"))
    pic += path("M14 45 H57 C58 52 61 57 61.6 62 L60 68 C46 72 28 75 14 73 Z", "#26397c") + "".join(star(x, y, 2.1, "#eef1f0", rot=-80) for x, y in ((17, 54), (30, 51.6), (40, 50), (49, 53), (25, 58), (17, 63), (27, 69)))
    pic += "".join(path(d, bl, stroke="#eef1f0", sw=.7, join="round") for d in (
        "M20 64 C20 62.4 23 62.4 23 64 V84 H20 Z",
        "M18 107 V84 C24 80 30 80 33 74 L32 70 C30 68 29.6 66 30 65 C33 58 37 55 43 55 C51 55 56 61 56 67 L55 74 L51 75 C52 78 50 80 48 81 L43 83 C46 88 48 92 48.6 98 C53 99 56 103 58 104 L64 107 Z",
        "M60 107 C62 103 65 101 67.6 97.6 L62 95 C60 90 62 82 69 80.6 C76 80 80 86 79 91 C78 94 76 96 74 97 C76 100 77 103 77 107 Z"))
    k.add(clip(k, pic, "M14 46 H82 V106 H14 Z"), lab(48, 111.6, "SupportOurTroops.org", 6, "#38508c", 57, SANS, "700", style="italic"))
    face(k, None, bl, 119, 281, y=44, h=67, s=8.6, body=None, at=(251, 16.6, 31, 9.4), **SLOT)
    k.add(lab(148.6, 30, "FLORIDA", 25, bl, 126, stroke=bl, sw=4), lab(148, 30, "FLORIDA", 25, "#f4f6f6", 126, stroke="#f4f6f6", sw=2.4), lab(148, 30, "FLORIDA", 25, red, 126))
    brush = dict(family="'Brush Script MT','Segoe Script','Snell Roundhand',cursive", weight="700", style="italic")
    low(k, 151.4, 137, "Support Our Troops!", 21, "#2a1c1e", 157, stroke="#2a1c1e", sw=2.6, **brush)
    low(k, 150.6, 136, "Support Our Troops!", 21, "#d8322e", 157, **brush)


def wing(c="#7a4a26", dk="#3c2210", lt="#a06a3c"):
    """A raised wing seen from below, fanned primaries; root at 0, 0, tip up to the left (-36, -50)."""
    tips = [(-19, -52), (-24, -52.4), (-28.6, -51), (-32.6, -48.4), (-35, -44.6), (-36, -40), (-35.4, -35.4), (-33.6, -31), (-31, -26.6), (-28, -22.4), (-24.6, -18.4), (-20.6, -14.6), (-15.6, -11)]
    d = "M2 6 C4 -8 0 -22 -8 -34 L-14 -46"
    for i, (x, y) in enumerate(tips):
        px, py = tips[i - 1] if i else (-14, -46)
        mx, my = (px + x) / 2 + 2.4, (py + y) / 2 + 2.6
        d += f" L{mx:.1f} {my:.1f} L{x} {y}"
    d += " L-8 -7 C-6 0 -4 4 2 6 Z"
    o = path(d, c, stroke=dk, sw=.9, join="round")
    o += "".join(line(round(-5 + i * -.5, 1), round(-24 + i * 1.6, 1), round(x * .88 - .6, 1), round(y * .9, 1), dk, .5, .7) for i, (x, y) in enumerate(tips))
    return o + pen("0,0 -2,-14 -8,-28 -15,-42", lt, 1.6, opacity=.8) + pen("-3,-3 -8,-14 -15,-25 -22,-36", lt, .9, opacity=.6)


@fl("Salutes Veterans")
def salutes_veterans(k):
    k.face, red, bl = PAPER, "#d02a2c", "#2f3fa4"
    # the two flags, furled below the bird
    usa = "M13 66 C22 72 30 80 36 88 C42 94 46 98 49 102 C42 108 30 109 22 103 C14 94 12 80 13 66 Z"
    k.add(line(9.6, 61, 50, 104, "#8a8f94", 1.4), poly([(8, 58.4), (12.4, 61.6), (10, 63.4)], "#8a8f94"))
    k.add(clip(k, rect(8, 60, 46, 52, "#f2f3f2") + "".join(pen(p, red, 2.2) for p in ("30,82 38,86 46,97 50,101", "31,88 36,92 42,99 48,104", "14,97 28,99 40,103 48,106", "18,102 30,104 42,108")) +
               path("M8 60 L34 80 C30 88 31 94 33 98 C26 98 18 97 10 95 Z", "#34499c") + "".join(star(13.6 + (j % 2) * 2.4 + i * 5, 70 + j * 4.4 + i * 1.4, 1.2, WHITE) for i in range(4) for j in range(7)), usa), path(usa, "none", stroke="#3a4470", sw=.6))
    fla = "M87 66 C78 72 70 78 62 86 C56 92 52 98 51 102 C58 109 70 108 78 102 C87 92 88 80 87 66 Z"
    k.add(line(90, 61, 50, 104, "#8a8f94", 1.4), poly([(92, 58), (87.6, 61.4), (90, 63.4)], "#8a8f94"))
    k.add(clip(k, rect(48, 60, 44, 52, "#f4f5f4") + pen("85,66 82,78 77,88 70,97 58,105", red, 5) + pen("56,92 64,98 74,103 82,104", red, 3.4) +
               ellipse(75, 93, 6.4, 5.6, "#7fb2d4", rotate=-20) + pen("71,95 74,91 78,93", "#3f7f5c", 1.4) + ellipse(75, 93, 6.4, 5.6, "none", rotate=-20), fla), path(fla, "none", stroke="#5a6a88", sw=.7))
    k.add(blob("41,102! 38,108 36,114! 40,112.6 42,115! 46,108 47,102!", red, stroke="#8a1418", sw=.4), blob("51,98! 58,98 61,106 57,115! 52,113 50,106", red, stroke="#8a1418", sw=.4), pen("54,101 57,107 55,112", WHITE, 1))
    # the eagle, wings up, head low to its right
    k.add(g(wing(), 50, 86, .92), g(wing(), 52, 86, .92, rotate=6).replace("scale(0.92 0.92)", "scale(-0.92 0.92)"))
    k.add(blob("42,70! 50,66 59,71! 62,82 58,92 52,97! 45,92 40,82", "#6c4020", stroke="#3c2210", sw=.8), path("M46 74 L48 78 M52 73 L53 78 M56 77 L56 82 M47 82 L49 86 M52 82 L53 87 M50 89 L51 92", "none", stroke="#a06a3c", sw=.9))
    k.add(blob("46,72! 40,69 34,72 32,77! 34,80 39,81! 43,84 47,82!", "#f4f3ee", stroke="#5a5a56", sw=.7), blob("33,75! 28,76 26.6,81! 30,80 35,80.4!", "#e8a82c", stroke="#7a5210", sw=.6), circle(36.4, 75, .9, INK), pen("34,73 38,73.4", "#5a5a56", .6))
    k.add(blob("44,95! 49,97 56,94! 54,101 50,117! 47,113 45,104", "#eef0ee", stroke="#6a6f72", sw=.7), path("M46 98 L42 104 M50 98 L49 106 M54 97 L57 103", "none", stroke="#e0a02c", sw=2.2, cap="round"))
    k.add(rect(5, 118.6, 290, 25.4, red))
    face(k, None, bl, 119, 280, y=46, h=66, s=8.6, body=None, at=(250, 16, 33, 10), box=bl, ink="#aab4dc", slot=GREY, edge="#8a908e", tops=(61, 239), bottoms=(61, 238))
    k.add(lab(149, 24.6, "FLORIDA", 20.6, red, 131, weight="900"))
    low(k, 149, 140.6, "SALUTES VETERANS", 25, "#f2f3f2", 266, family=NARROW)


# ------------------------------------------------------------------ police and sheriffs

def badge(cx, top, w, h):
    """A plain police shield: a shallow peaked top, straight sides, a rounded taper to the point."""
    a, b, y = cx - w / 2, cx + w / 2, top + h * .07
    return (f"M{a} {y} Q{cx - w * .22} {top + h * .1} {cx} {top} Q{cx + w * .22} {top + h * .1} {b} {y} V{top + h * .52} "
            f"C{b} {top + h * .8} {cx + w * .24} {top + h * .92} {cx} {top + h} C{cx - w * .24} {top + h * .92} {a} {top + h * .8} {a} {top + h * .52} Z")


@fl("Support Law Enforcement")
def support_law(k):
    k.face, gold, bl = "#5f5712", "#a48a1c", "#1c1c70"
    k.add(rect(3.6, 4, 292.8, 142, "#040405", 7), path("M3.6 125 H296.4 V139 Q296.4 146 289.4 146 H10.6 Q3.6 146 3.6 139 Z", "#20307c"))
    k.add(path(badge(52, 36, 65, 77), "#2b2a86", stroke=gold, sw=1.1), lab(52, 53.4, "POLICE BENEVOLENT ASSN", 5.6, gold, 55, NARROW, "700"))
    k.add(shape("Florida", 54, 77.6, 45, gold))
    for i, ch in enumerate("FLORIDA"):
        x, y = ((59, 65), (62, 69.6), (64.6, 74.4), (67, 79.4), (69, 84.4), (71, 89), (73, 93.4))[i]
        k.add(lab(x, y, ch, 4.4, bl, None, SANS, "800", rotate=62))
    for x, y, ch, s in ((34, 89, "P", 25), (42.6, 95, "B", 25), (53, 98.6, "A", 25)):
        k.add(lab(x, y, ch, s, "#2b2a86", None, OLDSERIF, "700", stroke="#2b2a86", sw=1.6), lab(x, y, ch, s, gold, None, OLDSERIF, "700"))
    face(k, SILVER, WHITE, 117, 286, y=44, h=73, s=8.8, hx=149, hw=118, hy=31, box="#d3d6d4", ink="#3a3e40", tops=(57, 241), bottoms=(56, 240), at=(255, 16.6, 34.6, 10.6))
    low(k, 149, 142, "SUPPORT LAW ENFORCEMENT", 17.6, "#eceeee", 264, family=OLDSERIF, weight="600")


@fl("Police Athletic League")
def pal(k):
    k.face, bl, pale = "#e6ecef", "#2f49a8", "#cfe0dc"
    k.add("".join(line(98, 43 + i * 11.4, 282, 43 + i * 11.4, "#a3c0da", 1.5) for i in range(7)))
    k.add(path(badge(66, 37, 68, 81), pale, stroke=bl, sw=2.6, join="round"))
    k.add(path("M46 52 C48 50 51 52 51 55 H81 C81 52 84 50 86 52 C89 55 88 60 84 60.4 H48 C44 60 43 55 46 52 Z", bl), lab(66, 59.2, "SUPPORTER", 4.2, "#e6ecef", 29, SANS, "800"))
    # a badge between a pistol and a holster, as the emblem has them
    k.add(path("M45 64.4 H76 L77 66 V68.6 H56 L54.6 69.6 H46 Z", bl), blob("81.6,75! 84.6,79 85,86 83,92! 79.6,93 77.4,90 78.8,83", bl))
    k.add(path("M52 71 C58 72.6 62 70.4 66 69 C70 70.4 74 72.6 80 71 C80.6 82 78 93 66 100 C54 93 51.4 82 52 71 Z", bl, stroke=pale, sw=1), path("M54.4 73.6 C59 74.6 63 73 66 71.6 C69 73 73 74.6 77.6 73.6 C77.6 82 75.4 91 66 97.2 C56.6 91 54.4 82 54.4 73.6 Z", "none", stroke=pale, sw=.7),
          lab(66, 87, "PAL", 12, pale, 19, HEAVY, "900"))
    k.add(arc_text("FILLING PLAYGROUNDS NOT PRISONS", 24.6, 180, 4.4, bl, span=196, family=SANS, weight="800", inside=True, cx=66, cy=79))
    face(k, None, INK, 121, 280, y=47, h=65, s=8.6, body=None, word="MONTH", at=(22, 18.6, 27, 7.6), box=bl, ink="#aab8e4", slot=GREY, edge="#8a908e", tops=(63.6, 238.6), bottoms=(63.6, 238.6))
    k.add(rect(252, 18.6, 27, 7.6, bl), lab(265.5, 24.2, "YEAR", 4.8, "#aab8e4", 15, SANS, "400"))
    k.add(lab(157, 30, "FLORIDA", 21.6, bl, 128, "'Rockwell','Roboto Slab',Georgia,serif", "800"))
    low(k, 157, 126.4, "POLICE", 12, bl, 54, family=OLDSERIF)
    low(k, 157, 139.4, "ATHLETIC LEAGUE", 12.6, bl, 143, family=OLDSERIF)


@fl("Fallen Law Enforcement Officers")
def fallen(k):
    k.face, bl, blk = "#e2eaee", "#2a5fa0", "#23262a"
    k.add(rect(18, 5, 18, 140, blk), rect(3, 33, 293, 8.8, blk), rect(22, 5, 10, 140, bl), rect(3, 35.2, 293, 4.4, bl))
    k.add("".join(star(12, y, 5, c) for y, c in ((54, blk), (82.6, bl), (110, blk))))
    # a police shield and a sheriff's star under one mourning band
    d, m, lt = "#3f4448", "#8f969a", "#c4cacc"
    pts = [polar(92, 84, 24 if i % 2 == 0 else 10.4, 90 + i * 36) for i in range(10)]
    k.add(poly(pts, m, stroke=d, sw=1), poly([polar(92, 84, 19 if i % 2 == 0 else 8.4, 90 + i * 36) for i in range(10)], "none", stroke=d, sw=.6),
          "".join(circle(*polar(92, 84, 24, 90 + i * 72), 1.8, lt, stroke=d, sw=.7) for i in range(5)), circle(91, 84, 11, lt, stroke=d, sw=.8), circle(91, 84, 8.4, "none", stroke=d, sw=.5))
    sh = "44,62! 50,57 57,59 61,57 67,57 73,61! 76,68 78,76 79,86 76,96 69,104 61,111! 52,104 45,95 42,84 42,72"
    k.add(blob(sh, m, stroke=d, sw=1.1), blob("47,64 53,61 61,62 70,64! 74,76 75,88 69,99 61,107! 52,99 46,88 45,75", lt, stroke=d, sw=.6))
    k.add(pen("48,68 60,64 72,69", d, .8), pen("47,73 60,69 74,74", d, .8), circle(60.6, 84, 11, m, stroke=d, sw=.8), star(60.6, 84, 7, lt), pen("49,97 60,101 71,96", d, .8), lab(60.6, 78.4 - 9.6, "POLICE", 4, d, 19, SANS, "800"), circle(60.6, 103.4, 1.8, d))
    k.add(path("M41 80.4 C54 77.6 66 78 79 80 C90 82 100 80.6 108 82 L112 84 L104 88 C92 91.4 80 88 68 90 C56 92 48 90 41.6 91 Z", "#17181a"))
    k.add(arc_text("HONORING", 42, 0, 7, blk, span=52, family=SANS, weight="800", cx=74, cy=96), arc_text("LAW ENFORCEMENT", 48, 180, 7, blk, span=84, family=SANS, weight="800", inside=True, cx=75, cy=65))
    face(k, INK, INK, 119, 283, y=48, h=65, s=8.6, hx=148.6, hw=133, hy=30, hs=24, weight="600", slot=GREY, edge="#8a908e", tops=(60, 240), bottoms=(60, 239), at=(251, 19, 33, 9.6))
    low(k, 149, 140.4, "“A HERO REMEMBERED NEVER DIES”", 8.6, "#2a2d30", 151)


@fl("Florida Sheriffs Association")
def sheriffs(k):
    k.face, gr, gold = "#e2eaec", "#2f7f6c", "#d9a436"
    cx, cy = 57.6, 73
    # a laurel open at the top
    for side in (1, -1):
        for i in range(17):
            a = 180 - side * (8 + i * 9.4)
            x, y = polar(cx, cy, 36.4, a)
            for dr, da in ((-2.4, 20), (2.2, -24)):
                px, py = polar(cx, cy, 36.4 + dr, a)
                k.add(ellipse(px, py, 4.1, 1.7, "#c9962e" if dr > 0 else "#e0b45a", rotate=round(a - side * da * 1.0 + (0 if side > 0 else 180), 1)))
            if i % 2:
                k.add(circle(round(x, 1), round(y, 1), .9, "#7a5210"))
    pts = [polar(cx, cy, 31 if i % 2 == 0 else 14, i * 36) for i in range(10)]
    k.add(poly(pts, "#c08a34", stroke="#6a4614", sw=1.2), poly([polar(cx, cy, 27 if i % 2 == 0 else 12, i * 36) for i in range(10)], "none", stroke="#f0d08a", sw=.8))
    k.add("".join(circle(*polar(cx, cy, 31.6, i * 72), 2.4, "#d9a94e", stroke="#6a4614", sw=.8) for i in range(5)),
          "".join(pen(" ".join(f"{a},{b}" for a, b in (polar(cx, cy, 16, i * 72 - 7), polar(cx, cy, 20, i * 72 + 5), polar(cx, cy, 24, i * 72 - 3))), "#6a4614", .7) for i in range(5)))
    k.add(circle(cx, cy, 14, "#3f8fc0", stroke="#6a4614", sw=1.2), clip(k, path("M42 82 C52 78 64 80 74 84 V90 H42 Z", "#6aa86a") + path("M42 60 C52 64 60 60 74 63 V56 H42 Z", "#8cc4d8") + circle(58, 62, 2.2, "#6aa86a"), f"M{cx - 13.4} {cy} A13.4 13.4 0 1 1 {cx + 13.4} {cy} A13.4 13.4 0 1 1 {cx - 13.4} {cy} Z"),
          shape("Florida", cx + 1, cy + .6, 19, "#f0f4f2"), lab(58, 97.4, "Since 1893", 3.8, INK, 19, OLDSERIF, "700", style="italic"), star(cx, 108.6, 5, "#e8b43c", stroke="#8a6414", sw=.6))
    for a, b in ((8, 73), (225, 290)):
        k.add(rect(a, 121.6, b - a, 2.6, gold), rect(a, 125.4, b - a, 3.8, gr))
    face(k, gr, INK, 117, 284, y=47, h=66, s=8.6, hx=149.4, hw=125, hy=28.4, hs=26, slot=k.face, edge=k.face, at=(252, 17.6, 32, 9.6))
    for x, y in ((61, 14), (239, 14), (61, 136), (239, 135)):
        k.add(circle(x, y, 3.6, "#6e7678"))
    low(k, 149, 128.6, "FLORIDA SHERIFFS", 11.6, gr, 145, weight="600")
    low(k, 149, 139.6, "ASSOCIATION", 11.6, gr, 102, weight="600")


@fl("Fraternal Order of Police")
def fop(k):
    k.face, gold, nv = "#060607", "#e0981c", "#1f2260"
    k.add(rect(0, 11.4, 300, 17.8, nv))
    sky = "#5a5e64"
    for x, y, r in ((30, 8, 5), (62, 8, 4.6), (102, 7, 5), (12, 28, 5), (44, 27, 5), (78, 29, 4.6), (24, 41, 6), (73, 39, 6), (14, 57, 6.6), (108, 39, 5.6), (95, 55, 5.6), (100, 84, 5), (115, 70, 4), (150, 56, 4)):
        k.add(star(x, y, r, sky, rot=-80, opacity=.95 if y > 30 else .6))
    k.add(path("M28 128 C60 118 90 108 124 88 C150 74 190 60 230 56 C190 72 150 92 128 104 C98 120 66 128 40 134 Z", "#3a3d42", .55), path("M60 134 C96 126 126 112 160 96 C136 118 104 132 74 140 Z", "#2c2e33", .6))
    cx, cy = 56, 76
    pts = [polar(cx, cy, 42 if i % 2 == 0 else 19, i * 36) for i in range(10)]
    k.add(circle(cx, cy, 31.4, "#e9eaee", stroke=gold, sw=5), circle(cx, cy, 28.6, "none", stroke=nv, sw=.8), poly(pts, gold, stroke="#060607", sw=.8))
    inner = [polar(cx, cy, 34 if i % 2 == 0 else 17.6, i * 36) for i in range(10)]
    k.add(clip(k, poly(pts, "#24287c"), f"M{cx - 31} {cy} A31 31 0 1 1 {cx + 31} {cy} A31 31 0 1 1 {cx - 31} {cy} Z"), poly(inner, "none", stroke="#24287c", sw=.4))
    for a, ch in ((0, "O"), (72, "P"), (288, "F")):
        x, y = polar(cx, cy, 23.4, a)
        k.add(g(lab(0, 4, ch, 11, gold, None, SANS, "700"), x, y, rotate=a if a <= 180 else a - 360))
    x, y = polar(cx, cy, 25, 216)
    k.add(path(f"M{x - 5} {y - 3.6} L{x} {y - 5} L{x + 5} {y - 3} L{x + 3.6} {y + 3} L{x - 1} {y + 5} L{x - 5} {y + 2} Z", "#e9eaee"), circle(x, y, 2.2, "none", stroke="#24287c", sw=1))
    x, y = polar(cx, cy, 25, 144)
    k.add(g(path("M-5 2 C-3 -3 1 -4 5 -3 C5 0 2 3 -5 4 Z M-3 -1 L4 2", gold, stroke="#8a5a10", sw=.7), x, y))
    k.add(circle(cx, cy, 18, "#eeeff1", stroke="#24287c", sw=1), arc_text("JUS·FIDUS·LIBERTATUM", 14.4, 0, 3.4, "#8a6a2c", span=236, family=SANS, weight="800", cx=cx, cy=cy))
    k.add(path(f"M{cx - 8} {cy - 2} H{cx + 8} V{cy + 6} C{cx + 6} {cy + 11} {cx + 2} {cy + 12} {cx} {cy + 14} C{cx - 2} {cy + 12} {cx - 6} {cy + 11} {cx - 8} {cy + 6} Z", gold, stroke="#24287c", sw=.8),
          path(f"M{cx - 5} {cy - 2} V{cy - 7} H{cx - 2.6} V{cy - 5} H{cx - 1.2} V{cy - 8} H{cx + 1.2} V{cy - 5} H{cx + 2.6} V{cy - 7} H{cx + 5} V{cy - 2} Z", "#3f4658"),
          "".join(rect(round(cx - 7.4 + i * 1.86, 2), cy + 2.6 + (i % 2) * 1.8, 1.86, 1.8, "#24287c") for i in range(8)), circle(cx - 4.4, cy + 1, 1.6, "#cfe0ee", stroke="#24287c", sw=.6), circle(cx + 4.4, cy + 1, 1.6, "#cfe0ee", stroke="#24287c", sw=.6))
    k.add(lab(56, 124, "SUPPORTER", 8, gold, 42, NARROW, "700"))
    face(k, gold, WHITE, 117, 285, y=43, h=72, s=8.8, hx=149, hw=114, hy=30, box="#d3d6d4", ink="#3a3e40", tops=(58, 240), bottoms=(59, 240), at=(253.4, 17.4, 34, 10.6))
    low(k, 149, 142.4, "FRATERNAL ORDER OF POLICE", 11, "#e6e8ea", 157, weight="600")


def shepherd_bust(coat="#131416", mid="#4a4e52", lt="#9da1a3", paper="#e8e9e8"):
    """A shepherd's head, neck and chest in profile, ears up, facing right; 46 wide, 58 tall from its top left."""
    o = blob("20,5! 26,1 28.6,8 28,17! 21,15", mid, stroke=paper, sw=.8)
    o += blob("11,1! 18,4 22,13! 26,14 30,18.6! 36,19.4 43,21! 45.6,24 44,29! 43,32.6 38,35 33,36.6! 31,41 32,48 35,58! -2,58! -1,48 3,38 6,28 6,17! 7,8", coat, stroke=paper, sw=.8)
    o += blob("11.6,5.4! 16,8.6 18.6,14! 14,16.6 9.6,14", mid)
    o += blob("26,24! 32,22.4 39,23 43,26.4! 43,31 38,33.4 32,35 25,36 20,33! 22,28", mid) + blob("22,18.4! 25,17.4 28,20! 25,21.6 23,20.6", lt) + circle(25.4, 19.6, 1.1, coat)
    o += blob("40.4,20.6! 44.4,21.4 45.4,24.6! 42.8,26 40,24", "#050506") + pen("43,28.4 37,30.6 30,30", coat, 1) + pen("36,20.6 31,20.4", lt, .7)
    o += pen("9,24 13,32 11,41", mid, 1.3) + pen("16,36 19,44 17,53", mid, 1.3) + pen("25,41 26,48 29,55", lt, 1) + pen("5,43 6,50 3,57", mid, 1.2)
    return o


@fl("K9s United")
def k9s(k):
    k.face, nv = "#e8e9e8", "#1a1c78"
    band = "M8 71 L14 69.6 L22 71 L30 70 L40 71 L60 70.4 L84 70 L92 71 L100 69.8 L105.6 71 L105 77 L106 84 L98 85 L90 84 L84 85.4 L60 84.6 L36 85.4 L24 84.4 L16 85.6 L8.6 84.4 L9.4 77 Z"
    k.add(path(band, "#0e1030"), path(band, "#20248a", stroke="#0e1030", sw=.7),
          g(shepherd_bust("#1d1f22", "#63686c"), 59, 49.4, .92), g(shepherd_bust(), 58, 45.8, -1, 1))
    k.add(lab(58, 42.4, "“BECAUSE MY SERVICE MATTERS”", 5.6, "#26282c", 94, SANS, "800"),
          lab(57, 117.6, "K9s UNITED", 17, "#e8e9e8", 98, HEAVY, "900", stroke="#e8e9e8", sw=2.4), lab(57, 117.6, "K9s UNITED", 17, nv, 98, HEAVY, "900"))
    face(k, nv, nv, 118, 284, y=46, h=67, s=8.6, hx=150, hw=117, hy=34, hs=24, box="#23268a", ink="#b8bce0", tops=(62, 243), bottoms=(62, 243), at=(255, 20.6, 34, 10))
    low(k, 150, 137.4, "K9SUNITED.ORG", 16.6, nv, 146, weight="600")


# ------------------------------------------------------------------ firefighters

def firefighter():
    """A firefighter in helmet, hood and breathing mask, head and shoulders, facing right; x 8 to 73, y 63 to 145."""
    blk, tan, dt, red, w, gr = "#141314", "#cf9a30", "#8c5f16", "#cc2a30", "#e9ebea", "#8f9698"
    # coat, with its reflective bands, and the tank strap
    o = blob("7,146! 9,134 14,124 21,117 30,113 44,114 56,121 63,130 67,146!", tan, stroke=blk, sw=1.6)
    for c, sw in ((red, 9), (w, 4.6)):
        o += pen("16,147 21,133 29,123 41,120", c, sw) if c == red else pen("17,147 22,134 30,124 41,121", c, sw)
    o += pen("56,147 62,141 69,138", red, 5) + pen("57,147 63,142 69,139", w, 2)
    o += pen("44,127 40,134 39,146", dt, 1.3) + pen("30,133 28,140 28,146", blk, 1) + pen("48,122 54,128 57,136", blk, 1) + pen("36,128 33,137 34,146", dt, 1)
    o += blob("18,118! 24,113 32,112 40,115 38,119! 28,118 20,124 13,132 11,128", blk) + path("M22 116 L26 119 M28 113.6 L30 117.6 M34 113.4 L34.6 118 M17 121 L20 124", "none", stroke=w, sw=1.1)
    # hood
    o += blob("29,94! 36,90 50,90 52,98 50,108 52,118! 44,118 34,113 25,113! 28,106", tan, stroke=blk, sw=1.4) + pen("35,94 34,102 38,109 44,114", dt, 1.4) + pen("41,92 39,100 43,107", blk, 1.1) + pen("31,100 32,106 38,113", blk, .9)
    # mask: seal, visor with the fire in it, regulator and hose
    o += blob("47,92! 56,89 66,90 69,95 69,104 67,110! 66,118 60,122 52,119! 47,108 45,100", blk) + blob("48.6,96! 54,92 64,92 67.4,96 67,104 63.4,107.6 55,107 49.4,103", w, stroke="#c9cdcc", sw=.6)
    o += blob("52,104! 51,99 54,97 54,94.6! 57,98 56.4,101 58,104! 56,106", "#e0562c", opacity=.85) + blob("58,105! 60,101 59,97! 62.6,99 62,96! 65,99 64.6,104 62,106", "#e0562c", opacity=.75) + pen("51,95.4 56,93.4 61,93.2", WHITE, 1)
    o += blob("56,109! 63,109 67,111! 66,114 61,116 57,114", gr, stroke=blk, sw=.8) + circle(64, 114.6, 4.8, blk) + circle(64, 114.6, 2.8, gr) + circle(64, 114.6, 1.2, blk)
    o += pen("66,118 71,125 72,134 67,142 60,139", blk, 6.4) + pen("66,118 71,125 72,134 67,142 60,139", gr, 3.4)
    o += path("M66.6 121.6 L70.6 119.4 M68.4 126 L73.4 124.6 M69 131 L74.4 131 M68.4 136 L73 138.4 M64.6 139 L67.4 143.6", "none", stroke=blk, sw=1)
    # helmet: ribbed shell, brim and front piece
    o += blob("28,89! 29,78 36,70 47,66 58,66 66,71 69,80 68,87! 52,83 40,85", red, stroke=blk, sw=1.6)
    o += pen("40,86 41,76 48,67.6", blk, 2) + pen("49,84 50,75 54,67", blk, 2) + pen("31,82 42,77 58,75", blk, 1.6) + pen("33,86 33.6,80 38,72", blk, 1.3)
    o += path("M36 77 L39.4 75.6 L38.6 82 L35.4 83.4 Z M44 74.6 L48 73.8 L47.4 80 L43.4 80.8 Z", "#ecd9a4") + pen("36,71.6 45,68 52,67.6", "#ee7a74", 1.2)
    o += blob("54,69! 58,64.4 64,64 67,69! 70,71 70,77 67,83! 61,82 55,83! 52,76", "#dfe2e1", stroke=blk, sw=1.2) + path("M60 71 H63 V74.4 H66.4 V77.4 H63 V80.6 H60 V77.4 H56.6 V74.4 H60 Z", red)
    o += blob("21,98! 22,93 30,87 42,83 56,82 67,85 73,91! 70,93 60,90 48,90 38,92 30,98 25,101!", blk) + pen("24,96 33,90 45,87 57,86.4 68,89", red, 1.5)
    return o


@fl("Salutes Firefighters")
def salutes_firefighters(k):
    bl, red, w = "#6f8fc8", "#d42e32", "#f0f2f2"
    k.face = "#eef0f0"
    k.add(rect(6, 7, 288, 137, k.lin([(0, bl), (.42, "#87a2d2"), (.62, "#c6d2e6"), (.8, "#eef0f0"), (1, "#eef0f0")], x2=1)))
    rows = [(20, 16), (48, 20), (78, 15), (33, 31), (64, 34), (95, 30), (18, 45), (48, 50), (78, 50), (108, 44), (33, 63), (92, 63), (124, 58), (16, 76), (76, 76), (107, 76), (140, 74), (154, 50),
            (92, 92), (123, 90), (18, 96), (106, 104), (154, 92), (76, 100), (170, 66), (184, 84), (138, 103)]
    k.add("".join(star(x, y, 7, w, rot=-80, opacity=round(min(1, 1.5 - x / 160), 2)) for x, y in rows))
    # the stripes sweeping along the foot
    wave = "M6 {a} C40 {b} 60 {b} 84 {c} C120 {d} 170 {d} 210 {e} C250 {f} 272 {f} 294 {g}"
    for i in range(6):
        y = 112 + i * 7
        top = wave.format(a=y, b=y + 5, c=y - 3, d=y - 9, e=y - 2, f=y + 4, g=y - 1)
        k.add(path(top + " V144 H6 Z", red if i % 2 == 0 else w))
    k.add(rect(3, 144, 294, 6, k.face), firefighter(), rect(3, 144.4, 294, 5.6, k.face))
    face(k, None, INK, 121, 278, y=47, h=65, s=8.6, body=None, at=(248, 19.4, 33, 9.4), box=red, ink="#f4d4d4", slot=GREY, edge="#8a908e", tops=(60, 236), bottoms=(61, 238))
    k.add(lab(149, 33, "FLORIDA", 24, w, 128, HEAVY, "900", style="italic", stroke=w, sw=3), lab(149, 33, "FLORIDA", 24, red, 128, HEAVY, "900", style="italic"))
    for c, sw in ((w, 4), ("#2a3f94", None)):
        low(k, 177, 130.4, "Salutes Firefighters", 17.6, c, 193, weight="900", style="italic", stroke=c if sw else None, sw=sw)
