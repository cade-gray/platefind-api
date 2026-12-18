"""Missouri military plates, drawn against the DOR's preview images (Dec 2026).

Most sit on the military fade (pink at the top, white, light blue below) with
the branch seal or the medal on its ribbon at the left and the plate's line
in the serial's colour along the bottom. Retired plates repeat the branch's
seal over "RETIRED MILITARY". Seals and badges are never traced: a seal is a
coloured ring with dots where its lettering runs around a generic device, and
a medal is its ribbon's stripes over a plain pendant."""

import math

from kit import BLOCK, CONDENSED, OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
from mo import (BLUE, GOLD, HEADBLUE, INK, NAVY, RWB, RWB2, WHITE, arc_text, bicentennial, disc, eagle,
                hung, medal_bar, mo_map, plate, seal, shield, us_flag, wreath)

MILBLUE = "#2b4d8c"
TEAL = "#1f6f86"


# ------------------------------------------------------------------ seals

def af_seal(cx=34, cy=70, r=24):
    """The Air Force seal: a yellow rim, a white lettering band and a blue field with an eagle over a shield."""
    m = (g(eagle("#6a4a2a", WHITE), cx - 13, cy - 17, .43) + shield(cx - 7, cy - 4, 14, 16, "#3f6fc0", stroke=WHITE, sw=1) +
         path(f"M{cx - 5} {cy + 3} L{cx + 5} {cy + 3} M{cx} {cy - 2} L{cx} {cy + 9}", "none", stroke="#f2d02a", sw=1.4))
    return (circle(cx, cy, r, "#f2d02a") + seal(cx, cy, r * .9, WHITE, "#1f3f8a", dots="#1f3f8a") +
            "".join(star(cx + r * .52 * math.cos(a), cy + r * .52 * math.sin(a), 1.4, WHITE) for a in (2.3, 2.7, 3.1, 0, .4, .8)) + m)


def army_seal(cx=35, cy=72, r=25):
    """The Department of the Army seal: a blue lettering ring around a pale field with flags and a cannon."""
    m = (path(f"M{cx - 14} {cy + 6} L{cx - 4} {cy - 14} M{cx + 14} {cy + 6} L{cx + 4} {cy - 14}", "none", stroke="#5a5a5a", sw=1.2) +
         g(us_flag(0, 0, 10, 7), cx - 16, cy - 10, 1, ) + path(f"M{cx + 6} {cy - 12} L{cx + 16} {cy - 6} L{cx + 7} {cy - 2} Z", WHITE, stroke="#5a5a5a", sw=.5) +
         rect(cx - 5, cy - 6, 10, 12, "#e8dcc0", stroke="#6a5a3a", sw=.6) + circle(cx, cy - 10, 3, "#d8282a") +
         rect(cx - 10, cy + 8, 20, 4, "#4a5a7a") + circle(cx - 9, cy + 13, 2.5, "#4a5a7a") + circle(cx + 9, cy + 13, 2.5, "#4a5a7a") +
         text(cx, cy + 19, "1775", 4.5, "#c8202e", "700", SANS))
    return seal(cx, cy, r, "#2e5aa6", "#d6e6f2", edge="#c9b98a", dots=WHITE) + m


def cg_emblem(cx=34, cy=68, s=1.0, c=WHITE):
    """The Coast Guard emblem in outline: two crossed anchors behind a ring, a shield in the middle."""
    out = ""
    for side in (-1, 1):
        out += line(cx - side * 24 * s, cy - 24 * s, cx + side * 22 * s, cy + 26 * s, c, 3 * s)
        out += circle(cx - side * 24 * s, cy - 27 * s, 4 * s, "none", stroke=c, sw=2 * s)
        out += path(f"M{cx + side * 10 * s} {cy + 30 * s} C{cx + side * 22 * s} {cy + 30 * s} {cx + side * 28 * s} {cy + 22 * s} {cx + side * 28 * s} {cy + 12 * s}",
                    "none", stroke=c, sw=3 * s)
    out += circle(cx, cy, 17 * s, "none", stroke=c, sw=3.2 * s) + circle(cx, cy, 11 * s, "none", stroke=c, sw=1 * s)
    out += shield(cx - 7 * s, cy - 7 * s, 14 * s, 15 * s, WHITE, stroke="#2a3f8a", sw=.8)
    out += rect(cx - 7 * s, cy - 7 * s, 14 * s, 5 * s, "#2a3f8a")
    out += "".join(rect(cx - 6 * s + i * 2.4 * s, cy - 2 * s, 1.2 * s, 9 * s, "#c8202e") for i in range(5))
    return out


