"""Georgia's wildlife, wildflower, pet, park and scenery plates."""

import math
import random

import emblems as em
from emblems import clip, clouds, dolphin, ellipse, fir, fish, ghost, grass, monarch, scallops, treeline
from ga import INK, PX0, bottom, county, decal, finish, ga, head, number, panel
from insignia import arc_text
from kit import SANS, SERIF, SLAB, circle, g, line, path, poly, rect, star
from lettering import lab

HUMAN = "'Myriad Pro','Gill Sans','Trebuchet MS','Helvetica Neue',Arial,sans-serif"
MINION = "'Minion Pro','Palatino Linotype',Palatino,Georgia,serif"
GEO = "'Gotham','Montserrat','Avenir Next','Helvetica Neue',Arial,sans-serif"

# Georgia's border, 86 wide and 100 tall, from its northwest corner
STATE = ("M0 0 L53 -.4 L49 6 L54.6 11 L58 11.4 L61 17 L65 22 L72 27 L78.6 33 L79.2 37 L82.6 40 L87 43.4 L89.4 52 L94 62 L99 64 L95.6 67 L94 71.6 L91.4 73.4 "
         "L91 79.6 L88.6 80.6 L88.4 87 L86 88.4 L86.8 92.4 L74.6 91.6 L75.6 96 L74.4 100 L71 98.6 L71.2 95.4 L15.6 92.4 L12.4 87 L11.8 82 L9 75 L11.6 70 L10.4 63 "
         "L13 58 L9.6 53 L10.4 48.6 L7.6 45 Z")


def tag(k, body, y, size, fill, w, family=SANS, weight="700", x=150, **kw):
    k.over(lab(x, y, body, size, fill, w, family, weight, **kw))


# ----------------------------------------------------------------- wildlife

def _eagle(k):
    """A bald eagle perched, head turned right, from the breast up."""
    body = "M5 98 C10 86 22 79 31 72 C42 76 54 78 62 73 C69 88 71 108 66 126 L64 146 L5 146 Z"
    inside = clip(k, "eagle", body)
    out = path(body, k.lin([(0, "#6b4e36"), (.5, "#4a3423"), (1, "#2c1e14")], x2=1, y2=.4))
    out += inside(scallops(0, 78, 74, 146, 9, 5, "#2a1b11", 1.1), scallops(1, 79.4, 74, 146, 9, 5, "#94714e", .6),
                  path("M5 104 C16 96 26 98 32 108 C38 122 36 138 32 148 L5 148 Z", "#3a281a", .55),
                  path("M12 110 C20 118 24 130 24 146 M20 104 C28 114 31 128 31 146 M6 116 C13 124 16 134 16 146", "none", stroke="#a07c56", sw=1.1))
    out += path("M29 74 C26 60 30 45 42 40.6 C51 38 58 41 60.6 46 L58 57 C57 63 60 69 63 74.6 L58 73 L55.6 78 L51 74.6 L46 79 L42 74.6 L36 77.6 L34 73 Z", "#fbfaf5", stroke="#cfc6b4", sw=.5)
    out += path("M36 50 C33 57 33 64 35 70 M41 53 C39 60 40 66 42 71 M47 58 C46 64 47 68 49 72 M42 44 C46 42 50 42 53 43.4", "none", stroke="#d5ccba", sw=.9, cap="round")
    out += path("M53.4 44.4 C59 41.6 65 44.6 65.4 50.4 C65.4 53.6 64.4 56 63 57.6 C62.4 54.4 60.6 53 57.6 53 L51.6 52.4 C50.6 49 51.4 46 53.4 44.4 Z", "#f3bb2f", stroke="#a87512", sw=.6)
    out += path("M51.6 52.2 L58.4 52.8 C58 55 56 55.8 53.6 55.2 Z", "#e09a1a") + path("M55.6 46.2 C59 45.4 62 47 63.4 49.6", "none", stroke="#fbe08a", sw=.9, cap="round") + circle(57.6, 48.4, .7, "#7a5210")
    out += circle(48.4, 48.6, 2.1, "#f2c62e", stroke="#3a2a14", sw=.6) + circle(48.8, 48.6, 1, "#141008") + path("M44.6 46.4 L52.4 46.4", "none", stroke="#8a7a5e", sw=1.2, cap="round")
    return out


@ga("Wildlife: Bald Eagle")
def bald_eagle(k):
    stripes = ""
    for i in range(6):
        a = i * 13
        stripes += path(f"M{42 + i * 2} {-2 + a * .2:.1f} C{66 - i * 3} {34 + a * .6:.1f} {92 - i * 4} {66 + a * .7:.1f} {166 - i * 13} {112 + a * .5:.1f} L{160 - i * 13} {121 + a * .5:.1f} C{86 - i * 4} "
                        f"{74 + a * .7:.1f} {60 - i * 3} {44 + a * .6:.1f} {36 + i * 2} {4 + a * .2:.1f} Z", "#c23a34")
    flag = path("M20 0 L44 0 C64 40 96 70 170 112 L118 150 L40 150 L6 110 L6 0 Z", "#f1e6dc") + stripes + path("M6 0 L38 0 C44 24 52 44 64 62 L40 80 L6 92 Z", "#2f4c80")
    flag += "".join(star(x, y, 2.5, "#ffffff", rot=-70) for x, y in ((15, 20), (25, 16), (35, 22), (17, 32), (27, 29), (38, 34), (16, 45), (25, 42), (45, 46), (15, 58), (24, 56), (17, 71), (25, 68)))
    flag += path("M22 0 C26 30 24 60 14 92 M36 0 C40 26 48 46 58 62", "none", .22, "#10203f", 3)
    panel(k, k.lin([(0, "#9fd5d3"), (.42, "#f2e8c8"), (.68, "#f4e2c0"), (1, "#f3ad9f")]), ghost(flag, .92),
          path("M60 60 C100 90 130 104 172 112 L172 150 L108 150 Z", k.lin([(0, "#f4dcc4", 0), (1, "#f4bda8", .85)], x2=1, y2=.2)), _eagle(k))
    finish(k, x0=79)
    tag(k, "Give Wildlife a Chance", 134.6, 14.4, INK, 156, HUMAN)


@ga("Wildlife: Bobwhite Quail")
def quail(k):
    field = path("M0 104 C60 98 120 104 180 100 C230 97 270 101 300 98 L300 150 L0 150 Z", k.lin([(0, "#f0d9a2"), (1, "#d2a45e")]))
    field += grass(6, 294, 116, 9, "#b98a42", 90, 2) + grass(6, 294, 132, 12, "#a87838", 110, 5) + grass(6, 294, 144, 12, "#8e6430", 90, 8) + grass(180, 294, 108, 8, "#c26a48", 60, 4)
    trees = "".join(fir(x, b, h, c) for x, b, h, c in ((12, 104, 30, "#9db3a0"), (20, 104, 22, "#b1c3b2"), (72, 102, 22, "#a9bdb0"), (276, 101, 32, "#8fa690"), (285, 101, 24, "#a6baa8"), (266, 101, 20, "#b5c6b8"),
                                                  (214, 101, 16, "#c0cfc6"), (222, 101, 13, "#c0cfc6")))
    logs = path("M8 140 C20 132 34 136 58 131 M22 135 L16 127 M36 134 L44 126 M14 137 L6 132", "none", stroke="#8a7a68", sw=2, cap="round")
    panel(k, k.lin([(0, "#a8d0f0"), (.34, "#dbe9f6"), (.52, "#f6d3df"), (.68, "#fbe9d2")]), clouds(((110, 40, .8), (230, 56, .7)), o=.5), treeline(80, 270, 101, 8, "#c9d6cc", 40), trees, field, logs)
    k.add(g(em.quail(), 44, 27, .4, rotate=8), g(em.quail(), 66, 44, .26, rotate=6), g(em.quail(), 38, 57, .7, rotate=6), g(em.turkey(), 18, 103, .6), g(em.deer(), 50, 111, .62))
    finish(k, x0=77.6)
    tag(k, "Support Wildlife", 133.4, 14.6, "#4355a0", 115, HUMAN)


def _rocks(seed, y0, y1, cols, n=30, x0=0, x1=300):
    r = random.Random(seed)
    out = ""
    for _ in range(n):
        x, y, w = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(9, 22)
        h = w * r.uniform(.4, .6)
        out += path(f"M{x - w:.1f} {y + h:.1f} C{x - w * .9:.1f} {y - h * .5:.1f} {x - w * .3:.1f} {y - h:.1f} {x + w * .2:.1f} {y - h * .8:.1f} C{x + w * .8:.1f} {y - h * .5:.1f} {x + w:.1f} {y:.1f} {x + w:.1f} {y + h:.1f} Z",
                    r.choice(cols)) + path(f"M{x - w * .7:.1f} {y - h * .1:.1f} C{x - w * .3:.1f} {y - h * .8:.1f} {x + w * .2:.1f} {y - h * .7:.1f} {x + w * .6:.1f} {y - h * .3:.1f}", "none", .5, "#ffffff", .8)
    return out


@ga("Wildlife: Trout")
def trout(k):
    light = "".join(path(f"M{x} 0 L{x + 16} 0 L{x + 50} 110 L{x + 14} 110 Z", "#ffffff", .16) for x in (70, 120, 190, 236))
    panel(k, k.lin([(0, "#8fc4b8"), (.45, "#b9dccd"), (.75, "#d8e2c6"), (1, "#c3c6a0")]), light, _rocks(4, 108, 142, ("#cdcdb0", "#bdbf9f", "#d9d6bd", "#b2b795"), 44))
    t = fish(k, "trout", "#2f4a33", "#6a7c46", "#d8602c", ("#c8303a", "#f0d06a", "#f0d06a"), "#c85a34", "#1f2c1e", halo="#8db4d8", vermic="#a9b45a")
    k.add(g(t, 44, 77, .9, rotate=68), path("M13 25 l4 -3 M12 28 l-3 -4 M15 28 l6 -1 M13 27 l1 5", "none", stroke="#5a5a4a", sw=.9, cap="round"))
    finish(k, x0=79)
    tag(k, "Trout Unlimited", 133.6, 14.4, "#274f36", 111, HUMAN)


@ga("Wildlife: Butterfly")
def butterfly(k):
    land = path("M0 122 C40 112 90 116 140 122 C190 126 240 118 300 122 L300 150 L0 150 Z", k.lin([(0, "#5d9a3c"), (1, "#2f6a24")])) + grass(6, 294, 146, 14, "#7db84a", 120, 3) + grass(6, 294, 146, 10, "#2a5a20", 90, 6)
    back = path("M0 114 C60 104 120 114 180 118 C220 116 260 112 300 114 L300 126 L0 126 Z", "#3c6a48") + "".join(fir(x, 122, h, "#2c5630") for x, h in ((8, 20), (15, 15), (24, 18), (33, 13), (250, 14), (262, 18), (274, 13), (286, 20)))
    panel(k, k.lin([(0, "#1f86d2"), (.55, "#7cc0ea"), (.86, "#cfe8f4")]), clouds(((118, 64, 1.1), (178, 50, .9), (236, 56, 1), (226, 92, 1.2), (130, 98, 1), (268, 36, .7), (16, 36, .6), (180, 100, 1.1)), o=.86), back, land)
    aster = "".join(ellipse(0, -7, 1.9, 6.4, c, rotate=a) if a == 0 else g(ellipse(0, -7, 1.9, 6.4, c), rotate=a) for i, a in enumerate(range(0, 360, 24)) for c in (("#8a5cc8",) if i % 2 else ("#a57ede",)))
    aster += circle(0, 0, 3, "#e9b52c") + circle(0, 0, 1.6, "#c07a1a")
    k.add(path("M56 146 C56 130 58 112 58 98 M57 124 C62 120 66 118 70 118 M56 132 C50 126 46 124 42 124", "none", stroke="#2f6a24", sw=1.8), g(aster, 58, 97, 1), g(aster, 67, 110, .8), g(aster, 50, 110, .74),
          g(monarch(), 38, 64, .92))
    finish(k, x0=80)
    k.over(lab(150.6, 129.6, "Give Wildlife a Chance", 11.6, "#12350f", 123, HUMAN, opacity=.6))
    tag(k, "Give Wildlife a Chance", 129, 11.6, "#ffffff", 123, HUMAN)


