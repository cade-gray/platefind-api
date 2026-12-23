"""Oklahoma special interest plates, first half of the catalog's list (A to F)."""

import math
import random
import re

import badges
import emblems as em
import motifs as mo_
from kit import OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
from lettering import lab
from ok import HUMAN, INK, frame, head, holes, num, ok, panel, split, stack, stickers, tag, word
from ok_general import BRUSHY, NARROW, WHITE, bison
from ok_medals import border
from tn_college import span

ROUNDISH = "'Arial Rounded MT Bold','Helvetica Neue',Arial,sans-serif"


@ok("ABATE of Oklahoma")
def abate(k):
    b = "#1f7ab4"
    frame(k)
    s = rect(0, 0, 57, 56, b) + path("M4 40C4 24 14 15 28.5 15C43 15 53 24 53 40Z", "#f7dc1c", stroke=INK, sw=1) + "".join(path(f"M{4 + abs(3 - i) * .4:.1f} {21 + i * 4.6:.1f}H53", "none", stroke="#c9a81c", sw=.6) for i in range(4))
    s += "".join(circle(x, 30, 2.2, INK) + path(f"M{x - 3.6} 41L{x - 3} 34C{x - 2} 32 {x + 2} 32 {x + 3} 34L{x + 3.6} 41Z", INK) + circle(x, 38, 1.2, "#f7dc1c") for x in (18, 28.5, 39)) + path("M4 26L0 28V44H57V28L53 26V42H4Z", INK)
    s += rect(0, 43.4, 57, 12.6, WHITE) + lab(28.5, 54.4, "OKLAHOMA", 11, "#d8202c", 54, NARROW, "900") + lab(28.5, 14, "ABATE", 17, WHITE, 54, NARROW, "800", stroke=INK, sw=1.4) + rect(0, 0, 57, 56, "none", stroke=INK, sw=1.2)
    k.add(g(s, 15, 55))
    num(k, 84, 283, 6, 52, 62)
    tag(k, "Look Twice", INK, 139, 21, 91, 208, SANS, "600")


@ok("Adoption Creates Families")
def adoption(k):
    b, y = "#1f4a6e", "#fff000"
    panel(k, y, edge="#d9cf3a")
    holes(k, "#b8a81c")
    stickers(k, b, "#e8e08a")
    tag(k, "ADOPTION", b, 23, 15, 98, 202, OLDSERIF, "600")
    tag(k, "Creates Families", b, 40.6, 15, 82, 218, OLDSERIF, "600")
    split(k, (17, 114), (187, 283), 50, 61)

    def person(x, foot, h, skirt):
        w = h * .19
        top = foot - h
        out = circle(x, top + h * .09, h * .088, b)
        if skirt:
            out += path(f"M{x - w * .55:.1f} {top + h * .2:.1f}H{x + w * .55:.1f}L{x + w * .4:.1f} {top + h * .44:.1f}L{x + w * 1.05:.1f} {top + h * .7:.1f}H{x - w * 1.05:.1f}L{x - w * .4:.1f} {top + h * .44:.1f}Z", b) + path(f"M{x - w * .35:.1f} {top + h * .68:.1f}V{foot}M{x + w * .35:.1f} {top + h * .68:.1f}V{foot}", "none", stroke=b, sw=h * .055, cap="round")
            out += path(f"M{x - h * .1:.1f} {top + h * .06:.1f}C{x - h * .12:.1f} {top + h * .16:.1f} {x + h * .12:.1f} {top + h * .16:.1f} {x + h * .1:.1f} {top + h * .06:.1f}Z", b)
        else:
            out += path(f"M{x - w * .8:.1f} {top + h * .2:.1f}H{x + w * .8:.1f}L{x + w * .5:.1f} {top + h * .52:.1f}H{x - w * .5:.1f}Z", b) + path(f"M{x - w * .3:.1f} {top + h * .5:.1f}L{x - w * .6:.1f} {foot}M{x + w * .3:.1f} {top + h * .5:.1f}L{x + w * .6:.1f} {foot}", "none", stroke=b, sw=h * .1, cap="round")
        return out
    f = person(141, 104, 47, False) + person(159, 104, 42, True) + person(126, 104, 26, False) + person(172, 104, 26, True)
    f += path("M127.4 85L135 76L133 68M133.8 68L131.6 66M148 67L153 76L156 70M163 71L166 80L171 85M176 85L179 92M122 85L119.6 92", "none", stroke=b, sw=2.7, cap="round", join="round")
    k.add(f)
    k.over(word(81, 119, 137, INK))


@ok("Agricultural Awareness")
def agriculture(k):
    sky = k.lin([(0, "#2f9ad4"), (.3, "#8ccbe0"), (.52, "#f4eeb8"), (.66, "#f7e08a"), (1, "#f7e08a")])
    land = path("M0 104C50 96 110 104 160 102C210 98 260 104 300 98V150H0Z", "#8ac47a") + path("M0 112C60 106 130 116 190 110C230 106 270 110 300 108V150H0Z", "#5aa85a") + path("M0 124C70 116 130 128 200 120C240 116 280 120 300 118V150H0Z", "#a8d08a")
    land += path("M190 126C220 118 260 122 300 128V134C260 128 230 126 200 136Z", "#c98a4a") + path("M206 150L228 126L234 126L240 150Z", "#f0ece0") + "".join(ellipse(x, y, rx, ry, "#2f7a4a") for x, y, rx, ry in ((190, 104, 13, 4), (120, 105, 14, 3.4), (272, 110, 16, 4), (30, 108, 14, 3.4), (212, 111, 10, 3), (285, 122, 12, 3)))
    land += "".join(rect(x, y, w, h, c) + poly([(x - 1, y), (x + w / 2, y - 3.6), (x + w + 1, y)], "#7a4a2a") for x, y, w, h, c in ((240, 109, 9, 6, "#f6f0e4"), (252, 111, 7, 5, "#c8503a"), (231, 113, 6, 4, "#f6f0e4")))
    clouds = path("M84 28C110 20 140 28 170 22C190 20 180 30 160 30C130 32 100 34 84 28Z", WHITE, .8) + path("M210 24C240 14 280 20 300 14V24C270 28 230 30 210 24Z", WHITE, .8)
    frame(k, INK, sky, clouds, land, hole="#8ab4b8", edge="#a4c4c8")
    dk, lt = "#3a3d44", "#e4e7ea"
    m = path("M-4 34L-12 88M4 34L12 88M-6 50H6M-8 63H8M-10 76H10M-6 50L8 63M6 50L-8 63M-8 63L10 76M8 63L-10 76", "none", stroke=dk, sw=1.5) + rect(-13, 32, 26, 2.4, dk)
    m += path("M-10 1L-36 -7V9L-10 3Z", "#b9d4dc", stroke=dk, sw=1) + "".join(g(path("M-1.6 -8L-4.4 -29H4.4L1.6 -8Z", lt, stroke=dk, sw=.8), rotate=a) for a in range(0, 360, 20)) + circle(0, 0, 18.6, "none", stroke=dk, sw=1) + circle(0, 0, 7, "#c9ced4", stroke=dk, sw=1) + circle(0, 0, 2, dk) + path("M-2 8L-4 32M2 8L4 32", "none", stroke=dk, sw=1.6)
    k.add(g(m, 48, 64, .82, .86))
    num(k, 95, 268, 6, 48, 60)
    k.over(lab(151, 135, "Agriculture", 18, WHITE, 114, "'Marker Felt','Segoe Script','Trebuchet MS',cursive", "700", stroke="#6a8a7a", sw=1.6))


