"""North Carolina's picture plates, part three: woods, streams and parks."""

import math
import random

import clubs
from kit import SANS, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from nc_base import bottom, flight, nc, serial, stack
from nc_scenes import (GEORGIA, HUMAN, INK, NARROW, OLDSERIF, SCRIPT, WHITE, blob, number, pen, scene, tufts, window)
from newengland import clip

ARC = clubs.ins.arc_text


# ----------------------------------------------------------------- seals on the flight base

@nc("Eastern Band of Cherokee Indians")
def eastern_band(k):
    """A seven-pointed star in an oak wreath inside a red lettered ring."""
    flight(k, "EB", x0=112, x1=242, sx=273)
    gr, lt, dk = "#2f8a34", "#5cb84a", "#1c5a26"
    s = circle(0, 0, 38, "#2c6a3c") + circle(0, 0, 36, "none", stroke="#14381e", sw=.8) + circle(0, 0, 34.4, "#c81e26", stroke="#3a0c10", sw=1) + circle(0, 0, 24.6, "#a9d4f0", stroke="#f4d84a", sw=1.7) + circle(0, 0, 25.8, "none", stroke="#7a2a14", sw=.5)
    s += ARC("EASTERN BAND OF CHEROKEE INDIANS", 27.4, 0, 6.8, "#1a0808", span=332, family=OLDSERIF, weight="700")
    r = random.Random(7)
    for side in (-1, 1):                  # oak leaves, tip to stem
        for i in range(12):
            a = math.radians(-70 + i * 12.4)
            for rr, tilt in ((21, -34), (15.6, 40)):
                x, y = side * rr * math.cos(a), rr * math.sin(a)
                rot = (math.degrees(a) if side > 0 else 180 - math.degrees(a)) - 90 * side + tilt * side
                s += g(path("M0 0C1.4 -2.4 2.6 -1 3.4 -2.2C4.6 -2.8 5 -1 6.4 -1.2C7.6 -.8 7.8 .4 7.6 .6C6.8 1.6 5.4 1 4.6 2.2C3.4 2.6 2.8 1.2 1.6 1.6C.8 1.4 .2 .8 0 0Z", r.choice((gr, gr, lt, "#3f9a3c")), stroke=dk, sw=.4), round(x, 1), round(y, 1), rotate=round(rot))
    s += pen("-13,16 -5,21 0,22 5,21 13,16", "#5a3a1c", 1.4) + pen("-3,24 0,20 3,24", "#5a3a1c", 1.1)
    s += star(0, 0, 10.6, "#8a6a1c", .66, points=7, stroke="#33260c", sw=1) + star(0, 0, 7.6, "#c89a2c", .68, points=7, stroke="#4a3810", sw=.6) + circle(0, 0, 4.3, "#fbe93a")
    k.add(g(s, 52.6, 71, 1))


@nc("Pilot Mountain State Park")
def pilot_mountain(k):
    ring_, r = "#3a1a34", random.Random(3)
    flight(k, chars=" ", x0=400, x1=440)
    k.top.pop(0)                           # this one carries a smaller number of its own
    serial(k, k.number(4), 121, 227, 50.6, 50, 5.4, "#4a62ee", .74, inner="#a9b6ff")
    stack(k, "GG", 275, 38, 18, 32, 4.8, 8.6, "#1d2a7a")
    disc = "M-29 0A29 29 0 1 0 29 0A29 29 0 1 0 -29 0Z"
    view = rect(-30, -30, 60, 60, k.lin([(0, "#1c3f9c"), (.35, "#4a7fc4"), (.56, "#e8ecf0"), (.62, "#f0e6e4")]))
    view += path("M-30 6L-24 4.6L-20 3L-15 4.4L0 3.4L10 5V20H-30Z", "#5e2c5c") + pen("-29,8 -18,5.4 -6,6 4,5", "#8a5284", 1.1) + path("M-30 12C-20 14 -12 11 0 12V22H-30Z", "#8a5a86")
    # the Big Pinnacle: a wooded cap on a ring of cliffs
    view += path("M-22 18C-12 14 -4 10 1 7.6L30 7V21C20 22 0 20 -22 18Z", "#1d6424") + rect(1, -4, 27, 12.6, "#d8c0a0") + "".join(path(f"M{x:.1f} -4L{x + 1.4:.1f} {r.uniform(2, 8):.1f}L{x + 2.6:.1f} -4Z", r.choice(("#8f6a50", "#b89474", "#f0dfc4", "#6a4a3c"))) for x in [1 + i * 1.8 for i in range(15)])
    view += "".join(ellipse(round(2 + i * 1.04, 1), round(-6 - 7.6 * math.sin(math.pi * min(1, (i + 3) / 30)) * r.uniform(.8, 1.05), 1), 3, 2.6, r.choice(("#1f6a28", "#2f7f34", "#18561f"))) for i in range(27)) + path("M1 -3C2 -8 8 -11 14 -11.6C21 -12 27 -9 29 -3Z", "#1f6a28") + "".join(ellipse(round(r.uniform(2, 28), 1), round(r.uniform(-10, -4), 1), 1.8, 1, "#3f9440", .7) for _ in range(20))
    view += "".join(ellipse(round(r.uniform(-20, 29), 1), round(r.uniform(12, 19), 1), 2.4, 1.3, r.choice(("#2f7f34", "#18561f")), .8) for _ in range(34)) + path("M-30 18C-16 20 -4 18.4 8 21C16 20 24 21 30 20V30H-30Z", "#8f7e86") + "".join(pen(f"{x},{y} {x + 6},{y + .6}", "#6e5e68", .6) for x, y in ((-18, 21.6), (-6, 24), (4, 23), (-10, 27), (10, 25.4)))
    s = circle(0, 0, 37.6, ring_, stroke="#1c0c1c", sw=.8) + clip(k, view, disc) + circle(0, 0, 29, "none", stroke="#d8cfd6", sw=.7)
    s += ARC("PILOT MOUNTAIN", 31, 0, 6.8, "#f2ecf0", span=100, family=SANS, weight="800") + ARC("NATIONAL LANDMARK", 31, 180, 6.8, "#f2ecf0", span=124, family=SANS, weight="800", inside=True)
    k.add(g(s, 47, 73.6))


# ------------------------------------------------------------------ the woods

def ink_pine(x, base, h, w, seed, bare=.2, dk="#26352c", lt="#7f9a86", mid="#4a6252"):
    """A tall forest pine: bare trunk, then shelves of brushed needles lit from above."""
    r = random.Random(seed)
    out = path(f"M{x - 1.3} {base}L{x - .5} {base - h * .97}L{x + .5} {base - h * .97}L{x + 1.5} {base}Z", "#2c332c")
    d1 = d2 = d3 = ""
    n = int(h / 2.1)
    for i in range(n):
        t = i / n
        y = base - h + h * (1 - bare) * t
        ww = w / 2 * min(1, .16 + 1.25 * t ** .7) * (1 if t < .82 else 1.5 - t * .65)
        for side in (-1, 1):
            for j in range(4):
                a, b = ww * r.uniform(0, .7), ww * r.uniform(.24, .5)
                yy = y + r.uniform(-1.2, 1.2) + a * .16
                seg = f"M{x + side * a:.1f} {yy:.1f}q{side * b * .5:.1f} {-r.uniform(.4, 1.6):.1f} {side * b:.1f} {r.uniform(.8, 2.6):.1f}"
                if j < 2:
                    d1 += seg
                elif j == 2:
                    d2 += seg
                elif r.random() < .5:
                    d3 += seg
    return out + path(d1, "none", stroke=dk, sw=2.1, cap="round") + path(d2, "none", stroke=mid, sw=1.4, cap="round") + path(d3, "none", stroke=lt, sw=.8, cap="round")


@nc("First in Forestry")
def forestry(k):
    sky = rect(0, 0, 300, 150, k.lin([(0, "#b9d8c4"), (.12, "#dfe8a0"), (.35, "#f0ea5c"), (1, "#f4ec4a")], 0, 0, 1, .12))
    hills_ = path("M0 104C16 106 26 110 40 107C60 98 80 100 104 101L150 116H0Z", "#8f9ab0") + path("M80 101C96 99 120 104 140 110L200 122H80Z", "#8a84ae") + path("M0 113C20 110 40 104 54 107C76 110 100 110 130 114C180 118 240 118 300 116V130H0Z", "#6f8f6c")
    land = path("M0 119H300V150H0Z", "#8a6a4e") + path("M0 119C60 121 180 119 300 122V125C200 123 80 126 0 124Z", "#5f7f58") + path("M60 128C120 124 220 126 300 122V150H120C100 140 80 134 60 128Z", k.lin([(0, "#e2b45c"), (.45, "#8fc0c8"), (1, "#7ab4c4")], 0, 0, 1, .25)) + path("M0 129C40 128 80 134 110 142L120 150H0Z", "#5f9a62") + path("M200 134C240 130 270 130 300 128V150H180Z", "#d8c44a", .7) + "".join(pen(f"{x},{y} {x + 18},{y - 1} {x + 36},{y}", "#c8e0e4", .8, opacity=.7) for x, y in ((130, 134), (180, 139), (224, 131), (150, 143)))
    trees = "".join(ink_pine(*t) for t in ((21, 120, 96, 26, 1), (35, 120, 92, 24, 2), (71, 120, 116, 42, 3), (84, 120, 96, 28, 4), (48, 121, 104, 34, 5), (57, 121, 119, 40, 6)))
    scene(k, sky, hills_, land, trees, box=(8.6, 7, 292, 141.6), face="#f6f8f8", edge="#1f2a26")
    window(k, 104.6, 40, 291.4, 115, "#dce4e8", 6)
    k.over(lab(152, 27, "FIRST IN FORESTRY", 16.6, "#d0202a", 162, NARROW, "700", ls=1.2))
    number(k, 113, 249, 44, 68, INK, 7.4)
    stack(k, "FF", 266, 46, 18, 29, 4.8, 6, INK)
    bottom(k, "#17201c", 137.4, 244, 26, 147.6)


