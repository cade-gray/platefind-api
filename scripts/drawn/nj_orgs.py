"""New Jersey service, community, alumni, military, volunteer and professional
plates. The emblem sits at the left in front of the two-letter series prefix,
mostly as black line art; clubs.mono() turns the shared colour emblems into it."""

import math

import clubs
import dies
import greek
import honors as hon
import insignia as ins
import medals
import ok_art
import varsity
from clubs import both, circle, g, lab, mono, path, pen, pol, rect, ring, spin, star
from kit import OLDSERIF, SANS, drawn, line, poly
from nj import BUFF, GOTHIC, INK, NJ, big, digits, name, outline, plate, sheet, small, tag

AT = (54.6, 77.6, 1.15)
WHITE = "#ffffff"
SLAB = "Rockwell,'Roboto Slab',Georgia,serif"


def org(design, two, body, w, art, at=AT, side="L", **kw):
    plate(design, two, body, w, side, (lambda k: art(k)) if art.__code__.co_argcount else (lambda k: art()), at, size=kw.pop("size", 17.4), **kw)


# ------------------------------------------------------------------ service organizations

org("Airborne", "AB", "AIRBORNE", 96, lambda: mono(medals.jump_wings(), cut=.6), (56, 78, .78))
org("American Legion", "AL", "AMERICAN LEGION", 165, lambda: clubs.american_legion())
org("AMVETS", "AV", "AMVETS", 75, lambda: clubs.amvets(INK, BUFF), (53, 72, .93))


def cap_seal(ink=INK, paper=BUFF):
    """The Civil Air Patrol seal: an eagle over a shield with a three-blade propeller."""
    out = ring("UNITED STATES AIR FORCE AUXILIARY", "CIVIL AIR PATROL", 30, 22, paper, paper, ink, sw=1.8, inner_sw=1, size=5, spans=(226, 104), weight="700")
    out += "".join(star(*pol(18.6, a), 1.7, ink) for a in (-150, -125, -100, -75, -50, 0, 50, 75, 100, 125, 150)) + star(-11, -14, 1.6, ink) + star(11, -14, 1.6, ink)
    out += path("M-9.6 -1.6L0 -4L9.6 -1.6C8.4 2 11.6 6 10.4 10C8.6 14.6 4 15.6 0 18.4C-4 15.6 -8.6 14.6 -10.4 10C-11.6 6 -8.4 2 -9.6 -1.6Z", ink) + poly([(0, -.6), (8, 12), (-8, 12)], paper)
    return out + g(spin(path("M-.9 0L-1.4 -4.4L0 -6.4L1.4 -4.4L.9 0Z", ink), 3), 0, 7.8) + g(ins.eagle_up(ink, ink, paper, paper, shield=False), 0, -10.4, .24)


org("Civil Air Patrol", "CP", "CIVIL AIR PATROL", 159, lambda: cap_seal(), (54.6, 77, 1.08))
org("U.S. Coast Guard Auxiliary", "CA", "USCG AUXILIARY", 153, lambda: mono(medals.cg_auxiliary()), (55, 77, 1.0))


def _leatherneck():
    return clubs.rope_ring(28.4, "#e2b42c", "#4a3a10", 3.2, 44) + circle(0, 0, 26.6, "#1c3f7a", stroke=WHITE, sw=1.4) + circle(0, 0, 22.6, "#d8283a", stroke=WHITE, sw=1.2) + ins.egA(0, .6, .37)


org("Marine Corps League", "ML", "LEATHERNECK", 135, lambda: _leatherneck())


def _merchant_vets():
    top = path("M-32 1.4L-28.4 -3.6L-31 -9.6C-12 -15.6 12 -15.6 31 -9.6L28.4 -3.6L32 1.4C12 -6 -12 -6 -32 1.4Z", INK)
    out = top + "".join(star(x, y, 2.1, BUFF) for x, y in ((-25, -5.8), (-17, -8.2), (-8.6, -9.6), (0, -10), (8.6, -9.6), (17, -8.2), (25, -5.8)))
    out += g(ins.arc_text("AMERICAN", 100, 0, 5.6, INK, span=17.6, family=SLAB, weight="800"), 0, 84) + g(ins.arc_text("MERCHANT MARINE", 80, 0, 5.8, INK, span=36, family=SLAB, weight="800"), 0, 83)
    out += path("M0 5V17M-3 8H3M-6 13C-5.4 17 -2.6 18.4 0 18.6C2.6 18.4 5.4 17 6 13", "none", stroke=INK, sw=1.7) + circle(0, 3.8, 1.5, "none", stroke=INK, sw=1) + path("M-7.8 15L-6.8 10.6L-3.6 13.8ZM7.8 15L6.8 10.6L3.6 13.8Z", INK)
    out += path("M-17 17.6C-8 22.6 8 22.6 17 17.6L15.6 22L18 26C8 31 -8 31 -18 26L-15.6 22Z", INK)
    return out + g(ins.arc_text("VETERANS", 60, 180, 5.2, BUFF, span=26, family=SLAB, weight="700", inside=True), 0, -36)


org("Merchant Marine", "MM", "Merchant Marine", 144, lambda: _merchant_vets(), (56, 74, 1.06))


def _kings_point():
    out = both("".join(clubs.leaf(x, y, 7, 17, r, "#e9e2b8", INK, .7) for x, y, r in ((24, 2, 18), (28, 10, 34), (20, 8, 4), (24, 18, 30), (17, 20, 10))))
    out += path("M-14 -8H14V6C14 15 6 20 0 23C-6 20 -14 15 -14 6Z", BUFF, stroke=INK, sw=1.2) + path("M-14 -8H14V-1H-14Z", INK) + "".join(rect(x, -1, 2.6, h, INK) for x, h in ((-11.6, 16), (-6.6, 20.4), (4, 20.4), (9, 16)))
    out += path("M0 -5V17M-3.6 -1H3.6M-8 9C-6 15 -3 17 0 18C3 17 6 15 8 9", "none", stroke=BUFF, sw=3.6) + path("M0 -5V17M-3.6 -1H3.6M-8 9C-6 15 -3 17 0 18C3 17 6 15 8 9", "none", stroke=INK, sw=1.3)
    out += g(ins.eagle_up("#8f8a78", INK, "#d8d2b4", "#d8d2b4", shield=False), 0, -19, .62, .5)
    return out + path("M-28 18C-20 24 -12 20 -8 26C-3 29.4 3 29.4 8 26C12 20 20 24 28 18L26 27C18 31 13 27 9 33C3 36 -3 36 -9 33C-13 27 -18 31 -26 27Z", BUFF, stroke=INK, sw=1) + lab(-17.4, 27.4, "ACTA", 4.6, INK, 11, SANS, "800", rotate=4) + lab(0, 33, "NON", 4.6, INK, 9, SANS, "800") + lab(17.6, 27.4, "VERBA", 4.6, INK, 13, SANS, "800", rotate=-4)


org("U.S. Merchant Marine Academy", "KP", "USMMA", 66, lambda: _kings_point(), (56, 75, 1.02))
org("Pearl Harbor Survivor", "PH", "PEARL HARBOR 41", 160, lambda: clubs.pearl_harbor(INK, BUFF), (54.6, 77.6, 1.12), "R")
org("Purple Heart", "PH", "COMBAT WOUNDED", 164, lambda: medals.medal("purple_heart", 0, -40, 1.24), (50, 78, 1.02))


def _silent_service():
    out = clubs.oval(32, 19.4, BUFF, stroke=INK, sw=1.3)
    out += path("M-24 -12.6L-14 -7C-6 -10 6 -10 14 -7L24 -12.6M-24 12.6L-14 7.6C-6 10.6 6 10.6 14 7.6L24 12.6", "none", stroke=INK, sw=1)
    out += g(mono(medals.dolphins(), cut=.42), 0, .4, .92)
    return out + g(ins.arc_text("UNITED STATES", 60, 0, 4.8, INK, span=37, family=SANS, weight="800"), 0, 47.6) + g(ins.arc_text("SUBMARINE VETERANS", 60, 180, 4.4, INK, span=43, family=SANS, weight="800", inside=True), 0, -48)


