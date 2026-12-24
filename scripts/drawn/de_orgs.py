"""Delaware's organization plates: navy with a gold rim (see org() in de.py). Each
emblem is drawn in the plate's one gold ink from a plain symbol or lettering."""

import badges
import clubs
import dies
import medals
import motifs
import shapes
from clubs import mono
from de import ROUND, WHITE, WIDE, arms, de, delaware, holes, number, org, state, sticker
from kit import OLDSERIF, SANS, SLAB, circle, g, path, rect, star
from lettering import lab
from newengland import hockey, moose, put, ribbon
import insignia as ins

X, Y = 45, 70


def ink(body, box, cx=X, cy=Y, w=None, h=None, cut=.5, line_cut=.8, swap=False):
    """An existing drawing in the plate's gold: dark parts gold on navy (or the reverse with swap)."""
    def paint(a, b):
        return put(mono(body, b if swap else a, a if swap else b, cut, line_cut), box, cx, cy, w=w, h=h)
    return paint


def disc(top, bottom="", body=None, r=30, solid=True, size=7, spans=(None, None), cx=X, cy=Y, inner=20.5):
    """A gold seal with a lettered rim; body(ink, paper) sits inside."""
    def paint(a, b):
        f, i = (a, b) if solid else (b, a)
        return g(clubs.ring(top, bottom, r, inner, f, f, i, rim=a if not solid else b, size=size, spans=spans, body=body(i, f) if body else ""), cx, cy)
    return paint


def words(*rows, cx=X, family=SANS, weight="700"):
    """Lines of lettering in gold: (text, baseline, size, width)."""
    return lambda a, b: "".join(lab(cx, y, t, s, a, w, family, weight) for t, y, s, w in rows)


def both(*parts):
    return lambda a, b: "".join(p(a, b) for p in parts)


@de("atTAcK Addiction")
def attack(k):
    navy, gold = "#1b2440", "#b38a50"
    k.face = gold
    k.add(rect(7, 6, 286, 138, navy, rx=8), rect(19, 44, 52, 52, gold, rx=6), lab(45, 70, "atTAcK", 11, navy, 38, ROUND, "700"), lab(45, 82, "addiction", 10, navy, 42, ROUND, "700"))
    for i, c in enumerate("WE"):
        k.over(dies.run(c, 90, 35 + i * 39, 27, 34, 7, 27, gold))
    number(k, "", 2, 154, 220, gold, 36, 70, 8.6)
    k.over(lab(152, 24, "DELAWARE", 14, gold, 136, ROUND, "700"), lab(150, 127, "Together WE", 13, gold, 92, ROUND, "700"), lab(150, 140, "atTAcK addiction", 13, gold, 120, ROUND, "700"))
    holes(k)
    sticker(k, gold, navy)


org("Breast Cancer Awareness", "BC", 4, 123, 270, lambda a, b: put(ribbon(a, a), (-19, -38, 38, 76), 48, 70, h=76) + lab(44, 78, "Pink", 27, a, 58, "'Snell Roundhand','Apple Chancery',cursive", "700", style="italic", stroke=b, sw=2.4), "Breast Cancer Awareness", 154, stacked=True, family="'Snell Roundhand','Apple Chancery',cursive", sub_kw={"style": "italic"})


def trooper(a, b):
    return path("M-12 -4C-12 -10 12 -10 12 -4L18 -1C10 3 -10 3 -18 -1Z", a) + path("M-7 1H8C9 8 5 13 1 14C-4 13 -7 8 -7 1Z", a) + path("M-12 19C-8 13 9 13 13 19Z", a) + path("M-4 5H-1M3 5H6M-1 10H4", "none", stroke=b, sw=1.2)


