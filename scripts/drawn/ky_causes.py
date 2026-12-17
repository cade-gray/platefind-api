"""Kentucky's Special License Plates, second half of the KYTC list (Kentucky
CASA Network to Zeta Phi Beta). Frame and helpers are in `ky.py`."""

import math

from kit import SLAB, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
import shapes as sh
from ky import INK, NAVY, band, frame, ky, ky_map, num, seal, shield, stacked, tag


@ky("Kentucky CASA Network")
def casa(k):
    frame(k, "#1f45a8", "#ffffff", holes="dot")
    k.add(g(sh.heart("#e8322a", "#1f45a8"), 18, 36, .55, sy=.45), circle(42, 62, 5, "#ffffff"),
          path("M28 70 L42 74 L56 66 L50 76 L56 96 L50 96 L44 82 L38 98 L32 98 L38 78 Z", "#ffffff"),
          text(42, 116, "CASA", 15, "#ffffff", "400", SANS, ls=3))
    num(k, "#ffffff", 186, chars="FTR444")  # the hashed serial spelled a slur
    tag(k, "ADVOCATES FOR KIDS", "#ffffff", 11.5, SANS, "800", y=136, x=150)


@ky("Kentucky Cattlemen's Foundation")
def cattlemen(k):
    k.face = k.lin([(0, "#5aa8b0"), (.5, "#d8e8c8"), (.8, "#f2c860"), (1, "#3a2a10")])
    k.add(path("M0 150 L0 130 C60 124 200 128 300 124 L300 150 Z", "#1c1a0a"),
          "".join(line(x, 132, x + (x % 5) - 2, 118 - x % 9, "#1c1a0a", 1) for x in range(0, 300, 3)),
          path("M4 40 C20 30 60 32 74 40 C80 46 84 56 88 66 L96 92 C98 100 92 104 88 98 L80 76 L76 130 L70 130 L68 88 "
               "L40 90 L38 130 L32 130 L30 90 C20 88 12 80 10 70 L4 130 L0 130 L0 44 Z", "#121212"))
    frame(k, k.face, "#1aa0a8", holes="dot")
    num(k, "#ffffff", 196, stroke="#1c1a0a", sw=.5)
    tag(k, "KENTUCKY CATTLEMEN’S FOUNDATION", "#f2c860", 10, CONDENSED, "800", y=139)


@ky("Kentucky Colonel")
def colonel(k):
    frame(k, k.lin([(0, "#7a7672"), (.45, "#ece8e0"), (1, "#c8a868")]), INK, holes="dot")
    k.add(seal(36, 72, 28, "#1a2a5a", "#e8d8a8", inner=circle(36, 72, 12, "#c8a868") + rect(31, 62, 10, 20, "#1a2a5a"), dots="#e8d8a8"))
    num(k, INK, 186)
    k.over(rect(78, 129, 44, 3, "#3a3a3a"), rect(178, 129, 44, 3, "#3a3a3a"),
           text(100, 131, "EST. EIGHTEEN", 2.6, "#e8e8e8", "700", SANS), text(200, 131, "THIRTEEN", 2.6, "#e8e8e8", "700", SANS))
    tag(k, "COLONEL", "#ffffff", 13, SANS, "700", y=134, ls=1, stroke="#7a6a3a", sw=.3)


@ky("Kentucky Dental Association")
def dental(k):
    frame(k, k.lin([(0, "#9ac4e4"), (.3, "#ffffff"), (1, "#ffffff")], x2=1, y2=0))
    for cx, cy, skin, hair in ((30, 40, "#f6dcc8", "#d82a2a"), (52, 60, "#8a4a24", "#141414"), (26, 80, "#f2cfa8", "#141414"), (46, 100, "#c87a3a", "#d82a2a")):
        k.add(circle(cx, cy, 11, skin, stroke="#141414", sw=1), path(f"M{cx - 11} {cy - 2} C{cx - 10} {cy - 14} {cx + 10} {cy - 14} {cx + 11} {cy - 2} C{cx + 4} {cy - 8} {cx - 4} {cy - 8} {cx - 11} {cy - 2} Z", hair),
              path(f"M{cx - 5} {cy + 3} C{cx - 2} {cy + 7} {cx + 2} {cy + 7} {cx + 5} {cy + 3}", "#ffffff", stroke="#141414", sw=.8),
              circle(cx - 4, cy - 1, 1, "#141414"), circle(cx + 4, cy - 1, 1, "#141414"))
    num(k, INK, 186)
    tag(k, "A Lifetime of Oral Health", INK, 13, BRUSH, "400", y=134, x=160)


