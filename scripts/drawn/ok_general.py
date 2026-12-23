"""Oklahoma general issue, tribal compact, civic and first responder plates."""

import math

import badges
import insignia as ins
import motifs as mo_
import ok_art as art
from kit import OLDSERIF, SANS, SERIF, circle, ellipse, g, path, poly, rect, star, text
from lettering import lab
from ok import HUMAN, INK, frame, head, holes, num, ok, panel, split, stack, stickers, tag, word

WHITE = "#ffffff"
NARROW = "'Arial Narrow','Helvetica Neue',Arial,sans-serif"
BRUSHY = "'Brush Script MT','Segoe Script','Snell Roundhand',cursive"
FUT = "Futura,'Century Gothic','Avenir Next',Arial,sans-serif"


def bison(body="#7a4526", mane="#3f2414", dk="#1f1410", lt="#a4683c", horn="#d9cfba", eye="#f0e6d2"):
    """An American bison standing side on, facing right, head low; 100 wide, 78 tall from the top left."""
    out = path("M26 50L24 62L26 76H33L33 62L38 52ZM60 52L58 64L58 76H64.6L66 64L70 54Z", dk)
    out += path("M7 29C2 32 1 40 2 48L0 54L4 56L5.6 48C5 42 6 37 9 34Z", dk)
    out += path("M6 34C7 26 14 21 24 21C36 21 44 15 52 8C60 1 72 0 79 7C84 12 86 18 85 26L76 56C66 60 48 59 38 54L31 57L29 64L31 77H22L20 64C14 58 6 46 6 34Z", body)
    out += path("M10 30C16 24 26 25 34 24M14 40C18 48 26 50 36 48", "none", stroke=lt, sw=1.6, cap="round", opacity=.7)
    out += path("M47 14C55 5 66 0 75 4C82 7 86 14 88 22C94 29 97 38 96.6 46C97 50 98.6 54 96.6 58C94 62 89 62 86 60C85 66 83 71 80 76C77 72 75.6 67 75 61C74 66 73.4 72 73 78H64.6L63.6 63C54 59 46 47 45 33C44 25 44 18 47 14Z", mane)
    out += path("M52 20C54 30 60 42 66 50M58 12C60 24 65 36 71 44M66 8C67 18 70 26 74 32M55 44L61 58M65 54L69 66M77 58L80 70", "none", stroke=dk, sw=1.5, cap="round")
    out += path("M80 33C75 31 73 24 77 18C77.4 23.6 81 27 86 27.6Z", horn, stroke=dk, sw=.7)
    return out + circle(87.4, 39, 1.4, eye) + circle(87.8, 39.2, .8, dk) + path("M92.4 53.4C94 52 95.6 52.8 96 54.4M86 60C89 60 92 59 94.6 57.6", "none", stroke=dk, sw=1.1, cap="round")


def monarch_open(o="#e8641c", o2="#f08a34", dk="#17120f"):
    """A monarch butterfly from above, wings spread; 60 wide, 56 tall round its body."""
    half = path("M1 -4C6 -14 16 -25 27 -27C31 -27 31 -22 29.6 -16C28 -8 25 0 18 4L2 5Z", dk) + path("M1 3C10 2 20 3 25 9C28 14 25 22 19 26C15 29 12 27 9 22C6 17 2 12 1 6Z", dk)
    half += path("M4 -5C9 -13 15 -19 22 -22L16 -9ZM5 -2L16 -6L22 -20C25 -17 25 -12 23.6 -8L8 1ZM9 2.4L23 -5C22 -1 19 2 16 3.4Z", o)
    half += path("M4 5.6L13 6L11 14C8 12 5 9 4 5.6ZM15 6C19 6.4 22 8.4 23 11L14 14ZM13 16L22.6 13.4C22.6 17 21 20 19 22ZM9.6 15L16.6 22.6C15 24.6 13 23.6 12 21.6Z", o2)
    half += "".join(circle(x, y, .8, WHITE) for x, y in ((27.6, -24.4), (28.8, -20), (27.8, -14), (26, -8), (24.6, -24.6), (25.2, 13), (24, 19), (20.4, 24), (15.6, 26)))
    return half + g(half, 0, 0, -1, 1) + ellipse(0, 1, 2.2, 11, dk) + circle(0, -11, 2.4, dk) + path("M-1 -13C-3 -18 -6 -20 -9 -21M1 -13C3 -18 6 -20 9 -21", "none", stroke=dk, sw=.9, cap="round")