def rider(b="#1560a8"):
    """A cavalry officer's monument in two tones of blue ink; 100 by 98."""
    lt, md, w = "#c9ddec", "#7fb0d6", "#f3f8fb"
    out = ""
    # horse: rump and legs, chest, neck and head turned toward us
    out += blob("35,42 44,40 58,42 74,50 88,58 96,68 99,82 98,100! 88,100! 88,92 80,90 78,100! 66,100! 60,92 48,91 48,100! 40,100! 38,88 30,82 22,92 20,100! 13,100! 12,86 16,76 12,66 14,54 24,44", b)
    out += blob("84,56 92,62 97,72 96,84 95,99! 90,99! 91,86 88,76 84,68 76,62", lt) + blob("60,58 70,56 80,60 86,70 80,74 70,74 62,68", md, opacity=.55) + pen("66,54 78,58 86,66", w, 1.6)
    out += path("M48 91.4C52 89.6 58 90 60.6 92.6L64 100H49.6ZM79.4 90.4C82 89.8 86 90.6 87.4 92.4V100H79Z", w)
    out += blob("22,64 30,68 38,72 36,84 28,82 20,74", lt) + "".join(pen(d, b, 1) for d in ("25,68 31,76", "29,68 34,78", "33,70 36,76")) + blob("36,86 42,88 44,100! 39,100!", w)
    out += blob("13,40 15,34 20,31! 22,35 30,36 38,42 43,52 42,62 36,68 28,68 21,70 16,78 8,80 2,76 0,68 3,56 6,46", b)
    out += blob("5,52 9,46 8,56 6,66 8,76! 3,74 1,66 2,58", lt) + blob("30,42 36,48 39,56 36,64! 32,58 31,50", w) + blob("9,66 13,64 15,69 12,74 8,73", md) + pen("6,47 14,48 21,46", lt, 1.2) + pen("5,60 14,62 20,60", lt, 1.1) + circle(8.4, 53, 1.3, w) + circle(8.4, 53, .7, b) + pen("15,34 17,40 14,45", lt, 1.1) + pen("20,31 24,38 23,46", md, 1.2) + blob("14,36 14,29 18,33", b)
    out += pen("16,66 26,74 38,68 46,56", w, 1.3)
    # saddle cloth, boot and coat
    out += blob("52,52 66,50 74,60 72,74 62,78 52,70", lt, stroke=b, sw=1) + blob("52,46 62,46 66,56 66,68 70,82 72,88! 62,88! 60,76 56,64 50,56", w, stroke=b, sw=1.3) + blob("60,70 67,68 71,86 72,90 60,90 60,87 63,85", lt, stroke=b, sw=1.2) + blob("55,50 60,50 62,62 60,68 57,60", md, opacity=.8) + pen("56,60 60,74 62,84", b, 1.2) + pen("47,68 44,78 46,86", b, .9)
    out += blob("46,46 56,48 68,46 72,52 76,60 78,64! 70,60 66,56 62,50 54,52 46,50", w, stroke=b, sw=1.1)
    out += blob("48,44 46,32 48,24 54,19 62,18 69,22 72,30 71,38 68,46 58,50 50,49", w, stroke=b, sw=1.4) + blob("47,48 57,51 68,45 69,41 58,45 48,42", b) + blob("60,20 68,22 72,30 70,40 66,40 67,30", lt) + "".join(pen(d, b, 1.1) for d in ("52,24 51,34 53,44", "60,22 63,30 60,42", "66,24 68,32"))
    out += blob("48,26 43,32 40,40 36,46 40,50 46,46 50,38 52,30", w, stroke=b, sw=1.3) + pen("45,34 42,42", md, 1.6) + blob("35,44 40,44 41,50 36,51 33,48", w, stroke=b, sw=1)
    # head under a cocked hat, facing left
    out += blob("51,8 58,7 62,11 61,17 57,21 52,19 49.6,14", w, stroke=b, sw=1.2) + blob("58,8 63,8 64,15 61,20 58,16", b) + pen("50.4,12.4 53,12", b, 1) + pen("51,16.4 53.6,16.6", b, .9)
    return out + blob("46,8! 50,3 56,-1 62,0 67,4 72,7.6! 64,8.6 56,8 50,9.6", lt, stroke=b, sw=1.3) + pen("50,6 58,4.4 66,6", b, 1.4) + blob("60,1 64,-3 67,-1 65,3", b)


@nc("Guilford Battleground Company")
def guilford(k):
    red, b = "#c4343c", "#1560a8"
    k.face = "#f7f9fb"
    scene(k, rect(0, 121.4, 300, 30, "#dc3a46"), rect(0, 120.8, 300, 1.4, "#5a1c28"), face="#f7f9fb", box=(6, 6, 294, 145), edge="#c4ccd2")
    k.add(lab(39.4, 60, "GBC", 27, "#23405e", 53, OLDSERIF, "700", stroke="#23405e", sw=2.2), lab(39.4, 60, "GBC", 27, "#dfeaf2", 53, OLDSERIF, "700"))
    k.add(g(rider(b), 34, 24, .9, .97), lab(27, 106.4, "MARCH 15, 1781", 4.2, "#3a4a5c", 31, SANS, "700"))
    k.over(path("M74 19C80 12 92 10 92 15C92 20 80 22 80 17C84 11 100 9 112 13C108 20 100 26 92 30C102 28 106 34 110 40C114 42 118 40 120 37", "none", stroke=red, sw=1.6, cap="round"),
           lab(160, 29, "Revolutionary", 29, red, 154, SCRIPT, "700", stroke="#7a1c24", sw=.5), lab(160, 38, "GUILFORD BATTLEGROUND COMPANY", 6, "#26466c", 112, SANS, "800"))
    number(k, 127, 262, 47, 68)
    stack(k, "GC", 278, 50, 19, 29, 4.8, 6, "#23507e")
    bottom(k, WHITE, 142.4, 256, 27, 154)


def small_trap(x, y, w, h, rot, red="#b8482a", seed=1):
    """One side of a flytrap leaf, teeth along the top."""
    r = random.Random(seed)
    out = ""
    for i in range(17):
        a = math.radians(188 + i * 10.2)
        x0, y0 = w / 2 * math.cos(a), h * math.sin(a)
        out += line(round(x0, 1), round(y0, 1), round(x0 * 1.24, 1), round(y0 * 1.2 - 1, 1), "#c4d83a", 1.1)
    out += path(f"M{-w / 2} 0C{-w / 2} {-h * 1.33} {w / 2} {-h * 1.33} {w / 2} 0C{w * .3} {h * .5} {-w * .3} {h * .5} {-w / 2} 0Z", "#8fb52c", stroke="#5a7a1c", sw=.8)
    out += path(f"M{-w * .4} 0C{-w * .38} {-h} {w * .38} {-h} {w * .4} 0C{w * .24} {h * .34} {-w * .24} {h * .34} {-w * .4} 0Z", red, .72) + ellipse(-w * .06, -h * .2, w * .24, h * .34, "#d8582c", .6)
    out += "".join(path(f"M{t * w * .34:.1f} {h * .12:.1f}Q{t * w * .42:.1f} {-h * .4:.1f} {t * w * .3:.1f} {-h * .82:.1f}", "none", stroke="#c9b43c", sw=.6, opacity=.55) for t in (-1, -.6, -.2, .2, .6, 1)) + "".join(circle(round(r.uniform(-.3, .3) * w, 1), round(r.uniform(-.5, .1) * h, 1), .6, "#f0d070", .7) for _ in range(7))
    return g(out, x, y, rotate=rot)