@ky("Kentucky League of Cities")
def klc(k):
    frame(k, k.lin([(0, "#1a5a7a"), (1, "#0e3a52")]), "#ffffff", holes="dot")
    for x in range(10, 300, 18):
        k.add(rect(x, 60 + (x * 7) % 40, 12, 80, "none", stroke="#3a8ab0", sw=.5, opacity=.7))
    k.add(path("M42 40 C26 40 18 56 26 70 L42 98 L58 70 C66 56 58 40 42 40 Z M42 50 C50 50 52 62 42 66 C34 62 34 50 42 50 Z", "#0b2a44", stroke="#2fa8d8", sw=2),
          path("M42 98 C70 112 110 112 150 128", "none", stroke="#0b2a44", sw=8), path("M42 98 C70 112 110 112 150 128", "none", stroke="#2fa8d8", sw=.8),
          g(ky_map("#ffffff"), 238, 16, .14), text(274, 21, "Kentucky", 3.6, "#ffffff", "700", SANS), text(274, 25, "League", 3.6, "#ffffff", "700", SANS),
          text(274, 29, "of Cities", 3.6, "#ffffff", "700", SANS))
    num(k, "#ffffff", 196)
    tag(k, "CITIES DRIVE KENTUCKY", "#ffffff", 10.5, SANS, "800", y=137)


@ky("Kentucky Library Association")
def library(k):
    frame(k, k.lin([(0, "#4a8ad0"), (.6, "#3a6ab8"), (1, "#4a3a8a")], x2=1, y2=1), "#ffffff", holes="dot")
    k.add(path("M0 50 C20 46 40 56 64 92 L60 130 C40 110 20 104 0 102 Z", "#f2a04a"),
          path("M0 58 C16 56 30 62 48 82", "none", stroke="#c8701e", sw=1), path("M0 66 C16 64 28 72 44 90", "none", stroke="#c8701e", sw=1),
          text(4, 98, "READ", 24, "#a8481e", "700", SERIF, "start", rotate=18))
    num(k, "#ffffff", 190)
    tag(k, "Support Kentucky’s Libraries", "#ffffff", 13, OLDSERIF, "400", style="italic", x=150)


@ky("Kentucky Nurses Foundation")
def nurses(k):
    frame(k, "#ffffff", "#1f3a9a")
    k.add(circle(34, 66, 28, "#4a4a4a"), rect(6, 64, 56, 10, "#ffffff"),
          stacked(34, 46, ("There", "is no", "Healthcare", "without"), 4.6, "#ffffff", SANS, "700"),
          text(34, 72, "NUrSes", 7.5, "#1f3a9a", "900", SANS), text(36, 84, "KENTUCKY", 4.6, "#ffffff", "700", SANS))
    num(k, "#1f3a9a", 184)
    tag(k, "HONOR KENTUCKY NURSES", "#1f3a9a", 9, SANS, "900", y=136, x=150)


@ky("Kentucky Professional Fire Fighter")
def pro_fire(k):
    frame(k)
    k.add(g(sh.maltese_cross("#d82a2a", "#f2c230"), 12, 46, 1.05), circle(41, 75, 12, "#ffffff", stroke="#141414", sw=.8),
          text(41, 79, "IAFF", 7, "#141414", "900", SERIF))
    num(k, INK, 184)
    tag(k, "KENTUCKY PROFESSIONAL FIRE FIGHTER", INK, 7.2, SANS, "700", y=136, x=150)


@ky("Kentucky Sportsmen")
def sportsmen(k):
    frame(k, k.lin([(0, "#ffffff"), (.6, "#f6f2ee"), (1, "#e0c8b8")]), "#8a4a24")
    k.add(g(sh.deer_head("#9a6a3a", "#e8dcc0"), 6, 30, 1.0), shield(254, 32, 24, 30, "#ffffff", "#3a3a3a", 1))
    num(k, "#5a3a1a", 186)
    tag(k, "League of KY Sportsmen", "#8a5a2a", 15, CONDENSED, "800", y=138, x=150)


@ky("Kentucky Teamsters")
def teamsters(k):
    frame(k, "#0b0b0b", "#f2c230", holes="dot")
    k.add(circle(40, 88, 24, "#f2c230"), circle(40, 88, 20, "#141414"), circle(40, 88, 6, "#ffffff"),
          "".join(line(40 + 6 * math.cos(math.radians(a)), 88 + 6 * math.sin(math.radians(a)),
                       40 + 18 * math.cos(math.radians(a)), 88 + 18 * math.sin(math.radians(a)), "#ffffff", 2.4) for a in range(0, 360, 45)),
          path("M14 64 C14 48 22 40 30 38 L36 48 L30 66 Z", "#ffffff", stroke="#141414", sw=.8),
          path("M66 64 C66 48 58 40 50 38 L44 48 L50 66 Z", "#ffffff", stroke="#141414", sw=.8))
    num(k, "#ffffff", 190)
    tag(k, "TEAMSTERS", "#f2c230", 21, SANS, "900", y=141, ls=2)


@ky("Kentucky Trucking")
def trucking(k):
    frame(k, "#0b0b0b", "#ffffff", holes="dot")
    for i, c in enumerate(("#e8e8e8", "#a8a8a8", "#d02a2a", "#1f3a8a", "#2a2a2a")):
        k.add(path(f"M0 {104 + i * 4} C80 {60 + i * 4} 140 {150 + i * 4} 300 {64 + i * 4}", "none", stroke=c, sw=3.6, opacity=.85))
    num(k, "#ffffff", 176, 92)
    tag(k, "Nothing Without Trucking", "#ffffff", 12.5, CONDENSED, "700", y=139)


