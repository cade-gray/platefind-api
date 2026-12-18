"""Missouri college plates (and the out-of-state schools Missouri offers),
drawn against the DOR's preview images (Dec 2026).

Each keeps the shared frame with the school's emblem at the left and its name
along the bottom, often on a band in the school colour. Emblems are never
traced: mascots become a generic animal in the school's colours, seals a
plain ring, and word marks plain lettering."""

import math

from kit import BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
from mo import INK, WHITE, arc_text, plate, seal, shield
import shapes as sh


def college(design, art, tag, **kw):
    kw.setdefault("die", "black")
    kw.setdefault("jfill", INK)
    return plate(design, art, tag, **kw)


def band(y, h, fill, x=5, w=290):
    return lambda k: rect(x, y, w, h, fill)


def lines(*rows):
    """Several lines of lettering: (x, y, body, size, fill, weight, family[, sx, ls, style])."""
    out = ""
    for r in rows:
        x, y, body, size, fill, weight, family = r[:7]
        sx = r[7] if len(r) > 7 else None
        ls = r[8] if len(r) > 8 else None
        style = r[9] if len(r) > 9 else None
        out += text(x, y, body, size, fill, weight, family, ls=ls, sx=sx, style=style)
    return out


def building(x, y, w, h, c, roof=None):
    """A columned hall with a pediment and a cupola."""
    out = rect(x, y + h * .3, w, h * .7, c) + poly([(x - 2, y + h * .32), (x + w / 2, y + h * .05), (x + w + 2, y + h * .32)], roof or c)
    out += rect(x + w * .42, y - h * .15, w * .16, h * .25, roof or c) + poly([(x + w * .4, y - h * .13), (x + w / 2, y - h * .3), (x + w * .6, y - h * .13)], roof or c)
    out += "".join(rect(x + w * (.08 + i * .17), y + h * .42, w * .07, h * .5, WHITE) for i in range(6))
    return out


def scallop(cx, cy, r, c, n=28):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n
        rr = r if i % 2 == 0 else r * .93
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, c)


# ------------------------------------------------------------------ generic mascots

def lion(c="#f2c230", edge="#1a7a3a"):
    """A roaring lion's head and mane facing left, in a 70x70 box."""
    mane = "".join(path(f"M{35 + 30 * math.cos(a):.1f} {38 + 32 * math.sin(a):.1f} L{35 + 14 * math.cos(a + .3):.1f} {38 + 16 * math.sin(a + .3):.1f} "
                        f"L{35 + 14 * math.cos(a - .3):.1f} {38 + 16 * math.sin(a - .3):.1f} Z", c, stroke=edge, sw=1)
                   for a in [i * .45 - 1.2 for i in range(12)])
    face = path("M14 30 C10 22 18 12 28 14 C34 8 44 14 42 22 L44 40 C44 50 36 56 28 54 L18 58 L12 50 L16 44 L8 38 Z", c, stroke=edge, sw=1.4)
    return mane + face + path("M10 38 L20 42 L12 48 Z", "#c8202e") + circle(30, 26, 2, edge) + path("M18 18 L26 20", "none", stroke=edge, sw=1.4)


def miner():
    """A cartoon miner carrying a surveyor's tripod, with a pick, in a 60x84 box."""
    return (rect(16, 4, 40, 10, "#d8d8c8", stroke="#6a6a5a", sw=.8, ) + line(18, 6, 50, 14, "#6a6a5a", 1) +
            ellipse(30, 18, 10, 4, "#e8b84a") + circle(30, 24, 8, "#f2c8a0") + path("M22 18 L38 18 L36 12 L24 12 Z", "#e8b84a") +
            path("M20 32 L42 32 L44 52 L18 52 Z", "#c8402a") + rect(24, 32, 14, 20, "#e8b84a", opacity=.6) +
            path("M18 52 L44 52 L48 74 L38 74 L32 60 L26 74 L14 74 Z", "#3a5a8a") +
            rect(10, 74, 14, 8, "#8a5a2a") + rect(38, 74, 14, 8, "#8a5a2a") +
            line(8, 36, 20, 58, "#6a4a2a", 2) + path("M2 36 C6 32 12 32 16 36", "none", stroke="#8a8a8a", sw=2.4))


