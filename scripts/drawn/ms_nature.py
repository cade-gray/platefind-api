"""Mississippi's wildlife, farm and outdoors plates. See ms.py for the frame."""

import emblems as em
import fauna as fa
import insignia as ins
import motifs as m
from kit import SANS, circle, g, line, path, rect
from lettering import lab
from ms import BLK, BRUSHY, CURSIVE, GREEN, HEAVY, MIST, MYRIAD, OLDSERIF, SERIF, SLABF, TAHOMA, WHITE, ms, outline, panel

TAB = "#33584c"


def wildlife(design, cd, x0=112, x1=236, **kw):
    kw = dict(sc=GREEN, hc=GREEN, face=MIST, old=True, tab=TAB, t="Conserving Wildlife", ts=19, tw=128, tc="#c0303e", tf=BRUSHY, tb="600") | kw
    return ms(design, kw.pop("s", "0000"), x0, x1, cd=cd, **kw)


@wildlife("Wildlife Bass", "WB")
def bass(k):
    k.add(g(fa.bass_leap(), 12, 32, .98))


@wildlife("Wildlife Butterfly", "WY", x0=118, x1=238)
def butterfly(k):
    k.add(g(fa.swallowtail(), 24, 24, 1.02, rotate=14))


@wildlife("Wildlife Deer", "WD", x0=116, x1=238)
def deer(k):
    k.add(g(fa.buck_profile(), 20, 28, 1))


@wildlife("Wildlife", "WD", x0=116, x1=238)
def series(k):
    # the row for the whole series, drawn with its deer
    k.add(g(fa.buck_profile(), 20, 28, 1))


@wildlife("Wildlife Hummingbird", "WH", x0=118, x1=238, month=False)
def humming(k):
    k.add(g(fa.trumpet_vine(), 6, 38, .98), g(fa.hummingbird(), 36, 32, .96))


@wildlife("Wildlife Lab", "WL", x0=112, x1=236, face="#fbfbfb", sc=BLK, hc=BLK, tab="#24242a", tc="#d0303a", month=False, tx=160)
def lab_plate(k):
    sky = g(path("M10 60 C30 38 90 30 160 34 C220 32 262 40 270 60 C276 80 268 100 240 106 C170 114 60 112 20 100 C6 90 2 74 10 60 Z", k.lin([(0, "#7fa6da"), (.42, "#cfe0f2"), (.62, "#f3e6d4"), (1, "#e2c49a")])), 8, 12, .94)
    panel(k, sky, g(path("".join(f"M{x} 112 q{(-1) ** x * 3} -14 {(-1) ** x * 7} -{16 + x % 9}" for x in range(74, 262, 5)), "none", stroke="#c9a263", sw=1.2, opacity=.7), 0, 0), g(fa.lab_bust(), 15, 37, 1.06))


@wildlife("Wildlife Mallard", "WM", x0=118, x1=238)
def mallard(k):
    k.add(g(fa.mallard_rising(), 14, 32, .94))


@wildlife("Wildlife Rabbit", "WR", x0=124, x1=238)
def rabbit(k):
    k.add(g(fa.dove_flying(), 22, 36, .96), g(em.quail(.62), 92, 54, -1, sy=1), g(fa.cottontail(), 40, 78, .98))


@wildlife("Wildlife Speckled Trout", "WS", x0=122, x1=240)
def speckled(k):
    k.add(g(fa.seatrout(), 34, 24, 1.02, rotate=50), path("M22 40 C16 34 18 28 14 24 M34 28 C30 24 32 20 28 16 M16 56 C10 52 12 46 8 42", "none", stroke="#8d9aa3", sw=1.1))


@wildlife("Wildlife Turkey", "WT", s="A000", x0=112, x1=236, sc="#1c5546", face="#cfd8dc")
def turkey(k):
    k.add(g(fa.gobbler(), 14, 34, 1.02))


@ms("Delta Waterfowl", "000", 122, 208, "#2f3a36", cd="DW", hc="#3a3f44", face="#e2e7e6", t="THE FUTURE OF WATERFOWL", ts=11.6, tw=158, tc="#5a5f66", tb="500", tk=dict(style="italic"), old=True)
def delta_waterfowl(k):
    k.add(path("M56 40 L90 100 L20 100 Z", "none", stroke="#8088b8", sw=2.6, join="miter"), g(fa.canvasback(), 24, 56, 1.1))
    k.over(lab(56, 111, "DELTA WATERFOWL", 8, "#4a4f86", 82, OLDSERIF, "700"))


