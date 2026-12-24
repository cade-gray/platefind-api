"""West Virginia's military and veteran plates, drawn against the WV DMV's
plate posters (Dec 2026) on the sheets in wv.py.

Three layouts: a medal on its ribbon with its citation under it and crossed
flags at the right; a coloured panel with the service's seal, for the reserve
and retired plates; and war veterans' plates with a campaign medal and a
faint scene behind the number. Medals and seals come from insignia.py,
medals.py and clubs.py."""

import math
import random

import clubs
import honors as hon
import insignia as ins
import medals
import ok_art
from kit import CONDENSED, OLDSERIF, SANS, SCRIPT, circle, g, line, path, poly, rect, star
from lettering import lab
from wv import (INK, NAVY, PANEL, RED, WHITE, clip, crossed_flags, dash, dies_, holes, pair, printed, sheet, state, struck, tag, wv)

FACE = "#fafafa"
BLACK = "#1c2733"
DARK = "#22253a"


def hang(stripes, w=27, side=15, foot=8, bottom=27, pendant="", loop=True, c="#c9a93a", dk="#5a4714"):
    """A medal: stripes as (colour, relative width), then the pendant round (0, 44)."""
    return ins.ribbon(stripes, w, 0, side, foot, bottom) + (ins._loop(bottom + 1, c, dk) if loop else "") + pendant


def cite(k, lines, cx=43, y=112, size=5.2, w=None):
    for i, t in enumerate(lines):
        k.add(lab(cx, round(y + i * 7.2, 1), t, size, INK, (w or {}).get(i), CONDENSED, "700"))


def award(design, art, at, chars, x0, x1, body, bx0, bx1, *, y=49, lines=(), cx=46, ly=112, widths=None, fill=INK, name=None, size=17, flags=(223, 40, .92), two=None, lx=86, gap=None):
    @wv(design)
    def paint(k):
        k.face = FACE
        k.add(g(art(), *at))
        struck(k, name or fill)
        cite(k, lines, cx, ly, w=widths)
        dies_(k, chars(k) if callable(chars) else chars, x0, x1, y, fill)
        if two:
            pair(k, two, lx, y, fill)
        k.over(g(crossed_flags(), *flags))
        tag(k, body, bx0, bx1, 139.4, size, INK, OLDSERIF, style="italic")
        holes(k)
        if design == "Bronze Star":
            dash(k, 259, 130, 22, h=7)
    return paint


VALOR = ("For Extraordinary Heroism", "In Action Against An Opposing", "Armed Force")
VW = {0: 68, 1: 78, 2: 33}


def _af_cross():
    rib = [(RED, 3), (WHITE, 1), ("#4fb0dc", 18), (WHITE, 1), (RED, 3)]
    y, d = "#ecd934", "#7a6a14"
    body = path("M-3.4 32H3.4V41H13V48.6H3.4V62H-3.4V48.6H-13V41H-3.4Z", y, stroke=d, sw=.8) + circle(0, 45, 9.4, "none", stroke="#4f7a4a", sw=2.6) + circle(0, 45, 9.4, "none", stroke="#a9c8a0", sw=.6) + g(ins._small_eagle(0, .62, y, d), 0, 45)
    return hang(rib, 27, 17, 12, 25, body, c=y, dk=d)


award("Air Force Cross", _af_cross, (31, 9.6, 1.56), lambda k: "AFC" + k.number(1), 84, 216, "AIR FORCE CROSS", 77, 223, lines=VALOR, cx=48, widths=VW, fill=BLACK)


def _dfc():
    y, d = "#d9d040", "#5a5414"
    rib = [(INK, 2), (WHITE, 2), (INK, 5), (WHITE, 1), (RED, 2), (WHITE, 1), (INK, 5), (WHITE, 2), (INK, 2)]
    arms = "".join(g(path("M-3 -4L-6.6 -17L0 -15L6.6 -17L3 -4Z", y, stroke=d, sw=.8), rotate=a) for a in (0, 90, 180, 270)) + "".join(g(path("M-1.4 -5L0 -15L1.4 -5Z", y, stroke=d, sw=.5), rotate=a) for a in (45, 135, 225, 315))
    prop = "".join(g(path("M0 0C3 -4 3 -9 0 -13C-3 -9 -3 -4 0 0Z", "#f0ec9a", stroke=d, sw=.6), rotate=a) for a in (0, 90, 180, 270))
    return "".join(rect(round(-13.5 + sum(w for _, w in rib[:i]) * 27 / 22, 2), 0, round(rib[i][1] * 27 / 22 + .1, 2), 24, rib[i][0]) for i in range(len(rib))) + rect(-15, 23, 30, 3.4, y, stroke=d, sw=.7) + line(0, 26, 0, 33, d, 1.6) + g(arms + prop + circle(0, 0, 2, d), 0, 47)


award("Distinguished Flying Cross", _dfc, (36, 10, 1.3), lambda k: "DFC" + k.number(2), 69, 231, "Distinguished Flying Cross", 71, 228, y=46, lines=("For Heroism or Extraordinary", "Achievement while in", "Aerial Flight"), cx=40, ly=119, widths={0: 67, 1: 50, 2: 31}, fill=BLACK, size=13.6, flags=(231, 37, .84))


def _dsc():
    y, d = "#efe02c", "#7a6a14"
    rib = [("#d8402c", 2.4), (WHITE, 1), (RED, .01), ("#22205a", 14), (WHITE, 1), ("#d8402c", 2.4)]
    x = path("M-3.6 29H3.6L4.4 33L3.2 40H13L15.6 43.6L13 47.4H3.2L4.4 58L0 62.6L-4.4 58L-3.2 47.4H-13L-15.6 43.6L-13 40H-3.2L-4.4 33Z", y, stroke=d, sw=.7)
    return hang(rib, 28, 14, 7, 26, x + g(ins._small_eagle(0, .92, "#f6ee7a", d), 0, 42), c=y, dk=d)


award("Distinguished Service Cross", _dsc, (36, 8.6, 1.42), lambda k: "DSC" + k.number(1), 85, 215, "Distinguished Service Cross", 78, 221, y=51, lines=VALOR, cx=44, ly=110.6, widths=VW, fill="#2c2560", size=13, flags=(220, 37, .96))