def griffon(c="#f2d21a", edge="#2a2a2a"):
    """A winged griffon, in an 80x80 box."""
    wing = "".join(path(f"M{6 + i * 3} {6 + i * 9} L{50} {24 + i * 4} L{48} {30 + i * 4} L{4 + i * 3} {14 + i * 9} Z", c, stroke=edge, sw=1)
                   for i in range(4))
    body = path("M36 34 C50 28 64 34 66 48 L74 76 L58 76 L54 62 L44 76 L30 76 L36 58 C28 54 28 40 36 34 Z", c, stroke=edge, sw=1.4)
    return wing + body + path("M60 34 L72 36 L64 42 Z", c, stroke=edge, sw=1) + path("M30 62 C18 64 14 74 24 76", "none", stroke=edge, sw=1.6)


def paw(c="#1a8a3a"):
    """A bearcat's paw print: a pad with four toes and claws, in a 64x60 box."""
    out = path("M10 34 C10 22 24 18 32 22 C40 18 54 22 54 34 C56 48 46 58 32 58 C18 58 8 48 10 34 Z", c)
    for x, y in ((10, 16), (22, 6), (40, 6), (52, 16)):
        out += ellipse(x + 2, y + 6, 6, 8, c) + path(f"M{x - 1} {y} L{x + 2} {y - 6} L{x + 5} {y} Z", c)
    return out + ellipse(32, 40, 16, 12, WHITE)


def gorilla(c="#7a1a1a", hi="#f2c230"):
    return (ellipse(30, 30, 20, 18, c) + ellipse(30, 38, 12, 9, hi, .8) + ellipse(23, 26, 4, 3, hi) + ellipse(37, 26, 4, 3, hi) +
            path("M22 42 C26 46 34 46 38 42", "none", stroke=c, sw=2) + path("M14 16 C20 8 40 8 46 16", "none", stroke=c, sw=4))


def redhawk(c="#d8202a", beak="#8a8a8a"):
    """A hawk's head with swept-back feathers, facing right, in an 84x60 box."""
    feathers = "".join(path(f"M{40 - i * 2} {22 + i * 5} L{2 + i * 3} {6 + i * 10} L{20 + i * 2} {28 + i * 3} Z", c) for i in range(5))
    head = path("M30 18 C44 8 64 12 70 24 L82 30 C80 36 74 38 70 36 L64 40 C56 52 40 54 30 46 C24 38 24 26 30 18 Z", c)
    return feathers + head + path("M70 24 L84 30 L76 40 L68 34 Z", beak) + circle(60, 24, 3, "#141414") + circle(60, 24, 1.2, WHITE)


def tiger_profile(c="#f2b82a"):
    """A snarling tiger's head in profile facing right, black stripes on gold, in an 80x56 box."""
    head = path("M6 20 C14 6 40 2 58 10 L72 18 C78 22 80 30 76 36 L66 44 C56 54 36 56 22 50 C10 44 2 32 6 20 Z", c, stroke="#141414", sw=1.6)
    stripes = "".join(path(f"M{x} {y} L{x + 12} {y + 4} L{x + 2} {y + 14} Z", "#141414") for x, y in
                      ((10, 14), (22, 8), (34, 6), (46, 8), (12, 30), (24, 36), (36, 40)))
    muzzle = path("M56 22 C66 22 78 28 76 36 L66 44 C58 44 54 34 56 22 Z", WHITE, stroke="#141414", sw=1)
    mouth = path("M60 36 L76 35 L68 46 L58 44 Z", "#141414") + path("M64 36 L66 40 L68 36 Z M70 36 L71 39 L73 36 Z", WHITE)
    return head + stripes + muzzle + mouth + path("M50 16 L58 18 L52 22 Z", "#141414")


