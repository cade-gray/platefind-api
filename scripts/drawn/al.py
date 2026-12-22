"""Alabama specialty plates, drawn against the Alabama Department of Revenue's
plate gallery (revenue.alabama.gov/license-plates/<plate>), and the frame every
Alabama module shares.

The frame: ALABAMA across the top in light Times-style capitals, a black serial
in tall, thin, widely spaced dies over the right three quarters, the sponsor's
mark at the left, and somewhere a small heart (the state's "Heart of Dixie").
College and military plates add a coloured band across the top and bottom.

Serial convention for the whole state: the references print 000000. We print a
stable six-digit sample instead, from k.number(6), so call number(k) without
chars. Digits only, so it can't spell anything. The black "PLACE DECAL HERE"
box on older scans is where the date sticker goes; it is left out, like the
barcode, crop marks and faint AL security circles."""

import math

from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, hills, line,
                 path, pine, poly, rect, star, text, W)
import shapes as sh

AL = "Alabama"
INK = "#141414"


def al(design):
    return drawn(AL, design)


# ---------------------------------------------------------------- shared frame

def head(k, fill=INK, y=30, size=28.5, x=150, stroke=None, sw=None, family=OLDSERIF, weight="400"):
    """ALABAMA, about 145 wide and 19 tall, sitting on y."""
    k.head("ALABAMA", y, size, fill, family, weight, 0.2, x=x, stroke=stroke, sw=sw, fit=None)


# The embossed dies, as centre lines in a 30x70 cell.
_DIES = {
    "0": "M4 21 C4 9 8 4 15 4 C22 4 26 9 26 21 L26 49 C26 61 22 66 15 66 C8 66 4 61 4 49 Z",
    "1": "M7 15 C12 13 16 9 17.5 3 L17.5 70",
    "2": "M4 22 C4 9 8 4 15 4 C22 4 26 9 26 18 C26 27 22 33 16 41 C9 50 5 57 4.6 66 L30 66",
    "3": "M4 19 C4 9 8 4 15 4 C22 4 25.5 9 25.5 18 C25.5 27 21 32 12 32 C21 32 26 38 26 49 C26 61 22 66 15 66 C8 66 4 61 4 51",
    "4": "M22 70 L22 4 L20 4 L4 50 L30 50",
    "5": "M28 4 L7 4 L5.4 35 C8 30 11 28 15 28 C22 28 26 34 26 47 C26 60 22 66 15 66 C8 66 4 61 4 52",
    "6": "M26 18 C25.5 9 22 4 15 4 C8 4 4 9 4 21 L4 49 C4 61 8 66 15 66 C22 66 26 61 26 48 C26 36 22 30 15 30 C8 30 4 35 4 45",
    "7": "M1 4 L26 4 C23 24 13 40 12 70",
    "8": "M15 32 C8 32 5 27 5 18 C5 9 8 4 15 4 C22 4 25 9 25 18 C25 27 22 32 15 32 Z "
         "M15 32 C8 32 4 38 4 49 C4 61 8 66 15 66 C22 66 26 61 26 49 C26 38 22 32 15 32 Z",
    "9": "M4 52 C4.5 61 8 66 15 66 C22 66 26 61 26 49 L26 21 C26 9 22 4 15 4 C8 4 4 9 4 22 C4 34 8 40 15 40 C22 40 26 35 26 25",
}


def number(k, x0=67, x1=289, y=112, h=70, fill=INK, n=6, chars=None, sw=8.2):
    """The serial: n digits in Alabama's dies, first digit's left edge at x0,
    last digit's right edge at x1, standing on y, h tall. Drawn over k.add()
    layers and under k.over()/k.tag() ones."""
    chars = chars or k.number(n)
    s = h / 70
    pitch = (x1 - x0 - 30) / max(1, len(chars) - 1)
    out = ""
    for i, ch in enumerate(chars):
        out += g(path(_DIES[ch], "none"), round(x0 + i * pitch, 2), round(y - h, 2), 1, sy=round(s, 4) if s != 1 else None)
    k.top.insert(0, f'<g stroke="{fill}" stroke-width="{sw}" stroke-linejoin="round">{out}</g>')


