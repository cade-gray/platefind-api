"""Arkansas's organization, cause and occupation plates, drawn against the
Department of Finance and Administration's plate pages (see ar.py for the
frame). Positions are the state's images scaled to the kit's 300x150 units.

Organizations' marks become plain lettering or a generic shape in the same
colours and place; the portrait on the King plate is an anonymous man."""

import math

from ar import (_ADV, CRIMSON, INK, ar, bottom, diamond_base, frame, number, stacked, wordmark)
from kit import (CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, path, poly, rect, star, text)

HAND = "'Bradley Hand','Chalkboard SE','Comic Sans MS','Segoe Print',cursive"
PRINT = "'Chalkboard SE','Comic Sans MS','Segoe Print',cursive"
GREY = "#b4b4b4"
THIN = "#c9cdd2"


# ---------------------------------------------------------------- helpers

def state(fill, x=0, y=0, s=1, stroke=None, sw=None):
    """Arkansas in a 72x64 box: straight north and south lines, the bootheel
    notch at the north-east corner and the Mississippi down the east side."""
    return g(path("M0 0 L67 0 C67.8 1.4 66.6 2.6 66 3.6 C65 5 63.8 6.2 63.2 8 L72 8 C71.6 9.6 72.2 11 70.8 12 "
                  "C69.2 13 70 14.2 69 15.4 C67.4 16.6 68.2 18 67 19.4 C65.6 20.6 66.4 22.2 65.2 23.6 "
                  "C63.6 25 64.4 26.6 63 28 C61.6 29.4 62.2 31.2 60.8 32.6 C59.2 34 59.8 35.8 58.4 37.2 "
                  "C56.8 38.8 57.4 40.4 56.2 42.2 C54.8 43.8 55.6 45.4 54.4 47 C53.2 48.8 53.8 50.6 53 52.6 "
                  "C52.2 54.6 53.2 57 52.6 59.6 L52.4 63.6 L7 63.6 L7 53.2 C4.8 53.4 2.6 52.8 1 52.8 "
                  "C1.6 44 .8 36 1.4 27 Z", fill, stroke=stroke, sw=sw, join="round"), x, y, s)


def clip(k, name, d):
    """Define a clip path from path data; returns a function wrapping art in it."""
    cid = k.id(name)
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    return lambda art: f'<g clip-path="url(#{cid})">{art}</g>'


_WIDE = {"I": .34, " ": .42, "'": .28, "M": 1.16, "W": 1.28, "L": .84, "F": .86, "E": .9, "T": .88}


def arc_text(cx, cy, r, body, size, fill, mid=-90, spread=None, family=SANS, weight="700", inside=False):
    """Letters set one by one around a circle, centred on the angle `mid`.
    `r` is the baseline radius; `inside` turns them to read along the bottom."""
    widths = [_WIDE.get(ch, 1) for ch in body]
    total = sum(widths)
    spread = spread or math.degrees(total * size * .72 / r)
    step = spread / total
    out, acc = "", 0
    for ch, w in zip(body, widths):
        off = (acc + w / 2) * step - spread / 2
        acc += w
        a = mid - off if inside else mid + off
        x, y = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
        if ch != " ":
            out += text(round(x, 2), round(y, 2), ch, size, fill, weight, family, rotate=round(a + (-90 if inside else 90), 1))
    return out


def along(p0, p1, p2, p3, n):
    """n points along a cubic, each with its direction in degrees."""
    pts = []
    for i in range(n):
        t = i / (n - 1)
        u = 1 - t
        x = u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0]
        y = u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]
        dx = 3 * u * u * (p1[0] - p0[0]) + 6 * u * t * (p2[0] - p1[0]) + 3 * t * t * (p3[0] - p2[0])
        dy = 3 * u * u * (p1[1] - p0[1]) + 6 * u * t * (p2[1] - p1[1]) + 3 * t * t * (p3[1] - p2[1])
        pts.append((round(x, 2), round(y, 2), round(math.degrees(math.atan2(dy, dx)), 1)))
    return pts


def mirror(art, cx):
    """The art and its reflection about x = cx."""
    return art + f'<g transform="translate({2 * cx} 0) scale(-1 1)">{art}</g>'


def spaced(k, chars, x0, x1, fill=INK, y=114.5, cap=66, gap=6, bold=2, edge=None, ew=.7):
    """The serial with clear gaps between the characters, as the state's wide
    four-letter serials are set. Fills x0..x1; a space is half a letter."""
    units = [.36 if c == " " else _ADV.get(c, .6) for c in chars]
    each = (x1 - x0 - gap * (len(chars) - 1)) / sum(units)
    x = x0
    for c, u in zip(chars, units):
        if c != " ":
            number(k, c, round(x, 2), round(x + u * each, 2), fill, y, cap, bold, edge=edge, ew=ew)
        x += u * each + gap


def causes(k, letters, chars, fill=INK, edge=None, letter_fill=None):
    """The usual layout: two stacked letters, then four tall characters."""
    stacked(k, letters, 111, letter_fill or fill, 48, 114.5, 22, edge=edge)
    spaced(k, chars, 134, 284, fill, edge=edge)


# ---------------------------------------------------------------- 85-91

@ar("Amateur Radio")
def amateur_radio(k):
    # the diamond is a faint ghost behind the call sign
    from ar import diamond
    diamond(k, 150, 53, 82, 60, .8)
    frame(k, k.lin([(0, "#cfdcf5"), (.3, "#e2e9f8"), (.75, "#f6f8fd"), (1, "#f3f5fc")]), "#96243f", head_x=147, head_y=43,
          head_w=142, head_h=32)
    number(k, "KI5MN", 66, 232, "#231f20", 121, 65)
    bottom(k, "AMATEUR RADIO", "#231f20", 88, 13.5, y=140, x=150, family=CONDENSED)


