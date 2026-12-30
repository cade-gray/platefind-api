"""Florida's cause and pride plates, second half: Imagine to America 250,
Margaritaville, Universal Orlando Resort and the Divine Nine. The scenery
helpers are in fl_groups.py. The fraternity and sorority crests come from
greek.py; Iota Phi Theta's and Sigma Gamma Rho's are drawn here, as plain
heraldic versions with the Greek letters."""

import math
import random

import dies
import greek
from build_plate_svgs import state_shape
from clubs import blob, oval, pen, pol, realtor
from fitted import fit
from fl_base import INK, decal, fl, name, number, slots
from fl_groups import (HEAVY, NARROW, WHITE, WIDE, border, cabbage, crown, frond, glints, pair, puffs, trunk)
from insignia import arc_text, wave
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab

SLAB = "Rockwell,'Roboto Slab',Georgia,serif"
ROMAN = "'Trajan Pro',Cinzel,'Times New Roman',Georgia,serif"
SCRIPT = "'Snell Roundhand','Savoye LET','Segoe Script',cursive"


def heart_at(cx, cy, w, h, c, rotate=None, **kw):
    """A plump heart w wide and h tall, centred at (cx, cy)."""
    d = "M0 -26C-6 -46 -50 -46 -50 -12C-50 14 -18 34 0 50C18 34 50 14 50 -12C50 -46 6 -46 0 -26Z"
    return g(path(d, c, **kw), cx, cy, round(w / 100, 3), sy=round(h / 92, 3), rotate=rotate)


# ------------------------------------------------------------------ Imagine
@fl("Imagine")
def imagine(k):
    k.face = k.lin([(0, "#7cc2e6"), (.5, "#59ace0"), (1, "#4a9edb")])
    rnd = random.Random(3)
    soft = k.rad([(0, "#b9dff2", .75), (1, "#b9dff2", 0)], r=.5)
    k.add("".join(ellipse(rnd.randint(0, 300), rnd.randint(4, 146), rnd.randint(24, 52), rnd.randint(9, 20), soft) for _ in range(16)))
    border(k, "#b9d6dc", 4.5)
    slots(k, "#5f7074", "#4a5a5e")
    decal(k, "#1c1f22", "#b9c4bc")
    y, dk, r = "#eef04a", "#1c2a22", "#cf2f3a"
    for c, x, w in zip("IMAGINE", (69.5, 97, 127, 154, 180, 206, 233), (3.6, 17, 16, 17, 3.6, 15, 14)):
        for sw, o in ((11, .45), (7.4, 1)):
            k.add(lab(x, 34.4, c, 24, y, w, "Futura,'Avenir Next','Helvetica Neue',sans-serif", "700", stroke=y, sw=sw, opacity=o).replace("<text ", '<text stroke-linejoin="round" '))
        k.add(lab(x, 34.4, c, 24, "#6f9c4a", w, "Futura,'Avenir Next','Helvetica Neue',sans-serif", "700", stroke=dk, sw=2.8))
    # a long-haired face in loose coloured line, round glasses and all
    hair = ("141,54 130,60 122,70 118,82 119,91 124,95 129,93! 125,84 126,75 132,66", "143,61 135,70 129,80 128,88 134,95 138,96! 137,86 138,76 142,66",
            "152,52 160,55 170,57 179,65 184,76 183,88 179,97! 176,92 178,82 175,72 166,63", "154,56 160,64 165,75 167,86 167,95! 162,88 160,78 157,68", "166,58 172,68 175,80 172,88")
    k.add("".join(pen(p, "#f3e3e2", 3) for p in hair), "".join(pen(p, r, 1.7) for p in hair))
    k.add(oval(4, 3.7, "none", 145.6, 68.6, stroke="#1d2a2c", sw=1.4), oval(3.8, 3.5, "none", 157.4, 69.6, stroke="#a7d8ea", sw=1.4), pen("149.6,68.6 151.6,67.8 153.6,69", "#5a7a86", 1.1),
          pen("151.8,71 152.4,77 150.4,81 147,82", "#d8dfa0", 1.5), pen("146,91 149.6,89.8 153,91", r, 1.5))
    pair(k, "#111113", 21, 116, 188, 284, 46, 68)
    k.over(lab(151, 136.4, "FLORIDA", 15, "#efeb9a", 158, "'Bodoni 72','Bodoni MT',Didot,Georgia,serif", "700", stroke="#23261c", sw=2))


# ------------------------------------------------------------------ In God We Trust
@fl("In God We Trust")
def in_god_we_trust(k):
    gr, dk, o = "#1c7a58", "#1d3830", "#ef6a1c"
    k.face = "#d6d6dc"
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#e2e2e8"), (1, "#cbcbd4")])), state_shape("Florida", 77, 31, 122, fill="#93b2a8"))
    k.add(circle(162, 62, 17.6, k.rad([(0, "#f98a36"), (.7, o), (1, "#d95a14")], .4, .35, .7)), circle(134.6, 96, 22, k.rad([(0, "#f98a36"), (.7, o), (1, "#d95a14")], .4, .35, .7)))
    leaf = blob("0,0! 6,-6 14,-8 22,-4 28,2! 20,7 11,8 4,5!", dk) + path("M2 .4C10 -1 18 0 26 2M9 -.4L13 -5M15 0L19 -4M10 0L13 5M16 .6L19 5", "none", stroke="#8fb0a2", sw=.6)
    k.add(pen("117,51 128,58 138,66 144,74", dk, 2.4), g(leaf, 128, 57, .95, rotate=-26), g(leaf, 130, 58, .9, rotate=150), g(leaf, 134, 62, .8, rotate=118), g(leaf, 140, 66, .8, rotate=12))
    flower = "".join(g(blob("0,0! -4.6,-4 -5,-9.6 -1.4,-11.6! 0,-10.6! 1.4,-11.6! 5,-9.6 4.6,-4!", "#f4f3ee", stroke=dk, sw=.8), rotate=a) for a in range(0, 360, 72)) + "".join(pen(f"0,0 {4.6 * math.cos(math.radians(a)):.1f},{4.6 * math.sin(math.radians(a)):.1f}", o, .8) for a in range(10, 360, 40)) + circle(0, 0, 1.6, "#f2c23a")
    k.add("".join(g(blob("0,0! 5,-5 12,-5 17,0! 12,4 5,4!", dk), x, y, .9, rotate=a) for x, y, a in ((152, 88, 170), (156, 104, 140), (170, 104, 60), (172, 80, -50), (160, 78, -110))),
          g(flower, 152, 85, .9, rotate=10), g(flower, 170, 86, .9, rotate=40), g(flower, 160.6, 101, .95, rotate=-12))
    slots(k, "#f2f2f4", "#c3c3ca")
    decal(k, "#1d2f28", "#b9c8c0")
    name(k, dk, w=120, x=148, size=24)
    pair(k, gr, 14, 107, 187, 289, 42, 72, 8.8)
    words = "".join(dies.fit(w, x0, x1, 125.4, 15.6, 2.5, gr, .74) for w, x0, x1 in (("IN", 64, 80), ("GOD", 89, 124), ("WE", 135, 159), ("TRUST", 169, 232)))
    k.over(words)


# ------------------------------------------------------------------ Invest in Children
def print_hand(c="#1d1513"):
    """A child's small inked handprint, fingers up; about 26 wide and 28 tall round 0, 0."""
    out = blob("-7,0 -3,-3 3,-3 7,0 8,6 5,12 0,14 -5,12 -8,6", c)
    for x0, y0, x1, y1, w in ((-6, -2, -9.6, -11, 2.8), (-2.4, -4, -3.6, -15, 3), (1.6, -4, 2, -15.6, 3), (5.4, -2, 7.6, -12.4, 2.8), (7, 5, 13, -.6, 3)):
        out += path(f"M{x0} {y0}L{x1} {y1}", "none", stroke=c, sw=w, cap="round")
    return out


@fl("Invest in Children")
def invest_children(k):
    t, dk, sand = "#3fb4a8", "#2a1c18", "#f3ab84"
    k.face = "#f6d2ba"
    k.add(rect(0, 0, 300, 68, k.lin([(0, "#f7cdb2"), (1, "#f2dccb")])), rect(0, 66, 300, 84, k.lin([(0, "#7fc8bd"), (.18, "#4bb8ad"), (1, t)])), glints(4, 296, 70, 100, "#a9ddd2", 40, 5, .9, .6, 22),
          path("M44 113C70 106 92 104 118 98C160 92 232 96 300 100V126C284 122 268 128 262 150H94C96 138 84 126 60 119Z", "#f2ddcb"), path("M50 114C76 108 100 105 122 100C164 95 232 99 300 103V121C280 120 264 128 258 150H100C100 138 88 126 66 119Z", sand),
          glints(120, 290, 106, 146, "#e08f68", 26, 8, .8, .5, 10))
    shell = path("M6 118C6 108 18 104 27 108C38 110 46 122 44 136C44 144 40 148 34 150H4Z", "#f3c3a4", stroke="#c98a6a", sw=.8) + "".join(pen(p, "#fbe8d8", 1.3) + g(pen(p, "#d08f70", .6), .9, .5) for p in ("8,148 7,130 8,110", "10,148 14,128 17,107", "12,148 22,130 28,109", "14,149 30,134 38,116", "16,149 34,140 44,128", "18,150 34,146 43,140"))
    k.add(shell)
    # the palm, with two children and a baby at its foot
    k.add(trunk(151, 122, 156, 66, 6, 4.6, "#c9764a", 1, "#5a2f1c", 13), g(crown(25.6, "#1d6f6a", t, (-150, -115, -80, -50, -20, 8, 34, 180, 158, 136), 11, 2, .34), 154, 62), circle(153.6, 67.6, 2.2, dk), circle(158, 68, 2, dk))
    girl = pen("137,82 132,77 130.4,75", "#efc09a", 2) + circle(142.6, 84.4, 4, "#efc09a", stroke=dk, sw=.6) + blob("138.6,85! 138,79 143,78 147.4,80 148.4,86! 149.6,90 147,90! 146,84 142,82!", dk) + path("M139 89L146 89L151 107.6L131.6 107.6Z", t, stroke=dk, sw=.7) + path("M145 90L152 96L150.6 98L144 94Z", t, stroke=dk, sw=.5) + path("M136 108V121M146 108V121", "none", stroke="#efc09a", sw=2.6) + path("M133.6 122H138M144.6 122H149", "none", stroke=dk, sw=1.6)
    boy = circle(164, 85, 3.9, "#d99a6c", stroke=dk, sw=.6) + blob("160,85! 160,80 165,79.4 168.6,82 168.4,86! 166,83 163,82.6!", dk) + path("M158.6 89.6H169L170 104H158Z", "#f3f3ea", stroke=dk, sw=.7) + "".join(line(158.6, y, 169.6, y, "#2f8f8a", 1.5, cap="butt") for y in (92, 95.4, 98.8, 102)) + path("M157.6 104H170.6L170 113H165L164 107L163 113H158Z", dk) + path("M160.6 113V121M167.4 113V121", "none", stroke="#d99a6c", sw=2.4) + path("M158 122H162.4M166 122H170.4", "none", stroke=dk, sw=1.6)
    baby = circle(151, 107, 3.8, "#efc09a", stroke=dk, sw=.6) + path("M147.4 106C148 102 154 102 154.6 106C152.6 104.4 149.6 104.4 147.4 106Z", dk) + blob("146,112 151,110.6 156,112 158,119 154,123.6 148,123.6 144,119", "#f3efe2", stroke=dk, sw=.7) + ellipse(146.4, 122, 3, 1.8, "#efc09a") + ellipse(155.6, 122, 3, 1.8, "#efc09a") + path("M147 117H155M148 114.4H154", "none", stroke=t, sw=1)
    k.add(girl, boy, baby)
    k.add("".join(pen(p, "#2f8f80", 1.4) for p in ("292,150 294,126 282,102", "290,150 288,130 270,112", "294,150 297,120 292,94", "286,150 280,134 262,124", "292,146 284,120 272,100")),
          g(print_hand(), 257, 133, .72, rotate=-6), g(print_hand(), 277, 133, .72, sy=.72, rotate=14))
    border(k, "#cfdcd2", 4.5)
    slots(k, "#7f7f72", "#66665c")
    decal(k, "#241c1a", "#c9b9a4")
    k.add("".join(lab(x, 30.6, c, 20, "#2a1f1d", w, "'Century Schoolbook','Bookman Old Style',Georgia,serif", "700") for c, x, w in zip("FLORIDA", (83.6, 104.6, 127.6, 151.6, 172, 192.4, 215.6), (12.6, 13, 16, 16, 7.4, 16, 16))))
    pair(k, "#1c1513", 21, 112, 187, 282, 47, 67)
    k.over(lab(150, 142.6, "Invest in Children", 16.4, "#2a1c1a", 157, NARROW, "700", style="italic"))


