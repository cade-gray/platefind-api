"""My Plates' own designs for Texas: the embossed and classic black plates, the
Lone Star and Small Star colours, and the Texas themes (flags, 1836 and 1845
plates, barbed wire, diamond plate, wildflowers). Team, club and charity
designs are in tx_teams.py."""

import math
import random
import re

from kit import SANS, circle, ellipse, g, line, path, poly, rect, star
from tx_college import small_caps as caps_line
from tx import INK, SILVER, blob, clip, flag_map, frame, head, inside, lab, num, pen, state, tx, words

PRINT = "#dfe4ea"     # white print on the vendor's dark sheets
GREY = "#b4bbc2"      # the silver print of the "silver" designs
DARK = "#0b0b0d"
FULL = (8, 7.5, 292, 142.5)

# A wide squared alphabet for the bottom lines: centre lines in a 10 x 7 box, (advance, path).
_O = "M1.6 0H8.4Q10 0 10 1.6V5.4Q10 7 8.4 7H1.6Q0 7 0 5.4V1.6Q0 0 1.6 0Z"
WIDE = {
    "A": (10, "M0 7L4.4 0H5.6L10 7M1.8 4.9H8.2"), "D": (10, "M0 0H7.8Q10 0 10 2V5Q10 7 7.8 7H0Z"), "E": (9, "M9 0H0V7H9M0 3.5H8.4"), "F": (9, "M9 0H0V7M0 3.6H8.2"),
    "G": (10, "M10 0H1.6Q0 0 0 1.6V5.4Q0 7 1.6 7H10V3.8H6"), "H": (10, "M0 0V7M10 0V7M0 3.5H10"), "I": (0, "M0 0V7"), "L": (8.4, "M0 0V7H8.4"), "M": (11.4, "M0 7V0L5.7 5.6 11.4 0V7"),
    "N": (10, "M0 7V0L10 7V0"), "O": (10, _O), "P": (9.6, "M0 7V0H8.2Q9.6 0 9.6 1.2V3.3Q9.6 4.5 8.2 4.5H0"), "R": (10, "M0 7V0H8.6Q10 0 10 1.2V3Q10 4.2 8.6 4.2H0M6.2 4.2L10 7"),
    "S": (10, "M9.8 0H1.4Q0 0 0 1.2V2.3Q0 3.5 1.4 3.5H8.6Q10 3.5 10 4.7V5.8Q10 7 8.6 7H0"), "T": (10, "M0 0H10M5 0V7"), "U": (10, "M0 0V5.4Q0 7 1.6 7H8.4Q10 7 10 5.4V0"),
    "V": (10, "M0 0L5 7 10 0"), "W": (13, "M0 0L3.4 7 6.5 0 9.6 7 13 0"), "X": (10, "M0 0L10 7M10 0L0 7"), "4": (10, "M7.8 7V0L0 5H10"),
}


def wide(body, x0, x1, base, cap, fill, sw=None, gap=3.6, space=7.5, starred=None):
    """`body` in the wide squared letters, x0 to x1; "*" is a star."""
    sw = sw or cap * .22
    uy = (cap - sw) / 7
    adv = [space if c == " " else 8 if c == "*" else WIDE[c][0] for c in body]
    n = len(body) - 1
    ux = (x1 - x0 - sw * (1 + n * .9)) / (sum(adv) + gap * n)
    x, d, stars = x0 + sw / 2, "", ""
    for c, a in zip(body, adv):
        if c == "*":
            stars += star(round(x + a * ux / 2, 2), round(base - cap * .47, 2), round(cap * .66, 2), starred or fill, .4)
        elif c != " ":
            for cmd, args in re.findall(r"([MLHVQZ])([^MLHVQZ]*)", WIDE[c][1]):
                v = [float(t) for t in args.split()]
                d += cmd + " ".join(f"{(base - cap + sw / 2 + t * uy if cmd == 'V' or (cmd != 'H' and i % 2) else x + t * ux):.2f}" for i, t in enumerate(v))
        x += a * ux + gap * ux + sw * .9
    return path(d, "none", stroke=fill, sw=round(sw, 2), cap="square", join="round") + stars


def track(body, x0, x1, base, cap, fill, face="narrow", lw=.62):
    """Widely spaced capitals, each `lw` of its share of the line."""
    at = [i - .5 * body[:i].count(" ") for i in range(len(body))]
    w = (x1 - x0) / (at[-1] + lw)
    return "".join(words(c, x0 + i * w , x0 + i * w + w * lw, base, cap, fill, face, stroke=fill, sw=round(cap * .045, 2)) for i, c in zip(at, body) if c != " ")


def estd(x0, x1, base, cap, fill, year, chart=None, outline=None):
    """EST with a small raised, underlined D, then the year; `chart` = width of a map between them."""
    w = x1 - x0
    a, b, c, y = (.27, .3, .345, .66) if chart else (.34, .385, .45, .54)
    o = track("EST", x0, x0 + a * w, base, cap, fill, lw=.68) + words("D", x0 + b * w, x0 + c * w, base - cap * .42, cap * .58, fill, "narrow", stroke=fill, sw=.25) + rect(round(x0 + b * w, 2), round(base - cap * .3, 2), round((c - b) * w, 2), round(cap * .12, 2), fill)
    o += track(year, x0 + y * w, x1, base, cap, fill, lw=.68)
    if chart:
        o += state(round(x0 + w * .505 - chart / 2, 2), round(base - cap / 2 - chart * .47, 2), chart, fill)
    return o


def bevel(box, fill, style="square", dark="#000000", light="#ffffff"):
    """TEXAS raised from the sheet: a lit upper edge and a shaded lower one."""
    x0, y0, x1, y1 = box
    return head((x0 + .9, y0 + .9, x1 + .9, y1 + .9), dark, style, opacity=.6) + head((x0 - .5, y0 - .5, x1 - .5, y1 - .5), light, style, opacity=.75) + head(box, fill, style)


def sheet(k, fill=None, box=FULL, r=8):
    frame(k, None)
    if fill:
        k.add(rect(box[0], box[1], round(box[2] - box[0], 2), round(box[3] - box[1], 2), fill, r))


def bands(k, *rows):
    """Bands (y0, y1, colour) across the sheet, following its rounded corners."""
    k.add(inside(k, "".join(rect(0, a, 300, round(b - a, 2), c) for a, b, c in rows)))


def reg(cx, cy, r, fill, **kw):
    """A regular five-pointed star."""
    return star(cx, cy, r, fill, .382, **kw)


def dashes(d, colour, sw, dash, off=0, cap=None):
    return path(d, "none", stroke=colour, sw=sw, cap=cap).replace("<path ", f'<path stroke-dasharray="{dash}" stroke-dashoffset="{off}" ', 1)


def twill(k, y0=7.5, y1=142.5):
    """Carbon fibre: a stepped grey diagonal twill on black."""
    h, o = 2.3, rect(0, y0, 300, y1 - y0, "#131315")
    n = math.ceil((y1 - y0) / h)
    for p in range(4):
        d = "".join(f"M4 {round(y0 + h * (i + .5), 2)}H296" for i in range(p, n, 4))
        o += dashes(d, "#4d4f53", h + .1, "4.8 4", round(2.2 * p, 2)) + dashes(d, "#5f6266", .7, "4.8 4", round(2.2 * p, 2))
    return o


def lozenges(k, y0, y1, light, dark, base):
    """Diamond plate: raised lozenges leaning left and right in turn."""
    a = b = ""
    for j in range(-1, 16):
        y = 10 + 10 * j
        lean = -1 if j % 2 else 1
        for i in range(-1, 10):
            x = 34.2 * i + (8, 16, 25, 33)[j % 4]
            x0, x1 = x - 6 * lean, x + 6 * lean
            a += f"M{x0:.1f} {y - 6}Q{x + 2.4:.1f} {y - 1.8 * lean:.1f} {x1:.1f} {y + 6}Q{x:.1f} {y} {x0:.1f} {y - 6}Z"
            b += f"M{x0:.1f} {y - 6}Q{x - 2.4:.1f} {y + 1.8 * lean:.1f} {x1:.1f} {y + 6}Q{x:.1f} {y} {x0:.1f} {y - 6}Z"
    return rect(0, y0, 300, y1 - y0, base) + g(path(b, dark) + path(a, light))


def ring_star(cx, cy, r, c, sw):
    return circle(cx, cy, round(r - sw / 2, 2), "none", stroke=c, sw=sw) + reg(cx, cy + r * .03, round(r * .86, 2), c)


def lettered_star(cx, cy, r, c, size, ink, out=.72):
    """A star with T, E, X, A, S turned round it, one between each pair of points."""
    o = reg(cx, cy, r, c)
    for ch, a in zip("EXAST", (-126, -54, 18, 90, 162)):
        t = math.radians(a)
        o += f'<g transform="translate({cx + r * out * math.cos(t):.2f} {cy + r * out * math.sin(t):.2f}) rotate({(a + 90) if a != 90 else 0})">{lab(0, size * .36, ch, size, ink, None, SANS, "700")}</g>'
    return o


# ------------------------------------------------------------------ embossed and classic plates