@ky("Law Enforcement Memorial")
def le_memorial(k):
    frame(k, "#c8e6f6", INK)
    k.add(path("M14 46 L54 38 L60 72 C54 92 36 102 26 104 C18 90 10 70 14 46 Z", "#1f4aa8"),
          path("M22 110 C40 90 60 66 80 48", "none", stroke="#1f6a2a", sw=2), path("M40 92 C34 86 30 88 30 94 C36 96 40 94 40 92 Z", "#2f8a3a"),
          path("M78 40 C74 30 84 26 88 32 C92 28 98 34 94 40 C92 46 82 48 78 40 Z", "#d82a2a"))
    num(k, INK, 186)
    tag(k, "REMEMBERING FALLEN OFFICERS", INK, 10.5, CONDENSED, "800", y=137, x=156)


@ky("Lexington Sporting Club")
def lex_sporting(k):
    frame(k, "#0b0b0b", "#2fd06a", holes="dot")
    k.add(shield(14, 36, 50, 66, "none", "#1fa04a", 2),
          text(39, 50, "LEXINGTON", 7.5, "#1fa04a", "700", CONDENSED),
          path("M30 60 C38 54 48 58 46 68 C54 72 52 84 44 86 C46 92 40 96 34 92 C28 88 32 80 28 74 C24 68 26 62 30 60 Z", "#1fa04a"),
          text(32, 98, "S", 5, "#1fa04a", "700", SANS), text(46, 98, "C", 5, "#1fa04a", "700", SANS))
    num(k, "#ffffff", 190)
    k.over(text(150, 130, "LEXINGTON SPORTING CLUB", 10.5, "#1fa04a", "700", CONDENSED),
           text(150, 137, "KENTUCKY’S SOCCER CLUB", 6.5, "#1fa04a", "700", CONDENSED))


@ky("Linemen")
def linemen(k):
    k.face = k.lin([(0, "#ffffff"), (.3, "#b8d0ec"), (1, "#7aa4d8")], x2=1, y2=0)
    k.add(rect(30, 0, 14, 150, "#141414"), rect(0, 20, 84, 4, "#141414"), line(0, 34, 300, 26, "#141414", .8), line(0, 40, 300, 34, "#141414", .6),
          path("M12 50 C16 44 24 46 24 54 L30 58 L26 76 L18 96 L12 94 L16 72 L8 66 Z", "#141414"), circle(17, 46, 4, "#141414"),
          path("M50 90 C54 84 62 86 62 94 L58 110 L66 128 L60 130 L50 112 L44 104 Z", "#141414"), circle(56, 86, 4, "#141414"))
    frame(k, k.face, "#f4f6fa", stroke="#3a4a6a", sw=.6)
    num(k, "#1a2a4a", 188)
    tag(k, "Power For Your Community", INK, 12, OLDSERIF, "700", y=137, x=156)


@ky("Louisville Zoo")
def zoo(k):
    frame(k, k.lin([(0, "#6aa8e0"), (.5, "#a8d0f0"), (1, "#e8f4fc")], x2=1, y2=0), "#f6f8fa", stroke="#3a5a7a", sw=.6)
    k.add(path("M0 150 L0 40 C10 26 30 22 44 30 C50 26 58 28 58 36 C64 40 68 48 66 56 L74 64 C76 70 70 74 64 72 C60 80 58 100 66 150 Z", "#f2f0ea"),
          circle(54, 48, 2, "#141414"), ellipse(72, 66, 3, 2.4, "#141414"), path("M44 30 C44 24 50 22 52 28", "none", stroke="#c8c4bc", sw=1.4))
    num(k, NAVY, 190)
    tag(k, "GO WILD! SUPPORT OUR ZOO", "#ffffff", 10, SLAB, "700", y=136, x=150, ls=1.2, stroke="#2a3a4a", sw=.3)



@ky("Masonic Order")
def masonic(k):
    k.face = k.lin([(0, "#a8c0e0"), (.6, "#e6eef8"), (1, "#ffffff")])
    for a in range(-60, 60, 12):
        k.add(path(f"M300 20 L{300 - 300 * math.cos(math.radians(a))} {20 + 120 * math.sin(math.radians(a))} L{300 - 300 * math.cos(math.radians(a + 5))} {20 + 120 * math.sin(math.radians(a + 5))} Z", "#ffffff", .35))
    k.add(ellipse(240, 120, 70, 18, "#ffffff", .9), ellipse(60, 132, 70, 14, "#ffffff", .9))
    frame(k, k.face, "#1f4a8a")
    k.add(g(sh.square_compass("#f2c230"), 14, 50, 1.4))
    num(k, "#1f4a8a", 190)
    tag(k, "MAKING GOOD MEN BETTER", "#1f4a8a", 11, SANS, "900", y=137, x=156)


