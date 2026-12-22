"""Tennessee organisation plates added in Dec 2026 (Fraternal Order of Police
associate members, Sigma Gamma Rho, Tennessee Dachshund Rescue and the Police
Benevolent Association), drawn against the Department of Revenue's plate
gallery. The other organisation plates are in `tn.py`. Seals and crests are
generic shapes; no emblem is traced."""

import math

from kit import (BRUSH, CONDENSED, OLDSERIF, SANS, SLAB, circle, ellipse, g, path, pine, rect, star, text)
from tn import tn
from tn_college import arc, boxes, die, pair, span, year


@tn("Fraternal Order of Police - Associate Member")
def fop_associate(k):
    navy, gold = "#272b68", "#a9935a"
    k.face = "#eef1f8"
    k.add(boxes(tr=False), year("12"), span(71, 231, 34, "TENNESSEE", 29, "#33408f", OLDSERIF, "400", stroke="#33408f", sw=.5))
    # oval seal: lettered blue ring, engraved rays, five-pointed star
    rays = "".join(f"M{57 + 13 * math.cos(math.radians(a)):.1f} {74.5 + 9 * math.sin(math.radians(a)):.1f}"
                   f"L{57 + r * math.cos(math.radians(a)):.1f} {74.5 + r * .56 * math.sin(math.radians(a)):.1f}"
                   for a, r in ((i * 7.5, 31 if i % 2 else 26) for i in range(48)))
    k.add(ellipse(57, 74.5, 46, 31, gold), ellipse(57, 74.5, 44.4, 29.6, navy), ellipse(57, 74.5, 33.6, 19.4, gold),
          ellipse(57, 74.5, 32.8, 18.7, "#f4f6fb"), path(rays, "none", stroke="#7f88b8", sw=.55),
          arc(57, 74.5, 36.6, 21.6, "FRATERNAL ORDER OF POLICE", 171, 369, 6.4, "#dfe3f2", OLDSERIF, "700"),
          arc(57, 74.5, 41.6, 26.4, "ASSOCIATE MEMBER", 146, 34, 6.4, "#dfe3f2", OLDSERIF, "700", inside=True))
    k.add(circle(57, 74.5, 14.4, "none", stroke=gold, sw=1.5), star(57, 75, 18.2, navy, inner=.44, stroke="#f4f6fb", sw=1),
          star(57, 75, 15.6, "none", inner=.44, stroke="#8f98c6", sw=.6),
          circle(57, 75, 6, "#f4f6fb", stroke=gold, sw=1.1),
          path("M53.6 71.8 H60.4 V75.4 C60.4 77.6 58.6 79 57 79.6 C55.4 79 53.6 77.6 53.6 75.4 Z", navy), rect(53.6, 73.4, 6.8, 1.2, "#f4f6fb"))
    pair(k, "AM", 114, 133)
    die(k, "0000", 145, 278)
    k.over(span(96, 203, 125, "Associate Member", 13, "#d8303c", "'Gill Sans','Century Gothic',Futura," + SANS, "600"),
           span(75, 226, 138, "Fraternal Order of Police", 14, "#2f3b86", "'Gill Sans','Century Gothic',Futura," + SANS, "600"))


