"""Fraternity and sorority emblems shared by several states' plates: plain
heraldic drawings with the group's Greek letters in its colours, each round the
origin. The size is on the function."""

import math

import emblems as em
import insignia as ins
from kit import SANS, circle, g, line, path, rect, star
from lettering import lab

SERIF = "'Times New Roman',Times,Georgia,serif"
INK = "#1c1b1f"


def _clip(k, d):
    cid = k.id("coat")
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    return cid


def ivy(green="#1f6a58", pink="#eba6a4", pearl="#f7f8f6", rim="#2a7a66"):
    """An ivy leaf lettered A, K, A inside a border of pearls; 82 wide and 82 tall."""
    out, pts = "", []
    corners = ((0, -38), (12.6, -24), (15, -9), (28, -6), (38, 0), (30, 12), (22, 22), (10, 28), (0, 36))
    for (x0, y0), (x1, y1) in zip(corners, corners[1:]):
        n = max(1, round(math.hypot(x1 - x0, y1 - y0) / 7.6))
        pts += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n)]
    pts.append(corners[-1])
    out += "".join(circle(round(sx * x, 1), round(y, 1), 4.1, pearl, stroke=rim, sw=1) for x, y in pts for sx in ((1, -1) if x > .5 else (1,)))
    leaf = "M0 -27 C4 -20 8 -14 9.6 -6 C11 1 13 3 27 1 C24 8 20 14 17 20 C10 23 4 24 0 28 C-4 24 -10 23 -17 20 C-20 14 -24 8 -27 1 C-13 3 -11 1 -9.6 -6 C-8 -14 -4 -20 0 -27 Z"
    out += path(leaf, green, stroke=pink, sw=3.4, join="round") + path(leaf, green)
    return out + lab(0, -4, "K", 12, "#ffffff", None, SERIF, "700") + g(lab(0, 0, "A", 11, "#ffffff", None, SERIF, "700"), -14.6, 15.6, rotate=-28) + g(lab(0, 0, "A", 11, "#ffffff", None, SERIF, "700"), 14.6, 15.6, rotate=28)


def alpha_crest(k, gold="#c9a052", dk="#2a2116", rose="#b8323a"):
    """Quartered gold and black shield, helm, roses and leafy mantle; 58 wide, 82 tall."""
    d = "M-17 -11 C-11 -9 -5 -10 0 -13 C5 -10 11 -9 17 -11 L17 8 C17 20 8 25 0 29 C-8 25 -17 20 -17 8 Z"
    cid = _clip(k, d)
    out = ""
    for x, y, s, r in ((-20, -8, 1.1, -50), (-23, 0, 1.1, -80), (-22, 9, 1.1, -100), (-19, 18, 1, -125), (-15, -17, 1.1, -30), (-9, -22, 1, -14), (-25, -13, .8, -40), (-18, -23, .8, -20)):
        for sx in (1, -1):
            out += g(path("M0 0 C-7 -3 -8 -10 -3 -13 C-3 -9 0 -9 1 -13 C6 -11 7 -4 0 0 Z", gold, stroke=dk, sw=.8), sx * x, y, sx * s, sy=s, rotate=sx * r)
    out += path("M-5 -24 L-9 -37 M5 -24 L9 -37", "none", stroke="#4a6a3a", sw=1.3) + circle(-9, -38, 3, rose, stroke=dk, sw=.6) + circle(9, -38, 3, rose, stroke=dk, sw=.6) + g(em.helm("#6a6a74", INK), 0, -13, .95)
    out += f'<g clip-path="url(#{cid})">' + rect(-18, -14, 18, 20, gold) + rect(0, -14, 18, 20, dk) + rect(-18, 1, 18, 6, dk) + rect(0, 1, 18, 6, gold) + rect(-18, 7, 18, 24, gold) + rect(0, 7, 18, 24, dk) + "".join(rect(-17 + i * 4.4, -.6, 2.4, 2, dk if i < 4 else gold) for i in range(8)) + "</g>"
    out += path(d, "none", stroke=dk, sw=1.2) + "".join(path(f"M{x} {y} c-2 -3.4 .4 -7 2.6 -6.4 c1.8 .6 1.6 3.4 .4 6.4 Z", "#f2ead6", stroke=dk, sw=.4) for x, y in ((-9.6, -2), (7, -2), (-1, 20)))
    return out + em.scroll(0, 34, 40, 6, "", gold, dk, INK, 3, .5) + ins.arc_text("ΑΛΦΑ ΦΙ ΑΛΦΑ", 60, 180, 3.8, dk, span=30, inside=True, cx=0, cy=-24.6)


