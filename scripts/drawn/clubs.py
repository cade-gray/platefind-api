"""Emblems of veterans' groups, service clubs, unions and lodges that repeat from
state to state, drawn once: every function returns an emblem centred on 0, 0 and
about 60 units across, to be placed with g(clubs.lions(), x, y, scale).

They are drawn from scratch as simplified versions, with plain lettering, and
take their colours as arguments. mono() turns any emblem, here or in
insignia.py, badges.py or honors.py, into the one-colour line art that New
Jersey (and Ohio's older logos) print."""

import math
import re

import insignia as ins
from al_college import sm
from kit import OLDSERIF, SANS, circle, g, path, poly, rect, star
from lettering import lab

INK = "#1d1a1b"
WHITE = "#ffffff"
BUFF = "#fdf0a0"
SLABF = "Rockwell,'Roboto Slab',Georgia,serif"
NARROW = "'Arial Narrow','Helvetica Neue',Arial,sans-serif"


def blob(pts, fill, **kw):
    return path(sm(pts), fill, **kw)


def pen(pts, c, sw=1, close=False, **kw):
    return path(sm(pts, close=close), "none", stroke=c, sw=sw, cap="round", join="round", **kw)


def pol(r, a, cx=0, cy=0):
    """The point r from the middle at angle a (degrees, 0 at the top, clockwise)."""
    t = math.radians(a - 90)
    return round(cx + r * math.cos(t), 2), round(cy + r * math.sin(t), 2)


def flip(body):
    return g(body, 0, 0, -1, 1)


def both(body):
    return body + flip(body)


def spin(body, n, start=0):
    return "".join(g(body, rotate=round(start + i * 360 / n, 2)) for i in range(n))


def oval(rx, ry, fill, cx=0, cy=0, **kw):
    """An ellipse that can carry a stroke."""
    return path(f"M{cx - rx} {cy}A{rx} {ry} 0 1 0 {cx + rx} {cy}A{rx} {ry} 0 1 0 {cx - rx} {cy}Z", fill, **kw)


def _lum(c):
    c = c.lstrip("#")
    if len(c) == 3:
        c = "".join(x * 2 for x in c)
    r, g_, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return (.3 * r + .59 * g_ + .11 * b) / 255


def mono(body, ink=INK, paper=BUFF, cut=.5, line_cut=.8):
    """An emblem in one ink: dark fills turn to `ink`, light ones to `paper`;
    outlines stay ink unless they were nearly white."""
    def fix(m):
        k, c = m.group(1), m.group(2)
        lim = cut if k == "fill" else line_cut
        return f'{k}="{ink if _lum(c) < lim else paper}"'
    return re.sub(r'(fill|stroke)="(#[0-9a-fA-F]{3,6})"', fix, body)


def ring(top, bottom="", r=30, inner=20, band=WHITE, field=WHITE, ink=INK, rim=None, sw=1.2, size=6, spans=(None, None), family=SANS, weight="800",
         body="", inner_sw=None, dots=False):
    """A lettered ring round a field: words along the top and, upright, along the bottom."""
    rim = rim or ink
    mid = (r + inner) / 2
    out = circle(0, 0, r, band, stroke=rim, sw=sw) + circle(0, 0, inner, field, stroke=rim, sw=inner_sw or sw * .8)
    base = round(mid - size * .36, 2)
    out += ins.arc_text(top, base, 0, size, ink, span=spans[0], family=family, weight=weight)
    if bottom:
        out += ins.arc_text(bottom, base, 180, size, ink, span=spans[1], family=family, weight=weight, inside=True)
    if dots:
        out += "".join(circle(*pol(mid, a), 1.1, ink) for a in (-104, 104))
    return out + body


def rope_ring(r, c, dk, w=3.4, n=40):
    """A twisted rope round a seal."""
    out = circle(0, 0, r, "none", stroke=c, sw=w)
    for i in range(n):
        a = i * 360 / n
        (x1, y1), (x2, y2) = pol(r - w / 2, a), pol(r + w / 2, a + 220 / n)
        out += path(f"M{x1} {y1}L{x2} {y2}", "none", stroke=dk, sw=.7)
    return out + circle(0, 0, r - w / 2, "none", stroke=dk, sw=.6) + circle(0, 0, r + w / 2, "none", stroke=dk, sw=.6)


def leaf(x, y, w, h, rot, c, dk=None, sw=.6):
    return g(path(f"M0 {-h / 2}C{w / 2} {-h / 4} {w / 2} {h / 4} 0 {h / 2}C{-w / 2} {h / 4} {-w / 2} {-h / 4} 0 {-h / 2}Z", c, stroke=dk, sw=sw if dk else None), x, y, rotate=rot)


