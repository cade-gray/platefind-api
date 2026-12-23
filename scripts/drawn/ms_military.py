"""Mississippi's military and veteran plates. See ms.py for the frame."""

import insignia as ins
import motifs as m
from badges import pol
from kit import SANS, circle, g, path, rect, star
from lettering import lab
from ms import BLK, CURSIVE, MIST, MYRIAD, NAVY, PALE, RED, SERIF, SLABF, TAHOMA, WHITE, ms, panel

TIMES = "'Minion Pro','Times New Roman',Times,serif"
BRANCHES = (("Air Force", "AF", "air"), ("Army", "AY", "army_mark"), ("Coast Guard", "CG", "coast"), ("Marine", "MR", "marine"), ("Navy", "NV", "navy"))


# ------------------------------------------------ the departments' seals, r 100

def dept_air():
    """White lettered ring, blue starred field, a brown eagle over a pale blue
    shield with the winged thunderbolt."""
    b, gold = "#1f4f8c", "#c9a24e"
    out = circle(0, 0, 97, WHITE, stroke=gold, sw=6) + circle(0, 0, 73, b, stroke="#8a9ab0", sw=1)
    out += "".join(star(*pol(65, a), 4.6, WHITE) for a in range(-120, 121, 24))
    out += path("M-15 -44 C-14 -58 14 -58 15 -44 L20 -22 L-20 -22 Z", "#f2f5f8")
    wing = path("M4 -40 C12 -44 24 -44 40 -54 C39 -47 36 -43 32 -40 C32 -36 28 -32 23 -31 C20 -27 15 -25 10 -26 L6 -24 Z", "#7a5230", stroke="#3e2712", sw=1.2) + path("M14 -37 L30 -44 M14 -32 L27 -37 M12 -28 L21 -32", "none", stroke="#c8a070", sw=1)
    out += wing + g(wing, 0, 0, -1, sy=1) + path("M-7 -40 C-8 -52 8 -52 7 -40 L6 -22 L-6 -22 Z", "#6a4526", stroke="#3e2712", sw=1) + path("M-5.4 -41 C-6 -51 4 -52 6 -45 C5 -41 4 -39 4 -37 L-4 -37 Z", WHITE, stroke="#5a6470", sw=.8) + path("M4 -48 L11 -45 L6 -42 Z", "#e2ae30") + circle(2, -46, 1, BLK)
    out += path("M-24 -21 L24 -21 L24 -16 L-24 -16 Z", "#f2f5f8", stroke="#8a9ab0", sw=.8) + path("M-24 -18.5 L24 -18.5", "none", stroke="#8a9ab0", sw=1.6)
    d = "M-24 -13 L24 -13 L32 -5 C28 8 32 22 31 32 C29 46 12 50 0 58 C-12 50 -29 46 -31 32 C-32 22 -28 8 -32 -5 Z"
    out += path(d, "#a6d0e6", stroke="#f2f6fa", sw=2) + path("M-31 32 C-27 27 -23 27 -20 31 C-17 35 -13 35 -10 31 C-7 27 -3 27 0 31 C3 35 7 35 10 31 C13 27 17 27 20 31 C23 35 27 35 31 32 C29 46 12 50 0 58 C-12 50 -29 46 -31 32 Z", WHITE)
    out += path("".join(f"M0 9 L{pol(20 if i % 2 else 15, i * 22.5)[0]} {9 + pol(17 if i % 2 else 13, i * 22.5)[1]:.1f} " for i in range(16)), "none", stroke="#c8a83a", sw=1.6)
    out += path("M-26 2 C-16 2 -8 5 -3 8 L-1 1 L1 1 L3 8 C8 5 16 2 26 2 C20 11 11 14 3 14 L0 24 L-3 14 C-11 14 -20 11 -26 2 Z", "#c8a83a", stroke="#6a5418", sw=1)
    return out + ins.arc_text("DEPARTMENT OF THE AIR FORCE", 77.6, 0, 15.6, "#1f2f50", span=214, weight="600") + ins.arc_text("UNITED STATES OF AMERICA", 78, 180, 10, "#1f2f50", span=112, weight="600", inside=True) + "".join(circle(*pol(83, a), 2, "#1f2f50") for a in (118, 242))