org("Buffalo Soldiers", "BUF ", 3, 90, 289, disc("BUFFALO", "SOLDIERS", trooper, 34, True, 9, (150, 150), 46, 70, 22), "Buffalo Soldiers", 104)
org("Amateur Radio (Call Tags)", "", 7, 18, 283, None)
org("Cancer Support Community", "CSC ", 3, 90, 274, both(lambda a, b: "".join(g(path("M-1.6 -6L0 -15L1.6 -6Z", a), 46, 50, 1, rotate=r) for r in range(-80, 81, 20)) + path("M34 52A12 12 0 0 1 58 52Z", "none", stroke=a, sw=1.4), words(("CANCER SUPPORT", 62, 8.4, 68), ("COMMUNITY", 71, 8.4, 50), ("WWW.CSCDE.ORG", 86, 6.8, 64), cx=46)), "NEVER FACE CANCER ALONE", 158, old=False)
org("Choose Life", "PL", 4, 112, 278, lambda a, b: circle(52, 72, 38, a) + path("M52 66C36 54 40 42 52 50C64 42 68 54 52 66Z", b) + lab(52, 84, "Choose", 16, b, 56, "'Bradley Hand','Marker Felt',cursive", "700") + lab(52, 99, "life", 16, b, 26, "'Bradley Hand','Marker Felt',cursive", "700"), "CHOOSE LIFE", 92, stacked=True)
org("Conquer Childhood Cancer", "CCC ", 3, 92, 278, lambda a, b: put(ribbon(a, a), (-19, -38, 38, 76), 48, 68, h=78), "CONQUER CHILDHOOD CANCER", 172)
org("Credit Union", "CU", 4, 97, 275, both(lambda a, b: "".join(g(path("M0 -4L5 -8L4 -17L0 -21L-5 -14Z", a), 38, 56, 1, rotate=i * 72) for i in range(5)), words(("AMERICA'S", 88, 6, 48), ("CREDIT", 98, 10, 42), ("UNIONS", 108, 10, 44), cx=38, family=OLDSERIF)), old=True)
org("Delaware Association of Realtors", "DAR", 3, 97, 278, lambda a, b: rect(14, 40, 54, 54, a) + lab(41, 86, "R", 52, b, 40, SLAB, "800") + lab(43, 105, "REALTOR", 11, a, 58), old=True)
org("Civil Air Patrol Delaware Wing", "CAP ", 3, 80, 278, ink(medals.cap_wing("#26305f"), (-33, -25, 66, 50), 44, 72, w=62), "CIVIL AIR PATROL", 98)
org("Correctional Officers Association of Delaware", "LE ", 4, 84, 282, disc("CORRECTIONAL OFFICERS ASSOCIATION", "OF DELAWARE", lambda a, b: lab(0, 5, "COAD", 14, a, 32, OLDSERIF, "700"), 32, False, 5, (220, 90), 46, 72, 23))
org("Delaware Mobile Surf Fisherman", "DMS", 4, 42, 257, None, "DELAWARE MOBILE SURF FISHERMAN", 196, old=True)
org("Donate Life", "DN ", 4, 79, 270, lambda a, b: rect(19, 38, 54, 58, "none", stroke=a, sw=2.4) + lab(46, 58, "DONATE", 13, a, 46) + path("M20 66C34 58 56 74 72 64", "none", stroke=a, sw=2.4) + lab(46, 91, "LIFE", 23, a, 44, WIDE, "900"), "ORGAN DONORS SAVE LIVES", 154)
org("Delaware Senior Olympics", "DS", 4, 94, 275, lambda a, b: g(clubs.ins.arc_text("DELAWARE", 26, 0, 7.4, a, span=96, family=OLDSERIF, weight="700") + clubs.ins.arc_text("SENIOR OLYMPICS", 26, 180, 7.4, a, span=170, family=OLDSERIF, weight="700", inside=True) + "".join(circle(x, y, 8.6, "none", stroke=a, sw=3) for x, y in ((0, -7), (-7, 5), (7, 5))), 42, 72), old=True)
org("Delta Waterfowl", "DW ", 4, 85, 280, both(ink(motifs.duck_flight("#3d4242"), (0, 0, 66, 48), 45, 56, w=58), words(("DELTA", 96, 14, 48), ("WATERFOWL", 105, 7.6, 50), cx=45, family=OLDSERIF)), "THE DUCK HUNTERS ORGANIZATION", 200)