def kangaroo(c="#2a5ab0", belly="#f2b82a"):
    return (path("M30 10 C26 4 22 2 20 8 C16 4 14 8 18 14 C14 18 14 24 20 26 L26 28 C18 38 16 52 22 62 C26 70 36 74 46 72 "
                 "C54 70 56 62 50 56 C46 50 40 44 40 36 L42 26 C44 20 38 14 30 10 Z", belly, stroke=c, sw=2.4) +
            path("M22 62 C14 70 2 72 4 82 C8 76 16 74 26 72", "none", stroke=c, sw=3) + path("M40 72 L52 80 L36 80 Z", c) +
            circle(28, 18, 1.6, "#141414"))


def boar(c="#a8102a"):
    """A running razorback, facing right, in a 90x40 box."""
    return (path("M6 22 C10 10 30 4 50 8 L62 4 L64 10 C72 10 80 14 86 20 L90 24 L84 28 C78 30 72 30 66 28 L62 34 L56 30 L48 34 "
                 "C38 36 28 34 20 32 L10 38 L12 30 C6 30 4 26 6 22 Z", c) +
            "".join(path(f"M{18 + i * 7} 12 L{21 + i * 7} 2 L{24 + i * 7} 12 Z", c) for i in range(5)) +
            path("M24 30 L14 44 L20 44 L30 32 Z M36 32 L34 46 L40 46 L42 32 Z M60 28 L72 40 L76 36 L66 26 Z M52 30 L56 44 L62 44 L58 30 Z", c) +
            circle(74, 18, 1.6, WHITE) + path("M86 22 L92 18 L90 26 Z", WHITE))


def owl(c="#2a9a9a"):
    """An owl with spread wings, in an 80x40 box."""
    def wing(d):
        return g("".join(path(f"M0 {i * 5} L{d * (34 - i * 4)} {-6 + i * 7} L{d * (30 - i * 4)} {2 + i * 7} Z", c) for i in range(4)), 40, 12, 1)
    return wing(1) + wing(-1) + ellipse(40, 22, 9, 13, c) + circle(36, 14, 3, WHITE) + circle(44, 14, 3, WHITE) + path("M38 18 L42 18 L40 22 Z", "#e8a82a")


# ------------------------------------------------------------------ the plates

college("Arkansas Alumni Association - Go Hogs", g(boar(), 18, 68, .95),
        lambda k: rect(62, 116, 166, 28, "#a8102a") + text(152, 139, "GO HOGS!", 24, WHITE, "700", SANS, ls=1.2, stroke="#5a0a14", sw=1),
        face=[(0, WHITE), (.55, WHITE), (.82, "#e8b8b2"), (1, "#c8404a")], hfill="#9a1a2a", bcolor="#c8c8c8",
        under=lambda k: rect(0, 0, 300, 150, "none"), over=lambda k: rect(8, 118, 46, 24, WHITE) + rect(250, 118, 42, 24, WHITE))
college("Baptist Bible College",
        circle(54, 70, 30, "#7a5ac8") + path("M30 60 C40 54 50 62 60 56 C70 52 78 60 82 66 L80 82 C70 86 62 80 52 86 C42 90 34 84 28 78 Z", "#3a9a5a") +
        arc_text(54, 70, 36, "Training today's young people for tomorrow's world", 5, "#d8202a", -200, 20, "700") +
        text(54, 82, "BBC", 30, "#e8202a", "900", SANS, sx=.85, stroke=WHITE, sw=1.2) +
        arc_text(54, 70, 34, "Springfield, Missouri", 4.6, "#7a5a9a", 130, 50, "600", SERIF, bottom=True),
        lambda k: text(150, 138, "BAPTIST BIBLE COLLEGE", 15, "#b8183a", "700", OLDSERIF, sx=.86),
        hfill="#a888b8", jfill="#d8202a", yfill="#d8202a")