def dept_marine():
    """Gold rope, a blue lettered ring and the eagle, globe and anchor on red."""
    out = circle(0, 0, 86, "#3f4f9c") + ins.rope(93, "#d8c07a", "#3a2c10", 11, 60) + circle(0, 0, 86, "none", stroke="#f2ead0", sw=3)
    out += circle(0, 0, 60, "#dc3a30", stroke="#f6f0e4", sw=4) + ins.egA(3, 4, .68, "#e8c566", "#8a5c1a", "#f6f1e2", "#b8a888")
    return out + ins.arc_text("DEPARTMENT OF THE NAVY", 65.6, 0, 16, "#f6f3ea", span=176, weight="600") + ins.arc_text("UNITED STATES MARINE CORPS", 65.6, 180, 13.4, "#f6f3ea", span=156, weight="600", inside=True)


def dept_navy():
    """A gold rim, a dark lettered ring, and an eagle on an anchor before a ship
    under sail and green land."""
    dk = "#1f4a5c"
    out = circle(0, 0, 97, "#e0d2a0", stroke="#8a7a44", sw=2) + ins.rope(94, "#e6d8a8", "#a8955a", 8, 72) + circle(0, 0, 87, dk) + circle(0, 0, 60, "#cfe4f2", stroke="#e0d2a0", sw=3)
    out += path("M-57 18 C-40 14 -20 20 0 16 C22 12 40 18 57 14 C55 24 52 32 46 38 L-46 38 C-52 32 -56 26 -57 18 Z", "#f4f7fa") + path("M4 38 C16 26 40 20 56 22 C50 40 34 54 14 58 C-8 60 -28 54 -40 45 C-24 40 -10 42 4 38 Z", "#5f9a48", stroke="#3a6a30", sw=1)
    # the ship
    out += path("M-26 6 L30 2 C28 12 22 17 14 18 L-12 19 C-20 18 -24 13 -26 6 Z", "#5a3a26", stroke="#2c1a10", sw=1) + path("M-14 6 L-16 -44 M4 4 L4 -52 M20 3 L22 -42", "none", stroke="#4a3220", sw=2)
    for x, y, w, h in ((-28, -14, 24, 18), (-26, -31, 20, 15), (-8, -18, 26, 20), (-6, -36, 21, 16), (-3, -48, 14, 10), (13, -14, 20, 16), (14, -30, 16, 14)):
        out += path(f"M{x} {y} C{x + w * .3:.1f} {y + 3} {x + w * .7:.1f} {y + 3} {x + w} {y} C{x + w + 3} {y + h * .5:.1f} {x + w + 2} {y + h * .8:.1f} {x + w} {y + h} C{x + w * .7:.1f} {y + h + 3} {x + w * .3:.1f} {y + h + 3} {x} {y + h} C{x + 3} {y + h * .6:.1f} {x + 3} {y + h * .3:.1f} {x} {y} Z", "#fbfaf4", stroke="#8a93a0", sw=1.1)
    out += path("M-16 -46 L-28 -49 L-16 -52 Z M4 -54 L18 -57 L4 -60 Z M22 -44 L33 -47 L22 -50 Z", "#c8303a")
    # the eagle on the anchor's shank
    wing = path("M6 24 C18 18 22 2 32 -8 C38 -15 47 -18 54 -26 C54 -8 50 8 41 20 C33 32 20 38 8 36 Z", "#7a4428", stroke="#33180c", sw=1.6) + path("M14 28 C24 20 30 6 42 -8 M20 32 C30 26 38 12 49 -8 M28 32 C36 26 44 14 50 2", "none", stroke="#c08a5c", sw=1.3)
    out += path("M-36 47 L34 40", "none", stroke="#c9a53c", sw=5) + path("M-28 34 C-40 40 -40 54 -24 56", "none", stroke="#c9a53c", sw=4.4) + circle(38, 39.6, 5, "none", stroke="#c9a53c", sw=3)
    out += wing + g(wing, 0, 0, -1, sy=1) + path("M-9 14 C-10 4 10 4 9 14 L10 34 C6 42 -6 42 -10 34 Z", "#6a3a20", stroke="#33180c", sw=1.2) + path("M-8 40 L-14 54 L0 49 L14 54 L8 40 Z", "#7a4428", stroke="#33180c", sw=1.2)
    out += path("M-7 14 C-8 2 -2 -2 3 -1 C9 0 9 8 7 15 Z", "#fbfaf4", stroke="#5a6470", sw=1) + path("M-4 2 L-12 4 L-9 9 L-4 8 Z", "#e2ae30", stroke="#8a6414", sw=.6) + circle(-1, 4, 1.2, BLK)
    return out + ins.arc_text("DEPARTMENT OF THE NAVY", 65, 0, 15.4, "#f0e6c0", span=172, weight="600") + ins.arc_text("UNITED STATES OF AMERICA", 65, 180, 14.4, "#f0e6c0", span=164, weight="600", inside=True)


