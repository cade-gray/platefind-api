"""Mississippi's fraternal, public safety, professional and civic plates, drawn
against the Department of Revenue's gallery. ms.py has the frame."""

import math

import badges as bd
import emblems as em
import greek as gr
import insignia as ins
import motifs as m
import shapes as sh
from kit import SANS, circle, g, path, poly, rect, star
from lettering import lab
from ms import BLK, BRUSHY, CONDENSED, CURSIVE, FACE, HEAVY, MYRIAD, OLDSERIF, SERIF, SLABF, TAHOMA, WHITE, ms, outline, panel

LILAC = "#e6eaf3"
SMOKE = "#dde6ea"
SILVER = "#cfd4de"
SMALL = "'Copperplate','Copperplate Gothic Light',Georgia,serif"


# ------------------------------------------------------------ Greek letter groups

@ms("Alpha Kappa Alpha", cd="AK", x0=116, x1=236, sc="#c8509a", hc="#6a8a68", face=SMOKE, old=True, tab="#6a8a68", t="Alpha Kappa Alpha, Inc", ts=16, tw=144, tc="#6a8a68", tf=CURSIVE, tb="600")
def aka(k):
    k.add(g(gr.ivy(), 55, 76, .82))
    k.over(lab(55, 120, "1 9 0 8", 6.4, "#8a9a8a", 26, SANS, "600"))


@ms("Alpha Phi Alpha", cd="AP", x0=106, x1=232, face=[(0, "#c39a2c"), (.5, "#b98f22"), (1, "#c79e30")], rim="#8a6a14", t="Alpha Phi Alpha Fraternity, Inc.", ts=12.6, tw=174, tc="#1c1a16", tf="'Century Gothic','Futura','Avenir Next',sans-serif", tb="600", ty=130.6)
def alpha(k):
    k.add(g(gr.alpha_crest(k), 48, 77, 1.0))


@ms("Delta Sigma Theta", "000", 124, 214, "#a8283a", cd="DS", hc="#a8283a", face=SMOKE, old=True, tab="#a8283a", t="Delta Sigma Theta Sorority, Inc.", ts=15, tw=158, tc="#b04a54", tf=CURSIVE, tb="600")
def delta(k):
    k.add(g(gr.delta_crest(), 54, 77, .92))


@ms("Kappa Alpha Psi", "000", 136, 222, "#c8404a", cd="IU", hc="#c0505c", face=SMOKE, old=True, tab="#c0505c", t="Kappa Alpha Psi Fraternity, Inc.", ts=15, tw=158, tc="#a04a4a", tf=CURSIVE, tb="600")
def kappa(k):
    k.add(g(gr.kappa_crest(), 56, 74, 1.0))


@ms("Omega Psi Phi", cd="MQ", x0=112, x1=246, sc="#7a2a72", hc="#7a2a72", old=True, tab="#7a2a72", hole="#2c2430", t="Omega Psi Phi Fraternity, Inc.", ts=17, tw=156, tc="#5a2a5a", tf=CURSIVE, tb="600", fat=True)
def omega(k):
    k.add(g(gr.omega_crest(letters=False), 55, 76, .92))
    k.over(lab(55, 121, "1911", 8, "#3a2a40", 26, OLDSERIF, "700"))


@ms("Phi Beta Sigma", cd="HU", x0=112, x1=234, sc="#3a7ab8", hc="#3a7ab8", old=True, tab="#3a7ab8", t="Phi Beta Sigma Fraternity, Inc.", ts=14, tw=160, tc="#5a8ac0", tf=CURSIVE, tb="600")
def sigma(k):
    k.add(g(gr.sigma_crest("#2f6cae", "#eef4fa"), 55, 78, .92))


@ms("Sigma Gamma Rho Supporter", cd="IN", x0=108, x1=234, sc="#3a4a9c", hc="#d9c43a", top=(41, "#3a4aa8"), low=(116, "#d2b92a"), t="Sigma Gamma Rho Sorority, Inc.", ts=17, tw=162, tc="#2a3a7a", tf=CURSIVE, tb="500", ty=135, blk="#3a4aa8", co=WHITE, rim="#2f3a7a", sy=47, sh=61, tx=148)
def sgr(k):
    b, gold = "#24305e", "#d9b33a"
    shield = path("M0 -26 C8 -21 17 -20 24 -22 C26 -8 25 8 18 18 C13 25 6 29 0 34 C-6 29 -13 25 -18 18 C-25 8 -26 -8 -24 -22 C-17 -20 -8 -21 0 -26 Z", "#fdfdfd", stroke=BLK, sw=1.4, join="round")
    book = path("M-14 6 C-9 2 -4 3 0 6 C4 3 9 2 14 6 L14 16 C9 12 4 13 0 16 C-4 13 -9 12 -14 16 Z", "#f5e4a8", stroke="#7a5a14", sw=1) + path("M0 6 L0 16 M-11 8 C-8 6 -5 6 -2 8 M2 8 C5 6 8 6 11 8 M-11 11 C-8 9 -5 9 -2 11 M2 11 C5 9 8 9 11 11", "none", stroke="#7a5a14", sw=.7)
    lamp = path("M-9 -4 C-6 0 6 0 8 -4 L14 -8 L10 -9 L6 -7 L-8 -7 Z M-3 0 L3 0 L5 3 L-5 3 Z", gold, stroke="#7a5a14", sw=.7) + path("M14 -9 C12 -13 15 -15 15 -18 C18 -14 18 -11 16 -8 Z", "#d8402c")
    k.add(g(em.scroll(0, -28, 44, 7, "", "#fdfdfd", BLK, BLK, 5) + shield + book + g(lamp, 0, -4, .9), 54, 81, .84))
    k.add(circle(54, 48, 4.4, "#b8283a", stroke=BLK, sw=.8), path("M48 53 C52 50 56 50 60 53 L58 56 L50 56 Z", "#2f7a3c", stroke=BLK, sw=.6), path("M54 45.6 C56 46.6 56 49.4 54 50 C52 49.4 52 46.6 54 45.6", "none", stroke="#f3c0c6", sw=.7), path("M36 106 L44 109 L64 109 L72 106 L70 112 L64 115 L44 115 L38 112 Z", "#fdfdfd", stroke=BLK, sw=.8, join="round"))
    k.over(lab(54, 113.8, "1922", 5, BLK, 13, OLDSERIF, "700"))
    k.over(lab(26, 88, "Σ", 17, b, 10, OLDSERIF, "700", stroke=WHITE, sw=2.4), lab(26, 88, "Σ", 17, b, 10, OLDSERIF, "700"), lab(83, 88, "Ρ", 17, b, 10, OLDSERIF, "700", stroke=WHITE, sw=2.4), lab(83, 88, "Ρ", 17, b, 10, OLDSERIF, "700"))


@ms("Zeta Phi Beta", cd="ZP", x0=106, x1=234, sc="#2f3a90", hc="#2f3f94", old=True, tab="#2f3f94", t="Zeta Phi Beta Sorority, Inc.", ts=13, tw=140, tc="#2a3468", tf=SMALL, tb="600", ty=133)
def zeta(k):
    k.add(g(gr.zeta_crest("#26389c"), 54, 78, 1.06))