def delta_crest(c="#a51d2a", w="#fbf6f6"):
    """A torch and shield under a lady's bust, laurels and a ribbon; 60 wide, 86 tall."""
    out = em.laurel(0, 0, 22.6, w, c, 126, 218, 9, 1) + em.laurel(0, 0, 22.6, w, c, 54, -38, 9, 1)
    d = "M-17 -20 C-10 -16 -4 -17 0 -21 C4 -17 10 -16 17 -20 C16 -10 20 -2 17 8 C14 18 7 22 0 28 C-7 22 -14 18 -17 8 C-20 -2 -16 -10 -17 -20 Z"
    out += path(d, w, stroke=c, sw=2.2) + g(path(d, c), 0, .6, .84) + path("M-13 -12 L0 -17 L13 -12 L8 -3 L-8 -3 Z", w) + path("M-11 8 L0 1 L12 8 L8 16 L0 22 L-8 16 Z", c, stroke=w, sw=.9)
    out += g(em.torch(27, w, c, w, c), 0, 15, 1) + path("M-13 -10 L-5 -3 M13 -10 C9 -13 7 -9 9 -6 L5 -2", "none", stroke=w, sw=1.3)
    out += path("M-10 -22 C-9 -28 -5 -30 -4 -33 C-7 -37 -4 -42 1 -42 C6 -42 8 -38 6 -34 C6 -32 5 -31 3 -30 C6 -28 9 -27 10 -22 C6 -20 -6 -20 -10 -22 Z", w, stroke=c, sw=1.1) + path("M-4 -36 C-2 -33 -2 -30 -5 -27 M-1 -39 C3 -38 5 -36 5 -33 M-6 -24 C-2 -27 3 -27 7 -24", "none", stroke=c, sw=.8)
    out += path("M-30 13 L-22 10 C-18 24 -9 31 0 32 C9 31 18 24 22 10 L30 13 C25 32 13 42 0 43 C-13 42 -25 32 -30 13 Z", c, stroke=w, sw=.9)
    return out + ins.arc_text("ΔΕΛΤΑ ΣΙΓΜΑ ΘΕΤΑ", 23.8, 180, 6.2, w, span=124, family=SANS, weight="800", inside=True, cx=0, cy=11.6)


def kappa_crest(red="#c0202c", gold="#c9a85a", dk=INK):
    """A shield in red, white and gold under a knight's helm, motto below; 54 wide, 74 tall."""
    d = "M-23 -18 C-15 -14 -7 -15 0 -20 C7 -15 15 -14 23 -18 C19 -12 18 -8 20 0 C22 12 16 22 0 30 C-16 22 -22 12 -20 0 C-18 -8 -19 -12 -23 -18 Z"
    out = g(em.helm(gold, dk), 0, -16, 1.25) + path(d, "#fbfaf6", stroke=dk, sw=1.4)
    out += path("M-19.8 -3 L-6 -3 L-6 26.6 C-16 21 -21 12 -20 0 Z", red) + path("M19.8 -3 L6 -3 L6 26.6 C16 21 21 12 20 0 Z", gold) + path("M-20 -3 L20 -3 M-6 -3 L-6 27 M6 -3 L6 27", "none", stroke=dk, sw=.9)
    out += em.ellipse(0, -9, 7.6, 2.6, "#fbfaf6", stroke=dk, sw=.7) + star(-13, -10, 2.2, gold, stroke=dk, sw=.5) + star(13, -10, 2.2, gold, stroke=dk, sw=.5)
    out += rect(-2.8, 1, 5.6, 17, "#fbfaf6", 1, stroke=dk, sw=.9) + path("M-1.6 5 L1.6 5 M-1.6 9 L1.6 9 M-1.6 13 L1.6 13 M-4 20 L4 20", "none", stroke=dk, sw=.8)
    out += path("M-17 8 C-14 5 -11 8 -8.6 6 L-8.6 11 C-11 13 -14 10 -17 13 Z", "#fbfaf6", stroke=dk, sw=.5) + path("M8.6 14 L17 5 M9 6 L15 13", "none", stroke="#fbfaf6", sw=1.6)
    return out + em.scroll(0, 32, 50, 7.4, "ACHIEVEMENT", "#fbfaf6", dk, dk, 4.4, .6)