@ar("AR Tennis")
def tennis(k):
    k.face = k.lin([(0, "#6aaee4"), (.16, "#8ec3ea"), (.42, "#cfe5ee"), (.62, "#d6ecdf"), (.82, "#b4dba6"), (1, "#97cd88")])
    # racket head lying flat, running off the left edge
    head = "M-4 40 C24 32 66 32 86 42 C102 50 102 64 88 76 C68 88 34 91 -4 93 Z"
    k.add(path("M-4 93 C34 91 68 88 88 76 C102 64 102 50 90 44 C108 50 110 68 96 82 C76 98 34 101 -4 103 Z",
               k.lin([(0, "#8fa3a6"), (1, "#5f7375")])),
          path("M88 41 C106 48 108 64 94 78", "none", stroke="#b9ccd0", sw=1.2))
    net = clip(k, "net", head)
    strings = "".join(line(-60 + i * 7, 30, 10 + i * 7 + 34, 96, "#5d7378", .55) for i in range(0, 24))
    strings += "".join(line(-10, 34 + i * 5.4, 116, 18 + i * 6.4, "#5d7378", .55) for i in range(0, 15))
    k.add(path(head, "#dbe9ec", .35), net(strings), path(head, "none", stroke="#71878b", sw=1.3))
    # ball
    k.add(ellipse(62, 115.5, 29, 4, "#4f6b4a", .55))
    k.add(circle(62, 84, 31.2, k.rad([(0, "#f0ee6a"), (.55, "#dfe14b"), (.85, "#c2c838"), (1, "#93982a")], .55, .38, .68)))
    seam = clip(k, "ball", "M30.8 84 A31.2 31.2 0 1 1 93.2 84 A31.2 31.2 0 1 1 30.8 84 Z")
    k.add(seam(path("M56.5 50 C53 64 44 78 28 82", "none", stroke="#8c7a3a", sw=3.4) +
               path("M57.2 50 C53.8 64.6 44.6 78.8 28 83", "none", stroke="#fffdf0", sw=2.2) +
               path("M96 83.5 C80 88 70 100 65.6 118", "none", stroke="#8c7a3a", sw=3.4) +
               path("M96 84.5 C80.8 89 71 100.6 66.6 118", "none", stroke="#fffdf0", sw=2.2)))
    frame(k, k.face, "#c4282d", box="#8fb3c9", hole_edge="#7fa3b5", head_x=150, head_y=43, head_w=141, head_h=35)
    stacked(k, "TS", 111, "#3b3738", 48, 114.5, 20, edge="#8d9290", ew=.5)
    spaced(k, "AAAA", 134, 283, "#3b3738", edge="#8d9290", ew=.6)
    bottom(k, "PLAY TENNIS", "#b3272d", 123, 18, y=140)


@ar("Arkansas Court Appointed Special Advocates")
def casa(k):
    # the charity's mark becomes a plain heart outline around a child with raised arms
    k.add(path("M50 62 C44 50 31 47 26.5 55 C23 62 26 71 32 78 C28.6 70 27.6 62 31 58 C36 53 44 58 50 64 "
               "C56 58 65 51 71 55 C76 59 75 66 71.5 73 C78 66 80 57 75.5 51.5 C69 45 56 50 50 62 Z", "#d5342c"),
          ellipse(50, 73.5, 4.3, 5.4, "#0d3d73"),
          path("M32 76 C38 83 44 84.5 50 84.5 C58 84.5 66 78 72 68.5 C73.4 67 76 68.4 75.2 70.4 C71 79 64 86 57.4 89.4 "
               "C60 96 63.4 102 67 108.4 C68 111 65 112.4 63.4 110.4 C59.4 103.6 55 98 50.4 95.6 C46 97 42.4 101 39.4 105 "
               "C37.6 106.6 35.4 105 36.4 102.8 C39 97.6 42 93.4 44.4 89.4 C39 87 34 83 30.2 78 C29.6 75.8 31 75 32 76 Z",
               "#0d3d73"),
          text(50, 124, "CASA", 10.5, "#33475c", "700", SANS, ls=1.6))
    frame(k, k.lin([(0, "#bcd9ec"), (.14, "#dcebf5"), (.34, "#ffffff"), (1, "#ffffff")]), "#d63a30", box=THIN,
          hole_edge="#d5e2ec", head_x=149, head_y=42.5, head_w=140, head_h=33)
    causes(k, "CA", "AAAA", "#0c4583")
    k.over(text(99, 142, "I", 28, "#d5342c", "700", OLDSERIF),
           text(108, 139.5, "am for the child", 13, "#1b3f73", "700", SANS, "start", fit=92))


@ar("Arkansas Down Syndrome Association")
def down_syndrome(k):
    diamond_base(k, sky="#8dfdfb", head="#8b0b33", box="#5d7f80")
    k.over(rect(79, 121.5, 144, 17, "#dfe5e4", rx=.6),
           text(141, 134, "Down Syndrome Awareness", 11.4, "#16205f", "700", OLDSERIF, fit=106))
    # a small state outline crossed by a blue and yellow awareness ribbon
    k.over(state("#f7f9f8", 201, 123.4, .2, "#4a5560", 4),
           path("M203.6 124.6 C205.2 123.4 207 124.4 207 126 L215 133.8 L212.6 136 L204 128 Z", "#1a2768"),
           path("M206.8 125 C208 127 207 130 206.4 132 L208.6 136 L204.4 137 L204.2 131 C205.4 129 206.4 127 206.8 125 Z", "#d6d83a"))


@ar("Arkansas Municipal Police Association")
def municipal_police(k):
    blue = "#33319a"
    k.add(path("M0 0 L71 0 C66 10 65 24 67 34 C70 50 81 76 81 104 C81 122 70 134 67 150 L0 150 Z", blue),
          rect(3.4, 3.4, 293.2, 143.2, "none", rx=8, stroke=blue, sw=2.6))
    # the state in black with a thin blue line
    k.add(state("#0a0a0c", 16.4, 49.6, 1, "#ffffff", 5.4))
    band = clip(k, "band", "M10 76 L92 76 L92 92 L10 92 Z")
    k.add(state("#0a0a0c", 16.4, 49.6), band(state(blue, 16.4, 49.6)))
    frame(k, "#ffffff", blue, box=THIN, hole_edge="#d2d2de", left=False, head_x=151, head_y=42.5, head_w=140, head_h=33)
    causes(k, "LO", "AAAA", "#231f20")
    bottom(k, "Protect & Serve", blue, 141, 18, x=150, y=137, family=SCRIPT)