def rattler(c="#c9b22a", dk="#1d1a10", y="#fff200", grass="#2fae4a"):
    """A coiled rattlesnake with its head raised, facing left; 70 wide, 62 tall."""
    out = path("M0 56C8 50 14 55 20 51C30 54 44 50 52 54C60 51 66 54 72 56C62 60 40 62 30 61C18 62 6 61 0 56Z", grass)
    for cx, cy, rx, ry in ((36, 52, 17, 6.6), (36, 42, 14, 6), (36, 33, 11, 5.2)):
        out += path(f"M{cx - rx} {cy}a{rx} {ry} 0 1 0 {2 * rx} 0a{rx} {ry} 0 1 0 {-2 * rx} 0Z", c, stroke=dk, sw=1.3)
        n = 7 if rx > 15 else 5
        for i in range(n):
            a = math.pi * (.14 + .72 * i / (n - 1))
            out += path(f"M{cx + rx * .92 * math.cos(a):.1f} {cy + ry * .75 * math.sin(a):.1f}l-1.9 -2.6l-1.9 2.4l1.9 2.2Z", dk)
        out += path(f"M{cx - rx * .7:.1f} {cy - ry * .2:.1f}C{cx - 4} {cy + ry * .5:.1f} {cx + 4} {cy + ry * .5:.1f} {cx + rx * .7:.1f} {cy - ry * .2:.1f}", "none", stroke=y, sw=.8)
    out += path("M52 52C58 54 62 54 66 49L69 44L71 45L69.6 51C66 58 58 59 50 57Z", c, stroke=dk, sw=1.1, join="round") + path("M66 49L69 51M67.4 46.6L70.4 48", "none", stroke=dk, sw=1)
    out += path("M42 32C46 26 44 19 38 15C34 12 29 10 25 12C22 12 19 14 19 16C22 17 25 18 27 18C32 18 36 21 36 25C36 28 33 30 31 32Z", c, stroke=dk, sw=1.3, join="round")
    out += path("M30 13.6L33 16M35 15.4L36 19M39 18L38 22M42 22L38.6 25M42.6 27L38 28.6", "none", stroke=dk, sw=1.5) + circle(25.4, 14, 1, dk)
    return out + path("M19 15.6C16 15 14 13 11 12M14.6 13.6L11 15", "none", stroke=dk, sw=.9, cap="round")


@ok("In God We Trust")
def igwt(k):
    b = k.lin([(0, "#1f6aa8"), (.6, "#2a78b4"), (1, "#3a86c0")])
    flag = path("M0 100C40 96 80 98 110 112C126 116 134 120 136 124C130 134 122 142 118 150H0Z", k.lin([(0, "#2a72ae"), (1, "#123e72")]))
    flag += path("M72 100C96 98 118 108 136 122C130 130 120 134 112 130C106 118 90 106 72 100Z", "#0f2f58", .75)
    flag += path("M112 106C150 112 210 118 300 106V120C220 124 170 122 134 120Z", "#c8303a") + path("M134 120C180 126 240 124 300 118V132C230 138 160 134 126 126Z", "#e9eef4") + path("M134 121C180 126 240 124 300 118V122C230 130 170 128 130 124Z", "#aebfd2", .7)
    flag += path("M126 126C170 136 230 140 300 131V150H110C114 142 120 134 126 126Z", "#b82430") + path("M130 128C170 136 220 141 270 138", "none", stroke="#e8606a", sw=2, opacity=.6)
    flag += "".join(star(x, y, r, WHITE, rot=a) for x, y, r, a in ((22, 113, 7, 8), (66, 117, 8, 14), (37, 130, 6.6, 0), (78, 131, 8.4, 10), (13, 132, 5, -8)))
    frame(k, WHITE, b, flag, sticker=INK, hole="#6a9ac4", edge="#8ab4d8")
    k.over(lab(47, 46, "In", 13, WHITE, 13, SERIF), lab(46, 66, "God", 26, WHITE, 52, SERIF), lab(90, 71, "We", 16, WHITE, 24, SERIF), lab(55, 92, "Trust", 24, WHITE, 70, SERIF))
    num(k, 112, 247, 4, 50, 62, WHITE)
    stack(k, 262, "GT", 53, 59, 13, WHITE, 3.4)