@nc("Home of the Venus Flytrap")
def flytrap(k):
    r = random.Random(12)
    bg = rect(0, 0, 300, 150, k.lin([(0, "#2f8a62"), (.4, "#2a6a3a"), (1, "#23491c")])) + "".join(ellipse(round(r.uniform(0, 300), 1), round(r.uniform(20, 150), 1), round(r.uniform(8, 26), 1), round(r.uniform(5, 14), 1), r.choice(("#1c3a18", "#4a8a2c", "#3a1a30", "#2f6a24")), .5) for _ in range(60))
    # pink meadow flowers behind
    pinks = ""
    for x0, x1, y0, y1, n in ((4, 40, 4, 24, 26), (40, 60, 8, 50, 30), (56, 96, 26, 42, 26), (206, 296, 4, 36, 66), (80, 104, 58, 90, 14)):
        for _ in range(n):
            x, y, a = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(0, 180)
            pinks += g(ellipse(0, 0, r.uniform(1.8, 3.6), r.uniform(.8, 1.5), r.choice(("#d8449c", "#e87ab8", "#b82f86", "#f0a4cc")), .92), round(x, 1), round(y, 1), rotate=round(a))
    stems = "".join(pen(f"{x},{y0} {x + r.uniform(-5, 5):.0f},{(y0 + y1) / 2:.0f} {x + r.uniform(-8, 8):.0f},{y1}", c, 1.4) for x, y0, y1, c in ((10, 4, 40, "#6a9a3a"), (30, 2, 34, "#8ab43a"), (48, 20, 80, "#5a2a4a"), (236, 2, 60, "#7a3a5a"), (268, 0, 50, "#6a9a3a"), (290, 6, 60, "#7a3a5a"), (220, 6, 40, "#6a9a3a")))
    traps = small_trap(23, 48, 34, 19, 6, seed=2) + small_trap(74, 56, 38, 18, -4, seed=3) + small_trap(186, 40, 40, 17, 10, seed=4) + small_trap(276, 44, 40, 18, -12, seed=5) + small_trap(112, 40, 26, 9, -26, "#8a5a2a", 6)
    traps += small_trap(120, 148, 46, 26, 14, seed=7) + small_trap(176, 150, 44, 24, -8, seed=8) + small_trap(228, 150, 46, 26, 10, seed=9) + small_trap(282, 148, 44, 25, -10, seed=10)
    # the big open trap: outer lobe with its spines, red lining, a fly held inside
    big = ""
    rim = [(-4, 70), (10, 67.4), (20, 66.6), (32, 68), (42, 71), (52, 76), (61, 83), (68, 91), (74, 100), (77, 108), (78.6, 117), (79, 127), (78, 138), (75, 152)]
    tips = [(-2, 38), (4, 34), (18, 32), (29, 33), (40, 42), (48, 36), (58, 42), (73, 54), (88, 60), (95, 74), (97, 85), (99, 97), (98, 108), (96, 117)]
    for (x, y), (tx, ty) in zip(rim, tips):
        dx, dy = tx - x, ty - y
        nx, ny = -dy * .036, dx * .036
        big += path(f"M{x - nx * 1.7:.1f} {y - ny * 1.7:.1f}Q{x + dx * .4 - nx * .6:.1f} {y + dy * .4 - ny:.1f} {tx} {ty}Q{x + dx * .4 + nx:.1f} {y + dy * .4 + ny:.1f} {x + nx * 1.7:.1f} {y + ny * 1.7:.1f}Z", "#c3cf4a", stroke="#5a7a1c", sw=.4)
    big += blob("-6,69! 10,66 24,65.6 40,69 54,76 66,87 75,101 79.6,116 80,132 76,156! -6,156!", k.lin([(0, "#b4d036"), (.4, "#8fc02c"), (1, "#6a9a20")], .2, 0, .6, 1), stroke="#4f701a", sw=.9)
    lining = "M-6 82C14 80 32 86 44 97C56 108 62 124 60 156H-6Z"
    big += path(lining, k.lin([(0, "#e8892e"), (.35, "#d84a1e"), (1, "#a82c14")], .2, 0, .5, 1)) + pen("-6,74 14,72 32,76 50,86 64,102 70,122", "#d4ea6a", 1.6, opacity=.6)
    # the fly
    fly = blob("10,82 22,80 30,86 24,90 12,88", "#cfe4ea", stroke="#7a98a4", sw=.6, opacity=.9) + blob("22,70 32,70 41,80 40,86 32,85 26,78", "#cfe4ea", stroke="#7a98a4", sw=.6, opacity=.9) + blob("16,90 24,88 34,90 36,96 26,97 17,95", "#22262e") + blob("23,83 29,81.6 34,85 33,91 26,92 22,88", "#2a7ac4") + blob("32,85 40,85 45,91 43,97 35,97 31,91", "#2c3038") + ellipse(43, 97, 4.4, 4, "#c42420") + circle(44.4, 95.8, 1.1, "#f0887a") + "".join(pen(d, "#17191e", .9) for d in ("20,95 16,100 18,104", "27,97 25,102 28,106", "35,97 35,103 39,107", "46,94 50,90", "46,99 51,101"))
    front = "".join(pen(d, "#e4e07a", 1.3) for d in ("10,104 14,90 16,76", "20,108 26,92 31,76", "28,114 38,98 45,84", "36,118 50,106 57,96", "46,124 58,116 65,109"))
    lobe = blob("-6,101! 6,103 18,110 30,119 42,132 50,156! -6,156!", k.lin([(0, "#3f8a24"), (.5, "#2a6a1c"), (1, "#1c4614")]), stroke="#8ab42c", sw=1.4) + "".join(pen(d, "#5aa03a", .7, opacity=.6) for d in ("2,108 8,126 10,148", "14,112 22,130 26,150", "26,120 34,136 38,150"))
    scene(k, bg, stems, pinks, traps, big, fly, front, lobe, box=None, face="#2a6a3a")
    window(k, 101, 38.6, 310, 121.6, "#d3dade", 7, stroke="#8a9498", sw=.6)
    k.over(lab(82, 27, "Home", 20, "#e6ecee", 52, OLDSERIF, "700", stroke="#3a4a44", sw=.8), lab(114.4, 20, "OF", 5.4, "#e6ecee", 6, OLDSERIF, "700"), lab(114.4, 26, "THE", 5.4, "#e6ecee", 9.6, OLDSERIF, "700"), lab(145, 27, "Venus", 20, "#e6ecee", 49, OLDSERIF, "700", stroke="#3a4a44", sw=.8), lab(205, 27, "Flytrap", 20, "#e6ecee", 62, OLDSERIF, "700", stroke="#3a4a44", sw=.8))
    number(k, 114, 253, 44.6, 68, INK, 7.4, "#5c6266")
    k.over(lab(279, 73.6, "D", 37, INK, 24, SANS, "700"), lab(280, 113, "M", 34, INK, 28, SANS, "700"))
    bottom(k, "#c01f22", 146, 268, 28, 147)


# ---------------------------------------------------------------------- horses

@nc("NC Horse Council")
def horse_council(k):
    dk, md, lt = "#2f2824", "#5a4d45", "#9a8a7e"
    sky = rect(0, 0, 300, 150, k.lin([(0, "#bfe2ee"), (.2, "#bfe6e4"), (.42, "#e6f2d4"), (.56, "#e8f0cc")])) + ellipse(30, 22, 34, 5, WHITE, .75) + ellipse(240, 40, 60, 14, WHITE, .4) + ellipse(76, 62, 40, 26, "#f4f4cc", .7)
    field = path("M0 84C40 82 80 84 116 84C200 86 250 90 300 88V150H0Z", k.lin([(0, "#4f8f4c"), (.4, "#3a7440"), (1, "#7aa07a")])) + path("M10 112C50 104 100 106 150 112C110 122 60 122 10 118Z", "#24482c", .7) + tufts(14, 290, 122, 5, "#2f6236", 90, 4, 2, .6) + "".join(rect(x, 70, 1.6, 18, "#e6eee6", opacity=.8) for x in (103, 135)) + "".join(line(90, y, 160, y + .8, "#e6eee6", .7, .7) for y in (73, 78, 83))
    # mare: barrel runs off the left edge, neck arched over the foal
    m = blob("10,50 24,51 32,46 42,42 50,48 58,58 59.6,70 59,82 52,88 44,87 34,86 22,82 8,82", k.lin([(0, "#8a7d75"), (.5, md), (1, dk)], 0, 0, 1, 0))
    m += blob("28,84 40,84 46,92 48,101 53,107 51,110! 47.6,109 43,99 36,92", dk) + blob("36,96 43,98 42,108 37,115 33,121! 30,118 34,112 37,104", md) + blob("52,86 60,84 68,92 71,101 77,111 81,121! 77,121 72,112 66,102 58,96", dk) + pen("41,88 46,98 50,106", lt, .9) + pen("58,88 66,96 71,104", lt, .9)
    m += blob("34,58 32,48 40,41 50,34 60,31.6 70,33 78,37 82,36 85.6,37 84.6,41 86,46 84,53 81.6,60 80,67 76,69.4 72.6,67 71,60 68,54.6 65,52 61,55 59,62 58,72 52,80 42,76", k.lin([(0, "#4a3f39"), (.5, dk), (1, "#4a3f39")], 0, 0, 1, 1))
    m += path("M30 48C32 42 38 42 38 38C42 40 44 35 48 35C50 32 56 33 58 29.6C60 32 64 30 66 31C70 30.6 74 33 78 36L82 35L85 33L85.4 38C80 38 74 36.6 68 36C58 36 48 41 40 46C36 49 32 50 28 54Z", "#1f1a18")
    m += "".join(pen(d, lt, w, opacity=.85) for d, w in (("36,50 38,58 43,66 45,75", 2), ("40,48 45,58 47,70", 1), ("31,56 32,66 35,78", 1.4), ("48,46 56,41 66,39 74,41", 1), ("52,52 58,47 66,45", .9), ("76,46 79,52 77,60", 1), ("24,58 25,68 28,78", 1))) + circle(80, 45.6, 1, "#0c0a0a") + circle(80.3, 45.2, .3, WHITE) + ellipse(77, 65.6, .9, .7, "#0c0a0a") + pen("73,66.6 76,67.4", "#0c0a0a", .6) + pen("79,41 82.6,43", lt, .7)
    # foal trotting under her chin, tail flagged
    f = pen("66,78 69,74 68,71 65,70 63.4,73", dk, 2) + blob("64,80 70,77 78,79 84,78 87,70 88,64 91,60.6! 93,61.6 96,60 98.6,61.4! 97,64 98,70 97,75 94.6,77 93,73 93,80 95,90 91,96 84,94 76,95 68,93 62,90 61,84", k.lin([(0, md), (.4, dk), (1, "#453a34")], 0, 0, 1, 1))
    f += blob("63,86 70,90 72,97 76,104 78,113 76.6,114! 73,106 68,98 61,95 57,89", md) + blob("72,92 77,93 80,100 86,106 85,108! 78,103 73,99", dk) + blob("86,92 93,92 98,98 104,100 105,105 103,111! 101,110 102,104 96,102 88,98", dk) + blob("82,92 87,94 87,102 91,110 90,112! 85,104 82,99", md) + path("M87 70C86 74 84 77 82 79L86 78C88 75 89 71 90 66L91 61Z", "#1a1513")
    f += "".join(pen(d, lt, .9, opacity=.8) for d in ("84,80 86,86 86,91", "91,66 92,72", "68,82 74,81", "88,80 90,88")) + circle(94.6, 66, .7, "#0c0a0a")
    scene(k, sky, field, m, f, box=(12, 10, 289, 140), rx=12, face="#eef4f4")
    k.add("".join(rect(12 - i * 1.6, 10 - i * 1.6, 277 + i * 3.2, 130 + i * 3.2, "none", 13 + i, stroke="#eef4f4", sw=1.7, opacity=round(.8 - i * .12, 2)) for i in range(-2, 2)))
    window(k, 117, 32, 279, 116, "#f0f5f8", 7)
    k.over(lab(155, 26, "NC Horse Council", 19.4, "#1d2c33", 144, OLDSERIF, "700"))
    number(k, 121, 254, 41, 67)
    stack(k, "HC", 268, 41, 17, 29, 4.6, 6, "#1f4e80")
    bottom(k, "#f2c95e", 140, 245, 27, 154.6, stroke="#4a5a30", sw=.7)