def omega_crest(purple="#6a3f84", green="#2a5a3c", dk=INK, letters=True):
    """A purple shield on crossed swords in an oak wreath, helm above; 68 wide,
    76 tall, with the letters below to 96."""
    out = em.laurel(0, 0, 28.4, green, "#14301f", 98, 262, 17, 1.2) + em.laurel(0, 0, 28.4, green, "#14301f", 82, -82, 17, 1.2)
    out += "".join(g(path("M-1.3 -40 L1.3 -40 L1.6 -30 L4 -29 L4 -27 L1.4 -27 L1.2 40 L0 43 L-1.2 40 L-1.4 -27 L-4 -27 L-4 -29 L-1.6 -30 Z", "#eceef2", stroke=dk, sw=.7), rotate=a) for a in (42, -42))
    d = "M-15 -14 C-9 -11 -5 -12 0 -15 C5 -12 9 -11 15 -14 C19 -8 13 -4 16 4 C16 12 8 17 0 20 C-8 17 -16 12 -16 4 C-13 -4 -19 -8 -15 -14 Z"
    out += path(d, purple, stroke=dk, sw=1.2) + "".join(circle(round(13.6 * math.cos(math.radians(a)), 1), round(2 + 13.6 * math.sin(math.radians(a)), 1), .9, "#e9e2f0") for a in range(0, 360, 24)) + g(path(d, "none", stroke="#e9e2f0", sw=1), 0, 1, .62)
    out += star(0, -2, 3.6, "#e9e2f0") + path("M-5 5 L5 5 M-4 8.4 L4 8.4", "none", stroke="#e9e2f0", sw=1.3) + path("M-9 25 C-4 22 4 22 9 25 L8 29 L-8 29 Z", purple, stroke=dk, sw=.6) + g(em.helm("#eceef2", dk), 0, -14, 1.25)
    return out + (lab(0, 54, "ΩΨΦ", 21, purple, 60, SERIF, "700", stroke=dk, sw=1.6) + lab(0, 54, "ΩΨΦ", 21, purple, 60, SERIF, "700") if letters else "")


def sigma_crest(c="#22306e", w="#eef0f6"):
    """A banded shield under a dove and a fan of rays; 52 wide, 80 tall."""
    fan = path("M-26 -18 C-24 -34 -12 -40 0 -40 C12 -40 24 -34 26 -18 C16 -24 -16 -24 -26 -18 Z", c) + "".join(line(round(12 * math.cos(math.radians(a)), 1), round(-18 + 9 * math.sin(math.radians(a)), 1), round(24 * math.cos(math.radians(a)), 1), round(-18 + 20 * math.sin(math.radians(a)), 1), w, .7) for a in range(-160, -15, 13))
    out = fan + path("M-10 -26 C-6 -24 -4 -24 -1 -21 C2 -25 6 -27 11 -27 C7 -23 5 -19 1 -17 C-2 -17 -5 -20 -10 -26 Z", w)
    d = "M-21 -17 C-14 -15 -7 -15 0 -18 C7 -15 14 -15 21 -17 L20 16 C12 17 6 18 0 21 C-6 18 -12 17 -20 16 Z"
    out += path(d, w, stroke=c, sw=1.8) + path("M-19.6 -14 L-13 -15 L20 11 L20 16 L14 16.6 L-19.6 -9 Z", "none", stroke=c, sw=1.2) + g(lab(0, 2.6, "ΦΒΣ", 8, c, 20, SERIF, "700"), .6, 1, rotate=38)
    out += star(1, -13, 2.4, "none", stroke=c, sw=.8) + star(13, -3, 2.6, "none", stroke=c, sw=.8) + path("M4 -8 l7 0 M8 -5 l4 0 M-15 3 l5 -2 l2 3 M-16 9 q4 -2 8 0 q3 2 7 0", "none", stroke=c, sw=.8)
    out += path("M-20 16 C-24 18 -26 16 -27 20 L-21 22 L-26 28 C-20 27 -16 24 -14 20 M20 16 C24 18 26 16 27 20 L21 22 L26 28 C20 27 16 24 14 20", w, stroke=c, sw=1)
    return out + path("M-15 19 C-10 25 10 25 15 19 L16 30 C8 40 -8 40 -16 30 Z", c, stroke=c, sw=.8) + path("M-12 25 C-6 29 6 29 12 25", "none", stroke=w, sw=.8) + lab(0, 33, "1914", 6, w, 16, SERIF, "700")


