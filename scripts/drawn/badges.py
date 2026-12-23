"""Service, lodge and club badges several states' plates share: fire and police
badges, lodge emblems, cause ribbons. Generic drawings in the usual colours; no
organisation's own artwork is traced. Unless noted each is drawn round the
origin; the size is on the function."""

import math

import emblems as em
import insignia as ins
from kit import OLDSERIF, SANS, circle, g, line, path, poly, rect, star
from lettering import lab

BLK = "#1b1b1e"
GOLD, NAVY, RED = "#e0a63a", "#1d2a5c", "#b3222c"
SLABF = "Rockwell,'Bookman Old Style',Georgia,serif"


def pol(r, a):
    """The point at radius r, a degrees clockwise from the top."""
    t = math.radians(a - 90)
    return round(r * math.cos(t), 2), round(r * math.sin(t), 2)


def fire_cross(fill=GOLD, edge=BLK, centre=RED, letter="F", arms="", foot=(), ring=None, pointed=True, sw=1.6, lc=None, words=False, centre_edge=None):
    """The firefighters' cross: four flared arms round a lettered disc; 66 across."""
    d = ("M-19.6 -22.6 C-13 -24.4 -6 -28.4 0 -32.4 C6 -28.4 13 -24.4 19.6 -22.6 L10 -12.6 C5 -17 -5 -17 -10 -12.6 Z" if pointed else
         "M-19 -23 C-9 -33 9 -33 19 -23 L11 -12.6 C6 -17.6 -6 -17.6 -11 -12.6 Z")
    out = "".join(g(path(d, fill, stroke=edge, sw=sw, join="round"), rotate=a) for a in (0, 90, 180, 270))
    out += circle(0, 0, 15.6, ring or fill, stroke=edge, sw=sw * .9) + circle(0, 0, 11.4, centre, stroke=centre_edge or edge, sw=sw * .7)
    out += lab(0, 6, letter, 17, lc or edge, None, OLDSERIF, "700")
    if words:
        out += "".join(circle(*pol(13.5, a), .55, edge) for a in range(0, 360, 20))
    for ch, x, y in arms:
        out += lab(x, y, ch, 12.6, edge, None, SLABF, "900")
    for i, t in enumerate(foot):
        out += lab(0, 24 + i * 5.4, t, 5.6, edge, None, OLDSERIF, "700")
    return out


def fire_helmet(fill="#f3f4f7", c="#c0555c", n="7"):
    """A leather fire helmet from the side, front piece to the right; 54 wide, 38 tall."""
    out = path("M-15 6 C-14 -8 -4 -16 8 -17 C16 -16 21 -8 21 4 Z", fill, stroke=c, sw=1.4, join="round")
    out += path("M2 -17 C2 -21 8 -22 10 -18 L9 -16 Z", fill, stroke=c, sw=1.1)
    out += path("M-15 6 C-20 8 -26 12 -27 17 C-26 20 -22 21 -16 21 C-8 20 -2 14 4 9 C12 7 20 7 26 3 C25 0 23 2 20 3 C8 5 -4 5 -15 6 Z", fill, stroke=c, sw=1.4, join="round")
    out += path("M-9 4 C-8 -6 -2 -12 5 -15 M-3 4 C-2 -5 3 -11 7 -14 M-20 16 C-14 16 -8 13 -4 10 M-22 12.6 L-15 10", "none", stroke=c, sw=.9)
    return out + path("M7 -11 C11 -9 15 -10 18 -12 C20 -6 20 0 18 6 L14 8 L9 6 C7 0 6 -6 7 -11 Z", fill, stroke=c, sw=1.3) + lab(13, 2.4, n, 9.6, c, None, SANS, "900")