@ar("Arkansas Rice Council")
def rice_council(k):
    k.face = k.lin([(0, "#a9dcf2"), (.25, "#cfeaf6"), (.6, "#dff0f8"), (.85, "#f2f8fb"), (1, "#ffffff")])
    puff = k.rad([(0, "#ffffff"), (.35, "#ffffff", .8), (1, "#ffffff", 0)], r=.5)
    for x, y, rx, ry, o in ((70, 14, 26, 5, .7), (150, 8, 46, 5, .6), (250, 18, 34, 7, .6), (225, 48, 60, 7, .5),
                            (110, 66, 34, 8, .5), (285, 80, 40, 10, .45), (150, 122, 60, 12, .6)):
        k.add(ellipse(x, y, rx * 1.3, ry * 1.6, puff, o + .3))
    # green blades and drooping panicles of ripe rice
    k.add(path("M0 92 C12 96 30 100 46 112 C52 122 52 132 46 140 L34 134 C22 124 10 112 0 104 Z", "#a9b23c", .9),
          path("M0 60 C16 66 34 76 40 98 C42 112 36 122 28 126 C16 116 6 104 0 98 Z",
               k.rad([(0, "#d9c04a", .95), (.6, "#dcc65c", .7), (1, "#e6d584", 0)], .2, .6, .75)))
    for d, c, w in (("M0 104 C24 94 58 76 96 57", "#8c9a34", 1.8), ("M0 82 C26 96 40 112 48 134", "#a9b03a", 2.2),
                    ("M6 104 C16 116 26 126 38 134", "#7f9430", 2.4), ("M20 122 C28 104 34 86 36 68", "#b6b440", 1.8)):
        k.add(path(d, "none", stroke=c, sw=w, cap="round"))
    stems = (((-2, 70), (20, 46), (58, 38), (94, 76)), ((-2, 84), (18, 52), (62, 50), (88, 108)),
             ((-2, 60), (14, 46), (34, 42), (56, 62)), ((4, 96), (18, 66), (48, 62), (66, 100)),
             ((2, 100), (14, 78), (36, 76), (52, 116)), ((0, 74), (10, 66), (24, 74), (32, 118)),
             ((4, 106), (18, 88), (30, 92), (42, 128)), ((-2, 92), (8, 84), (18, 88), (24, 124)),
             ((-2, 66), (10, 58), (28, 60), (44, 104)), ((8, 110), (16, 100), (24, 102), (34, 134)))
    for n, st in enumerate(stems):
        pts = along(*st, 30 if n < 2 else 24)
        k.add(path(f"M{st[0][0]} {st[0][1]} C{st[1][0]} {st[1][1]} {st[2][0]} {st[2][1]} {st[3][0]} {st[3][1]}", "none",
                   stroke="#a78f35", sw=.8))
        for i, (x, y, a) in enumerate(pts[3:]):
            side = 1 if i % 2 else -1
            rad = math.radians(a + side * 62)
            gx, gy = x + 2.3 * math.cos(rad), y + 2.3 * math.sin(rad) + .8
            k.add(ellipse(round(gx, 1), round(gy, 1), 2.3, 1.05, ("#d9b445", "#c69a30", "#e6cb6a")[(i + n) % 3],
                          rotate=round(a + side * 32)))
    # mallard drake: glossy green head, white collar, brown breast, rising from the corner
    k.add(path("M36 150 C35 143 38 136 45 130.6 C50 127.4 56 128 60.4 130 C61.4 137 58 144 55 150 Z", "#3a2a26"),
          path("M45 130.8 C50 127.6 56 128 60.4 130.2 L60.8 127.4 C56.6 125 52 124.8 48.4 126.6 Z", "#f4f4ee"),
          path("M48.6 126.4 C53 121 56 116.6 60 113.4 C64.6 108.6 73 107.6 78 111.2 C80.6 113.2 81 115.8 79.6 117.6 "
               "C76 119.4 71 120.6 67.4 122.6 C64.6 124.2 62.4 126 60.8 127.4 C56.8 125 52.2 124.8 48.6 126.4 Z",
               k.lin([(0, "#2f7a4a"), (.5, "#175a36"), (1, "#0c2f22")])),
          path("M79.4 112.8 C83.4 114.4 88 114.8 93 113 C94.4 112.8 94.6 114.2 93.6 114.8 C89 117.4 84 118 79 117.8 "
               "C80.4 116.4 80.6 114.4 79.4 112.8 Z", "#9a9a4a", stroke="#4a4a28", sw=.5),
          circle(73.4, 113, 1.15, "#f3f3ea"), circle(73.5, 113, .8, "#0a0a0a"))
    frame(k, k.face, "#0f7d4b", box="#c3d6df", hole_edge="#c3d6df", head_x=149, head_y=42.5, head_w=141, head_h=33)
    causes(k, "RC", "AAAA", "#231f20", edge="#b9c4c9")
    bottom(k, "Arkansas Rice Council", "#138150", 120, 12, x=152, y=138.6, family=CONDENSED)


@ar("Arkansas Sheriffs' Association")
def sheriffs(k):
    cx, cy = 54.6, 84
    gold = k.lin([(0, "#d9bd5c"), (.5, "#b8943a"), (1, "#e0c768")])
    k.add(circle(cx, cy, 28, gold, stroke="#5a4414", sw=1.6), circle(cx, cy, 25.6, "none", stroke="#8a6c22", sw=.6),
          circle(cx, cy, 19, "#fdfdf8", stroke="#6b5018", sw=1))
    k.add(arc_text(cx, cy, 20.8, "ARKANSAS SHERIFFS'", 5, "#4a3610", spread=196),
          arc_text(cx, cy, 24.4, "ASSOCIATION", 5, "#4a3610", 90, 116, inside=True))
    k.add(star(cx, cy, 17.6, "#4a6b3a", .5, stroke="#263a1e", sw=.8), star(cx, cy, 14, "#6d9455", .5))
    for i in range(5):
        a = math.radians(-90 + i * 72)
        k.add(circle(round(cx + 17.4 * math.cos(a), 1), round(cy + 17.4 * math.sin(a), 1), 1.3, "#c9a94a", stroke="#5a4414", sw=.4))
    k.add(circle(cx, cy, 8, gold, stroke="#5a4414", sw=.9), circle(cx, cy, 6, "none", stroke="#8a6c22", sw=.5),
          star(cx, cy, 4.8, "#7a5a1c"))
    k.face = "#ffffff"
    frame(k, "#ffffff", "#ffffff", box=THIN, hole_edge="#d5d5d5")
    k.layers.pop()  # this plate's header is plain serif capitals, not the wordmark
    bottom(k, "ARKANSAS", "#b0243c", 156, 31, x=151.5, y=41.6, family=OLDSERIF)
    stacked(k, "AS", 113, "#0b3a78", 51, 116, 21)
    spaced(k, "AAAA", 137, 286, "#0b3a78", 116)
    bottom(k, "Arkansas Sheriffs' Association", "#b5304a", 161, 11.5, x=153, y=138, family=SERIF)


# ---------------------------------------------------------------- 92-97