@ok("Pioneers of the Prairie")
def prairie(k):
    sky = k.lin([(0, "#e8505c"), (.3, "#ea7078"), (.6, "#d86a78"), (.78, "#a04a62"), (.86, "#5a3a58"), (1, "#3a3452")])
    grass = "".join(path(f"M{x} {121 + (i * 7) % 5}l{(i % 3) - 1} -{4 + (i * 5) % 6}", "none", stroke="#2a2238", sw=.8) for i, x in enumerate(range(8, 292, 5)))
    frame(k, "#1f2f58", sky, "".join(ellipse((i * 61) % 300, 40 + (i * 23) % 60, 40, 3, "#f0a0a0", .16) for i in range(12)), grass, sticker=INK, hole="#c98a92", edge="#d9929a")
    k.add(ellipse(42, 121, 40, 3, "#241c30", .55), g(bison("#2a2024", "#17121a", "#0c090e", "#5a4448"), -22, 40, .98, 1.04))
    num(k, 83, 281, 6, 51, 63, WHITE)
    k.over(lab(150, 138, "Pioneers of the Prairie", 21, WHITE, 148, BRUSHY, "400"))


@ok("OKC Thunder")
def thunder(k):
    b, n, o = "#1f78c0", "#12306a", "#f0642a"
    panel(k, WHITE, rect(0, 0, 300, 47.4, b), "".join(circle((i * 7.7) % 300, 9 + (i * 5.3) % 37, .5, "#4a94d0") for i in range(180)), edge="#b4c4d6")
    holes(k)
    head(k, WHITE)
    for x in (22.6, 252):
        k.over(rect(x, 17, 27, 17, WHITE, .6))
    s = path("M0 30C20 32 34 28 44 22L40 40L10 60L22 42L4 34Z", o) + path("M6 58L30 36L34 42Z", n) + path("M100 14C86 14 78 16 70 20L72 32L92 22L82 21Z", b)
    s += path("M22 8C36 -2 66 -4 86 6C88 26 76 44 52 56C34 44 22 28 22 8Z", WHITE, stroke=n, sw=2.4, join="round") + path("M27 10C40 3 64 2 81 9C81 26 72 39 52 50C37 40 27 26 27 10Z", b)
    s += circle(55, 30, 17.4, o) + path("M38 28C48 22 62 24 72 32M55 12.6C48 24 50 38 56 47M44 17C54 26 64 30 72 26", "none", stroke=n, sw=1.1)
    s += lab(52, 31, "OKC", 21, WHITE, 45, FUT, "800", style="italic", stroke=n, sw=2.4)
    k.add(g(s, 12, 62, .98))
    stack(k, 128, "THD", 51, 68, 13, n, 2.7, .16)
    num(k, 151, 286, 4, 52, 62, n)
    tag(k, "OKLAHOMA CITY THUNDER", n, 138, 14, 103, 211, NARROW, "700")


