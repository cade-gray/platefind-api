"""Texas state sponsored plates, second half of the roster's charities (Native
Texan to Texas Is Home). tx_causes.py has the first half, tx_groups.py and tx_wild.py
the rest, and tx_trades.py the occupational plates."""

import math
import random

from insignia import arc_text
from kit import SANS, circle, g, line, path, poly, rect, star
from tx import INK, WHITE, band, blob, card, clip, flag_map, panel, pen, state, words
from tx_causes import ribbon

BLUE = "#0a559c"
NUM = "#034491"


def ring(cx, cy, rx, ry=None):
    """Path data for an ellipse."""
    ry = ry or rx
    return f"M{cx - rx} {cy} A{rx} {ry} 0 1 0 {cx + rx} {cy} A{rx} {ry} 0 1 0 {cx - rx} {cy} Z"


# ------------------------------------------------------------------ Native Texan to San Jacinto

@card("Native Texan", (105.4, 12.6, 224, 39), BLUE, corner=(256.4, 12.9), tag=("NATIVE TEXAN", 110.7, 217, 137.4, 9.8, "#bf1f2a", "black"))
def native_texan(k):
    rnd = random.Random(3)
    s, dk, w = "#efe2da", "#6a3a30", "#f4ece6"
    b = rect(0, 0, 59.6, 96, "#0c559c") + rect(59.6, 0, 40, 56.4, "#dde3ea") + rect(59.6, 56.4, 40, 38, "#bf1f2a") + star(28.4, 57.6, 21.4, "#e6ecf2", .42)
    b += rect(0, 94, 99, 56, "#dde3ea")
    panel(k, 96.4, "none", b)
    # the San Jacinto Monument
    k.add(path("M57.4 38 H63.6 L66 88 H54.6 Z", w, stroke=dk, sw=.7), path("M57 38 L58.6 30 H62.4 L64 38 Z", "#d9c4ba", stroke=dk, sw=.6), rect(56.6, 36.8, 7.8, 3.2, "#c9aca0", stroke=dk, sw=.5), "".join(line(x, 41, x + (x - 60.4) * .5, 87, "#b08a7e", .7) for x in (58.6, 60.4, 62.2)), star(60.4, 25.4, 5.6, "#e8d2c8", .42, stroke="#8a2a24", sw=.8))
    # the Alamo's front, rough stone and four niches
    front = "M7 95.6 H20.4 V89 H27 C33 88 35 85 38 83.6 C39 78 54 77.4 56.6 84 C60 86 63 88.6 68 89 H75.6 V94.4 H96 V128.4 H7 Z"
    st = rect(0, 70, 100, 62, s)
    for y in range(80, 130, 4):
        x = 6 + rnd.uniform(0, 3)
        while x < 98:
            q = rnd.uniform(3.4, 6.4)
            st += rect(round(x, 1), y + round(rnd.uniform(-.4, .4), 1), round(q, 1), 3.6, rnd.choice((s, "#f6ece6", "#e2cfc4", "#ead9cf")), 1.4, stroke="#a87a6c", sw=.45)
            x += q
    k.add(clip(k, front, st), path(front, "none", stroke=dk, sw=1.1), path("M20.4 95 H75.6", "none", stroke=dk, sw=.7))
    for x in (35.6, 62.6):
        for y in (96.6, 112):
            k.add(rect(x - 4, y - 1, 1.6, 12.6, w, stroke=dk, sw=.5), rect(x + 2.6, y - 1, 1.6, 12.6, w, stroke=dk, sw=.5), path(f"M{x - 2} {y + 11} V{y + 3} C{x - 2} {y - .4} {x + 2.2} {y - .4} {x + 2.2} {y + 3} V{y + 11} Z", "#7a4a40", stroke=dk, sw=.4))
    k.add(rect(46.6, 97, 5.6, 8, "#7a4a40", stroke=w, sw=1.2), path("M43 128.4 V117 C43 110.4 56 110.4 56 117 V128.4 Z", w, stroke=dk, sw=.7), path("M45.2 128.4 V118 C45.2 113 53.8 113 53.8 118 V128.4 Z", "#6a3a30"), rect(41.4, 108.6, 16.2, 2, w, stroke=dk, sw=.5), "".join(line(x, 116, x, 128, "#a87a6c", .5) for x in (47.6, 49.5, 51.4)))
    for x, y in ((13.6, 98.6), (13.6, 112.6), (81.6, 98.6), (81.6, 112.6)):
        k.add(rect(x, y, 4.4, 6, "#7a4a40", stroke=w, sw=1))


@card("Organ Donor", (105.6, 13.4, 223, 39), corner=lambda k: flag_map(k, 256.6, 13, 29, "#17161a"), tag=("DonateLifeTexas.org", 98.8, 227, 136.8, 11, INK, "narrow"))
def organ_donor(k):
    panel(k, 94.4, "#dfb24c")
    k.add(rect(11, 23.4, 76.6, 74.6, INK), rect(14.6, 27, 69.4, 67.4, "#9cc4ea"), path("M14.6 57.6 C36 52.4 62 52.4 84 57.6 V94.4 H14.6 Z", "#a9d08c", stroke=INK, sw=3.4), rect(11, 23.4, 76.6, 74.6, "none", stroke=INK, sw=3.6))
    k.add(path("M39 53.6 C41.4 51.6 43.6 55 40.4 56.4 C36 57.6 34 51 38.6 48.6 C44 46.6 47.6 53 44 57.4 C41 60.6 36.6 60 34.4 57.4", "none", stroke=INK, sw=2.6, cap="round"), path("M39 53.6 C41.4 51.6 43.6 55 40.4 56.4 C36 57.6 34 51 38.6 48.6 C44 46.6 47.6 53 44 57.4", "none", stroke="#9cc4ea", sw=.8, cap="round"))
    k.add(words("DONATE", 18.6, 80.6, 45.4, 15, INK, "impact"), words("LIFE", 20.6, 78.6, 89.4, 26, INK, "impact"))
    k.add("".join(path(d, "none", stroke=INK, sw=3.4, cap="round", join="round") for d in ("M12.6 111 C20 104.6 28 105.6 38 104.4", "M27 106 C25 116 21 126 19 133.4", "M42 112 C37 110 32.6 113 36 117 C31 118 29.6 124.6 35 125.6 C38 126 41 124.6 42.6 122.6", "M45 112.6 C48.6 113 51 120.6 55.6 122", "M56.6 110.6 C52 114 48 119.6 45.6 124", "M70 111 C64 108.6 59 113 60.6 118 C62.6 121.6 68 117 70 111.4 C69 116 70.6 120 74 118.6", "M86 104.6 C80 104.6 77 109.6 81.6 111.6 C86 114 84 120.6 75.6 118.6")))


@card("PGA Foundation", (80.7, 11.4, 219.3, 37), corner=(254, 14.9), tag=("PGAREACH.org", 101.6, 198, 137.8, 8, "#b49a5a", "sans"))
def pga(k):
    n, gd = "#142248", "#a88c4e"
    band(k, n, 127.6)
    h = blob("42.6,85! 41,79 36,72 32,68! 31,62 34,55 36,51! 38,49 40,51 39.6,54! 41,49 45,45 48,44! 50,46 48,49! 51,47 52,50 50,53! 52,54 51,57 47,60! 44,63 41,66 41,67.4! 44,64 48,62 49,66! 50,72 46,79 42.6,85!", gd) + pen("47.6,45.6 42,52 38.6,57", "#dde3ea", .8) + pen("49.6,48 44.4,54 41,59", "#dde3ea", .8) + pen("51,52 46.4,56.6 43,61", "#dde3ea", .8)
    k.add(h, g(h, 108.8, 0, s=-1, sy=1), words("PGA", 16.6, 89, 103.6, 18.4, n, "slab"), words("REACH", 17, 93, 117.4, 9.6, gd, "sans", ls=6))