@ar("Arkansas State Lodge Fraternal Order of Police")
def fraternal_order_of_police(k):
    # the lodge's emblem becomes a plain five-pointed police star on a gold ring
    blue, gold, cx, cy = "#1c5ba8", "#f0d02e", 51.5, 83.5
    k.add(star(cx, cy, 37, gold, .46, stroke="#1f4a7a", sw=1))
    k.add(circle(cx, cy, 25.6, "#ffffff", stroke=gold, sw=4.4), circle(cx, cy, 28, "none", stroke="#1f4a7a", sw=1),
          circle(cx, cy, 23.2, "none", stroke="#1f4a7a", sw=.8))
    inner = clip(k, "star", f"M{cx - 27.6} {cy} A27.6 27.6 0 1 1 {cx + 27.6} {cy} A27.6 27.6 0 1 1 {cx - 27.6} {cy} Z")
    k.add(inner(star(cx, cy, 37, blue, .46)))
    k.add(circle(cx, cy, 13.6, "#ffffff", stroke="#1f4a7a", sw=.7), circle(cx, cy, 11.6, "none", stroke=blue, sw=.7))
    k.add(path(f"M{cx - 7} {cy - 7.6} C{cx - 4} {cy - 6.6} {cx - 2} {cy - 7.4} {cx} {cy - 9} C{cx + 2} {cy - 7.4} "
               f"{cx + 4} {cy - 6.6} {cx + 7} {cy - 7.6} C{cx + 8.2} {cy} {cx + 5} {cy + 6.6} {cx} {cy + 9} "
               f"C{cx - 5} {cy + 6.6} {cx - 8.2} {cy} {cx - 7} {cy - 7.6} Z", blue), star(cx, cy - .4, 4.8, "#ffffff"))
    for ch, a, rr in (("F", 198, 19.6), ("O", 270, 19.4), ("P", 342, 19.6)):
        x, y = cx + rr * math.cos(math.radians(a)), cy + rr * math.sin(math.radians(a))
        rot = {"F": -72, "O": 0, "P": 72}[ch]
        k.add(g(text(0, 3.1, ch, 8.6, "#ffffff", "800"), round(x, 2), round(y, 2), rotate=rot))
    k.add(rect(3.6, 3.6, 292.8, 142.8, "none", rx=8, stroke=blue, sw=1.2))
    frame(k, "#ffffff", "#cf2230", box="#c4c9cf", hole_edge="#a9b0b6", head_x=149, head_y=42.5, head_w=141, head_h=35)
    causes(k, "FP", "AAAA", "#231f20", edge="#a5a5a5")
    bottom(k, "Fraternal Order of Police", blue, 151, 15, x=149, y=137, family=CONDENSED)


@ar("Boy Scouts of America")
def boy_scouts(k):
    k.add(rect(208, 0, 30, 150, "#e8232a"), rect(238, 0, 30, 150, "#ffffff"), rect(268, 0, 32, 150, "#2f3a94"))
    # the badge becomes a plain gold fleur-de-lis with a small striped shield
    gold = k.lin([(0, "#f0b46a"), (.5, "#dd9440"), (1, "#c97e2c")])
    edge = "#8a4c18"
    cx = 252
    petal = ("M258 76 C264 68 278 66 285 74 C291 82 288 92 277.5 98.4 C278.6 92 275 87.4 269.6 88.4 "
             "C264.6 89.4 261 92.6 256 95 Z")
    curl = ("M252 104 L260 101 C265 104.4 270.4 102 273.4 95.4 C277 105 271 114 262.4 114 C260 114 258.4 113.4 257 112.4 "
            "C256 117 254 120.6 252 123 Z")
    k.add(mirror(path(petal, gold, stroke=edge, sw=1.1, join="round") + path(curl, gold, stroke=edge, sw=1.1, join="round") +
                 path("M283.6 76.4 C277 79 270 82.6 264 87 M281 73.4 C275 74.4 268 77.4 262.6 81.4 M260 106 C264.6 108.4 268.6 107.6 271.6 104.4",
                      "none", stroke=edge, sw=.6, cap="round"), cx))
    k.add(path(f"M{cx} 46 C259 56 265.6 66 263.4 78 C262 86 258 92 256.4 99 L247.6 99 C246 92 242 86 240.6 78 C238.4 66 245 56 {cx} 46 Z",
               gold, stroke=edge, sw=1.1, join="round"),
          path(f"M{cx} 52 L{cx} 80", "none", stroke=edge, sw=.7),
          path(f"M{cx - 1.2} 54 C246.6 61 244 68 245 76", "none", stroke="#f8d3a0", sw=1, cap="round"))
    k.add(path("M241.6 98.6 C248 95.6 256 95.6 262.4 98.6 C263.6 100.4 263.6 103 262.4 104.8 C256 102.4 248 102.4 241.6 104.8 "
               "C240.4 103 240.4 100.4 241.6 98.6 Z", gold, stroke=edge, sw=1, join="round"))
    shield = "M244.6 82.4 C247.4 83.4 249.8 83 252 81.4 C254.2 83 256.6 83.4 259.4 82.4 C260.6 91 258.6 98.4 252 101.6 C245.4 98.4 243.4 91 244.6 82.4 Z"
    bars = clip(k, "sh", shield)
    k.add(path(shield, "#ffffff"), bars("".join(rect(round(244.1 + i * 2.5, 1), 88, 1.25, 14, "#c62a3a") for i in range(7)) +
                                      rect(240, 80, 24, 8.4, "#2f56a4")), path(shield, "none", stroke="#6e3a12", sw=.9))
    frame(k, "#e9debc", "#465c24", box="#8c8566", hole_edge="#c9bf9c", head_x=149, head_y=43.5, head_w=164, head_h=35)
    stacked(k, "BP", 31, "#4d6428", 48, 113.5, 17)
    spaced(k, "AACT", 67, 207, "#00663c", 114.5, gap=5)
    bottom(k, "BOY SCOUTS OF AMERICA", "#4d6428", 161, 12.5, x=149, y=134)