def chevrons(a, b):
    o = path("M46 27L71 44V84L46 104L21 84V44Z", a) + path("M46 30.4L68 45.6V82.6L46 100.4L24 82.6V45.6Z", b)
    return o + "".join(path(f"M26 {48 + i * 6}L46 {33 + i * 6}L66 {48 + i * 6}V{51.6 + i * 6}L46 {36.6 + i * 6}L26 {51.6 + i * 6}Z", a) for i in range(3)) + "".join(path(f"M26 {71 + i * 5.6}L46 {85 + i * 5.6}L66 {71 + i * 5.6}V{74 + i * 5.6}L46 {88.4 + i * 5.6}L26 {74 + i * 5.6}Z", a) for i in range(2)) + star(46, 74, 9, a)


org("Dover Chiefs Group", "DCG", 3, 97, 278, chevrons, "DOVER CHIEFS GROUP", 131)
org("Ducks Unlimited", "DU", 4, 90, 271, ink(motifs.duck_line("#3c4f1c"), (0, 0, 76, 54), 47, 72, w=58), old=True, stacked=True)
org("Order of the Eastern Star", "OES", 3, 88, 271, ink(badges.oes_star(30, "#17161a", True, ("#050505",) * 5), (-30, -30, 60, 60), 40, 70, h=62, swap=False), "ORDER OF THE EASTERN STAR", 180, family=OLDSERIF)
org("Order of the Eastern Star (Delaware Chapter)", "ES", 4, 97, 270, both(lambda a, b: state(27, 28, 84, "none", stroke=a, sw=1.2), ink(badges.oes_star(26, "#17161a", True, ("#050505",) * 5), (-26, -26, 52, 52), 43, 68, h=46), lambda a, b: path("M12 68A31 40 0 1 1 74 68A31 40 0 1 1 12 68Z", "none", stroke=a, sw=1.6)), "ORDER OF THE EASTERN STAR", 180, old=True, family=OLDSERIF)
org("Paramedic", "NR", 4, 102, 289, both(ink(motifs.star_of_life("#232b52", "#f0f0f0"), (0, 0, 72, 72), 54, 66, w=68), words(("Paramedic", 113, 11, 56), cx=54)))


@de("Retired State Legislator")
def legislator(k):
    b = "#0b1240"
    k.face = "#b3963a"
    k.add(rect(5, 5, 290, 140, "none", rx=8, stroke="#7a6420", sw=.8), arms(66, 74, 98))
    number(k, "RSL", 3, 134, 277, b, 37, 55, 7)
    k.over(lab(148, 24, "RETIRED", 15, b, 76), lab(204, 109, "STATE LEGISLATOR", 14, b, 160))
    delaware(k, b)
    holes(k)


org("Elks Lodge", "ELK", 3, 97, 268, both(disc("B.P.O.", "ELKS", lambda a, b: path("M-4 4C-5 -1 -4 -4 0 -4C4 -4 5 -1 4 4L2 12H-2Z", a) + path("M-3 -3C-8 -4 -12 -8 -11 -15M-7 -5L-14 -7M-10 -9L-6 -14M3 -3C8 -4 12 -8 11 -15M7 -5L14 -7M10 -9L6 -14", "none", stroke=a, sw=1.6), 30, False, 8, (90, 60))), old=True)
org("Farm Bureau", "FB", 4, 98, 270, disc("DELAWARE", "FARM BUREAU", lambda a, b: state(-8, -17, 34, a), 32, True, 7, (110, 130)), old=True)
org("Flyers Charities", "FL ", 4, 99, 282, both(lambda a, b: g(hockey(a, a, a), 50, 68, 1.0), words(("FLYERS CHARITIES", 104, 7.6, 70), cx=50)))
org("Fraternal Order of Police", "FOP", 3, 94, 268, ink(badges.fop_star(), (-38, -36, 76, 72), 43, 70, h=62), old=True)
org("Kings Point - Merchant Marine", "KP", 4, 93, 275, disc("MERCHANT MARINE ACADEMY", "KINGS POINT", lambda a, b: path("M0 -13V13M-6 -8H6M-11 5C-9 11 -4 13 0 13C4 13 9 11 11 5", "none", stroke=a, sw=2.4) + circle(0, -15, 2.6, "none", stroke=a, sw=1.6), 30, False, 5.4, (210, 100), 40, 72), "U.S. MERCHANT MARINE ACADEMY", 194, old=True)
org("Knights of Columbus", "KC", 4, 93, 269, ink(clubs.knights_of_columbus(), (-33, -33, 66, 66), 42, 70, h=66), "KNIGHTS OF COLUMBUS", 150, old=True)