college("Central Methodist University", text(58, 84, "CMU", 40, "#a8c03a", "300", SANS, ls=-2, sx=.9),
        lambda k: lines((182, 127, "Central Methodist", 16, "#1a7a3a", "400", OLDSERIF, .9), (182, 139, "UNIVERSITY", 8, "#1a7a3a", "700", OLDSERIF, None, 4)) +
        line(122, 130, 242, 130, "#1a7a3a", .8),
        hfill="#1a7a3a")
college("Columbia College",
        circle(42, 70, 26, "none", stroke="#2a3f8a", sw=1.6) + circle(66, 70, 26, "none", stroke="#2a3f8a", sw=1.6) +
        text(48, 68, "Columbia", 14, "#2a3f8a", "400", OLDSERIF) + text(64, 83, "College", 14, "#2a3f8a", "400", OLDSERIF) +
        text(85, 72, "established 1851", 2.6, "#2a3f8a", "400", SERIF, style="italic"),
        lambda k: text(150, 138, "www.ccis.edu", 22, "#1f2a6b", "700", OLDSERIF, ls=.4),
        under=lambda k: rect(5, 112, 290, 33, k.lin([(0, "#e8e8e8"), (.5, "#7a7a7a"), (1, "#5a5a5a")])),
        over=lambda k: rect(14, 120, 38, 22, WHITE) + rect(250, 120, 36, 22, WHITE), hfill="#1f2a6b", bcolor="#2a2a2a")
college("Culver-Stockton College",
        scallop(52, 70, 34, "#2a5ab8") + circle(52, 70, 28, WHITE) + circle(52, 70, 26, "none", stroke="#2a5ab8", sw=1) +
        arc_text(52, 70, 31, "CULVER-STOCKTON COLLEGE", 5.2, WHITE, -175, 5, "900", SERIF) + building(38, 60, 28, 18, "#2a5ab8") +
        text(52, 88, "1853", 4.5, "#2a5ab8", "700", SERIF),
        "CULVER-STOCKTON COLLEGE", tfill="#2a5ab8", tfamily=CONDENSED, tweight="400", tsize=19, tsx=.82, hfill="#2a5ab8")
college("Drury University",
        shield(28, 34, 52, 60, "#9a8f8a") + shield(32, 44, 44, 46, "#c8202e") + rect(52, 44, 3, 46, WHITE) + rect(32, 64, 44, 3, WHITE) +
        rect(30, 34, 48, 10, "#9a8f8a") + text(54, 42, "1873", 7, WHITE, "400", OLDSERIF, ls=3) + circle(42, 55, 5, WHITE) + path("M60 52 L72 52 L70 60 L62 60 Z", WHITE) +
        path("M38 72 L46 72 L44 82 L40 82 Z", WHITE) + circle(66, 77, 5, WHITE),
        "DRURY UNIVERSITY", tfill="#9a8f8a", tsize=16, tweight="700", hfill="#9a8f8a")
college("Lincoln University",
        scallop(53, 70, 34, "#2a5ab8") + circle(53, 70, 30, WHITE) + circle(53, 70, 20, "none", stroke="#2a5ab8", sw=1.2) +
        arc_text(53, 70, 25, "LINCOLN UNIVERSITY", 5.4, "#2a5ab8", -170, -10, "700", SERIF) +
        arc_text(53, 70, 25, "JEFFERSON CITY, MISSOURI", 5, "#2a5ab8", 175, 5, "700", SERIF, bottom=True) +
        path("M44 84 C44 72 48 68 53 68 C58 68 62 72 62 84 Z", "#2a5ab8") + circle(53, 62, 6, "#2a5ab8"),
        lambda k: rect(76, 119, 154, 20, "#2a64b8") + text(153, 135, "LINCOLN UNIVERSITY", 14, WHITE, "700", SANS),
        hfill="#2a5ab8")
college("Lindenwood University",
        text(32, 84, "L", 44, "#b8a848", "700", OLDSERIF, stroke=INK, sw=1.4) + text(58, 92, "U", 44, "#b8a848", "700", OLDSERIF, stroke=INK, sw=1.4),
        lambda k: text(118, 138, "LINDENWOOD", 15, "#a8983a", "700", CONDENSED, sx=.8) + text(193, 138, "UNIVERSITY", 15, INK, "700", CONDENSED, sx=.8),
        hfill="#a8a038", bcolor="#d8d8d8")
