"""Louisiana's university and college plates (R.S. 47:463, OMV policy 33.00),
drawn against the OMV Special Plates Viewer. Each school's plate is the white
uniform plate in its colours: a script or serif LOUISIANA, often on a coloured
band, the serial in the school's colour, its emblem at the left and its name
along the bottom. School marks are redrawn as generic shapes and lettering in
the right colours, never traced: a bear's head, a tiger's face, a fleur-de-lis,
a block letter."""

import math

from kit import BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star, text, W
from la import FACE, LA, NAVY, RED, caps, code, la, la_outline, pelican, rim, script, serial, sticker, words


def band(k, y0, y1, fill, trim=None, tw=1.6):
    """A full-width band from y0 to y1 inside the plate's rounded corners."""
    if y0 <= 6:
        k.add(path(f"M5 {y1} L5 13 C5 8 8 5 13 5 L287 5 C292 5 295 8 295 13 L295 {y1} Z", fill))
    elif y1 >= 144:
        k.add(path(f"M5 {y0} L295 {y0} L295 137 C295 142 292 145 287 145 L13 145 C8 145 5 142 5 137 Z", fill))
    else:
        k.add(rect(5, y0, 290, y1 - y0, fill))
    if trim:
        k.add(rect(5, y1 if y0 <= 6 else y0 - tw, 290, tw, trim))


def college(design, face=FACE, head=("script", RED), top=None, bottom=None, digits=NAVY, n=5, x0=96, x1=287, y=106,
            h=66, inner=None, edge=None, sticker_at=True, cd=None, cd_fill=None, cd_x=None):
    """The shared college plate. head is ("script" | "caps", colour[, y]);
    top/bottom are (y_edge, colour[, trim]). The decorated function draws the
    emblem and words."""
    def deco(fn):
        @la(design)
        def plate(k):
            k.face = face
            if top:
                band(k, 5, top[0], top[1], top[2] if len(top) > 2 else None)
            if bottom:
                band(k, bottom[0], 145, bottom[1], bottom[2] if len(bottom) > 2 else None)
            if edge:
                rim(k, edge)
            kind, colour = head[0], head[1]
            hy = head[2] if len(head) > 2 else None
            if kind == "script":
                script(k, colour, y=hy or 37)
            elif kind == "caps":
                caps(k, colour, y=hy or 30)
            if sticker_at:
                sticker(k)
            if cd:
                code(k, cd, cd_x or x0 - 26, 42, 104, fill=cd_fill or digits)
            if n:
                serial(k, n, x0, x1, y, h, digits, inner)
            fn(k)
        return plate
    return deco


def lettered(x, y, body, size, fill, family=OLDSERIF, weight="400", ls=0, fit=None, **kw):
    return text(x, y, body, size, fill, weight, family, ls=ls, fit=fit, **kw)


# ------------------------------------------------------------ generic emblems

def bear_roar(c="#1a1a1a", hi="#8a8a8a"):
    """A roaring bear's head, 56 wide, centred on (0, 0)."""
    return (path("M-24 -10 C-26 -22 -16 -28 -8 -22 C-2 -26 6 -26 10 -22 C18 -28 28 -20 24 -8 C28 4 22 18 10 22 "
                 "C2 26 -10 24 -18 18 C-26 12 -28 0 -24 -10 Z", c) +
            path("M-14 -4 C-8 -8 0 -8 6 -4", "none", stroke=hi, sw=1.6) +
            path("M-8 4 C-4 0 6 0 10 4 L8 14 C4 18 -4 18 -8 14 Z", "#e8e8e8") +
            path("M-6 6 L-4 10 L-2 6 L0 10 L2 6 L4 10 L6 6", "none", stroke=c, sw=1) +
            circle(-10, -8, 2.2, "#e8e8e8") + circle(10, -8, 2.2, "#e8e8e8") + circle(-10, -8, 1, c) +
            circle(10, -8, 1, c) + path("M18 -20 L28 -28 L26 -14 Z", c))


def tiger_face(orange="#f2b230", ink="#3a1a4a"):
    """A tiger's face from the front, 46 wide."""
    out = path("M0 -22 C12 -22 22 -14 23 -2 C24 10 16 22 0 24 C-16 22 -24 10 -23 -2 C-22 -14 -12 -22 0 -22 Z", orange,
               stroke=ink, sw=1.4)
    for sgn in (-1, 1):
        out += path(f"M{sgn * 14} -20 L{sgn * 22} -28 L{sgn * 22} -14 Z", orange, stroke=ink, sw=1)
        out += path(f"M{sgn * 6} -6 L{sgn * 14} -8 L{sgn * 12} -2 Z", "#ffffff", stroke=ink, sw=.8)
        for j in range(3):
            out += path(f"M{sgn * 23} {-8 + j * 7} L{sgn * (14 - j)} {-4 + j * 6}", "none", stroke=ink, sw=1.6)
    out += path("M-4 4 L4 4 L0 9 Z", ink) + path("M0 9 L0 13 M-7 15 C-4 18 4 18 7 15", "none", stroke=ink, sw=1.2)
    out += path("M-3 -20 L0 -12 L3 -20 M-8 -18 L-4 -10 M8 -18 L4 -10", "none", stroke=ink, sw=1.4)
    return out