# ------------------------------------------------------------ lodges

@ms("Grand Lodge", "A000", 114, 234, "#2a4478", cd="GL", hc="#2f4a80", face="#c6d2e2", old=True, tab="#2f4a80", t="FREEMASON", ts=16, tw=130, tc="#1f3464", tf=OLDSERIF)
def grand_lodge(k):
    b, dk = "#7f9ac0", "#2a4478"
    k.add(path("M55 98 L22 72 L27 67 L55 89 L83 67 L88 72 Z", b, stroke=dk, sw=1.3), path("".join(f"M{27 + i * 4.4:.1f} {75.6 + i * 3.4:.1f} l2.4 -3 M{83 - i * 4.4:.1f} {75.6 + i * 3.4:.1f} l-2.4 -3" for i in range(6)), "none", stroke=dk, sw=.8),
          path("M55 38 C58 38 60 40 60 43 L60 48 L73 100 L69 108 L66 101 L55 60 L44 101 L41 108 L37 100 L50 48 L50 43 C50 40 52 38 55 38 Z", b, stroke=dk, sw=1.3, join="round"), circle(55, 45.4, 3.4, "#dfe7f2", stroke=dk, sw=1.1), path("M46 84 A18 12 0 0 0 64 84", "none", stroke=dk, sw=1.2))
    k.over(lab(55, 84, "G", 19, "#c6d2e2", 15, OLDSERIF, "700", stroke="#c6d2e2", sw=3), lab(55, 84, "G", 19, dk, 15, OLDSERIF, "700"))


@ms("M.W. Stringer Grand Lodge, Prince Hall Affiliated", "00000", 94, 234, "#2f6aa8", cd="MW", hc="#3a7ab4", old=True, t="")
def stringer(k):
    k.add(g(em.compass("#d9b83a", "#4a5a6a"), 54, 74, .82))
    k.over(lab(54, 115, "F&AM", 11, "#3a6a9c", 34, OLDSERIF, "700"), lab(150, 126, "M.W. STRINGER GRAND LODGE", 10.6, "#5a92bc", 150, SERIF, "500", style="italic"), lab(150, 138, "PRINCE HALL AFFILIATED", 10.6, "#5a92bc", 130, SERIF, "500", style="italic"))


@ms("Heroines of Jericho", cd="HJ", x0=116, x1=236, sc="#e02a34", hc="#d8303c", old=True, t="")
def heroines(k):
    r = "#c0504a"
    spokes = path("".join(f"M0 0 L{15 * math.cos(math.radians(a)):.1f} {15 * math.sin(math.radians(a)):.1f}" for a in range(0, 360, 45)), "none", stroke=r, sw=1.3)
    k.add(circle(56, 78, 16, "none", stroke=r, sw=2.4), g(spokes, 56, 78), circle(56, 78, 3, r), path("M42 86 L36 106 M66 92 L74 106 M34 100 L78 100 M70 76 L82 70 L82 100", "none", stroke=r, sw=1.8, cap="round"), path("M80 62 C84 62 85 70 82 72 C79 70 78 64 80 62 Z", r))
    k.over(ins.arc_text("HEROINES OF JERICHO", 50, 0, 8, r, span=62, family=SMALL, cx=56, cy=100), lab(56, 118, "1937", 10, r, 26, OLDSERIF, "600"),
           lab(150, 126, "JOHN L. WEBB GRAND HIGH COURT", 9, "#b04a4a", 154, OLDSERIF, "700"), lab(150, 137, "PRINCE HALL AFFILIATED", 9, "#b04a4a", 116, OLDSERIF, "700"))


@ms("Knights of Columbus", cd="KC", x0=118, x1=234, sc="#33379c", hc="#33379c", old=True, tab="#33379c", t="KNIGHTS OF COLUMBUS", ts=13, tw=138, tc="#2a2f8c", tf=HEAVY, tb="900")
def knights(k):
    k.add(g(bd.kc_emblem("#e6c24a", "#24407a", "#b8323a", "#f4f7fa"), 55, 76, .96))


@ms("Maurice F. Lucas Sr. Grand Chapter, Order of the Eastern Star", "1000", 106, 236, "#2a6ab0", cd="GC", hc="#2a5aa8", t="", co="#2a6ab0", blk="#2a62b4")
def eastern_star(k):
    k.add(g(bd.oes_star(35, cols=("#f6f6f8", "#2b8a4a", "#d8303a", "#2a55b8", "#f0d42c")), 54, 78, 1.0))
    k.over(lab(152, 127, "MAURICE F. LUCAS, SR. GRAND CHAPTER", 8.4, "#3a72b4", 156, MYRIAD, "500"), lab(152, 135.6, "PRINCE HALL AFFILIATED", 6.4, "#3a72b4", 74, MYRIAD, "500"))


# ------------------------------------------------------------ police, fire and rescue

@ms("Law Enforcement Police", "0000E", 118, 252, "#c85a54", hc="#c0605c", face=SMOKE, old=True, tab="#c0605c", t="LAW ENFORCEMENT", ts=13.6, tw=140, tc="#3a4a74", tf=SANS, tb="500", ty=131)
def police(k):
    c = "#3a4a74"
    k.add(g(path("M-24 -26 C-30 -22 -30 -14 -26 -8 C-30 6 -24 22 0 34 C24 22 30 6 26 -8 C30 -14 30 -22 24 -26 C18 -30 8 -28 0 -34 C-8 -28 -18 -30 -24 -26 Z", "#dfe6ee", stroke=c, sw=2) + path("M-14 -24 C-8 -16 8 -16 14 -24 C8 -22 4 -26 0 -30 C-4 -26 -8 -22 -14 -24 Z M-20 -20 C-16 -14 -10 -13 -5 -14 M20 -20 C16 -14 10 -13 5 -14", "none", stroke=c, sw=1.6)
          + rect(-24, -11, 48, 8, "#f3f6fa", 1.4, stroke=c, sw=1) + rect(-21, 13, 42, 8, "#f3f6fa", 1.4, stroke=c, sw=1) + circle(0, 5, 8.4, "#f3f6fa", stroke=c, sw=1.6) + star(0, 5, 6, c), 55, 76, 1.06))
    k.over(lab(55, 71.4, "POLICE", 7, c, 30, SANS, "700"), lab(55, 96.6, "OFFICER", 7, c, 32, SANS, "700"))