@ms("Ducks Unlimited", x0=116, x1=234, sc=GREEN, cd="DU", hc="#2a4a40", face=MIST, t="Wetlands Conservation", ts=19, tw=142, tc="#c0303e", tf=BRUSHY, tb="600", old=True, tab=TAB)
def ducks(k):
    c = "#2a3672"
    k.add(g(m.duck_line(c), 14, 32, 1.12))
    k.over(lab(56, 107, "DUCKS", 15, c, 54, OLDSERIF, "500"), lab(56, 121, "UNLIMITED", 15, c, 86, OLDSERIF, "500"))


@ms("National Wild Turkey Federation", cd="NT", top=(40, "#cbb58f"), low=(118, "#67692c"), t="", x0=104, x1=232)
def nwtf(k):
    oak = path("M20 94 C18 80 24 72 22 60 C14 54 12 44 18 40 M22 62 C30 52 30 42 28 36 M23 70 C34 62 40 52 40 42 M22 58 C10 56 6 48 8 42", "none", stroke="#a88a5c", sw=2.4, cap="round")
    panel(k, rect(10, 36, 74, 60, "#efe4cc"), g(fa.maple_canopy(("#c3a878", "#b0905e", "#d6c096"), 7, 78, 40, 120), 8, 22), oak, path("M10 92 C30 84 60 86 84 82 L84 118 L10 118 Z", "#7f8a34"), path("M10 100 C34 92 60 94 84 90 L84 118 L10 118 Z", "#66752a"),
          em.grass(12, 82, 118, 10, "#4f5e1f", 50, 5, .8), g(m.strutter("#6a4230", "#33241e", "#a0563a", "#d9c6a8"), 34, 46, .66))
    k.add(path("M14 104 C18 100 20 103 23 101 C26 98 28 102 32 100 C35 97 38 101 42 99 L46 101 L42 104 L16 106 Z", WHITE))
    k.over(lab(32, 116, "NWTF", 12.6, WHITE, 38, OLDSERIF, "700"), lab(150, 130, "SAVE THE HABITAT.", 10.6, WHITE, 104, HEAVY, "900"), lab(150, 141, "SAVE THE HUNT.", 10.6, WHITE, 86, HEAVY, "900"))


@ms("Coastal Conservation", cd="FM", top=(35, "#1f78b4"), low=(119, "#1f78b4"), hc="#a9dbe8", co=BLK, x0=104, x1=232, sy=47, t="", he="#1f78b4")
def coastal(k):
    panel(k, path("M80 104 C110 78 140 84 170 96 C206 110 246 84 298 92 L298 104 C250 98 214 122 170 110 C140 100 112 96 80 112 Z", "#1f9a94"), path("M60 112 C100 92 140 104 176 114 C212 122 250 106 298 110 L298 119 L60 119 Z", "#9fd8dc"), g(fa.red_drum_logo(), 14, 48, 1.12))
    k.over(lab(150, 43.6, "COASTAL CONSERVATION ASSOCIATION", 7, "#5a6470", 164, SERIF, "700"), lab(106, 136, "KEEPIN IT", 13, "#dff2f8", 68, SERIF, "700"), g(path("M0 10 C4 2 12 0 18 4 C14 5 12 8 14 12 L8 18 L6 12 Z", WHITE), 145, 123, .9), lab(200, 136, "COASTAL", 13, "#dff2f8", 60, SERIF, "700"))


def _sea(k, c, c2, foam=WHITE, y=112):
    return path(f"M0 {y} C40 {y - 10} 90 {y - 8} 140 {y - 3} C190 {y + 3} 240 {y + 2} 300 {y - 8} L300 150 L0 150 Z", k.lin([(0, c), (1, c2)])) + path(f"M0 {y} C40 {y - 10} 90 {y - 8} 140 {y - 3} C190 {y + 3} 240 {y + 2} 300 {y - 8}", "none", stroke=foam, sw=1.8)