@ok("Monarch Butterfly")
def monarch(k):
    rays = "".join(path(f"M150 12L{150 + 330 * math.cos(math.radians(a)):.0f} {12 + 330 * math.sin(math.radians(a)):.0f}L{150 + 330 * math.cos(math.radians(a + 5.4)):.0f} {12 + 330 * math.sin(math.radians(a + 5.4)):.0f}Z",
                        "#7fc8c8", stroke="#e8a08a", sw=1) for a in range(6, 180, 12))
    arcs = "".join(circle(cx, 6, r, "none", stroke="#4aaed4", sw=2.6) for cx in (24, 276) for r in (8, 14, 20, 26, 32))
    tops = "".join(circle(cx, 6, 36, "#a8dcea") for cx in (24, 276)) + arcs
    sun = circle(150, 6, 36, "#f7b52a") + circle(150, 6, 30, "#ee5a2a") + "".join(g(rect(-1.6, 14, 3.2, 15, "#f7d02a"), 150, 6, rotate=a) for a in range(-80, 81, 20))
    hill = "".join(ellipse(150, 151, rx, ry, c) for rx, ry, c in ((94, 34, "#2f9a3e"), (88, 30, "#a8d43a"), (82, 26, "#2f9a3e"), (76, 22, "#7ac23a"), (70, 18, "#2f8a3a")))

    def bloom(x, y, r, c):
        return "".join(g(path(f"M0 0C{-r * .5:.1f} {-r * .5:.1f} {-r * .4:.1f} {-r:.1f} 0 {-r * 1.15:.1f}C{r * .4:.1f} {-r:.1f} {r * .5:.1f} {-r * .5:.1f} 0 0Z", c, stroke=WHITE, sw=.5), x, y, rotate=a) for a in range(0, 360, 45)) + circle(x, y, r * .42, "#f7c52a") + circle(x, y, r * .2, "#e8502a")
    fl = "".join(bloom(*b) for b in ((36, 131, 15, "#f08a1c"), (16, 113, 11, "#c8389a"), (60, 139, 11, "#c8389a"), (13, 138, 11, "#e8502a"), (18, 95, 8, "#f08a1c"),
                                     (264, 131, 15, "#f08a1c"), (284, 113, 11, "#c8389a"), (240, 139, 11, "#c8389a"), (287, 138, 11, "#e8502a"), (283, 92, 8, "#f08a1c")))
    frame(k, INK, "#fbf08a", rays, tops, sun, hill, fl, sticker=INK, hole="#c9b45a", edge="#d9cf8a")
    k.add(g(monarch_open(), 44, 78, 1.0, 1.02))
    num(k, 85, 284, 6, 42, 62)
    k.over(lab(149, 137, "Save the Monarchs", 22, WHITE, 138, BRUSHY, "700", stroke=INK, sw=3))


@ok("Don't Tread on Me")
def dtom(k):
    frame(k, INK, "#fff200", hole="#b8a81c", edge="#d9cf3a")
    k.add(g(rattler(), 9, 49, 1.0))
    num(k, 95, 221, 4, 53, 56, body=k.number(4))
    stack(k, 252, "DTOM", 41, 93, 14, INK, 3.4, .2)
    tag(k, "DON’T TREAD ON ME", INK, 133, 13, 75, 224, "Optima,Candara,'Palatino Linotype',serif", "500")


@ok("Tulsa flag")
def tulsa_flag(k):
    n, y, cr, r = "#14294a", "#e8a820", "#f7f0dc", "#c8202e"
    frame(k, cr, n, sticker=cr, sink=n, hole="#4a5a78", edge="#4a5a78")
    s = path("M-24 18V40L-19.4 45L-14.6 40V22ZM-5 28V52L0 56.6L5 52V28ZM14.6 22V40L19.4 45L24 40V18Z", y) + circle(0, 0, 33, y) + circle(0, 0, 24, r)
    s += poly([(round(rr * math.sin(math.radians(a)), 1), round(-rr * math.cos(math.radians(a)), 1)) for i, a in enumerate(range(0, 360, 30)) for rr in ((13.6 if i % 2 == 0 else 6.6),)], cr)
    k.add(g(s, 43, 77))
    num(k, 82, 285, 6, 44, 67, y)
    tag(k, "TULSA FLAG", cr, 142, 15, 118, 182, NARROW, "400")