@ar("Childhood Cancer Research")
def childhood_cancer(k):
    # a pair of dark red boxing gloves with the campaign's words across them
    red = k.rad([(0, "#a82226"), (.55, "#8a161b"), (1, "#5c0c10")], .45, .42, .62)
    edge = "#2c0706"
    left = ("M55 62 C52 54 47.5 51 43 52 C39 47 32 47.6 26.6 50.6 C19 55 15.6 62 16.4 69.4 C16.8 72.4 18 74.4 19.6 75.6 "
            "C12.4 80 10 88 14 95 C18 102 26 106 35 106.6 C40 107 42 111 45.4 113.6 C50 117 57.4 113.6 60 107.6 C66 98 64 74 55 62 Z")
    right = ("M55 64 C60 58 66 56.4 71.4 57 C73.4 51.4 79 47.6 85 49.6 C91 51.6 94 56.6 94 62 C94.4 70 94 80 92.6 88 "
             "C91 98 84 107 74.4 110.4 C68 112 62.6 111 59.4 107.6 C50 96 48 76 55 64 Z")
    k.add(path(left, red, stroke=edge, sw=1.8, join="round"),
          path("M43.6 110.4 C48.4 113.4 55 111.4 58.4 106.4", "none", stroke="#d9a878", sw=3, cap="round"),
          path("M19.6 75.6 C24 78 29 77 32 73.6 M43 52 C46 55 47.6 59 47 63", "none", stroke=edge, sw=1.2, cap="round"),
          path("M21 62 C22.6 56.6 27 53 32 52", "none", stroke="#c9565a", sw=1.6, opacity=.7, cap="round"),
          path(right, red, stroke=edge, sw=1.8, join="round"),
          path("M80.4 52.6 C85.6 52.4 89.4 55 91 59.4", "none", stroke="#e0b48a", sw=2.8, cap="round"),
          path("M71.4 57 C77 59 84 62 91.6 68", "none", stroke=edge, sw=1.2, cap="round"),
          path("M61 66 C65 62 70 61.4 74 63", "none", stroke="#c9565a", sw=1.6, opacity=.7, cap="round"))
    slab = dict(weight="900", family="Rockwell,'Roboto Slab',Georgia,serif", stroke="#1c0504")
    k.add(g(text(0, 0, "FIGHT", 15.5, "#ffffff", fit=48, sw=2.6, **slab), 38.4, 84.4, rotate=-38),
          g(text(0, 0, "LIKE A", 6.6, "#ffffff", fit=21, sw=1.8, **slab), 47.4, 87.8, rotate=-38),
          g(text(0, 0, "KID", 22, "#ffffff", fit=36, sw=2.8, **slab), 75, 94.4, rotate=-38))
    frame(k, "#fbe39c", INK, box="#dfca8a", hole_edge="#e2cf95", head_x=149, head_y=42, head_w=141, head_h=33)
    causes(k, "MJ", "CCAA", "#33281f")
    bottom(k, "Childhood Cancer Research", "#1c1814", 158, 12.5, x=150, y=138, family=SERIF, style="italic")


@ar("Committed To Education (Design 1)")
def committed_to_education_1(k):
    ink = "#1b1b1f"
    k.add(rect(5.4, 5.4, 289.2, 139.2, "none", rx=8, stroke="#a3343f", sw=4.6))

    def book(cover, pages, color, lines):
        out = path(cover, color, stroke=ink, sw=1.3, join="round")
        out += path(pages, "#f6d796", stroke=ink, sw=1, join="round")
        return out + "".join(path(d, "none", stroke="#d59a44", sw=.7, cap="round") for d in lines)

    k.add(book("M14.6 79 C10 83 10.6 90 13 94.4 L32 127 C34 130.8 37.4 131.2 41.4 130.6 L93 119.6 L92.6 116.8 L90 106 L91 104 "
               "L86 99.6 L39 110 Z", "M40.6 114.6 L88.6 104.6 L91.4 117 L40.8 127.4 C31.6 128.6 31 116.6 40.6 114.6 Z", "#2470b8",
               ("M36 119.6 L89.6 108", "M35.4 123 L90.2 111.4", "M38 125.8 L90.8 114.8")),
          book("M17.4 66 C13 70 13 77 16 82 L31.4 108.6 C33.4 112.2 36.4 112.6 40.4 111.8 L86.4 102.2 L86 99.4 L83 88.8 L84 86.6 "
               "L79.4 82.4 L38 91 Z", "M39.6 96.4 L81.8 87.6 L84.8 99.6 L39.8 108.6 C30.6 109.8 30 98.4 39.6 96.4 Z", "#1f7f4d",
               ("M35 101.4 L82.8 91.2", "M34.6 104.8 L83.6 94.4", "M37 107.4 L84.2 97.4")),
          book("M24 55.2 C17.6 56.6 15.2 61 17.4 65.4 L30.6 89.4 C32.2 92.8 35 93.6 38.8 92.8 L81.6 83.8 L81 81 L77.4 72.6 "
               "L78 70.8 L56.4 48.8 Z", "M38.6 79.4 L76.4 71.4 L79.8 81.4 L38.6 90 C29.8 91.2 29.4 81.4 38.6 79.4 Z", "#743a97",
               ("M34 83.4 L77.6 74.4", "M34.4 86.8 L78.6 77.6")))
    k.add(path("M24 55.2 L38.6 79.4", "none", stroke=ink, sw=.9))
    for word, x, y in (("Math", 25, 71.6), ("Reading", 23, 88), ("English", 21.6, 104.4)):
        k.add(g(text(0, 0, word, 6, "#ffffff", "700", PRINT, fit=17), x, y, rotate=60))
    # bookworm behind the apple
    k.add(path("M58 72 C64 74 72 74 75 69 C77 64 71 62 70 58 L69 53", "none", stroke=ink, sw=7.4, cap="round"),
          path("M58 72 C64 74 72 74 75 69 C77 64 71 62 70 58 L69 53", "none", stroke="#eba43a", sw=5.4, cap="round"),
          circle(66.6, 55.4, 5, "#eba43a", stroke=ink, sw=1),
          path("M65 50.8 L62.6 46.4 M68.4 50.8 L69.6 46", "none", stroke=ink, sw=.8, cap="round"),
          circle(62.4, 46, 1.1, "#a8ad3a", stroke=ink, sw=.4), circle(69.8, 45.6, 1.1, "#a8ad3a", stroke=ink, sw=.4),
          circle(64.6, 54.6, .9, ink), circle(68.2, 54.6, .9, ink),
          path("M64 57.6 C65.4 59.2 67.8 59.2 69 57.4", "none", stroke=ink, sw=.7, cap="round"))
    k.add(path("M45.6 53.6 C41 49 33.4 52 32.6 60 C32 68 37.4 76.4 43 76 C45 75.8 46 75 47.4 75.2 C49.4 75.8 51.4 76.4 53.6 74.8 "
               "C59 71 61.4 62 58.4 56.4 C55.6 51.2 50 51 45.6 53.6 Z", k.rad([(0, "#cf454b"), (.7, "#ad2f38"), (1, "#8a222b")], .36, .34, .75),
               stroke=ink, sw=1.2, join="round"),
          path("M36.4 62 C36.4 58.6 38 56 40.6 55", "none", stroke="#f1b0b0", sw=1.5, cap="round"),
          path("M45.8 55 C45.6 51.6 46 48.8 47.6 46.2", "none", stroke="#4a2c1a", sw=1.7, cap="round"),
          path("M45.8 50 C40 51 36.4 48.4 35.4 44.4 C41 43.6 45 45.6 45.8 50 Z", "#2f8f55", stroke=ink, sw=.8, join="round"))
    frame(k, "#ffffff", "#a93442", box="#2f2f33", hole_edge="#3b3b3f", head_x=149, head_y=42, head_w=147, head_h=30, box_fill="#ffffff")
    spaced(k, "BG01", 141, 270, "#232323", 113.5, 62, gap=5)
    bottom(k, "Committed To Education", "#2f7cc0", 126, 12.5, x=150, y=134, family=PRINT)


