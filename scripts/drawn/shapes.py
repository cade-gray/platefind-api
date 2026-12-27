"""Reusable silhouettes for drawn plates. Each draws in its own local box
(noted on the function) with the origin at its top-left, so a plate places it
with kit.g(shape, x, y, scale)."""

import math

from kit import circle, ellipse, g, line, path, poly, rect, star


def bear(c="#141414"):
    """Black bear walking right, 100x56."""
    return path("M6 40 C4 30 10 20 22 16 C34 10 52 10 64 14 C70 10 76 8 82 10 L85 6 L88 11 "
                "C92 14 96 18 99 23 L96 27 L89 27 C85 29 83 33 81 37 L81 55 L73 55 L71 41 "
                "C64 43 54 43 46 41 L44 55 L36 55 L35 43 C30 45 24 45 20 43 L20 55 L12 55 L12 47 "
                "C8 47 6 44 6 40 Z", c)


def bear_head(c="#1c2a4a", c2="#ffffff"):
    """A bear's head facing out, 60x60 (generic, not a team mark)."""
    return (circle(12, 12, 9, c) + circle(48, 12, 9, c) +
            path("M30 6 C46 6 56 18 56 32 C56 48 44 58 30 58 C16 58 4 48 4 32 C4 18 14 6 30 6 Z", c) +
            path("M30 30 C38 30 44 38 44 46 C44 52 38 56 30 56 C22 56 16 52 16 46 C16 38 22 30 30 30 Z", c2, .9) +
            ellipse(30, 40, 6, 4, c) + circle(20, 26, 3, c2) + circle(40, 26, 3, c2))


def eagle_head(body="#4a3222", head="#f7f5ef", beak="#f2b62a"):
    """Bald eagle head and shoulders looking left, 64x64."""
    return (path("M28 64 C18 54 20 38 30 30 L64 28 L64 64 Z", body) +
            path("M18 24 C20 10 34 2 48 6 C58 9 64 18 64 32 C54 36 42 38 32 36 C24 34 18 30 18 24 Z", head) +
            path("M46 34 C52 40 58 44 64 44 L64 34 Z", "#d9d4c7") +
            path("M22 15 C14 12 5 16 3 25 C7 23 11 25 13 29 C15 25 19 25 22 28 Z", beak) +
            circle(25, 16, 2.1, "#2a1a0a") + path("M21 13 C25 10 30 11 32 14", "none", stroke="#c8c2b0", sw=1))


def snake(c="#3f4f1a", dark="#26300f"):
    """Coiled rattlesnake, head raised to the right, 70x60."""
    s = dict(fill="none", stroke=c, sw=8, cap="round")
    return (path("M8 52 C8 60 62 60 62 52 C62 46 50 44 35 44 C20 44 10 46 12 40 C14 34 56 36 56 30 "
                 "C56 24 22 24 22 30", **s) +
            path("M22 30 C22 22 32 14 44 12", **s) +
            path("M42 6 C50 4 58 6 62 11 C58 16 50 17 44 15 Z", c) +
            circle(54, 9.5, 1.4, "#f2cf3a") + line(62, 11, 68, 10, "#b3222c", 1.2) +
            path("M8 52 L2 46 M3 49 L7 44", "none", stroke=dark, sw=2.5, cap="round"))


def barn(red="#c8322a", roof="#7a1c14", trim="#ffffff"):
    """Red barn with a gambrel roof, 60x46."""
    return (poly([(4, 18), (14, 6), (46, 6), (56, 18), (56, 46), (4, 46)], red) +
            poly([(2, 19), (13, 4), (47, 4), (58, 19), (54, 19), (45, 8), (15, 8), (6, 19)], roof) +
            rect(22, 26, 16, 20, "none", stroke=trim, sw=1.8) + line(22, 26, 38, 46, trim, 1.6) +
            line(38, 26, 22, 46, trim, 1.6) + rect(26, 12, 8, 7, trim) +
            rect(8, 28, 8, 7, "none", stroke=trim, sw=1.4) + rect(44, 28, 8, 7, "none", stroke=trim, sw=1.4))


def sun_rays(cx, cy, r0, r1, fill, a0=180, a1=360, n=11, w=3):
    out = ""
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        out += line(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                    fill, w)
    return out


def dog_sitting(c="#d9a04a", dark="#a8742a"):
    """Golden retriever sitting, facing left, 52x62."""
    return (path("M14 62 L14 42 C12 32 14 24 20 20 C17 13 19 6 26 4 C33 2 40 6 42 12 L48 16 "
                 "C50 19 47 22 43 22 L39 23 C42 32 44 42 44 52 L48 62 Z", c) +
            path("M26 8 C22 10 21 18 25 24 C28 20 29 13 26 8 Z", dark) +
            circle(34, 10, 1.6, "#1c1c1c") + circle(48, 17, 2, "#1c1c1c") +
            path("M42 22 C44 26 42 30 38 30", "none", stroke="#c84a4a", sw=2))


def cat_sitting(c="#1c1c1c", chest="#ffffff"):
    """Cat sitting, facing right, 34x44."""
    return (path("M6 44 C2 34 6 24 10 20 L8 8 L14 13 L21 13 L27 8 L25 19 C29 25 31 35 27 44 Z", c) +
            path("M13 26 C17 30 19 36 16 44 L22 44 C23 36 21 30 17 25 Z", chest) +
            path("M27 42 C34 42 36 36 33 32", "none", stroke=c, sw=3, cap="round"))


def hiker(c="#1c1c1c"):
    """Hiker with a pack and a pole, walking left, 30x62."""
    return (circle(14, 6, 4.5, c) + path("M9 12 C6 14 6 26 8 34 L5 60 L10 60 L14 40 L18 60 L23 60 L19 34 "
                                         "C21 26 20 16 17 12 Z", c) +
            path("M17 13 C26 13 28 30 22 34 L18 32 Z", c) + line(4, 20, 1, 60, c, 1.6) +
            line(9, 18, 4, 24, c, 3))


