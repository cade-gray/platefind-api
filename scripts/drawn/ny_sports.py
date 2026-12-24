"""New York's team, NASCAR and college plates. Team and school marks are plain
lettering and generic figures in the right colours."""

import math
import re

import greek
import honors as hon
import ok_nascar
import sports
import varsity
from clubs import blob, both, ring
from insignia import arc_text
from kit import CONDENSED, OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from ny import CX, HEAD, INK, NAVY, RED, WHITE, WIDE, at, clip, frame, num, ny, oval, plate, slots, tag

SLAB = "Rockwell,'Roboto Slab','American Typewriter',Georgia,serif"
DIN = "'DIN Alternate','Bahnschrift','Helvetica Neue',Arial,sans-serif"
BR = "'Brush Script MT','Segoe Script','Snell Roundhand',cursive"


def bare(k, art, ink=INK, x=157, w=138, y=31, size=24, slot=True):
    """A full-picture sheet with the name in plain black capitals."""
    k.add(art)
    k.over(lab(x, y, "NEW YORK", size, ink, w, DIN, "700", stroke=ink, sw=.7))
    if slot:
        slots(k)


def word(body, x, y, size, fill, w, edge=None, sw=2, family=WIDE, weight="900", style=None, edge2=None, sw2=4, **kw):
    out = ""
    for c, s in ((edge2, sw2), (edge, sw)):
        if c:
            out += lab(x, y, body, size, c, w, family, weight, style=style, stroke=c, sw=s, **kw)
    return out + lab(x, y, body, size, fill, w, family, weight, style=style, **kw)


# ------------------------------------------------------------------ baseball

def _yankees():
    r, b = "#d8303c", "#1c4a94"
    hat = path("M-2 -30L20 -30L17 -15L1 -14Z", WHITE, stroke=r, sw=1) + "".join(path(f"M{x} -30L{x + .8} -15H{x + 3.4}L{x + 3.6} -30Z", r) for x in (1, 7.4, 13.6)) + path("M0 -18L18 -19L18 -13L1 -12Z", b) + path("M-9 -11C-2 -15 16 -16 26 -13C22 -7 0 -6 -9 -11Z", WHITE, stroke=b, sw=1.2)
    bat = blob("-14,35! -17,37 -18,34 -15.6,32! -4,8 5,-3 10,-8! 14,-6 13,-2 9,3! 1,13 -8,25 -14,35!", "#e8636c", stroke=r, sw=1)
    return sports.baseball(33, r) + hat + bat + sports.script("Yankees", 60, 21, r, WHITE, 1.6, rotate=-4)


plate("New York Yankees", None, _yankees, where=(56, 84, 1.12))


def _mets():
    b, o = "#1c4a94", "#f06a28"
    sky = path("M-31 4V-6H-27V-12H-23V-6H-20V-17H-15V-10H-12V-20L-9 -24L-6 -20V-9H-3V-24L-1 -30L1 -24V-9H5V-19H10V-12H13V-22H18V-10H22V-15H26V-6H31V4C31 22 18 31.4 0 31.4C-18 31.4 -31 22 -31 4Z", b)
    cable = "M-31 14C-22 14 -18 6 -15 6C-11 16 11 16 15 6C18 6 22 14 31 14M-30 17H30M-29 19.4H29"
    out = circle(0, 0, 33, WHITE, stroke=o, sw=1.8) + sky + path(cable, "none", stroke=WHITE, sw=1.1) + "".join(path(f"M{x} 17V13", "none", stroke=WHITE, sw=.6) for x in range(-12, 13, 3)) + rect(-16, 5, 2, 15, WHITE) + rect(14, 5, 2, 15, WHITE)
    out += "".join(path(f"M{x - 1.4} {y - 2}L{x} {y}L{x + 1.4} {y - 2}", "none", stroke=o, sw=.8) for x, y in ((-24, -16), (-17, -22), (17, -22), (24, -16), (-8, 27), (8, 27)))
    return out + sports.script("Mets", 46, 27, o, WHITE, 1.8, rotate=-8)


plate("New York Mets", None, _mets, where=(CX, 82, 1.2))
plate("Brooklyn Dodgers", None, circle(0, 0, 39.4, WHITE, stroke="#d8303c", sw=1.4) + word("B", 0, 22, 62, "#1f4fa0", 38, "#1f4fa0", 1.6, SLAB, "900") + rect(-22, -4, 8, 6, "#1f4fa0"), where=(CX, 84, 1))


def _nyg_ws():
    n, r = "#23306a", "#d8303c"
    return lab(0, -14, "NY", 23, n, 21, OLDSERIF, "700", stroke=n, sw=.8) + path("M-37 -11H37L40 11L30 17C18 26 -18 26 -30 17L-40 11Z", n, stroke="#c9a03c", sw=1.2, join="round") + lab(0, -3.6, "WORLD SERIES", 8, WHITE, 60, SANS, "900") + word("CHAMPIONS", 0, 8.6, 13.4, WHITE, 72, r, 1.6, SLAB, "900") + rect(-9, 11, 18, 10, WHITE, rx=1.4) + rect(-8.4, 11.6, 8, 8.8, "#2a5ab0") + rect(.4, 11.6, 8, 8.8, r) + path("M-2 20C-2 16 0 15 2 12.4L4 14L2 20Z", WHITE) + lab(-18, 19, "20", 7.6, "#e8b83a", 9, SANS, "900") + lab(18, 19, "09", 7.6, "#e8b83a", 9, SANS, "900")


plate("New York Yankees World Series Champions 2009", "WSC", _nyg_ws, where=(CX, 85, 1))


def _li_ducks():
    o, dk = "#ee8a35", "#2a1a10"
    foot = path("M-6 -40C-1 -44 3 -42 5 -36L8 -26C16 -28 24 -30 31 -27C36 -24 35 -18 30 -15L22 -9C28 0 32 8 28 14C22 19 14 14 10 16C4 28 -4 38 -12 36C-18 34 -16 26 -18 18C-26 14 -34 8 -31 0C-28 -6 -22 -4 -18 -8C-22 -16 -30 -24 -26 -30C-22 -35 -14 -30 -9 -26Z", o, stroke=dk, sw=1.8, join="round") + path("M-3 -34L0 -10M26 -22L8 -8M-22 -26L-8 -8M22 9L8 2", "none", stroke="#c8641c", sw=1.2)
    tail = path("M-38 24C-20 16 14 16 36 10C40 14 38 18 32 18C14 19 -14 24 -30 34C-34 32 -30 28 -38 24Z", o, stroke=dk, sw=1.4)
    d = circle(-24, 2, 14, o, stroke=dk, sw=1.8) + path("M-33 -3C-30 -10 -20 -10 -17 -4C-15 1 -17 4 -20 5C-14 6 -12 9 -14 11C-20 12 -28 12 -32 8C-34 5 -34 0 -33 -3Z", WHITE, stroke=dk, sw=1.1) + circle(-24, -2, 1.6, dk) + path("M-20 3C-15 2 -12 5 -11 8C-15 9 -19 8 -22 6Z", "#f4c02c", stroke=dk, sw=.8)
    return foot + tail + d + word("ucks", 14, 14, 24, o, 46, dk, 3.4, SLAB, "900", "italic", rotate=-7) + lab(8, -9, "Long Island", 6.6, dk, 30, BR, "700", rotate=-5)


plate("Long Island Ducks", None, _li_ducks, "Long Island Ducks", 127, 17, "#157a3a", CONDENSED, "700", where=(CX, 84, 1))


def _redwings():
    r, y = "#d8202c", "#f4c02c"
    bird = path("M-14 -4C-18 -18 -10 -31 2 -33C10 -33 14 -30 16 -26L25 -22C20 -18 14 -18 9 -18C10 -12 8 -6 2 -2Z", r, stroke=INK, sw=1.6, join="round") + path("M8 -27L25 -22C20 -18 14 -18 8 -19Z", y, stroke=INK, sw=1) + path("M-8 -30C-4 -37 6 -38 11 -33L18 -32L10 -29C4 -31 -4 -30 -8 -26Z", "#1f2a4a", stroke=INK, sw=1) + circle(5, -25, 2.2, WHITE, stroke=INK, sw=.7) + circle(5.8, -25, .9, INK)
    bat = path("M8 -9L31 -20C36 -22 38 -17 34 -15L10 -5Z", y, stroke=INK, sw=1.2) + path("M-16 -8C-28 -8 -34 0 -36 6L-18 2C-10 4 8 4 14 -2C8 -12 -6 -12 -16 -8Z", r, stroke=INK, sw=1.4)
    under = path("M-22 16L-26 24L-18 21L-14 28L-8 21L0 27L4 21L12 26L14 20L24 23L22 15Z", "#f07a1c", stroke=INK, sw=1.2)
    return bird + bat + under + rect(-26, -5, 52, 7, INK) + lab(0, .6, "ROCHESTER", 6.4, y, 47, WIDE, "900") + word("RED WINGS", 0, 16.6, 18, WHITE, 74, INK, 6, SLAB, "900") + word("RED WINGS", 0, 16.6, 18, WHITE, 74, r, 1.4, SLAB, "900")


