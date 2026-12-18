"""West Virginia's military plates, drawn against the WV DMV's military plate
collection and plate poster PDF (Dec 2026) on the white frame in `wv.py`.

Medal plates show the medal on its ribbon at the top left with the award's
citation under it, a black serial that starts with the award's letters, the
U.S. and state flags crossed at the right and the award's name in italic
Times along the bottom. Reserve and retired plates have a coloured panel at
the left holding a generic service seal, a WV map at the top right and the
service's name in a black or navy box. Service emblems are never traced."""

import math

from kit import CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
import shapes as sh
from wv import GOLD, INK, NAVY, WHITE, flags, head, holes, number, seal, shield, stack, us_flag, wv, wv_flag, wv_map

R = "#c8202e"
B = "#1f3a8a"
LB = "#5aa0d8"
W = WHITE
Y = "#e8c02a"
G = "#2a7a3a"
BLK = "#1a1a1a"
BRONZE = "#b0864a"
PURPLE = "#5a2a8a"


def ribbon(stripes, pendant="disc", metal=GOLD, x=13, y=7, s=.95):
    return sh.medal(x, y, stripes, pendant, metal, s)


def cite(lines, x=34, y=94, size=4.6):
    return "".join(text(x, y + i * 5.6, ln, size, INK, "800", CONDENSED) for i, ln in enumerate(lines))


def medal(design, stripes, pendant, chars, tag, *, metal=GOLD, lines=(), letters="", flags_on=True, cx=None, tfamily=OLDSERIF,
          tstyle="italic", tsize=15, tfill=INK, under=None, extra="", sfill=INK, hfill=INK, lx=None, sx=.64):
    def draw(k):
        k.face = WHITE
        if under:
            k.add(under(k) if callable(under) else under)
        holes(k, xs=(70, 233))
        head(k, hfill, 36, 28, sx=.84)
        k.add(ribbon(stripes, pendant, metal) + extra)
        if lines:
            k.add(cite(lines))
        if flags_on:
            k.over(flags(214, 40, .95))
        x = cx or (146 if flags_on else 176)
        number(k, chars if isinstance(chars, str) else chars(k), x, sfill, sx=sx)
        if letters:
            stack(k, letters, lx or 82, sfill)
        k.tag(tag, 136, tsize, tfill, tfamily, "700", .4, tstyle, fit=190, x=160)
    draw.__name__ = "wv_" + "".join(c for c in design.lower() if c.isalnum())
    return wv(design)(draw)


def service(design, panel, seal_svg, rule, hfill, letters, tag, *, tag_box=None, tag_fill=WHITE, map_fill=None, sfill=NAVY,
            hstroke=None, dash=True):
    def draw(k):
        k.face = WHITE
        k.add(rect(8, 9, 66, 132, panel), rect(76, 9, 3, 132, rule))
        k.add(circle(26, 18, 2.4, "#8e8e8e"), circle(26, 132, 2.4, "#8e8e8e"), circle(254, 22, 2.4, "#8e8e8e"), circle(254, 132, 2.4, "#8e8e8e"))
        k.add(text(168, 34, "West Virginia", 25, hfill, "900", OLDSERIF, sx=.86, stroke=hstroke or hfill, sw=.9 if not hstroke else 1.4))
        if map_fill:
            k.add(wv_map(254, 12, 34, map_fill))
        k.add(seal_svg)
        number(k, k.number(4), 208, sfill, sx=.7)
        stack(k, letters, 118, sfill)
        if tag_box:
            k.add(rect(92, 117, 140, 17, tag_box))
        k.tag(tag, 130, 11.5, tag_fill, SANS, "700", .4, fit=132, x=162)
        if dash:
            k.add(rect(258, 124, 12, 3, NAVY if not tag_box else INK))
    draw.__name__ = "wv_" + "".join(c for c in design.lower() if c.isalnum())
    return wv(design)(draw)


def svc_seal(ring, field, mark, edge=None):
    return seal(41, 75, 28, ring, field, mark, edge)


def anchor(cx, cy, s, c):
    return g(circle(12, 4, 3.4, "none", stroke=c, sw=2) + line(12, 7, 12, 38, c, 2.8) + line(4, 12, 20, 12, c, 2.4) +
             path("M0 28 C2 38 22 38 24 28 L21 30 C18 35 6 35 3 30 Z", c), cx - 12 * s, cy - 20 * s, s)