def lion_head(gold="#e8b430", mane="#c8901a", ink="#1a3a1a"):
    out = ""
    for i in range(14):
        a = 2 * math.pi * i / 14
        out += g(path("M0 -26 C6 -18 6 -10 0 -6 C-6 -10 -6 -18 0 -26 Z", mane), 0, 0, rotate=round(math.degrees(a), 1))
    out += circle(0, 2, 15, gold, stroke=ink, sw=1)
    out += path("M-6 -2 L-2 -1 M6 -2 L2 -1", "none", stroke=ink, sw=1.6) + path("M-4 8 L4 8 L0 12 Z", ink)
    out += path("M0 12 L0 15 M-6 16 C-3 19 3 19 6 16", "none", stroke=ink, sw=1.1)
    return out


def jaguar_head(c="#e8b840", spots="#1a1a1a", ink="#1a2a5a"):
    out = path("M-22 -4 C-20 -16 -6 -22 6 -20 C16 -18 24 -10 24 0 C24 6 20 10 14 12 L4 12 C0 18 -8 20 -14 16 "
               "C-20 12 -24 4 -22 -4 Z", c, stroke=ink, sw=1.2)
    out += path("M-6 -20 L-2 -28 L4 -20 Z", c, stroke=ink, sw=1)
    for x, y in ((-12, -8), (-4, -12), (6, -12), (12, -4), (-14, 2), (-6, 4), (4, -2)):
        out += circle(x, y, 2, spots)
    out += path("M8 2 L22 0 L18 6 Z", "#ffffff", stroke=ink, sw=.8) + circle(2, -6, 2, "#ffffff", stroke=ink, sw=.8)
    return out


def fleur(c="#c8202a", s=1):
    """A fleur-de-lis, 30 tall at s=1, centred on (0, 0)."""
    d = ("M0 -15 C5 -9 6 -3 2 3 L2 5 L6 5 L6 7 L2 7 C2 10 4 12 6 14 L-6 14 C-4 12 -2 10 -2 7 L-6 7 L-6 5 L-2 5 "
         "L-2 3 C-6 -3 -5 -9 0 -15 Z M3 4 C6 -2 12 -4 14 0 C16 4 12 8 8 6 C11 5 12 2 10 1 C8 0 5 2 3 4 Z "
         "M-3 4 C-6 -2 -12 -4 -14 0 C-16 4 -12 8 -8 6 C-11 5 -12 2 -10 1 C-8 0 -5 2 -3 4 Z")
    return g(path(d, c), 0, 0, s)


def round_seal(cx, cy, r, ring="#8a8a8a", field="#ffffff", ink="#3a3a3a", core=None, dots=28):
    out = circle(cx, cy, r, field, stroke=ink, sw=1.2) + circle(cx, cy, r * .66, "none", stroke=ink, sw=.8)
    for i in range(dots):
        a = 2 * math.pi * i / dots
        out += rect(round(cx + r * .83 * math.cos(a) - .8, 2), round(cy + r * .83 * math.sin(a) - 1.4, 2), 1.6, 2.8, ink)
    return out + (core or "")


def scales(c="#c8a040"):
    """Balanced scales, 30 wide."""
    return (line(0, -14, 0, 12, c, 2) + line(-14, -10, 14, -10, c, 1.8) + rect(-7, 12, 14, 3, c, 1) +
            path("M-14 -10 L-19 2 M-14 -10 L-9 2 M14 -10 L9 2 M14 -10 L19 2", "none", stroke=c, sw=.8) +
            path("M-20 2 C-18 7 -10 7 -8 2 Z M8 2 C10 7 18 7 20 2 Z", c) + circle(0, -15, 2, c))


def wreath(c="#c8a040", r=24):
    out = ""
    for side in (-1, 1):
        for i in range(8):
            a = math.radians(110 + i * 18) if side < 0 else math.radians(70 - i * 18)
            x, y = r * math.cos(a), r * math.sin(a)
            out += g(ellipse(0, 0, 2.2, 5.4, c), round(x, 1), round(y, 1), rotate=round(math.degrees(a) + 90, 1))
    return out