def premium(design, fill, ink, digits, line_=None, weave=False):
    @tx(design)
    def paint(k):
        sheet(k, fill, (5, 4.5, 295, 145.5), 10)
        if weave:
            k.add(clip(k, "M15 4.5H285Q295 4.5 295 14.5V135.5Q295 145.5 285 145.5H15Q5 145.5 5 135.5V14.5Q5 4.5 15 4.5Z", twill(k, 4, 146)))
        k.add(rect(6.2, 5.6, 287.6, 138.8, "none", 9.4, stroke=line_ or ink, sw=1.7))
        k.add(bevel((87.7, 14.2, 213, 34.7), ink, light="#ffffff"))
        num(k, 8, 150, 51, digits)
        k.over(words("THE LONE STAR STATE", 71, 230, 136, 13.2, ink, "narrow", weight="900", stroke=ink, sw=.4))


premium("Black & White Premium Embossed", "#0a0a0c", "#e6e8ea", "#ededed")
premium("Black & Gold Premium Embossed", "#050608", "#c6a832", "#ccaa2c")
premium("Black & Yellow Premium Embossed", "#020203", "#f4e000", "#ffe800")
premium("Blue & Gold Premium Embossed", "#0c375a", "#c6a832", "#ccaa2c")
premium("Carbon Fiber Premium Embossed", "#141416", "#e6e8ea", "#ededed", weave=True)


def classic(design, fill, ink, digits, dy=0, y=51):
    @tx(design)
    def paint(k):
        sheet(k, fill)
        k.add(reg(31, 27.4 + dy, 15.6, ink), head((75.4, 12.8 + dy, 223, 40.4 + dy), ink, "square"), state(250, 11.8 + dy, 31, ink))
        num(k, 8, 150, y, digits)
        k.over(words("THE LONE STAR STATE", 71.6, 230, 137.6 + dy, 13.6, ink, "narrow", weight="900", stroke=ink, sw=.4))


classic("Classic Black Silver", "#191718", GREY, GREY)
classic("Classic Black", "#030507", PRINT, PRINT, y=49.8)
classic("Classic Blue Silver", "#0f1e3d", GREY, GREY, .8)
classic("Classic Pink Silver", "#a2086a", GREY, GREY, .3)


@tx("Lone Star Badge Black Premium Embossed")
def badge_premium(k):
    sheet(k, "#1d1b1c", (3, 2.6, 297, 147.4), 11)
    k.add(rect(3.4, 3, 293.2, 144, "none", 10, stroke="#060607", sw=3.4), rect(6.4, 6, 287.2, 138, "none", 8, stroke="#c6cdd4", sw=1.2))
    k.add(g(ring_star(44, 82, 35, "#000000", 5), 1.2, 1.2, 1, opacity=.6), ring_star(44, 82, 35, PRINT, 5), bevel((88, 14.2, 213, 34.7), PRINT), g(state(251.7, 13, 33, "#000000"), 1, 1, 1, opacity=.6), state(251.7, 13, 33, PRINT))
    num(k, 6, 184.4, 51, "#d5dbe1")
    k.over(track_line("LONE ST*R STATE", 80.7, 217.3, 138, 8.8, PRINT))


def track_line(body, x0, x1, base, cap, fill):
    """The badge plates' spaced sans line with a star for its A."""
    at = [i - .45 * body[:i].count(" ") for i in range(len(body))]
    w = (x1 - x0) / (at[-1] + .8)
    o = ""
    for i, c in zip(at, body):
        x = x0 + i * w
        o += "" if c == " " else reg(round(x + w * .36, 2), round(base - cap * .5, 2), round(cap * .7, 2), fill) if c == "*" else words(c, x, x + w * .8, base, cap, fill, "black")
    return o


@tx("Lone Star Badge Black")
def badge_black(k):
    sheet(k, "#1d1b1c", (3, 2.6, 297, 147.4), 11)
    k.add(rect(3.4, 3, 293.2, 144, "none", 10, stroke="#060607", sw=3.4), rect(6.4, 6, 287.2, 138, "none", 8, stroke="#c6cdd4", sw=1.2),
          ring_star(44, 82, 35, PRINT, 5), head((86.7, 12, 211, 31.3), PRINT, "square"), state(251.7, 13, 33, PRINT))
    num(k, 6, 184.4, 51, PRINT)
    k.over(track_line("LONE ST*R STATE", 80.7, 217.3, 138, 8.8, PRINT))


@tx("Lone Star Badge")
def badge(k):
    sheet(k)
    k.add(rect(9.4, 9, 281.2, 132, "none", 8, stroke=INK, sw=3), track("TEXAS", 98, 196, 32.6, 17.6, INK, "sans", .66), ring_star(147, 76, 20.6, INK, 3.4))
    c = "BT4K82"
    num(k, 3, 72.5, 51, "#000000", chars=c[:3])
    num(k, 3, 222, 51, "#000000", chars=c[3:])
    k.over(track_line("LONE ST*R STATE", 97, 196, 128.6, 6.2, INK))


def flag_sheet(k):
    """The waving Lone Star flag behind a plain rounded number panel."""
    bl, rd = k.lin([(0, "#2c2a78"), (.5, "#1f3a8a"), (1, "#0b4a92")]), k.lin([(0, "#c22036"), (.6, "#a81a34"), (1, "#c4182e")], 0, 0, 1, 1)
    k.add(inside(k, path("M0 0H57C64 18 79 37 101 46L140 121L145 150H0Z", bl) + path("M300 30C284 32 264 38 248 46V120H137L145 150H300Z", rd)
                 + path("M137 120L145 150", "none", stroke="#5a1a4a", sw=1.2, opacity=.6) + path("M6 72.6L13.8 70L10.6 40L30 61.4L46 56V97L33 91L18.8 118.4L15 87.4L6 86Z", "#eef1f6")))
    k.add(*(rect(37 - i, 43.6 - i * .4, 250 + 2 * i, 78 + i * 1.6, "#0a0a14", 9 + i, opacity=.11) for i in (3, 2.2, 1.4, .7)), rect(37, 43.2, 250, 77.6, SILVER, 8, stroke="#6a7280", sw=.6))


@tx("Lone Star Flag Premium Embossed")
def flag_premium(k):
    frame(k)
    flag_sheet(k)
    k.add(bevel((88, 14.7, 213.3, 35), "#0c0c0e", dark="#7f868e"))
    num(k, 7, 161, 54.6, "#000000", h=56)


@tx("Lone Star Flag")
def flag_plain(k):
    frame(k)
    flag_sheet(k)
    k.add(head((85.6, 13.7, 210.3, 33.6), "#0c0c0e", "square"))
    num(k, 7, 159.1, 54.6, "#000000", h=56)


def sand_dollar(k, sea, sand):
    """A sand dollar standing half off the left edge, sand along the bottom."""
    d = "0,33! 12,29 30,28 42,28.6 52,33 55,38 63,46 69,55 72,65 76,74 77,84 75,97 69,106 63,113 58,121 48,123 38,120 24,121 10,124 0,122!"
    rnd = random.Random(4)
    dk, lt = "#8c8278", "#efe9e2"

    def petal(a, n, w):
        return g(blob(f"0,-3! {w},{-n * .35:.1f} {w * .9:.1f},{-n * .75:.1f} 0,{-n}! {-w * .9:.1f},{-n * .75:.1f} {-w},{-n * .35:.1f}", "#b4aa9f", opacity=.5) + pen(f"1,-3 {w},{-n * .4:.1f} {w * .7:.1f},{-n * .8:.1f} .6,{-n}", dk, .6, opacity=.75)
                 + pen(f"-1,-3 {-w},{-n * .4:.1f} {-w * .7:.1f},{-n * .8:.1f} -.6,{-n}", dk, .6, opacity=.75) + pen(f"0,-4 0,{-n * .8:.1f}", "#a1978c", .8, opacity=.8), 27.6, 72.6, rotate=a)
    k.add(inside(k, rect(0, 0, 300, 150, k.lin([(0, sea[0]), (.8, sea[1]), (1, sea[1])])) + path("M0 126C60 121 130 129 190 125C230 122 270 126 300 124V150H0Z", sand)
                 + "".join(circle(round(rnd.uniform(8, 292), 1), round(rnd.uniform(128, 142), 1), round(rnd.uniform(.25, .7), 2), rnd.choice(("#9d9488", "#efe8dc", "#b5ab9c")), opacity=.7) for _ in range(150))
                 + g(blob(d, "#5f6a72", opacity=.4), 1.4, 1) + blob(d, k.lin([(0, "#d3cfcb"), (.55, "#cac4be"), (1, "#b1a89f")], 0, 0, 1, 1), stroke="#a9a098", sw=.5)
                 + "".join(pen(p, c, w, opacity=o) for p, c, w, o in (("4,40 20,35 38,37 52,45", lt, 5, .3), ("60,52 67,66 70,82 66,98", "#9f958b", 4, .22), ("10,108 28,112 46,112 58,104", "#9f958b", 5, .2), ("40,50 52,58 58,70", lt, 4, .25), ("10,52 16,62 22,68", lt, 4, .22), ("38,92 44,100 54,102", lt, 3, .25)))
                 + petal(0, 31, 3.6) + petal(80, 21, 3) + petal(-84, 24, 3) + petal(148, 33, 3.8) + petal(212, 31, 3.8) + star(27.6, 72.6, 4.6, "#a79c91", .5) + "".join(circle(round(27.6 + 3 * math.cos(a), 1), round(72.6 + 3 * math.sin(a), 1), .5, "#5c534b") for a in (.3, 1.6, 2.8, 4.1, 5.3))
                 + "".join(blob(p, sea[0], stroke=dk, sw=.6) for p in ("50.6,65.4 58,63.4 65,62.8 64.6,65.4 57,67.4 51.4,67.6", "24,92 27.4,91 29,100 27.6,109 24,110.4 22.4,101", "47,105.4 49.6,106 54,112 55.6,118 52.6,117.6 48.6,111"))))


