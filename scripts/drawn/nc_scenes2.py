"""North Carolina's picture plates, part two: museums, history and the coast."""

import math
import random

import clubs
from kit import SANS, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from nc_base import bottom, nc, stack
from nc_scenes import (HUMAN, INK, OLDSERIF, SCRIPT, WHITE, blob, number, pen, scene, tufts, window)
from newengland import clip

ARC = clubs.ins.arc_text


# ------------------------------------------------------------------ museums and the arts

@nc("North Carolina Aquariums")
def aquariums(k):
    r = random.Random(6)
    sea = rect(0, 0, 300, 150, k.lin([(0, "#5fd0de"), (.35, "#58b6cc"), (.7, "#4a86ae"), (1, "#2a3f80")]))
    sea += "".join(path(f"M{x} 0L{x + 16} 0L{x + 2} 150L{x - 26} 150Z", "#ffffff", .07) for x in range(10, 300, 38))
    sea += "".join(pen(f"{x},144 {x + r.uniform(-5, 5):.0f},{r.uniform(118, 128):.0f} {x + r.uniform(-6, 6):.0f},{r.uniform(96, 112):.0f}", "#33589a", 3, opacity=.45) for x in range(6, 108, 7))
    # sand tiger shark, turning down towards the reader
    dk = "#7a1c5c"
    skin = k.lin([(0, "#c43a72"), (.4, "#e8714e"), (.62, "#f39a5c"), (1, "#d2486a")], 0, 0, 1, .15)
    shark = blob("30,24 32,17 36,12.6 42,10.6! 40,18 43,26!", "#b02c74", stroke=dk, sw=.8) + blob("46,26 54,19.6 60,16.6 64,17! 62,22 66,28.6!", "#b02c74", stroke=dk, sw=.8)
    shark += blob("20,56 12,57.6 0,58.6! 6,63 18,64 26,66", "#a8246e", stroke=dk, sw=.7) + blob("50,58 56,62 66,68.4! 56,69.8 47,66", "#a8246e", stroke=dk, sw=.7)
    shark += blob("54,43 58,46 66,46.6! 67,40! 60,39", "#d8506a", stroke=dk, sw=.6)
    shark += blob("76,28 88,23 100,18.6 110,13 118,9.4! 118,15 112,17 108,19 102,26 95,31 92,36 89,46.6! 84,42 78,36", k.lin([(0, "#e4604e"), (1, "#a82c78")], 1, 0, .2, 1), stroke=dk, sw=.8)
    shark += blob("18,34 24,26 34,24.6 46,27.6 60,29 78,28.6 82,33 78,38 66,39 56,43 49,49 50,54 53,59 52,64 46,68 38,69.6 28,67.6 20,62 16.6,54 15.6,44", skin, stroke=dk, sw=.9)
    shark += blob("26,64 32,58 42,57 50,58 52,63 46,67.4 38,69 30,67.4", "#fbe2c8") + blob("33,63.4 40,65 49,63! 46,67 38,67.4", "#4a2454") + path("M35 64l1.4 1.1l1.4 -.8l1.6 1.1l1.6 -.9l1.6 .9l1.6 -1.1", "none", stroke="#e8d8d8", sw=.5)
    shark += pen("43,30 42,40 46,50", dk, 1, opacity=.6) + pen("47,33 46,41 48,46", dk, .7, opacity=.5) + ellipse(33, 57, 1.5, 1.1, "#2a1420") + "".join(circle(r.uniform(19, 72), r.uniform(31, 38) if i % 2 else r.uniform(34, 52), .7, "#8a2a5c", .8) if not i % 3 else "" for i in range(40)) + pen("28,30 22,42 22,54", "#f8b27a", 2.4, opacity=.55)
    # river otter curled in a somersault
    fur = k.lin([(0, "#a99a6c"), (.35, "#8a7a94"), (.7, "#7a4a9c"), (1, "#55308a")])
    ot = pen("66,88 58,82 57,74 60,66 58,56", "#5a3a94", 4.6) + pen("66,88 59,82 58,74 61,66", "#a88ac0", 1.4, opacity=.6)
    ot += blob("76,54 82,50.4 88,52.6 90,57 97,61 103,70 103.6,82 98,92 86,97.6 74,95 64,88 64,82 74,81 84,80 86,74 84,68 78,64 74.6,59", fur, stroke="#3a2458", sw=.9)
    ot += blob("74.6,59 72.4,57.6 76,54.4 80,52 86,53 88,58 84,63.4 78,63.4", "#b0a06c", stroke="#4a3a4c", sw=.7) + circle(78.6, 56.6, 1, "#1a1420") + ellipse(73.6, 58, 1.4, 1, "#2a2028") + circle(87, 53.4, 1.7, "#8a7a58", stroke="#4a3a4c", sw=.5) + pen("76,61 72,62.6", "#e8e0c4", .5) + pen("76,62 73,65", "#e8e0c4", .5)
    ot += blob("84,66 90,68 97,75! 92,76 84,72", "#a8986c", stroke="#4a3a4c", sw=.6) + blob("72,82 70,76 73,71! 75,76 77,81", "#a8986c", stroke="#4a3a4c", sw=.6) + blob("100,60 105,60 106,68! 102,66", "#6a6a7c", stroke="#4a3a4c", sw=.5)
    ot += pen("92,64 98,72 98,82 92,90 82,92", "#c4a8d8", 1.6, opacity=.55) + "".join(pen(f"{92 + i * 1.2:.1f},{84 - i * 3.6:.1f} {96 + i:.1f},{82 - i * 3.4:.1f}", "#40246a", .6) for i in range(5))
    # loggerhead rising beneath them
    gold, od = k.lin([(0, "#f7e23a"), (.6, "#f0b428"), (1, "#e8761e")]), "#6a4210"
    tu = blob("26,95 18,92 12,91.6 11,97 16,104 19,107! 19,100 24,99", "#ee8a2a", stroke=od, sw=.8) + blob("38,90 46,90.4 52,96 48,99 40,96", "#e87a24", stroke=od, sw=.7)
    tu += blob("22,98 30,97 44,97 56,102 68,112 78,124 82,150 54,150 40,130 28,114", k.lin([(0, "#ee8f2c"), (.6, "#e8761e"), (1, "#d8641a")], 0, 0, .8, 1), stroke=od, sw=.9)
    tu += blob("28,98 38,95 50,97 62,106 72,117 78,130 78,150 62,150 52,128 40,113", gold, stroke=od, sw=.8)
    tu += "".join(pen(d, od, .8, opacity=.75) for d in ("37,97 45,106 54,119 62,134 68,150", "49,98 58,109 67,122 74,138", "40,108 48,104 54,100", "49,119 57,113 64,108", "57,133 65,126 73,120", "30,102 40,113 50,128 58,148")) + "".join(pen(d, "#fdf2a0", 1.6, opacity=.6) for d in ("43,99 50,104", "55,105 61,112", "64,116 69,124", "49,108 53,114"))
    tu += blob("24,96 32,93 42,94 46,97 40,101 30,101", "#e8b02c", stroke=od, sw=.7) + pen("28,97 34,96 40,97", od, .6)
    tu += blob("52,96 60,91.4 72,90.6 82,94 90,102 96,111! 88,107 80,101.6 68,101 56,101", gold, stroke=od, sw=.9) + "".join(circle(round(60 + i * 3.8, 1), round(94.6 + (i % 2) * 2.6 + max(0, i - 4) * 1.8, 1), 1, "#b8761e", .8) for i in range(9))
    tu += blob("14,88 14,82 20,79.6 29,80.4 35.6,85 36,91 30,97 22,97 16,93", gold, stroke=od, sw=.9) + "".join(pen(d, od, .6, opacity=.75) for d in ("20,81 24,86 32,84", "24,86 22,92 28,96", "30,88 35,89", "24,86 30,88 28,94")) + ellipse(23.4, 84.6, 2.2, 1.6, "#14100c") + circle(24, 84, .5, WHITE) + pen("15,91 20,93.6 26,93.6", od, .9)
    scene(k, sea, shark, ot, tu, box=(7, 6.6, 292, 142))
    window(k, 107.6, 38, 291, 116.4, "#fdfdfd", 7)
    k.add(rect(247.6, 9, 37.4, 26, "none", stroke="#8fdcf0", sw=.8))
    k.over(lab(178, 18, "NORTH CAROLINA", 10, "#27346f", 108, HUMAN, "600"), lab(178, 32.4, "AQUARIUMS", 16.6, "#27346f", 108, OLDSERIF, "400"))
    number(k, 114, 252, 50.6, 54, "#1d1a1c", 9.4, "#1d1a1c", ratio=.84)
    k.over(lab(273.6, 71, "A", 33, "#1d1a1c", 25, SANS, "700"), lab(273.6, 105, "Q", 31, "#1d1a1c", 26, SANS, "700"))
    bottom(k, WHITE, 139.6, 249, 27, 149.4)