@ms("Law Enforcement Sheriff", "0000A", 116, 252, "#2a4a86", hc="#3a5a90", face=SILVER, old=True, tab="#3a5a90", t="LAW ENFORCEMENT", ts=13.6, tw=142, tc="#b8505a", tf=SANS, tb="500", ty=133)
def sheriff(k):
    r = "#d8303c"
    k.add(circle(55, 77, 34, r), poly([(round(55 + (32 if i % 2 == 0 else 19.6) * math.sin(math.radians(i * 30)), 1), round(77 - (32 if i % 2 == 0 else 19.6) * math.cos(math.radians(i * 30)), 1)) for i in range(12)], "#f2f4f8"),
          "".join(circle(55 + 32 * math.sin(math.radians(a)), 77 - 32 * math.cos(math.radians(a)), 2.4, "#f2f4f8") for a in range(0, 360, 60)))
    k.over(lab(55, 76, "SHERIFF", 9, r, 34, SANS, "700"), lab(55, 86, "OFFICE", 9, r, 28, SANS, "700"))


@ms("Law Enforcement State", "0000E", 120, 256, "#c84a4c", hc="#c0555c", face=SMOKE, old=True, tab="#c0555c", t="LAW ENFORCEMENT", ts=13.6, tw=142, tc="#3a4a74", tf=SANS, tb="500", ty=131)
def state_police(k):
    k.add(g(outline("#dfe8ee", "#3a5a8a", 1.2), 32, 38, 1.16))
    k.over(lab(58, 74, "STATE", 11, "#2a3f74", 36, SANS, "700"))


def star_on_state(k, x, y, s=1.0, blue="#1f5a8c", gold="#e0a83a"):
    """The officers' association badge: a gold six-pointed star over the state."""
    tri = "M0 -31 L26.8 15.5 L-26.8 15.5 Z"
    k.add(g(outline(blue), x - 25 * s, y - 38 * s, 1.17 * s), g(path(tri, gold, stroke="#8a5a1c", sw=.9) + g(path(tri, gold, stroke="#8a5a1c", sw=.9), rotate=180) + path("M0 -31 L0 31 M-26.8 -15.5 L26.8 15.5 M26.8 -15.5 L-26.8 15.5", "none", stroke="#b8802a", sw=.7) + circle(0, 0, 15.4, "#f4ecd2", stroke="#8a5a1c", sw=1) + circle(0, 0, 10.4, "#dfeaf0", stroke="#8a5a1c", sw=.7)
          + path("M-9 3 C-4 -1 -3 2 1 0 C4 -2 7 1 9.6 2 C8 7 4 10.4 0 10.4 C-4 10.4 -8 7 -9 3 Z", "#3f7a4c") + path("M-7 -2 C-4 -7 0 -3 0 1 C0 -3 4 -7 7 -2 C4 -3 2 0 0 3 C-2 0 -4 -3 -7 -2 Z", "#6a4a2c") + circle(0, -3.4, 1.5, "#ffffff") + ins.arc_text("LAW ENFORCEMENT", 11.4, 0, 2.9, "#5a3a14", span=170, family=SANS) + ins.arc_text("OFFICERS ASSN", 11.8, 180, 2.9, "#5a3a14", span=130, family=SANS, inside=True), x, y, s))


@ms("Mississippi Law Enforcement Officers Association", "00000", 104, 238, "#2f6aa4", cd="PL", cc="#3a6aa4", hc="#c8404c", face=LILAC, old=True, tab="#c8707a", t="LAW ENFORCEMENT SUPPORTER", ts=12, tw=152, tc="#c0404a", tf=CONDENSED, tb="700", ty=132)
def leoa(k):
    star_on_state(k, 54, 77, 1.08)


@ms("MS Law Enforcement Officer Association Supporter", cd="PM", x0=108, x1=234, sc="#24407a", hc="#24407a", co="#24407a", t="LAW ENFORCEMENT SUPPORTER", ts=11, tw=140, tx=146, tc="#d8303a", tf=CONDENSED, tb="700", ty=131, blk=WHITE, bink="#24407a", sy=48, sh=62)
def leoa_supporter(k):
    k.over(rect(251, 121, 32, 18.6, "none", stroke="#24407a", sw=.8))
    star_on_state(k, 54, 77, 1.04, "#24407a")


@ms("Retired Career Law Enforcement Officer", "00000", 104, 238, "#2a66a0", cd="RE", hc="#d8404c", old=True, tab="#d8606a", t="RETIRED LAW ENFORCEMENT", ts=12.6, tw=150, tc="#c8404a", tf=CONDENSED, tb="700", ty=134)
def retired_leo(k):
    star_on_state(k, 54, 77, 1.08, "#2a6a9a")


@ms("Retired Troopers", cd="RT", x0=104, x1=232, sc="#2f3f80", hc="#26346e", old=True, tab="#2f4a80", hole="#24262e", t="RETIRED STATE TROOPERS", ts=12, tw=144, tc="#26346e", tf=SANS, ty=131)
def troopers(k):
    y, dk = "#f3dc3a", "#2a2c34"
    k.add(g(outline(y, dk, .9), 28, 38, 1.24), circle(56, 73, 12.4, "#e6e9f2", stroke=dk, sw=1), circle(56, 73, 8.4, "#2f4a90", stroke=dk, sw=.8), star(56, 73, 7, "#f3dc3a", stroke=dk, sw=.5))
    k.over(*[lab(57, yy, t, 4.8, dk, w, SANS, "700") for yy, t, w in ((48, "MISSISSIPPI", 26), (53.4, "HIGHWAY", 21), (58.8, "SAFETY PATROL", 32), (91.4, "TROOPER", 22))])


@ms("Fire Fighters", "0000F", 116, 250, "#2a4a8a", hc="#3a5486", face=SMOKE, old=True, tab="#3a5486", t="FIREFIGHTER", ts=14, tw=104, tc="#b8444c", tf=SANS, ty=132)
def fire(k):
    k.add(g(bd.fire_cross("#e6ecef", "#b0484e", "#e6ecef", "", sw=1.8), 55, 77, .98), g(bd.fire_helmet("#e6ecef", "#b0484e", "1"), 55, 77.4, .44))
    k.over(ins.arc_text("FIRE", 25, 0, 6, "#b0484e", span=24, family=SANS, cx=55, cy=77), ins.arc_text("DEPT", 24.6, 180, 6, "#b0484e", span=26, family=SANS, inside=True, cx=55, cy=77), path("M30 71 L30 83 M27 74 L33 74 M28 71 L32 71 M78 72 L82 72 L81 82 L79 82 Z", "none", stroke="#b0484e", sw=1.4))


@ms("Professional Fire Fighter", cd="PF", x0=108, x1=234, face=LILAC, low=(120, "#d0282f"), t="Professional Firefighter", ts=16, tw=152, tc="#6a0f16", tf="'Old English Text MT','Blackmoor LET','Apple Chancery',serif", tb="700", ty=140, tab=BLK)
def pro_fire(k):
    k.add(g(bd.fire_cross("#f0f2f7", "#c8303a", "#f0f2f7", "", sw=1.8), 55, 77, 1.0), g(bd.fire_helmet("#f0f2f7", "#c8303a", "1"), 55, 77.4, .44))
    k.over(ins.arc_text("PROF.", 25, 0, 5.4, "#c8303a", span=28, family=SANS, cx=55, cy=77), ins.arc_text("FIGHTERS", 25, 180, 4.8, "#c8303a", span=42, family=SANS, inside=True, cx=55, cy=77), g(lab(0, 2, "FIRE", 5.4, "#c8303a", 15, SANS, "700"), 28.6, 77, rotate=-90), g(lab(0, 2, "IAFF", 5.4, "#c8303a", 15, SANS, "700"), 81.4, 77, rotate=90))