@ms("Protect the Dolphin", cd="PD", x0=124, x1=240, old=True, tab="#24242a", t="Protect Our Dolphins", ts=13.6, tw=128, tc=WHITE, tf=TAHOMA, ty=132, tx=152)
def dolphin(k):
    panel(k, circle(62, 74, 44, k.lin([(0, "#f7dfa4"), (.7, "#f9e9c4"), (1, "#fdf6e6")])), g(fa.lighthouse_iron(), 13, 50, 1.16), g(fa.leaping_dolphin(), 42, 40, 1.06), g(fa.leaping_dolphin(), 68, 72, .64), _sea(k, "#a9d3e2", "#63a6c8"))
    k.over(lab(152, 140.6, "www.imms.org", 6, WHITE, 40, SANS, "700"))


@ms("Protect the Shark", cd="SG", x0=112, x1=234, t="Protect Our Gulf", ts=13.6, tw=94, tc="#12343a", tf=TAHOMA, ty=132)
def shark(k):
    panel(k, _sea(k, "#2fc0c4", "#0f9aa2"), g(fa.shark(), 11, 40, 1.0))
    k.over(lab(150, 140.6, "www.imms.org", 6, "#12343a", 40, SANS, "700"))


@ms("Kemp's Ridley Sea Turtle", cd="KR", x0=110, x1=234, t="Save Our Turtles", ts=13.6, tw=104, tc="#14262f", tf=TAHOMA, ty=132)
def ridley(k):
    panel(k, _sea(k, "#8cc6dc", "#4f97ba"), g(fa.sea_turtle(), 6, 62, .95, rotate=-30))
    k.over(lab(150, 140.6, "www.imms.org", 6, "#14262f", 40, SANS, "700"))


@ms("Soil Conservation", x0=118, x1=236, sc="#2c4a3e", cd="SC", cc="#3a5a4e", hc="#33443f", face=MIST, t="Conservation Education", ts=17, tw=136, tc="#3a4a44", tf=CURSIVE, old=True, tab=TAB)
def soil(k):
    k.add(g(fa.daisies(), 26, 38, 1.02))


@ms("Forestry Association", x0=108, x1=234, sc="#1f5a46", cd="FA", hc="#1f5a46", t="First In Forestry", ts=20, tw=122, tc="#d9805a", tf=BRUSHY, tb="600", old=True, tab="#1f5a46")
def forestry(k):
    k.add(g(fa.pine_and_oak(), 26, 28, 1))


@ms("Mississippi Loggers Association", "000", 136, 214, "#3a4a46", cd="ML", cc="#4a5a56", hc="#4a5054", face="#e0e7e6", old=True)
def loggers(k):
    k.add(g(fa.log_truck(), 20, 50, .98))
    k.over(g(lab(0, 0, "LOGGERS", 15, "#3c4048", 62, HEAVY, "900", style="italic"), 78, 53, rotate=-9), lab(150, 128, "Sustaining Mississippi's", 11.6, "#c0504c", 110, SERIF, "600"), lab(150, 139, "Forests, Economy & Communities", 11.6, "#c0504c", 146, SERIF, "600"))