plate("Rochester Red Wings", None, _redwings, where=(CX, 85, .98))


@ny("Birthplace of Baseball")
def birthplace(k):
    frame(k)
    ball = sports.baseball(26, "#c8303a", "#8a7a6a", k.rad([(0, "#ffffff"), (.7, "#f3ece0"), (1, "#c9bba6")], .4, .35, .7))
    k.add(at(ball + arc_text("BIRTHPLACE", 30, 0, 13, NAVY, span=150, family=HEAD) + arc_text("OF BASEBALL", 30, 180, 13, NAVY, span=150, family=HEAD, inside=True) + circle(-34, 3, 1.4, NAVY) + circle(34, 3, 1.4, NAVY), CX, 81))
    num(k, k.number(3) + "BBK")
    tag(k, "EMPIRE STATE", 148, 17, NAVY, HEAD, "700", x=154, y=132)


# ------------------------------------------------------------------ buffalo, hockey, basketball

def _bills():
    """A buffalo charging to the right with a red streak along its side, 78 wide."""
    b, r = "#1c4a9c", "#d8202c"
    d = "M-36 -3C-24 -7 -14 -13 -5 -20C4 -27 18 -28 25 -18C33 -19 37 -12 36 -4C35 2 32 6 30 13C27 9 23 7 19 6C18 11 14 15 9 15L5 18H-3L0 14L6 12L7 7C3 9 0 10 -3 11L-6 7C-13 8 -20 9 -25 13C-29 18 -33 23 -35 29L-41 27C-39 20 -35 13 -30 8L-37 6Z"
    st = "M-40 1L27 -9C24 -6 25 -3 28 -1L-43 10Z"
    return path(d, WHITE, stroke=WHITE, sw=4, join="round") + path(d, b) + path("M-24 13C-20 19 -23 24 -25 29L-30 28C-29 22 -30 18 -29 15Z", b, stroke=WHITE, sw=.6) + path(st, r, stroke=WHITE, sw=1.4) + path("M27 -9C32 -11 33 -7 31 -4", "none", stroke=WHITE, sw=1.4) + circle(32.4, -2, .9, WHITE)


def big_helmet(k, shell, hi, mask, decal="", stripe=None):
    """A football helmet lying across the right of the sheet, facing left."""
    s = k.rad([(0, hi), (1, shell)], .45, .25, .8)
    out = path("M150 74C150 28 182 -14 240 -16H306V120L262 118C250 112 240 100 226 98C206 96 192 104 176 102C160 100 150 90 150 74Z", s, stroke=WHITE, sw=.8)
    if stripe:
        out += path("M154 52C162 16 188 -10 226 -20H244C204 -8 176 18 164 56Z", stripe)
    out += path("M196 62C214 54 236 58 242 76C246 92 236 100 226 98C210 94 198 84 196 62Z", "#36405a", opacity=.7) + circle(258, 82, 5, "#2a3348", opacity=.6) + circle(258, 82, 2.4, WHITE, opacity=.7)
    bars = "M222 100C196 98 160 100 132 110M224 108C200 112 164 118 128 128M132 110C124 118 124 130 134 142M156 104C150 116 152 130 160 150M186 101C182 114 184 132 192 150M226 104C220 118 214 134 206 150M126 140C160 134 190 136 212 140"
    return out + decal + g(path(bars, "none", stroke="#6a7690", sw=6, cap="round", join="round") + path(bars, "none", stroke=mask, sw=4.4, cap="round", join="round"), opacity=.75)


@ny("Buffalo Bills")
def bills(k):
    bg = rect(0, 0, 300, 150, k.lin([(0, "#8ea8d8"), (.35, "#cfdcf0"), (.55, "#dfe6d6"), (1, "#c3d28e")]))
    bg += path("M0 88C60 78 100 82 130 96V150H0Z", "#c9d69c", opacity=.8) + "".join(ellipse(x, y, 12, 4, "#ffffff", .35) for x, y in ((20, 20), (90, 12), (40, 48), (70, 60)))
    bare(k, bg + g(big_helmet(k, "#6a8ac4", "#f4f7fc", "#eef2f8", path("M244 6C262 -2 286 0 306 10V24C288 14 266 12 246 20Z", "#d8404c") + path("M250 0C266 -10 290 -8 306 0V10C286 0 264 -4 250 4Z", "#1f4a9c")), opacity=.85), "#0f2f6a", 150, 130, 31)
    k.add(at(_bills(), 58, 72), word("BILLS", 57, 117, 21, "#1c3f8a", 60, WHITE, 2, SLAB, "900"))
    num(k, k.number(3) + "BLK", fill="#0f2a5c")


@ny("New York Giants")
def giants(k):
    b, r = "#1c3f94", "#c8202c"
    bg = rect(0, 0, 300, 150, k.lin([(0, "#7a86a4"), (.4, "#9fb0c8"), (.6, "#8fa07c"), (1, "#c0c9a4")])) + g(big_helmet(k, "#2f4a9c", "#a9b9e4", "#c9d0dc", lab(268, 62, "ny", 52, WHITE, 52, WIDE, "900", style="italic"), "#d8404c"), opacity=.85) + "".join(line(x, 150, x + 4, 128 + x % 7, "#7a8a5a", 1, opacity=.6) for x in range(4, 130, 6))
    bare(k, bg, INK, 150, 130, 31)
    k.add(word("ny", 57, 90, 52, b, 60, WHITE, 2.4, SLAB, "900", edge2=r, sw2=6))
    num(k, k.number(3) + "GMN", fill=INK)
    k.over(word("GIANTS", 148, 132, 15, b, 39, WHITE, 1.6, CONDENSED, "700") + rect(129, 133.4, 38, 1.2, r))


@ny("New York Jets")
def jets(k):
    gr = "#0f5a3a"
    bg = rect(0, 0, 300, 150, k.lin([(0, "#a9b2ac"), (.6, "#93a099"), (1, "#5a6664")])) + "".join(ellipse((i * 47) % 300, (i * 23) % 90, 9 + i % 5, 6 + i % 3, ("#c3cac4", "#7d8a82", "#a3b0a8", "#6a7a72")[i % 4], .5) for i in range(34))
    bg += path("M0 150V92C26 78 70 82 96 100C116 114 122 132 120 150Z", "#1f7a4c") + path("M6 104C40 88 84 98 104 124", "none", stroke="#6ab88c", sw=5, opacity=.8) + lab(48, 142, "JETS", 30, WHITE, 78, WIDE, "900", style="italic")
    glove = "M16 34C10 22 14 6 26 6C28 0 38 0 40 5C44 1 53 3 54 9C60 7 68 12 67 20L76 40C80 50 70 58 62 52L56 46C44 52 24 50 16 34Z"
    bg += path("M46 44L76 34L112 96L92 108Z", "#23292a") + path(glove, "#eef1f0", stroke="#7a8482", sw=1.4) + path("M27 8C28 18 32 26 38 32M40 6C41 16 45 24 51 30M54 10C55 18 58 24 62 28", "none", stroke="#a3adab", sw=1.6) + path("M52 46L66 38L72 50L60 56Z", "#1f7a4c")
    bg += path("M150 150C158 128 190 116 232 120C262 122 288 130 300 142V150Z", "#141a1a", opacity=.55)
    bare(k, bg, INK, 150, 130, 31)
    k.add(at(oval(0, 0, 39, 22, WHITE) + oval(0, 0, 37, 20, gr) + oval(0, 0, 33.6, 17, "none", stroke=WHITE, sw=1.2) + lab(2, -5, "NEW YORK", 7, WHITE, 40, WIDE, "900", style="italic") + lab(0, 8, "JETS", 17, WHITE, 50, WIDE, "900", style="italic") + oval(0, 11.6, 6, 3, WHITE), 57, 82))
    num(k, k.number(3) + "JTK", fill=INK)


def _superbowl():
    b, r = "#1f3f8a", "#c8202c"
    cup = path("M-3 -30L-1.4 -41H1.4L3 -30Z", "#9aa2ac") + oval(0, -42, 4.6, 2.8, "#c3c9d0", stroke="#6a727c", sw=.7) + path("M-9 -28H9L6 -32H-6Z", "#8a929c") + lab(0, -29, "XLVI", 6, "#5a626c", 15, SANS, "900")
    return cup + rect(-28, -26, 56, 58, b, rx=2, stroke=r, sw=1.4) + lab(0, -18.6, "SUPER BOWL", 7.4, WHITE, 48, SANS, "900") + rect(-37, -16, 74, 11.6, r, stroke=WHITE, sw=1.2) + lab(0, -7, "CHAMPIONS", 9.6, WHITE, 68, SANS, "900") + word("ny", 0, 21, 33, WHITE, 40, r, 1.4, SLAB, "900") + rect(-20, 25, 40, 2, WHITE)


