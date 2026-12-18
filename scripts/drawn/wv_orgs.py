"""West Virginia's association, organization and college plates, drawn against
the WV DMV's plate collections and plate poster PDF (Dec 2026) on the white
frame in `wv.py`. Emblems become generic shapes in the sponsor's colours:
ring seals, crosses, a square and compasses, plain lettering for school marks."""

import math

from kit import BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, ellipse, g, hills, line, path, poly, rect, star, text
import shapes as sh
from wv import GOLD, INK, NAVY, RED, WHITE, flags, holes, number, plate, seal, shield, stack, wv, wv_map

PURPLE = "#4a2a8a"
MAROON = "#7a1a2a"
ORANGE = "#e8702a"
CX, CY = 40, 80  # emblem centre


def ring(ring_c, field=WHITE, mark="", r=29, edge=None, dots=None, cx=CX, cy=CY):
    return seal(cx, cy, r, ring_c, field, mark, edge, dots)


def compass(c, x=12, y=54, s=1.15):
    return g(sh.square_compass(c), x, y, s)


def scimitar(c=RED, cx=CX, cy=CY):
    """A curved sword over a crescent with a star: a generic fraternal emblem."""
    return (path(f"M{cx - 26} {cy - 22} C{cx - 6} {cy - 30} {cx + 18} {cy - 26} {cx + 28} {cy - 14} C{cx + 14} {cy - 20} {cx - 4} {cy - 20} {cx - 22} {cy - 14} Z", c) +
            rect(cx - 30, cy - 24, 6, 10, c) +
            circle(cx, cy + 8, 20, c) + circle(cx + 6, cy + 2, 17, WHITE) + star(cx + 2, cy + 12, 7, c))


def star_of_life(cx, cy, r, c):
    out = "".join(g(rect(-r * .28, -r, r * .56, r * 2, c), cx, cy, 1, rotate=a) for a in (0, 60, 120))
    return out + line(cx, cy - r * .7, cx, cy + r * .7, WHITE, 1.6) + path(f"M{cx - 4} {cy - 8} C{cx + 6} {cy - 4} {cx - 6} {cy + 2} {cx + 4} {cy + 8}", "none", stroke=WHITE, sw=1.2)


def maltese(cx, cy, s, c, c2=WHITE):
    return g(sh.maltese_cross(c, c2), cx - 28 * s, cy - 28 * s, s)


def dots_tag(k, body, fill, size, family=OLDSERIF, weight="700", y=131, style=None, ls=.4):
    k.tag(body, y, size, fill, family, weight, ls, style, fit=170)


# ------------------------------------------------------------------ associations and organizations

plate("Enhanced 9-1-1 Council",
      ring("#2a2a2a", "#8ad0e8", wv_map(18, 58, 44, "#f2b81e") + line(40, 62, 40, 98, INK, 2) + line(34, 98, 40, 62, INK, 1) +
           line(46, 98, 40, 62, INK, 1) + text(40, 74, "POLICE", 4, RED, "800", SANS), r=30),
      "TC", tag="TELECOMMUNICATOR", tsize=13, tfill=INK, tfamily=OLDSERIF, hfill=INK)

plate("Ancient, Free, and Accepted Masons", compass(PURPLE), "MM", tag="A.F. & A.M.", tsize=21, tfill=PURPLE, tfamily=OLDSERIF, tweight="900")

plate("Amateur Radio",
      line(40, 58, 32, 104, INK, 1.4) + line(40, 58, 48, 104, INK, 1.4) + line(34, 90, 46, 90, INK, 1) + line(36, 78, 44, 78, INK, 1) +
      "".join(line(40 + 6 * math.cos(math.radians(a)), 56 + 6 * math.sin(math.radians(a)), 40 + 16 * math.cos(math.radians(a)),
                   56 + 16 * math.sin(math.radians(a)), RED, 1.2) for a in range(180, 361, 30)) +
      text(18, 86, "C", 7, INK, "700", SANS) + text(18, 96, "Q", 7, INK, "700", SANS) + text(62, 86, "D", 7, INK, "700", SANS) +
      text(62, 96, "E", 7, INK, "700", SANS),
      "", None, tag="Amateur Radio", tsize=13, tfill=WHITE, tfamily=SERIF, tstyle="italic", band=(70, 118, 160, 16, RED),
      digits=6, cx=166, sfill="#1a3a5a", ssx=.62)