@card("Quail", (81.6, 15, 217.4, 40), corner=(254, 14.9), tag=("CONSERVE TEXAS QUAIL", 80.8, 217.4, 138.8, 7.6, "#1a7a40", "sans"))
def quail(k):
    sky = k.lin([(0, "#a9bfe0"), (.5, "#cfdaea"), (1, "#d8cfc0")])
    fade = k.lin([(0, "#dbe2ea", 0), (1, "#dbe2ea")], 0, 0, 1, 0)
    b = rect(0, 0, 110, 150, sky) + blob("8,20! 20,16 34,24 30,40 14,44 8,40!", WHITE, opacity=.4) + blob("50,10! 66,8 80,20 70,30 54,24!", WHITE, opacity=.4)
    rnd = random.Random(7)
    b += "".join(pen(f"{x:.1f},142 {x + rnd.uniform(-6, 2):.1f},{rnd.uniform(118, 126):.1f} {x + rnd.uniform(-14, 4):.1f},{rnd.uniform(94, 112):.1f}", rnd.choice(("#c9a873", "#b8935c", "#dcc49a")), 1.1, opacity=.6) for x in (rnd.uniform(8, 78) for _ in range(46)))
    panel(k, 104, "none", b + rect(60, 0, 50, 150, fade))
    br, rs, cr, dk, gy = "#8f4e26", "#b8703a", "#efe0c2", "#2a1a12", "#7d838c"
    # far wing up, its long flight feathers spread
    for i, (x, y) in enumerate(((21, 20), (25, 15), (30, 11.6), (35, 11), (40, 13), (44, 18), (46.4, 25))):
        k.add(blob(f"{44 + i * .5},{45 - i}! {(44 + x) / 2 - 3},{(44 + y) / 2} {x - 2},{y + 3} {x},{y}! {x + 3},{y + 4} {(44 + x) / 2 + 3},{(44 + y) / 2 + 2} {46 + i * .5},{44 - i}!", gy if i < 5 else br, stroke=dk, sw=.6))
    for i, (x, y) in enumerate(((20, 27), (19, 33), (20, 39), (22, 45), (25, 50))):
        k.add(blob(f"44,46! 34,{40 + i} {x + 3},{y - 2} {x},{y}! {x + 5},{y + 4} 36,{46 + i} 45,50!", "#c08a50" if i % 2 else "#a06a3a", stroke=dk, sw=.5))
    # tail, body, near wing
    for i, (x, y) in enumerate(((10, 70), (9, 76), (10, 82), (13, 87), (19, 89))):
        k.add(blob(f"30,62! 22,{66 + i * 2} {x + 2},{y - 2} {x},{y}! {x + 5},{y + 2} 28,{74 + i * 2} 36,70!", gy, stroke=dk, sw=.5))
    k.add(blob("24,74! 28,62 38,50 50,44! 58,41 64,40 68,40! 72,44 72,50 68,56! 64,68 54,78 42,82! 32,84 26,80!", rs, stroke=dk, sw=.7), blob("28,76! 36,74 46,70 56,62 64,52 68,54! 62,68 52,78 42,82! 33,83 28,80!", cr))
    for i in range(46):
        t, u = rnd.random(), rnd.random()
        x, y = 31 + 34 * t, 80 - 27 * t ** 1.2 - u * 12 + 5
        k.add(path(f"M{x - 1.6:.1f} {y:.1f} Q{x:.1f} {y + 1.8:.1f} {x + 1.6:.1f} {y:.1f}", "none", stroke=dk, sw=.6))
    k.add("".join(pen(p, c, w) for p, c, w in (("30,66 42,54 56,46", dk, 1.4), ("33,70 46,58 60,49", cr, 1), ("36,60 48,50 60,44", cr, 1), ("28,70 38,60 50,52", br, 1.6))))
    for i, (x, y) in enumerate(((76, 84), (74, 90), (70, 95), (65, 96.6), (59, 93), (53, 87), (48, 82))):
        k.add(blob(f"62,62! {(62 + x) / 2 + 3},{(62 + y) / 2 - 2} {x + 2},{y - 4} {x},{y}! {x - 3},{y - 3} {(60 + x) / 2 - 3},{(62 + y) / 2} 57,68!", gy if i < 5 else "#a07a54", stroke=dk, sw=.6))
    k.add(blob("56,66! 60,60 65,58 68,63! 70,68 72,74 68,74 60,74!", "#b08050", stroke=dk, sw=.5), pen("59,68 64,66 69,70", cr, 1))
    # head: dark cap, white brow and throat
    k.add(blob("62,42! 64,37 68,33 73,32 78,34 80.6,37.6! 80,41 76,43.6 70,46! 66,47 63,45!", "#5a3018", stroke=dk, sw=.6), blob("66,38! 70,35.4 75,35 79,37! 75,37.4 70,39 66,42!", WHITE), blob("70,42! 74,40.6 78,40.6 79.6,41! 77,44 72,46!", WHITE, stroke=dk, sw=.3), blob("69,33.6! 72,30 76,28.6! 77,31 78,34!", "#5a3018"), circle(75.4, 38.6, 1, "#120c08"), blob("80,37.4! 83.4,38.6 82.4,40.4! 80,41!", "#3a3230"))
    k.add(*(words(t, x0, x1, y, 5.4, "#4a2c1e", "light", ls=.8) for t, x0, x1, y in (("TEXAS PARKS", 14.6, 78, 111), ("AND WILDLIFE", 12, 81, 120), ("FOUNDATION", 15.4, 77, 129))))


@card("Read to Succeed", (107.6, 15, 223.6, 40), BLUE, corner=(254.8, 14.6), tag=None, number=NUM)
def read_to_succeed(k):
    y, b, r, w = "#e2bf3e", "#0e58a0", "#bf1f2a", "#e8edf3"
    panel(k, 100, y, rect(0, 26, 100, 104, k.lin([(0, "#fff6d8", 0), (.4, "#fdf4d6", .95), (.7, "#fdf4d6", .8), (1, "#fff6d8", 0)])), y0=10, r=2)
    k.add(blob("20,49! 26,43 36,42 44,43! 52,46 55,49! 62,44 74,44 86,54! 95,60 99,63! 85,110! 74,106 62,104 52,105! 51,108 45,108 41,106! 32,104 18,105 9,107!", w, stroke=b, sw=2, join="round"))
    k.add(blob("20,49! 26,43 36,42 44.4,43.4! 40,64 36,82 33,97! 24,97 16,98 10,101!", b), blob("39.6,69! 46,69 50,72 51.6,74! 49,84 47,92 46,99! 42,97 36,96.6 33,97!", r), blob("51.6,74! 58,69 72,69 88,80! 84,92 82,104! 74,99 60,97 47,99!", r), star(27, 66.6, 10, w, .42, rot=-86), pen("55,49 50,76 46,102", b, 1.8), pen("20,49 14,76 9,100", b, 1.6), pen("44.4,43.4 38,72 33,97", b, 1))
    k.add("".join(pen(p, b, .9) for p in ("88,56 96,62 84,105", "85,55 92,61 81,103", "12,102 26,100 42,103", "50,102 64,100 82,105")))
    x, out = 76, []
    for ch, wd, c in (("R", 11.6, r), ("e", 9, b), ("A", 10.4, r), ("D", 10.4, b), (" ", 6, r), ("T", 9.6, r), ("O", 10, b), (" ", 6, r), ("S", 9, r), ("u", 9, b), ("c", 8.4, r), ("c", 8.4, b), ("e", 9, r), ("e", 9, b), ("D", 11, r)):
        if ch != " ":
            out.append(words(ch, x, x + wd - .8, 136.6 + (.8 if c == b else 0), 13.4 if ch.isupper() else 11.6, c, "hand", stroke=c, sw=.8))
        x += wd * 1.022
    k.over(*out)


@card("Register to Vote", (83, 15, 217.7, 40), "#202c62", corner=(253.6, 15.4), tag=("Are You Registered?", 72.6, 228, 135.4, 8.4, "#202c62", "black"))
def register_to_vote(k):
    w, r, n = "#e8ecf1", "#a81c3a", "#2a3478"
    # the Capitol dome behind the hand
    k.add(path("M32 58 V54 H34 V48 C34 42 37 39 40 38.6 L40.6 34 H43 L43.6 38.6 C47 39 50 42 50 48 V54 H54 V60 H32 Z", INK), rect(41, 28, 1.7, 7, INK), circle(41.8, 27.6, 1.1, INK), "".join(line(x, 49.6, x, 53.6, w, .6) for x in (36, 38, 40, 42, 44, 46, 48)), line(34.6, 48.4, 49.4, 48.4, w, .6), "".join(pen(f"{x},46.6 {(x + 42) / 2},42.6 42,40", w, .4) for x in (36.6, 39.4, 44.6, 47.4)))
    # the cuff and sleeve
    k.add(blob("7,27! 16,32 26,40 34,48! 30,58 24,66 18,76! 14,74 10,70 7,68!", INK), "".join(pen(f"7,{30 + i * 4} {16 + i * .6},{40 + i * 3} {25 - i * .4},{50 + i * 3}", "#8f949c", .5) for i in range(8)), path("M34.4 49 L38 55 L22 78 L16.4 73.6 Z", w, stroke=INK, sw=1))
    # hand, then the flag ballot it is dropping in the box
    k.add(blob("33,56! 40,59.6 48,59.4 56,57.4! 63,55.4 70,60 77,66 82,72! 85,78 85,83 82.6,85.6! 79,83 76.6,78 73,74.6! 68,73.6 64,75 62.6,78! 64,82 70,85.6 76,88.6! 81,91.6 80,95 76,95! 70,94.6 64,92 58,89.4! 50,88.6 42,86 36,82.6! 30,81.6 25,78 22,74!", w, stroke=INK, sw=1.2))
    k.add("".join(pen(p, INK, sw, opacity=.8) for p, sw in (("62.6,78 58,75 56,70", .9), ("73,74.6 70,69 64,65", .9), ("78,68 75,70 73.6,74", .7), ("70,62 73,64", .6), ("36,78 46,83 56,85", .6), ("30,76 40,80 48,82", .5), ("26,75 34,78 42,79", .5), ("42,86 50,87 58,87.6", .8), ("36,62 44,64 52,62", .5), ("40,66 47,67 54,65", .5), ("76,91 78.6,92.4", .6))), blob("42,86! 50,89.6 57,90.6! 55,96 51,99 48.6,96! 46,91!", INK))
    k.add(path("M58 86 L74 93 L64.6 117.4 H50 L46.6 114.6 Z", r, stroke=INK, sw=.7), path("M68 71 L98.4 88 L91 101.6 L71 90 L78 92 C80 92 81 90.6 80 88.6 L64.6 79 Z", n, stroke=INK, sw=.7), star(82, 85.6, 5, w, .42, rot=-64), path("M74 93 L78.6 95 L90.6 101.6 L82.6 116.6 H64.6 Z", w, stroke=INK, sw=.8), rect(43.6, 116.6, 49, 1.6, INK))
    k.add(blob("62.6,79! 66,84.6 73,87.6 78,90.6! 81,93.6 78,95.4 74,94.4! 68,92.6 62,90 59,88!", w, stroke=INK, sw=1), blob("76.6,92! 78,91.4 79.8,93 78.6,94.4!", "#c9ced6", stroke=INK, sw=.5), g(words("VOTE.", 0, 37, 0, 11.4, r, "hand", stroke=r, sw=1.1), 13, 103.4, rotate=-5))