@nc("ARTS NC")
def arts(k):
    k.face = "#e8eef3"
    art = rect(0, 0, 300, 30, "#55b34c") + rect(0, 30, 32, 92, "#f2cf32") + path("M29 30H67L66 38L66.6 46L66 54L67 62L66 70L64 78L66 84L63 92L64 100L62 108L64 116L62 122H39L37 108L35 94L33 80L34 66L31 52L29 40Z", "#ea4a42")
    art += path("M67 30H104V122H62L64 116L62 108L64 100L63 92L66 84L64 78L66 70L67 62L66 54L66.6 46L66 38Z", "#0f76bc") + path("M101 30H104V122H97L99 104L98 86L100 66Z", "#ea4a42")
    art += "".join(pen(d, "#24282c", 3.6, opacity=.75) + g(pen(d, "#e8edf0", 2.6), .7, -.5) for d in
                   ("28,67.6 18,66.6 8,70 2,80 4,91 12,96.6 20,95 26,86 28,72! 27.4,86 31,97 38,102 46,99 50,96", "37.4,68 37,80 39.6,95! 40.4,78 47,69 56,65.4 64,65 71,68.6",
                    "38.6,51 50,51.4 62,54 80,59 101,63.6", "72,48 75.4,58 75,80 73.6,101", "101,69 94,66.4 86,67.6 85,72 90,80 97,88 97,95 90,98 84,95 80.6,91"))
    scene(k, art, rect(0, 121.4, 300, 30, "#1c2320"))
    k.over(lab(78, 21.6, "The", 14.4, WHITE, 23, HUMAN, "700"), lab(148, 21.6, "CREATIVE", 17, WHITE, 104, "Futura,'Gill Sans','Helvetica Neue',Arial,sans-serif", "600"), lab(220, 21.6, "State", 14.4, WHITE, 31, HUMAN, "700"))
    k.add(lab(56.6, 114.4, "artsnc.org", 16, "#24282c", 91, HUMAN, "700", opacity=.5), lab(56, 113.8, "artsnc.org", 16, "#e8edf0", 91, HUMAN, "700"))
    number(k, 118, 257, 38.6, 75, INK, 7.4)
    stack(k, "RT", 280, 37, 21, 34, 5.2, 7.6, "#22302e")
    bottom(k, "#eef2f4", 146, 266, 28, 148.6)


