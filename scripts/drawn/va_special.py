"""Virginia's Special Interest plates, drawn against the DMV plate search
pages (dmv.virginia.gov/vehicles/license-plates/search/<plate>), in the DMV's
order. The ten existing rows in this category (250th American Revolution
Anniversary, Animal Friendly, Chesapeake Bay, Clean Special Fuel, Kids First,
In God We Trust, Lighthouses, Washington Nationals, Wildflower, Wildlife:
Whitetail Deer) are in `va.py`; the shared parts are in `va_college.py`.

Organization emblems become plain lettering in their colours, a ring seal or
a generic shape; team marks become lettering; real people become anonymous
figures."""

import math

from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, mountains, path, pine,
                 poly, rect, star, text)
import shapes as sh
from va import NAVY
from va_college import INK, WHITE, bird, grad, school, seal, shield

RED = "#c8202e"
WILD = "#1f2a6b"


def plate(design, **kw):
    kw.setdefault("prefix", "va_special_")
    return school(design, **kw)


def over(*svg):
    """An `extra` hook that draws its layers over the serial."""
    return lambda k, layer: layer == "over" and k.over(*svg)


def under(*svg):
    """An `extra` hook that draws its layers under everything else."""
    return lambda k, layer: layer == "under" and k.add(*svg)


def both(lo, hi):
    def hook(k, layer):
        if layer == "under":
            k.add(*lo)
        else:
            k.over(*hi)
    return hook


def butterfly(c="#f2c230", edge=INK):
    """A swallowtail butterfly seen from above, 40x40, head up."""
    # Left half: forewing with tiger stripes, hindwing with a blue spot and a tail; the right half mirrors it.
    fore = "M19 19 C12 8 4 2 0 4 C0 10 6 18 19 22 Z"
    hind = "M19 22 C12 22 6 26 8 32 C10 34 12 34 13 33 L12 40 L15 34 C17 32 19 28 19 25 Z"
    stripes = "M4 5 L7 11 M9 6 L11 13 M13 9 L15 15"
    half = (path(fore, c, stroke=edge, sw=1.4) + path(stripes, "none", stroke=edge, sw=1.6) +
            path(hind, c, stroke=edge, sw=1.4) + circle(11, 30, 1.4, "#3a6ad8") + path("M3 6 C6 12 12 18 18 21", "none", stroke=edge, sw=.8))
    return (half + g(half, 40, 0, -1, 1) + ellipse(20, 22, 1.6, 10, edge) +
            path("M19 12 C17 6 15 4 13 3 M21 12 C23 6 25 4 27 3", "none", stroke=edge, sw=.8))


def runner(c):
    """A generic runner in stride, 30x56, facing left."""
    return (circle(16, 5, 4.6, c) + path("M12 11 L20 11 L22 28 L30 40 L26 42 L17 31 L12 44 L4 54 L1 51 L8 40 L10 26 L4 30 L2 26 L10 18 Z", c) +
            path("M18 13 L28 20 L26 23 L18 18 Z", c))


def ribbon(c):
    """An awareness ribbon, 30x56."""
    return path("M15 4 C6 4 4 16 10 26 L0 52 L8 56 L15 36 L22 56 L30 52 L20 26 C26 16 24 4 15 4 Z M15 10 C19 10 20 16 15 22 C10 16 11 10 15 10 Z", c)


def hand(c):
    """An open hand, palm out, 30x40."""
    return path("M8 40 C2 32 0 24 2 18 L6 20 L6 6 C6 2 11 2 11 6 L11 16 L12 2 C12 -2 17 -2 17 2 L17 16 L19 4 C19 0 24 0 24 4 L23 18 "
                "L26 10 C27 6 31 7 30 11 L26 28 C24 36 18 42 8 40 Z", c)


def locomotive():
    """A streamlined steam locomotive seen head-on, 50x60."""
    return (path("M6 60 L6 22 C6 8 44 8 44 22 L44 60 Z", INK) + circle(25, 26, 12, "#2a2a2a", stroke="#8a8a8a", sw=1.4) +
            circle(25, 26, 4, "#f2e6a0") + rect(14, 40, 22, 3, "#c9a23a") + rect(12, 48, 26, 12, "#3a3a3a") +
            "".join(line(14 + i * 4, 48, 14 + i * 4, 60, "#8a8a8a", 1) for i in range(7)))


def plane_bi(c):
    """A biplane head-on, 40x20."""
    return rect(0, 4, 40, 3, c) + rect(2, 13, 36, 3, c) + circle(20, 10, 4, c) + line(20, 0, 20, 20, c, 1)


def jet_top(c):
    """A sleek delta-wing jet seen from above, 60x30, nose left."""
    return path("M0 15 L24 12 L44 2 L48 2 L40 12 L60 13 L60 17 L40 18 L48 28 L44 28 L24 18 Z", c)


def flag(x, y, w, h):
    stripes = "".join(rect(x, y + i * h / 13, w, h / 13 + .2, RED) for i in range(0, 13, 2))
    return rect(x, y, w, h, WHITE) + stripes + rect(x, y, w * .42, h * .54, "#1f3a8a")


# ------------------------------------------------------------------ plates, in the DMV's order

plate("Alpha Kappa Alpha Sorority", face="#fbfbfb",
      art=text(22, 58, "19", 7, "#2a7a3a", "700", OLDSERIF) + text(46, 58, "08", 7, "#2a7a3a", "700", OLDSERIF) +
      poly([(22, 70), (28, 62), (34, 68), (40, 62), (46, 70), (44, 82), (24, 82)], "#2a8a4a") + rect(24, 82, 20, 4, "#2a8a4a") +
      "".join(path(f"M{x} {y} C{x - 6} {y - 4} {x - 8} {y + 4} {x} {y + 6} C{x + 6} {y + 4} {x + 6} {y - 4} {x} {y} Z", "#2a8a4a")
              for x, y in ((18, 98), (30, 104), (42, 96))),
      tag=("Alpha Kappa Alpha Sorority, Inc.", "#2a7a3a", 9, OLDSERIF))
plate("Alpha Phi Alpha", face=grad((0, "#d8c49a"), (.5, "#e8dab8"), (1, "#c8ae78"), x2=1, y2=0),
      art=shield(14, 56, 40, 50, INK, "#c9a23a", 2) + rect(16, 74, 36, 6, "#c9a23a") + path("M24 50 L34 42 L44 50 Z", "#c9a23a"),
      tag=("ALPHA PHI ALPHA FRATERNITY, INC.", INK, 7.6, CONDENSED, None, True))
plate("Alzheimer's Association", face="#e8eaee", tag_band="#4a2a6a",
      art="".join(circle(x, y, 5.6, "#7a8ad8") + circle(x, y, 1.8, "#f2e23a") for x, y in ((20, 66), (32, 60), (26, 78), (40, 74), (18, 92), (32, 92), (44, 88), (26, 104))) +
      path("M42 66 C44 56 48 50 54 46", "none", stroke="#4a9a4a", sw=2),
      tag=("alzheimer's association · #ENDALZ", WHITE, 10, SANS))
plate("American Federation of Labor and Congress of Industrial Organizations (AFL-CIO)", face="#fbfbfb", dots=True, serial=INK,
      art=text(34, 56, "UNION", 9, RED, "900", SANS) + seal(34, 78, 16, "#1f2a6b", WHITE, mark=path("M24 82 L30 76 L38 76 L44 82 L38 84 L30 84 Z", "#1f2a6b")) +
      text(34, 104, "LABOR", 9, RED, "900", SANS),
      tag=("A F L – C I O", "#1f2a6b", 13, SERIF, None, True))
plate("Appalachian Trail", face=grad((0, "#eef4fa"), (1, "#bcd8ee")), sx=150, tx=150,
      art=mountains(118, "#a8c4e0", [(40, 20), (120, 30), (200, 18)], .7) + path("M244 150 L244 100 C256 92 270 84 296 78 L296 150 Z", "#7a3a2a") +
      g(sh.hiker("#2a2a2a"), 252, 44, .7) + circle(276, 116, 16, WHITE, stroke="#2a8a5a", sw=3) +
      path("M268 124 L276 104 L284 124 M270 116 L282 116", "none", stroke="#1f2a6b", sw=2.4),
      tag=("appalachiantrail.org", WILD, 11, OLDSERIF))