@card("Rotary International", (105.7, 11, 223.4, 37), BLUE, corner=(256.8, 12.9), tag=("SERVICE ABOVE SELF", 69.6, 228.4, 137.8, 9.6, "#d23a22", "sans"))
def rotary(k):
    y, b = "#ecd12a", "#0a559c"
    teeth = "".join(g(path("M-3.4 -36 L-2.4 -43.4 H2.4 L3.4 -36 Z", y, stroke=b, sw=.8), 50, 75.6, rotate=a) for a in range(0, 360, 15))
    k.add(teeth, circle(50, 75.6, 37, y, stroke=b, sw=.9), circle(50, 75.6, 36.4, y))
    P = lambda q, a: f"{50 + q * math.sin(math.radians(a)):.1f} {75.6 - q * math.cos(math.radians(a)):.1f}"
    for a0, a1 in ((-42, 42), (54, 104), (118, 242), (256, 306)):
        k.add(path(f"M{P(34.4, a0)} A34.4 34.4 0 0 1 {P(34.4, a1)} L{P(26, a1)} A26 26 0 0 0 {P(26, a0)} Z", b))
    k.add(g(arc_text("ROTARY", 27.6, 0, 7.2, y, span=66, family=SANS, weight="800") + arc_text("INTERNATIONAL", 27.4, 180, 7.2, y, span=112, family=SANS, weight="800", inside=True), 50, 75.6))
    k.add(circle(50, 75.6, 23.4, "#dde3ea", stroke=b, sw=.8), "".join(g(path("M-4.4 -23.6 L-3 -6 H3 L4.4 -23.6 Z", y, stroke=b, sw=.8), 50, 75.6, rotate=a) for a in range(0, 360, 60)), circle(50, 75.6, 8.4, y, stroke=b, sw=.9), circle(50, 75.6, 5, "#dde3ea", stroke=b, sw=.8), rect(48.8, 69.6, 2.4, 2, "#dde3ea", stroke=b, sw=.5))


@card("San Jacinto Texas Historic District", None, corner=(256.6, 12.5), tag=("San Jacinto Texas Historic District", 72.6, 224.6, 134.6, 8.6, "#232a5c", "roman"))
def san_jacinto(k):
    sky = k.lin([(0, "#bfe0f0", 1), (.7, "#d3e6f0", .6), (1, "#dbe2ea", 0)], 0, 0, 1, 0)
    k.add(clip(k, "M8 18 Q8 8 18 8 H292 V132 Q292 142 282 142 H18 Q8 142 8 132 Z", rect(8, 8, 88, 134, sky) + blob("50,20! 70,36 84,50 97,60! 97,100! 80,84 60,60 50,44!", k.lin([(0, "#8fcbe6"), (.8, "#8fcbe6", 0)], 0, 0, 1, 0), opacity=.7) + blob("60,80! 76,96 90,116 104,142! 60,142!", "#7cc2e2", opacity=.6) + blob("140,114! 158,114! 180,130 196,142! 176,142! 160,128!", "#8fcbe6", opacity=.6) + blob("210,114! 292,114! 292,142! 250,142! 232,124!", "#a4d4ea", opacity=.5)))
    lt, md, sh, dk = "#d8d2b4", "#b0a987", "#4a5048", "#23282a"
    k.add(path("M17.4 100 L16 142.4 H67 L65.6 92 Z", md), path("M15 92 H52 V142.4 H9.6 Z", lt), path("M52 92 H65.4 L67.6 142.4 H46 Z", sh), path("M15 84 L50 82 L60.6 84 L62 92 H13 Z", lt), path("M50 82 L60.6 84 L62 92 H50 Z", sh), path("M18 64 H50 V84 H16.6 Z", lt), path("M50 64 H56 L59 84 H50 Z", dk))
    k.add("".join(rect(x, 66, 2.2, 17, md) for x in (21, 27, 33, 39, 45)), "".join(rect(x, 112, 3.4, 3, sh) for x in (13, 20, 27, 34, 41)), "".join(rect(x, 122, 4.4, 18, "#3a3f40") for x in (22, 29.6, 37.2)), line(15, 100, 52, 100, md, .8), rect(21, 60, 30, 4.6, md), path("M50 60 H55 V64.6 H50 Z", dk))
    # the nine-pointed-looking star that crowns the monument, five points in relief
    cx, cy, R = 36.6, 41.6, 24.6
    pt = lambda q, a: f"{cx + q * math.cos(math.radians(a)):.1f} {cy + q * math.sin(math.radians(a)):.1f}"
    for i in range(5):
        a = -90 + 72 * i
        k.add(path(f"M{cx} {cy} L{pt(R, a)} L{pt(R * .42, a - 36)} Z", (md, lt, "#7a7a66", lt, "#e6e0c4")[i]), path(f"M{cx} {cy} L{pt(R, a)} L{pt(R * .42, a + 36)} Z", ("#e6e0c4", sh, dk, "#8f8a70", md)[i]))
    # the battleship Texas
    s, hi = "#33404c", "#7d8d99"
    k.add(rect(246, 126, 45.6, 12, s), path("M263 128 V121 L268 117 H290 L291.6 121 V128 Z", "#4b5a67"))
    for x, y in ((229, 119), (233, 123.6)):
        k.add(line(x, y, x + 32, y + 6, "#22303b", 4.2), line(x, y - .8, x + 32, y + 5, hi, 1.1), circle(x + .2, y, 2.1, "#1a242c"))
    k.add(path("M256 128 L259 121 H270 L273 128 Z", s, stroke=hi, sw=.5), path("M270 118 L272 108 H285 L287 118 Z", s, stroke=hi, sw=.4), rect(269, 106.6, 19, 2, hi), path("M272.6 106.6 L274 98 H283 L284.4 106.6 Z", s), rect(270.6, 96.4, 16, 2, hi), path("M274 96.4 L275 90 H282 L283 96.4 Z", s), rect(273, 88.6, 11, 1.6, hi), rect(277, 81, 3, 8, s), line(272, 84.6, 285, 84.6, s, .7), "".join(line(x, 109, x - .6, 118, hi, .5) for x in (275, 279, 283)), "".join(rect(x, 100, 1.6, 2.4, hi) for x in (276, 279.6)), "".join(rect(x, 130, 3.4, 3, "#586875") for x in range(249, 290, 6)), rect(246, 134.6, 45.6, .8, hi))
    k.add(words("T", 103, 124, 36, 24.6, "#232a5c", "roman"), words("EXAS", 125, 196, 36, 19.6, "#232a5c", "roman"))


# ------------------------------------------------------------------ ocelots, turtles, cyclists and bears

