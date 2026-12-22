"""Mississippi college, university, school district and high school plates,
drawn against the Department of Revenue's specialty plate gallery. The frame
is ms.py's; most add a band of school colour under their words."""

from kit import BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, ellipse, g, line, path, poly, rect, star, text, W
from ms import FACE, INK, NAVY, RED, GREEN, plate, emb, band, tag, head
from la_college import tiger_face, eagle_head, pirate, bear_roar, jaguar_head, lion_head, round_seal
import shapes as sh

MAROON = "#7a1a2a"
PURPLE = "#4a2a7a"
GOLD = "#e8b830"
ROYAL = "#1d4aa0"
WHITE = "#ffffff"


def L(body, x, y, size, fill, family=BLOCK, edge=None, sw=1.6, sx=None, weight="400", style=None, rotate=None):
    """Lettering for an emblem: block, slab or script letters, optionally edged."""
    size = size * 1.2 if family in (BLOCK, SLAB, SERIF) else size
    return text(x, y, body, size, fill, weight, family, stroke=edge, sw=sw if edge else None, sx=sx, style=style,
                rotate=rotate)


def bottom(fill, trim=None, y0=117, y1=136):
    return (y0, y1, fill, trim)


def top_band(fill):
    return (3.8, 38, fill)


def seal(ring, field, ink, core=None, cx=46, cy=76, r=28):
    return (circle(cx, cy, r + 2, ring) +
            round_seal(cx, cy, r, ring, field, ink, circle(cx, cy, r * .5, core) if core else None))


def oval_letter(ch, x, y, rx, ry, ring, fill, ink):
    return (ellipse(x, y, rx, ry, ring) + ellipse(x, y, rx * .8, ry * .72, fill) +
            text(x, y + ry * .45, ch, ry * 1.4, ink, "400", BLOCK))


def hornet(c=GOLD, ink="#1a1a1a"):
    """A yellow jacket in flight, about 56 wide, centred."""
    return (ellipse(-8, -14, 12, 6, "#b8c8d8", .9, rotate=-30) + ellipse(6, -16, 12, 6, "#c8d4e0", .9, rotate=-10) +
            ellipse(10, 8, 16, 9, c, rotate=30) + path("M2 2 L20 14 M6 -2 L24 10", "none", stroke=ink, sw=3) +
            circle(-12, -2, 9, c, stroke=ink, sw=1.2) + circle(-15, -4, 2.2, ink) + path("M22 18 L30 26 L24 16 Z", ink) +
            path("M-20 4 L-26 10 M-8 6 L-12 16", "none", stroke=ink, sw=2))


def building(c=NAVY, cols=6, w=56, h=40):
    """A columned hall, centred."""
    out = poly([(-w / 2 - 3, -h / 2 + 8), (0, -h / 2 - 4), (w / 2 + 3, -h / 2 + 8)], c)
    out += "".join(rect(-w / 2 + i * w / (cols - 1) - 2, -h / 2 + 10, 4, h - 14, c) for i in range(cols))
    return out + rect(-w / 2 - 4, h / 2 - 4, w + 8, 4, c)


def panther(c="#c8202a", ink="#1a1a1a"):
    """A snarling cat's head, centred, about 52 wide."""
    return (path("M-24 -12 L-18 -26 L-8 -16 L8 -16 L18 -26 L24 -12 C28 2 22 18 0 26 C-22 18 -28 2 -24 -12 Z", c,
                 stroke=ink, sw=1.4) +
            path("M-14 -4 L-5 -1 M14 -4 L5 -1", "none", stroke=ink, sw=2.4) + circle(-9, -2, 2, "#f2d040") +
            circle(9, -2, 2, "#f2d040") + path("M-10 10 C-4 6 4 6 10 10 L6 18 L-6 18 Z", ink) +
            path("M-6 10 L-4 15 M6 10 L4 15", "none", stroke=WHITE, sw=1.4))


def bird_head(c=PURPLE, beak=GOLD, eye=WHITE):
    """A falcon's head facing right, centred, 56 wide."""
    return (path("M-28 10 C-24 -10 -6 -22 12 -18 C22 -16 28 -8 30 0 L18 2 C16 10 6 18 -8 20 C-16 21 -24 18 -28 10 Z", c) +
            path("M18 -6 L32 -2 L22 6 Z", beak) + circle(10, -8, 3, eye) + circle(10.6, -8, 1.4, "#1a1a1a"))