plate("Aviation Enthusiasts", face=grad((0, "#f4f6fa"), (.7, "#dbe6f4"), (1, "#ffffff")), dots=True,
      art=g(plane_bi("#8a2a1a"), 14, 46, 1.0) + shield(16, 66, 36, 44, "#3a5ab8", WHITE, 1.4) + text(34, 64, "VIRGINIA", 5, WHITE, "800", SANS) +
      poly([(26, 104), (34, 72), (42, 104)], WHITE) + text(34, 112, "AVIATION", 5, INK, "800", SANS),
      extra=under("".join(ellipse(x, 128, 22, 8, WHITE) for x in range(20, 300, 34))),
      tag=("SEE IT FROM THE SKY", "#1f2a8a", 12, CONDENSED, "italic", True))
plate("Bicycle Enthusiasts", face="#fbfbfb", sx=150, tx=150,
      art=poly([(268, 56), (292, 80), (268, 104), (244, 80)], "#f2d21e", stroke=INK, sw=2) + circle(258, 86, 6, "none", stroke=INK, sw=1.8) +
      circle(278, 86, 6, "none", stroke=INK, sw=1.8) + path("M258 86 L266 76 L278 86 M266 76 L272 76", "none", stroke=INK, sw=1.6),
      tag=("Share the Road", "#2a2a2a", 13, SANS))
plate("Blue Ridge Parkway Foundation", face="#f2c21e", head=WILD,
      extra=both([circle(46, 84, 14, "#e8582a"), path("M0 82 C60 70 120 86 180 74 C230 66 270 78 300 72 L300 150 L0 150 Z", "#4a8ad0"),
                  path("M0 104 C60 96 140 108 300 98 L300 150 L0 150 Z", "#2a7a3a"),
                  "".join(pine(x, 112, 16, "#1f5a2a") for x in range(8, 120, 10)),
                  path("M30 150 C40 132 20 124 50 116 C80 108 120 120 200 112", "none", stroke="#f2c21e", sw=4)],
                 [text(214, 136, "BLUE RIDGE PARKWAY FOUNDATION", 6.4, WHITE, "700", SANS)]),
      sx=180)
plate("Boat US", face=grad((0, "#fbfbfb"), (1, "#a8ccec")),
      art=poly([(28, 92), (34, 56), (40, 92)], RED) + rect(30, 70, 8, 4, WHITE) + path("M14 98 C20 94 26 102 32 98 C38 94 44 102 50 98", "none", stroke="#1f4ac8", sw=2.4) +
      text(34, 110, "BoatUS", 9, "#1f4ac8", "900", SANS, style="italic"),
      tag=("Boat Owners Association of The United States", WILD, 7, CONDENSED, None, True))
plate("Bowler", face="#fbfbfb", dots=True, serial=INK,
      art=path("M22 56 C18 60 20 66 22 70 C16 80 16 96 22 104 L30 104 C36 96 36 80 30 70 C32 66 34 60 30 56 Z", WHITE, stroke="#8a8a8a", sw=1) +
      rect(20, 66, 12, 3, RED) + circle(42, 92, 14, "#b8202e") + circle(38, 86, 2, INK) + circle(44, 84, 2, INK) + circle(42, 90, 2, INK),
      tag=("BOWLER", "#1f2a5a", 14, SERIF, None, True))
plate("Butterfly Heritage", face="#fbfbfb", dots=True, serial=INK, sx=150,
      art=g(butterfly(), 250, 52, 1.1, rotate=20),
      extra=over(text(150, 130, "TIGER SWALLOWTAIL", 8, "#5a5a6a", "700", OLDSERIF), text(150, 139, "STATE INSECT", 8, "#5a5a6a", "700", OLDSERIF)))
plate("Choose Life", face="#f2ec2a", box="#8a8a1a", headline="Choose life", head=RED, head_family=SANS,
      art=circle(22, 76, 11, "#f2ec2a", stroke=INK, sw=1.6) + circle(42, 80, 11, "#f2ec2a", stroke=INK, sw=1.6) +
      "".join(circle(x, 74, 1.2, INK) for x in (18, 26, 38, 46)) + path("M18 80 C20 83 24 83 26 80 M38 84 C40 87 44 87 46 84", "none", stroke=INK, sw=1) +
      path("M14 70 C16 62 28 62 30 70 M34 74 C34 66 50 66 50 74", "none", stroke=INK, sw=2.4) + circle(48, 68, 2.6, RED),
      tag=("VIRGINIA", RED, 20, SERIF))
plate("Class J No. 611 Steam Locomotive", face=grad((0, "#c4d4e4"), (.7, "#e8eef4"), (1, "#c8ccd2")), head=RED,
      art=path("M50 70 L120 74 L120 86 L50 90 Z", "#c84a3a", .6) + g(locomotive(), 10, 56, 1.0),
      extra=both([rect(6, 120, 288, 24, "#7a1a2a", rx=3)],
                 [text(150, 131, "Virginia Railway Heritage", 10, "#f2c21e", "700", OLDSERIF),
                  text(150, 141, "Norfolk and Western Class J No. 611", 7.4, "#f2c21e", "700", OLDSERIF)]))
plate("Colonial Williamsburg", face="#e8eaee",
      art=seal(34, 78, 22, "#2a4aa8", "#e8eaee", mark=rect(22, 74, 24, 12, "#2a4aa8") + poly([(20, 74), (34, 64), (48, 74)], "#2a4aa8") + rect(32, 58, 4, 8, "#2a4aa8")),
      tag=("Colonial Williamsburg", "#2a4aa8", 13, SCRIPT, "italic"))
plate("Community Peacebuilding", face="#fbfbfb", tag_band="#2a5ab8",
      art=circle(34, 70, 18, "#3a8ad0") + path("M22 62 C28 58 30 66 36 64 C40 72 30 76 26 72 Z M38 58 C44 60 48 66 46 72 Z", "#4aa04a") +
      path("M14 76 C14 90 24 96 34 96 M54 76 C54 90 44 96 34 96", "none", stroke="#c8906a", sw=5),
      extra=under(path("M6 124 L6 112 L20 112 L20 104 L30 104 L30 116 L60 116 L60 108 L90 108 L90 118 L294 118 L294 124 Z", "#2a5ab8")),
      tag=("COMMUNITY PEACEBUILDING", WHITE, 9.4, SANS, None, True))
plate("Cure Childhood Cancer", face="#e8eaee",
      art=g(ribbon("#d8a83a"), 18, 52, 1.0),
      tag=("Cure Childhood Cancer", "#2a4aa8", 12, SANS))
plate("Delta Sigma Theta Sorority", face="#fbfbfb", dots=True, serial=INK,
      art=shield(22, 62, 24, 32, RED) + path("M26 66 L42 66 L34 82 Z", WHITE) + poly([(28, 60), (34, 52), (40, 60)], RED),
      tag=("DELTA SIGMA THETA SORORITY, INCORPORATED", RED, 7, CONDENSED, None, True))
plate("Diabetes", face=grad((0, "#4a8ae0"), (.45, "#e8f0f8"), (.8, "#e8f4e8"), (1, "#5ac85a")), head=RED, box="#4a6ac8",
      art=path("M12 52 C20 40 44 40 52 52 Z", "#e8322a") + path("M20 52 L32 46 L44 52", "none", stroke="#f2d21e", sw=3) + line(32, 52, 30, 84, INK, 1.2) +
      g(sh.child("#f2d21e", "#e8b48a"), 20, 78, .9),
      extra=over(text(260, 134, "Juvenile Diabetes", 5, "#5a5a6a", "700", SANS), text(260, 140, "Research Foundation", 5, "#5a5a6a", "700", SANS)),
      tag=("drive out diabetes", RED, 13, SANS, None, False), tx=140)