def _bronze():
    o, d, l = "#e8833a", "#5a2410", "#f6b06a"
    rib = [("#e04a22", 7), (WHITE, .8), ("#24406f", 2.6), (WHITE, .8), ("#e04a22", 7)]
    pts = star(0, 44, 15, o, .4, stroke=d, sw=1.1) + star(0, 44, 5, l, .42, stroke=d, sw=.6)
    pts += "".join(line(0, 44, round(14 * math.cos(math.radians(a)), 1), round(44 + 14 * math.sin(math.radians(a)), 1), d, .5) for a in range(-90, 270, 72))
    return hang(rib, 27, 18, 5, 25, "", c=o, dk=d, loop=False) + rect(-3, 25, 6, 4, l, stroke=d, sw=.7) + pts


award("Bronze Star", _bronze, (39, 28.6, 1.24), lambda k: k.number(3), 120, 215, "The Bronze Star", 91, 208, y=53.6, two="BN", lx=87, lines=("Heroic or Meritorious Achievement", "while Engaged in an Action Against", "an Opposing Armed Force"), cx=38, ly=110, widths={0: 64, 1: 64, 2: 48}, fill=DARK, flags=(224, 50, .92))


def _silver():
    y, d, l = "#ddd23a", "#5a5414", "#f6f0a0"
    k_ = INK
    rib = [(k_, 3), (WHITE, 2), (k_, 3), (WHITE, 1), ("#e0452c", 5), (WHITE, 1), (k_, 3), (WHITE, 2), (k_, 3)]
    pts = star(0, 46, 16.4, y, .4, stroke=d, sw=1) + star(0, 46, 3.4, l, .42, stroke=d, sw=.5) + circle(0, 46, 5, "none", stroke=d, sw=.7)
    pts += "".join(line(0, 46, round(15 * math.cos(math.radians(a)), 1), round(46 + 15 * math.sin(math.radians(a)), 1), d, .5) for a in range(-90, 270, 72))
    return hang(rib, 28, 14, 5, 27, pts, c=y, dk=d)


award("Silver Star", _silver, (34, 8.6, 1.36), lambda k: "SS" + k.number(2), 84, 214, "THE SILVER STAR", 81, 224, lines=("For Gallantry In Action", "Against An Opposing", "Armed Force"), cx=40, ly=113, widths={0: 58, 1: 51, 2: 33}, fill=DARK, flags=(221, 37, .92))