org("Submarine Veterans", "SS", "SILENT SERVICE", 148, lambda: _silent_service(), (56, 77.6, 1.1))


def _tin_can():
    out = circle(0, 0, 30, BUFF, stroke=INK, sw=2) + circle(0, 0, 20.6, BUFF, stroke=INK, sw=1.5)
    out += ins.arc_text("UNITED STATES", 22.4, 0, 6.6, INK, span=162, family=SANS, weight="700") + ins.arc_text("NAVY", 22.4, 180, 6.6, INK, span=54, family=SANS, weight="700", inside=True) + star(-23.6, 9, 2.8, INK) + star(23.6, 9, 2.8, INK)
    s = path("M-8 3C-8.6 -2 -8 -6 -4.6 -8.4L-2 -9C1 -8.6 3 -6 4 -2.4L10 -1.6V.8L3.4 1.4L2 4C6 5 9 7 10.6 11L12 15L8 15.6L4.6 10L-2 9L1 16L-4 18.4C-7 14 -8.4 8 -8 3Z", BUFF, stroke=INK, sw=1.1, join="round")
    s += circle(-1.4, -12, 3.1, BUFF, stroke=INK, sw=1) + path("M-6 -13C-5 -17.6 2 -17.6 3 -13.6C0 -14.6 -3 -14.4 -6 -13Z", BUFF, stroke=INK, sw=1) + path("M-6 -4L-3 1L4 0M-2 9C-4 7 -5 5 -5 3", "none", stroke=INK, sw=.9)
    can = path("M5 -1L13 -5.4L17 7L8.6 11Z", BUFF, stroke=INK, sw=1.1, join="round") + g(clubs.oval(3, 6.8, BUFF, stroke=INK, sw=1.1), 14.8, .8, rotate=-18) + path("M7.4 -2L11 10M10.4 -3.6L14 8.4", "none", stroke=INK, sw=.7)
    return out + can + s + path("M8 15.4L14 13.6L13 17L8 18Z", INK)


org("Tin Can Sailors", "DD", "TIN CAN SAILORS", 158, lambda: _tin_can(), (54.6, 77.6, 1.13))


@plate("Veterans of Foreign Wars", "WV", at=(54.6, 77.6, 1.17))
def vfw(k):
    k.over(lab(112, 139, "VFW", 17.4, INK, 41, SANS, "700"), lab(156.6, 139, "OF THE", 11.6, INK, 41, SANS, "700"), lab(194, 139, "US", 17.4, INK, 26, SANS, "700"))
    return mono(clubs.vfw(paper=BUFF, blue=BUFF, red=BUFF, gold=BUFF, dk=INK, ink=INK))


org("Vietnam Veterans of America", "VV", "VIETNAM VETS", 134, lambda: clubs.vva(ink=INK, paper=BUFF, mono_=True), (54.6, 77.6, 1.12))


def _air_force():
    out = circle(0, 0, 30, BUFF, stroke=INK, sw=1.2) + circle(0, 0, 28.6, "none", stroke=INK, sw=.5) + circle(0, 0, 22.6, BUFF, stroke=INK, sw=.7) + circle(0, 0, 21.4, "none", stroke=INK, sw=.5)
    out += ins.arc_text("UNITED STATES", 23.8, 0, 5, INK, span=88, family=OLDSERIF, weight="700") + ins.arc_text("AIR FORCE", 23.8, 180, 5, INK, span=54, family=OLDSERIF, weight="700", inside=True)
    out += "".join(star(*pol(18, a), 1.9, INK) for a in (-135, -110, -85, -60, -30, 0, 30, 60, 85, 110, 135))
    out += path("M-9.6 -1L-8 -2.6L0 -.6L8 -2.6L9.6 -1C8.6 2 10.4 5 10 9C8.6 13.6 4 14.4 0 17.6C-4 14.4 -8.6 13.6 -10 9C-10.4 5 -8.6 2 -9.6 -1Z", INK)
    out += g(spin(path("M0 0L-1.2 -5L0 -7L1.2 -5Z", BUFF), 8), 0, 5.6) + path("M-7 11.4C-5 9.6 -3 12.6 -1 11C1 9.6 3 12.4 5 11C6 10.4 7 11 7.4 11.4", "none", stroke=BUFF, sw=.9)
    return out + rect(-6, -4.6, 12, 1.8, BUFF, .8, stroke=INK, sw=.6) + g(ins.eagle_up(INK, INK, BUFF, BUFF, shield=False), 0, -10, .27)


org("U.S. Air Force Retired", "RA", "USAF RETIRED", 133, lambda: _air_force())


def _army_retired(gold="#c9b45a"):
    out = rect(-16, -21.6, 32, 40, INK, 2.4, stroke=gold, sw=1) + rect(-14.4, -20, 28.8, 36.8, "none", 1.8, stroke=gold, sw=.5) + star(0, 0, 13.4, WHITE, .4)
    for y, t in ((-31, "RETIRED"), (20.6, "U.S. ARMY")):
        out += rect(-16, y, 32, 8.2, INK, 1.6, stroke=gold, sw=.6) + lab(0, y + 6.2, t, 6, WHITE, 25, SANS, "700")
    return out


org("U.S. Army Retired", "GI", "U.S. ARMY RETIRED", 164, lambda: _army_retired(), (49, 77.4, 1.1))
org("Disabled American Veterans", "WD", "Disabled American Veterans", 160, lambda: mono(clubs.dav()), (52, 77, 1.27), size=16.6, family="'Arial Narrow','Helvetica Neue',Arial,sans-serif")


def _west_point():
    out = path("M-16 -3H16V7C16 17 8 23 0 27C-8 23 -16 17 -16 7Z", BUFF, stroke=INK, sw=1.2) + path("M-16 -3H16V7H-16Z", INK)
    out += "".join(path(d, INK) for d in ("M-12.6 7H-8.6V20.6L-12.6 16.6Z", "M-4.6 7H-.8V26L-4.6 24Z", "M3.4 7H7.4V21.4L3.4 24.6Z", "M11 7H14.6V14L11 18.6Z"))
    out += path("M-7 14C-9 7 -4 0 3 0C9 0 12 5 11 11L8 17L5 13C2 11 -2 12 -3 15L-6 18Z", BUFF, stroke=INK, sw=1.1, join="round") + path("M-7.4 7C-6 1 0 -3 6 -2C11 -1 13.6 4 13 9L10.6 8C10 4 7 2 3 2C-2 2 -5 4 -7.4 7Z", BUFF, stroke=INK, sw=1) + path("M-12 -1L-3 10M-13 2L-9 -1", "none", stroke=INK, sw=2.4) + path("M-11 0L-4 9", "none", stroke=BUFF, sw=.9)
    out += g(ins.eagle_up("#4a463c", INK, BUFF, BUFF, shield=False), 0, -14.4, .56, .46)
    for x, y, t, r in ((-26, -7, "DUTY", 14), (-23, -12.4, "HONOR", 20), (-14.4, -15.4, "COUNTRY", 4), (14.4, -15.4, "WEST POINT", -4), (24, -12, "MDCCCII", -20), (26, -6.6, "U.S.M.A", -12)):
        out += g(rect(-6.4, -2.5, 12.8, 5, BUFF, 1, stroke=INK, sw=.7) + lab(0, 1.4, t, 3.5, INK, 10.6, SANS, "700"), x, y, rotate=r)
    return out


org("West Point", "WP", "West Point", 95, lambda: _west_point(), (56, 78, 1.14))


