"""Missouri organization plates (fraternities and sororities, lodges, clubs,
professions and associations), drawn against the DOR's preview images
(Dec 2026).

Each keeps the shared frame with the organization's emblem at the left and
its name along the bottom, often over a small "SHOW-ME STATE". Emblems are
never traced: crests become plain shields, seals plain rings with dots where
their lettering runs, and word marks plain lettering."""

import math

from kit import BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
from mo import INK, WHITE, arc_text, eagle, mo_map, plate, seal, shield
import shapes as sh


def org(design, art, tag, **kw):
    kw.setdefault("die", "black")
    kw.setdefault("jfill", INK)
    return plate(design, art, tag, **kw)


def two(top, bottom, c1, c2=INK, s1=15, s2=8, f1=SANS, f2=SANS, w1="700", w2="700", x=150, y1=128, y2=139, sx1=None, st1=None, ls1=None):
    """A plate line in two rows: the name, and a small line under it."""
    return lambda k: (text(x, y1, top, s1, c1, w1, f1, sx=sx1, style=st1, ls=ls1) + text(x, y2, bottom, s2, c2, w2, f2))


def star_cross(cx, cy, r, c):
    """The Star of Life: a six-armed cross."""
    return "".join(g(rect(-r * .2, -r, r * .4, r * 2, c), cx, cy, 1, rotate=a) for a in (0, 60, 120))


def crest(cx, cy, w, h, field, edge, top=None):
    """A crest: a shield with a helm or crown above it and a ribbon below."""
    out = shield(cx - w / 2, cy - h / 2, w, h, field, stroke=edge, sw=1.4)
    if top:
        out += circle(cx, cy - h / 2 - 6, 6, top) + rect(cx - 8, cy - h / 2 - 2, 16, 3, top)
    out += path(f"M{cx - w * .7} {cy + h * .45} C{cx - w * .3} {cy + h * .62} {cx + w * .3} {cy + h * .62} {cx + w * .7} {cy + h * .45}",
                "none", stroke=edge, sw=3)
    return out


def dancers(c="#1f3f8a"):
    """A square-dance couple in silhouette, in a 40x44 box."""
    return (circle(14, 6, 4, c) + path("M10 10 L18 10 L20 22 L30 32 L4 32 L10 22 Z", c) + line(12, 32, 10, 44, c, 2.4) + line(16, 32, 18, 44, c, 2.4) +
            circle(28, 4, 4, c) + path("M24 8 L32 8 L34 26 L30 26 L30 44 L26 44 L26 26 L22 26 Z", c) + line(20, 14, 26, 12, c, 2))


def cyclist(c="#141414"):
    return (circle(16, 54, 12, "none", stroke=c, sw=2) + circle(16, 54, 12, "none") + line(16, 42, 20, 24, c, 3) +
            path("M14 6 C20 2 26 6 24 12 L28 28 L18 30 L14 20 Z", c) + circle(20, 4, 4, c) + line(26, 22, 32, 30, c, 2.4))


def golfer(c="#a8202a"):
    return (circle(30, 14, 4, c) + path("M26 18 L34 18 L36 36 L32 56 L28 56 L30 38 L26 56 L22 56 L26 34 Z", c) +
            line(28, 20, 6, 4, c, 1.6) + "".join(path(f"M{36 + i * 4} {6 + i * 2} C{50 + i * 4} {14 + i * 4} {50 + i * 4} {30 + i * 4} {40 + i * 4} {44 + i * 2}",
                                                       "none", stroke="#8a8a8a", sw=1) for i in range(4)))


# ------------------------------------------------------------------ the plates

org("Alpha Kappa Alpha",
    "".join(circle(round(50 + 26 * math.cos(a / 4), 1), round(70 + 22 * math.sin(a / 4), 1), 4, "none", stroke="#1fb87a", sw=1.4) for a in range(25)) +
    path("M50 46 L72 66 L62 72 L66 86 L50 78 L34 86 L38 72 L28 66 Z", "none", stroke="#1fb87a", sw=2) +
    text(50, 72, "AKA", 9, "#1fb87a", "700", SERIF),
    lambda k: text(160, 129, "Alpha Kappa Alpha", 15, "#1f9a5a", "700", SCRIPT) + text(150, 139, "SHOW-ME STATE", 6.5, WHITE, "700", SANS),
    under=lambda k: rect(5, 6, 290, 28, "#f8cbdf") + rect(5, 117, 290, 28, "#f8cbdf"), hfill="#1fb87a", jfill="#1fb87a", yfill="#1fb87a")