def bands(k, top=None, bottom=None, y1=35, y2=118, trim=None, trim_w=1.8, gap=0):
    """Colour bands inside the rim: top from y=5 down to y1, bottom from y2 to
    y=145, each with rounded outer corners. `trim` adds a thin stripe on the
    inner edge of each band, `gap` units away from it."""
    if top:
        k.add(path(f"M5 {y1} L5 13 C5 8 8 5 13 5 L287 5 C292 5 295 8 295 13 L295 {y1} Z", top))
        if trim:
            k.add(rect(5, y1 + gap, 290, trim_w, trim))
    if bottom:
        k.add(path(f"M5 {y2} L295 {y2} L295 137 C295 142 292 145 287 145 L13 145 C8 145 5 142 5 137 Z", bottom))
        if trim:
            k.add(rect(5, y2 - gap - trim_w, 290, trim_w, trim))


_HEART = "M0 8.4 C-4 6 -11 1.6 -11 -3 C-11 -6.6 -8.4 -8.6 -5.4 -8.6 C-2.8 -8.6 -0.8 -7.4 0 -5.4 C0.8 -7.4 2.8 -8.6 5.4 -8.6 C8.4 -8.6 11 -6.6 11 -3 C11 1.6 4 6 0 8.4 Z"


def heart(x, y, s=1, c="#d8201c"):
    """The Heart of Dixie, plain: 22x17, centred on x, y. s=1 is the red heart
    at the bottom right of the white plates (about x=268, y=135)."""
    return g(path(_HEART, c), x, y, s)


def heart_outline(x, y, s=1, c="#ffffff", sw=1.4):
    return g(path(_HEART, "none", stroke=c, sw=sw, join="round"), x, y, s)


def dixie(x, y, s=1, c="#d8201c", ink="#ffffff", outline=None):
    """The heart lettered HEART / OF / DIXIE, about 27x23, centred on x, y.
    `outline` draws it as an outline in that colour with ink lettering."""
    shape = (path(_HEART, "#ffffff", stroke=outline, sw=1.1, join="round") if outline else path(_HEART, c))
    return (g(shape, x, y, round(1.25 * s, 3), sy=round(1.35 * s, 3)) +
            g(text(0, -4, "HEART", 5, ink, "800", SANS, sx=.95) + text(0, 0.4, "OF", 3.6, ink, "800", SANS) +
              text(0, 5, "DIXIE", 4.6, ink, "800", SANS, sx=.95), x, y, s))


def alabama_shape(x, y, s=1, fill=INK, stroke=None, sw=None):
    """The state's outline, 30 wide and 48 tall at s=1, from its top left corner."""
    return g(path("M2.3 .1 L24.1 .1 L27.6 21.3 L28.3 22.6 L29.3 26.8 L29.9 27.8 L28.7 29.2 L28.8 34.6 L28.3 37.2 L29.2 40 "
                  "L7.3 40 L7.4 41.4 L9 43.3 L8.6 44.9 L8 47.2 L4 47.6 L6.4 46.6 L4.9 45.5 L4.6 43.4 L3.7 42.5 L3.2 44.4 "
                  "L3 46.8 L1.4 46.2 L.6 46.4 L0 31.1 L3.1 1.1 Z", fill, stroke=stroke, sw=sw, join="round"), x, y, s)


def ribbon(x, y, s=1, c="#e2457a", sw=7):
    """An awareness ribbon: a loop on top, the two tails crossing below it, about 40x70."""
    return g(path("M-14 40 L8 -6 C14 -18 8 -28 0 -28 C-8 -28 -14 -18 -8 -6 L14 40", "none", stroke=c, sw=sw, join="round"), x, y, s)