@ok("Amateur Radio")
def ham(k):
    frame(k, "#5a5b5e")
    k.over(rect(14, 14, 40, 20, "#fcfcfd"), lab(34, 34.6, "DEC", 20, INK, 38, SANS, "500"), rect(248.6, 15.6, 28, 17, INK, .8), lab(262.6, 23, "YEAR", 5.8, WHITE, 18.5, weight="500"), lab(262.6, 29.6, "STICKER", 5.8, WHITE, 22, weight="500"))
    num(k, 50, 249, 6, 51, 62)
    tag(k, "Amateur Radio", INK, 138, 14, 83, 217, "'Helvetica Neue',Arial,sans-serif", "700")


@ok("AMBUCS")
def ambucs(k):
    b, r = "#1f7ab8", "#e0303a"
    frame(k)
    k.over(rect(248, 15, 29.4, 18.4, "#f6d9ac"), lab(262.6, 23, "YEAR", 5.8, WHITE, 19, weight="600"), lab(262.6, 30, "STICKER", 5.8, WHITE, 22.4, weight="600"))
    s = "".join(circle(round(24 * math.cos(math.radians(a)), 1), round(14.6 * math.sin(math.radians(a)) - 7 * math.cos(math.radians(a)), 1), .85, r) for a in list(range(-150, 10, 9)) + list(range(30, 170, 9)))
    k.add(g(s, 47, 80), lab(47, 85.4, "AMBUCS", 17, b, 62, "'Arial Black',Arial,sans-serif", "900", style="italic"))
    num(k, 85, 284, 6, 49, 61)
    k.over(lab(150, 135.4, "Creating independence for people with disabilities", 16, "#d0202c", 279, NARROW, "800"))


def jigsaw(x, y, s, fill, rot=0, sides=(1, -1, 1, -1), hi=.35):
    """A jigsaw piece centred on (x, y), half side s; each side has a tab (1) or a socket (-1): top, right, bottom, left."""
    a, h = s * .2, s * .56
    top = lambda z: (f"L{-a:.1f} {-s} C{-a * .6:.1f} {-s - z * h * .3:.1f} {-a * 2.3:.1f} {-s - z * h * .5:.1f} {-a * 1.7:.1f} {-s - z * h * .85:.1f} C{-a:.1f} {-s - z * h * 1.2:.1f} {a:.1f} {-s - z * h * 1.2:.1f} {a * 1.7:.1f} {-s - z * h * .85:.1f} "
                     f"C{a * 2.3:.1f} {-s - z * h * .5:.1f} {a * .6:.1f} {-s - z * h * .3:.1f} {a:.1f} {-s} L{s} {-s}")
    d = f"M{-s} {-s} " + top(sides[0])
    for i in (1, 2, 3):
        nums = [float(v) for v in re.findall(r"-?[\d.]+", top(sides[i]))]
        for _ in range(i):
            nums = [v for q in range(0, len(nums), 2) for v in (-nums[q + 1], nums[q])]
        c = [f"{v:.1f}" for v in nums]
        d += f" L{c[0]} {c[1]} C{' '.join(c[2:8])} C{' '.join(c[8:14])} C{' '.join(c[14:20])} L{c[20]} {c[21]}"
    body = path(d + " Z", fill, stroke="#17171a", sw=.7, join="round") + path(f"M{-s * .84:.1f} {s * .7:.1f}V{-s * .84:.1f}H{-s * .34:.1f}M{s * .34:.1f} {-s * .84:.1f}H{s * .8:.1f}", "none", stroke="#ffffff", sw=1.1, opacity=hi, cap="round")
    return f'<g transform="translate({x + 1.8} {y + 2}) rotate({rot})">{path(d + " Z", "#000000", .35)}</g><g transform="translate({x} {y}) rotate({rot})">{body}</g>'