def eagle(c, s=1.0, x=0, y=0):
    wing = "M30 18 C22 6 10 2 0 4 C6 8 4 12 10 14 C4 16 6 20 12 20 C8 24 12 26 18 24 L28 26 Z"
    return g(path(wing, c) + g(path(wing, c), 60, 0, -1, 1) + ellipse(30, 26, 6, 10, c) + circle(28, 14, 4.2, c) +
             path("M25 13 L20 15 L25 16 Z", c), x, y, s)


def wings(c, x, y, s=1.0, opacity=None):
    """Spread wings, a generic badge shape, 80x24."""
    one = "".join(path(f"M40 12 C30 {4 + i * 3} 16 {2 + i * 4} {2 + i * 4} {4 + i * 4} C14 {8 + i * 3} 28 {12 + i * 2} 40 16 Z", c) for i in range(3))
    return g(one + g(one, 80, 0, -1, 1), x, y, s, opacity=opacity)


def rifle_badge(x, y, s=1.0):
    """A long rifle on a light blue bar with a wreath: the infantry badge, generic."""
    return g(rect(0, 0, 50, 10, "#7ac0e8", rx=2, stroke="#5a5a5a", sw=.8) + line(4, 5, 46, 5, "#5a5a5a", 1.6) +
             path("M0 10 C10 22 40 22 50 10", "none", stroke="#8a8a8a", sw=2.4), x, y, s)


def wire(k):
    """Barbed wire around the edge, for the Former Prisoner of War plate."""
    out = rect(14, 14, 272, 122, "none", stroke=INK, sw=1, rx=6)
    for i in range(18):
        x = 20 + i * 15.5
        out += path(f"M{x - 2} 11 L{x + 2} 17 M{x + 2} 11 L{x - 2} 17 M{x - 2} 133 L{x + 2} 139 M{x + 2} 133 L{x - 2} 139", "none", stroke=INK, sw=.8)
    for i in range(8):
        y = 22 + i * 15
        out += path(f"M11 {y - 2} L17 {y + 2} M11 {y + 2} L17 {y - 2} M283 {y - 2} L289 {y + 2} M283 {y + 2} L289 {y - 2}", "none", stroke=INK, sw=.8)
    return out


def big_v(fill=R):
    return poly([(4, 46), (26, 46), (44, 108), (62, 46), (84, 46), (54, 136), (34, 136)], fill)


# ------------------------------------------------------------------ plates, in the DMV's order

@wv("82nd Airborne Division Association")
def airborne82(k):
    k.face = WHITE
    holes(k)
    k.add(wings("#b8d0c8", 112, 70, 1.6, .6), ellipse(190, 66, 30, 22, "#d8e8e0", .5))
    head(k, INK, 36, 28, sx=.84)
    k.add(circle(38, 80, 28, "#f2f2f2", stroke=G, sw=2), circle(38, 80, 20, WHITE), rect(26, 66, 24, 28, R, rx=3),
          circle(38, 80, 9, WHITE), text(38, 84, "AA", 10, B, "900", SANS), text(38, 64, "AIRBORNE", 4.8, W, "800", SANS))
    number(k, "ABN" + k.number(3), 190, INK, sx=.6)
    k.tag("82nd Airborne Div. Association", 136, 13, INK, OLDSERIF, "700", .2, x=168)


medal("Air Force Cross", [R, W, B, B, B, B, W, R], "cross", lambda k: "AFC" + k.number(1), "AIR FORCE CROSS",
      lines=("For Extraordinary Heroism", "In Action Against An Opposing", "Armed Force"),
      extra=path("M14 60 C18 74 30 74 34 60", "none", stroke=G, sw=2.4))

service("Air Force Reserves", "#d8d8d8", svc_seal("#f2f2f2", "#1f3a8a", wings("#e8e8e8", 23, 68, .46) + star(41, 80, 4, W), edge="#8a8a8a"),
        B, B, "FR", "Air Force Reserves", tag_box=B, map_fill="#8a8a8a", hstroke="#8a8a8a")