org("Alpha Phi Alpha", crest(50, 62, 30, 34, "#141414", "#b8962a", "#b8962a") + rect(36, 54, 14, 10, "#b8962a") + rect(50, 64, 14, 10, "#b8962a") +
    text(50, 104, "ΑΦΑ", 9, "#b8962a", "700", SERIF),
    two("ALPHA PHI ALPHA", "SHOW-ME STATE", "#a8902a", INK, 16, 7.5), hfill=INK)
org("American Legion", "".join(g(path("M0 0 L-5 -36 L5 -36 Z", "#e8c23a"), 48, 70, 1, rotate=a) for a in range(0, 360, 20)) +
    circle(48, 70, 27, "#e8c23a") + circle(48, 70, 25, "#1f4f9a") + circle(48, 70, 15, "#e8d27a") + star(48, 70, 12, "#c8a83a", .45) +
    arc_text(48, 70, 20, "AMERICAN", 7, "#e8c23a", -150, -30, "900") + arc_text(48, 70, 20, "LEGION", 7, "#e8c23a", 140, 40, "900", bottom=True),
    two("THE AMERICAN LEGION", "SHOW-ME STATE", "#a8983a", "#5a5a5a", 14, 7.5, OLDSERIF, OLDSERIF), hfill="#2a2aa8", jfill="#2a2aa8", yfill="#2a2aa8")
org("Coroner & Medical Examiners", star(50, 70, 34, "#e8c23a", .55, points=6, stroke="#8a6a1a", sw=1) +
    "".join(circle(round(50 + 34 * math.cos(math.radians(-90 + i * 60)), 1), round(70 + 34 * math.sin(math.radians(-90 + i * 60)), 1), 3, "#e8c23a") for i in range(6)) +
    circle(50, 70, 14, "#d8c87a", stroke="#8a6a1a", sw=1) + circle(50, 70, 8, "#4a7ac0") + text(50, 52, "CORONER", 5, "#6a4a1a", "900", SANS),
    "MCMEA", tfill=INK, tsize=18, tweight="700", hfill=INK)
org("Delta Sigma Theta", crest(50, 72, 36, 44, WHITE, "#d8202a", "#d8202a") + poly([(50, 62), (62, 80), (38, 80)], "#d8202a") +
    text(50, 92, "ΔΣΘ", 7, "#d8202a", "700", SERIF),
    two("DELTA SIGMA THETA SORORITY, INC.", "SHOW-ME STATE", "#d8202a", INK, 12, 7, CONDENSED, sx1=.85), hfill="#d8202a")
org("Ducks Unlimited",
    path("M10 22 L90 22 L82 40 C72 70 74 100 84 116 L10 116 Z", "#8aa8c0") +
    # a wood duck drake's head and neck in profile, facing right
    path("M18 116 C16 104 22 90 34 84 C32 72 36 58 50 54 C64 50 76 58 78 68 L90 76 C86 80 80 80 76 80 C70 92 60 98 52 100 "
         "C60 108 66 116 68 116 Z", "#6a3a2a") +
    path("M36 70 C40 56 56 50 70 56 C76 60 78 64 78 68 L66 64 C60 58 50 58 44 62 Z", "#2a6a3a") +
    path("M40 66 C48 60 60 60 66 64 L60 66 C54 64 46 64 40 68 Z", "#3a2a7a") +
    path("M44 62 C54 56 64 56 72 62", "none", stroke=WHITE, sw=1.4) + path("M50 74 C58 74 66 78 72 84", "none", stroke=WHITE, sw=1.6) +
    circle(66, 66, 3.2, "#e8202a") + circle(66, 66, 1.2, INK) + path("M78 68 L90 75 L80 80 Z", "#e8602a") + path("M86 74 L90 75 L87 77 Z", INK) +
    path("M34 88 C42 84 50 86 56 92 L50 98 C44 96 38 94 34 88 Z", "#a8783a") + path("M30 100 L56 100", "none", stroke=WHITE, sw=1.4),
    lambda k: rect(68, 117, 168, 22, "#5aa83a") + text(152, 134, "DUCKS UNLIMITED", 15, WHITE, "400", OLDSERIF, ls=.6),
    die="blue", hfill="#5aa83a", hsub="SHOW-ME STATE", jfill=INK)
org("Eagle Scout", rect(38, 28, 24, 30, "#c8202e") + rect(44, 28, 6, 30, WHITE) + rect(50, 28, 12, 30, "#2a3f9a") +
    path("M38 28 L62 28 L60 22 L40 22 Z", "#8a8a8a") + g(eagle("#4a4a4a", "#d8d8d8", "#8a8a8a"), 26, 62, .82),
    lambda k: text(110, 129, "EAGLE", 16, "#d8202a", "700", SANS, sx=.85) + text(188, 129, "SCOUT", 16, "#d8202a", "700", SANS, sx=.85) +
    path("M144 118 L150 122 L156 118 L154 128 L146 128 Z", "#2a3f9a") + text(150, 139, "SHOW-ME STATE", 8, "#2a3f9a", "700", SANS),
    hfill=INK)