def horse_rider(c="#1d2a6e", gold="#e8c030"):
    """A bucking horse with a rider waving a hat, 56 wide."""
    return (path("M-22 6 C-18 -2 -10 -6 -2 -6 L8 -10 C12 -16 18 -18 22 -14 L18 -10 L22 -6 L14 -4 C14 2 10 8 6 10 "
                 "L10 22 L6 22 L0 12 L-8 12 L-14 22 L-18 22 L-14 8 Z", c) +
            path("M-4 -6 L-2 -18 L2 -20 L4 -12 Z", gold) + circle(0, -23, 3, gold) +
            path("M2 -22 L12 -30 L14 -26 Z", c) + path("M-22 6 C-28 0 -28 -6 -24 -10", "none", stroke=c, sw=2))


def knight(c="#c8a040", ink="#6a4a10"):
    return (path("M-20 10 C-16 0 -8 -4 2 -4 L10 -8 L16 -4 L12 0 C14 6 10 12 4 14 L6 24 L2 24 L-2 16 L-10 16 L-14 24 "
                 "L-18 24 L-14 12 Z", c, stroke=ink, sw=.8) +
            path("M-4 -4 L-4 -16 L2 -20 L6 -14 L4 -4 Z", c, stroke=ink, sw=.8) + line(4, -18, 20, -30, ink, 1.4) +
            path("M-8 -12 L-10 -2 L-2 -2 Z", "#e8e8e8", stroke=ink, sw=.6))


def eagle_head(gold="#e8b830", ink="#1a1a1a"):
    """A swept eagle's head facing right, 56 wide."""
    return (path("M-28 4 C-18 -8 0 -14 16 -10 C22 -8 28 -4 30 2 L18 4 C10 8 -4 10 -28 4 Z", ink) +
            path("M-24 2 C-14 -6 0 -10 14 -8 C20 -6 24 -3 26 0 L16 2 C8 5 -6 6 -24 2 Z", gold) +
            path("M16 -2 L30 2 L20 6 Z", gold, stroke=ink, sw=.8) + circle(10, -4, 1.6, ink))


def pirate(c="#1d3a8a", hi="#ffffff"):
    """A bearded privateer's head in a tricorn hat, 44 wide."""
    return (path("M-22 -10 C-14 -20 14 -20 22 -10 C14 -12 -14 -12 -22 -10 Z", c) +
            path("M-14 -12 C-14 -22 14 -22 14 -12 Z", c) +
            path("M-12 -10 C-12 6 -6 12 0 12 C6 12 12 6 12 -10 Z", "#e8ecf4", stroke=c, sw=1) +
            path("M-12 -2 C-14 10 -8 22 0 24 C8 22 14 10 12 -2 C8 6 4 8 0 8 C-4 8 -8 6 -12 -2 Z", c) +
            circle(-5, -4, 1.6, c) + circle(5, -4, 1.6, c) + path("M-4 2 L4 2", "none", stroke=hi, sw=1))


def dolphin_sun(sun="#f2c020", body="#8a96a4", reed="#3a6a2a"):
    """A dolphin leaping across a yellow sun over marsh grass, 60 wide."""
    dolphin = ("M-30 10 C-26 -6 -10 -18 8 -18 C18 -18 26 -14 30 -8 L36 -10 L32 -4 C30 0 26 2 20 0 C14 -2 6 -4 -2 -2 "
               "C-10 0 -18 6 -22 14 L-18 22 L-26 18 L-32 22 Z")
    fish = (path(dolphin, body, stroke="#3a4a58", sw=1) +
            path("M2 -17 L6 -28 L12 -17 Z", body, stroke="#3a4a58", sw=.8) + circle(22, -10, 1.4, "#1a1a1a") +
            path("M-4 -2 C2 2 8 2 12 0", "none", stroke="#e8ecf0", sw=1.6))
    return (circle(-4, 2, 25, sun) + g(fish, 2, -2, .72, rotate=-38) +
            "".join(path(f"M{x} 30 C{x + 1} 20 {x + 4} 14 {x + 8} {8 + (x % 3)}", "none", stroke=reed, sw=1.8)
                    for x in (-26, -20, -14, -8, -2, 4)))


def block_letter(body, x, y, size, fill, edge=None, sw=1.6, family=BLOCK, sx=1):
    return text(x, y, body, size, fill, "900", family, stroke=edge, sw=sw, sx=sx)


# ---------------------------------------------------------------- the plates

@college("Baton Rouge Community", top=(28, "#c8202a"), head=("script", "#ffffff", 26), digits="#1a1a1a", n=4, x0=124)
def brcc(k):
    k.add(g(bear_roar(), 46, 70, 1.4))
    k.over(block_letter("BRCC", 46, 112, 22, "#c8202a", "#ffffff", 1.2, sx=.9), path("M106 70 L114 70 L110 78 Z", "#c8202a"),
           line(10, 128, 288, 128, "#c8202a", 1.6),
           lettered(150, 140, "BATON ROUGE COMMUNITY COLLEGE", 11, "#1a1a1a", SANS, "800", .3, fit=200),
           lettered(260, 124, "EST. 1998", 6, "#1a1a1a", SANS, "800"))