@tx("Sand Dollar Premium Embossed")
def sand_premium(k):
    frame(k)
    sand_dollar(k, ("#aac3d4", "#cfd8dc"), "#cdc8be")
    k.add(bevel((88, 14.7, 213, 36.3), "#0c3a72", dark="#53606c"), g(state(250.4, 12.3, 33.4, "#53606c"), 1, 1, 1, opacity=.6), state(250.4, 12.3, 33.4, "#0c3a72"))
    num(k, 6, 184.4, 51, "#002d62")
    k.over(wide("LONE STAR STATE", 72, 224, 137.4, 7.6, "#0c2a5e"))


@tx("Sand Dollar")
def sand_plain(k):
    frame(k)
    sand_dollar(k, ("#b3c4cc", "#cfd8dc"), "#cdc8be")
    k.add(head((84.6, 12, 210.4, 32), "#0c3a72", "square"), state(251.7, 12.3, 32.4, "#0c3a72"))
    num(k, 6, 184.4, 51, "#002d62")
    k.over(wide("LONE STAR STATE", 72, 224, 137.4, 7.6, "#0c2a5e"))


# ------------------------------------------------------------------ Lone Star colours

@tx("Lone Star 1836")
def lone_1836(k):
    sheet(k)
    k.add(inside(k, rect(47.6, 0, 253, 150, "#020607")), facets(27, 73.6, 14.6), head((81, 13, 216, 30), PRINT, "western"), state(259.4, 10.3, 23, PRINT))
    num(k, 7, 167.5, 49.8, "#ecf1f5")
    k.over(estd(108, 187, 133.4, 10.4, PRINT, "1836"))


def facets(cx, cy, r, a="#8d939b", b="#3a3e45"):
    """A dark star folded into light and shaded halves."""
    o = ""
    for i in range(5):
        t = math.radians(-90 + 72 * i)
        for sg, c in ((-1, a), (1, b)):
            u = t + sg * math.radians(36)
            o += poly([(cx, cy), (round(cx + r * math.cos(t), 2), round(cy + r * math.sin(t), 2)), (round(cx + r * .382 * math.cos(u), 2), round(cy + r * .382 * math.sin(u), 2))], c)
    return o


INSET = (17.4, 16, 282.6, 131)


def big_star(design, fill, spot, ink=PRINT, title=None, chart=None, line_=None, digits=PRINT, y=51, edge=None, inset=False, weave=False):
    """A giant star running off the left edge of a one-colour panel."""
    @tx(design)
    def paint(k):
        sheet(k)
        box = INSET if inset else FULL
        cx, cy, r = spot
        k.add(inside(k, (twill(k) if weave else rect(0, 0, 300, 150, fill)) + reg(cx, cy, r, ink), box, 5 if inset else 8))
        t = title or (83, 20, 215, 37.6)
        k.add(head(t, ink, "square", **({"stroke": edge, "sw": 1.2} if edge else {})), state(*(chart or (247.6, 18.6, 26.6)), ink))
        num(k, 6, 184.4, y, digits)
        x0, x1, base = line_ or (75, 224, 128)
        k.over(wide("LONE STAR STATE", x0, x1, base, 7.6, ink))


for _name, _fill, _edge in (("Black", "#050507", None), ("Blue", "#01417f", None), ("Pink", "#b50073", None), ("Red", "#c21833", "#1a1012")):
    big_star(f"Lone Star {_name}", _fill, (27.8, 78.4, 60), edge=_edge, inset=True)
big_star("Lone Star Black-Silver (State of the Arts)", "#020203", (23.4, 72.4, 59), GREY, (82.7, 15.3, 216, 33.2), (252.4, 16.6, 25.6), (73, 224, 136.6), GREY, 52.2)
big_star("Lone Star Carbon Fiber", None, (26.6, 78, 54), PRINT, (82.7, 17, 216, 34.6), (250, 20, 25), (73, 224, 134.8), "#ecf1f5", 52.2, weave=True)
big_star("Lone Star Silver", "#b7bcc2", (28.8, 75, 60), "#131315", (91.3, 13.7, 210.3, 32.3), (251.4, 14.8, 26.4), (80, 221, 132.8), "#000000")
big_star("Lone Star White", SILVER, (28.8, 75, 60), "#1b1a1c", (91.3, 13.7, 210.3, 32.3), (251.4, 14.8, 26.4), (80, 221, 132.8), "#000000")


def small_star(design, c, cx=150, y0=37.6, edge=None):
    """A band of colour behind the number, with star, TEXAS and map above in the same colour."""
    @tx(design)
    def paint(k):
        sheet(k)
        bands(k, (y0, 122.6, c))
        k.add(reg(36, 24.4, 13.4, c), head((82.6, 14.4, 213.6, 31.6), c, "square", **({"stroke": edge, "sw": 1.1} if edge else {})), state(248.6, 11.4, 26, c))
        num(k, 8, cx, 51, PRINT)
        k.over(wide("LONE STAR STATE", 75, 222.6, 135.4, 7.4, c))


for _name, _c, _cx in (("Black", "#020507", 150), ("Blue", "#01417f", 148.1), ("Green", "#0e6133", 150), ("Maroon", "#82012a", 148.1), ("Orange", "#bf7025", 148.1), ("Pink", "#b40072", 148.1), ("Purple", "#402c85", 150)):
    small_star(f"Small Star {_name}", _c, _cx)
small_star("Small Star Red", "#c31632", 148.1, edge="#3a0e14")


@tx("Small Star Silver")
def small_silver(k):
    sheet(k)
    bands(k, (0, 38.4, DARK), (38.4, 122.6, k.lin([(0, "#c6cbd1"), (.5, "#bcc1c8"), (1, "#b1b6bd")])), (122.6, 150, DARK))
    k.add(reg(38, 24, 13, PRINT), head((83.4, 14, 212.6, 31.4), PRINT, "square"), state(248.4, 11, 26, PRINT))
    num(k, 8, 148.1, 54.6, "#000000")
    k.over(wide("LONE STAR STATE", 75.6, 223.6, 135.8, 7.4, PRINT))


@tx("Texas Black 1845")
def black_1845(k):
    sheet(k)
    bands(k, (0, 119.6, "#1c1b20"))
    k.add(reg(35, 22, 13.4, PRINT), head((83.7, 13.7, 215.7, 31), PRINT, "square"), state(248, 10.2, 26.4, PRINT))
    num(k, 8, 150, 51, PRINT)
    k.over(estd(107.4, 189, 133.4, 9, INK, "1845", 18))


@tx("Texas White")
def white_plate(k):
    frame(k)
    n, r = "#12306a", "#d01c38"
    k.add(words("TEXAS", 73, 163, 35.8, 25, "#0c0c0e", "narrow", stroke="#0c0c0e", sw=1))
    k.add(path("M167.6 10.6C176 7.4 186 8.4 195 10.8L200.4 38.6C192 36 183 36.4 174.6 40.6Z", n), path("M195 10.8C205 12.4 211 7.6 222 7.4L226 22.4C214 22.4 208 27.8 197.7 25Z", "#f4f6fa", stroke=n, sw=.7), path("M197.7 25C208 27.8 214 22.4 226 22.4L230.6 40.6C219 40 212 44 200.4 41.4Z", r), reg(184.6, 24.6, 9.4, "#ffffff", rot=-98))
    num(k, 8, 148.1, 54.6, "#000000")
    k.over(words("THE LONE STAR STATE", 74, 222, 137, 9.6, "#12121e", "light"))


# ------------------------------------------------------------------ Texas themes

@tx("Brushed Metal Grill")
def grill(k):
    sheet(k, "#0a0a0c")
    rows = "".join(f"M{4 + (6.2 if j % 2 else 0)} {47 + 9.2 * j}H300" for j in range(11))
    rnd = random.Random(8)
    k.add(inside(k, rect(0, 0, 300, 150, k.lin([(0, "#2c2d30"), (.75, "#1c1c1f"), (1, "#101012")])) + dashes(rows, "#5c5f64", 10.6, "0.01 12.39", 0, "round") + g(dashes(rows, "#2a2b2e", 10, "0.01 12.39", 0, "round"), .5, .7) + g(dashes(rows, "#020203", 8.8, "0.01 12.39", 0, "round"), .6, .9)
                 + rect(0, 0, 300, 41.4, "#050506") + rect(0, 0, 300, 39.8, k.lin([(0, "#6d7177"), (.35, "#4b4e53"), (.7, "#5a5d62"), (1, "#36383c")]))
                 + "".join(line(round(x, 1), round(y, 1), round(x + rnd.uniform(14, 60), 1), round(y, 1), rnd.choice(("#8a8e94", "#2e3034")), .4, opacity=.45) for x, y in ((rnd.uniform(0, 270), rnd.uniform(8, 39)) for _ in range(70)))))
    k.add(*(circle(x, 34.6, 3.4, "#1c1d20") + circle(x - .3, 34.2, 2.7, k.rad([(0, "#c4c8cd"), (1, "#54585e")], .35, .3, .7)) for x in (15, 285)))
    k.add(g(reg(35, 24, 15.6, "#000000"), 1.2, 1.4, 1, opacity=.5), reg(35, 24, 15.6, "#e8ebef"), bevel((88, 11.4, 212.6, 36.6), "#e3e6ea", "gothic"), g(state(250, 9.6, 30, "#000000"), 1, 1.2, 1, opacity=.5), state(250, 9.6, 30, "#e3e6ea"))
    num(k, 8, 155.1, 51, "#d7dde4")
    k.over(estd(109, 188.4, 137.6, 10.8, PRINT, "1836"))