def laurel_arc(r, c, dk, a0, a1, n=9, w=3.2, h=7):
    """Paired leaves along an arc."""
    out = ""
    for i in range(n):
        a = a0 + (a1 - a0) * i / (n - 1)
        turn = 1 if a1 > a0 else -1
        for off, tilt in ((-1.7, 62), (1.9, 112)):
            x, y = pol(r + off, a)
            out += leaf(x, y, w, h, round(a + turn * tilt, 1), c, dk, .5)
    return out


# ------------------------------------------------------------------ veterans' organizations

def american_legion(kind="legion", gold="#e2b42c", blue="#1c5a7a", maroon="#6e2a2a", dk="#4a3010"):
    """Rays, a lettered ring and a star. kind: legion, auxiliary or sons."""
    out = spin(path("M-2 -24L-2.2 -28.8L0 -30.4L2.2 -28.8L2 -24Z", gold, stroke=maroon, sw=.9), 36)
    out += circle(0, 0, 25.4, blue, stroke=gold, sw=1.3)
    if kind == "auxiliary":
        out += circle(0, 0, 17, WHITE, stroke=gold, sw=1.2) + star(0, .8, 14.6, blue, .4, stroke=gold, sw=.8)
        top, bot = ("AMERICAN LEGION", 190), ("AUXILIARY", 96)
    elif kind == "sons":
        out += circle(0, 0, 17, blue, stroke=gold, sw=1.2) + laurel_arc(13, gold, None, 170, 24, 7, 2.6, 5.4) + laurel_arc(13, gold, None, -170, -24, 7, 2.6, 5.4)
        out += ins.facet_star(0, .8, 14, gold, dk, "#f3d77a") + circle(0, 0, 4, blue, stroke=gold, sw=.8)
        top, bot = ("SONS OF THE", 124), ("AMERICAN LEGION", 180)
    else:
        out += circle(0, 0, 17, maroon, stroke=gold, sw=1.2) + laurel_arc(13.2, gold, None, 170, 26, 7, 2.8, 5.6) + laurel_arc(13.2, gold, None, -170, -26, 7, 2.8, 5.6)
        out += ins.facet_star(0, .8, 16.6, gold, dk, "#f3d77a") + circle(0, 0, 7, maroon, stroke=gold, sw=1) + lab(0, 2.6, "U·S", 7, gold, 9, OLDSERIF, "800")
        top, bot = ("AMERICAN", 122), ("LEGION", 88)
    return out + ins.arc_text(top[0], 18.8, 0, 5.8, gold, span=top[1], family=SANS, weight="800") + ins.arc_text(bot[0], 18.8, 180, 5.8, gold, span=bot[1], family=SANS, weight="800", inside=True)


def amvets(ink=INK, paper=BUFF):
    """A wreathed disc with an eagle over the word, on two ribbon ends."""
    out = laurel_arc(28, paper, ink, 172, 6, 13, 3.6, 7.4) + laurel_arc(28, paper, ink, -172, -6, 13, 3.6, 7.4)
    out += circle(0, 0, 24, ink) + circle(0, 0, 22.8, "none", stroke=paper, sw=.6)
    out += ins.arc_text("AMERICAN VETERANS", 16.6, 0, 5, paper, span=168, family=SANS, weight="700")
    wing = path("M1.4 -10C4 -8 5 -5 8 -5.4C12 -6 14 -2 16 3H3Z", paper) + path("M5 -3L7 3M8.6 -3.6L10.6 3M12 -2.6L13.6 3", "none", stroke=ink, sw=.8)
    out += both(wing) + path("M-2.6 3L-2 -8C-2.6 -12 1 -14 3 -11.4L5 -10L2.4 -9.4L2.6 3Z", paper, stroke=ink, sw=.5)
    out += rect(-25, 3, 50, 7, paper, 1) + lab(0, 9, "AMVETS", 7.6, ink, 31, SLABF, "900")
    out += lab(0, 14.4, "★ OF ★", 3.6, paper, 14, SANS, "800") + ins.arc_text("WORLD WAR II", 15.8, 180, 4.2, paper, span=112, family=OLDSERIF, weight="700", inside=True)
    out += both(path("M4 40L30 32.6L25 38L29 43.6L10 48.6V42.6Z", paper, stroke=ink, sw=.9, join="round") + path("M2.4 31.4L31 21V31.8L3.4 42Z", paper, stroke=ink, sw=1, join="round"))
    return out + lab(-16.8, 34.2, "KOREA", 6.2, ink, 19, SANS, "800", rotate=19) + lab(17, 34.2, "VIETNAM", 6.2, ink, 22, SANS, "800", rotate=-19)