service("Air Force Retired", "#d8d8d8", svc_seal("#f2f2f2", "#1f3a8a", wings("#e8e8e8", 23, 68, .46) + star(41, 80, 4, W), edge="#8a8a8a"),
        B, B, "RF", "Air Force Retired", tag_fill=INK, map_fill="#8a8a8a", hstroke="#8a8a8a")


@wv("Air Medal")
def air_medal(k):
    k.face = WHITE
    holes(k, xs=(70, 233))
    k.add(path("M180 8 C220 14 260 6 292 12 L292 70 C260 80 230 60 210 80 C190 90 176 60 170 40 Z", "#d8c8a8", .6),
          path("M196 24 C230 30 250 22 280 28 M200 40 C232 48 254 38 284 44", "none", stroke="#c8b088", sw=4, opacity=.7))
    head(k, INK, 34, 26, SERIF, "400", .88)
    k.add(ribbon([B, Y, B, B, B, B, Y, B], "compass", GOLD, 14, 10, 1.0))
    number(k, k.number(4), 194, INK, sx=.74)
    stack(k, "AM", 104, INK)
    k.tag("Air Medal", 138, 17, INK, OLDSERIF, "700", .4, x=160)


@wv("Air National Guard")
def air_guard(k):
    k.face = k.lin([(0, "#3a7ac8"), (.6, "#a8c8e8"), (1, "#c8d8e8")])
    k.add(circle(160, 120, 70, "#9ab8d8", .6), path("M230 30 L290 22 L292 28 L260 34 L248 46 L242 44 L246 34 L232 34 Z", INK))
    k.add(text(150, 32, "West Virginia", 25, "#f2c230", "700", OLDSERIF, sx=.88))
    k.add(g(sh.hiker("#3a3a3a"), 20, 48, 1.4), line(24, 120, 44, 50, "#3a3a3a", 2))
    number(k, k.number(4), 196, INK, sx=.74)
    stack(k, "AG", 110, INK)
    k.tag("Air National Guard", 136, 14, "#e8c23a", OLDSERIF, "700", .2, stroke="#5a4a1a", sw=.3)


@wv("American Legion")
def legion(k):
    k.face = WHITE
    holes(k, xs=(64, 236))
    head(k, INK, 36, 28, sx=.84)
    k.add(us_flag(10, 10, 34, 20), wv_flag(258, 12, 32, 20))
    k.add(circle(38, 76, 26, "#c9a23a", stroke="#6a5418", sw=1.2), star(38, 76, 20, "#8a6a1a", .45), circle(38, 76, 10, "#1f3a8a"),
          text(38, 80, "US", 8, "#c9a23a", "900", SANS), text(38, 112, "Chartered", 7, INK, "700", SANS), text(38, 122, "1919", 8, INK, "700", SANS))
    number(k, k.number(4), 200, INK, sx=.74)
    stack(k, "AL", 110, INK)
    k.add(rect(140, 120, 120, 16, "#f2e21e"))
    k.tag("The American Legion", 133, 14, INK, SCRIPT, "700", .2, x=200)


@wv("Army National Guard")
def army_guard(k):
    k.face = k.lin([(0, "#c8d0d8"), (.55, "#e8d8b8"), (.8, "#e8a85a"), (1, "#2a2a2a")])
    k.add(path("M0 112 C60 100 120 116 180 104 C230 96 270 108 300 100 L300 150 L0 150 Z", "#1a1a1a"))
    k.add(text(160, 34, "West Virginia", 25, INK, "700", OLDSERIF, sx=.88))
    k.add(seal(28, 30, 18, "#1f3a8a", "#f2f2f2", g(sh.hiker("#3a4a2a"), 22, 18, .4), "#c9a23a"))
    k.add(g(path("M14 0 C20 0 22 6 20 10 L26 14 L30 40 L26 42 L24 62 L28 90 L20 90 L16 64 L12 90 L4 90 L8 62 L6 40 L2 38 L6 14 L10 10 C8 6 8 0 14 0 Z",
                 "#8a6a3a"), 40, 46, 1))
    number(k, k.number(4), 198, INK, sx=.74)
    stack(k, "NG", 110, INK)
    k.tag("MOUNTAINEER PRIDE WORLDWIDE", 138, 11, "#e8c23a", OLDSERIF, "700", .2)