@tx("Carbon Fiber")
def carbon(k):
    sheet(k)
    k.add(inside(k, twill(k, 7.5, 122) + rect(0, 120.4, 300, 30, SILVER)), head((83.4, 13.6, 215.4, 32), "#e8ecf0", "square"))
    num(k, 8, 155.1, 51, "#d7dde4")


@tx("Come And Take It Flag")
def come_and_take_it(k):
    sheet(k)
    b = "#1c1b1d"
    bands(k, (0, 39, b), (120, 150, b))
    curl = pen("90,19.6 82,17.6 75,20.4 70.6,26 72.4,31 76.4,30.4 76.6,27.6", PRINT, .8) + pen("91,22.8 84,20.2 78,21 73.4,24.4", PRINT, .9) + pen("91,26 85,23.4 80,24", PRINT, .7)
    k.add(head((95.6, 14.4, 199.6, 31.6), PRINT, "slab"), g(curl, 4, -4), f'<g transform="translate(291.2 -4) scale(-1 1)">{curl}</g>')
    k.add(path("M8.8 56C36 47.6 68 47.6 96 56V109.4C68 104 36 104 8.8 109.4Z", "none", stroke="#3a3c40", sw=.8), reg(52, 64, 7.6, b), circle(25, 82.6, 2.4, b), path("M26 81.4H29V83.8H26Z", b),
          blob("28.4,82.6 29.6,78 33,76.6! 36,76.6! 76,79! 79.6,78.6! 79.6,87.4! 76,86.8! 36,88.6! 33,88.4! 29.6,87", b), ellipse(79.8, 83, 2.6, 4.6, b), ellipse(80.2, 83, 1.5, 3.4, SILVER), words("COME AND TAKE IT", 13.4, 90.6, 104 - 1.6, 7.4, b, "light"))
    num(k, 6, 188, 51, "#000000")
    k.over(words("COME AND TAKE IT", 87.3, 212.7, 137, 11.7, PRINT, "slab", stroke=PRINT, sw=.5))


@tx("Deep in the Heart Flag")
def deep_in_the_heart(k):
    sheet(k)
    n = "#06234d"
    bands(k, (36.4, 122.6, n))
    k.add(head((95, 12.6, 202, 30.6), n, "slab"), state(254, 11.4, 25.4, n), lettered_star(38, 79, 27.4, PRINT, 15.4, PRINT, .72))
    num(k, 7, 184.4, 51, PRINT)
    k.over(words("DEEP IN THE HEART", 79, 221, 137.4, 8, n, "sans"))


def rattler(y, d):
    """The Gadsden flag's rattlesnake in three coils, jaws open to the left, drawn at plate size."""
    rnd = random.Random(6)

    def ring(cx, cy, rx, ry):
        return [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(0, 361, 5)]

    def curve(pts):
        """Points along a smooth line through the way points."""
        p = [tuple(map(float, q.split(","))) for q in pts.split()]
        p = [p[0]] + p + [p[-1]]
        out = []
        for a, b, c, e in zip(p, p[1:], p[2:], p[3:]):
            for i in range(8):
                t = i / 8
                out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - e[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + e[j]) * t ** 3) for j in (0, 1)))
        return out + [p[-1]]

    def skin(pts, w0, w1):
        """A black body with yellow edges and staggered yellow scales, w0 wide at the start and w1 at the end."""
        run, acc = [0], 0
        for a, b in zip(pts, pts[1:]):
            acc += math.dist(a, b)
            run.append(acc)

        def at(q):
            i = max(1, next((j for j, v in enumerate(run) if v >= q), len(run) - 1))
            a, b = pts[i - 1], pts[i]
            t = (q - run[i - 1]) / ((run[i] - run[i - 1]) or 1)
            h = math.dist(a, b) or 1
            return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, (b[0] - a[0]) / h, (b[1] - a[1]) / h
        left, right = [], []
        for i in range(0, 41):
            q = acc * i / 40
            x, v, dx, dy = at(q)
            h = (w0 + (w1 - w0) * i / 40) / 2
            left.append(f"{x - dy * h:.1f} {v + dx * h:.1f}")
            right.append(f"{x + dy * h:.1f} {v - dx * h:.1f}")
        o = path("M" + "L".join(left + right[::-1]) + "Z", d, stroke=d, sw=.8, join="round")
        n = max(2, round(acc / 5.4))
        tri, spots = "", ""
        for i in range(n):
            for side, off in ((1, .25), (-1, .75)):
                q = acc * (i + off) / n
                h = (w0 + (w1 - w0) * q / acc) / 2 - .5
                x, v, dx, dy = at(q)
                f = lambda a, b: f"{x + dx * a - dy * b * side:.1f} {v + dy * a + dx * b * side:.1f}"
                u, z = rnd.uniform(1.5, 2.5), rnd.uniform(-.5, .35)
                tri += f"M{f(-u, h)}L{f(u * .9, h)}Q{f(u * .5, h * .5)} {f(rnd.uniform(-.8, 1.2), h * z)}Q{f(-u * .6, h * .4)} {f(-u, h)}Z"
                spots += circle(*(round(float(t), 1) for t in f(rnd.uniform(-.7, .7), h * .66).split()), .42, d)
        return o + path(tri, y) + spots
    o = skin(curve("57,96 63,103 71,106.6 79,105.6"), 7.6, 4.6)
    o += path("M78 107.6L88 101.4C89.8 100.4 89.4 97 87.4 97.6L77 103.4Z", y, stroke=d, sw=.9, join="round") + path("M80 102.4L82 105.6M82.6 101L84.6 104.2M85 99.6L87 102.4", "none", stroke=d, sw=.8)
    o += skin(ring(39.6, 97.4, 21.6, 9.6), 9.6, 9.6) + skin(ring(41, 80.4, 17, 7.6), 8.6, 8.6) + skin(curve("34,42.6 41,42.8 48.4,45.4 53.4,51 55.6,58 57,66 60.6,74 62.4,83 61.6,92"), 4.4, 9) + skin(ring(41.4, 66, 13, 5.8), 7.4, 7.4)
    o += blob("36,40.4! 31,37.6 27.4,37.4 24.6,36! 21.8,35 21,37! 22.4,39.6 24.6,41.4! 23,43.6 21.8,45.2! 23.6,46.6 27,45.4 30,44.8 36,45!", y, stroke=d, sw=1.1, join="round") + pen("21.6,38.4 24.4,41.6 28,42", d, .9)
    return o + path("M22.4 38.6L22.6 40.6M22.8 44.6L23.4 43", "none", stroke=d, sw=.7) + circle(27.4, 39.4, .9, d) + pen("23.4,42.6 18.6,43.4 13.6,42.6", d, .7) + pen("18.6,43.4 14.4,45.2", d, .6) + path("M30 39.4L34 41.6M31 43L35 43.4", "none", stroke=d, sw=.8)


@tx("Don't Tread on Me Flag")
def dont_tread(k):
    y, d, gr = "#d9c804", "#17150f", "#2f5c2c"
    sheet(k, y)
    grass = "".join(f"M{x} {110 + (x * 7) % 5}l-1.6 -7l3.4 5l1.6 -8l1.4 8l3.4 -5l-1.4 7Z" for x in range(12, 84, 5))
    k.add(inside(k, path("M4 106C26 103 60 104 90 109L80 113C52 113 34 117 4 114Z", gr) + path("M24 102l3 -4l3 3l4 -4l3 3l5 -3l3 3l5 -2l2 3l2 3H24Z", gr) + path(grass, gr) + rattler(y, d) + path("M14 112l2 -4l2 3l3 -4l1 4l4 -3l1 4l5 -3l1 4l5 -3l2 3l5 -3l1 4l5 -4l2 4l5 -4l1 5C50 118 30 118 14 112Z", gr)))
    k.add(head((98, 13.6, 203.3, 33.7), d), flag_map(k, 252.4, 11.6, 28))
    num(k, 6, 184.4, 51, "#000000")
    k.over(words("DON’T TREAD ON ME", 76, 224, 135.6, 10.6, d, "roman"))


@tx("Love Heart Black")
def love_heart(k):
    sheet(k)
    bands(k, (0, 122.4, "#020203"))
    k.add(head((78.4, 14, 224, 41), PRINT, "square"), state(251, 12.7, 30.6, PRINT), path("M32.4 102.6C26 95 14 87 13.6 78C13.4 68.6 26 65.6 32.4 74.6C39 65.6 51.4 68.6 51.2 78C51 87 39 95 32.4 102.6Z", "#d02228"))
    num(k, 7, 167.5, 52.8, "#ecf1f5")


