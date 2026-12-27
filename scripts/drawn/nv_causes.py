"""Nevada's cause, team, school and organization plates; the frame is in nv.py.
Team, school and sponsor marks are plain letters or generic shapes."""

import math

import insignia as ins
from fitted import fit
from greatlakes import INK, WHITE, ring, shield
from insignia import arc_text
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from nv import CON, HAND, MOD, SLABF, SQ, T, outline, plate


def farmer(k):
    c = "#6a645c"
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#dcd6b0"), (.4, "#c8ccb0"), (1, "#a8b098")])), path("M160 24L180 8L196 24ZM170 0L190 10L210 0Z", "#f0cc6a", opacity=.7), path("M10 48L52 22L74 34L110 16L150 44ZM180 46L226 16L250 32L272 22L300 38V48Z", "#8f9298"), path("M52 22L44 32L56 36L64 30ZM110 16L100 28L114 34L124 26ZM226 16L216 28L232 34L240 26Z", WHITE, opacity=.8), "".join(path(f"M{150 + (x - 150) * .4:.0f} 112L{x - 14} 150H{x + 14}Z", "#c4cab0") for x in range(60, 360, 44)))
    k.add(path("M0 90H84V96H0ZM0 106H84V112H0Z", c), path("M46 150V108L42 92C44 82 50 78 56 78C64 78 68 84 68 92L64 110L68 150H60L57 118L54 150Z", c), circle(56, 69, 6.5, c), path("M42 66C50 64 50 57 57 57C63 57 63 64 71 66C64 70 48 70 42 66Z", c), path("M46 90L38 94L40 98L52 94Z", c), path("M0 122C8 114 24 114 32 120L38 118L42 126L36 132L30 130V150H0Z", c), path("M8 6L20 9V14C20 20 16 23 12 25C8 23 4 20 4 14V9Z", "#3a6a3a"), lab(12, 17, "NDA", 6, WHITE, 13), lab(23, 13, "Nevada", 4.4, "#3a4a3a", 13, anchor="start"), lab(23, 18, "Department", 4.4, "#3a4a3a", 21, anchor="start"), lab(23, 23, "of Agriculture", 4.4, "#3a4a3a", 24, anchor="start"), circle(269, 133, 9, "#f0b82c", stroke="#1f3a7c", sw=1.4), lab(269, 135.6, "FFA", 7, "#1f3a7c", 13, SLABF, "800"))


D = "#2f2b28"
plate("Agriculture", "#c8ccb0", farmer, dict(fill=D, w=138, size=28, x=148, y=28, family=OLDSERIF, weight="700"), [T("AGRICULTURE", 12, 108, fill=D, x=147, y=131, family=OLDSERIF), T("PEOPLE GROW THINGS HERE!", 7.6, 136, fill=D, x=147, y=140, family=OLDSERIF)], dict(fill=D, pair="AG", n=3, x0=138, x1=242, px=(97, 122), y=47, h=64), bolts=False)


def cat_dog(k):
    k.add("".join(ellipse((i * 67) % 300, (i * 41) % 150, 30, 16, WHITE, .6) for i in range(20)))
    o, d = "#c8804a", "#2a211c"
    cat = path("M-26 -14L-30 -36L-14 -26C-6 -30 6 -30 14 -26L30 -36L26 -14C30 2 20 20 0 22C-20 20 -30 2 -26 -14Z", "#f4e8dc", stroke=d, sw=1.4, join="round") + path("M-28 -32L-14 -26L-22 -14ZM28 -32L14 -26L22 -14ZM-4 -28L0 -12L4 -28ZM-10 -26L-7 -16M10 -26L7 -16M-26 -4L-16 0M26 -4L16 0M-24 6L-15 5M24 6L15 5", o, stroke=o, sw=2) + "".join(ellipse(x, -4, 6, 4.6, "#e8b83a", None) + ellipse(x, -4, 1.6, 4.4, INK) for x in (-11, 11)) + path("M-4 6H4L0 10ZM0 10C0 15 -8 15 -9 11M0 10C0 15 8 15 9 11", "#c86a5a", stroke=d, sw=1.2) + path("M-10 10L-32 6M-10 12L-32 14M10 10L32 6M10 12L32 14", "none", stroke=d, sw=.7)
    dog = path("M-20 -20C-10 -30 10 -30 20 -20C32 -16 34 4 28 18C24 24 20 20 19 12C18 24 8 30 0 30C-8 30 -18 24 -19 12C-20 20 -24 24 -28 18C-34 4 -32 -16 -20 -20Z", "#ece4dc", stroke=d, sw=1.4) + path("M-24 -12C-30 0 -28 14 -25 18M24 -12C30 0 28 14 25 18M-12 -24L-14 -10M-4 -26L-6 -14M6 -26L5 -14M13 -24L14 -10M-14 14L-10 24M14 14L10 24M-20 -4L-22 8M20 -4L22 8", "none", stroke="#a8988c", sw=2.2, cap="round") + circle(-9, -3, 3.2, INK) + circle(9, -3, 3.2, INK) + ellipse(0, 7, 6, 4.4, INK) + path("M0 11V16C-4 20 -9 18 -10 15M0 16C4 20 9 18 10 15", "none", stroke=d, sw=1.4)
    k.add(g(cat, 47, 42, .92), g(dog, 47, 102, .92))


plate("Animal Appreciation", "#d4e6f6", cat_dog, dict(w=130, size=25, x=148, y=29, edge=INK, ew=.8), T("SPAY & NEUTER", 15, 132, fill=INK, x=148, y=140, family=OLDSERIF, weight="800"), dict(pair="SN", x0=122, x1=264, px=(91, 116), edge="#e8f2fa"), rim=True)


def big_ribbon(k, c, dk, words, ink):
    k.add(path("M86 -4C52 10 26 40 26 76C28 104 60 122 112 156H142C96 128 58 104 56 76C56 48 74 24 104 4L100 -4Z", c), path("M-6 96C24 92 72 76 110 34L118 46C84 92 30 112 -6 116Z", dk), g(lab(0, 0, words, 7.6, ink, 82, SANS, "700"), 53, 84, rotate=-31))


def pink(k):
    k.add(rect(0, 0, 100, 150, "#f8cfe0"), path("M100 0C70 30 60 60 60 80C64 104 90 130 120 150H90L0 150V0Z", "#f8cfe0"), rect(70, 0, 80, 150, k.lin([(0, "#ffffff", 0), (.7, WHITE), (1, WHITE)], 0, 0, 1, 0)))
    big_ribbon(k, "#ef6fa8", "#e4458c", "NEVADA HEALTH CENTERS", "#2a1420")