def _lakehurst():
    out = circle(0, 0, 30, INK) + clubs.rope_ring(22.6, BUFF, INK, 2, 46) + circle(0, 0, 21.4, BUFF, stroke=INK, sw=.8)
    out += ins.arc_text("NAVAL AIR SYSTEMS COMMAND", 24.6, 0, 4.4, BUFF, span=178, family=OLDSERIF, weight="800") + ins.arc_text("LAKEHURST", 24.6, 214, 4.4, BUFF, span=54, family=OLDSERIF, weight="800", inside=True)
    out += ins.arc_text("NEW JERSEY", 24.6, 146, 4.4, BUFF, span=54, family=OLDSERIF, weight="800", inside=True) + "".join(star(*pol(26.2, a), 1.9, BUFF) for a in (-93, 93, 180))
    out += path("M-19 2.4L-8 4L-10 12H12L10 4L20 1.4L17 -1H-16Z", BUFF, stroke=INK, sw=1.1, join="round") + path("M-10 12V15H12V12M-8 4H10M2 15L0 21.4", "none", stroke=INK, sw=1)
    out += "".join(rect(-12 + i * .8, -10 + i * 3, 8 - i * .6, 2.4, BUFF, .3, stroke=INK, sw=.7) for i in range(3)) + rect(-10, -1, 4.6, 3.4, BUFF, stroke=INK, sw=.7)
    out += path("M-12 -14L2 -10.6L3 -19.6L6 -11L20 -12.6L21 -10.6L9 -6L-1 -5.4L-8 -7.6L-2 -9.6Z", BUFF, stroke=INK, sw=1, join="round") + path("M4 -9.4L7.6 -9.8L8 -5.8L4.6 -5Z", INK)
    return out


org("Navy Lakehurst", "LK", "Navy Lakehurst", 136, lambda: _lakehurst(), (52, 77, 1.28))


def _navy_league():
    out = clubs.rope_ring(28.2, BUFF, INK, 3.2, 44) + circle(0, 0, 24.4, INK)
    out += path("M-15.6 -10.4C-17.4 -12.6 -14.4 -14.4 -13 -12.6H-2.6V-15.4H2.6V-12.6H13C14.4 -14.4 17.4 -12.6 15.6 -10.4C14.4 -8.8 13 -8.4 12.4 -8.8H3V15.4C8 14 12 10 13.4 3L10.6 4.4L18.4 -4.6L21.4 6.6L18 4C16 13 9 19 0 21.6C-9 19 -16 13 -18 4L-21.4 6.6L-18.4 -4.6L-10.6 4.4L-13.4 3C-12 10 -8 14 -3 15.4V-8.8H-12.4C-13 -8.4 -14.4 -8.8 -15.6 -10.4Z", BUFF)
    rope = "1,-20 -2.4,-15 2.6,-12 -2.6,-8 3.4,-3 3.6,2 -1.4,7 -5,10 -4,15 -6,21"
    out += pen(rope, INK, 3) + pen(rope, BUFF, 1.7) + lab(-7, -14.6, "U", 9.6, BUFF, 7, SANS, "900") + lab(7.4, -14.6, "S", 9.6, BUFF, 6.6, SANS, "900")
    for x, ch in ((-8.6, "N"), (8.6, "L")):
        out += lab(x, 7, ch, 16, BUFF, 9.6, SANS, "900", stroke=BUFF, sw=2.4) + lab(x, 7, ch, 16, INK, 9.6, SANS, "900")
    return out


org("Navy League", "NL", "Navy League", 104, lambda: _navy_league(), (52, 77, 1.27))


# ------------------------------------------------------------------ community organizations

def _choose_life():
    hair = path("M-15 -4C-19 -8 -19 -16 -13.6 -18C-12 -23 -5 -24.6 -2 -21.6C3 -23 7 -19 6.4 -15.6C9 -13 8 -9 6 -8", "none", stroke=INK, sw=3.4, cap="round", join="round") + "".join(circle(x, y, 2.4, "none", stroke=INK, sw=1.2) for x, y in ((-15, -10), (-12, -17), (-6, -20.6), (0, -19.6), (5, -15)))
    out = circle(0, -7, 23.6, BUFF, stroke=INK, sw=1.3)
    out += circle(-5, -6.4, 11.4, BUFF, stroke=INK, sw=1.5) + hair + path("M-9.4 -8V-6M-2 -8.4V-6.4M-5.6 -5L-5 -3.6H-6.6M-10.6 -2C-8 1.6 -3 1.6 -.6 -2", "none", stroke=INK, sw=1.5, cap="round")
    out += circle(10.6, 2, 8.6, BUFF, stroke=INK, sw=1.4) + path("M1.6 10C.6 -2 4 -8 11 -8C18 -8 21 -2 20.6 9L18.4 9.6C19 3 18 -1 15.4 -2.4C11 .6 6 0 4 .4C2.8 3 3.4 7 4 10Z", INK) + path("M7.6 2V3.6M13.6 1.6V3.2M7 6C9 8.4 12.6 8.2 14.4 5.6", "none", stroke=INK, sw=1.4, cap="round")
    out += path("M11 -8C6 -12.6 3 -8 7.4 -6.6ZM12.6 -8C17 -13 21 -8.6 15.6 -6.4Z", BUFF, stroke=INK, sw=1.1)
    hand = "'Marker Felt','Comic Sans MS','Chalkboard SE',cursive"
    return out + lab(0, 25.6, "Choose", 13, INK, 42, hand, "700", rotate=3) + lab(1, 34.4, "life", 12, INK, 22, hand, "700", rotate=-4)


org("Choose Life", "CF", "NJ CHOOSE LIFE", 151, lambda: _choose_life(), (52, 74, 1.18))


def _fmba():
    b, y = "#0f3a68", "#e2a92c"
    out = clubs.fire_union(b, y, b, ("F", "B", "A", "M"), y, "", pointed=True, size=13.4, sw=1.3, family=SANS, r=13.6)
    return out + circle(0, 0, 9.4, b, stroke=y, sw=1) + path("M-5.4 6.4V-5L2.6 5.4V-7M4.4 -7V3.6C4.4 7.4 -.6 8 -1.4 4.6", "none", stroke=y, sw=1.9, join="round")


org("Firemen's Mutual Benevolent Association", "FF", "STATE F.M.B.A.", 134, lambda: _fmba(), (54.6, 77, 1.1))


def fop(gold="#f6d41c", blue="#1c57a0"):
    """The police order's star over a ring, plain emblems on its lower points."""
    out = circle(0, 2, 26, "none", stroke=blue, sw=6.6) + circle(0, 2, 26, "none", stroke=gold, sw=5)
    out += star(0, 2.4, 33.4, gold, .4, stroke=blue, sw=1.2) + star(0, 2.4, 30.4, blue, .4) + circle(0, 2, 13, WHITE, stroke=blue, sw=.6)
    out += path("M-5.6 -3.4H-3.8V-1.8H-1.4V-3.8H1.4V-1.8H3.8V-3.4H5.6V.6H-5.6Z", gold, stroke=blue, sw=.6) + path("M-6.4 1.4H6.4V5C6.4 9 3 11 0 12.4C-3 11 -6.4 9 -6.4 5Z", gold, stroke=blue, sw=.6) + "".join(rect(-6 + i * 2, 5.4 + (i % 2) * 1.6, 2, 1.6, blue) for i in range(6))
    out += ins.arc_text("JUS·FIDUS·LIBERTATUM", 9.4, 0, 2.6, blue, span=200, family=OLDSERIF, weight="700", cy=2) + lab(0, -13.6, "O", 9, gold, None, SANS, "800") + lab(-17.6, -1.6, "F", 8, gold, None, SANS, "800", rotate=-72) + lab(17.6, -1.6, "P", 8, gold, None, SANS, "800", rotate=72)
    return out + clubs.oval(3.6, 2.4, WHITE, -11.6, 18, stroke=blue, sw=.5) + circle(-11.6, 18, 1.2, blue) + path("M8.6 18.6L12 15.6L15.6 17.6L13 20.6Z", gold, stroke=WHITE, sw=.4)


org("Fraternal Order of Police", "FP", "STATE F.O.P.", 104, lambda: fop(), (55, 76, 1.12))
org("Teamsters", "IB", "TEAMSTERS", 111, lambda: clubs.teamsters(INK, BUFF), (54, 77.6, 1.08))