def wildflowers(seed, y0=108):
    """A crowded strip of bluebonnets, paintbrush, poppies and phlox along the bottom."""
    rnd = random.Random(seed)
    o = path("M4 126C40 122 90 127 150 123C210 127 260 122 296 126V146H4Z", "#2e3b86")
    o += "".join(circle(round(rnd.uniform(6, 294), 1), round(rnd.uniform(125, 143), 1), round(rnd.uniform(.5, 1.5), 1), rnd.choice(("#4a5cc4", "#3546ac", "#dfe4f6", "#5d7f58", "#26306f", "#6f80d8"))) for _ in range(620))

    def bonnet(x, y):
        q = path(f"M{x} {y - 1}L{x + 1.3:.1f} {y + 3:.1f} {x + .9:.1f} {y + 7:.1f}H{x - .9:.1f}L{x - 1.3:.1f} {y + 3:.1f}Z", "#d3cf62") + path(f"M{x} {y + 5}V146", "none", stroke="#6f8f52", sw=.7)
        for i in range(8):
            w, v = 1.5 + i * .42, y + 4.6 + i * 2.2
            c = ("#c4cbe6", "#8f9bd2", "#6070c4", "#4456b6", "#3a4bab", "#3445a2", "#3445a2", "#2f3f98")[i]
            for sg in (-1, 1):
                q += path(f"M{x:.1f} {v + 1:.1f}Q{x + sg * w * .7:.1f} {v - 2.2:.1f} {x + sg * w * 1.25:.1f} {v - 1.4:.1f}Q{x + sg * w * 1.3:.1f} {v + 1.2:.1f} {x:.1f} {v + 1:.1f}Z", c)
            q += circle(round(x + (-.5, .6)[i % 2] * w * .6, 1), round(v, 1), .6, "#f1f3fb")
        return q

    def brush(x, y):
        c = rnd.choice(("#cf3028", "#d8422c", "#c42a30"))
        q = ""
        for i in range(5):
            v, w = y + 2.6 * i, 1.6 + i * .8
            for a in (-w, -w * .4, w * .4, w):
                q += path(f"M{x:.1f} {v + 5:.1f}Q{x + a * .9:.1f} {v + 3:.1f} {x + a * 1.1:.1f} {v - 1.6 + abs(a) * .35:.1f}Q{x + a * .3:.1f} {v + 1.6:.1f} {x:.1f} {v + 5:.1f}Z", c)
        return q

    def bloom(x, y, c, dk, r, n=5):
        q = ""
        for i in range(n):
            t = 360 * i / n + x * 17
            q += g(path(f"M0 0C{-r * .62:.1f} {-r * .3:.1f} {-r * .6:.1f} {-r:.1f} {-r * .1:.1f} {-r * .92:.1f}C{r * .5:.1f} {-r * 1.05:.1f} {r * .66:.1f} {-r * .4:.1f} 0 0Z", c, stroke=dk, sw=.3) + path(f"M0 0L0 {-r * .6:.1f}", "none", stroke=dk, sw=.4), x, y, rotate=round(t % 360))
        return q + circle(x, y, round(r * .17, 1), dk)

    def cup(x, y, c, dk):
        return (path(f"M{x - 4} {y - 3}C{x - 5} {y + 3} {x - 2} {y + 6} {x} {y + 6}C{x + 2} {y + 6} {x + 5} {y + 3} {x + 4} {y - 3}L{x + 2.2} {y - 1.6}L{x + .4} {y - 4.4}L{x - 1.6} {y - 1.8}Z", c, stroke=dk, sw=.4) + path(f"M{x - 1.6} {y - 1.8}Q{x - 2} {y + 3} {x} {y + 6}M{x + 2.2} {y - 1.6}Q{x + 2} {y + 3} {x} {y + 6}", "none", stroke=dk, sw=.4))
    kinds = [(rnd.uniform(y0, 116), "b", x + rnd.uniform(-2, 2)) for x in range(10, 296, 8)] + [(rnd.uniform(117, 126), "b", x + rnd.uniform(-2, 2)) for x in range(8, 296, 7)]
    kinds += [(rnd.uniform(113, 128), "r", x + rnd.uniform(-6, 6)) for x in range(20, 292, 21)] + [(rnd.uniform(118, 138), "f", x + rnd.uniform(-4, 4)) for x in range(12, 294, 13)]
    kinds += [(rnd.uniform(114, 130), "c", x + rnd.uniform(-8, 8)) for x in range(26, 290, 38)] + [(rnd.uniform(115, 124), "p", x) for x in (72, 86, 146, 176, 207, 262)]
    for y, t, x in sorted(kinds):
        x, y = round(x, 1), round(y, 1)
        if t == "b":
            o += bonnet(x, y)
        elif t == "r":
            o += brush(x, y)
        elif t == "c":
            o += cup(x, y, "#f0cf34", "#b98a1a")
        elif t == "p":
            o += "".join(bloom(round(x + dx, 1), round(y + dy, 1), rnd.choice(("#a63fae", "#93329f", "#b757bd")), "#64207a", 3.7) for dx, dy in ((-4, 0), (3.4, -2), (0, 4), (6.4, 4), (-5.4, 6.4)))
        else:
            c, dk = rnd.choice((("#f0c42a", "#b07a16"), ("#ea7a2a", "#a83c18"), ("#e8602e", "#8f2c18"), ("#ee9ab4", "#c04a70"), ("#f2d048", "#b98a1a")))
            o += bloom(x, y, c, dk, round(rnd.uniform(3.4, 4.6), 1), rnd.choice((5, 6)))
    return o


@tx("Natural Texas")
def natural_texas(k):
    sheet(k, k.lin([(0, "#a9c6de"), (.6, "#c6d8e4"), (1, "#d6e2e8")]))
    k.add(inside(k, wildflowers(3)), words("TEXAS", 96.3, 201.3, 32.3, 18.4, "#131315", "sans", stroke="#131315", sw=.5), flag_map(k, 256.6, 11, 25.4))
    num(k, 8, 151.8, 45, "#000000")


@tx("New Texas")
def new_texas(k):
    b = "#0b4c94"
    sheet(k)
    k.add(inside(k, rect(0, 0, 146, 38.6, b) + rect(146, 0, 160, 38.6, "#d01e26")))
    k.add(facets(31, 22.4, 14, "#ecc85c", "#a97c22"), words("TEXAS", 88.6, 210, 34, 22, "#15151a", "sans", stroke="#15151a", sw=2.4), words("TEXAS", 88.6, 210, 34, 22, "#e6eaf0", "sans"), flag_map(k, 250, 10.4, 27, edge="#ffffff"))
    sky = ("M0 131.4C10 131 18 128.4 24 124.6C28 121.4 31 120 35 120.4C40 119.8 43 121.4 46 124.4C50 128 56 130.6 64 131.6C70 134 78 132.6 84 133.4C92 131.6 98 133.6 104 132.8H109.4L110.2 122.4L108.4 121.6V119.6L109.8 118.6H110.6V114H111V118.6H111.8L113.2 119.6V121.6L111.4 122.4"
           "L112.2 133H120V131.6H124V130.4H127V128H132V130H134V134H137V125.6L137.6 123.6A2.5 2.5 0 1 1 139.4 123.6L140 125.6V136H142V133H145V131.6H147V128.6L149 126L150.6 124.4L152.4 126.6L154 129V133H157.4V131H158.8V116.6H162.4V129.6H164.4V123H166.6V121.4H167.4V119.6H168V121.4H169V123H171V125.6H175V128.6H179V130H182V127.4L186 126V130.4H190"
           "V127H192.4V123.4H197V128.6H199.4V127H203V125H209V127.6H213V130.6H217V128H221V122.4L222.8 119.6L224.6 119.4L226.6 122.6V131H229.4V121L231 118.6L238 116.6V131H243.6V129.4L245.6 124.6H247V121.4H249V118.8H250.4V117.4H255V118.8H256.4V121.4H258.6V124.6H260.6V127.6L262 130H267.6V124.4L274 120.6L280 123.6V132.6H283V130L288 129.4L292 131.6V150H0Z")
    k.add(inside(k, path(sky, b)))
    num(k, 8, 148.1, 48.6, "#000000", h=58)
    k.over(lab(192, 138, "The Lone Star State", 9.6, "#eef1f6", 64, "'Brush Script MT','Snell Roundhand',cursive", "400"))


def sunflower(cx, cy, r, core):
    """A sunflower with ragged, pointed petals round a black seed head."""
    rnd = random.Random(12)
    o = ""
    for ring, n, c, dk in ((1.0, 21, "#e39a1c", "#b86a12"), (.9, 20, "#f0b024", "#cf8416"), (.76, 19, "#f7c236", "#d8901a")):
        for i in range(n):
            a = 360 * i / n + rnd.uniform(-6, 6) + ring * 40
            L = r * ring * rnd.uniform(.84, 1.08)
            w, b = r * rnd.uniform(.105, .15), rnd.uniform(-3, 3)
            o += g(path(f"M{-w * .8:.1f} {-core * .8:.1f}C{-w * 1.5:.1f} {-L * .62:.1f} {-w * .8 + b * .4:.1f} {-L * .8:.1f} {b:.1f} {-L:.1f}C{w * .5 + b * .6:.1f} {-L * .8:.1f} {w * 1.5:.1f} {-L * .62:.1f} {w * .8:.1f} {-core * .8:.1f}Z", c)
                   + path(f"M0 {-core * .9:.1f}Q{b * .1:.1f} {-L * .6:.1f} {b * .7:.1f} {-L * .86:.1f}", "none", stroke=dk, sw=.6, opacity=.7), cx, cy, rotate=round(a, 1))
    fuzz = "".join(f"M{cx + core * .86 * math.cos(t):.1f} {cy + core * .86 * math.sin(t):.1f}L{cx + core * q * math.cos(t):.1f} {cy + core * q * math.sin(t):.1f}" for t, q in ((2 * math.pi * i / 90, rnd.uniform(1, 1.1)) for i in range(140)))
    o += path(fuzz, "none", stroke="#17100a", sw=.6) + circle(cx, cy, core, "#140e09") + circle(cx, cy, core * .56, "#17281b") + circle(cx, cy, core * .34, "#0f1a12")
    for i in range(110):
        a, q = i * 2.39996, core * math.sqrt((i + .5) / 110)
        o += circle(round(cx + q * math.cos(a), 1), round(cy + q * math.sin(a), 1), .45, "#4a3320" if q > core * .58 else "#2f4a34", opacity=.8)
    return o