@nc("Aurora Fossil Museum")
def aurora(k):
    k.face = k.lin([(0, "#8f989c"), (.5, "#9ca5a9"), (1, "#878f94")])
    seal = circle(0, 0, 45, "#ddd9cc", stroke="#17181a", sw=1.3) + circle(0, 0, 29.4, "#a4acb1", stroke="#17181a", sw=1.2)
    seal += ARC("AURORA FOSSIL", 32.6, 0, 14.4, "#17181a", span=196, family=OLDSERIF, weight="700") + ARC("MUSEUM", 32.6, 180, 14.4, "#17181a", span=94, family=OLDSERIF, weight="700", inside=True)
    # a megalodon tooth: root, dark neck, then the enamel blade
    r = random.Random(2)
    blade = blob("-25,-17! -16,-13 0,-7 16,-13 25,-17! 24,-8 17,4 11,18 6,30 1,37 -2,37 -7,28 -11,16 -17,3 -24,-8", k.lin([(0, "#8a4a22"), (.4, "#7a3318"), (1, "#5a2010")], 0, 0, .4, 1), stroke="#2a140c", sw=.9)
    blade += blob("-22,-8 -10,0 0,3 10,0 22,-8! 14,2 4,8 0,8.6 -6,7 -15,1", "#1c1210") + blob("-14,2 -4,9.6 4,9.6 13,2! 4,16 0,18 -5,15", "#c08a5a", opacity=.55) + blob("3,10 8,8 6,20 1,32 1,20", "#a85a30", opacity=.6)
    blade += "".join(line(x, y, x + dx, y + 1.4, "#2a140c", .6) for i in range(11) for x, y, dx in ((19 - i * 1.7, 0 + i * 3.2, -1.6), (-19 + i * 1.6, 0 + i * 3.2, 1.6)))
    root = blob("-24.6,-26 -20,-25 -14,-21 -6,-17.6 4,-17.6 13,-21 19,-26 24,-25 25,-18 22,-9 13,-3 4,-.6 -4,-.6 -14,-4 -23,-10 -25.6,-18", k.lin([(0, "#c07a34"), (.5, "#b8763a"), (1, "#7e4a22")]), stroke="#2a140c", sw=.9)
    root += "".join(ellipse(r.uniform(-18, 18), r.uniform(-16, -5), r.uniform(1, 3.4), r.uniform(.5, 1.2), r.choice(("#dda45a", "#8a5226", "#a8662c")), .7) for _ in range(26)) + pen("-22,-22 -14,-17 -4,-14.6 6,-14.6 16,-18 23,-23", "#e6b06a", 1.4, opacity=.7)
    k.add(g(seal + g(blade + root, 0, -1, .98), 47.6, 75.4))
    window(k, 104, 38, fill="#c9d0d5", rx=6, stroke="#7f878c", sw=.7)
    k.over(lab(145, 30.6, "Dig the Past!", 23, "#141618", 138, HUMAN, "700"))
    number(k, 113, 252, 43.6, 70, INK, 6.8, "#5c6266")
    k.over(lab(279.6, 74, "H", 41, INK, 25, SANS, "700"), lab(279.6, 114, "S", 41, INK, 25, SANS, "700"))
    bottom(k, "#111315", 143, 269, 27, 146.6)


# ----------------------------------------------------------------- the Revolution

def militiaman(b="#14508e"):
    """An over-mountain man in shirtsleeves with his rifle across him; blue ink, 56 by 80."""
    w = WHITE
    out = blob("16,24 24,20 34,24 41,30 43,42 43,60 44,78! 10,78! 14,64 18,56 14,44 12,34", w, stroke=b, sw=1.3)
    # left arm bent to the hip, sleeve folds
    out += blob("16,24 11,28 7,38 2,47 1,51 5,57 12,64 19,70 23,66 17,58 12,51 17,42 19,32", w, stroke=b, sw=1.4) + blob("2,46.6 10,47 16,46.6! 12,52 6,55", b) + pen("9,58 15,63 20,68", b, 2.2) + pen("15,29 11,37 8,44", b, .9)
    out += blob("18,28 21,26 20,40 21,56 24,64 18,60 15,50 18,40", b) + "".join(pen(d, b, 1.2) for d in ("22,40 25,46 27,54", "26,34 30,40 33,48", "24,24 29,29 34,27", "31,25 36,30 38,38", "38,48 36,56 38,62"))
    out += blob("33,24 39,27 43,34 45,44 45,60 47,78! 42,78! 41,62 40,46 38,34", b) + pen("41,34 43,46", "#7ab0d8", 1)
    # belt, breeches and haversack
    out += blob("14,64 22,70 32,72 44,68 46,80! 8,80! 9,74", b) + pen("12,72 18,75 24,74", w, .9) + blob("33,60 41,58 42,68 36,71 32,67", w, stroke=b, sw=1.1) + pen("34,64 41,62", b, .9) + blob("10,66 16,68 14,75 7,77", w, stroke=b, sw=1.1)
    # rifle: stock at the hip, barrel to the upper right
    out += poly([(18, 66), (22.6, 69.6), (43, 45), (59, 25), (56.6, 22.6), (39, 41)], w, stroke=b, sw=1.4) + pen("24,62 40,44 56,25.6", b, .9) + pen("20,58 34,45 40,41", b, 1.5) + pen("36,49 41,52 44,49", b, 1.5) + blob("31,52 36,49 40,52 37,57 32,57", w, stroke=b, sw=1.1) + circle(57.8, 23.8, 1.6, w, stroke=b, sw=1)
    # head: slouch hat, hair tied back, face in profile turned right
    out += blob("19,21 18,14 22,8 30,8 35,10 36,13! 38,16 36,17! 36.6,21 32,24.6 28,23 26,26 21,26", w, stroke=b, sw=1.2) + blob("19,24 16,16 17,8 22,5 27,8 24,12 23,18 25,25", b) + pen("29,12.6 33,12", b, 1.4) + circle(31.8, 14.4, .9, b) + pen("31,20.6 34.6,20", b, 1.1)
    out += blob("14.6,14! 14,6 18,.6 26,-2 34,-.6 39,4 39.6,10 37,12.6! 34,7 27,5 20,7 17,14!", w, stroke=b, sw=1.4) + blob("17,14! 19,7.4 27,4.6 34,6.4 38,11.6! 32,9.6 25,8.6 20,11", b) + pen("19,4.6 26,1.6 34,3.4", b, .7)
    return out