plate("Don't Tread On Me", face="#f2d21e", head=INK, box="#2a2a2a",
      centre=g(sh.snake("#4a5a1a", "#26300f"), 128, 52, .6),
      tag=("DONT TREAD ON ME", INK, 12, CONDENSED))
plate("Drive Smart", face="#e8eaee",
      extra=under(shield(110, 44, 80, 80, "#c8ccd4"), text(150, 74, "DRIVE SMART", 14, "#b0b6c0", "900", SANS), text(150, 90, "VIRGINIA", 9, "#b0b6c0", "900", SANS)),
      sx=150, tag=("drivesmartva.org", "#1f2a6b", 12, SANS), tx=150)
plate("Ducks Unlimited", face="#fbfbfb", dots=True, serial=INK,
      # A navy tile lettered DUCKS UNLIMITED over a drake mallard's head facing left (green head, white ring, yellow bill).
      art=rect(12, 52, 40, 50, "#1f2a4a") + text(32, 62, "DUCKS", 6, WHITE, "400", OLDSERIF) + text(32, 69, "UNLIMITED", 5, WHITE, "400", OLDSERIF) +
      path("M28 102 C24 94 26 88 30 86 C28 80 30 74 36 74 C42 74 46 80 44 86 C48 90 50 96 48 102 Z", "#2a8a3a") +
      path("M28 76 L18 80 L20 82 L29 81 Z", "#f2d21e") + circle(33, 78, 1.2, WHITE) +
      path("M29 88 C34 90 40 90 45 87", "none", stroke=WHITE, sw=1.6) + path("M30 90 C34 92 42 92 47 90 L48 102 L28 102 Z", "#8a4a2a"),
      tag=("DUCKS  UNLIMITED", "#1f2a5a", 11, OLDSERIF, None, True))
plate("Eastern Shore", face=grad((0, "#8ac4e8"), (.55, "#e8eef4"), (.75, "#e8dcb8"), (1, "#c8a46a")), head=RED, box=RED, dots=True,
      centre=path("M146 46 C156 50 160 64 154 80 C148 96 140 108 134 112 C138 96 142 80 142 66 C142 56 142 50 146 46 Z", "#2a8a6a"),
      extra=under("".join(line(x, 150, x + (x % 7) - 3, 120 + (x % 11), "#a8743a", 1.4) for x in range(4, 300, 5))),
      tag=("EASTERN SHORE", RED, 12, SERIF, "italic"))
plate("Family/Children Fund - Hand", face="#fbfbfb", dots=True, serial=INK, sx=150,
      art=g(hand("#1f4a2a"), 256, 56, 1.1, rotate=20),
      tag=("The Family & Children's Trust Fund of Virginia", INK, 7.6, CONDENSED, None, True), tx=150)
plate("Family/Children Fund - Heart", face="#fbfbfb", boxes=False,
      art=path("M34 98 L16 80 C8 70 16 58 26 62 C30 64 32 66 34 70 C36 66 38 64 42 62 C52 58 60 70 52 80 Z", "#e8202a"),
      tag=("The Family & Children's Trust Fund of Virginia", "#1f2a8a", 7.6, CONDENSED))
plate("Family/Children Fund - Star", face="#fbfbfb", sx=150,
      art=star(270, 80, 20, "#f2e21e", .45),
      tag=("The Family & Children's Trust Fund of Virginia", "#1f2a8a", 7.6, CONDENSED), tx=150)
plate("Fight Terrorism", face="#fbfbfb", head=RED,
      art=poly([(34, 52), (56, 68), (48, 104), (20, 104), (12, 68)], WHITE) + path("M34 52 L56 68 L48 104 L20 104 L12 68 Z", "none", stroke=INK, sw=3) + text(34, 76, "9·11·01", 8, INK, "900", SANS) +
      flag(18, 80, 32, 18),
      tag=("FIGHT TERRORISM", RED, 12, CONDENSED))
plate("Firefighter (volunteer)", face="#fbfbfb", head=NAVY, head_family=SANS, boxes=False,
      art=path("M26 56 L42 56 L38 68 L50 64 L54 72 L54 88 L50 96 L38 92 L42 104 L26 104 L30 92 L18 96 L14 88 L14 72 L18 64 L30 68 Z", "none",
               stroke="#1f3aa8", sw=1.8) + circle(34, 80, 10, "none", stroke="#1f3aa8", sw=1.6) + text(34, 84, "FD", 9, "#1f3aa8", "700", SANS),
      tag=("FIRE  FIGHTER", "#1f2a8a", 13, SANS))
plate("Fox Hunting License Plate", face="#fbfbfb", head=INK, box="#2a2a2a", sx=150,
      # A foxhound in full cry at the lower left (white with a black saddle and tan head) and a running red fox at the lower right.
      art=g(path("M0 14 C6 8 14 6 24 8 L40 8 C46 6 50 2 54 2 L60 6 L56 10 L50 12 L52 20 L58 28 L54 30 L46 20 L34 18 "
                 "L26 22 L18 30 L14 28 L20 18 C12 18 6 20 2 26 L0 24 C2 18 4 16 0 14 Z", "#f6f4ee", stroke="#3a2a1a", sw=1) +
            path("M24 8 L40 8 C42 12 40 16 34 16 L26 16 C22 14 22 10 24 8 Z", "#2a2a2a") +
            path("M50 2 L60 6 L56 10 L50 12 C46 10 46 4 50 2 Z", "#c8862a") + path("M50 4 C48 8 48 12 50 14 L52 8 Z", "#8a5a1a"),
            12, 108, 1.0) +
      g(path("M0 10 C8 4 18 10 22 10 L38 8 C42 4 46 2 50 4 L56 8 L50 10 L48 16 L52 22 L48 22 L42 14 L30 16 L24 22 L20 22 "
             "L24 14 C16 16 6 16 0 10 Z", "#e8582a") + path("M0 10 C2 6 6 6 8 8 L4 12 Z", "#fbfbfb") +
        path("M46 2 L48 -4 L50 3 Z", "#e8582a") + circle(50, 6, .9, INK), 234, 112, 1.0),
      tag=("FOXHUNTING", INK, 12, SERIF), tx=150)
plate("Fraternal Order of Police", face="#fbfbfb", sx=150,
      art=g(sh.badge_star("#f2d21e", "#1f2a6b"), 244, 52, .9),
      tag=("Fraternal Order of Police", "#1f4ac8", 11, SANS), tx=150)
plate("Freemason", face="#fbfbfb",
      art=g(sh.square_compass("#3a6ad8"), 10, 56, 1.0),
      tag=("FREEMASON", "#1f4ac8", 13, CONDENSED))
plate("Friends of Coal", face="#fbfbfb", head=INK, box="#2a2a2a", tag_band=INK,
      art=ellipse(34, 80, 22, 14, WHITE) + path("M12 80 A22 14 0 1 0 56 80 A22 14 0 1 0 12 80", "none", stroke=INK, sw=2) +
      text(36, 78, "Friends", 8, "#1f4ac8", "900", SANS) + text(34, 88, "of Coal", 6, INK, "900", SANS),
      tag=("The Power Behind America's Future.", WHITE, 10, OLDSERIF))
plate("Friends of the Blue Ridge", face="#f2c21e", dots=True,
      extra=under(path("M0 66 C60 56 100 74 160 62 C220 52 260 68 300 60 L300 150 L0 150 Z", "#9ac4ec"),
                  path("M0 92 C60 80 120 98 180 86 C230 78 270 92 300 86 L300 150 L0 150 Z", "#6aa4e0"),
                  path("M0 112 L300 112 L300 150 L0 150 Z", "#3a84d8")),
      sx=150, tag=("FRIENDS of the BLUE RIDGE", WHITE, 11, SERIF, None, True), tx=150)
