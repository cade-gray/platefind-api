"""Kentucky's military and veteran plates, against the KYTC Plate List images.
Two bases carry most of them: the flag sweep down the left edge under a red
KENTUCKY, and the blue star band over a red band the Army units use. Emblems
come from the shared insignia.py and honors.py so a medal looks the same in
every state."""

import math

import honors as hn
import insignia as ins
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star, text
from ky import COOPER, INK, WHITE, blob, clip, ky_shape, lab, panel, pen, plate
from al_college import sm

OPT = "Optima,Candara,'Gill Sans','Trebuchet MS',sans-serif"
FLAG_BLUE = "#1c469e"
FLAG_RED = "#de1f35"
SWEEP = "M7 7 L72 7 C56 20 41 44 40.4 74 C40 104 54 130 73 143 L7 143 Z"


def sweep(k):
    """The flag down the left edge, its right side cut on a curve."""
    body = rect(0, 0, 90, 74, FLAG_BLUE) + rect(0, 80.6, 90, 17, FLAG_RED) + rect(0, 108, 90, 13, FLAG_RED) + rect(0, 132.6, 90, 12, FLAG_RED)
    body += "".join(star(x, y, 6.6, WHITE) for x, y in ((28, 19.4), (45.6, 19.4), (18.4, 32), (38.4, 32), (28, 46.4), (18, 60.6), (37, 60.6)))
    k.add(panel(k, body, SWEEP))


def halo_medal(k, name, x, y, s, w=30, h=27, r=17, cy=46, ribbon=None):
    """A medal with the white edge Kentucky prints between it and the flag."""
    m = hn.medal(name, x, y, s, ribbon) if name in hn.MEDALS or ribbon else ins.medal(name, x, y, s)
    k.add(g(rect(-w / 2 - 2.4, -2.4, w + 4.8, h + 3, WHITE, 1) + path(f"M{-w / 2 - 2.4} {h - 4} L{w / 2 + 2.4} {h - 4} L6 {h + 8} L-6 {h + 8} Z", WHITE) + circle(0, cy, r + 2.6, WHITE), x, y, s), m)


def words(k, body, y=127, size=11, w=None, x=150, fill=INK):
    k.over(lab(x, y, body, size, fill, w, OPT, "800"))


def flagged(design, tag=None, w=None, **kw):
    kw.setdefault("sx", (97, 284))
    """A plate on the flag sweep; the function under it adds the emblem."""
    def deco(fn):
        @plate(design, head=FLAG_RED, **kw)
        def paint(k):
            sweep(k)
            fn(k)
            if tag:
                words(k, tag, w=w)
        return paint
    return deco


def medal_plate(design, name, tag, tw, x=48, y=38, s=1.32, ribbon=None, bar=None, **kw):
    @flagged(design, None if bar else tag, tw)
    def fn(k):
        halo_medal(k, name, x, y, s, ribbon=ribbon, **kw)
        if bar:
            k.over(rect(82, 125, 136, 17, FLAG_BLUE), lab(150, 138.4, bar, 14.4, WHITE, 52, OPT, "800"))


medal_plate("Aerial Achievement Medal", "aerial_achievement", "AERIAL ACHIEVEMENT MEDAL", 132)
medal_plate("Air Force Cross", "af_cross", None, 0, x=46, y=36.6, s=1.36, w=25, bar="VALOR")
medal_plate("Air Medal", "air", "AIR MEDAL", 49, x=46, y=36, s=1.48, w=25, r=14)
medal_plate("Army Cross - Distinguished Service Cross", "dsc", None, 0, x=46, y=39.4, s=1.36, w=25, bar="VALOR")
medal_plate("Bronze Star Medal", "bronze_star", None, 0, x=44, y=39, s=1.5, w=27, r=16, cy=42)
medal_plate("Distinguished Flying Cross", "dfc", "DISTINGUISHED FLYING CROSS", 138, x=46, y=39, s=1.4, w=27, h=22, r=15)
medal_plate("Legion of Merit Medal", "legion_of_merit", "LEGION OF MERIT MEDAL", 143, x=44, y=40.4, s=1.36, w=24, r=17)
medal_plate("Silver Star Medal", "silver_star", None, 0, x=44, y=39, s=1.4, w=27, r=16, cy=42, bar="VALOR")
medal_plate("Navy Cross", "navy_cross", None, 0, x=46, y=38, s=1.36, w=29, bar="VALOR")