@nc("Battle of Kings Mountain")
def kings_mountain(k):
    b, red = "#14508e", "#b8383a"
    k.face = "#f7fafb"
    band = rect(10, 114.6, 281, 28.6, b, 6)
    stripes = "".join(path(d, red) for d in ("M53 79C66 76 74 84 80 96C85 106 90 112 96 115H88C80 110 76 100 72 92C67 83 62 80 53 82Z", "M53 83C62 84 68 90 72 100C74 107 76 112 78 115H71C69 108 67 100 64 95C61 90 58 87 53 87Z", "M53 89C59 91 62 98 64 106L65 115H59C59 106 58 98 53 93Z"))
    k.add(band, stripes, g(militiaman(b), 11, 37.4, .98))
    k.add(star(72, 46.6, 7, b, .42), star(81.6, 54.6, 5, b, .42, rot=-70), star(74, 62, 4.4, b, .42, rot=-100))
    w = "OCTOBER 7, 1780"
    for i, ch in enumerate(w):            # set down the curve of the flag
        t = i / (len(w) - 1)
        x, y = 63 + 36 * t + 6 * math.sin(math.pi * t), 74 + 38 * t ** 1.1 - 1 * math.sin(math.pi * t)
        k.add(lab(round(x, 1), round(y, 1), ch, 5.4, red, None, SANS, "700", rotate=round(32 + 24 * math.sin(math.pi * t))))
    k.over(lab(150, 14.4, "TURNING POINT of the REVOLUTION", 9.4, "#1d3f78", 150, OLDSERIF, "700"), lab(91, 28, "Battle of", 15, red, 57, OLDSERIF, "700"), lab(182, 28.4, "Kings Mountain", 17.6, red, 115, SCRIPT, "700"))
    number(k, 110, 246, 38.6, 71)
    stack(k, "KM", 268, 39, 20, 31, 5, 8, b)
    for x in (20.6, 283):
        k.over(star(x, 128, 4.6, WHITE, .42))
    bottom(k, WHITE, 139, 242, 26.6, 151.4)


# ----------------------------------------------------------------------- the coast

def marlin(k):
    """A blue marlin arched out of the water, bill to the upper right."""
    dk = "#0a1640"
    back = k.lin([(0, "#7ad4c8"), (.3, "#2f9ab4"), (.7, "#2a62b0"), (1, "#1f3f8c")], 1, 0, 0, 1)
    bel = k.lin([(0, "#fdf6d4"), (.5, "#e6d98c"), (1, "#cfe2ea")], .8, 0, .1, 1)
    out = pen("22,35 30,40 36,42", "#8fb4d4", 1.8) + blob("31,49! 34,44 33,39 38,37.6 45,38.6 52,41 46,42 42,47 41,52!", "#5a96c8", stroke=dk, sw=.5) + pen("36,40 40,44", "#a8d0e8", .8)
    out += blob("30,51 22,52 14,53 9,54.6! 15,56.4 24,56 29,54", "#b4d8e6")   # a long fin trailing
    # tail
    out += blob("9,104 16,110 26,115 34,121 40,127 46,142 50,150! 40,146 36,132 32,123 22,118 14,113 8,108", "#4a78b0", stroke=dk, sw=.6) + blob("35,122 36,112 42,102 47,97 55,93! 50,100 46,107 43,116 42,130 38,128", "#cfe4ec", stroke=dk, sw=.6) + blob("8,106 14,112 24,117 34,121 34,126 22,121 12,114", "#c4dce8")
    # body: dark back over a pale belly
    out += blob("90,40! 84,45 80,50 84,53 78,57 68,63 58,69 46,75 34,82 26,91 18,99 13,106 8,106 6,98 8,86 13,74 22,64 34,55 48,49 64,46 78,43", bel, stroke=dk, sw=.7)
    out += blob("90,40! 78,43 64,46 48,49 34,55 22,64 13,74 8,86 6,98 8,107! 13,106 15,98 17,88 23,77 33,68 45,61 56,56 68,51 78,47", back)
    for i in range(14):                  # cobalt bars down the flank
        t = i / 13
        x, y = 66 - 58 * math.sin(t * 1.45) ** 1.05, 50.6 + 50 * t ** 1.25
        a = 70 - 78 * t
        out += path(f"M{x:.1f} {y:.1f}l{9 * math.cos(math.radians(a)):.1f} {9 * math.sin(math.radians(a)):.1f}", "none", stroke="#173a80", sw=2.3, cap="round", opacity=.75)
    out += pen("88,41.4 74,47 58,51.6 42,57.6 28,67 18,80 13,94", "#9ae4dc", 1.1, opacity=.8)
    out += pen("66,58 54,64 42,71 32,79 24,89", "#a8a070", .8, opacity=.7) + pen("60,64 48,71 36,79", "#8fa8b4", .7, opacity=.7)
    # gill plate, eye, jaw, bill
    out += blob("57,60 60,55 68,52 78,49.4 80,53 74,58 64,64 58,65", "#e9e2b8", stroke="#6a7a70", sw=.6) + pen("57,55 55,61 57,67", dk, 1) + circle(75.6, 50.4, 2, "#f4e8a0", stroke=dk, sw=.6) + circle(75.6, 50.4, 1, dk)
    out += path("M82 42.6L100 34L119 22.8L101 36L86 46Z", "#b8c8d8", stroke=dk, sw=.4) + path("M78 52.4C82 49 86 46 90 44.6L83 53Z", "#d8dfd4", stroke=dk, sw=.4)
    # pectoral and streaming pelvic fins
    out += blob("73,57 82,54.6 90,56 98,57.4! 90,60 82,60.6 75,61", "#8fc0d8", stroke=dk, sw=.6) + pen("57,69 50,80 42,92 36,98", "#b8d0dc", 1.4) + pen("60,68 55,79 48,89 40,97", "#8fb0c8", 1.1) + blob("50,71 56,69 54,75 50,78", "#24406a")
    r = random.Random(11)
    return out + "".join(circle(round(r.uniform(44, 108), 1), round(r.uniform(28, 96), 1), round(r.uniform(.4, 1.1), 1), "#a8c4e8", .7) for _ in range(54))