@ga("Wildlife: Black Bass")
def black_bass(k):
    sky = "".join(ellipse(x, y, a, b, c, o) for x, y, a, b, c, o in ((120, 66, 120, 24, "#fdf3cf", .8), (210, 44, 90, 12, "#c4d0dc", .7), (60, 40, 70, 10, "#8f9ab4", .5), (250, 80, 70, 10, "#f6e3b4", .6)))
    reeds = grass(6, 294, 112, 34, "#4c5470", 60, 4, .8, 6) + grass(180, 294, 146, 60, "#8f9068", 34, 9, .9, 10) + grass(6, 294, 146, 26, "#5a5678", 90, 12, .8, 5)
    splash = "".join(circle(x, y, r, "#ffffff", .8) for x, y, r in ((14, 116, 1.4), (18, 108, .9), (26, 120, 1.7), (66, 114, 1.3), (74, 106, 1), (70, 120, 1.7), (78, 116, .9), (10, 106, .8), (34, 122, 1.4), (58, 122, 1.4)))
    water = path("M0 104 L300 98 L300 150 L0 150 Z", k.lin([(0, "#8c94b8"), (.4, "#6a6c9c"), (1, "#4c4a7c")])) + "".join(line(x, y, x + w, y, "#d9d3e2", .8, .6) for x, y, w in
             ((90, 108, 30), (140, 112, 44), (210, 108, 30), (110, 120, 26), (240, 118, 34), (100, 138, 40), (180, 142, 50), (30, 134, 24)))
    panel(k, k.lin([(0, "#7387ac"), (.3, "#b8c4ce"), (.5, "#f0e6c4"), (.7, "#c9c3cc")]), sky, treeline(150, 300, 102, 14, "#8a90a6", 24), water, reeds)
    k.add(path("M8 122 C16 114 28 118 40 113 C52 118 64 112 74 119 C62 126 24 128 8 122 Z", "#dfe3f0", .7), em.bass(k), path("M69 34 C72 31 77 32 77 35 C76 38 71 38 69 34 Z M77 35 L80 33 L79.4 37 Z", "#c8452c", stroke="#5a1a10", sw=.5), splash)
    finish(k, x0=78.4)
    tag(k, "SUPPORT BASS CONSERVATION", 131.4, 10, "#ffffff", 172, MINION, "500", 163)


# ------------------------------------------------------------------ flowers

@ga("Wildflower: Black-Eyed Susan")
def black_eyed_susan(k):
    panel(k)
    petals = "".join(g(path("M0 0 C-4.4 -8 -4.6 -18 -.6 -26 C.6 -25 1.2 -25 2 -26.6 C5 -17 4.4 -8 0 0 Z", "#ffe11f" if i % 2 else "#f7d312", stroke="#4a3c08", sw=.7) + path("M0 -8 L.4 -21", "none", stroke="#c9a50c", sw=.7),
                          rotate=a, s=s) for i, (a, s) in enumerate(((0, 1), (28, .96), (56, 1.02), (84, .98), (112, 1), (140, 1), (168, .9), (196, .96), (224, 1.02), (250, 1), (278, 1.02), (306, .98), (333, 1))))
    k.add(path("M44 74 C45 84 43 92 40 98", "none", stroke="#2f7a34", sw=2.6, cap="round"), path("M42 86 C48 80 52 84 50 92 C48 97 42 97 41 92 Z M41 92 C35 88 32 92 34 98 C38 100 41 98 41 94 Z", "#3c9440", stroke="#1c4a20", sw=.7),
          g(petals, 43, 65), ellipse(43, 65, 6.6, 5.8, "#4a2a14"), "".join(circle(43 + 4.4 * math.cos(a), 65 + 3.8 * math.sin(a), .7, "#b9813a") for a in [i * .7 for i in range(9)]), circle(43, 64.4, 2.4, "#2a160a"),
          lab(35.6, 104.6, "...wildflowers in my", 5.8, INK, 50, SERIF, "700", style="italic"), path("M68 105 C63 101.4 63.6 97.6 66 97.6 C67.2 97.6 68 98.6 68 99.4 C68 98.6 68.8 97.6 70 97.6 C72.4 97.6 73 101.4 68 105 Z", "#d8262c"),
          lab(74.4, 104.6, "!", 6, INK, None, SERIF, "700", style="italic"))
    finish(k)
    county(k)


@ga("Wildflower: Purple Coneflower")
def coneflower(k):
    panel(k)
    petals = ""
    for i, (x0, y0, x1, y1, w) in enumerate(((44, 58, 19, 47, 2.4), (43, 61, 12, 56, 2.8), (43, 63, 12, 66, 3), (45, 65, 21, 87, 3), (62, 60, 74, 87, 2.6), (47, 67, 34, 98, 3.1), (59, 65, 68, 95, 2.9), (56, 67, 58, 103, 3), (51, 68, 46, 105, 3.1))):
        L, a = math.hypot(x1 - x0, y1 - y0), math.degrees(math.atan2(y1 - y0, x1 - x0))
        petals += g(path(f"M0 -{w * .5} C{L * .3:.0f} -{w} {L * .75:.0f} -{w} {L * .96:.0f} -{w * .6} L{L:.1f} -.4 L{L * .97:.1f} {w * .6} C{L * .75:.0f} {w} {L * .3:.0f} {w} 0 {w * .5} Z", "#d3a6da" if i % 2 else "#e2c3e6", stroke="#94649f", sw=.6)
                    + path(f"M4 -1 L{L - 5:.0f} -1.1 M4 1 L{L - 5:.0f} 1.1", "none", stroke="#b283be", sw=.6), x0, y0, rotate=a)
    r = random.Random(7)
    cone = path("M37 62 C36 50 42 45 50 45 C58 45 64 51 63 62 C60 69 41 69 37 62 Z", k.lin([(0, "#e8742a"), (.6, "#b8481c"), (1, "#6a2a14")]))
    cone += "".join(path(f"M{x:.1f} {y:.1f} l{(x - 50) * .16:.1f} {-3.4 + abs(x - 50) * .1:.1f}", "none", stroke=r.choice(("#f7a03a", "#f9b85a", "#8a2f12", "#5a6a20")), sw=1.2, cap="round")
                    for x, y in ((r.uniform(39, 61), r.uniform(48, 66)) for _ in range(90)))
    k.add(path("M48 66 C42 82 34 94 25 104", "none", stroke="#7d9a3e", sw=3, cap="round"), petals, cone)
    finish(k)
    county(k)


# --------------------------------------------------------------------- pets

@ga("Dog & Cat Sterilization - Animal Friend")
def animal_friend(k):
    panel(k)
    peach = "M42 47 C30 41 13 49 12 68 C12 88 27 99 41.6 104 C56 99 71 88 71 68 C70 49 54 41 42 47 Z"
    inside = clip(k, "peach", peach)
    k.add(path(peach, k.rad([(0, "#fbe0c0"), (.6, "#f3a892"), (1, "#e2788a")]), stroke="#b8506a", sw=1.2),
          inside(path("M12 104 C14 92 16 84 18 76 C15 70 15 62 19 57 L18.6 50 L24.4 54 C27 53 29.6 53 32 54 L37 49.6 L37 57.6 C40 61 41 65 40.4 69 C39.4 73 36 75 32.6 75 C34 84 38 92 42 104 Z", "#d9608a", stroke="#8a2f54", sw=1),
                 path("M42 104 C46 92 49 84 50 76 C46 76 43 74 42.6 70 C42.4 67 44 65 46.4 64 C47.6 58 52 54 57 54 C62 54 65.6 57 67 62 C69.4 65 70 72 68 78 C67 80 65 80 64 78 C65 88 68 96 70 104 Z", "#6bb9bd", stroke="#2a6a74", sw=1),
                 path("M63 58 C61 64 61 72 64 78", "none", stroke="#2a6a74", sw=1)),
          ellipse(33.6, 63, 1.7, 1.3, "#fbe58a", stroke="#5a1f3a", sw=.6), circle(33.8, 63, .7, "#1a1010"), circle(51.6, 63, 1.2, "#123a40"), ellipse(43.6, 67.6, 1.5, 1.2, "#123a40"), circle(40, 68, .8, "#5a1f3a"),
          path("M36 71 C38 72 39.6 71.6 40.4 70.6 M46 72.6 C48 73.4 50 73 51.4 71.6 M29 66 L37 68 M29 69 L37 69.6", "none", stroke="#5a2a4a", sw=.5),
          path("M42 48 C42 44 44 42 46 41", "none", stroke="#6a4a2a", sw=1.6, cap="round"), path("M45 45 C48 40 54 41 58 43 C62 41 66 43 70 47 C65 49 61 48 58 46 C54 49 48 49 45 45 Z", "#9cc46a", stroke="#4a7a2a", sw=.7),
          lab(42.6, 109.6, "ANIMAL FRIEND", 5.2, INK, 55, GEO, "800"))
    finish(k)
    county(k)