@card("Save Texas Ocelots", (84.4, 15, 221.4, 40), corner=(251.6, 16.8), tag=("Save Texas Ocelots.org", 93, 215.6, 137.4, 10.4, "#c0202c", "narrow"))
def ocelots(k):
    rnd = random.Random(21)
    c, dk, w, br = "#ad7440", "#1f1612", "#efe4d4", "#7a4a26"
    gr = "".join(g(blob("0,0! 3,-2.4 7,0! 3,2.4", rnd.choice(("#7ab35a", "#5a9a42", "#9ac87a", "#8fc06c", "#b4d69a"))), round(rnd.uniform(8, 88), 1), round(rnd.uniform(18, 142), 1), round(rnd.uniform(.8, 1.6), 2), rotate=rnd.randrange(360)) for _ in range(260))
    b = blob("0,62! 12,66 30,78 52,86 63,86! 70,100 74,118 82,134 88,146! 0,146!", "#c9b49a") + blob("44,92! 56,96 64,104 66,120 70,146! 44,146! 48,120!", "#e6dccc", opacity=.8)
    for x, y, a, q in ((14, 108, 8, -12), (26, 106, 9, -4), (40, 106, 8, 6), (54, 104, 7, 16), (13, 118, 8, -14), (27, 117, 10, -6), (42, 117, 9, 4), (57, 115, 8, 18), (67, 118, 5, 40), (15, 129, 9, -12), (30, 128, 10, -4), (46, 128, 9, 8), (62, 127, 8, 22), (72, 130, 5, 46), (20, 139, 9, -8), (36, 139, 10, 0), (53, 139, 9, 10), (69, 139, 7, 30)):
        b += g(blob(f"{-a * .5},0 {-a * .2},-2.2 {a * .4},-1.8 {a * .55},.6 {a * .1},2.4 {-a * .35},1.8", dk) + blob(f"{-a * .24},.2 0,-.8 {a * .26},0 0,1", "#a07a50"), x, y, rotate=q)
    b += blob("8,80! 20,85 38,88 58,87! 64,94 60,101 46,102! 28,101 14,97 8,94!", w) + "".join(blob(p, dk) for p in ("8,89! 22,95 42,98 62,95! 44,101.4 22,99 8,93!", "8,99! 22,104 42,106 58,103! 42,109 22,107 8,103!"))
    # head in profile: round skull, short muzzle, ears set well back
    b += blob("64,31! 68,26 73,21.6 74.6,21! 76,27 76.6,33 75.6,37!", br, stroke=dk, sw=.7)
    b += blob("8,86! 9,72 13,60 19,50 27,41! 36,33 48,29.6 58,29.6! 67,30 74,33.6 78.4,39! 82,44 84.6,49 85.4,55! 86.4,60 88.4,65 91,69! 91.6,73 89.6,76 86.6,77.4! 86.6,81 84,85.4 79,86.4! 72,87 65,86.4 59,84.6! 48,89 30,90 18,88!", c)
    b += blob("30,42! 40,34 54,31.6 66,33! 56,38 44,42 32,50!", "#c48d56", opacity=.8) + blob("60,70! 66,68.6 74,70 82,74! 86.6,77.4! 86,82 82,86 77,86.4! 68,87 61,84.6 56,81!", w) + blob("64,46! 69,42.6 74.6,43.6 77,50! 75,53 71,49.6 65,49.4!", w) + blob("50,64! 56,66 64,66.6 71,65.4! 66,70 56,71 48,69!", w, opacity=.9) + blob("73,54! 79,55 85.6,58 89,66! 85,69 79,69 74,65!", "#c99a68")
    # markings: brow lines, the two cheek stripes, broken bars on the neck
    b += "".join(blob(p, dk) for p in ("56,30! 62,34 66,39 67.6,43! 62,40 57,36!", "64,30.6! 70,34 74,38.6 75.6,42.4! 70,39.6 66,36!", "47,31! 52,36 54,42 53,47! 48,43 46,37!", "63,60.6! 54,63 42,62 30,64 18,70! 28,60.6 44,58 58,58!", "60,74! 50,72 38,72 26,76 14,82! 24,71.6 40,67.6 56,69!", "36,40! 40,43 39,48 33,53! 30,54 33,47!", "26,48! 29,51 26,57 19,61! 20,54!", "14,64! 17,66 14,73 10,78! 10,71!", "44,49! 48,51 46,54.6 40,57! 40,53!", "78,41! 80.6,45 81.6,50 80.6,53! 78,49!"))
    b += "".join(circle(x, y, .7, dk) for x, y in ((68, 77), (71.6, 79), (74.6, 76.4), (72, 82.4), (77, 79.4), (66, 81), (79, 83), (56, 51), (52, 53.6)))
    b += blob("27,47! 25,35 27.6,24 34,17.6 41,17.4 47,22 51,30.6! 46,33 40,36.6 34,42!", br, stroke=dk, sw=.8) + blob("30,42! 28.6,32 31,24.6 36.4,20.6 42,21.4 47,29.6! 41,33 35,38!", "#d9b6a0") + blob("31,40! 31,31 35,24 39.4,22.4! 36,30 35.6,36!", "#f3e6da", opacity=.85)
    # eye under a heavy lid, nose, mouth, whiskers
    b += blob("60.6,57.6! 64,53.4 70,52.4 74.6,56! 74,60 69.6,62.2 64.6,61!", dk) + clip(k, "M62 57.6 C65 54.6 70 54 73.6 56.8 C73 60 69 61 65 60 Z", circle(68.4, 57.4, 3.5, "#a8702c") + circle(68.6, 57.2, 1.9, "#0f0a08")) + circle(69.6, 56, .6, WHITE)
    b += blob("82.4,70.6! 85,67.6 89.6,67.4 91.6,70! 91,74.4 88,76.8 86,76.4! 83.6,74!", "#bf7a72", stroke="#6a3a34", sw=.5) + pen("86.6,77.2 85.6,80.4 80,82.4 74.6,81.4", dk, .9) + pen("80.4,55 83,61 84,67", dk, .9, opacity=.6)
    b += "".join(pen(p, WHITE, .4) for p in ("76,76 60,73 42,76", "76,78 60,79 44,84", "76,80 62,85 50,94", "78,82 69,91 62,100"))
    k.add(clip(k, "M10 22 H88 V142 H10 Z", gr), rect(64, 18, 32, 124, k.lin([(0, "#dbe2ea", 0), (.75, "#dbe2ea")], 0, 0, 1, 0)), clip(k, "M10.6 8 H96 V142 H10.6 Z", b))


def gulf_turtle(c=INK, paper="#dbe2ea"):
    """The inked sea turtle swimming to the upper right, at its place on the plate."""
    o = blob("24,56! 30,51 42,50 60,53.4! 50,58 38,59 28,57!", c) + blob("10,100! 10,92 18,84 27,82! 28,90 22,98 13,106!", c) + blob("36,130! 34,124 40,116 50,114! 58,114.4 60,115! 56,124 48,131 40,131!", c) + blob("88,82! 92,88 93,100 89,116! 84,110 83,100 84,92!", c)
    o += blob("76,56! 80,50 87,48 92,50 94,56 92,60! 90,58 88,55 86,54! 84,58 86,64 84,67! 80,64 78,60!", c) + blob("85,50! 88,50 90,53 88,55!", paper) + blob("80,56! 83,53 84.6,55 82,59!", paper)
    shell = "28,92! 29,78 38,66 50,60 64,56! 74,56 84,64 87,76 84,92! 76,104 64,111 50,113.6! 38,113 31,106!"
    o += blob(shell, c) + blob(shell, "none", stroke=paper, sw=1.2)
    lines = ((50, 60, 48, 71), (48, 71, 58, 75), (58, 75, 63, 66), (63, 66, 60, 57), (63, 66, 72, 67), (72, 67, 80, 60), (58, 75, 57, 80), (48, 71, 36, 78), (57, 80, 48, 86), (48, 86, 38, 82), (38, 82, 30, 84), (57, 80, 68, 85), (72, 67, 74, 76), (74, 76, 68, 85), (74, 76, 86, 78), (48, 86, 46, 95), (68, 85, 68, 93), (46, 95, 56, 101), (56, 101, 68, 93), (68, 93, 80, 98), (46, 95, 38, 104), (56, 101, 56, 112), (38, 104, 30, 102), (38, 104, 44, 113))
    o += "".join(line(*q, paper, 1.7) for q in lines)
    rim = "31,91! 32,79 40,69 51,63 64,59.4! 73,59.4 81,66 83.6,76 81,90! 74,101 63,107.6 50,110! 40,109.6 34,104!"
    o += blob(rim, "none", stroke=paper, sw=1.5) + "".join(line(*q, paper, 1.2) for q in ((36, 72, 39, 75), (44, 63, 46, 66), (57, 57, 58, 61), (69, 55, 69.6, 59.6), (80, 59, 77.6, 62.6), (87, 70, 82.6, 71.4), (87.6, 82, 82.8, 81.6), (82, 95, 78, 92.6), (74, 105, 71.6, 101.6), (62, 111, 61, 107.6), (48, 113.8, 48.4, 109.6), (34, 109, 37, 106), (28.4, 96, 33, 95), (30, 83, 34, 84)))
    return o


@card("Sea Turtle", (82.3, 14.4, 219.7, 39.3), corner=lambda k: flag_map(k, 256, 14.9, 29.6, INK, INK, INK), tag=("Share the Gulf", 97, 207.4, 138, 10.6, "#0c0c0e", "light"))
def sea_turtle(k):
    k.add(gulf_turtle())