ARMY_SEAL = svc_seal("#e8e8e8", "#f2f2f2", eagle("#3a3a3a", .5, 26, 64) + rect(34, 82, 14, 8, R) + rect(34, 82, 14, 3, B), edge="#5a5a5a")
service("Army Reserves", "#e8b85a", ARMY_SEAL, INK, "#e8b85a", "AR", "Army Reserves", tag_box=INK, tag_fill="#e8c23a", map_fill="#e8b85a",
        sfill=INK, hstroke="#7a5a1a")
service("Army Retired", "#e8b85a", ARMY_SEAL, INK, "#e8b85a", "RA", "Army Retired", tag_fill=INK, map_fill="#e8b85a", sfill=INK, hstroke="#7a5a1a")

medal("Bronze Star", [R, R, R, W, B, W, R, R, R], "star", lambda k: k.number(3), "The Bronze Star", metal=BRONZE, letters="BN",
      lines=("Heroic or Meritorious Achievement", "while Engaged in an Action Against", "an Opposing Armed Force"), cx=162, lx=100)

CG_SEAL = svc_seal(W, W, shield(33, 64, 16, 20, B) + "".join(rect(34 + i * 3.4, 72, 1.7, 11, R) for i in range(4)) +
                   anchor(41, 75, 1.2, "#c8c8c8"), edge="#8a8a8a")
service("Coast Guard Reserves", "#e8322a", CG_SEAL, B, "#e8322a", "CR", "Coast Guard Reserves", tag_box=NAVY, map_fill="#e8322a",
        hstroke="#1f3a8a")
service("Coast Guard Retired", "#e8322a", CG_SEAL, B, "#e8322a", "RC", "Coast Guard Retired", tag_fill="#1f5ab0", map_fill="#e8322a",
        hstroke="#1f3a8a")


def badge_plate(design, badge, letters, tag):
    def draw(k):
        k.face = WHITE
        holes(k)
        head(k, NAVY, 36, 28, sx=.84)
        k.add(badge)
        number(k, k.number(3), 160, NAVY, sx=.66)
        stack(k, letters, 98, NAVY)
        k.over(flags(214, 40, .95))
        k.tag(tag, 136, 13, INK, SANS, "700", .8)
    draw.__name__ = "wv_" + "".join(c for c in design.lower() if c.isalnum())
    return wv(design)(draw)


badge_plate("Combat Infantry Badge", rifle_badge(14, 74, 1.1), "CI", "COMBAT INFANTRY BADGE")
badge_plate("Combat Medic", ellipse(42, 82, 26, 14, "none") + wings("#5a5a5a", 10, 74, .8) + rect(34, 70, 16, 22, "#e8e8e8", stroke="#5a5a5a", sw=1) +
            line(42, 72, 42, 90, R, 3) + line(36, 80, 48, 80, R, 3), "CM", "COMBAT MEDIC")


@wv("Disabled American Veterans")
def dav(k):
    k.face = WHITE
    holes(k, xs=(70, 233))
    head(k, INK, 36, 28, sx=.84)
    k.add(text(30, 28, "DAV", 18, "#c8202e", "900", OLDSERIF))
    k.add(seal(36, 86, 26, "#1f3a8a", "#f2f2f2", us_flag(26, 74, 20, 14) + text(36, 104, "VETERANS", 4, "#1f3a8a", "800", SANS), "#c9a23a"))
    number(k, k.number(4), 200, INK, sx=.74)
    stack(k, "MS", 110, INK)
    k.over(text(160, 124, "Disabled", 15, "#c8202e", "900", OLDSERIF), text(160, 139, "American Veterans", 15, "#c8202e", "900", OLDSERIF))


@wv("Disabled Veterans")
def disabled_vet(k):
    k.face = WHITE
    holes(k, xs=(70, 233))
    head(k, NAVY, 36, 28, sx=.84)
    k.add(big_v(), g(us_flag(0, 0, 22, 14), 8, 58, 1, rotate=-12), g(wv_flag(0, 0, 22, 14), 36, 56, 1, rotate=8),
          line(30, 56, 22, 90, INK, 1), line(36, 54, 44, 90, INK, 1), rect(76, 112, 150, 24, "#1a2a5a"))
    number(k, k.number(4), 200, "#c8202e", sx=.74)
    stack(k, "DV", 110, "#c8202e")
    k.tag("Disabled Veteran", 131, 17, "#e8322a", OLDSERIF, "400", .2, x=151)