plate("Giants Super Bowl Champs 2012", "NYG", _superbowl, "SUPER BOWL CHAMPIONS", 151, 11.4, "#c8202c", SANS, "700", where=(CX, 88, .98), y=131)


def _nets():
    d = "M-39 -32C-14 -41 14 -41 39 -32C38 -12 38 4 28 18C20 28 10 34 0 40C-10 34 -20 28 -28 18C-38 4 -38 -12 -39 -32Z"
    return path(d, INK, stroke=INK, sw=1.6) + g(path(d, "none", stroke=WHITE, sw=1.6), 0, 0, .9) + word("NETS", 0, -6, 27, WHITE, 62, None, family=SANS) + g(sports.basketball(16, INK, WHITE, 1.4), 0, 12) + circle(0, 12, 8.6, INK) + lab(0, 19, "B", 20, WHITE, 13, SANS, "900")


plate("Brooklyn Nets", None, _nets, "BROOKLYN NETS", 118, 17, INK, CONDENSED, "400", where=(CX, 83, 1), y=132)


def _knicks():
    b, o = "#1c5aa8", "#f0822c"
    out = path("M-35 -18H35L0 38Z", "#c3c9d0", stroke="#7a828c", sw=1.6, join="round") + g(sports.basketball(15, o, "#5a3a1a", 1.2), 0, 15)
    ltr = lambda dy, c, e=None, s=0: "".join(lab(x, y + dy, ch, h, c, w, SANS, "900", stroke=e, sw=s) for ch, x, y, h, w in (("K", -30, 4, 25, 13), ("N", -17, 2, 21, 12), ("I", -7, .6, 18, 4.4), ("C", 2, .4, 18, 11), ("K", 14.6, 1.6, 21, 12.4), ("S", 28.6, 4, 25, 13)))
    return out + ltr(1.2, "#6a727c", "#6a727c", 4) + ltr(0, b, b, 3) + ltr(0, o) + lab(0, -18.6, "NEW YORK", 7, b, 27, SANS, "900")


plate("New York Knicks", None, _knicks, where=(CX, 81, .98))


def _sabres(k):
    n, y = NAVY, "#f0b02c"
    sab = "".join(g(path("M-37 -17C-22 0 -4 12 12 22L10 25C-8 16 -26 2 -37 -17Z", WHITE) + path("M8 18C14 22 12 27 7 29C16 32 22 29 25 27M14 24L25 30", "none", stroke=y, sw=2.4, cap="round"), 0, 2, s, sy=1) for s in (1, -1))
    buf = "M-27 -12C-27 -20 -19 -29 -8 -30C2 -31 8 -25 15 -23C21 -23 25 -20 25 -15L30 -20C31 -17 28 -13 26 -11C26 -6 23 -4 20 -4C20 -1 21 1 23 2L19 3C16 1 14 -2 12 -5C6 -3 2 -4 -3 -4C-5 0 -3 2 0 4L-6 5C-9 2 -10 -1 -11 -4L-14 -3C-16 0 -15 3 -12 5H-18C-21 1 -21 -3 -20 -7L-23 -4C-26 -4 -28 -8 -27 -12Z"
    return circle(0, 0, 40, n, stroke="#7a828c", sw=1) + circle(0, 0, 37, "none", stroke=y, sw=2.8) + sab + g(path(buf, WHITE, stroke=n, sw=1.4, join="round") + path("M-25 -15C-21 -14 -19 -17 -20 -20", "none", stroke=n, sw=1.1) + circle(-23, -10.6, .9, n) + path("M4 -34L18 -29M14 8L26 3", "none", stroke=WHITE, sw=1.2, cap="round"), 0, 3)


plate("Buffalo Sabres", None, _sabres, where=(CX, 84, 1))


def _bandits():
    o, p = "#ee8a2c", "#3a2a6a"
    stick = path("M-10 26L26 -4", "none", stroke="#c9a06a", sw=2.6) + path("M24 -4C26 -14 38 -16 41 -9C42 -2 35 4 28 4Z", "#f4ead0", stroke=INK, sw=1.4) + path("M28 -7L36 1M33 -11L39 -5M27 -2L36 -12M31 3L40 -8", "none", stroke=INK, sw=.7)
    fist = path("M-34 20C-32 12 -24 9 -16 10C-9 10 -5 14 -6 20C-7 26 -12 28 -18 28C-24 30 -34 28 -34 20Z", o, stroke=INK, sw=1.4) + path("M-15 28L-13 20M-20 29L-18 21M-10 26L-9 20", "none", stroke=INK, sw=1) + path("M-37 30L-28 26L-26 30L-35 34Z", "#8a8e9a", stroke=INK, sw=1.1)
    man = path("M23 6C28 2 34 2 35 7C35 12 30 14 25 13Z", o, stroke=INK, sw=1.3) + path("M-3 10C-2 18 6 25 15 33C21 26 26 18 25 8Z", "#9a9ea8", stroke=INK, sw=1.4, join="round") + path("M-1 5H24L25 12C18 9 6 9 -2 13Z", INK) + path("M5 9L10 10.6M20 8.6L15 10.6", "none", stroke=WHITE, sw=1.8, cap="round") + path("M-12 6L-3 10L-9 15Z", "#9a9ea8", stroke=INK, sw=1.1)
    man += path("M-17 7C-12 -2 -4 0 0 -4C0 -13 5 -17 11 -14C17 -17 22 -12 22 -4C27 -4 31 -6 32 -4C30 3 22 5 14 4C4 3 -4 6 -8 10C-13 11 -17 10 -17 7Z", o, stroke=INK, sw=1.5, join="round") + path("M0 -4C6 0 16 0 22 -4M8 -13C9 -9 12 -8 14 -9", "none", stroke=INK, sw=1.1) + fist
    return path("M-34 -24L38 -30L41 -12L-14 10L-42 24L-34 0Z", p, stroke=INK, sw=1.4, join="round") + lab(12, -31, "BUFFALO", 6.4, o, 44, WIDE, "900", rotate=-4) + word("BANDITS", 0, -4, 26, WHITE, 70, p, 3, SLAB, "900", "italic", rotate=-8) + stick + man


plate("Buffalo Bandits", None, _bandits, where=(56, 84, 1))


def _islanders():
    b, o = "#1c4f9c", "#f0702a"
    out = circle(0, 0, 40, o) + circle(0, 0, 38, WHITE) + circle(0, 0, 36.4, b)
    isl = path("M-36 2C-28 0 -20 -2 -12 -6C-2 -10 6 -8 14 -10C22 -13 30 -14 34 -12C28 -8 22 -6 26 -4C20 -1 12 2 4 4C-6 8 -22 10 -34 10Z", o, stroke=WHITE, sw=.8)
    return out + isl + word("NY", 0, -10, 27, WHITE, 42, b, 1, SANS, "900") + path("M19 -30L4 10L-10 14L-9 17L7 14L22 -28Z", WHITE, stroke=b, sw=.8) + ellipse(20, 12, 5, 2.4, WHITE) + arc_text("ISLANDERS", 22.6, 180, 13.4, o, span=150, family=SANS, inside=True, cy=3)


plate("New York Islanders", None, _islanders, where=(CX, 84, 1))


def _americans(k):
    r, b = "#d8202c", "#2a3f94"
    d = "M-24 -20C-14 -16 -8 -20 0 -28C8 -20 14 -16 24 -20C22 -12 30 -4 27 8C24 20 10 24 0 30C-10 24 -24 20 -27 8C-30 -4 -22 -12 -24 -20Z"
    fl = rect(-32, -30, 64, 62, WHITE) + "".join(rect(-32, y, 64, 5, r) for y in (-9, 1, 11, 21)) + rect(-32, -30, 64, 19, b) + "".join(star(x, y, 4, WHITE) for x, y in ((-14, -14), (0, -20), (14, -14), (0, -11)))
    return g(clip(k, fl, d), rotate=-18) + g(path(d, "none", stroke=b, sw=1.6), rotate=-18) + word("Americans", 0, 13, 27, b, 82, WHITE, 3.4, BR, "700", "italic", rotate=-8) + word("Americans", 0, 13, 27, b, 82, b, .6, BR, "700", "italic", rotate=-8)


plate("Rochester Americans", None, _americans, "ROCHESTER", 148, 19, "#2a3f94", OLDSERIF, "400", where=(CX, 80, 1), y=133, x=152)