@nc("Big Rock Blue Marlin Tournament")
def big_rock(k):
    gold = [(0, "#fbe9a4"), (.35, "#d99a34"), (.55, "#fdf0b8"), (.75, "#c07a22"), (1, "#f0c868")]
    scene(k, rect(0, 0, 300, 150, k.rad([(0, "#1c1f9a"), (.7, "#0b0c66"), (1, "#06074a")], .3, .5, .9)), marlin(k), face="#0b0c66")
    window(k, 109, 36, fill="#eef1f4", rx=7)
    k.add(rect(252.6, 3.4, 44, 29.4, "#f2f4f6", 1))
    k.over(lab(154, 22.6, "BIG ROCK", 24, k.lin(gold), 167, "'Arial Black','Helvetica Neue',Arial,sans-serif", "800", stroke="#3a2408", sw=.5), lab(154, 31, "BLUE MARLIN TOURNAMENT", 6.8, "#aeb8d8", 167, "'Arial Black','Helvetica Neue',Arial,sans-serif", "700"))
    number(k, 123, 261, 42.6, 71)
    stack(k, "RK", 285.6, 44, 20, 32, 5, 5.6, "#2a2f78")
    bottom(k, k.lin(gold), 144, 264, 28, 152.6)


@nc("Buddy Pelletier Surfing Foundation")
def pelletier(k):
    bk = "#12141a"
    sky = rect(0, 0, 300, 150, k.lin([(0, "#7cc4e4"), (.28, "#8cc8dc"), (.4, "#cfdc94"), (.5, "#f2e65a"), (.68, "#f4e85e"), (1, "#e6d85a")]))
    sky += blob("58,28 66,25.6 76,27 70,30", "#e9dc8a", opacity=.8) + path("M0 44C30 36 50 44 80 38C130 34 200 44 300 36V52C200 56 120 52 0 56Z", "#a8d0b8", .5)
    # breaking wave: teal lip, pink foam, blue face
    wave = blob("0,87 10,86 22,88 28,86 30,98 36,86 44,80 56,79 66,79 76,84 88,84 108,92 118,100 126,122 90,120 40,122 0,104", "#eeb2d0") + blob("33,103 36,90 44,81 58,80.6 66,84 56,92 46,98 38,104", "#8accd2") + blob("0,86 8,87 16,86 24,90! 18,94 8,94 0,95", "#2a3f8e") + blob("0,97 12,95 22,97 14,100 0,100", "#5a4a9a")
    wave += blob("28,86 32,96 30,102 26,96", "#f4e85e") + blob("60,96 74,92 90,96 104,92 112,97 98,98 96,106 82,104 70,99", "#2f5aa8") + blob("40,106 56,100 76,99 96,107 110,115 96,113 70,110 50,113 36,115", "#f4d8c4") + blob("44,108 58,103 72,102 60,107", "#f4ec8a")
    face = path("M0 102C10 106 18 113 32 116C46 118 62 113 82 112C96 113 108 117 122 121C160 128 220 126 300 118V150H0Z", k.lin([(0, "#1b2440"), (.4, "#182018"), (1, "#1f4a94")]))
    face += path("M34 116C50 117 66 113 82 111.4C98 112 112 117 124 120L104 121C84 116 60 119 40 121Z", "#2c55a4") + "".join(pen(d, c, w) for d, c, w in (("112,119 130,124 160,127 200,128", "#eeb2d0", 2.2), ("150,134 190,138 240,134 300,136", "#f4e85e", 3), ("10,122 22,128 40,130", "#2f6ab8", 3), ("200,126 240,122 300,124", "#8accd2", 2), ("120,142 170,146 230,142", "#5a4a9a", 3), ("0,132 14,134 24,140", "#2f6ab8", 6), ("230,146 260,142 300,146", "#eeb2d0", 2)))
    # the surfer lays back into the turn, one hand high, one on the board
    rider = blob("82,62 86,58 92,60 96,64 97,72 98,82 92,86 82,86 74,90 66,97 60,98 62,91 70,85 78,80 84,74 86,67", "#f0b4c8")
    rider += pen("76,28.6 77,32 82,41 86,52 90,60", bk, 2.6) + blob("74.4,29 76,27.6 78,30 77.4,33 74.6,33", bk) + pen("79.6,36 84,48 87.6,60", "#e8a8c4", 1.2)
    rider += circle(93.4, 64.4, 4.2, "#e8a8b8") + blob("89,60 94,58.6 100,60 101,66 99,71 95.6,71! 96.6,65 92,62", bk) + pen("91.6,66 90.6,68", bk, .8)
    rider += blob("93,73 98,71 99.6,80 98.4,92 99,102 101,112! 98,112 95.4,101 94.4,90 95,80", bk) + blob("61,92 68,86 75,82! 77,86 74,92 66,95", "#2f4aa0", stroke=bk, sw=1) + blob("82,84! 88,84.6 92,89 90,95 82,97! 84,93 87,90", bk) + blob("66,94 76,92 84,95 82,98 70,99 60,101 60,97", bk)
    rider += pen("64,97 54,104 44,109 37,112", bk, 2.6) + pen("37,112 31,109 28,104", bk, 2.2) + pen("40,109.6 34,107 32,110", bk, 1.6) + pen("80,70 84,76 82,82", "#c87a9c", 1) + pen("90,74 92,80 90,84", "#c87a9c", .9)
    board = blob("28,107 40,113 60,113 82,111 98,113 106,117! 92,116 70,115.6 46,118 34,114", "#f6f0dc", stroke=bk, sw=.7)
    scene(k, sky, wave, face, board, rider, box=(7, 5.6, 294, 144), face="#f6f8fa", edge="#c4ccd2")
    k.add(rect(112, 33, 182, 88, "#dfe7ec", 5, opacity=.82))
    k.over(lab(152.6, 18, "Buddy Pelletier Surfing Foundation", 13, "#1c2126", 168, HUMAN, "700"))
    number(k, 119, 254, 41, 67)
    stack(k, "SF", 277.6, 38, 18, 30, 4.8, 9, "#1f4e80")
    bottom(k, "#e6f2f8", 139.6, 260, 26.4, 152, stroke="#5a7a94", sw=.8)