@ok("National Weather Center")
def weather(k):
    sky = k.lin([(0, "#5a7a98"), (.2, "#8a98a4"), (.4, "#d9a060"), (.58, "#f0962c"), (.7, "#e8641c"), (.78, "#5a2a14"), (1, "#1c1210")])
    cl = "".join(path(f"M{x} {y}C{x + w * .2:.0f} {y - h} {x + w * .5:.0f} {y - h * .4:.0f} {x + w * .7:.0f} {y - h * .8:.0f}C{x + w * .9:.0f} {y - h * .4:.0f} {x + w} {y} {x + w} {y}C{x + w * .7:.0f} {y + h * .6:.0f} {x + w * .3:.0f} {y + h * .3:.0f} {x} {y}Z", c, o)
                 for x, y, w, h, c, o in ((-10, 40, 130, 12, "#3f4f62", .75), (90, 34, 150, 10, "#4a5866", .6), (180, 48, 140, 13, "#43505e", .7), (0, 62, 110, 9, "#8a5a4a", .6), (140, 64, 170, 9, "#9a5a3a", .55),
                                          (30, 82, 140, 7, "#c8602a", .6), (170, 84, 140, 7, "#b8501c", .6), (0, 97, 160, 6, "#8a3a14", .6), (120, 100, 190, 5, "#a8441a", .5)))
    land = path("M0 112C30 106 60 110 90 113C140 110 200 114 240 108C264 104 284 108 300 106V150H0Z", "#17110f") + path("M0 124C70 118 160 126 300 118V126C200 130 90 126 0 130Z", "#6a3018", .6)
    frame(k, "#e0302c", sky, cl, land, sticker=INK, hole="#8a5a3a", edge="#9a8a7a", stroke="#f0d8c8", sw=.8)
    split(k, (17, 114), (181, 281), 43, 62, "#22a8ec")
    k.over(lab(149, 90, "NWC", 28, "#8a1f2a", 32, SANS, "800"), path("M134 62C130 70 136 74 133 82C131 88 135 92 133 98M131 66C127 74 132 80 129 88", "none", stroke="#8a1f2a", sw=1.2, cap="round"))
    tag(k, "National Weather Center", WHITE, 121, 15, 44, 230, HUMAN, "500")
    tag(k, "EDUCATION • RESEARCH • OPERATIONS", "#e8dcd0", 131.4, 5.4, 85, 191, SANS, "600")


# ------------------------------------------------------------- tribal compact plates

@ok("Chickasaw Nation")
def chickasaw(k):
    b = k.lin([(0, "#0f5a86"), (.45, "#2088b4"), (.75, "#3aa0c6"), (1, "#14507e")])
    cl = "".join(ellipse((i * 83) % 310, (i * 47) % 150, 34 + (i * 11) % 24, 13 + (i * 7) % 9, ("#6cc4de", "#0f4a74")[i % 2], .2) for i in range(26))
    panel(k, b, cl, edge="#7ab4cc")
    holes(k, "#4a94b8")
    stickers(k)
    tag(k, "THE CHICKASAW NATION", WHITE, 26, 11.6, 69, 231, SERIF, "700")
    num(k, 31, 270, 7, 44, 62, WHITE)
    k.over(word(95, 122, 109, WHITE))


@ok("Choctaw Nation")
def choctaw(k):
    bg = k.lin([(0, "#f7dc1c"), (.3, "#ecc42c"), (.55, "#cfa45a"), (.75, "#a97a90"), (1, "#7a3a9a")])
    panel(k, bg, edge="#d9c48a")
    holes(k, "#b89a5a")
    stickers(k)
    tag(k, "CHAHTA SIA HOKE!", INK, 28.6, 15, 88, 211, NARROW, "900")
    for x in (77, 221):
        k.over(path(f"M{x - 5} 14C{x - 1} 20 {x + 2} 26 {x + 5} 32M{x + 5} 14C{x + 1} 20 {x - 2} 26 {x - 5} 32", "none", stroke=INK, sw=1.5, cap="round"), ellipse(x - 5, 14, 1.4, 2.6, INK), ellipse(x + 5, 14, 1.4, 2.6, INK))
    s = circle(0, 0, 27, "#1f8ab0", stroke=INK, sw=1.2) + circle(0, 0, 18.6, "#f2c21c", stroke=INK, sw=1) + ins.arc_text("THE GREAT SEAL", 20.2, 0, 5.6, INK, span=130) + ins.arc_text("OF THE CHOCTAW NATION", 20.2, 180, 5, INK, span=196, inside=True)
    s += path("M-11 10C-9 -4 0 -12 11 -13", "none", stroke="#8a3a14", sw=1.8, cap="round") + path("M-11 10L11 -13", "none", stroke=INK, sw=.7) + "".join(path(f"M-8 {6 - i * 5}L10 {0 - i * 3}M10 {0 - i * 3}l-3.4 -.4M10 {0 - i * 3}l-2.4 2.4", "none", stroke="#a8241c", sw=1.3, cap="round") for i in range(3)) + path("M1 12L12 6", "none", stroke="#a8241c", sw=2.4, cap="round")
    k.add(g(s, 49, 68))
    num(k, 87, 280, 6, 38, 61)
    tag(k, "In God We Trust", WHITE, 111, 11, 109, 191, SANS, "500", "italic")
    k.over(lab(105, 127, "Choctaw Nation of", 14.6, WHITE, 151, SANS, "700"), word(186.6, 115, 82, WHITE))
    for x in (19.6, 280.6):
        k.over(path(f"M{x - 6.6} 122L{x} 117L{x + 6.6} 122L{x} 127Z", WHITE))