def merchant_seal():
    """A striped shield and anchor under a grey chief in a lettered white ring,
    compass points at the quarters."""
    gold, dk = "#b9a670", "#4a4530"
    out = circle(0, 0, 97, WHITE, stroke=gold, sw=6)
    for a in range(0, 360, 90):
        out += g(path("M0 -92 L11 -72 L0 -66 L-11 -72 Z", gold, stroke=dk, sw=1.4) + path("M0 -92 L11 -72 L0 -66 Z", dk), rotate=a)
    d = "M-36 -28 L36 -28 L36 30 C36 42 14 46 0 58 C-14 46 -36 42 -36 30 Z"
    out += path(d, WHITE) + "".join(rect(x, -28, 8, h, "#c8262c") for x, h in ((-36, 66), (-20, 74), (12, 74), (28, 66))) + rect(-4, -28, 8, 84, "#c8262c")
    out += rect(-45, -42, 90, 16, "#5a6478", 2, stroke="#2f3648", sw=1.4) + path("M-41 -37 L41 -37 M-41 -31 L41 -31", "none", stroke="#a9b0bc", sw=1.4)
    a = "M0 -18 L0 40 M-13 -8 L13 -8 M-24 20 C-22 36 -10 43 0 43 C10 43 22 36 24 20"
    out += path(a, "none", stroke=dk, sw=8, cap="round") + path(a, "none", stroke=gold, sw=5, cap="round") + circle(0, -26, 9, gold, stroke=dk, sw=1.6) + circle(0, -26, 3.6, WHITE)
    return out + "".join(ins.arc_text(t, rr, a, 17, "#1c1f2c", span=sp, family=SANS, weight="800", inside=i) for t, rr, a, sp, i in (("UNITED", 74, -46, 48, False), ("STATES", 74, 46, 46, False), ("MERCHANT", 74, 226, 54, True), ("MARINE", 74, 134, 42, True)))


SEALS = {"air": dept_air, "marine": dept_marine, "navy": dept_navy}


def _seal(kind, access):
    def art(k):
        x, y, r = 52, 80 if access else 78, 38 if access else 40
        k.add(g(SEALS[kind](), x, y, r / 100) if kind in SEALS else ins.seal(kind, x, y, r))
        if access:
            k.over(ins.wheelchair(10, 9, .88, BLK))
    return art


for _name, _cd, _kind in BRANCHES:
    _kw = dict(tc="#c0302c", ts=15.4, tf=TIMES)
    ms(f"100% Disabled Veteran {_name}", cd=f"V|{_cd}", t="100% DISABLED", tw=116, **_kw)(_seal(_kind, True))
    ms(f"Disabled American Veteran {_name}", cd=f"D|{_cd}", t="DISABLED VETERAN", tw=150, **_kw)(_seal(_kind, True))
    if _cd != "NV":
        ms(f"Female Veteran {_name}", cd=f"F|{_cd}", t="FEMALE VETERAN", tw=142, **_kw)(_seal(_kind, False))
    ms(f"Combat Veteran {_name}", cd=f"{_cd}|C", t="COMBAT VETERAN", tw=146, **_kw)(_seal(_kind, False))
    ms(f"Veteran {_name}", cd=f"{_cd}|T", t="VETERAN", tw=82, tx=148, **_kw)(_seal(_kind, False))