@college("Bossier Parish Community", head=("caps", "#a8202a"), digits="#b8202a", x0=82)
def bpcc(k):
    k.add(rect(14, 46, 50, 56, "#c8202a", 3))
    k.over(lettered(26, 70, "bp", 24, "#ffffff", SANS, "700"), lettered(52, 70, "", 1, "#fff"),
           lettered(39, 96, "cc", 24, "#ffffff", SANS, "700"), line(14, 76, 64, 76, "#ffffff", 1.4),
           lettered(150, 138, "Bossier Parish Community College", 15, "#b8202a", OLDSERIF, "700", fit=230))
    k.add(rect(24, 124, 252, 18, "none", stroke="#b8202a", sw=1))


@college("Centenary", face="#f2efe6", head=("caps", "#8a2a2a"), digits="#8a2a2a", x0=86, edge="#c8b8a0")
def centenary(k):
    c = "#8a2a2a"
    k.add(rect(18, 100, 52, 10, "none", stroke=c, sw=1), rect(22, 66, 44, 34, "none", stroke=c, sw=1.4),
          "".join(line(26 + i * 7, 68, 26 + i * 7, 98, c, 1.6) for i in range(6)),
          path("M20 66 L44 58 L68 66 Z", "none", stroke=c, sw=1.4), rect(34, 46, 20, 12, "none", stroke=c, sw=1.2),
          path("M34 46 C34 36 54 36 54 46 Z", c), line(44, 30, 44, 38, c, 1.2))
    k.over(lettered(44, 108, "1 8 2 5", 8, c, OLDSERIF, "400"),
           lettered(160, 138, "CENTENARY      COLLEGE", 17, c, OLDSERIF, "400", 1, fit=220),
           line(14, 124, 286, 124, c, 1))


@college("Delgado Community", head=("script", "#1a4a2a"), digits="#1a5a2a", n=4, x0=124)
def delgado(k):
    k.add(g(dolphin_sun(), 50, 72, 1.15), rect(196, 120, 90, 3, "#f2c020"))
    k.over(lettered(196, 128, "Delgado", 24, "#1a5a2a", OLDSERIF, "400"),
           lettered(196, 140, "COMMUNITY   COLLEGE", 6, "#1a5a2a", SANS, "600", 1))


@college("Dillard University", head=("caps", "#2a2a2a"), digits="#2a2a2a", x0=88)
def dillard(k):
    k.add(round_seal(44, 74, 29, ink="#4a4a4a", core=g(scales("#4a4a4a"), 44, 74, .62)))
    k.over(lettered(44, 109, "1869", 6.4, "#4a4a4a", SANS, "700"),
           lettered(150, 138, "DILLARD UNIVERSITY", 21, "#2a2a2a", OLDSERIF, "400", 1.4, fit=230))


@college("Fletcher Community College", face="#1d3a7a", head=("script", "#f2c020"), digits="#5a6a8a", inner="#1d3a7a",
         sticker_at=False)
def fletcher(k):
    k.add(path("M14 52 L40 52 L52 82 L64 52 L74 52 L56 100 L48 100 Z", "#5a7ab8", opacity=.7),
          path("M20 60 L34 60 L44 86 L40 96 Z", "#8aa0d0", opacity=.6))
    k.over(lettered(165, 126, "FLETCHER TECHNICAL", 12, "#8a9ac0", SANS, "700", .6),
           lettered(165, 139, "COMMUNITY COLLEGE", 12, "#8a9ac0", SANS, "700", .6))


@college("Grambling State", face="#1e1e1e", top=(32, "#f2c020"), head=("script", "#1a1a1a", 28), digits="#ffffff",
         inner="#1e1e1e", n=4, x0=118, sticker_at=False, edge="#f2c020")
def grambling(k):
    k.add(circle(54, 82, 26, "none", stroke="#f2c020", sw=4.6), rect(54, 76, 26, 10, "#f2c020"),
          path("M76 70 C70 58 60 54 54 54 C38 54 28 66 28 82 C28 98 40 110 54 110 C66 110 74 102 77 92", "none",
               stroke="#f2c020", sw=10))
    k.over(lettered(150, 132, "GRAMBLING  STATE  UNIVERSITY", 11, "#f2c020", OLDSERIF, "400", 1.4, fit=210),
           line(20, 136, 280, 136, "#f2c020", .8))