# ------------------------------------------------------------------ Lauren's Kids
def flutter(a, b):
    """A small two-colour butterfly, 26 wide and 22 tall round 0, 0."""
    wing = blob("0,0! 3,-8 9,-12 13,-9 12,-3 6,0!", a) + blob("0,1! 6,1 10,4 9,9 4,10 1,6!", b)
    return wing + g(wing, s=-1, sy=1) + line(0, -4, 0, 7, "#2a2430", 1.4) + pen("0,-4 -2,-8 -4,-9", "#2a2430", .6) + pen("0,-4 2,-8 4,-9", "#2a2430", .6)


@fl("Lauren's Kids")
def laurens_kids(k):
    m, t, y, dk = "#c4368c", "#2a93a6", "#f0dc4a", "#201c1c"
    k.face = "#dbe5ea"
    k.add(rect(0, 0, 300, 110, k.lin([(0, "#8fb4c2"), (.28, "#a9c6d0", .8), (.7, "#dbe5ea", 0)], .3, 0, .4, 1)),
          path("M0 96V44L28 26L50 66L56 114Z", k.lin([(0, "#e6cfe0"), (1, "#cf7ab8")], .8, 0, .2, 1)),
          path("M54 114L72 60L120 4H300V74C250 66 180 72 130 82C100 90 74 102 54 114Z", k.lin([(0, "#ecd23c"), (.4, "#f1e060"), (.8, "#eee6a4"), (1, "#e2e6dc")], 0, .5, 1, .3)),
          path("M0 96C20 100 40 106 56 114C80 100 110 88 140 80C200 68 250 68 300 74", "none", stroke="#6f7a80", sw=.7))
    d = "M54 78C47 50 14 52 15 72C16 90 38 100 55 115C70 100 92 88 95 68C95 50 62 50 54 78Z"
    cid = k.id("heart")
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    stripes = rect(10, 46, 90, 72, m) + "".join(line(12 + i * 13, 40, 62 + i * 13, 100, t, 5) for i in range(-4, 7)) + path("M8 62L82 104L56 120L8 100Z", y) + "".join(circle(x, yy, 4, "#f0a83c") for x, yy in ((27, 82), (40, 90), (50, 102), (60, 99), (26, 74), (40, 101)))
    k.add(f'<g clip-path="url(#{cid})">{stripes}</g>', path(d, "none", stroke=dk, sw=5.4, join="round"), g(flutter(y, y), 74, 70, .7, rotate=24), g(flutter(t, m), 103, 44, .74, rotate=22))
    k.add(lab(49, 121.6, "PREVENTING CHILD ABUSE", 4.6, m, 67, WIDE, "900"), lab(49, 127.6, "HEALING SURVIVORS", 4.6, m, 53, WIDE, "900"))
    border(k, "#d3dfe4", 3)
    slots(k, "#7a8284", "#666e70")
    decal(k, "#242628", "#8a9496")
    name(k, "#211d20", w=131, x=149, size=24)
    number(k, "#191618", x0=120, x1=283, y=46, h=69)
    k.over("".join(lab(82.6 + i * 9.72, 140.6, c, 13.6, "#2f8ea2", {".": 1.6, "I": 2.2}.get(c, 6), HEAVY, "400") for i, c in enumerate("LAURENSKIDS.ORG")))


# ------------------------------------------------------------------ Live the Dream
def orator():
    """An anonymous man in a dark suit speaking at a microphone, in black and grey; drawn at plate size."""
    dk, mid, lt, hi = "#17171a", "#6a666a", "#a5a0a4", "#d2cfd2"
    out = blob("134,107! 137,99 142,91 148,86! 160,82 168,80! 174,84 180,88! 176,95 170,102 160,107! 148,109!", dk)
    out += path("M148 86L152 90L160 82L157 79Z", "#eeecec") + path("M146 92L160 84L168 80L152 98L147 107L143 107Z", "#2c2b30") + pen("168,81 156,92 148,106", "#6a686e", .9) + path("M149 89L152 91L148 104L144.6 104Z", "#0c0c0e")
    # head turned to the left
    out += blob("140.6,63! 141,56 146,49 154,46 163,47 169,53 170.4,61 168,69 165,74! 164,81 158,85 150,86! 146,85.6 144.6,82.6! 145,80 143.4,78.6! 143,76.4 142,74.6! 142,72.6 142,71.4! 138.8,70 138.8,68.6! 140.4,66!", mid)
    out += blob("143,53.6! 147,48 154,45.4 163,46.6 169.6,53 171,61 168.8,70 165,75! 163,70 162.6,66! 161.6,60 158,57 152,54.6!", dk)
    out += blob("142.4,56! 147,54.6 153,56.4 156,60! 150,59.6 142,60!", lt) + blob("145,66 151,65 155,68 152,73 146.6,72!", lt) + blob("150,75 157,72 162,75 160,81 153,85 148,84!", "#565358") + pen("142,60.6 146,59.6 149,61", dk, 1.3) + pen("143.4,63.6 146.6,63.4", dk, 1.1) + pen("142,74.8 146,75.2 148.6,74.4", dk, 1.1) + pen("141,69.4 143.6,69.4", dk, .8)
    out += blob("158,64 161,62.6 162,66 160,70 158,69", lt, stroke=dk, sw=.6) + pen("150,54.4 145,56.6", hi, .6)
    # the microphone and its arm
    out += pen("131,82 126,90 122,99 121,107", dk, 2.4) + pen("125,92 128,100 131,107", mid, 1.8) + g(oval(6, 4.4, dk) + oval(4.4, 3, "#3a393e") + path("M-4 -1H4M-4 1.2H4M-1.6 -3V3M1.6 -3V3", "none", stroke=lt, sw=.5) + rect(-9, -2.4, 4, 4.8, mid, 1), 132.6, 77, 1, rotate=-28)
    return out


@fl("Live the Dream")
def live_the_dream(k):
    k.face = k.lin([(0, "#2f62b4"), (.5, "#4a86cc"), (1, "#2a64b4")])
    soft = k.rad([(0, "#cfe0f2", .95), (1, "#cfe0f2", 0)], r=.5)
    k.add(ellipse(150, 78, 160, 66, soft), ellipse(24, 60, 40, 30, soft), ellipse(280, 92, 40, 40, soft))
    red = "#d23c40"
    k.add(path("M38 32C70 18 100 14 124 34C160 40 230 30 276 40C266 66 262 92 264 126C220 146 170 122 128 124C104 126 84 124 72 130C64 100 50 60 38 32Z", "#f3eff2"))
    for i in range(6):
        k.add(path(f"M124 {36 + i * 15.4:.1f}C166 {41 + i * 15:.1f} 226 {30 + i * 16:.1f} {276 - i * 2.4:.1f} {40 + i * 15.4:.1f}L{275 - i * 2.4:.1f} {47 + i * 15.4:.1f}C226 {37.6 + i * 16:.1f} 166 {48.6 + i * 15:.1f} 125 {43.6 + i * 15.4:.1f}Z", red, (1, .45, .28, .28, .6, .95)[i]))
    for y in (100, 114):
        k.add(path(f"M{64 + (y - 100) * .3:.1f} {y + 2}C84 {y - 2} 106 {y + 1} 127 {y}V{y + 7}C106 {y + 8} 84 {y + 5} {66 + (y - 100) * .3:.1f} {y + 9}Z", red, .8))
    k.add(path("M38 32C70 18 102 14 142 27C130 30 125 34 124 42L125 88C102 84 80 90 62 96C56 74 48 52 38 32Z", k.lin([(0, "#2f4fa4"), (.6, "#5a82c8"), (1, "#9ab8e2")])))
    k.add("".join(star(x, y, 3, WHITE, rot=-80) for x, y in ((48, 37), (62, 32), (76, 28.6), (90, 26.4), (104, 26), (55, 44), (69, 39.6), (83, 36), (97, 33.6), (112, 33), (60, 52), (74, 47.6), (88, 44), (102, 41.4), (115, 41.6), (62, 63), (78, 57), (92, 53), (106, 50), (118, 51), (68, 72), (84, 67), (98, 63), (112, 60), (72, 82), (90, 76), (106, 71), (118, 68))))
    k.add(orator())
    border(k, "#c9dce8", 4.5)
    slots(k, "#6f7a84", "#5a646e")
    decal(k, "#1f2a3a", "#4a5a70")
    k.add(lab(152, 26, "Florida", 20.4, "#26324e", 91, "'Bookman Old Style','Century Schoolbook',Georgia,serif", "700", rotate=2, stroke="#26324e", sw=1.6), lab(151.4, 25.4, "Florida", 20.4, WHITE, 91, "'Bookman Old Style','Century Schoolbook',Georgia,serif", "700", rotate=2))
    pair(k, "#141216", 19, 117, 187, 284, 47, 67)
    k.over(lab(152, 140.4, "Live the Dream", 13.4, "#20181c", 117, "'Bookman Old Style','Century Schoolbook',Georgia,serif", "700"))