org("EMT", star_cross(36, 70, 22, "#1f4f9a") + star_cross(58, 70, 22, "#9ab8e0") + star_cross(68, 70, 18, WHITE) +
    mo_map(62, 64, 14, "#d8202a"),
    two("EMERGENCY MEDICAL", "TECHNICIAN", "#1f4f9a", "#1f4f9a", 11, 11), hfill="#1f4f9a", die="black", jfill="#1f4f9a", yfill="#1f4f9a")
org("Firefighter",
    "".join(g(path("M0 -4 L-14 -32 L0 -24 L14 -32 Z", "#e8202a"), 50, 70, 1, rotate=a) for a in (0, 90, 180, 270)) +
    circle(50, 70, 18, "#e8202a") + circle(50, 70, 14, WHITE) + text(50, 46, "FIRE", 5, WHITE, "900", SERIF) +
    text(50, 98, "DEPARTMENT", 4, WHITE, "900", SERIF) + line(42, 62, 58, 78, "#e8202a", 1.6) + line(58, 62, 42, 78, "#e8202a", 1.6),
    "FIREFIGHTER", tfill="#e8202a", tsize=17, tweight="700", hfill="#e8202a")
org("Former Missouri Legislator", circle(50, 70, 32, WHITE, stroke="#3a3a3a", sw=1) + circle(50, 70, 24, "none", stroke="#3a3a3a", sw=.8) +
    arc_text(50, 70, 28, "THE GREAT SEAL OF THE STATE OF MISSOURI", 4.4, "#3a3a3a", -200, 20, "700", SERIF) +
    shield(42, 58, 16, 20, "none", stroke="#3a3a3a", sw=.8) + path("M30 82 L38 62 M70 82 L62 62", "none", stroke="#3a3a3a", sw=2),
    two("FORMER MISSOURI", "LEGISLATOR", INK, INK, 10.5, 10.5),
    face=[(0, "#d9c066"), (.2, "#ede1bb"), (.35, WHITE), (.7, WHITE), (.82, "#eee1b4"), (1, "#d7ba5c")], hfill=INK)
org("Fraternal Order of Eagles", circle(46, 80, 26, WHITE, stroke="#2a4f9a", sw=6) +
    arc_text(46, 80, 26, "FRATERNAL ORDER OF EAGLES", 4.6, WHITE, 170, 10, "900", bottom=True) +
    g(eagle("#6a4a2a", "#e8e0d0"), 26, 36, 1.0) + text(46, 100, "F.O.E.", 8, "#d8202a", "900", SANS),
    "FRATERNAL ORDER OF EAGLES", tfill="#e8202a", tsize=12, tfamily=CONDENSED, hfill="#e8202a", jfill="#2a4f9a", yfill="#2a4f9a")
org("Friends of Arrow Rock", rect(20, 44, 52, 48, WHITE, stroke=INK, sw=1) + rect(20, 64, 52, 2, INK) + rect(16, 42, 60, 3, INK) +
    "".join(rect(26 + i * 12, 48, 6, 10, "none", stroke=INK, sw=.8) for i in range(4)) +
    "".join(line(20, 70 + i * 3, 72, 70 + i * 3, "#8a8a8a", .4) for i in range(7)) + rect(28, 72, 8, 20, WHITE, stroke=INK, sw=.8) +
    rect(46, 72, 12, 12, "none", stroke=INK, sw=.8) + "".join(line(20 + i * 5, 58, 20 + i * 5, 64, INK, .6) for i in range(11)),
    two("Friends of Arrow Rock", "SHOW-ME STATE", INK, INK, 16, 7.5, OLDSERIF, SANS, "400"), hfill=INK, zoom=(1.15, 10, 60))
org("Kappa Alpha Psi", crest(46, 76, 40, 44, WHITE, "#3a3a3a", "#e8b82a") + rect(26, 76, 20, 20, "#c8202e") + rect(46, 76, 20, 20, "#e8c86a") +
    rect(32, 72, 28, 5, "#2a8a3a"),
    two("Kappa Alpha Psi", "SHOW-ME STATE", "#d8203a", INK, 17, 7.5),
    face=[(0, "#f5deb2"), (.25, "#f5e6c5"), (.4, "#faf3e3"), (.5, "#fdfdfb"), (.65, "#fdf7eb"), (.8, "#f7e8c9"), (1, "#f1deb6")], hfill=INK)