@tx("Sunflower")
def sunflower_plate(k):
    y = "#d6bc34"
    sheet(k)
    bands(k, (0, 41, y), (41, 122, "#1a1819"), (122, 150, y))
    k.add(sunflower(49.6, 81, 37.4, 16.6), head((90, 14.6, 209, 33.6), "#161415", "slab"))
    num(k, 6, 184.4, 51, PRINT)
    k.over(words("Sunshine", 113, 187, 137.4, 12, "#161415", "hand", style="italic", weight="400"))


def shuttle():
    """The space shuttle gliding to the right, about 42 x 20."""
    d = "#2a2a3a"
    return (blob("2,15! 5,12.6! 4,5! 7,3! 15,9.4! 30,8.4 38,9 41.4,12 38,15 28,17! 14,20! 3,19.4!", "#f3f5f8", stroke=d, sw=.7, join="round") + path("M14 15.4L28 15.2L18 19.4L5 19Z", d) + path("M28 16.8C34 16.4 38 15.4 40.6 13L41.4 12C38 13.6 33 14.6 28 15.2Z", d)
            + path("M33.4 9.6H37L38.4 11H34Z", d) + path("M16 10.6H30V14H16Z", "#e05a4c", opacity=.75) + path("M16 11.6H30M16 13H30", "none", stroke="#f3f5f8", sw=.5) + rect(29.4, 10.4, 3.2, 2, "#24408c"))


def cowboy_ride(c):
    """A rider in a hat walking a horse to the left, 34 x 29."""
    return (blob("1,11! 3,7 6,5! 7,2.6! 8.4,5! 12,9 15,12 22,12.4 27,12 30,14 33,18 31.6,24! 30.4,18! 29.6,17! 28.6,20 30,24 29.4,29! 27.4,29! 27.6,24.6 25,20! 24.6,24 22.8,29! 20.8,29! 22,24 21.6,19.6! 17,20 14.4,20! 14.6,24 15.8,29! 13.8,29! 12.4,24 11.6,20! 10,22 8.6,24! 9.4,27.4! 7.4,27.6! 6.6,23.4 9,18! 8,13! 5,11.6! 2.4,13.2!", c)
            + blob("15.4,13! 15,7 16,4.6 18,4! 20.4,5 21.4,9 21.2,13.4! 21,16 19.4,20 19,22.6! 16.4,22.4! 17,18!", c) + blob("16,4.6! 16,2.6! 13.6,2.6! 15.4,1.4 16,-1.2 18,-1! 20,-1.2 20.4,1.4 22.6,2.4! 20.2,3! 20,4.6!", c) + pen("16,7 13,9.6 10,9.8", c, 1.5))


def derrick(x, base, h, w, c):
    """A small lattice oil derrick."""
    top = w * .24
    o, prev = path(f"M{x - w / 2} {base}L{x - top / 2:.1f} {base - h}H{x + top / 2:.1f}L{x + w / 2} {base}", "none", stroke=c, sw=1.1), None
    for i in range(5):
        y, hw = base - h * i / 4.4, w / 2 - (w - top) / 2 * i / 4.4
        if prev:
            o += path(f"M{x - prev[1]:.1f} {prev[0]:.1f}L{x + hw:.1f} {y:.1f}H{x - hw:.1f}L{x + prev[1]:.1f} {prev[0]:.1f}", "none", stroke=c, sw=.7)
        prev = (y, hw)
    return o + path(f"M{x - top} {base - h}H{x + top}M{x - top * .6:.1f} {base - h - 2}H{x + top * .6:.1f}M{x} {base - h}V{base - h - 3}", "none", stroke=c, sw=1)


def cactus(x, y, s, c, seed, tall=9, lo=-14):
    """A clump of yucca: a trunk hidden under a fan of upright spikes."""
    rnd = random.Random(seed)
    d = ""
    for row in range(3):
        for a in range(lo, 181 - lo, 11):
            t, n = math.radians(a + row * 4), rnd.uniform(.86, 1.1) * tall * .62
            d += f"M0 {-3 - row * tall * .28:.1f}L{n * .82 * math.cos(t):.1f} {-3 - row * tall * .3 - n * abs(math.sin(t)) - .6:.1f}"
    return g(path(d, "none", stroke=c, sw=1) + ellipse(0, -3 - tall * .3, tall * .36, tall * .46, c) + path("M-2 -4L-2.4 1H2.4L2 -4Z", c), x, y, s)


@tx("Texas 2000")
def texas_2000(k):
    n, r = "#00376e", "#d02028"
    sheet(k, k.lin([(0, "#44569e"), (.12, "#7382b8"), (.26, "#d3dbe8"), (.3, SILVER), (1, SILVER)]))
    stars = ((17, 11), (22, 13.4), (28, 10.6), (34, 13), (41, 10.6), (47, 13.4), (52, 11), (24, 18), (44, 18), (62, 15), (57, 21), (82, 14), (84, 26), (207, 12), (214, 22), (222, 13), (229, 25), (238, 11.6), (241, 22), (247, 14), (288, 12), (287, 24))
    k.add(*(star(x, y, 1.9 if x < 58 else 1.3, "#f4f6fb", .42) for x, y in stars), g(shuttle(), 12, 12.4, .88), path("M71 11C79 14 79 27 66 30.6C76 33 82.6 24 79.4 17C78 13.6 75 11.4 71 11Z", "#f4f6fb"))
    k.add(head((97, 10.6, 204.6, 34), r, "slab", stroke="#1b1420", sw=1.7), flag_map(k, 253, 10, 26))
    k.add(inside(k, path("M0 114.4C12 115.6 24 116.4 34 113.6C38 111.6 44 109.6 48 110C52 110.6 54 113.4 58 113.2L64 113C68 116 74 119.4 80 119C84 118.4 86 119 88 119.4H100C106 123.6 116 124.4 124 127.6C128 129.6 132 130.8 136 130.8H142C146 130.4 148 131 150 131.2H300V150H0Z", n)))
    k.add(path("M86 121" + "".join(f"L{87 + i * 1.3:.1f} {117.4 - 4.4 * math.sin(math.pi * (i + 1) / 12):.1f}L{87.7 + i * 1.3:.1f} {119.4 - 3 * math.sin(math.pi * (i + 1) / 12):.1f}" for i in range(11)) + "L102 122Z", n), g(cowboy_ride(n), 147.6, 109.4, .76), cactus(203.6, 131, .82, n, 5, 14), cactus(254, 131, .62, n, 7), derrick(277.6, 131.4, 14, 6.4, n), derrick(287, 131.4, 22.6, 7.6, n))
    num(k, 8, 148.1, 43.8, n, h=56)
    k.over(track("THE LONE STAR STATE", 90.6, 217.4, 139.2, 5.4, "#e8ecf2", "sans", .72))


@tx("Texas 4 Ever")
def texas_4ever(k):
    b, r = "#04407f", "#c0142e"
    sheet(k)
    k.add(inside(k, rect(0, 0, 300, 38.8, b) + rect(0, 38.8, 150, 120, r)), head((82.6, 13.6, 217.4, 31.4), PRINT, "western"))
    c = "KW5D72"
    num(k, 3, 78.3, 52.2, PRINT, chars=c[:3])
    num(k, 3, 220, 52.2, b, chars=c[3:])
    k.over(wide("TEXAS", 90, 144.6, 137.2, 6.8, PRINT, 1.7), wide("4EVER", 154.4, 209.6, 137.2, 6.8, b, 1.7))


def barbed(points, c, seed=1):
    """Two twisted strands along the way points, with a barb at each twist."""
    pts, o = [tuple(map(float, p.split(","))) for p in points.split()], ""
    fine = []
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        n = max(2, int(math.hypot(xb - xa, yb - ya) / 2.2))
        fine += [(xa + (xb - xa) * i / n, ya + (yb - ya) * i / n, (yb - ya), (xb - xa)) for i in range(n)]
    fine.append((*pts[-1], pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0]))
    for ph in (0, math.pi):
        q = []
        for i, (x, y, dy, dx) in enumerate(fine):
            h = math.hypot(dx, dy)
            m = .85 * math.sin(i * .62 + ph)
            q.append(f"{x - dy / h * m:.1f},{y + dx / h * m:.1f}")
        o += pen(" ".join(q), c, .7)
    for i in range(6, len(fine) - 3, 10):
        x, y, dy, dx = fine[i]
        a = math.degrees(math.atan2(dy, dx))
        o += g(path("M-2 -2.4L-.4 0L.6 2.6M-.2 -2.7L.8 0L2.6 2.2", "none", stroke=c, sw=.6, join="round") + path("M-.8 0H1.2", "none", stroke=c, sw=1.7), round(x, 1), round(y, 1), rotate=round(a))
    return o


