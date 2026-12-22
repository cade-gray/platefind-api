"""Mississippi organisation, cause, wildlife and heritage plates, drawn against
the Department of Revenue's specialty plate gallery. The frame is ms.py's.

The Department of Wildlife, Fisheries and Parks series shares one layout: the
animal at the left, a deep green serial, a W code and "Conserving Wildlife" in
red script along the bottom."""

import math

from kit import BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, ellipse, g, line, path, poly, rect, star, text, W
from ms import FACE, INK, NAVY, RED, GREEN, plate, emb, band, tag, head, hung, frame, serial, code, ms
from ms_schools import L, seal, bottom, top_band, building, hornet, oval_letter
from la import us_flag, wheelchair
from la_orgs import eastern_star, square_compass, ribbon, police_star, badge, maltese
from la_special import trefoil, star_of_life, golfer, crane, books, apple
from la_more import gear, oak, cyclist, child_prayer, two_children
from la_college import round_seal, fleur, scales, tiger_face
import shapes as sh

WHITE = "#ffffff"
WG = "#1f5a3a"        # the wildlife series' serial green
PINK = "#e2457a"


def put(body, w, h, cx=46, cy=76, size=60):
    """Fit a top-left-origin drawing of w x h into a size box centred on (cx, cy)."""
    s = size / max(w, h)
    return g(body, round(cx - w * s / 2, 2), round(cy - h * s / 2, 2), round(s, 3))


def wildlife(design, animal, cd, s="0000"):
    plate(design, emb(animal), s=s, sc=WG, cd=cd, cc=WG, t="Conserving Wildlife", tc="#c8202a", tf=SCRIPT, ts=14)


wildlife("Wildlife Bass", g(sh.bass("#4a5a3a", "#e0dcc0", "#2a3a2a"), 0, 46, .95), "WB")
wildlife("Wildlife Butterfly",
         path("M44 76 C30 50 12 48 12 62 C12 74 30 78 44 76 C30 82 16 92 22 102 C30 108 40 92 44 76 C48 92 58 108 66 102 "
              "C72 92 58 82 44 76 C58 78 76 74 76 62 C76 48 58 50 44 76 Z", "#f2d020", stroke="#1a1a1a", sw=2.4) +
         path("M44 70 L44 92", "none", stroke="#1a1a1a", sw=3), "WY")
wildlife("Wildlife Deer", put(sh.deer_head(), 90, 90, 44, 72, 72), "WD")
# The existing "Wildlife" row stands for the whole Wildlife, Fisheries and Parks series; drawn with its deer.
wildlife("Wildlife", put(sh.deer_head(), 90, 90, 44, 72, 72), "WD")
wildlife("Wildlife Hummingbird", put(sh.hummingbird(), 60, 40, 40, 64, 56) +
         path("M30 104 C34 90 40 84 50 80 M42 104 C44 94 50 90 58 92", "none", stroke="#3a7a3a", sw=2.5) +
         circle(58, 92, 4, "#c8202a"), "WH")
wildlife("Wildlife Lab", put(sh.dog_sitting("#1a1a1a", "#000000"), 52, 62, 44, 76, 64), "WL")
wildlife("Wildlife Mallard", put(sh.duck_head_outline("#2a6a3a"), 60, 50, 44, 66, 50) +
         path("M20 82 C30 76 54 76 70 84 C56 100 32 100 20 82 Z", "#8a6a4a"), "WM")
wildlife("Wildlife Rabbit", path("M22 100 C14 90 20 72 36 70 L32 46 C36 44 40 56 42 68 L48 50 C52 50 50 64 48 72 "
                                 "C60 76 64 92 56 102 Z", "#8a6a4a") + circle(40, 78, 2, "#1a1a1a") +
         put(sh.hummingbird("#6a5a4a", "#6a5a4a"), 60, 40, 30, 40, 26), "WR", "SMPL")
wildlife("Wildlife Speckled Trout", g(put(sh.trout("#7a8a8a", "#d8dcd8", "#2a2a2a"), 280, 70, 0, 0, 74), 44, 76,
                                       rotate=-55), "WS")
wildlife("Wildlife Turkey", put(sh.turkey(), 70, 60, 44, 76, 66), "WT", "A000")
plate("Wildlife Federation",
      emb(path("M18 84 C18 66 34 58 48 62 C62 66 70 76 72 84 L58 88 C48 94 30 94 18 84 Z", "#7a3a1a"),
          path("M18 70 C24 56 40 54 50 62 L44 72 C36 68 26 68 18 74 Z", "#1f5a2a"), circle(36, 66, 2, "#c8202a"),
          path("M14 74 L8 78 L16 80 Z", "#c8202a")),
      sc=INK, cd="WF", cc=RED, t="WILDLIFE FEDERATION", tc="#2a7a3a", tf=SANS, ts=10, hc="#1f6a4a")
plate("Wildlife Enforcement",
      emb(rect(4, 4, 76, 142, "#6a6a4a"), *[ellipse(10 + (i * 37) % 68, 10 + (i * 53) % 136, 9, 5, c, rotate=i * 40)
                                              for i, c in zip(range(26), ["#4a4a2a", "#8a7a5a", "#3a3a2a"] * 9)],
          circle(42, 72, 24, "#2a6aa0", stroke="#c8a040", sw=3), path("M24 80 L34 66 L42 74 L50 62 L60 80 Z", "#3a7a3a"),
          circle(46, 62, 5, "#f2c020")),
      cd="WO", t="PROTECT & PRESERVE", tc=INK, tf=SERIF, ts=10, hc="#2a6a3a", month=False)
plate("Ducks Unlimited", emb(put(sh.duck_head_outline("#1d3a6a"), 60, 50, 42, 62, 56),
                             text(40, 100, "DUCKS", 11, "#3a4a6a", "400", SERIF),
                             text(40, 112, "UNLIMITED", 11, "#3a4a6a", "400", SERIF)),
      sc=WG, cd="DU", cc=WG, t="Wetlands Conservation", tc="#c8202a", tf=SCRIPT, ts=13)
plate("Delta Waterfowl", emb(path("M10 84 C24 66 46 62 70 70 L84 64 L78 76 C60 86 34 88 10 84 Z", "#3a3a3a"),
                             path("M54 70 L70 52 L66 72 Z", "#6a5a4a"), text(44, 102, "DELTA WATERFOWL", 6, INK, "700")),
      s="000", sx=180, cd="DW", t="The Future of Waterfowl", tc=INK, tf=SERIF, ts=10, tw="400")
plate("Coastal Conservation",
      emb(path("M8 80 C20 60 50 56 70 72 L84 60 L82 92 L70 82 C50 98 22 98 8 80 Z", "#e0302a"),
          circle(24, 74, 3, WHITE)),
      cd="FM", bands=(top_band("#2a6ab0"), (104, 136, "#2a7ab8")), hc=WHITE, t="KEEPIN' IT COASTAL", tc=WHITE,
      tf=SANS, ts=10, county=None)