@ms("Mississippi State Parks", cd="PK", x0=106, x1=232, t="SUPPORT STATE PARKS", ts=14.6, tw=148, tf=MYRIAD, tc=BLK)
def parks(k):
    sky = rect(0, 0, 300, 90, k.lin([(0, "#a9c8ea"), (.5, "#d6e4f4"), (1, "#f8e8d0")]))
    far = path("M0 60 C30 54 60 58 90 55 C130 52 180 58 300 56 L300 66 L0 66 Z", "#c9785a", .8) + rect(0, 64, 300, 24, "#c3d8ee") + path("M0 72 L90 71 M20 78 L120 76 M150 70 L280 71", "none", stroke="#e9f2fa", sw=1.4)
    land = path("M0 88 C60 82 140 90 300 84 L300 150 L0 150 Z", k.lin([(0, "#f0d08a"), (.45, "#e2965a"), (1, "#f4d794")])) + path("M0 122 C80 114 180 126 300 116 L300 150 L0 150 Z", "#f3d48e", .85)
    trunks = "".join(path(f"M{x} 4 L{x + 3.4} 4 L{x + 4.6} 96 L{x - .8} 96 Z", c) for x, c in ((44, "#7a828e"), (53, "#97a0ac"), (10, "#5f6a7a"), (226, "#a9a29a")))
    glow = rect(98, 0, 202, 150, k.lin([(0, WHITE, 0), (.24, WHITE, .72), (1, WHITE, .72)], x2=1, y2=0))
    bush = "".join(g(path("M0 0 C-6 -2 -8 -8 -4 -9 C-4 -14 4 -14 4 -9 C9 -8 7 -2 0 0 Z", "#5f8a6a", stroke="#33543f", sw=.6), x, y, s) for x, y, s in ((20, 118, .9), (38, 124, 1), (57, 116, .9), (78, 120, .8), (246, 118, .9)))
    panel(k, sky, far, land, trunks, g(fa.maple_canopy(n=110, w=92, h=42), 0, -2), g(fa.maple_canopy(seed=9, n=50, w=60, h=36), 236, 0), bush, glow)
    k.add(path("M14 68 L88 62 L90 92 L15 97 Z", "#fdfaf2", stroke="#b0907a", sw=.8), g(path("M0 0 C-5 -4 -5 -10 0 -13 C5 -10 5 -4 0 0 Z", "#6aa05a", stroke="#33603a", sw=.7), 82, 88, .9, rotate=-24), g(path("M0 0 C-5 -4 -5 -10 0 -13 C5 -10 5 -4 0 0 Z", "#6aa05a", stroke="#33603a", sw=.7), 83, 88, .9, rotate=24), g(path("M-6 -1 C-4 -7 -1 -9 0 -13 C1 -9 4 -7 6 -1 C3 1 -3 1 -6 -1 Z", "#fdf4e4", stroke="#c98a5a", sw=.7), 82, 80, .8))
    k.over(g(lab(0, 0, "ALWAYS", 10.4, "#c0563c", 40, SERIF, "500"), 46, 78, rotate=-4), g(lab(0, 0, "IN SEASON", 10.4, "#c0563c", 50, SERIF, "500"), 46, 90, rotate=-4))


@ms("Wildlife Enforcement", x0=104, x1=232, sc=BLK, cd="WO", hc="#5f9a7c", t="PROTECT & PRESERVE", ts=13, tw=124, tx=153, tc=BLK, tf=HEAVY, tb="700")
def enforcement(k):
    import random
    r = random.Random(12)
    bark = rect(0, 0, 78, 150, "#8f7d68")
    for i in range(130):
        x, y, a = r.uniform(0, 78), r.uniform(0, 150), r.uniform(-60, 60)
        bark += em.ellipse(round(x, 1), round(y, 1), round(r.uniform(3, 12), 1), round(r.uniform(1.4, 4.4), 1), ("#6f5f4c", "#a89680", "#5a4a3a", "#c0b098", "#7c8a5a", "#4a3c30")[i % 6], round(r.uniform(.35, .8), 2), round(a))
    panel(k, bark)
    k.add(circle(39, 60, 27, "#f2f3f6"), path("M14.6 58 A24.6 24.6 0 0 1 63.4 58 Z", "#f0a83a"), "".join(line(39, 58, round(39 + 24 * c, 1), round(58 - 24 * s, 1), "#fbe08a", 1.6) for c, s in ((-.94, .34), (-.77, .64), (-.5, .87), (-.17, .98), (.17, .98), (.5, .87), (.77, .64), (.94, .34))),
          path("M14.6 62 A24.6 24.6 0 0 0 63.4 62 Z", "#3f55a8"), g(path("M0 10 C4 2 12 0 22 2 L30 -2 L28 6 C22 12 10 14 0 10 Z", "#f2f3f6"), 25, 66, .92), path("M18 57 L26 47 L31 53 L38 44 L46 54 L52 48 L60 57 Z", "#f2f3f6"), g(m.gull("#f2f3f6", 12), 44, 40))
    k.add(path("M22 103 C28 95 50 95 56 103 C50 111 28 111 22 103 Z", "#2c3324"), path("M26 103 C31 98 47 98 52 103 C47 108 31 108 26 103 Z", "#7f9a4a"), circle(39, 103, 3.6, "#2c3324"),
          path("M39 111 C32 114 28 120 26 127 M39 111 C39 118 39 122 38 128 M39 111 C46 114 50 120 52 127", "none", stroke="#c8643a", sw=1.8, cap="round"))


@ms("Wildlife Federation", cd="WF", x0=122, x1=236, cc="#d0303a", hc="#2fa07c", old=True, tab="#2fa07c", t="WILDLIFE FEDERATION", ts=14, tw=138, tc="#2fa07c", tf=SLABF)
def federation(k):
    k.add(g(fa.wood_duck_head(), 24, 50, 1.16))