def back_blue_wounded(k):
    k.add(rect(8, 9, 284, 25, "#101828"), rect(8, 118, 284, 22, "#101828"))
    k.add(shield(14, 10, 14, 20, "#c9a23a", stroke="#6a5418", sw=.6), text(150, 31, "West Virginia", 24, WHITE, "900", OLDSERIF, sx=.86))
    k.add(text(36, 52, "SUPPORT LOCAL", 5.2, "#2a5ab0", "800", SANS), text(36, 58, "LAW ENFORCEMENT", 5.2, "#2a5ab0", "800", SANS),
          wv_map(6, 60, 64, "#1f3a8a"),
          path("M10 92 C24 80 40 74 70 70", "none", stroke="#c8202e", sw=3.2), path("M12 100 C26 88 44 82 72 78", "none", stroke="#c8202e", sw=3.2),
          path("M14 84 C26 74 40 70 64 64", "none", stroke=WHITE, sw=2.4), line(84, 132, 100, 132, "#7ab0e8", 2), line(200, 132, 216, 132, "#7ab0e8", 2))
    number(k, k.number(4), 196, INK)
    stack(k, "BL", 112, INK)
    k.tag("Back the Blue", 136.5, 15, WHITE, OLDSERIF, "700", .3, "italic")


wv("Back the Blue Wounded in the Line of Duty or Surviving Spouse")(back_blue_wounded)

plate("Benevolent Protective Order of Elks",
      ring("#1f3a8a", "#f2e8d0", g(sh.deer_head("#8a5a2a", "#efe4cc", "#d8c098"), 18, 58, .5) +
           circle(CX, CY - 14, 7, WHITE, stroke=INK, sw=.6) + text(CX, CY + 22, "B P O E", 5, RED, "800", SANS), r=30, edge="#c9a23a"),
      "WE", tag="E L K S", tsize=22, tfill=RED, tfamily=OLDSERIF, tweight="900", tls=4)

plate("Beni Kedem Temple", scimitar(), "BK", tag="BENI KEDEM", tsize=24, tfill=RED, tfamily=CONDENSED, tweight="400", tls=1)

plate("WV Bowler's Association",
      circle(40, 92, 22, INK) + circle(34, 84, 3, WHITE) + circle(44, 84, 3, WHITE) + circle(40, 94, 3, WHITE) +
      g(path("M6 0 C10 0 11 6 9 10 C12 16 13 26 10 34 L2 34 C-1 26 0 16 3 10 C1 6 2 0 6 0 Z", WHITE, stroke=INK, sw=1.4) +
        rect(2.5, 9, 7, 2.4, RED) + rect(2, 13, 8, 2.4, RED), 18, 44, 1, rotate=-20) +
      g(path("M6 0 C10 0 11 6 9 10 C12 16 13 26 10 34 L2 34 C-1 26 0 16 3 10 C1 6 2 0 6 0 Z", WHITE, stroke=INK, sw=1.4) +
        rect(2.5, 9, 7, 2.4, RED) + rect(2, 13, 8, 2.4, RED), 52, 42, 1, rotate=20),
      "XX", tag="BOWLER", tsize=21, tfill=NAVY, tfamily=SLAB, tweight="900", cx=160)


def certified_ff(k):
    k.add(rect(8, 9, 284, 26, "#e02a2a"), rect(8, 37, 284, 2.4, GOLD))
    k.add(text(150, 31, "West Virginia", 25, "#f2c230", "700", OLDSERIF, sx=.88))
    k.add(ring("#c9a23a", "#e8d070", shield(30, 66, 20, 24, "#2a6a3a") + text(CX, CY + 22, "FIREFIGHTER", 4, INK, "800", SANS), r=29, edge="#6a5418", cx=40, cy=84))
    for x0, x1 in ((80, 104), (232, 264)):
        k.add(rect(x0, 124, x1 - x0, 2.4, NAVY), rect(x0, 128, x1 - x0, 2.4, GOLD), rect(x0, 132, x1 - x0, 2.4, NAVY))
    number(k, k.number(4), 206, INK)
    stack(k, "CF", 116, NAVY)
    k.tag("Certified Firefighter", 134, 16, NAVY, OLDSERIF, "700", .2)