def _iaff():
    gold, red = "#d9a83c", "#d8232e"
    out = clubs.fire_union(gold, "#7a4a10", red, ("F", "A", "NJ", "P"), INK, "", rim=red, sw=.7, size=14.4, family=OLDSERIF, r=16.6)
    out += circle(0, 0, 16.6, gold, stroke="#7a4a10", sw=.7) + ins.arc_text("PROFESSIONAL FIREFIGHTERS ASSOCIATION", 13, 0, 2.7, INK, span=250, family=OLDSERIF) + ins.arc_text("EST. NEW JERSEY 1929", 13, 180, 2.6, INK, span=94, family=OLDSERIF, inside=True)
    return out + circle(0, 0, 12, red) + g(spin(path(clubs._ARM_POINT, gold), 4) + circle(0, 0, 14, gold), 0, 0, .33) + circle(0, 0, 4.2, red, stroke="#7a4a10", sw=.4) + lab(0, 2.2, "F", 6, INK, None, OLDSERIF, "800") + lab(0, -5.6, "A", 4, INK) + lab(-7.2, 1.4, "I", 4, INK) + lab(7.2, 1.4, "F", 4, INK)


org("International Association of Fire Fighters", "IF", "FIREFIGHTER", 116, lambda: _iaff(), (53, 77, 1.24))
org("Kiwanis International", "KI", "KIWANIS INT'L", 128, lambda: mono(clubs.kiwanis(gold="#f0e0a0")), (54.6, 77.6, 1.12))
org("Knights of Columbus", "KC", "COLUMBIANISM", 143, lambda: mono(clubs.knights_of_columbus(red="#ffffff")), (54, 77.6, 1.12))
org("Freemason", "MB", "FREEMASON", 114, lambda: clubs.freemason(INK), (54, 78, 1.08))


def _pba():
    b = "#1c4a94"
    out = clubs.scroll_shield("#c39a3c", "#4a3410", "#e8cf84")
    for y, t, w, r, sz in ((-14.4, "NEW JERSEY", 27, -4, 5.4), (-4, "STATE", 19, 6, 6), (5.6, "P. B. A.", 24, -4, 6)):
        out += g(rect(-w / 2, -4.6, w, 9, b, 2, stroke="#e8cf84", sw=.6) + lab(0, 2, t, sz, "#e8e4d0", w * .8, SANS, "700"), 0, y, rotate=r)
    return out + lab(0, 17, "MEMBER", 5.4, "#7a5a1c", 20, SANS, "600")


org("Police Benevolent Association", "PB", "STATE P.B.A.", 113, lambda: _pba(), (55, 76, 1.12))


def _engineer():
    out = circle(0, 0, 29.4, INK)
    for i in range(12):
        y = -24.6 + i * 4.5
        w = math.sqrt(max(0, 29.4 ** 2 - y * y))
        out += path(f"M{-w:.1f} {y:.1f}L{w:.1f} {y:.1f}", "none", stroke=BUFF, sw=round(.9 + abs(y) * .035, 2))
    fam = "'Helvetica Neue',Arial,sans-serif"
    for x, c in ((-14.4, "P"), (13.6, "E")):
        out += lab(x, 10, c, 24, BUFF, 17, fam, "900", style="italic", stroke=BUFF, sw=2) + lab(x, 10, c, 24, INK, 17, fam, "900", style="italic")
    s = "M19 -30C12 -34 7 -24 4 -10C1 4 -2 20 -8 27C-11 31 -16 32 -19 30"
    return out + path(s, "none", stroke=BUFF, sw=7) + path(s, "none", stroke=INK, sw=4.6) + circle(18.4, -28, 2.6, INK) + circle(-18.4, 28.4, 2.4, INK)


org("Professional Engineer", "PE", "ENGINEER", 94, lambda: _engineer(), (54, 77.6, 1.12))


def rotary(c=INK, paper=BUFF, gold=None):
    """The gear wheel in one colour: six spokes, a hub and two lettered bands."""
    out = spin(path("M-2.4 -24L-1.7 -30H1.7L2.4 -24Z", c), 24) + circle(0, 0, 26, c) + circle(0, 0, 23.6, paper)
    out += circle(0, 0, 20, "none", stroke=c, sw=6) + circle(0, 0, 15.6, paper, stroke=c, sw=1.4)
    out += spin(path("M-1.9 -4L-1.3 -15.4H1.3L1.9 -4Z", c), 6, 30) + circle(0, 0, 5.4, c) + circle(0, 0, 3, paper) + rect(-.9, -3.6, 1.8, 2, paper)
    for a in (-56, 56, 124, -124):
        x1, y1 = pol(17.2, a)
        x2, y2 = pol(22.8, a)
        out += line(x1, y1, x2, y2, paper, 1.1)
    return out + ins.arc_text("ROTARY", 18.4, 0, 5, paper, span=74, family=SANS, weight="700") + ins.arc_text("INTERNATIONAL", 18.4, 180, 4.4, paper, span=98, family=SANS, weight="700", inside=True)


org("Rotary International", "RI", "ROTARIAN", 94, lambda: rotary(), (54, 77.6, 1.13))
org("Telephone Pioneers", "PA", "TELE. PIONEER", 138, lambda: clubs.telephone_pioneers(INK, BUFF), (54, 77.6, 1.12))


def _newark():
    out = clubs.fire_union(BUFF, INK, INK, ("", "", "", ""), INK, "", pointed=False, sw=1.4, r=18)
    out += circle(0, 0, 18, INK) + lab(0, 6, "NEWARK", 17, BUFF, 33, "'Arial Narrow',Impact,sans-serif", "800")
    out += lab(0, -23.6, "PROFESSIONAL", 3.7, INK, 23, SANS, "800") + lab(0, -19.6, "FIREFIGHTER", 3.7, INK, 21, SANS, "800") + lab(0, 23, "FIRE", 4, INK, 8, SANS, "800") + lab(0, 27, "UNION", 4, INK, 11, SANS, "800")
    out += rect(-27, -5, 5.4, 11.6, BUFF, 1.4, stroke=INK, sw=.8) + path("M-28 6.6H-20.6M-27 -5C-26.6 -8 -22 -8 -21.6 -5M-25.4 -3V5M-23.2 -3V5", "none", stroke=INK, sw=.8)
    return out + path("M21.6 -7L26.6 7M23.8 -7.8L28.6 6.2M22.6 -4L24.8 -4.8M23.8 -1L26 -1.8M25 2L27.2 1.2M28 -8L21.6 8", "none", stroke=INK, sw=.9)


org("Newark Firefighters", "FD", "Newark F/F", 97, lambda: _newark(), (53, 77, 1.2))


def _honor_legion():
    out = spin(path("M0 0L-1.7 -21.6C-1.7 -24.4 1.7 -24.4 1.7 -21.6Z", BUFF, stroke=INK, sw=.6), 34)
    out = g(out, 0, 8.6, 1.04) + g(circle(0, 0, 19.4, BUFF, stroke=INK, sw=1) + circle(0, 0, 12.6, INK) + circle(0, 0, 7.4, BUFF) + ins.arc_text("HONOR LEGION", 14, 0, 4.4, INK, span=148, family=SANS, weight="800")
                                    + ins.arc_text("POLICE DEPARTMENTS", 14, 180, 4, INK, span=182, family=SANS, weight="800", inside=True) + ins.arc_text("STATE OF", 8.6, 0, 3.4, BUFF, span=100, family=SANS, weight="800")
                                    + ins.arc_text("NEW JERSEY", 8.6, 180, 3.4, BUFF, span=130, family=SANS, weight="800", inside=True)
                                    + path("M-3 -3.4H3V1C3 3 1.4 4 0 4.8C-1.4 4 -3 3 -3 1ZM-5.4 4V-2.6M5.4 4V-2.6M-3 -1H3M-3 1H3", "none", stroke=INK, sw=.8), 0, 9)
    out += rect(-20.6, -33, 41.2, 14, INK, 1, stroke=INK, sw=1.4) + rect(-19, -31.4, 38, 10.8, INK, 0, stroke=BUFF, sw=.7) + "".join(star(-14 + i * 7, -26 + (i % 2) * 1.4, 3.1, BUFF) for i in range(5))
    return out + path("M-15 -17.6L15 -17.6L18 -9L13 -10.4C5 -12.4 -5 -12.4 -13 -10.4L-18 -9Z", BUFF, stroke=INK, sw=1) + lab(0, -12.6, "MEMBER", 5.4, INK, 23, SANS, "800")