@ms("Cattlemen's Foundation", x0=124, x1=238, sc="#2c4a3e", cd="CF", cc="#2c4a3e", hc="#33443f", face=MIST, t="Our Heritage", ts=20, tw=100, tc="#26382f", tf=BRUSHY, tb="600", old=True, tab=TAB)
def cattlemen(k):
    k.add(rect(19, 38, 84, 86, "#cfe04a", 8, opacity=.35), rect(23, 42, 76, 78, "#cfe04a", 5, opacity=.6), rect(27, 46, 68, 70, "#cfe04a", 3), g(fa.cattle_drive(), 26, 42, .97))


@ms("Farm Families of Mississippi", cd="AG", cc="#5f5a2c", x0=108, x1=232, hc="#4a4a24", t="FARM FAMILIES OF MS", ts=13.6, tw=142, tc="#4a4a2c", tf=TAHOMA, tb="600")
def farm(k):
    cid = k.id("disc")
    k.defs.append(f'<clipPath id="{cid}"><circle cx="0" cy="0" r="32"/></clipPath>')
    glow = rect(80, 0, 220, 150, k.rad([(0, "#d3d29a", .75), (.7, "#e6e6c6", .5), (1, "#fbfbfb", 0)], .5, .55, .62)) + "".join(path(f"M{100 + i * 9} 118 C{130 + i * 7} 100 {170 + i * 2} 92 188 88", "none", stroke="#b9b878", sw=1.1, opacity=.5) for i in range(12)) + path("M80 90 C130 84 200 90 290 84", "none", stroke="#a9a868", sw=2, opacity=.5)
    panel(k, glow)
    k.add(g(f'<g clip-path="url(#{cid})">' + rect(-34, -34, 68, 68, k.lin([(0, "#2f56a8"), (.55, "#d8e6f6"), (1, "#f4f6f8")])) + fa.sprout() + "</g>" + circle(0, 0, 32, "none", stroke="#f6f7f8", sw=2.4) + circle(0, 0, 33.6, "none", stroke="#a88a54", sw=1), 50, 76, 1.02))


@ms("Catch A Dream Foundation", cd="1W", x0=106, x1=232, hc="#24506e", low=(118, "#1f66a8"), blk=WHITE, bink="#1f3a5a", t="CATCH • A • DREAM", ts=15.6, tw=146, tc=WHITE, ty=137.6, sh=62)
def dream(k):
    cid = k.id("disc")
    k.defs.append(f'<clipPath id="{cid}"><circle cx="0" cy="0" r="34"/></clipPath>')
    art = circle(0, 0, 34, "#2a6284") + circle(0, 2, 24, "#e9f1f4") + path("M-36 14 C-20 8 -6 20 10 14 C22 10 30 16 38 12 L38 36 L-36 36 Z", "#6f9f74") + path("M-36 22 C-18 16 -4 28 14 22 C24 18 32 24 38 20 L38 36 L-36 36 Z", "#8fc0d8")
    art += g(path("M0 24 C-6 26 -10 30 -12 36 C-6 34 0 34 4 31 Z", "#4d6a74", stroke="#2c4450", sw=1) + path("M0 24 C6 10 20 2 34 6 C42 9 48 16 50 24 C44 22 40 24 38 28 C28 22 14 24 4 31 Z", "#f3e2ae", stroke="#2c4450", sw=1.1) + path("M0 24 C6 10 20 2 34 6 C40 8 45 12 48 18 C36 12 18 14 3 29 Z", "#4d6a74") + path("M14 10 C14 4 20 0 26 0 L30 5 Z M20 23 L16 32 L26 23 Z", "#4d6a74", stroke="#2c4450", sw=.9) + circle(40, 14, 1.9, "#f4f7f8", stroke=BLK, sw=1) + path("M34 8 C30 13 30 19 33 24", "none", stroke="#2c4450", sw=1), -20, -16, .92)
    k.add(g(f'<g clip-path="url(#{cid})">{art}</g>' + circle(0, 0, 34, "none", stroke="#f4f7f8", sw=1.4) + ins.arc_text("CATCH-A-DREAM", 26.4, 0, 6.6, "#dcebf2", span=148, family=SANS, weight="800"), 54, 76, 1.05))