college("Maryville University",
        path("M18 96 L18 52 L46 70 L74 52 L74 96 L60 96 L60 78 L46 88 L32 78 L32 96 Z", "#c8202e") + path("M46 70 L74 52 L74 64 L46 82 Z", "#8a1a1a", .5),
        lambda k: rect(58, 117, 182, 22, "#d8202a") + circle(65, 128, 2.2, WHITE) + circle(233, 128, 2.2, WHITE) +
        text(150, 133, "MARYVILLE UNIVERSITY", 11, WHITE, "700", SANS, ls=1.2),
        hfill=INK)
college("Missouri Southern State University", g(lion(), 10, 30, .95),
        lambda k: text(150, 128, "MISSOURI SOUTHERN", 11, "#1a7a3a", "900", SANS, style="italic", ls=.8) +
        text(150, 139, "STATE UNIVERSITY", 11, "#1a7a3a", "900", SANS, style="italic", ls=.8), hfill="#1a7a3a")
college("Missouri State University", g(sh.bear_head("#6a3a2a", WHITE), 22, 42, 1.15),
        lambda k: text(160, 138, "Missouri State", 20, WHITE, "700", OLDSERIF, ls=-.2),
        under=lambda k: rect(5, 6, 290, 28, "#6e4239") + rect(5, 115, 290, 30, "#6e4239"), hfill=WHITE, jfill=WHITE, yfill=WHITE)
college("Missouri University of Science & Technology", g(miner(), 12, 30, .95) + text(68, 112, "Founded", 5, INK, "400", OLDSERIF) +
        text(66, 118, "in 1870", 5, INK, "400", OLDSERIF),
        lambda k: rect(70, 120, 156, 19, "#f2c81a") + text(148, 135, "MISSOURI S&T", 16, INK, "400", OLDSERIF, ls=1.4),
        hfill="#1a8a8a")
college("Missouri Valley College",
        path("M22 34 L44 34 L56 72 L68 34 L90 34 L64 104 L48 104 Z", "#6a3a8a", stroke="#e8a02a", sw=2) +
        path("M48 66 C60 54 74 58 78 68 L70 72 C64 66 56 68 52 74 Z", "#e8a02a"),
        lambda k: text(182, 128, "MISSOURI  VALLEY", 13, "#7a3a8a", "700", OLDSERIF, ls=.6) +
        text(182, 140, "COLLEGE", 7.5, "#7a3a8a", "700", OLDSERIF, ls=4), hfill="#7a3a8a")
college("Missouri Western State University", g(griffon(), 12, 30, .95),
        lambda k: rect(70, 120, 156, 19, "#f6e21a") + text(148, 135, "MISSOURI WESTERN", 14, INK, "700", OLDSERIF, sx=.86),
        hfill=INK)
college("Northwest Missouri State University", g(paw(), 22, 36, 1.0) + text(54, 87, "N", 22, "#1a8a3a", "900", SANS, style="italic"),
        lambda k: text(160, 129, "NORTHWEST", 14, "#1a8a3a", "700", SANS, ls=.4) + text(160, 138, "MISSOURI STATE UNIVERSITY", 5.6, INK, "400", SANS, ls=.4) +
        line(122, 131, 198, 131, "#1a8a3a", .6), hfill="#1a8a3a", bcolor="#b8b8b8")
college("Pittsburg State University",
        rect(18, 42, 34, 54, "#c8104a") + rect(52, 42, 34, 54, "#f6c81a") + g(gorilla(), 22, 52, 1),
        "Pittsburg State University", tfill="#c8104a", tfamily=OLDSERIF, tweight="400", tsize=14,
        hfill="#c8104a", hsub="SHOW-ME STATE", bcolor="#2a2a2a")