# ---------------------------------------------------------------------- trout

@nc("Native Brook Trout")
def brook_trout(k):
    r = random.Random(9)
    dk = "#2a1c16"
    water = rect(0, 0, 300, 150, k.lin([(0, "#2f7f86"), (.14, "#3f93a0"), (.3, "#2f8fae"), (.7, "#2a86a6"), (.86, "#2f7f8c"), (1, "#3a5a50")])) + "".join(pen(f"{x:.0f},{y:.1f} {x + 10:.0f},{y - 1.4:.1f} {x + 22:.0f},{y + .6:.1f} {x + 34:.0f},{y - .8:.1f}", r.choice(("#8fd0cc", "#1f6472", "#6abcc0")), r.uniform(.6, 1.6), opacity=.55) for x, y in ((r.uniform(-10, 290), r.uniform(6, 30)) for _ in range(54)))
    rocks = path("M0 74C10 76 18 80 24 90C32 98 48 96 62 100C80 98 98 106 112 108C126 112 150 118 200 122L300 118V150H0Z", "#24464c") + path("M40 100C60 88 90 92 122 108C100 112 70 112 40 100Z", "#3f9484", .6) + "".join(pen(d, "#8fd8b4", 1, opacity=.6) for d in ("52,90 64,94 78,96", "62,99 74,97 84,102", "84,100 98,102 112,107", "90,96 104,99"))
    gravel = path("M0 118C40 120 90 116 140 122C200 118 250 122 300 118V150H0Z", "#4a4a34") + "".join(ellipse(round(r.uniform(0, 300), 1), round(r.uniform(121, 146), 1), round(r.uniform(2, 6), 1), round(r.uniform(1.4, 3.2), 1), r.choice(("#b8924a", "#8a6a3c", "#d8b87a", "#6a5a3c", "#5a6a4a", "#a87a3c", "#e0cfa0"))) for _ in range(190)) + "".join(ellipse(round(r.uniform(0, 110), 1), round(r.uniform(100, 120), 1), round(r.uniform(4, 11), 1), round(r.uniform(2, 5), 1), r.choice(("#1c3a40", "#2f5a58", "#3a6a5c")), .7) for _ in range(26))
    # the trout climbs to the right
    body = "M105.6 36.4C98 33.6 86 37 74 42.6C62 48.6 52 57 43 67C35 76 30 86 24 94C18 98 12 99 9 101.4C14 104.6 20 103.6 24 105C25 109 28 112.6 32.6 113.4C34.6 108 33.6 102 36.6 97.6C44 91 54 84 64 77C74 71 84 64 92 56C98 51 104 47 106 42L101 43Z"
    fins = blob("56,51 54,48 46,46.6 42,49 42.6,56 44,63 48,64 54,58", "#d98a3a", stroke=dk, sw=.6) + "".join(ellipse(x, y, 1, .8, "#33200f") for x, y in ((46, 50), (50, 49.4), (45, 54), (49, 53), (47, 58), (51, 56), (46, 61)))
    fins += blob("82,60 86,56 89,57 91,64 91,70.6! 87,68 83,64", "#d8a04a", stroke=dk, sw=.6) + pen("89,57 91.4,64 91,70.6", dk, 1.1) + blob("62,76 70,72 72,78 71.4,84 69,87! 66,82", "#d85a2c", stroke=dk, sw=.6) + pen("70.6,73 73,80 69.6,87", WHITE, 1.3) + pen("69.6,73 71.4,80 68.6,86", dk, .8) + blob("46,88 52,84 54,90 54,96 52,98! 48,94", "#d84a2c", stroke=dk, sw=.6) + pen("53.4,85 56,92 52.6,98", WHITE, 1.3) + pen("52.4,85 54,92 51.8,97", dk, .8)
    fish = path(body, k.lin([(0, "#5a4a44"), (.38, "#8f7a70"), (.62, "#c4944e"), (.82, "#e87a2c"), (1, "#f0a45a")], .25, .2, .72, .85), stroke=dk, sw=.8)
    marks = "".join(ellipse(round(x, 1), round(y, 1), round(r.uniform(.7, 1.6), 1), round(r.uniform(.6, 1.1), 1), r.choice(("#e4cf9a", "#c9ac7a", "#5a463c", "#3f302a", "#c8503a", "#8f9ab0")), .7) for x, y in ((lambda t, q: (28 + 66 * t + q * .7, 96 - 54 * t - 5 * math.sin(math.pi * t) + q))(r.random(), r.uniform(-6, 9)) for _ in range(190)))
    fish += clip(k, marks + pen("104,35 88,37 74,43 56,54 42,69 30,87", "#2f2622", 3.4, opacity=.55) + pen("104,46 92,58 74,72 54,86 38,98", "#f4ece0", 2, opacity=.7) + pen("9,102 20,101 30,96", "#8a5a34", 3, opacity=.5) + "".join(pen(d, "#5a3a24", .7, opacity=.8) for d in ("12,101 22,100", "18,103 26,99", "26,108 30,98", "31,111 33,99")), body)
    fish += blob("86,54! 84,46 87,39 96,35.4 104,35 106,37.4! 101,41 106.4,41.6! 103,47 96,52", "#a8968c", stroke=dk, sw=.7) + pen("86,54 83.6,47 86,39.6", dk, 1) + pen("88,51 87,45 89,40", "#e8dcd0", .8) + pen("92,48 98,43.6 105.4,38.6", dk, 1) + circle(94, 40.4, 1.9, "#e8c23a", stroke=dk, sw=.6) + circle(94, 40.4, 1, "#0c0a0a")
    scene(k, water, rocks, gravel, fins, fish, box=(6.6, 6.6, 294.6, 143), rx=6, face="#f6f8f8", edge="#c4ccd2")
    window(k, 111, 37.6, 296, 118, "#e9f0f4", 7)
    k.over(lab(156.6, 25, "NATIVE BROOK TROUT", 17.6, WHITE, 178, HUMAN, "600"))
    number(k, 125, 259, 44, 68)
    stack(k, "BT", 281, 44, 17, 30, 4.8, 8, "#1f4e80")
    bottom(k, "#9fd4f0", 139.6, 252, 26, 155, stroke="#274a56", sw=.8)