@ga("Dog & Cat Sterilization - Dog")
def spay_dog(k):
    fur, lt, dk = "#e6ab4a", "#f6d38a", "#a5641e"
    panel(k)
    box = clip(k, "box", "M14.6 38 L70 38 L70 113 L14.6 113 Z")
    dog = path("M22 113 C22 100 26 92 30 86 L62 82 C66 92 69 102 70 113 Z", fur) + path("M34 90 C38 98 46 100 54 96 C52 104 44 110 36 106 C33 100 33 94 34 90 Z", lt)
    dog += path("M26 98 L30 106 M32 100 L35 109 M58 94 L60 104 M63 96 L66 106 M44 102 L46 110 M52 100 L55 109", "none", stroke=dk, sw=.8, cap="round")
    dog += path("M22 66 C20 60 24 54 30 52 C34 44 42 40 50 42 C60 44 66 52 65 64 C65 74 60 84 50 88 C44 90 38 90 34 86 C30 86 24 84 22 78 C20 74 20 70 22 66 Z", fur, stroke=dk, sw=.8)
    dog += path("M56 46 C64 46 69 54 69.6 64 C70 72 67 77 62 77 C57 74 55 66 55.6 58 C55 54 55 50 56 46 Z", "#cf8f34", stroke=dk, sw=.8) + path("M34 46 C30 48 28 52 28.4 56 C31 55 33 51 36 48 Z", "#cf8f34")
    dog += path("M22 67 C24 62 30 61 34 64 C38 68 39 76 36 82 C32 86 25 84 22.6 78 C20.6 74 21 70 22 67 Z", lt) + path("M22 78 C26 80 31 80 35 77", "none", stroke="#5a3010", sw=1.1, cap="round")
    dog += path("M21 65.6 C21 62.6 25 61.6 28 63 C30 65 29 69 26 70 C23 70 21 68 21 65.6 Z", "#241710") + path("M26 70 L27 78", "none", stroke="#5a3010", sw=.8)
    dog += ellipse(29.4, 55.6, 2, 2.2, "#2a170a") + ellipse(43, 55, 2.6, 2.7, "#2a170a") + circle(42.2, 54, .8, "#ffffff") + circle(28.8, 54.8, .6, "#ffffff") + path("M39 50.6 C42 49 45.6 49.8 47 52", "none", stroke=dk, sw=1, cap="round")
    dog += path("M46 62 C49 68 49 74 46 80 M50 48 C52 52 53 58 52.6 64", "none", stroke=dk, sw=.7) + path("M31 90 C40 96 52 95 62 86", "none", stroke="#a8322a", sw=2.6)
    dog += path("M31.6 101 C30 98.6 32.6 97 34 98.8 L38.6 97.4 C39 95 42 95.8 41.4 98 C43.6 99.4 41.6 101.8 39.8 100.4 L35.4 102 C35.4 104.2 32 103.6 31.6 101 Z", "#d8d8de", stroke="#5a5a64", sw=.6)
    k.add(rect(14.6, 38, 55.6, 75, "#fdf6e6"), box(dog), rect(14.6, 108, 55.6, 5.4, "#ffffff"), rect(14.6, 38, 55.6, 75.4, "none", stroke="#b9b9b9", sw=.5), lab(42.4, 112.6, "SPAY AND NEUTER", 5, "#c8242c", 52, SANS, "800"))
    finish(k)
    county(k)


@ga("Dog & Cat Sterilization - Feline Friend")
def spay_cat(k):
    b, w = "#17161c", "#fbfaf8"
    panel(k)
    cat = path("M20 100 C14 92 18 82 26 78 L58 80 C64 84 64 94 58 100 C52 104 28 106 20 100 Z", b) + path("M32 84 C40 88 52 88 58 82 C60 90 54 98 44 102 C36 102 30 94 32 84 Z", w)
    cat += path("M18 66 C16 60 18 54 20 50 L22 44.6 C26 44 30 46 33 49 C38 46.6 44 45.6 49 46 C51 42 55 39.4 59 38.6 C61.4 42 62.4 48 62 53 C66 58 68 66 65 73 C62 80 54 85 44 85 C32 85 21 78 18 66 Z", b)
    cat += path("M52 45.6 C54 43 56 41.6 58 41 C59.4 44 60 47.6 59.8 51 C57.6 48.6 55 46.8 52 45.6 Z M22.6 47 C25 47 28 48.6 30.4 50.4 C27 52 24 54.4 21.6 57.4 C21 53.6 21.4 50 22.6 47 Z", "#c98f94")
    cat += path("M45 55 C48 61 50 65 55 68 C61 69 65 70 65.4 72 C63 80 54 85 44 85 C38 84 35 80 36 75 C40 72 43 66 45 55 Z", w)
    cat += "".join(ellipse(x, y, a, a * .84, "#f4d81e", rotate=-10) + ellipse(x, y, .9, a * .7, "#0d0c10") + circle(x - .9, y - 1, .5, "#ffffff") for x, y, a in ((37, 63.4, 4), (56.4, 60.4, 3.7)))
    cat += path("M48.6 69.4 C50.6 68.4 53 68.2 54.6 68.8 C54 71 52 72 51.4 72 C50 71.8 49 71 48.6 69.4 Z", "#e08a92") + path("M51.4 72 L51.6 74.4 M51.6 74.4 C49 77 46 76.6 44.6 75.4 M51.6 74.4 C54 76 57 75.4 58 74", "none", stroke="#6a5a60", sw=.7, cap="round")
    cat += path("M46 73 L30 74 M46 75 L31 79 M58 72 L69 69 M58 74 L70 75", "none", stroke="#cfcfd6", sw=.5) + path("M22 58 L28 60 M21 63 L27 64 M34 50 L36 55 M40 48 L41 53", "none", stroke="#5a6a8a", sw=.8)
    cat += path("M27 86 C36 92 50 92 62 82", "none", stroke="#c8303a", sw=2.6) + circle(52, 93, 3.4, "#c9ccd6", stroke="#6a6a78", sw=.6) + path("M22 84 L20 92 M26 90 L24 98 M36 92 L38 99 M46 94 L46 100", "none", stroke="#6a7a9a", sw=.7)
    k.add(cat, lab(43, 110.6, "Spay & Neuter", 7.2, "#c8242c", 47, HUMAN, "800"))
    finish(k)
    county(k)


@ga("Georgia Pet Foundation")
def pet_foundation(k):
    r = random.Random(3)
    k.face = "#ffffff"
    rays = "".join(poly([(38, 24)] + [(38 + 74 * math.cos(math.radians(a + d)), 24 + 74 * math.sin(math.radians(a + d))) for d in (-6, 6)], "#f7e36a") for a in range(-180, 180, 24) if not 20 < a % 360 < 160)
    rays = clip(k, "sky", "M0 0 L98 0 C92 14 80 22 72 36 L0 40 Z")(rays)
    hill = path("M0 114 C30 102 60 108 90 116 C140 122 200 112 300 112 L300 150 L0 150 Z", "#5cb46a") + "".join(circle(r.uniform(4, 296), r.uniform(122, 148), .8, "#7fce88") for _ in range(70))
    dots = "".join(circle(round(r.uniform(82, 292), 1), round(r.uniform(44, 110), 1), .8, r.choice(("#8fd0ea", "#f3b0c4", "#b9e0a0", "#bfe6f2"))) for _ in range(80))
    daisy = lambda c: "".join(g(ellipse(0, -2.8, 1.3, 2.3, c), rotate=a) for a in range(0, 360, 60)) + circle(0, 0, 1.3, "#f7c52c")
    flowers = "".join(g(daisy(c), x, y, s) for x, y, c, s in ((78, 90, "#f3a03c", 1), (142, 113, "#f3a03c", 1.1), (183, 104, "#f59a3a", 1), (175, 118, "#8fcbe8", 1), (242, 114, "#f3a03c", 1.1), (95, 118, "#8fcbe8", 1),
                                                       (100, 144, "#bfe6f2", 1), (210, 142, "#bfe6f2", 1), (280, 122, "#8fcbe8", 1), (76, 139, "#bfe6f2", .9)))
    o, dk = "#ee9a34", "#6b3510"
    cat = path("M36 118 C47 116 48 104 44 96 C42 90 47 88 47 84", "none", stroke=o, sw=4.4, cap="round") + path("M14 121 C11 106 14 92 22 82 L32 82 C39 92 41 108 38 121 Z", o, stroke=dk, sw=1)
    cat += path("M15 104 L20 105 M14 110 L19 110 M37 104 L33 105 M38 110 L33 110 M20 92 L24 93 M34 92 L30 93", "none", stroke=dk, sw=1.2, cap="round") + path("M22 121 L22 108 M30 121 L30 108", "none", stroke=dk, sw=.9)
    cat += path("M8 62 L8 43 L16 50 C22 47.4 29 47.4 33 49 L38 43 L41 60 C42 72 36 82 25 82 C13 82 7 74 8 62 Z", o, stroke=dk, sw=1, join="round") + path("M22 49 L23 56 M26 48.6 L26 57 M30 49 L29 56 M9 66 L14 67 M9 71 L14 70 M40 66 L36 67", "none", stroke=dk, sw=1.2, cap="round")
    cat += "".join(ellipse(x, 62, 4.6, 5.4, "#ffffff") + circle(x + .8, 63, 2.6, "#1a120c") + circle(x + 1.6, 62, .8, "#ffffff") for x in (18, 31)) + path("M23 70 L27 70 L25 72.4 Z", "#d8506a") + path("M25 72.4 C22 77 18 75.6 17 73 M25 72.4 C28 77 32 75.6 33 73", "none", stroke=dk, sw=1, cap="round")
    cat += path("M4 66 L13 69 M4 72 L13 71.4 M44 66 L36 69", "none", stroke=dk, sw=.6) + path("M14 82 C20 85 30 85 36 82", "none", stroke="#4aa85a", sw=2)
    t, tk = "#e8cd8a", "#5a4018"
    dog = path("M70 112 C80 110 84 118 82 128 C80 135 72 133 66 129", "none", stroke=t, sw=4, cap="round") + path("M44 121 C46 106 48 92 50 78 L64 76 C72 88 76 104 74 118 C68 124 50 124 44 121 Z", t, stroke=tk, sw=1)
    dog += "".join(ellipse(x, y, 2, 2.6, "#b98a3c") for x, y in ((64, 92), (68, 102), (62, 104), (70, 112), (58, 96))) + path("M52 121 L54 106 M60 121 L61 110", "none", stroke=tk, sw=.9)
    dog += path("M37 54 C36 49 40 46 45 47 C48 41 58 39 66 42 C72 46 73 58 70 66 C67 74 57 77 50 74 C46 72 44 68 44 63 C40 62 38 59 37 54 Z", t, stroke=tk, sw=1) + path("M66 44 C72 47 75 57 74 66 C73 71 68 71 67 66 C65 59 63 51 66 44 Z", "#b98a3c", stroke=tk, sw=.9)
    dog += ellipse(39, 50, 2.8, 2.2, "#1a120c") + ellipse(53.6, 52, 3.8, 4.4, "#ffffff") + circle(53, 53, 2.2, "#1a120c") + circle(52.4, 52, .7, "#ffffff") + path("M42 63 C48 68 56 67 60 60", "none", stroke=tk, sw=1.1, cap="round") + path("M47 65 C47 71 52 71 52 66 Z", "#e0607a")
    dog += path("M54 42 C54 34 66 33 67 41 L71 42 L51 44 Z", "#4aa85a", stroke="#1f5a2c", sw=.8) + path("M51 77 L58 74 L58 80 Z M65 73 L58 74 L58 80 L65 79 Z", "#4a8fd0", stroke="#1f4a80", sw=.7)
    sun = "".join(g(path("M-1.7 0 L0 -5 L1.7 0 Z", "#f29a2c"), 38 + 14 * math.sin(math.radians(a)), 24 - 14 * math.cos(math.radians(a)), rotate=a) for a in range(0, 360, 24)) + circle(38, 24, 11.6, "#f7a62e", stroke="#c06a14", sw=1)
    sun += circle(34, 22, 1.7, "#2a170a") + circle(42, 22, 1.7, "#2a170a") + path("M32 27 C35 31 41 31 44 27", "none", stroke="#8a3a10", sw=1.2, cap="round") + circle(31, 26, 1.7, "#f07a4a") + circle(45, 26, 1.7, "#f07a4a")
    branch = path("M250 26 C262 24 274 32 294 38 M268 28 L276 20 M280 33 L288 27", "none", stroke="#6b4a2a", sw=1.8, cap="round") + "".join(ellipse(x, y, 3.2, 1.6, "#4aa85a", rotate=a) for x, y, a in ((256, 21, -40), (276, 38, 30), (289, 24, -50), (262, 31, 40), (292, 32, 20)))
    branch += path("M264 27 C262 20 264 12 270 12 C275 13 274 21 270 27 L267 36 Z", "#4a9ad8", stroke="#1f4a80", sw=.7) + path("M273.6 14 L277 16 L273.6 17 Z", "#f2a02c") + circle(271.4, 15.4, .8, "#111111")
    branch += circle(284, 16, 6, "#ffffff", stroke=INK, sw=1.4) + path("M279 12 L278 7 L283 10 M285 10 L290 7 L289 12", INK) + circle(282, 16, 1.4, INK) + circle(286.6, 16, 1.4, INK) + path("M282 19.6 C283.6 21 285 21 286.4 19.6", "none", stroke=INK, sw=.8)
    k.add(rays, clouds(((15, 12, .45), (66, 26, .32), (246, 20, .34), (288, 9, .3), (20, 34, .3)), "#a9dcf2", 1), sun, dots, hill, flowers, cat, dog, branch)
    number(k, 78.6, 285)
    head(k, w=161)
    decal(k)
    k.over(lab(29, 131, "GEORGIA PET", 6.6, "#ffffff", 42, "'Chalkboard SE','Comic Sans MS',cursive", "700"), lab(29, 140, "FOUNDATION", 6.6, "#ffffff", 40, "'Chalkboard SE','Comic Sans MS',cursive", "700"),
           lab(158, 135.4, "SAVING PETS’ LIVES", 12, "#ffffff", 124, "'Chalkboard SE','Comic Sans MS',cursive", "700"))