@college("Louisiana Christian University", head=("caps", "#3a4a9a", 22), digits="#2a3aaa", x0=96, edge="#3a4a9a")
def lcu(k):
    k.over(text(48, 80, "LCU", 34, "#ffffff", "900", SERIF, stroke="#3a4a9a", sw=3, style="italic"),
           text(48, 80, "LCU", 34, "#c8202a", "900", SERIF, style="italic"))
    k.add(g(path("M-12 4 C-10 -6 0 -10 8 -6 L12 -10 L12 -2 C14 4 10 10 4 12 L-8 12 Z", "#3a4a9a"), 40, 98, 1))
    k.over(lettered(150, 138, "CHRISTIAN UNIVERSITY", 18, "#ffffff", SANS, "900", 1, fit=200, style="italic",
                    stroke="#3a4a9a", sw=1.4))


@college("Louisiana Tech University", head=("none", None), bottom=(124, "#1d3aaa", "#c8202a"), digits="#1d3aaa", x0=88,
         sticker_at=False, edge="#1d3aaa")
def la_tech(k):
    k.over(lettered(150, 20, "LOUISIANA", 15, "#1d3aaa", SANS, "900", 1), lettered(150, 34, "TECH UNIVERSITY", 15,
                                                                                   "#c8202a", SANS, "900", .6))
    k.add(la_outline(34, 76, 1.05, "#c8202a", "#ffffff", 1.6),
          path("M12 42 L76 42 L76 56 L52 56 L52 100 L36 100 L36 56 L12 56 Z", "#1d3aaa", stroke="#ffffff", sw=1.4))
    k.over(lettered(150, 140, "BULLDOGS", 15, "#ffffff", SANS, "900", 2))


@college("Loyola University", top=(30, "#a8202a"), bottom=(124, "#a8202a"), head=("caps", "#ffffff", 26),
         digits="#c8202a", x0=88, sticker_at=False)
def loyola(k):
    c = "#a8202a"
    k.add(rect(20, 54, 10, 44, "none", stroke=c, sw=1), rect(48, 50, 10, 48, "none", stroke=c, sw=1),
          path("M30 98 L30 66 L39 58 L48 66 L48 98", "none", stroke=c, sw=1), path("M20 54 L25 44 L30 54 M48 50 L53 40 L58 50",
                                                                                    "none", stroke=c, sw=1))
    k.over(lettered(39, 104, "LOYOLA", 6, c, SERIF), lettered(39, 111, "UNIVERSITY", 6, c, SERIF),
           lettered(39, 118, "NEW ORLEANS", 5, c, SERIF),
           lettered(150, 140, "GO WOLF PACK!", 15, "#f2c020", BLOCK, "900", 2.4, stroke="#7a1a1a", sw=.8))


@college("LSU", head=("script", "#f2b820"), digits="#5a2a8a", x0=96)
def lsu(k):
    k.add(g(tiger_face(), 46, 76, 1.35))
    k.over(block_letter("LSU", 150, 140, 22, "#5a2a8a", sx=1.2))


@college("LSU - Alexandria", top=(24, "#6a3a8a"), bottom=(122, "#ffffff"), head=("script", "#f2c020", 34),
         digits="#6a3a8a", x0=96)
def lsua(k):
    k.add(rect(5, 122, 290, 12, "#f2c020"), rect(5, 134, 290, 5, "#6a3a8a"))
    k.add(g(path("M-16 -6 C-12 -14 0 -14 8 -10 L14 -16 L18 -8 L14 -4 C14 4 10 8 6 10 L8 22 L4 22 L2 12 L-8 12 L-10 22 "
                 "L-14 22 L-12 8 C-16 4 -18 0 -16 -6 Z", "#ffffff", stroke="#5a3a7a", sw=1.2), 44, 68, 1.45))
    k.over(text(44, 106, "LSUA", 15, "#6a3a8a", "900", SANS, style="italic"),
           text(44, 114, "GENERALS", 6, "#6a3a8a", "800", SANS, style="italic"),
           lettered(160, 132, "LSU OF ALEXANDRIA", 11, "#6a3a8a", SANS, "700", 1))


@college("LSU - Eunice", top=(18, "#6a5a7a"), bottom=(118, "#6a5a7a"), head=("caps", "#6a5a7a", 33), digits="#2a2a2a",
         x0=88, sticker_at=False)
def lsue(k):
    k.add(round_seal(44, 74, 29, ink="#6a4a1a", field="#f2e8c0", core=g(pelican("#6a4a1a"), 44, 74, .75)))
    k.over(lettered(160, 132, "LSU at EUNICE", 16, "#f2f2f2", OLDSERIF, "400", 1),
           lettered(160, 142, "Where futures begin!", 9, "#f2c020", OLDSERIF, "400", style="italic"))