def seal_plate(design, kind, tag, w, x=48.6, y=74, r=39):
    @flagged(design, tag, w)
    def fn(k):
        k.add(circle(x, y, r + 3, WHITE))
        k.add(ins.seal(kind, x, y, r) if isinstance(kind, str) else g(kind(), x, y, r / 40))


seal_plate("Air Force Veteran", "air", "VETERAN", 42)
seal_plate("Army Veteran", "army", "VETERAN", 42)
seal_plate("Marine Veteran", "marine", "VETERAN", 42)
seal_plate("Navy Veteran", "navy", "VETERAN", 42)
seal_plate("Space Force", "space", "VETERAN", 42)
seal_plate("Coast Guard Academy", hn.uscga, "U.S. COAST GUARD ACADEMY", 141)
seal_plate("Merchant Marine Academy", hn.usmma, "U.S. MERCHANT MARINE ACADEMY", 168)


@flagged("Coast Guard Veteran", "VETERAN", 42)
def coast_guard(k):
    k.add(circle(48.6, 76, 34, WHITE), g(hn.crossed_anchors(), 48.6, 77, 1))


@flagged("Air Force Academy", "U.S. AIR FORCE ACADEMY", 121)
def air_academy(k):
    k.add(circle(48.6, 76, 42, WHITE), g(hn.usafa(), 48.6, 77))


@flagged("Military Academy", "U.S. MILITARY ACADEMY", 115)
def west_point(k):
    k.add(path("M8 44 L88 44 L88 82 L74 100 L49 113 L24 100 L10 84 Z", WHITE), g(hn.usma(), 49, 77, .92))


@flagged("Naval Academy", "U.S. NAVAL ACADEMY", 101)
def naval_academy(k):
    k.add(ellipse(48.6, 77, 32, 43, WHITE), g(hn.usna(), 48.6, 77, 1.03))


@flagged("Army Combat Action Badge", "ARMY COMBAT ACTION", 106)
def combat_action(k):
    from ok_art import cab
    k.add(ellipse(48.6, 75, 37, 21, WHITE), g(cab(), 48.6, 75, 1.02))


@flagged("Army Combat Infantry Badge", "ARMY COMBAT INFANTRYMAN", 136)
def combat_infantry(k):
    from ok_art import cib
    k.add(ellipse(48.6, 75, 38, 18, WHITE), g(cib(), 48.6, 75, 1.18))


# ------------------------------------------------------------------ Army units: the star band base

def unit(design, emblem, lines, x=48.6, y=75, s=1.0, back=None):
    @plate(design, head=WHITE)
    def fn(k):
        band_ = rect(0, 0, 300, 35, FLAG_BLUE) + rect(0, 115, 300, 40, FLAG_RED)
        band_ += "".join(star(a, b, 5.6, "#cfd6ea") for a, b in ((17, 13.6), (37, 13.6), (10.4, 27.6), (28, 27.6), (45, 27.6), (55, 13.6),
                                                                 (263, 13.6), (283, 13.6), (254, 27.6), (272, 27.6), (290, 27.6), (245, 13.6)))
        k.add(panel(k, band_), back or "", g(emblem(), x, y, s))
        for i, (body, w) in enumerate(lines):
            k.over(lab(150, (131 if len(lines) == 1 else 127.6 + i * 9.2), body, 8.8, WHITE, w, COOPER, "900"))


unit("101st Airborne Division (Air Assault)", hn.eagle_patch, (("101st Airborne Division", 100), ("(Air Assault)", 53)),
     back=path("M17 40 C38 31 65 31 86 40 L86 64 L81 64 L81 108 C81 114 62 114 53.6 124 L51 132 L48.4 124 C40 114 21 114 21 108 L21 64 L16 64 Z", WHITE), x=51, y=79)