def police_shield(c=NAVY, paper="#f6f7fb"):
    """An oval officer's shield with an eagle on top; 24 wide, 34 tall."""
    out = path("M0 -17 C6 -17 11 -12 11.6 -3 C12 6 7 13 0 17 C-7 13 -12 6 -11.6 -3 C-11 -12 -6 -17 0 -17 Z", paper, stroke=c, sw=1.5)
    out += path("M0 -15 C5 -15 9.4 -10 9.8 -3 C10 5 6 11 0 14.6 C-6 11 -10 5 -9.8 -3 C-9.4 -10 -5 -15 0 -15 Z", "none", stroke=c, sw=.6)
    out += g(ins.eagle_up(c, paper, paper, paper, shield=False), 0, -10, .13) + circle(0, 1.6, 4.8, paper, stroke=c, sw=1.1) + star(0, 1.8, 3, c)
    return out + rect(-8.6, -6.6, 17.2, 3, c, .8) + rect(-7, 8.4, 14, 2.8, c, .8) + lab(0, -4.3, "POLICE", 2.6, paper, 12)


def sheriff_star(c=NAVY, paper="#f6f7fb", points=6, disc=True):
    """A ball-tipped sheriff's star; 32 across."""
    out = "".join(circle(*pol(15.8, i * 360 / points), 1.7, paper, stroke=c, sw=.8) for i in range(points))
    out += star(0, 0, 15, paper, .56 if points == 6 else .45, points=points, stroke=c, sw=1.6) + star(0, 0, 11.4, "none", .56 if points == 6 else .45, points=points, stroke=c, sw=.5)
    return out + (circle(0, 0, 6, c) + circle(0, 0, 4, paper) + star(0, .2, 2.8, c) if disc else "")


def oes_star(r=30, edge=BLK, altar=True, cols=("#f4f4f6", "#2b7a45", "#c8303a", "#2a3f9c", "#edd12c")):
    """The five-coloured star, white point down, an altar at its middle."""
    out, inner = "", .4 * r
    for i, c in enumerate(cols):
        a = 180 + i * 72
        out += poly([(0, 0), pol(inner, a - 36), pol(r, a), pol(inner, a + 36)], c, stroke=edge, sw=.6)
    out += poly([pol(inner, i * 72) for i in range(5)], "#f8f8fa", stroke=edge, sw=.7)
    if altar:
        out += path(f"M{-.13 * r:.1f} {.12 * r:.1f} L{.13 * r:.1f} {.12 * r:.1f} L{.1 * r:.1f} {-.06 * r:.1f} L{-.1 * r:.1f} {-.06 * r:.1f} Z M{-.15 * r:.1f} {-.1 * r:.1f} L{.15 * r:.1f} {-.1 * r:.1f} "
                    f"L{.15 * r:.1f} {-.05 * r:.1f} L{-.15 * r:.1f} {-.05 * r:.1f} Z", edge)
    return out


def arch_ribbon(cx, cy, r, letters, fill, ink, size=9, span=86, h=11, up=True):
    """A folded ribbon bent round a circle, one letter to a panel."""
    out, n = "", len(letters)
    mid = 0 if up else 180
    for i, ch in enumerate(letters):
        a = mid + (i - (n - 1) / 2) * span / n * (1 if up else -1)
        x, y = pol(r, a)
        rot = a if up else a - 180
        body = path(f"M{-h * .78:.1f} {-h * .5:.1f} L{h * .78:.1f} {-h * .5:.1f} L{h * .78:.1f} {h * .5:.1f} L{-h * .78:.1f} {h * .5:.1f} Z", fill, stroke=ink, sw=.5) + lab(0, h * .32, ch, size, ink)
        if i in (0, n - 1):
            s = -1 if (i == 0) else 1
            body = path(f"M{s * h * .5:.1f} {-h * .3:.1f} L{s * h * 1.35:.1f} {-h * .3:.1f} L{s * h * 1.1:.1f} {h * .25:.1f} L{s * h * 1.35:.1f} {h * .75:.1f} L{s * h * .5:.1f} {h * .75:.1f} Z",
                        fill, stroke=ink, sw=.5) + body
        out += g(body, cx + x, cy + y, rotate=round(rot, 1))
    return out