plate("Kemp's Ridley Sea Turtle",
      emb(path("M22 76 C22 60 70 60 70 76 C70 90 22 92 22 76 Z", "#4a6a3a", stroke="#1a2a1a", sw=1.2),
          *[path(d, "#6a8a5a") for d in ("M24 66 L8 54 L14 70 Z", "M66 66 L82 54 L76 70 Z", "M26 86 L12 96 L28 92 Z",
                                          "M66 86 L80 96 L64 92 Z")],
          circle(78, 74, 7, "#6a8a5a"), path("M34 70 L58 70 M34 80 L58 80 M46 64 L46 88", "none", stroke="#2a3a1a", sw=1)),
      cd="KR", bands=((112, 136, "#3ab0c0"),), t="Save Our Turtles", tc=INK, tf=SANS, ts=11)
plate("Protect the Dolphin",
      emb(circle(30, 70, 22, "#f2d090"), path("M28 50 L28 96 M22 56 L34 56", "none", stroke="#3a3a3a", sw=3),
          path("M30 96 C34 70 54 58 76 62 L86 56 L82 66 C70 76 52 82 42 98 Z", "#3a4a5a"),
          path("M48 102 C54 84 66 78 82 82 L80 90 C70 92 60 96 56 104 Z", "#5a6a7a")),
      cd="PD", bands=((112, 136, "#2a8ab0"),), t="Protect Our Dolphins", tc=WHITE, tf=SANS, ts=10)
plate("Protect the Shark",
      emb(path("M6 80 C24 62 56 58 82 66 L88 58 L88 76 C60 92 30 94 6 80 Z", "#5a6a7a"),
          path("M42 62 L50 44 L56 62 Z", "#5a6a7a"), path("M12 82 C30 84 50 84 70 78", "none", stroke=WHITE, sw=2)),
      cd="SG", bands=((108, 136, "#2a9ab0"),), t="Protect Our Gulf", tc=INK, tf=SANS, ts=10, county="00")
plate("Mississippi Aquarium",
      emb(path("M4 40 C40 20 60 60 90 50 L90 146 L4 146 Z", "#cfe8e0"),
          path("M10 110 C20 80 50 70 76 80 C64 96 40 110 10 110 Z", "#5a8a8a"),
          path("M20 60 C30 48 50 46 60 56", "none", stroke="#2a7a7a", sw=4)),
      bands=((114, 146.2, "#2a7a8a"),), cd="3P", t="MISSISSIPPI AQUARIUM", tc=WHITE, tf=SANS, ts=9, county="00",
      month=False, ty=136)
plate("Jackson Zoo", emb(circle(44, 76, 26, "#6ab0d8"), g(tiger_face(), 44, 78, .95)), cd="JZ", cc="#e8a020",
      t="THE JACKSON ZOO", tc=RED, tf=SANS, ts=9, hc=RED)
plate("Soil Conservation", emb(*[g(sh.sunflower(0, 0, 9, "#f2c230", "#5a3a1a"), 30 + dx, 60 + dy) for dx, dy in
                                 ((0, 0), (20, -6), (10, 16), (30, 12))],
                               line(40, 76, 44, 108, "#3a6a2a", 2.4), line(56, 70, 50, 108, "#3a6a2a", 2.4)),
      sc=WG, cd="SC", cc=WG, t="Conservation Education", tc=RED, tf=SCRIPT, ts=13)
plate("Forestry Association",
      emb(line(44, 108, 44, 60, "#6a4a2a", 3), *[line(44, 66 + i * 6, 44 + d * (14 - i), 60 + i * 6, "#3a7a3a", 2)
                                                  for i in range(6) for d in (-1, 1)],
          path("M30 108 C34 96 40 92 44 96 C48 92 54 96 58 108 Z", "#e0602a")),
      s="", cd="FA", cc=GREEN, t="First In Forestry", tc=RED, tf=SCRIPT, ts=13, hc=GREEN)
plate("Mississippi Loggers Association",
      emb(rect(12, 76, 60, 22, "#8a2a2a"), rect(18, 62, 30, 16, "#6a2a2a"), circle(24, 100, 7, "#1a1a1a"),
          circle(60, 100, 7, "#1a1a1a"), text(36, 56, "LOGGERS", 10, "#3a3a3a", "400", SCRIPT)),
      s="000", sx=176, sc="#3a6a3a", cd="ML", t="Sustaining Mississippi's Forests, Economy & Communities", tc=INK,
      tf=SANS, ts=6.5)
plate("Farm Families of Mississippi",
      emb(circle(40, 74, 22, "#2a6aa0"), path("M18 80 C30 66 50 66 62 80 L62 86 C50 98 30 98 18 86 Z", "#3a8a3a"),
          path("M40 70 C46 56 60 54 66 58 C62 70 50 74 40 70 Z", "#4aa04a"),
          path("M60 90 C80 80 110 84 130 96 L60 100 Z", "#e8e0c8")),
      cd="AG", t="FARM FAMILIES OF MS", tc=INK, tf=SANS, ts=9)
plate("Mississippi Sweet Potato",
      emb(path("M18 50 L52 46 L62 60 L56 76 L66 96 L40 100 L22 90 L20 70 Z", "#2a7a3a"),
          ellipse(42, 84, 18, 10, "#c8602a", rotate=-20), text(30, 46, "MISSISSIPPI", 6, INK, "700", SERIF, rotate=-24),
          text(42, 112, "SWEET POTATOES", 5, INK, "800")),
      sc=WG, sx=164, cd="SW", cc=WG, t="MSSweetpotato.org", tc=WG, tf=CONDENSED, ts=16, tw="500", hc=WG, county=None,
      month=False, year=False)
plate("Cattlemen's Foundation",
      emb(rect(10, 50, 54, 50, "#e8f0a0"), path("M14 96 L18 80 C22 72 40 70 52 74 L58 90 L56 96 Z", "#1a1a1a"),
          path("M28 66 L34 54 L38 66 Z", "#1a1a1a"), circle(34, 52, 4, "#1a1a1a")),
      sc=WG, cd="CF", cc=WG, t="Our Heritage", tc=INK, tf=SCRIPT, ts=13)
plate("Mississippi State Equine Association", emb(put(sh.horse_head("#1a1a1a", "#1a1a1a"), 70, 100, 40, 76, 74)),
      cd="ME", t="SADDLE UP", tc=RED, tf=BLOCK, ts=16, tw="400")
plate("National Wild Turkey Federation",
      emb(put(sh.turkey(), 70, 60, 40, 72, 56), text(40, 104, "NWTF", 9, "#5a4a2a", "900")),
      cd="NT", bands=((3.8, 40, "#c8bc98"), (112, 136, "#5a6a3a")), t="SAVE THE HABITAT. SAVE THE HUNT.", tc=WHITE,
      tf=SANS, ts=8)