def _rhinos():
    gr, y, gy = "#1c6a3a", "#f4d02c", "#9aa2aa"
    ball = circle(27, -20, 13, WHITE, stroke=INK, sw=1.4) + poly([(27 + 5 * math.cos(math.radians(a)), -20 + 5 * math.sin(math.radians(a))) for a in range(-90, 270, 72)], INK) + "".join(path(f"M{27 + 5 * math.cos(math.radians(a)):.1f} {-20 + 5 * math.sin(math.radians(a)):.1f}L{27 + 11 * math.cos(math.radians(a)):.1f} {-20 + 11 * math.sin(math.radians(a)):.1f}", "none", stroke=INK, sw=1.3) for a in range(-90, 270, 72))
    head = circle(-4, -8, 24, gr, stroke=INK, sw=1.2) + path("M-27 14C-30 0 -26 -14 -16 -20C-14 -26 -8 -30 -5 -28C-4 -24 -5 -21 -7 -18C-2 -19 3 -18 6 -16C6 -21 10 -24 15 -23C16 -18 13 -14 10 -12C13 -7 14 -2 16 2C22 2 28 4 30 9C31 14 27 18 21 18C14 22 4 22 -2 18C-8 20 -18 20 -27 14Z", gy, stroke=INK, sw=1.6, join="round")
    head += path("M17 2C16 -6 19 -14 26 -20C27 -12 29 -4 27 4Z", "#f2ead0", stroke=INK, sw=1.2) + path("M10 -3C9 -8 11 -12 15 -14C15 -9 16 -5 15 -1Z", "#f2ead0", stroke=INK, sw=1) + path("M-2 -5L7 -1M-3 6C-1 9 -1 12 -4 15M14 13C18 15 22 15 26 13M-12 -24C-11 -21 -10 -19 -9 -18", "none", stroke=INK, sw=1.4, cap="round") + ellipse(3, 1.4, 2.2, 1.6, WHITE) + circle(3.6, 1.6, 1.1, INK) + circle(25, 8.4, 1.2, INK)
    return head + ball + word("Rochester", -10, -27, 15, INK, 50, "#c9d4cc", 1.6, "'Old English Text MT','Lucida Blackletter',Georgia,serif", "700", rotate=-9) + path("M-40 24L36 20L40 31L-30 35Z", y, stroke=INK, sw=1) + word("RHINOS", 0, 28, 22, gr, 74, INK, 3, SANS, "900", "italic", edge2=y, sw2=6)


plate("Rochester Raging Rhinos", None, _rhinos, where=(CX, 83, .98))


@ny("Bethpage Black Ryder Cup 2025")
def ryder(k):
    frame(k)
    b, au = "#1f4a94", "#d9a82c"
    d = "M-26 -34C-14 -36 -8 -39 0 -40C8 -39 14 -36 26 -34C28 -26 30 -20 32 -14V8C28 24 12 32 0 37C-12 32 -28 24 -32 8V-14C-30 -20 -28 -26 -26 -34Z"
    left = rect(-32, -40, 32, 80, WHITE) + "".join(rect(x, -40, 4, 80, "#c8202c") for x in (-30, -22)) + rect(-32, -40, 20, 18, b) + "".join(star(x, y, 1.8, WHITE) for x, y in ((-26, -30), (-20, -32), (-23, -26), (-17, -27)))
    cup = path("M-6 -20H6C6 -12 3 -9 1.4 -8V2H6V5H-6V2H-1.4V-8C-3 -9 -6 -12 -6 -20Z", au, stroke="#7a5a10", sw=.7) + both(path("M6 -18C11 -20 12 -12 4 -11", "none", stroke=au, sw=1.4)) + path("M-4 -21C-3 -26 3 -26 4 -21ZM-.8 -31H.8V-25H-.8Z", au, stroke="#7a5a10", sw=.5)
    body = left + rect(0, -40, 34, 80, "#1f4fb0") + "".join(star(x, y, 1.6, "#f4d02c") for x, y in ((18, -30), (24, -24), (26, -15), (20, -10))) + path("M-14 -40H14L12 8H-12Z", "#f4f6fa")
    k.add(at(path(d, "#c3c9d2", stroke="#8a929e", sw=3) + clip(k, body, d) + cup + rect(-36, 3, 72, 13, WHITE, stroke="#a9b2be", sw=.8) + lab(0, 13.6, "RYDER CUP", 11, b, 64, OLDSERIF, "400") + path("M-29 16H29C25 26 10 32 0 36C-10 32 -25 26 -29 16Z", b) + lab(0, 25.6, "2025", 8, "#d8d23a", 17, SANS, "700"), CX, 82, .98))
    num(k, k.number(3) + "RCB")
    tag(k, "BETHPAGE BLACK", 149, 14.4, b, HEAD, "400", x=154)


# ------------------------------------------------------------------ NASCAR

def logo(x, y, w, h):
    return path(f"M{x + 2} {y - 1.2}H{x + w + 1.4}L{x + w - 3.4} {y + h + 1.2}H{x - 3.4}Z", INK) + g(ok_nascar._bars(0, 0, w, h).replace("#2a86c8", INK), x, y)


def checks(dark=False):
    return g(ok_nascar._flag(), opacity=.62)


def racer(design, letters, side, rule=(("#111113", 79, 5),), x1=79, logo_at=(16, 113, 54, 11), over=""):
    @ny(design)
    def paint(k):
        k.face = "#fbfbfc"
        pic = side(k) if callable(side) else side
        k.add(checks())
        bare(k, clip(k, pic, f"M0 0H{x1}V150H0Z") + "".join(rect(x, 0, w, 150, c) for c, x, w in rule))
        num(k, k.number(3) + letters, fill=INK)
        k.over(over)
        if logo_at:
            k.over(logo(*logo_at))
    return paint


def _chastain(k):
    out = rect(0, 0, 82, 150, k.lin([(0, "#7ab83a"), (.14, "#e8f0d0"), (.22, "#f0808a"), (.6, "#e84a5a"), (.86, "#f6b0b4"), (.94, "#eef4dc"), (1, "#5aa83a")], 0, 0, 1, 0)) + "".join(blob(f"{x - 1.4},{y} {x},{y - 3} {x + 1.6},{y + 1} {x},{y + 2.6}", "#4a1a20") for x, y in ((24, 18), (52, 14), (20, 44), (62, 40), (58, 70), (18, 88), (64, 126), (24, 134), (46, 140)))
    return out


@ny("#1 Ross Chastain")
def chastain(k):
    k.face = "#fbfbfc"
    k.add(checks())
    bare(k, _chastain(k) + rect(74, 0, 4, 150, "#2f8a2a") + rect(78, 0, 3, 150, WHITE))
    k.over(ok_nascar.digits("1", 40, 86, 78, WHITE, ((INK, 9), (WHITE, 5.4), (INK, 3)), 40))
    k.over(ellipse(12, 97, 7, 6, "#2f8a3a") + ellipse(12, 98, 5, 4, "#e8404a") + word("Ross", 28, 101, 11, "#e8303c", 21, INK, 1.8, BR, "700") + word("CHASTAIN", 58, 101, 10, "#5ab83a", 40, INK, 2, SANS, "900", "italic"))
    num(k, k.number(3) + "RPM", fill=INK)
    k.over(logo(14, 112, 54, 11))


@ny("#8 Kyle Busch")
def busch(k):
    k.face = "#fbfbfc"
    k.add(checks())
    bare(k, rect(0, 0, 77, 150, "#0f0f11") + rect(77, 0, 2.6, 150, "#e8a85a") + rect(79.6, 0, 1.6, 150, WHITE) + rect(81.2, 0, 3, 150, "#e8a85a"))
    k.over(ok_nascar.digits("8", 42, 92, 92, WHITE, ((INK, 11), ("#e8a85a", 7), ("#8a5a2a", 2.4)), 66), ok_nascar.flourish(18, 105, 50, WHITE, 0))
    num(k, k.number(3) + "RPM", fill=INK)
    k.over(logo(14, 114, 54, 11))


def _hof(k):
    r = "#d8202c"
    s = rect(0, 0, 79, 150, "#141416") + "".join(path(f"M{x + 3} {y}h{w}l-3 8h-{w}Z", r) for x, y, w in ((12, 36, 16), (46, 32, 18), (10, 48, 18), (48, 44, 18), (12, 60, 16), (48, 56, 16)))
    s += circle(40, 34, 5, "#141416", stroke=WHITE, sw=.9) + path("M33 42L22 22L17 24L28 48L31 68H49L52 48L63 24L58 22L47 42Z", "#141416", stroke=WHITE, sw=1, join="round") + path("M19 22L17 16M22 21L21 15M58 21L59 15M61 22L63 16", "none", stroke=WHITE, sw=1.4, cap="round")
    s += "".join(rect(18 + i * 5.6, 68 + j * 4, 5.6, 4, r) for j in range(2) for i in range(8) if (i + j) % 2 == 0)
    return s + rect(8, 78, 64, 11.6, WHITE) + lab(40, 87.6, "HALL OF FAME", 10, r, 61, OLDSERIF, "700") + ok_nascar.flourish(12, 99, 56, WHITE, 0) + lab(56, 121.6, "HALL OF FAME", 6.4, "#5a9ad8", 36, WIDE, "900", style="italic") + lab(40, 127, "CHARLOTTE", 3.6, "#b9bec6", 30, SANS, "400")