@ms("Honoring Fallen Officers", cd="FO", x0=108, x1=236, hc="#2f3a80", t="")
def fallen(k):
    n, dk = "#22307a", "#0f1a4a"
    k.add(path("M34 118 C42 100 52 84 60 72 C66 62 70 52 64 44 C58 36 46 38 44 48 C42 58 56 80 70 94 L86 108 L92 96 C78 86 60 64 58 54 C57 48 62 48 60 56 C56 70 40 94 26 110 Z", n, stroke=dk, sw=1.4, join="round"), path("M46 50 C46 60 58 80 72 94 M34 112 C44 98 54 84 62 70", "none", stroke="#6a7ac8", sw=1.2),
          rect(80, 121, 142, 15, n), rect(81.6, 122.6, 138.8, 11.8, "none", stroke="#6a7ac8", sw=.8))
    k.over(lab(151, 132, "HONORING FALLEN OFFICERS", 9.4, "#eef0fa", 128, OLDSERIF, "700"))


@ms("Mississippi Association of Emergency Services", "A000", 112, 236, "#2f86c4", cd="EM", cc="#d8303c", hc="#2f5a9c", co="#2f5a9c", t="", blk="#2f5a9c")
def ems(k):
    k.add(g(m.star_of_life("#2a4f96", "#eef3fa", "#2a4f96"), 22, 41, .86))
    k.add(path("M78 131 L94 131 L97 127 L100 136 L103 131 L108 131 M196 131 L204 131 L207 122 L211 139 L214 131 L226 131", "none", stroke="#5a7ab0", sw=1.1))
    k.over(lab(152, 134, "EMS SAVES LIVES", 10.6, "#d0303c", 84, SANS, "900"))


@ms("Mississippi Nurses Foundation", cd="NF", x0=104, x1=232, hc="#3a8ac0", old=True, tab="#3a8ac0", t="Nurses Touch Lives", ts=20, tw=124, tc="#3a86b8", tf=CONDENSED, tb="700", ty=134)
def nurses(k):
    b = "#2f6a9c"
    d = "M54 40 C62 44 74 44 84 40 C86 52 90 60 88 74 C86 92 70 104 54 110 C38 104 22 92 20 74 C18 60 22 52 24 40 C34 44 46 44 54 40 Z"
    rays = "".join(poly([(54, 88), (round(54 + 44 * math.cos(math.radians(a)), 1), round(88 + 44 * math.sin(math.radians(a)), 1)), (round(54 + 44 * math.cos(math.radians(a + 9)), 1), round(88 + 44 * math.sin(math.radians(a + 9)), 1))], "#cfdce8") for a in range(-180, 181, 18))
    cid = k.id("shield")
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    k.add(f'<g clip-path="url(#{cid})">' + path(d, "#f6f9fc") + rays + rect(10, 36, 90, 24, b) + "</g>", path(d, "none", stroke=b, sw=2.6), path("M54 62 C62 72 68 78 65 90 C63 98 58 101 54 101 C48 101 42 97 42 89 C42 80 52 74 54 62 Z", "#d8303c", stroke="#8a1a24", sw=1), path("M54 74 C59 82 61 86 59 93 C57 97 52 97 50 93 C48 87 54 82 54 74 Z", "#fbeff0"))
    k.over(ins.arc_text("NURSES", 54, 0, 11, WHITE, span=46, family=HEAVY, weight="900", cx=54, cy=110))


# ------------------------------------------------------------ professions and civic groups

@ms("Board of Contractors", cd="LC", x0=116, x1=236, sc=BLK, cc="#5a5e68", hc="#5a5f6c", face=SILVER, old=True, tab="#4a5a80", t="", sy=44)
def contractors(k):
    b, dk = "#5a92c0", "#4a4d58"
    towers = "".join(rect(x, 86 - h, w, h, c) for x, w, h, c in ((22, 9, 24, "#9fc0da"), (32, 8, 18, b), (62, 9, 30, b), (72, 10, 40, "#7fb0d4"), (83, 7, 20, b)))
    crane = path("M36 86 L36 44 L40 44 L40 86 M36 50 L40 56 M40 50 L36 56 M36 60 L40 66 M40 60 L36 66 M36 70 L40 76 M40 70 L36 76 M24 46 L84 42 M24 49 L84 45 M38 38 L24 46 M38 38 L76 42.6 M38 38 L38 46 M70 45 L70 56", "none", stroke=dk, sw=1.3) + rect(24, 48, 6, 5, dk)
    brid = path("M14 86 L94 86 L94 90 L14 90 Z", dk) + path("M20 90 C34 90 40 102 41 112 L36 112 C34 102 28 96 20 96 Z M88 90 C74 90 68 102 67 112 L72 112 C74 102 80 96 88 96 Z", dk) + path("M20 90 L20 112 M88 90 L88 112 M28 90 L28 97 M80 90 L80 97", "none", stroke=dk, sw=2)
    k.add(towers, crane, brid, circle(54, 100, 14, "#dfe3ea", stroke=dk, sw=1.6), circle(54, 100, 9.4, "none", stroke=dk, sw=.9), ins.arc_text("STATE BOARD", 10, 0, 3.4, dk, span=140, family=SANS, cx=54, cy=100), ins.arc_text("CONTRACTORS", 10.4, 180, 3.4, dk, span=150, family=SANS, inside=True, cx=54, cy=100), path("M48 104 L60 104 L60 102 L48 102 Z M50 101 L50 96 M54 101 L54 96 M58 101 L58 96 M47 95.6 L54 92 L61 95.6 Z", dk, stroke=dk, sw=1))
    k.add(rect(78, 122, 146, 14, "#e98a74"))
    k.over(lab(151, 132.4, "LICENSED CONTRACTOR", 10, "#a83a2c", 112, SANS, "700"))


@ms("Dental Hygienist", cd="OH", cc="#8a92c8", x0=110, x1=234, hc="#8a92c4", t="PROMOTE DENTAL HEALTH", ts=12, tw=146, tc="#5a68a8", tf=HEAVY, tb="900", ty=132, blk="#8a92c8", co="#8a92c4")
def hygienist(k):
    p = "#9a94cc"
    k.add(g(outline("#4a4868"), 30, 39, 1.28), g(outline(p), 28, 37, 1.28), path("M50 58 C53 55 57 58 60 58 C63 58 67 55 70 58 C74 63 71 70 69 74 C68 80 67 86 64 86 C61 86 62 77 60 77 C58 77 59 86 56 86 C53 86 52 80 51 74 C49 70 46 63 50 58 Z", WHITE, stroke="#6a64a0", sw=1.2))