college("Ranken Technical College", path("M16 46 L66 46 C86 46 92 60 88 72 C86 80 78 84 72 86 L94 112 L72 112 L54 88 L38 88 L38 112 L16 112 Z", "#e8202a") +
        path("M38 62 L62 62 C70 62 70 74 62 74 L38 74 Z", WHITE),
        lambda k: text(178, 132, "RANKEN", 20, WHITE, "700", SANS, ls=4) + text(178, 141, "TECHNICAL COLLEGE", 4.6, WHITE, "700", SANS, ls=2.4),
        face=[(0, WHITE), (.45, WHITE), (.6, "#f8e5e7"), (.75, "#efa8b0"), (.88, "#e46671"), (1, "#d5161e")], hfill="#e8202a")
college("Rockhurst University",
        seal(54, 72, 34, "#2a5ab8", WHITE, edge="#1a3a8a", dots=WHITE) + shield(38, 50, 32, 40, "#f2c230", stroke="#5a5a5a", sw=1) +
        rect(53, 50, 3, 40, "#c8202e") + rect(38, 68, 32, 3, "#c8202e") +
        "".join(line(40 + i * 4, 52, 46 + i * 4, 66, "#c8202e", 1.4) for i in range(3)),
        lambda k: text(110, 138, "ROCKHURST", 17, "#2a5ab8", "400", CONDENSED, sx=.85) + poly([(150, 128), (154, 132), (150, 136), (146, 132)], "#2a5ab8") +
        text(192, 138, "UNIVERSITY", 17, "#2a5ab8", "400", CONDENSED, sx=.85),
        hfill="#e8202a", jfill="#e8202a", yfill="#e8202a")
college("St. Louis University",
        shield(28, 44, 52, 60, "#1f5aa8", stroke=WHITE, sw=1.6) + rect(50, 34, 8, 14, "#1f5aa8") + rect(45, 38, 18, 4, "#1f5aa8") +
        path("M54 52 C48 62 46 72 54 80 C62 72 60 62 54 52 Z M40 70 C44 64 52 70 50 78 C44 80 40 76 40 70 Z M68 70 C64 64 56 70 58 78 "
             "C64 80 68 76 68 70 Z M44 84 L64 84 L64 88 L44 88 Z", WHITE),
        "SAINT LOUIS UNIVERSITY.", tfill="#1f4f8a", tsize=10, tls=1.2, hfill="#1f5a8a")
college("Southeast Missouri State University", g(redhawk(), 16, 38, .95),
        lambda k: path("M92 136 C92 128 100 122 106 128 C112 122 120 128 120 136 Z", "#d8402a") +
        text(186, 128, "SOUTHEAST MISSOURI", 9.5, "#d8402a", "700", OLDSERIF) + text(172, 137, "STATE UNIVERSITY · 1873", 6.5, INK, "700", OLDSERIF),
        hfill="#d8202a", hsub="SHOW-ME STATE", hstroke=INK, hole_ys=(17, 127))
college("Stephens College",
        circle(54, 70, 30, "#b8506e") + circle(54, 70, 22, WHITE) + arc_text(54, 70, 26, "STEPHENS COLLEGE", 5.6, WHITE, -170, -10, "900", SERIF) +
        arc_text(54, 70, 26, "COLUMBIA, MO", 5.6, WHITE, 160, 20, "900", SERIF, bottom=True) +
        path("M40 62 C48 58 60 58 68 62 L66 78 C58 74 50 74 42 78 Z", "#b8506e") + text(54, 70, "DEO ET", 3.6, WHITE, "700", SERIF) +
        text(54, 75, "VERITATI", 3.6, WHITE, "700", SERIF),
        "STEPHENS", tfill=WHITE, tfamily=OLDSERIF, tsize=24, tweight="700", tls=1.4,
        face=[(0, "#fdf7f7"), (.2, "#f4e8ea"), (.4, "#ebd5d8"), (.55, "#e2b9c1"), (.7, "#d8a0ad"), (.85, "#cd738d"), (1, "#ba4e72")],
        hfill=INK)