plate("Friends of Tibet", face=grad((0, "#3a7ae0"), (.45, "#e8a0a0"), (.7, "#f2e2a0"), (1, "#f2e8c0")), head=INK,
      extra=under("".join(path(f"M150 70 L{150 + 200 * math.cos(math.radians(a))} {70 + 200 * math.sin(math.radians(a))} "
                               f"L{150 + 200 * math.cos(math.radians(a + 12))} {70 + 200 * math.sin(math.radians(a + 12))} Z", RED if i % 2 else "#2a5ab8", .45)
                          for i, a in enumerate(range(180, 360, 24))),
                  path("M0 110 C80 96 200 104 300 92 L300 150 L0 150 Z", "#f2e8c0")),
      sx=150, tag=("FRIENDS of TIBET", "#1f2a5a", 13, BLOCK), tx=150)
plate("Gold Star", face=grad((0, "#f2e8a0"), (.35, "#fbfbfb"), (1, "#fbfbfb")), head=RED, sx=140,
      art=text(266, 50, "GOLD", 9, "#c9a23a", "700", SERIF) + circle(266, 74, 18, "#1f3a8a", stroke="#c9a23a", sw=3) + star(266, 74, 12, "#f2d21e") +
      text(266, 104, "STAR", 9, "#1f3a8a", "700", SERIF) + poly([(14, 132), (24, 118), (34, 132)], "#1f3a8a"),
      tag=("Remember the Fallen", RED, 12, SERIF, "italic"), tx=150)
plate("Greyhound Adopt", face="#f2f3f5", dots=True,
      art=text(34, 56, "MAKE A", 6, INK, "900", SERIF) + path("M34 102 L14 82 C6 72 14 60 24 64 C28 66 32 68 34 72 C36 68 40 66 44 64 C54 60 62 72 54 82 Z", RED) +
      path("M14 80 C20 72 32 72 40 74 L50 70 L48 76 L40 80 C32 84 22 84 14 80 Z", INK) + text(34, 112, "FAST FRIEND", 5.4, INK, "900", SERIF),
      tag=("SUPPORTER OF GREYHOUND ADOPTION", RED, 9, SERIF, None, True))
plate("Harley Davidson Owners Group", face="#fbfbfb",
      art=path("M8 74 C18 66 26 70 34 72 C42 70 50 66 60 74 C50 76 42 78 34 80 C26 78 18 76 8 74 Z", "#8a6a3a") +
      shield(24, 70, 20, 22, WHITE, "#2a2a2a", 1.2) + text(34, 84, "HOG", 7, INK, "900", SANS),
      tag=("Harley Owners Group", RED, 11, SCRIPT, "italic"))
plate("Home Education", face="#f6f8fc",
      extra=under("".join(line(0, 40 + i * 9, 300, 40 + i * 9, "#a8c4ec", .8) for i in range(11)), line(40, 0, 40, 150, "#e8a0a0", 1),
                  rect(6, 118, 288, 26, "#f2e870", .8)),
      art=path("M12 78 L34 58 L56 78 L50 78 L50 100 L18 100 L18 78 Z", "#d8202a") + rect(28, 84, 12, 16, WHITE) + path("M30 76 L38 76 L34 72 Z", WHITE),
      tag=("Education Begins at Home", "#1f2a5a", 12, CONDENSED))
plate("Horse Enthusiasts", face="#f2f3f5", dots=True, sx=150,
      art=g(sh.horse_head("#8a3a1a", WHITE), 240, 40, .9),
      tag=("HORSE ENTHUSIAST", "#1f2a8a", 12, CONDENSED, None, True), tx=150)
plate("Internet Capital", face="#fbfbfb", sx=150, boxes=False, dots=True,
      art=path("M300 60 C270 60 262 104 300 108 Z", "#1f2ad8") + text(286, 88, ".COM", 8, "#f2d21e", "700", SANS),
      extra=under(rect(80, 126, 140, 16, "#f2e21e")),
      tag=("Internet C@pital", INK, 12, SANS, None, True), tx=150)
plate("James River Park System", face="#fbfbfb", head=INK, box="#2a2a2a", sx=150,
      # A grey arched bridge low at the right with dark river rocks below it.
      art="".join(path(f"M{236 + i * 16} 118 C{236 + i * 16} 108 {250 + i * 16} 108 {250 + i * 16} 118", "none", stroke="#b8bcc4", sw=3) for i in range(4)) +
      rect(232, 104, 68, 4, "#b8bcc4") +
      path("M238 150 L240 134 L246 136 L248 126 L250 130 L258 124 L270 130 L284 126 L300 134 L300 150 Z", INK) +
      # The heron in flight: neck folded back, broad wings raised, legs trailing.
      ellipse(272, 54, 9, 4, INK, rotate=-10) + path("M264 52 C258 50 258 44 262 42 L256 42", "none", stroke=INK, sw=2) +
      path("M268 52 L276 36 L284 50 Z", INK) + line(280, 55, 294, 60, INK, 1.2) +
      # A figure sitting on the rocks, knees up.
      circle(262, 114, 3.4, INK) + path("M258 118 L266 118 L268 128 L276 126 L276 130 L258 132 Z", INK),
      tag=("JAMES RIVER PARK SYSTEM", INK, 9, OLDSERIF), tx=140)
plate("Kappa Alpha Psi", face="#f2f3f5", head=INK, box="#2a2a2a",
      art=shield(16, 60, 36, 44, WHITE, "#8a1a2a", 1.6) + rect(16, 60, 36, 12, "#8a1a2a") + rect(18, 76, 14, 26, "#8a1a2a") +
      path("M24 56 L34 44 L44 56 Z", "#c9a23a"),
      tag=("KAPPA ALPHA PSI FRATERNITY, Inc.", "#8a1a2a", 8, CONDENSED))
plate("Keeping The Lights On", face=grad((0, "#a8d870"), (1, "#7ac04a")), head=WILD,
      art=g(sh.lineman_pole("#141414"), 4, 6, 1.1),
      extra=under(path("M0 116 C60 104 120 120 300 110 L300 150 L0 150 Z", "#2a7a3a"), "".join(pine(x, 128, 18, "#1f5a2a") for x in range(80, 300, 14))),
      tag=("KEEPING THE LIGHTS ON", WHITE, 9.4, SERIF, None, True), tx=190)
plate("Law Officers Memorial", face="#f6f7fa",
      art=circle(34, 78, 20, WHITE, stroke=INK, sw=1.2) + star(34, 80, 18, "#f2a81e", .5) + path("M12 72 C24 66 44 66 56 72 L56 80 C44 76 24 76 12 80 Z", "#1f3a8a"),
      tag=("Heroes Live Forever", "#1f3a8a", 12, OLDSERIF))
plate("Lions of Virginia", face="#fbfbfb",
      art=circle(34, 72, 18, "#f2d21e") + circle(34, 72, 12, "#5a2a8a") + text(34, 77, "L", 13, "#f2d21e", "700", SERIF) +
      text(34, 104, "WE SERVE", 7, RED, "800", SANS),
      tag=("LIONS OF VIRGINIA", RED, 12, SANS))
plate("Meg's Miles", face=grad((0, "#6a8ad0"), (.55, "#e8d8b0"), (.85, "#e8b86a"), (1, "#b86a3a")),
      art=g(runner("#2a3a5a"), 14, 50, 1.2),
      extra=both([path("M0 120 L0 110 L20 110 L20 100 L40 100 L40 112 L80 112 L80 104 L110 104 L110 114 L300 114 L300 150 L0 150 Z", "#c88a6a", .7)],
                 [text(90, 138, "Meg's Miles", 7, WHITE, "700", SANS, style="italic"), text(210, 138, "RUN4MEG.COM", 7, WHITE, "700", SANS)]))
plate("Most Worshipful Prince Hall", face="#fbfbfb", dots=True,
      art=star(34, 80, 22, "#f2d21e", .7, points=12) + g(sh.square_compass("#1f3aa8"), 18, 66, .64),
      extra=over(text(26, 140, "M.W.", 11, "#1f2a8a", "800", SANS), text(272, 140, "G.L.", 11, "#1f2a8a", "800", SANS)),
      tag=("PRINCE HALL", "#1f2a8a", 12, SANS), tx=150)