wv("Certified Firefighter")(certified_ff)

plate("Contractors Association of WV",
      path("M8 82 C8 58 22 48 40 48 C58 48 70 58 70 82 Z", "#f2c230", stroke=INK, sw=2) + rect(4, 80, 72, 6, "#f2c230", stroke=INK, sw=2) +
      text(40, 70, "CA", 12, RED, "900", SANS, style="italic") + text(40, 102, "HARD", 18, INK, "900", BLOCK, sx=1) +
      text(40, 114, "AT WORK", 11, INK, "900", BLOCK),
      "CA", tag="Contractors Association", tsize=12, tfill=INK, tfamily=SANS, tweight="800", face="#f6e21e", sfill=INK, hfill=INK)

plate("Deputy Sheriffs Association",
      ring("#2a2a2a", WHITE, star(CX, CY - 4, 16, WHITE, .5, stroke=INK, sw=1.4) + circle(CX, CY - 4, 5, INK), r=27, cy=74),
      "DS", over=lambda k: text(150, 120, "Protecting Mountaineers", 12, INK, "700", OLDSERIF) + text(150, 136, "Since 1863", 12, INK, "400", OLDSERIF))


def valor(k):
    k.face = "#2a3e9a"
    holes(k, c="#d0d8f0", top=13, bottom=132, xs=(56, 230))
    k.add(text(140, 31, "West Virginia", 25, "#dfe6f6", "700", OLDSERIF, sx=.9))
    k.add(path("M246 22 L256 40 L266 22 L260 22 L256 30 L252 22 Z", "#e2b53a"),
          star(256, 76, 28, "#c9a23a", .5, stroke="#6a5418", sw=1), circle(256, 76, 11, "#3a3a2a"), circle(256, 76, 7, "#c9a23a"))
    number(k, "2345", 150, "#f2f4fa", sx=.66)
    stack(k, "MV", 50, "#f2f4fa")
    k.tag("MEDAL OF VALOR", 136, 14, "#dfe6f6", SANS, "700", .8)


wv("Distinguished Medal of Valor")(valor)

plate("Emergency Medical Services", star_of_life(40, 78, 30, "#2a72d0"), "ES", "left", tag="", band=(8, 112, 284, 26, "#f2882a"),
      over=text(150, 123, "EMERGENCY MEDICAL", 12, INK, "700", SANS) + text(150, 135, "SERVICES", 12, INK, "700", SANS), cx=200, lx=108)

plate("F. & A.M. P.H.A.", compass(PURPLE), "GL", tag="F. & A.M. P.H.A.", tsize=18, tfill=PURPLE, tfamily=OLDSERIF, tweight="900",
      tstyle="italic", band=(70, 132, 160, 3, "#c9a23a"))

plate("Fire Fighter", maltese(40, 78, 1.1, "#f2a21e", "#e8322a") + circle(40, 78, 10, "#e8322a"), "FF", "left",
      tag="Fire Fighter", tsize=22, tfill=RED, tfamily=SCRIPT, tweight="700", cx=200, lx=108)

plate("Fraternal Order of Police",
      circle(CX, CY, 26, "#e8c02a", stroke="#8a6a1a", sw=1.4) + star(CX, CY, 20, "#1f3a8a", .45) + star(CX, CY, 9, "#e8c02a", .45) +
      text(CX, CY - 15, "MEMBER", 5, "#1f3a8a", "800", SANS),
      "LE", band=(70, 116, 160, 18, NAVY), tag="FRATERNAL ORDER OF POLICE", tsize=10.5, tfill="#e8c02a", ty=129.5)