medal("Distinguished Flying Cross", [B, W, R, W, B], "flycross", lambda k: "DFC" + k.number(2), "Distinguished Flying Cross",
      lines=("For Heroism or Extraordinary", "Achievement while in", "Aerial Flight"), tsize=14, cx=150)

medal("Distinguished Service Cross", [R, W, B, B, B, B, W, R], "cross", lambda k: "DSC" + k.number(1), "Distinguished Service Cross",
      metal="#e8e02a", lines=("For Extraordinary Heroism", "In Action Against An Opposing", "Armed Force"), tsize=14, sfill="#1f2a6e")


@wv("Former Prisoner of War")
def pow_plate(k):
    k.face = WHITE
    k.add(wire(k))
    head(k, INK, 36, 28, sx=.84)
    k.add(ribbon([INK, W, INK, W, R, B, W, INK], "disc", GOLD, 22, 30, .95))
    number(k, k.number(3), 140, INK, sx=.76)
    k.over(g(us_flag(0, 0, 30, 19), 196, 48, 1, rotate=-10) + line(204, 44, 214, 100, INK, 1.4) + line(258, 42, 236, 100, INK, 1.4) +
           g(rect(0, 0, 30, 20, BLK) + circle(15, 10, 6, W), 232, 44, 1, rotate=10))
    k.tag("Former Prisoner of War", 135, 16, "#d42a2a", OLDSERIF, "700", .2)


@wv("Gold Star Family")
def gold_star(k):
    k.face = WHITE
    holes(k, xs=(70, 233))
    head(k, INK, 36, 28, SERIF, "400", .88)
    k.add(circle(40, 78, 28, "#c9a23a"), *(ellipse(40 + 24 * math.cos(a / 10), 78 + 24 * math.sin(a / 10), 3, 1.4, "#8a6a1a",
                                                    rotate=a * 5.7 + 90) for a in range(0, 63, 4)),
          circle(40, 78, 19, PURPLE), star(40, 78, 14, "#e8c23a", .45, stroke="#8a6a1a", sw=.6))
    number(k, k.number(4), 200, INK, sx=.74)
    stack(k, "GS", 110, INK)
    k.add(rect(260, 124, 12, 3, INK))
    k.tag("GOLD STAR FAMILY", 137, 15, INK, OLDSERIF, "400", .6)


medal("Korean War Veteran", [LB, LB, W, LB, LB], "disc", lambda k: "KW" + k.number(4), "Korean War Veteran", flags_on=False, tstyle=None,
      tfamily=OLDSERIF, tsize=16, sx=.6, under=ellipse(250, 70, 40, 34, "#b8d8c8", .3))


@wv("Marine Corps League")
def mcl(k):
    k.face = WHITE
    holes(k, xs=(70, 233))
    head(k, INK, 36, 28, sx=.84)
    k.add(text(26, 22, "SEMPER", 7, INK, "800", SANS, rotate=-14), text(26, 70, "FIDELIS", 7, INK, "800", SANS, rotate=14),
          circle(26, 44, 12, "#c9a23a"), eagle("#c9a23a", .32, 16, 22), anchor(26, 48, .8, "#8a6a1a"),
          path("M10 124 L22 98 L30 104 L36 92 L46 108 L50 124 Z", "#e8532a"), line(30, 104, 44, 72, "#e8532a", 2),
          g(rect(0, 0, 14, 8, "#e8532a"), 44, 68))
    number(k, k.number(4), 200, INK, sx=.74)
    stack(k, "MC", 112, INK)
    k.add(rect(72, 120, 158, 18, "#e8532a"))
    k.tag("MARINE CORPS LEAGUE", 133.5, 12, W, SANS, "800", .3, x=151)


MC_SEAL = svc_seal("#e8c23a", "#c8202e", eagle("#e8c23a", .34, 31, 62) + circle(41, 78, 7, "#e8c23a") + anchor(41, 80, .6, "#e8c23a"), edge=INK)
service("Marine Corps Reserves", "#e8322a", MC_SEAL, BLK, "#e8322a", "MR", "Marine Corps Reserves", tag_box=BLK, map_fill="#e8322a",
        sfill=INK, hstroke="#7a1a1a")