def wire_plate(design, fill, ink, foot, digits, box, base):
    @tx(design)
    def paint(k):
        sheet(k)
        if fill:
            bands(k, (0, 122.4, fill))
        side = "96,23 84,20 70,25 58,25 44,21.4 30,19.6 19,21.6 17,32 18.6,44 24,56 20,68 17,80 21,94 18.6,108 20,121"
        turn = "20,121 24,134 35,131.6 48,128 60,132 71,134"
        a, b = barbed(side, ink), barbed(turn, foot)
        k.add(a, b, f'<g transform="translate(300 0) scale(-1 1)">{a}{b}</g>', head(box, ink, "slab"))
        num(k, 7, 148.1, 48.6, digits)
        k.over(words("ALL HAIL THE MIGHTY STATE", 76.6, 226.6, base, 10.6, foot, "slab", stroke=foot, sw=.6))


wire_plate("Texas Barbed Wire - Black", "#141317", PRINT, "#141317", PRINT, (102, 15, 200, 34), 137)
wire_plate("Texas Barbed Wire - White", None, "#141317", "#141317", "#000000", (101, 14, 199.6, 31), 133.8)


def year_plate(design, c, title, dy=0):
    """1836 plates: colour from the header to the bottom, with a tab cut out for EST 1836."""
    @tx(design)
    def paint(k):
        sheet(k)
        k.add(inside(k, path("M0 35.6H300V150H207L186.6 119.6Q185.6 118 183.6 118H97.4Q95.4 118 94.4 119.6L79 141L74 150H0Z", c)))
        k.add(reg(24, 22, 12, c), head(title, c, "western"), state(260.6, 10.6 + dy, 22.6, c))
        num(k, 8, 150, 51, PRINT)
        k.over(estd(107, 184.6, 133, 10.2, c, "1836"))


year_plate("Texas Black 1836", "#1b191a", (79.6, 14.6, 213, 32))
year_plate("Texas Blue 1836", "#01417f", (80, 14.6, 214, 32))
year_plate("Texas Pink 1836", "#c8017e", (80, 14.6, 214, 31.6))
year_plate("Texas Red 1836", "#c01832", (80, 14.6, 214, 32))


@tx("Texas Silver 1836")
def silver_1836(k):
    sheet(k)
    bands(k, (0, 35.4, "#121214"), (35.4, 150, k.lin([(0, "#c3c7cd"), (.6, "#bbc0c7"), (1, "#a9aeb6")])))
    k.add(reg(24, 22, 11.4, GREY), head((81, 13.6, 213.6, 30.4), GREY, "western"), state(259, 10.6, 24, GREY))
    num(k, 8, 150, 48.6, "#000000")
    k.over(estd(108, 184.6, 132.4, 9.4, "#141416", "1836"))


@tx("Texas White 1836")
def white_1836(k):
    b, r = "#01417f", "#cf1f28"
    sheet(k)
    bands(k, (0, 39.6, b))
    k.add(inside(k, path("M0 117H98L78 150H0Z", r) + path("M202 117H300V150H224Z", r)))
    k.add(reg(24, 23.4, 12.6, r, stroke="#eef1f6", sw=1.4), head((82, 14, 216, 31), PRINT, "western"), state(260, 11, 24.6, r, stroke="#eef1f6", sw=5))
    num(k, 8, 150, 48.6, "#1a407d")
    k.over(estd(109, 186.6, 135, 10.2, b, "1836"))


def flame(c, hole):
    return blob("8,29! 1,25 -1,18 2,12! 4,15 5,16! 4,8 8,3 9.6,0! 9.6,5 14,9 15.6,14! 16.6,13 16.4,11! 19,17 18,25 11,29!", c) + blob("8.4,29! 5,25 6,20 9.4,15! 10,19 13.6,21 12,26 10,29!", hole)


def pumpjack(c):
    """A pumpjack shaped like a capital A, 24 x 22."""
    return (path("M1 21H23M5 21L11.4 4.6L17 21M7.6 15H14.8", "none", stroke=c, sw=2.4) + path("M2.6 8.4L18 1.8", "none", stroke=c, sw=2.6) + path("M17 -1.4C21 -.6 23 3 22.6 7L19.6 7C19.6 4.4 18.6 3 16.4 2.4Z", c)
            + line(21, 7, 21, 21, c, .8) + circle(3.6, 12.6, 2.2, c) + line(3.2, 8, 3.6, 13, c, 1.4))


@tx("Texas Oil and Gas")
def oil_and_gas(k):
    b = "#141317"
    sheet(k)
    c = "#dfe4ea"
    tower = (rect(14.8, 16, 3.4, 6, c) + rect(6, 20, 19, 9, c) + path("M20 20H25.2L41 122.6H35.4L21 29Z", c) + rect(14.8, 28, 3.2, 95, c) + path("M9 29H11.4L9 41H6Z", c) + rect(4, 37.6, 28, 4, c) + rect(4, 63, 24, 3.4, c) + rect(4, 91, 38.4, 4.2, c)
             + path("M25 44L4 62M4 45L28 62.6M26.6 66.6L4 90M4 68L31.6 90M31.4 95.6L4 116M4 97L36.6 121", "none", stroke=c, sw=2.4))
    k.add(inside(k, rect(0, 0, 300, 122, b) + tower))
    k.add(head((83.3, 14.3, 214.7, 31.7), PRINT, "square"), g(flame(PRINT, b), 257.4, 9.6))
    num(k, 7, 167.5, 49.8, "#ecf1f5")
    k.over(words("OIL", 98, 118, 138.6, 11.4, "#1c1b1d", "narrow"), g(pumpjack("#1c1b1d"), 122.4, 115.2, 1.12), words("ND", 150, 168, 138.6, 11.4, "#1c1b1d", "narrow"), words("GAS", 176.4, 201.4, 138.6, 11.4, "#1c1b1d", "narrow"))


@tx("Texas Pride")
def texas_pride(k):
    b, r = "#04508c", "#c8223a"
    sheet(k)
    k.add(inside(k, rect(0, 0, 80, 56.6, b) + rect(43.6, 56.6, 36.4, 100, r) + rect(0, 56.6, 43.6, 100, "#dfe5ec")), reg(43, 31.4, 15.8, "#eef1f6", rot=0), head((88.6, 13.6, 217, 30.6), b, "western"))
    num(k, 6, 184.4, 51, "#1a407d")
    k.over(wide("TEXAS PRIDE", 91.6, 205, 136.6, 7.6, "#0c4682"))


@tx("Texas Tough")
def tough(k):
    sheet(k)
    ink = "#121214"
    k.add(inside(k, lozenges(k, 0, 150, "#dfe3e8", "#8b929a", k.lin([(0, "#b9c0c8"), (.5, "#b0b7bf"), (1, "#a9b0b8")]))), head((82.6, 13.6, 214, 31), ink, "square"), state(249, 11.6, 22.6, ink))
    num(k, 8, 148.1, 51, "#000000")
    k.over(wide("TEXAS TOUGH", 81, 218, 136, 7.6, ink))


@tx("Texas Tough Black")
def tough_black(k):
    sheet(k)
    ink = "#121214"
    k.add(inside(k, lozenges(k, 118, 150, "#f2f4f7", "#b4bbc3", SILVER) + clip(k, "M0 0H300V118.4H0Z", lozenges(k, 0, 120, "#6a6d72", "#0c0c0e", k.lin([(0, "#2a2b2e"), (1, "#212224")])))),
          reg(28, 21, 11, "#e8ebef"), head((82.6, 13.6, 214, 31), "#e8ebef", "square"), state(251, 11, 23, "#e8ebef"))
    num(k, 8, 155.1, 51, "#d7dde4")
    k.over(wide("TEXAS TOUGH", 81, 218, 136, 7.6, ink))


def bracket(x0=5.4, y0=7, c=0):
    """The vintage label outline: bracketed corners and a point on every side."""
    q = ("M150 7C149 11 146 15.4 140 16.8C120 21 92 10.6 60 7.4C42 5.6 24 9 21.6 22.6C11.6 23.6 6.4 32 7.4 42C8.6 52 14 58 13.4 66C13 70 10.4 74 5.4 75")
    pts = re.findall(r"-?[\d.]+", q)
    top = [(float(a), float(b)) for a, b in zip(pts[::2], pts[1::2])]
    seq = list(top)
    seq += [(x, 150 - y) for x, y in reversed(top[:-1])]
    seq += [(300 - x, 150 - y) for x, y in top[1:]]
    seq += [(300 - x, y) for x, y in reversed(top[:-1])]
    return f"M{seq[0][0]} {seq[0][1]}" + "".join("C" + " ".join(f"{x:g} {y:g}" for x, y in seq[i:i + 3]) for i in range(1, len(seq) - 1, 3)) + "Z"


def shrink(body, sx, sy):
    return f'<g transform="translate({150 * (1 - sx):.2f} {75 * (1 - sy):.2f}) scale({sx} {sy})">{body}</g>'