# ------------------------------------------------------------- civic service and first responders

@ok("Civil Air Patrol")
def cap(k):
    b = "#1f3f6e"
    frame(k, b)
    split(k, (20, 114), (185, 277), 50, 58)
    s = circle(0, 0, 28, "#c9c08a") + circle(0, 0, 26.6, "#f2f3f4", stroke=b, sw=1) + circle(0, 0, 19, WHITE, stroke="#b9b07a", sw=.8) + ins.arc_text("UNITED STATES AIR FORCE AUXILIARY", 21.2, 0, 4, b, span=238) + ins.arc_text("CIVIL AIR PATROL", 21.2, 180, 4, b, span=84, inside=True)
    s += path("M-14 -14C-9 -12 -4 -10 -2 -6L0 -10L2 -6C4 -10 9 -12 14 -14C13 -8 8 -3 3 -2H-3C-8 -3 -13 -8 -14 -14Z", "#b89a3a", stroke="#5a4a1c", sw=.7, join="round") + path("M-8 -1H8V6C8 12 4 15 0 17C-4 15 -8 12 -8 6Z", b) + poly([(-5.6, 11), (5.6, 11), (0, 1.4)], WHITE) + poly([(-2.4, 9.4), (2.4, 9.4), (0, 5.4)], "#c8303a")
    k.add(g(s, 149.5, 79))
    tag(k, "CIVIL AIR PATROL", b, 132, 14, 78, 217, HUMAN, "600")


@ok("Civil Emergency Management")
def emergency_mgmt(k):
    b, r = "#1f3f8a", "#c4202c"
    frame(k, b)
    s = path("M0 -30L34 28H-34Z", WHITE, stroke=b, sw=1.2, join="round") + path("M0 -27.4L31.6 26.6H-31.6Z", "none", stroke=r, sw=.9, join="round") + poly([(0, -13), (16, 16), (-16, 16)], b)
    s += path("M-9 5C-8 -3 6 -4 9 3L4 5C2 1 -4 2 -4 6C-4 10 3 11 6 8L10 11C4 17 -10 14 -9 5Z", r) + art.okla(-5, 3, 14, WHITE) + "".join(circle(x, y, 3, WHITE, stroke=r, sw=1) + star(x, y, 2, b) for x, y in ((0, -22), (-26.6, 23), (26.6, 23)))
    s += lab(0, 24.6, "OKLAHOMA", 6, r, 36)
    s += f'<g transform="translate(-15.8 0) rotate(-60)">{lab(0, -1.4, "EMERGENCY", 5.8, r, 34)}</g><g transform="translate(15.8 0) rotate(60)">{lab(0, -1.4, "MANAGEMENT", 5.8, r, 36)}</g>'
    k.add(g(s, 49, 81))
    num(k, 120, 283, 5, 53, 61, r)
    tag(k, "EMERGENCY MANAGEMENT", b, 137.4, 11.4, 71, 228, SANS, "700")