def gas_oil(k):
    k.face = WHITE
    k.add(path("M8 60 C80 50 160 66 292 54 L292 80 C200 90 120 74 8 86 Z", "#a8d4ee", .8),
          path("M8 90 C90 80 180 100 292 84 L292 118 C200 126 100 110 8 120 Z", "#bfe4d0", .9),
          path("M8 104 C100 96 160 120 292 104 L292 122 C200 128 100 118 8 126 Z", "#d8ecd8"))
    k.add(text(150, 34, "West Virginia", 26, "#1c3a8a", "700", OLDSERIF, sx=.88))
    k.add(path("M36 52 C24 70 18 84 30 104 C40 116 56 112 60 98 C64 84 52 80 50 66 C48 74 44 78 40 82 C36 74 38 62 36 52 Z", "#2a8ad8"),
          path("M40 84 C34 92 36 104 44 106 C52 104 54 94 46 84 Z", "#8ad0f8"), path("M40 46 C36 54 38 62 42 66 C46 60 44 52 40 46 Z", "#f2c230"))
    number(k, k.number(4), 206, INK)
    stack(k, "GO", 116, INK)
    k.tag("Natural Gas - Leading Our Future", 138, 11.5, "#1c3a8a", SANS, "700", .1, "italic")


wv("Gas & Oil Association of WV")(gas_oil)


def hoops(k):
    k.face = k.lin([(0, "#eaf6f8"), (.7, "#f4f8f2"), (1, "#d8ecc8")])
    k.add(hills(122, "#a8d88a", 6, .5), hills(130, "#8ac86a", 4, 2.2), circle(40, 118, 6, "#e8702a"), circle(110, 112, 12, "#6ab83a"),
          circle(262, 118, 7, "#e8702a"), circle(238, 112, 4, "#f2c230"))
    cols = ("#e8322a", "#2a8ad8", "#8a3ab8", "#3aa83a", "#f2c230", "#e8702a")
    for i, ch in enumerate("WEST VIRGINIA"):
        k.add(text(62 + i * 15.6, 32, ch, 18, cols[i % 6], "700", SANS))
    k.add(circle(40, 76, 28, WHITE, stroke="#3aa83a", sw=1.2),
          *(g(rect(-5, -20, 10, 17, cols[i], rx=2), 40, 76, 1, rotate=a) for i, a in enumerate((0, 90, 180, 270))))
    number(k, "0250", 152, NAVY)
    stack(k, "CH", 262, NAVY)
    k.tag("Right Size Care", 138, 14, "#e8702a", SCRIPT, "700", .3)


wv("Hoops Family Children's Hospital")(hoops)

plate("Knights of Columbus",
      g(poly([(0, -30), (30, 0), (0, 30), (-30, 0)], "#c9a23a", stroke="#6a5418", sw=1.2) + shield(-14, -16, 28, 30, "#1f3a8a") +
        line(0, -12, 0, 12, WHITE, 2) + line(-8, -4, 8, -4, WHITE, 2) + rect(-14, -26, 28, 8, RED) + text(0, -20, "K OF C", 5, WHITE, "800", SANS), 40, 78),
      "KC", tag="KNIGHTS OF COLUMBUS", tsize=14, tfill=RED, tfamily=CONDENSED, tweight="700", hfill=INK)

plate("League of Postmasters",
      ring("#e8e8e8", WHITE, g(path("M0 0 L24 0 L24 22 L0 22 Z", "#c8202e") + rect(0, 0, 10, 10, "#1f3a8a") +
                                "".join(rect(10, 2 + i * 4, 14, 2, WHITE) for i in range(3)), 28, 68), r=28, edge="#c8202e", dots="#c8202e"),
      "PM", tag="Postmaster", tsize=24, tfill="#d42a2a", tfamily=OLDSERIF, tweight="900")


def lions(k):
    k.face = "#f8f8f6"
    from wv import std_band
    std_band(k, None)
    k.add(circle(40, 82, 26, "#e8c02a"), circle(40, 82, 19, "#1f3a8a"), text(40, 92, "L", 26, "#e8c02a", "900", OLDSERIF),
          text(40, 64, "LIONS", 6, "#1f3a8a", "900", SANS), path("M14 70 C6 80 8 94 18 100 M66 70 C74 80 72 94 62 100", "none", stroke="#c9a23a", sw=4))
    k.add(rect(70, 119, 160, 18, NAVY))
    number(k, k.number(4), 156, NAVY)
    stack(k, "LC", 262, NAVY)
    k.tag("WE SERVE", 133, 14, "#e8c02a", OLDSERIF, "900", 1)


wv("Lions International")(lions)