def ram_head(c="#8a8a90", horn="#c8c8cc", ink="#3a3a3a"):
    return (path("M-6 -16 C10 -20 24 -12 26 0 C27 8 22 14 14 16 L4 16 C-2 12 -6 4 -6 -16 Z", c, stroke=ink, sw=1) +
            path("M-4 -10 C-22 -18 -30 0 -18 10 C-10 16 -4 8 -10 2", "none", stroke=horn, sw=6, cap="round") +
            circle(12, -4, 2, ink))


# --------------------------------------------------------------- colleges

plate("2022 National Championship Ole Miss Baseball",
      emb(path("M14 46 L78 46 L74 92 L46 104 L18 92 Z", "#1d2a6e", stroke=RED, sw=2.5),
          text(46, 62, "Ole Miss", 9, RED, "700", SCRIPT), text(46, 74, "NATIONAL", 7, WHITE, "800"),
          text(46, 85, "CHAMPIONS", 9.5, WHITE, "900", CONDENSED), text(46, 95, "20 ⚾ 22", 6.5, WHITE, "800")),
      cd="HT", cc=RED, t="CHAMPIONS", tc="#1d2a6e", tf=SANS, ts=14, county="00", hc="#1d2a6e", ty=134)
plate("Alcorn State University", emb(seal(GOLD, "#f6e8c0", PURPLE, PURPLE)), s="00000", sx=178, hc=PURPLE,
      t="KNOWLEDGE & CHARACTER", tc="#7a6a8a", ts=9)
plate("Auburn University", emb(L("AU", 46, 92, 46, "#1d2a6e", edge="#e8702a", sw=2, sx=1.1)), sc="#1d2a6e",
      cd="AU", t="AUBURN", tc="#1d2a6e", tf=SCRIPT, ts=18, tw="700", hc="#1d2a6e")
plate("Belhaven University",
      emb(circle(46, 76, 22, "#2a7a3a"), circle(46, 76, 17, WHITE), L("B", 46, 90, 36, "#2a7a3a"),
          *[g(path("M0 0 C4 -6 10 -6 12 0 C8 4 4 4 0 0 Z", "#2a7a3a"), 46 + dx, 76 + dy, 1, rotate=r)
            for dx, dy, r in ((-24, -16, -40), (16, -22, 30), (-28, 6, 160))]),
      s="0B000", sx=176, bands=(bottom("#1f7a3a"),), t="BELHAVEN UNIVERSITY", tc=WHITE, ts=11, hc="#1f7a3a", county=None)
plate("Delta State University",
      emb(path("M4 4 L64 4 C80 40 80 110 64 146 L4 146 Z", "#1f7a4a"), text(36, 70, "DELTA", 17, WHITE, "700", SERIF),
          text(36, 88, "STATE", 17, WHITE, "700", SERIF), rect(18, 124, 22, 7, WHITE)),
      s="00000", sx=178, t="Go Statesmen", tc="#1f7a4a", tf=SCRIPT, ts=16, hc="#1f7a4a", month=False)
plate("Holmes Community College",
      emb(L("H", 44, 98, 56, "#c8202a", sx=1.2), L("Holmes", 40, 80, 17, INK, SCRIPT, rotate=-14, weight="700")),
      cd="HC", t="No Place Like Holmes", tc=INK, ts=10, tf=SANS, county="00")
plate("Jackson State University",
      emb(L("JSU", 46, 86, 32, "#1d2a6e", SERIF, edge=WHITE, sw=.6, weight="700", sx=.9),
          text(46, 98, "JACKSON STATE", 5.5, "#1d2a6e", "700")),
      s="00000", sx=180, bands=(top_band("#1d2a5a"), bottom("#3ab0e0")), hc=WHITE, t="THEE I LOVE", tc=WHITE, ts=12,
      tf=SANS, county=None)
plate("Louisiana State University", emb(g(tiger_face(), 46, 66, 1.05), L("LSU", 46, 108, 24, "#4a2a8a", edge=GOLD, sw=1)),
      s="00000", sx=178, bands=(bottom(GOLD),), t="GEAUX TIGERS", tc="#4a2a8a", tf=SANS, ts=12, hc="#4a2a8a")