racer("Dale Earnhardt NASCAR Hall of Fame", "DEK", _hof, ((RED, 78, 4), (WHITE, 82, 1.6), (INK, 83.6, 3)), 78, (8, 115.6, 28, 6))


def numbered(design, letters, n, bg, fill, edges, rule, sig, seed, w=62, size=60, base=84, sy=98):
    racer(design, letters, rect(0, 0, 80, 150, bg) + ok_nascar.flourish(10, sy, 62, sig, seed), rule, over=ok_nascar.digits(n, 42, base, size, fill, edges, w))


numbered("Denny Hamlin", "DHM", "11", "#17171a", WHITE, ((INK, 9), ("#e8702a", 6), ("#5a2a8a", 3.6)), (("#5a2f9a", 74, 6), (WHITE, 80, 1.6), (INK, 81.6, 3)), "#c9b8e8", 0, 64, 70, 84, 97)
numbered("Kevin Harvick", "KHV", "4", "#d81f28", WHITE, ((INK, 9), ("#d81f28", 5), (INK, 2.4)), ((INK, 77, 4), (WHITE, 81, 1.6), (INK, 82.6, 2)), WHITE, 1, 56, 70, 84, 98)
numbered("Martin Truex, Jr.", "RPM", "19", "#d81f28", WHITE, ((INK, 10), ("#d81f28", 4)), ((INK, 77, 4), (WHITE, 81, 1.6), (INK, 82.6, 2)), WHITE, 2, 74, 66, 86, 98)


def darkflag():
    return rect(0, 0, 84, 150, "#1c1c1f") + "".join(path(d, "#3f4046") for d in ("M0 14C14 8 26 10 38 4L48 30C34 38 20 34 0 44Z", "M48 30C60 24 70 26 84 18V62C74 66 66 64 58 66Z", "M0 88C16 80 40 78 58 66L68 100C46 112 24 108 0 122Z", "M68 100L84 94V136C78 138 76 140 78 150H60C62 130 66 116 68 100Z"))


@ny("NASCAR Fan")
def nascar_fan(k):
    k.face = "#fbfbfc"
    k.add(checks())
    bare(k, clip(k, darkflag(), "M0 0H80V150H0Z") + rect(80, 0, 1.6, 150, WHITE) + rect(81.6, 0, 3, 150, INK))
    k.over(logo(14, 38, 78, 15), word("FAN", 47, 112, 62, "#e8202c", 78, WHITE, 2.4, SANS, "900", "italic", edge2=INK, sw2=7))
    num(k, k.number(3) + "NFR", 106, fill=INK)


@ny("NASCAR Five Bar Plate")
def five_bar(k):
    k.face = "#c9cacd"
    bars = "".join(path(f"M{x} 0H{x + w}L{x + w - 26} 150H{x - 26}Z", c) for x, w, c in ((-4, 8, "#7a4a9a"), (6, 14, "#fbd45a"), (27, 14, "#ee3a40"), (49, 14, "#ee3a40"), (76, 36, "#0a6ebd")))
    k.add(checks())
    bare(k, path("M0 0H116L90 150H0Z", WHITE) + bars)
    num(k, k.number(3) + "RPM", fill=INK)
    k.over(logo(114, 123, 70, 14))


@ny("NASCAR Track Plate")
def track(k):
    bg = rect(0, 0, 300, 150, k.lin([(0, "#4a6a60"), (.16, "#7a8a84"), (.3, "#a39c96"), (1, "#8a8480")]))
    bg += path("M0 0H80C50 20 20 34 0 62Z", "#1f6a5a") + path("M0 62C20 34 50 20 90 0H104C60 24 24 44 0 78Z", "#d9dcd8") + path("M160 150C200 120 260 96 300 88V150Z", "#c3bdb6", opacity=.7) + path("M150 150C200 116 260 92 300 82", "none", stroke="#f0ece6", sw=2)
    car = ok_nascar.stock_car
    cars = "".join(g(car(a, b), x, y, s, s * .9, opacity=o) for a, b, x, y, s, o in (("#c86a3a", WHITE, 236, 2, .26, .6), ("#4a7ac8", WHITE, 262, 8, .26, .6), ("#c83a3a", "#f4d02c", 196, 10, .3, .7), ("#e8a83a", INK, 120, 12, .34, .7), ("#3a5a9a", WHITE, 84, 18, .4, 1), ("#e8b02c", "#1f3f8a", 58, 28, .46, 1), ("#d83a2c", WHITE, 18, 32, .5, 1), ("#2a8a4a", "#f4d02c", 50, 44, .52, 1), ("#e8702a", "#1f3f8a", 24, 52, .56, 1), ("#e8e8ea", "#c8202c", 4, 66, .58, 1), ("#1f4a9a", "#f4d02c", 34, 76, .62, 1)))
    cars += g(car("#e8c02c", "#5a2f9a", n="18"), 4, 94, .62, .72) + g(car("#e6e6ea", "#1f3f8a", n="2"), 56, 98, .56, .62)
    bare(k, bg + cars)
    num(k, k.number(3) + "RPM", 106, fill=INK)
    k.over(logo(114, 125, 68, 13))


def _petty(k):
    b = "#1f3f94"
    s = rect(0, 0, 78, 150, "#2ab4e8") + ellipse(41, 52, 29, 32, WHITE) + ellipse(41, 52, 27, 30, b)
    s += path("M14 40C20 43 28 41 31 37C31 28 37 24 44 26C51 24 58 29 57 37C61 39 66 38 69 34C67 44 56 49 43 48C31 50 18 48 14 40Z", WHITE, stroke=b, sw=.9, join="round") + path("M31 37C40 41 50 41 57 37V41C49 44 39 44 31 41Z", b)
    s += path("M31 48C29 53 28 60 31 66C33 73 40 78 45 77C52 75 55 68 56 62C57 56 56 51 56 48Z", WHITE) + path("M29 51H43L41 58H32ZM45 51H57L55 58H47Z", "#0f2350") + path("M35 67C40 65 46 65 52 67C48 70 40 70 35 67Z", b, stroke=b, sw=.9) + path("M44 58L42 64H46", "none", stroke=b, sw=1)
    return s + ok_nascar.flourish(12, 98, 58, b, 0)


racer("Richard Petty Historical", "RPT", _petty, ((WHITE, 76, 2), (INK, 78, 6), (WHITE, 84, 1)), 76)
racer("Watkins Glen International", "WGK", lambda k: darkflag() + path("M14 36C30 42 52 38 72 48L56 53C44 46 28 46 14 36Z", "#8fd0ec") + "".join(path(f"M{34 + i * 7} {41 + i * 1.6}l5 1l-3 4l-5 -1Z", INK) for i in range(4)) + word("Watkins", 42, 73, 20, "#e8202c", 68, WHITE, 2, SANS, "900", "italic") + word("Glen", 42, 90, 20, "#e8202c", 42, WHITE, 2, SANS, "900", "italic") + lab(42, 98, "INTERNATIONAL", 4.6, "#c9cdd4", 68, SANS, "400"), ((WHITE, 80, 1.6), (INK, 81.6, 3)), 80, (14, 107, 58, 11))


# ------------------------------------------------------------------ colleges

P = "#6a5ab0"
plate("City College of New York", None, circle(0, 0, 40, WHITE, stroke=P, sw=1) + circle(0, 0, 27.6, "none", stroke=P, sw=.8) + arc_text("COLLEGII URBIS NOV EBORAC SIGILLVM", 31, 0, 6.4, P, span=286, family=OLDSERIF) + arc_text("MDCCCXLVII", 31, 180, 6, P, span=56, family=OLDSERIF, inside=True) +
      "".join(g(path("M0 -4C-6 -6 -6 4 -3 8C-2 11 2 11 3 8C6 4 6 -6 0 -4Z", WHITE, stroke=P, sw=.9) + path("M-3 0H-1M1 0H3M0 1V4M-1.4 6H1.4", "none", stroke=P, sw=.7), x, y, s) for x, y, s in ((-11, 0, 1.3), (11, 0, 1.3), (0, 1, 1.9))) + "".join(circle(x, y, 2.6, "none", stroke=P, sw=.8) for x, y in ((-14, -9), (-9, -12), (-4, -14), (1, -15), (6, -14), (11, -11), (15, -7), (-17, -4), (17, -2), (-16, 10), (16, 10), (-12, 15), (12, 15), (-5, 20), (5, 20), (0, 22))) + lab(0, -19, "ADSPICE", 3.6, P, 13, OLDSERIF),
      "THE CITY COLLEGE OF NEW YORK", 150, 9.4, "#5a4aa4", SANS, "700", where=(57, 85, .97), y=130)