@college("LSU - Shreveport", top=(20, "#6a3a8a"), bottom=(124, "#f2c020"), head=("script", "#f2c020", 33),
         digits="#6a3a8a", x0=96)
def lsus(k):
    c = "#6a3a8a"
    k.add(g(path("M0 -26 L0 22 M-14 -18 L14 -18 M-18 10 C-14 22 14 22 18 10", "none", stroke=c, sw=4) +
            circle(0, -28, 4, "none", stroke=c, sw=2.4) +
            path("M-10 -6 C4 -10 8 0 0 4 C-8 8 -4 18 10 14", "none", stroke="#f2c020", sw=4), 44, 76, 1))
    k.over(lettered(150, 140, "LSU SHREVEPORT", 14, c, SERIF, "700", 1.2))


@college("LSU School of Dentistry", face="#e6e2ea", top=(30, "#5a3a7a"), bottom=(120, "#5a3a7a"),
         head=("caps", "#f2c020", 26), digits="#6a3a8a", x0=88)
def lsu_dentistry(k):
    k.add(round_seal(44, 75, 29, ink="#6a5a20", field="#f2e8c0",
                     core=g(path("M-8 -10 C-4 -14 4 -14 8 -10 C10 -4 8 6 6 12 L3 12 L0 2 L-3 12 L-6 12 C-8 6 -10 -4 -8 -10 Z",
                                 "#ffffff", stroke="#6a5a20", sw=1), 44, 75, 1)))
    k.over(lettered(150, 139, "LSU School of Dentistry", 16, "#f2c020", OLDSERIF, "400", .4))


@college("McNeese State University", top=(26, "#1d3a8a"), head=("script", "#f2c020", 25), digits="#1d3a8a", x0=96)
def mcneese(k):
    k.add(g(horse_rider(), 46, 76, 1.35))
    k.over(text(36, 96, "M", 15, "#f2c020", "900", OLDSERIF, stroke="#1d3a8a", sw=.8),
           line(14, 122, 100, 122, "#1d3a8a", 2), line(200, 122, 286, 122, "#1d3a8a", 2),
           line(14, 127, 100, 127, "#f2c020", 2), line(200, 127, 286, 127, "#f2c020", 2),
           lettered(150, 132, "McNEESE", 20, "#1d3a8a", OLDSERIF, "700", 1))


@college("Mississippi State University", head=("caps", "#6a1a2a"), digits="#1a1a1a", n=4, x0=124, cd="UNV",
         cd_fill="#1a1a1a", cd_x=108)
def msu(k):
    c = "#6a1a2a"
    k.add(path("M14 50 L36 50 L46 66 L56 50 L78 50 L78 98 L62 98 L62 76 L46 96 L30 76 L30 98 L14 98 Z", c,
               stroke="#ffffff", sw=1.2),
          rect(10, 64, 72, 16, "#ffffff", stroke=c, sw=1.4))
    k.over(lettered(46, 77, "STATE", 13, c, OLDSERIF, "700", 1),
           lettered(160, 138, "MISSISSIPPI STATE UNIVERSITY", 13, "#c8202a", CONDENSED, "700", .2, fit=190))


@college("Nicholls State", face="#151515", top=(30, "#b8202a"), head=("script", "#ffffff", 26), digits="#ffffff",
         inner="#151515", n=4, x0=124, sticker_at=False, bottom=(136, "#b8202a"))
def nicholls(k):
    k.over(block_letter("N", 62, 106, 66, "#c8202a", "#ffffff", 2.4, family=OLDSERIF),
           line(14, 76, 110, 72, "#e8e8e8", 2.2), path("M14 76 L8 72 L8 80 Z", "#e8e8e8"),
           lettered(160, 128, "NICHOLLS STATE  UNIVERSITY", 12, "#ffffff", SANS, "600", 1.2, fit=190))


@college("Northshore Technical Community", top=(18, "#1d2a7a"), head=("script", "#2a8a3a", 33), digits="#1d2a7a",
         n=4, x0=110, x1=262, sticker_at=False)
def northshore(k):
    k.over(text(34, 74, "N", 24, "#1d2a7a", "800", OLDSERIF), text(50, 70, "C", 18, "#2a8a3a", "800", OLDSERIF),
           lettered(46, 86, "NORTHSHORE", 8, "#1d2a7a", SANS, "800"),
           lettered(46, 93, "TECHNICAL COMMUNITY COLLEGE", 3.6, "#1d2a7a", SANS, "700"))
    for i, c in enumerate("GATORS"):
        k.over(lettered(282, 46 + i * 13, c, 11, "#1d2a7a", SANS, "800"))
    k.add(path("M12 116 C24 108 40 108 52 112 L64 110 L70 114 L60 118 L40 120 C30 122 18 122 12 116 Z", "#3a8a3a"))
    k.over(lettered(180, 140, "NorthshoreCollege.edu", 15, "#2a8a3a", OLDSERIF, "700"))