plate("Breast Cancer Awareness", WHITE, pink, dict(fill=INK, w=153, size=28, y=30, x=149, family="'Futura','Avenir Next',sans-serif", weight="700"), T("EARLY DETECTION SAVES LIVES", 9.6, 158, fill="#e4458c", x=149, y=139, family=SANS, weight="800", edge="#7a1c4a", ew=.5), dict(fill=INK, pair="PK", n=3, x0=138, x1=244, px=(104, 126)), rim=True)


def rex(k):
    k.add(rect(0, 0, 96, 150, "#f0a02c"), rect(56, 0, 60, 150, k.lin([(0, WHITE, 0), (1, WHITE)], 0, 0, 1, 0)))
    big_ribbon(k, "#e0b42c", "#c8941c", "Make Childhood Cancer Extinct", "#2a1c08")
    c = "#c8b494"
    k.add(path("M170 58C172 46 184 36 200 34C210 28 224 28 234 34C252 38 268 50 280 68L300 96V150H214C206 136 206 122 212 110C204 112 194 112 186 108L172 98L176 92L196 96C204 96 210 92 212 86L198 80L186 76L172 72Z", "#f6efe4", stroke=c, sw=1.8, join="round"), path("M176 50C182 46 188 46 192 50M206 40C212 38 218 40 220 45M212 86C220 84 224 78 224 70M212 110C222 104 230 94 232 82M236 44C248 52 258 66 262 84M246 62C254 76 256 92 252 110M268 78C274 92 276 108 272 124M226 116C236 122 240 134 238 148M250 124C258 130 260 140 258 150M216 128L204 134L198 130M216 138L206 144L200 141", "none", stroke=c, sw=1.4), path("M206 46L216 44L214 51L207 52Z", c), "".join(path(f"M{x} {y}l2.5 7l3 -6.4Z", WHITE, stroke=c, sw=1) for x, y in ((174, 72.5), (181, 74), (188, 76), (195, 78.5), (202, 81))), "".join(path(f"M{x} {y}l2.5 -6l2.5 6.5Z", WHITE, stroke=c, sw=1) for x, y in ((177, 93), (184, 94.5), (191, 95.5), (198, 96))))


plate("Childhood Cancer", WHITE, rex, dict(fill=INK, w=154, size=28, y=30, x=149, family="'Futura','Avenir Next',sans-serif", weight="700"), T("CURE CHILDHOOD CANCER", 10.4, 144, fill=INK, x=151, y=138, family=MOD, weight="700"), dict(fill=INK, pair="AC", x0=129, x1=268, px=(98, 121)))


def child_art(k):
    b, y, r = "#8fc4e8", "#f4d83a", "#d8283a"
    k.add(rect(6, 6, 288, 138, WHITE), "".join(line(6 + i * 14, 6, i * 14 - 28, 46, b, 1.8) for i in range(1, 24)), "".join(line(6 + i * 18, 40 + i % 3 * 5, 26 + i * 18, 66, b, 1.6) for i in range(16)))
    k.add(path("M6 92L30 60L52 84L80 52L112 92L146 66L182 100L216 74L250 98L276 80L294 92V144H6Z", "#fbf0b0", stroke=y, sw=2.6), "".join(path(f"M{10 + i * 16} {106 + i % 3 * 6}L{24 + i * 16} {88 + i % 4 * 7}M{8 + i * 16} {126 + i % 2 * 6}L{26 + i * 16} {110 + i % 3 * 5}M{12 + i * 16} 143L{26 + i * 16} {130 + i % 3 * 3}", "none", stroke=y, sw=2) for i in range(18)))
    k.add(circle(28, 28, 13, "#f48a94", stroke=r, sw=2.6), "".join(line(18 + i * 5, 20, 20 + i * 5, 38, r, 1.6) for i in range(5)), path("M44 28C56 18 70 26 84 24C98 22 100 34 88 36C74 38 58 44 46 38Z", "#fbe06a", stroke="#e8a83a", sw=2), path("M42 140C44 122 40 112 32 104M42 124C50 114 56 112 62 104M43 138H53", "none", stroke=r, sw=5, cap="round"), "".join(line(x, yy, x + 11 * math.cos(a), yy + 11 * math.sin(a), "#4aa84a", 3) for x, yy in ((31, 102), (63, 102), (45, 90)) for a in (-2.6, -2.1, -1.57, -1.04, -.5)), line(43, 112, 45, 92, r, 3.6))
    k.add(path("M196 140C200 118 214 112 222 122C228 112 240 116 242 128L250 140Z", "#f48a94", stroke=r, sw=2.2), path("M246 142L256 108L266 100L278 108L290 98L292 118L284 128L286 142H276L272 130L262 132L258 142Z", "#5ac0a0", stroke=r, sw=2.2, join="round"), path("M258 112L264 128M268 106L274 128M280 110L282 126", "none", stroke=r, sw=2.4), circle(284, 108, 1.8, INK), rect(5, 5, 290, 140, "none", stroke="#f4d86a", sw=5, rx=7))


plate("Children in the Arts", WHITE, child_art, dict(fill=INK, w=104, size=28, x=152, y=33, family=HAND, weight="700", edge=WHITE, ew=2.4), T("RICH IN ART", 18, 110, fill=INK, x=149, y=138, family=HAND, edge=WHITE, ew=2.4), dict(fill=INK, pair="AR", x0=122, x1=268, px=(88, 113), edge=WHITE, ew=1.4))


def sunstone(k):
    r, y, t = "#c8302a", "#f4e4b0", "#3a8a94"
    o = circle(0, 0, 60, r, stroke="#5a1a14", sw=1.6)
    for n, r0, r1, c in ((36, 53, 58.5, y), (24, 44, 52, t), (28, 36, 43, y)):
        o += "".join(g(path(f"M-2.5 {-r1}H2.5L1.800 {-r0}H-1.8Z", c, stroke="#5a1a14", sw=.5), rotate=i * 360 / n) for i in range(n))
    o += "".join(g(path("M0 -56L7 -36H-7Z", "#e8782c", stroke="#5a1a14", sw=1) + circle(0, -42, 2, y), rotate=a) for a in range(0, 360, 45)) + circle(0, 0, 35, "#e04a34", stroke="#5a1a14", sw=1.4) + "".join(g(rect(-8, -32, 16, 14, y, 2, stroke="#5a1a14", sw=1) + circle(0, -25, 4, t, stroke="#5a1a14", sw=.8), rotate=a) for a in (45, 135, 225, 315)) + circle(0, 0, 17, "#f0a03a", stroke="#5a1a14", sw=1.4) + circle(-6, -3, 3.2, WHITE, stroke="#5a1a14", sw=.8) + circle(6, -3, 3.2, WHITE, stroke="#5a1a14", sw=.8) + circle(-6, -3, 1.2, INK) + circle(6, -3, 1.2, INK) + path("M0 -4L-3 4H3ZM-7 8H7L4 13H-4Z", r, stroke="#5a1a14", sw=.8)
    k.add(g(o, 36, 76))