def flag_waves(k, opacity=.35):
    """A faded stars-and-stripes flag rippling across the plate."""
    out = rect(0, 0, 110, 70, "#2e4fa8", opacity=opacity * .9)
    for i in range(12):
        out += star(12 + (i % 4) * 26, 14 + (i // 4) * 20, 6, "#ffffff", opacity=.9)
    for i in range(7):
        y = 8 + i * 22
        out += path(f"M{0 if i > 2 else 110} {y} C80 {y - 10} 160 {y + 12} 220 {y} C250 {y - 6} 280 {y + 4} 300 {y} "
                    f"L300 {y + 10} C280 {y + 14} 250 {y + 4} 220 {y + 10} C160 {y + 22} 80 {y} {0 if i > 2 else 110} {y + 10} Z",
                    "#d8303a", opacity)
    return out


@al("God Bless America")
def god_bless_america(k):
    k.face = "#f6f6f4"
    k.add(flag_waves(k, .28), rect(250, 12, 32, 13, "#1f2f8a"), text(266, 20.5, "PLACE DECAL HERE", 2.6, "#ffffff", "700", SANS))
    head(k, "#1b2560")
    number(k)
    k.add(heart(36, 124, 1.25), text(36, 129, "HEART", 3.6, "#ffffff", "800", SANS),
          text(36, 133.5, "OF DIXIE", 3, "#ffffff", "800", SANS))
    k.tag("God Bless America", 138, 20, "#1b2560", CONDENSED, "700", 0, x=150, sx=.86, fit=170)


@al("Alabama Bicentennial")
def bicentennial(k):
    k.face = "#fbfbfa"
    head(k, INK)
    k.add(text(31, 76, "2", 24, "#d8282a", "900", SANS), circle(46, 68, 7.6, "none", stroke="#d8282a", sw=3.4),
          circle(62, 68, 7.6, "none", stroke="#d8282a", sw=3.4),
          text(48, 86, "ALABAMA", 7.2, INK, "800", SANS, ls=1.2), text(48, 94, "BICENTENNIAL", 5.6, INK, "800", SANS, ls=.6),
          rect(14, 97, 68, 1.6, "#d8282a"), text(48, 106, "1819-2019", 5.6, "#5a1a1a", "400", OLDSERIF))
    number(k)
    k.tag("www.alabama.travel", 136, 15, INK, SANS, "400", 0.2, x=150)
    k.add(heart_outline(262, 122, 1.1, INK, 1.4), text(262, 129, "HEART", 2.6, INK, "800", SANS),
          text(262, 132.6, "OF DIXIE", 2.2, INK, "800", SANS))


@al("University of Alabama")
def university_of_alabama(k):
    k.face = "#ffffff"
    crimson = "#a41f35"
    k.add(rect(10, 8, 280, 25, crimson, rx=5), heart(38, 13, .75, "#ffffff"))
    head(k, "#ffffff")
    # the script A of the athletics mark becomes a plain block A with a generic elephant shape
    k.add(text(30, 86, "A", 52, crimson, "900", OLDSERIF),
          path("M20 60 C24 52 36 52 38 60 L40 72 L36 72 L35 66 L26 66 L25 72 L21 72 C18 70 18 64 20 60 Z", "#9a9a9a"),
          path("M20 62 C16 66 15 72 18 76", "none", stroke="#9a9a9a", sw=2.4, cap="round"),
          path("M12 90 L48 90 L46 98 L14 98 Z", crimson), text(30, 96.5, "CRIMSON TIDE", 4.6, "#ffffff", "800", SANS))
    number(k)
    for y in (126, 132):
        k.add(rect(12, y, 70, 2, crimson), rect(218, y, 72, 2, crimson))
    k.tag("ROLL TIDE", 141, 20, crimson, SERIF, "900", 0.4, x=150)


@al("Auburn University")
def auburn(k):
    k.face = "#e9eaea"
    navy, orange = "#0c2340", "#e87722"
    k.add(rect(246, 12, 40, 16, INK), text(266, 21.5, "PLACE DECAL HERE", 2.6, "#ffffff", "700", SANS))
    head(k, INK)
    # the interlocking AU mark becomes plain stacked lettering in school colours
    k.add(text(32, 80, "AU", 26, orange, "900", SERIF, stroke=navy, sw=2.4),
          path("M14 84 C20 94 44 94 50 84", "none", stroke=navy, sw=3))
    number(k)
    for x0, x1 in ((6, 90), (210, 294)):
        k.add(rect(x0, 118, x1 - x0, 3, navy), rect(x0, 124, x1 - x0, 5, orange), rect(x0, 132, x1 - x0, 3, navy))
    k.tag("AUBURN", 136, 21, orange, SANS, "800", 1, x=150)
    k.add(heart(272, 116, .55, INK))


@al("Helping Schools")
def helping_schools(k):
    k.face = "#e8eef6"
    k.add(flag_waves(k, .3), rect(0, 120, W, 30, "#b5302e"))
    head(k, "#1b2560")
    for x, flip in ((14, 1), (30, -1)):
        k.add(circle(x + 4, 52, 4, INK), path(f"M{x} 58 L{x + 8} 58 L{x + 9} 80 L{x + 12} 96 L{x + 8} 96 L{x + 4} 84 "
                                              f"L{x} 96 L{x - 4} 96 L{x - 1} 80 Z", INK),
              line(x + 1, 60, x - 6 * flip, 46, INK, 3), line(x + 7, 60, x + 12 * flip, 46, INK, 3))
    k.add(rect(14, 124, 18, 16, "#ffffff", rx=1), text(23, 134, "A", 9, "#c8202e", "900", SANS),
          text(23, 139, "EDUCATION", 2.6, INK, "700", SANS), text(23, 146, "ALABAMAACHIEVES.ORG", 3.2, "#ffffff", "600", SANS))
    number(k)
    k.tag("HELPING SCHOOLS", 143, 20, "#ffffff", CONDENSED, "700", 0.4, x=150, sx=.86, fit=170)
    k.add(heart_outline(266, 132, .8, "#ffffff", 1.4))


@al("Alabama Wildlife Federation")
def wildlife_federation(k):
    k.face = k.lin([(0, "#3a5a3a"), (.35, "#f2a44a"), (.6, "#f6d28a"), (.75, "#5ab0d8"), (1, "#3a8ab8")])
    k.add(path("M0 0 L300 0 L300 40 C240 30 220 50 180 46 C140 42 120 36 80 44 L0 50 Z", "#4a7a3a", .9),
          "".join(pine(x, 92, h, "#2f4f2a", .9) for x, h in ((200, 40), (226, 50), (252, 44), (280, 54), (130, 30))),
          rect(0, 92, W, 58, "#4a9ac8"), path("M0 92 C60 88 140 96 300 90 L300 98 L0 98 Z", "#f2c070", .6),
          path("M0 126 C60 120 120 132 180 124 L180 150 L0 150 Z", "#6a5a3a"),
          rect(60, 20, 8, 110, "#4a3a2a"))
    for x, y in ((150, 40), (170, 34), (196, 44), (214, 38), (232, 44)):
        k.add(path(f"M{x - 6} {y} L{x} {y + 3} L{x + 6} {y}", "none", stroke="#2a2a2a", sw=1.6))
    k.add(g(sh.buck("#8a6a4a", "#e8dcc0"), 4, 62, .9), g(sh.turkey(), 252, 120, .45))
    head(k, INK, stroke="#ffffff", sw=.6)
    k.add(ellipse(56, 18, 14, 8, INK), text(56, 20, "HEART", 3, "#ffffff", "700", SANS))
    number(k)
    k.add(ellipse(104, 137, 9, 7, "#ffffff", opacity=.9), text(104, 139, "AWF", 4.6, INK, "900", SANS))
    k.tag("Alabama Wildlife Federation", 141, 9, INK, SERIF, "700", 0.2, x=176, fit=126)


@al("Barber Vintage Motorsports Museum")
def barber(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 54, 118, k.lin([(0, INK), (.7, "#2a2a2a"), (1, "#ffffff")], x2=1, y2=0)),
          rect(0, 116, W, 2.4, "#c8202e"))
    k.add(sh.checkers(0, 120, W, 24, 8, INK))
    k.add(ellipse(32, 70, 24, 14, "#e88a1a", opacity=.95), ellipse(32, 70, 20, 11, INK),
          rect(10, 65, 44, 10, "#f2e6c8"), text(32, 73, "BARBER", 7.4, "#5a1a1a", "900", OLDSERIF, ls=.6),
          text(32, 62, "MOTORSPORTS", 3.2, "#f2e6c8", "700", SANS), text(32, 80, "VINTAGE", 3.2, "#f2e6c8", "700", SANS))
    head(k, INK)
    k.add(text(130, 45, "Heart", 9, INK, "700", SERIF), ellipse(150, 42, 7, 5, "#c8202e"), text(150, 44.5, "of", 7, "#ffffff", "700", SERIF),
          text(172, 45, "Dixie", 9, INK, "700", SERIF))
    number(k)


@al("Pink Breast Cancer (Joy of Life)")
def pink_breast_cancer(k):
    k.face = "#f2bcd2"
    for i, (word, x, y, s, r) in enumerate((("LIFE", 6, 22, 26, 0), ("FIGHT", 196, 24, 26, 0), ("JOY", 60, 150, 52, 0),
                                            ("HOPE", 150, 80, 34, 0), ("SUPPORT", 296, 20, 18, 90), ("CANCER", 150, 26, 24, 0),
                                            ("STRONG", 210, 150, 30, 0))):
        k.add(text(x, y, word, s, "#e690b4", "900", BLOCK, anchor="start" if r == 0 else "middle", rotate=r or None, opacity=.6))
    k.add(ribbon(58, 70, 1.25, "#e2457a", 9),
          rect(30, 66, 56, 18, "#ffffff", opacity=.9, stroke="#c8205a", sw=1),
          text(58, 78, "JOY TO LIFE.ORG", 6.4, "#c8205a", "800", CONDENSED))
    head(k, "#8a1a3a", x=170)
    number(k)
    k.add(path("M90 118 L286 118 L280 128 L286 138 L90 138 L96 128 Z", "#c8205a"), heart(272, 122, .45, "#f2bcd2"))
    k.tag("FUNDING MAMMOGRAMS IN EVERY COUNTY", 132, 8.4, "#ffffff", CONDENSED, "800", 0.2, x=180, fit=170)


@al("Alabama Nurses Foundation")
def nurses(k):
    k.face = "#ffffff"
    for i, op in enumerate((.25, .4, .55)):
        k.add(path(f"M0 {120 - i * 8} C80 {90 - i * 10} 160 {130 - i * 6} 300 {40 + i * 14} L300 {66 + i * 14} "
                   f"C180 {140 - i * 6} 80 {110 - i * 10} 0 {136 - i * 8} Z", "#2a6ad0", op))
    k.add(path("M50 50 C34 40 18 46 20 60 C22 72 36 74 44 66", "none", stroke="#2a2a2a", sw=2.6),
          circle(48, 72, 7, "#c8ccd4", stroke="#5a5a5a", sw=1.6), circle(48, 72, 3, "#8a8f98"),
          path("M50 50 L58 44 M50 50 L42 42", "none", stroke="#2a2a2a", sw=2))
    head(k, INK)
    number(k)
    k.add(rect(16, 120, 270, 20, "#c8202e"), heart(30, 124, .5, "#ffffff"),
          path("M38 131 L48 131 L51 124 L54 137 L57 131 L62 131", "none", stroke="#ffffff", sw=1.2),
          path("M266 132 C270 126 280 126 282 130 L276 134 Z", "#ffffff"))
    k.tag("Nurses Save Lives", 136, 18, "#ffffff", SANS, "700", 0, x=158)


@al("Grey Breast Cancer Research")
def grey_breast_cancer(k):
    k.face = k.lin([(0, "#9a9a9c"), (.45, "#c8c8ca"), (.75, "#f4f4f4"), (1, "#ffffff")])
    k.add(path("M0 150 L0 0 L300 0 L300 60 C200 70 120 40 0 42 Z", "#8a8a8c", .5),
          ribbon(40, 92, 1.3, "#e2457a", 10),
          path("M54 70 C80 100 120 104 296 54 L296 76 C130 118 80 110 48 84 Z", "#f0a6c4", .85))
    head(k, "#f4f4f4")
    number(k)
    k.tag("FUNDING RESEARCH...SAVING LIVES", 138, 9, "#d8205a", SANS, "500", 0, x=142, fit=150)
    k.add(heart(218, 130, .5, "#d8205a"))
    k.over(text(254, 138, "BCRFA.ORG", 9, "#d8205a", "500", SANS))


@al("Don't Tread On Me")
def dont_tread(k):
    k.face = "#f0b43a"
    k.add(rect(250, 14, 36, 18, INK), text(268, 24, "PLACE DECAL HERE", 2.6, "#ffffff", "700", SANS),
          g(sh.snake("#2a2a10", INK), 6, 82, .78), path("M8 128 L64 128", "none", stroke=INK, sw=2))
    head(k, INK)
    number(k)
    k.tag("DON'T TREAD ON ME", 140, 13, INK, CONDENSED, "800", 0.2, x=150, sx=.9)
    k.add(heart(262, 120, 1.25, "#d8282a"))


@al("State Parks Supporter")
def state_parks(k):
    k.face = k.lin([(0, "#5a4a6a"), (.2, "#c89a9a"), (.35, "#e8c8a8"), (.5, "#9ac8c0"), (.85, "#3a5a5a"), (1, "#1a2a2a")])
    k.add(path("M0 50 C60 44 160 54 300 46 L300 58 L0 60 Z", "#6a7a8a", .6),
          path("M0 60 C80 56 200 62 300 58 L300 66 L0 66 Z", "#8aa0a8", .6),
          rect(0, 66, W, 50, "#a8d0c8", opacity=.6))
    for i in range(30):
        x = i * 10 + 2
        k.add(pine(x, 150, 18 + (i * 7) % 12, "#0f2422"))
    k.add(path("M0 72 L30 70 C40 74 44 82 40 96 L36 150 L0 150 Z", "#2a2a2a"),
          path("M0 70 L32 68 L36 74 L0 78 Z", "#5a5a4a"), g(sh.hiker("#141414"), 16, 40, .5),
          path("M250 26 C256 22 262 24 266 20 C264 26 258 28 252 28 Z", INK))
    head(k, INK, stroke="#ffffff", sw=.8)
    number(k)
    k.tag("State Parks Supporter", 140, 13, "#ffffff", SERIF, "700", 0.3, x=150)
    k.add(heart(276, 130, .8, "#ffffff"))


@al("Alabama Space Tag")
def space(k):
    k.face = k.lin([(0, "#7ab0e0"), (.5, "#3a7ad0"), (1, "#2a5ab0")], x2=1, y2=0)
    k.add(path("M0 150 C40 100 120 88 300 112 L300 150 Z", "#e8e8ea"),
          path("M0 150 C40 116 120 104 300 128 L300 150 Z", "#cfd0d4"),
          circle(262, 96, 50, "#b08060", opacity=.55), circle(236, 80, 8, "#9a6a4a", opacity=.6),
          path("M0 70 C60 50 180 40 300 80 L300 92 C180 54 60 66 0 84 Z", "#e8401a"),
          heart(18, 10, .9))
    k.add(g(poly([(0, 0), (10, -24), (20, 0), (20, 90), (0, 90)], "#f2f2f2") +
            rect(2, 20, 16, 60, "#e8722a") + rect(0, 8, 20, 4, INK) +
            ellipse(-8, 76, 5, 20, "#f2f2f2") + ellipse(28, 76, 5, 20, "#f2f2f2") +
            path("M-6 96 C0 112 20 112 26 96", "#ffd27a", .9), 30, 32, 1, rotate=18))
    head(k, "#f4f4f4")
    number(k)
    k.tag("DARE TO EXPLORE", 138, 14, INK, SANS, "800", 0.4, x=148)


@al("Agriculture")
def agriculture(k):
    k.face = "#f4f4f4"
    k.add(flag_waves(k, .4), path("M0 104 C60 96 160 108 300 98 L300 150 L0 150 Z", "#6aa83a"),
          path("M0 120 C80 112 200 124 300 116 L300 150 L0 150 Z", "#8a9a3a"))
    for x in range(0, 300, 6):
        k.add(line(x, 150, x + 2, 132 + (x * 7) % 10, "#c8a24a", 1.2))
    k.add(rect(14, 96, 34, 20, "#2a8a3a"), rect(30, 84, 20, 18, "#1a5a2a", opacity=.9),
          circle(22, 120, 11, INK), circle(22, 120, 5, "#5a5a5a"), circle(50, 124, 7, INK),
          ellipse(214, 112, 8, 4, INK), ellipse(234, 120, 9, 5, INK), g(sh.barn(), 268, 98, .4))
    head(k, "#1b2560", x=170)
    number(k)
    k.add(heart(24, 132, .5, "#d8282a"))
    k.tag("FARMING FEEDS ALABAMA", 140, 13, "#ffffff", CONDENSED, "800", 0.4, x=176, stroke=INK, sw=1.2)


@al("Troy University")
def troy(k):
    k.face = "#ffffff"
    cardinal = "#8a1a1a"
    k.add(rect(0, 6, W, 26, INK), heart(18, 10, .8, "#c8202e"),
          rect(0, 118, W, 26, cardinal))
    head(k, "#ffffff")
    # the T mark becomes a plain bevelled T in silver and cardinal
    k.add(poly([(10, 52), (60, 52), (56, 62), (40, 62), (36, 108), (34, 108), (30, 62), (14, 62)], "#c0c4c8",
               stroke=cardinal, sw=2))
    number(k)
    k.tag("TROY UNIVERSITY", 140, 20, "#ffffff", SANS, "800", 1.2, x=150)


@al("Forever Wild")
def forever_wild(k):
    k.face = k.lin([(0, "#2a8ac8"), (.4, "#8ac8e8"), (.55, "#d8eef4"), (.65, "#5aa8d0"), (1, "#3a9a4a")])
    k.add(path("M0 76 C60 70 160 80 300 72 L300 88 L0 92 Z", "#4a7a5a", .6),
          rect(0, 94, W, 30, "#5aa8d0", opacity=.6),
          path("M0 120 C60 104 140 128 300 114 L300 150 L0 150 Z", "#4ab04a"))
    for x in range(4, 120, 5):
        k.add(line(x, 150, x + 4, 100 + (x * 13) % 24, "#2a8a3a", 1.4))
    k.add(path("M20 70 C14 82 16 106 24 118 L44 118 C48 104 46 80 36 70 C34 58 40 52 48 52 L80 46 L50 50 "
               "C38 48 26 54 20 70 Z", "#6a7a8a"),
          ellipse(180, 128, 10, 5, "#4a3a2a"), circle(188, 124, 3, "#1a5a3a"),
          ellipse(222, 130, 10, 5, "#4a3a2a"), circle(230, 126, 3, "#1a5a3a"),
          path("M218 38 C228 28 240 30 246 36 L240 40 C236 36 228 36 222 42 Z", "#2a2a2a"), circle(244, 34, 3, "#ffffff"),
          rect(246, 14, 40, 16, INK), text(266, 23.5, "PLACE DECAL HERE", 2.6, "#ffffff", "700", SANS))
    head(k, "#f4f4f4", x=152, stroke=INK, sw=1.6, family=SERIF, weight="700")
    number(k)
    k.tag("Forever Wild", 138, 15, INK, SERIF, "700", 0.4, style="italic", x=150, stroke="#ffffff", sw=.6)
    k.add(heart(18, 128, .55, "#ffffff"))


@al("Alabama A&M University")
def alabama_am(k):
    k.face = "#ffffff"
    maroon = "#6b1a22"
    k.add(rect(6, 8, 288, 34, maroon, rx=4), path("M90 42 C110 32 190 32 210 42 Z", "#ffffff"),
          rect(244, 14, 40, 16, INK), text(264, 23.5, "PLACE DECAL HERE", 2.6, "#ffffff", "700", SANS),
          heart(70, 14, .45, "#ffffff"), rect(6, 116, 288, 30, maroon, rx=3))
    head(k, "#ffffff", x=152)
    # the stacked A-A-M monogram becomes plain serif letters in maroon
    k.add(text(34, 84, "A", 40, maroon, "700", OLDSERIF), text(34, 80, "A", 13, maroon, "700", OLDSERIF),
          text(34, 100, "M", 18, maroon, "700", OLDSERIF),
          line(18, 62, 50, 62, maroon, 1.4), line(18, 100, 50, 100, maroon, 1.4),
          text(34, 108, "www.aamu.edu", 5.6, maroon, "700", OLDSERIF))
    number(k)
    k.tag("ALABAMA A&M", 132, 13, "#ffffff", OLDSERIF, "400", 1, x=150)
    k.tag("UNIVERSITY", 142, 6, "#ffffff", OLDSERIF, "400", 2.4, x=150)


@al("Jacksonville State University")
def jax_state(k):
    k.face = "#ffffff"
    red = "#c8401a"
    k.add(rect(10, 8, 280, 26, INK, rx=3), heart(66, 12, .4, "#ffffff"), rect(10, 116, 280, 26, red, rx=4))
    head(k, "#ffffff", x=154)
    k.add(text(34, 66, "JAX", 18, red, "900", BLOCK, style="italic", stroke=INK, sw=1),
          text(34, 86, "STATE", 18, red, "900", BLOCK, style="italic", stroke=INK, sw=1),
          text(34, 92, "Jacksonville State University", 3, INK, "700", SANS, style="italic"))
    number(k)
    k.tag("THE FRIENDLIEST CAMPUS IN THE SOUTH", 133, 9.6, "#ffffff", SANS, "600", 0.6, x=150)


@al("Alabama State University")
def alabama_state(k):
    k.face = "#ffffff"
    gold, black = "#b8962a", INK
    hexes = ""
    for cx, cy in ((22, 20), (62, 20), (42, 54), (230, 20), (270, 20), (250, 54), (140, 120), (180, 140), (220, 120), (260, 140)):
        hexes += poly([(cx + 18 * math.cos(math.radians(a)), cy + 18 * math.sin(math.radians(a))) for a in range(0, 360, 60)],
                      "none", stroke="#c8c8c8", sw=.8)
    k.add(hexes)
    # the campus cupola, drawn generically
    k.add(rect(8, 104, 60, 46, "#a88a3a"), rect(14, 72, 48, 34, "#c8a84a"),
          "".join(rect(18 + i * 10, 78, 5, 26, black) for i in range(4)),
          path("M10 72 C14 52 62 52 66 72 Z", "#b8962a"), rect(36, 44, 4, 12, black), circle(38, 42, 2, black),
          rect(8, 104, 60, 4, black))
    head(k, black, x=154)
    k.add(text(154, 41, "STATE UNIVERSITY", 9, black, "700", OLDSERIF, ls=1.4))
    number(k)
    k.add(text(112, 142, "ASU", 18, gold, "900", SANS, stroke=black, sw=1),
          g(sh.bee("#f2c230", black, "#e8e8e8"), 252, 118, 1.2))


@al("UAB")
def uab(k):
    k.face = "#ffffff"
    green, gold = "#1e6b52", "#f4c300"
    k.add(rect(10, 6, 280, 32, green, rx=4), rect(10, 38, 280, 2.4, "#e8902a"),
          rect(10, 114, 280, 2.4, "#e8902a"), rect(10, 117, 280, 26, green, rx=4))
    head(k, "#f2f2f2")
    # the dragon mark becomes a generic green dragon head over plain UAB lettering
    k.add(path("M12 70 C14 56 28 50 40 54 L56 58 L48 64 L58 68 L44 70 C40 76 30 78 22 76 Z", green, stroke=INK, sw=1),
          circle(34, 60, 2, gold), path("M56 62 C62 58 70 62 72 58 C70 66 64 68 58 66 Z", "#e8602a"),
          rect(12, 80, 46, 16, gold, rx=3, stroke=green, sw=1.4), text(35, 93, "UAB", 14, green, "900", SANS))
    number(k)
    k.tag("GO BLAZERS!", 136, 16, "#ffffff", SANS, "800", 0.6, x=150)
    k.add(heart(268, 124, .65, "#ffffff"))