def vfw(gold="#c9a03c", dk="#4a1a1c", red="#8c2c34", blue="#2f4f94", paper=WHITE, ink=None):
    """A Maltese cross over rays, a lettered ring with an eagle."""
    ray = poly([(-4.4, -13), (-7.4, -24), (-4.6, -23), (-4, -27), (-1.4, -25), (0, -30), (1.4, -25), (4, -27), (4.6, -23), (7.4, -24), (4.4, -13)], gold, stroke=dk, sw=.7)
    ray += path("M-2.4 -14L-4 -25M0 -14V-28M2.4 -14L4 -25", "none", stroke=dk, sw=.5)
    arm = path("M-7 -12L-14 -30C-8 -28.6 -4 -28 0 -26.4C4 -28 8 -28.6 14 -30L7 -12Z", red, stroke=dk, sw=1, join="miter") + path("M-3.4 -15L-7.6 -26.4C-4 -25.6 -2 -25 0 -24C2 -25 4 -25.6 7.6 -26.4L3.4 -15Z", paper, stroke=dk, sw=.7)
    out = spin(ray, 4, 45) + spin(arm, 4) + circle(0, 0, 16.4, blue, stroke=dk, sw=1.1) + circle(0, 0, 10.2, paper, stroke=dk, sw=.9)
    out += ins.arc_text("VETERANS OF FOREIGN WARS", 11.8, 0, 3.7, ink or paper, span=204, family=NARROW, weight="800") + ins.arc_text("OF THE UNITED STATES", 11.8, 180, 3.5, ink or paper, span=128, family=NARROW, weight="800", inside=True)
    return out + g(ins.eagle_up(dk, dk, paper, gold, shield=True), 0, .6, .27)


def dav(blue="#0f6098", paper="#eef3f6", field="#cfe4ef", dk="#22303a"):
    """A lettered ring; a kneeling soldier, Liberty with her torch, a flag and a row of crosses."""
    out = circle(0, 0, 30, paper, stroke=blue, sw=1.2) + circle(0, 0, 28.2, blue) + circle(0, 0, 19.4, field, stroke=paper, sw=1)
    out += pen("-17,-5 -14,-9 -10,-8 -8,-12 -4,-12", dk, .7) + "".join(star(x, y, 1.5, dk) for x, y in ((3, -14), (-3, -15), (8, -13), (5, -10)))
    for i in range(4):
        out += path(f"M{8 + i * 1.6} {-9 + i * 4.2}C{11 + i} {-12 + i * 4.4} {13 + i * .6} {-6 + i * 4.2} {17.6 + min(i, 2) * .4} {-8 + i * 4.4}L{18.4} {-5.6 + i * 4.4}C{14} {-3 + i * 4} {12} {-8.6 + i * 4.4} {8.4 + i * 1.6} {-6.4 + i * 4.2}Z", dk)
    out += path("M4.6 -9.4C7 -10 8 -7 7.4 -5C10 0 11 8 11.6 17C8 19 4 19.4 1.6 19C3 11 2.4 2 3.4 -5Z", paper, stroke=dk, sw=.8, join="round") + path("M5 -2L5.6 17M8 0L9.4 16", "none", stroke=dk, sw=.6)
    out += path("M6 -8L4.6 -14.6", "none", stroke=dk, sw=1.6) + path("M2.8 -14.4H6.4L5.4 -17.6L4.6 -16L3.6 -18Z", dk) + circle(5.4, -8, 1.7, paper, stroke=dk, sw=.6)
    out += path("M-9.6 -1.6C-6.4 -2.4 -4.4 0 -4 3L-1 6L-3 8L-4.6 7V11H-1V18.6H-5V13.6L-9 14L-9.6 18.6H-13L-12 9C-12.6 4 -12 0 -9.6 -1.6Z", dk) + circle(-7.6, -4, 2.4, paper, stroke=dk, sw=.7) + path("M-11 -4.6C-10 -8.4 -5.4 -8.4 -4.4 -4.6Z", dk)
    out += path("M-1.6 -9V18", "none", stroke=dk, sw=1) + "".join(path(f"M{x} 7V13M{x - 1.4} 9H{x + 1.4}", "none", stroke=dk, sw=.9) for x in (-17, -14.4, 14, 17))
    return out + ins.arc_text("DISABLED AMERICAN", 21, 0, 7, paper, span=196, family=SANS, weight="800") + ins.arc_text("VETERANS", 21, 180, 7, paper, span=96, family=SANS, weight="800", inside=True)