# ------------------------------------------------------------------ Florida Stands with Israel
@fl("Florida Stands with Israel")
def israel(k):
    b, gr = "#2a5fae", "#2f9a44"
    k.face = "#f0eeea"
    k.add(path("M0 0H300V46C260 52 220 52 180 46C120 36 60 28 0 42Z", "#1c2c86"),
          path("M0 42C60 28 120 36 180 46C220 52 260 52 300 46V80C240 88 200 74 150 66C100 58 50 56 0 62Z", k.lin([(0, "#eae5e0"), (1, "#f7f6f2")])),
          path("M0 60C50 54 100 58 150 66C200 74 240 88 300 80V150H0Z", k.lin([(0, "#c6dbea"), (.6, "#9cc2de"), (1, "#7eacd0")])),
          path("M100 113C160 106 240 116 300 118V150H100Z", k.lin([(0, "#3f7ab4", .1), (1, "#2a5f9a")])), path("M100 112C160 104 240 116 300 117", "none", stroke="#eef4f8", sw=1.6, opacity=.8),
          path("M0 108C50 106 110 112 160 124C190 132 220 140 240 150H0Z", k.lin([(0, "#cfc294"), (1, "#a59866")])),
          path("M150 112C210 106 260 114 300 120V150H190C180 134 160 122 130 116Z", k.lin([(0, "#5a90c0", .5), (1, "#4a7ca8", .9)])))
    k.add(circle(86.4, 101, 21, k.rad([(0, "#f7ab4a"), (.7, "#ee8c22"), (1, "#c9701a")], .4, .35, .7)))
    tri = "M51 29L92 99H11Z"
    inv = "M51 124L11 54H92Z"
    k.add(path(tri, "none", stroke=b, sw=5), path(inv, "none", stroke=b, sw=5), path("M51 125.6L36 99L52 76L67 99Z", gr), path("M93.6 99.6H62L52 78L78 73Z", gr), path("M51 123L51.6 84M88 98L56 80", "none", stroke="#1f6f30", sw=1))
    petal = blob("0,0! -7,-10 -8.4,-22 -5,-34 0,-45! 5,-34 8.4,-22 7,-10!", "#fbfbf8", stroke="#a9b6bc", sw=.8) + "".join(pen(p, "#c3ccd0", .7) for p in ("-1,-4 -3.6,-20 -1,-40", "1,-4 3.6,-20 1,-40", "0,-4 0,-42", "-2,-6 -6,-20 -4,-32", "2,-6 6,-20 4,-32"))
    k.add("".join(g(petal, 51, 75, 1, rotate=a) for a in (-144, 144, -84, 84, 0)))
    k.add("".join(line(51, 75, round(51 + 8.6 * math.cos(math.radians(a)), 1), round(75 + 8.6 * math.sin(math.radians(a)), 1), "#d9a02a", 1.6) for a in range(0, 360, 24)), "".join(circle(round(51 + 8.6 * math.cos(math.radians(a)), 1), round(75 + 8.6 * math.sin(math.radians(a)), 1), 1.3, "#f0c23a") for a in range(0, 360, 24)), circle(51, 75, 4.6, "#e8b834"))
    slots(k)
    decal(k, "#eceeee", "#3a4a8a")
    name(k, "#e9ebf0", w=103, x=149, size=21.6)
    number(k, "#0c0c10", x0=119, x1=285, y=46, h=70)
    k.over(lab(149.6, 143, "FLORIDA STANDS WITH ISRAEL", 9.4, "#f2f0ea", 161))


# ------------------------------------------------------------------ Stop Child Abuse
def hand_heart(b="#2a3f9c", p="#e0366c"):
    """A child's painted handprint with a heart in the palm; drawn at plate size."""
    out = blob("24,78! 32,75 42,72 54,66 62,62 72,60 77,64 76,72 74,78! 84,84 95,90! 96,98 92,108 86,117 78,124 66,125 60,122! 58,128 52,134! 44,130 36,120 29,106 25,92!", b)
    for pts in ("10,50 14,48 18,54 21,64 26,76 27,82! 20,84 16,72 12,60!", "28,28 33,25 37,29 38,42 41,58 41,66 36,67 32,60 30,44!", "44,19 50,16.6 54,20 54,34 57,48 57,56 53,60 48,56 46,40!", "63,20 69,17.6 73,21 73,34 74,48 74,57 69,60 64,55 64,38!", "96,62 101,55 106,56.6 107,63 104,71 98,77! 99,80 97,83.6! 94,82 93.6,75 94,68!"):
        out += blob(pts, b)
    return out + heart_at(56.6, 100, 39, 38, p)


@fl("Stop Child Abuse")
def stop_child_abuse(k):
    p, o = "#dd3c70", "#ef8f32"
    k.face = k.lin([(0, "#f39232"), (.45, "#f7b43a"), (1, "#f4dd52")], 0, .8, 1, .2)
    sx, sy = 243, 44
    k.add(circle(sx, sy, 40, "#f6d84a", .8), circle(sx, sy, 41, "none", stroke=o, sw=1.8))
    rays = ""
    for i, a in enumerate(range(0, 360, 18)):
        r = 60 if i % 2 else 55
        t0, t1, tm = (math.radians(a + v) for v in (-7, 7, 3 if i % 2 else -4))
        rays += f"M{sx + 43 * math.cos(t0):.1f} {sy + 43 * math.sin(t0):.1f}Q{sx + 52 * math.cos(t0):.1f} {sy + 52 * math.sin(t0):.1f} {sx + r * math.cos(tm):.1f} {sy + r * math.sin(tm):.1f}Q{sx + 50 * math.cos(t1):.1f} {sy + 50 * math.sin(t1):.1f} {sx + 43 * math.cos(t1):.1f} {sy + 43 * math.sin(t1):.1f}"
    k.add(path(rays, "none", stroke=o, sw=1.7, join="round"))
    k.add("".join(pen(q, o, w) for q, w in (("217,22 224,17 234,20", 1.8), ("250,26 258,22 268,26", 1.8), ("218,29 225,25 233,30 225,32 218,29", 1.4), ("250,35 258,31 267,36 258,38 250,35", 1.4), ("240,26 239,40 235,50 241,53 246,50", 1.7), ("226,62 236,60 243,62 250,60 259,64", 1.6), ("226,62 236,70 248,71 259,64", 1.6), ("234,78 243,80 251,78", 1.3))), circle(226, 28.6, 1.7, o), circle(258.6, 34.6, 1.7, o))
    k.add(hand_heart())
    slots(k, "#8a7a52", "#6f6242")
    decal(k, "#2a4a5c", "#8ab0a0")
    k.add(lab(146, 29, "Florida", 25, WHITE, 101, SANS, "900", stroke=WHITE, sw=4), lab(146, 29, "Florida", 25, p, 101, SANS, "900", stroke=p, sw=.6))
    number(k, "#17131a", x0=120, x1=282, y=46, h=70)
    k.over(lab(148, 141, "Stop Child Abuse", 16, WHITE, 140, SANS, "900", stroke=WHITE, sw=3.4), lab(148, 141, "Stop Child Abuse", 16, p, 140, SANS, "900", stroke=p, sw=.4))


# ------------------------------------------------------------------ Stop Heart Disease
@fl("Stop Heart Disease")
def stop_heart_disease(k):
    y, dk, red = "#f0de32", "#1d1a18", "#d0262e"
    k.face = k.lin([(0, "#cc2a30"), (.14, "#cf3a3e"), (.44, "#eed8dc"), (.52, "#eceef2"), (.6, "#d3e0ee"), (.84, "#2f62b0"), (1, "#1f4e9e")])
    d = "M158 63C163 49 177 50 175 68C173 84 168 95 164 103C150 97 131 90 131 76C132 64 150 60 158 75Z"
    def edge(sw, c, dash=None, **kw):
        t = path(d, "none", stroke=c, sw=sw, join="round", **kw)
        return t.replace("<path", f'<path stroke-dasharray="{dash}"') if dash else t
    k.add(edge(28, "#f6f4ea", "2.2 4.6"), edge(20, "#f4f2ea", opacity=.9), edge(15.6, y), edge(21, y, "2 5"), edge(9.6, "#f3f1ea"), path(d, dk, stroke=dk, sw=5, join="round"),
          path("M159 72C162 58 171 57 170 69C169 81 165 90 161.6 96.6C151 91 139 86 139.4 77.6C140.4 69 154 68 159 82Z", red, stroke="#8a1216", sw=.8))
    k.add(f'<rect x="7" y="7" width="286" height="136" rx="9" fill="none" stroke="{y}" stroke-width="5"/>')
    border(k, "#ccd6d4", 4.6, 11, 9)
    slots(k, "#7d6a6a", "#665656")
    decal(k, "#e6d4d2", "#cf5a56")
    k.add("".join(lab(x, 31, c, 22, "#201c14", w, HEAVY, "400", stroke="#201c14", sw=2.8) + lab(x, 31, c, 22, y, w, HEAVY, "400") for c, x, w in zip("FLORIDA", (84.4, 104, 126, 149.6, 172, 194, 218), (8.6, 8.6, 10.6, 10.6, 4.6, 10.6, 12))))
    pair(k, "#18161a", 21, 114, 191, 286, 46, 68)
    k.over(lab(151.4, 133.6, "Stop Heart Disease", 14.6, "#2a3a4a", 111, HEAVY, "400", stroke="#2a3a4a", sw=1.6), lab(151.4, 133.6, "Stop Heart Disease", 14.6, y, 111, HEAVY, "400"))


# ------------------------------------------------------------------ Support Autism Programs
def jigsaw(tabs):
    """Path data for a 36-unit jigsaw piece round 0, 0; tabs = top, right, bottom, left, 1 out and -1 in."""
    d = "M-18 -18"
    for (ux, uy), t in zip(((1, 0), (0, 1), (-1, 0), (0, -1)), tabs):
        nx, ny = uy * t, -ux * t
        def p(a, b):
            return f"{ux * a + nx * b:.1f} {uy * a + ny * b:.1f}"
        d += f"l{p(12.6, 0)}c{p(3.4, 0)} {p(.4, 4)} {p(-1.4, 6)}c{p(-2.6, 5.6)} {p(1.6, 8)} {p(6.8, 8)}c{p(5.2, 0)} {p(9.4, -2.4)} {p(6.8, -8)}c{p(-1.8, -2)} {p(-4.8, -6)} {p(-1.4, -6)}L" + {(1, 0): "18 -18", (0, 1): "18 18", (-1, 0): "-18 18", (0, -1): "-18 -18"}[(ux, uy)]
    return d + "Z"


@fl("Support Autism Programs")
def autism(k):
    navy, y = "#2a3f94", "#f2e43c"
    k.face = "#dfe8ec"
    k.add(rect(0, 0, 300, 31.4, navy), rect(0, 121, 300, 29, navy))

    def piece(cx, cy, tabs, c, lt, dk):
        d = jigsaw(tabs)
        m = "matrix(.78 -.24 .52 .56 {} {})"
        fill = k.lin([(0, lt), (.6, c), (1, c)], 0, 0, 1, 1)
        return "".join(f'<g transform="{m.format(cx, round(cy + 6.6 - i * 1.1, 1))}">{path(d, dk)}</g>' for i in range(6)) + f'<g transform="{m.format(cx, cy)}">{path(d, fill, stroke=lt, sw=.8)}</g>'
    k.add(ellipse(58, 104, 40, 10, "#b4bfc4", .55))
    k.add(piece(56, 51, (1, 1, -1, 1), "#2f6f9c", "#5a9ac4", "#1c4460"), piece(82, 70, (1, 1, 1, -1), "#7ab03c", "#a8d062", "#4a7420"), piece(31, 71, (-1, 1, 1, 1), "#bf3a30", "#e06a58", "#7a1e18"), piece(58, 92, (-1, -1, 1, 1), "#eeb52c", "#f8d45e", "#a8741a"))
    slots(k, "#3f4c70", "#34406a", tops=(62, 243), bottoms=(62, 242))
    decal(k, "#dfe6ec", "#4a5a94", x=254)
    k.add(lab(153, 25, "FLORIDA", 25, "#14183a", 118, NARROW, "700", stroke="#14183a", sw=2.4), lab(153, 25, "FLORIDA", 25, y, 118, NARROW, "700"))
    number(k, "#17161a", x0=120, x1=287, y=44, h=72)
    for b, x, w, s in (("Support", 98, 40, 14), ("AUTISM", 149, 53, 19), ("Programs", 202.6, 48, 14)):
        k.over(lab(x, 143, b, s, "#14183a", w, NARROW, "700", stroke="#14183a", sw=2), lab(x, 143, b, s, y, w, NARROW, "700"))