@ar("Department of Conservation Districts")
def conservation_districts(k):
    ink = "#0f3d22"
    k.face = k.lin([(0, "#ffffff"), (.45, "#fdfdfe"), (.75, "#eeeff6"), (1, "#dfe9dc")], 0, 0, 1, 1)
    # sky with ragged clouds
    k.add(path("M0 0 L196 0 C200 5 186 8 168 7.4 C140 9 120 6 104 9 C92 12 76 12 70 9.4 C64 7 58 8 54 11 C44 14 20 12 0 13 Z", "#4c86c8"),
          path("M0 16.6 L60 16.4 C70 16 74 20 65 21.6 C57 22.6 60 25 66 26.4 C71 29 62 31.4 52 30.6 C42 30.4 35 32 39 35 "
               "C45 38 38 40.4 27 40.4 C29 42.8 44 43 54 41 C66 38.8 82 38.8 95 40.6 C97 43.4 84 44.6 78 46.6 C80 50 96 49.4 94 53.6 "
               "C84 57 89 61.4 97 62.6 C92 66.4 89 68.4 96 71 C88 75.6 72 72 63 75.4 C55 79 48 82 42 90 L0 100 Z", "#5d9bd8"),
          path("M0 50 C8 47 18 49 24 53 C16 55 10 58 12 62 C14 66 22 67 26 70 C16 72 6 70 0 71 Z", "#ffffff"))
    # far hills
    k.add(path("M44 96 C50 86 58 83 66 82 C72 81 76 84 80 88 L80 102 L44 102 Z", "#bfe2b4", stroke=ink, sw=.5),
          path("M58 92 C64 86 70 80 78 79.4 C84 78 87 74.8 92.6 75.4 C95 79 91.6 84 90.4 89 C90 95 92 100 92 106 L58 106 Z", "#3fb04c",
               stroke=ink, sw=.6),
          path("M52 100 C58 95 68 95 76 99 L76 106 L52 106 Z", "#8fce8a", stroke=ink, sw=.5))
    firs = ""
    for x, b, h in ((2, 110, 16), (7, 110, 20), (12, 110, 15), (17, 110, 17), (22, 110, 13), (27, 110, 12), (42, 108, 12), (47, 108, 14),
                    (52, 107, 15), (56, 106, 17), (61, 106, 13), (74, 112, 17), (79, 114, 24), (84, 116, 20), (88, 119, 25), (92, 122, 21)):
        firs += path(f"M{x} {b - h} L{x + h * .12:.1f} {b - h * .62:.1f} L{x + h * .07:.1f} {b - h * .62:.1f} L{x + h * .2:.1f} {b - h * .3:.1f} "
                     f"L{x + h * .12:.1f} {b - h * .3:.1f} L{x + h * .28:.1f} {b} L{x - h * .28:.1f} {b} L{x - h * .12:.1f} {b - h * .3:.1f} "
                     f"L{x - h * .2:.1f} {b - h * .3:.1f} L{x - h * .07:.1f} {b - h * .62:.1f} L{x - h * .12:.1f} {b - h * .62:.1f} Z", "#0f5c33")
    k.add(firs)
    # near ground, tapering away to the right
    k.add(path("M0 108 C16 104 34 106 50 105 C66 101 82 102 91 108 C95 112 93 118 99 122 C107 126 112 127 113 132 "
               "C122 135 118 139 130 141 C144 142 158 146 166 150 L0 150 Z", "#2f9a42", stroke=ink, sw=.6),
          path("M20 110 C28 104 46 106 54 109 C56 114 50 118 42 117 C34 116 30 122 24 122 C18 130 14 136 9 135 C4 130 10 120 22 118 "
               "C18 116 18 112 20 110 Z", "#7fc444", stroke=ink, sw=.5),
          path("M60 104 C70 101 84 104 88 110 C88 116 84 119 78 118 C72 114 72 108 60 106 Z", "#63bb46", stroke=ink, sw=.5),
          path("M78 128 C82 122 90 118 95 121 C101 126 108 127 110 131 C100 132 88 129 78 128 Z", "#7fc444", stroke=ink, sw=.5))
    # river winding to the bottom edge
    k.add(path("M46 106.6 C52 104.6 58 107 62 111 C67 116 68 122 65.4 128 C64 134 70 140 80 141 C96 140 116 142 124 146 L128 150 "
               "L14 150 C18 141 28 134 40 129 C50 124 54 118 52 112 C51 109.6 48 108.6 46 106.6 Z", "#1c4f94", stroke="#12305c", sw=.6),
          path("M49 107.2 C55 107 60 111 63 115 C66 120 64.6 125 62.6 130 C61.6 137 68 143 80 145 L88 150 L22 150 C26 142 36 135.6 45 131 "
               "C54 126 57 119 55 113 C54 110.4 51.6 108.8 49 107.2 Z", "#5d9bd8"),
          path("M55 109.6 C60 113 63 118 60.6 124 C58 130 59 138 66 146 L69 150 L40 150 C42 143 48 137 53 131 C59 124 60 116 55 109.6 Z", "#9cc6ea"),
          path("M34 143 C40 137 48 133 52 128 M70 146 C64 141 61 137 61 132", "none", stroke="#2f69b0", sw=.8, cap="round"))
    # the big shade tree
    k.add(path("M31.4 126.4 L29 128 L38 128 L35.6 125.6 C34.6 112 34.6 98 34.6 84 L31.6 84 C32 98 32.2 112 31.4 126.4 Z", "#8a5a2c",
               stroke="#4a2c12", sw=.5),
          path("M33 101 L25 94 M34 98 L42 91 M33 92 L28 85", "none", stroke="#6e4420", sw=1, cap="round"))
    crown = ("M32 51 C35 50 37 52 37 55 C41 55 41 59 39.6 61 C43 62 44 65 42.6 67.4 C46 68 47 71 45.4 73.6 C50 74 52 78 49.4 80.6 "
             "C52 83 51 87 48 88 C51 91 50 96 46 97 C46 101 42 104 38 102.6 C36 100 35.4 97 33.6 96 C32 99 31 103 27 103.4 "
             "C23 104 20 101 21 98 C16 99 12 97 13 93 C9 92 8 88 10 85.6 C7 82 9 78 13 77.4 C11 74 13 70 17.4 70 C16.6 66 19 63.6 22 63.6 "
             "C21 60 23 57.6 26.6 57.6 C26 54 29 51 32 51 Z")
    k.add(path(crown, "#0f8f49", stroke=ink, sw=.7, join="round"))
    for x, y, r in ((27, 66, 3), (38, 71, 3.4), (20, 78, 3), (31, 79, 3.6), (43, 82, 3.2), (17, 89, 2.8), (28, 91, 3), (41, 93, 2.8), (33, 59, 2.4)):
        k.add(path(f"M{x - r} {y} C{x - r * .7} {y - r} {x + r * .5} {y - r * 1.1} {x + r} {y - r * .1}", "none", stroke="#6cc46a", sw=1.1, cap="round"),
              path(f"M{x - r * .8} {y + 2.6} C{x - r * .2} {y + 3.6} {x + r * .6} {y + 3.2} {x + r} {y + 2}", "none", stroke="#0a5e30", sw=1, cap="round"))
    # bald eagle soaring, wings spread on the diagonal
    k.add(path("M72 44.6 C73.6 45.2 73.8 47 72.6 48.6 C71.4 53 69.6 57 66.8 60.4 C63.4 63.6 59.6 67 55.6 70 C54 71 52 70.6 52.4 69 "
               "C54.6 64.6 57.4 61 61 58.4 C63.2 53.6 66.6 48.4 70.2 45.2 C70.8 44.6 71.4 44.4 72 44.6 Z", "#6e4a20", stroke="#2e1c0a", sw=.7,
               join="round"),
          path("M71 47.6 C68 51 65.4 55 63.4 59 M69.6 52 L66.6 57.4 M58.4 62 L55 67.6 M61.6 60.8 L58.4 65.6", "none", stroke="#3a240e", sw=.5),
          path("M61.2 58.4 C59.4 58.6 57.8 58 56.6 56.8 C57.4 60 58.8 61 60.4 60.8 Z", "#ffffff", stroke="#2e1c0a", sw=.5),
          path("M65.6 58.6 C67.6 58.6 69.6 59.4 70 61 C70 62.4 68.8 63.4 67.2 63 C66 62.8 64.8 62.2 64 61.4 Z", "#ffffff", stroke="#2e1c0a", sw=.5),
          path("M69.8 61 C71 61.2 71.6 62 71 63 C70.4 62.8 69.8 62.6 69.2 62.8 Z", "#f0b32c"))
    frame(k, k.face, "#cf1f44", box="#7d8fb0", hole_edge="#a9b0bb", head_x=149, head_y=43, head_w=141, head_h=34)
    k.over()
    causes(k, "CD", "AAAA", "#231f20")
    bottom(k, "For Love of the Land", "#1f5130", 128, 14, x=186, y=130, family=HAND)