def quarter_horse(c="#6f4426", dk="#2f1b10", lt="#a8764a"):
    """A sorrel horse's head and neck, bridled, looking right; 90 wide, 66 tall."""
    out = path("M0 45C10 36 24 24 36 14C42 9 48 7 53 7L54 0L58 6L61 1L63 9C67 13 70 18 74 24C80 31 87 37 90 42C91 47 89 51 85 52C82 54 78 54 75 52C70 50 64 48 60 47C56 50 52 51 49 54C47 58 47 62 47 66H0Z", c, stroke=dk, sw=1, join="round")
    out += path("M0 45C10 36 24 24 36 14C42 9 48 7 53 7C44 14 36 22 28 32C20 40 10 46 0 54Z", dk, .55) + path("M10 66C14 54 24 44 34 38M24 66C28 58 34 52 40 48", "none", stroke=dk, sw=2.4, opacity=.35, cap="round")
    out += path("M60 14C66 22 74 32 84 40C76 38 66 32 60 24Z", lt, .7) + path("M50 40C54 46 60 46 64 42", "none", stroke=dk, sw=1.2, opacity=.7) + path("M62 18C64.6 17 67 18 68 20.4C65.6 21.4 63 21 62 18Z", "#17100a") + circle(65.6, 19, .7, WHITE)
    return out + path("M84.6 43C86 41.6 87.6 42 88 44C87 45.6 85.4 45.4 84.6 43Z", "#17100a") + path("M77 49.6C80 50 83 49.4 86 48", "none", stroke="#17100a", sw=1.1, cap="round") + path("M53 9C56 22 56 34 53 45M70 20C70 30 72 40 76 51", "none", stroke="#17100a", sw=1.5) + path("M57 6L56 2M62 8L61 4", "none", stroke=dk, sw=1)


@ok("American Quarter Horse")
def aqha(k):
    r = "#d8202c"
    frame(k)
    clip = k.id("neck")
    k.defs.append(f'<clipPath id="{clip}"><rect x="8" y="60" width="100" height="81"/></clipPath>')
    k.add(f'<g clip-path="url(#{clip})">{g(quarter_horse(), 8, 75, .99, 1.02)}</g>')
    for i, (t, y) in enumerate((("AMERICAN", 49), ("QUARTER", 62))):
        k.over(lab(51, y, t, 12.4, INK, 65, OLDSERIF, "500"))
    k.over(lab(51, 80, "HORSE", 19, INK, 65, OLDSERIF, "500"), rect(33.4, 65, 13, 16, "#fcfcfd"), lab(40, 80, "Q", 19, r, 13, OLDSERIF, "500"))
    num(k, 106, 272, 5, 50, 61)
    tag(k, "AMERICA’S HORSE", r, 138, 16, 97, 224, NARROW, "800")


def pound_pair():
    """A tan dog with folded ears, tongue out, and a tabby cat sitting in front; 82 wide, 98 tall."""
    dk, tan, lt = "#4a3222", "#d9ab72", "#f3e2c8"
    out = path("M0 98C4 80 14 66 24 58C28 46 34 42 44 42C54 42 62 48 64 60L68 98Z", tan, stroke=dk, sw=1, join="round") + path("M22 98C24 82 30 70 38 62C44 72 46 86 46 98Z", lt)
    out += path("M27 14C24 6 20 2 14 3C16 9 20 14 25 18ZM60 14C63 5 69 0 76 4C74 10 68 14 62 18Z", "#a8703c", stroke=dk, sw=1, join="round")
    out += path("M26 16C30 5 56 5 61 16C64 24 62 34 57 40C54 48 50 52 44 52C38 52 34 48 31 40C25 34 23 24 26 16Z", tan, stroke=dk, sw=1, join="round")
    out += path("M43 7C40 16 40 22 37 28C33 34 34 42 38 47C42 51 47 51 50 47C54 42 55 34 51 28C48 22 47 16 45 7Z", lt)
    out += ellipse(34.6, 22, 2.5, 2.8, "#2a1a10") + ellipse(53.4, 22, 2.5, 2.8, "#2a1a10") + circle(35.3, 21, .7, WHITE) + circle(54.1, 21, .7, WHITE)
    out += path("M39.4 28.6C41 26.6 47 26.6 48.6 28.6C48.4 32 45.6 33.6 44 33.6C42.4 33.6 39.6 32 39.4 28.6Z", "#1a1212") + path("M36 36C39 38.6 42.4 38 44 35.4C45.6 38 49 38.6 52 36C51.4 42 48 46 44 46C40 46 36.6 42 36 36Z", "#5a1a1c", stroke="#2a1a10", sw=.9, join="round") + path("M40.6 40C42 38.6 46 38.6 47.4 40C47.6 46 46 49 44 49C42 49 40.4 46 40.6 40Z", "#e8808a")
    gr, gd = "#8a8178", "#3a332e"
    out += path("M40 98C38 86 40 78 46 72H66C74 78 77 88 76 98Z", gr, stroke=gd, sw=1) + path("M48 98C47 88 50 80 56 76C62 80 65 88 64 98Z", WHITE) + path("M42 84L48 86M41 90L47 91M75 84L69 86M76 90L70 91", "none", stroke=gd, sw=1.4)
    out += path("M41 60L40 46L49 52C53 50.6 59 50.6 63 52L72 46L71 60C73 70 66 77 56 77C46 77 39 70 41 60Z", gr, stroke=gd, sw=1, join="round") + path("M43 50L44 57L48 53ZM69 50L68 57L64 53Z", "#d9a8a0")
    out += path("M56 58C52 62 47 66 49 71C51 75 61 75 63 71C65 66 60 62 56 58Z", WHITE) + path("M52 51.6V57M56 51V56M60 51.6V57M42 62L47 63M42 66L47 66M70 62L65 63M70 66L65 66", "none", stroke=gd, sw=1.3)
    out += path("M46 61C48 58.6 51 59 52.6 61.4C50.6 63.4 47.6 63.4 46 61ZM66 61C64 58.6 61 59 59.4 61.4C61.4 63.4 64.4 63.4 66 61Z", "#c9d05a", stroke=gd, sw=.6) + ellipse(49.6, 61.2, .8, 1.7, gd) + ellipse(62.4, 61.2, .8, 1.7, gd)
    return out + path("M54.4 66H57.6L56 68Z", "#d9808a") + path("M56 68V70M56 70C55 71.6 53 71.6 52 70.4M56 70C57 71.6 59 71.6 60 70.4", "none", stroke=gd, sw=.8, cap="round")


@ok("Animal Friendly")
def animal(k):
    frame(k, INK, x0=84, x1=216)
    split(k, (16, 111), (188, 285), 44, 61)
    k.add(g(pound_pair(), 106, 26, 1.0), line(80, 124.6, 213, 124.6, INK, 1))
    k.over(lab(93, 136, "Be", 11, INK, 13, OLDSERIF, "400", style="italic"), lab(121, 136, "KIND", 11, INK, 34, OLDSERIF, "500"), lab(147.4, 136, "to", 11, INK, 9.6, OLDSERIF, "400", style="italic"), lab(185, 136, "ANIMALS", 11, INK, 58, OLDSERIF, "500"))