@ms("Dixie National", cd="DN", x0=114, x1=236, hc="#b8743c", low=(119, "#8a4a1c"), t="SOUTH'S PREMIER RODEO", ts=12, tw=146, tc="#fbf0e2", tf=SMALL, ty=138, co="#3a2a1c")
def dixie(k):
    c, tan, dk = "#8a6a4c", "#e9d8c0", "#4a3a2c"
    boot = path("M18 40 C24 44 34 44 40 40 C40 56 38 66 40 74 C46 82 58 82 66 88 C70 92 70 98 68 102 L42 102 L38 97 L32 97 L32 102 L22 102 C20 88 24 74 20 60 Z", tan, stroke=dk, sw=1.5, join="round") + path("M22 98 L68 98 M24 50 C28 60 34 60 36 48 M26 64 C30 72 34 72 37 62 M42 84 C48 86 52 90 54 96", "none", stroke=c, sw=1.1)
    hat = path("M62 104 C50 104 44 98 46 94 C54 97 60 96 62 92 C62 80 70 76 78 80 C86 76 94 82 92 94 C96 98 100 96 104 94 C102 104 88 108 76 107 C70 107 66 106 62 104 Z", "#d8bf9c", stroke=dk, sw=1.4, join="round") + path("M62 93 C70 98 84 98 92 93 M78 80 C76 86 78 90 80 92", "none", stroke=dk, sw=1.1)
    k.add(boot, g(rect(0, 0, 60, 34, "#b98a58", 2, stroke=dk, sw=1.3) + path("M2 9 L58 9 M2 18 L58 18 M2 27 L58 27", "none", stroke="#8f6438", sw=.7), 38, 48, rotate=-3), g(hat, 14, 14, .9))
    k.over(g(lab(30, 14.6, "DIXIE", 14, "#3a2412", 46, SLABF, "900") + lab(30, 27.4, "NATIONAL", 11, "#3a2412", 53, SLABF, "900"), 38, 48, rotate=-3))


@ms("Electric Power Association", "00000", 100, 236, "#6a2a44", cd="EL", hc="#5fae7a", old=True, tab="#5a9a74", t="Lighting Mississippi", ts=19, tw=126, tc="#8a5a2a", tf="'Bradley Hand','Segoe Print',cursive", tb="700", ty=134)
def electric(k):
    k.add(circle(54, 78, 31, k.rad([(0, "#fbd24a"), (.6, "#f3a22c"), (1, "#b85a1c")]), stroke="#6a3a14", sw=1.4), g(sh.lineman_pole("#241a14"), 16, 39, .72))


@ms("EV Mississippi", cd="EV", cc="#6abf4a", x0=106, x1=234, hc="#2a62b0", t="Charging Forward", ts=19, tw=126, tc="#2a5aa8", tf=BRUSHY, tb="500", ty=131)
def ev(k):
    lime, y = "#8fd04a", "#f0e03a"
    k.add(g(outline("#2a5fb0"), 26, 34, 1.26), circle(56, 74, 14, "none", stroke=lime, sw=3.6), path("M53 56 L59 56 L59 66 L53 66 Z", "#2a5fb0"), path("M56 66 L56 58 M50 49 L62 49 C62 55 60 58 56 58 C52 58 50 55 50 49 Z M53 49 L53 43 M59 49 L59 43", y, stroke=y, sw=2, join="round"),
          path("M46 78 C46 74 48 72.6 49.4 72.4 L51.6 68.6 L60.4 68.6 L62.6 72.4 C64 72.6 66 74 66 78 L66 80.6 L63 80.6 L63 82 L60.4 82 L60.4 80.6 L51.6 80.6 L51.6 82 L49 82 L49 80.6 L46 80.6 Z", lime), path("M52.6 70 L59.4 70 L60.8 72.8 L51.2 72.8 Z", "#2a5fb0"), circle(49.8, 76.6, 1.3, "#2a5fb0"), circle(62.2, 76.6, 1.3, "#2a5fb0"))
    k.over(lab(53, 98, "EV MISSISSIPPI", 5.4, "#eaf4fa", 32, SANS, "700"))


@ms("Mississippi Public Broadcasting", cd="4U", x0=112, x1=242, sc="#26306e", hc="#1f3464", co="#24407a", low=(120, "#1f5f98"), t="MISSISSIPPI PUBLIC BROADCASTING", ts=10.4, tw=150, tc=WHITE, tf=MYRIAD, tb="600", ty=133, blk=WHITE, bink="#24407a", tx=147)
def mpb(k):
    c = "#1f6aa0"
    panel(k, path("M10 119 L10 136 L38 119 Z", FACE))
    k.add(path("M18 50 C18 45 20 43 25 43 L94 43 C99 43 101 45 101 50 L101 84 C101 89 99 91 94 91 L34 91 L18 101 Z", "#fbfbfb", stroke=c, sw=4.4, join="round"))
    k.over(lab(60, 76, "mpb", 34, c, 62, "'Avenir Next','Gill Sans',Arial,sans-serif", "800"))


@ms("Mississippi Realtors", cd="MR", x0=110, x1=234, sc="#24407a", hc="#c8404a", old=True, tab="#c8505a", t="Supporting Housing Opportunity", ts=13, tw=146, tc="#c0484c", tf=SERIF, tb="600", ty=133)
def realtors(k):
    n, gold = "#1f3f78", "#e8c23a"
    k.add(rect(24, 36, 58, 82, n), path("M72 36 C84 36 92 40 94 34 C98 44 90 52 92 62 C94 74 88 82 90 94 C92 104 86 112 80 118 L66 118 C74 108 72 96 76 86 C80 72 72 60 76 50 C78 44 74 40 72 36 Z", gold, stroke="#8a6a14", sw=.8), rect(32, 56, 32, 38, gold), path("M39 88 L39 62 L49 62 C59 62 59 76 50 77 L58 88 L51 88 L44.6 78 L44.6 88 Z M44.6 66.4 L44.6 73.4 L48.6 73.4 C53 73.4 53 66.4 48.6 66.4 Z", n))
    k.over(lab(48, 105, "REALTOR", 8, gold, 32, SERIF, "700"))


@ms("Rotary International", cd="RI", cc="#e8c23a", ce="#8a6a1c", x0=112, x1=234, hc="#2f5a90", t="SERVICE ABOVE SELF", ts=14.6, tw=140, tc="#2a5a8c", tf=MYRIAD, tb="700", ty=133)
def rotary(k):
    dove = path("M106 66 C110 58 118 56 126 60 C136 64 146 66 154 62 C150 44 156 22 172 8 C178 14 182 20 184 28 C190 22 200 18 212 18 C212 34 204 52 190 66 C202 72 218 76 236 76 L228 86 L240 92 C220 100 198 100 182 92 C164 104 140 98 128 82 C122 76 114 72 106 72 Z", "#a9c4b4", .8) + path("M160 58 C160 42 164 26 172 14 M170 62 C174 48 180 38 188 30 M180 66 C190 54 200 40 208 24 M206 84 L228 86", "none", stroke="#fbfbfb", sw=2)
    panel(k, dove)
    k.add(g(m.gear_wheel(), 55, 77, .92))