@ok("Deputy Sheriff")
def sheriff(k):
    frame(k)
    split(k, (24, 118), (184, 278), 50, 57)
    y = "#f2cf2c"
    s = circle(0, 0, 25.6, "none", stroke="#8a6a14", sw=2.6) + circle(0, 0, 25.6, "none", stroke=y, sw=1.5)
    s += "".join(circle(24.6 * math.cos(math.radians(a)), 24.6 * math.sin(math.radians(a)), 1.8, y, stroke="#6a5010", sw=.6) for a in range(-90, 270, 60))
    s += path("M0 -23L20 11.5H-20ZM0 23L20 -11.5H-20Z", y, stroke="#6a5010", sw=1, join="round") + poly([(0, -19.4), (16.6, 9.6), (-16.6, 9.6)], y) + circle(0, 0, 10.4, "#e8e2d2", stroke="#6a5010", sw=1) + circle(0, 0, 7.4, "#c4303a") + star(0, .4, 7, "#5a5e66") + circle(0, .4, 2.4, y)
    k.add(g(s, 152, 82))
    tag(k, "SHERIFF", INK, 133.4, 18, 99, 203, SANS, "700", None)


@ok("Emergency Medical Tech")
def emt(k):
    b = "#22a4ec"
    frame(k, b)
    split(k, (21, 106), (196, 281), 53, 60, b)
    k.add(g(mo_.star_of_life(b, WHITE), 124, 53, .72))
    tag(k, "EMERGENCY MEDICAL TECHNICIAN", b, 134, 12.6, 77, 222, NARROW, "800")


@ok("Firefighter")
def firefighter(k):
    r, b = "#c4202c", "#22a4ec"
    frame(k, r)
    d = "M-5 -11L-18 -27C-12 -29 -6 -29 0 -31C6 -29 12 -29 18 -27L5 -11L11 -5L27 -18C29 -12 29 -6 31 0C29 6 29 12 27 18L11 5L5 11L18 27C12 29 6 29 0 31C-6 29 -12 29 -18 27L-5 11L-11 5L-27 18C-29 12 -29 6 -31 0C-29 -6 -29 -12 -27 -18L-11 -5Z"
    s = path(d, b, stroke=b, sw=4.6, join="round") + path(d, WHITE, stroke=WHITE, sw=2.2, join="round") + path(d, r)
    s += circle(0, 0, 15.4, WHITE) + circle(0, 0, 13.6, r) + path("M-10 -8L10 9M10 -8L-10 9M0 -13V-6", "none", stroke=WHITE, sw=1.5) + path("M-8.4 5C-8.4 -3 -4.6 -6.6 0 -6.6C4.6 -6.6 8.4 -3 8.4 5L11.6 7H-11.6Z", WHITE, stroke=r, sw=.8) + rect(-2.6, -1, 5.2, 4.6, r)
    s += ins.arc_text("I.O.F.F.", 21.6, 0, 6.4, WHITE, span=40) + text(0, 24.6, "1901", 5.4, WHITE, "700")
    k.add(g(s, 47.4, 81))
    num(k, 89, 280, 6, 46, 67, b)
    tag(k, "FIREFIGHTER", r, 141, 24, 81, 229, "'Times New Roman',Garamond,serif", "400")


@ok("Fraternal Order of Police")
def fop(k):
    b = "#262a78"
    frame(k, b)
    split(k, (20, 117), (189, 280), 50, 61, b)
    k.add(g(badges.fop_star("#e8c02c", b, "#f7f6f2"), 152, 82.4, .62))
    tag(k, "POLICE OFFICER", b, 136, 13, 86, 212, OLDSERIF, "500")


@ok("Highway Patrol Retired")
def ohp(k):
    panel(k, "#f6e6c6", edge="#d9c49a", box=(14, 13, 286, 137))
    holes(k, "#b8a47a", 20, 128, 66, 233)
    head(k, INK, 78, 221, 17)
    stickers(k, y=17, x0=24, x1=247)
    g_, r = "#a5946e", "#a82a34"
    d = "M-15 -34H15V-27C15 -20 24 -16 36 -17C33 6 20 26 0 34C-20 26 -33 6 -36 -17C-24 -16 -15 -20 -15 -27Z"
    s = path(d, "#f6e6c6", stroke=r, sw=1.6, join="round") + path(d, g_, stroke=r, sw=1.2, join="round").replace("<path", '<path transform="scale(.9)"')
    s += lab(0, -8, "OKLAHOMA", 11, r, 50, SANS, "700", stroke="#d9c79c", sw=.6) + lab(0, -.6, "HIGHWAY", 6.4, r, 27, SANS, "700") + lab(0, 9, "PATROL", 10, r, 35, SANS, "700", stroke="#d9c79c", sw=.6)
    s += g(path("M-7 12V4L-4 0H4L7 4V12H4V14H2V12H-2V14H-4V12ZM-4 4H4V7H-4Z", r), 0, 12.6, .86)
    k.add(g(s, 88.6, 82.4))
    num(k, 135, 261, 4, 49, 57)
    tag(k, "RETIRED", INK, 131, 17, 112, 198, OLDSERIF, "400")