plate("Millsaps College",
      emb(path("M24 50 L68 50 L68 80 C68 94 56 102 46 106 C36 102 24 94 24 80 Z", "#e8e8f0", stroke="#4a4a6a", sw=1.6),
          path("M46 50 L46 106 M24 76 L68 76", "none", stroke="#4a4a6a", sw=1.2), star(35, 63, 5, "#4a2a8a"),
          path("M52 84 L62 94 M62 84 L52 94", "none", stroke="#4a2a8a", sw=2)),
      s="0P000", sc=PURPLE, sx=170, t="MILLSAPS", tc=PURPLE, tf=SERIF, ts=20, tw="400")
plate("Mississippi College",
      emb(g(path("M30 50 L62 50 L62 76 C62 90 52 98 46 100 C40 98 30 90 30 76 Z", "#1d3a8a", stroke=GOLD, sw=2) +
            circle(46, 70, 9, GOLD) + rect(38, 82, 16, 4, GOLD), -14, -24, 1.3)),
      s="", t="Mississippi College", tc="#3a4a7a", tf=SERIF, ts=16, tw="400", county="00")
plate("Mississippi State University",
      emb(L("M", 52, 98, 60, MAROON, sx=1.05), rect(16, 70, 72, 14, MAROON, stroke=WHITE, sw=1.5),
          text(52, 81.5, "STATE", 12, WHITE, "800", SERIF)),
      s="", t="MISSISSIPPI STATE", tc=MAROON, ts=13, tw="400", county="00",
      extra=lambda k: tag(k, "UNIVERSITY", MAROON, 6, SERIF, "700", y=141))
plate("Mississippi University for Women",
      emb(rect(4, 4, 62, 142, "#2a3a7a"), L("W", 35, 92, 44, WHITE, SERIF, weight="400"),
          text(35, 112, "muw.edu", 9, WHITE, "500")),
      s="00000", sx=180, t="LONG BLUE LINE", tc="#2a3a7a", ts=11, tw="400", month=False)
plate("Mississippi Valley State University",
      emb(circle(42, 76, 23, "#e8f0e0", stroke="#4a7a3a", sw=2.5), L("Valley", 42, 82, 15, "#4a7a3a", SCRIPT,
                                                                       weight="700", rotate=-20)),
      s="00V00", sc="#c8202a", sx=180, hc="#c8202a", t="MISSISSIPPI VALLEY", tc="#4a7a3a", ts=9, tf=SCRIPT, ty=124,
      extra=lambda k: tag(k, "STATE UNIVERSITY", "#4a7a3a", 9, SCRIPT, "700", y=134))
plate("MSU Baseball Championship",
      emb(L("M", 46, 96, 50, WHITE, sx=1.05), rect(14, 68, 64, 12, WHITE), text(46, 78.5, "STATE", 10, MAROON, "800", SERIF),
          text(46, 112, "2021 NCAA CWS", 5, WHITE, "700")),
      sc=WHITE, cd="NC", face="#6a1424", hc=WHITE, t="2021 NATIONAL CHAMPIONS", tc=WHITE, ts=11, tf=SLAB, county="00",
      month=False, year_c="#3a0a14")
plate("Ole Miss Welcome Home", emb(L("Ole", 40, 72, 28, "#1d2a6e", SCRIPT, edge=RED, sw=.8, weight="700"),
                                   L("Miss", 50, 100, 28, RED, SCRIPT, edge="#1d2a6e", sw=.8, weight="700")),
      s="", cd="OM", cc="#1d2a6e", t="WELCOME HOME", tc="#7a8090", tf=SERIF, ts=11, county="00")
plate("Ole Miss", emb(L("Ole", 34, 70, 32, RED, SCRIPT, weight="700"), L("Miss", 44, 102, 32, RED, SCRIPT, weight="700")),
      s="0A00R", sc="#1d2a6e", sx=180, sfit=158, t="HOTTY TODDY", tc=RED, tf=SANS, ts=12, tw="800", county="00",
      hc="#1d2a6e")
plate("Rust College", emb(g(building("#2a3a8a", 5, 40, 52), 42, 76)), s="0R000", sc="#2a3a8a", sx=172,
      t="RUST COLLEGE", tc="#2a3a8a", tf=SERIF, ts=17, tw="400")