@nc("NC Trout Unlimited")
def trout_unlimited(k):
    r = random.Random(21)
    bg = rect(0, 0, 300, 24, k.lin([(0, "#6a8a9a"), (.4, "#3f6a5c"), (1, "#24483a")])) + blob("150,0! 210,0! 240,8 300,4 300,22 210,18", "#8a86b8", opacity=.55) + blob("0,2 60,4 120,8 180,5 220,14 170,20 60,20 0,22", "#1f4a34", opacity=.6)
    bg += "".join(pen(d, "#2a3228", w) for d, w in (("250,24 256,12 252,0", 1.2), ("256,14 268,4", .8), ("270,24 266,12 274,2", 1), ("254,16 244,8", .7), ("268,14 280,10", .6)))
    bg += rect(0, 22, 300, 130, k.lin([(0, "#2f8a6a"), (.1, "#1f6a44"), (.35, "#1c4a24"), (1, "#14200f")]))
    bg += path("M0 20C40 17 90 23 140 20C200 17 250 23 300 19V27C260 30 200 24 150 28C90 31 40 24 0 27Z", k.lin([(0, "#dff0f8"), (.5, "#6ab0d8"), (1, "#3f94a4")])) + "".join(pen(f"{x},{22 + (x // 30) % 3 * 1.6} {x + 14},{21 + (x // 30) % 2 * 2} {x + 30},23", WHITE, .8, opacity=.8) for x in range(0, 300, 26))
    # stream weed and moss, darkening toward the bottom
    bg += "".join(ellipse(round(x, 1), round(y, 1), round(r.uniform(1.4, 4.4), 1), round(r.uniform(1, 3), 1), r.choice(("#3f7a2c", "#5a8a34", "#2a5a20", "#1c3a18", "#7a9a3c", "#24481c")), round(r.uniform(.4, .85) * (1 if y < 104 else .55), 2)) for x, y in ((r.uniform(0, 300), r.uniform(33, 148)) for _ in range(420)))
    bg += "".join(ellipse(x, y, a, b, c, .8) for x, y, a, b, c in ((8, 80, 9, 5, "#5a6a74"), (90, 142, 20, 7, "#2f2c1c"), (180, 140, 34, 8, "#3a3a20"), (250, 144, 40, 9, "#2c3018"), (30, 146, 26, 7, "#1c1c12")))
    mayfly = blob("96,3 101,6 108,13 113,19 108,20 101,16 97,9", "#d89a34", stroke="#5a3a14", sw=.5) + blob("113,19 118,17.6 122,19 117,21.6", "#b8782a") + pen("90,15.6 98,19 106,20.6 122,20.4", "#b86a2c", 1.8) + pen("98,5 104,13 110,19", "#f4d488", .7) + pen("90,15.6 84,13", "#b86a2c", .6) + pen("90,15.6 84,17", "#b86a2c", .6)
    out = "M2 152C1 132 3 112 8 98C12 86 17 74 25 65C33 56 46 50.6 60 46.4C72 42.6 86 40.4 93 41C97.4 42 98.6 45 98 50C97 57 93 65 88 73C83 81 77 89 71 97C66 104 62 114 60 124C58 134 58 144 59 152Z"
    fish = path(out, k.lin([(0, "#d8a02c"), (.25, "#b87a22"), (.5, "#4a2e14"), (.8, "#241408"), (1, "#5a1c10")], .2, .1, .62, .9), stroke="#1a0f06", sw=1)
    worm = ""                             # the wandering gold vermiculation along the back
    for _ in range(230):
        t = r.random()
        if t < .5:
            q = t / .5
            x, y = 90 - 58 * q, 44 + 16 * q ** 1.5
            nx, ny = .28, 1
        else:
            q = (t - .5) / .5
            x, y = 32 - 14 * math.sin(q * 1.8) + 12 * q ** 3, 62 + 72 * q
            nx, ny = 1, .22
        dpt = r.uniform(.5, 15)
        x, y = x + nx * dpt, y + ny * dpt
        a = r.uniform(0, 6.28)
        dx, dy = 1.9 * math.cos(a), 1.9 * math.sin(a)
        worm += f"M{x - dx:.1f} {y - dy:.1f}q{dx - dy * .8:.1f} {dy + dx * .8:.1f} {2 * dx:.1f} {2 * dy:.1f}"
    flank = "".join(circle(round(r.uniform(38, 60), 1), round(r.uniform(74, 146), 1), round(r.uniform(.8, 1.6), 1), r.choice(("#d8b03c", "#c83a24", "#d8b03c", "#6a8ab0")), .8) for _ in range(30))
    fish += clip(k, path("M0 152C2 124 6 104 12 90L20 78C14 104 18 130 22 152Z", "#8a2c18", .7) + path(worm, "none", stroke="#2a1808", sw=2, cap="round", opacity=.6) + path(worm, "none", stroke="#f0bc3a", sw=1.05, cap="round") + flank, out)
    # head: cheek, gill cover, jaw line, eye
    head = blob("58,62 66,58 72,64 80,60 88,54 96,47 98,51 92,65 84,78 75,90 68,96 60,92 56,82 55,71", k.lin([(0, "#8a6a24"), (.4, "#b89234"), (1, "#5a5a34")], .8, 0, .2, 1)) + blob("66,70 74,66 78,70 76,80 70,83 66,78", "#e0a02c", opacity=.75) + pen("60,62 56,72 57,84 63,94", "#1c1208", 1.4) + pen("64,64 61,74 63,84 69,91", "#d8c47a", 1, opacity=.6)
    head += pen("97.4,49 91,58 84,67 77,74", "#1c1208", 1.3) + pen("98,53 90,68 80,82 72,93", "#d8d4b4", 1.3, opacity=.85) + pen("94,45 86,50 79,59 77,70", "#4a3010", .8) + circle(76.4, 56, 4.4, "#1c1208") + circle(76.4, 56, 3.4, "#e0b43c") + circle(76.4, 56, 1.9, "#080604") + circle(77.2, 55.2, .6, WHITE) + pen("90,42.6 94,44.6", "#f4d070", 1) + circle(90.6, 47, .8, "#1c1208")
    fin = blob("66,102 72,101 78,106 82,113 78,117 71,116 66,110", "#b8502c", stroke="#1c1208", sw=.7) + pen("71,100.4 79,104.6 85,111", "#f0ece0", 2) + pen("70,101.6 77,106 83,113", "#0c0804", 1.2) + "".join(pen(d, "#7a2c14", .7) for d in ("68,104 74,113", "71,104 77,113"))
    scene(k, bg, mayfly, fish, fin, head, face="#1c4a24")
    window(k, 103.6, 35.6, 310, 121.6, "#e6ebf0", 8)
    k.over(lab(180, 18.4, "Back the Brookie", 14.4, "#d3dde2", 100, GEORGIA, "700"))
    number(k, 125, 260, 42.6, 69)
    stack(k, "TU", 283.6, 43, 20, 32, 5.2, 8, "#2a2f86")
    bottom(k, "#e9eef0", 146, 274, 28, 148)


# ------------------------------------------------------------------ ridge and forest

@nc("Pisgah Conservancy")
def pisgah(k):
    gr = k.lin([(0, "#1d4a24"), (.35, "#163a1c"), (1, "#0d2412")])
    sky = rect(0, 0, 300, 60, k.lin([(0, "#3aa4d8"), (1, "#62bce4")]))
    cl = blob("0,38 6,33 14,32 22,33 24,28 32,25 38,26 39,19 46,17 50,18 53,13 61,10.6 70,13 74,17 80,20 84,26 90,22.6 97,25 103,31 106,38 108,50 0,50", "#a4d4ea") + blob("36,44 44,38 52,30 58,29 62,24 69,22.4 75,25 80,31 86,34 92,40 96,48 40,48", "#f2f8fb") + blob("4,43 14,39 22,40 28,45", "#e4f0f6")
    land = path("M0 44C24 43 60 42 108 45C180 40 240 42 300 40V60H0Z", "#8fb832") + path("M0 52C30 50 60 48 110 52C190 48 250 52 300 50V60H0Z", "#5a8a2c") + path("M0 54C30 52 60 50 100 54C180 56 240 54 300 56V150H0Z", gr)
    land += path("M0 70C24 64 50 60 82 62C60 68 30 74 0 78Z", "#0b1c0e", .75) + path("M0 60C20 56 40 55 60 56C40 60 20 64 0 66Z", "#2a5f2c", .7) + path("M20 80C50 70 90 72 130 66L160 70C110 78 60 80 20 88Z", "#235428", .5)
    knob = blob("29.6,53.6! 31,46 37,41 46,38.6 51,36.6 55,36 60,39 68,43 80,46.4 88,50 90,54! 74,55 50,55", "#16321b") + blob("41,52! 44,46 50,42.6 57,41.6 63,43 68,47 74,53.6! 60,55 46,54.6", "#dfd6a0") + blob("43,54! 43,48 47,45 49,49 48,54.6!", "#a87c44") + blob("57,43 62,46 64,54! 68,54! 66,47 62,43", "#b9a86a") + blob("73,49 80,49 88,54! 78,54.6", "#d8cc94") + pen("52,44 54,49 52,54", "#8a7440", .8)
    flowers = ""
    for x, y, L in ((76, 66, 22), (90, 80, 13)):
        flowers += "".join(g(blob("0,0! 5,-1.7 12,-1.6 17,0! 12,1.6 5,1.7", "#4a8a3c", stroke="#1c4a1c", sw=.5) + line(1, 0, 14, 0, "#8abf6a", .5), x, y, L / 18, rotate=a) for a in ((-52, -30, -6, 20, 160, 140, 118, 96) if L > 20 else (-20, 10, 40, 74)))
    for cx, cy, R, fs in ((76, 66, 9, 7), (90.4, 80, 5.6, 4)):
        for i in range(fs + 1):
            a = i * 360 / fs
            x, y = (cx, cy) if i == fs else (cx + R * .72 * math.cos(math.radians(a)), cy + R * .72 * math.sin(math.radians(a)))
            flowers += "".join(ellipse(round(x + 2.2 * math.cos(math.radians(b + a)), 1), round(y + 2.2 * math.sin(math.radians(b + a)), 1), 2, 1.6, "#f6e6f0" if b % 144 else "#e9cfe2", rotate=round(b + a)) for b in range(0, 360, 72)) + circle(round(x, 1), round(y, 1), 1, "#c86a9c") + "".join(line(round(x, 1), round(y, 1), round(x + 2.6 * math.cos(math.radians(b)), 1), round(y + 2.6 * math.sin(math.radians(b)), 1), "#b85a8a", .35) for b in (20, 100, 220))
    scene(k, sky, cl, land, knob, flowers, face="#163a1c")
    window(k, 107.4, 34, 310, 120.6, "#e6eff5", 8)
    k.add(rect(253.6, 1.6, 40, 29, "#eaf2f7", 1))
    for y, t, s, w, c in ((84, "THE", 12.4, 23, "#a8843c"), (101.6, "PISGAH", 19, 63, "#e6eecb"), (111.6, "CONSERVANCY", 8.6, 63, "#8a6a34")):
        k.add(lab(21, y, t, s, c, w, HUMAN, "700", anchor="start"))
    stack(k, "PC", 122, 41.4, 19, 32, 5.2, 7, "#25307c")
    number(k, 149, 285, 41, 71)
    bottom(k, "#dfe8c0", 145.4, 260, 27.6, 151)