plate("Mississippi State Parks",
      emb(path("M4 30 L92 30 L92 118 L4 118 Z", "#e8a050"), path("M4 70 C30 50 60 60 92 50 L92 118 L4 118 Z", "#3a8ab0"),
          path("M10 118 L10 60 L22 40 L34 60 L34 118 Z", "#2a5a2a"), text(54, 84, "ALWAYS", 7, RED, "700", SERIF),
          text(54, 93, "IN SEASON", 7, RED, "700", SERIF)),
      cd="PK", t="SUPPORT STATE PARKS", tc=INK, tf=SANS, ts=10, county="00")
plate("Pearl River Valley Water",
      emb(path("M4 40 L96 40 L96 112 L4 112 Z", "#e8f0f0"), circle(46, 60, 14, "#f2c020", .7),
          text(44, 92, "REZ", 22, "#c8a040", "400", SERIF)),
      cd="RZ", cc="#e8a020", bands=((114, 136, "#f2b820"),), t="BARNETT RESERVOIR", tc=INK, tf=SANS, ts=10,
      hc="#e8b020")

# ---------------------------------------------------------- organisations

plate("4-H Club", emb(g(trefoil("#2a9a3a"), 40, 72, 1.3), star(40, 72, 4, WHITE)), s="", cd="4H", cx=264,
      t="The Power of YOUth", tc="#2a9a3a", tf=SCRIPT, ts=14)
plate("Amateur Radio",
      emb(line(44, 44, 44, 110, "#3a3a3a", 2), path("M44 44 L28 110 M44 44 L60 110 M34 80 L54 80 M30 96 L58 96", "none",
                                                    stroke="#3a3a3a", sw=1.4),
          *[text(16, 46 + i * 10, c, 8, "#3a3a3a", "700", SERIF) for i, c in enumerate("AMATEUR")],
          *[text(28, 46 + i * 10, c, 8, "#3a3a3a", "700", SERIF) for i, c in enumerate("RADIO")]),
      s="AAA000", sx=178, sfit=172, sc=GREEN, t="ADAMS", tc=GREEN, tf=SANS, ts=13, hc=GREEN)
plate("Antique Car",
      emb(text(36, 60, "Antique", 15, INK, "400", OLDSERIF), text(26, 80, "Car", 15, INK, "400", OLDSERIF),
          path("M14 100 L18 90 L40 88 L46 80 L54 80 L58 90 L70 92 L70 100 Z", "#1a1a1a"), circle(24, 102, 6, "#1a1a1a"),
          circle(62, 102, 6, "#1a1a1a"), circle(24, 102, 2.5, WHITE), circle(62, 102, 2.5, WHITE)),
      s="000000", sx=180, sfit=150, county=None, month=False, year=False)
plate("Blackout", None, s="000", sx=60, sfit=84, sc=WHITE, cd="", face="#141414", hc=WHITE, t="LAUDERDALE", tc=WHITE,
      tf=SANS, ts=16, tw="600", county=None, month=False, year_c="#3a3a3a",
      extra=lambda k: k.over(text(232, 112, "AAA", 88, WHITE, "700", CONDENSED, fit=100)))
plate("Board of Contractors",
      emb(path("M10 100 L10 70 L22 70 L22 56 L36 56 L36 74 L48 74 L48 60 L60 60 L60 100 Z", "#5a8ac0"),
          line(66, 100, 66, 40, "#3a5a8a", 2), line(66, 42, 92, 42, "#3a5a8a", 2), circle(36, 86, 10, "#f2f2f2", stroke="#3a3a3a")),
      cd="LC", bands=((114, 124, "#f2a080"),), t="LICENSED CONTRACTOR", tc=RED, tf=SANS, ts=7, ty=121)
plate("Boy Scouts of America",
      emb(path("M4 40 L98 40 L98 116 L4 116 Z", "#f2ead0"), put(sh.buck(), 70, 70, 50, 76, 62),
          *[line(10 + i * 10, 116, 12 + i * 10, 96, "#8a7a4a", 1.4) for i in range(9)]),
      cd="AJ", t="OUTDOOR ADVENTURE", tc=RED, tf=SANS, ts=8)
plate("Breast Cancer Awareness",
      emb(path("M4 4 L296 4 L296 50 L4 50 Z", "#f6c8d8"), g(ribbon(PINK), 34, 68, 1.4)),
      cd="BA", hc=PINK, t="Promise • Hope • Cure", tc=INK, tf=SANS, ts=12, tw="500", month=False)
plate("Catch A Dream Foundation",
      emb(circle(46, 76, 24, "#2a6aa0"), circle(46, 76, 20, "#e8f0f8"),
          path("M28 80 C36 66 54 66 64 74 L70 68 L68 82 C56 88 40 88 28 80 Z", "#3a6a8a")),
      cd="1|W", bands=(bottom("#1d4aa0"),), t="CATCH • A • DREAM", tc=WHITE, ts=10)
plate("Children's Advocacy Center",
      emb(*[g(path("M0 0 L-3 -16 L3 -16 Z", c), 20 + i * 8, 76, 1, rotate=-40 + i * 16)
            for i, c in enumerate(("#e02a2a", "#e88a2a", "#2a9a3a", "#2a6ac0", "#8a2aa0"))],
          path("M18 84 C24 74 36 74 40 82 C44 74 56 74 62 84 C56 96 44 100 40 94 C36 100 24 96 18 84 Z", "#e02a2a")),
      s="", cd="OV", cc=RED, bands=(top_band("#2a5ab0"),), hc=WHITE, t="I PROTECT CHILDREN", tc=INK, tf=SANS, ts=8,
      county=None)
plate("Choose Life",
      emb(path("M44 100 C20 84 10 68 16 56 C22 46 36 48 44 58 C52 48 66 46 72 56 C78 68 68 84 44 100 Z", "none",
               stroke="#1d4aa0", sw=1.6), text(44, 76, "ADOPTION", 8, "#1d4aa0", "500", SERIF)),
      sc="#1d4aa0", cd="AD", cc="#1d4aa0", t="Choose Life", tc="#1d4aa0", tf=BRUSH, ts=20, hc="#1d4aa0", county="00")
plate("Civil Air Patrol",
      emb(circle(42, 76, 26, "#1d3a8a"), circle(42, 76, 20, WHITE), poly([(42, 56), (62, 90), (22, 90)], "#1d3a8a"),
          poly([(42, 64), (54, 86), (30, 86)], WHITE), path("M32 78 L52 78 M42 68 L42 88", "none", stroke="#c8202a", sw=3)),
      sc="#1d4aa0", cd="CA", cc="#1d4aa0", bands=(bottom("#1d3a8a"),), t="CIVIL AIR PATROL", tc="#e8c040",
      tf=SANS, ts=12, tw="900")