def cross(top, bottom, mid=None):
    def paint(a, b):
        arm = path("M-13 -20C-14 -30 -18 -34 -24 -37C-14 -44 14 -44 24 -37C18 -34 14 -30 13 -20Z", b, stroke=a, sw=2)
        o = "".join(g(arm, 0, 0, 1, rotate=r) for r in (0, 90, 180, 270)) + circle(0, 0, 22, b, stroke=a, sw=2)
        o += lab(0, -30, top, 6, a, 32) + lab(0, 35.4, bottom, 6, a, 34) + path("M27 -11V11M35 -11V11M27 -7H35M27 -1H35M27 5H35", "none", stroke=a, sw=1.4) + path("M-35 11V-6A4 4 0 0 1 -27 -6V11ZM-37 -1H-25", "none", stroke=a, sw=1.4)
        return g(o + (mid(a, b) if mid else ""), 57, 73, .94)
    return paint


org("Delaware Firefighter's Ladies Auxiliary", "LA", 4, 106, 283, cross("LADIES", "AUXILIARY"), old=True, stacked=True)


@de("Law Enforcement Memorial")
def memorial(k):
    n, y = "#070d38", "#b3963a"
    k.face = y
    k.add(rect(6, 6, 288, 24, n), rect(6, 117, 288, 26, n), rect(4, 4, 292, 142, "none", rx=8, stroke="#7a6420", sw=.7))
    k.add(path("M10 44C18 46 26 42 37 36C48 42 56 46 64 44C68 70 62 90 37 104C12 90 6 70 10 44Z", "#2f6ab8", stroke=WHITE, sw=2), circle(37, 68, 17, "#6fa8dc", stroke=WHITE, sw=1.4), ins.arc_text("FIDELIS AD MORTEM", 18.6, 0, 5, WHITE, cx=37, cy=70, family=SANS, weight="700", span=170), star(37, 68, 12, "#e8c84c"))
    k.add(path("M44 96C54 80 58 62 62 46M54 72C60 70 62 66 60 62", "none", stroke="#2f7a34", sw=2), path("M54 46C52 36 60 32 66 36C72 40 68 50 60 50C57 50 55 48 54 46Z", "#a81c2c"), path("M58 44C58 38 66 38 64 44", "none", stroke="#5a0c18", sw=1.2))
    number(k, "LEM", 4, 84, 282, n, 43, 60, 7.4)
    k.over(lab(148, 26, "DELAWARE", 18, y, 130, WIDE, "900"), lab(150, 135, "LAW ENFORCEMENT MEMORIAL", 12, y, 162, "'Arial Narrow',Arial,sans-serif", "700"))
    holes(k)