# ------------------------------------------------------------ water and land

@ga("Ducks Unlimited")
def ducks_unlimited(k):
    green = "#2f5d34"
    trees = ""
    r = random.Random(5)
    for x in (150, 162, 171, 183, 194, 206, 228, 243, 262, 280):
        h = r.uniform(14, 26)
        trees += path(f"M{x} 78 L{x} {78 - h:.1f} M{x} {78 - h * .5:.1f} L{x - 4} {78 - h * .9:.1f} M{x} {78 - h * .4:.1f} L{x + 5} {78 - h * .85:.1f} M{x} {78 - h * .7:.1f} L{x + 2.6} {78 - h * 1.05:.1f}", "none", stroke="#6a7680", sw=.8)
    water = rect(0, 78, 300, 40, k.lin([(0, "#f2c99a"), (.4, "#c9c2b8"), (1, "#7f9aa6")])) + "".join(line(x, y, x + 34, y, "#fbe6c8", .8, .6) for x, y in ((110, 86), (170, 90), (240, 86), (130, 100), (210, 104)))
    reeds = grass(6, 294, 124, 44, "#5a4a36", 70, 3, 1, 12) + "".join(path(f"M{x} 122 C{x + 2} 100 {x + 6} 84 {x + 14} {y} M{x + 3} 108 C{x + 12} 98 {x + 20} 98 {x + 26} 102", "none", stroke="#4a3c2c", sw=1.4) for x, y in ((98, 60), (196, 54), (252, 62), (278, 66)))
    panel(k, k.lin([(0, "#4fa6bc"), (.3, "#a9cfc6"), (.52, "#f3d3a4")]), treeline(6, 294, 78, 8, "#93998f", 50), trees, water, reeds, rect(0, 118, 300, 16, green), path("M0 134 L300 134 L300 150 L0 150 Z", "#8f8a78"), grass(6, 294, 146, 12, "#5a4f3c", 80, 7, 1, 8))
    inside = clip(k, "disc", "M46 41 A32 32 0 1 1 45.9 41 Z")
    duck = path("M10 112 C16 100 24 90 34 86 C44 88 56 92 62 104 L64 112 Z", "#1a191c") + path("M10 84 C18 82 28 86 34 94 C36 102 34 108 30 112 L10 106 Z", "#e8e8e6") + path("M12 88 C20 88 27 93 31 102 M11 94 C18 94 24 99 27 107 M12 100 C16 101 20 104 22 109", "none", stroke="#8f8f94", sw=.8)
    duck += path("M20 88 C18 78 19 68 25 61 C31 54 38 51 44 51 C50 52 54 56 57 61 C61 68 60 78 54 84 C49 88 46 92 45 97 C36 98 25 96 20 88 Z", k.lin([(0, "#8e321c"), (.55, "#5e1a10"), (1, "#260b08")]), stroke="#1a0705", sw=.8)
    duck += path("M52.6 56 C57 62 62 69 70 75 L80 80 C80.6 82 79.6 83.4 77.6 83.4 C70 83.6 60 84.4 53 84.6 C51.6 76 51 66 52.6 56 Z", "#26262c", stroke="#0c0c10", sw=.7) + path("M55 82.4 C63 81 71 81.6 78 82.4", "none", stroke="#2f8f80", sw=1.3) + path("M56 64 C60 71 65 76 72 79", "none", stroke="#6c6c76", sw=1.1, cap="round") + ellipse(61.6, 73, 1.6, .7, "#0c0c10", rotate=42)
    duck += circle(47.6, 62.4, 2.4, "#d8301c", stroke="#160806", sw=.8) + circle(47.6, 62.4, 1.1, "#0a0505") + path("M28 64 C32 59 37 57 42 56.6 M24 73 C29 68 35 66 41 67 M23 82 C29 77 37 76 45 77 M27 90 C33 86 39 86 45 87", "none", stroke="#a8482c", sw=.8, cap="round")
    bird = path("M0 16 C6 14 8 10 7 6 C6 0 16 -3 19 3 L25 6 C24 8 20 8 17 7 C15 10 17 14 20 17", "none", stroke="#f2f2e8", sw=1.3, cap="round", join="round") + circle(14.4, 2.4, .7, "#f2f2e8")
    k.add(circle(46, 73, 33, INK), circle(46, 73, 31.4, "#f39a2a"), inside(grass(12, 80, 104, 60, "#c8661a", 30, 9, 1, 6), duck),  path("M66 72.4 L80 80 C80.6 82 79.6 83.4 77.6 83.4 L68 83.8 Z", "#26262c"), path("M68 81.6 C72 81.8 75 82.2 78 82.4", "none", stroke="#2f8f80", sw=1.3),
          rect(13, 7, 41, 31, green), g(bird, 22, 13, .72), lab(33.6, 28, "DUCKS", 5, "#ffffff", 18, SERIF), lab(33.6, 32.4, "UNLIMITED", 4.6, "#ffffff", 26, SERIF))
    finish(k, mark="#101a10", x0=81)
    k.over(g(bird, 86, 121, .56), g(bird, 215, 121, -.56, .56))
    tag(k, "CONSERVING GEORGIA'S WETLANDS", 129, 5.6, "#ffffff", 101, SANS, "800")


@ga("Protect Wild Dolphins")
def wild_dolphins(k):
    panel(k)
    box = clip(k, "scene", "M14 38 L68 38 Q73 38 73 43 L73 106 Q73 111 68 111 L16 111 Q11 111 11 106 L11 43 Q11 38 16 38 Z")
    sky = rect(10, 36, 64, 62, k.lin([(0, "#fbe25a"), (.5, "#f9b92c"), (1, "#f0862a")])) + "".join(ellipse(x, y, a, 2.4, "#fdf0a8", .8) for x, y, a in ((22, 46, 14), (60, 54, 14), (24, 60, 10), (62, 68, 12))) + ellipse(58, 44, 14, 2.4, "#ef8a2a", .7)
    sea = rect(10, 97, 64, 16, "#2b7ec0") + "".join(path(f"M{x} {y} q4 -3 8 0 t8 0", "none", stroke="#a9dcf6", sw=1) for x, y in ((12, 101), (30, 104), (50, 101), (16, 108), (38, 109), (58, 107)))
    k.add(box(sky, g(dolphin(), 30, 76, .84), g(dolphin(), 54, 90, .48, rotate=-8), sea, path("M12 98 C18 93 24 97 30 95 C38 99 46 95 52 97 C60 94 66 98 72 96", "none", stroke="#ffffff", sw=1.6)))
    finish(k)
    tag(k, "Protect Wild Dolphins", 132.4, 16, INK, 151, MINION, "400")


@ga("Georgia Aquarium")
def aquarium(k):
    deep, navy = "#2458a4", "#16336e"
    r = random.Random(11)
    body = "M12 40 C14 24 34 16 52 20 C72 25 86 40 100 56 C116 72 138 86 170 92 C196 95 218 99 236 112 C243 117 247 122 249 126 C238 124 228 120 218 116 C196 113 170 113 146 112 C126 112 104 108 86 98 L78 104 C74 116 72 130 74 144 L62 144 C54 128 50 110 46 94 C28 82 12 62 12 40 Z"
    inside = clip(k, "whale", body)
    # the whale's spots: round-capped dots in three sizes, only those on its body
    n = [float(v) for v in body.replace("M", "").replace("C", "").replace("L", "").replace("Z", "").split()]
    hull = list(zip(n[::2], n[1::2]))
    dots = {1.1: "", 1.5: "", 1.8: ""}
    for i in range(67):
        for j in range(38):
            x, y = 12 + i * 3.6 + (j % 2) * 1.8 + r.uniform(-.7, .7), 18 + j * 3.4 + r.uniform(-.7, .7)
            w = r.choice(list(dots))
            if min((x - a) ** 2 + (y - b) ** 2 for a, b in hull) < 1000:
                dots[w] += f"M{x:.0f} {y:.1f}h0"
    spots = "".join(path(d, "none", stroke="#d8e9f8", sw=w, cap="round") for w, d in dots.items())
    waves = "".join(path(f"M0 {y} C60 {y - 14} 120 {y + 12} 180 {y - 4} C230 {y - 14} 270 {y + 8} 300 {y - 4}", "none", .3, "#ffffff", 5) for y in (30, 58, 90, 122, 142))
    ray = path("M241 9 C250 8 258 9 264 11 C266 8 269 8 270 11 C278 10 288 12 298 18 C288 19 281 22 277 27 C274 31 268 32 264 30 C258 32 250 34 243 39 C245 32 249 27 254 24 C251 18 247 13 241 9 Z", navy, stroke="#8fb8e0", sw=.6)
    ray += "".join(circle(x, y, .8, "#d8e9f8") for x, y in ((256, 15), (262, 18), (268, 16), (274, 19), (280, 16), (264, 24), (271, 24), (258, 21), (286, 17)))
    panel(k, k.lin([(0, "#d9e0b4"), (.22, "#8fcdc8"), (.6, "#a9d6e6"), (1, "#5aa0d0")], x2=1, y2=.7), waves, path("M118 74 C124 58 136 42 146 34 C148 48 146 64 142 82 Z", deep), path(body, k.lin([(0, "#1c3f86"), (.6, "#2f6cb6"), (1, "#1f4a92")])),
          inside(spots), path("M12 44 C10 50 12 56 16 60 C20 58 20 50 18 44 Z", "#12295a"), circle(28, 56, 2.2, "#0f1f44", stroke="#a9c8e8", sw=.7),
          path("M44 62 C47 70 47 78 44 86 M49 62 C52 70 52 78 49 86 M54 62 C57 70 57 78 54 86", "none", stroke="#12295a", sw=1.1), ray)
    finish(k, x0=79)
    mark = path("M136 126 C142 130 146 134 150 134 C154 134 156 131 156 128 L151 128 M136 139 C142 134 148 127 155 125 C162 125 164 131 162 135 C158 140 150 139 146 134 Z", "none", stroke=navy, sw=2.2)
    k.over(lab(107, 135, "GEORGIA", 7.4, navy, 47, "'Eurostile','Microgramma',Arial,sans-serif", "700"), lab(196.5, 135, "AQUARIUM", 7.4, navy, 52, "'Eurostile','Microgramma',Arial,sans-serif", "700"), mark)