plate("Southern Miss", emb(path("M8 92 C10 70 30 56 54 58 C68 59 78 64 86 70 L72 74 L80 82 C70 84 60 80 54 84 C44 92 30 94 22 104 "
               "C20 98 14 96 8 92 Z", GOLD, stroke="#1a1a1a", sw=2),
          path("M60 62 L88 70 L76 76 Z", "#1a1a1a"), circle(58, 68, 3, "#1a1a1a"),
          path("M20 80 C30 74 40 74 48 78 M18 90 C28 84 38 84 46 88", "none", stroke="#8a6a10", sw=1.6)), s="00000", sx=180,
      bands=(bottom("#1a1a1a"),), t="SOUTHERN MISS", tc=GOLD, tf=SANS, ts=13, tw="900", tstyle="italic")
plate("Tougaloo College",
      emb(path("M18 104 L18 70 C18 50 66 50 66 70 L66 104", "none", stroke="#c8202a", sw=4),
          path("M28 104 L28 72 C28 60 56 60 56 72 L56 104", "none", stroke="#c8202a", sw=2),
          text(42, 86, "Tougaloo", 7, "#1d3a8a", "400", SCRIPT)),
      s="0T000", sc="#2a3a8a", sx=176, t="TOUGALOO COLLEGE", tc="#7a8090", tf=SERIF, ts=12, tw="400")
plate("University of Alabama", emb(L("A", 44, 102, 64, "#9a1a2a", SCRIPT, weight="700")), cd="CT", cc="#9a1a2a",
      bands=(bottom("#9a1a2a"),), t="ROLL TIDE", tc=WHITE, tf=SERIF, ts=13, tw="700")
plate("University of Memphis", emb(L("M", 46, 100, 54, "#1d4a9a", edge="#1a2a4a", sw=2)), cd="MU", cc="#1a2a4a",
      bands=(bottom("#1d2a5a", y0=118, y1=126),), t="MEMPHIS", tc="#8a8e98", tf=SERIF, ts=10, tw="400", ty=134)
plate("William Carey University", emb(g(building("#5a6070", 6, 46, 46), 44, 74)), s="000000", sx=180,
      t="CAREY", tc="#c8202a", tf=SERIF, ts=17, tw="400")

# ------------------------------------------------------- school districts

plate("Biloxi Public School District",
      emb(path("M10 76 L32 58 L72 64 L84 76 L72 88 L32 94 Z", WHITE, stroke=RED, sw=3), L("B", 50, 88, 26, RED)),
      cd="BR", bands=(bottom(RED, "#1d2a6e"),), t="BILOXI  INDIANS", tc=WHITE, ts=11)
plate("Booneville School District",
      emb(path("M30 56 C40 46 56 46 62 58 L66 74 C66 90 56 100 44 100 C34 98 28 88 28 76 Z", "#1d4aa0", stroke="#0a1a4a",
               sw=1.2), path("M30 56 L24 42 L38 52 M60 56 L66 42 L54 52", "#1d4aa0"),
          circle(40, 70, 2.4, WHITE), circle(54, 70, 2.4, WHITE), path("M38 86 C44 90 50 90 56 86", "none", stroke=WHITE, sw=2)),
      sc="#1d4aa0", cd="BO", bands=(bottom("#1d4aa0", GOLD),), t="BOONEVILLE SCHOOLS", tc=WHITE, ts=11)
plate("Columbia School District",
      emb(g(panther("#1d2a6e", "#0a0a2a"), 44, 70, 1.05), text(42, 106, "WILDCATS", 9, "#1d2a6e", "900")),
      cd="CS", cc="#1d2a6e", bands=(top_band("#1d2a6e"), bottom(GOLD)), hc=WHITE, t="COLUMBIA SCHOOL DISTRICT",
      tc="#1d2a6e", ts=9, tf=SANS, county=None)
plate("Columbus Municipal School District",
      emb(g(bird_head("#4a2a8a"), 44, 74, 1.2), L("C", 32, 80, 18, WHITE, edge="#1a1a1a", sw=1)),
      cd="FS", cc="#4a2a8a", bands=((130, 135, "#4a2a8a"), (135, 140, GOLD), (140, 145, "#4a2a8a")), t="CMSD",
      tc="#4a2a8a", ts=12, tf=SERIF, ty=127, county="00")