def cannon(c="#1a1a1a"):
    """Field cannon on a spoked wheel, barrel to the left, 70x40."""
    spokes = "".join(line(46 + 14 * math.cos(math.radians(a)), 24 + 14 * math.sin(math.radians(a)),
                          46 - 14 * math.cos(math.radians(a)), 24 - 14 * math.sin(math.radians(a)), c, 1.6)
                     for a in range(0, 180, 30))
    return (path("M2 14 L44 10 L46 20 L4 20 Z", c) + path("M40 20 L70 38 L64 40 L36 24 Z", c) +
            circle(46, 24, 15, "none", stroke=c, sw=3) + spokes + circle(46, 24, 3, c))


def skull(c="#ffffff", dark="#141414"):
    """Skull and crossbones, 50x50."""
    bones = (line(6, 30, 44, 48, c, 5) + line(44, 30, 6, 48, c, 5) +
             "".join(circle(x, y, 3.4, c) for x, y in ((5, 28), (8, 32), (45, 28), (42, 32), (5, 50), (8, 46),
                                                         (45, 50), (42, 46))))
    head = (path("M25 2 C37 2 43 10 43 19 C43 26 38 29 36 31 L36 37 L14 37 L14 31 C12 29 7 26 7 19 "
                 "C7 10 13 2 25 2 Z", c) +
            ellipse(18, 19, 5, 5.5, dark) + ellipse(32, 19, 5, 5.5, dark) + poly([(25, 24), (22, 29), (28, 29)], dark) +
            "".join(line(x, 32, x, 37, dark, 1) for x in (19, 23, 27, 31)))
    return bones + head


def duck_head_outline(c="#2f6b3a"):
    """Duck head in outline, facing left, 60x50 (line drawing)."""
    return (path("M58 48 C46 42 42 34 44 24 C46 12 38 4 28 4 C18 4 12 10 12 16 C6 18 2 22 2 24 "
                 "C8 26 14 26 20 24 C22 30 18 38 14 46", "none", stroke=c, sw=3.2, cap="round", join="round") +
            circle(26, 13, 2.2, c))


def kids_circle(c="#c5d5e6"):
    """Two children holding hands inside a ring, 70x70."""
    return (circle(35, 35, 33, "none", stroke=c, sw=3) +
            circle(24, 22, 8, c) + circle(46, 22, 8, c) +
            path("M14 66 L16 34 C16 30 32 30 32 34 L33 66 Z", c) +
            path("M38 66 L36 34 C36 30 56 30 56 34 L54 56 L58 56 Z", c) +
            path("M30 44 L40 44", "none", stroke=c, sw=5, cap="round"))


def iris(c="#7b5bb8", c2="#4a2f8a", leaf="#3d7a3a"):
    """A purple iris on its stem, 30x60."""
    return (path("M15 60 L15 22", "none", stroke=leaf, sw=2) +
            path("M15 58 C8 44 6 30 9 20", "none", stroke=leaf, sw=2.4) +
            path("M15 58 C22 46 26 34 24 24", "none", stroke=leaf, sw=2.4) +
            ellipse(9, 16, 6, 10, c, rotate=-30) + ellipse(21, 16, 6, 10, c, rotate=30) +
            ellipse(15, 10, 5, 10, c2) + ellipse(15, 22, 8, 5, c2) + ellipse(15, 21, 2, 4, "#f2c230"))


def turkey(fan="#6b4a2a", body="#2b2118", wattle="#c8322a"):
    """Strutting turkey, fan spread, facing right, 70x60."""
    feathers = ""
    for i in range(9):
        a = math.radians(200 + i * 17.5)
        feathers += ellipse(28 + 20 * math.cos(a), 30 + 20 * math.sin(a), 6, 15, fan,
                            rotate=math.degrees(a) + 90)
        feathers += ellipse(28 + 30 * math.cos(a), 30 + 30 * math.sin(a), 4, 4, "#e8dcc4",
                            rotate=math.degrees(a))
    return (feathers + ellipse(34, 40, 18, 14, body) + path("M44 34 C50 26 50 18 52 14", "none",
            stroke="#6d8fb5", sw=5, cap="round") + circle(53, 13, 4.5, "#6d8fb5") +
            path("M52 16 C54 22 52 26 50 28", "none", stroke=wattle, sw=3, cap="round") +
            poly([(57, 12), (61, 13), (57, 15)], "#d9a04a") + line(30, 52, 28, 60, "#a8742a", 2) +
            line(38, 52, 40, 60, "#a8742a", 2))


def campus(c="#1f2f6b"):
    """Victorian campus hall with a tall spire, 140x60."""
    return (poly([(0, 60), (0, 30), (10, 22), (20, 30), (20, 60)], c) +
            poly([(12, 22), (10, 0), (8, 22)], c) +
            rect(18, 28, 44, 32, c) + poly([(18, 28), (40, 14), (62, 28)], c) +
            rect(60, 18, 22, 42, c) + poly([(58, 18), (71, 2), (84, 18)], c) +
            rect(82, 30, 34, 30, c) + poly([(82, 30), (99, 20), (116, 30)], c) +
            rect(114, 22, 14, 38, c) + poly([(112, 22), (121, 8), (130, 22)], c) +
            "".join(rect(x, 36, 3, 6, "#f6e7b0", opacity=.7) for x in (24, 32, 40, 48, 66, 74, 88, 96, 104)))


def badge_star(field="#1f3f8a", gold="#e2b53a"):
    """A police-style five-point star inside a ring, 56x56."""
    return (circle(28, 28, 27, gold) + circle(28, 28, 23, "#ffffff") +
            circle(28, 28, 21, "none", stroke=field, sw=1.2) + star(28, 29, 18, field, inner=.45) +
            circle(28, 29, 6, gold))


def truss_bridge(c="#ffffff"):
    """Steel truss bridge span, 120x40."""
    out = line(0, 34, 120, 34, c, 3) + path("M0 34 L20 10 L100 10 L120 34", "none", stroke=c, sw=2.4)
    for i in range(5):
        x = 20 + i * 20
        out += line(x, 10, x, 34, c, 1.6) + line(x, 34, x + 20, 10, c, 1.4)
    return out


def apple_books():
    """Red apple on a stack of school books with a mortarboard, 60x56."""
    return (rect(4, 40, 52, 8, "#1f4fa3") + rect(8, 32, 46, 8, "#2f6b3a") + rect(2, 48, 54, 8, "#8a1d17") +
            path("M24 34 C14 34 12 22 18 16 C22 13 26 15 28 16 C30 15 34 13 38 16 C44 22 42 34 32 34 Z",
                 "#d8282a") + path("M28 16 C28 12 30 9 32 8", "none", stroke="#4a3222", sw=1.6) +
            poly([(20, 6), (36, 0), (52, 6), (36, 12)], "#141414") + line(48, 7, 48, 14, "#e2b53a", 1.2))