unit("160th Special Operations Aviation Regiment", hn.winged_rider, (("160th Special Operations", 105), ("Aviation Regiment", 80)), x=50, y=75,
     back=rect(20.4, 32.4, 60, 70, WHITE, 1) + path("M10 78 L91 78 L91 108 C64 121 38 121 10 108 Z", WHITE))
unit("5th Special Forces Group (Airborne)", hn.flash, (("5th Special Forces Group (Airborne)", 154),), x=48.6, y=83,
     back=path("M13.6 39 L84 39 L84 98 C84 117 69 126 48.6 129 C28 126 13.6 117 13.6 98 Z", WHITE))
unit("Army Cadet Command", hn.cadet_command, (("U.S. Army Cadet Command", 115),), x=48, y=75,
     back=path("M14.4 38 C36 30.6 60 30.6 81.6 38 L81.6 113 C60 120.4 36 120.4 14.4 113 Z", WHITE))
unit("Army Human Resources Command", hn.pentagon_soldier, (("U.S. Army Human", 78), ("Resources Command", 90)), x=48.6, y=76,
     back=poly([(48.6, 31.4), (94, 65.6), (77.6, 117.4), (19.6, 117.4), (3.6, 65.6)], WHITE))
unit("Army Recruiting Command", hn.recruiting, (("U.S. Army Recruiting Command", 138),), x=48.6, y=78,
     back=circle(48.6, 82, 37, WHITE) + path("M6 52 C32 28 65 28 91 52 L80 76 L16 76 Z", WHITE))
unit("Army V Corps", hn.star_pentagon, (("U.S. Army V Corps", 78),), x=48.6, y=75, back=circle(48.6, 75, 42, WHITE))


# ------------------------------------------------------------------ Gold Star family

def gold_star(design, who):
    @flagged(design)
    def fn(k):
        k.add(star(48.4, 80, 46, WHITE, .42), star(48.4, 80, 40.4, INK, .4), star(48.4, 80, 35, "#c4a13a", .4))
        k.over(rect(78.6, 125.4, 143, 17.2, FLAG_RED, 1.2), lab(150, 137.4, "GOLD STAR " + who, 10, WHITE, 70 + 6.4 * len(who) - 9, OPT, "800"))


for design_, who_ in (("Gold Star Daughters", "DAUGHTER"), ("Gold Star Fathers", "FATHER"), ("Gold Star Mothers", "MOTHER"),
                      ("Gold Star Siblings", "SIBLING"), ("Gold Star Sons", "SON"), ("Gold Star Spouses", "SPOUSE")):
    gold_star(design_, who_)


# ------------------------------------------------------------------ single designs

@plate("Civil Air Patrol", "#b3e4f8", head="#1d3a70")
def civil_air(k):
    b = "#1d3a70"
    k.add(circle(51, 75, 40, b), circle(51, 75, 38.6, WHITE), circle(51, 75, 29, "#b3b9c2", stroke=b, sw=1.6),
          ins.arc_text("UNITED STATES AIR FORCE AUXILIARY", 31.6, 0, 6, b, span=214, family=SANS, weight="700", cx=51, cy=75),
          ins.arc_text("CIVIL AIR PATROL", 31.4, 180, 6, b, span=96, family=SANS, weight="700", inside=True, cx=51, cy=75))
    for i in range(12):
        a = math.radians(-90 + 30 * i + 15)
        k.add(star(round(51 + 24.4 * math.cos(a), 1), round(75 + 24.4 * math.sin(a), 1), 2, WHITE))
    k.add(g(ins.eagle_up("#e9edf2", "#4a5462", WHITE, "#d8b04a", shield=False), 51, 63.4, .42),
          path("M38 71 L64 71 L64 86 C64 93 57 96 51 100 C45 96 38 93 38 86 Z", b), circle(51, 83.6, 9.6, WHITE))
    for a in (0, 120, 240):
        k.add(g(path("M0 0 C-3 -3 -3 -7 0 -9 C3 -7 3 -3 0 0 Z", "#d8203a"), 51, 83.6, 1, rotate=a))
    words(k, "CIVIL AIR PATROL", 138, 14, 109, fill=b)