@ga("Georgia DNR Law Enforcement")
def dnr(k):
    green = "#2f6a3c"
    land = path("M0 44 C40 30 80 34 120 38 C170 28 230 26 300 36 L300 70 L0 70 Z", "#7c8b86") + path("M0 58 C60 50 130 54 180 56 C230 54 270 56 300 54 L300 84 L0 84 Z", "#4f5b3e")
    land += treeline(6, 294, 70, 12, "#3c4630", 60) + path("M0 70 L300 70 L300 150 L0 150 Z", k.lin([(0, "#a59a6a"), (.5, "#8d8152"), (1, "#5c5434")])) + grass(6, 294, 146, 26, "#6a6238", 150, 5, .8, 5) + grass(6, 294, 100, 10, "#c0b47e", 120, 9, .6)
    river = path("M126 88 C150 92 152 98 134 104 C118 110 160 114 196 120 C230 126 262 134 270 146 L226 146 C216 136 190 130 160 124 C120 116 96 110 112 102 C128 96 126 92 112 89 Z", "#c9d6dc") + path("M130 106 C150 114 200 120 246 142", "none", .8, "#ffffff", 1.4)
    panel(k, k.lin([(0, "#b9c4c4"), (.3, "#e6e6da")]), clouds(((60, 20, 1), (190, 18, 1.2), (270, 26, .8)), o=.5), land, river)
    arch = path("M-9 9 L-9 -4 L9 -4 L9 9 L5 9 L5 0 A5 5 0 0 0 -5 0 L-5 9 Z M-10.6 -7 L10.6 -7 L10.6 -4 L-10.6 -4 Z M-7 -10 L7 -10 L9 -7 L-9 -7 Z", "#4a4038") + path("M-2.6 9 L-2.6 2 M2.6 9 L2.6 2", "none", stroke="#8a3a2a", sw=1.4)
    k.add(g(path(STATE, "#8d9196", stroke=INK, sw=2.2, join="round"), 13.6, 22.6, .66, .72), lab(32.6, 32.6, "GEORGIA", 6.2, green, 28, SERIF, "700"),
          circle(39.4, 54.4, 19.4, "#e6e6e2", stroke=INK, sw=1), circle(39.4, 54.4, 12.4, "#f6f4ec", stroke=green, sw=.9), g(arch, 39.4, 55, .84), arc_text("LAW ENFORCEMENT", 14.4, 0, 4, green, span=190, family=SANS, cx=39.4, cy=54.4),
          arc_text("DIVISION", 14.4, 180, 4, green, span=76, family=SANS, inside=True, cx=39.4, cy=54.4), lab(45, 80, "DEPARTMENT OF", 4.8, green, 36, SERIF, "700"), lab(45.4, 86, "NATURAL RESOURCES", 4.6, green, 42, SERIF, "700"))
    finish(k, x0=78.6)
    for i, (t, w) in enumerate((("Support", 35), ("Georgia", 34), ("Game Wardens", 66))):
        k.over(lab(43.6, 104 + i * 8.8, t, 8.8, "#20251a", w, SERIF, opacity=.7), lab(43, 103.4 + i * 8.8, t, 8.8, "#ffffff", w, SERIF))
    k.over(lab(113.6, 134.6, "Law Enforcement", 8.8, "#ffffff", 74, SERIF), lab(191, 134.6, "Off the Pavement", 8.8, "#ffffff", 75, SERIF, style="italic"))


@ga("Equine Commission")
def equine(k):
    coat, dk, lt = "#dcae7c", "#9a6a3c", "#f6e4c8"
    field = path("M0 78 C80 70 200 74 300 78 L300 150 L0 150 Z", k.lin([(0, "#86c83c"), (1, "#5a9c26")])) + grass(120, 294, 146, 16, "#b4e060", 130, 3, .7) + grass(6, 294, 146, 12, "#3f7a1c", 110, 5, .7)
    back = treeline(6, 294, 78, 34, "#3f7a34", 26, 6) + treeline(6, 294, 80, 22, "#2f642a", 34, 9)
    foal = path("M58 84 C80 66 116 60 150 68 C184 76 208 92 216 112 C218 124 212 134 200 138 L70 140 C52 134 48 104 58 84 Z", coat, stroke=dk, sw=1)
    foal += path("M150 70 C180 78 204 94 212 112 C200 104 178 92 150 88 Z", lt, .6) + path("M160 104 C176 110 186 122 186 136 L120 138 C130 126 144 112 160 104 Z", "#cb9a64", .7)
    foal += path("M205 112 C216 116 226 124 228 134 C218 134 210 130 203 124 Z", lt, stroke=dk, sw=.7) + path("M108 134 C130 126 160 128 190 134 C204 137 206 142 198 143 L100 144 Z", coat, stroke=dk, sw=.9)
    foal += path("M44 28 C58 28 72 44 78 60 C86 78 92 94 90 110 C80 128 62 132 48 124 C40 114 42 94 40 78 Z", coat, stroke=dk, sw=1) + path("M56 28 C68 34 78 48 82 64 C86 78 88 88 88 96 C80 84 74 70 68 58 C64 46 60 36 56 28 Z", lt)
    foal += path("M60 34 C68 46 76 64 84 88 M56 38 C64 52 70 66 76 80", "none", stroke="#c79a66", sw=1)
    foal += path("M29 27 L24 12 C31 14 37 20 38 27 Z M50 27 L56 11 C60 18 59 28 55 34 Z", coat, stroke=dk, sw=1, join="round") + path("M31 25 L28 17 C32 19 34 22 35 26 Z M52 27 L55.6 17 C57 22 56 27 54 31 Z", "#b98050")
    foal += path("M28 30 C34 23 48 22 55 30 C59 38 58 48 55 57 C52 68 49 80 46 90 C43 100 31 102 25 95 C21 89 22 78 23 68 C23 54 23 40 28 30 Z", coat, stroke=dk, sw=1)
    foal += path("M34 30 C38 27 43 29 43 35 C43 50 39 66 38 78 C37 87 30 88 29 79 C29 64 31 44 34 30 Z", "#fdf8ee") + path("M24 84 C24 80 30 80 38 83 C44 85 46 89 44 94 C41 101 30 101 26 95 C24 92 23.6 88 24 84 Z", "#b9907a")
    foal += ellipse(29.6, 88, 1.8, 2.4, "#2f1c14", rotate=20) + ellipse(41, 89.4, 1.5, 2.1, "#2f1c14", rotate=-20) + path("M28 96 C32 98.4 38 98.6 42 96", "none", stroke="#5a3424", sw=.9, cap="round")
    foal += ellipse(51.6, 52, 3.2, 3.8, "#23140c", rotate=14) + circle(50.8, 50.6, .9, "#ffffff") + ellipse(26.2, 51, 1.7, 3.2, "#23140c") + path("M47 47 C50 45 54 46 56 49", "none", stroke=dk, sw=1.1) + path("M38 22 C40 28 40 34 37 40 M43 22 C46 28 46 34 44 40", "none", stroke=lt, sw=2, cap="round")
    foal += path("M12 122 C22 110 44 106 64 112 C78 118 84 128 76 134 C64 136 40 128 20 134 C10 134 8 128 12 122 Z", coat, stroke=dk, sw=1) + path("M8 126 C10 120 18 118 22 122 L20 134 C14 138 6 134 8 126 Z", "#6a4a34")
    blooms = "".join(circle(x, y, 1.4, "#f7d32c") for x, y in ((26, 141), (62, 142), (84, 139), (92, 142), (108, 141), (240, 138), (268, 142), (278, 118)))
    panel(k, k.lin([(0, "#4fa8e0"), (.4, "#c2e4f4")]), clouds(((216, 30, 1), (264, 22, .9), (110, 24, .8)), o=.8), back, field, foal, grass(6, 230, 147, 9, "#6fb030", 100, 8, .8), blooms, path("M96 118 C130 112 180 112 214 122 L214 136 L96 136 Z", k.rad([(0, "#fff4de", .8), (1, "#fff4de", 0)])))
    finish(k, x0=79)
    tag(k, "EQUINE COMMISSION", 131, 7.6, INK, 80, SERIF)


@ga("Georgia Forestry Foundation")
def forestry(k):
    gold, dkg = "#c9b98a", "#1d3d38"
    ring = circle(196, 92, 82, "none", stroke=gold, sw=7) + path("M170 28 L160 60 L176 60 L152 96 L172 96 L140 140 M176 60 L286 60 M184 96 L292 96 M158 128 L290 128", "none", stroke=gold, sw=7)
    panel(k, "#d5d7d9", ghost(ring, .8))
    inside = clip(k, "round", "M42.6 41.4 A28 28 0 1 1 42.5 41.4 Z")
    k.add(circle(42.6, 69.4, 30.4, dkg), inside(rect(12, 40, 62, 60, "#5d86b0"), path("M36 36 L76 36 L76 54 L42 54 Z", "#eba02f"), path("M44 57 L76 57 L76 72 L50 72 Z", "#9cc4e4"), path("M46 75 L76 75 L76 102 L38 102 Z", "#c2b48a"),
          path("M42 54 L76 54 L76 57 L42 57 Z M46 72 L76 72 L76 75 L46 75 Z", dkg)),
          path("M32 33 C36 44 46 52 44 58 L40 58 C46 66 52 72 50 77 L44 76 C50 84 54 88 50 92 C44 98 30 100 22 94 C10 84 11 66 18 54 C24 46 30 42 32 33 Z", dkg), path("M31 41 C33 48 40 53 40 56 L35.6 56 C40 64 46 70 45.6 74 L39 73 C44 82 49 86 46.6 90 C40 95 30 96 24 91 C14 82 15 68 21 57 C26 50 30 47 31 41 Z", "#6d8a3a"),
          path("M31 54 L31 96", "none", stroke=dkg, sw=1.4), lab(42.8, 112, "GEORGIA FORESTRY", 6, dkg, 63, GEO, "800"), lab(42.8, 117.4, "FOUNDATION", 4.4, "#a5966a", 38, GEO, "500", ls=1))
    finish(k, x0=78.6)
    tag(k, "#1 IN FORESTRY", 132, 14.6, dkg, 132, GEO, "800", 148.4)