plate("Colon Cancer Prevention",
      emb(path("M4 110 C40 100 90 116 296 104 L296 136 L4 136 Z", "#2a6ab0"),
          path("M20 40 C10 70 20 100 50 104 M20 40 C40 60 60 64 70 56", "none", stroke="#2a6ab0", sw=6, cap="round"),
          circle(16, 36, 6, "#2a6ab0")),
      cd="CR", t="PREVENT COLON CANCER... GET SCREENED!", tc=WHITE, tf=SANS, ts=9, tw="900")
plate("Autism Awareness",
      emb(rect(18, 50, 54, 52, "#1a1a1a", 6), *[g(path("M-7 -7 L7 -7 L7 -2 C11 -4 11 4 7 2 L7 7 L-7 7 Z", c), 34 + (i % 2) * 20,
                                                  64 + (i // 2) * 16) for i, c in enumerate(("#e02a2a", "#f2c020", "#2a9ae0",
                                                                                             "#2aa04a"))],
          text(45, 98, "TEAAM", 8, "#e02a2a", "700")),
      cd="AA", bands=(bottom("#1a1a1a"),), t="Autism Awareness", tc="#e02a2a", tf=SCRIPT, ts=13)
plate("Alzheimer's Awareness", None, cd="JR", cc=NAVY, face="#141414",
      bands=((38, 104, WHITE),), hc=WHITE, t="STOP ALZHEIMER'S", tc=WHITE, tf=SANS, ts=11, county=None, month=False,
      sx=164, extra=lambda k: k.over(rect(26, 40, 40, 34, "#1a1a1a"), text(36, 58, "MI", 17, "#e02a2a", "500"),
                                    text(36, 72, "ND", 17, "#2a6ac0", "500"),
                                    text(46, 88, "UMMC", 6, WHITE, "700")))
plate("Band of Choctaw Indians",
      emb(circle(46, 76, 26, "#f2c020"), circle(46, 76, 21, "#1d3a8a"), circle(46, 76, 12, "#c8202a"),
          circle(46, 76, 6, WHITE)),
      cd="CI", t="•••• CHAHTA ••••", tc=RED, tf=SERIF, ts=12, county="00")
plate("Bicycle Share the Road",
      emb(*[g(cyclist(c), 30 + i * 10, 84 - i * 4, .9) for i, c in enumerate(("#2a9ae0", "#2aa04a", "#f2c020"))]),
      cd="BW", t="Share the Road", tc=RED, tf=SANS, ts=12)
plate("Dental Hygienist",
      emb(path("M30 46 L56 44 L60 60 L54 74 L62 96 L40 104 L28 96 L32 70 Z", "#b8b8d8"),
          path("M38 62 C38 54 54 54 54 62 C54 70 50 78 48 84 L46 74 L44 84 C42 78 38 70 38 62 Z", WHITE)),
      cd="OH", cc="#2a6ac0", bands=((118, 128, "#1d3a8a"),), t="PROMOTE DENTAL HEALTH", tc=WHITE, tf=SANS, ts=8, ty=126)
plate("Diabetic", emb(rect(20, 50, 46, 50, "#2a9a8a"), g(trefoil(WHITE), 43, 70, .7),
                      text(43, 96, "DIABETES", 6, WHITE, "800")),
      cd="DD", t="DEFEAT DIABETES", tc="#5a6a9a", ts=10)
plate("Diocese of Biloxi",
      emb(path("M20 104 C14 80 20 50 40 44 C58 40 70 56 70 76 L74 104 Z", "#1d3a8a"),
          circle(42, 58, 9, "#e8c0a0"), path("M30 76 C38 70 52 70 58 80 L54 98 L34 98 Z", "#c8202a"),
          circle(46, 84, 7, "#e8c0a0")),
      cd="JM", cc="#1d3a8a", t="PROTECT LIFE", tc="#1d3a8a", tf=SERIF, ts=14, tstyle="italic", county="00")
plate("Dixie National",
      emb(rect(14, 54, 66, 36, "#e8e0d0", stroke="#5a4a3a", sw=1.2), text(46, 70, "DIXIE", 9, RED, "900"),
          text(46, 82, "NATIONAL", 8, RED, "900")),
      cd="DN", bands=(bottom("#6a3a1a"),), t="SOUTH'S PREMIER RODEO", tc=WHITE, ts=10, county="00")
plate("Down Syndrome Awareness",
      emb(circle(42, 76, 24, "none", stroke="#c8202a", sw=3), path("M30 88 C30 70 54 70 54 88 Z", "#c8202a"),
          circle(42, 66, 6, "#c8202a")),
      s="00000", sc=INK, cd="DA", cc=RED, t="Down Syndrome Awareness", tc="#7a5a5a", tf=SERIF, ts=9)
plate("Dyslexia Awareness",
      emb(rect(14, 62, 56, 38, "#d82a2a"), path("M14 62 L42 70 L70 62", "none", stroke=WHITE, sw=1.5),
          path("M30 60 C34 48 52 48 56 58", "#3a8a3a"), text(40, 52, "TEACH ME TO READ", 5, INK, "700", rotate=-8)),
      cd="DX", cc=RED, bands=(bottom("#1d4aa0"),), t="Dyslexia Awareness", tc=WHITE, tf=SANS, ts=11)
plate("Electric Power Association",
      emb(circle(42, 76, 24, "#f2a020"), circle(42, 76, 18, "#1a1a1a"), line(42, 56, 42, 100, "#f2a020", 3),
          line(30, 66, 54, 66, "#f2a020", 2)),
      s="00000", sc="#9a1a4a", cd="EL", cc="#9a1a4a", t="Lighting Mississippi", tc="#c8a020", tf=SCRIPT, ts=13)
plate("EV Mississippi",
      emb(path("M30 44 L54 44 L58 60 L54 74 L62 98 L38 104 L28 96 L32 70 Z", "#2a7ac0"),
          circle(44, 70, 10, "#f2e020"), path("M46 62 L40 72 L46 72 L42 80", "none", stroke="#2a7ac0", sw=2)),
      cd="EV", cc="#8ac03a", t="Charging Forward", tc="#1d3a8a", tf=SCRIPT, ts=13, county="00")
plate("Fannie Lou Hamer Cancer Foundation",
      emb(g(ribbon("#c8202a"), 36, 76, 1.1), g(ribbon("#2a6ac0"), 50, 76, 1.1), text(56, 76, "H", 20, INK, "400", SERIF)),
      cd="TO", cc="#2a8ac0", bands=((118, 132, "#f2a0c0"),), t="FIND CANCER NOW", tc="#c8202a", tf=SANS, ts=8, ty=128)
plate("Fire Fighters", emb(g(maltese("#e8e0e0", "#c8202a"), 40, 74, 1.1)), s="0000F", sc="#1d2a6e", sx=182, sfit=150,
      t="FIREFIGHTER", tc=RED, tf=SANS, ts=12)
plate("Professional Fire Fighter", emb(g(maltese(WHITE, "#c8202a"), 42, 76, 1.1)), cd="PF", cc="#1d2a6e",
      bands=(bottom("#d8202a"),), t="Professional Firefighter", tc=WHITE, tf=OLDSERIF, ts=12)