@nc("Rocky Mountain Elk Foundation")
def elk_foundation(k):
    br, dk, teal, org, cy = "#5e3423", "#2c1610", "#0b4a4e", "#e0843c", "#1f9ee8"
    r = random.Random(5)
    bg = rect(0, 0, 300, 95, cy) + path("M0 92C20 91 50 90 76 70L84 40L88 44L91 40L94 46L98 38L101 45L105 34L108 42L113 32L118 40L126 36L150 60H300V150H0Z", teal) + rect(280, 90, 20, 60, teal)
    bg += "".join(path(f"M{x:.1f} {y:.1f}l{r.uniform(1.6, 4):.1f} {r.uniform(-1.6, 1):.1f}l{r.uniform(-1, 1):.1f} {r.uniform(1, 2.2):.1f}Z", "#e8f2f0") for x, y in ((r.uniform(82, 110), r.uniform(43, 70)) for _ in range(74)))
    bg += path("M24 96C36 92 50 97 72 100C90 104 110 110 150 116C200 122 240 124 280 134L292 143H76C80 139 84 137 84 135C70 134 60 134 50 128C36 122 30 120 26 118L36 116L22 114L36 111L24 109L34 106L22 103Z", org) + path("M48 98C60 98 66 102 80 107C100 110 116 116 140 120C180 124 230 126 262 142", "none", stroke=dk, sw=1.9) + path("M50 100C64 101 72 104 86 108", "none", stroke="#f4b47a", sw=1) + path("M60 99C80 102 100 108 124 112", "none", stroke="#a8562a", sw=.8)
    # legs, body, raised head
    elk = blob("17,86 27,88 30,96 26,104 24,112 26,122! 23,122 21,112 20,102 16,94", "#4a2719") + blob("24,90 33,92 31,99 28,106 29,116 31,125! 27.6,124 25,114 24,102", br) + blob("40,92 50,94 49,103 49,114 50,123 52,126! 46,126 46,116 44,104", br) + blob("55,92 63,94 66,102 66,110 62,118 60,122.6! 57.6,121 61,113 61,105 57,99", "#4a2719") + pen("49,121 53,123 55,121", dk, .9)
    elk += blob("14.6,78 18,71 26,67.6 36,66 46,64 54,63 51.6,60! 56,57.4 63,57 70,56.6 77,56.4 80,58 79.4,63 76.4,66 75,71 71,80 65,88 60,94.6 50,97 40,95.6 32,94 22,96 17,90", k.lin([(0, "#8a5234"), (.45, br), (1, "#452416")], .3, 0, .5, 1), stroke=dk, sw=.7)
    elk += blob("52,62 60,60 68,62 72,70 68,80 62,88 56,84 53,74", "#3f2116", opacity=.8) + "".join(pen(d, "#2c1610", .9, opacity=.7) for d in ("56,66 60,74 60,84", "62,64 65,72 63,82", "67,64 69,71 67,78")) + pen("26,68.4 34,66.4 40,66.2", WHITE, 1.4) + pen("41,65.4 48,64.6 56,66.4", WHITE, 1.2) + pen("70,57 76,56.6 79.4,58.6 79.4,62", "#f4e4d4", 1.1) + pen("75.4,70 70,80 64,88.4 57,93.6", "#e8d4c4", 1) + blob("15,80 20,75 22,86 19,92", "#b07a50", opacity=.6) + pen("20,86 28,88 38,86", "#7a4a30", 1.4, opacity=.7)
    elk += circle(70.4, 58.8, .9, "#0c0806") + pen("73.6,63 77,61.6 79,62.2", "#0c0806", .9) + blob("52,60 47,57.4 46,60 50,62.4", br, stroke=dk, sw=.6)
    # antlers swept back over the shoulders
    tines = (("60,57.6 52,58.6 42,55 32,53 25,54 21,58 19,64", 2.6), ("44,55.6 40,50 37,45", 1.8), ("51,58 48.6,52 47.6,46.6", 1.8), ("33,53 28.6,46 27.6,38 26,33", 2.2), ("25,54 20,51 18,45", 1.7), ("62,57 63,52 62,46 59,41", 2.4), ("62,46 57,44 53,41.6", 1.6), ("65,56.6 70,52 72,45 69,36 63,27", 2.6), ("71.6,49 77,45 79,42 77,38", 1.8), ("70,53 76,52 79,47", 1.5), ("72,44 75,38", 1.4))
    ant = "".join(pen(d, dk, w + 1.2) for d, w in tines) + "".join(pen(d, "#8a5a38", w) for d, w in tines) + "".join(pen(d, "#c89a6c", .6) for d in ("58,57.4 50,57.4 42,54.2 32,52.2", "66,55 70.4,51 71.6,45 68.6,36 63.4,28", "28.4,46 27.2,38"))
    scene(k, bg, elk, ant, box=(6.6, 6.4, 294.6, 142.4), face="#f6f8fa", edge="#c4ccd2")
    window(k, 110, 37, 283, 115.4, "#f4f6f8", 2)
    wide = "'Arial Black','Helvetica Neue',Arial,sans-serif"
    k.over(lab(152.6, 16.6, "ROCKY MOUNTAIN", 10.4, "#141c3a", 124, wide, "700"), lab(151, 28.4, "ELK FOUNDATION", 13, "#141c3a", 158, wide, "700"))
    number(k, 118, 253, 43, 68)
    stack(k, "EF", 266, 46.6, 13, 25, 3.8, 8, "#1f4e9a")
    k.over(lab(150, 139.4, "NORTH CAROLINA", 18.6, "#2fa8ee", 244, wide, "500"))


@nc("Save the Honey Bee (Full Color)")
def honey_bee(k):
    base = rect(0, 0, 300, 150, k.lin([(0, "#f0824a"), (.22, "#f6b04a"), (.42, "#fae04a"), (.6, "#fae04a"), (.8, "#f6b04a"), (1, "#f0824a")], 0, 0, 1, 0))
    # comb: one repeating pair of cells
    cell = "".join("M" + "L".join(f"{x + 3.44 * math.sin(math.radians(q)):.2f} {y - 3.44 * math.cos(math.radians(q)):.2f}" for q in range(0, 360, 60)) + "Z" for x, y in ((3.465, 3), (0, 9), (6.93, 9)))
    k.defs.append(f'<pattern id="{k.id("comb")}" width="6.93" height="12" patternUnits="userSpaceOnUse">{path(cell, "#e8602c", .32)}{path(cell, "none", stroke="#fbe3b0", sw=.8)}</pattern>')
    comb = rect(0, 0, 300, 150, f'url(#{k.id("comb")})')
    hexa = [(15, 73), (36, 36), (79, 36), (99, 73), (79, 109), (36, 109)]
    inner = [(17.4, 73), (37.2, 38.4), (77.8, 38.4), (96.6, 73), (77.8, 106.6), (37.2, 106.6)]
    art = poly(hexa, "#f8f4ec") + poly(inner, k.rad([(0, "#fdf04a"), (.45, "#fbd23a"), (1, "#ee8a30")], .52, .52, .62))
    pet, pe2 = "#4a8ec8", "#2f6aa4"
    art += "".join(blob(p, pet, stroke=pe2, sw=.6) for p in ("63,56 62,51 66,48 71,48 75,51 75,57 70,62 66,60", "74,61 76,55 82,53.6 87,57 88,62 84,66 77,66", "73,69 80,68 85,71 85,77 80,80 75,79 72,74", "70,73 72,79 68,83 64,82 64,75", "64,68 57,65 53,60 57,57 63,58 67,63")) + "".join(pen(q, "#8abce4", .8, opacity=.8) for q in ("69,51 70,58", "83,58 77,62", "80,76 75,72"))
    # the bee, head in the flower
    bk, yl = "#1c2326", "#f7e642"
    abd = "M63 70C56 69 46 69 38 70.6C32 74 28 79 27.4 85C28 90 32 91.6 40 92C46 91 52 86 57 79Z"
    art += path(abd, yl) + clip(k, path("M27 90L26 78L33 74C33 82 36 88 42 93L30 96ZM36 70L41 69C42 78 46 85 51 89L46 92C40 86 36 78 36 70ZM46 69L51 69C51 74 54 80 58 82L54 86C49 82 46 76 46 69ZM55 70L64 69L60 77C57 75 55 73 55 70Z", bk), abd) + path(abd, "none", stroke="#c89a24", sw=.4)
    art += blob("62,69 54,62 45,55.6 38,54 32,56 30,62 32,68 38,70.6 50,70.4", "#eef6f8", stroke="#b8ccd4", sw=.6) + blob("63,71 64,80 63,92 60,101 54,104 48,101 47,95 51,86 57,77", "#eef6f8", stroke="#b8ccd4", sw=.6) + "".join(pen(q, "#b8d0da", .6) for q in ("60,68 48,62 36,60", "58,68 46,66 36,66", "62,76 57,88 54,99", "61,78 60,90 57,100"))
    art += blob("61,68 66,63 72,61 77,64 78,69 75,74 69,75 63,72", bk) + pen("75,63 76.6,58 74,54.4", bk, 1.6) + pen("77,68 81,68.6 84,73", bk, 1.6) + pen("66,65 70,63.4", "#5a666a", 1)
    scene(k, base, comb, art, box=(5, 5, 295.6, 144), rx=6, face="#f6f8f8", edge="#d0c8b8")
    window(k, 109.4, 37, 286, 116.4, "#eef3f5", 5)
    k.over(lab(151, 29.6, "Save The Honey Bee", 18.4, "#141414", 171, NARROW, "700"))
    number(k, 119, 252, 41, 68)
    stack(k, "SB", 271.6, 42, 19, 30, 5, 6, "#1f4e86")
    bottom(k, "#1f4a78", 140.6, 257, 27, 148)