# ------------------------------------------------------------------ Support Education
def reader(c="#1c1a22"):
    """Someone sitting against a tree with a book on their knees, in silhouette; 30 wide, 26 tall."""
    return circle(20, 4, 3.7, c) + blob("16.6,4! 18,-.4 22.6,-.6 24.6,2.6 24,6! 21,7!", c) + blob("19,7.4! 24,8 27,13 27.6,20 27,26! 16,26! 8,25.6 1,25! .6,23.4! 6,22.6 9,21! 12,15 14,13.4! 17,17 17.4,21! 19,17 18,12!", c) + poly(((7.6, 5.6), (9.6, 4.4), (14.4, 12.6), (12.4, 13.8)), c) + blob("13,11 17,10 20,9 21,11.4 17,13 13.4,13.4", c)


@fl("Support Education")
def support_education(k):
    o, r = "#ec8a2c", "#8f2c22"
    k.face = k.lin([(0, "#3fb8b4"), (.35, "#5fbcae"), (.62, "#d8a45c"), (.8, "#ee8a30"), (1, "#e8902f")])
    k.add(puffs(((14, 40, 2.4), (48, 44, 2.6), (84, 42, 2.4), (112, 54, 2.2), (136, 64, 2), (158, 72, 1.7), (182, 80, 1.4)), "#f3f0e4"), path("M0 46C50 40 100 50 130 66C160 76 190 84 214 88L120 100H0Z", "#f3f0e4"),
          path("M0 84C20 74 40 82 60 78C90 74 120 82 150 88C180 92 210 90 240 98C260 102 284 100 300 104V126H0Z", o), path("M0 96C30 88 60 96 100 94C150 96 200 102 300 110V126H0Z", "#e27a26"))
    k.add(circle(85, 114, 20, k.rad([(0, "#fbf07a"), (1, "#f4d428")], r=.5)))
    bush = "#e9811f"
    k.add(trunk(20, 124, 16, 52, 3, 2.2, bush, 3), g(crown(24, bush, "#f0a040", (-150, -110, -70, -30, 5, 30, 180, 150), 10, 2.4, .36), 16, 50), trunk(66, 124, 67, 70, 3, 2.2, bush, -2), g(crown(20, bush, "#f0a040", (-150, -110, -70, -30, 5, 30, 180, 150), 10, 2.4, .36), 67, 66), "".join(ellipse(x, y, 12, 7, bush) for x, y in ((4, 116), (24, 118), (52, 118))))
    k.add(path("M0 124C60 120 160 120 240 123C262 124 282 124 300 124V150H0Z", k.lin([(0, "#dd9a50"), (1, "#c98440")])), path("M232 124H300V146C286 136 262 138 250 131C246 128 238 126 232 124Z", "#2a7ab8"), path("M232 124C240 128 246 127 252 131C264 138 286 136 300 146", "none", stroke="#eef2ee", sw=2),
          path("M10 146C24 136 36 130 46 126M20 150C36 140 50 132 60 126", "none", stroke="#a8683a", sw=3, opacity=.8))
    k.add(trunk(46, 127, 64, 14, 6, 3.6, r, 2), g(crown(48, r, "#a83a2a", (-160, -120, -60, -20, 10, 34, 180, 160, 140), 13, 2.4, .32), 65, 9))
    k.add(g(reader(), 14, 101, 1), g(g(reader(), s=-1, sy=1), 72, 106, .78))
    border(k, "#e9e7e2", 3.4)
    slots(k)
    decal(k, "#24221f", "#a8a49a")
    k.add(lab(151, 32, "FLORIDA", 24, "#eef2f0", 118, "'Gill Sans','Trebuchet MS','Helvetica Neue',sans-serif", "700", rotate=2.4))
    number(k, "#0c0a0c", x0=119, x1=281, y=46, h=70)
    k.over(lab(152, 142, "SUPPORT EDUCATION", 16, r, 157, NARROW, "700"))


# ------------------------------------------------------------------ Support Homeownership For All
@fl("Support Homeownership For All")
def homeownership(k):
    b = "#1f4fa8"
    k.face = k.lin([(0, "#d9694a"), (.28, "#dd7f46"), (.6, "#e59a4a"), (1, "#e59a4a")])
    k.add(rect(0, 92, 300, 44, k.lin([(0, "#8a8f88"), (1, "#5a7a80")])), glints(2, 298, 95, 128, "#c9a27a", 40, 4, .9, .5, 18),
          path("M180 92C200 84 260 84 300 88V94H180Z", "#8f6a5c", .6))
    k.add("".join(ellipse(x, y, rx, ry, "#d8604a", .75) for x, y, rx, ry in ((106, 86, 9, 8), (116, 82, 8, 7), (96, 89, 8, 5), (124, 88, 8, 5))), path("M103.4 90L104.6 44H107.4L108.6 90Z", "#ecc0a0"), rect(104, 40, 4, 5, "#c86a50"), poly(((103.4, 40), (106, 34), (108.6, 40)), "#c86a50"), line(106, 30, 106, 36, "#c86a50", .8),
          path("M18 131L62 98L108 93H132L180 131Z", "#e2b59a"), "".join(line(64 - i * 9, 97.6 + i * 6.4, 134 + i * 9, 95 + i * 7, "#c78f76", .8) for i in range(6)), path("M6 131C16 124 30 118 44 114L70 131Z", "#b9705a"))
    k.add("".join(path(f"M{x} 96V{96 - h}C{x + 3} {96 - h * .6:.0f} {x + 4.4} {96 - h * .3:.0f} {x + 5} 96Z", "#f3e8dc") for x, h in ((23, 13), (9, 11))))
    gr = "#6f7a3a"
    k.add(trunk(17, 104, 13, 34, 4, 2.6, "#a8463a", 3), g(crown(24, gr, "#94a04c", (-160, -125, -90, -55, -20, 12, 180, 158), 10, 1.7, .32), 13, 32), trunk(18, 104, 23, 70, 2.6, 1.8, "#a8463a", 1), g(crown(13, gr, "#94a04c", (-150, -100, -50, 0, 180), 8, 1.4, .34), 23, 68), trunk(291, 104, 289, 72, 3, 2, "#8a4636", 1), g(crown(14, gr, "#94a04c", (-150, -110, -60, -10, 180), 8, 1.4, .34), 289, 70))
    k.add(rect(0, 131, 300, 19, "#1f4ea6"))
    post = k.lin([(0, "#f3f3f1"), (.6, "#d3d5d6"), (1, "#a4a8ac")], 0, 0, 1, 0)
    k.add(rect(24, 50.6, 76, 5.4, "#e6e7e6", 1.6, stroke="#9fa4a8", sw=.6), rect(31, 48, 7, 88, post, 1.6, stroke="#9fa4a8", sw=.6), circle(34.6, 47, 3, "#eceded", stroke="#9fa4a8", sw=.6), rect(29.6, 134, 9.8, 16, post, stroke="#9fa4a8", sw=.6),
          rect(42.6, 42, 55, 8, b), lab(70, 48, "FLORIDA REALTORS", 5, "#e6ecf4", 48, OLDSERIF, "700"), line(47, 56, 47, 62, "#7a7f84", .9), line(92, 56, 92, 62, "#7a7f84", .9),
          rect(43, 61, 54, 57, "#f4f4f1", 1, stroke="#a9adb0", sw=.7), g(realtor("#1f4fa8", "#f4f4f1"), 70, 89.4, .93))
    slots(k)
    decal(k, "#2a1f1e", "#c4aaa0")
    name(k, "#1f4aa0", w=117, x=149, size=24)
    number(k, "#0c0a0a", x0=119, x1=282, y=46, h=71)
    k.over(lab(149, 143, "SUPPORT HOMEOWNERSHIP FOR ALL", 8.6, "#eef0f0", 154))


# ------------------------------------------------------------------ United We Stand
@fl("United We Stand")
def united_we_stand(k):
    b, red, paper = "#1f4f98", "#c22c36", "#a9d8e4"
    k.face = "#e3ebe9"
    k.add(rect(7, 9, 286, 132, paper, 8), path("M7 34V17A8 8 0 0 1 15 9H285A8 8 0 0 1 293 17V34Z", "#1f56a8"), rect(7, 134, 286, 2.2, red), rect(7, 137.2, 286, 3, red), rect(92, 133.4, 108, 7.6, red))
    k.add("".join(star(x, 25.6, 4.6, "#eef2f4") for x in (78, 93, 204, 219)), lab(149, 31.4, "FLORIDA", 20, "#eef2f4", 87, NARROW, "700"))
    k.add(line(122, 36, 139, 132, "#7a5a24", 2.6), line(121.6, 36, 138.6, 132, "#d3a84a", 1.4), circle(121.6, 36, 1.8, "#d3a84a"))
    us = wave(0, 0, 42, 28, .13, .3, 1.1, "#cc2c38", "#f4f2f0", "#28407f")
    k.add(g(us, 127, 39.6, 1, rotate=15))
    # Florida's flag: a red saltire with the seal at the crossing
    fly = "M0 0C10 -3 20 4 33 0C35 10 32 20 35 30C22 35 12 27 1 31C3 20 -1 10 0 0Z"
    cid = k.id("fly")
    k.defs.append(f'<clipPath id="{cid}"><path d="{fly}"/></clipPath>')
    k.add(g(path(fly, "#f5f3f0", stroke="#c9cdd0", sw=.6) + f'<g clip-path="url(#{cid})">' + line(-2, -2, 37, 33, "#cc2c38", 4.6) + line(36, -2, -2, 33, "#cc2c38", 4.6) + "</g>" + circle(17.4, 15.4, 7.6, "#d9b84a") + circle(17.4, 15.4, 6.8, "#4a9a6a") + circle(17.4, 15.4, 5.4, "#a9d4e4") + path("M12.4 17C15 15.4 19 16 22.6 17.6C21 20.4 14 20.6 12.4 17Z", "#3f7a44") + circle(19, 13.4, 1.7, "#f0c23a") + path("M14.6 17V12.6M12.8 13C14 11.6 15.4 11.6 16.6 13", "none", stroke="#2a5a34", sw=.8), 135, 74, 1, rotate=9))
    slots(k, "#6f7f80", "#5a686a", tops=(63, 236), bottoms=(61, 236))
    decal(k, "#dfe8ec", "#3a5a94", x=248, y=17, w=32, h=9.6)
    pair(k, b, 24, 113, 188, 285, 48, 66)
    small = "".join(lab(x, 131.4, t, s, red, w, OLDSERIF, "500") for t, x, w, s in (("U", 74, 12, 18), ("NITED", 105, 46, 13.6), ("W", 147, 17, 18), ("E", 160.6, 7.6, 13.6), ("S", 176, 9.6, 18), ("TAND", 205, 44, 13.6)))
    k.over(small, lab(146, 139.6, "SEPTEMBER 11, 2001", 6.4, "#f2ece8", 96, OLDSERIF, "700"))