service("Marine Corps Retired", "#e8322a", MC_SEAL, BLK, "#e8322a", "RM", "Marine Corps Retired", tag_fill=INK, map_fill="#e8322a",
        sfill=INK, hstroke="#7a1a1a")


@wv("Medal of Honor")
def moh(k):
    k.face = WHITE
    holes(k, xs=(70, 233))
    head(k, INK, 36, 28, sx=.84)
    k.add(rect(10, 12, 32, 22, "#5aa0d8"), *(star(16 + i * 7, 18 + j * 9, 2.2, W) for i in range(4) for j in range(2)),
          text(26, 22, "USMC", 5, R, "800", SANS), line(26, 34, 26, 42, GOLD, 2),
          star(26, 60, 16, "#c9a23a", .45, stroke="#6a5418", sw=.8), circle(26, 60, 5, "#3a6a3a"),
          cite(("Gallantry and Intrepidity", "At the Risk of Life Above and Beyond", "The Call of Duty"), 34, 88, 4.6))
    k.over(flags(214, 40, .95))
    number(k, "CMH" + k.number(1), 146, "#1f2a6e", sx=.64)
    k.tag("MEDAL OF HONOR", 138, 15, INK, OLDSERIF, "700", .6, "italic", x=160)


medal("Navy Cross", [B, B, W, B, B], "cross", lambda k: "NC " + k.number(1), "THE NAVY CROSS", metal="#e8e02a",
      lines=("For Extraordinary Heroism", "In Action Against An Opposing", "Armed Force"))

NAVY_SEAL = svc_seal("#e8c23a", "#2a4a8a", g(path("M4 14 L30 14 L26 22 L8 22 Z", "#8a5a2a") + line(17, 0, 17, 14, W, 1.6) +
                                             path("M17 2 L28 12 L17 12 Z", W), 24, 64) + eagle("#e8c23a", .2, 35, 60), edge="#1f3a8a")
service("Navy Reserve", "#e8b85a", NAVY_SEAL, B, "#e8b85a", "NR", "Navy Reserves", tag_box=B, tag_fill="#e8c23a", map_fill="#e8b85a",
        hstroke="#7a5a1a")
service("Navy Retired", "#e8b85a", NAVY_SEAL, B, "#e8b85a", "RN", "Navy Retired", tag_fill="#1f3a8a", map_fill="#e8b85a", hstroke="#7a5a1a")


@wv("Pearl Harbor Survivor")
def pearl(k):
    k.face = WHITE
    holes(k, xs=(70, 233))
    head(k, INK, 36, 28, sx=.84)
    k.add(seal(38, 74, 28, WHITE, WHITE, eagle(INK, .5, 23, 62), INK, INK), circle(38, 74, 28, "none", stroke=INK, sw=1.6),
          text(38, 54, "PEARL HARBOR", 4.6, INK, "800", SANS))
    number(k, "S" + k.number(3), 200, INK, sx=.66)
    stack(k, "PH", 98, INK, size=25)
    k.add(rect(76, 104, 166, 17, INK), text(159, 117.5, "PEARL HARBOR SURVIVOR", 11, W, "700", SANS))
    k.tag("December 7, 1941", 138, 15, "#d42a2a", SCRIPT, "700", .3)


medal("Persian Gulf Veteran", ["#d8b888", G, W, R, W, BLK, W, R, W, G, "#d8b888"], "disc", lambda k: "PG" + k.number(4), "Persian Gulf Veteran",
      flags_on=False, tstyle=None, tsize=16, sx=.6, under=path("M240 40 L292 30 L292 60 L250 56 Z", "#b8c8b8", .35))


@wv("Purple Heart")
def purple_heart(k):
    k.face = WHITE
    holes(k, xs=(70, 233))
    head(k, "#3a2a8a", 36, 28, sx=.84)
    k.add(ribbon([W, PURPLE, PURPLE, PURPLE, PURPLE, PURPLE, W], "heart", GOLD, 14, 40, .95))
    number(k, k.number(4), 200, NAVY, sx=.74)
    stack(k, "PH", 110, NAVY)
    k.tag("COMBAT WOUNDED", 137, 14, "#5a3a9a", OLDSERIF, "700", .6)