@ar("Dr. Martin Luther King, Jr.")
def king(k):
    # an anonymous man in a suit, three-quarter view, pointing toward the viewer
    dark, deep, mid, warm, pale = "#4a0d10", "#8c1f18", "#c03a22", "#e0603a", "#f4d3bd"
    skin = k.lin([(0, warm), (.45, "#d64f30"), (1, mid)], 0, 0, 1, .6)
    k.add(path("M44 150 L88 122 C98 128 107 138 111 150 Z", dark),
          path("M56 150 L62 128 L88 112 C90 120 91 126 93 131 L82 150 Z", deep),
          path("M60 150 C62 144 66 141 70 139 L77 146 L91 126 L97 134 L90 150 Z", "#f7ece4", stroke=dark, sw=1, join="round"),
          path("M66 150 L70.6 143 L76 144.6 L79 150 Z", dark))
    head = path("M27 -6 C33 -11 38.4 -7 37.6 1 C37 9 33.4 17 27.6 16.4 Z", mid, stroke=dark, sw=1.2)
    head += path("M30 -3 C33.6 -5 35 -1 34 3 C33.4 7 31.4 10 30 11", "none", stroke=dark, sw=1, cap="round")
    head += path("M-27.6 -4 C-29 -18 -26 -31 -13 -35.6 C1 -40 17 -37 23 -27 C27.6 -19 27.4 -8 28.4 1 C29 14 25 26 16.4 35 "
                 "C10.4 41 3 44.4 -4.6 44 C-12 43.4 -18 37 -21 29 C-25 20 -26.8 7 -27.6 -4 Z", skin, stroke=dark, sw=1.3)
    # planes of shadow down the far side of the face, under the brow, cheek and lip
    head += path("M22.6 -27.6 C27.6 -19 27.4 -8 28.4 1 C29 14 25 26 16.4 35 C10.4 41 3 44.4 -4.6 44 C4 40 11 33 14 24 C17 14 15.4 6 18 -3 "
                 "C20 -11 18 -20 22.6 -27.6 Z", deep, .75)
    head += path("M28.4 1 C29 14 25 26 16.4 35 C13 38.4 9 41 5 42.6 C13 35 19 26 21 15 C22 10 24 4 28.4 1 Z", dark, .7)
    head += path("M-24 -8 C-20 -12 -13 -12.4 -9 -9 C-9.6 -2 -11 4 -13 8 C-18 5 -22 0 -24 -8 Z", deep, .5)
    head += path("M-2 -8 C4 -13 13 -13 18 -7 C17 -1 13 3 7 4 C2 3 -2 0 -2 -8 Z", deep, .45)
    # light on the forehead, cheeks, nose and chin
    head += path("M-20 -18 C-20 -28 -10 -32 0 -32 C6 -32 8 -28 2 -25 C-6 -22 -12 -20 -17 -14 C-19 -13 -20 -15 -20 -18 Z", pale, .55)
    head += path("M4 10 C9 7 14 8 14 12 C13 17 8 21 5 20 C4 17 2 13 4 10 Z", pale, .6)
    head += path("M-23 9 C-20 8 -17 10 -16 14 C-16 18 -17 21 -18.6 22 C-21 18 -22.6 14 -23 9 Z", pale, .6)
    head += path("M-10 37 C-7 35 -1 35 2 37 C0 40.6 -8 41 -10 37 Z", pale, .5)
    # nose
    head += path("M-7 -7 C-6.6 0 -10 6 -12 11 C-13.6 15 -11 17.4 -8 16.4 C-6 18.4 -2 18.4 0 16.4 C3 16.8 4.6 14 3 11 C1.4 7 -.6 2 -1.4 -4 Z",
                 warm, .9)
    head += path("M-1.4 -4 C-.6 2 1.4 7 3 11 C4.6 14 3 16.8 0 16.4 C-1 13 -2.6 6 -3 -2 Z", deep, .6)
    head += path("M-6.6 -4 C-7 3 -8.6 8 -9.4 12", "none", stroke=pale, sw=1.8, opacity=.8, cap="round")
    head += path("M-12 11 C-13.6 15 -11 17.4 -8 16.4 C-6 18.4 -2 18.4 0 16.4 C3 16.8 4.6 14 3 11", "none", stroke=dark, sw=1.1, cap="round")
    head += ellipse(-9.4, 15, 1.7, 1, dark) + ellipse(-.4, 15, 1.9, 1, dark)
    # eyes and brows
    head += path("M-23.4 -1.6 C-20 -5.6 -14.6 -5.6 -11.6 -1.6 C-14.6 1.4 -20 1.4 -23.4 -1.6 Z", "#fbeee2")
    head += path("M-1 -1.6 C2.6 -6 10 -6 14 -1.4 C10 1.8 3 1.8 -1 -1.6 Z", "#fbeee2")
    head += circle(-17, -2.2, 2.7, dark) + circle(6.6, -2.2, 2.9, dark) + circle(-17.9, -3, .7, "#ffffff") + circle(5.6, -3, .8, "#ffffff")
    head += path("M-24 -1.4 C-20 -6.2 -14.6 -6.2 -11 -1.6 M-1.6 -1.6 C2.6 -6.8 10 -6.8 14.8 -1", "none", stroke=dark, sw=1.5, cap="round")
    head += path("M-22 1.4 C-19 2.8 -15.4 2.6 -13 1 M1 1.2 C4.6 3 9.4 2.8 12.4 1", "none", stroke=dark, sw=.7, cap="round")
    head += path("M-25 -9 C-21 -13.4 -14.6 -13.4 -9.6 -10 C-14 -10.8 -19.6 -10.4 -25 -9 Z M-3 -10.4 C3 -15 12 -14.6 18 -8.6 C12 -11.4 4 -11.4 -3 -10.4 Z",
                 dark, stroke=dark, sw=1, join="round")
    # mouth and the folds beside it
    head += path("M-14.4 26 C-11 23.4 -8 22.4 -6 23.4 C-3 22.2 3 23.4 7.6 26.2 C3 27.4 -9 27.6 -14.4 26 Z", deep)
    head += path("M-12.6 26.8 C-7 27.8 1 27.8 6.2 26.8 C3 32 -8.6 32.6 -12.6 26.8 Z", "#d9674a")
    head += path("M-15 25.8 C-9 27.6 2 27.8 8.4 25.8", "none", stroke=dark, sw=1.2, cap="round")
    head += path("M-9 34 C-6 35 -2 35 1 34 M8 15 C10.6 18 11.6 21 11.4 24.6 M-15.6 15 C-17 18 -17.6 20 -17.4 23", "none", stroke=deep, sw=1, cap="round")
    # close-cropped hair
    head += path("M-28.6 -7 C-34 -31 -20 -49.6 3 -50 C25 -50 37 -33 34.6 -9 C34 -5 33 -1 32 1 C30 -3 28.4 -6 27.6 -10 "
                 "C26 -18 24 -25 18 -29 C10 -34 -2 -35 -12 -31.4 C-20 -28.4 -25 -20 -26 -12 Z", dark)
    head += path("M-20 -33 C-13 -43 2 -47 14 -43 C22 -40 28 -33 30 -25", "none", stroke=deep, sw=1.6, opacity=.8, cap="round")
    k.add(g(head, 60, 93, 1, rotate=-9))
    # pointing hand: index finger toward the viewer, the others curled under
    k.add(path("M6 150 C3.4 138 5 127 11.4 121 C13.4 117.6 13.6 114 12 110 C9.6 104 13.6 99.4 19.4 101 C24.6 102.8 28.6 110 33 115.6 "
               "C39 121 42 128 42 137 L42 150 Z", skin, stroke=dark, sw=1.4, join="round"),
          path("M30 113 C39 120 42 128 42 137 L42 150 L32 150 C34 141 33 132 28.6 125 C26 121 24 117 23 113 Z", deep, .75),
          path("M14 105 C14.6 102.8 18 102.6 19.6 105 C20.8 107.6 20 110 17.6 110 C15.2 109.8 13.6 107.6 14 105 Z", pale, .8,
               stroke=deep, sw=.6),
          path("M14 113 C17 115 21 114.6 23.6 112", "none", stroke=dark, sw=.9, cap="round"),
          path("M10 123 C15 119 23 119.6 26 124 C27.4 128 24 130.6 19 130 M7 131.4 C12 128.6 22 129 25.4 133 C26.6 136.8 23 139.4 18 138.8 "
               "M6.4 140 C11 137.4 20 138 23.6 141.6 C24.6 145 22 147.6 17 147.4 M39.6 130 C35 122.6 29 121 26.4 124.4 C27 128 31 130 32.6 134 C34 138 34 143 33 148",
               "none", stroke=dark, sw=1.2, cap="round"),
          path("M11.6 125.4 C15 123 19.6 123 22 125 M9 134 C13 132 18 132 21 134 M8.4 142.6 C12 140.8 16 141 19 142.6", "none",
               stroke=pale, sw=1.5, opacity=.75, cap="round"))
    frame(k, "#ffffff", "#24409a", box=THIN, hole_edge="#b9b9b9", head_x=150, head_y=43.5, head_w=141, head_h=35)
    causes(k, "MK", "AAAA", "#231f20", edge="#a0a0a0")
    bottom(k, "Dr. Martin Luther King, Jr. 1929 - 1968", "#1b1b1b", 191, 9.6, x=192, y=127.4)