@ok("Autism Awareness")
def autism(k):
    r, b, y = "#c4202c", "#1f3f9a", "#f0dc1c"

    def bit(x, yy, s, c, rot):
        return jigsaw(x, yy, s * .92, c, rot, ((1, -1, 1, -1), (-1, 1, -1, 1))[int(x) % 2])
    low = rect(0, 112, 300, 40, k.lin([(0, "#8a8a8e"), (.5, "#3a3a3e"), (1, "#17171a")])) + "".join(bit(x, 131 + (i % 2) * 3, 15, c, a) for i, (x, c, a) in enumerate(((14, r, 12), (48, b, -20), (84, y, 10), (118, r, 24), (152, b, -8), (186, y, 18), (218, b, -14), (260, r, 16))))
    side = bit(15, 58, 14, b, 8) + bit(10, 91, 13, y, -10)
    frame(k, INK, WHITE, side, low, edge="#b4b6bc", x0=88, x1=212)
    k.add(jigsaw(56, 75, 18.6, r, 6, (1, 1, -1, 1)))
    num(k, 104, 235, 4, 44, 62, b)
    stack(k, 265, "OAN", 42, 63, 14, b, 3, .22)
    k.over(lab(150, 136, "AUTISM AWARENESS", 17, WHITE, 154, NARROW, "800", stroke=INK, sw=2.2))


@ok("Balloonist")
def ballooning(k):
    r, b = "#c8202e", "#1f86bc"
    frame(k, r, k.lin([(0, "#dff0f8"), (1, "#eef7fb")]), hole="#b4ccd8", edge="#b9d4e2")
    d = "M0 -44C20 -44 35 -30 35 -11C35 6 22 18 8 31H-8C-22 18 -35 6 -35 -11C-35 -30 -20 -44 0 -44Z"
    cid = k.id("env")
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    zig = lambda y, h, c: path(f"M-36 {y}L-24 {y - 7}L-12 {y}L0 {y - 7}L12 {y}L24 {y - 7}L36 {y}V{y + h}L24 {y + h - 7}L12 {y + h}L0 {y + h - 7}L-12 {y + h}L-24 {y + h - 7}L-36 {y + h}Z", c)
    s = f'<g clip-path="url(#{cid})">' + rect(-36, -46, 72, 80, b) + zig(-24, 6, WHITE) + zig(-18, 11, r) + zig(-7, 6, WHITE) + zig(16, 5, WHITE) + zig(21, 5, r) + path("M0 -44V31M0 -44C-16 -30 -16 6 -4 31M0 -44C16 -30 16 6 4 31M0 -44C-34 -30 -28 4 -7 31M0 -44C34 -30 28 4 7 31", "none", stroke="#174f78", sw=.8) + "</g>" + path(d, "none", stroke="#174f78", sw=1.4)
    s += path("M-6 31L-4 40M6 31L4 40", "none", stroke="#174f78", sw=.9) + rect(-5, 40, 10, 8, b, 1.4, stroke="#174f78", sw=.9)
    k.add(g(s, 46.6, 85))
    num(k, 88, 285, 6, 49, 60, b)
    tag(k, "BALLOONING", r, 136.4, 19, 73, 228, OLDSERIF, "500")


@ok("Benevolent Order of Elks")
def elks(k):
    r, b = "#c8202e", "#1f78b8"
    frame(k, r, sticker=INK)
    split(k, (20, 116), (186, 281), 50, 60)
    k.add(ellipse(151.6, 78, 20, 21, "none") + f'<ellipse cx="151.6" cy="78" rx="19" ry="21" fill="none" stroke="{b}" stroke-width="2.2"/>', lab(151, 86, "Elks", 29, r, 44, BRUSHY, "700", stroke=WHITE, sw=2.4))
    k.over(lab(151.4, 95.6, "USA", 5, INK, 12, SANS, "800"), lab(151.6, 109, "A Fraternal Organization", 4, "#5a5c62", 44))
    tag(k, "ELKS ASSOCIATION", r, 136.4, 13, 76, 229, SERIF, "700")


@ok("Bike Oklahoma/Oklahoma Bicycling Coalition")
def bike(k):
    sky = k.lin([(0, "#3f6cb0"), (.18, "#6a78b8"), (.32, "#b48ab4"), (.44, "#f0a88a"), (.54, "#f7cf6a"), (.62, "#e8a08a"), (.72, "#6a6a98"), (.735, "#1f2f58"), (.78, "#28406e"), (.79, "#b0607a"), (1, "#d8848c")])
    glow = ellipse(180, 78, 90, 16, "#f9e08a", .5)
    frame(k, WHITE, sky, glow, sticker=INK, hole="#8a8ab4", edge="#a4a4c4", x0=84, x1=217)
    c = "#1a2546"
    rider = em.cyclist(c)
    k.add(g(rider, 59, 54, -.52, .56), g(rider, 113, 54, -.52, .56), path("M100 47C104 50 107 54 108 59", "none", stroke=c, sw=2.4, cap="round"))
    num(k, 136, 267, 4, 51, 62, WHITE)
    tag(k, "BikeOklahoma", WHITE, 135.4, 13, 90, 205, SANS, "700")


@ok("Boy Scouts of America")
def scouts(k):
    r, b = "#e0242e", "#2a86c4"
    frame(k, b)
    border(k, r, 2.6)
    k.add(g(badges.scout_fleur(r, b, WHITE), 45, 83, .78))
    num(k, 78, 277, 6, 50, 62, r)
    k.over(span(75, 224, 133.6, "Boy Scouts of America", 13.4, "#1f6aa8", OLDSERIF, "700", "italic", small=.8))