plate("Move Over", face="#f2f3f5", dots=True,
      extra=under("".join(rect(60, 40 + i * 12, 240, 6, "#e8b8bc", .45) for i in range(7)),
                  rect(60, 40, 90, 44, "#c4ccdc", .5), "".join(star(70 + (i % 6) * 14, 48 + (i // 6) * 12, 3, WHITE) for i in range(18))),
      art=circle(34, 70, 10, "#2a2a2a") + path("M20 66 C22 54 46 54 48 66 Z", INK) + path("M18 100 C18 84 50 84 50 100 Z", "#2a2a2a"),
      tag=("« MOVE OVER »", RED, 15, CONDENSED))
plate("NASA Langley Research Center", face=grad((0, "#6ab0e8"), (.6, "#d8eaf8"), (1, "#f4f6fa")), head="#1f3aa8", head_size=13,
      headline="Langley Research Center", head_family=CONDENSED, boxes=False,
      art=circle(34, 80, 17, "#1f3aa8") + text(34, 84, "NASA", 9, WHITE, "900", SANS, style="italic") + path("M16 86 C28 76 42 74 54 72", "none", stroke=RED, sw=2),
      extra=both([path("M150 64 L196 44 L230 54", "none", stroke=WHITE, sw=1.4, opacity=.8), g(jet_top(WHITE), 220, 34, .5)],
                 [text(176, 140, "VIRGINIA", 20, RED, "700", OLDSERIF)]))
plate("NASA Wallops Flight Facility", face=grad((0, "#e4ecf4"), (1, "#c8d0dc")), head=NAVY, box="#2a2a2a",
      art=circle(34, 84, 17, "#1f3aa8") + text(34, 88, "NASA", 9, WHITE, "900", SANS, style="italic") + path("M16 90 C28 80 42 78 54 76", "none", stroke=RED, sw=2) +
      line(54, 44, 40, 64, INK, 2.4) + path("M16 54 L16 64", "none", stroke="#1f3aa8", sw=2.4),
      extra=under(path("M6 128 C40 118 70 126 100 118 L294 118 L294 144 L6 144 Z", "#1f3aa8"), path("M6 120 C20 114 40 118 50 112 L56 124 L6 128 Z", "#2a8a4a")),
      tag=("WALLOPS FLIGHT FACILITY", INK, 8.6, SANS), tx=150)
plate("National Air and Space Museum", face=grad((0, "#eef2f8"), (1, "#c8d4e4")), head=INK, box="#2a2a2a",
      art=g(jet_top("#2a2a2a"), 6, 62, 1.0, rotate=-20),
      extra=over(text(176, 131, "National Air and Space Museum", 9, "#2a2a3a", "700", OLDSERIF),
                 text(176, 141, "UDVAR-HAZY CENTER", 9, "#2a2a3a", "700", OLDSERIF)))
plate("National Rifle Association", face="#fbfbfb",
      centre=circle(150, 78, 15, "#1f3a8a") + circle(150, 78, 11, RED) + path("M140 72 L160 84 M160 72 L140 84", "none", stroke="#f2d21e", sw=2.4) +
      g(sh.eagle_head("#4a3222", WHITE, "#f2b62a"), 142, 70, .25),
      tag=("The National Rifle Association", RED, 10, OLDSERIF))
plate("Natural Bridge", face=grad((0, "#eef2f4"), (1, "#c8d8c8")), head=RED, box=RED,
      # The limestone arch at the left: tan rock with darker strata, trees along its top and sides, the creek under it.
      art=path("M8 150 L10 66 C12 54 20 48 30 48 L52 48 C62 48 68 56 68 66 L70 150 L52 150 C50 120 46 104 38 104 "
               "C30 104 26 120 26 150 Z", "#b8875a") +
      "".join(path(f"M{12 + d} {y} C30 {y - 3} 50 {y + 3} {66 - d} {y}", "none", stroke="#8a5a32", sw=1, opacity=.7)
              for y, d in ((62, 2), (74, 0), (86, 0), (98, 0), (114, 0), (130, 0))) +
      path("M26 150 C28 126 32 110 38 110 C46 110 50 126 52 150 Z", "#3a6ac8") +
      "".join(circle(x, y, r, c) for x, y, r, c in ((14, 50, 7, "#2a5a2a"), (26, 44, 8, "#3a7a3a"), (40, 42, 8, "#2a5a2a"),
                                                       (54, 44, 8, "#3a7a3a"), (66, 50, 7, "#2a5a2a"), (6, 70, 6, "#3a7a3a"),
                                                       (74, 72, 6, "#2a5a2a"), (76, 96, 6, "#3a7a3a"), (4, 100, 6, "#2a5a2a"))),
      tag=("NATURAL BRIDGE", RED, 14, CONDENSED))
plate("Newport News Shipbuilding", face=grad((0, "#e8dcb8"), (.5, "#f2f3f5"), (1, "#e4e6ea")),
      art=circle(34, 78, 18, WHITE, stroke="#1f2a6b", sw=1.6) + text(34, 80, "NN", 11, "#1f2a6b", "800", SERIF) + circle(34, 92, 5, "none", stroke="#c9a23a", sw=2),
      extra=under(path("M6 124 L6 112 L40 112 L44 100 L48 112 L80 112 L80 108 L120 108 L124 96 L128 108 L200 108 L204 100 L210 112 L294 112 L294 144 L6 144 Z", "#1f2a6b")),
      tag=("Newport News Shipbuilding", WHITE, 9, SANS))
plate("Next of Kin", face=grad((0, "#f6f7fa"), (.55, "#f2e2c0"), (1, "#e8a03a")), sx=140,
      art=text(266, 50, "NEXT", 9, "#1f2a5a", "700", SERIF) + star(266, 74, 18, "#d8a02a", .75, points=10) + star(266, 74, 10, "#d8a02a", .45, stroke="#8a6a1a", sw=1) +
      text(266, 104, "OF KIN", 9, "#1f2a5a", "700", SERIF),
      tag=("Honor the Fallen", RED, 12, SERIF, "italic"), tx=150)
plate("Northern Neck", face=grad((0, "#6ab0e8"), (.4, "#f2e8a0"), (.7, "#7ac0e8"), (1, "#5aa0e0")), dots=True,
      art=path("M10 110 L60 106 L54 92 L16 94 Z", WHITE, stroke="#2a2a2a", sw=1) + line(34, 94, 34, 54, "#2a2a2a", 1.4) + line(34, 56, 54, 92, "#2a2a2a", .6),
      extra=under(path("M180 50 C200 44 230 46 260 50 C280 46 292 48 300 50 L300 60 L180 60 Z", "#2a8a3a")),
      tag=("THE NORTHERN NECK", "#1f2a8a", 11, SERIF, None, True))
plate("Nurses Foundation", face="#e4e6ea",
      art=path("M34 96 L16 78 C8 68 16 56 26 60 C30 62 32 64 34 68 C36 64 38 62 42 60 C52 56 60 68 52 78 Z", RED) +
      path("M16 56 C10 70 14 90 28 92 C32 96 36 100 40 92", "none", stroke="#1f3a8a", sw=3) + circle(40, 88, 4, "#1f3a8a"),
      tag=("Nurses Change Lives", "#1f2a8a", 12, SANS))
plate("Omega Psi Phi Fraternity", face="#fbfbfb",
      art=circle(34, 80, 18, "#2a8a3a") + circle(34, 80, 14, WHITE) + shield(26, 70, 16, 20, "#5a2a6a") + text(34, 84, "Ω", 10, "#f2d21e", "700", SERIF),
      tag=("OMEGA PSI PHI FRATERNITY", "#8a2a7a", 10, SANS))
plate("Order of The Eastern Star", face="#fbfbfb",
      art="".join(poly([(34, 78), (34 + 16 * math.cos(math.radians(a - 12)), 78 + 16 * math.sin(math.radians(a - 12))),
                        (34 + 22 * math.cos(math.radians(a)), 78 + 22 * math.sin(math.radians(a))),
                        (34 + 16 * math.cos(math.radians(a + 12)), 78 + 16 * math.sin(math.radians(a + 12)))], c)
                  for a, c in ((-90, "#1f4ac8"), (-18, "#f2d21e"), (54, "#2a8a3a"), (126, WHITE), (198, RED))) + circle(34, 78, 6, "#1f2a6b"),
      tag=("ORDER OF THE EASTERN STAR", "#1f2a8a", 10, CONDENSED))
plate("Organ Donor", face="#fbfbfb",
      art=rect(14, 52, 34, 30, "#2a2a2a") + rect(16, 54, 30, 12, WHITE) + text(31, 63, "DONATE", 6.4, INK, "900", SANS) +
      rect(16, 68, 30, 12, "#f2e21e") + text(31, 78, "LIFE", 10, INK, "900", SANS) + text(30, 100, "Virginia", 10, INK, "400", SCRIPT),
      extra=over(text(34, 141, "www", 7, "#1f3aa8", "800", SANS), text(270, 141, "ORG", 7, "#1f3aa8", "800", SANS)),
      tag=("DonateLifeVirginia", "#1f3aa8", 12, SANS))
plate("Parrotheads", face=grad((0, "#cfe2f6"), (.6, "#f2ecc0"), (1, "#e8d898")),
      art=rect(12, 52, 40, 52, "none", stroke="#c9a23a", sw=3) + path("M18 104 C14 84 20 64 34 62 C46 62 50 74 44 82 C52 90 48 104 40 104 Z", RED) +
      path("M40 64 C48 62 54 70 48 74 L42 72 Z", "#f2d21e") + circle(36, 70, 2, INK),
      extra=under(path("M180 150 C200 120 240 110 300 112 L300 150 Z", "#5ab0e0", .5), path("M250 130 L262 112 L268 130 Z", "#2a5ab8")),
      tag=("PARROTHEADS", "#1f3aa8", 13, CONDENSED, "italic"))
plate("Peace", face="#f2f3f5", head="#8a1a3a", sx=150,
      # A white dove flying left with its wings raised, outlined in blue, over PEACE in green.
      art=g(path("M6 30 C10 24 18 22 26 24 L40 28 L58 22 L52 30 L58 36 L42 36 C32 40 16 40 6 34 Z", WHITE, stroke="#3a6ad8", sw=1.4) +
            path("M22 26 C22 12 32 2 50 0 C46 8 44 14 46 18 C40 20 36 26 34 30 Z", WHITE, stroke="#3a6ad8", sw=1.4) +
            path("M30 26 C34 14 42 10 54 8 C50 14 50 20 48 26", "none", stroke="#3a6ad8", sw=1) +
            circle(8, 29, 4, WHITE, stroke="#3a6ad8", sw=1.4) + path("M4 29 L-2 31 L4 32 Z", "#f2a23a") + circle(7, 28, .9, INK),
            236, 52, 1.0) +
      text(270, 104, "PEACE", 9, "#3a9a6a", "800", SANS),
      tag=("COMMUNITY PEACEBUILDING", "#5a5a6a", 9, OLDSERIF), tx=150)
plate("Peace Begins at Home", face=grad((0, "#bcd8ee"), (.55, "#eef2f6"), (1, "#f4f6f8")),
      extra=under(path("M0 128 C80 118 200 126 300 120 L300 150 L0 150 Z", "#e8e85a")), sx=150,
      tag=("peace begins at home", RED, 11, SANS), tx=150)
plate("Phi Beta Sigma Fraternity", face="#fbfbfb", tag_band="#1f3aa8",
      art=shield(16, 58, 36, 44, WHITE, "#1f3aa8", 1.6) + path("M16 58 L52 102", "none", stroke="#1f3aa8", sw=4) + text(34, 112, "ΦΒΣ", 7, "#1f3aa8", "800", SERIF) +
      "".join(line(34, 54, 34 + 18 * math.cos(math.radians(a)), 54 + 18 * math.sin(math.radians(a)), "#1f3aa8", .8) for a in range(200, 341, 20)),
      tag=("PHI BETA SIGMA FRATERNITY INC.", WHITE, 8.4, SANS, None, True))
plate("Professional Firefighter - International", face="#fbfbfb",
      art=g(sh.maltese_cross(RED, WHITE), 8, 52, .9) + circle(33, 77, 8, WHITE) + text(33, 80, "IAFF", 4.6, RED, "900", SANS),
      tag=("Professional Firefighter", "#2a2a3a", 11, SANS))
plate("Protect Pollinators", face=grad((0, "#f6f2e0"), (.6, "#e8e8b0"), (1, "#a8c86a")), head=WILD, box="#2a2a2a",
      art=g(butterfly("#f2c230"), 8, 70, 1.0, rotate=-20) + g(butterfly("#e8862a"), 26, 98, .8, rotate=10) + g(sh.hummingbird("#3a8a5a", RED), 34, 50, .6) +
      sh.flower_spray(20, 60, "#e8582a", 4, 1) + g(sh.bee(), 262, 18, .6),
      extra=under(path("M0 120 C80 110 200 124 300 114 L300 150 L0 150 Z", "#8ab84a")),
      tag=("Protect Pollinators", "#f2d21e", 13, SANS, None, False))
plate("Protect Sea Life", face=grad((0, "#d8eefa"), (1, "#8ac8e8")),
      art=ellipse(34, 80, 14, 17, "#8a5a2a") + "".join(poly([(34 + dx, 80 + dy - 4), (34 + dx + 4, 80 + dy), (34 + dx, 80 + dy + 4), (34 + dx - 4, 80 + dy)], "#c88a4a")
                                                       for dx in (-6, 0, 6) for dy in (-8, 0, 8)) +
      circle(34, 58, 6, "#8a5a2a") + ellipse(16, 70, 10, 4, "#8a5a2a", rotate=-30) + ellipse(52, 70, 10, 4, "#8a5a2a", rotate=30) +
      ellipse(22, 98, 7, 3, "#8a5a2a", rotate=30) + ellipse(46, 98, 7, 3, "#8a5a2a", rotate=-30),
      tag=("PROTECT SEA LIFE", "#1f5ab8", 12, SANS))
plate("Rescue Squad", face="#fbfbfb", head=NAVY, head_family=SANS, boxes=False,
      art=path("M26 58 L42 58 L42 70 L54 66 L58 80 L46 84 L54 96 L42 102 L34 92 L26 102 L14 96 L22 84 L10 80 L14 66 L26 70 Z", "none", stroke="#1f3aa8", sw=1.6) +
      text(34, 84, "RS", 9, "#1f3aa8", "700", SANS),
      tag=("RESCUE SQUAD", "#1f2a8a", 13, SANS))
plate("Richmond Planet", face=grad((0, "#c8a46a"), (1, "#a8844a"), x2=1, y2=1),
      art=path("M14 88 C12 70 24 56 38 60 C46 62 50 70 46 76 L40 74 C34 80 34 90 40 96 L24 100 Z", "#6a3a1a") +
      text(30, 112, "DREAM", 7, INK, "900", SERIF) + text(30, 119, "for PURPOSE", 4.4, INK, "700", SERIF),
      extra=both([rect(100, 44, 180, 80, "#e8dcb8", .5)], [rect(266, 122, 14, 14, INK), rect(268, 124, 10, 10, "#e8dcb8"), rect(270, 126, 6, 6, INK)]),
      tag=("THE RICHMOND PLANET", INK, 12, SERIF))
plate("Rotary International (redesign)", face="#f2f3f5",
      art=circle(34, 80, 20, "#2a5ab8") + circle(34, 80, 14, "#f2f3f5") + circle(34, 80, 4, "#2a5ab8") +
      "".join(line(34, 80, 34 + 14 * math.cos(math.radians(a)), 80 + 14 * math.sin(math.radians(a)), "#2a5ab8", 2) for a in range(0, 360, 60)),
      tag=("Rotary • Service Above Self", "#2a5ab8", 9, SANS, "italic"))
plate("Shenandoah National Park", face=grad((0, "#7ab0e8"), (.4, "#e8f2f8"), (1, "#f2f3f5")), head=INK, box="#2a2a2a",
      extra=under(path("M0 70 C50 60 100 72 160 60 C220 50 260 64 300 58 L300 150 L0 150 Z", "#6a8ad0"),
                  path("M0 96 C60 84 120 104 180 92 C230 82 270 96 300 90 L300 150 L0 150 Z", "#5ac84a"),
                  path("M120 150 C160 120 220 110 300 104 L300 150 Z", "#e8e85a")),
      art=g(sh.bear("#141414"), -2, 92, .62),
      tag=("Shenandoah National Park", INK, 11, OLDSERIF))
plate("Shriner", face="#fbfbfb",
      art=path("M14 62 C22 70 30 72 34 72 C38 72 46 70 54 62 C50 74 44 78 40 80", "none", stroke=RED, sw=4) +
      path("M24 80 C20 92 28 104 34 104 C40 104 48 92 44 80 Z", RED) + star(34, 92, 5, WHITE) + path("M30 58 L38 58 L34 66 Z", RED),
      tag=("SHRINER", "#1f3aa8", 14, SANS))
plate("Smith Mountain Lake", face=grad((0, "#6ac8e8"), (.35, "#e8f4fa"), (1, "#fbfbfb")),
      art=circle(34, 64, 14, "#4ac0e8") + path("M20 64 L28 56 L34 60 L42 52 L48 64 Z", "#2a8a4a") + path("M22 70 C28 66 40 72 46 68", "none", stroke=WHITE, sw=2) +
      text(34, 90, "SMITH", 10, "#2aa0d8", "700", SANS) + text(34, 96, "MOUNTAIN", 5.4, "#2a8a4a", "900", SANS) + text(34, 108, "LAKE", 12, "#2a3a5a", "700", SANS),
      extra=over(text(118, 128, "FRANKLIN COUNTY", 4.4, INK, "800", SANS), text(178, 128, "BEDFORD COUNTY", 4.4, INK, "800", SANS),
                 text(238, 128, "PITTSYLVANIA COUNTY", 4.4, INK, "800", SANS)),
      tag=("CLOSER THAN YOU THINK!", "#2aa0d8", 8, SANS), tx=176)
plate("Stop Gun Violence", face="#e8eaee",
      art=rect(10, 50, 46, 54, "#8a9ac8") + g(hand(INK), 18, 56, 1.0) + path("M33 96 L26 89 C22 85 26 79 30 81 L33 83 L36 81 C40 79 44 85 40 89 Z", RED) +
      line(33, 82, 33, 94, INK, 1),
      tag=("Stop Gun Violence", RED, 13, OLDSERIF))
plate("Surfrider Foundation", face="#e8eaee",
      art=path("M22 72 C22 56 40 52 48 62 C40 60 32 64 34 72 C36 80 44 78 46 74", "none", stroke="#1f3aa8", sw=3) +
      text(34, 90, "SURFRIDER", 7.4, "#1f3aa8", "900", SANS) + text(34, 96, "FOUNDATION", 3.6, "#1f3aa8", "700", SANS),
      extra=under(path("M120 150 C110 110 140 60 200 50 C250 44 290 70 296 110 L296 150 Z", "none", stroke="#a8b8e0", sw=1.4),
                  "".join(path(f"M{100 + i * 18} 150 C{110 + i * 18} 120 {150 + i * 14} 90 {200 + i * 8} 80", "none", stroke="#a8b8e0", sw=1) for i in range(6))),
      tag=("KEEPERS OF THE COAST", "#1f3aa8", 10, SANS, None, True))
plate("TeamTommie", face="#7aa4b8", head="#1f2a5a",
      # A brown and white pit bull's face, looking out: folded ears, a white blaze and muzzle, white chest.
      art=path("M18 116 L50 116 L58 150 L10 150 Z", WHITE) +
      path("M10 78 C10 60 22 50 34 50 C46 50 58 60 58 78 C60 94 54 110 44 116 C38 120 30 120 24 116 C14 110 8 94 10 78 Z", "#6a3a22") +
      path("M14 62 L2 58 L8 80 Z M54 62 L66 58 L60 80 Z", "#4a2414") +
      path("M30 54 L38 54 L42 86 L26 86 Z", WHITE) + ellipse(34, 100, 15, 13, WHITE) +
      circle(23, 76, 3.4, "#2a1a10") + circle(45, 76, 3.4, "#2a1a10") + circle(24, 75, 1, WHITE) + circle(46, 75, 1, WHITE) +
      ellipse(34, 92, 6, 4, INK) + path("M34 96 L34 102 M26 104 C30 108 38 108 42 104", "none", stroke=INK, sw=1.4),
      extra=over(circle(270, 134, 4, WHITE), "".join(circle(270 + dx, 125 + dy, 2, WHITE) for dx, dy in ((-6, 0), (-2, -3), (2, -3), (6, 0)))),
      tag=("#teamt♡mmie", WHITE, 13, SANS))
plate("Tobacco Heritage", face="#fbfbfb", dots=True, serial=INK,
      art=path("M34 52 C46 62 54 80 50 104 C44 108 36 108 30 104 C22 92 20 72 34 52 Z", "#f2e23a", stroke="#c8b81e", sw=1) +
      "".join(line(34, 56 + i * 8, 34 + (8 if i % 2 else -8), 62 + i * 8, "#c8b81e", 1) for i in range(6)),
      tag=("Tobacco Heritage", "#5a4a2a", 12, OLDSERIF, None, True))
plate("Trust Women, Respect Choice", face=grad((0, "#1f6ad0"), (.4, "#a8ccec"), (1, "#f4f6fa")), head=WHITE, box="#1f4ab8", dots=True, sx=150,
      extra=over(text(100, 138, "Trust Women.", 11, "#1f2a6b", "400", OLDSERIF), text(204, 138, "Respect Choice.", 11, "#1f2a6b", "400", OLDSERIF),
                 path("M146 128 L152 140 L160 124 M150 136 L144 146 M154 136 L160 146", "none", stroke="#1f6ad0", sw=1.6)))
plate("United We Stand", face="#fbfbfb", head=WHITE, box="#1f3a9a", dots=True, sx=150,
      extra=both([rect(6, 6, 288, 30, "#1f3a9a", rx=3), rect(6, 36, 288, 3, RED)],
                 [line(22, 132, 296, 132, RED, 1.4), line(22, 136, 296, 136, "#1f3a9a", 1.4), rect(100, 124, 100, 18, "#fbfbfb"),
                  text(150, 140, "UNITED WE STAND", 13, "#1f3a9a", "400", SERIF)]),
      art=line(250, 56, 248, 108, "#8a6a3a", 1.6) + g(flag(0, 0, 40, 26), 250, 56, 1.0, rotate=8))
plate("Unlocking Autism", face="#fbfbfb", sx=150, head=INK, box="#2a2a2a",
      extra=under(rect(6, 6, 288, 30, "#f2e21e", rx=3), rect(6, 36, 288, 2, "#1f3a8a")),
      art=g(sh.child("#3a8ad0", "#e8b48a"), 248, 58, 1.0) + g(sh.child("#e8582a", "#e8b48a"), 268, 58, 1.0),
      tag=("Unlocking Autism", RED, 13, SERIF), tx=150)
plate("Virginia Agriculture", face=grad((0, "#5ab0e8"), (.6, "#d8ecf8"), (1, "#e8f2f8")), head="#8a1a3a", box="#c8202e",
      art=g(sh.barn("#c8202e", "#7a1c14", WHITE), 10, 70, .9) + rect(52, 52, 8, 50, "#e8e8e8") + ellipse(56, 52, 4, 3, "#c8c8c8"),
      extra=under(path("M0 112 C60 100 140 116 300 106 L300 150 L0 150 Z", "#2a8a5a")),
      tag=("FARMING SINCE 1614", WHITE, 10, SANS, None, True))
plate("Virginia Breast Cancer Foundation", face="#e4e6ea",
      art=g(ribbon("#e85a9a"), 18, 50, 1.1) + text(40, 92, "Victory", 5, WHITE, "700", SCRIPT, rotate=60),
      tag=("VA BREAST CANCER FOUNDATION", "#e85a9a", 9, SANS))
plate("Virginia Realtors", face="#e4e6ea",
      art=rect(14, 56, 40, 36, "#1f3a8a") + text(34, 86, "R", 32, WHITE, "900", SERIF) + text(34, 102, "REALTOR®", 6.4, "#1f3a8a", "700", SANS),
      tag=("Virginia REALTORS®", "#1f3a8a", 10, SANS))
plate("Virginia State Parks", face=grad((0, "#8ac0e8"), (.5, "#f2f6fa"), (1, "#fbfbfb")),
      art="".join(pine(x, 116, 40 + (x % 3) * 8, "#2a6a3a") for x in (10, 22, 34, 46)) + poly([(20, 104), (34, 80), (48, 104)], "#f2c21e") +
      g(bird("#6a4a2a"), 238, 24, .4),
      extra=under(path("M6 150 L6 124 C40 118 60 132 30 140 C60 132 90 124 294 124 L294 150 Z", "#2a6a3a"),
                  path("M10 140 C30 130 50 128 70 126", "none", stroke="#8a5a2a", sw=6)),
      tag=("VIRGINIA STATE PARKS", WHITE, 10, SANS, None, True))
plate("Virginians for the Arts", face="#f2f3f5", sx=150,
      extra=under(path("M246 6 L294 6 L294 44 L240 48 C238 34 240 18 246 6 Z", "#8a2a9a"), path("M240 50 L294 46 L294 90 L242 92 C238 78 238 64 240 50 Z", "#1f3a8a"),
                  path("M242 94 L294 92 L294 132 L236 128 C240 116 242 104 242 94 Z", "#e8302a"), path("M236 130 L294 134 L294 144 L230 144 Z", "#3a9a4a")),
      tag=("Virginians for the Arts", "#7a2a9a", 12, SANS), tx=150)
plate("Washington Capitals", face="#fbfbfb",
      art=path("M8 66 L24 58 L34 86 L44 58 L60 66 L42 104 L34 90 L26 104 Z", "#c8202e", stroke="#1f2a5a", sw=1.6),
      tag=("WASHINGTON CAPITALS", "#2a2a3a", 11, CONDENSED))
plate("Wildlife Bass", face="#fbfbfb",
      # A largemouth bass leaping head-up with its mouth open: olive back, pale belly, a dark broken stripe, spiny dorsal fin.
      art=g(path("M48 70 L58 72 L52 78 L58 84 L52 88 L56 94 L48 96 Z", "#4a5a2a") +
            path("M34 48 C44 52 50 64 50 78 C50 92 44 104 36 110 L46 126 L34 118 L24 128 L28 110 C20 102 16 90 18 76 C20 62 26 52 34 48 Z", "#6a7a3a") +
            path("M22 68 C20 84 22 98 30 108 C26 96 25 84 27 70 Z", "#e8e0b0") +
            path("M40 62 L35 72 L41 82 L35 92 L39 102", "none", stroke="#2a3a1a", sw=2.6, join="round") +
            path("M27 50 L20 38 L33 45 L42 36 L40 52 Z", "#3a4a1a") + path("M28 48 L24 42 L33 46 L38 41", "none", stroke="#c8b888", sw=.8) +
            circle(36, 57, 2.8, "#e8c23a") + circle(36, 57, 1.5, "#141414") +
            path("M24 80 L14 86 L24 88 Z", "#5a6a2a"), 0, 2, 1.0, rotate=-8),
      tag=("WILDLIFE CONSERVATIONIST", WILD, 9, OLDSERIF))
plate("Wildlife Bear", face=grad((0, "#e8f0f8"), (1, "#f4f6f8")), box="#2a5ab8",
      art=rect(36, 30, 18, 120, "#8a5a3a") + g(sh.bear("#141414"), 18, 104, .5, rotate=-70) + rect(284, 40, 8, 110, "#a87a5a"),
      extra=under("".join(pine(x, 140, 26, "#8ab89a", .6) for x in (60, 90, 230, 250))),
      tag=("WILDLIFE CONSERVATIONIST", WILD, 9, OLDSERIF, None, True))
plate("Wildlife Bluebird", face=grad((0, "#9ad0f0"), (.6, "#f2e8b0"), (1, "#f2d890")), head=INK, box="#2a2a2a",
      art=g(sh.bluebird_branch(), 2, 50, .9) + sh.sunflower(270, 128, 8),
      tag=("WILDLIFE CONSERVATIONIST", INK, 9, OLDSERIF, None, True))
plate("Wildlife Brook Trout", face="#fbfbfb",
      art=g(sh.trout("#5a6a3a", "#e8642a", "#f2d23a"), 8, 114, .3, rotate=-60),
      tag=("WILDLIFE CONSERVATIONIST", WILD, 9, OLDSERIF))
plate("Wildlife Conservationist - Red Salamander", face=grad((0, "#f6f7fa"), (.5, "#d8ecd0"), (1, "#5aa83a")), head=WILD, box="#2a2a2a",
      art=path("M8 100 C16 88 30 86 44 90 L56 86 L52 94 C40 100 30 104 18 106 C14 112 10 116 6 114 Z", "#c84a2a") +
      "".join(circle(x, y, 1, INK) for x, y in ((20, 96), (28, 94), (36, 94), (44, 92))) +
      sh.flower_spray(14, 40, "#e8a0c0", 4, 2) + sh.flower_spray(280, 120, "#e8a0c0", 4, 3),
      tag=("WILDLIFE CONSERVATIONIST", WHITE, 9, OLDSERIF, None, True))
plate("Wildlife Eagle", face=grad((0, "#5aa8e8"), (.6, "#d8ecf8"), (1, "#eef4f8")),
      art=path("M6 50 C20 56 30 68 34 80 L40 70 C46 60 56 54 62 56 C54 64 50 74 46 86 L50 104 L40 98 L34 108 L30 92 C20 80 10 66 6 50 Z", "#4a3222") +
      circle(44, 76, 5, WHITE) + path("M46 74 L54 76 L48 80 Z", "#f2b62a"),
      extra=under(rect(286, 30, 8, 120, "#a8a0a0"), "".join(circle(x, y, 10, "#c8d8e0", .7) for x, y in ((250, 50), (280, 80), (240, 110), (290, 40)))),
      tag=("WILDLIFE CONSERVATIONIST", WILD, 9, OLDSERIF, None, True))
plate("Wildlife Mallard", face="#fbfbfb",
      art=circle(28, 64, 14, "#f2d21e") + path("M14 96 C20 80 34 74 46 78 L56 70 L54 82 C48 94 34 104 20 106 Z", "#8a6a4a") +
      path("M40 74 C44 66 54 66 56 72 L52 78 Z", "#2a7a3a") + path("M56 72 L62 74 L56 76 Z", "#f2c21e"),
      tag=("WILDLIFE CONSERVATIONIST", WILD, 9, OLDSERIF))
plate("Wildlife Turkey", face=grad((0, "#8a8ae8"), (.5, "#f2f3f5"), (1, "#c88a6a")), dots=True,
      art=g(sh.turkey("#5a3a2a", "#2b2118", "#c8322a"), 8, 66, .7) + line(20, 40, 24, 140, "#8a5a3a", 2) + line(292, 40, 288, 140, "#8a5a3a", 2),
      tag=("WILDLIFE CONSERVATIONIST", WILD, 9, OLDSERIF, None, True))
plate("Zeta Phi Beta Sorority, Inc", face="#e4e6ea",
      art=shield(16, 58, 36, 44, "#2a4ab8", WHITE, 1.4) + text(34, 86, "ΖΦΒ", 9, WHITE, "800", SERIF) + path("M22 56 L34 48 L46 56 Z", "#2a4ab8"),
      extra=under(path("M120 120 C160 100 200 60 230 40", "none", stroke="#a8b8e0", sw=10, opacity=.5)),
      tag=("ZETA PHI BETA SORORITY, INCORPORATED", "#2a4ab8", 8.4, SANS))