org("Kingdom of Calontir", shield(22, 38, 52, 64, "#7a4ab8", stroke="#e8c23a", sw=2) +
    path("M48 52 C56 58 56 64 48 66 C40 64 40 58 48 52 Z M48 80 C56 74 56 68 48 66 C40 68 40 74 48 80 Z M34 66 C40 58 46 60 48 66 "
         "C46 72 40 74 34 66 Z M62 66 C56 58 50 60 48 66 C50 72 56 74 62 66 Z", "none", stroke="#e8c23a", sw=2) +
    path("M36 46 L40 38 L44 44 L48 36 L52 44 L56 38 L60 46 Z", "#e8c23a") +
    "".join(ellipse(18 - i * .4, 50 + i * 9, 3, 6, "#c8a82a", rotate=-20) + ellipse(78 + i * .4, 50 + i * 9, 3, 6, "#c8a82a", rotate=20) for i in range(5)),
    "Kingdom of Calontir", tfill="#7a3ab8", tfamily=SERIF, tsize=16, tweight="400",
    face=[(0, "#ffea5d"), (.25, "#feed91"), (.4, "#fff7d0"), (.5, WHITE), (.65, "#fff8db"), (.8, "#fff091"), (1, "#fbe655")], hfill="#7a3ab8")
org("Knights of Columbus", poly([(48, 30), (84, 66), (48, 102), (12, 66)], "#e8b82a", stroke="#2a4f9a", sw=2) +
    poly([(48, 38), (76, 66), (48, 94), (20, 66)], "#d8202a") + shield(36, 52, 24, 30, "#2a4f9a", stroke=WHITE, sw=1.4) +
    text(48, 50, "K OF C", 7, "#2a4f9a", "900", SANS) + line(48, 56, 48, 80, WHITE, 1.6) + line(40, 66, 56, 66, WHITE, 1.6),
    "Knights of Columbus", tfill=INK, tfamily=OLDSERIF, tsize=16, tweight="700", hfill="#2a4f9a", jfill="#2a4f9a", yfill="#2a4f9a")
org("Lions Club", circle(48, 70, 26, "#e8b82a", stroke="#5a4a2a", sw=1.4) + circle(48, 70, 20, "#1f4f9a") + circle(48, 70, 14, "#e8c23a") +
    text(48, 78, "L", 20, "#1f4f9a", "900", SANS) + arc_text(48, 70, 23, "LIONS", 6, "#1f4f9a", -130, -50, "900") +
    path("M18 64 C10 56 12 80 22 84 Z M78 64 C86 56 84 80 74 84 Z", "#c8a82a"),
    "LIONS CLUB", tfill="#e8202a", tfamily=BLOCK, tweight="400", tsize=20, tls=4,
    face=[(0, "#fff481"), (.25, "#fff7a6"), (.4, "#fefbd2"), (.5, WHITE), (.65, "#fefbd2"), (.8, "#fff7a0"), (1, "#fbf176")], hfill="#1f6f86")
org("Masonic Grand Lodge",
    path("M48 36 L20 96 M48 36 L76 96", "none", stroke=INK, sw=5) + path("M14 70 L48 98 L82 70", "none", stroke=INK, sw=6) +
    text(48, 80, "G", 20, INK, "700", SERIF),
    "FREEMASON", tfill=INK, tsize=17, tweight="900", tls=1.2,
    face=[(0, WHITE), (.4, WHITE), (.5, "#cbecfd"), (.65, "#8dd8f8"), (.8, "#44c7d1"), (1, "#03b4ae")], hfill=INK, die="darkblue", jfill="#1f3f8a",
    yfill="#1f3f8a")
org("Masters", ellipse(48, 72, 24, 22, "#1f3f6a") + ellipse(48, 72, 20, 18, "#2a8ab8") +
    path("M20 70 C30 58 66 58 78 70 L74 80 C62 72 34 72 22 80 Z", "#f2c81a", stroke="#5a4a1a", sw=1) +
    text(48, 74, "MASTERS", 9, INK, "900", SANS) + arc_text(48, 72, 19, "EMERGENCY", 4, "#f2c81a", -130, -50, "900"),
    lambda k: text(110, 137, "The", 18, "#1f9ad8", "700", SANS) + text(180, 137, "MASTERS", 18, "#1f9ad8", "700", SANS, ls=.6),
    hfill="#1fa8e0")
org("Missouri Association of Realtors", rect(14, 40, 60, 60, "#1f5ab0") + path("M24 48 L50 48 C60 48 62 64 52 68 L64 92 L54 92 L44 70 L34 70 L34 92 L24 92 Z", "#b8a888") +
    path("M34 56 L48 56 C52 56 52 62 48 62 L34 62 Z", "#1f5ab0") + text(44, 112, "REALTOR", 9, "#1f5ab0", "400", SANS, ls=1.2),
    lambda k: text(158, 125, "Missouri Association of REALTORS", 10, INK, "700", CONDENSED, style="italic") +
    text(162, 137, "\u201cUNDER ALL IS THE LAND.\u201d", 11, WHITE, "700", CONDENSED, style="italic"),
    face=[(0, "#b7a887"), (.12, "#efe8de"), (.25, "#fffffd"), (.7, WHITE), (.82, "#cad6ee"), (1, "#0065b0")], hfill="#1f7ac0")