def vva(ribbon=("#2f8a4a", "#f0c22c", "#d8303c"), ink="#1d3f86", paper=WHITE, mono_=False):
    """Vietnam Veterans of America: the campaign ribbon in a lettered ring."""
    gr, y, r = ribbon
    if mono_:
        body = circle(0, 0, 20, paper, stroke=ink, sw=2.6) + "".join(rect(x, -h, w, 2 * h, ink) for x, w, h in ((-12.4, 7, 15.6), (-3.6, 1.9, 19), (-.95, 1.9, 19), (1.7, 1.9, 19), (5.4, 7, 15.6)))
    else:
        body = circle(0, 0, 19, y, stroke=ink, sw=1.4) + "".join(rect(x, -h, w, 2 * h, c) for x, w, h, c in ((-15.6, 4.6, 10.4, gr), (-4.4, 2, 18.2, r), (-1, 2, 18.6, r), (2.4, 2, 18.2, r), (11, 4.6, 10.4, gr)))
    return (circle(0, 0, 30, paper, stroke=ink, sw=2) + body + ins.arc_text("VIETNAM VETERANS", 22, 0, 7, ink, span=196, family=SANS, weight="800")
            + ins.arc_text("OF AMERICA", 22, 180, 7, ink, span=106, family=SANS, weight="800", inside=True))


def pearl_harbor(ink=INK, paper=BUFF, words=("PEARL HARBOR SURVIVORS", "ASSOCIATION")):
    """An eagle stooping over the water inside a lettered ring."""
    out = circle(0, 0, 30, paper, stroke=ink, sw=1.6) + circle(0, 0, 20.6, paper, stroke=ink, sw=1)
    out += path("M-20.4 3.4C-17 1.6 -15 4.6 -12 3.2C-9 1.8 -7 4.4 -4 3C0 1.6 2 4 6 2.8C10 1.6 12 4 15 2.8C17 2 19 2.6 20.4 2.8A20.6 20.6 0 0 1 -20.4 3.4Z", ink)
    wing = path("M8 -5C2 -10 -4 -12 -11 -15.6C-10 -12.6 -9 -11.4 -8 -10.6L-14.6 -11.4C-13 -8.4 -11.6 -7.6 -10 -7L-16 -6.4C-13 -4 -11 -3.6 -9 -3.6L-13.4 -1.4C-10 1 -7 .4 -4.6 -.4L-7 2.4C-3 3.6 1 2 4 0Z", paper, stroke=ink, sw=1, join="round")
    out += wing + path("M3 -2C6 -6 10 -7.6 13.4 -7.8C16 -9 18.6 -7 18.8 -4.4L16.6 -5C16 -3 14.6 -2 13 -1C13.4 4 11 9 6 11.6L4 16L1 13.4L-2.6 14.4L-.6 9C0 4 1 1 3 -2Z", paper, stroke=ink, sw=1, join="round")
    out += circle(14.4, -5.4, .7, ink) + path("M-8 -11L2 -5M-10 -7L1 -3M-9 -3.4L0 -1.6M6 0C9 1 10 4 8 8M3 5L2 11M7 3L6 10", "none", stroke=ink, sw=.7)
    out += ins.arc_text(words[0], 22.8, 0, 5.4, ink, span=206, family=SANS, weight="700") + ins.arc_text(words[1], 22.8, 180, 5.2, ink, span=94, family=SANS, weight="700", inside=True)
    return out + "".join(circle(*pol(25, a), 1, ink) for a in (-120, 120))


def folded_flag(blue="#1f4a9a", white=WHITE, stars=6, w=40):
    """A flag folded to a triangle, its long side down; w wide, w * .52 tall."""
    h = w * .52
    out = path(f"M0 {-h / 2:.1f}L{w / 2} {h / 2:.1f}H{-w / 2}Z", blue, stroke=white, sw=.8, join="round")
    out += path(f"M{-w * .3:.1f} {h * .1:.1f}L{-w * .02:.1f} {h / 2:.1f}M{w * .16:.1f} {-h * .17:.1f}L{-w * .02:.1f} {h / 2:.1f}", "none", stroke=white, sw=.6)
    spots = ((0, -.2, .1), (-.14, .06, .08), (.13, .08, .08), (-.27, .32, .08), (.27, .32, .08), (-.02, .27, .07), (.02, .02, .05))[:stars + 1]
    return out + "".join(star(round(x * w, 1), round(y * h + h * .04, 1), round(r * w * .72, 2), white) for x, y, r in spots)


# ------------------------------------------------------------------ service clubs and lodges