@college("Northwestern State University", top=(30, "#6a3a8a"), head=("script", "#ffffff", 26), digits="#6a3a8a",
         n=4, x0=124)
def northwestern(k):
    k.add(la_outline(18, 50, 1.6, "#ffffff", "#9aa0c8", 1.2))
    k.over(block_letter("N", 46, 92, 38, "#c8202a", "#1d2a7a", 1.2, family=OLDSERIF),
           lettered(176, 140, "NORTHWESTERN STATE", 11, "#6a3a8a", OLDSERIF, "400", 1))


@college("Our Lady of The Lake", head=("caps", "#2a2a2a"), digits="#1d3a8a", x0=88)
def ollu(k):
    c = "#1d3a8a"
    k.add(rect(40, 48, 8, 58, c), rect(20, 62, 48, 8, c), circle(44, 66, 12, "none", stroke=c, sw=2.4),
          path("M26 94 C34 88 54 88 62 94", "none", stroke=c, sw=2))
    k.over(lettered(150, 138, "OUR LADY OF THE LAKE COLLEGE", 15, c, OLDSERIF, "400", .6, fit=250))


@college("River Parish Community", head=("caps", "#3a3a3a"), digits="#3a3a3a", x0=96)
def river_parishes(k):
    k.add(rect(18, 50, 62, 30, "#c8c8c8", opacity=.55), path("M18 80 C34 74 54 84 80 76 L80 84 L18 84 Z", "#a8a8a8",
                                                                 opacity=.6))
    k.over(lettered(48, 90, "RIVER PARISHES", 6, "#3a3a3a", SANS, "700"),
           lettered(48, 97, "COMMUNITY COLLEGE", 6, "#3a3a3a", SANS, "700"),
           lettered(150, 138, "RIVER PARISHES COMMUNITY COLLEGE", 14, "#3a3a3a", OLDSERIF, "400", .4, fit=250))


@college("Southeastern", face="#1a5a3a", head=("caps", "#f2c020", 30), digits="#ffffff", inner="#1a5a3a", x0=96,
         sticker_at=False)
def southeastern(k):
    k.add(rect(5, 30, 10, 115, "#f2c020"), g(lion_head(), 50, 78, 1.45))
    k.over(lettered(160, 140, "SOUTHEASTERN", 15, "#f2c020", SANS, "900", 1.6))


@college("Southern - Baton Rouge", top=(20, "#1d3a8a", "#f2c020"), bottom=(130, "#1d3a8a", "#f2c020"),
         head=("caps", "#ffffff", 18), digits="#1d3a8a", x0=96, sticker_at=False)
def southern_br(k):
    k.add(g(jaguar_head(), 46, 70, 1.35))
    k.over(text(44, 104, "SU", 22, "#1d3a8a", "900", OLDSERIF, stroke="#f2c020", sw=1),
           lettered(160, 124, "SOUTHERN UNIVERSITY AND A&M COLLEGE", 9, "#1d3a8a", OLDSERIF, "400", .6, fit=200),
           lettered(150, 142, "GO JAGUARS", 12, "#ffffff", OLDSERIF, "400", 2))


@college("Southern - New Orleans", head=("caps", "#2a2a2a"), digits="#2a2a2a", x0=96)
def suno(k):
    k.add(g(knight(), 46, 76, 1.5), rect(10, 124, 280, 2, "#c8a040"))
    k.over(lettered(150, 139, "SOUTHERN   UNIVERSITY AT NEW ORLEANS", 12, "#2a2a2a", OLDSERIF, "700", .4, fit=250))


@college("Southern - Shreveport", head=("caps", "#2a2a2a"), digits="#2a2a2a", x0=96)
def susla(k):
    gold, ink = "#d8a830", "#6a4a10"
    k.add(g(path("M-20 18 C-22 4 -14 -12 0 -18 C6 -20 12 -18 16 -12 L22 -14 L18 -6 C20 2 16 10 10 14 L14 24 L8 24 "
                 "L2 16 C-4 18 -10 22 -14 26 Z", gold, stroke=ink, sw=1) +
            "".join(circle(x, y, 1.6, ink) for x, y in ((-10, 0), (-4, -8), (4, -10), (-8, 10), (0, 2), (6, -2))), 44, 72, 1.5),
          rect(10, 124, 280, 1.4, "#2a2a2a"))
    k.over(lettered(150, 138, "Southern  University  at  Shreveport", 12, "#2a2a2a", OLDSERIF, "700", .6, fit=250))