C = "#0f5a4a"
plate("Clarkson University", None, ring("CLARKSON UNIVERSITY", "18 · TECHNOLOGIA · 96", 39, 26, WHITE, WHITE, C, C, sw=1.8, size=7.4, spans=(184, 150), body=path("M-15 -17H8L15 -11V10L0 21L-15 10Z", WHITE, stroke=C, sw=2) + "".join(circle(x, y, 4, WHITE, stroke=C, sw=1.4) for x, y in ((-7, -7), (0, 1), (7, 9))) + path("M-15 -8L15 21M-6 -17L15 4", "none", stroke=C, sw=1.4) + rect(-15, 21, 30, .1, C)), "LET'S GO TECH!", 145, 17, C, "Avenir,'Avenir Next',Futura,sans-serif", "700", where=(CX, 84, 1), y=132.4)


def _fordham():
    m = "#7a1a3a"
    f = path("M-2 -30H40V-10H30C30 -16 28 -18 22 -18H16V-5H28V6H16V20H24V31H-2V20H4V-18H-2Z", "#b9bdc6", stroke=INK, sw=3) + path("M1 -27H37V-13H33C32 -19 28 -21 22 -21H13V-2H25V3H13V23H21V28H1V23H7V-21H1Z", m, stroke=WHITE, sw=1)
    w, d = "#eceef2", "#5a5e6a"
    horn = path("M-8 -26C-22 -40 -40 -28 -38 -14C-37 -3 -26 2 -20 -5C-16 -12 -24 -18 -28 -13", "none", stroke=INK, sw=12.6, cap="round") + path("M-8 -26C-22 -40 -40 -28 -38 -14C-37 -3 -26 2 -20 -5C-16 -12 -24 -18 -28 -13", "none", stroke=w, sw=9.6, cap="round") + "".join(path(dd, "none", stroke="#8a8e9a", sw=1) for dd in ("M-16 -38L-14 -28M-25 -37L-22 -28M-35 -32L-29 -25M-43 -22L-34 -19M-43 -11L-34 -12M-37 -1L-31 -7M-27 3L-25 -5"))
    head = path("M-10 -30C0 -36 12 -32 16 -24C18 -18 14 -14 13 -8C14 0 12 8 8 13C4 18 -4 18 -7 13C-12 6 -14 -4 -15 -12C-17 -20 -16 -26 -10 -30Z", w, stroke=INK, sw=1.6) + path("M-9 -15L-2 -12M6 -12L12 -15M-3 8C0 11 4 11 7 8M2 12V15", "none", stroke=INK, sw=1.4) + path("M-7 -14L-2 -11L-6 -10ZM11 -14L6 -11L10 -10Z", INK) + path("M-3 3L0 7M7 3L4 7", "none", stroke=INK, sw=1.6) + path("M-10 -26C-4 -32 6 -30 10 -25", "none", stroke=d, sw=1.2)
    return g(f, 2, 3) + g(horn + head, -5, 0, .9)


plate("Fordham University", "FDM", _fordham, "FORDHAM UNIVERSITY", 151, 15, "#7a1a3a", CONDENSED, "700", where=(58, 83, .95))


def _iu():
    c = "#a8242e"
    return path("M-32 -26H-14V-17H-18V6C-18 13 -13 17 -6 17V-30H-12V-40H12V-30H6V17C13 17 18 13 18 6V-17H14V-26H32V-17H28V10C28 21 20 27 6 27V31H12V40H-12V31H-6V27C-20 27 -28 21 -28 10V-17H-32Z", c)


plate("Indiana University", "IND", _iu, "INDIANA UNIVERSITY", 149, 15.6, "#a8242e", CONDENSED, "700", where=(CX, 82, .98))


def _iona():
    m, o = "#6a1a3a", "#e8a82c"
    knot = "".join(path(d, "none", stroke=c, sw=s) for c, s in ((m, 5.6), (o, 3), (m, .7)) for d in ("M-6 -14C-6 -20 6 -20 6 -14V14C6 20 -6 20 -6 14Z", "M-14 -6C-20 -6 -20 6 -14 6H14C20 6 20 -6 14 -6Z")) + circle(0, 0, 13, "none", stroke=m, sw=4) + circle(0, 0, 13, "none", stroke=o, sw=1.8)
    return g(knot, 0, -23, .92) + lab(0, 18, "IONA", 24, m, 66, HEAD, "700") + lab(0, 28, "UNIVERSITY", 9, m, 65, HEAD, "400")


plate("Iona University", None, _iona, "Fight the Good Fight", 128, 17, "#6a1a3a", "'Gill Sans','Trebuchet MS',sans-serif", "400", where=(CX, 82, 1), y=132.4)


def lion_shield(k=None):
    b, lt = "#1f56a4", "#a9cbee"
    d = "M-36 -29C-14 -39 14 -39 36 -29C37 -6 34 10 24 22C16 31 8 36 0 41C-8 36 -16 31 -24 22C-34 10 -37 -6 -36 -29Z"
    face = path("M-26 30C-30 14 -24 0 -19 -6C-23 -10 -22 -17 -17 -18C-13 -19 -10 -17 -8 -14C-2 -19 8 -20 14 -14C20 -18 27 -14 24 -7C24 -5 22 -3 21 -1C24 5 24 9 22 12C24 18 20 25 12 25C8 25 4 23 2 20C-2 28 -8 34 -14 37Z", WHITE)
    mark = path("M-15 -13C-13 -14 -11 -13 -10 -10L-14 -7Z", b) + path("M1 -3C5 -5 9 -3 11 1L5 1ZM15 -3L20 -1L17 2Z", b) + path("M11 8L21 7C22 11 19 13 16 13C13 13 11 11 11 8Z", b) + path("M15 13L15 17C12 20 8 20 5 18M15 17C17 19 19 19 21 17", "none", stroke=b, sw=1.6) + path("M-26 30C-30 14 -24 0 -19 -6C-20 8 -14 16 -8 20C-6 26 -10 32 -14 37Z", lt) + path("M-8 -14C-10 -6 -8 2 -3 8", "none", stroke=lt, sw=2.4)
    return path(d, b) + face + mark


@ny("Penn State")
def penn_state(k):
    frame(k)
    k.add(at(lion_shield(), CX, 82, 1))
    num(k, k.number(3) + "PLN")
    k.over(g(lion_shield(), 83, 126.4, .19), lab(159, 130, "PennState Alumni Association", 10, "#1f3f7a", 134, SLAB, "400"))


def _siena():
    gr, y = "#0f6a4a", "#f4b82c"
    d = "M-36 -37H20C27 -37 30 -33 29 -27L27 -17H12L13 -22H0L-2 -9H16C24 -9 27 -5 26 2L22 26C21 32 17 36 10 36H-12C-19 36 -22 32 -21 26L-19 14H-5L-6 21H7L9 6H-10C-17 6 -20 2 -19 -5L-16 -24C-22 -26 -30 -30 -36 -37Z"
    return path(d, gr, stroke=gr, sw=5, join="round") + path("M-10 -33H18C23 -33 25 -30 24.4 -26L23 -20.6H16L17 -26H-3L-6 -5.4H14C20 -5.4 22.6 -2 22 3L18.4 25C17.6 30 14 32 9 32H-10C-15 32 -18 30 -17.4 25L-16 17.6H-9L-10.4 25H10.4L12.6 2.4H-8C-14 2.4 -16.4 -1 -15.6 -6L-13 -26Z", y, stroke=WHITE, sw=1)


plate("Siena University", None, _siena, "SIENA SAINTS", 104, 18, "#0f6a4a", CONDENSED, "700", where=(59, 81, .95), y=132.6)


def _skidmore():
    gr, y = "#0f7a55", "#f0d050"
    b = ellipse(0, 0, 9, 11, WHITE) + "".join(path(f"M-8 {i * 4 - 8}l4 -3l4 3l4 -3l4 3", "none", stroke=gr, sw=1) for i in range(5)) + both(path("M10 -10C16 -14 20 -8 15 -5C20 -4 20 3 14 3C19 6 15 12 10 9M12 -2C15 -3 16 0 13 1", "none", stroke=WHITE, sw=1.6)) + path("M-6 -13C-4 -20 4 -20 6 -13ZM-10 14C-4 18 4 18 10 14L8 19H-8Z", WHITE)
    return circle(0, 0, 40, y) + circle(0, 0, 38, gr) + circle(0, 0, 25, gr, stroke=WHITE, sw=1.2) + arc_text("SKIDMORE", 28, 0, 9, WHITE, span=122, family=HEAD) + arc_text("COLLEGE", 28, 180, 9, WHITE, span=104, family=HEAD, inside=True) + circle(-32, 0, 1.6, y) + circle(32, 0, 1.6, y) + b