def navy_seal(cx=34, cy=70, r=25, field=WHITE):
    m = g(eagle("#1f2f6b", WHITE), cx - 14, cy - 15, .47) + shield(cx - 5, cy - 2, 10, 11, WHITE, stroke="#1f2f6b", sw=.8)
    m += "".join(rect(cx - 4 + i * 2, cy + 2, 1, 6, "#c8202e") for i in range(5)) + rect(cx - 5, cy - 2, 10, 4, "#1f2f6b")
    m += line(cx - 12, cy + 12, cx + 12, cy - 6, "#1f2f6b", 1.4)
    return seal(cx, cy, r, "#1f3f8a", field, edge="#1f3f8a", dots=WHITE, inner="#1f3f8a") + m


def ega(cx=34, cy=78, s=1.0, red="#d8282a", white=WHITE, gold=None, word="Marine", wcolor="#2b4d8c"):
    """An eagle on a globe over a fouled anchor, with "Marine" lettered in an arc above (the plate's own words)."""
    gl = gold or red
    out = ""
    if word:
        out += arc_text(cx, cy + 2 * s, 30 * s, word, 11 * s, wcolor, -130, -50, "400", SANS)
    out += path(f"M{cx - 22 * s} {cy + 14 * s} C{cx - 26 * s} {cy + 26 * s} {cx - 10 * s} {cy + 34 * s} {cx} {cy + 30 * s} "
                f"C{cx + 10 * s} {cy + 34 * s} {cx + 26 * s} {cy + 26 * s} {cx + 22 * s} {cy + 14 * s}", "none", stroke=gl, sw=3.4 * s)
    out += line(cx, cy - 2 * s, cx, cy + 32 * s, gl, 3.2 * s) + line(cx - 10 * s, cy + 2 * s, cx + 10 * s, cy + 2 * s, gl, 3 * s)
    out += circle(cx, cy + 14 * s, 14 * s, white, stroke=gl, sw=1.4 * s)
    out += "".join(line(cx - 13 * s, cy + (8 + i * 4) * s, cx + 13 * s, cy + (8 + i * 4) * s, "#9aa6b8", .6 * s) for i in range(4))
    out += path(f"M{cx - 9 * s} {cy + 6 * s} C{cx - 2 * s} {cy + 2 * s} {cx + 2 * s} {cy + 12 * s} {cx - 4 * s} {cy + 16 * s} "
                f"C{cx - 6 * s} {cy + 22 * s} {cx + 4 * s} {cy + 24 * s} {cx + 6 * s} {cy + 18 * s}", "none", stroke=gl, sw=2.6 * s)
    out += g(eagle("#4a5a7a", WHITE), cx - 15 * s, cy - 16 * s, .5 * s)
    return out


def mcl_seal(cx=34, cy=70, r=25):
    return (seal(cx, cy, r, "#d8282a", "#f4f6f8", edge="#1f2f6b", dots=WHITE) + circle(cx, cy, r * .7, "none", stroke="#1f2f6b", sw=1.4) +
            ega(cx, cy - 12, .5, "#f2c230", WHITE, word=None))


def ng_seal(cx=34, cy=72, r=25):
    """The Army and Air National Guard device: a white ring with blue edges, its words in red and blue, a minuteman inside."""
    out = circle(cx, cy, r, WHITE, stroke="#1f3f8a", sw=2.4) + circle(cx, cy, r * .62, WHITE, stroke="#1f3f8a", sw=1.2)
    out += arc_text(cx, cy, r * .8, "ARMY", 6.5, "#d8282a", -150, -100, "900")
    out += arc_text(cx, cy, r * .8, "AIR", 6.5, "#d8282a", -70, -35, "900")
    out += arc_text(cx, cy, r * .8, "NATIONAL GUARD", 6.2, "#1f3f8a", 165, 15, "900", bottom=True)
    out += path(f"M{cx - 3} {cy - 12} L{cx + 3} {cy - 12} L{cx + 4} {cy} L{cx + 6} {cy + 12} L{cx + 2} {cy + 12} L{cx} {cy + 4} "
                f"L{cx - 2} {cy + 12} L{cx - 6} {cy + 12} L{cx - 4} {cy} Z", "#3a4a7a") + circle(cx, cy - 15, 3, "#3a4a7a")
    out += line(cx + 5, cy - 14, cx + 2, cy + 6, "#3a4a7a", 1.2) + line(cx - 12, cy - 6, cx - 4, cy - 2, "#5a6a9a", 1.4)
    out += text(cx + 10, cy - 2, "Show", 4.5, "#d8282a", "700", SANS, style="italic") + text(cx + 11, cy + 4, "Me", 4.5, "#d8282a", "700", SANS, style="italic")
    return out