def vintage(design, fill, digits=PRINT, title=(107, 21.6, 206, 40.4), white=False, y=51):
    @tx(design)
    def paint(k):
        d = bracket()
        ink = PRINT
        if white:
            sheet(k, fill)
            k.add(shrink(path(d, SILVER), .97, .955), shrink(path(d, "none", stroke=fill, sw=2.2), .945, .92))
            ink = fill
        else:
            sheet(k)
            k.add(path(d, fill), shrink(path(d, "none", stroke="#dde3ea", sw=1.8), .975, .95))
        k.add(track("TEXAS", title[0], title[2], title[3], title[3] - title[1], ink, "narrow", .6))
        num(k, 7, 148.1, y, digits)
        k.over(estd(*((116.6, 180.6, 127.6, 5.8) if not white else (118, 178, 124.6, 5.4)), ink, "1845", 13.4 if not white else 12.6))


vintage("Texas Vintage Black", "#18171c", title=(90.6, 22, 205.6, 40.6))
vintage("Texas Vintage Blue", "#16284e", title=(90.6, 22, 205.6, 40.6))
vintage("Texas Vintage Pink", "#d01c87", title=(90.6, 21.6, 205.6, 40.2))
vintage("Texas Vintage White", "#141318", "#000000", (95.6, 23, 204, 41), True, 47.4)


@tx("USA Pride")
def usa_pride(k):
    r, b = "#b5202f", "#2a3666"
    sheet(k)
    w = 70.6 / 13
    k.add(inside(k, "".join(rect(round(10.4 + w * i, 2), 0, round(w, 2), 150, r if i % 2 == 0 else "#e6ebf2") for i in range(13)) + rect(10.4, 0, round(w * 7, 2), 60.6, b)
                 + "".join(reg(round(13.4 + 6.4 * i + (0 if j % 2 == 0 else 3.2), 1), round(11.6 + 5.4 * j, 1), 2.1, "#f0f3f8") for j in range(9) for i in range(6 if j % 2 == 0 else 5)), (8, 7.5, 292, 142.5)))
    k.add(head((85.6, 14, 212, 30.6), b, "western"), flag_map(k, 250, 12.6, 25.6, b, b, r))
    num(k, 6, 184.4, 51, "#1a407d")
    k.over(wide("FREEDOM", 109.4, 190, 135.4, 7.6, b))


def yoke(design, white):
    @tx(design)
    def paint(k):
        b = "#1a191e"
        sheet(k)
        body = "M0 41C44 32.6 104 32 136 36.6C142 37.6 147 39.6 150 41.4C153 39.6 158 37.6 164 36.6C196 32 256 32.6 300 41"
        if white:
            k.add(inside(k, path(body + "V0H0Z", b)), rect(8.8, 8.3, 282.4, 133.4, "none", 8, stroke=b, sw=2))
        else:
            k.add(inside(k, path(body + "V150H0Z", b)), rect(8.8, 8.3, 282.4, 133.4, "none", 8, stroke=b, sw=2))
        ink = PRINT if white else b
        k.add(track("TEXAS", 92, 206, 29.4, 18.6, ink, "narrow", .6))
        num(k, 8, 148.1, 51, "#000000" if white else PRINT)
        k.over(estd(82, 220, 137, 12, b if white else PRINT, "1845", 23))


yoke("Western Yoke - Black", False)
yoke("Western Yoke White", True)


def yellow_rose(k):
    """A full-blown yellow rose, seen from the front, cut off by the left edge."""
    a, c, d = "#f2d516", "#d99a18", "#cf6f22"
    down = k.lin([(0, a), (.6, "#eac517"), (1, c)])
    side = k.lin([(0, "#efcf16"), (.55, "#e2b016"), (1, "#d38a1c")], 1, 0, 0, 1)
    warm = k.lin([(0, "#eec51a"), (.5, "#dd9c1c"), (1, d)])
    deep = k.lin([(0, "#df9a20"), (1, "#d25a22")])
    gr = k.lin([(0, "#8fa05e"), (.5, "#5d7a3a"), (1, "#3d5a2a")])

    def P(p, f, edge="#c48a16"):
        return blob(p, f, stroke=edge, sw=.35)
    o = blob("4,109! 12,101 20,102! 22,105 16,112 4,116!", "#a9b48a", stroke="#5f7a44", sw=.4) + blob("24,108! 24.4,114 25,123! 32,123! 34,116 36,108!", gr, stroke="#93a868", sw=.5) + blob("42,109! 47,114 55,117 62,118 72,118.6! 64,116.6 59,115 56,109 52,106!", gr, stroke="#93a868", sw=.5) + blob("22,123! 23,119 25,114! 26,123!", "#5d7a3a")
    o += P("0,52! 9,51.4 13,54.6! 17,48 21,44.6 24,43.4! 32,44.4 37,45.6 41,48.4! 48,48.6 56,48.2 59,50! 59,51.4! 62,53 64,59 66,61! 72,64.4 78,66.6 81,67! 82.4,72 82,76! 78,84 75,89 73,94! 74,96 74,100 73,104! 72,106.4 71,106.4! 66,103 63,100.6 61,100! 56,103 50,107 42,109.4! 34,109.8 28,109.4 24,108.6! 22,104 19,101! 16,104 13,104.6! 12,97 10,92 7,90 0,88!", side)
    o += P("22,99! 30,98 40,103 52,102 61,99.4! 54,105 44,109 34,109.4 25,108.4!", k.lin([(0, "#d6981c"), (1, "#c07a20")])) + P("29,98.4! 40,98.6 52,97.6 61,97.4! 58,101 46,104 38,103.6 32,102!", down)
    o += P("42,94! 52,93 62,88 71,82! 74,86 73,93! 68,97 58,97.6 49,98.2!", warm) + P("42,94.2! 48,94.4 54,93.4! 52,96 49,98.2!", deep, d)
    o += P("0,76! 8,80 14,82 20,86 28,94 38,97 48,98.4! 38,99 29,98.6! 24,96 18,100! 16,92 8,88 0,88!", k.lin([(0, "#efcf18"), (1, "#dba01a")]))
    o += P("12,56! 14,72 20,82 30,88 40,91 50,90 60,86 71,77 78,68! 76,80 66,88 54,92.4 41,94! 28,88 18,82 8,78 0,74! 0,54!", down)
    o += P("20,82! 30,84 40,86 50,87.4 58,87.4! 52,91 41,93 32,90!", warm) + P("44,89! 52,88.4 58,87.4! 54,90 47,91!", deep, d)
    o += P("13,55! 18,48 24,44! 34,45 41,49 52,49 59,51.4! 65,60 66,70 61,80 52,86 42,86 28,83.6 20,82! 14,74 12,64!", down)
    o += P("20,71! 24,77 30,80 40,81.6 50,80.6 55,75! 58,79 52,84.6 44,85.6 30,84 21,82.6!", warm) + P("48,84.6! 50,79 55.6,75! 56,79 52,82!", deep, d)
    o += P("22,60! 21,67 24,72! 30,77 38,79 47,78.4! 54,75 58,67 57,58 50,53 40,52 30,54!", down) + P("26,60! 21.4,64 22,70 26,73! 27,68 28.4,62!", deep, d)
    o += P("27,55! 25.6,58 28,61! 29,70 32,76 37,78.6 47,78! 52,74 54,66 52,60 46,56 38,54!", k.lin([(0, a), (1, "#e3ae18")])) + P("35,61! 37,57 42,54.6! 40,58 40,62!", c)
    o += P("31,65! 32,72 36,78 47,78! 51,72 50,65 46,62 38,62!", warm) + P("32,64! 36,62.4 43,62.6 48,64.6! 48.6,69 44,72.4 39,74! 34,70!", k.lin([(0, "#e8b41c"), (1, "#d6721f")])) + P("34,68! 38,66.6 43,68 44,70! 42,73 39.4,73.6! 36,71!", deep, d)
    o += pen("34,67.8 39,74.4 44,78.4", a, 1.5) + pen("40,74 45,71.6 49,66.6 48,63.4 43,61.4", a, 1.1) + pen("48,78.6 51.6,78.4 55.6,74.8", a, 1.6) + pen("47,78 49,73 50.6,68", c, .8)
    o += "".join(pen(p, "#f8e85a", w, opacity=.75) for p, w in (("22,46.6 30,46.4 38,49", 1.6), ("44,50.4 52,51 57,53", 1.2), ("15,59 14.6,68 18,76", 1.6), ("60,60 62,69 58,77", 1.8), ("43,92.6 54,91 64,86 71,79", 1.8), ("33,100.6 44,101 56,99.4", 1.6), ("69,66 75,69 79,71", 1.4), ("24,83.4 36,85 48,86.6 56,85", .9), ("6,81 14,85 22,92", 1.4)))
    return o


@tx("Yellow Rose of Texas")
def yellow_rose_plate(k):
    t = "#042f3a"
    sheet(k)
    k.add(inside(k, rect(0, 0, 300, 122.4, t) + clip(k, "M0 0H300V122.4H0Z", yellow_rose(k))), head((90.3, 13, 210, 32), PRINT, "square"))
    num(k, 6, 184.4, 51, PRINT)
    k.over(caps_line("YELLOW ROSE OF TEXAS", 82.6, 213.4, 136.6, 9, t, "roman", .78))