@ok("Police Chaplain")
def chaplain(k):
    b, y = "#262a78", "#e8bf2c"
    frame(k, b)
    s = "".join(circle(33 * math.sin(math.radians(a)), -33 * math.cos(math.radians(a)), 3, y, stroke="#6a5010", sw=.8) for a in range(0, 360, 72))
    s += star(0, 0, 32, y, .52, stroke="#6a5010", sw=1.2) + circle(0, 2, 20.6, y, stroke="#6a5010", sw=1) + circle(0, 1, 15.4, b, stroke="#6a5010", sw=.8)
    s += path("M-2 -13H2V-6H8V-2.4H2V9H-2V-2.4H-8V-6H-2Z", WHITE) + path("M0 1.6L6.4 12H-6.4ZM0 15L6.4 5H-6.4Z", "none", stroke="#5ab4e0", sw=1.4) + ins.arc_text("CHAPLAIN", 16.4, 180, 6.6, b, span=116, inside=True, cy=2.6)
    k.add(g(s, 45, 81))
    num(k, 103, 267, 5, 49, 61, b)
    tag(k, "POLICE CHAPLAIN", b, 138, 18.6, 73, 228, NARROW, "900")


@ok("Police Officer")
def police(k):
    b, y = "#1f3f94", "#e0bd72"
    frame(k, b)
    d = "M0 -38C4 -35 8 -36 11 -33C16 -33 20 -30 21 -26C26 -23 28 -18 27 -12C30 -6 30 4 27 9C27 16 24 21 19 24C16 30 11 33 6 33L0 38L-6 33C-11 33 -16 30 -19 24C-24 21 -27 16 -27 9C-30 4 -30 -6 -27 -12C-28 -18 -26 -23 -21 -26C-20 -30 -16 -33 -11 -33C-8 -36 -4 -35 0 -38Z"
    s = path(d, y, stroke=b, sw=1.6, join="round") + "".join(g(path("M0 0C-3 -2.4 -3 -6 0 -8C3 -6 3 -2.4 0 0Z", "#f2e4c0", stroke=b, sw=.8), round(23 * math.sin(math.radians(a)), 1), round(1 - 28.6 * math.cos(math.radians(a)), 1), rotate=a) for a in range(66, 300, 18) if abs(a - 180) > 14)
    s += path("M-22 -14C-20 -26 -10 -31 0 -31C10 -31 20 -26 22 -14C14 -19 7 -21 0 -21C-7 -21 -14 -19 -22 -14Z", "#f2e4c0", stroke=b, sw=.9, join="round") + ins.arc_text("OKLAHOMA", 23.6, 0, 7, b, span=74, cy=.6)
    s += rect(-15, -18.4, 30, 7.6, "#f2e4c0", 1.6, stroke=b, sw=.8) + lab(0, -12.2, "POLICE", 7, b, 25, SERIF) + circle(0, 4, 13.4, "#f2e4c0", stroke=b, sw=1) + circle(0, 4, 11.4, "#c4202c") + circle(0, 4, 7.6, b) + star(0, 4.4, 7, WHITE)
    s += rect(-15, 18, 30, 7.4, "#f2e4c0", 1.6, stroke=b, sw=.8) + lab(0, 24.2, "OFFICER", 6.6, b, 26, SERIF)
    k.add(g(s, 48.4, 83))
    num(k, 86, 285, 6, 53, 61, b)
    tag(k, "POLICE OFFICER", b, 138, 14.6, 80, 219, OLDSERIF, "700")