plate("Citizenship Project", "#fefefe", sunstone, dict(fill="#2a4ab4", w=138, size=33, x=150, y=34, family="'Marker Felt','Brush Script MT',cursive", weight="700"), T("CITIZENSHIP PROJECT", 9.8, 124, fill="#2a3a94", x=166, y=137, family=SANS, weight="800"), dict(fill="#1f4aa0", pair="CP", x0=132, x1=270, px=(104, 127), edge=WHITE))
BLOCK = (("#c8a02c", 34), ("#f4909c", 36), ("#e0242c", 32), ("#c8a02c", 36), (WHITE, 34), ("#4a2a8c", 38), (WHITE, 34), ("#4a2a8c", 28), ("#e0c82c", 28))
FOOT9 = ((INK, 30), ("#1f9a4a", 38), (WHITE, 34), ("#4a1f6c", 38), ("#e0242c", 34), (WHITE, 34), ("#5a2a9c", 34), ("#e0c82c", 30), ("#6a4420", 28))


def nine(k):
    for y, h, row in ((0, 42, BLOCK), (117, 33, FOOT9)):
        x = 0
        for c, w in row:
            k.add(rect(x, y, w + .6, h, c))
            x += w
    k.add("".join(path(f"M{6 + 24 * math.cos(math.radians(a - 4)):.1f} {109 + 24 * math.sin(math.radians(a - 4)):.1f}L{6 + 60 * math.cos(math.radians(a)):.1f} {109 + 60 * math.sin(math.radians(a)):.1f}L{6 + 24 * math.cos(math.radians(a + 4)):.1f} {109 + 24 * math.sin(math.radians(a + 4)):.1f}Z", WHITE, stroke=INK, sw=1) for a in range(-90, 4, 11)), path("M6 85A24 24 0 0 1 30 109", "none", stroke=INK, sw=1.2), rect(0, 109, 70, 6, INK), lab(35, 113.6, "National Pan-Hellenic Council", 4.6, WHITE, 64, SANS, "600"))


plate("Divine Nine", "#fefefe", nine, dict(fill=INK, w=145, size=29, y=31, x=151, weight="700", edge=WHITE, ew=3), T("DIVINE NINE", 21, 168, fill=INK, x=149, y=141, family=OLDSERIF, weight="600", edge=WHITE, ew=3), dict(fill=INK, pair="PS", n=3, x0=138, x1=242, px=(100, 122), y=47, h=64), bolts=False)


def strong(k):
    k.add(path("M50 116C28 98 10 84 12 64C14 50 34 46 50 60C66 46 86 50 88 64C90 84 72 98 50 116Z", INK, stroke="#c8a86a", sw=4), path("M50 116C28 98 10 84 12 64C14 50 34 46 50 60C66 46 86 50 88 64C90 84 72 98 50 116Z", "none", stroke=WHITE, sw=1.4), "".join(circle(16 + i * 17, 66, 9, WHITE, stroke=INK, sw=1.2) + lab(16 + i * 17, 71.6, ch, 15, INK, 10, SANS, "800") for i, ch in enumerate("VEGAS")), lab(50, 92, "Strong", 17, "#e8c88a", 38, "'Snell Roundhand','Brush Script MT',cursive"), star(27, 46, 13, "#c8a86a", .16, points=8, stroke=WHITE, sw=1.4), star(27, 46, 11, "#d8bc84", .16, points=8))


plate("Forever Strong", [(0, "#b8965a"), (.45, "#ffffff"), (.6, "#ffffff"), (1, "#a8844a")], strong, dict(fill=INK, w=138, size=28, y=32, x=152, weight="900"), T("FOREVER STRONG", 11.5, 125, fill=INK, x=150, y=137, family=SANS, weight="900"), dict(fill=INK, pair="FS", n=3, x0=142, x1=248, px=(100, 122), y=50, h=62))


def metro(k):
    k.add(rect(0, 53, 300, 40, "#3450b8"))
    gd, d = "#d8b04a", "#5a4010"
    k.add(poly([(51 + (38 if i % 2 == 0 else 24) * math.cos(math.radians(-90 + i * 180 / 7)), 76 + (38 if i % 2 == 0 else 24) * math.sin(math.radians(-90 + i * 180 / 7))) for i in range(14)], gd, stroke=d, sw=1.4), "".join(circle(51 + 38 * math.cos(math.radians(-90 + i * 360 / 7)), 76 + 38 * math.sin(math.radians(-90 + i * 360 / 7)), 3, "#f0d080", stroke=d, sw=.6) for i in range(7)), circle(51, 76, 22, "#1c2a5c", stroke="#f0d080", sw=1.4), circle(51, 76, 13, "#8fc4e4", stroke="#f0d080", sw=1), path("M39 80L46 72L52 77L58 70L63 80Z", "#a86a3a"), path("M38.400 80H63.6A13 13 0 0 1 38.4 80Z", "#5a8a4a"), rect(47, 66, 3, 14, "#f0e8d0"), rect(52, 68, 3, 12, "#e8d8b0"), arc_text("METROPOLITAN", 15.4, 0, 5.4, "#f0d080", span=180, cx=51, cy=76, family=SANS), arc_text("POLICE", 15.4, 180, 5.4, "#f0d080", span=80, inside=True, cx=51, cy=76, family=SANS), arc_text("FOUNDATION", 38, 0, 6, "#e8d8b0", span=70, cx=51, cy=84, family=SANS))


plate("Friends of Las Vegas Metro PD", "#121318", metro, dict(fill=WHITE, w=143, size=26, x=149, family=MOD, weight="800"), T("Supporting our Heroes", 13, 162, fill=WHITE, x=149, y=138, family=MOD, weight="700"), dict(fill=WHITE, pair="PD", x0=134, x1=262, px=(107, 130)))