org("Police Honor Legion", "PD", "Honor Legion", 118, lambda: _honor_legion(), (56, 77, 1.13))


def _npdf():
    gold, dk, lt, b = "#e2a23c", "#1c5a94", "#f8dfa0", "#1c5aa0"
    out = path("M-25 -9C-20 -10 -14 -13 -11 -18H11C14 -13 20 -10 25 -9C22 0 23 8 26 14C27 24 16 30 6 33L0 37L-6 33C-16 30 -27 24 -26 14C-23 8 -22 0 -25 -9Z", lt, stroke=dk, sw=1)
    out += "".join(path(f"M0 6L{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}Z", gold, .55) for (x1, y1), (x2, y2) in ((pol(26, a, 0, 6), pol(26, a + 7, 0, 6)) for a in range(-72, 72, 14)))
    out += both(path("M2 -19C10 -18 17 -24 18 -32C14 -37 7 -38 2 -35Z", gold, stroke=dk, sw=.7) + path("M6 -20L9 -35M10.4 -21L13.4 -34M14 -24L16.6 -32M3 -26L17 -30", "none", stroke=lt, sw=.7)) + path("M-3.4 -38C-3.4 -43 3.4 -43 3.4 -38L5 -36L2 -35.6L2.4 -30H-2.4L-2.6 -35Z", lt, stroke=dk, sw=.8)
    out += circle(0, 6, 15.6, gold) + circle(0, 6, 14, b, stroke=WHITE, sw=.9) + circle(0, 6, 8.6, gold, stroke=WHITE, sw=.8) + path("M-5 9H5M0 1V9M-4 3H4M-4 3L-5.6 6.4H-2.4ZM4 3L2.4 6.4H5.6Z", "none", stroke=WHITE, sw=.9)
    out += ins.arc_text("NATIONAL POLICE", 9.8, 0, 3.6, WHITE, span=170, family=SANS, weight="800", cy=6) + ins.arc_text("DEFENSE FOUNDATION", 9.8, 180, 3, WHITE, span=168, family=SANS, weight="800", inside=True, cy=6)
    return out + path("M-20 21C-10 27 10 27 20 21L19 28C10 33.4 -10 33.4 -19 28Z", b) + g(ins.arc_text("MEMBER", 40, 180, 5.4, WHITE, span=42, family=SANS, weight="800", inside=True), 0, -14.4)


org("National Police Defense Foundation", "PF", "NPDF SAFE COP", 150, lambda: _npdf(), (54, 76, 1.0))


def _operating():
    out = circle(0, 0, 30, BUFF, stroke=INK, sw=1.4) + circle(0, 0, 21.4, INK) + circle(0, 0, 14.6, BUFF)
    out += ins.arc_text("INTERNATIONAL UNION OF OPERATING ENGINEERS", 23.4, 0, 4.4, INK, span=312, family=SANS, weight="700") + poly([(0, 24), (2.6, 25.6), (0, 27.2), (-2.6, 25.6)], INK)
    out += ins.arc_text("ORGANIZED DEC. 7, 1896", 16.2, 0, 3.7, BUFF, span=190, family=SANS, weight="700") + ins.arc_text("LABOR OMNIA VINCIT", 16.2, 180, 3.3, BUFF, span=144, family=SANS, weight="700", inside=True)
    out += "".join(line(*pol(13.6, a), *pol(11.4, a), INK, .7) for a in range(-150, 151, 15)) + circle(0, 0, 13.4, "none", stroke=INK, sw=.5)
    out += "".join(lab(*pol(8.8, a, 0, .8), t, 2.3, INK, None, SANS, "700") for a, t in ((-145, "0"), (-112, "60"), (-80, "120"), (-50, "180"), (-20, "240"), (14, "300"), (46, "360"), (78, "420"), (110, "480"), (145, "600")))
    return out + path("M-5 2.4L7.4 -3.6L5.6 -.6Z", INK, stroke=INK, sw=.6) + circle(0, 0, 1.3, INK)


org("Operating Engineers", "OE", "OPERATING ENGINEERS", 161, lambda: _operating(), (54, 78, 1.1), size=14)


def _bowhunters(k):
    d = "M0 -36L3 -32L4.6 -28L8 -24.6L10 -19L13 -15L14.6 -9L17 -5L18 1L20.6 5L20.4 11L23 16L21 20L24 25L19 24L-19 24L-24 25L-21 20L-23 16L-20.4 11L-20.6 5L-18 1L-17 -5L-14.6 -9L-13 -15L-10 -19L-8 -24.6L-4.6 -28L-3 -32Z"
    out = path(d, BUFF, stroke=INK, sw=1.2, join="round") + outline(0, -21, 19, INK)
    out += pen("-13,16 13,-1", INK, 1.2) + pen("13,16 -13,-1", INK, 1.2) + path("M15 -2.4L10.6 -1.6L13 1.8ZM-15 -2.4L-10.6 -1.6L-13 1.8Z", INK)
    out += both(pen("2.4,1 4,-3 8,-5 12.4,-9 13,-14 11.6,-18", INK, 2) + pen("8,-5 7.6,-10 9.4,-13", INK, 1.7) + pen("12,-8 15.6,-10 16,-14", INK, 1.6) + path("M4 2L12.4 -1.4L10 4.4L5 5.6Z", INK))
    out += path("M-5 1C-2 -.6 2 -.6 5 1L4.6 9L2.6 16L3 22H-3L-2.6 16L-4.6 9Z", INK) + path("M-1.7 14.6C-1 16.6 1 16.6 1.7 14.6L.8 13H-.8ZM-3.6 6L-1.6 7ZM3.6 6L1.6 7Z", BUFF, stroke=BUFF, sw=.8)
    out += path("M-19 13L-12 15.6V26L-17 27L-19.6 23Z", BUFF, stroke=INK, sw=1) + path("M19 13L12 15.6V26L17 27L19.6 23Z", BUFF, stroke=INK, sw=1) + path("M-12.6 19.6C-5 17 5 17 12.6 19.6V29.6C5 32.4 -5 32.4 -12.6 29.6Z", BUFF, stroke=INK, sw=1.3)
    return out + lab(-15.6, 22.4, "N.", 5, INK, None, SANS, "700") + lab(15.6, 22.4, "J.", 5, INK, None, SANS, "700") + lab(0, 24, "UNITED", 3.8, INK, 14, SANS, "700") + lab(0, 28.4, "BOWHUNTERS", 3.6, INK, 21, SANS, "700")


org("United Bowhunters", "UB", "UNITED BOWHUNTERS", 162, _bowhunters, (54, 78, 1.08), size=15, style="italic", weight="500")


# ------------------------------------------------------------------ alumni organizations