@tn("Sigma Gamma Rho")
def sigma_gamma_rho(k):
    blue, ink, cream = "#3f5cb0", "#1c1c20", "#fffdf6"
    k.face = k.lin([(0, "#fab52a"), (.32, "#fbbf3a"), (.6, "#fce09a"), (.8, "#fdf5df"), (1, "#fdfbf4")])
    k.add(boxes("#6e6348"), span(76, 236, 33, "TENNESSEE", 28, blue, SANS, "400"))
    # the three letters stepping down to the right
    for x, y, ch, w in ((12, 68, "\u03a3", 15), (18, 87, "\u0393", 14), (22, 106, "\u03a1", 14)):
        k.add(span(x, x + w, y, ch, 21, blue, SLAB, "700"))
    ol = dict(stroke=ink, sw=1, join="round")
    # crest: torch behind, a draped banner on each side, a shield with a book on it
    k.add(path("M58 45 C55.6 41.6 58 39 57.4 36.4 C60 37.4 60.6 38.6 61.2 40 C61.6 37.4 63.6 36 63.4 33.4 C66.6 35.6 66 38.4 67 40.4 C67.8 "
               "39.4 68.8 38.8 69.6 38 C70 41 70.6 42.6 68.6 45 Z", "#d92a2a", **ol),
          path("M61 45 C60 42.6 62.4 41.6 62.6 39.6 C64.6 41 66 42.8 65.6 45 Z", "#f9c23c"),
          path("M57 45 H70 L68.4 48.4 H66.6 V54 H60.4 V48.4 H58.6 Z M60.8 100 H66.2 V104.4 H67.6 V107 H65.6 L64.8 111.6 H62.2 L61.4 107 H59.4 V104.4 "
               "H60.8 Z", cream, **ol))
    for sx in (1, -1):
        k.add(f'<g transform="translate(63.5 0) scale({sx} 1)">'
              + path("M27.6 48.4 L20 57 M24 101 L19 91", "none", stroke=ink, sw=1.8, cap="round") + circle(28, 48, 1.4, ink)
              + path("M20 55 C25.6 52 29 58 28.8 68 C28.8 79 25 87 20.6 92 L26 101 L21.6 99.4 L20.4 104 L13.6 91 Z", cream, **ol)
              + path("M24.6 57.4 C27 66 25.4 80 20 88", "none", stroke="#9a9aa2", sw=.6, cap="round") + "</g>")
    k.add(path("M63.5 53 C67 54.6 73.6 54.4 78.6 51 L84 57.4 C81 66 83.6 74 80.4 83 C77.4 91.4 71 96.4 63.5 100.4 C56 96.4 49.6 91.4 46.6 83 C43.4 74 "
               "46 66 43 57.4 L48.4 51 C53.4 54.4 60 54.6 63.5 53 Z", cream, stroke=ink, sw=1.4, join="round"),
          path("M63.5 61.6 C68 62 72.6 61.6 76 60.6 C75.4 67.6 77 74.6 74.8 79.6 C72.8 84.4 68.6 87 63.5 89.6 C58.4 87 54.2 84.4 52.2 79.6 C50 74.6 51.6 "
               "67.6 51 60.6 C54.4 61.6 59 62 63.5 61.6 Z", "none", stroke=ink, sw=.8, join="round"),
          span(51.6, 75.4, 59.8, "FOUNDED", 5.4, ink, OLDSERIF, "700"), arc(63.5, 73, 17, 22.4, "1922", 118, 62, 5, ink, OLDSERIF, "700", inside=True),
          path("M63.5 70.6 C59.6 68.4 54.6 68.6 50.6 70 V81.6 C54.6 80.4 59.6 80.6 63.5 82.8 C67.4 80.6 72.4 80.4 76.4 81.6 V70 C72.4 68.6 67.4 68.4 63.5 "
               "70.6 Z", "#d9a92e", **ol),
          path("M63.5 70.6 C59.8 69.4 56 69.4 52.4 70.6 V79.8 C56 78.8 59.8 79 63.5 80.8 C67.2 79 71 78.8 74.6 79.8 V70.6 C71 69.4 67.2 69.4 63.5 70.6 Z",
               "#fbe9b4"),
          path("M63.5 70.6 V82.4", "none", stroke=ink, sw=.7),
          star(58, 65.8, 1.9, "#d92a2a"), star(69, 65.8, 1.9, "#d92a2a"),
          path("M61.4 85.2 H65.6 M63.5 84 V87.6", "none", stroke=ink, sw=.8, cap="round"))
    for x, y, ch in ((41, 77, "\u03a3"), (63.5, 78.6, "\u0393"), (86, 77, "\u03a1")):
        k.add(text(x, y, ch, 11, blue, "700", OLDSERIF, stroke=cream, sw=1))
    die(k, "00000", 106, 276, 46, 104, blue)
    k.over(span(84, 226, 131, "SIGMA GAMMA RHO", 15.5, blue, SANS, "400"),
           span(97, 215, 142, "Greater Service, Greater Progress", 8, blue, SANS, "400"))