@nc("NC State Parks")
def state_parks(k):
    bk = "#1b2119"
    sky = rect(0, 0, 300, 150, "#dcebf0") + rect(0, 0, 300, 24, k.lin([(0, "#a9cbe4"), (1, "#dcebf0")])) + "".join(pen(d, "#8fb4d8", 1.6, opacity=.7) for d in ("16,7 30,11 44,13", "90,8 104,14 120,16", "130,6 150,10 172,6", "210,8 222,5 240,8", "262,8 280,13 292,10"))
    ridge = path("M0 8C10 5 22 5 30 9C36 14 40 16.6 45 14C50 9 55 9 60 12C66 7 74 6 86 7C96 10 104 16 116 18C126 17 130 10 140 8C150 10 156 16 166 14C176 7 190 4 206 7C214 12 222 9 234 11C246 5 262 8 274 16C284 16 290 14 300 10V60H0Z", k.lin([(0, "#3f7a3c"), (.3, "#7aa86a"), (.6, "#cfe0cc"), (1, "#dcebf0")]))
    # pale firs standing in front of the ridge at the right
    r = random.Random(3)
    firs = ""
    for x, h in ((196, 20), (208, 14), (216, 22), (229, 17), (236, 24), (248, 14), (256, 21), (266, 12), (272, 19), (284, 14), (291, 17)):
        pts = [(x, 40 - h - 6)]
        for i in range(1, 7):
            pts += [(x + (1.1 + i * .95) * r.uniform(.8, 1.15), 34 - h + i * (h / 6)), (x + i * .5, 33.4 - h + i * (h / 6))]
        lft = [(2 * x - a, b) for a, b in pts[1:]]
        firs += poly(pts + [(x + 7, 46), (x - 7, 46)] + lft[::-1], "#dcebf0")
    bank = path("M0 46C20 44 40 56 60 64C76 67 90 66 104 67C80 72 50 73 34 76C24 80 24 88 32 93C40 98 46 104 44 109C34 116 16 118 0 121Z", k.lin([(0, "#cfe0c4"), (.35, "#8fb47a"), (.7, "#5f9456"), (1, "#3f7a40")])) + path("M0 96C12 90 24 90 32 93C40 98 46 104 44 109C34 116 16 118 0 121Z", "#2f5f30") + "".join(ellipse(round(r.uniform(0, 40), 1), round(r.uniform(93, 115), 1), 3, 2, r.choice(("#24502a", "#3f7a3c", "#1c4022")), .8) for _ in range(46)) + tufts(0, 44, 97, 7, "#24502a", 50, 5, 3, .8) + tufts(30, 42, 98, 6, bk, 7, 6, 4, .5)
    water = path("M24 86C24 78 40 74 60 72C90 68 110 66 140 66H300V150H0V121C16 118 34 116 44 109C46 104 40 98 32 93C28 91 25 89 24 86Z", k.lin([(0, "#dcebf4"), (.3, "#a9cbe4"), (.62, "#4a9ace"), (1, "#2a84c4")]))
    # a family of three on the bank
    fam = ""
    for x, y, s in ((13.6, 61, .72), (21, 50.4, 1), (30, 49.6, 1.06)):
        fam += g(circle(0, 2, 1.9, bk) + blob("-2.6,5 0,4.2 2.6,5 3.4,9 3,14 2.4,17 -2.4,17 -3,14 -3.4,9", bk) + path("M-2.4 16H2.4L2.2 25H.6L0 18.6L-.6 25H-2.2Z", bk), x, y, s)
    fam += pen("15,66.6 17,65.4 18.4,64", bk, 1.2) + pen("23.6,57 25.6,61 27.4,57.4", bk, 1.4) + blob("32,53 35.4,55 35.6,60 33,61", bk)
    hiker = circle(189, 14.6, 1.8, bk) + path("M185.6 14C187 11.6 191 11.6 192.8 14Z", bk) + blob("186.6,17 190.6,16.6 192,20 191.4,25.6 187,26", bk) + blob("191,16.6 194,18 194.6,23 192,24", bk) + path("M187 25L191.6 25L193.4 30L195.6 34L194.6 35.6L193.4 34.6L190.4 29.4L187.4 32.6L187 35.6H183.6L184 34.4L185.4 34L186 30Z", bk) + pen("187,18.6 184.4,21 182.6,20.4", bk, 1.1) + pen("182.6,17.6 183,26 182.4,35", bk, .6)
    canoe = path("M56 101.6C66 98 78 92.6 84 89.6L96 89C93 95 90 97.6 84 99.6C76 102.4 68 106 61 107.6Z", "#1f6fb4", stroke=bk, sw=1, join="round") + pen("59,103.6 72,100 84,94.6 93,91", "#7ab8e4", 1.1) + pen("56,101.6 68,96.6 84,89.6", bk, 1.5)
    canoe += blob("80,88 81,82 84.6,79.4 90,80 94,84 95.6,90 92,89.6 86,90", bk) + circle(86, 76.4, 2.4, bk) + path("M81.4 75.6C83 74.6 83.6 71 86 71C88.4 71 88.6 74.6 90.4 75.6C88 77 84 77 81.4 75.6Z", bk) + pen("83,81 79.6,84 77,85.4", bk, 1.8) + pen("92,82 95,86 94.4,89", bk, 1.8) + pen("70,79.6 86,86 98,90", bk, 1) + blob("63,77! 67,77 71,79 71,80.6 66,80 63,78.6", bk) + blob("97,89 102,90.6 105,92! 100,92", bk)
    canoe += path("M62 110L74 106L88 101.6L94 100L93 103L86 104L90 106L80 107L84 109L74 110L68 111.6L74 113L63 114L70 116L60 117L66 119L59 120Z", bk) + "".join(line(x, y, x + w, y, bk, 1) for x, y, w in ((82, 113.6, 10), (86, 116.6, 6), (84, 110.8, 12)))
    scene(k, sky, ridge, firs, bank, water, bank, fam, hiker, canoe, box=(6, 6.4, 294.6, 142.6), face="#f6f9f9", edge="#c4ccd2")
    window(k, 109, 38, 294, 120, "#e4eef2", 7)
    k.over(lab(98.6, 31, "Naturally Wonderful", 12.6, "#4a6a3c", 104, GEORGIA, "400", style="italic"))
    k.add(lab(73, 48.6, "STATE", 19, "#23699f", 57, HUMAN, "600"), lab(74, 65.4, "PARKS", 18.4, "#23699f", 59, HUMAN, "600"))
    number(k, 119, 251, 42, 68, INK, 7.4)
    stack(k, "SP", 273, 42, 20, 30, 4.8, 8.4, INK)
    bottom(k, "#e9f3f7", 140.4, 256, 27, 149, stroke="#2a6a9c", sw=.7)


# ------------------------------------------------------------------- turkey and quail country

def gobbler():
    """A gobbler in full strut, fan up, three-quarters to the left; 60 by 66."""
    fan, dk = "", "#1c1512"
    for i in range(25):
        a = -114 + i * 10.0
        rr = 34 - 3.4 * abs(math.sin(math.radians(a))) - (2 if abs(a) > 90 else 0)
        fan += g(path(f"M-1 0C-2 {-rr * .5:.1f} -4.4 {-rr * .8:.1f} -4 {-rr + 2:.1f}C-2.4 {-rr - .4:.1f} 2.4 {-rr - .4:.1f} 4 {-rr + 2:.1f}C4.4 {-rr * .8:.1f} 2 {-rr * .5:.1f} 1 0Z", "#6a4630" if i % 2 else "#5a3826", stroke=dk, sw=.5) + path(f"M-4 {-rr + 4.4:.1f}C-2 {-rr + 2.8:.1f} 2 {-rr + 2.8:.1f} 4 {-rr + 4.4:.1f}", "none", stroke=dk, sw=1.8) + path(f"M-3.8 {-rr + 1.8:.1f}C-2 {-rr + .4:.1f} 2 {-rr + .4:.1f} 3.8 {-rr + 1.8:.1f}", "none", stroke="#b8844c", sw=1.1) + "".join(line(-2.4 + j * .12, -rr + 8 + j * 3, 2.4 - j * .12, -rr + 8 + j * 3, "#33201a", .7, .8) for j in range(4)), 36, 36, rotate=round(a))
    out = fan
    body = "8,50 9,42 14,36 22,32 32,32 42,36 48,44 50,54 46,62 36,66 24,66 14,64 9,58"
    out += blob(body, "#2a221f", stroke=dk, sw=.8)
    for y, x0, x1, c in ((36, 16, 40, "#6a4a30"), (40.6, 13, 45, "#4a3a34"), (45.4, 11, 47, "#7a5634"), (50.4, 10, 48, "#3f3430"), (55.4, 11, 48, "#6a4c34"), (60.4, 15, 44, "#3a302c")):
        out += "".join(path(f"M{x - 2.6:.1f} {y}q2.6 5 5.2 0", "none", stroke=c, sw=1.3) for x in [x0 + (x1 - x0) * i / 7 for i in range(8)])
    out += blob("34,42 44,42 50,50 52,60 48,67! 44,64 40,67! 37,58 34,50", "#5a4a42", stroke=dk, sw=.7) + "".join(line(x, y, x + 3, y + 9, "#e0d8cc", .9) for x, y in ((37, 50), (40, 50), (43, 51), (46, 53))) + pen("36,44 42,46 47,52", "#a8804c", 1.2) + blob("7,48 4,56 7,65! 11,62 12,54", "#4a3c36", stroke=dk, sw=.6)
    out += pen("17,44 12,48 8,53", "#8a7a6c", 1.6)   # beard
    # bare head and wattles
    out += blob("18,14 23,12.6 27,15 27,20 25,25 26,31 24,37 20,39 17,34 18,27 16.6,20", "#cc3a34", stroke="#5a1814", sw=.7) + blob("18,13 22,10.4 27,12 28,16 24,18.6 19,18", "#c8d4e4", stroke="#5a6470", sw=.6) + blob("16,16 19,15 20,20 17,26 15,22", "#d8463c", stroke="#5a1814", sw=.5) + circle(22.4, 14.4, .9, "#0c0a0a") + path("M18.4 14.6L13.6 16.6L18 17.4Z", "#d8b05a", stroke="#5a4414", sw=.4) + pen("21,24 21.6,30 21,35", "#f08a7a", .9)
    return out + pen("24,66 23,71 19,72", "#b86a5a", 1.8) + pen("23,71 27,73", "#b86a5a", 1.4) + pen("33,66 33,71 29,73", "#b86a5a", 1.8) + pen("33,71 37,73", "#b86a5a", 1.4)