@plate("Congressional Medal of Honor")
def medal_of_honor(k):
    c = "#2fb0ee"
    k.add(panel(k, path("M7 12 L15 8 L33 48 L22 62 Z", c) + path("M76 7 L56 7 L40 48 L52 64 Z", c) + path("M56 7 L40 48 L46 56 L66 7 Z", "#1f9ade", .5)))
    k.add(poly([(25, 37), (51, 37), (54, 40), (54, 62), (49, 66), (26, 66), (21.6, 62), (21.6, 40)], "#2aa8ea", stroke="#1684c4", sw=.6))
    for x, y in ((38, 41), (32, 45), (44, 45), (27, 49.6), (38, 49.6), (49, 49.6), (32, 54), (44, 54), (27, 58.6), (38, 58.6), (49, 58.6), (32, 63), (44, 63)):
        k.add(star(x, y, 2, WHITE))
    k.add(g(ins.eagle_up("#b69a72", "#2a2018", "#d8c8a8", "#b69a72", shield=False), 38, 72.6, .28), rect(25, 80, 26, 4.4, "#cdb48c", stroke="#2a2018", sw=.6),
          text(38, 83.4, "VALOR", 3.4, "#2a2018", "800", OLDSERIF, ls=1))
    k.add(circle(38, 103, 15.6, "none", stroke="#1f8a80", sw=4), circle(38, 103, 15.6, "none", stroke="#0f3a36", sw=.5))
    k.add("".join(ellipse(round(38 + 15.6 * math.cos(math.radians(i * 20)), 1), round(103 + 15.6 * math.sin(math.radians(i * 20)), 1), 2.8, 1.6, "#3fc0b0", rotate=i * 20 + 60) for i in range(18)))
    k.add(star(38, 104, 20.6, "#cdb48c", .46, rot=90, stroke="#2a2018", sw=.8), circle(38, 104, 9, "#b69a72", stroke="#2a2018", sw=.8), circle(38, 104, 6, "#d8c8a8", stroke="#2a2018", sw=.5),
          path("M36 107.6 C34.6 104 36 100 39 100 C41 100.4 41.4 102 41 104 L42 105 L41 106 L40 109 Z", "#8a6c44"))
    k.over(lab(150, 140, "Medal of Honor", 14, INK, 92, "'Century Gothic',Futura,Optima," + SANS, "700", style="italic"))


@plate("Former Prisoner of War", head=FLAG_RED, decal_ink=FLAG_RED, ink=FLAG_RED)
def ex_pow(k):
    c = "#3ab8ea"
    k.add(path("M12 40 C24 42 38 42 47.6 38.6 C57 42 71 42 83 40 C84 62 80 88 47.6 105 C15 88 11 62 12 40 Z", "none", stroke=c, sw=2.4),
          rect(44.6, 52, 6, 38, c), path("M22 50 C30 47 40 52 47.6 47 C55 52 66 47 74 50 L74 53.4 C64 51 56 55.4 47.6 52 C39 55.4 31 51 22 53.4 Z", c),
          path("M47.6 86 L54 95 L47.6 102.6 L41.2 95 Z", c))
    for x in (28, 67.4):
        k.add(line(x, 51, x - 6.6, 64, c, 1), line(x, 51, x + 6.6, 64, c, 1), path(f"M{x - 8} 64 L{x + 8} 64 C{x + 6} 70 {x - 6} 70 {x - 8} 64 Z", "none", stroke=c, sw=1.4))
    for ch, x, y in (("A", 18.6, 55), ("X", 77, 55), ("P", 34.6, 82), ("W", 61.4, 82)):
        k.add(text(x, y, ch, 11, c, "900", "'Arial Black'," + SANS))
    k.add(ins.arc_text("NON SOLU MARMIS", 39.6, 180, 8, c, span=126, family=SANS, weight="500", inside=True, cx=47.6, cy=68))
    k.over(lab(150, 139.6, "FORMER P.O.W.", 17, FLAG_RED, 127, OPT, "800"))