plate("Friends of Children's Hospital",
      emb(circle(40, 70, 16, "#f2c020"), *[line(40, 70, 40 + 24 * math.cos(a), 70 + 24 * math.sin(a), "#f2a020", 2)
                                           for a in [i * .52 for i in range(12)]],
          text(40, 98, "Children's", 8, "#c8202a", "700", SCRIPT)),
      s="Q000", sc=WHITE, sx=170, cd="CH", cc=WHITE, face="#8acde0", hc=WHITE, t="MISSISSIPPI'S CHILDREN'S HOSPITAL",
      tc=WHITE, tf=SANS, ts=7, county="21", month=False, year=False)
plate("Friends of Jackson County Animal Shelter",
      emb(g(sh.cat_sitting("#3a6ac0", "#3a6ac0"), 14, 56, .9), g(sh.dog_sitting("#3a6ac0", "#2a4a8a"), 44, 50, .7),
          g(sh.heart("#c8202a"), 30, 50, .25)),
      sc="#1d6ac0", cd="FJ", cc="#1d6ac0", t="Adopt or Foster Today", tc=RED, tf=SERIF, ts=11)
plate("God Bless America",
      emb(us_flag(12, 10, 26, 15), text(60, 80, "GOD BLESS", 34, RED, "400", CONDENSED, fit=106),
          text(60, 110, "AMERICA", 34, RED, "400", CONDENSED, fit=106)),
      s="T00", sx=218, sfit=70, sc="#1d3a8a", t="Sunflower School", tc="#5a5a5a", tf=SCRIPT, ts=11, hc="#1d3a8a")
plate("I Love Mississippi",
      emb(text(46, 80, "I  LOVE", 30, RED, "400", OLDSERIF, fit=74), text(62, 110, "MISSISSIPPI", 30, RED, "400", OLDSERIF, fit=112)),
      s="00N", sx=224, sfit=64, sc=RED, t="Sunflower School", tc="#5a5a5a", tf=SCRIPT, ts=11)
plate("Grand Lodge", emb(g(square_compass("#1d3a8a", "G"), 40, 76, 1.2)), s="A000", sc="#1d3a8a", cd="GL",
      cc="#1d3a8a", t="FREEMASON", tc="#1d3a8a", tf=SERIF, ts=14)
plate("M.W. Stringer Grand Lodge, Prince Hall Affiliated",
      emb(g(square_compass("#1d3a8a", "G"), 40, 70, 1.1), text(40, 102, "F&AM", 8, INK, "800")),
      s="00000", sc="#1d4aa0", cd="MW", cc="#1d4aa0", t="M.W. STRINGER GRAND LODGE", tc="#5a5a6a", tf=SERIF, ts=8, ty=126,
      extra=lambda k: tag(k, "PRINCE HALL AFFILIATED", "#5a5a6a", 8, SERIF, "700", y=135))
plate("Maurice F. Lucas Sr. Grand Chapter, Order of the Eastern Star", emb(g(eastern_star(1.3), 40, 76)),
      s="1000", sc="#1d4aa0", cd="GC", cc="#1d4aa0", t="MAURICE F. LUCAS, SR. GRAND CHAPTER", tc="#1d4aa0", tf=SANS,
      ts=7, ty=126, county="00", extra=lambda k: tag(k, "PRINCE HALL AFFILIATED", "#1d4aa0", 5, SANS, "700", y=134))
plate("Heroines of Jericho",
      emb(text(36, 62, "HEROINES OF JERICHO", 6, RED, "700", SERIF), circle(36, 82, 14, "none", stroke=RED, sw=2),
          *[line(36, 82, 36 + 14 * math.cos(a), 82 + 14 * math.sin(a), RED, 1.2) for a in [i * .79 for i in range(8)]],
          text(36, 106, "1917", 7, RED, "700")),
      sc=RED, cd="HJ", t="JOHN L. WEBB GRAND HIGH COURT", tc=INK, tf=SERIF, ts=8, ty=126,
      extra=lambda k: tag(k, "PRINCE HALL AFFILIATED", INK, 7, SERIF, "700", y=135))
plate("Knights of Columbus",
      emb(path("M42 48 L68 76 L42 104 L16 76 Z", "#2a6ac0", stroke="#c8a040", sw=2), g(path(
          "M-10 -10 L10 -10 L10 4 C10 12 0 16 0 16 C0 16 -10 12 -10 4 Z", "#c8202a"), 42, 76),
          text(42, 80, "K of C", 6, WHITE, "800")),
      sc="#1d3a8a", cd="KC", cc="#1d3a8a", t="KNIGHTS OF COLUMBUS", tc="#1d3a8a", tf=SLAB, ts=11)
plate("Rotary International", emb(g(gear(24, "#e8b830", "#1d3a8a"), 42, 76)), cd="RI", cc="#e8b020",
      t="SERVICE ABOVE SELF", tc="#1d3a8a", tf=SANS, ts=11, county="00")
plate("Sons of Confederate Veterans",
      emb(rect(16, 50, 30, 18, "#c8202a"), rect(16, 50, 12, 9, "#1d3a8a"), rect(28, 59, 18, 4, WHITE),
          rect(18, 70, 44, 32, "#c8202a"), line(18, 70, 62, 102, "#1d3a8a", 5), line(62, 70, 18, 102, "#1d3a8a", 5)),
      sc="#1d3a8a", cd="CV", cc=RED, t="SONS OF CONFEDERATE VETERANS", tc=RED, tf=CONDENSED, ts=10)
plate("State Flag",
      emb(rect(10, 52, 74, 46, "#c8202a"), rect(10, 60, 74, 30, "#1d3a8a"), rect(10, 60, 74, 2, "#e8c040"),
          rect(10, 88, 74, 2, "#e8c040"), circle(47, 75, 11, WHITE), circle(47, 75, 5, "#1d3a8a")),
      cd="SF", t="", county="00")
plate("Mississippi Realtors",
      emb(path("M4 40 C40 30 80 44 90 120 L4 120 Z", "#f2e0a0", .7), rect(14, 52, 40, 40, "#1d3a8a"),
          L("R", 34, 84, 26, WHITE), text(34, 102, "REALTOR", 6, INK, "800")),
      s="", cd="MR", cc="#1d3a8a", hc=RED, t="Supporting Housing Opportunity", tc="#1d3a8a", tf=SERIF, ts=9)
plate("Profession of Pharmacy",
      emb(L("Rx", 44, 96, 40, "#c8202a"), path("M14 60 L30 46 L36 56 L24 66 Z", "#c8202a")),
      s="00000", sc="#1d4aa0", cd="AE", cc=RED, t="Ask Your Pharmacist", tc="#1d3a8a", tf=SANS, ts=10)