@card("Share The Road", (105.4, 13, 224, 38.4), "#0b4c9c", corner=(256.8, 12.9), tag=("Share the Road Y'all", 102.6, 227, 137.2, 11.4, "#b81f2c", "narrow"), number=NUM)
def share_the_road(k):
    y, o, sk, sd, dk = "#e8b83c", "#d9782a", "#d98a5e", "#a24a34", "#16161c"
    panel(k, 38.4, "#0b4c9c", star(18.4, 40.6, 22, "#e6ecf2", .42), y0=6.6, y1=48)
    k.add(rect(59, 32.4, 38, 28.4, "#b81f2c"))
    b = blob("0,50! 10,46 22,43 34,43 42,46! 46,52 52,58 53,62! 52,68 46,70 40,70! 32,72 24,74 18,82! 10,84 0,82!", y) + blob("0,64! 12,62 24,66 34,68! 24,74 16,80 0,80!", o, opacity=.7) + blob("14,48! 26,45 36,46 40,50! 28,50 18,52!", "#f2d872")
    b += blob("0,82! 10,82 22,84 34,90! 44,96 46,102 40,108! 36,122 34,132 36,142! 14,142! 16,130 18,118 14,110! 6,108 0,106!", sk) + blob("0,82! 12,82 24,85 32,90! 28,100 22,108 16,110! 6,108 0,104!", dk) + blob("0,80! 12,80 26,86 38,92! 34,96 20,92 0,88!", o) + blob("24,114! 32,110 38,108! 34,122 32,134 34,142! 26,142! 26,130!", sd, opacity=.75) + blob("16,112! 20,118 18,130 16,142! 10,142! 12,128!", sd, opacity=.6) + blob("12,142! 16,132 24,136 30,134 34,142!", "#dfe5ec", stroke="#8a94a4", sw=.6)
    b += blob("40,68! 46,66 52,64! 60,76 72,88 82,96! 88,102 94,106! 92,112 88,113 84,108! 72,102 58,90 48,80!", sk) + blob("44,74! 56,86 70,98 84,106! 72,102 58,92 48,82!", sd, opacity=.7) + blob("76,98! 82,94 90,98 94,103! 90,107 84,106 78,103!", dk)
    # face, helmet and strap
    b += blob("44,45! 52,43 60,44 64,47! 63.6,50 65,52.6 64,54! 62,54.6 62.4,56.6 61,57.6! 60.6,60.6 57,62.6 53.6,61.6! 50,63 46,58 45,52!", sk, stroke="#7a3626", sw=.5) + blob("45,50! 49,54 53,60 53.6,61.6! 49,62 46,58!", sd) + pen("57.6,58.4 60,57.8 61.4,57.8", "#7a3626", .8) + pen("46,45 48.6,53 53.6,60.6", dk, 1.1) + pen("51,44.6 50.8,52 53.6,60", dk, .9) + blob("55.6,48! 60,47 64.6,48.4! 64,51.4 60,52 56.4,50.6!", dk) + pen("51,47.6 56,48.6", dk, .8)
    b += blob("36,35! 42,33 50,31 58,32 65,36 69,44! 69,50 66,48! 58,45 50,45 44,47! 42,42 40,38!", dk, stroke=WHITE, sw=.8) + "".join(pen(p, "#4a4f86", 1) for p in ("44,37 54,35 62,40", "46,41 56,39 65,45", "52,33 60,36 66,42"))
    # the bicycle
    b += pen("0,112 30,112 62,111", "#2c4a86", 3) + pen("0,110.8 30,110.8 60,110", "#9ab0d8", .8) + pen("62,102 64,116 74,142", "#2c4a86", 3) + pen("64,116 48,130 38,142", "#2c4a86", 2.8) + pen("60,98 60,102 74,100 84,104 86,112 82,120 72,118", "#3a5a96", 2.2) + blob("50,142! 56,130 68,126 80,125! 90,125 98,130! 98,127! 88,122 76,122 64,125 54,132 47,142!", "#5a3a30") + pen("58,142 66,132 80,130 96,134", "#b85a3a", 1) + blob("78,99! 82,96 92,104 91,111! 87,110 82,105!", dk)
    k.add(clip(k, "M7.6 26 H98 V141.6 H18 Q7.6 141.6 7.6 131 Z", b))


@card("Sheriff's Association of Texas", (80.7, 14, 219.3, 39.7), corner=(253.7, 14.4), tag=("SUPPORT YOUR SHERIFF'S OFFICE", 72.4, 227, 137.4, 5, "#a8182a", "black"))
def sheriffs(k):
    gd, dk, lt = k.lin([(0, "#a8925a"), (.5, "#8a7440"), (1, "#6e5a2c")]), "#2b2a22", "#c2ad74"
    cx, cy = 62, 76
    tips = [(62, 31), (105, 62), (88.6, 111), (35.4, 111), (19, 62)]
    inn = [(62 + 25 * math.sin(math.radians(a)), cy - 25 * math.cos(math.radians(a))) for a in (36, 108, 180, 252, 324)]
    pts = [p for t, i in zip(tips, inn) for p in (t, i)]
    k.add(poly([(round(x, 1), round(y, 1)) for x, y in pts], gd, stroke=dk, sw=2.4), poly([(round(cx + (x - cx) * .86, 1), round(cy + (y - cy) * .86, 1)) for x, y in pts], "none", stroke=dk, sw=.7), "".join(circle(x, y, 3, "#8a7440", stroke=dk, sw=1.1) for x, y in tips))
    k.add(circle(cx, cy, 21.6, gd, stroke=dk, sw=1), circle(cx, cy, 20.2, "none", stroke=lt, sw=.5), circle(cx, cy, 13.6, dk, stroke=lt, sw=.8), circle(cx, cy, 8.4, "#3a382c", stroke=lt, sw=.5), star(cx, cy, 5, lt, .42))
    k.add("".join(circle(round(cx + 7 * math.cos(math.radians(a)), 1), round(cy + 7 * math.sin(math.radians(a)), 1), .8, lt) for a in range(-60, 241, 20)), g(arc_text("STATE OF", 9.6, 0, 3, lt, span=100, family=SANS, weight="700") + arc_text("TEXAS", 9.4, 180, 3, lt, span=64, family=SANS, weight="700", inside=True), cx, cy), star(45, cy, 1.8, dk), star(79, cy, 1.8, dk), words("OF", 58.6, 65.4, 95, 3.8, dk, "black"))
    k.add(g(arc_text("ASSOCIATION", 15, 0, 4.4, dk, span=150, family=SANS, weight="800"), cx, cy))
    k.add(path("M30 60 L36 48 C50 40.6 74 40.6 88 48 L94 60 L85.6 58.6 C72 51.4 52 51.4 38.4 58.6 Z", gd, stroke=dk, sw=1.2), g(arc_text("SHERIFFS'", 49.6, 0, 6.8, dk, span=42, family=SANS, weight="900"), cx, 101.4))
    k.add(path("M36.4 96.6 C40 97.6 41.6 98.6 44 100 C56 104 68 104 80 100 C82.4 98.6 84 97.6 87.6 96.6 L87.4 104.6 C72 113 52 113 36.6 104.6 Z", gd, stroke=dk, sw=1.2), g(arc_text("TEXAS", 48, 180, 6.8, dk, span=30, family=SANS, weight="900", inside=True), cx, 58))


@card("Sickle Cell Disease Awareness", (80.7, 12.8, 215.3, 39), corner=None, tag=None)
def sickle_cell(k):
    m, d = "#8f1f3e", "#6a1230"
    pale = "".join(g(ribbon("#d9b0b4", "#c89aa0"), x, y, s, rotate=r) for x, y, s, r in ((30, 14, .34, 10), (68, 6, .5, -4), (82, 54, .46, 8), (94, 104, .46, 6), (10, 76, .52, -24), (14, 122, .4, -30), (60, 114, .36, 4)))
    k.add(clip(k, "M8 8H112V141H8Z", pale))
    left = "M66.6 29 C58 18.6 40 19 32 33 C26 44 28 60 38 74 L18.6 110 L30 128 L49 95 L69.6 128 L80.6 109 L58 78 C62 70 65 62 68 54 C62 63 50 64 42 56 C33 47 34 34 44 28 C52 24.6 60 25 66.6 29 Z"
    marks = "".join(path(f"M{x} {y} C{x + 4} {y - 1} {x + 6} {y + 3} {x + 4} {y + 6} C{x + 4} {y + 3} {x + 3} {y + 1} {x} {y} Z", d) for x, y in ((32, 40), (30, 50), (35, 60), (42, 66), (50, 64), (56, 68), (46, 74), (52, 78), (38, 80), (44, 86), (32, 90), (38, 96), (27, 100), (33, 106), (24, 110), (30, 116), (56, 92), (62, 98), (58, 104), (66, 106), (72, 108), (68, 116), (64, 110), (36, 32), (46, 24)))
    k.add(g(path(left, "#3a0a1a"), 1, .8), path(left, m), clip(k, left, marks), pen("38,74 41,70 44,67", "#dbe2ea", .9), pen("57.6,80 52,88 49,94", "#dbe2ea", 1))
    k.add(*(words(t, 40, x1, y, 5, INK, "black") for t, x1, y in (("SICKLE", 61, 40.6), ("CELL", 54.4, 46.6), ("MATTERS", 69, 52.4))))
    r = "#c4242c"
    k.add(path("M248.4 21.4 H252.4 V25.2 H256 V29.2 H252.4 V33 H248.4 V29.2 H244.6 V25.2 H248.4 Z", r), path("M250.4 21.4 H248.4 V25.2 H244.6 V29.2 H248.4 V33 H250.4 C253 29 253 25 250.4 21.4 Z", "#8a1620"), path("M250.6 23 C252.6 26 252.6 29 250.6 32", "none", stroke="#dbe2ea", sw=.6))
    k.add(words("Houston's", 257.6, 273, 23.4, 2.8, "#1d1c20", "light"), words("Sickle Cell", 257.6, 285, 28, 3.8, "#1d1c20", "sans"), words("Association", 257.6, 288.6, 33, 3.8, "#1d1c20", "sans"), words("Sickle Cell Association of", 251, 282, 37.6, 2.6, r, "script"), words("Houston", 262, 272, 42.4, 2.6, r, "script"), words("sicklecellhouston.org", 251, 285, 46.8, 2.6, "#1d1c20", "light"))


@card("Smile Texas Style", (104.6, 13, 223.6, 39.4), BLUE, corner=(256.4, 12.6), tag=None, number=NUM)
def smile_texas(k):
    w = "#eef1f5"
    panel(k, 97, "#b0123e")
    k.add(star(53.8, 31.6, 6.6, w, .42), star(53.8, 31.6, 3.4, "#b0123e", .3))
    for t, x0, x1, y in (("SMILE", 8.6, 89, 53), ("TEXAS", 20, 93, 73), ("STYLE", 9.4, 92.4, 92)):
        k.add(words(t[0], x0, x0 + 17.4, y + 1, 17.4, w, "slab"), words(t[1:], x0 + 18.4, x1, y, 13.4, w, "slab"))
    k.add(blob("8,56! 20,54 34,58 60,57.6! 44,61 24,59 12,59 9,62!", w), g(state(0, 0, 100, w), 38.6, 96, .306, sy=.29))