def _leafy(cx, base, h, fill):
    """A broadleaf tree in the distance: a trunk that keeps forking, with a small leaf tuft on every twig."""
    lines, tufts = [], []

    def grow(x, y, ang, length, depth):
        x2, y2 = x + length * math.cos(math.radians(ang)), y + length * math.sin(math.radians(ang))
        lines.append(f"M{x:.1f} {y:.1f}L{x2:.1f} {y2:.1f}")
        if depth < 4:
            tufts.append(circle(round(x2, 1), round(y2, 1), round(h * .026, 2), fill))
        if depth:
            for turn, keep in ((-46, .74), (-7 if depth % 2 else 9, .86), (43, .7)):
                grow(x2, y2, ang + turn, length * keep, depth - 1)

    grow(cx, base, -90, h * .25, 4)
    return path("".join(lines), "none", stroke=fill, sw=round(h * .018, 2), cap="round") + "".join(tufts)


def _dachshund():
    """The stretched cartoon dachshund, looking back over its shoulder along its own body.
    Drawn in a 300x150 box: chest x 17, rump x 279, back y 69, feet y 109."""
    dark, shade, light, tan, tan2, ink = "#4b413d", "#332c2a", "#665b56", "#b08d64", "#8a6a48", "#191514"
    ol = dict(stroke=ink, sw=.8, join="round")
    toe = dict(stroke=ink, sw=.6, cap="round")
    # tail, far hind leg, far (standing) front leg
    out = path("M267 75.4 C271.6 78 278.5 77.5 283.2 73 C289.2 67 287.6 57.6 281 49.8 C280.6 49.3 281.4 48.8 281.9 49.3 "
               "C291 57.5 293 69.5 286 76 C280 81.6 271 81.4 264.5 79 Z", shade, **ol)
    out += path("M246 92 C250 98 252 98.6 252.8 100.6 C250.6 102.6 248.4 104.6 247.9 106.6 C247.7 108 249 108.4 250.4 108.4 "
                "L257.4 108.2 C259.6 107.6 260 104.6 260.2 101.4 L262 92 Z", shade, **ol)
    out += path("M252.8 100.4 C250.6 102.6 248.4 104.6 247.9 106.6 C247.7 108 249 108.4 250.4 108.4 L257.4 108.2 "
                "C259.6 107.6 260 104.6 260 100.8 C257.8 99.4 255 99.4 252.8 100.4 Z", tan, **ol)
    out += path("M251 105.6 L250.6 108 M254 105.2 L253.8 108.2", "none", **toe)
    out += path("M22 87 C22.6 92.5 25.4 97 26.4 101.4 C24 103 22 104.8 22 106.6 C22 108.4 23.6 108.6 25.4 108.6 L32.6 108.4 "
                "C35 108 35.2 105.4 34.6 103 C34 100 34 97 35.4 93 L34 86 Z", shade, **ol)
    out += path("M26.4 101.2 C24 103 22 104.8 22 106.6 C22 108.4 23.6 108.6 25.4 108.6 L32.6 108.4 C35 108 35.2 105.4 "
                "34.5 101.8 C32 100.2 29 100.2 26.4 101.2 Z", tan, **ol)
    out += path("M25.4 105.6 L25 108.2 M28.8 105.2 L28.6 108.2", "none", **toe)
    # one continuous body: nape, back, rump, near hind leg, belly, chest
    out += path("M34 55 C36.5 61 39.5 66.5 47 69.2 C49 69.8 52 69.9 56 69.9 L250 69.9 C261 69.9 267.6 73.4 270.6 81 "
                "C272.4 85.6 272.8 89.4 275 91.8 C278 94.8 279.4 98.6 278.6 102.4 L278.4 106.6 C278 109.4 276 109.8 273.6 "
                "109.8 L268.4 109.8 C266 109.6 265.4 108.2 266 106.6 C266.8 104.4 268.6 103 270.4 101.8 C269.6 98.6 266.4 "
                "97.8 262 97.4 C258 97 256 95.6 252 95.4 L76 95.4 C68 95.6 60 99.4 49 99.4 C44 99.4 40 98.4 37 96.6 "
                "L24 88 C21 83 18.4 74 17.6 62 Z", dark, **ol)
    # belly stripe with the shadow above it, back highlight
    out += path("M37 98 C41 99 45 99 49 99 C60 99 68 95.1 76 95.1 L252 95.1 C255 95.1 256.6 95.8 258.6 96.4 C256.4 92.8 253 "
                "90.8 247 90.6 L76 90.6 C66 90.6 58 92.6 50 93.4 C45 93.8 40 93.4 37 91.6 Z", tan)
    out += path("M37 98 C41 99 45 99 49 99 C60 99 68 95.1 76 95.1 L252 95.1 C255 95.1 256.6 95.8 258.6 96.4 C257 94.6 254 "
                "94 250 93.8 L76 93.8 C66 94 58 97.4 49 97.4 C44 97.4 40 97 37 96 Z", tan2)
    out += path("M46 93.4 C58 92.8 66 90.6 76 90.6 L247 90.6 C253 90.8 256.4 92.8 258.6 96.4 C258 91.4 255 87.6 248 87 "
                "L62 87 C56 87.4 50 90 46 93.4 Z", shade)
    out += path("M52 71.7 L250 71.7 C258 71.7 263.4 73.6 266.4 77.4", "none", stroke=light, sw=1.1, cap="round")
    out += path("M256.4 74.6 C262 74.6 266.6 77 267.6 80.4 C267.6 83 264 83.6 260.4 82 C256.8 80.4 254.8 76.6 256.4 74.6 Z",
                light, .8)
    out += path("M258.8 96.4 C257.6 90 258.6 84.6 261.4 81", "none", stroke=ink, sw=.7, cap="round")
    # near hind paw
    out += path("M270.4 101.6 C268.6 103 266.8 104.4 266 106.6 C265.4 108.2 266 109.6 268.4 109.8 L273.6 109.8 C276 109.8 278 "
                "109.4 278.4 106.6 L278.6 102 C276 100.4 273 100.4 270.4 101.6 Z", tan, **ol)
    out += path("M269.4 107 L269 109.6 M272.8 106.4 L272.6 109.6", "none", **toe)
    # tan throat and chest
    out += path("M17.9 61 C18.4 73 21 82.6 24 88 C27 90 31 90.6 34.4 88.4 C36.4 84 35.6 78 38 71 C36.6 66.6 34.8 61 33.6 55 "
                "Z", tan)
    out += path("M17.9 61 C18.2 67 18.9 72 19.9 76 C22 75 23 70 22.4 63 Z", tan2, .7)
    out += path("M28 79.6 C31 82.4 30.4 87 28.4 89.8 C31 90.4 33 89.6 34.4 88.4 C36.2 84.4 35.8 78.6 37.6 72.4 C35 76 32 "
                "78.4 28 79.6 Z", shade)
    out += path("M31.4 81.6 C34 80.6 36.4 78 38.4 76.4 C40.4 76 41 77.6 39.4 78.6 C36.6 79.6 34.6 83.4 32.2 84.6 Z", tan)
    # near shoulder and raised front leg
    out += path("M40 73 C46 72.4 50 77 49.6 84 C49.4 90.4 47 93.6 42.4 94 C38.6 94.4 36.6 95.4 35.6 97.8 L28 92.4 C29.4 88.6 "
                "32 87.2 35.4 86.4 C35 81 36.6 76 40 73 Z", dark)
    out += path("M49.6 82 C49.6 90.4 47 93.6 42.4 94 C39.4 94.3 37.4 95 36.2 96.4 M35.4 86.4 C35 81 36.4 76.6 39.4 73.6 M28.6 "
                "91 C30 88.2 32.2 87.1 35.6 86.4", "none", stroke=ink, sw=.7, cap="round")
    out += path("M29.4 90 C32.6 89.6 35.8 91.6 36.6 95 C36.6 98 35.6 100 33.8 99.6 C33.2 99.5 32.8 99 32.7 98.4 C32.4 100 30.2 "
                "100 29.7 98.2 C28.6 99.2 26.9 98.4 27 96.4 C27 93.6 27.6 91 29.4 90 Z", tan, **ol)
    out += path("M29.7 98.2 C29.5 97 29.6 96 30 95 M32.7 98.4 C32.5 97.2 32.6 96.2 33 95.2", "none", **toe)
    # collar, ring and bone tag
    out += path("M36.2 63.2 C35 70 31.2 76.6 22.6 77.6 L22.8 81.6 C33 81.6 38.8 75 41 67.4 C39.4 66.2 37.6 64.8 36.2 63.2 Z",
                "#f47a20", **ol)
    out += path("M36.7 65 C35.2 71.6 30.8 77.6 23.2 78.6", "none", stroke="#ffab5c", sw=.9, cap="round")
    out += circle(22.4, 80.4, 1.6, "none", stroke="#c9ced4", sw=.8)
    out += path("M18.6 82.8 C17.8 80.2 21 79.8 21 82.4 L25.2 82.4 C25.2 79.8 28.8 80 28.4 82.8 C31 82.8 31 86.2 28.6 86.2 "
                "C29.4 88.8 25.8 89.4 25.4 86.8 L20.6 86.8 C20.4 89.4 17 89 17.8 86.2 C15.4 86.2 15.8 82.6 18.6 82.8 Z",
                "#e4e8ec", stroke=ink, sw=.7, join="round")
    out += text(23.2, 86.3, "TDR", 4, "#4a4f55", "700", SANS)
    # head: skull, stop and long tapering muzzle in one outline
    out += path("M19.4 47.6 C21 42.6 25 39.4 29.4 39.2 C32.2 39 34.6 40.8 36.2 43 C39.6 43 43 41 47 40.2 C49.6 39.6 52.6 39.4 "
                "54.4 40 C55 41.6 53.6 44.4 52 46.2 C51 49.6 48.4 51 45.4 51.6 C41.6 52.4 38.4 54.4 35 56.4 C31.4 58.6 "
                "27 59 24 58 Z", tan, **ol)
    out += path("M19.4 47.6 C21 42.6 25 39.4 29.4 39.2 C32.2 39 34.6 40.8 36.2 43 C39.6 43 43 41 47 40.2 C46 42.6 42 44 38.6 "
                "45.4 C35.8 46.8 34.6 49.2 31 49.4 C28 49.6 27.4 52 27.6 56 L24 58 Z", dark)
    out += path("M27.6 50.4 C33 53.4 41 51.8 46.4 50.4 C48.8 49.6 50.4 48 51.6 46.2", "none", stroke=ink, sw=.7, cap="round")
    out += path("M29 53.2 C33 55.4 38 53.6 41.4 52.6 C38.6 53.8 36.6 55.4 34.6 56.4 C32.4 57.4 30 57.8 28 57.6 Z", tan2, .8)
    out += path("M46.6 40.3 C49.6 39.4 52.8 39.3 54.5 40 C55 41.8 53.4 44.8 51.8 46.3 C49.2 45.8 47 43.6 46.6 40.3 Z", ink)
    out += path("M49 41 C50.6 40.5 52 40.4 53 40.6", "none", stroke="#8a9298", sw=.7, cap="round")
    out += "".join(circle(x, y, .3, ink) for x, y in ((44.6, 45.2), (46, 46.8), (43.6, 47.2)))
    # eye, half hidden by the brow
    out += path("M28.6 45.4 C28.6 42.4 30 41 31.6 41.2 C33.4 41.4 34.2 43.4 34 45.4 C33.8 47.4 32.6 48.4 31.2 48.3 C29.6 48.2 "
                "28.6 47.2 28.6 45.4 Z", "#ffffff", stroke=ink, sw=.6)
    out += ellipse(32.6, 44.9, 1.15, 1.7, ink) + circle(33, 44.2, .4, "#ffffff")
    # dropped ear
    out += path("M21.8 43.8 C17.6 47 14 50.6 12.2 54.2 C11.4 56.2 13.4 57.8 15.4 59 C18.4 61.4 23 63.8 26.4 62.8 C28.6 61.8 "
                "28.6 57.6 28 53.6 C27.4 49.4 26 45.6 21.8 43.8 Z", shade, **ol)
    out += path("M21.4 46 C18.4 48.6 15.6 51.6 14.2 54.4", "none", stroke=light, sw=.9, cap="round")
    return out