def house(c="#5a5a5a", roof="#3a3a3a"):
    """Two-storey antebellum house with a porch, 70x50."""
    return (rect(6, 16, 58, 34, c) + poly([(2, 18), (35, 2), (68, 18)], roof) +
            "".join(rect(x, 22, 6, 9, "#d6dde4") for x in (12, 24, 40, 52)) +
            "".join(rect(x, 36, 2, 14, "#e8e8e8") for x in (10, 22, 34, 46, 58)) +
            rect(6, 34, 58, 2, "#e8e8e8") + rect(50, 0, 5, 10, roof))


def sunflower(cx, cy, r, petal="#f2c230", center="#5a3a1a"):
    out = "".join(ellipse(cx + r * 0.9 * math.cos(math.radians(a)), cy + r * 0.9 * math.sin(math.radians(a)),
                          r * 0.55, r * 0.22, petal, rotate=a) for a in range(0, 360, 30))
    return out + circle(cx, cy, r * 0.5, center)


def kneeling_officer(c="#9fb3d1", dark="#3b4f78"):
    """An officer kneeling with head bowed, facing right, 50x70."""
    return (circle(30, 10, 7, c) + path("M22 18 C30 16 38 20 38 28 L36 44 L44 46 L46 64 L40 64 L38 52 L24 52 "
                                       "L22 64 L8 64 L10 56 L16 56 L18 40 C16 32 18 22 22 18 Z", c) +
            path("M26 22 L34 40 L30 42 L24 26 Z", dark) + path("M38 28 L44 36 L40 38", "none", stroke=c, sw=4))


def maltese_cross(c="#c8322a", c2="#ffffff"):
    """Fire-service cross, 56x56."""
    arm = "M28 28 L18 4 C24 8 32 8 38 4 Z"
    return ("".join(f'<g transform="rotate({a} 28 28)">{path(arm, c)}</g>' for a in (0, 90, 180, 270)) +
            circle(28, 28, 11, c2) + circle(28, 28, 9, c) +
            f'<text x="28" y="33" font-family="Georgia,serif" font-size="13" font-weight="700" fill="{c2}" '
            f'text-anchor="middle">F</text>')


def house_ring(red="#c8322a", ring="#7a7a7a"):
    """A small house inside a ring, 50x50."""
    return (circle(25, 25, 23, "#ffffff", stroke=ring, sw=2.5) +
            poly([(10, 26), (25, 12), (40, 26)], ring) + rect(14, 26, 22, 16, red) +
            rect(27, 30, 7, 7, "#ffffff") + rect(17, 31, 6, 11, "#3a3a3a"))


def jeep_outline(c="#ffffff"):
    """Off-road SUV in line drawing, facing front-right, 80x56."""
    s = dict(fill="none", stroke=c, sw=1.8, join="round")
    return (path("M6 30 L10 14 L44 10 L56 22 L76 24 L78 40 L6 42 Z", **s) +
            path("M12 16 L42 13 L50 22 L14 24 Z", **s) +
            "".join(line(60 + i * 3, 27, 60 + i * 3, 36, c, 1.2) for i in range(5)) +
            circle(20, 44, 10, "none", stroke=c, sw=2.4) + circle(20, 44, 4, "none", stroke=c, sw=1.4) +
            circle(66, 44, 10, "none", stroke=c, sw=2.4) + circle(66, 44, 4, "none", stroke=c, sw=1.4) +
            circle(56, 30, 3, "none", stroke=c, sw=1.4))


def crest(c="#8a1d17", gold="#e2b53a"):
    """A generic heraldic crest: shield, helm and wreath, 56x60."""
    return (path("M10 22 C4 30 6 48 28 58 C50 48 52 30 46 22 Z", gold) +
            path("M14 22 L28 22 L28 54 C14 48 10 36 14 22 Z", c) + path("M28 22 L42 22 C46 36 42 48 28 54 Z", "#1c1c1c") +
            path("M18 18 C18 8 38 8 38 18 Z", "#8a8f99") + rect(16, 18, 24, 4, gold) +
            path("M4 30 C0 20 6 12 12 16 M52 30 C56 20 50 12 44 16", "none", stroke="#3d7a3a", sw=3))


def heart(c="#d8282a", stitch="#ffffff"):
    """Plump heart with a stitched edge, 60x54."""
    d = "M30 52 C8 38 2 26 4 16 C6 6 16 2 24 6 C27 8 29 10 30 12 C31 10 33 8 36 6 C44 2 54 6 56 16 C58 26 52 38 30 52 Z"
    return path(d, c) + g(path(d, "none", stroke=stitch, sw=1.6) .replace('/>', ' stroke-dasharray="3 2.4"/>'),
                         6, 5.4, .8)


def lineman_pole(c="#141414"):
    """Utility pole with cross-arms and a climbing lineman, 70x110."""
    return (rect(30, 0, 6, 110, c) + rect(6, 10, 56, 4, c) + rect(12, 26, 44, 3, c) +
            line(6, 14, -10, 40, c, 1) + line(62, 14, 80, 36, c, 1) +
            circle(44, 40, 4.5, c) + path("M38 46 C44 44 50 46 50 52 L48 66 L54 82 L50 84 L42 70 L38 84 L34 82 "
                                         "L36 66 Z", c) + line(46, 50, 36, 36, c, 3) + line(38, 52, 32, 58, c, 3))


def square_compass(c="#e2b53a"):
    """Square and compasses with a G, 50x46."""
    return (path("M25 4 L8 40 M25 4 L42 40", "none", stroke=c, sw=3.4, cap="round") + circle(25, 5, 3, c) +
            path("M6 26 L25 44 L44 26", "none", stroke=c, sw=3.4) +
            f'<text x="25" y="32" font-family="Georgia,serif" font-size="14" font-weight="700" fill="{c}" '
            f'text-anchor="middle">G</text>')