def zeta_crest(c="#2a3a80", w="#eef1fa"):
    """A three-part shield lettered ZΦB with rays and a dove above; 50 wide, 66 tall."""
    out = path("".join(f"M{12 * math.cos(math.radians(a)):.1f} {-22 + 8 * math.sin(math.radians(a)):.1f} L{21 * math.cos(math.radians(a)):.1f} {-22 + 13 * math.sin(math.radians(a)):.1f} " for a in range(-172, -4, 8)), "none", stroke=c, sw=.9)
    d = "M-23 -20 C-16 -19 -10 -19 0 -23 C10 -19 16 -19 23 -20 C20 -10 24 0 22 9 C18 20 8 24 0 30 C-8 24 -18 20 -22 9 C-24 0 -20 -10 -23 -20 Z"
    out += path(d, w, stroke=c, sw=1.5) + path("M-11 -20 L-11 23 M11 -20 L11 23", "none", stroke=c, sw=1) + path("M-10 -28 C-5 -27 -2 -29 2 -28 C5 -31 9 -32 12 -31 C9 -28 6 -25 0 -24 C-4 -24 -8 -25 -10 -28 Z", c)
    out += "".join(star(x, y, 2.4, c) for x, y in ((-5, -14), (5, -14), (0, -9), (-16.6, -11), (16.6, -11))) + lab(0, 6, "ΖΦΒ", 11.6, c, 20, SERIF, "700")
    out += "".join(path(f"M{x - 1.7} -5 L{x + 1.7} -5 L{x + 1} 13 L{x - 1} 13 Z", c) + circle(x, -6.6, 2, c) for x in (-16.6, 16.6))
    return out + path("M-8 14 C-5 12 -2 12.4 0 14 C2 12.4 5 12 8 14 L8 21 C5 19 2 19.4 0 21 C-2 19.4 -5 19 -8 21 Z", w, stroke=c, sw=1.1) + path("M0 14 L0 21 M-5.6 16 L-2 16.6 M2 16.6 L5.6 16", "none", stroke=c, sw=.8)


def beta_oval(field="#eedd2e", dk=INK, w="#f7f6ee"):
    """A bend-striped shield over a scroll on a yellow oval; 68 wide, 88 tall."""
    out = em.ellipse(0, 0, 33.6, 43.6, field, stroke=dk, sw=1.2)
    d = "M-18.6 -23 L18.6 -23 C19 -8 18 2 12 9 C8 12 4 13 0 15 C-4 13 -8 12 -12 9 C-18 2 -19 -8 -18.6 -23 Z"
    out += path(d, w, stroke=dk, sw=1.6) + path("M8 -22 L14 -22 L-7 11 L-12 9 Z", dk) + path("M-15 -14 q3 -3 6 0 q3 3 6 0 M-14 -10 l8 0 M-12 -6 l4 0", "none", stroke=dk, sw=1) + "".join(circle(x, y, .7, dk) for x, y in ((12, -10), (9, -4), (13, -4), (6, 2), (10, 3), (3, 8), (6, 8), (14, -15)))
    out += path("M-12 -29 C-8 -35 -4 -30 0 -34 C4 -30 8 -35 12 -29 C8 -26 -8 -26 -12 -29 Z", w, stroke=dk, sw=1)
    return out + em.scroll(0, 22, 40, 7, "", w, dk, dk, 4.6, .6) + path("M-10 29 C-5 25 5 25 10 29 L7 34 L-7 34 Z", w, stroke=dk, sw=1) + lab(0, 33, "ΒΣΦ", 5.6, dk, 13, SERIF, "700")