@ky("Mental Health Awareness")
def mental_health(k):
    frame(k, "#3a7a3a", "#ffffff", holes="dot")
    k.add(line(14, 120, 22, 54, "#a8a8a0", 1.6), path("M22 54 C34 48 46 62 60 56 C70 52 80 60 84 64 L80 96 C70 88 60 96 48 92 C36 88 28 90 16 90 Z", "#1f9a3a"),
          path("M50 60 C62 56 72 60 84 64 L80 96 C72 90 64 92 56 92 Z", "#f2e02a"))
    num(k, "#ffffff", 190)
    tag(k, "MENTAL HEALTH AWARENESS", "#f2e02a", 12, CONDENSED, "700", y=139, x=150, style=None)


@ky("Never Alone Nick")
def never_alone(k):
    frame(k, k.lin([(0, "#0b0b18"), (.6, "#24183e"), (1, "#3a1f6a")]), "#ffffff", holes="dot")
    k.add(circle(42, 64, 28, "#ffffff"), circle(42, 64, 24, "#141414"),
          path("M22 70 L32 56 L38 62 L46 50 L62 70 Z", "#ffffff"), path("M32 56 L34 62 M46 50 L48 58", "none", stroke="#7a5ab8", sw=1),
          text(42, 80, "NICK RUCKER", 4, "#ffffff", "900", SANS), text(42, 85, "FOUNDATION", 4, "#ffffff", "900", SANS),
          text(42, 42, "NEVER ALONE", 4.6, "#141414", "900", SANS),
          text(42, 102, "STIGMA KILLS", 5.6, "#ffffff", "700", OLDSERIF, style="italic"), text(42, 108, "SILENCE IS DEADLY", 5.6, "#ffffff", "700", OLDSERIF, style="italic"))
    num(k, "#ffffff", 190, chars="WRN176")  # the hashed serial read as another school's letters
    tag(k, "FENTANYL CHANGES EVERYTHING", "#ffffff", 9.5, OLDSERIF, "700", y=136, x=164, style="italic")


@ky("Norton Children's Hospital")
def norton(k):
    frame(k, k.lin([(0, "#ffffff"), (.5, "#fff4ea"), (1, "#f8a050")]), "#1f5ab8")
    for i, c in enumerate(("#e8322a", "#f2c230", "#2fa8d8", "#3aa84a", "#f27a1e", "#1f5ab8")):
        k.add(path(f"M{36 + (i - 2.5) * 7} 46 C{36 + (i - 2.5) * 9} 70 {36 + (i - 2.5) * 6} 100 36 124", "none", stroke=c, sw=7))
    k.add(path("M36 42 C80 42 80 122 36 122 C-8 122 -8 42 36 42 Z", "none", stroke="#141414", sw=1), path("M28 120 L44 120 L42 132 L30 132 Z", "#8a5a2a"),
          text(30, 76, "Just", 12, "#e8322a", "900", BRUSH, rotate=-20), text(40, 96, "for Kids", 10, "#e8322a", "900", BRUSH, rotate=-20))
    num(k, "#1f5ab8", 190)
    k.over(text(184, 129, "Norton Children’s Hospital", 9.5, INK, "600", SANS),
           text(184, 135, "Supported by the Children’s Hospital Foundation", 3.8, INK, "400", SANS))


@ky("Off-Highway Vehicles for Kentucky")
def ohv(k):
    frame(k, k.lin([(0, "#0b0b0b"), (.5, "#3a3a3a"), (1, "#a8a8a8")], x2=1, y2=0), "#f2a52a", holes="dot")
    for i in range(16):
        k.add(path(f"M{i * 20 - 10} 0 L{i * 20 + 4} 150", "none", stroke="#141414", sw=5, opacity=.5))
    k.add(g(ky_map("#f2a52a"), 4, 64, .8))
    num(k, "#ffffff", 190, 92, stroke="#141414", sw=.6)
    k.over(text(150, 136, "OHV4KY", 22, "#f2a52a", "900", SANS), text(150, 142, "OFF-HIGHWAY VEHICLES FOR KENTUCKY", 4, "#f2a52a", "800", SANS))


@ky("Omega Psi Phi Fraternity")
def omega(k):
    frame(k, k.lin([(0, "#6a3aa8"), (.45, "#a08a8a"), (.6, "#e8d08a"), (1, "#c8a84a")], x2=1, y2=0), INK, holes="ring")
    k.add(path("M8 40 L76 108 M76 40 L8 108", "none", stroke="#141414", sw=1.6),
          circle(42, 74, 22, "none", stroke="#2a6a2a", sw=3), shield(30, 58, 24, 30, "#f2c230", "#6a3aa8", 1.6),
          text(42, 76, "ΩΨΦ", 6, "#6a3aa8", "800", SERIF), circle(42, 46, 5, "#6a3aa8"))
    num(k, "#3a2a6a", 186)
    k.over(text(160, 128, "Omega Psi Phi Fraternity, Inc.", 10, "#6a3aa8", "400", SANS),
           text(150, 136, "Friendship Is Essential to the Soul", 6.4, "#6a3aa8", "400", SANS))