plate("Professional Hair Designers",
      emb(rect(18, 50, 12, 52, WHITE, stroke="#1d3a8a", sw=1), *[path(f"M18 {56 + i * 10} L30 {50 + i * 10}", "none",
                                                                       stroke="#c8202a", sw=3) for i in range(5)],
          path("M36 60 C48 50 70 56 70 76 C70 92 52 100 40 94 C52 88 54 72 36 60 Z", "#e8702a")),
      cd="BB", cc="#e8702a", t="Professional Hair Designer", tc="#c8202a", tf=SERIF, ts=10)
plate("Mixed Martial Arts",
      emb(rect(4, 40, 70, 106, "#2a2414"), path("M24 104 L30 76 L18 62 L30 54 L42 66 L54 52 L60 60 L46 78 L50 104 Z",
                                                "#c8a040"), circle(36, 48, 6, "#c8a040")),
      cd="KO", bands=((116, 128, "#1a1a1a"),), t="MMA", tc=WHITE, tf=SANS, ts=12, tw="900", ty=126, month=False)
plate("Gulf Coast Regional Tourism Partnership",
      emb(rect(4, 40, 296, 76, "#f2e8d0"), path("M120 116 C150 60 230 50 296 80 L296 116 Z", "#d8c8a8"),
          rect(16, 50, 40, 40, "#e8a020"), text(36, 68, "ONE", 13, WHITE, "900"), text(36, 84, "COAST", 11, WHITE, "900")),
      s="0000", sx=168, cd="1", cc="#e8a020", bands=((116, 136, "#1a1a1a"),), t="GULF COAST MISSISSIPPI", tc=WHITE,
      tf=SANS, ts=8, county="00")
plate("Gulfport Police Athletic League",
      emb(path("M22 50 L66 50 L66 78 C66 92 52 100 44 104 C36 100 22 92 22 78 Z", "#e8c040", stroke="#1d3a8a", sw=2),
          text(44, 66, "GULFPORT", 7, "#1d3a8a", "900"), text(44, 88, "PAL", 16, "#1d3a8a", "900")),
      sc="#1d4aa0", cd="GP", cc="#1d4aa0", t="PLAYGROUNDS NOT PRISONS", tc="#3a3a5a", tf=SERIF, ts=8)
plate("Hearing Impaired",
      emb(rect(10, 48, 60, 56, "#1f6a3a"), path("M30 92 C26 76 26 62 40 58 C54 56 60 68 56 78 C52 86 44 84 44 92",
                                                "none", stroke=WHITE, sw=5, cap="round"),
          line(18, 96, 62, 56, WHITE, 3)),
      s="0000DF", sx=186, sfit=158, sc=WG, t="HEARING IMPAIRED", tc="#3a4a4a", tf=SANS, ts=12, tw="500")
plate("Historic Natchez",
      emb(circle(40, 76, 24, "#1d2a5a"), path("M16 80 C28 70 52 70 64 80 L64 90 L16 90 Z", "#e88a2a"),
          path("M28 66 L36 54 L44 66 Z", "#c8202a")),
      cd="3C", t="Historic Natchez Est. 1716", tc=INK, tf=SERIF, ts=10, tw="400")
plate("Honoring Fallen Officers", emb(g(ribbon("#1d3a8a"), 40, 74, 1.3)), cd="FO",
      bands=((118, 128, "#1d3a8a"),), t="HONORING FALLEN OFFICERS", tc=WHITE, tf=SANS, ts=7, ty=125.6)
plate("I Care for Animals",
      emb(path("M22 96 C10 86 10 72 16 66 L14 54 L24 62 L36 62 L44 54 L42 66 C48 72 48 86 36 96 Z", "#d8202a"),
          path("M56 96 C46 88 44 76 50 68 L48 56 L58 64 L68 64 L78 56 L74 68 C80 76 78 88 66 96 Z", "#d8202a")),
      s="SMPL", sx=170, cd="CD", t="I CARE FOR ANIMALS", tc=RED, tf=SANS, ts=10)
plate("Juvenile Diabetes",
      emb(*[line(18, 76, 18 + 16 * math.cos(a), 76 + 16 * math.sin(a), "#2a6ac0", 1.6) for a in [i * .4 - 1.2 for i in range(7)]],
          text(56, 72, "Breakthrough", 9, "#1d3a8a", "700"), text(56, 84, "T1D", 9, "#1d3a8a", "900")),
      cd="T|1", bands=(top_band("#1d3a9a"), (114, 146.2, "#1d3a9a")), hc=WHITE, t="Leading the movement to cure type 1 diabetes (T1D)",
      tc=WHITE, tf=SERIF, ts=7, county=None, month=False, year=False, sx=180)
plate("Juvenile Diabetes Research Foundation", emb(text(44, 86, "JDRF", 28, "#1d5ab0", "900", SANS, style="italic")),
      cd="T|1", cc="#1d6ac0", bands=(top_band("#1d6ac0"), (104, 146.2, "#1d6ac0")), hc=WHITE,
      t="IMPROVING LIVES. CURING TYPE 1 DIABETES.", tc=WHITE, tf=SANS, ts=7, county=None, month=False, year=False,
      sx=178, ty=126)
plate("Law Enforcement Police", emb(g(badge("#b8bcc8", "#3a4a6a"), 42, 76, 1.6)), s="0000E", sc="#c8402a", sx=182,
      sfit=150, t="LAW ENFORCEMENT", tc="#3a3a3a", tf=SANS, ts=12, tw="500", hc=RED)
plate("Law Enforcement Sheriff",
      emb(circle(42, 76, 24, "#d82a2a"), star(42, 76, 18, WHITE, .5), circle(42, 76, 7, "#d82a2a"),
          text(42, 79, "SHERIFF", 4, WHITE, "800")),
      s="0000A", sc="#1d3a8a", sx=182, sfit=150, t="LAW ENFORCEMENT", tc="#c8202a", tf=SANS, ts=12, tw="500")
plate("Law Enforcement State",
      emb(path("M30 46 L54 44 L58 60 L54 74 L62 98 L38 104 L28 96 L32 70 Z", "none", stroke="#5a5a5a", sw=1.2),
          text(44, 72, "STATE", 7, "#5a5a5a", "800")),
      s="0000E", sc="#c8402a", sx=182, sfit=150, t="LAW ENFORCEMENT", tc="#3a3a3a", tf=SANS, ts=12, tw="500", hc=RED)
plate("Mississippi Law Enforcement Officers Association",
      emb(path("M30 46 L54 44 L58 60 L54 74 L62 98 L38 104 L28 96 L32 70 Z", "#2a6ac0"),
          g(police_star("#c8a040", "#1d3a8a"), 46, 72, .8)),
      s="00000", sc="#1d4aa0", cd="PL", cc="#c8202a", t="LAW ENFORCEMENT SUPPORTER", tc=RED, tf=SANS, ts=8, hc=RED)
plate("MS Law Enforcement Officer Association Supporter",
      emb(path("M24 46 L48 44 L52 60 L48 74 L56 98 L32 104 L22 96 L26 70 Z", "#2a6ac0"),
          g(police_star("#c8a040", "#1d3a8a"), 40, 72, .8)),
      sc="#1d4aa0", cd="PM", cc="#1d4aa0", t="LAW ENFORCEMENT SUPPORTER", tc=RED, tf=SANS, ts=7, county="00")