def kiwanis(blue="#1c3f7a", gold="#c9a03c", paper=WHITE, dk=None):
    """A roped disc, the lettered ring and a big K."""
    dk = dk or blue
    return (rope_ring(28.4, gold, dk, 3.4, 44) + circle(0, 0, 26.4, blue, stroke=paper, sw=.7) + circle(0, 0, 16.6, paper) + circle(0, 0, 15.2, blue)
            + path("M-8 -11H-2.6V-1.6L5 -11H11L3 -2L11.4 11H5L-.6 2L-2.6 4.4V11H-8Z", paper)
            + ins.arc_text("KIWANIS", 18.6, 0, 6.2, paper, span=112, family=SLABF, weight="800") + ins.arc_text("INTERNATIONAL", 18.6, 180, 5.6, paper, span=170, family=SLABF, weight="800", inside=True))


def lions(gold="#efc81c", blue="#1c3f94"):
    """Two lions' heads back to back behind a lettered disc with an L."""
    head = path("M-12 -21L-15 -26L-18.4 -22.4L-22 -24L-22.6 -19.4C-25.4 -18.4 -26.4 -15.4 -27 -12.4L-33 -8.4C-34.4 -6.6 -34 -4.6 -32 -3.8L-32.4 -1.4L-27.6 -.8L-31.4 1.4C-31.6 4.6 -29 6.4 -25.6 6L-26 10L-22.4 11.4L-22.8 15.6L-18.6 16.4L-18 20.6L-12 21Z", gold, stroke=blue, sw=1.2, join="round")
    head += path("M-26.4 -10.6L-23.4 -11.6L-22.4 -9.4M-33 -6.4L-31 -6.8M-31.4 1.2C-28 2.6 -25 2 -24 -1M-21.6 -18.6L-19.4 -11L-21.4 -4L-19 2L-21.4 9M-16.4 -22L-15 -14L-17 -6L-14.6 4L-17 14", "none", stroke=blue, sw=1, join="round")
    out = both(head) + oval(22, 28, blue, stroke=gold, sw=1.6) + circle(0, 0, 14, blue, stroke=gold, sw=2) + lab(0, 8.4, "L", 24, gold, 14, OLDSERIF, "800")
    return out + ins.arc_text("LIONS", 17, 0, 7.6, gold, span=72, family=SANS, weight="800", cy=-2.6) + ins.arc_text("INTERNATIONAL", 16.8, 180, 4.8, gold, span=122, family=SANS, weight="800", inside=True, cy=3.4)


def knights_of_columbus(gold="#e2a72c", dk="#1c3a80", red="#c8322c", paper=WHITE):
    """A cross formy on a lozenge, the shield with its fasces, sword and anchor."""
    q = path("M-2.6 -30L-24 -9.4H-13L-9 -19Z", red, stroke=dk, sw=.9) + path("M2.6 -30L24 -9.4H13L9 -19Z", red, stroke=dk, sw=.9)
    out = poly([(0, -31), (31, 0), (0, 31), (-31, 0)], paper, stroke=dk, sw=1.2) + q
    out += path("M-29.6 2.4H-13V10L-7 24.6Z", red, stroke=dk, sw=.9) + path("M29.6 2.4H13V10L7 24.6Z", red, stroke=dk, sw=.9)
    out += path("M-22.6 -15.6H-10L0 -23.6L10 -15.6H22.6L15.4 -4V9L0 24.6L-15.4 9V-4Z", gold, stroke=dk, sw=1.3, join="round")
    out += path("M-13 -5.6H13V8.4L0 21.6L-13 8.4Z", dk) + lab(0, -8, "K", 8.6, dk, None, SANS, "900").replace('x="0"', 'x="-10.4"') + lab(0, -8.8, "OF", 5, dk, 6, SANS, "900") + lab(10.6, -8, "C", 8.6, dk, None, SANS, "900")
    out += path("M-1.8 0H1.8V17H-1.8ZM-.7 0V17M.7 0V17", gold, stroke=paper, sw=.5) + path("M-5 -3.4C-2 -1.6 2 -1.6 5 -3.4C6 0 5 2.6 3.6 3C1 1.6 -1 1.6 -1.8 2Z", paper)
    return out + path("M-9.6 -2.8L6 12M-8.8 1L-5.8 -2", "none", stroke=paper, sw=1.2) + path("M8.8 -1L-6 12.6M-10 8C-9.6 12.6 -6 14 -2.8 12.4", "none", stroke=paper, sw=1.2) + circle(9.6, -1.8, 1.4, "none", stroke=paper, sw=.8)