plate("East Central Attendance Center", emb(L("E", 30, 98, 54, MAROON, SLAB), L("C", 62, 104, 54, MAROON, SLAB)),
      cd="JC", bands=(bottom("#b8bcc4"),), t="HORNETS", tc=MAROON, tf=SANS, ts=14, tw="900", tstyle="italic",
      county="00")
plate("Enterprise School District", emb(oval_letter("E", 46, 76, 30, 20, "#1a1a1a", WHITE, "#1a1a1a")), cd="EB",
      t="Enterprise School District", tc=INK, tf=SANS, ts=9, county="00")
plate("George County School District", emb(L("G", 34, 98, 56, MAROON, SERIF), L("C", 60, 104, 52, MAROON, SERIF)),
      cd="RP", cc=MAROON, bands=(bottom(MAROON),), t="GO REBELS!!", tc=WHITE, tf=SANS, ts=12, county="00")
plate("Gulfport School District", emb(oval_letter("G", 46, 76, 32, 18, GOLD, "#1d3a8a", WHITE)), cd="GA", cc="#1d3a8a",
      bands=(bottom("#1d3a8a"),), t="Gulfport School District", tc=GOLD, ts=11)
plate("Hattiesburg School District", emb(L("H", 46, 104, 70, "#2a1a3a", edge=GOLD, sw=2, sx=1.5)), cd="HG",
      cc=PURPLE, t="SUPPORTING HATTIESBURG PUBLIC SCHOOLS", tc=PURPLE, tf=SANS, ts=7)
plate("Lafayette County School District", emb(L("Dores", 44, 86, 26, "#c8202a", SCRIPT, edge="#7a0a0a", sw=.8, weight="700")),
      sc="#c8202a", cd="LS", bands=(bottom(GOLD),), t="Lafayette School District", tc="#c8202a", ts=10)
plate("Laurel School District",
      emb(circle(44, 78, 24, "#f2c020", stroke="#c8202a", sw=3), g(panther("#e8a020", "#7a1a0a"), 44, 78, .7)),
      cd="LL", cc="#c8202a", bands=((3.8, 46, "#f2c020"), bottom("#9a1a2a")), t="LAUREL TORNADOES", tc=GOLD, ts=11,
      hc="#c8202a", county="00")
plate("Meridian Public School District",
      emb(L("M", 46, 102, 60, "#1d4aa0", edge="#0a2a6a", sw=1.4), L("Cats", 46, 86, 18, WHITE, SCRIPT, weight="700")),
      cd="MD", t="MERIDIAN PUBLIC SCHOOLS", tc="#3a4a6a", tf=SANS, ts=8, county="00")
plate("Oxford School District",
      emb(L("O", 42, 102, 60, "#1d2a6e", edge=GOLD, sw=1.2),
          path("M60 50 L48 76 L58 76 L44 104 L70 70 L60 70 L72 50 Z", GOLD, stroke="#1d2a6e", sw=1)),
      sc="#1d2a6e", cd="OX", t="Oxford School District", tc="#1d2a6e", tf=SCRIPT, ts=12, tw="700")
plate("Pearl School District", emb(g(pirate("#1a1a1a"), 46, 76, 1.5)), cd="FP", bands=(bottom(GOLD),),
      t="Pearl Public Schools", tc=INK, tf=SCRIPT, ts=13, tw="700")
plate("Petal School District", emb(g(panther(), 46, 76, 1.3)), s="", cd="SP", cx=254, bands=(bottom("#d8302a"),),
      t="PETAL SCHOOLS", tc=WHITE, tf=SANS, ts=15, tw="900", tstyle="italic", county=None)
plate("Poplarville Public School District", emb(g(hornet(), 46, 74, 1.25)), cd="HN", face="#f2f2ea",
      bands=((116, 146.2, "#2a5a3a"),), t="Hornet Nation", tc=WHITE, tf=SCRIPT, ts=15, ty=137, county="00",
      extra=lambda k: tag(k, "P O P L A R V I L L E", WHITE, 7, SERIF, "700", y=118))
plate("Rankin County School District",
      emb(rect(42, 86, 7, 20, "#5a3a1a"), *[circle(46 + dx, 68 + dy, 11, c) for (dx, dy), c in
                                            zip(((-18, 6), (18, 6), (-10, -10), (10, -10), (0, 2), (0, -18)),
                                                ("#2a8a3a", "#3a9a3a", "#2a7a2a", "#4aa04a", "#2a8a3a", "#3a9a3a"))]),
      cd="RD", t="RANKINCOUNTYSCHOOLS", tc=INK, tf=SANS, ts=8)