def fop_star(gold="#eb9f2e", navy="#26305c", paper="#f3f1fb"):
    """A gold star on a ring with navy inlays lettered F, O, P; 76 across."""
    out = circle(0, 2, 27, "none", stroke=gold, sw=5.4) + star(0, 0, 37, gold, .42)
    for i, t in enumerate(("O", "P", "", "", "F")):
        a = i * 72
        out += poly([pol(28, a), pol(13, a + 34), pol(13, a - 34)], navy)
        if t:
            x, y = pol(18.6, a)
            out += lab(x, y + 2.6, t, 7.4, gold, None, OLDSERIF, "700")
    x, y = pol(20, 216)
    out += path(f"M{x - 3.4:.1f} {y - 3:.1f} L{x + 3.4:.1f} {y - 3:.1f} L{x + 2.6:.1f} {y + 2:.1f} L{x:.1f} {y + 4:.1f} L{x - 2.6:.1f} {y + 2:.1f} Z", paper)
    x, y = pol(20, 144)
    out += line(x - 3, y - 2, x + 3, y + 2, gold, 1.6) + line(x + 3, y - 2, x - 3, y + 2, gold, 1.6)
    out += circle(0, 0, 14.4, paper, stroke=navy, sw=1) + circle(0, 0, 11, "none", stroke=navy, sw=.5)
    out += path("M-5 7 L-5 -1 L-7 -1 L-7 -5 L-4.6 -5 L-4.6 -3 L-1.6 -3 L-1.6 -6 L1.6 -6 L1.6 -3 L4.6 -3 L4.6 -5 L7 -5 L7 -1 L5 -1 L5 7 Z", gold, stroke=navy, sw=.6)
    return out + path("M-2 7 L-2 2.6 C-2 .6 2 .6 2 2.6 L2 7 Z", navy)


def wreath_star(gold="#c79a44", dk=NAVY, disc=NAVY, star_c="#f2ead2"):
    """A star on a dark disc in a laurel wreath; 58 across."""
    out = em.laurel(0, 0, 23, gold, dk, 176, 6, 13, 1.12) + em.laurel(0, 0, 23, gold, dk, 184, 354, 13, 1.12)
    return out + circle(0, 0, 17, disc) + circle(0, 0, 16, "none", stroke=gold, sw=2.4) + ins.facet_star(0, .6, 12, star_c, dk, "#ffffff")


def scimitar(blade="#d9ad6a", hilt="#a83232", gold="#f0cb3a", dk="#6a4a20", star_c="#a8283a"):
    """The Shrine's scimitar, crescent, sphinx head and hanging star; 60 wide, 58 tall."""
    out = path("M-14 -22 C-4 -16 10 -16 22 -26 L30 -20 C26 -12 14 -7 2 -8 C-6 -9 -11 -12 -14 -15 Z", blade, stroke=dk, sw=1, join="round")
    out += path("M-13 -25 C-9 -28 -14 -31 -17 -27 C-18 -24 -20 -22 -24 -23 C-29 -26 -32 -21 -28 -18 C-24 -18 -21 -17 -19 -15 C-21 -11 -17 -7 -13 -10 C-10 -13 -12 -20 -13 -25 Z", hilt, stroke="#6a1a1c", sw=1)
    out += path("M-8 0 C-20 6 -21 24 -8 31 C-6 32 -4 30 -6 28 C-13 21 -12 10 -3 5 Z M8 0 C20 6 21 24 8 31 C6 32 4 30 6 28 C13 21 12 10 3 5 Z", gold, stroke=dk, sw=1, join="round")
    out += line(0, -9, 0, -3, dk, 1.2) + path("M-7 -1 C-7 -6 7 -6 7 -1 L8 7 L3.4 9 L-3.4 9 L-8 7 Z", blade, stroke=dk, sw=.9)
    out += path("M-2.6 -1 C-2.6 -4 2.6 -4 2.6 -1 L2 3 L0 4.6 L-2 3 Z", "#f3e2bc", stroke=dk, sw=.5) + path("M-5.6 1 L-6.4 6 M5.6 1 L6.4 6", "none", stroke=dk, sw=.7)
    return out + line(0, 9, 0, 12, dk, .8) + star(0, 19, 8.4, star_c, .4, stroke="#5a141c", sw=.6)