org("Missouri Bicycle and Pedestrian Federation",
    path("M5 8 L78 8 C60 40 56 90 72 145 L5 145 Z", "#a8c84a") + path("M30 145 C34 100 48 50 82 8 L120 8 C78 50 64 100 66 145 Z", "#c8c8c8") +
    "".join(rect(50 + i * 1.5, 40 + i * 22, 2.4, 10, "#f2d21a") for i in range(4)) + g(cyclist(), 8, 40, 1.1),
    lambda k: text(160, 128, "SAME ROADS - SAME RIGHTS", 13, "#6a7a8a", "700", CONDENSED, style="italic", sx=.85) +
    text(160, 138, "Missouri Bicycle and Pedestrian Federation", 5.4, "#6a7a8a", "400", CONDENSED),
    hfill="#5a6a7a", hsub="SHOW-ME STATE", bcolor="#2a2a2a")
org("Missouri Elks Association", circle(46, 72, 28, "none", stroke="#d8202a", sw=2.6) +
    text(46, 76, "Elks", 26, "#1f3f8a", "900", SCRIPT, style="italic") + text(46, 94, "usa", 11, "#1f3f8a", "400", SERIF, style="italic"),
    two("ELKS ASSOCIATION", "SHOW-ME STATE", "#1f3f8a", "#e8202a", 14, 7.5, CONDENSED), hfill="#1f3f8a", jfill="#1f3f8a", yfill="#1f3f8a")
org("Missouri Federation of Square & Round Dance Clubs", rect(20, 40, 56, 56, "none", stroke="#1f3f8a", sw=2.4) +
    circle(48, 68, 30, "none", stroke="#1f3f8a", sw=2.4) + g(dancers(), 28, 46, 1.0),
    two("SQUARE DANCER", "SHOW-ME STATE", "#f2602a", "#1f3f8a", 16, 7.5, SANS, SANS, "900"), hfill="#1f3f8a", jfill="#1f3f8a", yfill="#1f3f8a")
org("Missouri Fraternal Order of Police", seal(48, 72, 26, WHITE, WHITE, edge="#2a4f9a", dots="#2a4f9a", inner="#2a4f9a") +
    star(48, 72, 18, "#e8c23a", .5, stroke="#2a4f9a", sw=1) + circle(48, 72, 7, "#d8c87a", stroke="#2a4f9a", sw=.8) +
    arc_text(48, 72, 22, "MISSOURI", 6, "#2a4f9a", -135, -45, "900"),
    two("FRATERNAL ORDER OF POLICE", "SHOW-ME STATE", "#2a4f9a", "#2a4f9a", 11.5, 7.5), hfill="#2a4f9a", die="darkblue", jfill="#2a4f9a",
    yfill="#2a4f9a")
org("Missouri Junior Golf Foundation", g(golfer(), 22, 30, 1.0) + rect(20, 88, 60, 1.6, INK) +
    text(14, 104, "M", 16, "#3a4a5a", "400", SANS, anchor="start") + text(28, 104, "J", 16, "#a8202a", "400", SANS, anchor="start") +
    text(37, 104, "GF", 16, "#3a4a5a", "400", SANS, anchor="start"),
    lambda k: text(162, 136, "MISSOURI JUNIOR GOLF FOUNDATION", 9, "#3a4a5a", "700", CONDENSED, style="italic"),
    face=[(0, WHITE), (.45, WHITE), (.6, "#e7eeff"), (.8, "#d0ddff"), (1, "#adbbd5")], hfill="#3a4a5a", hsub="SHOW-ME STATE", bcolor="#2a2a2a")
org("Missouri Nurses Foundation", mo_map(6, 28, 80, "none", stroke="#d8202a", sw=1.6) +
    path("M50 46 C44 36 32 40 36 50 L50 62 L64 50 C68 40 56 36 50 46 Z", "none", stroke="#d8202a", sw=1.6) +
    path("M50 62 C46 70 40 72 36 70 M50 62 C56 74 62 76 66 84", "none", stroke="#3a3a3a", sw=1.6) +
    circle(34, 70, 4, "#c8c8c8", stroke="#3a3a3a", sw=1) + circle(66, 86, 2, "#3a3a3a"),
    "NURSES SAVE LIVES", tfill="#e8202a", tfamily=CONDENSED, tsize=18, tweight="700", tsx=.9,
    face=[(0, "#9df7ff"), (.15, "#ddffff"), (.3, WHITE), (.7, WHITE), (.82, "#c8f0ff"), (1, "#92e7ff")], hfill="#1f7ae8", jfill="#1f7ae8",
    yfill="#1f7ae8")