@ok("Buffalo Soldier")
def buffalo_soldier(k):
    b, y, dk = "#2a86c4", "#d9b32a", "#4a3810"
    frame(k, b, sticker=INK)
    # a trooper in slouch hat, carbine at his side, behind a buffalo
    s = path("M22 60L24 44C24 34 30 27 38 26C46 26 52 32 52 42L54 62L57 80L61 100L66 104H54L47 82L42 66L36 70L30 100H22Z", y, stroke=dk, sw=1.3, join="round")
    s += path("M28 32C21 38 16 47 14 57L21 61L30 46ZM48 32C55 38 60 46 62 55L57 60L48 48Z", y, stroke=dk, sw=1.2, join="round") + path("M38 28V58M29 40H35V46H29ZM41 40H47V46H41ZM29 58H53M44 70L50 84M33 28L38 33L43 28", "none", stroke=dk, sw=1.2)
    s += path("M52 98H60L66 104H53Z", "#5a4210", stroke=dk, sw=1) + rect(37, 56, 5, 4, "#f0cf4a", stroke=dk, sw=.7)
    s += path("M32 17C32 25 35 29 38.4 29C42 29 45 25 45 17Z", "#8a5a34", stroke=dk, sw=1) + path("M20 17C28 20 48 21 57 14C52 14 48 13 46 11C46 4 42 1 38 2.4C34 1.6 31 5 31 12C28 14.4 24 16 20 17Z", y, stroke=dk, sw=1.3, join="round") + path("M31 12C35 14.4 42 14.4 46 11", "none", stroke=dk, sw=1.6)
    s += path("M35 20.6H37M40 20.6H42M36.6 25.4C38 24.6 39.6 24.6 41 25.4", "none", stroke=dk, sw=1.1)
    s += path("M60 55L72 98", "none", stroke=dk, sw=3.6, cap="round") + path("M60 55L72 98", "none", stroke="#a87a2a", sw=1.8, cap="round")
    s += g(bison("#d9b32a", "#b08a1c", dk, "#f0cf4a", "#f6ecd0"), 50, 60, -.56, .6)
    k.add(g(s, 8, 33, .94, 1.0))
    sab = path("M-20 -9C-8 -4 8 4 20 10M20 -9C8 -4 -8 4 -20 10", "none", stroke="#8a6a14", sw=3.4, cap="round") + path("M-20 -9C-8 -4 8 4 20 10M20 -9C8 -4 -8 4 -20 10", "none", stroke="#f0cf4a", sw=2, cap="round") + path("M14 10L20 5M-14 10L-20 5M17 13L22 9M-17 13L-22 9", "none", stroke="#c9a21c", sw=1.8, cap="round")
    k.add(g(sab, 87, 80), lab(87, 75, "10", 13, "#f0cf4a", 13, SERIF, "800", stroke="#8a6a14", sw=1.2))
    stack(k, 111, "CAV", 45, 74, 14, INK, 3.6, .2)
    num(k, 142, 273, 4, 49, 61)
    k.over(lab(158, 126.6, "1866 - 1944", 9.6, b, 70, HUMAN, "700"), lab(148, 136, "BUFFALO SOLDIERS", 9.6, b, 95, NARROW, "900"))


@ok("Certified Public Accountant")
def cpa(k):
    b = "#17448a"
    bg = k.lin([(0, "#a8c4e4"), (.5, "#bcd2ec"), (1, "#a4c0e0")], 0, 0, 1, 1)
    globe = "".join(f'<ellipse cx="78" cy="74" rx="{rx}" ry="66" fill="none" stroke="#86a8d2" stroke-width="{w}" transform="rotate(24 78 74)"/>' for rx, w in ((66, 6), (46, 4.4), (22, 4))) + path("M14 58C50 40 100 42 142 70M12 82C50 66 98 70 134 100M24 112C54 98 88 102 112 126", "none", stroke="#86a8d2", sw=4)
    frame(k, WHITE, bg, globe, sticker=b, hole="#8aa8cc", edge="#9ab4d6")
    k.add(lab(67, 97, "CPA", 50, "#7c93b4", 86, SERIF, "700"))
    stack(k, 123, "CPA", 49, 65, 13, b, 3, .28)
    num(k, 149, 278, 4, 48, 62, b)
    tag(k, "Never Underestimate the Value", WHITE, 137.4, 9.4, 79, 222, HUMAN, "700")


@ok("Child Abuse Prevention")
def pinwheel(k):
    b = "#1f3a80"
    frame(k, WHITE, b, sticker=WHITE, sink=b, hole="#5a6ea4", edge="#5a6ea4")
    s = ""
    for a, c, lt, dk in ((0, "#f0a02c", "#f9c86a", "#c87a14"), (90, "#9ac43a", "#c4e07a", "#6a9a1c"), (180, "#e070ac", "#f4a8cc", "#b84a88"), (270, "#5ab4e4", "#a0d8f4", "#2a88c0")):
        s += g(path("M0 0L-15 -20C-12 -32 6 -36 33 -36C24 -24 12 -14 0 0Z", c) + path("M0 0C12 -14 24 -24 33 -36L8 -22Z", dk) + path("M0 0L-15 -20L-6 -30Z", lt), rotate=a)
    k.add(g(s + circle(0, 0, 3.8, "#f2c21c", stroke="#c8941c", sw=.8), 39, 77))
    num(k, 85, 271, 6, 44, 67, WHITE)
    tag(k, "Prevent Child Abuse", WHITE, 135, 14, 82, 216, HUMAN, "400")