def swept_flag(c="#1f3a80", red="#c0343e", w="#f3f5f8"):
    """The reserve, DAV and POW plates' flag: stars swept into streaming
    stripes, U.S. ARMED FORCES under its tail; 78 wide, 66 tall."""
    out = path("M0 6 L21 2 L42 42 C28 38 12 48 0 62 Z", c) + "".join(g(star(0, 0, r, w), x, y, rotate=a) for x, y, r, a in
                                                                    ((13, 13.6, 7.4, -12), (21.6, 27, 7.4, 8), (6, 34, 6, 14), (31, 36.6, 0.1, 0), (3.6, 20, 3.4, 0), (9, 50, 3.6, 10)))
    out += path("M24 1 C34 0 42 6 52 3 C62 0 70 2 78 1 L78 25 C72 21 64 25 58 27 C52 29 48 32 45 39 Z", red)
    out += path("M34.6 20 C44 12 48 18 56 17 C66 15 70 6 78.4 10 M25 7 C30 8 36 7 40 3", "none", stroke=w, sw=2)
    return out + "".join(lab(77, y, t, 10, c, tw, SANS, "700", anchor="end") for y, t, tw in ((43.6, "U.S.", 19), (53, "ARMED", 33), (62.4, "FORCES", 38)))


@ms("Active Reserve", "0000L", 24, 172, NAVY, t="ACTIVE RESERVE", ts=16, tw=128, tf=MYRIAD, tb="600", hc=NAVY, face=MIST, old=True, tab="#46507a")
def active_reserve(k):
    k.add(g(swept_flag(), 193, 44))


@ms("Disabled American Veteran Less than 100%", "A000", 92, 218, NAVY, cd="A", cx=266, hc=NAVY, blk=NAVY, t="AMERICAN VETERAN", ts=11.6, tw=150, tf=TAHOMA, ty=139, co=None)
def dav(k):
    k.add(g(swept_flag(), 10, 48))
    k.over(lab(150, 126.6, "DISABLED", 11.6, RED, 74, TAHOMA, "700"))


@ms("Killed in Action", "0000K", 112, 268, NAVY, t="KILLED IN ACTION", ts=16, tw=136, tf=MYRIAD, tb="600", hc=NAVY, face=MIST, old=True, tab="#46507a")
def kia(k):
    k.add(g(swept_flag(), 18, 46))


@ms("Ex-Prisoner of War", "0000W", 110, 270, NAVY, t="EX POW", ts=19, tw=84, tf=MYRIAD, tb="500", hc=NAVY, face=MIST, old=True, tab="#46507a")
def ex_pow(k):
    k.add(g(swept_flag(), 16, 46))


def gong(x, y, s, stripes, c="#c9a24a", dk="#7a5a1c", lt="#ecd48c"):
    """A round campaign medal on a ribbon of the given stripes."""
    return g(ins.ribbon(stripes, 26, 0, 17, 6, 28) + ins._m_campaign(c, dk, lt), x, y, s)


def _half(*half):
    """Stripes read from the edge to the middle one, then back."""
    return [*half, *half[-2::-1]]


GWOT = _half(("#8fb0dc", 5), ("#26356e", 1.6), ("#f4f4f2", 1.6), ("#26356e", 2), ("#d8c8a0", 2.4), ("#c4383c", 5))
GULF = _half(("#3a3420", 1.6), ("#d8b83c", 2.4), ("#2a3a5c", 1), ("#f2ead8", 1.6), ("#b8434a", 2), ("#e0b030", 2.6), ("#2f8a3c", 2.6), ("#1c241c", 4))
FREEDOM = _half(("#f4f2f0", .8), ("#c8505a", 2.6), ("#f4f2f0", 1.6), ("#c8505a", 2.6), ("#f4f2f0", 3), ("#35307e", 9))
VIET = _half(("#2f7a44", 2.6), ("#e6e08a", 5.6), ("#d8643a", 1.8), ("#e8d070", 1.6), ("#d8643a", 1.8), ("#e8d070", 1.6))


def medal(design, name, cd, words, tw, x=52, y=40, s=1.42, rib=None, **kw):
    kw = {"sc": NAVY, "hc": NAVY, "tf": MYRIAD, "tb": "600", "ts": 15, "x0": 112, "x1": 238} | kw

    @ms(design, cd=cd, t=words, tw=tw, **kw)
    def draw(k):
        k.add(gong(x, y, s, rib) if isinstance(rib, list) else ins.medal(name, x, y, s, rib))
    return draw