def ranger_bear():
    """A brown bear's face under a ranger's hat, 68 wide and 72 tall from 8.6, 40.6, as layers for k.add()."""
    br, dk, lt, hat = "#8a5236", "#3a231a", "#b5785a", "#e4cd9c"
    rnd = random.Random(14)
    face = "17,72! 20,70 28,72 42,71 58,72 66,70! 68,72 67,78 63,80! 63,86 64,94 61,100! 56,108 48,112 42,112! 34,111 24,107 19,98! 17,92 18,86 18,80! 14,78 14,74 17,72!"
    b = blob(face, br, stroke=dk, sw=.6) + blob("20,90! 26,98 36,96 42,100! 48,96 56,97 62,90! 62,100 54,109 42,112! 30,111 21,103!", dk, opacity=.8)
    b += "".join(line(round(x, 1), round(y, 1), round(x + (x - 41) * .07, 1), round(y + 2.6, 1), rnd.choice((lt, dk, "#6a3c26")), .7) for x, y in ((rnd.uniform(20, 62), rnd.uniform(78, 108)) for _ in range(120)) if (x - 41) ** 2 / 480 + (y - 90) ** 2 / 420 < 1)
    b += blob("16,73! 19,71 22,74 21,79! 17,78!", "#5a3222") + blob("61,74! 65,71 67,74 65,79! 62,78!", "#5a3222")
    b += blob("25,79! 28,73 35,73 39,78 38,84! 32,84 26,83!", dk) + blob("44,78! 48,73 55,73 58,79 57,83! 50,84 45,84!", dk) + blob("29,79! 32,76 36,77 37,80! 34,82 30,81.6!", "#e8d9c2") + blob("46,80! 48,76.6 52,76 55,79! 53,82 48,82!", "#e8d9c2") + "".join(circle(x, 79.8, 2.1, "#5a3420") + circle(x, 79.8, 1.2, "#0d0806") + circle(x + .6, 79.2, .45, WHITE) for x in (33.4, 50.6)) + blob("26.6,79.6! 30,75.6 35.6,75.4 38.4,79.8! 34,77.8 30,78!", dk) + blob("45.6,79.8! 48.4,75.4 54,75.6 57.4,79.6! 54,78 50,77.8!", dk)
    b += blob("35,84! 38,80 46,80 49,84! 50,90 51,96 48,99! 44,97 40,97 36,99! 33,96 34,90!", "#ecdcc4") + blob("38,82.6! 42,80.6 46,82.6! 46,86 42.6,88.4 42,88.4! 38,86!", "#141012") + pen("42.2,88.4 42.2,93", "#141012", .9) + pen("36,94.4 38.6,96 42.2,93.6 45.8,96 48.4,94.4", "#141012", 1.1) + pen("39.4,98 42.2,98.8 45,98", "#a08a74", .7)
    return (b, blob("9,69.4! 20,66 32,65.4 42,65.4 52,65.4 64,66 76,69! 70,72.6 56,73.4 42,73.6 28,73.4 14,72.6!", hat, stroke="#8a6a3a", sw=.7), path("M23.6 67.4 L24.6 55 C31 53 34.6 50 36 45 C38 41.6 46 41.6 48 45 C49.6 50 53 53 59.4 55 L60.4 67.4 C48 69.6 36 69.6 23.6 67.4 Z", "#efdcae", stroke="#8a6a3a", sw=.7), pen("38,44.6 40,50 39,54", "#b8955c", 1), pen("46,44.6 44,50 45,54", "#b8955c", 1), path("M23.6 65.8 C36 68.4 48 68.4 60.4 65.8 V68.4 C48 70.8 36 70.8 23.6 68.4 Z", "#3a2a1c"), words("SMOKEY", 27.4, 57, 63.8, 6.6, "#b8442a", "sans"))


@card("Smokey Bear", (81.7, 13.6, 218.7, 38.7), corner=(256.4, 14.9), tag=("PREVENT WILDFIRES", 71, 228.6, 137.8, 9, "#17161a", "sans"), n=6, cx=184.4)
def smokey(k):
    k.add(*ranger_bear())


@card("Space Shuttle Columbia", (107, 13.3, 225.4, 38.9), BLUE, corner=(257.8, 12.9), tag=("COLUMBIA REMEMBERED", 106, 225.6, 138.4, 11.6, "#c0202c", "serif"), number=NUM)
def columbia(k):
    b = rect(0, 0, 100, 150, k.lin([(0, "#8797be"), (.35, "#5a72a8"), (1, "#3f5a94")]))
    b += clip(k, ring(43, 118, 44, 44), rect(-2, 70, 92, 80, "#5b9ccf") + blob("6,92! 14,84 26,78 36,78! 40,84 30,90 34,96! 24,98 20,106 14,104! 10,112 4,110 0,102!", "#2f8f42") + blob("24,124! 34,118 46,120 58,122! 62,128 54,136 48,146! 34,146! 30,136 24,130!", "#2f8f42") + blob("66,92! 74,96 80,106 84,116! 78,120 72,110 66,102!", "#2f8f42") + "".join(pen(p, WHITE, w, opacity=.5) for p, w in (("2,116 18,112 30,114", 3), ("52,84 64,90 70,98", 3), ("60,130 72,126 84,130", 3), ("6,100 18,108 28,106", 2))))
    y = "#f4f08a"
    b += "".join(star(x, yy, 5.8, y, .42, opacity=.55) + star(x, yy, 4.4, "#fbfad8", .42) for x, yy in ((25, 26.4), (76, 26.4), (12, 40.4), (38.4, 40.4), (63.4, 40.4), (89.6, 40.4))) + star(50.4, 26, 5.8, y, .55, points=6, opacity=.55) + star(50.4, 26, 4.4, "#fbfad8", .55, points=6)
    panel(k, 97.6, "none", b)
    w, dk, sh = "#eef0f4", "#17171c", "#c9b9c0"
    # wings and tail, then the fuselage climbing to the upper right
    k.add(blob("7,113! 20,107 38,105! 36,112 30,115 12,117!", w, stroke=dk, sw=.8), blob("10,115! 24,110 36,108! 30,115 14,117!", dk), blob("40,92! 44,90 50,91! 48,98 44,104 40,106!", w, stroke=dk, sw=.8), blob("48,120! 56,112 64,98! 68,96 70,98! 62,116 54,132 45,138! 42,130 44,124!", w, stroke=dk, sw=.8), blob("64,98! 70,97 62,116 54,132 46,138! 54,126 60,112!", dk))
    k.add(blob("26,120! 32,112 46,96 62,78! 70,70 78,65 87,62.4! 93,62 93,68 90,74! 82,84 66,102 48,122! 42,128 34,126 28,124!", w, stroke=dk, sw=1), blob("90,74! 82,84 66,102 48,122! 44,126 38,127! 52,110 70,90 84,74!", sh), blob("93,68! 90,74 82,84 72,95! 78,84 86,72 88,66!", dk), blob("87,62.4! 93,61.6 93.4,68! 90,68 87,66!", dk), blob("71,72! 74,69 78,68 78,72! 75,76 72,76!", dk))
    k.add("".join(pen(p, dk, .6) for p in ("60,80 64,84 70,90", "46,96 52,101 58,108", "36,108 42,113 48,120", "66,74 72,80 77,86", "56,85 44,98 34,110")), blob("26,120! 24,124 28,129 32,128! 36,132 40,130 42,126! 34,126 28,124!", "#8a8f9a", stroke=dk, sw=.7), g(words("NASA", -5, 5, 0, 2.6, dk, "sans"), 53, 118, rotate=62))


@card("Spay. Neuter. Adopt", (80.7, 14.4, 219.7, 39.7), corner=(253.5, 14.9), tag=("ANIMAL FRIENDLY", 96, 208, 137.4, 7.2, "#a8182a", "black"))
def spay_neuter(k):
    n = "#14386e"
    panel(k, 72.6, "#ab1a2a", blob("28,54 34,58 33,69 27,73 22,66 22,58", n) + blob("46,49 53,53 54,64 49,69 42,66 40,56", n) + blob("62,64 68,67 69,76 63,83 57,78 57,69", n) + blob("17,71 22,75 23,84 17,87 12,80 12,74", n) + blob("40,75 48,78 54,88 62,95 60,105 50,105 40,107 30,110 26,102 30,92 32,80", n))
    k.add(*(words(t, 13.6, x1, y, 8.2, "#f0f2f5", "black") for t, x1, y in (("SPAY.", 48.4, 69.6), ("NEUTER.", 67, 85.4), ("ADOPT.", 58.6, 101))))