def crayon_kids(k_="#1f1c4a", bow="#d83aa0", y="#ffee00"):
    """Two children's faces in a child's crayon hand: a curly-haired boy and a girl with a bow; 90 wide, 62 tall."""
    curls = "M6 20C0 16 4 8 10 11C10 3 18 1 21 6C25 0 34 1 34 7C41 3 47 9 43 14C49 17 47 24 42 23"
    out = path("M8 18C4 30 8 44 20 49C34 52 44 40 43 26C42 16 36 11 26 11C16 11 10 13 8 18Z", y, stroke=k_, sw=2.2, join="round") + path(curls, "none", stroke=k_, sw=4.6, cap="round", join="round") + path("M10 14C16 8 32 6 40 14", "none", stroke=k_, sw=5, cap="round")
    out += circle(19, 26, 2, k_) + circle(32, 25, 2, k_) + path("M15 35C20 42 30 42 35 33M25 28C24 31 25 32 27 32M3 28L8 30M4 33L8 34", "none", stroke=k_, sw=2, cap="round")
    out += path("M46 56C40 42 44 28 56 24C70 18 84 24 87 38C89 46 88 56 85 60L78 58C82 50 80 44 77 40Z", k_, stroke=k_, sw=1.5, join="round") + path("M50 40C46 52 52 61 64 62C76 62 82 52 79 40C72 36 58 34 50 40Z", y, stroke=k_, sw=2, join="round")
    out += circle(58, 46, 1.9, k_) + circle(71, 46, 1.9, k_) + path("M55 53C60 58.6 69 58.6 74 52M65 47C64 50 65 51 67 51", "none", stroke=k_, sw=1.9, cap="round")
    return out + path("M68 20C62 12 56 12 55 18C55 24 62 25 68 22C72 28 80 28 82 21C82 14 74 13 68 20Z", bow, stroke=bow, sw=1.4, join="round") + circle(68, 21, 2.6, "#a81f78")


@ok("Choose Life")
def choose_life(k):
    p, y = "#c8309a", "#ffee00"
    panel(k, y, edge="#d9cf3a", box=(13, 12, 286, 138))
    holes(k, "#b8a81c", 21, 129, 66, 233)
    stickers(k, "#1f1c4a", "#e8e08a", y=21.6, x0=21, x1=245.6, w=26)
    k.over(lab(149, 38.6, "Choose life", 26, p, 124, "'Chalkboard SE','Comic Sans MS','Marker Felt',cursive", "400"))
    k.add(g(crayon_kids(), 16, 46, .99))
    num(k, 125, 234, 4, 49, 57)
    stack(k, 253, "LE", 50, 56, 11, INK, 3.4, .24)
    k.over(word(91.6, 117, 116, p))


@ok("Color Oklahoma")
def color_ok(k):
    gr, y = "#0f9a4c", "#f7d81c"
    panel(k, "#fdfdfd", rect(0, 0, 109, 150, gr), edge="#b4c4b8", box=(14, 12, 286, 137))
    holes(k, "#8aa890", 20, 129.4, 66, 233)
    head(k, y, 77, 217, 18, stroke="#5a7a1c", sw=1.2)
    stickers(k, y=21, x0=23.6, x1=245)
    s = "".join(g(path("M0 -7C-5 -14 -9 -30 -8 -36L-5 -35L-3.4 -39L0 -36L3.4 -39L5 -35L8 -36C9 -30 5 -14 0 -7Z", "#f2b51c" if i % 2 else "#f7cf3a", stroke=INK, sw=1, join="round") + path("M0 -12V-28", "none", stroke="#c8821c", sw=1), rotate=i * 27.7) for i in range(13))
    s += circle(0, 0, 9.6, "#e89a1c", stroke=INK, sw=1) + "".join(circle(round(6 * math.cos(i * 2.4), 1), round(6 * math.sin(i * 2.4), 1), 1.5, ("#7a3a14", "#f7d81c")[i % 2]) for i in range(14)) + circle(0, 0, 3, "#7a3a14")
    k.add(g(s, 63.6, 78, 1.0))
    stack(k, 132, "MR", 46.6, 57, 13, gr, 3.4, .22)
    num(k, 172, 265, 3, 46, 58, gr, 7.6)
    k.over(lab(152, 134, "Color Oklahoma", 20, y, 142, BRUSHY, "700", stroke="#3a3410", sw=2.2))


@ok("Crime Victim Awareness")
def victims(k):
    b, r = "#22a4ec", "#c8303a"
    frame(k, b)
    split(k, (15, 110), (190, 285), 56, 60, b)
    k.add(circle(151, 90, 28, k.rad([(0, "#eaf6fc"), (1, "#7fc4ea")]), stroke=r, sw=2.2))
    d = path("M-22 4C-14 0 -8 -2 -4 -2C-8 -10 -8 -18 0 -23C4 -16 8 -8 8 -2C13 -3 17 -2 19 1L23 3L18 5C14 10 6 13 -4 12C-10 14 -18 13 -23 10L-15 7Z", WHITE, stroke="#2a2d33", sw=1.2, join="round") + path("M-2 -4C-6 -12 -14 -17 -20 -17C-20 -9 -14 -2 -8 0", "#d9dde2", stroke="#2a2d33", sw=1.1, join="round") + path("M0 -18L2 -4M4 -12L5 -2M-14 -13L-7 -3", "none", stroke="#8a8f96", sw=.9) + circle(17, 1.2, .8, INK)
    d += path("M22 4L18 9M13 12V8.6H24M13 9L10.6 15H15.6ZM24 9L21.4 15H26.4Z", "none", stroke="#2a2d33", sw=.9)
    k.add(g(d, 149, 93, .92))
    k.over(lab(151, 58.6, "In Support Of", 14, r, 77, "'Snell Roundhand','Segoe Script',cursive", "700"))
    tag(k, "VICTIMS OF CRIME", b, 135.4, 15, 80, 217, SANS, "600")