@nc("NC Coastal Federation")
def coastal_federation(k):
    navy, blue = "#1c1c46", "#2350c0"
    k.face = "#f7fbfd"
    scene(k, path("M0 0H300V31.4H84C78 30.6 76 25 68 24.4H0Z", navy), path("M0 24.4H68C76 25 78 30.6 84 31.4H300", "none", stroke="#3048b0", sw=1.6), rect(0, 122, 300, 28, navy), face="#f7fbfd")
    mark = path("M6 45.6H17.6L31 62.6V45.6H43.6V86H33L18.6 69V86H6Z", navy) + path("M80.6 51.6C74 46 68 44 61 44.6C49 45.4 42.6 54 42.8 65C43 78 51 86.4 63 86.4C70 86.4 76 84 80.8 78.4L73.4 73.4C70.6 76.4 67.4 77.8 63.4 77.6C57 77 53.6 72.6 53.4 65C53.4 58 57 53.8 62.6 53.6C66.6 53.4 70 55.4 73 59Z", navy)
    # a wading bird in white, cut out of the two letters, with a tuft of marsh grass
    bird = blob("29.6,71.6! 35,65 40.6,60 43,56 47.4,54.6 48.6,58 45.4,62.6 43.4,67 46,71 52,72.6 58,76 61,80.6 62,87! 54,87.6 45,85.6 38.6,79 37.2,71 39.6,64.6! 35,68", "#fbfdfe")
    reeds = "".join(pen(d, c, 1.2) for d, c in (("52,75 51.4,68 49,63.6", "#7a9a4a"), ("53,75 53.4,67 52,60", "#9ab85a"), ("54,75 55.6,66 58,59", "#7a9a4a"), ("55,75 58,68 62.6,63.6", "#9ab85a"), ("56,75 60,71 65,69", "#b4c87a")))
    k.add(mark, bird, reeds, pen("39.6,63 43,58.4", navy, .6), circle(45.6, 57, .6, navy))
    k.over(lab(43.6, 105, "COAST", 19.6, blue, 76, "'Arial Black','Helvetica Neue',Arial,sans-serif", "900"), lab(117, 19, "North Carolina", 10.4, "#7f9c74", 63, HUMAN, "400"), lab(191.6, 19, "Coastal Federation", 10.4, "#f4f6f8", 82, HUMAN, "700"))
    number(k, 116, 252, 38, 74)
    stack(k, "CF", 282, 38, 20, 33, 5, 8, "#20367e")
    bottom(k, "#f1f6f8", 147, 288, 28.4, 149)


def flying_goose(s=1.0):
    """A long-winged seabird gliding, seen side on; 40 by 11, white edged black."""
    return blob("0,8 7,4.4 14,3.4! 18,3 24,2.6 30,4 40,5.6! 32,6.6 27,6.4 22,9 15,9 12,6.4! 6,7", "#0f1418", stroke="#eef6fa", sw=.9)


def sea_oats(stems, edge="#1f2a2c", straw="#e9d9b0"):
    """Bent stems with drooping seed heads: (x0, y0, x1, y1, bend, head length)."""
    out, heads = "", ""
    for x0, y0, x1, y1, b, n in stems:
        cx, cy = x0 + (x1 - x0) * .28, y1 + (y0 - y1) * b
        out += path(f"M{x0} {y0}Q{cx:.1f} {cy:.1f} {x1} {y1}", "none", stroke=edge, sw=1.1, cap="round")
        for i in range(n):
            t = 1 - i * .045
            x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1
            y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y1
            a = math.degrees(math.atan2(2 * (1 - t) * (cy - y0) + 2 * t * (y1 - cy), 2 * (1 - t) * (cx - x0) + 2 * t * (x1 - cx)))
            for q in ((-24, 34) if i % 2 else (28,)):
                heads += g(path("M0 0C2 -1.9 5.6 -1.6 7.4 0C5.4 1.4 2 1.4 0 0Z", straw if (i + (q > 0)) % 3 else WHITE, stroke=edge, sw=.55), round(x, 1), round(y, 1), round(.95 - .3 * abs(i / max(1, n - 1) - .5), 2), rotate=round(a + q))
    return out + heads


@nc("Coastal Land Trust")
def land_trust(k):
    sky = rect(0, 0, 300, 150, k.lin([(0, "#2a86bc"), (.4, "#5c9ec8"), (.62, "#8ab0c4"), (.76, "#e6dc8a"), (.85, "#f4e45a"), (1, "#f0cf3c")], .1, 0, 0, 1))
    glow = path("M0 84C30 92 70 104 110 108C180 114 240 122 300 120V150H0Z", "#f2e060", .55)
    stems = [(4, 124, 28, 66, .1, 9), (8, 126, 17, 82, .2, 6), (12, 126, 36, 74, .2, 8), (5, 118, 9, 88, .3, 4), (14, 126, 49, 68, .25, 8), (24, 126, 57, 78, .2, 8), (18, 126, 73, 66, .15, 9), (30, 126, 74, 72, .3, 9), (26, 126, 104, 78, .08, 9),
             (38, 126, 76, 99, .1, 8), (46, 126, 72, 104, .2, 6), (32, 126, 47, 98, .2, 6)]
    blades = tufts(4, 60, 126, 34, "#3a3c24", 26, 3, 9, .9) + tufts(4, 52, 126, 26, "#c8a83a", 30, 5, 8, 1.1)
    wren = blob("75,82 76,76 79,73 82,75 81.4,82 79.6,87 79,91! 77,91! 76.6,87", "#12384a") + path("M82 75L84.4 76.4L82 77Z", "#12384a")
    birds = g(flying_goose(), 3, 36, 1) + g(flying_goose(), 12, 39.6, .84) + g(flying_goose(), 54, 38, .92) + g(flying_goose(), 78, 29.4, .84) + g(flying_goose(), 110, 20.6, .9)
    scene(k, sky, glow, blades, sea_oats(stems), wren, birds, face="#5c9ec8")
    window(k, 108, 32.4, 310, 120, "#fbfcfd", 7)
    k.over(lab(138, 21, "Coastal Land Trust", 20, "#f4d680", 191, OLDSERIF, "700", stroke="#4a3a14", sw=1), lab(246, 21, ".org", 10.6, "#f4d680", 20, OLDSERIF, "700", stroke="#4a3a14", sw=.6))
    number(k, 120, 258, 38, 73)
    stack(k, "CT", 285, 38, 19, 33, 5, 7, "#1f4a7c")
    bottom(k, "#f6cf62", 145.6, 268, 27, 151, stroke="#4a3c12", sw=1.2)