org("Lions Club International", "LC ", 4, 90, 279, disc("LIONS", "INTERNATIONAL", lambda a, b: circle(0, 0, 14, "none", stroke=a, sw=2) + lab(0, 8, "L", 22, a, 13, SLAB, "800"), 29, False, 7, (80, 130), 43, 72), old=True)
org("Loyal Order of Moose", "LM", 4, 96, 278, both(ink(moose(), (3, 6, 82, 80), 42, 62, h=58, cut=.6), lambda a, b: rect(13, 94, 58, 12, a) + lab(42, 103.6, "MOOSE", 10, b, 40)), old=True)
org("Masonic (Freemasons)", "MM", 4, 91, 268, lambda a, b: path("M10 71A31 39 0 1 1 72 71A31 39 0 1 1 10 71Z", a) + g(clubs.freemason(b, "G", a), 41, 74, .82) + lab(41, 48, "AF & AM", 6.4, b, 26), old=True)


def feather(a, b):
    return path("M-12 14C-10 0 0 -12 13 -15C12 -2 4 10 -8 12Z", a) + path("M-13 16L10 -12M-4 4L2 6M0 -2L6 0M4 -6L9 -5", "none", stroke=b, sw=1.4)


org("Nanticoke Indian Association", "NIA", 3, 102, 262, disc("NANTICOKE INDIAN", "TRIBE", feather, 31, True, 7.4, (200, 60), 42, 72), old=True)
org("National Rifle Association", "NRA", 3, 97, 269, disc("NATIONAL RIFLE ASSOCIATION", "1871", lambda a, b: medals.spread_eagle(1.5, a, b), 29, False, 5, (270, 40), 40, 71), "NATIONAL RIFLE ASSOCIATION", 180, old=True)
org("National Wild Turkey Federation", "WT ", 4, 89, 284, both(ink(motifs.strutter(*("#2b2b2b",) * 6), (0, 0, 78, 78), 47, 60, h=52), words(("WILD TURKEY", 96, 8.4, 60), ("FEDERATION", 105, 7.4, 50), cx=47)))
org("Nur Shrine", "NUR", 3, 96, 268, both(ink(badges.scimitar(), (-30, -29, 60, 58), 40, 62, h=52), words(("NUR", 101, 9, 22), ("SHRINE", 111, 9, 40), cx=40)), old=True)
org("Prince Hall Affiliated", "PHA", 3, 95, 271, both(lambda a, b: state(16, 28, 78, "none", stroke=a, sw=1.6), lambda a, b: g(clubs.freemason(a, "G", b), 40, 76, .66), words(("F & A M", 112, 9, 44), cx=36, family=OLDSERIF)), old=True)
org("Professional Firefighters", "PF ", 4, 94, 290, lambda a, b: g(clubs.fire_union(b, a, b, ("A", "F", "", "I"), ink=a, mid="F", mid_ink=a, rim=a), 45, 72, .9), "INTERNATIONAL ASSOCIATION OF FIRE FIGHTERS", 212)


def county_police(a, b):
    o = lab(42, 33, "RETIRED", 9, a, 56, OLDSERIF, "700") + lab(42, 45, "N C C P D", 9, a, 42, OLDSERIF, "700")
    o += path("M16 56C24 58 34 55 42 51C50 55 60 58 68 56C64 66 70 74 68 86C64 98 52 102 42 108C32 102 20 98 16 86C14 74 20 66 16 56Z", a, stroke=WHITE, sw=1.4) + lab(42, 64, "POLICE", 8, b, 32) + circle(42, 82, 14, WHITE, stroke=b, sw=1.2) + state(38, 72, 20, "#3f7ab8")
    return o + lab(42, 121, "Still Serving", 11, WHITE, 48, "'Bradley Hand','Snell Roundhand',cursive", "700", style="italic")


org("New Castle Police Department (Retired)", "CP", 4, 97, 275, county_police, old=True, top_w=150)


def hat_head(a, b):
    return path("M-20 -6C-10 -10 -8 -18 0 -18C8 -18 10 -10 20 -6C10 0 -10 0 -20 -6Z", a) + path("M-8 -2H9C10 8 6 14 0 16C-5 14 -9 8 -8 -2Z", a) + path("M-16 24C-10 16 10 16 16 24Z", a) + path("M-5 4H-1M3 4H7M-2 10H4", "none", stroke=b, sw=1.4) + star(0, -11, 3, b)