@tn("Tennessee Dachshund Rescue")
def dachshund_rescue(k):
    k.face = k.lin([(0, "#2795bd"), (.45, "#2f7384"), (.78, "#2c4e58"), (1, "#28434c")])
    k.add(rect(0, 0, 300, 90, k.rad([(0, "#22b2e4", .9), (1, "#22b2e4", 0)], .1, .3, .42)),
          rect(0, 0, 300, 90, k.rad([(0, "#2aa8dc", .7), (1, "#2aa8dc", 0)], .92, .1, .4)))
    k.add(path("M0 46 C24 34 44 26 66 24 C96 20 116 36 142 36 C172 36 196 16 224 14 C250 14 276 32 300 28 L300 100 L0 100 Z",
               "#2f7f98", .5),
          path("M0 62 C30 50 56 52 84 58 C112 64 132 46 160 46 C190 46 208 58 236 48 C262 36 282 38 300 46 L300 100 L0 100 "
               "Z", "#2b6b7c", .6))
    wood = "#28525e"
    k.add(rect(0, 60, 300, 50, k.lin([(0, "#2c5f6c", 0), (.45, "#2b5560", .9), (1, "#2c4e58", 1)])))
    for x, h in ((7, 34), (15, 26), (51, 18), (62, 28), (70, 22), (112, 14), (128, 18), (151, 14), (159, 22), (171, 16), (188, 24),
                 (197, 30), (207, 20), (247, 22), (256, 27), (290, 30), (297, 24)):
        k.add(pine(x, 74, h, wood, .75))
    k.add(g(_leafy(84, 74, 17, wood) + _leafy(223, 75, 38, wood) + _leafy(276, 76, 20, wood), opacity=.85))
    k.add(ellipse(150, 108.5, 138, 4.4, k.rad([(0, "#182c33", .7), (.7, "#182c33", .5), (1, "#182c33", 0)], r=.5)))
    ball = (circle(53.4, 102.4, 6.6, "#62c4ee", stroke="#191514", sw=.8)
            + path("M50.4 96.8 C48.8 101 51 106.4 55.6 108.2", "none", stroke="#eef9ff", sw=1.1, cap="round")
            + path("M56 96.6 C57 99.4 58 100.6 59.4 101.6", "none", stroke="#eef9ff", sw=1.1, cap="round"))
    k.add(g(_dachshund() + ball, -4.6, -5.6, 1.032, 1.05))
    for x, y in ((12, 9), (256, 9), (12, 119), (256, 119)):
        k.add(rect(x, y, 32, 22, "none", rx=4, stroke="#a9d3e2", sw=1.1, opacity=.85))
    k.head("Tennessee", 37, 43, "#26343c", BRUSH, "400", 0, x=149, fit=None)
    k.tag("TENNESSEE DACHSHUND RESCUE", 130, 11, "#2ba6cd", SANS, "900", 0.1, x=150, fit=170, stroke="#2ba6cd", sw=.6)
    k.tag("www.tndachshundrescue.com", 141, 8.4, "#ffffff", SANS, "700", 0, x=150)