# ------------------------------------------------------------------ Visit Our Lights
def brick_light(k):
    """A tall red brick lighthouse with a black lantern among palms; drawn at plate size."""
    dk = "#23211f"
    brick = k.lin([(0, "#8a2f20"), (.35, "#c4482c"), (.7, "#e0643a"), (1, "#b8442a")], 0, 0, 1, 0)
    out = path("M40.6 42H53.4L58.6 134H36Z", brick) + "".join(line(40.6 - i * .33, 46 + i * 6, 53.4 + i * .36, 46 + i * 6, "#8a2f20", .4, .55) for i in range(15))
    out += rect(43.4, 72, 3.4, 8, dk) + rect(50, 52, 2, 5, dk) + rect(46, 104, 3, 7, dk)
    out += path("M35.6 41L38.6 36H55.4L58.4 41L55 43H39Z", dk) + "".join(line(x, 31.6, x, 36.4, dk, .6) for x in range(36, 60, 3)) + line(35.4, 31.6, 58.6, 31.6, dk, .9) + rect(40.4, 21, 13.2, 15, "#c3d4d2", stroke=dk, sw=1) + path("M44.8 21V36M49.2 21V36M40.4 28H53.6", "none", stroke=dk, sw=.8) + path("M44 34L50 24L52 34Z", "#f2e6b4", .8) + path("M38.6 21C40 16.6 44 15 47 14C50 15 54 16.6 55.4 21Z", dk) + circle(47, 13, 1.4, dk) + line(47, 8, 47, 13, dk, .9)
    out += blob("0,134! 10,126 24,128 40,130 60,126 76,128 90,136 96,150! 0,150!", "#35421e") + "".join(path(f"M{x} 140V{y}", "none", stroke="#5a4a34", sw=2) + g(cabbage(r, "#2b3a1c", "#7f9a46", i + 2), x, y) for i, (x, y, r) in enumerate(((13, 116, 15), (31, 106, 15), (24, 124, 13), (55, 116, 14), (68, 112, 14), (76, 124, 12), (44, 126, 12), (4, 128, 12))))
    return out + "".join(path(f"M{x} 150q{(i % 3 - 1) * 2} -8 {(i % 5 - 2) * 2.4:.1f} -13", "none", stroke="#6a8a3a" if i % 2 else "#4a5f28", sw=1) for i, x in enumerate(range(2, 92, 4)))


@fl("Visit Our Lights")
def visit_our_lights(k):
    k.face = k.lin([(0, "#8fc0dc"), (.3, "#c4c8dc"), (.55, "#f2b088"), (.8, "#f6bd78"), (1, "#f0c890")])
    rnd = random.Random(12)
    cols = ("#f09a78", "#7ab4dc", "#f7c48a", "#a9a4d0", "#e88a8c", "#f6d49a", "#6fa8d4", "#f4a86a")
    for i in range(46):
        x, y, w = rnd.uniform(-40, 260), rnd.uniform(4, 116), rnd.uniform(60, 150)
        c = cols[rnd.randrange(8)] if y < 70 else cols[rnd.choice((0, 2, 5, 7, 4))]
        k.add(path(f"M{x:.0f} {y:.0f}C{x + w * .3:.0f} {y - 9:.0f} {x + w * .7:.0f} {y - 1:.0f} {x + w:.0f} {y - 12:.0f}C{x + w * .72:.0f} {y + 5:.0f} {x + w * .3:.0f} {y - 2:.0f} {x:.0f} {y:.0f}Z", c, .62))
    k.add(rect(0, 122, 300, 16, k.lin([(0, "#3a8ab8"), (.5, "#4fb4c4"), (1, "#a4dcd4")])), glints(80, 298, 124, 136, WHITE, 30, 6, 1, .7, 22), path("M60 140C120 132 200 138 300 134V150H60Z", "#efc88c"), path("M60 140C120 132 200 138 300 134", "none", stroke="#f7efe0", sw=1.4))
    k.add(brick_light(k), pen("16,76 20,72 23,75 27,71", WHITE, 1.4), pen("24,84 27,81 29,83 32,80", WHITE, 1.1))
    border(k, "#e6eae8", 4.4)
    slots(k)
    decal(k, "#26241f", "#b4ac9c")
    letters = (("F", 101, 32.4, -6), ("L", 117, 30.6, -4), ("O", 135, 29.4, -2), ("R", 154, 29.4, 1), ("I", 167, 30, 3), ("D", 180.6, 31, 5), ("A", 199, 33, 8))
    for dx, c in ((1.2, "#3a1518"), (0, "#d0282e")):
        k.add("".join(lab(x + dx, y + dx, t, 25, c, {"F": 13, "L": 13, "O": 18, "R": 16, "I": 5.4, "D": 16, "A": 18}[t], SANS, "900", rotate=r) for t, x, y, r in letters))
    number(k, "#0c0b0b", x0=119, x1=282, y=46, h=69)
    k.over(lab(152, 138, "VisitOurLights.org", 12.6, "#17131a", 124, "Verdana,'Trebuchet MS',sans-serif", "800"))


# ------------------------------------------------------------------ Moffitt Cancer Center
@fl("Moffitt Cancer Center")
def moffitt(k):
    b, lt = "#2a4f9c", "#3f86c0"
    k.face = "#dce6ec"
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#e4ecf0", .8), (1, "#cddbe6", .8)])))
    ring_ = circle(57.6, 73, 30, "none", stroke=b, sw=8.4)
    m = path("M41 91V56H49.4L57.6 71.4L65.8 56H74.2V91H66V72.4L59.6 84H55.6L49.2 72.4V91Z", b, stroke="#dce6ec", sw=1.6)
    k.add(ring_, m, arc_text("SUPPORT CANCER RESEARCH", 41, 180, 8.4, "#3a6fb0", span=186, family=SANS, weight="600", inside=True, cx=57.6, cy=72))
    slots(k, "#6f7578", "#5a6064")
    decal(k, "#2a55a4", "#7a9ad4")
    name(k, lt, w=116, x=149, size=24)
    number(k, "#17161a", x0=119, x1=285, y=46, h=70)
    k.over(lab(149.6, 140, "MOFFITT CANCER CENTER", 14.6, "#2a5a9e", 243))


# ------------------------------------------------------------------ Margaritaville
def seaplane():
    """A twin-engined flying boat on the water, nose to the viewer's right; about 70 wide."""
    dk, w, sh = "#3a2a2a", "#f6f2ea", "#c9c2ba"
    out = path("M16 13L20.6 -1L25.6 -1.6L29 12Z", w, stroke=dk, sw=.6) + path("M18.4 6L20.6 -1L25.6 -1.6L27.4 5.4Z", "#c8502c") + path("M9 6.4L29 4.8V6.8L9 8Z", w, stroke=dk, sw=.5)
    for x, y in ((6, 13), (68, 14.6)):
        out += line(x, y, x, y + 6, dk, .7) + ellipse(x, y + 7, 4, 1.6, w) + ellipse(x, y + 7.8, 3.4, .9, "#c8502c")
    out += blob("18,14! 26,10.4 38,10.4 50,12.6 57,16.6 58.6,20! 56,24.6 46,27 32,26.4 21,22!", w, stroke=dk, sw=.7) + blob("20,19.6 34,21.6 48,21.6 58.4,19.4! 56,24.6 46,27 32,26.4 22,22.6!", "#c8502c") + pen("20,18.6 34,20.4 48,20.4 58,18.4", "#2a4a70", 1)
    out += path("M46 12.2L52.4 13.4L55 16.4L46.6 16Z", "#2a3a50") + "".join(circle(x, 15.6, 1, "#2a3a50") for x in (30, 35, 40))
    out += path("M-1 12.4L34 7.4L45 7.4L78 12.6V14.4L45 10.8H34L-1 14Z", w, stroke=dk, sw=.6) + path("M-1 14L34 10.8H45L78 14.4L45 12.4H34Z", sh)
    for x, y in ((25, 9.4), (55, 10)):
        out += ellipse(x, y, 4, 3.4, sh) + ellipse(x + 1, y, 3, 3, "#4a4a50") + ellipse(x + 2.6, y, 1.2, 7, "#5a4a48", .45) + line(x + 2.6, y - 7, x + 2.6, y + 7, dk, .6)
    return out + path("M16 28C28 31 46 31 62 26.6M22 31C34 33 46 33 58 30.6", "none", stroke=WHITE, sw=1.1, opacity=.85)


def macaw():
    """A scarlet macaw standing in profile, looking right; 20 wide, 40 tall."""
    out = blob("9,24! 6,30 3,38 1.6,42! 5,41 9,35 12,27!", "#2a56a8") + blob("8,24! 4.6,32 3.4,40! 7,36 11,28!", "#c02a30")
    out += blob("11,0 15.4,1 17,5 15.6,9 16.6,15 14,22 10,27 6,26 5.4,20 6.6,12 7.6,5!", "#d8303a", stroke="#6a1418", sw=.5) + blob("7,11 10.4,11 11.6,17 9.6,23 6,29! 4.4,24 5,16!", "#e8b83a") + blob("6.4,17 10.6,17 10,22 6,30 4,33! 4,26 5,20!", "#2f6ac0")
    return out + blob("13,2.6 16.4,3 16.6,7 13.6,7", "#f6efe6") + blob("16,3! 19,4 19.4,8 17.6,10! 17,7.4 15.6,7!", "#2a2326") + circle(14.4, 4.4, .9, "#1a1416") + pen("11,26 11.6,29", "#5a4a44", 1)


@fl("Margaritaville")
def margaritaville(k):
    k.face = k.lin([(0, "#e8762a"), (.3, "#ee8a30"), (.48, "#ee7a34"), (1, "#ee7a34")])
    k.add("".join(path(f"M74 60L{74 + 300 * math.cos(math.radians(a - 4)):.0f} {60 + 300 * math.sin(math.radians(a - 4)):.0f}L{74 + 300 * math.cos(math.radians(a + 4)):.0f} {60 + 300 * math.sin(math.radians(a + 4)):.0f}Z", "#f6b04a", .4) for a in range(182, 360, 17)),
          rect(130, 0, 170, 70, k.lin([(0, "#d8502c", 0), (1, "#cf4a30", .8)], 0, 0, 1, 0)), circle(74, 60, 29, k.rad([(0, "#fbe26a"), (.8, "#f8c23c"), (1, "#f4a834")], r=.5)), puffs(((20, 40, 1.4), (6, 50, 1.2)), "#c8b04a", .5),
          rect(0, 69, 300, 60, k.lin([(0, "#1f86b8"), (.35, "#2aa4c4"), (.7, "#56c4cc"), (1, "#a4dcd0")])), glints(2, 298, 72, 112, "#bfeaea", 80, 3, 1, .6, 20), glints(48, 104, 71, 88, "#f8d88a", 24, 7, 1, .8, 10),
          path("M0 98C50 102 110 116 170 118C220 120 260 116 300 116V150H0Z", k.lin([(0, "#f0d9a4"), (1, "#e2b878")])), path("M0 97C50 101 110 115 170 117C220 119 260 115 300 115", "none", stroke="#f4faf4", sw=2.2), glints(30, 290, 122, 146, "#c99a5c", 24, 9, .8, .5, 12))
    k.add(g(seaplane(), 36, 52, .92))
    bark, ring_ = "#8a7a72", "#5a4a48"
    k.add(trunk(16, 152, 22, 22, 16, 9, bark, 9, ring_, 22), trunk(23.6, 40, 22, -4, 9.6, 8, bark, 0, ring_, 5), trunk(288, 152, 300, 40, 13, 9, bark, -5, ring_, 18))
    dkg, ltg = "#3f7a34", "#8ab84a"
    k.add(g(crown(50, dkg, ltg, (-175, -140, -40, -8, 12, 30, 48, 176, 150, 128), 15, 1.6, .3), 22, 2))
    k.add("".join(g(g(frond(n, dkg, ltg, droop=d, n=16, w=1.6, leaf=.3), s=-1, sy=1), x, y, rotate=a) for x, y, n, d, a in ((302, 6, 86, .3, -6), (304, 20, 62, .8, -28), (304, 34, 60, .9, -52), (304, 30, 48, .7, -70), (290, -6, 56, .5, -20))))
    k.add(g(blob("0,0 10,-3 20,-1 24,4 18,8 8,8 0,5", "#3a2a30") + blob("3,1 11,-1 18,1 19,4 12,6 4,4.6", "#6a4a4a") + pen("8,1 12,4 18,1", "#d8c4a4", .9), 252, 133, .8, rotate=-12), g(blob("0,0 10,-3 20,-1 24,4 18,8 8,8 0,5", "none", stroke="#3a2a30", sw=1.6) + pen("8,1 12,4 18,1", "#3a2a30", 1), 244, 140, .8))
    k.add(g(macaw(), 61.6, 106, .98))
    slots(k)
    decal(k, "#e8e2d2", "#a4a08e")
    navy = "#2f3f84"
    k.add(lab(148, 31, "FLORIDA", 26, navy, 118, stroke=navy, sw=3), lab(148, 31, "FLORIDA", 26, "#d9e0ea", 118))
    number(k, WHITE, x0=117, x1=283, y=44, h=71)
    low = "".join(lab(x, y, c, 18, "{}", w, SANS, "700", rotate=r) for c, x, y, w, r in zip("MARGARITAVILLE", (79.6, 95, 109, 123.4, 137.6, 151, 161, 169, 180.6, 193, 201.6, 208.4, 217.8, 227.4),
                                                                                         (137, 135.6, 134.8, 134.2, 133.8, 133.8, 133.8, 134, 134.4, 135, 135.4, 135.8, 136.4, 137), (14, 13.6, 12.6, 13.6, 13.6, 12.6, 4.4, 11.6, 13.6, 13, 4.4, 9, 9, 10), (-6, -5, -4, -2, -1, 0, 0, 1, 2, 3, 3, 4, 5, 6)))
    k.over(g(low.replace("{}", WHITE).replace("<text ", f'<text stroke="{WHITE}" stroke-width="3.4" stroke-linejoin="round" ')), low.replace("{}", navy))