def op_seal(cx=36, cy=72, r=24):
    """The Operation Enduring Freedom / Noble Eagle patch: a red-edged navy ring around an eagle's head, a torch and twin towers."""
    out = circle(cx, cy, r, "#1f2a6b", stroke="#c8202e", sw=2) + circle(cx, cy, r * .76, "#5a8ac8")
    out += rect(cx + 2, cy - 12, 4, 22, "#9aa6b8") + rect(cx + 7, cy - 12, 4, 22, "#9aa6b8")
    out += path(f"M{cx - 16} {cy + 10} C{cx - 18} {cy - 6} {cx - 8} {cy - 14} {cx} {cy - 8} L{cx - 4} {cy} L{cx - 4} {cy + 14} Z", "#3a2a1a")
    out += ellipse(cx - 9, cy - 6, 6, 7, WHITE) + path(f"M{cx - 4} {cy - 6} L{cx + 1} {cy - 4} L{cx - 3} {cy - 2} Z", "#f2b62a")
    out += rect(cx - 2, cy - 4, 3, 12, "#7a8a6a") + path(f"M{cx - 3} {cy - 4} L{cx + 2} {cy - 4} L{cx - .5} {cy - 12} Z", "#f28a2a")
    return out + "".join(circle(round(cx + r * .88 * math.cos(a / 10), 1), round(cy + r * .88 * math.sin(a / 10), 1), .6, WHITE) for a in range(0, 63, 3))


# ------------------------------------------------------------------ medals

def big_medal(x, y, stripes, pendant, w=24, h=30, r=13, metal=GOLD):
    return hung(x, y, stripes, pendant, w, h, metal, r)


def eagle_disc(cx, cy, r):
    return disc(cx, cy, r, "#c9a23a", mark=g(eagle("#8a6a1a", "#d8b84a", "#8a6a1a"), cx - r * .6, cy - r * .45, r / 50))


def legion(cx, cy, r):
    out = ""
    for a in range(5):
        ang = math.radians(-90 + a * 72)
        tip = (cx + r * 1.1 * math.cos(ang), cy + r * 1.1 * math.sin(ang))
        l = (cx + r * .45 * math.cos(ang - .55), cy + r * .45 * math.sin(ang - .55))
        rr = (cx + r * .45 * math.cos(ang + .55), cy + r * .45 * math.sin(ang + .55))
        out += poly([l, tip, rr], WHITE, stroke="#8a1a3a", sw=1.6)
    out += circle(cx, cy, r * .62, "#3a8a3a") + circle(cx, cy, r * .42, "#2a4a9a")
    return out + "".join(star(cx + r * .22 * math.cos(a), cy + r * .22 * math.sin(a), 1.4, WHITE) for a in (0, 1.25, 2.5, 3.75, 5))


def navycross(cx, cy, r):
    out = ""
    for a in (0, 90, 180, 270):
        out += g(path(f"M{-r * .35} 0 L{-r * .5} {-r} L{r * .5} {-r} L{r * .35} 0 Z", "#b08a4a", stroke="#5a4418", sw=.6), cx, cy, 1, rotate=a)
    return out + circle(cx, cy, r * .35, "#b08a4a", stroke="#5a4418", sw=.6)


def flycross(cx, cy, r):
    out = ""
    for a in (0, 90, 180, 270):
        out += g(path(f"M0 0 L{-r * .32} {-r * 1.05} L{r * .32} {-r * 1.05} Z", "#c9a23a", stroke="#6a5418", sw=.6), cx, cy, 1, rotate=a)
    for a in (45, 135, 225, 315):
        out += g(path(f"M0 0 L{-r * .12} {-r * .8} L{r * .12} {-r * .8} Z", "#e2c25a"), cx, cy, 1, rotate=a)
    return out + circle(cx, cy, r * .3, "#c9a23a", stroke="#6a5418", sw=.6)


def purple_heart(cx, cy, r):
    return (path(f"M{cx} {cy + r * 1.1} L{cx - r} {cy - r * .1} C{cx - r * 1.2} {cy - r * .9} {cx - r * .2} {cy - r * 1.2} {cx} {cy - r * .6} "
                 f"C{cx + r * .2} {cy - r * 1.2} {cx + r * 1.2} {cy - r * .9} {cx + r} {cy - r * .1} Z", "#6a3a9a", stroke="#d8b84a", sw=2.2) +
            ellipse(cx, cy - r * .1, r * .32, r * .42, "#d8b84a") + ellipse(cx + 1, cy - r * .1, r * .2, r * .3, "#6a3a9a", .5))