def freemason(c="#1d1a1b", letter="G", gap=None):
    """The square and compasses in one flat colour; pass `gap`, the plate's colour, to part them where they cross."""
    leg = path("M-1.6 -25L3 -23L-15.4 11L-23 18.6L-21 8.4Z", c, stroke=gap, sw=1.2 if gap else None)
    sq = path("M-30 1.6L-24 -4.4L0 19.4L24 -4.4L30 1.6L0 31Z", c, stroke=gap, sw=1.2 if gap else None)
    out = leg + flip(leg) + sq + circle(0, -26, 4, "none", stroke=c, sw=2.6)
    return out + lab(0, 9.4, letter, 25, c, 18, SLABF, "800")


def telephone_pioneers(ink=INK, paper=BUFF):
    """A lettered triangle round a bell."""
    out = path("M0 -30L30 26.6H-30Z", paper, stroke=ink, sw=1.6, join="round") + path("M0 -16L17.4 19H-17.4Z", paper, stroke=ink, sw=1.4, join="round")
    out += path("M-10 13.6C-8.4 11.6 -7.6 9 -7 4C-6.6 -1 -4 -3.4 0 -3.6C4 -3.4 6.6 -1 7 4C7.6 9 8.4 11.6 10 13.6Z", ink) + rect(-10.4, 14.2, 20.8, 1.7, ink, .8) + circle(0, 16.6, 1.8, ink) + path("M-2.6 -4.6V-6.6C-1.6 -8.6 1.6 -8.6 2.6 -6.6V-4.6", "none", stroke=ink, sw=1.6)
    out += path("M-6.4 5H6.4M-7.4 9.6H7.4M-5.6 1H5.6", "none", stroke=paper, sw=.7) + lab(0, 25.4, "OF AMERICA", 5, ink, 36, SANS, "700")
    out += g(lab(0, 0, "TELEPHONE", 5.4, ink, 34, SANS, "700"), -13.9, 4.6, rotate=-62) + g(lab(0, 0, "PIONEERS", 5.4, ink, 32, SANS, "700"), 13.9, 4.4, rotate=62)
    return out + circle(0, -21, 1.4, ink) + circle(-24, 22.6, 1.4, ink) + circle(24, 22.6, 1.4, ink)


def horse_team(c="#b98a5a", dk=INK, mane=INK):
    """Two draft horses' heads in harness, looking out; 44 wide, 26 tall, base on 0."""
    h = path("M-1 0V-19C-4 -21 -6 -22 -8 -22.4L-9 -26L-11.4 -22C-14 -21 -15 -18 -16 -14L-22 -5C-22.6 -2.4 -20.6 -.4 -18.4 -.6L-14 -3.4C-12 -4 -11 -3 -10.4 0Z", c, stroke=dk, sw=1, join="round")
    h += path("M-9 -26C-5 -26 -1 -24 -1 -21V-8C-3 -12 -5 -17 -9 -22Z", mane) + circle(-13.4, -15.6, .9, dk) + circle(-20, -3.6, .7, dk) + path("M-17.6 -11.4L-12.6 -6.6L-7 -20M-12.6 -6.6L-10 -1", "none", stroke=dk, sw=.8)
    return both(h)


def teamsters(ink=INK, paper=BUFF, horse=None, words="INTERNATIONAL BROTHERHOOD OF TEAMSTERS"):
    """Two horses' heads over a spoked wheel."""
    out = g(horse_team(horse or paper, ink, ink), 0, -6, 1) + circle(0, 13, 20, paper, stroke=ink, sw=1.4) + circle(0, 13, 14, paper, stroke=ink, sw=1.2)
    out += g(spin(path("M-1 -4L-1.7 -13.4H1.7L1 -4Z", ink), 12), 0, 13) + circle(0, 13, 4.6, paper, stroke=ink, sw=1.4) + circle(0, 13, 1.8, ink)
    return out + ins.arc_text(words, 15.4, 0, 3.1, ink, span=306, family=OLDSERIF, weight="700", cy=13)


# ------------------------------------------------------------------ fire and police

_ARM_ROUND = "M-19 -23C-14 -27 -8 -30 0 -30C8 -30 14 -27 19 -23L8.6 -11.6H-8.6Z"
_ARM_POINT = "M-9 -13C-10.6 -18 -14.6 -21.4 -21 -23.6C-13 -26 -5 -29 0 -31C5 -29 13 -26 21 -23.6C14.6 -21.4 10.6 -18 9 -13Z"