# ------------------------------------------------------------------ America 250
@fl("America 250")
def america_250(k):
    n, r = "#1f2f74", "#cf2a34"
    k.face = "#dcdfe6"
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#e6e8ee"), (1, "#d2d6e0")])))
    arch = "M122.6 66C122.6 28 176.4 28 176.4 66V111.4H122.6Z"
    cid = k.id("arch")
    k.defs.append(f'<clipPath id="{cid}"><path d="{arch}"/></clipPath>')
    k.add(path(arch, "#f4f4f4", stroke="#1f2a5c", sw=1.8), f'<g clip-path="url(#{cid})">' + rect(120, 30, 60, 23, n) + "".join(rect(122 + i * 11, 51.4, 5.6, 12, r) for i in range(5)) + rect(120, 97.6, 60, 16, n) + "</g>",
          "".join(star(x, y, s, "#f4f4f4") for x, y, s in ((149.5, 45, 3.4), (139, 46.4, 2.8), (160, 46.4, 2.8))), path("M125.6 63V60C125.6 34 173.4 34 173.4 60V63", "none", stroke="#f4f4f4", sw=1))
    k.add(path("M118 60H127V69H118L120.6 64.4ZM181 60H172V69H181L178.4 64.4Z", r, stroke="#f0eef0", sw=.5), rect(124.6, 59, 50, 9.4, n, 1, stroke="#f0eef0", sw=.8), lab(149.5, 66.2, "AMERICA", 6.6, "#f4f4f4", 34, WIDE, "900"), circle(128.4, 63.8, .9, "#f4f4f4"), circle(170.6, 63.8, .9, "#f4f4f4"),
          lab(149.6, 93, "250", 28, r, 49, "'Bodoni 72','Playfair Display',Georgia,serif", "800", stroke=r, sw=.7), lab(149.5, 107.4, "FLORIDA", 9.4, "#f4f4f4", 42, WIDE, "900"))
    slots(k, "#eef0f4", "#c6cad4")
    decal(k, "#1f2a60", "#8a94c0")
    dk = "#1c2352"
    name(k, dk, w=120, x=148, size=25)
    pair(k, "#212a6c", 13, 108, 187, 287, 42, 72, 8.8)
    k.over(lab(151, 140.6, "IN GOD WE TRUST", 17, dk, 164))


# ------------------------------------------------------------------ Universal Orlando Resort
def bronze_globe(k):
    """A plain globe turned to the Americas, bronze land on a dark blue sea; 76 across round 0, 0."""
    cid = k.id("globe")
    k.defs.append(f'<clipPath id="{cid}"><circle cx="0" cy="0" r="38"/></clipPath>')
    land = k.lin([(0, "#d29a72"), (.5, "#a86a4a"), (1, "#6a3c2c")])
    out = circle(0, 0, 38, k.rad([(0, "#4a6ea8"), (.55, "#2a4a84"), (.85, "#1a2f5c"), (1, "#0f1d3c")], .36, .3, .8))
    grid = "".join(path(f"M0 -38C{x} -20 {x} 20 0 38", "none", stroke="#6a8cc0", sw=.4, opacity=.5) for x in (-46, -24, 0, 24, 46)) + "".join(path(f"M-40 {y}C-14 {y + 7} 14 {y + 7} 40 {y}", "none", stroke="#6a8cc0", sw=.4, opacity=.5) for y in (-22, -8, 8, 22))
    north = blob("-32,-20 -24,-30 -12,-36 0,-38 12,-36! 16,-31 10,-29 14,-24 20,-22! 14,-18 9,-14 6,-10! 7,-6 5,-4 3,-9! -2,-9 -4,-5 0,-1 3,0! 6,3 8,5! 4,5 -1,2 -6,0 -10,-6 -14,-14 -22,-18!", land, stroke="#4a281c", sw=.5)
    south = blob("8,5! 15,3 21,8 27,13 26,20 20,25 17,32 12,38 9,34 9,24 5,15!", land, stroke="#4a281c", sw=.5) + blob("30,-24 36,-20 40,-8 40,10 34,4 30,-4 34,-12!", land, stroke="#4a281c", sw=.5)
    shade = circle(0, 0, 38, k.rad([(0, WHITE, .18), (.45, WHITE, 0), (.75, "#060c1c", .25), (1, "#060c1c", .7)], .34, .28, .85))
    return f'<g clip-path="url(#{cid})">' + out + grid + north + south + shade + "</g>"


@fl("Universal Orlando Resort")
def universal(k):
    gold = "#c08a4c"
    k.face = k.lin([(0, "#1a4a9c"), (.4, "#1d3f94"), (.7, "#16206c"), (1, "#0f1248")], 0, .4, 1, .2)
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#0a1040", .55), (.4, "#0a1040", 0), (1, "#0a1040", .3)])), ellipse(88, 84, 74, 70, k.rad([(0, "#3ac4cc", .95), (.55, "#2596b4", .7), (1, "#1a5a9c", 0)], r=.5)), ellipse(130, 40, 60, 34, k.rad([(0, "#2f9cb8", .5), (1, "#2f9cb8", 0)], r=.5)))
    rnd = random.Random(21)
    k.add("".join(circle(round(rnd.uniform(4, 296), 1), round(rnd.uniform(6, 144), 1), round(rnd.uniform(.3, .9), 2), "#dfe8f6", round(rnd.uniform(.4, .9), 2)) for _ in range(70)))
    mist = k.rad([(0, "#dfe6ea", .85), (1, "#dfe6ea", 0)], r=.5)
    k.add(ellipse(52, 138, 60, 16, mist), g(bronze_globe(k), 53, 83.5), ellipse(52, 126, 44, 9, k.rad([(0, "#c9dce4", .5), (1, "#c9dce4", 0)], r=.5)))
    word = "".join(lab(x, y, c, s, "{}", w, "Optima,'Gill Sans','Helvetica Neue',sans-serif", "800", rotate=-13) for c, x, y, s, w in zip("UNIVERSAL", (9.6, 21.4, 30.6, 39.6, 51, 62, 73.4, 85, 97), (100, 97.6, 95.4, 93.4, 90.6, 88, 85, 82, 79), (18, 18.6, 19, 19.6, 20, 19.6, 19, 18.6, 18), (10.6, 11, 4, 11.6, 9.6, 10.6, 9.6, 11.6, 8.6)))
    k.add(g(word.replace("{}", "#6a3420").replace("<text ", '<text stroke="#6a3420" stroke-width="2.6" stroke-linejoin="round" '), 1, 1.4), word.replace("{}", "#e6e8ec"))
    slots(k)
    decal(k, "#e4e8ee", "#3a4a80")
    name(k, gold, w=118, x=149, size=25)
    number(k, WHITE, x0=119, x1=287, y=44, h=72)
    k.over(lab(151, 142.4, "UNIVERSAL ORLANDO RESORT", 9.6, "#d9e0ec", 155))


# ================================================================== the Divine Nine
def head(k, c, body="FLORIDA", w=120, x=148, size=25, y=28.4, family=SANS, weight="700", gap=None):
    """FLORIDA, letter-spaced across `w` when gap is set."""
    if gap:
        wid = {"I": .36, "L": .82}
        ws = [gap * wid.get(c_, 1) for c_ in body]
        room = (w - sum(ws)) / (len(body) - 1)
        at = x - w / 2
        for ch, q in zip(body, ws):
            k.add(lab(round(at + q / 2, 1), y, ch, size, c, round(q, 1), family, weight))
            at += q + room
    else:
        name(k, c, body, y, w, size, x, family=family, weight=weight)


# ------------------------------------------------------------------ Delta Sigma Theta
@fl("Delta Sigma Theta")
def delta_sigma_theta(k):
    c, w = "#7c1418", "#dcc9a4"
    k.face = c
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#8a171b"), (1, "#701014")])), path("M0 0H300V18C230 32 80 34 0 18Z", w), rect(0, 116.6, 300, 28, w), path("M0 142C80 132 220 132 300 142V150H0Z", c),
          ellipse(150, 58, 44, 42, k.rad([(0, "#f0dcc8", .85), (.5, "#d8a898", .4), (1, "#a03a3a", 0)], r=.5)),
          path("M150 34L186.6 117H113.4Z", w), path("M150 34L163.6 65H136.4Z", c))
    k.add(g(greek.delta_crest(c, "#ecdcbc"), 150, 85.6, .8), lab(127.4, 49.6, "ΔΣΘ", 7.6, w, 16, OLDSERIF, "700"), lab(172, 49.6, "1913", 7.6, w, 15, OLDSERIF, "700"))
    slots(k)
    decal(k)
    head(k, c, w=125, x=149, y=26, size=20, family=SLAB, weight="800", gap=15)
    pair(k, INK, 14, 113, 187, 287, 42, 73, 8.8)
    k.over(lab(149.4, 130.6, "DELTA SIGMA THETA SORORITY, INC.", 11.4, c, 236, SLAB, "800"), lab(152.6, 144.4, "DIVINE NINE", 9.4, w, 73, SLAB, "700"))


# ------------------------------------------------------------------ Iota Phi Theta
def centaur(c="#2a8a5c"):
    """An archer centaur drawing a bow to the right, in silhouette; about 50 wide, 60 tall."""
    out = blob("23,8! 26,10.6 27,15 26,20! 31,20 38,18.4 44,17! 44.6,19 38,21.6 30,24! 30,29 29,33! 35,33 40,36 41.4,42! 38,41 37.4,48 35.6,52! 33,50 34,44 31,42! 24,44 16,42 11,45! 9,50 12,56! 8,56 5,50 6,43 9,37 15,33 18,31! 19,25 18,21! 13,22 8,21.6 5.6,19.6! 9,17.8 14,17 18,14!", c)
    out += circle(22.6, 6, 3.6, c) + blob("19.6,6! 20,2 24,1.4 26,4! 23,4.6 21,7!", c)
    out += blob("7,41! 1,38 -5,39 -8,44! -4,43 -3,47 -7,50! 0,52 5,48 7,45!", c)
    return out + pen("41,2 48,9 48,24 40,34", c, 1.3) + pen("41,2 28,18.6 40,34", c, .5) + pen("20,18.6 54,16.4", c, .8) + blob("54,14.4! 58.6,16 54.4,18.6!", c)