plate("South Panola School District", emb(seal("#c8202a", "#e8f0f8", "#1d3a8a", "#1d3a8a", r=24)), s="00000",
      sc="#1d5aa0", sx=176, cd="EF", cc="#1d5aa0", t="South Panola", tc="#1d3a8a", tf=SCRIPT, ts=16, tw="700")
plate("Stone County School District", emb(g(panther("#e8e8e8", "#3a3a3a"), 46, 76, 1.1),
                                          L("Tomcats", 40, 50, 11, INK, SCRIPT, weight="700", rotate=-10)),
      cd="GO", cc="#1d2a6e", bands=(bottom("#2a2a6a"),), t="STONE COUNTY", tc=WHITE, tf=SANS, ts=11, tw="800", county="00")
plate("Tupelo Public School District",
      emb(path("M20 58 L72 58 L72 68 L52 68 L52 104 L40 104 L40 68 L20 68 Z", GOLD, stroke="#1d2a6e", sw=1.4),
          path("M14 92 C26 80 40 80 56 92 C40 88 28 90 14 98 Z", "#1d2a6e")),
      sc="#3a3a3a", cd="TS", cc="#1d2a6e", bands=(bottom("#f2e030"),), t="Tupelo Public Schools", tc="#1d2a6e",
      tf=SANS, ts=10)

# ------------------------------------------------------------ high schools

plate("Gentry High School", emb(g(ram_head(), 44, 74, 1.4), text(30, 96, "Gentry High", 7, MAROON, "700", SCRIPT)),
      cd="GH", cc=MAROON, bands=(top_band(MAROON), bottom("#a89ab8")), hc=WHITE, t="Mighty Mighty Rams", tc=WHITE,
      ts=10, county=None)
plate("Germantown High School",
      emb(path("M26 56 L26 80 C26 96 66 96 66 80 L66 56 L56 56 L56 80 C56 86 36 86 36 80 L36 56 Z", "#9a1a2a",
               stroke="#5a0a14", sw=1)),
      cd="GT", cc="#9a1a2a", bands=(bottom("#9a1a2a"),), t="MAVERICKS", tc="#e8e0e0", tf=SERIF, ts=13, tw="400")
plate("Lanier High School",
      emb(text(16, 66, "L", 16, "#c8202a", "700", SCRIPT), text(18, 90, "H", 16, "#c8202a", "700", SCRIPT),
          text(18, 114, "S", 16, "#c8202a", "700", SCRIPT), g(sh.dog_head("#9a9aa0", "#5a5a60"), 34, 56, 1.2)),
      sc="#c8202a", cd="NA", t="LANIER HIGH SCHOOL", tc="#c8202a", tf=CONDENSED, ts=14, tw="700")
plate("Madison Jaguars",
      emb(circle(46, 84, 14, "#f28a2a"), *[circle(46 + dx, 64 + dy, 6.5, "#f28a2a") for dx, dy in ((-17, 0), (-6, -8),
                                                                                                   (6, -8), (17, 0))]),
      cd="MJ", cc="#f28a2a", bands=(bottom("#1d2a5a", "#f28a2a"),), t="JAGUARS", tc="#f28a2a", tf=SANS, ts=12, tw="900",
      tstyle="italic")
plate("Magnolia Heights School", emb(L("M", 34, 98, 52, "#c8202a", SERIF, edge="#1d2a6e", sw=1.5, weight="700"),
                                     L("H", 58, 106, 48, "#1d2a6e", SERIF, edge=WHITE, sw=.6, weight="700")),
      cd="MH", cc="#1d2a5a", bands=(top_band("#1d2a5a"), bottom("#1d2a5a")), hc=WHITE, t="MAGNOLIA HEIGHTS SCHOOL",
      tc=WHITE, ts=11, tw="400", county=None)
plate("Neshoba Central Rockets",
      emb(L("C", 46, 102, 66, "#1d5ab0", edge="#c8202a", sw=2), path("M14 70 L80 56 L76 64 L16 76 Z", "#c8202a")),
      sc="#1d5ab0", cd="ON", cc="#1d5ab0", bands=(bottom("#e0202a"),), t="NESHOBA CENTRAL ROCKETS", tc=WHITE, tf=SLAB,
      ts=11, hc="#1d5ab0", county="00")