org("Delaware State Police (Retired)", "SP ", 4, 88, 279, disc("STATE POLICE", "RETIRED", lambda a, b: g(hat_head(a, b), 0, 0, .8), 34, True, 8, (150, 90), 42, 73, 23), old=True)


def rods(a, b):
    car = path("M-11 6V0L-7 -7H7L11 0V6Z", b, stroke=a, sw=1.4) + rect(-4, -2, 8, 7, "none", stroke=a, sw=1) + circle(-7.6, 1, 1.8, a) + circle(7.6, 1, 1.8, a) + rect(-12, 5, 4, 5, a) + rect(8, 5, 4, 5, a)
    return "".join(g(car, x, 70, .84) for x in (22, 40, 58)) + lab(40, 55, "CUSTOM", 7, a, 30) + lab(40, 91, "CLASSIC", 7, a, 30)


org("Southern Delaware Street Rod Association", "CC", 4, 96, 279, rods, old=True)


def sulky(a, b):
    """A pacer in harness drawing a two-wheeled cart and its driver."""
    return put(g(mono(shapes.horse_walking("#222222"), a, b), 80, 0, -1, 1), (0, 0, 80, 80), 9, -1, w=32) + circle(-17, 8, 7, "none", stroke=a, sw=1.4) + path("M-17 8L4 -1M-17 1C-19 -7 -14 -9 -11 -8L-4 -3", "none", stroke=a, sw=2) + circle(-13, -11, 2.6, a)


org("Standardbred Owners Association", "SOA", 3, 91, 268, lambda a, b: circle(42, 68, 31, a) + g(sulky(b, a), 43, 68, 1.08), "DELAWARE STANDARDBRED OWNERS ASSOCIATION INC.", 206, old=True)
org("Telephone Pioneers of America", "TP ", 4, 94, 278, ink(clubs.telephone_pioneers(), (-32, -30, 64, 56), 46, 76, w=60), old=True)
org("United Auto Workers", "UAW", 3, 95, 277, lambda a, b: g(circle(0, 0, 27, "none", stroke=a, sw=5).replace("/>", ' stroke-dasharray="3 2.6"/>') + circle(0, 0, 21, "none", stroke=a, sw=1.2) + lab(0, 6, "UAW", 17, a, 33, WIDE, "900"), 45, 70), old=True)
org("Delaware Volunteer Firefighter's Association", "VF", 4, 104, 278, cross("VOLUNTEER", "FIREFIGHTER"), stacked=True)
org("Wilmington Police Department", "WPD ", 3, 87, 276, lambda a, b: path("M14 46C22 48 32 44 42 38C52 44 62 48 70 46C66 58 72 72 68 84C62 96 52 100 42 108C32 100 22 96 16 84C12 72 18 58 14 46Z", b, stroke=a, sw=2) + lab(42, 57, "WILMINGTON", 6.6, a, 44) + star(42, 72, 11, a) + lab(42, 92, "POLICE", 8, a, 36) + lab(42, 100, "DEL.", 5.4, a, 14))
org("Wilmington Fire Department", "WFD", 3, 100, 270, lambda a, b: g(badges.fire_cross(b, a, b, "WFD", centre_edge=a, lc=a, pointed=False).replace('font-size="17"', 'font-size="9"'), 38, 72, .74) + g(ins.arc_text("WILMINGTON", 27, 0, 6, a, span=110, family=OLDSERIF, weight="700") + ins.arc_text("FIREFIGHTERS", 27, 180, 6, a, span=120, family=OLDSERIF, weight="700", inside=True), 38, 72), old=True)
org("Whitetail Unlimited", "WTU ", 3, 81, 286, disc("WHITETAILS", "UNLIMITED", lambda a, b: put(mono(motifs.whitetail(), a, b, .62), (0, 0, 66, 88), 0, 0, h=38), 33, False, 8.4, (140, 120), 44, 72, 21.5), top="WHITETAILS UNLIMITED", top_w=164)