plate("Skidmore College", None, _skidmore, "CREATIVE THOUGHT MATTERS", 150, 13.4, "#0f7a55", CONDENSED, "700", where=(CX, 84, 1))


@ny("St. Lawrence University")
def st_lawrence(k):
    frame(k)
    b = "#4a2a20"
    d = "M-36 -39H36V-8C36 14 18 30 0 39C-18 30 -36 14 -36 -8Z"
    cross = path("M-1.4 -11H1.4V-1.4H11V1.4H1.4V11H-1.4V1.4H-11V-1.4H-1.4ZM-4 -12H4V-9.6H-4ZM-4 9.6H4V12H-4ZM-12 -4H-9.6V4H-12ZM9.6 -4H12V4H9.6Z", b)
    book = path("M0 -7C-4 -10 -9 -10 -13 -8V8C-9 6 -4 6 0 9C4 6 9 6 13 8V-8C9 -10 4 -10 0 -7Z", WHITE, stroke=b, sw=.8) + path("M0 -7V9M-10 -4H-3M-10 0H-3M-10 4H-3M3 -4H10M3 0H10M3 4H10", "none", stroke=b, sw=.8)
    k.add(at(path(d, b, stroke="#8a7a70", sw=1) + clip(k, rect(-36, -39, 36, 39, "#c0282e") + rect(0, 0, 36, 40, "#c0282e"), d) + g(cross, -17, -20, 1.05) + g(cross, 15, 12, .9) + g(book, 17, -20, .98) + g(book, -14, 11, .8), CX, 83, 1))
    num(k, k.number(3) + "SLK")
    tag(k, "ST. LAWRENCE UNIVERSITY", 149, 17, "#b8202c", CONDENSED, "700", y=132, x=155)


def _stony():
    r = "#c0202e"
    sh_ = path("M-13 -40C-4 -36 4 -36 13 -40V-22C12 -14 6 -11 0 -8C-6 -11 -12 -14 -13 -22Z", r) + star(-6, -27, 3, WHITE) + "".join(path(f"M{x} -12L{x + t} -38", "none", stroke=WHITE, sw=1.1) for x, t in ((0, .4), (1.6, 3), (3.4, 6), (5.6, 8)))
    return sh_ + lab(0, 8, "Stony Brook", 14.6, INK, 82, SERIF, "400") + lab(0, 23, "University", 14.6, r, 69, SERIF, "400")


plate("Stony Brook University", "SBU", _stony, where=(56, 85, 1))


def _block_s():
    b, o = "#1c2f5a", "#e8512a"
    d = "M-20 -37H20L27 -30V-13H13V-20H8V-24H-8L-11 -21V-13L-8 -10H20L27 -3V30L20 37H-20L-27 30V13H-13V20H-8V24H8L11 21V13L8 10H-20L-27 3V-30Z"
    return path(d, b, stroke=b, sw=4, join="round") + path(d, WHITE, stroke=WHITE, sw=1.8) + path(d, o)


plate("Syracuse University", None, _block_s, where=(CX, 81, .96))
U = "#7a1a2e"
plate("Union College", None, circle(0, 0, 40, INK, stroke="#c9ccd2", sw=1) + circle(0, 0, 19, WHITE) + arc_text("UNION", 25.4, 0, 9.6, WHITE, span=70, family=SLAB) + arc_text("COLLEGE", 25, 180, 9.6, WHITE, span=92, family=SLAB, inside=True) + lab(-29, 3.6, "17", 9.6, WHITE, 11, SLAB, "900") + lab(29, 3.6, "95", 9.6, WHITE, 11, SLAB, "900") + word("U", 0, 10, 28, U, 25, INK, 1.4, SLAB, "900"), "UNION COLLEGE", 135, 18, U, SLAB, "900", where=(CX, 83, 1), y=133)


def _ualbany():
    p, y = "#46307e", "#f0b42c"
    a = path("M-7 -39H11L27 22H33V31H8V22H12L10 14H-9L-12 22H-7V31H-32V22H-26L-12 -30H-15V-39H-7Z", y, stroke=p, sw=1.6) + path("M1 -20L6 -1H-5Z", WHITE, stroke=p, sw=1.2) + path("M12 -30L27 22H33V31H8V22H12L10 14H0V-1H6L1 -20L4 -39H11Z", p)
    ban = path("M-40 14C-36 0 -30 -14 -30 -14C-12 -22 12 -22 30 -14C30 -14 36 0 40 14C16 4 -16 4 -40 14Z", WHITE, stroke=p, sw=1.8) + arc_text("UALBANY", 66, 0, 18, p, span=62, family=SLAB, cy=68)
    return a + ban


plate("University at Albany", "SUA", _ualbany, "UNIVERSITY AT ALBANY", 149, 14.4, "#46307e", CONDENSED, "700", where=(CX, 81, .98))
plate("University of Michigan", None, rect(-36, -38, 72, 76, "#12285a") + path("M-27 -28H-11L0 -12L11 -28H27V-17H22V-3H27V8H8V-3H12V-12L0 4L-12 -12V-3H-8V8H-27V-3H-22V-17H-27Z", "#f8d02c") + lab(0, 19, "UNIVERSITY OF", 7, WHITE, 53, HEAD, "400") + lab(0, 28.6, "MICHIGAN", 9.6, WHITE, 53, HEAD, "400"), "GO BLUE!", 107, 18, "#12285a", SANS, "700", where=(CX, 83, 1), y=133)


def _rit(k):
    o = "#f0702a"
    t = re.sub(r"<ellipse[^>]*>", "", varsity.cat_profile(INK, o, WHITE))
    t += "".join(path(d, INK) for d in ("M-30 -30L-14 -12L-22 -14ZM-14 -30L-2 -14L-9 -17ZM-42 -14L-20 0L-34 -4ZM-46 0L-22 12L-36 10ZM-34 18L-12 14L-24 25Z",))
    t += path("M-50 60L-40 40L-36 56L-28 38L-26 54L-16 40L-8 40C-18 42 -24 50 -26 60Z", o)
    t = g(t, 1, 12, .5)
    ltr = "".join(word(c, x, y, 33, INK, w, o, 2.6, SLAB, "900", rotate=a) for c, x, y, w, a in (("R", -23, -11, 27, -10), ("I", 1, -15, 12, 0), ("T", 23, -11, 26, 10)))
    return t + ltr


plate("Rochester Institute of Technology", None, _rit, "Rochester Institute of Technology", 150, 10, INK, "'Helvetica Neue',Arial,sans-serif", "400", where=(CX, 83, .98))
plate("West Point", "LGL", hon.usma(), "WEST POINT", 142, 17, INK, SANS, "900", where=(CX, 84, 1.12), y=132.4)


# ------------------------------------------------------------------ Saratoga, skiing, Olympics, fraternities

@ny("Saratoga Horse Racing")
def saratoga_racing(k):
    bg = rect(0, 0, 300, 150, k.lin([(0, "#8a5a1c"), (.3, "#e0a848"), (.55, "#f6d48a"), (.8, "#d9a04a"), (1, "#b47a2a")])) + path("M0 20C10 10 24 16 30 8C44 14 60 4 76 14C90 10 104 20 120 18L300 40V0H0Z", "#5a3a14", opacity=.55)
    bg += path("M120 82H300M120 88H300", "none", stroke="#a8702a", sw=1.6, opacity=.6) + "".join(line(x, 82, x, 100, "#a8702a", 1.4, opacity=.6) for x in range(140, 300, 26)) + path("M0 122C80 112 200 116 300 110V150H0Z", "#b47a2a", opacity=.7)
    horse = path("M103 57C99 53 94 53 92 57L90 53L88 59C82 64 78 74 72 82C62 80 50 78 40 80C32 80 26 84 22 92C18 100 18 112 14 122C20 118 26 108 28 100C30 108 30 114 26 120L22 134L16 146H23L29 134L36 120C40 124 44 130 46 134L42 146H49L53 132L48 118C56 118 64 118 70 116C72 124 74 132 74 138L70 147H77L81 138L79 120C84 124 92 126 96 130L94 139L99 141L103 130C98 122 90 116 86 112C92 104 94 92 96 82L104 84C108 84 110 80 109 77L104 66Z", "#23160a")
    jock = path("M54 78C50 70 52 58 60 50C62 44 66 40 72 40C73 34 82 34 82 41L86 43L81 45C80 48 77 49 75 49C74 54 76 60 80 64L88 68L86 71L74 68L70 66C70 74 72 82 70 90L74 98L66 98L62 84Z", "#23160a")
    bare(k, bg + g(horse + jock, 6, 14, .88), INK, 151, 148, 32, 23)
    num(k, k.number(3) + "SRK", fill=INK)
    k.over(lab(148, 133, "SARATOGA", 13, INK, 78, SANS, "900"))