def iota_shield(gold="#d9b82e", dk="#241a12", green="#2a8a5c"):
    """A dark shield edged in gold, lettered ΙΦΘ down its middle over five stars; 34 wide, 42 tall."""
    d = "M-16 -18C-12 -16 -10 -16 -8 -20C-4 -18 4 -18 8 -20C10 -16 12 -16 16 -18C18 -12 15 -8 16 -2C18 6 12 16 0 22C-12 16 -18 6 -16 -2C-15 -8 -18 -12 -16 -18Z"
    out = path(d, dk, stroke=dk, sw=3) + path(d, dk, stroke=gold, sw=1.1) + path("M-4.4 -12H4.4L3.4 -4L5 6L0 10.4L-5 6L-3.4 -4Z", "none", stroke=gold, sw=.9)
    out += lab(0, -6.4, "Ι", 6, gold, None, OLDSERIF, "700") + lab(0, .8, "Φ", 6.4, gold, None, OLDSERIF, "700") + lab(0, 7.6, "Θ", 6, gold, None, OLDSERIF, "700") + "".join(star(x, y, 1.9, gold) for x, y in ((-11, 6), (11, 6), (-7, 12), (7, 12), (0, 15.4)))
    return out + circle(0, -14.6, 1.5, "#c8302a") + pen("-12,-11 -9,-12 -7.6,-9", gold, .8) + pen("7,-10 10,-12 12.4,-9.6", green, 1.2)


@fl("Iota Phi Theta")
def iota_phi_theta(k):
    k.face = k.lin([(0, "#cbb170"), (.5, "#c3a75c"), (1, "#bfa156")])
    k.add(state_shape("Florida", 79, 35, 99, fill="#5c4428", h=79), g(centaur(), 126, 38, .84), g(iota_shield(), 150, 92, .98))
    slots(k)
    decal(k)
    head(k, "#1b1510", w=98, x=148, y=27.4, size=21, family="'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900", gap=12.6)
    pair(k, INK, 14, 111, 187, 287, 42, 72, 8.8)
    k.over(lab(148, 129, "IOTA PHI THETA FRATERNITY, INC.", 11, "#2a1e12", 215, ROMAN, "700"), lab(149, 143, "DIVINE NINE", 9.4, "#1b1510", 58, "'Arial Black','Helvetica Neue',Arial,sans-serif", "900"))


# ------------------------------------------------------------------ Kappa Alpha Psi
@fl("Kappa Alpha Psi")
def kappa_alpha_psi(k):
    cream = "#e2d8a8"
    k.face = k.lin([(0, "#a01218"), (.4, "#7e0c12"), (.75, "#6c0a10"), (1, "#8c1016")], 0, 0, .2, 1)
    dark = "#4a060a"
    k.add(g(trunk(262, 170, 246, 62, 6, 4, dark, -6) + g(crown(60, dark, None, (-165, -130, -80, -45, -15, 12, 36, 176, 150), 14, 2.4, .32), 246, 58), opacity=.5),
          '<rect x="4" y="4" width="292" height="142" rx="12" fill="none" stroke="#d8c896" stroke-width="1.4"/>')
    k.add(fit("greek.kappa_crest", 149.6, 80, h=52, red="#c8242c", gold="#dcae2e"), arc_text("KAPPA ALPHA PSI", 34, 0, 6.6, "#e8c8b8", span=96, family=SANS, weight="500", cx=149.6, cy=81), arc_text("ACHIEVEMENT", 33, 180, 6.6, "#e8c8b8", span=80, family=SANS, weight="500", inside=True, cx=149.6, cy=79))
    slots(k)
    decal(k)
    name(k, cream, w=119, x=149, size=25)
    pair(k, WHITE, 11, 109, 186, 288, 43, 73, 8.8)
    k.over(lab(150, 141.4, "DIVINE NINE", 19, cream, 109, NARROW, "700"))


# ------------------------------------------------------------------ Omega Psi Phi
@fl("Omega Psi Phi")
def omega_psi_phi(k):
    p = "#4f2390"
    k.face = k.lin([(0, "#e6e7e9"), (1, "#dcdde0")])
    k.add(rect(0, 131.4, 300, 18.6, "#c79a24"), state_shape("Florida", 113.6, 43, 71, fill=p), fit("greek.omega_crest", 149, 75, h=84, purple="#5a2f9c", green="#1f5a38", letters=False))
    slots(k)
    decal(k)
    head(k, INK, w=119, x=149, y=27.4, size=22, family="'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900", gap=14.4)
    pair(k, INK, 14, 112, 187, 287, 42, 73, 8.8)
    k.over(lab(148.6, 127.6, "Omega Psi Phi Fraternity, Inc.", 13, "#17151a", 168, "'Myriad Pro','Trebuchet MS','Helvetica Neue',sans-serif", "700"), lab(149.6, 144.6, "Divine Nine", 12.4, "#17151a", 63, "'Myriad Pro','Trebuchet MS','Helvetica Neue',sans-serif", "700"))


# ------------------------------------------------------------------ Phi Beta Sigma
def busts(c="#2355a8", lt="#dfe6f2"):
    """Three men's heads and shoulders side by side, faces plain; 58 wide, 20 tall."""
    out = path("M-29 20C-27 16 -22 16 -20 15.6C-12 13.6 -8 15 -6 14.6C0 13 6 13.4 8 14.8C12 15 18 14 21 15.6C26 16 28 17 29 20Z", c)
    for x, face in ((-15.6, "#4a78bc"), (0, lt), (15.6, "#2f62ae")):
        out += rect(x - 2.8, 10, 5.6, 6, face) + blob(f"{x - 5.2},3 {x - 3},-1 {x},-2 {x + 3},-1 {x + 5.2},3 {x + 4.8},8 {x + 2.4},12 {x},13 {x - 2.4},12 {x - 4.8},8", face, stroke=c, sw=.7)
        out += blob(f"{x - 5.6},4.6! {x - 6},0 {x - 3},-3.4 {x},-3.8 {x + 3},-3.4 {x + 6},0 {x + 5.6},4.6! {x + 4},1.4 {x},.6 {x - 4},1.4", c)
        d = c if face == lt else "#143064"
        out += path(f"M{x - 3.6} 4.6h2.6M{x + 1} 4.6h2.6M{x} 5v3M{x - 1.8} 10h3.6", "none", stroke=d, sw=.8) + path(f"M{x - 5} 20L{x - 2.8} 14.4L{x} 17L{x + 2.8} 14.4L{x + 5} 20Z", lt)
    return out


@fl("Phi Beta Sigma")
def phi_beta_sigma(k):
    b = "#1f49a4"
    k.face = "#dfe2e7"
    k.add(rect(0, 0, 300, 24.6, b), rect(0, 122.6, 300, 27.4, b))
    k.add(circle(149, 64.4, 29, b), circle(149, 64.4, 28, "none", stroke="#c9d6ee", sw=.6), circle(149, 64.4, 21.6, "#dbe4f2"), g(greek.sigma_crest("#2f64b4", "#dbe4f2"), 149, 65.4, .48),
          arc_text("PHI BETA SIGMA FRATERNITY, INC.", 23.6, 0, 4.4, "#dbe4f2", span=196, family=SANS, cx=149, cy=64.4), "".join(star(*pol(25.2, a, 149, 64.4), 1.5, "#dbe4f2") for a in range(120, 241, 20)), g(busts(), 149, 98.6, .98))
    slots(k)
    decal(k)
    f = "Rockwell,'Roboto Slab',Georgia,serif"
    for sw, c in ((5, b), (0, "#dfe6f2")):
        k.add("".join(lab(x, y, ch, 25, c, w, f, "900", rotate=r, stroke=c if sw else None, sw=sw or None) for ch, x, y, w, r in zip("FLORIDA", (101, 116, 133, 150.6, 164, 177, 194), (30.6, 29.4, 28.8, 28.6, 28.8, 29.6, 31), (13, 13.4, 16, 16.6, 7.4, 15, 17), (-6, -4, -2, 0, 2, 4, 6))))
    pair(k, INK, 14, 109, 185, 285, 44, 71, 8.8)
    k.over(lab(147, 142, "DIVINE NINE", 19, "#e6ebf4", 126, f, "900"))


# ------------------------------------------------------------------ Sigma Gamma Rho
def rho_crest(navy="#26348c", gold="#c99a2a", w="#eef0f2", dk="#22242a", red="#c8302c"):
    """A white shield on two banners with a torch behind and an open book across it, lettered Σ Γ Ρ; 58 wide, 80 tall."""
    out = path("M-2.4 28H2.4V33H3.6V36H2V42H-2V36H-3.6V33H-2.4Z", w, stroke=dk, sw=.7) + path("M-5 -29H5L4 -24H-4Z", w, stroke=dk, sw=.7) + blob("-4.6,-29.6! -6.4,-34 -3,-36 -3,-40! 0,-38 .6,-36! 2,-38 2,-41! 6,-37 6.4,-33 4.6,-29.6!", dk) + blob("-3,-30! -3.6,-33 -1,-35! 1,-33 2,-35! 4,-33 3.4,-30!", red)
    for s in (1, -1):
        out += g(line(22, -33, -22, 30, dk, 1.6) + path("M20 -28C28 -22 30 -8 27 6C25 14 18 20 13 22L14 -20Z", w, stroke=dk, sw=.9) + path("M22 -24C24 -10 23 6 17 18M25 -20C27 -8 25 6 21 14", "none", stroke="#9a9ea8", sw=.6) + path("M14 24L24 30L19 34L12 28Z", w, stroke=dk, sw=.7), s=s, sy=1)
    d = "M-19 -24C-12 -21 -6 -22 0 -26C6 -22 12 -21 19 -24C16 -14 19 -6 18 4C17 16 8 22 0 30C-8 22 -17 16 -18 4C-19 -6 -16 -14 -19 -24Z"
    out += path(d, w, stroke=dk, sw=1.4) + g(path(d, "#dfe2e6", stroke=dk, sw=.9), 0, .4, .78) + lab(0, -17.4, "FOUNDED", 4.4, dk, 22, SANS, "800")
    out += path("M0 -14V-7", "none", stroke=dk, sw=.7) + path("M-11 -13L-4 -8M-4 -13L-11 -8", "none", stroke=dk, sw=1) + star(5, -10.6, 2, red, points=4) + star(10, -10.6, 2, red, points=4)
    out += path("M0 -5C-4 -8 -10 -8 -14 -6V8C-10 6 -4 6 0 9C4 6 10 6 14 8V-6C10 -8 4 -8 0 -5Z", gold, stroke=dk, sw=1) + path("M0 -5C-4 -7 -9 -7 -12.6 -5.6V6C-9 5 -4 5 0 7.6C4 5 9 5 12.6 6V-5.6C9 -7 4 -7 0 -5Z", "#e8c45c") + lab(0, 5.6, "Γ", 13, navy, None, OLDSERIF, "700", stroke="#f4ecd0", sw=.8)
    out += path("M-10 12L0 16L10 12", "none", stroke=dk, sw=.8) + circle(-6, 11.6, 1.2, dk) + pen("4,13 8,9.6", dk, 1.2) + lab(0, 24.4, "1922", 5, dk, 11, SANS, "800")
    return out + lab(-22.4, 3.4, "Σ", 12, navy, None, OLDSERIF, "700") + lab(22.8, 3.4, "Ρ", 12, navy, None, OLDSERIF, "700")