@ky("Operation Lifesaver")
def lifesaver(k):
    frame(k, k.lin([(0, "#e8f0e0"), (.4, "#ffffff"), (1, "#ffffff")], x2=1, y2=0))
    k.add(path("M0 56 L70 56 L60 116 L0 116 Z", "#7aa86a"), rect(2, 76, 60, 24, "#d82a2a"), rect(2, 76, 60, 6, "#3a3a3a"),
          "".join(rect(6 + i * 12, 86, 7, 6, "#f2e8c8") for i in range(5)), rect(0, 104, 72, 4, "#8a8a8a"),
          line(14, 14, 24, 32, "#141414", 2.2), line(24, 14, 14, 32, "#141414", 2.2), circle(19, 38, 3, "#d82a2a"),
          text(19, 46, "OPERATION", 4, "#d82a2a", "900", SANS), text(19, 51, "LIFESAVER", 4, "#d82a2a", "900", SANS))
    band(k, "#f6d52a", 124, 18, 6, 248)
    num(k, INK, 190)
    tag(k, "See Tracks? THINK TRAIN!", INK, 13, CONDENSED, "800", y=138, x=130)


@ky("Parkinson's Awareness")
def parkinsons(k):
    frame(k)
    k.add(text(30, 22, "NATIONAL", 4, "#3a3a3a", "800", SANS), text(30, 28, "PARKINSONS", 5, "#d82a2a", "900", SANS), text(30, 33, "INSTITUTE", 4, "#3a3a3a", "800", SANS),
          path("M16 50 C14 64 20 80 32 84 C44 80 50 64 48 50 L40 58 L32 44 L24 58 Z", "#d81a3a"),
          circle(32, 118, 9, "#ffffff", stroke="#d81a3a", sw=1), path("M27 114 L30 120 L32 112 L34 120 L37 114 C37 122 27 122 27 114 Z", "#d81a3a"))
    num(k, INK, 184)
    k.over(text(160, 128, "Parkinson’s Awareness", 12.5, INK, "900", SANS),
           text(160, 135, "Fighting Back Against Parkinson’s • Red Tulip for Parkinson’s", 3.8, INK, "600", SANS))


@ky("Phi Beta Sigma")
def phi_beta_sigma(k):
    frame(k, "#1f45a0", "#ffffff", holes="dot")
    k.add(sh.sun_rays(40, 46, 10, 22, "#ffffff", 200, 340, 9, 1),
          path("M20 46 C30 36 50 36 60 46 L54 50 C46 44 34 44 26 50 Z", "#ffffff"),
          shield(22, 54, 36, 42, "#ffffff", "#1f45a0", 1.4), path("M24 58 L56 92", "none", stroke="#1f45a0", sw=5),
          path("M14 98 C28 108 52 108 66 98 L66 104 C52 114 28 114 14 104 Z", "#ffffff"), text(40, 106, "ΦΒΣ", 6, "#1f45a0", "800", SERIF))
    num(k, "#ffffff", 188)
    k.over(text(176, 128, "PHI BETA SIGMA FRATERNITY, INC.", 8.6, "#ffffff", "800", SANS),
           text(176, 136, "BROTHERHOOD | SCHOLARSHIP | SERVICE", 6, "#ffffff", "800", CONDENSED, style="italic"))


@ky("POW-MIA")
def pow_mia(k):
    frame(k, "#0b0b0b", "#ffffff", holes="dot")
    k.add(path("M6 30 L80 30 L80 100 C80 112 60 118 43 124 C26 118 6 112 6 100 Z", "#ffffff"),
          path("M9 33 L77 33 L77 100 C77 110 58 115 43 121 C28 115 9 110 9 100 Z", "#0b0b0b"),
          text(43, 47, "POW★MIA", 12, "#ffffff", "400", CONDENSED),
          path("M30 102 C24 92 26 72 36 62 C42 56 54 58 58 66 L56 72 L60 76 L56 78 C58 86 56 94 48 98 L52 106 Z", "#ffffff"),
          rect(14, 64, 4, 24, "#ffffff"), path("M16 64 L22 58 M16 74 L22 68 M16 84 L22 78", "none", stroke="#ffffff", sw=1),
          text(43, 116, "YOU ARE NOT FORGOTTEN", 4.4, "#ffffff", "800", SANS))
    num(k, "#ffffff", 190)
    tag(k, "NEVER FORGOTTEN", "#ffffff", 13, OLDSERIF, "700", y=136, x=158, ls=1)


@ky("Promote Peace")
def promote_peace(k):
    k.face = k.lin([(0, "#3a5a7a"), (.25, "#e8a85a"), (.45, "#f6e6c8"), (.7, "#7ab8d8"), (1, "#2a4a6a")])
    k.add(path("M0 76 C30 70 60 74 90 80 L90 150 L0 150 Z", "#2a3a4a", .6), path("M0 70 L36 70 L40 64 L46 70 L60 70", "none", stroke="#141414", sw=1.6),
          rect(140, 36, 160, 70, "#4ab4e0", .85), "".join(line(0, 80 + i * 6, 300, 80 + i * 6, "#f2c88a", .5, .5) for i in range(10)))
    frame(k, k.face, "#f4f6f8", stroke="#2a4a6a", sw=.6)
    num(k, "#ffffff", 190, stroke="#1a2a3a", sw=.5)
    tag(k, "PROMOTING PEACE", "#ffffff", 13, SANS, "500", y=136, style="italic", ls=1)