def corn_seal(gold="#d9b52e", dk="#4a3a10", ink="#22264a", word="FFA"):
    """A cross-section of an ear of corn with an owl, plow and rising sun, an
    eagle over it; 64 wide and 82 tall, the disc centred on (0, 12)."""
    out = "".join(circle(round(27 * math.sin(math.radians(a)), 1), round(12 - 27 * math.cos(math.radians(a)), 1), 4.4, gold, stroke=dk, sw=.9) for a in range(0, 360, 15))
    out += circle(0, 12, 26, gold) + "".join(line(round(23.4 * math.sin(math.radians(a)), 1), round(12 - 23.4 * math.cos(math.radians(a)), 1),
                                                  round(26 * math.sin(math.radians(a)), 1), round(12 - 26 * math.cos(math.radians(a)), 1), dk, .7) for a in range(0, 360, 15))
    out += circle(0, 12, 22.6, "#e6c640", stroke=dk, sw=.7)
    out += "".join(line(0, 13, round(15 * math.cos(math.radians(a)), 1), round(13 - 12 * math.sin(math.radians(a)), 1), "#c9502c", .7) for a in range(10, 180, 16))
    out += path("M-7 13 C-7 5 7 5 7 13 Z", "#d2482a") + path("M-15 13 L15 13 L12 20 C4 23 -4 23 -12 20 Z", "#7a8a4a") + path("M-14 15 L14 15 M-13 18 L13 18", "none", stroke="#e6c640", sw=.8)
    out += path("M-4 14 C-5 7 -3 4 0 4 C3 4 5 7 4 14 Z", "#a8804a", stroke=dk, sw=.6) + circle(-1.5, 7.4, 1.1, "#fff") + circle(1.5, 7.4, 1.1, "#fff") + circle(-1.5, 7.4, .5, dk) + circle(1.5, 7.4, .5, dk)
    out += path("M-10 20 L6 16 L12 18 M4 16 L7 21 L-1 21 Z", ink, stroke=ink, sw=1.2)
    out += lab(0, 3, word, 7.4, ink, 15, SLABF, "900") + ins.arc_text("AGRICULTURAL", 18.2, 0, 5.4, ink, span=150, cx=0, cy=12) + ins.arc_text("EDUCATION", 18.4, 180, 5.4, ink, span=108, inside=True, cx=0, cy=12)
    return out + g(ins.eagle_up(gold, dk, "#f4f0e0"), 0, -29, .54)