@nc("National Wild Turkey Federation")
def nwtf(k):
    bk, blue, green = "#141816", "#1f66aa", "#3fa650"
    scene(k, rect(0, 0, 300, 150, k.lin([(0, "#a9c0e0"), (.3, "#d3e2ee"), (1, "#e6eef4")], 0, 0, 1, 0)), rect(0, 0, 300, 30, blue), rect(0, 117, 300, 34, green), rect(0, 116.4, 300, 1, "#f2f7f4"), box=(6.6, 6.4, 294.6, 142), face="#f6f8fa", edge="#c4ccd2")
    grass_ = blob("10,107 20,103 34,103 48,99 58,97 70,101 60,106 48,111 30,112.6 14,111", green) + tufts(12, 68, 107, 8, "#2f8a3c", 60, 5, 4, 1) + tufts(46, 66, 102, 9, "#4fb45c", 26, 6, 4, 1)
    k.add(grass_, g(gobbler(), 7, 42.6, .92), tufts(14, 52, 111, 6, "#4fb45c", 26, 8, 3, 1))
    # flowering dogwood branch
    lf, e = "#4a9a48", bk
    br = pen("33,27 40,28.6 45,32 45,40 50,48 54,52", e, 1.6) + pen("45,32 56,36 66,44 76,46.6 84,47", e, 1.6) + pen("66,44 68,38 74,36", e, 1.1)
    br += "".join(blob(d, lf, stroke=e, sw=1) + pen(m, "#a8d8a0", .7) for d, m in (("45,30! 47,22 53,17 61,15! 63,17 60,24 52,28", "47,28 53,22 60,17"), ("44,48! 43,43 45,39.6 49,42 52,49!", "46,42 49,47"), ("71,39! 74,33 81,30 91,29.6! 87,36 80,39.6", "73,38 80,34 89,30.6"), ("87,50! 92,46.6 98,47 105,50! 98,54 91,53.6", "89,50 97,50 104,50"), ("74,52! 79,51 86,56 89,62 90,69! 82,65 76,59", "76,54 82,60 88,67")))
    for x, y, s, rot in ((58, 33, 1, 10), (82, 43, .86, -8)):
        petals = "".join(g(path("M0 0C-6 -3 -6.6 -9 -3 -11.6L0 -10L3 -11.6C6.6 -9 6 -3 0 0Z", WHITE, stroke=e, sw=.9) + path("M-2.6 -11.2L0 -9.6L2.6 -11.2L0 -12Z", "#b8707a") + pen("0,-3 0,-8", "#c9ccd0", .5), rotate=a) for a in (45, 135, 225, 315))
        br += g(petals + circle(0, 0, 2.2, "#7aa83a", stroke=e, sw=.6), x, y, s, rotate=rot)
    k.add(br, circle(61, 16.6, 2.8, WHITE, stroke="#8a9aa4", sw=.5))
    k.add(blob("72,81.6! 73.6,74.6! 76.6,78 82,78 84,75.6 86,77.6 89,74.4! 90.4,77.4 95,77 99,74.8 100,77 106,80.6! 99,80.4 95,82 91,80.4 86,82 82,80.6", bk), lab(89, 92, "NWTF", 12, bk, 33, OLDSERIF, "700", stroke=bk, sw=.4), lab(89.6, 96.4, "Conserve. Hunt. Share.", 3.4, bk, 34, SANS, "700"))
    k.over(lab(152, 21.4, "Working for the Wild Turkey", 12.6, WHITE, 148, GEORGIA, "700", style="italic"))
    stack(k, "WT", 121, 40.6, 24, 30, 5.2, 9.4, bk)
    number(k, 148, 284, 40.6, 68, INK, 7.4)
    bottom(k, "#eef6f0", 140, 256, 27, 151)


@nc("NC Wildlife Habitat Foundation")
def habitat_foundation(k):
    bk = "#1f1a14"
    ox = lambda rx, ry, c, **kw: path(f"M{-rx} 0A{rx} {ry} 0 1 0 {rx} 0A{rx} {ry} 0 1 0 {-rx} 0Z", c, **kw)
    s = ox(47, 34.4, "#e9eeea", stroke="#2a3a2c", sw=1) + ox(43.6, 31.2, "#c39a78", stroke=bk, sw=1.8) + ox(33, 21.6, "#8a7844", stroke=bk, sw=1.7)
    def oval(words, a0, a1, size, inside=False):
        out, n = "", len(words)
        for i, ch in enumerate(words):
            t = math.radians(a0 + (a1 - a0) * i / (n - 1))
            rx, ry = (36, 24.4) if not inside else (40.4, 28.4)
            x, y = rx * math.cos(t), ry * math.sin(t)
            tx, ty = -36 * math.sin(t), 24.4 * math.cos(t)
            out += lab(round(x, 1), round(y, 1), ch, size, bk, None, OLDSERIF, "700", rotate=round(math.degrees(math.atan2(ty, tx)) + (180 if inside else 0)))
        return out
    s += oval("NORTH CAROLINA", 184, 276, 6.4) + oval("WILDLIFE", 304, 356, 6.4) + oval("HABITAT FOUNDATION", 160, 20, 6.4, True) + circle(-38.6, 6, .9, bk) + circle(38.6, 6, .9, bk)
    # the state behind an acorn on its twig
    s += path("M-30.6 5.6L-28 2L-24.6 1L-21 -2.4L-17 -3.6L-13.6 -7.4L-6 -9L31 -9.4L30.4 -6L31.6 -3L28 -1.6L30 1L26 3.6L23 4.6L20 8L15 9.6L11.6 13.6L5 8.6L-1 8L-3.6 5L-10 4.4L-14.6 5.8L-20 6.4Z", "#dfe6a4", stroke=bk, sw=1.3, join="round")
    s += path("M14 -24C6 -19 2 -15 -2 -13L-14 -13L-14 -11L0 -10L3 -9L4 -2L7 -2L7 -10C9 -14 14 -18 18 -23Z", "#7a5a4a", stroke=bk, sw=1.1, join="round")
    s += blob("-9,4! -11,-1 -7,-5 0,-6.4 8,-5 11,-1 9,4.6!", "#6a4a3c", stroke=bk, sw=1.3) + "".join(path(f"M{x} {y}q1.6 1.8 3.2 0", "none", stroke="#a8846a", sw=.7) for y, xs in ((-3, (-6, -2.6, .8, 4.2)), (-.4, (-8, -4.6, -1.2, 2.2, 5.6)), (2.2, (-7, -3.6, -.2, 3.2, 6))) for x in xs)
    s += blob("-8.4,4.4! 0,3 8.4,4.6! 9,12 5,18.6 0,21.4! -5,18.6 -9,12", "#a8704a", stroke=bk, sw=1.3) + pen("-4,7 -5,12 -2,17", "#e0b48a", 1.8, opacity=.8) + pen("5,7 6,12 3,17", "#6a3f28", 1.4, opacity=.7)
    scene(k, rect(0, 0, 300, 150, k.lin([(0, "#cdc99a"), (.35, "#c4c492"), (.5, "#a4ac78"), (.68, "#5f7448"), (.85, "#34502c"), (1, "#24401f")])), box=(6, 6, 294.6, 143), face="#f4f6f4", edge="#b8c0b4")
    window(k, 106, 32, 294, 116, "#f2f3ee", 6)
    k.add(g(s, 58.6, 75.6))
    k.over(lab(148.6, 22, "“Don’t Let The Dream Die”", 16.6, "#2f3f24", 170, HUMAN, "600", style="italic"))
    number(k, 117, 251, 41, 68, INK, 7.4)
    stack(k, "WH", 276, 42.6, 22, 31, 4.8, 7, INK)
    bottom(k, "#e6eee6", 140, 252, 26.4, 150.4)