college("Truman State University",
        path("M14 22 L5 6 L104 6 L62 145 L5 145 L5 22 Z", "#2a1ab8") + path("M20 46 L92 40 L86 58 L60 58 L46 110 L30 110 L42 58 L16 60 Z", WHITE) +
        g(sh.dog_head("#e8e8f8", "#2a1ab8"), 30, 48, 1.2),
        "TRUMAN STATE", tfill="#2a1ab8", tsize=17, tweight="900", tls=.6, hfill=INK, jfill=WHITE, yfill="#2a1ab8", cx=190,
        holes_on=True)
college("University of Central Missouri", g(sh.horse_head("#d8202a", WHITE), 14, 44, .95) + path("M22 48 L18 30 L30 46 Z M30 46 L32 28 L38 46 Z", "#d8202a"),
        lambda k: text(178, 128, "UNIVERSITY OF", 11, WHITE, "400", OLDSERIF) + text(178, 140, "CENTRAL MISSOURI", 13, WHITE, "400", OLDSERIF),
        under=lambda k: rect(5, 6, 290, 22, "#dc3141") + rect(5, 114, 290, 31, "#231f20"), hfill=WHITE, jfill=WHITE, yfill=WHITE)
college("University of Health Sciences and Pharmacy in St. Louis",
        path("M22 40 C30 34 34 46 30 56 C26 66 30 74 38 72", "none", stroke="#2a1ab8", sw=6, cap="round") +
        path("M40 34 C50 40 46 56 52 64 C56 70 62 68 64 62", "none", stroke="#7a9a8a", sw=6, cap="round") +
        path("M60 34 L62 76", "none", stroke="#2a1ab8", sw=5, cap="round") + text(48, 92, "UHSP", 14, INK, "900", SANS, ls=1),
        lambda k: text(160, 127, "UNIVERSITY OF HEALTH SCIENCES", 7.6, WHITE, "900", SANS, ls=.3) +
        text(160, 137, "& PHARMACY IN ST. LOUIS", 7.6, WHITE, "900", SANS, ls=.3),
        under=lambda k: rect(5, 114, 290, 31, "#3104dd"), hfill=INK, jfill=WHITE, yfill=WHITE,
        over=lambda k: circle(66, 128, 2.2, WHITE) + circle(233, 128, 2.2, WHITE), holes_on=False)
college("University of Missouri", g(tiger_profile(), 10, 40, 1.05),
        "MIZZOU", tfill=INK, tfamily=BLOCK, tweight="400", tsize=26, tls=1.6, tfit=152,
        face=[(0, WHITE), (.42, WHITE), (.55, "#fdf8e5"), (.68, "#f4de93"), (.82, "#eece5f"), (1, "#e7c23d")], hfill=INK)
college("University of Missouri - Kansas City", g(kangaroo(), 12, 18, .95),
        lambda k: rect(36, 116, 208, 24, "#f2b31a") + text(150, 136, "UMKC", 22, "#1f5ab0", "900", OLDSERIF, ls=2, sx=1.25),
        hfill="#1f5ab0", hsub="SHOW-ME STATE", bcolor="#2a2a2a")
college("University of Missouri - St. Louis",
        path("M30 36 L38 30 L44 40 L50 28 L56 40 L62 30 L70 36 L62 52 L54 52 L56 80 L50 80 L50 52 L42 52 Z", "#e8a82a", stroke="#a8102a", sw=1) +
        text(55, 72, "TRITONS", 6, "#a8102a", "900", SANS, style="italic") +
        text(48, 90, "UMSL", 24, "#a8102a", "900", OLDSERIF, style="italic", stroke="#f2c86a", sw=1.2),
        lambda k: text(182, 126, "UNIVERSITY of MISSOURI", 10.5, "#e8a82a", "700", SANS) + text(182, 137, "ST. LOUIS", 13, "#a8102a", "700", SANS, ls=.6),
        hfill="#a8102a", bcolor="#2a2a2a")