@ok("Downed Bikers Association")
def downed(k):
    frame(k)
    r = "#c8202c"
    s = rect(0, 0, 45, 62, r, stroke=INK, sw=1.6) + path("M0 62V48C6 42 10 40 16 40L30 42C38 44 42 50 45 56V62Z", "#2a6aa8") + path("M8 44L12 24C14 18 20 17 24 19L34 22L36 30L33 34L30 28L28 44Z", "#8a8f96", stroke=INK, sw=1.4, join="round")
    s += path("M12 22C10 28 6 34 8 40L16 42", "none", stroke=INK, sw=2.4) + path("M14 7C14 2 25 1 26 7L25 14C24 18 17 18 16 14Z", "#d9a07a", stroke=INK, sw=1.2) + path("M13 7C13 -1 27 -1 27 6L20 6.6Z", INK) + path("M15.4 8.6H25", "none", stroke=INK, sw=2.4) + path("M17 13C19 11.6 22 11.6 24.4 13L22.4 17H18.4Z", "#4a3020")
    s += path("M24 22L34 18L40 20M34 18L36 12M40 20L42 15", "none", stroke=INK, sw=2.2, cap="round") + circle(37, 14, 2.4, "#e8c02c", stroke=INK, sw=.8) + circle(28, 34, 6, "#e4e7ea", stroke=INK, sw=1.8) + circle(28, 34, 2.8, "#f7f3d0")
    s += circle(26, 53, 9.6, INK) + circle(26, 53, 5.6, "#6a6f78") + path("M26 40V54M20 42L24 54M34 42L29 54M12 46L20 48", "none", stroke="#c9ced4", sw=1.5) + path("M36 46C40 48 42 52 42 58", "none", stroke="#e8c02c", sw=2)
    k.add(g(s, 19, 52))
    num(k, 80, 279, 6, 51, 62)
    tag(k, "DOWNED BIKERS ASSOCIATION", INK, 134, 11, 72, 227, HUMAN, "700")


@ok("Ducks Unlimited")
def ducks(k):
    bg = k.lin([(0, "#a9b4c0"), (.35, "#a49ca4"), (.65, "#b08c78"), (1, "#c98a5c")])
    ghost = path("M70 40C90 20 130 14 160 22C200 10 226 30 214 60C230 70 250 74 262 70C250 90 220 96 190 92M70 40C60 60 70 84 96 92", "none", stroke="#c4bcc0", sw=7, opacity=.4)
    frame(k, INK, bg, ghost, "".join(path(f"M{x} 150l{(i % 5) - 2} -{8 + (i * 7) % 12}", "none", stroke="#9a6a44", sw=.8, opacity=.6) for i, x in enumerate(range(10, 290, 6))), hole="#b09a90", edge="#bcb0ac")
    split(k, (12, 110), (190, 287), 48, 61)
    dk = "#2a2624"
    s = path("M44 38C32 34 18 24 6 8C16 10 26 14 34 18L24 6C34 10 46 18 54 30Z", "#b9aea4", stroke=dk, sw=1, join="round") + path("M14 14L40 32M24 14L46 30", "none", stroke="#6a605a", sw=.9)
    s += path("M40 50C38 38 44 26 54 20L64 26C66 40 62 54 50 66C40 74 26 80 14 84C18 74 30 62 40 50Z", "#d9d0c6", stroke=dk, sw=1, join="round") + path("M46 40C46 28 52 20 58 18L68 22C68 32 62 42 52 46Z", "#6a3a24", stroke=dk, sw=.9) + path("M14 84C8 86 4 86 2 82C8 80 12 76 18 70L26 76Z", "#26221f", stroke=dk, sw=.8)
    s += path("M52 48C64 50 76 58 88 60C98 62 106 64 112 62C102 74 84 80 66 78C54 76 46 68 46 58Z", "#e9e3da", stroke=dk, sw=1, join="round") + path("M60 58C76 66 92 68 108 64M56 64C70 74 86 76 98 72M52 56L64 62", "none", stroke="#8a7f76", sw=.9) + path("M88 60L104 64L98 68L84 65Z", "#2f5aa8")
    s += path("M55 17C52 9 56 1 65 0C72 0 77 5 76 11L70 20C64 23 58 22 55 17Z", "#1f6a3e", stroke=dk, sw=1) + path("M54 17C58 21 65 23 70 20L69 24C64 26 57 24 53.4 20Z", "#f6f3ec") + path("M75 6C81 7 87 8 91 11C88 13.6 82 14 76 13Z", "#e0b43a", stroke=dk, sw=.8, join="round") + circle(69, 6.4, 1.3, INK) + circle(69.4, 6, .4, WHITE)
    s += path("M28 80L22 90L34 86M36 78L34 88L44 82", "#e8842c", stroke="#a8541c", sw=.9, join="round")
    k.add(g(s, 97, 40, .96))
    k.over(span(72, 226, 138, "Ducks Unlimited.", 20, "#2a2422", OLDSERIF, "500", small=.8))
    k.add(path("M240 118H284V140C276 136 268 138 262 136L250 138L240 134Z", "none", stroke="#3a322e", sw=1.1), path("M250 134C248 127 252 121 259 121C265 121 268 125 267 129C271 129 276 131 280 134C274 136 268 135 264 133C263 137 258 138 254 137", "none", stroke="#3a322e", sw=1.6, cap="round"), circle(260, 126, 1, "#3a322e"))


@ok("Eastern Star")
def eastern_star(k):
    frame(k)
    split(k, (13, 111), (185, 284), 52, 61)
    k.add(g(badges.oes_star(cols=("#f7f7f8", "#1f8a4a", "#d0303a", "#2a4fb0", "#f0d42c")), 149, 85, .96))
    for x, y, c in ((149, 55.6, "E"), (126, 74, "O"), (173, 74, "S")):
        k.over(circle(x, y, 2.6, WHITE, stroke=INK, sw=.6), text(x, y + 1.5, c, 4.2, INK, "700"))
    tag(k, "ORDER OF THE EASTERN STAR", INK, 136.4, 10.6, 71, 229, SERIF, "900")


def _deq_ribbon():
    b = "#2f3a9a"
    s = path("M54 120L66 122V133L56 135L61 128ZM246 120L234 122V133L244 135L239 128Z", "#1a2260") + path("M66 118C120 128 180 128 234 118L236 134C180 146 120 146 64 134Z", b, stroke="#1a2260", sw=.8, join="round")
    pid = "M73 129.6C122 138.4 178 138.4 227 129.6"
    return s, pid


def _deq(k):
    s, d = _deq_ribbon()
    i = k.id("deq")
    k.defs.append(f'<path id="{i}" d="{d}"/>')
    k.over(s, f'<text font-family="{OLDSERIF}" font-size="10.4" font-weight="700" fill="#ffffff" text-anchor="middle"><textPath href="#{i}" startOffset="50%" textLength="150" lengthAdjust="spacingAndGlyphs">Department of Environmental Quality</textPath></text>')