@ga("Georgia Sea Turtle Center")
def sea_turtle(k):
    r = random.Random(2)
    shell = path("M0 0 L64 0 C66 14 56 28 42 32 C28 36 12 36 0 32 Z", "#6a3f24") + "".join(path(d, c, stroke="#2f1a0e", sw=1) for d, c in (("M8 0 L26 0 L30 14 L18 22 L6 14 Z", "#a5642c"), ("M28 0 L48 0 L50 12 L38 20 L31 13 Z", "#8a4a22"), ("M50 0 L64 2 L58 16 L51 11 Z", "#a5642c"),
             ("M19 23 L31 15 L38 21 L34 32 L22 32 Z", "#b9783a"), ("M39 21 L50 13 L57 17 L48 28 L36 32 Z", "#7a3f1e"), ("M0 16 L6 15 L17 23 L20 33 L0 32 Z", "#8a4a22")))
    flip = path("M58 78 C82 70 116 70 150 80 C176 88 192 98 200 110 C176 104 150 102 124 102 C98 102 74 98 58 92 Z", "#a9966a", .5) + "".join(ellipse(r.uniform(74, 180), r.uniform(76, 100), 5, 3, "#6a5a3a", .35) for _ in range(26))
    head_ = path("M14 60 C16 46 28 38 42 38 C56 38 66 46 69 60 C72 74 68 88 60 96 C52 104 34 104 24 96 C14 88 11 74 14 60 Z", "#e3bf7a", stroke="#6a4a24", sw=1)
    head_ += "".join(path(d, "#a55a24", stroke="#5a2f12", sw=.7, join="round") for d in ("M36 40 L48 40 L51 49 L42 55 L33 49 Z", "M24 45 L34 41 L31 50 L22 54 Z", "M50 41 L60 46 L62 55 L53 50 Z", "M42 57 L51 51 L55 58 L48 64 L42 62 Z", "M42 57 L32 51 L28 58 L35 64 L42 62 Z",
             "M16 60 L22 56 L24 64 L18 72 Z", "M67 60 L61 57 L59 64 L65 72 Z", "M18 76 L24 72 L28 82 L22 88 Z", "M65 76 L59 72 L56 82 L61 88 Z"))
    head_ += ellipse(27, 67, 4.6, 5, "#171009", rotate=14) + ellipse(56.6, 67, 4.6, 5, "#171009", rotate=-14) + circle(25.8, 65, 1.3, "#ffffff") + circle(55.4, 65, 1.3, "#ffffff")
    head_ += path("M35 64 C38 61 46 61 49 64 C52 72 53 78 54 82 C48 80 36 80 30 82 C31 78 32 72 35 64 Z", "#f0d9a0", stroke="#6a4a24", sw=.8) + ellipse(39.6, 70, 1, 1.5, "#3a2412") + ellipse(44.6, 70, 1, 1.5, "#3a2412")
    head_ += path("M29 82 C36 79 48 79 55 82 C54 92 48 98 42 98 C36 98 30 92 29 82 Z", "#5a2420") + path("M34 90 C38 86 46 86 50 90 C47 96 37 96 34 90 Z", "#e08a80") + path("M28 82 C36 78 48 78 56 82 L54 84.4 C47 81.6 37 81.6 30 84.4 Z", "#e8cf90", stroke="#6a4a24", sw=.6)
    light = "".join(path(f"M{x} 0 C{x + 14} 40 {x - 6} 90 {x + 20} 150", "none", .16, "#ffffff", 9) for x in (90, 140, 200, 250, 284))
    panel(k, k.lin([(0, "#8fd3cc"), (.4, "#4bb9b6"), (1, "#1f8f97")]), light, flip, shell, path("M22 32 C36 38 56 36 66 26 L70 46 C56 38 30 38 16 48 Z", "#c9a05c"), head_,
          "".join(circle(x, y, s, "#ffffff", .5) for x, y, s in ((80, 40, 1.6), (86, 32, 1), (76, 52, 1.2), (92, 108, 1.4), (14, 108, 1.4))))
    finish(k, x0=80.4)
    k.over(lab(130.6, 125.6, "GEORGIA SEA TURTLE CENTER", 11, "#ffffff", 231, GEO, "700"), lab(149.6, 137.4, "JEKYLL ISLAND", 11, "#ffffff", 116, GEO, "700"))


@ga("Georgia State Parks")
def state_parks(k):
    sky = rect(0, 0, 300, 40, k.lin([(0, "#f0803a"), (1, "#f8c46a")])) + "".join(path(d, c) for d, c in (("M60 10 C100 4 140 14 190 8 L180 16 C140 18 100 12 70 18 Z", "#e2653a"), ("M180 22 C220 14 260 24 300 16 L300 24 C260 28 220 22 190 28 Z", "#e2653a"),
             ("M0 20 C30 16 60 24 96 20 L90 27 C60 28 30 24 0 28 Z", "#f2985a"))) + circle(259, 16, 14, "#fbc22c")
    hills_ = path("M0 34 C40 24 90 38 130 32 C180 24 230 38 300 28 L300 70 L0 70 Z", "#8fcfc0") + path("M0 50 C60 40 110 56 170 46 C220 40 260 52 300 46 L300 90 L0 90 Z", "#5fbf9a") + path("M0 68 C60 58 120 74 180 64 C230 58 270 70 300 64 L300 110 L0 110 Z", "#3c9e5c")
    hills_ += path("M0 88 C70 78 140 92 210 84 C250 80 280 86 300 84 L300 150 L0 150 Z", k.lin([(0, "#4f9440"), (.5, "#2f5f22"), (1, "#1f3f14")]))
    tent = path("M0 102 L0 48 L20 37 L46 37 L78 96 L48 103 L26 96 Z", "#8a1f16") + path("M46 37 L78 96 L48 103 C40 90 40 60 46 37 Z", "#e2622a") + path("M46 37 C38 58 34 80 24 101 L0 104 L0 48 L20 37 Z", k.lin([(0, "#c8301c"), (1, "#7a1a12")], x2=1, y2=.4))
    tent += path("M46 40 C43 62 40 84 36 98 L58 101 C54 84 50 62 46 40 Z", "#2c0f0a") + path("M46 40 C45 60 44 82 36 98 L31 99.6 C40 80 44 60 46 40 Z M46 40 C50 60 54 84 62 100 L58 101 C54 84 49 62 46 40 Z", "#f59a3a") + path("M20 37 L46 37 M46 37 L46 32 M78 96 L84 99", "none", stroke="#4a120c", sw=1.2, cap="round")
    fire = path("M29 134 C20 126 24 116 28 112 C28 118 31 118 31 114 C30 108 32 104 35 100 C35 108 41 110 41 118 C43 117 43 114 43 112 C48 120 46 130 40 134 Z", "#e8481c") + path("M31 134 C26 128 29 121 32 118 C32 122 35 122 35 116 C40 121 42 129 38 134 Z", "#f8a52c") + path("M33.6 134 C31 130 33 126 35 123.6 C37.6 127 38.4 131 36.6 134 Z", "#fdeb7a")
    fire += path("M22 138 L46 131 M22 131 L46 138 M20 135 L48 135", "none", stroke="#5a3218", sw=3.2, cap="round") + "".join(ellipse(x, 140, 3.4, 2.2, "#6f7378") for x in (18, 25, 32, 39, 46))
    panel(k, "#6fbf9a", sky, hills_, ellipse(180, 78, 104, 38, k.rad([(0, "#f4fbf0", .8), (1, "#f4fbf0", 0)])), ellipse(35, 134, 24, 9, k.rad([(0, "#f8b04a", .7), (1, "#f8b04a", 0)])), tent, fire)
    finish(k, mark="#cfe0c4", x0=78.4)
    k.over(lab(151, 134.4, "Georgia State Parks", 14.6, "#10220a", 157, GEO, "800", opacity=.6))
    tag(k, "Georgia State Parks", 133.8, 14.6, "#ffffff", 157, GEO, "800", 150.4)


@ga("Marine Habitat")
def marine_habitat(k):
    r = random.Random(8)
    reef = ""
    for _ in range(70):
        x, y, s = r.uniform(0, 300), r.uniform(104, 146), r.uniform(4, 11)
        reef += ellipse(round(x, 1), round(y, 1), round(s, 1), round(s * .7, 1), r.choice(("#6e6a34", "#8a7a3a", "#4f5a34", "#a58a48", "#3f4a34", "#7a5a3a")))
    reef += "".join(path(f"M{x} {y} " + " ".join(f"q{r.uniform(-3, 3):.1f} -6 {r.uniform(-5, 5):.1f} {-r.uniform(9, 17):.1f} M{x} {y}" for _ in range(5)), "none", stroke=c, sw=2, cap="round") for x, y, c in
                    ((96, 118, "#a89a4a"), (120, 122, "#7a8a4a"), (152, 116, "#b08a4c"), (186, 122, "#c08a5a"), (214, 116, "#8a8a44"), (246, 120, "#b0924c"), (280, 114, "#7a8044"), (24, 126, "#5a7a4a"), (56, 132, "#8a8a44")))
    far = path("M0 96 C40 80 60 92 90 88 C130 76 160 92 200 84 C240 74 270 86 300 78 L300 120 L0 120 Z", "#5f8f98", .8) + path("M0 60 C16 56 28 66 34 80 C40 96 60 100 80 104 L80 120 L0 120 Z", "#3a5a4c")
    light = "".join(path(f"M{x} 0 L{x + 10} 0 L{x + w} 110 L{x + w - 24} 110 Z", "#ffffff", .12) for x, w in ((60, 10), (110, 26), (160, 40), (210, 60), (250, 80))) + "".join(path(f"M{r.uniform(20, 280):.0f} {r.uniform(8, 34):.0f} q8 -4 16 0 t14 -1", "none", .6, "#e8f8ff", 1.2) for _ in range(26))
    c, dk, lt = "#c4582c", "#5a1f10", "#f0a878"
    f = path("M46 8 C54 2 62 -4 68 -6 C65 2 65 10 69 18 C61 17 53 14 46 12 Z", "#b04a24", stroke=dk, sw=.9) + path("M-14 -20 C-8 -30 4 -34 16 -32 L18 -28 L24 -29 L26 -24 L32 -23 L34 -17 L40 -14 L42 -8 L38 -4 Z", "#b04a24", stroke=dk, sw=.9) + "".join(line(x, y, x + 2, y - 10, dk, .7) for x, y in ((-6, -20), (2, -20), (10, -19), (18, -17), (26, -13)))
    f += path("M-2 22 C2 30 10 34 18 34 C16 28 14 24 10 20 Z M24 18 C28 26 34 28 40 26 C38 21 36 17 32 14 Z", "#b04a24", stroke=dk, sw=.9)
    d = "M-44 6 C-40 -10 -26 -22 -8 -22 C14 -22 34 -10 48 8 L48 12 C36 20 18 26 0 24 C-14 24 -26 22 -34 17 L-38 14 Z"
    f += path(d, k.lin([(0, "#a83c1c"), (.45, c), (.8, lt), (1, "#f6d8c0")]), stroke=dk, sw=1) + clip(k, "snapper", d)(scallops(-14, -22, 50, 26, 5.4, 3.4, "#7a2a14", .6, o=.8))
    f += path("M-44 6 L-30 9 L-37 14 C-34 17 -30 18 -26 18 L-22 10 L-44 5 Z", "#3a0f0a") + path("M-44 6 C-40 5 -34 6 -28 9", "none", stroke="#f6c8a4", sw=1.4) + path("M-40 8.6 l1.4 2.4 l1.4 -2 l1.4 2.4 l1.4 -2", "none", stroke="#ffffff", sw=.9)
    f += path("M-12 -20 C-6 -8 -6 8 -14 20", "none", stroke=dk, sw=1.3) + path("M-8 4 C2 2 12 8 16 16 C6 18 -4 14 -8 4 Z", "#d8743c", stroke=dk, sw=.9) + path("M-4 6 L12 15 M-5 8 L8 16", "none", stroke=dk, sw=.6)
    f += circle(-26, -5, 5, "#f2d8a0", stroke=dk, sw=1) + circle(-26, -5, 2.6, "#120a08") + circle(-27, -6.2, .9, "#ffffff")
    panel(k, k.lin([(0, "#2f7fae"), (.18, "#1f6ea8"), (.5, "#7fb4d2"), (.72, "#a9c0b0"), (1, "#3f4426")]), light, far, reef, rect(0, 116, 300, 34, k.lin([(0, "#1f2410", 0), (1, "#1f2410", .7)])))
    k.add(g(f, 49, 75, .74, rotate=-6))
    finish(k, x0=80, mark="#12170c")
    k.over(lab(150.8, 134.6, "Support Fish Habitat", 14.4, "#14180c", 159, GEO, "800", opacity=.6))
    tag(k, "Support Fish Habitat", 134, 14.4, "#ffffff", 159, GEO, "800")