def puzzle_ribbon(pts, w=12, cols=("#c42b35", "#2468a8", "#edcf3a", "#2b8fa8"), edge="#1f2430"):
    """An awareness ribbon along `pts`, patched with coloured puzzle pieces."""
    # walk the line at even steps
    step, walk = w * .5, []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d = math.hypot(x1 - x0, y1 - y0)
        n = max(1, round(d / step))
        walk += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n)]
    walk.append(pts[-1])
    norm = []
    for i, (x, y) in enumerate(walk):
        a, b = walk[max(0, i - 1)], walk[min(len(walk) - 1, i + 1)]
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        norm.append((-(b[1] - a[1]) / d, (b[0] - a[0]) / d))

    def at(i, v):
        return round(walk[i][0] + norm[i][0] * v * w, 2), round(walk[i][1] + norm[i][1] * v * w, 2)
    n = len(walk) - 1
    whole = [at(i, -.5) for i in range(n + 1)] + [at(i, .5) for i in range(n, -1, -1)]
    out = poly(whole, cols[0], stroke=edge, sw=2)
    for i in range(0, n, 2):
        j = min(n, i + 2)
        for s, off in ((-1, 0), (1, 2)):
            c = cols[(i // 2 + off + (i // 8)) % len(cols)]
            m = min(n, i + 1)
            out += poly([at(i, 0), at(m, 0), at(j, 0), at(j, s * .5), at(m, s * .5), at(i, s * .5)], c, stroke=edge, sw=.35)
    for i in range(2, n - 1, 2):
        for s, off in ((-1, 0), (1, 2)):
            c = cols[(i // 2 - 1 + off + ((i - 2) // 8)) % len(cols)]
            x, y = at(i, s * .25)
            out += circle(x, y, w * .11, c)
    return out


def scout_fleur(line_c="#b0454e", eagle="#5aa0b4", paper="#f0eff0"):
    """An outlined fleur-de-lis under a spread eagle; 74 wide and 74 tall."""
    d = ("M0 -37 C8 -26 14 -18 11 -9 C20 -18 35 -14 35 -2 C35 8 27 12 20 11 C22 14 21 18 17 20 C20 17 14 14 11 19 C12 25 5 27 0 36 C-5 27 -12 25 -11 19 C-14 14 -20 17 -17 20 C-21 18 -22 14 -20 11 "
         "C-27 12 -35 8 -35 -2 C-35 -14 -20 -18 -11 -9 C-14 -18 -8 -26 0 -37 Z")
    out = path(d, paper, stroke=line_c, sw=2.8, join="round") + path("M0 -29 L1.6 -10 L-1.6 -10 Z", line_c) + star(-26, 1, 3.6, line_c) + star(26, 1, 3.6, line_c)
    return out + g(ins.eagle_up(eagle, paper, eagle, eagle), 0, 5, .7)


def cap_shield(c="#2a2c30", red="#c0392c", paper="#f6f7fa"):
    """A dark shield with a three-bladed propeller in a white triangle; 32 wide, 38 tall."""
    out = path("M-15 -17 C-8 -20 8 -20 15 -17 C13 -11 17 -4 15.6 5 C14 13 6 16 0 20 C-6 16 -14 13 -15.6 5 C-17 -4 -13 -11 -15 -17 Z", c, stroke=paper, sw=.8)
    out += path("M0 -15 L13 8 L-13 8 Z", paper)
    for a in (0, 120, 240):
        out += g(path("M0 0 C2.6 -3 2.4 -8 0 -12 C-2.4 -8 -2.6 -3 0 0 Z", red), 0, .4, rotate=a)
    return out + circle(0, .4, 1.3, red)


def kc_emblem(gold="#e0a55a", dk="#2a3048", red="#a83a22", paper="#f6f7fb"):
    """A formed cross on a lozenge under a shield; 66 across."""
    out = poly([(0, -34), (33, 0), (0, 34), (-33, 0)], gold, stroke=dk, sw=1.4) + poly([(0, -25), (24, 0), (0, 25), (-24, 0)], paper, stroke=dk, sw=.7)
    out += poly([(3, -16), (21, 2.4), (3, 21)], red) + poly([(-3, -16), (-21, 2.4), (-3, 21)], red)
    out += path("M-1.6 -36 L1.6 -36 L1.6 36 L-1.6 36 Z M-36 -1.6 L36 -1.6 L36 1.6 L-36 1.6 Z", paper)
    out += path("M-27 -20 L-12 -16 L0 -24 L12 -16 L27 -20 L18 -8 L15 -6 L15 12 L0 24 L-15 12 L-15 -6 L-18 -8 Z", gold, stroke=dk, sw=1.3, join="round")
    out += path("M-13 -5 L13 -5 L13 11.4 L0 21.6 L-13 11.4 Z", dk) + lab(0, -8.4, "K OF C", 7, dk, 24, SANS, "900")
    out += path("M0 -3 L0 18 M-1.8 -2 L-1.8 16 M1.8 -2 L1.8 16", "none", stroke=paper, sw=1) + path("M-9 -1 L9 13 M9 -1 L-6 13", "none", stroke=paper, sw=1.3) + path("M-10 9 C-9 14 -5 15 -2 12", "none", stroke=paper, sw=1.4)
    return out


def shepherd_head(c="#e9e5dc"):
    """A German shepherd's head in profile, ears up, facing right; 44 wide, 48 tall
    from the top left."""
    return path("M0 28 C2 22 8 16 14 11 L20 0 L24 10 C30 13 33 18 35 22 L46 27 C48 30 46 33 43 34 L31 37 C29 41 31 45 33 50 C24 52 10 46 0 28 Z", c)