plate("Osiris Shriner",
      path("M20 54 C30 50 40 52 46 58", "none", stroke="#8a8a8a", sw=2.6) + rect(14, 50, 8, 6, "#c9a23a") +
      circle(42, 82, 18, RED) + circle(48, 76, 15, WHITE) + star(44, 86, 6, "#c9a23a") + path("M34 60 L50 60 L46 52 L38 52 Z", RED),
      "OS", tag="OSIRIS SHRINER", tsize=20, tfill=RED, tfamily=CONDENSED, tweight="400", tls=1)

plate("Professional Firefighter",
      maltese(40, 84, 1.0, "#d42a2a", WHITE) + circle(40, 84, 11, "#1f3a8a") + text(40, 88, "F", 11, WHITE, "900", SANS) +
      g(path("M0 0 L16 0 L16 10 L0 10 Z", "#c8202e") + rect(0, 0, 6, 5, "#1f3a8a"), 16, 50, 1, rotate=-12) +
      g(rect(0, 0, 16, 10, "#8a6a3a"), 44, 48, 1, rotate=12),
      "PF", tag="Professional Firefighter", tsize=19, tfill=RED, tfamily=CONDENSED, tweight="400")

plate("Pupil Transportation",
      ring("#c9a23a", "#f2f2f2", rect(28, 72, 26, 14, "#f2c230", stroke=INK, sw=.8) + circle(32, 88, 2.4, INK) + circle(50, 88, 2.4, INK) +
           rect(30, 74, 18, 5, "#9ad0f0"), r=27, edge="#1f3a8a"),
      "PT", band=(70, 116, 160, 18, NAVY), tag="PUPIL TRANSPORTATION", tsize=11.5, tfill="#e8c02a", ty=129.5)

plate("Rotary International",
      "".join(g(rect(-3.5, -30, 7, 10, "#e8b02a"), 40, 80, 1, rotate=a) for a in range(0, 360, 15)) +
      circle(40, 80, 23, "#e8b02a") + circle(40, 80, 16, WHITE) + circle(40, 80, 7, "#1f3a8a") +
      "".join(g(rect(-1.6, -16, 3.2, 9, "#e8b02a"), 40, 80, 1, rotate=a) for a in range(0, 360, 60)),
      "RI", tag="Rotary", tsize=24, tfill=NAVY, tfamily=OLDSERIF, tweight="900")


def volunteer_ff(k):
    k.face = WHITE
    holes(k, bottom=None)
    k.add(text(150, 37, "West Virginia", 29, INK, "900", OLDSERIF, sx=.86), rect(8, 116, 284, 24, "#d42a2a"))
    k.add(maltese(42, 80, 1.05, "#d42a2a", WHITE), path("M30 84 C30 72 38 68 44 68 C52 68 56 74 56 84 Z", "#d42a2a"),
          rect(26, 84, 34, 3, "#d42a2a"))
    number(k, k.number(4), 200, INK)
    stack(k, "VF", 110, INK)
    k.over(circle(67, 129, 2.4, WHITE), circle(233, 129, 2.4, WHITE))
    k.tag("Volunteer Fire Fighter", 134, 16, WHITE, OLDSERIF, "700", .2, "italic")


wv("Volunteer Firefighter")(volunteer_ff)


def realtors(k):
    k.face = "#1a2558"
    holes(k, c="#c8cce0", top=14, bottom=134, xs=(70, 230))
    k.add(text(150, 32, "WEST VIRGINIA", 16, "#e8ecf6", "400", SERIF, ls=2))
    k.add(rect(14, 52, 40, 40, "#e8ecf6"), rect(18, 56, 32, 32, "#1a2558"), text(34, 84, "R", 30, "#e8ecf6", "700", SERIF),
          text(34, 104, "REALTOR", 7, "#c8cce0", "400", SANS))
    number(k, k.number(4), 200, "#f2f4fa")
    stack(k, "RE", 112, "#f2f4fa")
    k.tag("ASSOCIATION OF REALTORS", 136, 10, "#e8ecf6", SANS, "700", .6)


wv("West Virginia Realtors Association")(realtors)

plate("Wounded in the Line of Duty",
      ring("#d8d8d8", "#f2e8b8", shield(30, 66, 20, 24, "#3a7a3a") + text(40, 58, "LAW ENFORCEMENT", 4, INK, "800", SANS) +
           text(40, 106, "PURPLE HEART", 4.6, PURPLE, "800", SANS), r=28, cx=40, cy=82),
      "LE", "left", hfill=INK, sfill=INK, chars=None, digits=3, cx=168, lx=108,
      over=lambda k: flags(226, 52, .85) + text(150, 136, "Wounded in the Line of Duty", 13, INK, "700", OLDSERIF))