def hotrod(k):
    k.add(rect(0, 122, 300, 28, "#ec1c94"), path("M14 30C18 24 28 20 38 20C50 20 58 24 66 28L82 30", "none", stroke="#d8d8dc", sw=1.6), lab(46, 42, "HOT AUGUST NIGHTS", 9, "#ec1c94", 64, CON, "800"), lab(46, 49, "RENO · SPARKS", 4.8, WHITE, 34, SANS, "600"))
    k.add("".join(path(f"M{x} {y}C{x - 6} {y - 10} {x + 4} {y - 14} {x + 2} {y - 22}C{x + 10} {y - 16} {x + 12} {y - 6} {x + 8} {y}Z", c) for x, y, c in ((22, 80, "#f07a1c"), (30, 74, "#f8b82c"), (60, 74, "#f07a1c"), (68, 80, "#f8b82c"), (76, 86, "#f07a1c"), (14, 88, "#f07a1c"))))
    b, d = "#6a94b8", "#0f141a"
    k.add(ellipse(14, 106, 9, 16, d), ellipse(82, 106, 9, 16, d), ellipse(14, 106, 4, 9, "#8a9098"), ellipse(82, 106, 4, 9, "#8a9098"), path("M22 96C22 82 30 76 48 74C66 76 74 82 74 96L70 116H26Z", b, stroke=d, sw=1.6), path("M30 76L36 62H60L66 76C56 72 40 72 30 76Z", "#24384a", stroke="#c8d4dc", sw=1.4), path("M36 84C40 78 56 78 60 84L57 120H39Z", "#d8dee4", stroke=d, sw=1.4), "".join(line(41 + i * 3.5, 83, 42 + i * 3, 117, "#4a5560", 1.2) for i in range(5)), "".join(circle(x, 96, 6, "#f4f0dc", stroke="#8a9098", sw=1.6) for x in (27, 69)), path("M20 120H76", "none", stroke="#c8d0d8", sw=3.4, cap="round"))


P = "#ec1c94"
plate("Hot August Nights", "#17171a", hotrod, dict(fill=P, w=120, size=26, x=149, y=30, family=SANS, weight="900"), [T("CELEBRATING AMERICA'S LOVE AFFAIR", 7.4, 152, fill=INK, x=150, y=131.5, family=SANS, weight="600"), T("WITH CARS AND ROCK N' ROLL", 7.4, 122, fill=INK, x=150, y=140, family=SANS, weight="600")], dict(fill=WHITE, pair="RS", x0=134, x1=264, px=(108, 130), y=46, h=64))
COL = ("#d8302c", "#1f5ab4", "#2f9a4a", "#7a3a9c", "#e8782c")


def crayon(k, body, x0, x1, y, size):
    n = len(body)
    k.over("".join(lab(x0 + (x1 - x0) * (i + .5) / n, y, ch, size, COL[(i * 3) % 5], None, HAND, "700") for i, ch in enumerate(body) if ch != " "))


def prints(k):
    gr = "#1f9a4a"
    for x, y, r, f in ((24, 86, -22, 1), (52, 74, 8, -1)):
        k.add(g(path("M-11 14C-14 4 -13 -4 -8 -6C-2 -9 6 -9 11 -5C15 2 13 14 6 18C0 20 -8 20 -11 14Z", gr) + "".join(g(ellipse(0, -15, 2.9, 8.5, gr), sx, sy, rotate=a) for sx, sy, a in ((-8, -2, -20), (-2, -5, -6), (4, -5, 7), (9, -1, 22))) + g(ellipse(0, -11, 3.2, 8.5, gr), 9, 9, rotate=66), x, y, .8 * f, .8, rotate=r))
    crayon(k, "Protect Nevada's Children", 66, 232, 42, 12.5)
    crayon(k, "Children's Fund", 80, 210, 140, 18)


plate("Missing and Exploited Children", "#fefefe", prints, dict(w=127, size=25, x=149, y=30), num=dict(pair="MX", x0=122, x1=262, px=(74, 98), y=49, h=64))


def courthouse(k):
    s, d = "#c89a5a", "#3a2814"
    k.add(rect(0, 0, 100, 150, k.lin([(0, "#16181f"), (1, "#050506")])), path("M0 52L78 60V112L0 118Z", s), path("M0 46L80 56V62L0 54Z", "#e8c48a"), "".join(rect(6 + i * 12, 66 + i * 1.1, 7, 18, "#fbe08a", stroke=d, sw=.8) + rect(6 + i * 12, 90 + i * .4, 7, 14, "#f8c85a", stroke=d, sw=.8) for i in range(6)), "".join(rect(2.5 + i * 12, 58 + i * 1.2, 3, 50, "#dcb074") for i in range(7)), path("M30 118V98H48V117Z", "#fbe8b0", stroke=d, sw=1), "".join(rect(x, 96, 5, 14, "#a8202c") for x in (22, 52)), path("M0 118L80 112L100 120V150H0Z", "#2a1f16"), "".join(ellipse(10 + i * 16, 124 + i % 3 * 5, 9, 1.2, "#f8b84a", .6) for i in range(6)), rect(60, 0, 44, 150, k.lin([(0, "#050506", 0), (1, "#050506")], 0, 0, 1, 0)), line(54, 34, 54, 56, "#8a8a8c", 1), path("M54 34L64 37L54 41Z", "#c8202c"))


plate("Mob Museum", "#050506", courthouse, dict(fill=WHITE, w=158, size=29, x=151, y=31, family=MOD, weight="800"), T("THE MOB MUSEUM", 11, 107, fill=WHITE, x=151, y=139, family=MOD, weight="800"), dict(fill=WHITE, pair="MM", n=3, x0=138, x1=240, px=(98, 122), y=47, h=64), bolts=False)