def moh(cx, cy, r):
    """The Medal of Honor: a gold star inside a green wreath ring."""
    return (circle(cx, cy, r * .95, "none", stroke="#4a8a3a", sw=2) + star(cx, cy, r * 1.2, "#e2b53a", .5, stroke="#8a6a1a", sw=.8) +
            circle(cx, cy, r * .42, "#d8a82a", stroke="#8a6a1a", sw=.6))


# ------------------------------------------------------------------ the plates

SEAL_Z = (1.48, 0, 66)   # seals drawn at r 25 around (34, 70) become r 37 around (50, 72)
MEDAL_Z = (1.4, 4, 2)    # medals drawn 56 tall from y 22 become 78 tall from y 30


def mil(design, art, tag, die="blue", face=RWB, tfill=None, hfill=HEADBLUE, zoom=None, **kw):
    if zoom is None:
        zoom = SEAL_Z
    return plate(design, art, tag, face=face, die=die, tfill=tfill, hfill=hfill, zoom=zoom, **kw)


mil("Air Force", af_seal(34, 70, 25), "AIR FORCE", tfill=MILBLUE, jfill=MILBLUE)
mil("Air Medal", rect(14, 26, 40, 46, "#e07a2a") + medal_bar(18, 26, 32, 46, ["#e07a2a", "#2a3f8a", "#e07a2a", "#2a3f8a", "#e07a2a",
    "#e07a2a", "#2a3f8a", "#e07a2a", "#2a3f8a", "#e07a2a"]) + star(34, 49, 21, "#c9a23a", .62, points=16, stroke="#7a5a18", sw=.6) +
    g(eagle("#7a5a18", "#c9a23a", "#7a5a18"), 22, 40, .4), "UNITED STATES AIR MEDAL", die="black", tfill=INK, hfill=INK, tsize=13, tfit=162, zoom=(1.2, 0, 60))

mil("Armed Forces Expeditionary Medal", big_medal(17, 22, ["#d8a83a", "#1a1a1a", "#2a7a3a", "#d2232a", WHITE, "#2a5ab0", "#9ac8f0",
    "#2a5ab0", WHITE, "#d2232a", "#2a7a3a", "#1a1a1a", "#d8a83a"], "disc", 28, 36, 17, "#a8844a"),
    lambda k: (text(150, 125, "ARMED FORCES", 12, "#c8202e", "700", OLDSERIF) + text(150, 136, "EXPEDITIONARY MEDAL", 12, "#c8202e", "700", OLDSERIF, sx=.92)),
    face=[(0, "#f6d8d4"), (.2, "#fdf2ef"), (.5, WHITE), (.8, "#f2f6fb"), (1, "#d6e8f4")], hfill="#3a7ac0", jfill=WHITE,
    over=lambda k: path("M0 0 L40 0 C20 10 8 20 0 34 Z", "#e8505a", .7) + path("M0 150 L0 112 C14 124 30 140 50 150 Z", "#5aa0d8", .7), zoom=MEDAL_Z)

mil("Army", army_seal(35, 72, 25), "ARMY", tfill=MILBLUE, jfill=MILBLUE)
mil("Army of Occupation Medal", big_medal(29, 34, ["#141414", "#141414", "#141414", "#8a1a24", "#8a1a24", "#8a1a24"], "disc", 22, 26, 12,
    "#b88a3a"), "ARMY OF OCCUPATION MEDAL", die="black", face=WHITE, hfill="#7a1a1a", tfill="#8a1a1a", tsize=10.5, jfill=INK, zoom=(1, 0, 0))

mil("Bronze Star", big_medal(23, 22, ["#c8202e", "#c8202e", "#c8202e", WHITE, "#2a3f9a", WHITE, "#c8202e", "#c8202e", "#c8202e"], "star", 22, 30, 13),
    "BRONZE STAR", tfill=MILBLUE, jfill=MILBLUE, zoom=MEDAL_Z)

mil("Bronze Star Valor", big_medal(20, 22, ["#c8202e", "#c8202e", "#c8202e", WHITE, "#2a3f9a", WHITE, "#c8202e", "#c8202e", "#c8202e"], "star", 22, 30, 13) +
    rect(20, 22, 22, 6, WHITE) + rect(29, 20, 4, 10, "#c9a23a"), "BRONZE STAR", tfill=MILBLUE, jfill=MILBLUE, zoom=MEDAL_Z)

mil("Civil Air Patrol", seal(36, 69, 25, WHITE, "#b8a68a", edge="#6a6a6a", dots="#3a3a3a") + circle(36, 72, 9, WHITE) +
    poly([(36, 64), (44, 77), (28, 77)], "#1f3f8a") + poly([(36, 69), (39, 74), (33, 74)], WHITE) +
    g(eagle("#3a3a3a", WHITE), 26, 50, .35), "CIVIL AIR PATROL", die="darkblue", tfill=NAVY)