plate("Retired Career Law Enforcement Officer",
      emb(path("M30 46 L54 44 L58 60 L54 74 L62 98 L38 104 L28 96 L32 70 Z", "#2a6ac0"),
          g(police_star("#c8a040", "#1d3a8a"), 46, 72, .8)),
      s="00000", sc="#1d4aa0", cd="RE", cc=RED, t="RETIRED LAW ENFORCEMENT", tc=RED, tf=SANS, ts=8, hc=RED)
plate("Retired Troopers",
      emb(path("M30 46 L54 44 L58 60 L54 74 L62 98 L38 104 L28 96 L32 70 Z", "#f2e020", stroke="#3a3a3a", sw=1),
          g(badge("#c8a040", "#3a3a3a"), 44, 72, .8)),
      s="", cd="RT", cc="#1d3a8a", t="RETIRED STATE TROOPERS", tc="#1d3a8a", tf=SANS, ts=9)
plate("Mississippi Association of Emergency Services", emb(g(star_of_life("#1d4aa0"), 42, 76, 1.2)), s="A000",
      sc="#1d4aa0", cd="EM", cc=RED, t="EMS SAVES LIVES", tc=RED, tf=SANS, ts=8)
plate("Le Bonheur Children's Hospital", emb(put(sh.heart("#e02a2a"), 60, 54, 40, 72, 52)),
      cd="LB", cc="#1d3a8a", t="Le Bonheur", tc=INK, tf=SERIF, ts=12, tw="400")
plate("St. Jude Children's Hospital", emb(g(child_prayer("#c8202a"), 40, 72, 1.1),
                                          text(40, 106, "St. Jude Children's", 5.5, INK, "700")),
      cd="SJ", bands=(bottom("#c8202a"),), t="Finding cures. Saving children.", tc=WHITE, tf=SCRIPT, ts=11)
plate("Mississippi Blood Services",
      emb(g(two_children(), 40, 76, 1.0), text(40, 104, "MISSISSIPPI BLOOD", 5, "#1d3a8a", "800")),
      sc=RED, cd="BL", t="Mississippi Blood Services", tc=INK, tf=SANS, ts=9)
plate("Mississippi Organ Donor",
      emb(rect(14, 50, 56, 52, WHITE, stroke="#1a1a1a", sw=1.5), text(42, 70, "DONATE", 12, "#1f6a3a", "900"),
          text(42, 96, "LIFE", 22, "#1f6a3a", "900")),
      cd="OT", t="Be An Organ and Tissue Donor", tc=RED, tf=SANS, ts=9)
plate("Mississippi Nurses Foundation",
      emb(path("M24 56 L64 56 L64 78 C64 92 50 100 44 102 C38 100 24 92 24 78 Z", WHITE, stroke="#1d3a8a", sw=2),
          path("M44 64 C52 74 52 84 44 92 C36 84 36 74 44 64 Z", "#e02a2a"), text(44, 54, "NURSES", 7, "#1d3a8a", "800")),
      s="", cd="NF", t="Nurses Touch Lives", tc="#1d3a8a", tf=CONDENSED, ts=16, tw="500")
plate("Mississippi Family Physicians",
      emb(rect(14, 46, 60, 62, "#1f7a3a"), circle(56, 62, 9, "#f2c020"), path("M14 108 L14 92 C30 80 50 86 74 96 L74 108 Z",
                                                                             "#8ac83a"),
          text(32, 98, "Live", 10, WHITE, "700", SCRIPT), text(36, 106, "Healthy", 8, WHITE, "700", SCRIPT)),
      cd="LH", cc="#1f7a3a", t="Live Healthy", tc="#1f7a3a", tf=SANS, ts=12)
plate("Mississippi Golf Association",
      emb(path("M14 46 L64 46 L70 74 L60 104 L20 104 Z", "#3aa03a"), g(golfer("#1a1a1a"), 40, 96, .7)),
      cd="PG", t="Play Golf Mississippi", tc="#8a8a8a", tf=SCRIPT, ts=12, county="00")
plate("Mississippi Tennis Association",
      emb(rect(10, 48, 50, 56, "#1d2a6e"), circle(36, 68, 12, "#e8202a"), rect(10, 48, 10, 56, "#c8202a"),
          text(15, 76, "TENNIS", 5, WHITE, "800", rotate=-90)),
      sc="#1d3a8a", cd="MS", cc="#1d3a8a", t="Play Tennis", tc="#1d3a8a", tf=SCRIPT, ts=14)
plate("Mississippi Toughest Kids Foundation",
      emb(path("M14 76 A28 18 0 1 0 70 76 A28 18 0 1 0 14 76 Z", "#e8a050", stroke="#5a3a1a", sw=1.2), path("M30 84 C34 70 50 70 54 84 Z", "#5a3a1a")),
      cd="TK", t="SPECIAL NEEDS CAMP", tc=INK, tf=SANS, ts=10)
plate("Mississippi Home of the Blues",
      emb(rect(10, 40, 50, 76, "#3a2a8a"), text(35, 64, "BLUES", 11, WHITE, "700", SERIF),
          text(35, 78, "TRAIL", 11, WHITE, "700", SERIF), put(sh.guitar(), 200, 80, 36, 98, 36)),
      cd="BU", cc="#3a2a8a", t="MSBluesTrail.org", tc=INK, tf=SANS, ts=8)
plate("Mississippi Children's Museum",
      emb(text(40, 84, "m", 40, "#1d6ac0", "400", SCRIPT), path("M54 54 L70 40 L64 58 Z", "#e8502a")),
      sc="#2a9a3a", cd="IM", cc="#e8702a", bands=(bottom("#f2a020"),), t="INSPIRE THE IMAGINATION", tc=WHITE, tf=SANS,
      ts=9, hc="#e8702a")
plate("Mississippi After School Alliance",
      emb(path("M18 50 C34 40 56 44 66 60", "none", stroke="#3aa03a", sw=8),
          text(42, 54, "AFTERSCHOOL", 6, WHITE, "800", rotate=10), circle(44, 86, 14, "#2a7ac0")),
      cd="PV", cc="#8ac03a", t="MS Afterschool Alliance", tc="#2a8a3a", tf=SANS, ts=10)
plate("Mississippi Motosteps",
      emb(rect(10, 50, 60, 48, "#1a1a1a"), rect(16, 56, 48, 36, "#e8702a"), path("M22 86 L36 66 L50 86 Z", "#1a1a1a")),
      cd="MO", bands=((118, 132, "#1a1a1a"),), t="LOOK TWICE FOR MOTORCYCLES", tc=WHITE, tf=SANS, ts=8, ty=128)