def _navy_cross():
    y, d = "#f2cf2c", "#8a6a10"
    rib = [("#22283a", 10), (WHITE, 4), ("#22283a", 10)]
    x = "".join(g(path("M-4 -4L-7.4 -13.6C-3 -15.4 3 -15.4 7.4 -13.6L4 -4Z", y, stroke=d, sw=.8), rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 7, "#f8e06a", stroke=d, sw=.8) + path("M-5 1H5L4 4H-4ZM0 -5V1M0 -4L4 0H0Z", d) + "".join(circle(round(11 * math.cos(math.radians(a)), 1), round(11 * math.sin(math.radians(a)), 1), 1.6, "#5a7a3a") for a in (45, 135, 225, 315))
    return hang(rib, 25, 17, 5, 26, g(x, 0, 46), c=y, dk=d)


award("Navy Cross", _navy_cross, (32, 9.6, 1.42), lambda k: "NC" + k.number(1), 84, 211, "THE NAVY CROSS", 81, 221, lines=VALOR, cx=46, ly=113, widths=VW, fill=DARK, flags=(221, 38, .92))


@wv("Medal of Honor")
def honor(k):
    k.face = FACE
    b = "#46a8dc"
    pad = path("M-33 -8L-15 -3H15L33 -8L30 22L14 27H-14L-30 22Z", b) + path("M-15 -3L-11 7V22L-14 27M15 -3L11 7V22L14 27", "none", stroke=WHITE, sw=1.2) + rect(-15, -9, 30, 9, WHITE)
    pad += lab(0, -1.6, "USMC", 6.4, "#e0452c", 18.6, SANS, "800") + "".join(star(x, y, 1.9, WHITE) for x, y in ((0, 5), (-6, 8), (6, 8), (0, 11), (-6, 14), (6, 14), (0, 17), (-4, 21), (4, 21)))
    c, d, l = "#b8a24a", "#3a3214", "#ded08a"
    st = star(0, 52, 20, c, .46, stroke=d, sw=1.1) + "".join(circle(round(18.6 * math.cos(math.radians(a)), 1), round(52 + 18.6 * math.sin(math.radians(a)), 1), 2.1, c, stroke=d, sw=.7) for a in range(-90, 270, 72)) + circle(0, 52, 8.6, l, stroke=d, sw=.9) + path("M-3 57V50C-4 46 0 45 0 47C2 45 4 48 3 51L4 57ZM-5 49L-2 52M5 48L2 52", d, stroke=d, sw=.8)
    k.add(g(pad + line(0, 27, 0, 34, d, 1.8) + st, 41, 19, .92))
    struck(k, "#22283a")
    cite(k, ("Gallantry and Intrepidity", "At the Risk of Life  Above and Beyond", "The Call of Duty"), 45, 112, w={0: 55, 1: 84, 2: 36})
    dies_(k, "CMH" + k.number(1), 87, 216, 49, "#22305a")
    k.over(g(crossed_flags(), 220, 38, .94))
    tag(k, "MEDAL OF HONOR", 70, 228, 142.6, 17.4, INK, OLDSERIF, style="italic")
    holes(k)


# ------------------------------------------------------------------ reserve and retired

def service(design, kind, two, body, panel, rule, name, edge, fill, map_, *, box=None, ink=WHITE, bx=(104, 210), tan=None, gap=0):
    @wv(design)
    def paint(k):
        k.face = FACE
        k.add(clip(k, PANEL, rect(0, 0, 79 - gap, 150, panel) + rect(79 if not gap else 77, 0, 8.4, 150, rule)))
        k.add(ins.seal(kind, 42.4, 72.6, 32) if kind != "coast" else g(_coast_seal(), 40, 78, 1))
        k.add(state(268, 23.6, 40, map_, stroke="#2a2a30", sw=2.2))
        struck(k, name, 84, 218, 29.8, edge)
        dies_(k, k.number(4), 137, 267, 46, fill, s=6.2)
        pair(k, two, 104, 46, fill, s=4.6)
        if box:
            k.over(rect(89, 125.4, 132, 16, box))
        tag(k, body, *bx, 137.6, 11.4, ink, SANS)
        holes(k)
        dash(k, 267, 124.6, 13, fill if fill != INK else INK, 4)
    return paint


def _coast_seal():
    c, r = "#d8302c", "#ffffff"
    a = path("M-3 -34H3V-20H-3ZM-8 -28H8V-24H-8Z", r) + path("M0 20V36M-16 24C-14 34 -8 38 0 38C8 38 14 34 16 24L20 30L16 32C12 42 6 44 0 44C-6 44 -12 42 -16 32L-20 30Z", r)
    out = g(a, 0, 0, .92, rotate=40) + g(a, 0, 0, .92, rotate=-40) + circle(0, 0, 25.6, r) + circle(0, 0, 25, "none", stroke=c, sw=.8) + circle(0, 0, 15, "none", stroke=c, sw=.8)
    return out + ins.arc_text("UNITED STATES COAST GUARD", 17.6, 0, 5.4, c, span=266, family=SANS) + ins.arc_text("1790", 17.6, 180, 5.4, c, family=SANS, inside=True) + ins.shield_us(0, -9, 8.6, 19)


SILVER, TAN, CG, MC = "#c9cbce", "#dfa544", "#dc2a26", "#e0201f"
RBLUE, INKB = "#2f3f9a", "#111114"
service("Air Force Reserves", "air", "FR", "Air Force Reserves", SILVER, RBLUE, "#3f4fae", "#1a1d3a", NAVY, "#c5c7ca", box="#1f2a5a", bx=(106, 203))
service("Air Force Retired", "air", "RF", "Air Force Retired", SILVER, RBLUE, "#3f4fae", "#1a1d3a", NAVY, "#c5c7ca", ink=INK, bx=(102, 208))
service("Army Reserves", "army", "AR", "Army Reserves", TAN, INKB, "#dfa544", "#2a2218", INK, "#dfa544", box=INKB, ink="#ece23a", bx=(120, 198))
service("Army Retired", "army", "RA", "Army Retired", TAN, INKB, "#dfa544", "#2a2218", INK, "#dfa544", ink=INK, bx=(113, 196))
service("Coast Guard Reserves", "coast", "CR", "Coast Guard Reserves", CG, "#2f6ac0", "#e0322c", "#1f3a8a", NAVY, "#dc2a26", box="#1f2a5a", bx=(98, 212), gap=9)
service("Coast Guard Retired", "coast", "RC", "Coast Guard Retired", CG, "#2f6ac0", "#e0322c", "#1f3a8a", NAVY, "#dc2a26", ink="#2f6ac0", bx=(91, 218), gap=9)
service("Marine Corps Reserves", "marine", "MR", "Marine Corps Reserves", MC, INKB, "#e0322c", "#2a1210", INK, "#e0201f", box=INKB, bx=(96, 214))
service("Marine Corps Retired", "marine", "RM", "Marine Corps Retired", MC, INKB, "#e0322c", "#2a1210", INK, "#e0201f", ink=INK, bx=(91, 222))
service("Navy Reserve", "navy", "NR", "Navy Reserves", TAN, "#22307a", "#dfa544", "#22307a", NAVY, "#dfa544", box="#1f2a6a", ink="#ece23a", bx=(120, 196))
service("Navy Retired", "navy", "RN", "Navy Retired", TAN, "#22307a", "#dfa544", "#22307a", NAVY, "#dfa544", ink="#22307a", bx=(114, 194))


# ------------------------------------------------------------------ badges

def badge(design, art, at, two, body, x0, x1):
    @wv(design)
    def paint(k):
        k.face = FACE
        k.add(g(art(), *at))
        struck(k, "#24385f")
        dies_(k, k.number(3), 119, 217, 51, DARK)
        pair(k, two, 87, 51, DARK)
        k.over(g(crossed_flags(), 236, 52, .8))
        tag(k, body, x0, x1, 139, 14, DARK)
        holes(k)


badge("Combat Infantry Badge", lambda: ok_art.cib(), (37, 73, .98), "CI", "COMBAT INFANTRY BADGE", 70, 230)
badge("Combat Medic", lambda: medals.combat_medical(), (36, 77, .96), "CM", "COMBAT MEDIC", 87, 210)


@wv("82nd Airborne Division Association")
def airborne(k):
    k.face = FACE
    ghost = g(clubs.mono(medals.jump_wings(), "#b9cfc6", "#eef4f1", cut=.6), 186, 82, 2.05)
    k.add(ghost)
    wr = clubs.laurel_arc(31, "#e8efe8", "#5a7a5a", 188, 352, 15, 4.4, 9) + clubs.laurel_arc(31, "#e8efe8", "#5a7a5a", 8, 172, 15, 4.4, 9)
    patch = rect(-13.6, -10, 27.2, 28, "#d8342c", rx=2) + circle(0, 4, 11, "#24305f") + lab(0, 9.4, "AA", 15, WHITE, 15, SANS, "900") + path("M-15 -12C-8 -21 8 -21 15 -12L12.6 -6C6 -12 -6 -12 -12.6 -6Z", INK) + ins.arc_text("AIRBORNE", 17.6, 0, 5, WHITE, span=66, family=SANS, cy=4)
    k.add(g(wr + patch + ins.arc_text("82nd AIRBORNE DIVISION ASSOC.", 24.8, 0, 4.2, "#d8342c", span=196, family=SANS) + ins.arc_text("AMERICA'S GUARD OF HONOR", 23.2, 180, 4, "#d8342c", span=150, family=SANS, inside=True), 45.6, 83, .98))
    struck(k, BLACK)
    dies_(k, "ABN" + k.number(3), 85, 281, 50, BLACK)
    k.over(lab(82, 137, "82", 12, DARK, None, OLDSERIF) + lab(92.6, 132.6, "nd", 8, DARK, None, OLDSERIF))
    tag(k, "Airborne Div. Association", 102, 227, 137, 12, DARK, OLDSERIF)
    holes(k)


@wv("Air Medal")
def air_medal(k):
    b, d, l = "#d3bc94", "#a98c5c", "#e6d8bc"
    eagle = path("M104 70C120 52 140 40 158 34C190 20 230 14 294 8V26C286 30 288 36 294 38V60C284 60 278 66 290 74C276 78 262 82 252 92C244 104 230 116 210 124C204 120 200 114 196 108C190 114 184 118 176 118C176 110 170 104 160 104C146 106 134 112 126 122C122 112 118 104 122 94C112 92 104 84 104 70Z", b)
    eagle += path("M150 40C180 34 230 26 292 16M156 52C190 46 240 40 292 32M160 66C200 58 240 54 290 48M168 80C200 72 236 68 280 66M176 94C200 86 226 82 256 82M120 62C112 72 116 84 126 90M134 56C146 58 150 66 146 74M196 108C200 100 208 96 218 92", "none", stroke=d, sw=2.2, opacity=.75) + path("M152 45C186 38 236 32 290 23M160 60C200 52 240 46 290 40M170 88C200 80 232 74 262 74", "none", stroke=l, sw=2.6)
    k.face = FACE
    k.add(clip(k, PANEL, eagle))
    rib = [("#2f3a86", 3), ("#e8963a", 4), ("#2f3a86", 8), ("#e8963a", 4), ("#2f3a86", 3)]
    c, dk, lt = "#8f7a3a", "#3a3014", "#c9b46a"
    sun = "".join(g(poly([(-3.2, -11), (0, -17), (3.2, -11)], c, stroke=dk, sw=.6), 0, 47, rotate=a) for a in range(0, 360, 22)) + circle(0, 47, 12, c, stroke=dk, sw=.8) + path("M-9 48C-6 42 0 38 8 38C5 41 8 42 6 45C8 46 5 49 3 49C2 53 -3 55 -6 54C-4 51 -7 50 -9 48Z", lt, stroke=dk, sw=.7) + path("M0 28L3 31L0 34L-3 31Z", c, stroke=dk, sw=.7)
    k.add(g(hang(rib, 28, 16, 8, 25, sun, c=c, dk=dk), 42, 22.6, 1.68))
    printed(k, INK, 81, 219, 28.6, size=26)
    dies_(k, k.number(4), 136, 270, 46, INK, s=7.2)
    pair(k, "AM", 83, 46, INK, flat=True, w=29)
    tag(k, "Air Medal", 103, 195, 139.4, 17.6, INK, OLDSERIF)
    holes(k)


# ------------------------------------------------------------------ guard, veterans' groups

@wv("Air National Guard")
def air_guard(k):
    globe = circle(178, 122, 66, "#8fbfe0", .55, stroke="#3a6aa4", sw=1.2) + path("M178 56V188M130 78C150 92 206 92 226 78M114 104C140 118 216 118 242 104M150 62C130 90 130 130 146 160M206 62C226 90 226 130 210 160", "none", stroke="#4a7ab0", sw=1, opacity=.8) + path("M150 82C160 74 176 74 184 82C190 90 186 100 178 104C172 116 160 112 158 102C150 98 146 88 150 82Z", "#5a8ab4", .5)
    prop = path("M70 74C110 66 180 70 268 66L280 62C284 60 286 74 280 76C240 84 180 88 100 90C84 90 72 86 66 84Z", "#3f5f86", .55) + path("M276 36C282 46 283 58 280 66C282 80 283 98 277 112C272 98 272 82 274 70C272 58 272 46 276 36Z", "#33507a", .7) + path("M150 58C160 50 190 50 200 58L196 66H154Z", "#4a6a90", .55)
    sheet(k, globe + prop, k.lin([(0, "#2f6fb8"), (.5, "#7fb0dc"), (1, "#cfe2f0")]))
    k.add(clip(k, PANEL, path("M8 146C20 134 50 130 82 140L84 150H6Z", INK) + g(hon.minuteman(INK, "#e8ecf0", "#dfe6ec", "#c8d2dc", "#3a4048", INK), 43, 76, 1.52)))
    k.add(path("M236 23L256 20L262 13L267 14L265 20L278 20C284 20 288 22 280 25L266 26L272 34L268 35L256 27L244 27L238 29Z", INK))
    printed(k, "#f3d63a", 83, 218, 29, "#2a3a5a", 27, 1.4)
    dies_(k, k.number(4), 119, 256, 45, INK, s=7.4)
    pair(k, "AG", 83, 45, INK, flat=True, w=30)
    tag(k, "Air National Guard", 88, 214, 134, 14.6, "#f3d63a", OLDSERIF, stroke="#2a3a5a", sw=1.2)
    holes(k)


@wv("American Legion")
def legion(k):
    k.face = FACE
    us = "".join(rect(5.6, round(4 + i * 1.92, 2), 47, 1.95, "#e0503a" if i % 2 == 0 else WHITE) for i in range(13)) + rect(5.6, 4, 20.6, 13.4, "#2f3f7a") + "".join(circle(round(8 + c * 3.1 + (r % 2) * 1.5, 1), round(5.8 + r * 2.4, 1), .7, WHITE) for r in range(5) for c in range(6))
    st = rect(247.6, 4, 46, 25, WHITE, stroke="#2f3f7a", sw=1.8) + rect(250, 6.4, 41.2, 20.2, "none", stroke="#c9a03c", sw=.6) + circle(270.6, 15.6, 7.4, "#c9a03c") + circle(270.6, 15.6, 4.8, "#3f7a4a") + path("M261 21C266 25 275 25 280 21", "none", stroke="#c8302c", sw=1.6)
    k.add(us, st, g(clubs.american_legion("legion", "#c9a84a", "#2f4a8a", "#5a4a2a", "#3a3014"), 43.6, 80, 1.16))
    k.over(lab(32, 122.6, "Chartered", 8, INK, 45, "'Courier New',monospace", "700") + lab(32, 137, "1919", 13, INK, 25, SANS, "700") + rect(72, 123, 156, 20, "#f2c92c") + rect(72, 142, 156, 1.6, "#8a7014"))
    struck(k, BLACK, 74, 226, 30.4)
    dies_(k, k.number(4), 121, 279, 49, BLACK)
    pair(k, "AL", 83, 49, BLACK, w=29)
    tag(k, "The American Legion", 78, 224, 138, 16, INK, "'Brush Script MT','Segoe Script',cursive", "400", "italic")
    holes(k)


@wv("Army National Guard")
def army_guard(k):
    ridge = path("M0 112C14 108 24 120 42 118C64 122 80 120 100 108C116 100 130 118 150 108C176 96 196 118 216 106C240 92 262 112 300 104V150H0Z", "#1d1b1c")
    sheet(k, ridge, k.lin([(0, "#cfdcec"), (.35, "#e6e6e6"), (.62, "#f0d2a4"), (.8, "#e8a860")]))
    t, d, dk = "#b98a4a", "#5a3d1c", "#33291d"
    man = path("M37 62C40 57 46 55 52 55.4C58 55 64 57 67 62C71 70 73 80 76 90L71 94L65 82C66 92 65 98 64 104C65 112 65 120 65 129H57C57 120 56 111 53 104C52 112 51 121 51 129H42C41 118 41 108 43 98C42 92 41 88 41 82L38 88L45 97L41 101L31 89C32 78 33 69 37 62Z", t, stroke=d, sw=.9, join="round")
    man += path("M47 44C46 50 48 56 52 57C56 56 58 50 57 44Z", "#d9a878", stroke=d, sw=.6) + path("M47.4 53C49 58 55 58 56.8 53L56 58H48Z", dk) + rect(46.4, 44.6, 11.4, 4, "#17130f", rx=1.8) + path("M43.6 46C42 36 47 31.6 52 31.6C57.4 31.6 62 36 60.6 46C55 43.4 49 43.4 43.6 46Z", t, stroke=d, sw=.9) + path("M44.6 42C49 39.6 55.4 39.6 60 42", "none", stroke=d, sw=.8)
    man += path("M42 60C48 63 57 63 63 60L65 84C58 87 48 87 42 84Z", dk) + path("M44 70H51V79H44ZM54 70H61V79H54Z", "#6a5434", stroke="#17130f", sw=.6) + path("M42 85H65V88.6H42Z", dk) + path("M66 96H71V106H65Z", dk)
    man += path("M32 88L62 76L70 74L78 71.6L79 73.6L71 77L62 82L56 86L52 83.4L38 91L34 92Z", "#17130f") + path("M41 101L45 97M71 94L66 80", "none", stroke=d, sw=.7) + path("M37 91L44 87L47 90L41 95ZM62 80L69 76L71 80L65 85Z", "#4a3a28") + path("M43 113C46 114.6 49 114.6 51 113M57 113C60 114.6 63 114.6 65 113", "none", stroke=d, sw=1.4) + path("M40 128H51.6V134H38C38 131 39 129 40 128ZM56.6 128H66C68 129 69 131 69.6 134H56.6Z", "#4a3520")
    k.add(clip(k, PANEL, path("M12 128H96L104 134L100 138H10Z", "#3a2f24") + man))
    k.add(g(circle(0, 0, 24.6, WHITE, stroke="#2f3f8a", sw=1.4) + circle(0, 0, 22.8, "#dfe6f2", stroke="#2f3f8a", sw=.5) + circle(0, 0, 14.6, WHITE, stroke="#2f3f8a", sw=1) + g(hon.minuteman("#8a6a3a", "#c99a6a", "#a9824a", "#8a6a3a", "#6a4a24", "#3a2a14"), 0, 0, .33) + ins.arc_text("ARMY NATIONAL GUARD", 16.6, 0, 5.6, "#2f3f8a", span=230, family=SANS) + "".join(star(*clubs.pol(18.6, a), 2.2, "#2f3f8a") for a in (-150, 180, 150)), 33.6, 35.6, .96))
    printed(k, INK, 77, 223, 29)
    dies_(k, k.number(4), 137, 265, 47, "#22242a", s=6)
    pair(k, "NG", 104, 47, "#22242a")
    tag(k, "MOUNTAINEER PRIDE WORLDWIDE", 72, 227, 136, 11.4, "#e8a83a", OLDSERIF)
    holes(k)


@wv("Disabled American Veterans")
def dav(k):
    k.face = FACE
    k.add(g(clubs.dav("#2a3f86", "#c9a84a", "#8fb8dc", "#22305a"), 43.6, 79, 1.17))
    fat = dict(family=OLDSERIF, weight="900")
    k.over(lab(27, 28.6, "DAV", 20, "#e0452c", 41, stroke=INK, sw=2, **fat) + lab(27, 28.6, "DAV", 20, "#e0452c", 41, **fat))
    struck(k, BLACK, 75, 226, 29.6)
    dies_(k, k.number(4), 121, 280, 40, BLACK)
    pair(k, "MS", 85, 40, BLACK, w=27)
    for cap, rest, x, w, xr, wr, y in (("D", "isabled", 127, 11, 163, 58, 126.6), ("A", "merican", 80, 11, 118, 63, 143.4), ("V", "eterans", 164, 11, 199, 59, 143.4)):
        k.over(lab(x, y, cap, 21, "#e0452c", w + 2, stroke=INK, sw=2, **fat) + lab(x, y, cap, 21, "#e0452c", w + 2, **fat) + lab(xr, y, rest, 18, "#e0452c", wr, OLDSERIF, "700"))
    holes(k)


def _big_v(c="#e0452c"):
    return path("M8 37H28L43 106L59 37H75L54 134H32Z", c)


@wv("Disabled Veterans")
def disabled(k):
    k.face = FACE
    k.add(_big_v("#e0241f"), g(crossed_flags(), 5, 38, .98))
    k.over(rect(66, 115, 163, 31, "#1f3350"))
    struck(k, "#2a2c6a")
    dies_(k, k.number(4), 120, 279, 47, "#c4302a")
    pair(k, "DV", 84, 47, "#c4302a", w=28)
    tag(k, "Disabled Veteran", 76, 220, 139, 24, "#e0302a", OLDSERIF, "400")
    holes(k)


@wv("Veteran")
def veteran(k):
    k.face = FACE
    k.add(_big_v(), g(crossed_flags(), 7, 39, .98))
    struck(k, DARK)
    dies_(k, k.number(4), 122, 280, 48, DARK)
    pair(k, "V3", 85, 48, DARK)
    tag(k, "VETERAN", 73, 229, 142.6, 32, "#e8472a", SANS, "700")
    holes(k)


@wv("Former Prisoner of War")
def pow_(k):
    k.face = FACE
    wire = path("M10 18C20 10 34 9 52 10M246 10C264 9 280 9 288 14C293 20 293 60 291 96M10 18C8 50 9 90 10 124C12 134 24 135 56 134", "none", stroke=INK, sw=1.4)

    def barb(x, y, r):
        return g(path("M-5 -5L5 5M5 -5L-5 5M-2.4 -6V6M2.4 -6V6", "none", stroke=INK, sw=1.2), x, y, rotate=r)
    wire += "".join(barb(*p) for p in ((22, 11, 0), (44, 9.6, 0), (252, 9.8, 0), (280, 10.6, 10), (292, 32, 90), (292.4, 54, 90), (291.6, 74, 90), (291, 94, 90), (9, 30, 90), (8.6, 52, 90), (9, 74, 90), (9.4, 96, 90), (10, 114, 90), (22, 134.4, 0), (44, 134.6, 0)))
    c, d = "#c99a2c", "#5a3f0c"
    o = "#e0562c"
    rib = [(INK, 2), (WHITE, 1.4), (o, 1.4), (WHITE, 2), (INK, 12), (WHITE, 2), (o, 1.4), (WHITE, 1.4), (INK, 2)]
    disc = circle(0, 50, 14.4, c, stroke=d, sw=1) + circle(0, 50, 12, "none", stroke=d, sw=.5) + g(ins._small_eagle(0, .92, "#e8c25a", d), 0, 49) + path("M-3 60H3", "none", stroke=d, sw=1)
    k.add(wire, g(hang(rib, 31, 16, 16, 24, disc, c=c, dk=d), 42, 42, 1.28), rect(24, 29, 40, 6, WHITE, stroke=None), "".join(rect(x, 29, w, 6.6, cc) for x, w, cc in ((24, 2.6, INK), (28, 2, o), (32, 20, INK), (56, 2, o), (60.6, 2.6, INK))))
    struck(k, INK, 77, 224, 30.6)
    dies_(k, k.number(3), 81, 198, 51.6, "#22262c")
    k.over(g(crossed_flags(True), 198, 43, 1.24))
    tag(k, "Former Prisoner of War", 70, 227, 140, 22, "#e0452c", CONDENSED, "700")
    holes(k)


@wv("Gold Star Family")
def gold_star(k):
    k.face = FACE
    b, d = "#b0702c", "#4a2a0c"
    ring = "".join(g(path("M0 -36C5 -34 7 -29 5 -24C0 -24 -4 -26 -5 -31Z", b, stroke=d, sw=.8), rotate=a) for a in range(0, 360, 15)) + "".join(g(path("M0 -30C4 -29 5 -25 4 -21C0 -21 -3 -23 -3.6 -27Z", "#c98a3a", stroke=d, sw=.7), rotate=a + 7) for a in range(0, 360, 15))
    s = circle(0, 0, 23, "#7a2f8a", stroke=d, sw=1) + "".join(poly([(0, 0), (round(16 * math.cos(math.radians(a)), 1), round(16 * math.sin(math.radians(a)), 1)), (round(6.4 * math.cos(math.radians(a + sgn * 36)), 1), round(6.4 * math.sin(math.radians(a + sgn * 36)), 1))], cc, stroke=d, sw=.5) for a in range(-90, 270, 72) for sgn, cc in ((-1, "#e0a04a"), (1, "#a8661c")))
    k.add(g(ring + s, 45.6, 75.6, 1))
    printed(k, INK, 78, 223, 29)
    dies_(k, k.number(4), 137, 265, 48, INK, s=6)
    pair(k, "GS", 105, 48, INK, w=27)
    tag(k, "GOLD STAR FAMILY", 72, 230, 141, 17.6, INK, OLDSERIF, "400")
    holes(k)
    dash(k, 266, 133)


@wv("Marine Corps League")
def mcl(k):
    k.face = FACE
    k.add(g(ins.egA(0, 0, .5, "#e0b83a", "#2a2010", "#f0d88a", "#c99a2c"), 38, 52, 1), ins.arc_text("SEMPER", 27, 0, 8.4, INK, span=88, family=SANS, cx=36, cy=46), ins.arc_text("FIDELIS", 27, 180, 8.4, INK, span=88, family=SANS, cx=36, cy=56, inside=True))
    k.add(g(clubs.mono(ok_art.iwo(), "#e0502c", "#f8d8cc", cut=.6), 6, 90, .78))
    struck(k, DARK, 74, 226, 30.4)
    dies_(k, k.number(4), 128, 268, 50, DARK)
    pair(k, "MC", 85, 50, DARK)
    k.over(rect(66, 124, 168, 19, "#e8502c"))
    tag(k, "MARINE CORPS LEAGUE", 68, 232, 140.6, 19, WHITE, CONDENSED, "700")
    holes(k)


@wv("Pearl Harbor Survivor")
def pearl(k):
    k.face = FACE
    k.add(g(clubs.pearl_harbor(INK, FACE, ("PEARL HARBOR SURVIVORS", "1941")), 45, 63, 1.12))
    struck(k, BLACK, 69, 231, 30.6)
    pair(k, "PH", 84, 41, BLACK, w=27)
    dies_(k, "S", 122, 153, 41, BLACK, ratio=1)
    dies_(k, k.number(3), 174, 274, 41, BLACK)
    k.over(rect(58, 106, 189, 18, INK))
    tag(k, "PEARL HARBOR SURVIVOR", 61, 243, 121, 17, WHITE, CONDENSED, "700")
    tag(k, "December  7,  1941", 76, 226, 141, 19, "#d8382c", SCRIPT, "700", "italic")
    holes(k)


@wv("Purple Heart")
def purple(k):
    k.face = FACE
    p, y, d = "#5b2a8f", "#f0d92c", "#6a5a10"
    rib = [(WHITE, 1.2), (p, 20), (WHITE, 1.2)]
    heart = ins.heart(48, 1.16, y, d, .8) + ins.heart(48.4, .88, p) + g(ins._bust(0, 1, "#f4f0fa", "#5b2a8f"), 0, 48.6, .92)
    k.add(g(hang(rib, 31, 14, 9, 25, rect(-6, 27, 12, 7, "#b8902c", stroke=d, sw=.8) + heart, c=y, dk=d), 35.6, 40, 1.24))
    struck(k, "#33246f", 70, 229, 30.6)
    dies_(k, k.number(4), 121, 280, 49, NAVY)
    pair(k, "PH", 64, 49, NAVY, w=27)
    tag(k, "COMBAT WOUNDED", 76, 222, 139, 15.4, "#4f3a94", OLDSERIF)
    holes(k)


# ------------------------------------------------------------------ war veterans

GREEN = "#6f9a8c"


def war(design, stripes, pendant, at, chars, x0, x1, body, bx0, bx1, scene=None, y=51, name=BLACK, c="#d9b82c", dk="#4a3a0c", two=None, lx=None, w=27, extra=None):
    @wv(design)
    def paint(k):
        k.face = FACE
        if scene:
            k.add(clip(k, PANEL, scene()))
        k.add(path("M-14.6 -.8H14.6V16.6L7 28H-7L-14.6 16.6Z", INK) and g(path("M-14.8 -1H14.8V16L7.2 28.4H-7.2L-14.8 16Z", INK) + hang(stripes, 27.4, 15.4, 12, 27.2, pendant(), c=c, dk=dk), *at))
        if extra:
            k.add(extra())
        struck(k, name)
        dies_(k, chars(k), x0, x1, y, BLACK if design != "War on Terrorism - Iraq" else INK, s=7)
        if two:
            pair(k, two, lx, y, BLACK, w=w)
        tag(k, body, bx0, bx1, 137.6, 16, DARK, OLDSERIF, "400")
        holes(k)
    return paint


def disc(body="", c="#d9c22c", d="#4a3a0c", r=14, words=None):
    out = circle(0, 43.6, r, c, stroke=d, sw=1.1) + circle(0, 43.6, r - 1.8, "none", stroke=d, sw=.5)
    if words:
        out += ins.arc_text(words, r - 5.2, 0, 3.6, d, span=280, family=SANS, cy=43.6)
    return out + g(body, 0, 43.6)


def _korea():
    d = "#4a3a0c"
    return disc(path("M-6 -4H6L5 -6H-5ZM-5 -3H5V6H2V1C2 -1 -2 -1 -2 1V6H-5ZM-7 6H7V7.4H-7Z", d), words="KOREAN SERVICE")


def _memorial():
    """The faint scene: a helmeted soldier in a long poncho, trees behind."""
    c, d = GREEN, "#3f7a6a"
    trees = "".join(circle(x, y, r, c, .26) for x, y, r in ((270, 34, 9), (284, 44, 10), (276, 58, 8), (290, 66, 7), (214, 78, 7), (204, 94, 8), (286, 92, 9)))
    man = path("M226 52C225 41 233 34 243 34C253 34 260 41 259 51L263 54C252 57 234 57 222 54Z", d, .62) + path("M232 56H253V63C250 70 236 70 232 63Z", c, .5) + path("M230 64C236 72 249 72 255 64C268 70 275 84 279 104C282 114 283 122 283 132H203C204 118 208 104 213 92C216 80 221 70 230 64Z", c, .6)
    man += path("M243 72V132M226 78C222 94 219 112 218 130M260 78C265 94 268 112 269 130M234 74C234 92 232 112 231 130M252 74C253 92 255 112 256 130", "none", stroke=d, sw=1.5, opacity=.55) + path("M206 122L268 78L271 82L210 126Z", d, .7)
    return trees + man + path("M184 130C214 122 250 128 292 124V138H190Z", c, .3)


war("Korean War Veteran", [("#6fc0e4", 9), (WHITE, 1.6), ("#6fc0e4", 9)], _korea, (40, 40, 1.22), lambda k: "KW" + k.number(4), 85, 282, "Korean War Veteran", 82, 217, _memorial, 52)


def _saudi():
    return disc(path("M-10 3H10M-8 6C-4 4 4 8 9 5M-7 0C-5 -3 1 -3 3 0ZM-2 -3L6 -4M-9 -6L-4 -8M3 -8L8 -6", "none", stroke="#2a2a14", sw=1.3) + path("M-8 0H4L6 3H-10Z", "#2a2a14"), "#9a944a", "#2a2a14")


def _jets():
    tank = path("M212 100L222 88H248L252 80H276C284 82 288 90 290 98L294 104V116H214ZM196 86H238V90H196Z", GREEN, .42) + "".join(circle(x, 112, 6, "#4f7a6c", .4) for x in range(222, 292, 13))
    return tank + path("M206 38L240 24L262 14L256 26L292 18L294 24L262 34L240 40L222 42Z", GREEN, .36) + path("M222 60L250 50L262 44L260 52L290 48V54L262 60L240 64Z", GREEN, .28)


war("Persian Gulf Veteran", [(INK, 1), ("#c9b86a", 3.4), ("#3f7a3a", 1.4), (WHITE, .6), (RED, 1.4), (WHITE, .6), ("#c9b86a", 2), (INK, 1.6), ("#c9b86a", 2), (WHITE, .6), (RED, 1.4), (WHITE, .6), ("#3f7a3a", 1.4), ("#c9b86a", 3.4), (INK, 1)], _saudi, (41.6, 42.6, 1.24),
    lambda k: "PG" + k.number(4), 85, 282, "Persian Gulf Veteran", 80, 218, _jets, 51, INK, "#9a944a", "#2a2a14")


def _dragon():
    d = "#4a3a0c"
    return disc(path("M-7 -4C-3 -8 2 -7 4 -4C7 -2 6 2 2 2C-3 2 -5 4 -2 6M-8 0H-3M3 -8L6 -10M5 -1L9 -3M-1 -4L1 -1", "none", stroke=d, sw=1.4) + lab(0, 10.4, "VIETNAM", 3.4, d, 14, SANS))


def _patrol():
    r = random.Random(12)
    trees = "".join(circle(round(r.uniform(232, 290), 1), round(r.uniform(8, 48), 1), round(r.uniform(1, 3.4), 1), GREEN, round(r.uniform(.25, .6), 2)) for _ in range(90)) + path("M246 14L250 140M268 6L264 140M284 20L280 136M250 40L238 28M264 34L276 22", "none", stroke=GREEN, sw=1.6, opacity=.55)
    man = path("M-6 -30C-6 -36 6 -36 6 -30L9 -27H-9ZM-5 -26H5L4 -20H-4ZM-9 -18C-4 -22 4 -22 9 -18L10 6L8 34H2L0 12L-2 34H-8L-10 6ZM-16 -4L16 -10L16.4 -7.6L-15.6 -1.6Z", "#4f8072")
    return trees + g(man, 194, 86, 1.0, opacity=.6) + g(man, 226, 82, 1.1, opacity=.6) + g(man, 252, 92, .92, opacity=.55) + path("M178 122C206 112 250 118 286 128V140H180Z", GREEN, .35)


war("Vietnam War Veteran", [("#3f8a3a", 2), ("#f2cf2c", 5), ("#d8302c", 1), ("#f2cf2c", 1.6), ("#d8302c", 1), ("#f2cf2c", 1.6), ("#d8302c", 1), ("#f2cf2c", 5), ("#3f8a3a", 2)], _dragon, (42, 42, 1.22),
    lambda k: "VW" + k.number(4), 86, 281, "Vietnam War Veteran", 79, 221, _patrol, 50)


def _liberty():
    d = "#4a3a0c"
    return disc(path("M-2.6 8L-3.6 -2C-3.6 -6 -2 -7 0 -7C2 -7 3.6 -6 3.6 -2L2.6 8ZM0 -11A2.2 2.2 0 1 1 0 -6.6A2.2 2.2 0 1 1 0 -11Z", d) + "".join(line(round(6 * math.cos(math.radians(a)), 1), round(-1 + 6 * math.sin(math.radians(a)), 1), round(10 * math.cos(math.radians(a)), 1), round(-1 + 10 * math.sin(math.radians(a)), 1), d, .7) for a in range(180, 361, 20)) + path("M-9 8H9", "none", stroke=d, sw=1))


def _arches():
    r = random.Random(3)
    tr = "".join(circle(round(r.uniform(70, 292), 1), round(r.uniform(34, 62), 1), round(r.uniform(2, 6), 1), GREEN, round(r.uniform(.18, .4), 2)) for _ in range(120))
    hall = path("M66 70H290V76H66Z", GREEN, .35) + "".join(rect(x, 76, 6, 34, GREEN, opacity=.36) for x in range(72, 240, 14)) + path("M240 66H292V122H282V92C282 82 262 82 262 92V122H240ZM246 74H286V78H246Z", "#7fa698", .55) + path("M66 112H292L280 128H90Z", GREEN, .25)
    return tr + hall


war("World War II Veteran", [("#d8302c", 1), ("#f2c92c", 1.2), ("#3f8a3a", 1.2), ("#2f5fb0", 1.2), ("#7a4aa0", 1), ("#e8602c", 12), ("#7a4aa0", 1), ("#2f5fb0", 1.2), ("#3f8a3a", 1.2), ("#f2c92c", 1.2), ("#d8302c", 1)], _liberty, (40, 45, 1.2),
    lambda k: k.number(3), 136, 230, "World War II Veteran", 77, 222, _arches, 51, two="WW", lx=104, w=25)


def terror(design, kind, words, first, stripes, mapping):
    def coin():
        return circle(167, 83, 41.6, "#dfae4a") + circle(167, 83, 41.6, "none", stroke="#b8862c", sw=1) + circle(167, 83, 36, "#ecc87a", stroke="#c9983a", sw=1.2) + "".join(circle(*clubs.pol(38.8, a, 167, 83), .9, "#b8862c") for a in range(0, 360, 9)) + path("M167 54C173 54 174 60 172 65C178 70 178 88 176 106H158C156 88 156 70 162 65C160 60 161 54 167 54Z", "#d9a83f", .9) + "".join(line(*clubs.pol(23, a, 167, 78), *clubs.pol(32, a, 167, 78), "#d0a03c", 1.4) for a in range(-80, 81, 16))
    d = "#2a2010"
    pend = lambda: disc(circle(0, 0, 9, "#c8a05a") + g(path(mapping, "#8a6a34", stroke=d, sw=.8), 0, 0), "#a88a4a", d)
    war(design, stripes, pend, (42, 40 if kind == "a" else 41, 1.22), lambda k: first + k.number(3), 121, 278, "War on Terrorism Veteran", 70, 231, coin, 48, INK, "#a88a4a", d, two="WT", lx=84, w=27,
        extra=lambda: ins.arc_text(words, 30.6 if kind == "a" else 31, 180, 8, INK, span=196 if kind == "a" else 134, family=OLDSERIF, inside=True, cx=43, cy=89 if kind == "a" else 86))


K = INK
terror("War on Terrorism - Afghanistan", "a", "AFGHANISTAN CAMPAIGN", "A", [("#2f7a3a", 1), (RED, 2.4), (K, 4), (WHITE, 1.4), (RED, 1), (WHITE, 1), ("#3a5ab0", .8), (WHITE, 1), (RED, 1), (WHITE, 1.4), (K, 4), (RED, 2.4), ("#2f7a3a", 1)],
       "M-7 0C-5 -4 0 -6 4 -5L8 -6L5 -3C5 0 3 3 0 5C-4 6 -7 4 -7 0Z")
terror("War on Terrorism - Iraq", "i", "IRAQ CAMPAIGN", "I", [(RED, 2), (WHITE, 1), ("#e8c04a", 4), (K, 3), ("#e8c04a", 5), (K, 3), ("#e8c04a", 4), (WHITE, 1), (RED, 2)],
       "M-6 0C-5 -4 -2 -6 1 -6L5 -1L7 5L3 6L-3 2Z")


@wv("Women Veterans")
def women(k):
    r = "#e88a80"
    art = path("M0 0H60C44 14 30 40 22 76L0 90Z", k.lin([(0, "#2a5aa8"), (.6, "#9ab4dc"), (1, "#ffffff")], 0, 0, 1, .4)) + path("M40 22C90 4 140 14 190 8L176 40C120 48 80 30 26 58Z", r) + path("M18 74C60 66 110 80 156 72L128 134C90 142 40 120 10 128Z", r) + path("M180 38C220 24 260 34 300 28V62C250 68 210 58 158 72Z", r) + path("M148 88C200 78 250 94 300 84V124C250 128 200 116 126 134Z", r)
    sheet(k, art)
    ln = " - MARINES - COAST GUARD - ARMY - NAVY - AIR FORCE"
    k.add(lab(52, 12, "- MARINES - COAST GUARD", 5.2, "#2a2f6a", 66, SANS), lab(251, 12, "ARMY - NAVY - AIR FORCE -", 5.2, "#2a2f6a", 66, SANS), lab(52, 139.4, "- MARINES - COAST GUARD", 5.2, "#2a2f6a", 66, SANS), lab(251, 139.4, "ARMY - NAVY - AIR FORCE -", 5.2, "#2a2f6a", 66, SANS))
    k.add(lab(18, 76, ln[3:], 5.2, "#2a2f6a", 118, SANS, rotate=-90), lab(284, 76, ln[3:], 5.2, "#2a2f6a", 118, SANS, rotate=90))
    struck(k, "#22307a", 88, 214, 27.6, WHITE)
    dies_(k, k.number(4), 91, 248, 36, NAVY)
    pair(k, "WV", 55, 36, NAVY)
    tag(k, "Women Veterans", 90, 212, 137, 16, "#22307a", OLDSERIF, stroke=WHITE, sw=1.6)
    holes(k)
    dash(k, 261, 18.6, 12.6, NAVY)