@ky("Quail Unlimited")
def quail(k):
    frame(k, k.lin([(0, "#3a4a2a"), (.6, "#7a8a5a"), (1, "#8a9a6a")], x2=1, y2=0), "#ffffff", holes="dot")
    for x, y, s in ((10, 40, 1.0), (40, 80, .9)):
        k.add(g(path("M10 44 C2 34 4 16 18 10 C24 6 32 8 34 14 L40 16 L34 20 C38 30 36 44 26 50 Z", "#7a5a3a") +
                path("M14 22 C20 18 28 18 32 22", "none", stroke="#ffffff", sw=1.2) + circle(28, 14, 1.4, "#141414") +
                "".join(circle(14 + (i * 5) % 16, 28 + (i * 7) % 18, 1.4, "#e8e0c8") for i in range(9)), x, y, s))
    k.add(circle(250, 24, 7, "#e8a03a"), text(264, 20, "KENTUCKY", 2.8, "#e8e8e8", "700", SANS, "start"),
          text(264, 26, "QUAIL", 6, "#e8e8e8", "700", SERIF, "start"), text(264, 30, "PROJECT", 2.8, "#e8e8e8", "700", SANS, "start"))
    num(k, "#ffffff", 190)
    tag(k, "Promoting Wildlife", "#f2d86a", 16, BRUSH, "400", y=139)


@ky("Red River Gorge")
def red_river(k):
    k.face = k.lin([(0, "#3a7ac8"), (.4, "#d8e8f0"), (1, "#f0f4f6")])
    k.add(path("M0 150 L0 70 C10 50 30 40 50 44 C70 46 86 60 90 80 L80 80 C78 66 66 56 50 56 C34 56 22 68 22 90 L22 150 Z", "#b8743a"),
          path("M0 150 L0 104 C30 96 70 100 110 116 L140 150 Z", "#8a5a2a"), path("M0 110 C20 100 60 106 100 120", "none", stroke="#3a7a3a", sw=6, opacity=.8),
          ellipse(200, 80, 80, 12, "#ffffff", .8))
    frame(k, k.face, "#ffffff", stroke="#2a4a6a", sw=.6)
    num(k, NAVY, 196)
    tag(k, "RED RIVER GORGE", "#ffffff", 15, CONDENSED, "800", y=139, x=150, stroke="#3a2a1a", sw=.8)


@ky("ROCK Cares")
def rock_cares(k):
    k.face = "#ffffff"
    k.add(path("M0 0 L100 0 C80 20 70 30 60 40 C40 60 20 80 0 120 Z", "#3a4a8a", .85),
          path("M0 90 C20 70 40 70 70 120 L60 150 L0 150 Z", "#d02a2a", .8), path("M240 0 L300 0 L300 80 C280 40 260 20 240 0 Z", "#d02a2a", .5))
    for x, y in ((10, 10), (30, 26), (12, 40), (50, 12)):
        k.add(star(x, y, 5, "#ffffff"))
    frame(k, k.face, "#1f3a8a", x=158)
    k.add(path("M48 56 C40 64 42 76 48 82 C54 76 56 64 48 56 Z", "#d02a2a"), path("M48 62 C44 68 46 74 48 76", "none", stroke="#ffffff", sw=1),
          text(38, 100, "ROCK", 14, "#d02a2a", "700", OLDSERIF), text(46, 110, "Cares", 10, "#1f3a8a", "400", SCRIPT))
    num(k, "#1f3a8a", 190)
    tag(k, "IN GOD WE TRUST", "#1f3a8a", 13, OLDSERIF, "700", y=139, x=150)


@ky("Ryder Cup")
def ryder_cup(k):
    k.face = k.lin([(0, "#ffffff"), (.4, "#e4ecf6"), (1, "#7a9ac8")], x2=1, y2=1)
    k.add(ellipse(38, 74, 42, 72, "#f4f4f4"), "".join(circle(10 + (i * 13) % 60, 20 + (i * 17) % 110, 2, "#dadada") for i in range(30)),
          path("M28 54 L48 54 C48 66 44 70 40 72 L40 84 L46 88 L30 88 L36 84 L36 72 C32 70 28 66 28 54 Z", "#d8a82a"),
          text(38, 46, "RYDER CUP", 7.6, "#1f3a8a", "800", SERIF), text(38, 100, "VALHALLA", 5, "#1f3a8a", "800", SERIF),
          text(38, 112, "2008", 8, "#1f3a8a", "800", SERIF), rect(14, 58, 10, 7, "#d02a2a"), rect(52, 58, 10, 7, "#1f3a8a"))
    frame(k, k.face, INK)
    num(k, NAVY, 190)
    k.over(circle(118, 133, 6, "#d8a82a"), text(118, 135, "PGA", 3.6, "#141414", "800", SANS),
           text(180, 136, "A PGA OF AMERICA EVENT", 6.4, "#ffffff", "700", SERIF))