@ms("Profession of Pharmacy", "00000", 106, 238, "#2f62a0", cd="AE", cc="#d8303c", old=True, t="Ask Your Pharmacist", ts=14, tw=134, tc="#2a5a94", tf=TAHOMA, tb="700", ty=133)
def pharmacy(k):
    r, b = "#d8303c", "#2a5a9c"
    k.add(g(outline(r), 18, 44, 1.02), path("M30 74 L50 74 C50 84 46 88 43 89 L43 91 L49 93 L31 93 L37 91 L37 89 C34 88 30 84 30 74 Z", "#fbfbfb"), g(rect(-1.4, -20, 2.8, 20, "#fbfbfb", 1), 44, 74, rotate=24))
    k.over(lab(75, 90, "R", 52, b, 31, OLDSERIF, "700"), path("M77 86 L92 106 M91 88 L78 106", "none", stroke=b, sw=4.4), path("M74 106 L82 106 M88 106 L96 106 M87 88 L95 88", "none", stroke=b, sw=2.2))


@ms("Professional Hair Designers", cd="BB", cc="#e0822c", x0=112, x1=240, fat=True, hc=BLK, old=True, t="Professional Hair Designer", ts=13, tw=146, tc="#c8642c", tf=SERIF, tb="700", ty=133)
def hair(k):
    r, b, o, dk = "#cf3a3c", "#2f5a9c", "#e0822c", "#3a2214"
    cid = k.id("pole")
    k.defs.append(f'<clipPath id="{cid}">{rect(17, 54, 16, 48, WHITE)}</clipPath>')
    k.add(rect(17, 54, 16, 48, "#fbfbfb"), f'<g clip-path="url(#{cid})">' + "".join(path(f"M14 {y} L36 {y - 14} L36 {y - 8} L14 {y + 6} Z", c) for i, y in enumerate(range(56, 124, 11)) for c in ((r, b)[i % 2],)) + "</g>", rect(17, 54, 16, 48, "none", stroke=dk, sw=1), path("M15 54 L35 54 L33 48 L17 48 Z M15 102 L35 102 L33 109 L17 109 Z", "#a9b4c0", stroke=dk, sw=1), circle(25, 43.6, 5, "#e6ecf2", stroke=dk, sw=1))
    # a fox sitting up, brush curled round, scissors in one paw
    k.add(path("M82 104 C98 98 100 78 90 66 C94 82 86 90 76 92 Z", o, stroke=dk, sw=1.1), path("M94 74 C92 70 91 68 90 66 C95 70 98 76 98 82 C97 79 96 76 94 74 Z", "#fbf6ec"), path("M56 74 C50 84 46 96 48 107 L80 107 C86 98 84 84 76 74 Z", o, stroke=dk, sw=1.2), path("M61 78 C58 88 58 98 62 106 L72 106 C75 98 74 86 71 78 Z", "#fbf0dc"),
          path("M48 107 C46 103 52 101 56 104 L58 107 Z M80 107 C82 103 76 101 72 104 L70 107 Z", dk), path("M50 40 L56 50 L74 50 L82 40 C86 50 85 58 82 63 C78 72 70 78 65 79 C60 78 53 72 49 63 C46 57 47 48 50 40 Z", o, stroke=dk, sw=1.3, join="round"), path("M49 61 C54 58 60 62 65 72 C70 62 76 58 82 61 C78 72 70 78 65 79 C60 78 53 72 49 61 Z", "#fbf0dc"),
          path("M52 45 L56 51 L51 53 Z M80 45 L75 51 L80.6 53 Z", dk), circle(58, 59, 1.7, dk), circle(73, 59, 1.7, dk), path("M62.6 74 L67.6 74 L65 78 Z", dk), path("M52 84 C44 82 40 78 38 72", "none", stroke=o, sw=5, cap="round"), path("M38 72 L44 56 M38 72 L34 55", "none", stroke="#6a7480", sw=1.8), circle(36, 76, 2.6, "none", stroke="#6a7480", sw=1.4), circle(41, 76, 2.6, "none", stroke="#6a7480", sw=1.4))


@ms("National Rifle Association", cd="NR", x0=116, x1=236, sc="#2f4a8c", hc="#c84a54", t="Shall Not Be Infringed", ts=13, tw=112, tx=168, tc="#4a5a7a", tf=SMALL, tb="600", ty=132, co="#24407a", blk="#2a4478", cx=265)
def nra(k):
    b, r = "#24407c", "#c8303c"
    flag = path("M0 0 L68 0 C58 16 46 26 30 34 C18 42 8 52 0 62 Z", b) + "".join(star(x, y, 3.6, WHITE) for x, y in ((8, 10), (20, 9), (32, 9), (44, 10), (56, 8), (14, 20), (26, 20), (38, 20), (8, 30), (20, 31), (8, 42)))
    flag += "".join(path(f"M0 {100 + i * 18} C{24 + i * 8} {92 + i * 14} {48 + i * 10} {98 + i * 10} {70 + i * 14} {112 + i * 9} L{78 + i * 14} {122 + i * 9} C{52 + i * 10} {108 + i * 10} {26 + i * 8} {102 + i * 14} 0 {110 + i * 18} Z", r) for i in range(4))
    panel(k, flag)
    k.add(circle(56, 77, 35, WHITE), circle(56, 77, 33.6, BLK), circle(56, 77, 32.4, "none", stroke="#d9b04a", sw=.8), circle(56, 77, 23.6, r, stroke="#f3ead0", sw=1.2), ins.arc_text("NATIONAL RIFLE", 25.4, 0, 6.2, "#f6efdc", span=160, family=SANS, cx=56, cy=77), ins.arc_text("ASSOCIATION", 25.6, 180, 6.2, "#f6efdc", span=124, family=SANS, inside=True, cx=56, cy=77), g(ins.eagle_up("#d9b04a", "#5a3a10", shield=False), 56, 75, .5))


@ms("New Orleans Saints", cd="NO", cc="#7a808c", x0=116, x1=226, face="#dfe2e8", old=True, tab="#7a808c", hc="#5a5e6a", t="", rim="#6a7488", sy=44)
def saints(k):
    gold, n = "#c2a070", "#4a5a7c"
    panel(k, path("M0 0 L300 0 L300 40 C230 30 160 34 100 48 C60 56 28 64 0 74 Z", gold), path("M300 40 C230 30 160 34 100 48 C60 56 28 64 0 74", "none", stroke=n, sw=2.4), path("M300 44 C230 34 160 38 100 52 C60 60 28 68 0 78", "none", stroke="#f2ead8", sw=1.4))
    k.add(m.tall_fleur(55, 74, 78, gold, n, 2.4))
    k.over(lab(96, 134, "WORLD", 12, n, 44, SLABF, "700"), rect(122, 122, 42, 14, "#d8505c", 7), lab(143, 132.4, "XLIV", 10, WHITE, 28, SLABF, "700"), lab(199, 134, "CHAMPIONS", 12, n, 62, SLABF, "700"))