@drawn(NJ, "Alpha Kappa Alpha")
def aka(k):
    p, gr = "#f4b0c4", "#1fa04a"
    vine = pen("224,17 236,13 248,16 258,13 270,18 280,24 286,34 284,44", gr, 1)
    vine += "".join(g(path("M0 -4.6L1.6 -1.8L4.6 -2.2L3 .8L4 3.6L.8 3L0 5L-.8 3L-4 3.6L-3 .8L-4.6 -2.2L-1.6 -1.8Z", gr), x, y, s, rotate=r) for x, y, s, r in
                    ((229, 14, .8, 20), (236, 19, .7, 160), (241, 11, .8, 0), (247, 20, .8, 190), (252, 11, .8, 30), (258, 18, .9, 170), (263, 11, .7, 10), (268, 21, .9, 200), (274, 15, .8, 40), (277, 27, .9, 220), (284, 23, .8, 60), (280, 35, .7, 240), (288, 32, .7, 80), (284, 45, .7, 180), (287, 52, .5, 160)))
    sheet(k, vine)
    k.add(path("M14.2 7.6H286.2Q291.6 7.6 291.6 13V136.8Q291.6 142.2 286.2 142.2H14.2Q8.8 142.2 8.8 136.8V13Q8.8 7.6 14.2 7.6Z", "none", stroke=p, sw=2.2))
    name(k, x=-3)
    leaf_ = path("M0 -36C3 -29 7 -24 11 -20L12 -15C17 -19 24 -21 33 -20C30 -14 29 -8 29 -3L26 1C29 5 31 12 31 20C23 18 17 18 13 20C8 17 4 18 1.6 20L1 34H-1L-1.6 20C-4 18 -8 17 -13 20C-17 18 -23 18 -31 20C-31 12 -29 5 -26 1L-29 -3C-29 -8 -30 -14 -33 -20C-24 -21 -17 -19 -12 -15L-11 -20C-7 -24 -3 -29 0 -36Z", gr, stroke="#7ad09a", sw=1.2, join="round")
    leaf_ += pen("0,-32 0,20", "#7ad09a", .8) + pen("0,17 14,0 30,-17", "#7ad09a", .8) + pen("0,17 -14,0 -30,-17", "#7ad09a", .8) + pen("0,18 14,13 28,17", "#7ad09a", .7) + pen("0,18 -14,13 -28,17", "#7ad09a", .7)
    leaf_ += "".join(circle(x, y, 1.9, "#f3e6d8", stroke="#c9b8a4", sw=.4) for x, y in ((-3.4, -24), (3.6, -23), (-7.6, -17), (8, -16), (15, -13), (-15, -13), (-24, -16), (24, -16), (25, -8), (-25, -8), (20, 1), (-20, 1), (25, 8), (-25, 8), (21, 14), (-21, 14), (-9, 13), (9, 13), (0, 11), (-3.6, 5), (3.6, 5)))
    for ch, x, y in (("A", -11, 3), ("K", 0, -8), ("A", 12, 3)):
        leaf_ += lab(x, y, ch, 9.6, "#f7a8c4", None, OLDSERIF, "700")
    k.add(g(leaf_, 50, 74, 1.02))
    k.over(lab(49, 32, "1908", 15, INK, 34, SLAB, "700"), lab(50, 121, "Service to", 9.6, INK, 48, SLAB, "800"), lab(50, 131, "All Mankind", 9.6, INK, 60, SLAB, "800"))
    small(k, "IV", 102.4)
    big(k, digits(k), 136.4, 279.6)
    tag(k, "Alpha Kappa Alpha Sorority, Inc.", 142, 11, 139.6, 158, family="Futura,'Avenir Next','Century Gothic',sans-serif", style="italic", weight="500")


@plate("NJIT Highlanders", "JT", "HIGHLANDERS", 132, size=17.4, at=(0, 0, 1))
def njit(k):
    s = outline(54, 75, 94, "none", stroke=INK, sw=1.6, join="round")
    return s + lab(53, 85.4, "NJIT", 27, BUFF, 64, SANS, "900", stroke=BUFF, sw=3) + lab(53, 85.4, "NJIT", 27, INK, 64, SANS, "900", stroke=INK, sw=1)


def notre_dame(c=INK, edge=None):
    """The interlocked N and D as plain slab bars, 66 wide."""
    d = "M-33 -20H20L33 -9V9L20 20H-33V11H-26V-11H-33ZM-15 -11V11H15L21 5V-5L15 -11Z"
    n = "M-22 -30H-6L8 6V-21H4V-30H22V-21H17V30H4L-9 -5V21H-5V30H-22V21H-18V-21H-22Z"
    out = path(d, c, stroke=edge, sw=1.4 if edge else None).replace("<path ", '<path fill-rule="evenodd" ')
    return out + (path(n, c, stroke=edge or BUFF, sw=2.2) if edge or c == INK else path(n, c))


org("Notre Dame", "ND", "NOTRE DAME", 121, lambda: notre_dame(), (53, 77.6, 1.03))
org("Omega Psi Phi", "C4", "Omega Psi Phi", 125, lambda: g(greek.omega_crest("#8a3f9c", "#1f9a3c", INK, False), 0, 6, .98), (54, 74, 1.08))


def lioness(c=INK, paper=BUFF):
    """A mountain lion's face in heavy strokes."""
    half = "M0 -24C6 -26 12 -26 18 -28C24 -34 32 -32 31 -24C30 -18 26 -12 25 -4C26 6 20 10 18 16C18 24 10 30 0 30Z"
    out = both(path(half, c)) + both(path("M0 -20C6 -22 12 -22 16 -20C20 -25 27 -30 28 -24C27 -20 24 -14 22 -8C22 2 19 6 15 13C15 7 14 2 11 -1L5 2L6 13L0 13Z", paper))
    out += both(path("M4 -4C8 -9 14 -10 19 -8L17 0C12 1.6 6 .6 4 -4Z", c) + path("M6.6 -3.4C10 -6 13 -6.4 16.4 -5.4L15 -1.4C12 -.6 9 -1 6.6 -3.4Z", paper))
    return out + path("M-6.4 11H6.4L2.6 18H-2.6Z", c) + both(path("M1.2 19C4 24 10 22 14 17C13 24 8 27 0 27V24Z", paper)) + path("M0 17V22M-7 25C-3 22.6 3 22.6 7 25", "none", stroke=c, sw=1.6)


org("Penn State Alumni", "PS", "PENN STATE ALUM", 158, lambda: lioness(), (53, 77, 1.04))
org("Rutgers University", "RU", "RUTGERS", 88, lambda: varsity.word("R", -32, -33, 62, 66, "#e4143c", INK, s=15, ew=1.7), (53.6, 77, 1.03), "R")


def _seton():
    out = path("M-14 -20C-16 -30 -4 -36 4 -32C10 -30 13 -25 12 -20C14 -14 12 -10 14 -6L4 0H-8L-13 -6C-18 -8 -20 -14 -14 -20Z", INK)
    out += path("M-13.6 -20C-6 -23 4 -24 11 -20L11.4 -17.4C4 -21 -6 -20 -14 -17ZM-9 -14L-2 -15.6L-1 -8L-6 -6ZM7 -15L11 -13L9 -8L3 -9Z", BUFF) + path("M-6 -5C-2 -8 2 -8 7 -5C3 -5.6 -1 -5.4 -6 -5Z", BUFF)
    fam = "'Arial Black',Impact,sans-serif"
    for t, y, s, w, r in (("SETON", 9, 17, 43, -13), ("HALL", 24, 18, 40, -13)):
        out += lab(1, y, t, s, BUFF, w, fam, "900", stroke=BUFF, sw=4, rotate=r) + lab(1, y, t, s, INK, w, fam, "900", rotate=r)
    out += path("M-32 21L-14 24C-4 30 14 24 29 15L26 21L33 24C20 32 8 38 -6 37C-12 36.6 -16 34 -19 31L-31 31L-26 26.6Z", INK, stroke=BUFF, sw=.8)
    return out + lab(3, 33.4, "PIRATES", 7, BUFF, 30, SLAB, "800", rotate=-13)


org("Seton Hall University", "SH", "Seton Hall", 89, lambda: _seton(), (55, 74, 1.13))


def _stevens():
    out = path("M-29 -20H-22V-3C-16 -2 -16 -6 -16.4 -14L-14 -14C-14 -20 -9 -22 -8 -26H0V-30H6V-26C8 -22 13 -20 13 -14L15.4 -14C15 -6 15 -2 15 -3H16V-26H29V14L0 34L-29 14Z", INK)
    out += path("M-26 0H26V12L0 30.4L-26 12Z", BUFF) + path("M-9 -4V-10C-8 -17 -4 -20 -.6 -20C3 -20 7 -17 8 -10V-4H4.6V-9L2 -9V-4H-3V-9L-5.6 -9V-4Z", BUFF)
    out += "".join(circle(x, y, 1.4, BUFF) for x, y in ((20, -18), (25, -14), (20, -8), (25, -5))) + path("M-29 -23L-27.6 -27L-25.4 -24L-23.6 -27L-22 -23ZM15.4 -29L17 -34L19.6 -30.6L22.4 -34L25 -30.6L28 -34L29.6 -29Z", INK)
    return out + lab(0, 22, "S", 29, INK, 17, OLDSERIF, "800")