medal("Afghanistan Veteran", "campaign", "AV", "AFGHANISTAN VETERAN", 150, rib=GWOT, blk=NAVY, co=NAVY, tb="700", ts=13)
medal("Iraq Veteran", "campaign", "IV", "IRAQ VETERAN", 136, rib=GWOT, blk=NAVY, co=NAVY, tb="700", ts=16)
medal("Gulf War Veteran", "campaign", "GW", "GULF WAR VETERAN", 156, rib=GULF, blk=NAVY, co=NAVY, tb="500", ts=16)
medal("Air Medal", "air", "AM", "AIR MEDAL", 114, face=MIST, old=True, tab="#46507a", ts=19, tb="500", tc="#a8505c")
medal("Bronze Star", "bronze_star", "BS", "BRONZE STAR", 104, face=MIST, old=True, tab="#46507a", ts=14)
medal("Silver Star", "silver_star", "SL", "SILVER STAR", 94, face=MIST, old=True, tab="#46507a", ts=14)
medal("Navy and Marine Corps", "hex", "NM", "NAVY AND MARINE CORPS", 146, rib="navy_marine", hc=RED, old=True, tab="#46507a", tf=SERIF, ts=11.6)
medal("Vietnam Veteran", "campaign", "VV", "VIETNAM VETERAN", 142, rib=VIET, sc=BLK, hc="#3a3f55", cc="#4a5268", face="#dde0e4", old=True, tf=SERIF, ts=14.4, tc="#c0505c")


@ms("Distinguished Flying Cross", x0=112, x1=238, sc=NAVY, cd="DC", t="FLYING CROSS", ts=12, tw=92, tf=MYRIAD, tb="600", ty=139.6, tc="#b8485a", hc=NAVY, face=MIST, old=True, tab="#46507a")
def dfc(k):
    k.add(ins.medal("dfc", 52, 40, 1.42))
    k.over(lab(150, 128.4, "DISTINGUISHED", 12, "#b8485a", 98, MYRIAD, "600"))


@ms("Bronze Star Disabled", x0=106, x1=228, sc=NAVY, cd="BS", cx=262, t="BRONZE STAR", tw=100, ts=14, tf=MYRIAD, tb="700", hc=NAVY, blk=NAVY, co=None)
def bronze_disabled(k):
    k.add(ins.medal("bronze_star", 36, 38, 1.4), ins.wheelchair(66, 62, 1.18, NAVY))


@ms("Defense Freedom Medal", "00", 186, 238, "#5b3f8c", cd="DM", cc=BLK, hc="#2f2a5c", t="DEFENSE OF FREEDOM MEDAL", ts=10, tw=140, tf=TAHOMA, ty=139.4)
def defense_freedom(k):
    k.add(gong(48, 38, 1.5, FREEDOM, "#e0b040", "#9a6c1c", "#f6dc8a"))
    k.over(lab(150, 128.4, "SECRETARY OF DEFENSE", 10, RED, 112, TAHOMA, "700"), lab(78, 66, "CIVILIAN PURPLE HEART", 11, "#4a3480", 100, "'Arial Narrow',Arial,sans-serif", "700", anchor="start"),
           lab(78, 80, "IRAQ", 11, "#4a3480", 24, "'Arial Narrow',Arial,sans-serif", "700", anchor="start"))


@ms("Purple Heart Disabled", x0=122, x1=256, sc="#33246e", hc="#2f2a5c", face=PALE, t="PURPLE HEART", ts=18, tw=142, tc="#2f2a5c", tf=SLABF, blk="#33246e", co=NAVY)
def purple_disabled(k):
    k.add(ins.medal("purple_heart", 44, 42, 1.36), ins.wheelchair(76, 60, 1.2, "#2f2a5c"))


@ms("Purple Heart", "P0000", 108, 268, "#4a2a7a", hc="#2f2a5c", face=MIST, t="PURPLE HEART", ts=18, tw=148, tc="#33307a", tf=SLABF, old=True, tab="#4a5080")
def purple(k):
    k.add(ins.medal("purple_heart", 56, 42, 1.36))