def scorpion(k):
    c, b = "#c89a34", "#2f2e33"
    tail = "M30 78C18 72 14 56 24 46C32 40 44 42 46 50"
    k.add(path(tail, "none", stroke=c, sw=8.5, cap="round"), path("M42 48L54 56L48 44Z", c), path("M20 52L28 56M17 62L26 63M21 72L28 68M32 41L34 50", "none", stroke=b, sw=1.6), path("M24 92C24 82 36 78 48 80C60 80 68 86 68 94C64 104 54 108 46 108C34 108 26 102 24 92Z", c), path("M26 96C14 92 12 104 18 110C20 104 24 104 28 104ZM66 96C80 92 82 104 76 112C74 104 70 104 64 104Z", c, stroke=b, sw=1), path("M30 104L24 118L30 122M40 108L36 122M54 108L58 122M62 104L70 118L64 122", "none", stroke=c, sw=3, cap="round"), g(lab(0, 0, "NSU", 27, c, 58, SANS, "900", style="italic", stroke=b, sw=4), 58, 90, rotate=14), g(lab(0, 0, "NSU", 27, "#e8b84a", 58, SANS, "900", style="italic"), 58, 90, rotate=14))


plate("Nevada State University", "#2f2e33", scorpion, dict(fill="#c89a34", w=145, size=27, x=149, y=30, family="'Gill Sans','Optima',sans-serif", weight="800"), T("NEVADA STATE UNIVERSITY", 10.6, 165, fill="#c89a34", x=151, y=138, family=SANS, weight="700", style="italic"), dict(fill=WHITE, pair="SU", n=3, x0=138, x1=242, px=(98, 122), y=48, h=64), bolts=False)