def poodle(c="#232c84"):
    """A clipped show poodle in silhouette, facing left; 24 wide, 26 tall."""
    out = blob("1,5! 4,1 8,0 12,3 12.6,8 13,12! 18,11 21,12 22,15! 22,18 21,20! 22,22 24,23 23.6,26 20,26.6 17.6,24.6 18.4,22! 17,18 14,17.6! 11,19.6 8,19.4! 7.6,21 9,23 8,26 4,26.6 1.4,25 2.4,22 4.4,21! 3.4,17 1,16 .6,12 2.6,9! 3,7.4 .4,7!", c)
    return out + circle(5, 14, 4.8, c) + circle(9.6, 12.6, 4.4, c) + circle(9, 5, 4.2, c) + circle(5, 24, 2.8, c) + circle(21, 24.4, 2.8, c) + pen("20,13 21.6,8", c, 1.2) + circle(21.8, 6, 2.8, c)


@fl("Sigma Gamma Rho")
def sigma_gamma_rho(k):
    navy = "#262f86"
    k.face = k.lin([(0, "#d6ab36"), (.24, "#c2a452"), (.42, "#8b8f86"), (.6, "#4a5cae"), (.8, "#2f3f9e"), (1, "#2a3690")], 0, .75, 1, .25)
    k.add(path("M180 0H300V60L200 150H140Z", "#ffffff", opacity=.04), ellipse(150, 0, 90, 34, k.rad([(0, "#5a74c0", .5), (1, "#5a74c0", 0)], r=.5)))
    k.add(g(rho_crest(), 149.6, 77, .92), g(poodle(), 7.6, 117.6, .92))
    slots(k)
    decal(k)
    head(k, "#1a1c24", w=127, x=149, y=28.6, size=23, weight="800", gap=14)
    pair(k, INK, 15, 111, 184, 285, 44, 72, 8.8)
    k.over(lab(149.4, 129.6, "Sigma Gamma Rho Sorority, Inc.", 12.6, navy, 157, "'Brush Script MT','Snell Roundhand',cursive", "500"), lab(149.4, 143.6, "DIVINE NINE", 9.8, "#1a1a20", 71, SANS, "700"))


# ------------------------------------------------------------------ Zeta Phi Beta
@fl("Zeta Phi Beta")
def zeta_phi_beta(k):
    n, w = "#1c2a86", "#e9edf8"
    k.face = k.lin([(0, "#5b74c4"), (.4, "#4160b8"), (.75, "#2a44a4"), (1, "#1f3694")])
    big = "M108 26C130 27 140 22 150 14C160 22 170 27 192 26C186 50 196 74 192 96C186 122 166 136 150 150C134 136 114 122 108 96C104 74 114 50 108 26Z"
    k.add(path(big, "none", stroke="#aebce6", sw=2.4, opacity=.28), path("M128 28V132M172 28V132", "none", stroke="#aebce6", sw=1.6, opacity=.22), path("M134 128C142 122 148 124 150 127C152 124 158 122 166 128V142C158 137 152 139 150 142C148 139 142 137 134 142Z", "none", stroke="#aebce6", sw=1.6, opacity=.3))
    k.add(path("M120.6 58C120.6 28 178.4 28 178.4 58C176 72 180 82 176 92C172 104 160 108 149.5 115C139 108 127 104 123 92C119 82 123 72 120.6 58Z", n, stroke="#16206e", sw=1),
          "".join(line(*pol(15.4, a, 149.5, 59), *pol(20.8, a, 149.5, 59.6), w, 1.1) for a in range(-80, 81, 9)), g(blob("-9,-1! -3,-1 0,-3 6,-6 10,-6! 8,-2 4,1 -1,2.4 -6,2!", w), 149.5, 46.6, .74))
    inner = path("M125 58C133 59.6 141 58 149.5 54.4C158 58 166 59.6 174 58C172 72 176 80 172.6 90C169 101 159 104.6 149.5 110.6C140 104.6 130 101 126.4 90C123 80 127 72 125 58Z", n, stroke=w, sw=1.3) + path("M138.4 57.6V104M160.6 57.6V104", "none", stroke=w, sw=1.1)
    inner += "".join(star(x, y, 2.3, w) for x, y in ((144.4, 65), (154.6, 65), (149.5, 69.6), (132.4, 65), (166.6, 65))) + "".join(path(f"M{x - 1.6} 73H{x + 1.6}L{x + .7} 91H{x - .7}Z", w) + blob(f"{x - 1.6},72! {x - 1.2},70 {x},68.4! {x + 1.4},70.4 {x + 1.6},72!", w) + circle(x, 92, 1.1, w) for x in (132.2, 166.8))
    k.add(inner, lab(149.5, 85.4, "ΖΦΒ", 11.4, w, 18, SANS, "800"), path("M141.6 92.4C145 90.6 148 91 149.5 93C151 91 154 90.6 157.4 92.4V100C154 98.4 151 98.8 149.5 100.6C148 98.8 145 98.4 141.6 100Z", "none", stroke=w, sw=1), lab(145.4, 97.4, "19", 4.6, w, 5, SANS, "800"), lab(153.6, 97.4, "20", 4.6, w, 5, SANS, "800"))
    # the dove, two curling strokes in the corner
    dove = "4,27! 12,24.6 20,28 27,28.6 32,25 34,21! 33,28 29,32 23,32 15,29 10,26.4!"
    wing = "23,7! 25,13 24,19 26,24 30,26! 25,27.6 21.6,24 21.6,19 23.6,13!"
    k.add(blob(dove, "#1c2252", stroke="#1c2252", sw=1.6), blob(wing, "#1c2252", stroke="#1c2252", sw=1.6), blob(dove, "#d6d9de"), blob(wing, "#d6d9de"))
    slots(k)
    decal(k)
    f = "'Arial Black','Helvetica Neue',Arial,sans-serif"
    for d, c in ((1.4, "#1a1f3c"), (0, "#d9dbdc")):
        head(k, c, w=146, x=149 + d, y=28.4 + d, size=24, family=f, weight="900", gap=17)
    pair(k, WHITE, 14, 110, 188, 286, 44, 72, 8.8)
    k.over(lab(150, 130, "Zeta Phi Beta Sorority, Inc.", 12.6, "#171a2c", 132, SCRIPT, "700", stroke="#171a2c", sw=1.8), lab(149.6, 129.6, "Zeta Phi Beta Sorority, Inc.", 12.6, "#d6d9de", 132, SCRIPT, "700"),
           lab(150, 144.4, "DIVINE NINE", 11.4, "#171a2c", 121, SANS, "500", stroke="#171a2c", sw=1), lab(149.4, 143.8, "DIVINE NINE", 11.4, "#d6d9de", 121, SANS, "500"))


# ------------------------------------------------------------------ Alpha Phi Alpha
@fl("Alpha Phi Alpha")
def alpha_phi_alpha(k):
    k.face = k.lin([(0, "#a88a2c"), (.35, "#b9a044"), (.65, "#b39a3a"), (1, "#a8842a")], 0, 0, 1, .4)
    rnd = random.Random(4)
    k.add(ellipse(160, 78, 110, 60, k.rad([(0, "#d0c06a", .75), (1, "#d0c06a", 0)], r=.5)), "".join(path(f"M{x} {y}l{rnd.randint(26, 60)} {rnd.randint(-22, 18)}l{rnd.randint(8, 30)} {rnd.randint(10, 26)}Z", c, .1) for x, y, c in ((rnd.randint(-10, 270), rnd.randint(4, 140), rnd.choice(("#ffffff", "#5a4410"))) for _ in range(34))))
    k.add(state_shape("Florida", 121, 43, 61, fill="#26221c"), g(greek.alpha_crest(k, "#d9a42c", "#241c12", "#c8302c"), 151, 74, .62))
    slots(k)
    decal(k)
    ink = "#1c1812"
    name(k, ink, w=118, x=149, size=25)
    pair(k, INK, 15, 111, 184, 285, 42, 73, 8.8)
    k.over(lab(150, 125.4, "ALPHA PHI ALPHA FRATERNITY, INC.", 6.6, ink, 118, SANS, "800"), lab(150, 143, "DIVINE NINE", 6.6, ink, 40, SANS, "800"), lab(28.4, 142.6, "19", 11.4, ink, 12.6, SANS, "800"), lab(273, 142.6, "06", 11.4, ink, 12.6, SANS, "800"))
    # the seven founders, as small anonymous grey portraits
    for i in range(7):
        x = 115.4 + i * 11.5
        k.over(oval(3.9, 4.6, "#cfd2d6", round(x, 1), 132, stroke="#6a6a60", sw=.4), path(f"M{x - 3.2:.1f} 135.2C{x - 2.4:.1f} 133 {x + 2.4:.1f} 133 {x + 3.2:.1f} 135.2C{x + 2:.1f} 137 {x - 2:.1f} 137 {x - 3.2:.1f} 135.2Z", "#3a3c42"), ellipse(round(x, 1), 131.2, 1.9, 2.4, "#8a8d92"), path(f"M{x - 2:.1f} 130.6C{x - 2:.1f} 127.6 {x + 2:.1f} 127.6 {x + 2:.1f} 130.6C{x + 1:.1f} 129.6 {x - 1:.1f} 129.6 {x - 2:.1f} 130.6Z", "#2f3136"))


# ------------------------------------------------------------------ Alpha Kappa Alpha
@fl("Alpha Kappa Alpha")
def alpha_kappa_alpha(k):
    gr, w = "#259a58", "#eef4ea"
    k.face = k.lin([(0, "#dc8fa8"), (.55, "#d98aa4"), (.75, "#cfa8a8"), (.9, "#8fc09a"), (1, "#4fa872")])
    for x0, y0, x1, y1, q, c in ((-20, 90, 130, -20, 26, "#eebccb"), (40, 150, 210, -10, 14, "#c86a8a"), (150, 120, 330, 20, 20, "#c2607f"), (170, 140, 330, 60, 10, "#eebccb"), (90, 60, 220, -10, 10, "#eebccb"), (200, 90, 320, 10, 8, "#f0c8d4"), (-20, 130, 100, 40, 12, "#cc7090")):
        k.add(path(f"M{x0} {y0}Q{(x0 + x1) / 2 - 8} {(y0 + y1) / 2 - 14} {x1} {y1}L{x1 + q} {y1 + 4}Q{(x0 + x1) / 2 + q} {(y0 + y1) / 2 - 6} {x0} {y0 + 3}Z", c, .45))
    dots = "".join(circle(4 + i * 3.4, 14 + j * 3.4, round(max(.2, 1.1 - i * .11), 2), "#f6dfe6", .7) for i in range(8) for j in range(11)) + "".join(circle(22 + i * 3.4, 128 + j * 3.4, round(max(.2, .3 + j * .13), 2), "#d9efd9", .6) for i in range(14) for j in range(6))
    k.add(dots, state_shape("Florida", 96, 35, 83.6, fill="#1f9250"), fit("greek.ivy", 149, 70, h=54, green=gr, pink="#dc8fa8", pearl=w, rim="#1f9250"), lab(149, 104.6, "1908", 12, w, 16.4, "'Bodoni 72','Times New Roman',serif", "500"))
    slots(k)
    decal(k)
    head(k, "#1d1a1c", w=143, x=150, y=28.6, size=24, weight="800", gap=17)
    pair(k, INK, 14, 107, 187, 285, 42, 73, 8.8)
    k.over(lab(149, 129.4, "ALPHA KAPPA ALPHA SORORITY, INC.", 11, "#1d1a1c", 207, ROMAN, "700"), lab(149, 141.6, "DIVINE NINE", 8.6, "#1d1a1c", 68, SANS, "800"))