@nc("Core Sound Waterfowl Museum")
def core_sound(k):
    dk = "#1d2426"
    sky = rect(0, 0, 300, 150, k.lin([(0, "#86c2de"), (.4, "#92cbe4"), (.68, "#c9e2ec"), (.7, "#dfe6e4")]))
    sky += "".join(ellipse(x, y, a, b, "#e6f0f4", o) for x, y, a, b, o in ((60, 78, 70, 9, .3), (180, 34, 90, 6, .3)))
    # the far shore: keeper's quarters, cedars, beach
    land = path("M0 101C40 99 80 100 110 101L140 103V108H0Z", "#e2d6b0") + path("M0 105H140L116 108H0Z", "#c8b88c")
    land += rect(9, 93, 17, 9.6, "#b08a5a") + path("M7 93.4H28L25 90H10Z", "#a8784a") + poly([(26, 93), (28.6, 95), (28.6, 102.6), (26, 102.6)], "#d8c49a") + "".join(rect(x, y, 1.6, 2, "#5a4630") for x in (10.6, 14, 17.4, 20.8) for y in (94.4, 98.4)) + rect(11, 87.6, 1.6, 3, dk) + rect(24, 87.6, 1.6, 3, dk)
    r = random.Random(4)
    land += "".join(ellipse(round(x, 1), round(101 - h * .45, 1), 3.4, h * .55, c) for x, h, c in ((r.uniform(54, 106), r.uniform(3, 7.6), r.choice(("#4c5a3c", "#5c6a44", "#39462e"))) for _ in range(38))) + "".join(ellipse(x, 101.6, 2, 1.3, "#5c5a40") for x in (30, 34, 39, 52, 27))
    # Cape Lookout's tower, black checks set on their points
    lt = path("M42.8 50H49.6L51.4 103H41Z", k.lin([(0, "#f8f8f4"), (.65, "#ffffff"), (1, "#b8c0c4")], 0, 0, 1, 0), stroke="#8a9498", sw=.4)
    lt += clip(k, "".join(path(f"M46.2 {y - h}L{46.2 + w} {y}L46.2 {y + h}L{46.2 - w} {y}Z", dk) for y, h, w in ((50, 6.6, 4), (64, 7.4, 4.2), (82.4, 9.6, 5), (103, 9.6, 5.8))), "M42.8 50H49.6L51.4 103H41Z")
    lt += rect(42, 47, 8.4, 3, WHITE) + path("M42 47.6L43 43H49.4L50.6 47.6Z", dk) + rect(43.8, 39.6, 4.8, 3.6, "#5a686c") + path("M43 40L46.2 36.6L49.4 40Z", dk) + line(46.2, 36.8, 46.2, 34.4, dk, .7)
    water = rect(0, 108, 300, 42, k.lin([(0, "#4d87ac"), (.4, "#6a9ab4"), (1, "#a8c2c8")])) + "".join(pen(f"{x},{y} {x + 14},{y - 1.6} {x + 30},{y}", c, 1, opacity=.7) for x, y, c in ((6, 113, "#8ab4cc"), (100, 122, "#dfeaee"), (150, 112, "#c4dae4"), (190, 116, "#dfeaee"), (240, 111, "#c4dae4"), (20, 119, "#3f7496")))
    boat = path("M45.6 109.4C58 111.6 90 112 114 115.4L112 118.6H50C46.6 116 45.6 112 45.6 109.4Z", "#f8f6ee", stroke="#7a8488", sw=.5) + path("M58 111V104H72V101.4H79V112Z", "#f3efe2", stroke="#7a8488", sw=.5) + "".join(rect(x, y, 2.6, 2, "#33424a", .5) for x, y in ((63, 106), (69.6, 106.6), (74, 103))) + line(80, 114, 80, 86, "#6a5240", 1.1) + line(80, 90, 92, 113, "#6a5240", .6) + line(80, 90, 60, 104, "#6a5240", .4) + rect(47, 114.6, 64, 1, "#4a7a94")
    # the near shore: sand, a working dock and a hunting skiff
    shore = path("M0 128C14 126 24 134 30 137C60 132 100 142 160 137C210 130 260 134 300 126V150H0Z", "#dccba4") + path("M0 126C12 124 24 130 27 136H0Z", "#f1ebd8") + "".join(pen(d, c, w) for d, c, w in (("36,140 56,134 78,136 96,132", "#5f93b4", 3), ("50,143 80,139 104,143", "#8fb4c8", 2.6), ("60,130 74,127 90,129", "#dfeaee", 1.6)))
    shore += path("M0 122L12 121V126L0 127Z", "#b08a5a") + blob("13,118 16,119 18,126 24,128 25,134 21,133 15,128", "#2a2622") + rect(22, 122, 2, 11, "#6a543c") + "".join(ellipse(round(r.uniform(100, 290), 1), round(r.uniform(138, 144), 1), round(r.uniform(1.4, 4), 1), round(r.uniform(.7, 1.5), 1), r.choice(("#b8a27a", "#efe4c8", "#9a8662"))) for _ in range(46))
    shore += path("M268 112L292 108L296 128L276 130Z", "#8a5a44") + path("M270 114L292 110M272 120L294 116", "none", stroke="#5a3626", sw=1) + rect(284, 106, 2.4, 26, "#5a3626")
    scene(k, sky, land, lt, water, boat, shore, box=(7, 6.6, 294, 144), face="#f6f8fa", edge="#c4ccd2")
    glow = k.lin([(0, "#eef3f6", 0), (.09, "#eef3f6", .92), (1, "#eef3f6", .92)], 0, 0, 1, 0)
    k.add(rect(94, 36, 197, 74, glow, 8))
    k.over(lab(152.6, 19, "WWW.CORESOUND.COM", 11.6, "#141618", 138, SANS, "900"))
    number(k, 114, 248, 43, 68)
    stack(k, "CS", 267, 43, 19, 30, 4.8, 8, "#1f4e80")
    bottom(k, "#8a2f38", 138.6, 252, 26.4, 151)