@ga("Tybee Island Lighthouse")
def tybee(k):
    palm = lambda x, y, s: g(path("M-1 24 C-1.6 12 -1 6 0 0 L2 0 C2 8 2.4 16 3 24 Z", "#4a3a28") + "".join(g(path("M0 0 C5 -4 11 -3 15 3 C10 1 5 1.4 0 0 Z", "#2c4a26" if i % 2 else "#3c5f30"), 1, 0, rotate=a) for i, a in enumerate(range(0, 360, 26))), x, y, s)
    tower = path("M44.8 36 L54.4 36 L55.7 50 L44 50 Z", "#1c1b1e") + path("M44 50 L55.7 50 L57.6 72 L42.4 72 Z", "#f1efe8") + path("M42.4 72 L57.6 72 L62 119 L38.6 119 Z", "#1c1b1e")
    tower += path("M52 50 L55.7 50 L57.6 72 L53 72 Z", "#cfccc2") + path("M53 72 L57.6 72 L62 119 L55 119 Z", "#0c0b0e") + "".join(rect(47.6, y, 2.6, 4, c) for y, c in ((56, "#4a4a4c"), (80, "#6a6a6c"), (98, "#6a6a6c")))
    tower += rect(42.6, 33.4, 14, 2.8, "#1c1b1e") + rect(44, 29.6, 11.2, 4, "none", stroke="#1c1b1e", sw=.7) + rect(45.6, 23, 8, 10.6, "#f7eec0", stroke="#1c1b1e", sw=1) + path("M48.2 23 L48.2 33.6 M51 23 L51 33.6", "none", stroke="#1c1b1e", sw=.9) + path("M44.4 23 C45 19 54 19 54.8 23 Z", "#1c1b1e") + circle(49.6, 18.6, 1.3, "#1c1b1e")
    house = rect(16, 116, 26, 14, "#f0ece2") + path("M13 117 L20 106 L38 106 L44 117 Z", "#c8322a") + rect(20, 119, 4, 5, "#4a5a6a") + rect(28, 119, 4, 5, "#4a5a6a") + rect(35, 119, 4, 11, "#5a3a2a")
    panel(k, k.lin([(0, "#3f97dc"), (.6, "#a9d8f2"), (.86, "#e4f3f8")]), clouds(((140, 40, 1.3), (240, 34, 1.4), (100, 74, 1.1), (190, 84, 1.4), (270, 88, 1.2), (20, 60, .8), (120, 106, 1.2), (276, 14, .8))), treeline(60, 110, 128, 14, "#2f4f2a", 12), treeline(6, 20, 128, 12, "#2f4f2a", 5),
          path("M0 126 C100 122 200 126 300 125 L300 150 L0 150 Z", k.lin([(0, "#8cc04a"), (1, "#4f8a28")])), tower, house, palm(12, 96, 1.1), palm(66, 98, 1), palm(74, 106, .8), grass(6, 294, 146, 8, "#b4dc6a", 90, 4))
    finish(k, x0=79)
    k.over(lab(150.8, 136, "TYBEE ISLAND LIGHTHOUSE", 11, "#1c3f14", 155, "'Futura','Century Gothic',Arial,sans-serif", "500", opacity=.7))
    tag(k, "TYBEE ISLAND LIGHTHOUSE", 135.4, 11, "#ffffff", 155, "'Futura','Century Gothic',Arial,sans-serif", "500", 150.4)


@ga("Zoo Atlanta")
def zoo_atlanta(k):
    g1, g2, g3 = "#3f444c", "#6a6f78", "#23262c"
    gor = path("M12 146 L12 50 C20 42 24 40 26 40 L62 46 C70 56 72 72 69 88 C68 104 66 124 60 146 Z", g1) + path("M50 48 C64 52 70 68 68 90 C66 76 60 62 50 48 Z M14 62 C22 72 26 92 24 118 L14 118 Z", g3)
    gor += path("M14 34 C14 20 20 8 32 7 C44 6 52 14 54 24 C60 30 60 40 55 46 C50 56 38 60 28 56 C18 52 14 44 14 34 Z", g3) + path("M34 24 C40 19 50 20 53 25 C57 32 58 40 54 46 C49 53 40 54 36 49 C32 42 31 32 34 24 Z", g2)
    gor += path("M33 24 C38 18 50 19 54 25 C48 24 40 25 35 28 Z", g3) + ellipse(41, 30, 2, 1.6, "#15100c") + ellipse(50.4, 29.4, 1.7, 1.5, "#15100c") + circle(40.6, 29.6, .5, "#e8c08a") + circle(50, 29, .5, "#e8c08a")
    gor += path("M42 37 C44 34 50 34 52 37 C52 40 50 41 47 40.6 C44 41 42 40 42 37 Z", g3) + path("M39 46 C44 48.6 50 48.4 54 45", "none", stroke=g3, sw=1.4, cap="round") + ellipse(18, 32, 2.6, 4, g2)
    w, b = "#f4f1e8", "#1d1b30"
    pan = path("M6 146 L6 112 C12 104 20 100 30 100 C46 100 58 110 62 124 L64 146 Z", w) + path("M6 104 C16 106 28 112 34 122 C44 124 54 122 62 118 L68 126 C58 136 40 138 28 134 C16 128 8 122 6 118 Z", b) + path("M40 146 C42 138 52 132 62 134 C68 138 68 144 66 146 Z", b)
    pan += circle(15, 72, 6.4, b) + circle(38, 68, 6, b) + path("M8 88 C8 74 18 67 28 68 C38 69 45 76 46 86 C48 94 45 102 38 106 C28 112 14 110 9 102 C7 98 7 92 8 88 Z", w)
    pan += ellipse(19, 88, 4.6, 6, b, rotate=36) + ellipse(35.6, 85, 4, 5.4, b, rotate=-30) + circle(20.4, 87.4, 1.4, "#ffffff") + circle(35.6, 84.6, 1.3, "#ffffff") + ellipse(31, 95, 3.2, 2.2, b) + path("M31 97 L31.4 100 C34 103 38 102 40 100 M31.4 100 C28 103 25 102 23 100", "none", stroke=b, sw=1, cap="round")
    bam = path("M34 101 L76 128 M58 116 L78 98", "none", stroke="#4f8a3a", sw=1.8, cap="round") + "".join(g(path("M0 0 C4 -3 10 -3 15 0 C10 2 4 2 0 0 Z", "#4f9a4a"), x, y, rotate=a) for x, y, a in ((62, 119, -20), (68, 122, 40), (74, 126, 0), (70, 106, -70), (66, 110, 10), (76, 100, -40), (54, 114, 70)))
    leaf = lambda x, y, a, s, c: g(path("M0 0 C6 -4 16 -4 25 0 C16 3 6 3 0 0 Z", c), x, y, s, rotate=a)
    right = path("M288 146 C286 110 280 70 272 34 M276 146 C268 120 262 96 250 72", "none", stroke="#9fd0a8", sw=2) + "".join(leaf(*q) for q in ((272, 36, -150, 1.2, "#ffffff"), (272, 36, -30, 1, "#d8efd6"), (274, 44, 160, 1.3, "#c4e6c8"), (252, 76, -160, 1, "#8fc6cc"), (256, 84, 150, 1.1, "#6fb0bc"),
              (262, 96, -20, 1.1, "#7fbcc4"), (266, 104, 170, 1.4, "#5f9fb0"), (282, 80, -120, 1.2, "#a9d8b0"), (284, 96, 200, 1.2, "#8fc6cc"), (286, 112, -60, 1, "#c4e6c8"), (270, 118, 140, 1.2, "#7fbcc4"), (288, 60, -110, 1, "#ffffff")))
    frog = path("M270 30 C268 24 274 19 281 20 C288 21 292 25 292 29 C290 33 276 34 270 30 Z", "#8cc83c", stroke="#3f7a1a", sw=.8) + circle(277, 20, 2.4, "#d8402c") + circle(277, 20, .9, "#111111") + path("M271 29 C276 31 282 31 286 29 M280 32 L276 37 M288 31 L292 36", "none", stroke="#3f7a1a", sw=1.2, cap="round")
    panel(k, k.lin([(0, "#e4f3ea"), (.45, "#b4dfd2"), (1, "#7fc4b0")]), path("M60 122 C120 108 200 114 300 108 L300 150 L60 150 Z", "#a4cc6a"), right, gor, pan, bam, frog)
    k.over(rect(75, 116, 148, 22, "#8fbf80", 1, .55, stroke="#2c3a2c", sw=.9))
    finish(k)
    k.over(lab(150, 133, "ZOO ATLANTA", 15, "#4f7a5a", 131, SLAB, "800", stroke="#4f7a5a", sw=1.6), lab(149.4, 132.4, "ZOO ATLANTA", 15, "#ffffff", 131, SLAB, "800"))


@ga("Appalachian Trail Conservancy")
def appalachian_trail(k):
    sky = rect(0, 0, 300, 50, k.lin([(0, "#fbee62"), (.7, "#fffdf0")]))
    m = path("M0 24 L18 12 L34 24 L70 32 L120 26 L170 32 L214 20 L262 10 L300 20 L300 70 L0 70 Z", "#9fd4ee", stroke="#ffffff", sw=1.6) + path("M0 28 L16 24 L28 14 L46 26 L80 40 L130 34 L190 42 L236 36 L262 48 L300 40 L300 150 L0 150 Z", k.lin([(0, "#6fbce4"), (1, "#1f86c4")]), stroke="#ffffff", sw=1.4)
    m += path("M0 24 L28 12 L52 28 L78 40 L78 104 L0 104 Z", k.lin([(0, "#1f7ab8"), (1, "#4fa4d6", .2)])) + path("M70 118 C120 106 200 104 300 106 L300 150 L70 150 Z", "#2a86c4", stroke="#cfeafc", sw=1)
    cliff = path("M0 100 L18 104 L40 97 L62 95 L72 100 L64 112 L68 122 L58 134 L60 150 L0 150 Z", INK)
    man = path("M39 31 C44 30.6 46.6 34 45.4 38 L46.4 40.4 L44.6 41.4 C44 43.6 42 44.4 40 44 L39 46 C43 50 44 54 43.6 58 L52 60.6 L53.6 63.6 L51 65 L42 63.4 L41.4 70 L43.6 80 L49 90.6 L48.6 99 L52.6 100.4 L52 102 L44 102 L43.6 92 L36 82 L33.6 88 L30.6 97 L32 101 L25 104 L23.6 101 L27.6 86 L29 76 L30.4 66 L31.6 50 L35 45 C36 40 34 34 39 31 Z", INK)
    man += path("M20 40 C22 36 32 35 34 40 L34 60 C32 65 22 65 20 60 Z M18 46 L20 46 L20 56 L18 56 Z M22 33 L33 32 L33 36 L22 37 Z", INK) + path("M38 32.4 L48 34.6 L46 36 L38 35 Z", INK) + path("M51 60 L58 98", "none", stroke=INK, sw=1.6, cap="round")
    dia = path("M34.6 109 L49 124.6 L34.6 140 L20 124.6 Z", "#ffffff") + path("M34.6 112 L46.4 124.6 L34.6 137 L22.6 124.6 Z", "none", stroke=INK, sw=.5) + path("M29.4 129 L34.6 118 L39.8 129 M31.4 125.4 L38 125.4 M30 119 L39.4 119 M34.6 119 L34.6 131", "none", stroke=INK, sw=1.5)
    dia += "".join(lab(x, y, t, 2.8, INK, 14, SERIF, rotate=a) for x, y, t, a in ((25.8, 117.4, "APPALACHIAN", -47), (43.6, 117.4, "TRAIL", 47), (25.4, 133.4, "MAINE", 47), (44, 133.4, "GEORGIA", -47)))
    panel(k, "#7fc4e8", sky, m, cliff, man, dia)
    finish(k)
    tag(k, "appalachiantrail.org", 131.4, 15.4, INK, 158, SLAB, "500")