def guitar(body="#e0801e", edge="#7a2a0a", neck="#3a2410"):
    """Semi-hollow electric guitar lying across, body at left, 200x80."""
    return (path("M6 40 C2 20 20 6 40 10 C52 12 56 22 66 22 C76 22 80 12 92 14 C108 18 112 34 104 46 "
                 "C112 58 104 76 86 74 C74 72 70 62 60 62 C50 62 44 76 28 74 C10 72 6 58 6 40 Z", body,
                 stroke=edge, sw=4) +
            path("M30 34 C26 30 26 26 30 24 M30 56 C26 60 26 64 30 66", "none", stroke="#1c1c1c", sw=2.4) +
            rect(98, 36, 96, 9, neck) + "".join(line(100 + i * 8, 36, 100 + i * 8, 45, "#d6d6d6", .8) for i in range(12)) +
            rect(186, 32, 14, 17, neck, rx=2) + rect(48, 34, 14, 6, "#e8e8e8") + rect(70, 34, 14, 6, "#e8e8e8") +
            "".join(line(40, 37 + i * 1.2, 198, 37 + i * 1.2, "#f4f4f4", .35) for i in range(6)))


def paper_dolls(c="#d8282a"):
    """Two paper-doll children holding hands, 56x46."""
    one = (circle(12, 8, 7, c) + path("M2 18 L22 18 L22 26 L18 26 L18 46 L14 46 L13 34 L11 34 L10 46 L6 46 "
                                      "L6 26 L2 26 Z", c))
    return one + g(one, 28, 0) + rect(20, 18, 12, 6, c)


def skyline_nash(c="#9ed3ea"):
    """Nashville-style skyline with the two-spired tower, 300x60."""
    return (poly([(0, 60), (0, 42), (14, 42), (14, 30), (26, 30), (26, 38), (38, 38), (38, 20), (50, 20), (50, 36),
                  (62, 36), (62, 26), (70, 26), (70, 6), (73, 14), (76, 14), (80, 14), (83, 6), (83, 26), (92, 26),
                  (92, 34), (104, 34), (104, 16), (118, 16), (118, 30), (130, 30), (130, 40), (150, 40), (150, 28),
                  (162, 28), (162, 44), (182, 44), (182, 34), (196, 34), (196, 46), (300, 46), (300, 60)], c))


def claw(c="#041e42", gold="#ffb81c"):
    """Generic sabre-tooth claw marks, 60x40 (not a team mark)."""
    return "".join(path(f"M{6 + i * 16} 4 C{14 + i * 16} 14 {12 + i * 16} 28 {4 + i * 16} 38", "none",
                        stroke=c if i % 2 else gold, sw=6, cap="round") for i in range(4))


def puzzle(cx, cy, s, fill, rot=0):
    """One jigsaw piece, about 2s across, centred on (cx, cy)."""
    d = (f"M{-s} {-s} L{-s * .25} {-s} C{-s * .3} {-s * 1.5} {s * .3} {-s * 1.5} {s * .25} {-s} L{s} {-s} "
         f"L{s} {-s * .25} C{s * 1.5} {-s * .3} {s * 1.5} {s * .3} {s} {s * .25} L{s} {s} L{s * .25} {s} "
         f"C{s * .3} {s * .6} {-s * .3} {s * .6} {-s * .25} {s} L{-s} {s} Z")
    return f'<g transform="translate({cx} {cy}) rotate({rot})">{path(d, fill)}</g>'


def balloon(cx, cy, r, fill, string="#6b6b6b", length=30):
    return (path(f"M{cx} {cy + r} C{cx - 4} {cy + r + length * .4} {cx + 4} {cy + r + length * .7} {cx} "
                 f"{cy + r + length}", "none", stroke=string, sw=.8) + ellipse(cx, cy, r * .85, r, fill) +
            poly([(cx, cy + r - 1), (cx - 2, cy + r + 3), (cx + 2, cy + r + 3)], fill))


def child(c="#f2c230", skin="#e8b48a"):
    """A small cartoon child, 22x40."""
    return (circle(11, 7, 6, skin) + path("M5 4 C7 -1 15 -1 17 4", "none", stroke="#5a3a1a", sw=2.4) +
            poly([(3, 30), (11, 13), (19, 30)], c) + line(8, 30, 7, 40, skin, 2) + line(14, 30, 15, 40, skin, 2) +
            line(5, 18, 0, 12, skin, 1.8) + line(17, 18, 22, 12, skin, 1.8))


def bolt(c="#7fd4ff"):
    """A zig-zag lightning streak, 300x24."""
    pts = "M0 14 L20 8 L34 16 L52 6 L66 18 L84 10 L100 20 L122 8 L140 16 L160 4 L176 18 L196 8 L214 16 L232 6 " \
          "L248 18 L268 8 L284 16 L300 10"
    return path(pts, "none", stroke=c, sw=2.2, join="round") + path(pts, "none", stroke="#ffffff", sw=.8)


def ribbon_loop(c="#e2457a"):
    """Awareness ribbon drawn huge, as a loop crossing at the bottom, 160x160."""
    return (path("M80 160 C40 120 10 80 30 40 C44 10 116 10 130 40 C150 80 120 120 80 160", "none", stroke=c,
                 sw=26, cap="butt") + path("M80 160 L120 200 M80 160 L40 200", "none", stroke=c, sw=26))


def buck(c="#6b4a2a", antler="#d9c4a0", belly="#f2ead8"):
    """White-tailed buck, head up, facing right, 70x70."""
    return (path("M6 68 L10 46 C8 38 12 30 22 28 L44 26 C48 18 50 12 54 10 L60 12 C64 14 66 18 64 22 "
                 "L58 24 C56 30 54 36 52 42 L54 68 L48 68 L46 50 L24 50 L20 68 Z", c) +
            path("M52 10 C48 2 42 0 36 2 M48 6 L44 0 M44 4 L38 -2 M56 10 C58 2 64 0 70 2 M60 6 L64 0 M64 4 L70 -1",
                 "none", stroke=antler, sw=2.2, cap="round") +
            ellipse(28, 46, 12, 4, belly) + circle(58, 14, 1.4, "#141414") + ellipse(64, 20, 2, 1.4, "#141414"))