@plate("National Guard", head=FLAG_RED, sx=(96, 284))
def national_guard(k):
    b = "#1d459c"
    for x, y in ((25.4, 43), (34.6, 39.4), (45, 38), (55.4, 39.4), (64.6, 43.6), (73, 50), (78.4, 58.6), (81.4, 68), (82.4, 78.6), (81, 89), (76.6, 98.4), (70.4, 107)):
        k.add(star(x, y - 5, 3.3, b))
    for x, y, s in ((23, 52, 1), (64.6, 70, .86)):
        k.add(g(path("M11 -17.6 L5.4 1 L5 7 L3.4 10 L-1 6.4 L-2.4 13.6 L-4 17 L-5.6 13.4 L-10 13 L-7 9.4 L-3.6 2.4 L-8 4 L-3 -4 L3 -6 Z", b) +
                path("M-6 13.6 C-5 18 -9 23 -15.6 30 C-13 22 -10 16 -6 13.6 Z", "#e8242a"), x, y, s))
    k.add(g(hn.minuteman(), 41, 76, .98), path("M16 117.4 L228 116 L228 117.4 Z", INK))
    k.over(lab(150, 137, "NATIONAL GUARD", 16, b, 150, "'Helvetica Neue'," + SANS, "800"))


@plate("Pearl Harbor Survivor", head="#e01f26", ink="#e01f26", decal_ink="#e01f26")
def pearl_harbor(k):
    for i, (w, x) in enumerate((("PEARL", 53), ("HARBOR", 69), ("SURVIVOR", 83))):
        k.add(lab(48.4, 58.6 + i * 21.8, w, 16, "#e01f26", x, OLDSERIF, "400"))


@plate("Purple Heart", head="#5b2d8e")
def purple_heart(k):
    p, y = "#5b2d8e", "#f6c30e"
    k.add(path("M32 36.6 L32 47 C32 55 42 56 45 65.6 L55 65.6 C58 56 68 55 68 47 L68 36.6 C62 33 38 33 32 36.6 Z", p), path("M28.6 38.4 L28.6 47 C29 51 32 53 36 56", "none", stroke=p, sw=1),
          path("M71.4 38.4 L71.4 47 C71 51 68 53 64 56", "none", stroke=p, sw=1), path("M41 66 L59 66 L58 77 L42 77 Z", y, stroke=p, sw=1),
          path("M43 69.6 L57 69.6 M43 73.4 L57 73.4", "none", stroke=p, sw=1.4), path("M46.6 66 L46.6 77 M53.4 66 L53.4 77", "none", stroke=p, sw=.7))
    h = "M0 13.6 C-2.6 6 -8 3.4 -12.4 4.6 C-19 6.4 -21.4 13 -20 20 C-17.6 31 -7 38 0 44.6 C7 38 17.6 31 20 20 C21.4 13 19 6.4 12.4 4.6 C8 3.4 2.6 6 0 13.6 Z"
    k.add(g(path(h, y), 50, 72.6, 1.06), g(path(h, p), 50, 78.6, .8),
          path("M45 109 C43 105 44 101 42.4 97 C40.6 91 44 85.4 50 85 C55.6 85 57.4 88.6 57 92 L58.4 96 L56.6 97 L56.6 101 L53 101.4 L54 109 Z", y),
          path("M44.6 90 C47 92 46 96 48 99 M48 88 C50 91 48.6 94 50.6 97 M46 102 L50 106 M53 93 L55 93", "none", stroke=p, sw=1))
    k.over(lab(150, 138, "COMBAT WOUNDED", 13.4, p, 144, "'Arial Black'," + SANS, "900"))