@ky("Saint Xavier High School")
def saint_x(k):
    frame(k)
    k.add(path("M16 50 C16 40 30 36 44 38 C58 36 72 40 72 50 L70 74 C66 88 56 96 44 100 C32 96 22 88 18 74 Z", "#c8a82a"),
          path("M24 60 L36 66 L28 70 Z M64 60 L52 66 L60 70 Z", "#1f6a3a"), path("M34 82 L44 92 L54 82 L50 78 L44 84 L38 78 Z", "#1f6a3a"),
          "".join(line(18 + i * 7, 46, 22 + i * 6, 58, "#1f6a3a", 1.2) for i in range(8)))
    num(k, "#1f6a3a", 184)
    k.over(text(170, 132, "Saint Xavier", 16, "#3a8a4a", "400", OLDSERIF), text(170, 138, "HIGH SCHOOL", 3.6, "#3a8a4a", "700", SANS, ls=1))


@ky("Shaker Village")
def shaker(k):
    frame(k, "#ffffff", "#1f3a1f")
    k.add(rect(12, 34, 34, 40, "#ffffff", stroke="#1f3a1f", sw=1),
          "".join(circle(18 + (i % 4) * 7, 40 + (i // 4) * 8, 2.4, "#d02a2a" if i % 3 else "#3a8a3a") for i in range(16)),
          text(29, 86, "SHAKER", 10, "#1f3a1f", "700", CONDENSED), text(29, 98, "VILLAGE", 10, "#1f3a1f", "700", CONDENSED),
          text(29, 104, "of Pleasant Hill", 3.4, "#1f3a1f", "400", SCRIPT))
    for x, w, h in ((80, 30, 30), (120, 16, 40), (140, 40, 34), (186, 30, 46), (220, 34, 38), (262, 24, 26)):
        k.add(rect(x, 112 - h, w, h, "#b8bcb8"), poly([(x - 2, 112 - h), (x + w / 2, 104 - h), (x + w + 2, 112 - h)], "#b8bcb8"))
    band(k, "#1f3a1f", 114, 28, 6, 288)
    num(k, "#1f3a1f", 186, 82, 30)
    tag(k, "shakervillageky.org", "#ffffff", 14, SANS, "700", y=134, x=150)


@ky("Share The Road")
def share_road(k):
    frame(k, k.lin([(0, "#a8d8f0"), (.5, "#e8f4fa"), (1, "#ffffff")]))
    k.add(circle(14, 124, 12, "none", stroke="#2a8ae8", sw=2.4), circle(44, 124, 12, "none", stroke="#2a8ae8", sw=2.4),
          path("M14 124 L28 104 L44 124 M28 104 L36 104", "none", stroke="#2a8ae8", sw=2.2),
          path("M24 100 C22 90 28 84 34 86 L38 96 Z", "#2fa04a"), circle(30, 80, 5, "#3a3a3a"),
          circle(268, 68, 6, "#e8322a"), path("M262 76 L276 76 L284 98 L292 104 L286 108 L276 98 L278 112 L290 130 L282 134 L270 116 L258 130 L250 126 L264 108 L262 90 L250 96 L248 90 Z", "#e8322a"))
    num(k, INK, 160)
    tag(k, "SHARE THE ROAD", INK, 14, OLDSERIF, "400", y=137, x=150)


@ky("Smallmouth Bass")
def smallmouth(k):
    frame(k, k.lin([(0, "#1f6a7a"), (.5, "#3a7a8a"), (.75, "#1a2a2a"), (1, "#0b0b0b")]), "#2ab4c8", holes="dot")
    k.add(path("M80 0 C100 30 130 34 160 20 L170 0 Z", "#1a4a5a", .7), path("M60 0 C70 40 60 60 90 90", "none", stroke="#1a3a3a", sw=3, opacity=.6),
          g(sh.bass("#a8843a", "#e8d8a0", "#5a4a1a"), 4, 50, .85), text(14, 18, "KENTUCKY", 2.6, "#e8e8e8", "700", SANS, "start"),
          text(14, 22, "FISH AND WILDLIFE", 2.6, "#e8e8e8", "700", SANS, "start"))
    num(k, "#ffffff", 190, 92)
    k.over(text(160, 124, "Home of the", 6.4, "#e8e8e8", "400", SCRIPT), text(150, 131, "WORLD RECORD SMALLMOUTH BASS", 8, "#2ab4c8", "800", SERIF),
           text(150, 137, "kentuckywildlife.com", 4.4, "#f2a52a", "700", SANS))


@ky("Spay/Neuter")
def spay_neuter(k):
    frame(k, k.lin([(0, "#2fa86a"), (1, "#0e5a3a")]), "#ffffff", holes="dot")
    k.add(path("M10 4 L18 20 L46 20 L54 4 L56 28 C60 44 50 60 32 60 C14 60 4 44 8 28 Z", "#a8a8a8"),
          circle(24, 34, 5, "#f2e02a"), circle(40, 34, 5, "#f2e02a"), circle(24, 34, 2, "#141414"), circle(40, 34, 2, "#141414"),
          path("M10 70 L20 90 L46 90 L56 70 L60 96 C62 120 50 140 33 140 C16 140 4 120 6 96 Z", "#141414"),
          path("M28 92 L33 140 L38 92 Z", "#ffffff"), ellipse(33, 118, 8, 6, "#ffffff"), ellipse(33, 112, 3, 2, "#141414"),
          path("M14 74 L20 88 L26 86 Z M52 74 L46 88 L40 86 Z", "#f2a0b0"))
    num(k, "#ffffff", 190)
    k.over(g(path("M0 6 C-6 0 -6 -6 0 -4 C6 -6 6 0 0 6 Z", "#d82a2a"), 140, 132, 1.6))
    tag(k, "Spay  or  neuter your pets", "#ffffff", 10, SERIF, "700", y=136, x=176)


@ky("Suicide Prevention")
def suicide_prev(k):
    frame(k, "#ffffff", INK, x=174)
    k.add(rect(6, 10, 64, 9, "#7ab0e4"), text(38, 17, "CALL or TEXT", 6, "#ffffff", "800", SANS),
          text(38, 50, "988", 34, "#7ab0e4", "900", SANS), stacked(38, 62, ("SUICIDE", "& CRISIS", "LIFELINE"), 8, "#7ab0e4", SANS, "400", 1.1, ls=2),
          g(ky_map("#7ab0e4"), 10, 96, .5))
    num(k, "#5a8ad4", 190)
    tag(k, "YOU MATTER!", "#7ab0e4", 18, SANS, "900", y=136, x=190, style="italic")


@ky("Trust for Life")
def trust_life(k):
    frame(k)
    k.add(circle(32, 108, 26, "#7ac85a"), circle(58, 124, 14, "#7aa4e0"),
          rect(10, 36, 70, 70, "#2f8aa8", stroke="#141414", sw=2), rect(14, 40, 62, 20, "#ffffff"),
          text(45, 56, "DONATE", 13, "#2a3a8a", "900", SANS), text(45, 96, "LIFE", 28, "#ffffff", "900", SANS))
    num(k, INK, 190)
    k.over(text(184, 128, "Organ, Eye & Tissue Donation", 8.4, INK, "800", SLAB), text(184, 136, "Saves Lives", 8.4, INK, "800", SLAB))


@ky("USA Cares")
def usa_cares(k):
    frame(k, "#0b0b0b", "#ffffff", size=20, family=CONDENSED, weight="700", ls=3, holes="dot")
    k.add(text(48, 72, "USA", 20, "#ffffff", "400", CONDENSED), text(52, 94, "CARES", 20, "#ffffff", "400", CONDENSED),
          shield(14, 98, 10, 14, "#d82a2a", "#ffffff", 1), text(28, 104, "VETERAN & FAMILY", 5, "#ffffff", "500", SANS, "start"),
          text(28, 110, "SUPPORT SYSTEM", 5, "#ffffff", "500", SANS, "start"))
    num(k, "#ffffff", 196)
    tag(k, "SUPPORT VETERANS", "#d82a2a", 14, CONDENSED, "500", y=138)


@ky("Wild Turkey Federation")
def nwtf(k):
    frame(k, k.lin([(0, "#ffffff"), (.5, "#f6f2d8"), (1, "#e8e2a8")], x2=1, y2=0), "#ffffff", holes="dot", under=rect(0, 0, 300, 38, "#1f6a3a"))
    k.add(text(18, 22, "NWTF", 9, "#ffffff", "900", SERIF, "start"))
    k.add(g(sh.buck("#8a6a4a", "#d8c098", "#f2e8d8"), 2, 66, .9), g(sh.turkey("#5a3a2a", "#2b2118", "#c8322a"), 20, 82, .8))
    band(k, "#1f6a3a", 126, 18, 6, 248)
    num(k, "#1f4a2a", 186)
    tag(k, "NATIONAL WILD TURKEY FEDERATION", "#ffffff", 8.6, SANS, "700", y=139, x=130)


@ky("Zeta Phi Beta Sorority")
def zeta(k):
    frame(k, "#0b0b0b", "#ffffff", holes="dot")
    k.add(stacked(10, 54, "FINER", 9, "#ffffff", SANS, "500", 1.3),
          shield(28, 38, 48, 62, "#1f6ad0", "#a8c8f0", 2), sh.sun_rays(52, 46, 6, 14, "#ffffff", 200, 340, 7, 1),
          text(52, 80, "ZΦB", 12, "#ffffff", "800", SERIF), rect(42, 88, 20, 6, "#ffffff"), text(52, 93, "1920", 5, "#1f6ad0", "800", SANS))
    num(k, "#ffffff", 190)
    k.over(text(184, 128, "Zeta Phi Beta Sorority, Incorporated", 8.6, "#ffffff", "400", SCRIPT, style="italic"),
           text(184, 135, "• Scholarship • Service • Sisterhood • Finer Womanhood •", 4.6, "#ffffff", "400", SANS))