@ga("Georgia Beekeepers Association")
def beekeepers(k):
    rays = "".join(poly([(-10, 90), (300 * math.cos(math.radians(a)), 90 - 300 * math.sin(math.radians(a))), (300 * math.cos(math.radians(a + 9)), 90 - 300 * math.sin(math.radians(a + 9)))], "#ffffff", .22) for a in range(4, 90, 18))
    hexa = lambda x, y, r, c: poly([(round(x + r * math.cos(math.radians(60 * i)), 1), round(y + r * math.sin(math.radians(60 * i)), 1)) for i in range(6)], c)
    comb = "".join(hexa(x, y, 17.6, c) for x, y, c in ((264, 18, "#f8d27c"), (208, 50, "#f8c860"), (236, 34, "#f8c04a"), (236, 66, "#f8bd44"), (264, 50, "#f9b93a"), (264, 82, "#f8c04a"), (208, 82, "#f8cc6c"), (292, 34, "#f9d27c"), (236, 98, "#f8c65c"), (292, 98, "#f8ce74")))
    land = path("M60 100 C120 92 190 92 300 106 L300 150 L60 150 Z", "#5fb0d4") + path("M0 112 C40 100 90 108 140 116 C200 120 250 108 300 118 L300 150 L0 150 Z", "#4aa86a") + path("M0 124 C60 112 130 124 190 128 C240 130 270 124 300 128 L300 150 L0 150 Z", "#1f9a4c")
    bee = "".join(ellipse(x, y, 17, 9.6, "#fbf6e8", .92, rotate=r) + ellipse(x, y, 17, 9.6, "none", rotate=r).replace('fill="none"', 'fill="none" stroke="#6a5a3a" stroke-width=".9"') for x, y, r in ((20, 63, 14), (62, 65, -14)))
    bee += path("M8 60 L30 68 M12 68 L32 70 M74 62 L54 70 M70 70 L52 72", "none", stroke="#b0a078", sw=.6) + path("M41 76 C52 76 57 84 55 94 C53 104 47 112 42 115 C36 112 29 104 27.6 94 C26 84 31 76 41 76 Z", "#f8b82c", stroke=INK, sw=1)
    bee += "".join(path(d, INK) for d in ("M28 82 C36 85 47 85 54.6 82 L55.4 88 C47 91 36 91 27.4 88 Z", "M28 95 C36 98 47 98 55 95 L53 101 C47 103 36 103 30 101 Z", "M33 107 C38 109 45 109 50 107 L42 115.4 Z"))
    bee += ellipse(41.6, 67, 10.6, 10, INK) + ellipse(41.6, 66, 7.6, 6.4, "#5a4218") + circle(43, 52.4, 7.4, INK) + path("M40 47 C38 42 36 40 32.6 38 M46 47 C48 42 51 40 55 40", "none", stroke=INK, sw=1.4, cap="round") + circle(32.4, 38, 1.2, INK) + circle(55.2, 40, 1.2, INK)
    panel(k, k.lin([(0, "#f3cc48"), (.45, "#f8ecc0"), (.75, "#a9d0ec"), (1, "#7fb8e4")], x2=1, y2=.2), rays, comb, land)
    k.add(bee)
    finish(k, x0=78.6)
    tag(k, "SAVE THE HONEY BEE", 131.6, 10.6, "#ffffff", 146, SLAB, "700", 149.6)


@ga("Agriculture")
def agriculture(k):
    r = random.Random(1)
    rows = path("M0 72 C60 62 160 66 300 60 L300 150 L0 150 Z", "#9ab86a") + path("M76 78 C140 70 220 70 300 66 L300 124 L120 120 C100 104 84 90 76 78 Z", "#d9b48a")
    rows += "".join(path(f"M{80 + i * 4} {80 + i * 5} C{130 + i * 6} {72 + i * 5} {220 + i * 4} {74 + i * 5} 300 {68 + i * 7}", "none", stroke="#6fa05a" if i % 2 else "#a9774a", sw=2.4) for i in range(9))
    rows += path("M0 76 C30 70 60 72 90 84 C110 96 120 110 130 126 L0 130 Z", "#7fb04a") + path("M0 108 C80 116 180 120 300 118 L300 150 L0 150 Z", "#c99a72") + grass(6, 294, 144, 10, "#8a9a4a", 120, 4)
    barn = path("M18 72 L18 60 L28 51 L56 49 L68 60 L68 72 Z", "#b83a34") + path("M14 62 L27 50 L56 48 L70 61 L66 61 L55 51 L28 53 L17 63 Z", "#6a2a28") + path("M30 72 L30 59 L41 53 L52 59 L52 72 Z", "#d2504a", stroke="#7a1f1c", sw=.7) + rect(37, 63, 8, 9, "#7a1f1c") + path("M37 63 L45 72 M45 63 L37 72", "none", stroke="#f0c0b0", sw=.7) + rect(39, 56.6, 4, 3.6, "#3a1414")
    silo = rect(57, 42, 11, 24, "#aab0b8") + path("M57 42 C57 37 68 37 68 42 Z", "#8a929c") + path("M60 42 L60 66 M64 42 L64 66 M57 48 L68 48 M57 54 L68 54 M57 60 L68 60", "none", stroke="#7a828c", sw=.6)
    pines = "".join(path(f"M{x} {b} L{x} {b - h}", "none", stroke="#5a4030", sw=1.4) + "".join(ellipse(x + r.uniform(-3, 3), b - h + r.uniform(-3, 9), 4.6, 2.4, c) for _ in range(6)) for x, b, h, c in ((74, 78, 32, "#5a8a5a"), (80, 80, 26, "#6a9a62"), (12, 72, 18, "#5a8a5a"), (286, 66, 28, "#7aa87a"), (292, 66, 22, "#6a9a6a")))
    fence = "".join(path(f"M0 {y} C60 {y + 16} 110 {y + 26} 160 {y + 34} C210 {y + 40} 260 {y + 42} 300 {y + 44}", "none", stroke=c, sw=w) for y, c, w in ((80, "#6a4a34", 3), (79.4, "#b08a68", 1.4), (90, "#6a4a34", 3), (89.4, "#b08a68", 1.4))) + "".join(path(f"M{x} {y} L{x} {y + 24}", "none", stroke="#7a5a42", sw=3.6) + path(f"M{x - .8} {y} L{x - .8} {y + 24}", "none", stroke="#b8926e", sw=1) for x, y in ((9, 77), (31, 83), (54, 89), (232, 112), (262, 114), (288, 116)))
    panel(k, k.lin([(0, "#8cc8e8"), (.3, "#d9ecec"), (.45, "#fbe2a4")]), clouds(((90, 30, .9), (220, 34, 1.1)), "#ffffff", .5), treeline(80, 300, 66, 8, "#8ab08a", 44), rows, silo, barn, pines, fence)
    clover = "".join(g(path("M0 0 C-6 -3 -8 -9 -3.6 -11.4 C-1.6 -12.2 0 -11 0 -9.6 C0 -11 1.6 -12.2 3.6 -11.4 C8 -9 6 -3 0 0 Z", "#2c9a4a", stroke="#ffffff", sw=.5) + lab(0, -4.8, "H", 5, "#ffffff"), rotate=a) for a in (45, 135, 225, 315))
    k.add(circle(19.6, 123, 9.4, "#f4c62c", stroke="#2a5a8a", sw=1.2), circle(19.6, 123, 6.4, "none", stroke="#2a5a8a", sw=.7), path("M15 126 C18 121 21 121 24 126 Z", "#2a5a8a"), lab(19.6, 121.6, "FFA", 5, "#2a5a8a", 9, SANS, "800"),
          path("M41 123 C42 130 44 133 47 134", "none", stroke="#2c9a4a", sw=1.8), g(clover, 41, 122.6, .86))
    k.over(rect(75.6, 118, 148.6, 16.6, "#ffffff", 2.4))
    finish(k)
    county(k)


@ga("Alternative Fuel Vehicle")
def alternative_fuel(k):
    leaf = ("M0 40 C-1 30 -2 24 -4 20 C-12 24 -22 22 -26 16 C-22 16 -20 14 -20 12 C-28 10 -34 4 -36 -4 C-31 -3 -28 -4 -26 -6 C-32 -10 -34 -16 -33 -22 C-27 -18 -21 -16 -15 -16 C-17 -22 -17 -28 -14 -33 C-11 -30 -9 -29 -7 -29 "
            "C-6 -36 -3 -42 0 -46 C3 -42 6 -36 7 -29 C9 -29 11 -30 14 -33 C17 -28 17 -22 15 -16 C21 -16 27 -18 33 -22 C34 -16 32 -10 26 -6 C28 -4 31 -3 36 -4 C34 4 28 10 20 12 C20 14 22 16 26 16 C22 22 12 24 4 20 C6 26 6 32 7 38 Z")
    c = "#35b06c"
    panel(k, k.lin([(0, "#cfeedd"), (.5, "#eaf8f0"), (1, "#d8f1e2")], x2=1, y2=.6), g(path(leaf, "#c4e8d2"), 132, 70, 1.7, rotate=24), rect(PX0, 114, 288, 1.8, "#f2c21c"), bottom(k, k.lin([(0, "#5cc08c"), (1, "#8ad4ac")], x2=1, y2=0), 115.8))
    k.add(g(path(leaf, c), 43, 86, .84), path("M42 58 L43 58 C44 74 48 88 58 104 L50 107 C44 92 42 74 42 58 Z", "#eafaf0"), path("M42.8 62 L43.6 70 M44 75 L45.4 82 M46.4 87 L48.6 93.6 M50 97.6 L53 104", "none", stroke=c, sw=1.3))
    finish(k, mark="#2a6a48")
    tag(k, "ALTERNATIVE FUEL VEHICLE", 132.6, 11.2, "#ffffff", 160, SANS, "800")