plate("WV Chiropractic Society",
      ring("#c9a23a", WHITE, line(40, 64, 40, 98, "#6a5418", 1.6) + path("M32 70 C46 74 34 82 46 86 C34 90 46 94 36 98", "none", stroke="#6a5418", sw=1.2) +
           path("M26 66 C32 60 36 64 40 66 C44 64 48 60 54 66", "none", stroke="#6a5418", sw=1.4), r=27),
      "DC", band=(70, 133, 160, 2.4, NAVY), tag="CHIROPRACTIC", tsize=19, tfill=NAVY, tfamily=SLAB, tweight="900")

plate("WV Square and Round Dance Federation",
      path("M14 120 L20 92 L16 70 C16 60 22 54 28 56 C32 52 30 46 26 44 C26 38 34 38 34 44 C34 48 32 52 36 56 L42 72 L36 76 L32 92 L34 120 Z", "#a82a2a") +
      path("M44 66 C50 60 56 58 60 62 C62 56 58 52 56 48 C56 42 64 42 64 48 C64 52 62 56 64 60 C70 66 74 78 78 96 C66 102 52 102 40 96 Z", "#c83a2a") +
      path("M54 98 L52 120 L58 120 L60 100 M66 98 L68 120 L74 120 L70 98", "none", stroke="#a82a2a", sw=3),
      "SD", tag="SQUARE - ROUND - CLOG", tsize=13, tfill=RED, tfamily=SANS, tweight="700")

# ------------------------------------------------------------------ colleges and universities

plate("Alderson-Broaddus College",
      text(36, 74, "AB", 30, "#1f3a8a", "400", OLDSERIF, style="italic") + text(38, 88, "ALDERSON", 8, "#1f3a8a", "400", SANS) +
      text(38, 97, "BROADDUS", 8, "#1f3a8a", "400", SANS) + text(38, 106, "COLLEGE", 7, "#1f3a8a", "400", SANS, ls=1.5),
      "AB", tag="Alderson-Broaddus College", tsize=15, tfill=NAVY, tfamily=CONDENSED, tweight="400", lx=266)

plate("Concord College",
      g(path("M4 30 C2 14 18 2 34 4 C50 6 60 18 58 34 C56 46 46 54 32 54 C16 54 6 44 4 30 Z", "#8a2a3a") +
        poly([(6, 14), (10, -2), (20, 8)], "#8a2a3a") + poly([(56, 14), (52, -2), (42, 8)], "#8a2a3a") +
        path("M14 24 L26 30 M48 24 L36 30", "none", stroke=WHITE, sw=2.4) + ellipse(31, 42, 12, 8, "#5a1020") +
        poly([(22, 36), (25, 46), (28, 36)], WHITE) + poly([(34, 36), (37, 46), (40, 36)], WHITE) +
        path("M2 34 L-6 30 M2 40 L-6 42 M60 34 L68 30 M60 40 L68 42", "none", stroke="#8a2a3a", sw=1.6), 8, 54),
      "CC", band=(76, 114, 148, 2, MAROON), tag="Concord College", tsize=16, tfill=MAROON, tfamily=OLDSERIF, tweight="900",
      over=rect(76, 135, 148, 2, MAROON))


def davis_elkins(k):
    k.face = k.lin([(0, "#f2c84a"), (.55, "#f2b04a"), (.8, "#d8a070"), (1, "#8a6a5a")])
    k.add(hills(110, "#6a5048", 5, .4, .6), hills(124, "#4a3a34", 4, 1.6, .8))
    k.add(text(150, 34, "West Virginia", 26, INK, "400", OLDSERIF, sx=.9))
    k.add(circle(36, 80, 28, "#c8202e"), circle(36, 80, 21, WHITE), text(36, 88, "D&E", 18, INK, "400", OLDSERIF),
          text(36, 64, "Davis & Elkins College", 4.6, WHITE, "700", SANS))
    number(k, k.number(4), 156, INK)
    stack(k, "DE", 262, INK)
    k.tag("Davis&Elkins", 138, 18, WHITE, OLDSERIF, "400", .3)