mil("Coast Guard", cg_emblem(34, 66), "COAST GUARD", face=RWB2, tfill=WHITE, tsize=13, jfill=MILBLUE, zoom=(1.25, -10, 66))

mil("Combat Action Badge", wreath(36, 54, 52, 24, "#8a8a8a") + rect(14, 44, 46, 12, "#a8a8a8", rx=3) +
    path("M14 50 L44 46 L48 50 L44 54 Z", "#d8d8d8", stroke="#5a5a5a", sw=.6) + rect(44, 44, 16, 12, "#7a7a7a", rx=2) +
    "".join(line(46 + i * 3, 45, 46 + i * 3, 55, "#4a4a4a", .7) for i in range(5)),
    "COMBAT ACTION", die="black", tfill="#b8181e", tfamily=BLOCK, tsize=17, tweight="400", hfill="#3a7ac0", jfill=WHITE,
    face=[(0, "#f6e8e8"), (.5, WHITE), (1, "#eaf6fb")],
    over=lambda k: path("M0 0 L50 0 C24 8 8 22 0 40 Z", "#d8282a", .8) + path("M0 150 L0 104 C10 124 30 142 56 150 Z", "#2a8ae0", .8), zoom=(1, 0, 0))

mil("Combat Action Ribbon", medal_bar(11, 55, 70, 15, ["#1f6fa0", "#1f6fa0", "#f2c230", "#f2c230", "#c8202e", WHITE, "#1f3f8a",
    "#f2c230", "#f2c230", "#d8606a", "#d8606a"]), "COMBAT ACTION RIBBON", die="black", hfill=TEAL, tfill="#d8606a", tfamily=CONDENSED,
    tsize=16, tweight="400", tsx=.85, tfit=158, jfill=INK, zoom=(1, 0, 0))

mil("Combat Infantryman Badge", wreath(39, 63, 56, 20, "#9a9a9a") + rect(11, 52, 60, 11, "#7fc8f0", stroke="#4a4a4a", sw=.8) +
    path("M16 57 L60 56 L64 58 L58 59 L16 59 Z", "#6a6a6a"), "COMBAT INFANTRYMAN", die="babyblue", face=WHITE, hfill="#1fb0e8",
    tfill="#1fa8e0", tsize=13, jfill=INK, zoom=(1, 0, 0))

mil("Combat Medic", wreath(34, 72, 58, 34, "#8a8a8a") + rect(10, 62, 52, 14, "#c8c8c8", rx=3, stroke="#5a5a5a", sw=.7) +
    ellipse(34, 64, 9, 12, "#e8e8e8", ) + rect(31, 54, 6, 18, "#8a8a8a") + rect(26, 59, 16, 6, "#8a8a8a") +
    path("M30 74 C26 80 40 82 36 88", "none", stroke="#5a5a5a", sw=1.4), "COMBAT MEDIC", die="darkblue", tfill=NAVY, tfamily=OLDSERIF, tsize=14, zoom=(1.4, 0, 72))