college("Washington University",
        shield(24, 42, 54, 60, "#c8202e") + shield(28, 46, 46, 52, WHITE) + rect(28, 46, 46, 14, "#c8202e") +
        "".join(star(36 + i * 15, 53, 4, WHITE) for i in range(3)) + rect(28, 64, 46, 6, "#c8202e") + rect(28, 78, 46, 6, "#c8202e") +
        path("M42 62 L51 66 L60 62 L60 76 L51 80 L42 76 Z", WHITE, stroke="#c8202e", sw=1.2) +
        "".join(text(36 + i * 15, 96, "⚜", 8, "#c8202e", "400", SERIF) for i in range(3)),
        lambda k: rect(110, 124, 10, 10, WHITE) + text(166, 137, "WashU", 19, WHITE, "400", OLDSERIF),
        under=lambda k: rect(5, 113, 290, 32, "#c12032"), hfill="#1a5a2a", jfill=WHITE, yfill=WHITE,
        over=lambda k: circle(67, 129, 2.2, WHITE) + circle(233, 129, 2.2, WHITE), holes_on=False)
college("Webster University",
        text(56, 78, "Webster", 21, "#1f3f8a", "700", OLDSERIF, sx=.92) + text(56, 92, "UNIVERSITY", 11, "#1f3f8a", "400", OLDSERIF, ls=.4) +
        path("M24 98 C40 95 70 95 88 98", "none", stroke="#f2b31a", sw=1.6),
        lambda k: text(160, 136, "www.webster.edu", 17, "#1f3f6a", "700", OLDSERIF, ls=.6),
        under=lambda k: rect(5, 117, 290, 26, "#ffaf12"), hfill="#1f5a8a", jfill=WHITE, yfill=WHITE)
college("Westminster College",
        ellipse(52, 72, 32, 40, "#1f3f8a", ) + ellipse(52, 72, 34, 42, "none", ) + ellipse(52, 72, 32, 40, "none", ) +
        ellipse(52, 72, 34, 42, "none") + text(52, 48, "1851", 9, WHITE, "400", OLDSERIF) +
        rect(46, 56, 12, 44, WHITE) + rect(40, 54, 24, 5, WHITE) + rect(42, 98, 20, 4, WHITE) +
        text(34, 82, "W", 14, WHITE, "400", OLDSERIF) + text(72, 82, "C", 14, WHITE, "400", OLDSERIF),
        "WESTMINSTER COLLEGE", tfill="#1f3f8a", tfamily=OLDSERIF, tweight="400", tsize=14,
        face=[(0, WHITE), (.55, WHITE), (.7, "#efead7"), (.85, "#e3dab3"), (1, "#d6c995")], hfill="#1f3f8a", jfill="#1f3f8a", yfill="#1f3f8a",
        over=lambda k: "")
college("William Jewell College",
        rect(18, 44, 56, 60, INK) + rect(21, 47, 50, 54, WHITE) + text(46, 57, "WILLIAM", 8, INK, "400", OLDSERIF) +
        text(46, 67, "JEWELL", 9, INK, "400", OLDSERIF) + building(30, 70, 32, 14, "#d82a5a") + text(46, 98, "COLLEGE", 8.5, INK, "400", OLDSERIF) +
        rect(21, 87, 50, 2, INK),
        "Deo Fisus Labora", zoom=(1.2, 10, 40), tfill="#c8104a", tfamily=OLDSERIF, tweight="400", tstyle="italic", tsize=16, hfill="#c8104a")
college("William Woods University",
        g(owl(), 10, 28, .95) + text(48, 82, "WWU", 22, "#4ab0b0", "900", SANS, stroke="#2a7a7a", sw=.8) +
        text(46, 98, "Owls", 16, "#e85aa0", "400", SCRIPT) + "".join(line(30 + i * 6, 62, 26 + i * 8, 72, "#e85aa0", .8) for i in range(5)),
        "William Woods University", tfill=WHITE, tfamily=CONDENSED, tweight="700", tsize=19, tsx=.8,
        face=[(0, WHITE), (.5, WHITE), (.62, "#e7f1f2"), (.75, "#9bc2c7"), (.88, "#56a5a9"), (1, "#03909a")], hfill="#2a9a9a")