def teddy(c="#8a5a2a", muzzle="#d9b48a", shirt="#3a9a4a"):
    """Teddy bear head and shoulders in a shirt, facing out, 90x90."""
    return (path("M4 90 C8 66 24 58 45 58 C66 58 82 66 86 90 Z", shirt) +
            circle(18, 14, 12, c) + circle(72, 14, 12, c) + circle(18, 14, 6, muzzle) + circle(72, 14, 6, muzzle) +
            ellipse(45, 36, 34, 30, c) + ellipse(45, 46, 15, 11, muzzle) + ellipse(45, 41, 6, 4.5, "#2a1a0a") +
            circle(33, 30, 3.6, "#2a1a0a") + circle(57, 30, 3.6, "#2a1a0a") +
            path("M39 50 C42 54 48 54 51 50", "none", stroke="#2a1a0a", sw=1.6))


def dog_head(c="#c88a3a", dark="#8a5a1a"):
    """Long-eared dog head, facing left, 46x46."""
    return (path("M10 14 C14 4 30 0 38 8 C44 14 44 26 40 34 C36 42 26 44 20 40 L8 30 C4 26 6 18 10 14 Z", c) +
            path("M30 8 C40 10 46 24 42 40 C38 34 32 26 30 8 Z", dark) + ellipse(9, 24, 4, 3, "#1c1c1c") +
            circle(22, 16, 1.8, "#1c1c1c"))


def figure(skin="#e8c4a0", hair="#c88a4a", coat="#141414", scarf="#f28a1e"):
    """A person, shoulders up, arms folded, facing out, 70x90 (no likeness)."""
    return (path("M2 90 C4 66 18 56 35 56 C52 56 66 66 68 90 Z", coat) +
            path("M24 58 L35 76 L46 58 L42 56 L35 66 L28 56 Z", scarf) +
            rect(30, 44, 10, 14, skin) + ellipse(35, 32, 14, 17, skin) +
            path("M20 30 C18 12 30 8 38 10 C48 10 54 18 50 34 C48 24 40 18 30 20 C24 22 22 26 20 30 Z", hair) +
            path("M10 80 C26 74 44 74 60 80 L58 88 C44 82 26 82 12 88 Z", coat, stroke="#2a2a2a", sw=1))


def canoe_people(c="#141414"):
    """Canoe with two paddlers in silhouette, 120x80."""
    return (path("M2 62 C30 72 90 72 118 60 L114 66 C90 78 30 78 6 68 Z", c) +
            circle(30, 30, 6, c) + path("M22 62 L24 40 C26 36 34 36 36 40 L38 62 Z", c) +
            circle(78, 22, 7, c) + path("M68 62 L70 34 C72 28 84 28 86 34 L88 62 Z", c) +
            line(94, 20, 104, 74, c, 2.4) + ellipse(104, 74, 3, 7, c, rotate=-15) +
            line(36, 44, 48, 34, c, 3) + line(86, 40, 96, 30, c, 3))


def bee(body="#f2c230", stripe="#1c1c1c", wing="#ffffff"):
    """Honeybee, 30x22."""
    return (ellipse(9, 6, 7, 5, wing, .85, rotate=-20) + ellipse(17, 5, 7, 5, wing, .85, rotate=20) +
            ellipse(15, 14, 11, 7, body) + rect(10, 7, 3, 14, stripe) + rect(16, 7, 3, 14, stripe) +
            circle(26, 13, 4, stripe) + poly([(4, 14), (0, 15), (4, 16)], stripe))


def three_feet_sign():
    """Yellow oval share-the-road sign with a car and a bike, 70x44."""
    return (ellipse(35, 22, 34, 21, "#141414") + ellipse(35, 22, 32, 19, "#f2d01e") +
            text_safe(46, 20, "3FEET", 11) +
            rect(8, 18, 20, 8, "#141414", rx=2) + circle(12, 27, 2.6, "#141414") + circle(24, 27, 2.6, "#141414") +
            circle(52, 28, 3.4, "none", stroke="#141414", sw=1.2) + circle(62, 28, 3.4, "none", stroke="#141414", sw=1.2) +
            rect(10, 33, 50, 7, "#141414", rx=1) +
            '<text x="35" y="39" font-family="Arial,sans-serif" font-size="6" font-weight="800" fill="#f2d01e" '
            'text-anchor="middle">IT\'S THE LAW</text>')


def text_safe(x, y, body, size, fill="#141414"):
    return (f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="900" '
            f'fill="{fill}" text-anchor="middle">{body}</text>')


def guitar_player(c="#141414"):
    """Singer playing an acoustic guitar, silhouette, 70x90 (no likeness)."""
    return (circle(34, 12, 9, c) + path("M26 6 C28 -2 44 -2 44 8 C40 4 32 4 26 6 Z", c) +
            path("M18 90 L20 40 C22 26 46 26 50 40 L52 90 Z", c) +
            ellipse(32, 62, 16, 13, "#7a4a1e", rotate=-30) + circle(32, 62, 4, "#2a1a0a") +
            line(40, 56, 66, 34, "#5a3a1a", 4) + line(20, 44, 30, 62, c, 5))


def soccer_crest(c="#ece83a", dark="#1f1f5f"):
    """Generic octagonal club crest, 44x56 (not a club mark)."""
    return (poly([(10, 0), (34, 0), (44, 10), (44, 44), (22, 56), (0, 44), (0, 10)], c) +
            poly([(13, 5), (31, 5), (39, 13), (39, 41), (22, 50), (5, 41), (5, 13)], dark) +
            path("M14 14 L14 38 M30 14 L30 38 M14 14 L30 38", "none", stroke=c, sw=3.4))


def bass(c="#7a6a3a", belly="#e8d8a0", bars="#4a3a1a"):
    """Smallmouth bass leaping, head up-right, 90x60."""
    body = ("M4 52 C10 40 24 30 44 22 C60 16 74 12 84 6 C88 10 88 16 84 20 L90 24 C84 30 76 30 70 30 "
            "C56 40 40 48 22 52 L14 60 L10 50 Z")
    return (path(body, c) + path("M30 44 C46 40 60 34 72 28 C60 38 46 46 30 50 Z", belly) +
            "".join(path(f"M{30 + i * 10} {38 - i * 4} L{34 + i * 10} {46 - i * 4}", "none", stroke=bars, sw=2.4)
                    for i in range(4)) +
            path("M40 22 L50 10 L58 18 Z", c) + circle(80, 12, 2, "#c8322a") + line(84, 20, 90, 18, bars, 1.4))