org("Stevens Institute of Technology", "ST", "STEVENS TECH.", 144, lambda: _stevens(), (54, 75, 1.08))


def _temple(c=INK, paper=BUFF):
    out = rect(-29, -32, 58, 64, c)
    return out + path("M-24 -27H24V-10H19V-21H5V15H12V20H-12V15H-5V-21H-19V-10H-24Z", paper) + path("M-1.6 -21H1.6V15H-1.6Z", c) + path("M-15.4 -23.6H15.4V-20.6H-15.4Z", c) + rect(-12, 23.6, 24, 4.2, paper)


org("Temple University Alumni", "UN", "TEMPLE ALUMNI", 139, lambda: _temple(), (53, 77.6, 1.04))


def _michigan():
    return path("M-32 -26H-15L0 -6L15 -26H32V-14H27.4V9H32V21H11.4V9H16V-6.6L0 14.6L-16 -6.6V9H-11.4V21H-32V9H-27.4V-14H-32Z", INK) + lab(0, 32, "Go Blue", 8.4, INK, 30, SLAB, "800")


org("University of Michigan", "UM", "Univ. of Michigan", 140, lambda: _michigan(), (52, 78, 1.0))


def _delaware():
    ser = "'Hoefler Text',Garamond,'Times New Roman',serif"
    return lab(-9, 8, "U", 56, INK, 44, ser, "400") + lab(9, 32, "D", 60, BUFF, 46, ser, "400", stroke=BUFF, sw=3) + lab(9, 32, "D", 60, INK, 46, ser, "400")


org("University of Delaware", "UD", "UNIV DELAWARE", 151, lambda: _delaware(), (54, 77, 1.02))


# ------------------------------------------------------------------ military

def _afrc():
    out = path("M-22 -29C-14 -26 -8 -27 0 -29C8 -27 14 -26 22 -29C25 -23 26 -18 25 -12C27 2 20 12 0 20C-20 12 -27 2 -25 -12C-26 -18 -25 -23 -22 -29Z", INK) + path("M-19.6 -25.6C-13 -23.6 -7 -24.4 0 -26C7 -24.4 13 -23.6 19.6 -25.6C22 -20 22.6 -17 22 -12C23.6 0 17 9 0 16.6C-17 9 -23.6 0 -22 -12C-22.6 -17 -22 -20 -19.6 -25.6Z", BUFF)
    out += circle(0, -18, 4.4, INK) + spin("", 1) + both(path("M1 -12C8 -16 14 -19 20 -20C18 -12 14 -6 8 -3C10 2 6 6 2 8L1 0Z", INK)) + path("M-4 6L0 14L4 6L2 -8H-2Z", INK) + star(0, -18, 2.6, BUFF) + path("M-2 -10L0 -13L2 -10L0 -6Z", BUFF) + pen("-14,4 -8,6 0,3 8,6 14,4", BUFF, 1.6)
    out += path("M-31 6L-24 9L-22 5C-14 21 14 21 22 5L24 9L31 6L28 15L31 20C22 24 12 28 0 28C-12 28 -22 24 -31 20L-28 15Z", BUFF, stroke=INK, sw=1.1, join="round")
    return out + g(ins.arc_text("AIR FORCE RESERVE", 46, 180, 4.6, INK, span=54, family=SANS, weight="800", inside=True), 0, -23.4)


org("Air Force Reserve", "AF", "USAF RESERVE", 139, lambda: _afrc(), (88.6, 77, .82), "F")


def great_eagle(ink=INK, paper=BUFF, sw=1):
    """The arms of the United States as line art: eagle, shield, glory, olive branch and arrows."""
    out = g(mono(ins.eagle_up(paper, ink, paper, paper, shield=True), ink, paper), 0, 1, .92, .92)
    out += circle(0, -23, 8, paper, stroke=ink, sw=.9) + "".join(circle(*pol(8, a, 0, -23), 1.6, paper, stroke=ink, sw=.6) for a in range(0, 360, 26)) + circle(0, -23, 5.6, paper, stroke=ink, sw=.6)
    out += "".join(star(*pol(3.2, a, 0, -23), 1.1, ink) for a in range(0, 360, 60)) + star(0, -23, 1.1, ink)
    out += "".join(clubs.leaf(*p, 3, 6.6, r, paper, ink, .7) for *p, r in ((-20, 13, -30), (-25, 14, 20), (-18, 19, -60), (-24, 20, 50), (-19, 25, -20), (-27, 9, 0))) + pen("-14,24 -20,20 -25,12", ink, .9)
    out += "".join(path(f"M{12 + i * 1.4} {25 - i * .6}L{23 + i * 2} {7 + i * 1.4}", "none", stroke=ink, sw=1) + path(f"M{21.6 + i * 2} {8 + i * 1.4}L{24.6 + i * 2} {4 + i * 1.4}L{25 + i * 2} {9 + i * 1.4}Z", ink) for i in range(3))
    return out


org("Army Reserve", "AR", "ARMY RESERVE", 143, lambda: great_eagle(), (81.4, 77, .86), "F")
org("Coast Guard Reserve", "CR", "USCG RESERVE", 143, lambda: mono(hon.crossed_anchors(INK, (INK, INK), BUFF), line_cut=.9), (81.4, 77, .72), "F")


@plate("Gold Star Family", "MH", at=(0, 0, 1))
def gold_star(k):
    out = line(16.4, 38, 30, 110, "#17181a", 2.2) + line(16.4, 38, 30, 110, "#b9bcc0", .7) + circle(16, 37, 1.7, "#17181a")
    out += g(ins.wave(0, 0, 66, 40, .13, 0, .9, "#c8203c", WHITE, "#2f78b4", .44, True, .1), 18.6, 37, rotate=9) + ins.facet_star(38, 56, 12.4, "#cdb45a", "#6a5410", "#f3e6a0")
    k.over(lab(150, 136.6, "GOLD STAR FAMILY", 13, INK, 122, OLDSERIF, "700"), ins.facet_star(78, 133, 8, "#cdb45a", "#6a5410", "#f3e6a0"), ins.facet_star(222, 133, 8, "#cdb45a", "#6a5410", "#f3e6a0"))
    return out


org("Marine Corps Reserve", "MR", "USMC RESERVE", 143, lambda: mono(ins.egA(0, 0, 1), cut=.72), (83, 77, .6), "F")


def _naval_reserve():
    out = clubs.rope_ring(28.6, BUFF, INK, 2.2, 60) + circle(0, 0, 26.6, BUFF, stroke=INK, sw=.7) + circle(0, 0, 19, BUFF, stroke=INK, sw=.9)
    out += ins.arc_text("U.S. NAVAL RESERVE", 21, 0, 4.6, INK, span=196, family=SANS, weight="700") + "".join(star(*pol(22.8, a), 1.1, INK) for a in (-140, 140, 180, 160, -160))
    out += path("M-19 0L0 -7L19 0L0 7Z", BUFF, stroke=INK, sw=1) + lab(0, 1.8, "READINESS", 4.6, INK, 24, SANS, "800")
    out += path("M-9 -10L4 -13.6L6 -11.6L10 -12L4 -9.6L-3 -9L-6 -7.6L-5 -9.4Z", INK) + path("M-9 13H8L10 10H-7ZM-4 10V7.6H2V10M-1 7.6V5.6", INK, stroke=INK, sw=.7)
    return out


org("Navy Reserve", "NR", "USN RESERVE", 129, lambda: _naval_reserve(), (83, 77, 1.13), "F")