def hatteras(k):
    """Cape Hatteras's spiral-banded tower, 14 wide, 66 tall."""
    dk = "#15181c"
    d = "M4.6 14H12.4L15 64H1.6Z"
    bands = "".join(poly([(-2, y + 13), (18, y), (18, y + 7.4), (-2, y + 20.4)], dk) for y in (0, 15.4, 31, 47))
    out = path(d, k.lin([(0, "#dfe4e8"), (.4, "#ffffff"), (1, "#b4bcc4")], 0, 0, 1, 0), stroke="#5a646c", sw=.5) + clip(k, bands, d)
    out += poly([(1.6, 64), (15, 64), (17.6, 67), (-1, 67)], "#7a4a3c") + path("M2.6 9.6H14.2L12.6 14H4.4Z", dk) + rect(2, 8.4, 12.8, 1.6, dk) + rect(5.4, 3.6, 6, 5, "#8a9aa4") + path("M5.4 3.6V8.6M7.4 3.6V8.6M9.4 3.6V8.6M11.4 3.6V8.6", "none", stroke=dk, sw=.6) + path("M4.4 4L8.4 -.6L12.4 4Z", dk) + circle(8.4, -1.2, .9, dk)
    return out


def duck_away():
    """A duck flying left, wings up; 12 by 9."""
    return blob("0,5 2.6,4 5,4.4 7,.6 8.6,-1! 9,2 8.4,4.6 11.6,5 12.6,6.4! 9.4,6.8 7.6,8.4 7.4,9.6! 5.4,7.4 3.4,6.4", "#2f2a28")


@nc("Ducks Unlimited")
def ducks(k):
    sky = rect(0, 0, 300, 150, k.lin([(0, "#2a94bc"), (.18, "#4aa6c8"), (.36, "#a9cdd8"), (.52, "#dbe2e2"), (.66, "#e2e4e2")]))
    sun = circle(94, 27, 16.4, k.rad([(0, "#f9ea4a"), (.5, "#f6c63c"), (.85, "#ef9038"), (1, "#f0a25a")], .5, .5, .5))
    dune = path("M0 96C20 98 44 99 60 97C80 95 100 97 122 99V114H104C84 112 62 112 44 116C28 119 14 117 0 116Z", k.lin([(0, "#e2b878"), (1, "#cf9a58")])) + path("M60 107C76 104 92 100 104 98.6C94 104 84 108 74 109Z", "#a8753e", .55) + pen("4,104 26,107 50,104", "#b8824a", 1, opacity=.6)
    brush = path("M0 95C16 93 30 98 48 96C58 94 70 97 84 95C96 93 108 95 122 94V100C104 98 92 97 80 99C64 101 40 100 24 101C14 101 8 99 0 100Z", "#6a4638")
    brush += tufts(0, 56, 97, 9, "#5a3c30", 60, 2, 5, .6) + tufts(74, 122, 97, 10, "#5a3c30", 60, 4, 5, .6) + tufts(26, 46, 97, 14, "#7a5a48", 24, 6, 6, .5) + tufts(94, 112, 97, 15, "#7a5a48", 26, 7, 6, .5) + tufts(10, 22, 115, 8, "#7a5230", 9, 8, 2, .7) + tufts(80, 94, 112, 9, "#7a5230", 10, 9, 2, .7)
    sea = path("M0 116C14 118 28 119 44 116C62 112 84 112 104 114L108 107C114 105 120 104 130 105H300V150H0Z", k.lin([(0, "#1a87a8"), (1, "#0f6a90")])) + "".join(pen(f"{x},{y} {x + 16},{y - 1} {x + 34},{y + .4}", "#4aa6c4", .8, opacity=.6) for x, y in ((14, 126, ), (70, 120), (150, 125), (210, 140), (30, 140), (250, 125), (110, 142)))
    flock = "".join(g(duck_away(), x, y, s) for x, y, s in ((98, 23, .95), (114, 17, .92), (113.6, 29, .92), (127.6, 15, .92), (127, 28.6, .92), (142, 12, .95), (142, 28, .92)))
    scene(k, sky, sun, dune, sea, brush, g(hatteras(k), 57.4, 33.6, 1), flock, box=(5.6, 6.6, 295.4, 142), face="#f6f8fa", edge="#c4ccd2")
    window(k, 113, 39.6, 294, 118, "#e9eef2", 7)
    # the club's lettering, with a plain duck's head
    k.add(blob("171,29 170,22 173,16.6 178,14 183,15 186,18.4 191,20.4! 186,21.6 183,21 181,24 182,29!", "none", stroke="#2f8a5c", sw=1.5) + circle(181.4, 18.6, .8, "#2f8a5c"))
    k.over(lab(217, 29, "Ducks Unlimited", 8.6, "#2f8a5c", 62, HUMAN, "600"))
    number(k, 121, 256, 44, 69)
    stack(k, "DU", 273, 45, 19, 30, 4.8, 6, "#1f4e80")
    bottom(k, "#d2242e", 140.6, 252, 26, 150)