def horse_walking(c="#141414"):
    """Gaited horse, head high, front leg lifted, facing left, 80x80."""
    return path("M18 6 L24 2 L26 8 C30 12 32 20 32 28 C40 30 56 30 64 32 C72 34 76 42 74 52 L78 76 L72 76 "
                "L68 56 C62 58 54 58 50 56 L48 76 L42 76 L42 56 C38 54 34 52 32 48 C30 52 24 56 20 54 L22 48 "
                "C26 46 28 42 26 36 C22 30 16 26 10 26 C6 24 6 20 10 18 Z M74 40 C80 44 82 52 78 60 L76 50 Z", c)


def tiger_face():
    """Tiger's head, facing out, 80x80."""
    o, d, w = "#e8892a", "#1c1208", "#f7efe0"
    stripes = "".join(path(f"M{x} {y} C{x + dx} {y + 6} {x + dx} {y + 12} {x} {y + 18}", "none", stroke=d, sw=2.4)
                      for x, y, dx in ((16, 24, 6), (22, 14, 4), (64, 24, -6), (58, 14, -4), (40, 6, 0)))
    return (circle(14, 12, 9, o) + circle(66, 12, 9, o) + circle(14, 12, 4, d) + circle(66, 12, 4, d) +
            ellipse(40, 42, 34, 36, o) + stripes + ellipse(40, 58, 16, 14, w) +
            ellipse(28, 38, 5, 3.4, "#d9b02a") + ellipse(52, 38, 5, 3.4, "#d9b02a") +
            circle(28, 38, 1.8, d) + circle(52, 38, 1.8, d) + poly([(34, 50), (46, 50), (40, 56)], "#c8606a") +
            path("M40 56 L40 62 M34 64 C38 66 42 66 46 64", "none", stroke=d, sw=1.4))


def bamboo(x, h, c="#8ab84a"):
    out = rect(x, 0, 5, h, c, opacity=.7)
    for y in range(10, int(h), 22):
        out += rect(x - 1, y, 7, 2, "#5a8a2a", opacity=.7)
        out += ellipse(x + 14, y - 4, 12, 3, "#7aa83a", .6, rotate=-25)
    return out


def realtor_sign(c="#8a1a1a"):
    """A for-sale sign on a post, 60x90."""
    return (rect(4, 0, 6, 90, c) + rect(4, 8, 54, 5, c) + rect(16, 0, 34, 10, "#ffffff", stroke=c, sw=1.2) +
            '<text x="33" y="8" font-family="Arial,sans-serif" font-size="7" font-weight="800" fill="#c8322a" '
            'text-anchor="middle">SOLD</text>' +
            rect(20, 14, 36, 36, "#ffffff", stroke="#1f2f6b", sw=2) + rect(28, 20, 20, 22, "#1f2f6b") +
            '<text x="38" y="38" font-family="Georgia,serif" font-size="18" font-weight="700" fill="#ffffff" '
            'text-anchor="middle">R</text>')


def praying_child(c="#c4c4c4"):
    """Child kneeling in prayer, profile facing right, 90x110."""
    return path("M30 20 C30 6 52 2 58 16 C62 26 58 38 50 42 C60 46 70 54 74 64 L82 60 L84 66 L76 72 "
                "C78 84 76 100 70 110 L10 110 C6 96 12 70 30 50 C26 44 24 34 30 20 Z", c)


def soldier_child(c="#1c2a5a"):
    """Soldier holding a child, silhouette, 60x60."""
    return (circle(18, 10, 7, c) + path("M6 60 L8 24 C10 18 26 18 30 24 L34 60 Z", c) +
            circle(40, 22, 6, c) + path("M30 60 L32 32 C34 28 46 28 48 32 L50 60 Z", c) +
            line(28, 30, 38, 34, c, 4))


def cartoon_fish(body="#e87aa0", fin="#3ab8b0"):
    """Big cartoon fish facing left, 260x80."""
    return (path("M10 40 C30 6 140 0 220 22 L258 4 L250 40 L258 76 L220 58 C140 80 30 74 10 40 Z", body,
                 stroke="#2a8a8a", sw=3) +
            path("M120 10 C140 -6 170 -4 190 12 Z", fin) + path("M120 70 C140 84 170 82 186 68 Z", fin) +
            circle(40, 32, 11, "#ffffff", stroke="#2a2a2a", sw=2) + circle(44, 34, 4.5, "#2a2a2a") +
            path("M14 48 C24 56 36 56 44 50", "none", stroke="#2a2a2a", sw=2.4) +
            "".join(circle(70 + (i * 37) % 150, 20 + (i * 17) % 40, 2, "#ffffff", .7) for i in range(14)))


def cool_cat(c="#4ab8c8", dark="#1f3a5a"):
    """Cartoon cat in sunglasses with a saxophone, 90x90."""
    return (poly([(14, 14), (22, 0), (32, 14)], c, stroke=dark, sw=2) +
            poly([(52, 14), (62, 0), (70, 14)], c, stroke=dark, sw=2) +
            ellipse(42, 32, 32, 24, c, ) + rect(18, 24, 20, 10, dark, rx=4) + rect(46, 24, 20, 10, dark, rx=4) +
            line(38, 28, 46, 28, dark, 2) + path("M34 46 C40 50 46 50 52 46", "none", stroke=dark, sw=2) +
            path("M20 56 C18 70 22 86 30 90 L66 90 C72 80 70 64 62 56 Z", "#6a7ad0") +
            path("M60 50 L76 60 C84 66 86 80 78 86 C70 90 62 84 64 76", "none", stroke="#e8b83a", sw=6, cap="round"))


def trout(body="#5a6a3a", belly="#e8642a", spots="#f2d23a"):
    """Brook trout swimming left, 280x70."""
    d = "M4 36 C20 14 80 4 160 8 C210 10 240 20 256 30 L278 12 L272 36 L278 60 L256 44 C240 54 210 62 160 64 C80 66 20 58 4 36 Z"
    out = path(d, body) + path("M30 48 C80 60 180 62 250 42 C210 58 160 66 100 62 C60 60 40 56 30 48 Z", belly)
    out += "".join(circle(40 + (i * 29) % 210, 18 + (i * 13) % 26, 2.4, spots if i % 3 else "#d8282a") for i in range(26))
    out += path("M150 8 C160 -4 190 -2 200 10 Z", body) + circle(22, 30, 4, "#141414") + circle(22, 30, 1.4, "#ffffff")
    return out