def _name_tag(design, chars, body, w, font=None, dash=True, size=17.4, xs=None, prefix=None):
    """A plate with no picture: the letters run straight into the number, New Jersey's outline between."""
    @drawn(NJ, design)
    def paint(k):
        sheet(k)
        name(k)
        num = digits(k)
        a, b = chars
        (x0, x1), (x2, x3) = xs or ((20.4, 92), (136.4, 279.6))
        big(k, a, x0, x1)
        big(k, "".join(num[i] for i in range(b)), x2, x3)
        if dash:
            k.add(outline((x1 + x2) / 2, 75, 38 if dash is True else dash))
        tag(k, body, w, size, 139, family=font or SANS, weight="800" if font else "700")
    return paint


_name_tag("Disabled Veteran", ("DV", 4), "DISABLED VET", 133)


@drawn(NJ, "National Guard")
def guard(k):
    sheet(k)
    name(k)
    n = digits(k)
    small(k, "NG", 20.4)
    big(k, n[0], 48, 82)
    big(k, n[1:], 174, 279.6)
    k.add(g(mono(ins.minuteman("#fdf0a0", INK, "#fdf0a0", "#4a4638")), 126, 78, .62))
    tag(k, "ARMY GUARD", 123, 17.4)


org("Combat Infantryman Badge", "CI", "Combat Veteran", 139,
    lambda: g(mono(ok_art.cib("#ffffff", "#e9e2b8", INK)), 0, 0, 1) + lab(0, -17.6, "Combat", 8, INK, 27, SANS, "800") + lab(0, 22.6, "Infantry Badge", 8, INK, 53, SANS, "800"), (55, 76, 1.08))


@drawn(NJ, "Congressional Medal of Honor")
def cmh(k):
    r = "#d0142f"
    stars = "".join(star(x, y, 8.6, WHITE, .4) for x, y in ((21, 19), (41, 36), (73, 36), (217, 36), (250, 36), (271, 19), (15, 133), (55, 122), (90, 134), (146, 135), (204, 134), (236, 122), (272, 134)))
    sheet(k, stars, "#6cc8f2")
    k.over(lab(149, 26, "NEW JERSEY", 19, r, 150, SANS, "800"))
    n = digits(k, 3)
    big(k, n, 17, 108, r)
    big(k, "CMH", 184, 278, r)
    gold, dk, lt = "#d9b04a", "#6a4a10", "#f6e3a0"
    m = g(ins.eagle_up(gold, dk, lt, lt, shield=False), 0, -36, .5) + rect(-18, -25, 36, 9, gold, 1, stroke=dk, sw=.8) + lab(0, -18, "VALOR", 6.4, dk, 21, SANS, "800")
    m += clubs.laurel_arc(22, "#3f8a4a", None, 178, 12, 10, 3.2, 6.6) + clubs.laurel_arc(22, "#3f8a4a", None, -178, -12, 10, 3.2, 6.6)
    m += star(0, 0, 30, gold, .4, 90, stroke=dk, sw=1) + ins.facet_star(0, 0, 26, gold, dk, lt, .4, 90) + circle(0, 0, 9.6, gold, stroke=dk, sw=.8) + g(medals._bust(0, 1, lt, dk) if hasattr(medals, "_bust") else ins._bust(0, 1, lt, dk), 0, 0, 1)
    k.add(g(m, 146, 88, .92))


org("Navy Cross", "NC", "NAVY CROSS", 118, lambda: mono(ins.medal("navy_cross", 0, -40, 1.24)).replace(BUFF, "#c9c9c4"), (53, 78, 1.0))


@drawn(NJ, "Prisoner of War")
def pow_(k):
    sheet(k)
    name(k)
    s = circle(0, 0, 30, BUFF, stroke=INK, sw=1.6) + circle(0, 0, 21, BUFF, stroke=INK, sw=1) + outline(0, 0, 35) + ins.arc_text("AMERICAN EX-PRISONER OF WAR", 23, 0, 5, INK, span=300, family="'Arial Narrow',Arial,sans-serif", weight="700")
    k.add(g(s, 54, 77.6, 1.12))
    big(k, "P" + digits(k), 101.6, 279.6)
    tag(k, "P.O.W.", 55, 17.4)


org("Silver Star", "SS", "SILVER STAR", 118, lambda: medals.medal("silver_star", 0, -40, 1.24), (48, 77, 1.0), "R", family=OLDSERIF, size=16)


# ------------------------------------------------------------------ volunteers

@drawn(NJ, "Volunteer Firefighter")
def volunteer(k):
    sheet(k)
    name(k)
    n = digits(k)
    big(k, n[:2], 20.4, 90)
    big(k, n[2:], 211, 280)
    c = path("M-33 -33L33 33M33 -33L-33 33", "none", stroke=INK, sw=4.4) + path("M-33 -33L33 33M33 -33L-33 33", "none", stroke=BUFF, sw=1.8)
    c += path("M-33 -33C-12 -22 12 -22 33 -33C22 -12 22 12 33 33C12 22 -12 22 -33 33C-22 12 -22 -12 -33 -33Z", "none", stroke=INK, sw=1.8, join="round") + rect(-33, -33, 66, 66, "none", stroke=INK, sw=1.7) + circle(0, 0, 21, BUFF, stroke=INK, sw=1.8)
    k.add(g(c + lab(-5.6, 2, "F", 20, INK, None, SANS, "600") + lab(6.4, 14, "D", 20, INK, None, SANS, "600"), 150, 77.6))
    tag(k, "FIREFIGHTER", 116, 17.4)


@drawn(NJ, "First Aider")
def first_aid(k):
    sheet(k)
    name(k)
    k.add(path("M44 44H66V67H89V89H66V112H44V89H21V67H44Z", INK))
    big(k, "F" + digits(k), 101.6, 279.6)
    tag(k, "FIRST AIDER", 112, 17.4)


def _star_of_life():
    arm = rect(-8.4, -33, 16.8, 66, INK)
    out = arm + g(arm, rotate=60) + g(arm, rotate=-60)
    return out + rect(-1.2, -29, 2.4, 58, BUFF) + pen("6,-22 1,-27 -5,-21 0,-15 6,-9 0,-3 -5,3 0,9 4,14 0,19", BUFF, 2)


org("Emergency Medical Technician", "EM", "E  M  T  -  A", 77, lambda: _star_of_life(), (54, 78, 1.0))


@drawn(NJ, "Amateur Radio")
def radio(k):
    sheet(k)
    name(k)
    big(k, "W2" + "".join(dies.letters(k.slug, 3)), 42, 258)
    tag(k, "AMATEUR RADIO", 148, 17.4)


# ------------------------------------------------------------------ professions and the press

@drawn(NJ, "Chiropractor")
def chiropractor(k):
    sheet(k)
    name(k)
    big(k, "1DC", 20.4, 142)
    big(k, digits(k, 3), 168, 279.6)
    tag(k, "CHIROPRACTOR", 146, 17.4)


_name_tag("Dentist (DDS)", ("DDS", 3), "DENTIST", 77, dash=False, xs=((20.4, 130), (170, 279.6)))
_name_tag("Dentist (DMD)", ("DMD", 3), "DENTIST", 77, dash=False, xs=((20.4, 130), (170, 279.6)))
_name_tag("Physician (MD)", ("MD", 4), "PHYSICIAN", 97)
_name_tag("Physician (DO)", ("DO", 4), "PHYSICIAN", 97)
_name_tag("Podiatrist", ("DPM", 3), "PODIATRIST", 108, xs=((20.4, 128), (172, 279.6)))


def _step(k, body, x, fill=INK):
    """Three smaller dies stepping down to the right."""
    for i, ch in enumerate(body):
        k.over(dies.run(ch, x + i * 34.6, 42.6 + i * 11.4, 27, 46, 7, 27, fill))


@drawn(NJ, "New Jersey Press")
def nj_press(k):
    sheet(k)
    name(k)
    _step(k, "NJP", 21)
    big(k, digits(k, 3), 172, 279.6)
    k.add(outline(148, 77, 36))
    tag(k, "Garden State", 149, 18, family=GOTHIC, weight="800")


@drawn(NJ, "New York Press")
def ny_press(k):
    sheet(k)
    name(k)
    big(k, digits(k), 20.4, 160)
    _step(k, "NYP", 180)
    tag(k, "Garden State", 149, 18, family=GOTHIC, weight="800")