@ms("Jackson Zoo", cd="JZ", cc="#e0963a", x0=108, x1=234, hc="#c8303a", t="THE JACKSON ZOO", ts=12, tw=98, tc="#c0303a", tf=TAHOMA, tb="700", ty=132)
def zoo(k):
    cid = k.id("disc")
    k.defs.append(f'<clipPath id="{cid}"><path d="M10 10 L98 10 L98 76 L89 76 A35 35 0 0 1 19 76 L10 76 Z"/></clipPath>')
    k.add(circle(54, 76, 35, k.rad([(0, "#8fd4d4"), (1, "#57b4bc")])), f'<g clip-path="url(#{cid})">' + g(fa.tiger_portrait(), 31, 44, 1.14) + "</g>")


@ms("Mississippi Aquarium", cd="3P", cc="#3f7f96", x0=122, x1=242, hc="#1f4f66", rim="#1f5f7a", t="MISSISSIPPI AQUARIUM", ts=11.6, tw=122, tc="#e4f2f4", tf=MYRIAD, tb="600", ty=136)
def aquarium(k):
    sails = path("M12 54 C22 44 30 30 34 12 C44 30 42 48 24 60 Z", "#b7d8c4") + path("M28 62 C44 50 52 34 52 8 C64 26 66 48 44 72 Z", "#8cc2b4") + path("M46 72 C60 60 66 46 64 30 C74 44 74 62 58 78 Z", "#5fa3a8")
    fern = "".join(path(f"M18 {118 - i * 5} q{-8} -4 -13 {-9 + i * .2:.1f} M18 {118 - i * 5} q8 -4 13 {-9 + i * .2:.1f}", "none", stroke="#9fcfc4", sw=1.8, cap="round") for i in range(11)) + path("M18 122 L18 60", "none", stroke="#9fcfc4", sw=1.4)
    sea = path("M0 112 q8 -9 17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 L306 150 L0 150 Z", "#3f8a9e") + path("M0 118 q8 -7 17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 L306 150 L0 150 Z", "#1f6a86")
    panel(k, sails, fern, sea, g(fa.dolphin_upright(), 58, 38, .98), g(fa.turtle_side(), 10, 78, .98))


@ms("Mississippi Sweet Potato", x0=110, x1=234, sc="#1c4a3e", cd="SW", hc="#1c4a3e", t="MSSweetpotato.org", ts=17, tw=134, tc="#1c4a3e", tf="'DIN Condensed','Arial Narrow',Arial,sans-serif", blk=None, co=None, cx=266, ty=137)
def potato(k):
    from ms import sticker
    g1 = "#1c4a3e"
    k.add(g(outline(g1), 34, 46, 1), g(fa.potato_barrel(), 22, 63, 1.04))
    k.over(ins.arc_text("MISSISSIPPI", 40, 0, 11, g1, span=94, family="'DIN Condensed','Arial Narrow',Arial,sans-serif", cx=52, cy=76), rect(21, 105, 62, 9, "#fbfbfb"), lab(52, 113, "SWEET POTATOES", 9, g1, 58, "'DIN Condensed','Arial Narrow',Arial,sans-serif", "700"))
    sticker(k, None, g1)


@ms("Boy Scouts of America", cd="AJ", x0=110, x1=230, sc=BLK, t="OUTDOOR ADVENTURE", ts=11.6, tw=112, tx=152, tc="#c0303a", tf=HEAVY, tb="700", ty=130)
def scouts(k):
    tan = "#d8b070"
    panel(k, rect(0, 0, 300, 150, "#fdfaf4"), path("M80 70 C140 60 200 66 260 62 L262 70 C200 74 140 70 80 80 Z M90 92 C150 84 210 90 262 86 L262 94 C200 98 140 94 90 102 Z", "#efe0c0", .8), path("M0 76 C10 78 16 90 20 108 C40 122 90 124 140 128 C200 132 250 130 300 128 L300 150 L0 150 Z", tan),
          path("M20 112 C60 126 120 126 160 132 L160 150 L0 150 L0 118 Z", "#b88f50", .7), em.grass(20, 296, 146, 15, "#7a6038", 120, 4, .8), g(m.duck_flight("#a8925c"), 14, 8, .42, rotate=24), g(m.duck_flight("#6a7040"), 42, 4, .38, rotate=10), g(fa.buck_standing(), 20, 34, 1.06), g(fa.bass_leap("#7a8060", "#dcd8b8", "#4a4a3a"), 224, 104, .3))