@plate("Woman Veteran", lambda k: k.lin([(0, "#cfdcec"), (.5, "#dfe6ee"), (1, "#e9e6e0")]), "#6a5fae", decal=True, edge="#eef2f6")
def woman_veteran(k):
    c, d = "#ccd0d6", "#aeb5bf"
    dome = path("M166 122 L166 60 C166 40 176 29 193 26 L193 20 L197 16 L201 20 L201 26 C216 29 226 40 226 60 L226 122 Z", c)
    dome += path("M166 60 C182 55 210 55 226 60 M168 52 C184 47 208 47 224 52 M163 63 L229 63 M160 88 L232 88 M160 92 L232 92", "none", stroke=d, sw=1.4)
    dome += "".join(rect(166 + i * 7.6, 65, 3, 22, "#e6e8ea") + line(170.4 + i * 7.6, 65, 170.4 + i * 7.6, 87, d, .8) for i in range(9))
    dome += "".join(path(f"M{196 + i * 6} 28 C{196 + i * 11} 38 {196 + i * 13} 48 {196 + i * 14} 56", "none", stroke=d, sw=.8) for i in (-2, -1, 0, 1, 2))
    dome += path("M104 122 L150 98 L300 70 L300 122 Z", "#d7d9db") + path("M150 98 L300 70 M150 102 L300 76", "none", stroke=d, sw=1.4)
    dome += "".join(line(158 + i * 12, 102 - i * 2, 158 + i * 12, 122, d, 2.2) for i in range(12))
    k.add(panel(k, g(dome, opacity=.62)))
    canton = rect(0, 0, 80, 64, "#2b3a86") + "".join(star(9.6 + c * 18.4 + (9.2 if r % 2 else 0), 12 + r * 7.6, 3.6, WHITE) for r in range(8) for c in range(4))
    stripes = "".join(rect(0, 64 + i * 9, 34, 4.6, "#e0343c") for i in range(6))
    k.add(panel(k, clip(k, sm("0,0! 62,0! 74,9 62,12 75,20 64,24 76,32 62,36 70,42 50,52 40,66 0,70!"), g(canton, rotate=-6))), panel(k, g(stripes, 0, 12, 1, rotate=-14)))
    k.add(panel(k, "".join(blob(f"58,{y} 70,{y - 2} 80,{y - 1} 72,{y + 1} 78,{y + 3} 60,{y + 4}", "#f0a6a8", opacity=.75) for y in (52, 57, 68, 73))))
    k.add(panel(k, path("M0 124 L300 124 L300 150 L0 150 Z", "#0e1a4a")))
    k.add(panel(k, blob("17.4,46! 17.4,36 19,31 26,28 38,25.8 50,25 58,26.4 61.6,30.4 63,36 64.4,39.4! 72,41.6 78,44 77.4,46 72,47.6 65,47.8! 64.6,52! 66,54 69.8,61 66.6,63.6! 68,66.6 66.6,68.4 67.4,71 "
                                "65,73.6 65.6,77 63,79 54,78.4 51,83! 54.4,86 54,90.4! 56,91 57,97! 63,106 74,125! 26,125! 21,100 24,82! 25.2,74.6! 29,74 29,70 25.4,65.4! 24,67.6 17,68.6 12,64 9,59 10,52 13.6,47", "#0b0b10")))
    for i in range(5):
        k.add(panel(k, g(blob("0,-3 -9,-10 -9.6,-22 0,-28 9.6,-22 9,-10", "#7a72c4", stroke="#5a529c", sw=.7) + pen("0,-5 0,-16", "#e4e2f6", 1.1) + pen("0,-14 -4,-22", "#a7a1da", .6) + pen("0,-14 4,-22", "#a7a1da", .6), 17.6, 115.6, 1, rotate=i * 72 + 8)))
    k.add(circle(17.6, 115.6, 5, "#e6de3a"), circle(17.6, 115.6, 2.3, "#2e3a1a"),
          pen("31,104 33,109 37,112.6 39.6,109 39,104", "#8d9096", .9))
    for x, y, r, h in ((34, 121, 14, 0), (38, 121.6, -14, 1)):
        k.add(g(rect(-6.4, -9.8, 12.8, 20, "#b9bcc0", 5.8, stroke="#5c6066", sw=.8) + (path("M0 6.4 C-6 1.4 -3.4 -3 0 -.6 C3.4 -3 6 1.4 0 6.4 Z", "#3fae49") if h else ""), x, y, 1, rotate=r))
    k.add(ky_shape(232.6, 11, 55, "#6a5fae"), text(271, 20.6, "She", 6, "#4caf50", "800", SANS), text(266, 27.6, "Served", 6, "#4caf50", "800", SANS))
    k.over(lab(150, 137.6, "WOMAN VETERAN", 15, WHITE, 128, SANS, "800"), star(78, 132.4, 5, "#8a7fd0"), star(222, 132.4, 5, "#8a7fd0"))