def helmet(shell="#ffffff", stripe="#f28a1e", mask="#2a2a2a"):
    """Football helmet facing left, 60x50 (generic)."""
    return (path("M6 30 C4 12 22 0 40 2 C54 4 60 16 58 30 C58 40 52 46 44 48 L20 48 C14 44 8 38 6 30 Z", shell,
                 stroke="#2a2a2a", sw=2) + path("M30 2 C36 14 38 30 36 48", "none", stroke=stripe, sw=5) +
            path("M6 30 L-6 30 M8 38 L-6 38 M-6 26 L-6 44", "none", stroke=mask, sw=2.4) + circle(44, 32, 4, mask))


def checkers(x, y, w, h, size, c):
    out = ""
    for r in range(int(h // size)):
        for col in range(int(w // size)):
            if (r + col) % 2 == 0:
                out += rect(x + col * size, y + r * size, size, size, c)
    return out


def basketball(c="#f28a1e", seam="#3a1a0a"):
    """Basketball, 40x40."""
    return (circle(20, 20, 19, c) + path("M1 20 L39 20 M20 1 L20 39 M6 6 C14 14 14 26 6 34 M34 6 C26 14 26 26 34 34",
                                        "none", stroke=seam, sw=1.4))


def bluebird_branch():
    """Eastern bluebird perched on a leafy branch, facing left, 80x70."""
    return (path("M0 60 C30 52 50 56 80 40", "none", stroke="#5a3a1a", sw=3) +
            "".join(ellipse(x, y, 7, 3.5, "#4a8a3a", rotate=r) for x, y, r in ((10, 50, -30), (24, 62, 20),
                                                                                 (60, 40, -40), (70, 50, 30))) +
            "".join(circle(x, y, 2.4, "#e8642a") for x, y in ((16, 46), (66, 36), (30, 64))) +
            path("M30 50 C24 40 26 26 36 20 C40 14 48 14 50 20 L56 22 L50 24 C54 34 50 46 40 52 L56 66 L44 60 Z",
                 "#2f63c9") +
            path("M34 30 C30 40 34 48 40 50 C46 44 46 36 42 30 Z", "#e8862a") + circle(44, 19, 1.6, "#141414"))


def kite(c="#e8322a", tail="#e8322a"):
    """Diamond kite with a ribboned tail, 70x70."""
    return (poly([(10, 20), (40, 4), (50, 34), (20, 44)], c) + line(10, 20, 50, 34, "#8a1a1a", 1) +
            line(40, 4, 20, 44, "#8a1a1a", 1) +
            path("M20 44 C30 54 40 46 50 56 C58 64 64 58 70 66", "none", stroke=tail, sw=2) +
            "".join(poly([(x, y), (x + 5, y - 3), (x + 5, y + 3)], tail) for x, y in ((30, 50), (46, 54), (60, 62))))


def hummingbird(c="#3a8a5a", throat="#c8202e"):
    """Hummingbird hovering, facing right, 60x40."""
    return (ellipse(26, 22, 14, 7, c, rotate=-10) + path("M12 24 L0 30 L4 22 Z", c) +
            ellipse(22, 10, 14, 4, "#a8c8d8", .8, rotate=-40) + circle(40, 18, 5.5, c) +
            path("M36 22 C38 26 42 26 44 22 Z", throat) + line(45, 17, 60, 15, "#2a2a2a", 1.4) +
            circle(41, 16.5, 1, "#141414"))


def flower_spray(x, y, c="#d8282a", n=5, seed=0):
    out = ""
    for i in range(n):
        a = (i * 73 + seed * 41) % 360
        cx, cy = x + 16 * math.cos(math.radians(a)), y + 12 * math.sin(math.radians(a))
        out += "".join(ellipse(cx + 3 * math.cos(math.radians(b)), cy + 3 * math.sin(math.radians(b)), 3.4, 2,
                               c, rotate=b) for b in range(0, 360, 72))
        out += ellipse(cx - 6, cy + 4, 6, 2.4, "#3a7a3a", rotate=a)
    return out


def horse_standing(c="#141414"):
    """Horse standing square, head up, facing right, 100x80."""
    return path("M20 30 C30 26 55 26 68 28 L74 18 C78 10 84 6 88 4 L89 0 L92 4 C96 8 100 14 100 18 L98 22 "
                "C94 22 90 20 86 18 C82 24 80 30 78 36 C78 42 76 46 74 48 L76 64 L79 80 L75 80 L71 64 L69 52 "
                "L66 64 L68 80 L64 80 L62 64 L62 51 C54 52 44 52 36 50 L37 64 L40 80 L36 80 L32 66 L29 54 L27 66 "
                "L29 80 L25 80 L22 66 L20 50 C18 44 18 38 19 34 C14 40 10 50 8 60 C8 48 12 36 20 30 Z", c)


def horse_head(c="#8a4a1a", blaze="#ffffff"):
    """Horse head and neck, facing right, ears up, 70x100."""
    return (path("M6 100 C4 76 8 52 20 34 L22 16 L28 26 L32 12 L36 24 C46 26 54 34 58 46 L68 66 C72 72 70 80 62 80 "
                 "C56 80 50 76 46 70 C42 70 38 74 38 80 C40 90 44 96 48 100 Z", c) +
            path("M40 30 C46 36 52 48 60 64 L56 66 C50 54 44 42 38 34 Z", blaze) +
            circle(44, 44, 2.2, "#141414") + ellipse(64, 74, 2.4, 1.6, "#141414"))


def horse_running(c="#141414"):
    """Racehorse at full stretch, facing left, 110x60."""
    return path("M2 18 L10 10 L14 12 C20 8 28 10 32 16 C44 18 70 16 84 20 C94 22 102 26 108 20 L110 24 C104 32 96 34 90 32 "
                "L96 44 L108 56 L104 60 L88 46 L80 36 C70 40 56 40 44 38 L30 50 L12 58 L10 54 L24 44 L30 34 C24 30 20 26 18 22 "
                "L8 26 Z", c)


def deer_head(c="#8a5a2a", muzzle="#e8dcc0", antler="#d8c098"):
    """White-tailed buck's head and neck with a full rack, facing right, 90x90."""
    rack = ("M30 30 C20 22 14 10 18 0 M22 18 L12 14 M20 8 L10 2 M44 30 C54 22 62 10 58 0 M54 18 L64 12 M57 8 L68 4 "
            "M26 24 L28 10 M48 24 L48 10")
    return (path(rack, "none", stroke=antler, sw=2.6, cap="round") +
            path("M26 30 C30 26 44 26 48 30 C54 34 58 42 60 50 L70 58 C74 62 70 68 64 66 L52 62 C50 72 50 82 56 90 L16 90 "
                 "C20 76 22 62 22 50 C18 46 12 44 10 40 L22 36 Z", c) +
            path("M58 52 L70 58 C72 62 70 66 64 64 L54 60 Z", muzzle) + circle(46, 42, 2, "#141414") + ellipse(68, 60, 2, 1.4, "#141414"))


def medal(x, y, stripes, pendant="star", metal="#c9a23a", s=1.0):
    """A medal on its ribbon: ribbon 26*s wide at (x, y) top-left, pendant below.
    Places itself (no g() needed). Pendants: star, cross, flycross, disc,
    compass, legion, navycross, heart."""
    w = 26 * s
    h = 30 * s
    bw = w / len(stripes)
    out = "".join(rect(x + i * bw, y, bw + .2, h, c) for i, c in enumerate(stripes))
    out += path(f"M{x} {y + h} L{x + w / 2} {y + h + 6 * s} L{x + w} {y + h}", "#ffffff", .0)
    cx, cy = x + w / 2, y + h + 18 * s
    r = 15 * s
    out += line(cx, y + h, cx, cy - r + 2, metal, 2 * s)
    if pendant == "star":
        out += star(cx, cy, r, metal, .45, stroke="#6a5418", sw=.8) + star(cx, cy, r * .4, "#f6e6a8")
    elif pendant == "cross":
        out += (path(f"M{cx - r * .3} {cy - r} L{cx + r * .3} {cy - r} L{cx + r * .3} {cy - r * .3} L{cx + r} {cy - r * .3} L{cx + r} {cy + r * .3} "
                     f"L{cx + r * .3} {cy + r * .3} L{cx + r * .3} {cy + r} L{cx - r * .3} {cy + r} L{cx - r * .3} {cy + r * .3} L{cx - r} {cy + r * .3} "
                     f"L{cx - r} {cy - r * .3} L{cx - r * .3} {cy - r * .3} Z", metal, stroke="#5a4418", sw=.8) + circle(cx, cy, r * .3, "#2a6a3a"))
    elif pendant == "flycross":
        for a in (0, 90, 180, 270):
            out += g(path(f"M0 0 L{-r * .35} {-r} L{r * .35} {-r} Z", metal, stroke="#6a5418", sw=.6), cx, cy, 1, rotate=a)
        out += circle(cx, cy, r * .32, metal, stroke="#6a5418", sw=.6)
    elif pendant == "disc":
        out += circle(cx, cy, r, metal, stroke="#6a5418", sw=.8) + circle(cx, cy, r * .62, "none", stroke="#6a5418", sw=.8)
    elif pendant == "compass":
        for a in range(0, 360, 30):
            out += g(path(f"M0 0 L{-r * .2} {-r} L{r * .2} {-r} Z", metal), cx, cy, 1, rotate=a)
        out += circle(cx, cy, r * .4, "#2a4a8a")
    elif pendant == "legion":
        out += star(cx, cy, r, "#ffffff", .55, stroke="#7a1a2a", sw=1.6) + circle(cx, cy, r * .42, "#1f3a8a") + \
            "".join(star(cx + r * .2 * math.cos(a), cy + r * .2 * math.sin(a), 1.4 * s, "#ffffff") for a in (0, 2, 4))
    elif pendant == "navycross":
        out += (path(f"M{cx} {cy - r} L{cx + r * .28} {cy - r * .28} L{cx + r} {cy} L{cx + r * .28} {cy + r * .28} L{cx} {cy + r} "
                     f"L{cx - r * .28} {cy + r * .28} L{cx - r} {cy} L{cx - r * .28} {cy - r * .28} Z", "#b08a4a", stroke="#5a4418", sw=.8))
    elif pendant == "heart":
        out += (path(f"M{cx} {cy + r} L{cx - r * .9} {cy - r * .1} C{cx - r * 1.1} {cy - r * .8} {cx - r * .2} {cy - r * 1.1} {cx} {cy - r * .5} "
                     f"C{cx + r * .2} {cy - r * 1.1} {cx + r * 1.1} {cy - r * .8} {cx + r * .9} {cy - r * .1} Z", "#5a2a8a", stroke=metal, sw=2 * s) +
                ellipse(cx, cy - r * .1, r * .3, r * .42, metal))
    return out


def canter(cx, cy, s, c, dk):
    """A horse cantering to the left, neck arched, mane and tail flying; about 84 square."""
    legs = path("M-24 8L-30 22L-22 32L-26 40H-19L-14 31L-19 23L-12 12ZM-14 12L-16 26L-26 34L-30 31L-22 24L-22 10ZM18 8L26 20L20 32L24 42H16L12 32L16 22L8 12ZM24 4L34 16L36 28L42 36L36 39L29 29L26 19L16 10Z", c)
    body = path("M-26 12C-30 2 -28 -8 -24 -14C-26 -20 -26 -26 -24 -30L-34 -20C-38 -17 -42 -19 -41 -23L-34 -38C-32 -43 -28 -45 -24 -45L-23 -50L-19 -45C-10 -42 -6 -32 -4 -20C4 -14 16 -16 24 -14C33 -11 34 0 30 8C24 16 14 13 6 12C-6 14 -18 18 -26 12Z", c)
    mane = path("M-20 -46C-8 -46 2 -36 6 -20C2 -24 -2 -25 -4 -20C-6 -32 -12 -41 -22 -44Z", dk) + path("M27 -13C36 -20 46 -16 44 -2C43 8 46 12 50 14C40 16 34 8 35 -2C35 -8 32 -9 28 -8Z", dk)
    return g(legs + body + mane + circle(-30, -36, 1.2, "#f0e6d8"), cx, cy, s)