org("Missouri Task Force 1", ellipse(48, 70, 24, 30, "#f2d21a") + ellipse(48, 70, 22, 28, WHITE) + circle(48, 68, 15, "#2a3f8a") +
    g(eagle("#6a4a2a", WHITE), 38, 58, .35) + arc_text(48, 70, 18, "NATIONAL US&R", 5, "#c8202e", -150, -30, "700", SERIF) +
    text(48, 94, "TASK FORCE", 5, "#c8202e", "700", SERIF),
    "Missouri Task Force 1", tfill=INK, tfamily=OLDSERIF, tsize=17, tweight="400", hfill=INK)
org("MKN Conference of Teamsters", circle(48, 80, 22, WHITE, stroke="#2a8ab8", sw=2) + circle(48, 80, 16, "#2a8ab8") +
    "".join(line(48, 80, round(48 + 14 * math.cos(a), 1), round(80 + 14 * math.sin(a), 1), "#f2d21a", 1.6) for a in (0, 1.05, 2.1, 3.15, 4.2, 5.25)) +
    path("M30 62 C26 50 32 42 40 44 L46 56 Z M66 62 C70 50 64 42 56 44 L50 56 Z", "#f2d21a", ) +
    arc_text(48, 80, 20, "INTERNATIONAL BROTHERHOOD OF TEAMSTERS", 3.2, "#2a6a9a", -200, 20, "700"),
    "TEAMSTERS", tfill=INK, tsize=18, tweight="700", tls=.8,
    face=[(0, "#6f9ec8"), (.2, "#9ab7d5"), (.35, "#cedbeb"), (.5, "#fefefe"), (.65, "#ffeec6"), (.8, "#fedf8f"), (1, "#ffd66c")], hfill=INK)
org("MO-AG", rect(14, 56, 70, 30, "none", stroke="#8a2a4a", sw=1.6) + text(49, 77, "MO-AG", 18, "#8a2a4a", "400", SANS, sx=.9) +
    line(18, 80, 80, 80, "#8a2a4a", .8) + line(18, 83, 80, 83, "#8a2a4a", .8),
    two("AGRIBUSINESS", "SHOW-ME STATE", "#8a2a4a", "#8a2a4a", 17, 7.5, SANS, SANS, "400"), face="#f1f1f3", hfill="#8a2a4a")
org("Omega Psi Phi", circle(46, 72, 28, "none", stroke="#2a8a3a", sw=5) + line(18, 44, 76, 102, "#8a8a8a", 2.6) + line(76, 44, 18, 102, "#8a8a8a", 2.6) +
    shield(32, 58, 28, 32, "#6a3a9a", stroke="#e8c23a", sw=1.4) + circle(46, 50, 6, "#8a8a8a") + text(46, 76, "ΩΨΦ", 8, "#e8c23a", "700", SERIF),
    "OMEGA PSI PHI FRATERNITY, INC.", tfill="#6a3a9a", tsize=11.5, tfamily=SANS,
    face=[(0, "#efd684"), (.2, "#fefaef"), (.35, WHITE), (.6, "#fffffd"), (.75, "#f6e8c1"), (.88, "#f0d882"), (1, "#e9c44f")], hfill="#6a3a9a",
    jfill="#6a3a9a", yfill="#6a3a9a")