medal("Silver Star", [R, W, B, W, R, W, B, W, R], "star", lambda k: "SS" + k.number(2), "THE SILVER STAR", metal="#c8c8c8",
      lines=("For Gallantry In Action", "Against An Opposing", "Armed Force"), cx=150)


@wv("Veteran")
def veteran(k):
    k.face = WHITE
    holes(k, xs=(70, 233))
    head(k, INK, 36, 28, sx=.84)
    k.add(big_v("#e8322a"), g(us_flag(0, 0, 22, 14), 8, 58, 1, rotate=-12), g(wv_flag(0, 0, 22, 14), 36, 56, 1, rotate=8),
          line(30, 56, 22, 90, INK, 1), line(36, 54, 44, 90, INK, 1))
    number(k, k.number(4), 200, NAVY, sx=.74)
    stack(k, "V3", 110, NAVY)
    k.tag("VETERAN", 140, 28, "#e8322a", SANS, "700", .4, x=176)


medal("Vietnam War Veteran", [G, Y, R, Y, R, Y, R, Y, G], "disc", lambda k: "VW" + k.number(4), "Vietnam War Veteran", flags_on=False,
      tstyle=None, tsize=16, sx=.6, under=path("M220 30 C240 20 270 30 290 24 L290 120 L230 120 Z", "#a8c0a8", .3))


def wot(design, letter, ring_text):
    def draw(k):
        k.face = WHITE
        holes(k, xs=(70, 233))
        head(k, INK, 36, 28, sx=.84)
        k.add(circle(176, 82, 36, "#e8c87a", .8), circle(176, 82, 30, "#f2dca0", .8))
        k.add(ribbon([R, W, Y, BLK, W, BLK, Y, W, R], "disc", BRONZE, 18, 10, .95))
        for i, ch in enumerate(ring_text):
            deg = 170 - i * (160 / max(len(ring_text) - 1, 1))
            a = math.radians(deg)
            k.add(text(31 + 30 * math.cos(a), 60 + 30 * math.sin(a), ch, 5.6, INK, "700", SERIF, rotate=deg - 90))
        number(k, letter + k.number(3), 196, INK, sx=.74)
        stack(k, "WT", 106, INK)
        k.tag("War on Terrorism Veteran", 138, 14, INK, OLDSERIF, "400", .2, x=160)
    draw.__name__ = "wv_" + "".join(c for c in design.lower() if c.isalnum())
    return wv(design)(draw)


wot("War on Terrorism - Afghanistan", "A", "AFGHANISTAN CAMPAIGN")
wot("War on Terrorism - Iraq", "I", "IRAQ CAMPAIGN")


@wv("Women Veterans")
def women(k):
    k.face = WHITE
    for i in range(4):
        y = 36 + i * 24
        k.add(path(f"M10 {y} C80 {y - 12} 200 {y + 14} 290 {y - 4} L290 {y + 10} C200 {y + 26} 80 {y} 10 {y + 12} Z", "#e8322a", .85))
    k.add(rect(10, 10, 280, 130, "none", stroke="#c8c8c8", sw=6))
    k.add(text(150, 13, "MARINES - COAST GUARD - ARMY - NAVY - AIR FORCE", 3.6, B, "700", SANS),
          text(150, 141, "MARINES - COAST GUARD - ARMY - NAVY - AIR FORCE", 3.6, B, "700", SANS))
    k.add(text(150, 34, "West Virginia", 25, NAVY, "900", OLDSERIF, sx=.86, stroke=W, sw=1.2), rect(266, 18, 12, 3, NAVY))
    number(k, k.number(4), 176, NAVY, sx=.74)
    stack(k, "WV", 76, NAVY)
    k.tag("Women Veterans", 135, 16, NAVY, OLDSERIF, "700", .3, x=176)


medal("World War II Veteran", [R, R, G, W, R, W, G, R, R], "disc", lambda k: k.number(3), "World War II Veteran", flags_on=False,
      tstyle=None, tsize=16, letters="WW", cx=180, lx=94, under="".join(rect(100 + i * 16, 62, 6, 52, "#a8b8a0", .35) for i in range(8)) +
      path("M96 62 L230 62 L222 52 L104 52 Z", "#a8b8a0", .35), sx=.7)