def atom(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#e0303a"), (.35, "#f4b8bc"), (.7, "#f0e4ee"), (1, "#f0e8f2")], 0, 0, 1, 0)), path("M0 150V60C40 80 80 110 120 150Z", "#2a4ab4", opacity=.75), rect(0, 124, 170, 26, k.lin([(0, "#2a3a9c"), (1, "#2a3a9c", 0)], 0, 0, 1, 0)), outline(48, 74, 108, "#f0d88a", stroke="#c8a84a", sw=1.2), "".join(g(path("M-42 0A42 14 0 1 0 42 0A42 14 0 1 0 -42 0Z", "none", stroke=c, sw=2.6), 48, 78, rotate=a) for a, c in ((0, "#e8703a"), (60, "#6ab04a"), (-60, "#b07ac0"))), circle(48, 78, 4.5, "#d8202c"), "".join(circle(x, y, 3.4, "#d8202c", stroke="#7a1018", sw=.6) for x, y in ((18, 70), (70, 58), (74, 92))))


plate("Nevada Test Site", "#f0e4ee", atom, dict(fill=WHITE, w=122, size=27, x=150, y=32, weight="700", edge="#4a2a5c", ew=2.2), [T("NEVADA TEST SITE", 13, 160, fill=WHITE, x=149, y=134, weight="700", edge="#8a1c2c", ew=2.2), T("ATOMIC TESTING MUSEUM", 6.5, 160, fill="#8a1c2c", x=149, y=141, weight="700", edge=WHITE, ew=1)], dict(fill=INK, pair="AT", x0=132, x1=276, px=(103, 126), edge="#f4ecf4"), rim=True)
plate("NV C.A.S.A.", "#fefefe", path("M50 76C36 66 28 58 30 48C33 40 44 40 50 49C56 40 67 40 70 48C72 58 64 66 50 76Z", "none", stroke="#d8302c", sw=4.6) + circle(50, 60, 5, "#1f3a7c") + path("M34 58L50 70L66 58L56 76L68 96L62 97L50 82L38 97L32 96L44 76Z", "#1f3a7c") + lab(50, 112, "CASA", 17, "#1f3a7c", 52, "'Optima','Gill Sans',sans-serif", "600", ls=1) + lab(50, 119, "Court Appointed Special Advocates", 4.2, "#1f3a7c", 72, SANS, "600"), dict(fill="#1f4a8c", w=140, size=25, x=149, y=29, edge="#8a7a6a", ew=.8), T("www.NVCASA.org", 12, 114, fill="#1f3a7c", x=149, y=138, family=SANS), dict(fill="#1f4a8c", pair="NC", n=3, x0=138, x1=242, px=(97, 121), y=47, h=64), bolts=False)


def mosaic(k):
    c = k.id("h")
    k.defs.append(f'<clipPath id="{c}"><path d="M-22 60C-12 24 14 34 22 46C36 28 68 32 74 58C78 86 48 110 24 134C0 112 -26 90 -22 60Z"/></clipPath>')
    cs = ("#e8442c", "#f08a2c", "#f4c83a", "#6ab84a", "#2fa8b0", "#3a6ac8", "#7a4ab8", "#c84a9c")
    k.add(f'<g clip-path="url(#{c})">' + "".join(rect(i * 10 - 4 + (j % 2) * 5, 30 + j * 7, 10.5, 7.5, cs[int((i * 1.3 + j * .7 + (i * j) % 3) % 8)], opacity=.92, stroke="#2a2a3a", sw=.3) for i in range(-2, 9) for j in range(16)) + "</g>", path("M0 38C10 34 18 40 22 46C36 28 68 32 74 58C78 86 48 110 24 134L0 113", "none", stroke=INK, sw=3))
    k.add(lab(131, 139, "L", 17, INK, None, SANS, "900"), circle(143, 133, 5, "none", stroke=INK, sw=3), path("M150 126L156 139L162 124", "none", stroke=INK, sw=3, join="round"), circle(156, 121, 2.6, INK), path("M150 126C154 128 158 128 163 122", "none", stroke=INK, sw=2), lab(169, 139, "E", 17, INK, None, SANS, "900"))


plate("Opportunity Village", "#fefefe", mosaic, dict(fill=INK, w=122, size=27, x=148, y=32, family="'Gill Sans','Optima',sans-serif", weight="700"), num=dict(fill=INK, pair="XX", x0=132, x1=260, px=(106, 127), y=48, h=64))


def donor(k):
    gr = "#14785a"
    k.add(circle(47, 78, 33, WHITE, stroke=gr, sw=2.6), fit("motifs.heart", 47, 70, w=42, c="#d8302c"), path("M28 98C44 90 62 72 70 58L78 66C68 82 52 98 36 106ZM40 84C50 96 62 104 74 106L68 114C54 108 42 98 34 90Z", gr), arc_text("DONATE", 25, 236, 7.5, gr, span=66, inside=True, cx=47, cy=78, family=SANS), arc_text("LIFE", 25, 152, 7.5, gr, span=36, inside=True, cx=47, cy=78, family=SANS))


G = "#14785a"
plate("Organ Donor", "#fefefe", donor, dict(fill=G, w=132, size=28, x=147, y=32, family="'Optima','Gill Sans',sans-serif", weight="700"), T("Be An Organ Donor !", 13, 151, fill=G, x=146, y=138, family=SANS, weight="700"), dict(fill=G, pair="DL", x0=122, x1=268, px=(93, 116)))


def pirate_shield(k):
    k.add(shield(52, 78, 60, 72, "#0a0a0b", "#d0d2d6", 2.6, lab(0, -18, "RAIDERS", 9, "#d0d2d6", 46, SANS, "800") + path("M-34 26L26 -10M34 26L-26 -10", "none", stroke="#d0d2d6", sw=2.4) + path("M-15 -2C-15 -16 15 -16 15 -2V4H-15Z", "#c4c6ca", stroke=INK, sw=1) + rect(-2.5, -13, 5, 17, "#4a4c52") + path("M-12 4H12V14C12 22 6 27 0 28C-6 27 -12 22 -12 14Z", "#e4e6ea", stroke=INK, sw=1) + path("M-12 5L10 5L10 8L4 12L-2 8L-12 8Z", INK) + circle(-6, 11, 1.6, INK) + path("M-5 19H5M0 11V16H3M-15 0V20M15 0V20M-15 20L-6 25M15 20L6 25", "none", stroke=INK, sw=1.4)))


SV = "#c8cace"
plate("Las Vegas Raiders", "#060607", pirate_shield, dict(fill=SV, w=142, size=28, x=149, y=32, family=MOD, weight="900"), T("COMMITMENT TO EXCELLENCE", 10, 160, fill=SV, x=150, y=138, family=MOD, weight="800"), dict(fill=WHITE, pair="AL", x0=134, x1=262, px=(107, 130)))
plate("Roseman University", "#333237", path("M46 112C28 100 12 82 12 64C13 48 32 42 44 58C52 46 66 42 80 48C70 46 56 52 46 66C38 50 20 52 18 66C20 82 32 98 46 112Z", WHITE), dict(fill=WHITE, w=165, size=29, x=152, y=30, family=MOD, weight="800"), T("HEALING WITH HEART", 13, 150, fill=WHITE, x=151, y=139, family=MOD, weight="400"), dict(fill=WHITE, pair="RU", n=3, x0=138, x1=242, px=(99, 122), y=48, h=66), bolts=False)


def stem(k):
    gr, o, b = "#5aa83a", "#e0582c", "#1f8ac0"
    gear = "".join(g(rect(-2, -10.5, 4, 5, o), rotate=a) for a in range(0, 360, 45)) + circle(0, 0, 8, o) + circle(0, 0, 3.4, WHITE)
    k.add("".join(g(path("M-13 0A13 5 0 1 0 13 0A13 5 0 1 0 -13 0Z", "none", stroke=b, sw=1.8), 24, 56, rotate=a) for a in (20, 80, 140)), circle(24, 56, 2.4, b), path("M8 88H22M8 95H24M8 102H26M12 88V80M18 88V82", "none", stroke="#e0902c", sw=1.8), "".join(circle(x, y, 2, "#e0902c") for x, y in ((8, 88), (8, 95), (8, 102), (12, 79), (18, 81))), circle(76, 46, 2.2, o), circle(76, 58, 2.2, o), line(69, 52, 83, 52, o, 2.6), g(gear, 82, 104, 1.05), g(gear, 68, 112, .6), circle(50, 78, 28, gr), g(lab(0, 0, "STEM", 27, WHITE, 62, SANS, "900", stroke="#2f6a1c", sw=2.4), 52, 86, rotate=-14))
    k.over("".join(circle(x, 133, 10.5, c) + lab(x, 138, ch, 14, ("#fff", "#3a8a2c", "#fff", "#fff")[i], 9, SANS, "800") for i, (x, ch, c) in enumerate(((102, "S", o), (133, "T", WHITE), (164, "E", "#f0a02c"), (195, "M", "#2f9ad0")))))


plate("STEM Education", [(0, "#8ac04a"), (.25, "#8ac04a"), (.5, "#ffffff"), (.62, "#ffffff"), (.85, "#8ac04a"), (1, "#8ac04a")], stem, dict(w=127, size=27, x=152, y=33, family=SANS, weight="800"), num=dict(pair="PI", n=3, x0=134, x1=240, px=(98, 120), y=49, h=64))
UF = "#d0202c"
plate("Ultimate Fighting Champion", "#050506", lab(51, 90, "UFC", 32, UF, 76, SQ, "900", style="italic", stroke=UF, sw=1.6), dict(fill="#a8aab0", w=145, size=28, x=150, y=31, family=SQ, weight="700"), [T("HOME OF", 15, 56, fill="#a8aab0", x=125, y=138, family=CON, weight="600"), T("UFC", 16, 40, fill=UF, x=181, y=138.5, family=SQ, weight="900", style="italic")], dict(fill=WHITE, pair="HW", x0=134, x1=262, px=(103, 128)))


def rebels(k):
    k.add(rect(0, 0, 300, 41, "#c8202c"), path("M8 42H292", "none", stroke=INK, sw=1.4))
    r = "#c8202c"
    k.add("".join(g(lab(0, 0, ch, 34, r, w, SLABF, "900", stroke=INK, sw=2.8) + lab(0, 0, ch, 34, r, w, SLABF, "900"), x, y, rotate=a) for ch, x, y, a, w in (("U", 22, 98, -8, 21), ("N", 42, 95, -3, 21), ("L", 61, 95, 3, 17), ("V", 79, 98, 8, 20))), path("M12 108C30 100 70 100 90 108", "none", stroke=INK, sw=2.2))


plate("UNLV", "#fefefe", rebels, dict(fill=WHITE, w=130, size=29, x=152, y=33, family=OLDSERIF, weight="800", edge=INK, ew=2), T("Go Rebels!", 20, 162, fill="#c8202c", x=151, y=141, family=SANS, weight="900", edge=INK, ew=.8), dict(fill=INK, x0=104, x1=274, n=5, y=48, h=66))


def pack(k):
    n = "#12306c"
    k.add("".join(g(lab(0, 0, ch, 17, n, 13, SLABF, "900"), 12 + i * 15, 66 - 6 * math.sin(math.pi * (i + .3) / 5.6), rotate=(-14, -8, -3, 3, 8, 14)[i]) for i, ch in enumerate("NEVADA")), path("M10 82L30 72L40 74L50 66L52 73L64 76L78 86L76 91L66 90L60 95L50 95L42 102L40 94L30 100L32 91L20 94L26 86Z", n), path("M52 80L60 82L55 84ZM62 89L74 88M34 82L44 80M30 88L42 86", WHITE, stroke=WHITE, sw=1.2), lab(49, 114, "Wolf Pack", 12.5, n, 62, SANS, "700"))


N = "#12306c"
plate("University of Nevada, Reno", [(0, "#dfe3ea"), (.5, "#f8f9fb"), (1, "#dfe3ea")], pack, dict(fill=N, w=140, size=28, x=150, y=33), T("GO PACK!", 19, 110, fill=N, x=148, y=140, family=SLABF, weight="800"), dict(fill=N, x0=102, x1=272, n=5, y=48, h=66), rim=True)


def knight(k):
    gd, dk = "#b4975a", "#2f3338"
    k.add(path("M20 46L51 36L82 46V88C80 102 66 110 51 118C36 110 22 102 20 88Z", "#0a0a0b", stroke=gd, sw=3), path("M51 44C68 46 76 58 74 74L70 96L56 108V84L66 74V68L51 76L36 68V74L46 84V108L32 96L28 74C26 58 34 46 51 44Z", dk, stroke=gd, sw=1.2), path("M51 44C68 46 76 58 74 74L70 96L56 108V84L66 74V68L51 76Z", gd), path("M47 84L51 110L55 84L51 78Z", "#0a0a0b"))
    k.over("".join(star(x, 133, 8, c, .2, points=8, stroke=c2, sw=.5) for x, c, c2 in ((85, "#c8202c", gd), (214, "#c8202c", gd))))


V = "#b4975a"
plate("Vegas Golden Knights", "#070708", knight, dict(fill=V, w=137, size=28, x=151, y=32, family="'Optima','Gill Sans',sans-serif", weight="700"), T("VEGAS BORN", 14, 90, fill=V, x=150, y=138, family=CON, weight="800"), dict(fill=WHITE, pair="GK", x0=134, x1=262, px=(107, 130), y=48, h=64))


def engine(k):
    o, d = "#e0702c", "#17110f"
    k.add(rect(0, 78, 300, 72, k.lin([(0, "#ffffff"), (1, "#f09a4a")])), rect(84, 74, 216, 2.4, "#8a8a8c"), path("M8 64C2 52 12 40 22 44C22 32 38 32 40 42", "none", stroke=d, sw=2), path("M42 8H72L66 24V40H48V24Z", d, stroke=o, sw=1.4), circle(66, 40, 9, "#fdf0c8", stroke=d, sw=2.6), path("M20 60C24 46 44 42 56 48C72 52 78 66 76 84L74 100H16Z", d), circle(52, 74, 20, d, stroke=o, sw=2.6), circle(52, 74, 14, "#3a2a24", stroke=o, sw=1.4), circle(52, 74, 3, o), "".join(circle(52 + 17 * math.cos(math.radians(a)), 74 + 17 * math.sin(math.radians(a)), 1.2, o) for a in range(0, 360, 36)), path("M2 66H18V104H2Z", o, stroke=d, sw=1.6), path("M0 104H84V114H0Z", o, stroke=d, sw=1.4), path("M24 114H86L78 146H14Z", d), "".join(line(28 + i * 8, 116, 22 + i * 8.5, 144, o, 2) for i in range(8)), circle(10, 128, 11, "none", stroke=o, sw=2.4), line(80, 26, 80, 60, d, 1.6), path("M80 26L92 30L80 36Z", o))


plate("Virginia & Truckee Railroad", "#fefefe", engine, dict(fill=N, w=164, size=26, x=158, y=33, weight="800"), T("THE V & T LIVES", 11.5, 128, fill=INK, x=162, y=138, weight="800"), dict(fill=INK, pair="VT", x0=124, x1=264, px=(94, 118), y=48, h=66, edge=WHITE), rim=True)


def shepherd(k):
    t, b, d = "#b8763c", "#17120f", "#0f0c0a"
    k.add(rect(0, 0, 84, 150, "#4a4846"), rect(0, 96, 84, 54, "#5f5b56"), rect(40, 0, 60, 150, k.lin([(0, "#262322", 0), (1, "#262322")], 0, 0, 1, 0)))
    k.add(path("M14 78C8 96 6 124 10 150H72C76 124 72 96 64 78Z", b), path("M22 92C26 112 24 132 22 150H36L40 118L46 150H60C58 130 58 110 58 92C48 104 32 104 22 92Z", t), path("M14 150C12 138 22 134 28 140L30 150ZM52 150C54 138 64 136 68 142L70 150Z", "#c88a4c", stroke=d, sw=1), path("M16 44L18 16L32 32H48L62 16L64 44C68 58 62 74 52 80L46 92H34L28 80C18 74 12 58 16 44Z", t, stroke=d, sw=1.2), path("M21 22L31 34L22 44ZM59 22L49 34L58 44Z", "#5a3424"), path("M30 38H50L54 56L48 74H32L26 56Z", b), path("M24 50L34 46L32 54ZM56 50L46 46L48 54Z", "#c88a4c"), circle(30, 52, 2.6, "#3a1f0f", stroke="#e8c088", sw=.6), circle(50, 52, 2.6, "#3a1f0f", stroke="#e8c088", sw=.6), path("M34 64C36 60 44 60 46 64L42 69H38Z", "#000"), path("M32 74C36 80 44 80 48 74L45 92C43 97 37 97 35 92Z", "#e07a84", stroke=d, sw=1), path("M20 98C32 106 48 106 60 98", "none", stroke="#5a5a5c", sw=3.4), circle(40, 106, 4, "#c8a84a"))


plate("Washoe County K9 Partners", "#262322", shepherd, dict(fill=WHITE, w=150, size=26, x=153, y=29, family=MOD, weight="800"), T("WASHOE COUNTY K9 PARTNERS", 8.4, 158, fill=WHITE, x=151, y=138, family=MOD, weight="800"), dict(fill=WHITE, pair="K9", n=3, x0=136, x1=240, px=(98, 122), y=48, h=64), bolts=False)


def eagle_scout(k):
    k.add(rect(0, 0, 300, 41, "#e4202e"), path("M0 122C20 116 40 124 60 118C90 110 110 120 130 122C160 118 190 126 210 122C240 116 262 118 280 108L300 100V150H0Z", "#4f74bc"))
    k.add(ring(44, 74, 38, "#f4f2ee", "#f4f2ee", "#c8202c", "EAGLE SCOUT", "BOY SCOUTS OF AMERICA", inner=26, size=8, rim="#c8202c", spans=(110, 196)), circle(44, 74, 25, "#c8202c"), path("M27.500 56H60.5V92A25 25 0 0 1 27.5 92Z", WHITE), path("M19.600 68A25 25 0 0 1 32 52V96A25 25 0 0 1 19.6 80Z", "#1f3a8c"), g(ins.eagle_up("#a8aab0", "#3a3c42", "#c8cace", "#8a8c92"), 46, 74, .52))
    for x, y, b in ((186, 121, "M-14 0H14L10 -3H-10ZM0 0V8"), (110, 121, "M-6 0L0 -8L6 0Z"), (206, 128, "M-10 0C-4 3 4 3 10 0M-3 0L0 -6L2 0M-8 -4L6 2")):
        k.add(g(path(b, "#d8202c" if x > 120 else INK, stroke="#d8202c" if x > 120 else INK, sw=1.4), x, y))
    k.add("".join(circle(x, 108, 2, INK) + path(f"M{x - 2} 111H{x + 2}L{x + 3} 118L{x + 1} 123H{x - 2}Z", INK) for x in (272, 279, 286)), "".join(circle(x + d, 124, 3, "none", stroke=INK, sw=1) for x in (30, 48) for d in (-4, 4)), path("M26 124L30 118L34 124M44 124L48 118L52 124", "none", stroke=INK, sw=1.4))


plate("Eagle Scout", "#fefefe", eagle_scout, dict(fill=INK, w=127, size=25, x=154, y=30), T("ONCE AN EAGLE ALWAYS AN EAGLE", 9.4, 172, fill=INK, x=152, y=139, family=SANS, weight="600"), dict(fill=INK, pair="EG", x0=128, x1=268, px=(98, 121), y=48, h=64, edge=WHITE))


def charger(k):
    k.add(path("M0 0H74L68 76L84 72L76 150H0Z", "#7cb83a"), path("M78 0L66 82H84L70 150L104 62H86L98 0Z", "#6ab0f0", stroke=WHITE, sw=2.4, join="round"), path("M74 6L64 78", "none", stroke="#2a5ab0", sw=2), rect(24, 44, 32, 70, INK, 4), rect(29, 50, 22, 18, "#7cb83a", 1.5), rect(20, 112, 40, 6, INK, 1), rect(33, 80, 14, 24, "none", stroke=WHITE, sw=1.8, rx=1.5), rect(37, 76, 6, 3, WHITE), "".join(rect(35.5, 83 + i * 5, 9, 3.4, WHITE) for i in range(4)), path("M24 94H18C12 94 12 86 12 80V72", "none", stroke=INK, sw=3), path("M6 58H18V66C18 70 15 72 12 72C9 72 6 70 6 66ZM8 50V58M16 50V58", INK, stroke=INK, sw=2.2))


plate("Electric Vehicle", "#fefefe", charger, dict(fill=INK, w=128, size=28, x=154, y=33, family="'Gill Sans','Optima',sans-serif", weight="700", style="italic"), T("IT'S ELECTRIC", 14.5, 104, fill=INK, x=149, y=138, family=SANS, weight="600", style="italic"), dict(fill=INK, pair="EC", x0=130, x1=270, px=(97, 121), y=49, h=64))


def gold_award(k):
    gr, y = "#0f8a3c", "#f0c02c"
    k.add(rect(0, 0, 300, 41, gr), rect(0, 118, 300, 32, gr), circle(45, 78, 43, gr), g(fit("motifs.trefoil", 0, 0, w=28, c=WHITE), 30, 22), path("M27 14C32 14 33 20 31 24L35 26L29 32", "none", stroke=gr, sw=1.8), circle(45, 76, 36, "none", stroke="#7fc49a", sw=.8), arc_text("GIRL SCOUTS OF THE USA · GOLD AWARD", 30, 0, 5, "#a8dcb8", span=224, cx=45, cy=76, family=SANS), circle(45, 76, 26, "none", stroke="#7fc49a", sw=.8), "".join(g(path("M-3.5 -8L-5 -20H5L3.500 -8Z", y, stroke="#a87c14", sw=.7), 45, 74, rotate=a) for a in range(0, 360, 45)), circle(45, 74, 10, y, stroke="#a87c14", sw=1), fit("motifs.trefoil", 45, 74, w=11, c=gr), path("M10 98H80V107H10Z", WHITE, stroke=gr, sw=.8), lab(45, 104.6, "GIRL SCOUT GOLD AWARD", 5.4, gr, 64), rect(27, 108, 36, 7, WHITE, stroke=gr, sw=.6), lab(45, 113.4, "RECIPIENT", 5, gr, 28))


plate("Girl Scout Gold Award", "#fefefe", gold_award, dict(fill=WHITE, w=127, size=26, x=154, y=30, edge=INK, ew=2.2), T("GIRL SCOUTS", 14, 94, fill=WHITE, x=157, y=139, family=SANS, weight="600", edge=INK, ew=1.8), dict(fill=INK, pair="GG", x0=128, x1=268, px=(98, 121), y=47, h=64))
plate("Masonic Lodge", WHITE, lambda k: k.add(rect(0, 0, 110, 150, k.lin([(0, "#3a5fb8"), (.5, "#a8bce4"), (1, "#ffffff")], 0, 0, 1, 0)), g(path("M0 -44C4 -44 6 -40 5 -36L34 30L26 32L0 -24L-26 32L-34 30L-5 -36C-6 -40 -4 -44 0 -44Z", "#f0d83a", stroke="#1c2f6c", sw=1.2) + path("M-42 -2H-32L0 34L32 -2H42L0 46Z", "#f0d83a", stroke="#1c2f6c", sw=1.2) + circle(0, -38, 4, "#f0d83a", stroke="#1c2f6c", sw=1) + "".join(line(-34 + i * 5, 4 + i * 5.6, -31 + i * 5, 1 + i * 5.6, "#1c2f6c", .7) + line(34 - i * 5, 4 + i * 5.6, 31 - i * 5, 1 + i * 5.6, "#1c2f6c", .7) for i in range(6)) + lab(0, 12, "G", 22, WHITE, 16, OLDSERIF, "700", stroke="#1c2f6c", sw=1), 50, 76, .92)), dict(fill="#1c3f94", w=141, size=27, x=149, y=32), T("FREEMASON", 17.5, 131, fill="#1c3f94", x=149, y=140, family=OLDSERIF, weight="800"), dict(fill="#1c3f94", pair="MS", x0=126, x1=268, px=(96, 120)), rim=True)