def fire_union(fill, edge, centre, letters=("F", "A", "", "I"), ink=INK, mid="F", rim=None, sw=1.6, ring_words=None, ring_fill=None, size=12, mid_ink=None, pointed=True, family=SLABF, foot=(), r=15):
    """A union firefighters' cross: letters on the arms (top, right, bottom, left), a lettered ring, a letter in the middle."""
    arm = _ARM_POINT if pointed else _ARM_ROUND
    out = ""
    for c, w in ((rim, sw * 2 + 3), (edge, sw * 2), (fill, 0)):
        if c:
            out += spin(path(arm, c, stroke=c if w else None, sw=w or None, join="round"), 4) + circle(0, 0, r + w / 2, c)
    out += circle(0, 0, r, ring_fill or fill, stroke=edge, sw=sw * .7) + circle(0, 0, r * .62, centre, stroke=edge, sw=sw * .6)
    if ring_words:
        out += ins.arc_text(ring_words, r * .7, 0, r * .22, ink, span=300, family=SANS, weight="800")
    if mid:
        out += lab(0, r * .36, mid, r * 1.0, mid_ink or ink, None, family, "900")
    for ch, (x, y) in zip(letters, ((0, -18.6), (22.4, size * .36), (0, 18.6 + size * .72), (-22.4, size * .36))):
        if ch:
            out += lab(x, y, ch, size, ink, None, family, "900")
    return out + "".join(lab(0, 20.6 + i * 4.6, t, 4.4, ink, None, SANS, "800") for i, t in enumerate(foot))


def scroll_shield(c, dk, lt):
    """A broad scrolled badge, 58 wide and 62 tall."""
    d = "M0 -31C4 -27 9 -26 14 -28L19 -30L22 -24C24 -21 27 -20 29 -20C27 -14 27 -8 29 -2C31 6 27 14 20 19C13 24 6 25 3 29L0 32L-3 29C-6 25 -13 24 -20 19C-27 14 -31 6 -29 -2C-27 -8 -27 -14 -29 -20C-27 -20 -24 -21 -22 -24L-19 -30L-14 -28C-9 -26 -4 -27 0 -31Z"
    out = path(d, c, stroke=dk, sw=1.2, join="round") + g(path(d, "none", stroke=lt, sw=.9, join="round"), 0, 0, .91)
    for i in range(4):
        out += both(pen(f"{-24 + i * 2.6},{-6 + i * 6} {-22 + i * 3},{2 + i * 5} {-16 + i * 3},{8 + i * 4} {-12 + i * 3},{8.6 + i * 4.6}", dk, .7))
    return out


# ------------------------------------------------------------------ causes

def donate_life(sky="#a5c8e8", grass="#b9d47a", ink=INK, w=46):
    """The square green-and-blue mark in plain lettering."""
    h = w * .98
    a = path(f"M{-w / 2} {-h * .02:.1f}C{-w * .2:.1f} {-h * .1:.1f} {w * .2:.1f} {-h * .1:.1f} {w / 2} {-h * .02:.1f}V{h / 2:.1f}H{-w / 2}Z", grass, stroke=ink, sw=2)
    out = rect(-w / 2, -h / 2, w, h, sky) + a + pen(f"{-w * .02:.1f},{-h * .04:.1f} {w * .03:.1f},{-h * .07:.1f} {w * .03:.1f},{0} {-w * .06:.1f},{0} {-w * .05:.1f},{-h * .12:.1f} {w * .07:.1f},{-h * .11:.1f}", ink, 1.6)
    out += rect(-w / 2, -h / 2, w, h, "none", stroke=ink, sw=3)
    imp = "Impact,'Arial Narrow Bold','Arial Black',sans-serif"
    return out + lab(0, -h * .19, "DONATE", w * .27, ink, w * .8, imp, "700") + lab(0, h * .4, "LIFE", w * .42, ink, w * .72, imp, "700")


def realtor(blue="#1f6ab0", paper=WHITE, word=True):
    """The block R in its square, 40 wide."""
    out = rect(-20, -24, 40, 42, blue) + rect(-14, -18, 9, 30, paper) + path("M-2.6 -18H4C14 -18 14 -3 6 -1.6L14 12H5.6L-2.6 -1Z", paper) + path("M-2.6 -11.4V-7H3.4C5.6 -7 5.6 -11.4 3.4 -11.4Z", blue)
    return out + (lab(0, 26.6, "REALTOR®", 8, blue, 40, SANS, "500") if word else "")


def crossed_heart_kids(c="#d8202e", kids=None):
    """Two crayon-drawn children's faces, on a heart when c is set."""
    import ok_interest
    out = path("M0 34C-8 24 -34 6 -32 -14C-30 -30 -8 -32 0 -16C8 -32 30 -30 32 -14C34 6 8 24 0 34Z", c) if c else ""
    return out + (kids or g(ok_interest.crayon_kids("#17161a", "#a99ad8", "#f7f2ea"), -29, -22, .66))