plate("Mississippi Public Broadcasting",
      emb(rect(14, 54, 66, 40, WHITE, 10, stroke="#1d4aa0", sw=4), text(47, 82, "mpb", 22, "#1d4aa0", "900")),
      sc="#1d4aa0", cd="4|U", cc="#1d4aa0", bands=((114, 132, "#1d4aa0"),), hc="#1d4aa0",
      t="MISSISSIPPI PUBLIC BROADCASTING", tc=WHITE, tf=SANS, ts=7, county="00", ty=126)
plate("National Rifle Association",
      emb(path("M4 40 L60 40 C80 80 80 110 60 146 L4 146 Z", "#c8202a", .5),
          *[line(4, 40 + i * 12, 70, 46 + i * 12, WHITE, 4) for i in range(9)],
          circle(42, 76, 22, "#c8202a", stroke="#e8c040", sw=2), circle(42, 76, 14, "#1d2a5a")),
      cd="NR", cc="#1d3a8a", t="SHALL NOT BE INFRINGED", tc=INK, tf=SERIF, ts=8, county="00")
plate("Support Teachers",
      emb(apple(42, 72, 14, "#c8202a"), text(42, 74, "SUPPORT", 4, WHITE, "800")),
      sc="#1d4aa0", cd="ED", cc=RED, t="SUPPORT TEACHERS", tc=RED, tf=SANS, ts=10)
plate("Sunflower County Ministerial Alliance",
      emb(rect(10, 40, 60, 66, "#e8202a"), path("M30 98 L30 70 C30 60 46 54 50 66 L50 98 Z", WHITE)),
      sc=RED, cd="TF", t="CONTEND4THEFAITH", tc=RED, tf=SERIF, ts=10, hc=RED, county="00")
plate("Tupelo Elvis Presley Fan Club",
      emb(path("M20 104 L26 76 L18 62 L30 56 L40 68 L60 52 L64 58 L46 78 L48 104 Z", "#2a2a2a"), circle(34, 46, 7, "#2a2a2a"),
          path("M44 70 L80 60 L82 66 L48 76 Z", "#5a5a5a")),
      s="00000", cd="E|1", t="CREATE FOUNDATION", tc=INK, tf=SERIF, ts=10)
plate("Volunteer Service",
      emb(text(36, 66, "Volunteer", 12, "#c8202a", "700", SCRIPT), text(36, 96, "Y'all!", 28, "#1d4aa0", "900", SANS),
          text(36, 106, "www.MCVS.org", 5, INK, "700")),
      sc="#1d4aa0", cd="VS", cc="#1d4aa0", t="Volunteer Service", tc=RED, tf=SANS, ts=11)
plate("Youth Soccer Association",
      emb(circle(42, 74, 22, "#c8202a"), circle(42, 74, 12, WHITE), text(42, 104, "SOCCER", 6, INK, "900")),
      s="000", sx=176, cd="SA", t="SOCCER", tc=RED, tf=SANS, ts=13)

# ---------------------------------------------------------------- Greek

for design, cd, ink, e, words, extra in (
        ("Alpha Kappa Alpha", "AK", "#e0408a", g(trefoil("#2a8a3a"), 40, 72, 1.1), "Alpha Kappa Alpha, Inc", None),
        ("Delta Sigma Theta", "DS", "#c8202a", g(path("M-14 -18 L14 -18 L14 6 C14 16 4 22 0 24 C-4 22 -14 16 -14 6 Z", "#c8202a",
                                                       stroke="#8a1a1a", sw=1.2), 40, 76, 1.1), "Delta Sigma Theta Sorority, Inc.", "000"),
        ("Kappa Alpha Psi", "U", "#c8202a", g(path("M-16 -18 L16 -18 L16 6 C16 16 4 22 0 24 C-4 22 -16 16 -16 6 Z", "#e8e0d0",
                                                    stroke="#c8202a", sw=1.4) + path("M-16 -2 L16 -2", "none", stroke="#c8202a",
                                                                                   sw=4), 40, 76, 1.1), "Kappa Alpha Psi Fraternity, Inc.", "000"),
        ("Omega Psi Phi", "MQ", "#7a1a8a", circle(40, 76, 22, "#3a7a3a") + circle(40, 76, 14, "#7a1a8a") +
         text(40, 81, "ΩΨΦ", 10, "#e8c040", "700"), "Omega Psi Phi Fraternity, Inc.", None),
        ("Phi Beta Sigma", "HU", "#1d6ac0", g(path("M-16 -18 L16 -18 L16 6 C16 16 4 22 0 24 C-4 22 -16 16 -16 6 Z", WHITE,
                                                    stroke="#1d6ac0", sw=1.6) + text(0, 4, "ΦΒΣ", 9, "#1d6ac0", "700"), 40, 76, 1.2),
         "Phi Beta Sigma Fraternity, Inc.", None),
        ("Zeta Phi Beta", "ZP", "#1d3a8a", g(path("M-14 -18 L14 -18 L14 6 C14 16 4 22 0 24 C-4 22 -14 16 -14 6 Z", "#1d3a8a")
                                              + text(0, 4, "ZΦB", 8, WHITE, "700"), 36, 76, 1.2), "Zeta Phi Beta Sorority, Inc.", ""),
):
    plate(design, emb(e), s=extra if extra is not None else "0000", sc=ink, cd=cd if design != "Kappa Alpha Psi" else "IU",
          cc=ink, t=words, tc="#5a5a5a", tf=SCRIPT if design not in ("Zeta Phi Beta",) else SERIF, ts=10,
          sx=176 if extra == "000" else 170)

plate("Alpha Phi Alpha",
      emb(path("M24 48 L62 48 L62 80 C62 94 50 100 43 104 C36 100 24 94 24 80 Z", "#1a1a1a", stroke="#e8c040", sw=1.6),
          text(43, 80, "ΑΦΑ", 10, "#e8c040", "700")),
      face="#c8a040", cd="AP", t="Alpha Phi Alpha Fraternity, Inc.", tc=INK, tf=SANS, ts=9, county=None, month=False,
      year_c="#1a1a1a")
plate("Sigma Gamma Rho Supporter",
      emb(path("M24 48 L62 48 L62 80 C62 94 50 100 43 104 C36 100 24 94 24 80 Z", WHITE, stroke="#1d3a8a", sw=1.6),
          text(43, 80, "ΣΓΡ", 10, "#1d3a8a", "700")),
      sc="#1d4aa0", cd="IN", cc="#1d3a8a", bands=(top_band("#1d4aa0"), (116, 136, "#f2d020")), hc="#f2d020",
      t="Sigma Gamma Rho Sorority, Inc.", tc="#1d3a8a", tf=SCRIPT, ts=11, county=None)

# ---------------------------------------------------------------- sports

plate("New Orleans Saints",
      emb(rect(3.8, 3.8, 292.4, 36, "#c8b890"), g(fleur("#1a1a1a"), 42, 76, 2.1)),
      cd="NO", hc=INK, t="WORLD CHAMPIONS", tc=INK, tf=SERIF, ts=9)