def _moh(k, x):
    k.over(*(lab(62, y, t, 17, "#5a6488", w, MYRIAD, "500") for y, t, w in ((63, "MEDAL", 62), (83, "OF", 25), (103, "HONOR", 68))))
    k.add(ins.medal("moh_army", x, 42, 1.18))


@ms("Medal of Honor Army", "0A", 192, 246, NAVY, hc=NAVY, face=MIST, t="ARMY", ts=17, tw=62, tf=MYRIAD, tb="500", tc="#a8505c", old=True, tab="#46507a")
def moh_army(k):
    _moh(k, 138)


@ms("Medal of Honor Marine", "0M", 192, 246, NAVY, hc=NAVY, face=PALE, t="MARINE", ts=17, tw=80, tf=MYRIAD, tb="500", tc="#b8485a", blk=NAVY, co=NAVY)
def moh_marine(k):
    k.over(*(lab(62, y, t, 17, "#5a6488", w, MYRIAD, "500") for y, t, w in ((63, "MEDAL", 62), (83, "OF", 25), (103, "HONOR", 68))))
    k.add(ins.medal("moh_navy", 138, 42, 1.18))


def gold_star(design, words, w):
    b, r = "#6a78b8", "#d8464e"

    @ms(design, x0=96, x1=246, sc=NAVY, hc=b, face=PALE, t=words, ts=15, tw=w, tc=b, ty=139.6, blk="#4a62b4", co=BLK, sh=60)
    def draw(k):
        k.add(rect(32, 46, 33, 58, WHITE, stroke=r, sw=9), g(star(0, 0, 6.6, "#c8a24a", stroke="#8a6a1c", sw=.6), 48.5, 75))
        k.over(ins.arc_text("Fallen Hero", 62, -4, 14, b, span=62, family=CURSIVE, weight="700", cx=50, cy=100), lab(150, 126, "Gold Star Family", 13.4, b, 94, CURSIVE, "700"))
    return draw


for _n, _w, _tw in (("Air Force", "AIR FORCE", 96), ("Army", "ARMY", 54), ("Coast Guard", "COAST GUARD", 124), ("Marine", "MARINE", 72), ("Navy", "NAVY", 50)):
    gold_star(f"Gold Star {_n}", _w, _tw)


@ms("Marine Corps", "00000", 104, 246, "#24522e", hc="#24522e", t="MARINE CORPS", ts=20, tw=136, tf="Impact,'Arial Narrow',sans-serif", tb="500", tc="#d0282e", ty=137, fat=False)
def marine_corps(k):
    k.add(ins.egA(59, 79, .66))


@ms("Merchant Marine", cd="US", t="Merchant Marine", ts=16, tw=122, tc="#d0282e")
def merchant(k):
    k.add(g(merchant_seal(), 52, 78, .39))


def fighter(c="#1f3a80"):
    """A fighter jet climbing to the right, in silhouette; 48 wide, 56 tall."""
    return path("M43 0 C46 3 45 9 40 16 L36 23 L48 27 L46 31 L33 31 L27 40 L30 44 L28 47 L22 45 L17 56 L13 54 L14 46 L4 46 L0 41 L6 38 L13 38 L20 28 L12 16 L16 13 L28 19 L34 9 C37 4 40 0 43 0 Z", c)


def magnolia(c="#ffffff", line="#6f7088", core="#e6b45a"):
    """A magnolia bloom, open, seen from the side; 68 wide, 48 tall, round the origin."""
    petals = ("M-30 -8 C-18 -14 -8 -8 -4 4 C-14 8 -26 4 -30 -8 Z", "M30 -6 C18 -13 9 -8 4 4 C14 8 26 4 30 -6 Z", "M-34 9 C-22 0 -10 4 -2 14 C-12 22 -28 21 -34 9 Z", "M34 10 C22 1 11 4 2 14 C12 22 28 21 34 10 Z",
              "M0 -25 C13 -16 14 -4 8 6 L-8 6 C-14 -4 -13 -16 0 -25 Z", "M-17 21 C-9 12 9 12 17 21 C9 28 -9 28 -17 21 Z")
    out = "".join(path(p, c, stroke=line, sw=1.4, join="round") for p in petals[:5])
    out += path("M-6 6 C-7 -1 -3 -6 0 -6 C3 -6 7 -1 6 6 Z", core, stroke=line, sw=.9) + path("M-24 6 C-12 2 -7 8 0 9 C7 8 12 2 24 5 C16 16 8 18 0 18 C-8 18 -16 16 -24 6 Z", c, stroke=line, sw=1.4) + path(petals[5], c, stroke=line, sw=1.4)
    return out + path("M-26 -4 C-20 -4 -14 -2 -10 2 M26 -3 C20 -4 14 -2 10 2 M-2 -18 C-4 -12 -4 -8 -3 -5 M-26 12 C-20 10 -14 11 -10 14 M26 13 C20 11 14 11 10 14", "none", stroke=line, sw=.8)