@ms("Gulf Coast Regional Tourism Partnership", cd="1C", cc="#e8a03a", x0=104, x1=228, hc="#e8a23c", t="VISIT MISSISSIPPI GULF COAST", ts=8.6, tw=132, tc="#e8b05a", tf=SANS, ty=138, sh=62)
def coast(k):
    n = "#3f4454"
    panel(k, g(path("M0 0 C20 -8 40 -8 60 0 L60 60 L0 60 Z", "#b3a7a6"), 236, 70, 1.2), g(fa.pelican_flat(), 134, 13, 1.02), circle(104, 106, 22, "#eb9a2c"), path("M0 122 C60 118 110 124 160 116 C210 108 250 108 300 116 L300 150 L0 150 Z", n), path("M0 120 C60 116 110 122 160 114 C210 106 250 106 300 114", "none", stroke="#e8c98a", sw=1.4))
    k.add(path("M20 46 L76 46 L76 70 L20 70 Z", "#eba53c"), path("M20 70 L76 70 L76 96 C66 92 58 100 46 96 C38 94 32 100 26 100 L26 104 L20 104 Z", n))
    k.over(lab(48, 67.4, "ONE", 27, WHITE, 50, "Impact,'Arial Narrow',sans-serif", "700"), lab(48, 91, "COAST", 24, WHITE, 52, "Impact,'Arial Narrow',sans-serif", "700"))


@ms("Mississippi State Equine Association", x0=116, x1=234, cd="ME", hc="#e0584a", old=True, tab="#24242a", t="SADDLE UP", ts=19, tw=122, tc="#c8382c", tf=SLABF, tb="800", ty=138)
def equine(k):
    k.add(path("M17 122 C17 98 26 74 42 58 C52 48 62 42 72 40 L74 32 L78 39 L82 33 L82 43 C88 50 92 60 98 72 C101 78 100 84 94 85 L88 84 C80 80 74 78 68 78 C62 84 62 92 66 100 C70 108 72 114 72 122 Z", BLK),
          path("M24 116 C26 94 34 76 48 62 C56 54 64 48 72 45", "none", stroke="#4a4a54", sw=1.6), path("M66 52 C66 62 66 70 70 76", "none", stroke="#3a3a44", sw=1.2), circle(82, 53, 1.5, WHITE), circle(95.6, 78, 1.1, WHITE))
    k.over(lab(45, 120, "MSHJA", 13, "#c8382c", 54, HEAVY, "900", stroke=WHITE, sw=3), lab(45, 120, "MSHJA", 13, "#c8382c", 54, HEAVY, "900"), lab(150, 121.6, "MISSISSIPPI STATE EQUINE ASSOCIATION", 5.6, BLK, 118, SANS, "700"))


@ms("Pearl River Valley Water", cd="RZ", cc="#f0b23c", x0=108, x1=234, hc="#eda93a", low=(121, "#eeaa35"), t="BARNETT RESERVOIR", ts=12.6, tw=136, tc="#5a3a14", tf=TAHOMA, tb="600", ty=139, sh=66, sy=45)
def reservoir(k):
    lake = rect(84, 0, 216, 121, k.lin([(0, "#fdf6ea"), (.35, "#fbe6cc"), (.5, "#e9c8b4"), (.53, "#b9a4a8"), (.62, "#ead2c0"), (1, "#fbf4ea")])) + path("M84 66 C130 63 200 65 300 62 L300 67 L84 68 Z", "#8d7f8c", .8)
    lake += "".join(path(f"M{100 + i * 23 % 170} {74 + i * 4} l{26 + i} 0", "none", stroke="#c9a08c", sw=.9, opacity=.6) for i in range(10)) + rect(84, 0, 40, 121, k.lin([(0, "#fbfbfb", 1), (1, "#fbfbfb", 0)], x2=1, y2=0))
    panel(k, lake)
    k.add(circle(56, 52, 15, "#f0a63a"), path("M41 54 C48 48 56 60 71 50 C72 60 64 68 56 67 C48 67 42 61 41 54 Z", "#4a90b8"), path("M43 58 C50 54 58 64 69 57", "none", stroke="#fbfbfb", sw=1.3))
    k.over(lab(56, 78, "THE", 8, "#e09a30", 22, SERIF, "700"), lab(56, 102, "REZ", 31, "#e8a233", 64, SERIF, "500"), lab(56, 111, "PEARL RIVER VALLEY", 5.4, "#8a7a5a", 60, SANS, "600"), rect(24, 104.6, 64, .8, "#e8a233"))