@ms("Sons of Confederate Veterans", cd="CV", cc="#d8404a", x0=116, x1=236, sc="#2f4a86", hc="#3a5a90", face=SILVER, old=True, tab="#4a5a80", t="SONS OF CONFEDERATE VETERANS", ts=13, tw=160, tc="#c8404a", tf=CONDENSED, tb="700", ty=133)
def scv(k):
    r, b, w = "#c8303a", "#2f4a86", "#f3f4f8"
    def battle(x, y, s):
        return g(rect(0, 0, 24, 24, r) + path("M0 0 L24 24 M24 0 L0 24", "none", stroke=w, sw=6) + path("M0 0 L24 24 M24 0 L0 24", "none", stroke=b, sw=4) + "".join(star(px, py, 1.5, w) for px, py in ((12, 12), (7.6, 7.6), (3.4, 3.4), (16.4, 16.4), (20.6, 20.6), (16.4, 7.6), (20.6, 3.4), (7.6, 16.4), (3.4, 20.6))), x, y, s)
    k.add(rect(26, 38, 52, 32, w, stroke="#7a8094", sw=.6), rect(26, 38, 52, 10.6, b), rect(26, 59.4, 52, 10.6, r), battle(26, 38, .888))
    k.add(rect(30, 78, 44, 38, "#e6e8f0", 3, stroke=b, sw=1.2), battle(40, 85, 1.0), rect(38, 83, 28, 28, "none", stroke=b, sw=1.2))


@ms("State Flag", cd="SF", x0=114, x1=234, hc="#a9acb4", t="")
def state_flag(k):
    r, n, y = "#c8202e", "#13294b", "#e8a62c"
    k.add(rect(17, 48, 78, 48, r, stroke="#7a1a24", sw=.4), rect(35.6, 48, 40.8, 48, y), rect(38, 48, 36, 48, n))
    ring = "".join(star(56 + 14.6 * math.sin(math.radians(a)), 72 - 14.6 * math.cos(math.radians(a)), 1.5, WHITE) for a in range(-126, 127, 18) if a)
    petal = "M0 2 C-4 -2 -4 -8 0 -11 C4 -8 4 -2 0 2 Z"
    k.add(ring, star(56, 57.6, 2.6, y), g("".join(g(path(petal, WHITE, stroke="#8a94a8", sw=.4), rotate=a) for a in (-84, 84, -52, 52, -20, 20)) + circle(0, .4, 2.2, y), 56, 77, .92))
    k.over(ins.arc_text("IN GOD WE TRUST", 13.4, 180, 3.4, WHITE, span=78, family=SANS, inside=True, cx=56, cy=72.6))


@ms("Mississippi Golf Association", cd="PG", x0=110, x1=236, t="Play Golf Mississippi", ts=14, tw=136, tc="#6aa85a", tf=OLDSERIF, tb="600", ty=133)
def golf(k):
    gr_ = "#4aa83c"
    k.add(g(outline(gr_), 46, 42, 1.06))
    k.add(g(m.golfer(BLK), 24, 43, .56), path("M74 128.6 L80 128.6 M220 128.6 L226 128.6", "none", stroke="#6aa85a", sw=1.2))


@ms("Mississippi Tennis Association", cd="MS", x0=118, x1=236, sc="#2a4478", hc="#2f4a80", old=True, tab="#3a5a8c", t="Play Tennis", ts=20, tw=92, tc="#2f4a80", tf=SERIF, tb="600", tk=dict(style="italic"))
def tennis(k):
    n, r, p = "#24305c", "#d8303c", "#a02a4c"
    cid = k.id("sq")
    k.defs.append(f'<clipPath id="{cid}">{rect(26, 42, 64, 64, WHITE)}</clipPath>')
    mesh = path("".join(f"M{x} 40 L{x} 100 M30 {x - 10} L94 {x - 10}" for x in range(46, 104, 5)), "none", stroke="#c86a84", sw=.7)
    head_ = "M52 74 C48 60 58 48 70 48 C84 48 88 60 84 72 C80 84 68 90 60 86 C55 84 53 79 52 74 Z"
    hid = k.id("strings")
    k.defs.append(f'<clipPath id="{hid}"><path d="{head_}"/></clipPath>')
    k.add(rect(26, 42, 64, 64, n), f'<g clip-path="url(#{cid})">' + f'<g clip-path="url(#{hid})">{mesh}</g>' + path(head_, "none", stroke=p, sw=4) + path("M54 82 L46 98 M62 88 L50 100 M50 96 L38 112", "none", stroke=p, sw=4) + path("M48 98 L38 112", "none", stroke="#e6d9dc", sw=6) + "</g>", circle(70, 61, 8.4, "#f0ea9a", stroke="#c8b84a", sw=.8), path("M63.6 56 C68 59 68 65 64.6 68 M76.6 56 C73 59 73 65 76 67.4", "none", stroke="#fdfdf0", sw=1.2))
    k.over("".join(lab(32, 51.6 + i * 9.8, c, 10.4, r, 8, HEAVY, "900", stroke=WHITE, sw=2) + lab(32, 51.6 + i * 9.8, c, 10.4, r, 8, HEAVY, "900") for i, c in enumerate("TENNIS")))


@ms("Mixed Martial Arts", cd="KO", x0=120, x1=234, hc=BLK, old=True, tab="#24221c", t="", sy=44)
def mma(k):
    gd, dk, br = "#d9a83a", "#4a3410", "#3a3420"
    panel(k, rect(0, 0, 80, 150, br), rect(80, 0, 2.4, 150, gd))
    k.add(rect(112, 122, 80, 15, "#8a7a4a"), rect(113, 123, 78, 13, br))
    k.over(lab(152, 133.6, "MMA", 13.6, "#f3ead0", 44, HEAVY, "900"))
    lite = "#f3d67a"
    def limb(pts, w):
        d = "M" + " L".join(f"{x} {y}" for x, y in pts)
        return path(d, "none", stroke=dk, sw=w + 1.8, cap="round", join="round") + path(d, "none", stroke=gd, sw=w, cap="round", join="round")
    # a fighter throwing a high kick, wrapped fists up
    fig = limb([(45, 62), (55, 56), (52, 45)], 5) + limb([(38, 86), (33, 104), (41, 122)], 8) + limb([(41, 122), (49, 123)], 4.6) + limb([(43, 85), (58, 74), (70, 52)], 7.4) + limb([(70, 52), (75, 47)], 4.4)
    fig += path("M26 58 C32 53 44 54 50 60 C52 70 50 80 47 88 L32 88 C30 78 24 68 26 58 Z", gd, stroke=dk, sw=1) + path("M31 82 L48 82 C54 82 58 78 60 74 L63 80 C58 88 52 91 46 92 L42 98 L31 97 C30 92 30 86 31 82 Z", "#7a2420", stroke=dk, sw=1) + limb([(28, 62), (18, 70), (24, 58)], 5.4)
    fig += circle(24.6, 55, 4.2, "#b8302c", stroke=dk, sw=.9) + circle(52, 42.6, 4.2, "#b8302c", stroke=dk, sw=.9) + path("M31 41 C33 36 41 36 43 41 C44 46 43 50 40 53 C37 55 34 54 32 51 C30 48 30 44 31 41 Z", gd, stroke=dk, sw=1) + path("M30.6 43 C30 36 36 33 41 36 C43 37.6 43.6 40 43.4 42 C40 39 35 39 30.6 43 Z", dk)
    fig += path("M33 62 C36 66 40 66 44 62 M39 66 L40 80 M34 71 L45 71 M34 76 L45 76", "none", stroke=lite, sw=1.3) + path("M37 45.6 L40 45.6 M36 50 L40 50", "none", stroke=dk, sw=1)
    k.add(fig)