@ms("National Guard", "00000", 68, 214, "#1f3a80", hc="#1f3a80", t="NATIONAL GUARD", ts=17, tw=136, tf=MYRIAD, tc="#1f3a80", blk="#1f3a80", co=None)
def guard(k):
    k.add(circle(141, 78, 32, "#6f7088"), g(magnolia(), 141, 80, .86), g(m.soldier("#1f3a80"), 16, 44, .78), g(fighter("#1f3a80"), 232, 50, 1.02))


@ms("Pearl Harbor Survivor", "PH00", 124, 250, NAVY, hc=NAVY, face=MIST, t="DECEMBER 7, 1941", ts=15, tw=144, tc="#a8505c", tb="500", tf=TIMES, old=True, tab="#46507a", ty=134)
def pearl(k):
    from la_special import ins_flag
    k.add(ins_flag(14, 11, 36, 20))
    k.over(*(lab(14, y, t, 15.6, "#c0404c", w, SERIF, "700", anchor="start") for y, t, w in ((64, "PEARL", 56), (82, "HARBOR", 74), (100, "SURVIVOR", 92))))


@ms("Honoring Veterans", "000", 134, 218, "#2f3f94", cd="HV", hc="#2f3f94", face=MIST, t="HONORING VETERANS", ts=14, tw=148, tc="#b8505c", tb="600", old=True, tab="#4a5490")
def honoring(k):
    from la_special import ins_flag
    k.add(ins_flag(17, 52, 98, 55))


@ms("American Legion", "AA00", 154, 290, "#1f3a80", hc="#1f3a80", blk="#1f3a80", co="#1f3a80", sy=43)
def legion(k):
    from la_special import ins_flag
    k.add(ins_flag(9, 9, 39, 23), circle(149, 76, 33, "#6f7088"), g(magnolia(), 149, 80, .9))
    k.over(lab(61, 72, "AMERICAN", 22, "#1f3a80", 105, "'Arial Narrow','Helvetica Neue Condensed',Arial,sans-serif", "700"), lab(61, 93, "LEGION", 22, "#1f3a80", 73, "'Arial Narrow','Helvetica Neue Condensed',Arial,sans-serif", "700"))


@ms("Veterans of Foreign Wars", t="STATE COMMANDER", ts=15, tw=112, tc=BLK, tf="'Arial Narrow',Arial,sans-serif", x0=106, x1=234)
def vfw(k):
    gold = ("#a8935a", "#8a7640", "#b9a66e", "#9a854c", "#c9b987", "#9a854c", "#b9a66e")
    rays = "".join(path(f"M{4 + i * 9.6:.1f} {y} L{11.4 + i * 9.6:.1f} {y} L{25 + i * 9.6:.1f} {y + 34} L{17.6 + i * 9.6:.1f} {y + 34} Z", c) for y in (6, 110) for i, c in enumerate(gold[:6]))
    rays += path("M3 6 L11 40 L3 40 Z M3 110 L11 144 L3 144 Z", "#a8935a")
    panel(k, rays)
    k.over(lab(44, 82, "VFW", 27, "#b8242c", 66, "'Arial Black',Arial,sans-serif", "900"), lab(47, 90, "VETERANS OF FOREIGN WARS", 5, "#b8242c", 66, SANS, "700"), lab(56, 100, "Mississippi", 7, "#8a8d94", 32, SANS, "500", style="italic"))
    k.add(path("M8 62 L20 62 M8 66 L22 66 M8 70 L24 70", "none", stroke="#b8242c", sw=1.6))