plate("Saratoga National Cemetery Honor Guard Association", None, ring("HONOR GUARD ASSOCIATION", "SARATOGA NATIONAL CEMETERY", 40, 28, "#f0e23a", "#e4eef4", INK, INK, size=6.6, sw=1.4, spans=(172, 168), body=path("M-27 5C-10 0 10 2 27 4C26 16 14 27 0 27C-14 27 -26 18 -27 5Z", "#5aa83a") + rect(-22, 1, 42, 9, "#c9ccd2", stroke=INK, sw=.8) + path("M-7 1L-5 -20L-2 -25L1 -20L3 1Z", "#e4e6ea", stroke=INK, sw=.9) + path("M-20 5H18", "none", stroke="#6a6e78", sw=.8) + path("M3 -14L16 -22L18 -19L6 -10Z", "#e8c23a", stroke=INK, sw=.7) + path("M2 0L20 -10", "none", stroke="#6a4a1a", sw=1.6)), "HONOR GUARD", 143, 15.4, INK, SANS, "900", where=(CX, 82, 1), y=132)


@ny("Saratoga/Cortez Horse Racing")
def saratoga_cortez(k):
    frame(k)
    shoe = path("M-28 26C-40 4 -30 -30 0 -31C30 -30 40 4 28 26", "none", stroke=INK, sw=8) + path("M-28 26C-40 4 -30 -30 0 -31C30 -30 40 4 28 26", "none", stroke=WHITE, sw=5.6) + "".join(rect(-1, -1.8, 2, 3.6, INK, rx=.6).replace("<rect", f'<rect transform="translate({x} {y}) rotate({a})"') for x, y, a in ((-31.4, 12, 10), (-33, 0, 0), (-29.6, -13, -30), (-20, -24, -50), (20, -24, 50), (29.6, -13, 30), (33, 0, 0), (31.4, 12, -10)))
    head = path("M-30 32C-26 14 -20 -2 -8 -14L-9 -25L-2 -18L4 -26L6 -14C14 -8 20 2 26 14C30 20 28 27 22 28C17 28 14 24 10 22C4 21 -2 20 -6 16C-8 24 -8 30 -6 38C-14 40 -24 38 -30 32Z", WHITE, stroke=INK, sw=1.8, join="round")
    head += path("M-9 -14C-18 -4 -24 12 -28 30L-20 34C-20 20 -14 4 -4 -8Z", INK) + path("M8 -5C10 -7 13 -6 13 -3L9 -2Z", INK) + circle(23, 20, 1.7, INK) + path("M26 23C22 25 18 24 15 21M2 2C6 6 8 12 8 20M13 6L20 14M-4 10C0 14 4 15 9 14M-2 -12L12 10M12 10L9 21M12 10L25 13", "none", stroke=INK, sw=1.3) + path("M-14 24C-12 14 -8 6 -4 0M-10 30C-10 24 -9 18 -7 14", "none", stroke="#6a6e78", sw=1.4)
    k.add(at(shoe + head, 60, 84, .98), at(arc_text("SARATOGA", 36, -18, 14, RED, span=120, family=OLDSERIF), 60, 82))
    num(k, k.number(3) + "SPG")


@ny("Ski Areas of NYS")
def ski_ny(k):
    frame(k)
    sky = k.lin([(0, "#2f7ec8"), (.5, "#8ec8ee"), (.72, "#f8e08a"), (.8, "#dfeefa"), (1, "#ffffff")])
    pines = "".join(motifs_pine(x, y, s) for x, y, s in ((-34, 18, .5), (-28, 16, .6), (-20, 19, .44), (22, 14, .5), (30, 18, .62), (36, 16, .5)))
    scene = rect(-38, -28, 76, 56, sky) + circle(-14, -2, 9, "#f8d84a") + path("M-38 4C-28 -4 -20 2 -10 -2C4 -8 16 4 38 -4V28H-38Z", "#5a8ec0") + path("M-38 12C-20 4 6 10 38 4V28H-38Z", WHITE) + pines + path("M-38 22C-10 12 20 18 38 14V28H-38Z", "#eaf4fc")
    skier = circle(8, -18, 4.6, NAVY) + path("M4 -14C10 -15 16 -12 17 -6L24 2L22 4L12 -3L10 4L16 10L10 22L4 24L7 11L-2 6C-4 2 -2 -4 2 -8L-6 -2L-14 -3L-14 -5L-6 -6Z", NAVY, stroke=NAVY, sw=1, join="round") + path("M-24 25C-6 24 10 24 28 19M-16 28C0 27 18 27 34 23", "none", stroke=NAVY, sw=1.8, cap="round") + path("M-13 -4L-26 14M23 3L30 16", "none", stroke=NAVY, sw=1.1)
    k.add(at(lab(0, -28.4, "I SKI NY", 19, RED, 76, "'Gill Sans','Trebuchet MS',sans-serif", "700", stroke=NAVY, sw=.4) + g(scene + skier, 0, 7, .98, sy=1.04) + rect(-37.4, -22, 74.8, 58, "none", stroke=NAVY, sw=1.2), 57, 82))
    num(k, k.number(3) + "SKI", 110)
    tag(k, "WWW.ISKINY.COM", 145, 14.6, RED, "'Trebuchet MS',Verdana,sans-serif", "700")


def motifs_pine(x, y, s):
    return g(path("M0 -34L6 -22H3L9 -12H5L12 0H-12L-5 -12H-9L-3 -22H-6Z", "#1f4a5a"), x, y, s)


@ny("Olympic Spirit")
def olympic(k):
    frame(k)
    rings = "".join(circle(x, y, 9.6, "none", stroke=c, sw=2.4) for x, y, c in ((-24, 0, "#1f7ac8"), (0, 0, INK), (24, 0, "#e02a3c"), (-12, 10, "#f4b02c"), (12, 10, "#1f9a4a")))
    rings += "".join(path(f"M{x + 9.6 * math.cos(math.radians(a)):.2f} {9.6 * math.sin(math.radians(a)):.2f}A9.6 9.6 0 0 1 {x + 9.6 * math.cos(math.radians(b)):.2f} {9.6 * math.sin(math.radians(b)):.2f}", "none", stroke=c, sw=2.4) for x, c, a, b in ((-24, "#1f7ac8", -30, 30), (0, INK, -30, 30), (0, INK, 130, 160), (24, "#e02a3c", 130, 160)))
    k.add(at(word("USA", 0, -9, 41, "#c81e3c", 66, None, family=SANS) + g(rings, 0, 9, 1.16), 56, 83))
    num(k, k.number(3) + "USA")
    tag(k, "GO TEAM USA", 144, 15.6, "#c81e3c", SANS, "900", y=132)


K = "#c0202c"
plate("Kappa Alpha Psi", None, greek.kappa_crest(K, "#e8b83a"), "KAPPA ALPHA PSI", 129, 16.4, "#d8303a", OLDSERIF, "700", where=(CX, 83, .96), y=132)
B = "#2a62a8"
plate("Phi Beta Sigma", None, circle(0, 0, 40, B) + circle(0, 0, 28, WHITE) + arc_text("PHI BETA SIGMA FRATERNITY INC.", 31.4, 0, 6, WHITE, span=184, family=SANS) + arc_text("BROTHERHOOD · SCHOLARSHIP · SERVICE", 31, 180, 5, WHITE, span=164, family=SANS, inside=True) + g(greek.sigma_crest(B, "#eef3fb"), 0, 1, .62), "PHI BETA SIGMA", 144, 17, B, OLDSERIF, "700", where=(CX, 83, 1), y=132)


def _so():
    r = "#e0202c"
    fig = "".join(g(circle(0, -13, 2.4, r) + path("M-2.4 -10H2.4L1.8 -4H-1.8Z", r) + path("M-2.6 -10C-7 -12 -7.6 -16 -7 -19M2.6 -10C7 -12 7.6 -16 7 -19", "none", stroke=r, sw=1.8, cap="round"), 0, 0, 1, rotate=a) for a in range(0, 360, 72))
    return g(fig, 0, -22, .86) + "".join(lab(0, y, t, s, INK, w, SANS, wt, style="italic") for t, y, s, w, wt in (("Special", 10, 10.6, 44, "900"), ("Olympics", 21, 10.6, 56, "900"), ("New York", 31, 9, 38, "400")))


plate("Special Olympics New York", None, _so, "Choose to Include", 146, 14.6, "#e0202c", WIDE, where=(CX, 81, .98), y=132)