@ok("Environmental Awareness Bison")
def deq_bison(k):
    b = "#2f36a0"
    sky = k.lin([(0, "#7ab4e4"), (.4, "#d4e8f4"), (.5, "#eef2e4"), (.51, "#d9cf94"), (1, "#c4b872")])
    cl = "".join(ellipse(x, y, rx, ry, WHITE, .75) for x, y, rx, ry in ((60, 40, 50, 9), (110, 50, 60, 8), (200, 38, 44, 8), (262, 50, 44, 9), (30, 58, 40, 7)))
    r = random.Random(4)
    gr = "".join(path(f"M{r.uniform(8, 292):.0f} {r.uniform(84, 146):.0f}l{(i % 3) - 1} -5", "none", stroke=("#a89a54", "#e8dfae")[i % 2], sw=.8) for i in range(150))
    frame(k, b, sky, cl, gr, sticker=INK, hole="#b4b494", edge="#bcc4b0")
    split(k, (14, 111), (191, 289), 52, 62, b)
    k.add(ellipse(152, 97.6, 28, 2.6, "#8a7a40", .6), g(bison("#7a4024", "#4a2616", "#26130c"), 183, 55, -.66, .56))
    _deq(k)


@ok("Environmental Awareness Oklahoma Fields")
def deq_flowers(k):
    b = "#2f36a0"
    sky = k.lin([(0, "#c4d8f0"), (.35, "#ece4f2"), (.6, "#fbf6e8"), (.64, "#eee694"), (1, "#c9c86a")])
    cl = "".join(ellipse((i * 67) % 300, 14 + (i * 31) % 66, 34, 9, ("#ffffff", "#f4d8e8", "#cfe0f4")[i % 3], .5) for i in range(18))
    hill = path("M0 94C40 88 80 108 150 108C210 108 260 94 300 86V150H0Z", "#e4dc62")
    dots, r = "", random.Random(9)
    for i in range(620):
        x, y = r.uniform(6, 294), 94 + 52 * r.random() ** .8
        if y > 96 + 12 * math.sin(math.pi * x / 300):
            dots += circle(round(x, 1), round(y, 1), 1 + (i % 4) * .45, ("#d8303a", "#f4f2ee", "#5a62c4", "#f0a82c", "#d86aa8", "#5a9a3a")[i % 6])
    frame(k, b, sky, cl, hill, dots, sticker=INK, hole="#c4bcb0", edge="#c4c0c4")
    num(k, 50, 249, 6, 50, 62, b)
    _deq(k)


def _fbc(dark):
    p, pk, dp = "#e0189a", "#f28ac0", "#a80f6e"

    def fn(k):
        if dark:
            frame(k, WHITE, "#0e0e10", sticker=WHITE, sink="#6a6a70", hole="#5a5a60", edge="#5a5a60")
        else:
            r = random.Random(5)
            drops = "".join(path(f"M{r.uniform(8, 290):.1f} {r.uniform(9, 141):.1f}c2 -1.6 3.4 .4 1.6 2", "none", stroke="#d9a0bc" if i % 3 else "#8a7a84", sw=.7, cap="round", opacity=.7) for i in range(420))
            frame(k, INK, k.lin([(0, "#fdfbfc"), (.4, "#fbeaf2"), (1, "#f6d0e2")]), drops, edge="#c9b4be")
        rib = path("M31 116L22 108C28 98 38 82 42 68C44 58 42 52 38 49C33 45 29 50 29 58C30 72 40 88 60 104L54 116C38 98 24 78 24 60C24 46 32 40 40 43C50 47 50 62 46 74C42 88 36 104 31 116Z", pk)
        rib += path("M27 48C31 40 42 40 47 48C46 54 45 56 44 58C43 50 34 44 28.6 56C27 54 26 51 27 48Z", dp) + path("M24 60C24 78 38 98 54 116L60 104C40 88 30 72 29 58Z", "#f7a8d0")
        k.add(rib)
        stack(k, 85, "FBC", 47, 66, 12, p, 3, .3)
        num(k, 122, 253, 4, 52, 62, WHITE if dark else INK)
        ink = WHITE if dark else INK
        k.over(lab(96.6, 132, "FIGHT", 11.4, ink, 38, HUMAN, "700"), lab(142, 132, "BREAST", 11.4, p, 46, HUMAN, "700"), lab(194.4, 132, "CANCER", 11.4, ink, 50, HUMAN, "700"))
    return fn


ok("Fight Breast Cancer Black")(_fbc(True))
ok("Fight Breast Cancer Pink")(_fbc(False))


@ok("Folds of Honor Supporter")
def folds(k):
    r, b = "#d8183a", "#1f5c9a"
    frame(k, r)
    f = path("M0 -16C3 -16 4 -12 6 -11C9 -11 10 -7 12 -5C15 -5 16 -1 18 1C21 1 22 5 24 7C27 7 27 11 30 13L-30 13C-27 11 -27 7 -24 7C-22 5 -21 1 -18 1C-16 -1 -15 -5 -12 -5C-10 -7 -9 -11 -6 -11C-4 -12 -3 -16 0 -16Z", b) + path("M-24 8.4H24", "none", stroke=WHITE, sw=.9)
    f += star(0, -7, 3, WHITE) + star(-7, 2, 3, WHITE) + star(7, 2, 3, WHITE) + star(-15, 3.4, 2, WHITE) + star(15, 3.4, 2, WHITE) + star(0, 3, 2, WHITE)
    k.add(g(f, 40, 79))
    num(k, 81, 278, 6, 48, 62, r)
    tag(k, "FOLDS OF HONOR", b, 137, 15, 75, 222, "Optima,Candara,'Palatino Linotype',serif", "500")


@ok("Four H")
def four_h(k):
    gr = "#12a050"
    frame(k)
    num(k, 19, 217, 6, 52, 61, gr)
    k.over(g(mo_.clover(gr), 228, 48, 1.02, 1.0))
    tag(k, "TO MAKE THE BEST BETTER", INK, 138, 14, 75, 224, NARROW, "800")