@ms("Mississippi Motosteps", cd="MO", x0=108, x1=234, hc="#d98a54", low=(116, "#1b1b1d"), t="", ty=136, blk="#3a2c24", sy=46, sh=61)
def motosteps(k):
    panel(k, path("M84 60 C130 40 180 60 230 44 L262 56 C240 66 230 62 214 72 C236 80 262 90 274 112 L230 112 C222 96 200 88 180 92 C160 104 130 112 100 108 C130 100 140 90 150 78 C130 74 100 74 84 78 Z", "#f3c8a4", .9), rect(0, 104, 300, 14, k.lin([(0, "#1b1b1d", 0), (1, "#1b1b1d", 1)])))
    k.add(rect(24, 50, 60, 52, "#1a1a1c", 1), rect(26, 52, 56, 48, "none", stroke="#e07a30", sw=1), g(m.moto("#e07a30"), 34, 58, .56))
    k.over(lab(54, 91, "MISSISSIPPI", 6.6, "#f3ece4", 44, SANS, "700"), lab(54, 98, "MOTORCYCLE SAFETY", 4.4, "#f3ece4", 48, SANS, "600"), lab(109, 136, "LOOK TWICE", 11.4, WHITE, 60, HEAVY, "900"), lab(186, 136, "FOR MOTORCYCLES", 11.4, "#e8803a", 88, HEAVY, "900"))


@ms("Antique Car", "000000", 100, 262, "#20222a", face=SMOKE, hc="none", fat=True, t="", blk=None, co=None, sy=48, sh=62, hx=149)
def antique(k):
    k.over(lab(150, 33, "M I S S I S S I P P I", 22, "#20222a", 132, "'Gill Sans','Trebuchet MS',sans-serif", "600"), lab(48, 58, "Antique", 19, "#2a2c34", 60, "'Old English Text MT','Blackmoor LET','Apple Chancery',serif", "700"), lab(33, 76, "Car", 19, "#2a2c34", 30, "'Old English Text MT','Blackmoor LET','Apple Chancery',serif", "700"))
    wheel = circle(0, 0, 10, "none", stroke=BLK, sw=1.8) + path("".join(f"M0 0 L{9 * math.cos(math.radians(a)):.1f} {9 * math.sin(math.radians(a)):.1f}" for a in range(0, 360, 30)), "none", stroke=BLK, sw=.7) + circle(0, 0, 2.2, BLK)
    k.add(g(wheel, 32, 109, 1), g(wheel, 77, 109, 1), path("M24 100 C30 94 38 96 42 102 L62 102 C66 95 74 92 86 97 L85 100 C78 97 71 99 67 106 L42 106 C38 100 31 98 25 103 Z", BLK), path("M34 97 L33 84 C38 82 42 84 43 90 L54 92 L56 88 L74 88 C80 89 82 92 82 96 L70 97 L64 102 L40 102 Z", BLK), path("M56 90 L64 80 M61 78 L68 82 M34 84 L30 78", "none", stroke=BLK, sw=1.5), circle(84, 92, 2.6, "none", stroke=BLK, sw=1.3))


@ms("Amateur Radio", "AAA000", 98, 288, "#2a8a4c", hc="#2f8a50", old=True, tab="#2a7a48", t="ADAMS", ts=19, tw=88, tc="#2a8a4c", tf=SANS, ty=137, fat=False, sy=46, sh=64)
def ham(k):
    c = "#2a8a4c"
    k.over("".join(lab(20, 48 + i * 11.6, ch, 10.6, c, 7, SANS, "500") for i, ch in enumerate("AMATEUR")) + "".join(lab(33, 60 + i * 11.6, ch, 10.6, c, 7 if ch != "I" else 2.4, SANS, "500") for i, ch in enumerate("RADIO")))
    k.add(path("M62 50 L58 118 M66 50 L70 118 M62.6 56 L65.6 62 L61.6 68 L66.6 76 L61 84 L67.6 92 L60 100 L69 110 M48 42 L80 42 M52 38 L52 46 M58 38 L58 46 M64 36 L64 50 M70 38 L70 46 M76 38 L76 46", "none", stroke=c, sw=1.4), path("M62 60 L42 118 M66 60 L88 118 M61 84 L44 118 M67 84 L86 118", "none", stroke=c, sw=.7), path("M54 118 L74 118 L74 121 L54 121 Z", c))


@ms("Band of Choctaw Indians", cd="CI", x0=108, x1=234, face=[(0, "#f4f2f1"), (.5, "#cfc9c6"), (1, "#a59d9a")], t="CHAHTA", ts=16, tw=78, tc="#3a3436", tf=OLDSERIF, ty=131, rim="#a59d9a")
def choctaw(k):
    y, b = "#e0b23a", "#2a3f8a"
    k.add(circle(53, 77, 35, y, stroke="#6a4a14", sw=1), "".join(circle(53 + 33 * math.cos(math.radians(a)), 77 + 33 * math.sin(math.radians(a)), 1.2, "#8a5a1c") for a in range(0, 360, 20)), circle(53, 77, 23.6, b, stroke="#6a4a14", sw=1), ins.arc_text("MISSISSIPPI BAND", 25.4, 0, 5.8, "#3a2a10", span=150, family=SANS, cx=53, cy=77), ins.arc_text("CHOCTAW INDIANS", 25.4, 180, 5.4, "#3a2a10", span=146, family=SANS, inside=True, cx=53, cy=77),
          path("M37 72 C42 66 48 66 53 70 C58 66 64 66 69 72 L66 74 C62 71 58 72 53 75 C48 72 44 71 40 74 Z", "#f3ead0"), rect(43, 76, 20, 10, "#c8303a", stroke="#f3ead0", sw=.8), path("M43 79 L63 79 M43 82.6 L63 82.6 M50 76 L50 86 M56 76 L56 86", "none", stroke="#f3ead0", sw=.6), path("M40 90 L66 90 M44 93.6 L62 93.6", "none", stroke="#f3ead0", sw=1.4))
    dia = lambda x: path(f"M{x} 126.4 l4 -4 l4 4 l-4 4 Z", "#b83a40", stroke="#6a1f24", sw=.5)
    k.add("".join(dia(x) for x in (66, 74, 82, 90, 98)), "".join(dia(x) for x in (194, 202, 210, 218, 226)))