plate("Congressional Medal of Honor",
      rect(23, 20, 24, 20, "#4a90d8") + "".join(star(27 + (i % 4) * 5.4, 25 + (i // 4) * 5, 1.4, WHITE) for i in range(12)) +
      rect(33, 40, 4, 4, GOLD) + moh(35, 57, 13),
      lambda k: (text(212, 68, "CONGRESSIONAL", 27, "#1f4f9a", "400", CONDENSED, sx=.8) +
                 text(165, 94, "MEDAL", 27, "#1f4f9a", "400", CONDENSED, sx=.8) + text(201, 94, "OF", 15, "#1f4f9a", "400", CONDENSED) +
                 text(242, 94, "HONOR", 27, "#1f4f9a", "400", CONDENSED, sx=.8)),
      face=WHITE, die="blue", hfill="#1f3f8a", jfill=INK, chars=" ", zoom=(1.45, 4, 26))

mil("Disabled Veteran", "", "DISABLED VETERAN", face=RWB2, die="blue", tfill=MILBLUE, tsize=14, cx=150, jfill=MILBLUE)
plate("Distinguished Flying Cross",
      big_medal(23, 26, ["#c8202e", WHITE, "#1f3f8a", "#1f3f8a", WHITE, "#1f3f8a", "#1f3f8a", WHITE, "#1f3f8a", "#1f3f8a", WHITE, "#c8202e"],
                flycross, 22, 26, 13),
      "DISTINGUISHED FLYING CROSS", tfill="#c8104a", tfamily=OLDSERIF, tsize=12.5, tweight="900",
      face=WHITE, die="blue", hfill="#d8105a", jfill=BLUE, zoom=MEDAL_Z)

mil("Former Prisoner of War", big_medal(13, 22, [WHITE, "#141414", WHITE, "#3a3a3a", "#8a8a8a", "#3a3a3a", WHITE, "#141414", WHITE], "disc",
    26, 28, 14, "#b8a88a"), "FORMER P.O.W.", tfill=MILBLUE, jfill=MILBLUE, zoom=MEDAL_Z)

mil("Gulf War Veteran - Desert Storm", big_medal(19, 24, ["#e8d8a8", "#1a1a1a", WHITE, "#2a7a3a", "#d8282a", WHITE, "#1a1a1a",
    "#e8d8a8", "#e8d8a8", "#1a1a1a", WHITE, "#d8282a", "#2a7a3a", WHITE, "#1a1a1a", "#e8d8a8"], "disc", 24, 28, 13),
    "GULF WAR VETERAN", tfill=MILBLUE, tfamily=CONDENSED, tsize=15, jfill=MILBLUE, zoom=MEDAL_Z)

mil("Korean War", big_medal(12, 20, ["#1f8ab0", "#1f8ab0", WHITE, "#1f8ab0", "#1f8ab0"], "disc", 22, 30, 12, "#a8a83a"),
    "KOREAN WAR VETERAN", tfill=MILBLUE, tfamily=CONDENSED, tsize=15, jfill=MILBLUE, zoom=MEDAL_Z)

mil("Legion of Merit", big_medal(23, 26, ["#a8184a"], legion, 20, 22, 13),
    "LEGION OF MERIT", die="black", hfill="#2a7ac0", tfill="#b8185a", tfamily=BLOCK, tweight="400", tsize=17, jfill=INK,
    face=[(0, "#fbe6e4"), (.5, WHITE), (1, "#e8f3f8")], over=lambda k: path("M0 0 L44 0 C22 10 6 24 0 42 Z", "#e8505a", .7), zoom=MEDAL_Z)

mil("Marine Corps", ega(45, 72, 1.25), "SHOW-ME STATE", tfill=MILBLUE, jfill=MILBLUE, zoom=(1, 0, 0))
mil("Marine Corps League", mcl_seal(36, 70, 25), "MARINE CORPS LEAGUE", tfill="#e8282a", tsize=13.5, jfill=MILBLUE)
bicentennial("Merchant Marine", "MERCHANT", "MARINE", sub="BICENTENNIAL", mid="1821 ★ 2021", frame_edge="#2a2a2a")
mil("National Guard", ng_seal(35, 72, 25), "NATIONAL GUARD", tfill="#b8182a", tfamily=SERIF, tsize=14, tweight="900", jfill=MILBLUE)
mil("Navy", navy_seal(34, 70, 25), "NAVY", tfill=MILBLUE, jfill=MILBLUE)
plate("Navy Cross", big_medal(23, 25, ["#1f2a6b", "#1f2a6b", "#1f2a6b", WHITE, "#1f2a6b", "#1f2a6b", "#1f2a6b"], navycross, 26, 28, 14),
      "NAVY CROSS", face=[(0, WHITE), (.45, WHITE), (1, "#8ccef0")], die="blue", hfill="#1f5a6a", hsub="SHOW-ME STATE",
      tfill="#1f5a6a", tstyle="italic", tsize=18, tweight="900", jfill=INK, bcolor="#2a2a2a", zoom=(1.25, 0, 40))

OEF = [(0, "#e8604e"), (.14, "#fbbcae"), (.28, WHITE), (.72, WHITE), (.82, "#a8c8ea"), (1, "#3a8ac8")]
mil("Operation Enduring Freedom", op_seal(36, 72, 24), "OPERATION ENDURING FREEDOM", die="black", face=OEF, hfill="#5a1a6a",
    tfill=INK, tsize=10, tfit=160, jfill=INK)
mil("Operation Iraqi Freedom", big_medal(23, 21, ["#c8202e", WHITE, "#141414", "#d8c8a0", "#d8c8a0", "#141414", WHITE, "#c8202e"], "disc", 22, 28, 13),
    lambda k: text(150, 126, "OPERATION IRAQI FREEDOM", 10, INK, "700", CONDENSED, sx=.9) + text(150, 136, "VETERAN", 10, INK, "700", CONDENSED, sx=.9),
    die="black", face=list(reversed([(1 - o, c) for o, c in RWB])), hfill=INK, jfill=INK, zoom=MEDAL_Z)

mil("Operation Noble Eagle", op_seal(36, 72, 24), "OPERATION NOBLE EAGLE", die="black", face=OEF, hfill=HEADBLUE, tfill=INK, tsize=10, jfill=INK)
mil("Pearl Harbor Survivor", seal(34, 70, 24, WHITE, WHITE, edge="#2a2a2a", dots="#2a2a2a", inner="#2a2a2a") +
    path("M18 76 C26 66 40 68 50 74 L44 80 C36 76 26 78 18 76 Z", "#1f5aa8") + path("M24 80 C32 78 42 80 46 84 L28 86 Z", "#d8282a") +
    g(eagle("#3a3a3a", WHITE), 20, 54, .45), "PEARL HARBOR SURVIVOR", tfill=MILBLUE, tfamily=CONDENSED, tsize=15, jfill=MILBLUE)
plate("Purple Heart", big_medal(36, 31, [WHITE, "#7a3a9a", "#7a3a9a", "#7a3a9a", "#7a3a9a", "#7a3a9a", WHITE], purple_heart, 36, 28, 22),
      "PURPLE HEART", face=WHITE, die="purple", hfill="#7a3a8a", tfill="#7a3a8a", jfill=INK)

mil("Retired Air Force", af_seal(35, 70, 25), "RETIRED MILITARY", tfill=MILBLUE, jfill=MILBLUE, die="darkblue")
mil("Retired Army", army_seal(35, 72, 25), "RETIRED MILITARY", face=RWB2, tfill=MILBLUE, jfill=MILBLUE, die="darkblue")
mil("Retired Coast Guard", cg_emblem(36, 66), "RETIRED MILITARY", face=RWB2, tfill=WHITE, tsize=12, jfill=MILBLUE, die="darkblue", zoom=(1.25, -6, 66))

mil("Retired Marine", ega(45, 72, 1.25), "RETIRED MILITARY", face=RWB2, tfill=MILBLUE, jfill=MILBLUE, die="darkblue", zoom=(1, 0, 0))
mil("Retired Marine Corps League", mcl_seal(36, 70, 25), "RETIRED MILITARY", face=RWB2, tfill="#e8282a", tfamily=CONDENSED, jfill=MILBLUE,
    die="darkblue")
mil("Retired National Guard", ng_seal(35, 72, 25), "RETIRED MILITARY", face=RWB2, tfill="#d8282a", tfamily=SERIF, tweight="900", tsize=13,
    jfill=MILBLUE, die="darkblue")
mil("Retired Navy", navy_seal(35, 70, 25), "RETIRED MILITARY", tfill=MILBLUE, jfill=MILBLUE, die="darkblue")
mil("Silver Star", big_medal(21, 20, ["#2a4aa8", WHITE, "#2a4aa8", WHITE, "#c8202e", WHITE, "#2a4aa8", WHITE, "#2a4aa8"], "star", 24, 30, 13),
    "SILVER STAR", tfill=MILBLUE, jfill=MILBLUE, zoom=MEDAL_Z)

plate("Some Gave All", star(36, 70, 30, "#f6c81a", .42, stroke="#b8182a", sw=1.4), "SOME GAVE ALL",
      face=[(0, "#fcd343"), (.35, "#ffe194"), (.7, "#fff0c7"), (1, "#faf4dc")], die="darkblue", hfill="#b8102a",
      tfill=INK, tfamily=BLOCK, tweight="400", tsize=19, jfill=INK, zoom=(1.4, 0, 66))
def flag_star(k):
    """A star filled with the flag (red and white stripes, a blue corner), with pink streamers behind it."""
    pts = "M0 -30 L8.5 -10 L30 -9 L13 4.5 L19 26 L0 13.5 L-19 26 L-13 4.5 L-30 -9 L-8.5 -10 Z"
    cid = k.id("star")
    k.defs.append(f'<clipPath id="{cid}"><path d="{pts}"/></clipPath>')
    stripes = rect(-32, -32, 64, 64, WHITE) + "".join(rect(-32, -30 + i * 8.4, 64, 4.2, "#d8202e") for i in range(8))
    canton = rect(-32, -32, 30, 30, "#2a3f8a") + "".join(circle(-28 + (i % 5) * 5.5, -14 + (i // 5) * 5, .9, WHITE) for i in range(10))
    streams = "".join(path(f"M{4 + i * 3} {-18 + i * 9} C20 {-24 + i * 9} 30 {-12 + i * 9} 48 {-18 + i * 9}", "none", stroke="#f4b8b0", sw=4.4,
                           opacity=.8) for i in range(3))
    body = f'<g clip-path="url(#{cid})">{stripes}{canton}</g>'
    return g(streams + path(pts, "none", stroke="#c8c8c8", sw=3.4) + body, 40, 72, 1.25)


plate("U.S. Veteran", flag_star,
      "U.S. VET", face=[(0, "#bfdbf0"), (.25, WHITE), (.75, WHITE), (1, "#bfdbf0")], die="black", hfill="#1f4f9a",
      tfill="#d8102a", tsize=22, tweight="900", tfamily=SANS, jfill=INK)
plate("Veterans of Foreign Wars",
      "".join(g(path("M0 0 L-5 -25 L5 -25 Z", "#e8b82a"), 34, 72, 1, rotate=a) for a in range(0, 360, 30)) +
      "".join(g(path("M0 -4 L-12 -22 L0 -16 L12 -22 Z", "#d8282a", stroke=WHITE, sw=1), 34, 72, 1, rotate=a) for a in (0, 90, 180, 270)) +
      circle(34, 72, 9, "#1f3f8a", stroke="#e8b82a", sw=1.6) + circle(34, 72, 5, "#c8a8a0"),
      lambda k: text(150, 125, "VETERANS OF FOREIGN WARS", 9.5, NAVY, "700", SANS) + text(150, 135, "SHOW-ME STATE", 9.5, NAVY, "700", SANS),
      face=WHITE, die="blue", hfill="#1f3f8a", jfill=NAVY)
mil("Vietnam Veteran", big_medal(18, 22, ["#2a7a3a", "#f2d24a", "#f2d24a", "#c8202e", "#f2d24a", "#c8202e", "#f2d24a", "#c8202e",
    "#f2d24a", "#f2d24a", "#2a7a3a"], "disc", 26, 32, 14), "VIETNAM VETERAN", tfill=MILBLUE, jfill=MILBLUE, zoom=MEDAL_Z)

plate("Wartime Disabled (Disabled American Veterans)",
      text(36, 86, "DAV", 34, "#4a4a4a", "900", BLOCK, sx=.95) + text(36, 93, "KEEPING OUR PROMISE TO", 3.8, "#3a3a3a", "700", SANS) +
      text(36, 99, "AMERICA'S VETERANS", 4.6, "#9aa82a", "900", SANS),
      "Disabled American Veterans", under=lambda k: rect(5, 113, 290, 32, "#afb936"), face=WHITE, die="black", hfill=INK,
      tfill=INK, tfamily=CONDENSED, tweight="400", tsize=15, jfill=INK, tfit=154)
plate("We Shall Not Forget", poly([(30, 44), (50, 58), (44, 82), (16, 82), (10, 58)], "#1f6f86", stroke="#f2c230", sw=2) +
      star(30, 65, 15, "#f6d02a", .42),
      lambda k: text(150, 126, "WE SHALL", 11, "#f2c230", "900", OLDSERIF, ls=1.4, stroke="#7a5a10", sw=.4) +
      text(150, 137, "NOT FORGET", 11, "#f2c230", "900", OLDSERIF, ls=1.4, stroke="#7a5a10", sw=.4),
      face=[(0, "#e05a5c"), (.2, "#f1948d"), (.42, "#fccbc4"), (.55, "#fdfdfd"), (.7, "#b0d4e2"), (.85, "#64a9b9"), (1, "#2e89a4")],
      die="blue", hfill=TEAL, jfill=INK, zoom=(1.45, 0, 66))
plate("Woman Veteran", mo_map(8, 44, 72, WHITE, stroke="#3a3a3a", sw=1) +
      g(us_flag(0, 0, 44, 30), 24, 58, 1) +
      path("M30 50 C26 50 25 56 28 59 L24 64 L22 80 L26 82 L26 92 L24 128 L30 128 L32 100 L34 128 L40 128 L38 92 L40 80 L38 64 L34 59 "
           "C37 56 36 50 32 48 Z", "#141414") + path("M28 54 L18 46 L20 44 L30 50 Z", "#141414"),
      "WOMAN VETERAN", face=[(0, "#f47a66"), (.15, "#fdd5cb"), (.3, WHITE), (.7, WHITE), (.85, "#b3d0ee"), (1, "#4a9ad8")],
      die="black", hfill="#1f4fa8", tfill="#1f3f8a", tfamily=CONDENSED, tsize=19, tweight="700", jfill=INK)
mil("World War II", big_medal(15, 21, ["#7a3a9a", "#2a5ab0", "#2a8a3a", "#f2c230", "#c8202e", "#c8202e", "#c8202e", "#c8202e",
    "#f2c230", "#2a8a3a", "#2a5ab0", "#7a3a9a"], "disc", 22, 26, 14, "#d8b86a"), "WORLD WAR II VETERAN", tfill=MILBLUE,
    tfamily=CONDENSED, tsize=15, jfill=MILBLUE, zoom=MEDAL_Z)