@card("State Capitol", (94, 13.2, 230.6, 38.4), corner=None, tag=("STATE CAPITOL", 101.4, 219.6, 136.8, 9.6, "#ab7a3c", "slab"))
def state_capitol(k):
    s, lt, dk, md = "#cf9a4c", "#ecc483", "#6a4218", "#a8742e"
    bg = rect(0, 0, 90, 150, k.lin([(0, "#123c44"), (.5, "#16524e"), (1, "#0f3a40")])) + "".join(pen(p, "#1f6f5e", 4, opacity=.35) for p in ("6,20 30,16 60,22", "50,30 70,34 90,30", "6,48 20,44 34,50", "60,56 76,60 90,54", "4,76 12,74 20,80", "74,84 82,86 90,82"))
    b = ""
    # statue, lantern, ribbed dome
    b += path("M41.6 14 L42 8.6 H44 L44.4 14 L45.6 20 H40.4 Z", lt, stroke=dk, sw=.4) + path("M38 34 L39 24 H47 L48 34 Z", s, stroke=dk, sw=.6) + rect(37.6, 22.6, 10.8, 2, lt, stroke=dk, sw=.4) + rect(36.6, 33.4, 12.8, 2.4, lt, stroke=dk, sw=.4) + "".join(rect(x, 26, 1.4, 6.6, dk) for x in (40.4, 42.6, 44.8)) + path("M37 42 L38 35.8 H48 L49 42 Z", s, stroke=dk, sw=.5)
    b += path("M24.6 60 C25 50 32 43 37.6 41 H48.4 C54 43 61 50 61.4 60 Z", s, stroke=dk, sw=.7) + "".join(path(f"M{43 + (x - 43) * .32:.1f} 41 C{43 + (x - 43) * .78:.1f} 46 {x} 52 {x} 60", "none", stroke=c, sw=q) for x, c, q in ((29, md, 1), (33.6, lt, 1.2), (38.4, md, 1), (43, lt, 1.2), (47.6, md, 1), (52.4, lt, 1.2), (57, md, 1)))
    for y0, x0, h, n in ((60, 23.6, 9, 9), (71, 20.4, 11.6, 10), (86, 16.4, 20, 10)):
        x1 = 86 - x0
        b += rect(x0 - 1.6, y0, x1 - x0 + 3.2, 2.4, lt, stroke=dk, sw=.5) + rect(x0, y0 + 2.4, x1 - x0, h, s, stroke=dk, sw=.5)
        p = (x1 - x0) / n
        for i in range(n):
            xx = x0 + p * i + p * .24
            b += path(f"M{xx:.1f} {y0 + h + .6:.1f} V{y0 + 5.4:.1f} Q{xx + p * .26:.1f} {y0 + 3.2:.1f} {xx + p * .52:.1f} {y0 + 5.4:.1f} V{y0 + h + .6:.1f} Z", dk) + rect(round(x0 + p * i - .6, 1), y0 + 3, 1.2, h - .8, lt)
    b += rect(12.8, 83.6, 60.4, 3, lt, stroke=dk, sw=.5) + rect(13.6, 106.4, 58.8, 3, lt, stroke=dk, sw=.5) + rect(15, 109.4, 56, 11, s, stroke=dk, sw=.5) + "".join(rect(x, 111.6, 3, 6, dk) for x in range(18, 70, 8)) + rect(0, 119.4, 90, 30, s) + rect(0, 119.4, 90, 2.6, lt, stroke=dk, sw=.5) + rect(0, 131, 90, 2, lt, stroke=dk, sw=.4) + "".join(rect(x, 123.4, 3.6, 6, dk) for x in range(10, 88, 8)) + "".join(rect(x, 134.4, 3.6, 8, dk) for x in range(10, 88, 8)) + rect(0, 112, 13, 8, s, stroke=dk, sw=.5) + rect(73, 116, 16, 4, s, stroke=dk, sw=.5)
    b += rect(62, 41, 10, 100, "#4a2c0c", opacity=0) + path("M56 44 C60 50 61.4 55 61.4 60 H64 L66 71 L69.6 84 V120 H60 V60 C60 54 58 48 56 44 Z", "#5a3410", opacity=.32)
    panel(k, 88.8, "none", bg + b)


@card("State Fair of Texas", (80.7, 14, 219.3, 39.7), corner=None, tag=None, n=6, cx=184.4)
def state_fair(k):
    n, y, r, sk = "#12344e", "#ecce1c", "#cc2430", "#f0bfa4"
    band(k, n, 122.6)
    k.over(words("THE MOST", 80, 117, 137.4, 8.6, "#e4ebf1", "narrow"), words("Texan", 122, 150, 137.4, 9, "#e4ebf1", "script"), words("PLACE ON EARTH!", 154, 221, 137.4, 8.6, "#e4ebf1", "narrow"))
    # brim, crown, face in shadow and light, bandana
    k.add(blob("27,62! 28,56 32,55.4 38,56 43,57.6! 45,60 46,62! 56,66 61,74 60,84! 58,92 52,96 46,98! 30,102 16,96 13,84! 12,72 19,64 27,62!", n), path("M36.6 60.6 C49 61 57 69 56.6 80 C56 90 50 95 44 96 C52 88 54 76 48 71 C40 64 28 66 24 76 C18 68 26 60.6 36.6 60.6 Z", y))
    k.add(blob("28,74! 32,72 40,72 47,72! 50,80 49,90 44,96! 38,100 32,98 28,92! 26,86 26,80!", sk), blob("24,74! 26,70 34,68 42,68 48,72! 44,75 38,73 34,76! 32,78 34,83 32,88! 34,94 38,98 42,99! 32,101 26,94 24,86!", n), blob("48,76! 51,76 51,82 48,86!", sk, stroke=n, sw=.6), pen("36,78.6 39,77.4 41,78.6", n, 1.1), pen("43.6,78.4 46,77.4 48,78.6", n, 1.1), circle(38.8, 81, .9, n), circle(45.6, 80.8, .9, n), pen("42.4,80 43.6,85.6 41.4,86.6", n, .9), blob("36,89! 40,91 45,90 47,88! 46,93 41,94.4 37,92!", WHITE, stroke=n, sw=.7), pen("40,96.6 42.6,97 45,96", n, .8))
    k.add(blob("20,98! 28,102 40,103 52,97! 58,99 58,103 53,104! 56,107 56,109 50,106! 38,109 26,107 20,102!", r, stroke=n, sw=1), pen("26,104 38,105.4 50,102", n, .6))
    k.add(path(ring(59.6, 51.4, 18.6, 12.4), "#e6ebf1", stroke=n, sw=1), path("M50 60 L45.6 65 L56 62.4 Z", "#e6ebf1"), pen("50,61.4 45.6,65.4 56,63.4", n, .9), words("HOWDY", 47.6, 71.6, 52.6, 8.4, n, "thin", stroke=n, sw=.4), words("FOLKS!", 47.4, 71.6, 58.4, 4, n, "black"), words("BIG TEX.", 30, 60.6, 116.2, 4.4, n, "sans", ls=.8))
    k.add(words("STATE FAIR", 251.6, 282.6, 23.6, 4.8, n, "sans"), words("OF", 265, 269.4, 28, 2.4, n, "sans"), rect(252, 26.4, 11.6, .5, n), rect(271, 26.4, 11.6, .5, n), words("TEXAS", 251.6, 282.6, 36.6, 7.4, n, "black"))


@card("Stop Child Abuse", (105.8, 15.8, 220, 41), corner=(253.6, 15.4), tag=("STOP CHILD ABUSE", 98.8, 227, 136.4, 10, "#c8242c", "hand"))
def stop_child_abuse(k):
    gd = "#ecb54a"
    panel(k, 96.8, "#0a6fb2")
    for p, c in (("40,38! 44,36 47,40 47,46 50,54 53,64 49,67 45,64! 44,56 41,50 39,44!", "#6fae3a"), ("63,40! 67,38 69,42 67,49 68,58 67,66! 62,68 60,65! 61,56 62,50 61,44!", "#e09a4a"), ("20,52! 25,48 30,51 31,56 35,62 36,69 34,72! 29,70 26,64 24,58!", "#d97cb8"), ("9,76! 13,72 18,75 24,80 29,83 28,90! 22,92 15,88 10,82!", "#a6d8f2"), ("86,68! 92,66 94,70 90,78 87,83! 87,92 85,96 81,95! 82,88 83,80 83,72!", gd), ("54,73! 62,68 69,71 69,79! 64,84 56,83 53,79!", gd), ("30,98! 30,86 38,78 46,73 52,72! 50,80 54,84 48,88! 42,94 36,99!", gd), ("38,95! 46,94 54,97 57,103! 60,110 58,116 52,117! 44,115 36,108 36,102!", gd), ("75,83! 78,90 79,99! 74,108 66,113 60,111! 58,104 62,97 70,92!", gd)):
        k.add(blob(p, c))
    k.add(path("M56 98.6 C48 93 48 87 52.6 87 C55 87 56 88.6 56.4 90 C57 88 58.4 85.8 61 86.4 C65 88 62 94.6 56 98.6 Z", "#d8262e"))