wv("Davis and Elkins")(davis_elkins)


def marshall(k):
    k.face = WHITE
    k.add(path("M8 124 C60 116 120 122 180 114 C220 110 260 118 292 112 L292 140 L8 140 Z", "#3aa84a"))
    k.add(text(150, 32, "WEST VIRGINIA", 16, INK, "400", SERIF, ls=2.4))
    k.add(path("M4 20 C20 24 30 38 32 52 C38 64 40 80 36 96 C30 110 18 116 6 118", "none", stroke=INK, sw=2.4),
          path("M14 30 C8 22 6 14 10 8", "none", stroke=INK, sw=2.4), ellipse(24, 72, 2.4, 1.6, "#2a9a3a"))
    k.add(rect(32, 64, 36, 22, "#2a9a3a"), text(50, 83, "M", 22, WHITE, "900", SERIF), text(50, 77, "MARSHALL", 4.4, INK, "800", SANS))
    number(k, k.number(4), 168, INK)
    stack(k, "MU", 270, INK)
    k.tag("MARSHALL UNIVERSITY", 135, 10.5, WHITE, OLDSERIF, "700", 2)


wv("Marshall University")(marshall)

plate("Penn State Alumni",
      path("M12 56 C12 48 18 46 22 52 L30 58 L50 58 L58 52 C62 46 68 48 68 56 C70 70 62 76 60 88 C56 100 48 106 40 108 C32 106 24 100 20 88 C18 76 10 70 12 56 Z",
           WHITE, stroke="#1f2a6b", sw=4) + path("M30 82 L40 90 L50 82", "none", stroke="#1f2a6b", sw=3),
      "PS", tag="PENN STATE ALUMNI", tsize=15, tfill=NAVY, tfamily=SANS, tweight="700")

plate("Virginia Tech",
      text(38, 80, "VT", 30, MAROON, "900", OLDSERIF, sx=1.2) + text(36, 100, "HOKIES", 12, ORANGE, "400", OLDSERIF),
      "VT", tag="VIRGINIA TECH", tsize=20, tfill=MAROON, tfamily=OLDSERIF, tweight="400", band=(70, 133, 160, 2.6, ORANGE))

plate("Wesleyan College",
      ellipse(40, 92, 18, 15, ORANGE) + ellipse(18, 70, 7, 9, ORANGE, rotate=-20) + ellipse(32, 60, 7, 9, ORANGE) +
      ellipse(48, 60, 7, 9, ORANGE) + ellipse(62, 70, 7, 9, ORANGE, rotate=20),
      "WC", band=(70, 114, 160, 2.4, ORANGE), tag="Wesleyan College", tsize=17, tfill=NAVY, tfamily=OLDSERIF, tweight="900",
      over=rect(70, 135, 160, 2.4, ORANGE))

plate("West Virginia State College",
      ring("#c9a23a", "#f2e8c8", rect(30, 66, 20, 28, "#5a4a2a") + poly([(26, 66), (40, 56), (54, 66)], "#5a4a2a") +
           text(CX, CY + 24, "A Land-Grant Institution", 3.6, INK, "700", SANS), r=29, edge="#3a2a1a"),
      "SC", band=(76, 120, 148, 15, "#d8a84a"), tag="WEST VIRGINIA STATE COLLEGE", tsize=10, tfill=NAVY, tfamily=SANS, tweight="400", ty=131.5)

plate("West Virginia University",
      text(42, 92, "WV", 34, "#e8b02a", "900", SERIF, stroke=NAVY, sw=2.2, sx=1.25),
      "WV", band=(76, 116, 148, 19, "#d8a03a"), tag="WVU Mountaineers", tsize=14, tfill=NAVY, tfamily=SLAB, tweight="900", ty=130.5)

plate("WV Tech",
      rect(10, 60, 52, 40, "#f2c230") + text(36, 90, "7", 40, NAVY, "900", SANS, style="italic") +
      text(44, 74, "WV", 11, NAVY, "900", SANS, style="italic") + text(44, 88, "TECH", 9, WHITE, "900", SANS, style="italic"),
      "WT", band=(116, 118, 68, 18, NAVY), tag="TECH", tsize=14, tfill=WHITE, tfamily=OLDSERIF, tweight="900", ty=132, lx=266)