@college("Southern Law Center", face="#e8eef6", head=("none", None), digits="#2a6ac8", x0=96)
def southern_law(k):
    k.over(lettered(150, 24, "SOUTHERN UNIVERSITY LAW CENTER", 13, "#2a6ac8", OLDSERIF, "400", 1, fit=230))
    k.add(g(wreath("#e8b030", 24), 44, 74), g(scales("#e8a020"), 44, 72, 1))
    k.over(lettered(165, 140, "LOUISIANA", 21, "#2a6ac8", OLDSERIF, "400", 2))


@college("Southern Miss Alumni", face="#f6f6f6", bottom=(124, "#1a1a1a"), head=("script", "#1a1a1a"), digits="#1a1a1a",
         n=4, x0=124, cd="UAA", cd_fill="#1a1a1a", cd_x=108, sticker_at=False)
def southern_miss(k):
    k.add(g(eagle_head(), 46, 80, 1.45))
    k.over(lettered(150, 140, "SOUTHERN MISS", 17, "#f2c020", BLOCK, "900", 1.4, style="italic"))


@college("Tulane University", head=("script", RED), digits="#1a3a2a", n=4, x0=116)
def tulane(k):
    k.over(text(46, 108, "T", 76, "#1a5a3a", "900", OLDSERIF, style="italic", stroke="#1a1a1a", sw=1.4),
           path("M16 58 C30 44 54 42 74 52 C60 50 44 54 34 62 Z", "#4a9ad8"))
    k.over(lettered(170, 138, "TULANE UNIVERSITY", 15, "#4a4a4a", SANS, "400", 2))


@college("Univ. of Mississippi Alumni", face="#14204a", head=("caps", "#ffffff", 24), digits="#ffffff", inner="#14204a",
         n=4, x0=136, cd="UMO", cd_fill="#ffffff", cd_x=118, sticker_at=False)
def ole_miss(k):
    k.over(text(44, 74, "Ole", 30, "#c8202a", "700", BRUSH, stroke="#ffffff", sw=.8),
           text(52, 104, "Miss", 30, "#c8202a", "700", BRUSH, stroke="#ffffff", sw=.8),
           lettered(150, 138, "HOTTY TODDY", 13, "#ffffff", SANS, "800", 2.4))


@college("University of Louisiana at Monroe", top=(26, "#a8202a"), bottom=(124, "#f2c020", "#a8202a"),
         head=("caps", "#ffffff", 22), digits="#a8202a", x0=96, sticker_at=False)
def ulm(k):
    k.over(text(28, 92, "U", 26, "#a8202a", "700", OLDSERIF), text(46, 98, "L", 40, "#e8b030", "700", OLDSERIF),
           text(66, 92, "M", 26, "#a8202a", "700", OLDSERIF),
           lettered(150, 137, "UNIVERSITY OF LOUISIANA MONROE", 10, "#a8202a", OLDSERIF, "700", .4))


@college("University of Louisiana at Lafayette", top=(26, "#c8202a"), bottom=(120, "#c8202a"),
         head=("caps", "#ffffff", 22), digits="#c8202a", x0=96, sticker_at=False)
def ul_lafayette(k):
    k.add(g(fleur("#c8202a"), 44, 72, 1.6), g(fleur("none"), 44, 72, 1.6))
    k.add(g(path("M0 -15 C5 -9 6 -3 2 3 L-2 3 C-6 -3 -5 -9 0 -15 Z", "#1a1a1a", opacity=.25), 44, 72, 1.6))
    k.over(lettered(150, 117, "UNIVERSITY OF LOUISIANA AT LAFAYETTE", 6, "#1a1a1a", SANS, "700", .2),
           lettered(150, 138, "Geaux Cajuns", 17, "#ffffff", SANS, "800", 1))


@college("University of New Orleans", head=("caps", "#c8202a", 26), digits="#2a4ab8", x0=88, edge="#2a4ab8")
def uno(k):
    k.add(g(pirate(), 46, 74, 1.6), g(fleur("#c8202a"), 26, 134, .4), g(fleur("#c8202a"), 274, 134, .4))
    k.over(lettered(150, 139, "UNIVERSITY OF NEW ORLEANS", 14, "#2a4ab8", OLDSERIF, "400", .4, fit=220))


@college("Xavier University", head=("caps", "#2a2a2a"), digits="#2a2a2a", x0=88)
def xavier(k):
    k.add(round_seal(44, 74, 30, ink="#6a4a10", field="#e8c040",
                     core=circle(44, 74, 18, "#2a7a5a") + path("M36 66 L52 82 M52 66 L36 82", "none", stroke="#f2e8c0",
                                                                  sw=3)))
    k.add(rect(10, 124, 280, 1.4, "#2a2a2a"))
    k.over(lettered(150, 139, "XAVIER UNIVERSITY OF LOUISIANA", 14, "#2a2a2a", OLDSERIF, "700", .6, fit=250))