def friends_of_coal(ink=INK, blue="#2a8ac8"):
    """The coal industry group's oval with a black swoosh; 66 wide, 44 tall."""
    return oval(33, 22, WHITE, stroke=ink, sw=1.6) + path("M-18 -6C-26 6 -14 17 16 9C-6 11 -18 4 -18 -6Z", ink) + lab(4, -2, "Friends", 11.4, blue, 38, SANS, "800") + lab(6, 8, "of Coal", 9.4, blue, 27, SANS, "700")


def down_syndrome(blue="#1f5ac0", gold="#f2c22c", heart="#2fb4e0"):
    """Two crossed capsules, blue and gold, and a small heart lettered 21; 52 wide, 58 tall."""
    out = path("M-14 -22A8 8 0 0 1 2 -22V6H-14Z", blue) + path("M-14 -10H2V8H-14A9 9 0 0 1 -14 -10Z", blue) + path("M2 -10H10A9 9 0 0 1 10 8H2Z", gold) + path("M-14 8H2V20A8 8 0 0 1 -14 20Z", gold) + path("M-14 -10H2V8H-14Z", blue)
    return out + g(path("M0 9C-10 2 -11 -7 -5 -8C-2 -8 0 -5 0 -5C0 -5 2 -8 5 -8C11 -7 10 2 0 9Z", heart), 18, -22) + lab(18, -20.6, "21", 6, WHITE, None, SANS, "800")


def habitat(green="#5aaa3c", blue="#1f7a9c"):
    """Three people with arms raised under a pitched roof; 66 wide, 50 tall."""
    out = path("M-32 -10L4 -26L34 -14L34 -8L4 -19L-26 -6V12L-32 8Z", green)
    for x, s in ((-12, .92), (4, 1.08), (20, .92)):
        out += g(circle(0, -12, 3.6, blue) + path("M-9 -11L-3 -5H3L9 -11L11 -9L4 -1V20H.8V8H-.8V20H-4V-1L-11 -9Z", blue), x, 4, s)
    return out


def lifebuoy(r=30, c="#d8202c", paper=WHITE, ink=INK, words=("", ""), body="", family=SANS):
    """A life ring seen face on, four white bands on a coloured ring, a scene in its middle."""
    w = r * .34
    out = circle(0, 0, r - w / 2, "none", stroke=ink, sw=w + 2) + circle(0, 0, r - w / 2, "none", stroke=c, sw=w)
    out += spin(path(f"M{-w * .42:.1f} {-r + .3:.1f}H{w * .42:.1f}V{-r + w - .3:.1f}H{-w * .42:.1f}Z", paper, stroke=ink, sw=.6), 4, 45)
    base = r - w / 2 - r * .1
    for t, mid, inside in ((words[0], 0, False), (words[1], 180, True)):
        if t:
            out += ins.arc_text(t, base, mid, r * .34, paper, span=64, family=family, weight="900", inside=inside)
    return body + out


def handprint(palm="#e8402c", fingers=("#e8702c", "#2a9ad8", "#8a4ab0", "#8ac43c"), thumb=None):
    """A child's painted handprint, a colour to each finger; 66 wide, 78 tall."""
    out = blob("-22,10 -26,4 -34,0 -36,6 -28,18 -20,34 -6,40 12,38 20,28 24,14 18,8 6,12 -6,6 -16,8", palm) + (blob("-36,6 -34,-2 -26,4 -22,12 -28,16", thumb) if thumb else "")
    for (x, y, r, l), c in zip(((-14, 0, -8, 32), (1, -2, 2, 36), (14, 0, 12, 32), (25, 8, 34, 26)), fingers):
        out += g(oval(4.6, l * .42, c, 0, -l * .5), x, y, rotate=r)
    return out


def nine_eight_eight(navy="#23346c", paper=WHITE):
    """The 988 lifeline's square in plain lettering, 60 across."""
    out = rect(-30, -31, 60, 62, navy) + rect(-26.4, -27.4, 52.8, 54.8, "none", stroke=paper, sw=1.4) + rect(-28, -2, 4, 10, navy)
    return out + "".join(lab(0, y, t, s, paper, w, SANS, "800") for t, y, s, w in (("988", -5, 21, 38), ("SUICIDE", 5, 8, 38), ("& CRISIS", 13.4, 8, 38), ("LIFELINE", 21.8, 8, 38)))