@tn("Tennessee Police Benevolent Association")
def pba(k):
    import build_plate_svgs as B
    navy, red = "#222b72", "#e2303a"
    k.face = "#eef1f8"
    k.add(boxes(), span(74, 230, 31, "TENNESSEE", 27, "#2a3a94", OLDSERIF, "700"),
          span(89, 214, 40.4, "\u201cThe Voice of Law Enforcement Officers\u201d", 7.4, red, OLDSERIF, "700", "italic"))
    # six-pointed police shield with the state outline and staggered initials
    form = ("M43 42 C48 47 56 50 67 49 L73 58.6 C68.6 62 68.4 66 70 71 C74.4 79 74.6 90 68 97.6 C61.6 104.6 50 103.6 43 110.6 C36 103.6 24.4 104.6 18 "
            "97.6 C11.4 90 11.6 79 16 71 C17.6 66 17.4 62 13 58.6 L19 49 C30 50 38 47 43 42 Z")
    k.add(path(form, red, stroke=red, sw=4, join="round"), path(form, navy, stroke=navy, sw=.4),
          span(19, 67, 58.4, "POLICE BENEVOLENT ASSN", 4.6, "#ffffff", OLDSERIF, "700"),
          B.state_shape("Tennessee", 18.4, 63, 48, stroke="#ffffff", sw=1.8),
          span(33, 53, 70.4, "TENNESSEE", 3.6, "#ffffff", OLDSERIF, "700"))
    for x0, x1, y, ch in ((19, 33, 89, "P"), (29.6, 45.6, 93.6, "B"), (40, 57, 98.2, "A")):
        k.add(span(x0, x1, y, ch, 24, "#ffffff", OLDSERIF, "700", stroke=navy, sw=1.4))
    pair(k, "PA", 103, 121)
    die(k, "0000", 138, 271)
    k.over(span(68, 230, 137, "POLICE BENEVOLENT ASSOCIATION, INC", 14, red, CONDENSED, "700"))