plate("Oak Grove School", emb(seal(GOLD, "#f6ecc8", MAROON, "#2a6a2a"), text(46, 86, "OG", 26, MAROON, "400", BLOCK),
          rect(22, 96, 48, 9, MAROON), text(46, 103, "WARRIORS", 7, GOLD, "800")),
      cd="OG", bands=(bottom("#f2d880"),), t="Oak Grove Schools", tc=MAROON, ts=10)
plate("Ocean Springs Athletic Foundation",
      emb(L("O", 38, 98, 54, "#1d6ac0", edge="#0a2a6a", sw=1.2), L("S", 54, 98, 54, "#1d6ac0", edge=WHITE, sw=1.6)),
      cd="OS", cc="#9aa0aa", t="GREYHOUNDS", tc="#7a8090", tf=SERIF, ts=11)
plate("Olive Branch High School",
      emb(rect(16, 50, 54, 50, "#f2e040"), L("OB", 42, 84, 26, "#1a1a1a", SERIF, weight="700"),
          line(18, 104, 66, 52, "#5a5a5a", 2.2), line(22, 52, 70, 104, "#5a5a5a", 2.2)),
      sc="#1d3a8a", cd="OB", t="OLIVE BRANCH HIGH SCHOOL", tc=INK, tf=SANS, ts=7)
plate("Ridgeland High School",
      emb(path("M28 56 L64 56 L64 82 C64 96 54 102 46 106 C38 102 28 96 28 82 Z", "#1d2a6e", stroke="#9aa0aa", sw=1.6),
          text(46, 86, "TITANS", 9, WHITE, "900", CONDENSED), line(46, 46, 46, 64, "#9aa0aa", 3)),
      s="00000", sx=176, cd="RS", cc="#1d2a6e", t="RIDGELAND TITANS", tc="#1d2a6e", tf=SANS, ts=11)
plate("St. Martin High School",
      emb(g(hornet(), 44, 80, 1.05), L("Yellow", 34, 54, 11, INK, SCRIPT, weight="700", rotate=24),
          L("Jackets", 40, 110, 11, INK, SCRIPT, weight="700")),
      cd="YJ", cc="#1d2a6e", bands=(bottom("#f2e030"),), t="St. Martin", tc="#1d2a6e", tf=SCRIPT, ts=17, county="00")
plate("St. Patrick High School", emb(L("S", 36, 100, 56, "#1f5a3a"), L("P", 58, 102, 56, "#1f5a3a", edge=WHITE, sw=1.4)),
      cd="ST", t="FIGHTING IRISH", tc="#1f5a3a", tf=SERIF, ts=13, tw="400", county="00")
plate("Starkville-Oktibbeha Football",
      emb(circle(46, 76, 26, "#f6e080", stroke="#1a1a1a", sw=1.2), g(hornet(), 46, 76, 1.05)),
      cd="SO", cc="#e8b020", face="#f4d050", t="Starkville Oktibbeha Schools", tc=INK, tf=SANS, ts=9, county="00")
plate("Vancleave Home Run Club",
      emb(L("V", 44, 104, 66, "#1d3a8a", SERIF, weight="700"), line(52, 108, 72, 66, "#9a9aa0", 4)),
      cd="VB", cc="#1d6ac0", t="VANCLEAVE", tc="#2a3a8a", tf=SERIF, ts=16, tw="400")
plate("West Jones High School", emb(g(sh.horse_running("#1f6a2a"), 8, 54, .64)), sc="#1f6a2a", cd="WJ", cc=GOLD,
      bands=(bottom("#1f5a2a", GOLD),), t="WEST JONES MUSTANGS", tc=GOLD, tf=SANS, ts=11, tw="900")
plate("West Lauderdale Knights",
      emb(path("M20 52 L72 52 L72 78 C72 94 58 102 46 106 C34 102 20 94 20 78 Z", "#d8202a", stroke="#1a1a1a", sw=1.6),
          L("W", 46, 90, 32, "#1a1a1a", SCRIPT, weight="700")),
      cd="KN", bands=(bottom("#e0202a"),), t="WEST LAUDERDALE KNIGHTS", tc=WHITE, ts=9)