org("Order of the Arrow", path("M48 46 L66 70 L60 74 L66 96 L54 92 L48 104 L42 92 L30 96 L36 74 L30 70 Z", "#e8303a") +
    "".join(circle(40 + (i % 3) * 8, 62 + (i // 3) * 9, 1.6, WHITE) for i in range(9)) + line(48, 92, 66, 104, "#e8303a", 3) +
    arc_text(48, 74, 34, "ORDER OF THE ARROW", 6, "#1f3f8a", -110, 10, "900", SERIF) +
    arc_text(48, 74, 30, "BOY SCOUTS OF AMERICA", 3.6, INK, 200, 120, "700", SANS, bottom=False),
    two("BOY SCOUTS OF AMERICA", "SHOW-ME STATE", INK, "#1f6fb8", 8.5, 8, SANS, SANS, "700", ls1=2.4), hfill=INK)
org("Order of the Eastern Star - Grand Harmony Chapter", mo_map(14, 48, 60, WHITE, stroke="#d8202a", sw=1.6) +
    star(44, 70, 16, "#2a8a3a", .45) + "".join(poly([(44, 70), (round(44 + 16 * math.cos(math.radians(-90 + i * 72)), 1),
                                                                round(70 + 16 * math.sin(math.radians(-90 + i * 72)), 1)),
                                                     (round(44 + 7 * math.cos(math.radians(-54 + i * 72)), 1), round(70 + 7 * math.sin(math.radians(-54 + i * 72)), 1))], c)
                                                for i, c in enumerate(("#2a6ac8", "#e8c23a", WHITE, "#2a8a3a", "#d8202a"))) +
    arc_text(44, 70, 30, "HARMONY GRAND", 6, "#d8202a", -140, -40, "700", OLDSERIF) + text(44, 46, "CHAPTER", 4.6, "#d8202a", "700", OLDSERIF) +
    text(44, 102, "ORDER OF THE", 4.4, "#d8202a", "700", OLDSERIF) + text(44, 110, "EASTERN STAR", 6.4, "#d8202a", "700", OLDSERIF),
    two("MISSOURI AND JURISDICTION", "PRINCE HALL AFFILIATE-FREE & ACCEPTED MASONS", "#d8202a", "#d8202a", 11, 5, OLDSERIF, OLDSERIF),
    hfill="#e8202a", die="darkblue", jfill="#2a3f8a", yfill="#2a3f8a")
org("Paramedic", star_cross(36, 70, 22, "#1f4f9a") + star_cross(58, 70, 22, "#9ab8e0") + star_cross(68, 70, 18, WHITE) + mo_map(62, 64, 14, "#d8202a"),
    "PARAMEDIC", tfill="#1f4f9a", tsize=18, tfamily=CONDENSED, tweight="700", hfill="#1f4f9a", jfill="#1f4f9a", yfill="#1f4f9a")
org("Prince Hall Grand Lodge Masons", path("M46 40 L26 90 M46 40 L66 90", "none", stroke="#2a5ab8", sw=2.6) +
    path("M22 72 L46 94 L70 72", "none", stroke="#2a5ab8", sw=2.6) + circle(46, 66, 6, "none", stroke="#2a5ab8", sw=1) +
    arc_text(46, 70, 36, "MOST WORSHIPFUL", 6, "#2a5ab8", -150, -40, "700", OLDSERIF) +
    text(46, 98, "PRINCE HALL", 4.6, "#2a5ab8", "700", OLDSERIF) + text(46, 106, "GRAND LODGE", 7.4, "#2a5ab8", "700", OLDSERIF),
    two("MISSOURI AND JURISDICTION", "FREE & ACCEPTED MASONS", "#2a5ab8", "#2a5ab8", 11, 11, OLDSERIF, OLDSERIF, "400", "400"),
    hfill="#2a5ab8", die="blue", jfill="#2a3f8a", yfill="#2a3f8a")
org("Respiratory Therapist", circle(44, 72, 28, "#25225b") + circle(44, 72, 19, WHITE) +
    arc_text(44, 72, 23, "RESPIRATORY", 6, WHITE, -160, -20, "900", SERIF) + arc_text(44, 72, 23, "THERAPIST", 6, WHITE, 150, 30, "900", SERIF, bottom=True) +
    path("M36 58 C28 62 28 78 36 82 L42 76 L42 62 Z M52 58 C60 62 60 78 52 82 L46 76 L46 62 Z", "#e8202a") + text(44, 80, "RT", 11, WHITE, "900", SERIF),
    lambda k: text(86, 136, "#", 20, INK, "900", SANS, anchor="start") + text(100, 136, "RT", 20, "#e8202a", "900", SANS, anchor="start") +
    text(131, 136, "STRONG", 20, "#25225b", "900", SANS, anchor="start", sx=.92),
    under=lambda k: rect(5, 6, 290, 22, "#25225b") + rect(5, 28, 290, 1.6, "#ff7a5a") + rect(5, 140, 290, 5, "#25225b") + rect(5, 138, 290, 1.4, "#ff7a5a"),
    hfill=WHITE, holes_on=False, tx=150, tfill=INK, zoom=(1.3, 2, 70))
org("Rotary International", "".join(g(rect(-4, -32, 8, 8, "#1f6ad8"), 46, 72, 1, rotate=a) for a in range(0, 360, 15)) +
    circle(46, 72, 27, "#1f6ad8") + circle(46, 72, 20, WHITE) + circle(46, 72, 6, "#1f6ad8") +
    "".join(line(46, 72, round(46 + 20 * math.cos(math.radians(a)), 1), round(72 + 20 * math.sin(math.radians(a)), 1), "#1f6ad8", 2.6) for a in range(0, 360, 60)) +
    arc_text(46, 72, 23.5, "ROTARY", 5, WHITE, -125, -55, "900"),
    two("SERVICE ABOVE SELF", "SHOW-ME STATE", INK, INK, 12, 7.5, SANS, SANS, "700", ls1=.6), hfill=INK)
org("Safari Club International", g(sh.buck(INK, INK, INK), 20, 32, .62) +
    text(44, 98, "SCI", 26, "#e8202a", "900", BLOCK) + circle(70, 74, 7, WHITE, stroke="#e8202a", sw=1.4) +
    text(48, 108, "FIRST FOR HUNTERS", 6, INK, "900", SANS),
    lambda k: text(160, 135, "PROTECTING THE FREEDOM TO HUNT", 13, WHITE, "400", CONDENSED, sx=.85),
    under=lambda k: rect(5, 6, 290, 22, INK) + rect(5, 114, 290, 31, INK), hfill=WHITE, holes_on=False,
    over=lambda k: rect(12, 118, 40, 24, WHITE) + rect(250, 118, 40, 24, WHITE) + circle(67, 17, 2.2, WHITE) + circle(233, 17, 2.2, WHITE) +
    circle(66, 129, 2, WHITE) + circle(236, 129, 2, WHITE))
org("Shriners", text(30, 50, "Shriners", 12, "#e8202a", "900", BLOCK, stroke="#f2c230", sw=.6) +
    text(30, 68, "Help", 16, "#e8202a", "900", BLOCK, stroke="#f2c230", sw=.6) + text(30, 88, "Kids", 16, "#e8202a", "900", BLOCK, stroke="#f2c230", sw=.6) +
    path("M60 34 L74 34 L78 60 L74 98 L68 98 L66 70 L62 98 L56 98 L58 60 Z", "#1f3f8a") + path("M58 34 L76 34 L80 56 L56 56 Z", "#7ab8e8") +
    circle(66, 28, 6, "#e8c8a0") + rect(62, 18, 8, 6, "#c8202e") + circle(54, 38, 6, "#8aa86a") + line(80, 70, 84, 98, "#8a6a3a", 2.4),
    two("SHRINERS", "SHOW-ME STATE", "#e8202a", "#e8202a", 20, 7.5, BLOCK, SANS, "400"), hfill="#e8202a")
org("Sigma Gamma Rho", crest(46, 72, 34, 40, WHITE, "#3a3a5a", "#3a3a5a") + text(32, 72, "Σ", 12, "#3a3a5a", "400", SERIF) +
    text(46, 72, "Γ", 12, "#3a3a5a", "400", SERIF) + text(60, 72, "Ρ", 12, "#3a3a5a", "400", SERIF) + rect(38, 76, 16, 8, "#e8c23a"),
    two("SIGMA GAMMA RHO", "SHOW-ME STATE", "#1f2a6b", "#1f2a6b", 15, 7.5, OLDSERIF),
    under=lambda k: rect(5, 6, 290, 28, "#ffcb05") + rect(5, 116, 290, 29, "#ffcb05"), hfill="#1f2a6b", die="darkblue", jfill="#1f2a6b", yfill="#1f2a6b")
org("Tribe of Mic-O-Say (Kansas City)", circle(46, 72, 25, "#f2d21a") + circle(46, 72, 21, WHITE) + circle(46, 72, 13, "#e8e0d0", stroke=INK, sw=.8) +
    arc_text(46, 72, 17, "MICOSAY", 6.4, INK, -150, -30, "900", SERIF) + arc_text(46, 72, 17, "H. ROE BARTLE RESERVATION", 3.6, INK, 165, 15, "700", SERIF, bottom=True) +
    path("M38 72 C40 64 52 64 54 72 C52 80 40 80 38 72 Z", INK, .7),
    "SHOW-ME-STATE", tfill="#1f3f8a", tsize=14, die="darkblue", hfill="#1f4f9a", jfill=INK)
org("Tribe of Mic-O-Say (St. Joseph)", circle(46, 72, 25, "#1f3f8a") +
    "".join(g(rect(-3, -22, 6, 44, WHITE) + "".join(line(-3, -20 + i * 5, 3, -20 + i * 5, "#8a8a8a", .6) for i in range(9)), 46, 72, 1, rotate=a)
            for a in (0, 90)) + circle(46, 72, 5, "#e8a82a") + line(30, 56, 62, 88, "#c8202e", 1.4) + line(62, 56, 30, 88, "#c8202e", 1.4),
    two("TRIBE OF MIC-O-SAY", "SHOW-ME STATE", "#1f3f8a", "#1f3f8a", 15, 7.5, SANS, SANS, "400"), die="darkblue", hfill="#1f3f8a",
    jfill="#1f3f8a", yfill="#1f3f8a")
# Added Dec 21, 2026, when the DOR's widget gained an image (wilcreek.gif).
org("Wilson's Creek National Battlefield", g(sh.cannon("#2a8aa8"), 8, 40, 1.45),
    two("Wilson's Creek National Battlefield", "SHOW-ME STATE", "#2a7ab8", "#2a7ab8", 14, 5.5, OLDSERIF, SANS, "700", sx1=.82),
    hfill="#1a9a4a")