@card("Stop Human Trafficking", (84.3, 13, 214, 38), corner=(253.6, 12.4), tag=(("REPORT:", 82.4, 112.4, 136, 8.4, "#17161a", "narrow"), ("iWatchTX.org", 114, 215.6, 136, 10.6, "#c8202c", "narrow")))
def trafficking(k):
    n, r = "#2b3a94", "#d2262c"
    k.add("".join(g(rect(-2.3, -5.4, 4.6, 10.8, n, 2.3), x, y, rotate=a) for x, y, a in ((14.6, 65.4, -42), (33.4, 50.4, -26), (60, 44, 0), (86.6, 50.4, 26), (105.4, 65.4, 42))))
    k.add(path("M21.6 77.4 C36 54 82 52 98.6 77.4 C82 101.6 36 101.6 21.6 77.4 Z", INK), path("M29.4 77.4 C38 66 48 62 60 62 C72 62 82 66 90.6 77.4 C82 89 72 92.6 60 92.6 C48 92.6 38 89 29.4 77.4 Z", "#eef1f5"), circle(60, 77.4, 17.4, INK), circle(60, 77.4, 14.2, r))
    hb = "#4db4dc"
    k.add("".join(line(*q, hb, 3, cap="round") for q in ((57, 79, 50.6, 72), (58.4, 77, 54.6, 67), (60.4, 76, 60.4, 65), (62.4, 77, 66, 67.4), (63.6, 82, 69, 76.4))), blob("56,77! 60,75 64.4,77! 65,82 63.6,85 63.6,91.4! 56.4,91.4! 56.6,86 55,82!", hb))
    k.add(words("STOP", 22, 51.4, 114.4, 14.4, r, "thin", stroke=r, sw=1), words("HUMAN", 53, 98, 107.6, 7.8, INK, "sans"), words("TRAFFICKING", 53, 98, 114.4, 4.8, INK, "sans"))


@card("Take Care of Texas", (91.4, 14.4, 209, 36), corner=lambda k: state(258.8, 14, 29.6, INK), tag=("TakeCareOfTexas.org", 82, 219, 136.4, 10.8, "#33261c", "impact"))
def take_care(k):
    rnd = random.Random(30)
    r, d = "#a8382c", "#33261c"
    m = rect(0, 0, 110, 150, "#ddd5c4")
    for _ in range(70):
        x, y, a = rnd.uniform(4, 108), rnd.uniform(6, 142), rnd.uniform(0, 6.28)
        pts = [(x, y)]
        for _ in range(3):
            a += rnd.uniform(-.7, .7)
            q = rnd.uniform(8, 20)
            pts.append((pts[-1][0] + q * math.cos(a), pts[-1][1] + q * math.sin(a)))
        m += pen(" ".join(f"{u:.1f},{v:.1f}" for u, v in pts), rnd.choice(("#c2b59a", "#cfc4ae", "#b9ab90")), round(rnd.uniform(.4, 1.1), 1))
    panel(k, 109, "none", m, y0=6.8)
    k.add(*(words(t, x0, x1, y, c, f, "slab", stroke="#ece6da" if q else f, sw=q or .3) for q in (2.6, 0) for t, x0, x1, y, c, f in (("Take", 10.6, 42.6, 35.6, 8.6, r), ("Care", 45.6, 81.6, 40.6, 8.6, r), ("of", 10.8, 23, 45, 6.6, r), ("Texas", 26.6, 97.6, 54.6, 16, d))))
    k.add(*(words(t, x0, x1, y, 13.6, "#a4452f", "georgia") for t, x0, x1, y in (("It's the", 29, 87, 75.6), ("only one", 21.4, 94, 97), ("we've got.", 16.4, 99, 118.6))))


@card("Texans Conquer Cancer", (99.7, 14.4, 217, 39.4), BLUE, corner=(258, 13.9), tag=None, number=NUM)
def conquer_cancer(k):
    b, w, r = "#0a5fa6", "#eef1f5", "#b81f2b"
    k.add(path("M82 120 H292.4 V134.4 Q292.4 142.4 284.4 142.4 H82 Z", r))
    panel(k, 82.8, b)
    h = "M44 88 C30 80 12 64 10.6 46 C10 30 24 21 36 25 C40 26.6 42.6 29.6 44.4 33 C48 26 56 22 64 23 C74 25 79 34 78 46 C76 64 58 80 44 88 Z"
    k.add(path(h, w, stroke=w, sw=3), clip(k, h, rect(8, 20, 36, 72, b) + rect(44, 20, 40, 36, w) + rect(44, 56, 40, 36, r) + star(29, 49.4, 14.6, w, .42)), path(h, "none", stroke=b, sw=.8))
    k.add(*(words(t, x0, x1, y, 8, w, "sans") for t, x0, x1, y in (("TEXANS", 20.6, 65.6, 101), ("CONQUER", 14.6, 71.6, 112.4), ("CANCER", 20.6, 66, 123.4))))
    k.over(words("Support Patient Services", 91.6, 228.4, 136.4, 8.6, w, "light", style="italic"))


@card("Texas is Home", (82, 12.6, 217, 37.7), corner=(254, 14.9), tag=("TEXAS IS HOME", 105.6, 194, 138, 8.2, "#b3202c", "serif"))
def texas_is_home(k):
    b, y, gr, ink = "#2f4fa0", "#e2ac2c", "#8ec08a", "#4a3a28"
    k.add(blob("10,18! 16,12 26,14 34,10 44,14 54,10 64,14 72,16! 72,30 70,40 76,42! 86,40 94,44 96,54 92,64 98,76 94,90 86,100 90,112! 80,120 20,120 12,112 14,96 10,80 14,60 10,44 12,30!", "#8fd0dc"), blob("16,20! 24,16 26,30 20,44 14,40!", "#5ab6cc", opacity=.6), blob("76,50! 86,46 92,58 84,72 78,70!", "#5ab6cc", opacity=.6), blob("8,128! 20,122 60,124 92,124 100,130! 92,138 60,141 24,140 10,136!", "#c6dea6"))
    k.add(rect(28, 16, 9, 24, "#b0503a", stroke="#6a2a1c", sw=.6), "".join(line(28, y0, 37, y0, "#e0a890", .6) for y0 in range(19, 38, 3)), path("M31 26 H66.6 L73 48 H26.4 Z", "#eef0f4", stroke=ink, sw=.7), path("M31 26 H46 L43.4 48 H26.4 Z", b), path("M44.8 37 H70 L73 48 H43.4 Z", "#c8302e"), star(36, 37.6, 7.6, "#f4f4f0", .42, rot=-84))
    k.add(path("M28 48 H71 L70 123 H29 Z", y, stroke=ink, sw=.8), path("M28 48 H34 L34 123 H29 Z", "#c98f1c", opacity=.5), "".join(rect(x, 55, 5, 20, b, stroke=ink, sw=.4) for x in (30, 42.4, 51, 63.6)), "".join(rect(x, 55.6, 7.2, 19, "#dceaf2", stroke=ink, sw=.4) + line(x + 3.6, 55.6, x + 3.6, 74.6, WHITE, .9) + line(x, 62, x + 7.2, 62, WHITE, .8) + line(x, 68.4, x + 7.2, 68.4, WHITE, .8) for x in (35.1, 56.2)))
    k.add(path("M42 100 L49.6 83.6 L57 100 Z", "#dceaf2", stroke=b, sw=1.4, join="round"), rect(43.6, 100.6, 12, 22.4, "#c98a34", stroke=ink, sw=.8), "".join(rect(x, yy, 3.6, 7.6, "#e2ac5a", stroke=ink, sw=.4) for x in (45.2, 50.4) for yy in (103, 113)), "".join(path(f"M{x} 118 V97 C{x} 92 {x + 7} 92 {x + 7} 97 V118 Z", "#dceaf2", stroke=ink, sw=.5) + line(x + 3.5, 94, x + 3.5, 118, WHITE, .9) + line(x, 102, x + 7, 102, WHITE, .8) + line(x, 110, x + 7, 110, WHITE, .8) for x in (31, 60)), path("M42 123.4 H57 L58.4 128 H40.4 Z", "#d9c8a0", stroke=ink, sw=.5), words("WELCOME", 43, 56, 127, 2.4, ink, "hand"))
    for base, top in (((26, 140), (16.6, 68)), ((68, 140), (86, 68))):
        s = -1 if base[0] < 40 else 1
        k.add(pen(f"{base[0]},{base[1]} {(base[0] + top[0]) / 2 + s * 2},{(base[1] + top[1]) / 2 + 6} {top[0]},{top[1]}", "#4f8a3a", 1.4))
        for i in range(13):
            t = i / 12
            x, yy = top[0] + (base[0] - top[0]) * t * .9 + s * 2 * math.sin(t * 3), top[1] + 4 + 60 * t
            d = (1 if i % 2 else -1) * (1.6 + 3.6 * t)
            k.add(g(blob("0,3! -4,2 -5,-2 -2.4,-4.6! 0,-2.6 .6,0!", "#c9b6dc" if i < 2 else b, stroke="#2a2f70", sw=.35) + blob("0,3! 4,1.6 4.4,-2 2,-4! 0,-2 -.4,.6!", "#dccfe8" if i < 2 else "#6a62b8", stroke="#2a2f70", sw=.35), round(x + d, 1), round(yy, 1), round(.7 + .55 * t, 2), rotate=d * 7))
        k.add(blob(f"{base[0]},{base[1] - 6}! {base[0] - 6},{base[1] - 10} {base[0] - 9},{base[1] - 7}! {base[0] - 5},{base[1] - 3}!", gr), blob(f"{base[0]},{base[1] - 6}! {base[0] + 6},{base[1] - 10} {base[0] + 9},{base[1] - 7}! {base[0] + 5},{base[1] - 3}!", gr))
    k.over(star(100.4, 134.4, 3.2, "#1f4f9c", .42), star(199.6, 134.4, 3.2, "#1f4f9c", .42))
