"""Arizona's veteran, military, police, fire and tribal plates; the frame is in az.py."""

import math

import insignia as ins
from az import CON, ITAL, T, az, dusk, paint, plate
from clubs import fire_union
from fitted import fit
from greatlakes import INK, WHITE, ring
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab

NAVY, RED = "#1c2a5c", "#c8202f"

# ------------------------------------------------------------------ veterans


def bars(x0, x1, y=117, h=6, navy=NAVY):
    return "".join(rect(a, y + i * 7, b - a, h, c) for a, b in ((3, x0), (x1, 297)) for i, c in enumerate((RED, navy)))


def veteran(design, art, ink=NAVY, title="VETERAN", bolts=False, wide=False, yr=None, **num):
    rows = T(title, 17.6 if title == "VETERAN" else 14, 166 if title == "VETERAN" else 141, fill=RED, y=131 if title == "VETERAN" else 130, weight="800" if title == "VETERAN" else "700")
    a, b = (65, 235) if title == "VETERAN" else (73, 226)
    return plate(design, "#fefefe", bars(a, b, navy=ink) + art, dict(fill=ink, w=148, size=20, y=24.6), rows, yr=yr or dict(c=ink), num=dict(dict(fill=ink, x0=84, x1=288, y=40, h=64), **num), bolts=bolts)


veteran("Veteran's", line(5, 44, 22, 108, "#e0c42c", 2.4) + g(ins.wave(0, 0, 62, 48, amp=.1, phase=.4), 8, 46, rotate=9), "#1c2f6c", bolts=True)
SEALS = {"Air Force": ("air", "#1f1a3a"), "Army": ("army_mark", "#1f1a3a"), "Marine": ("marine", "#1c2f4c"), "Navy": ("navy", "#231a3a")}
for word_, (kind_, ink_) in SEALS.items():
    veteran(f"Veteran {word_}", ins.seal(kind_, 39, 72, 35), ink_)
    veteran(f"Women Veterans {word_}", ins.seal(kind_, 39, 72, 35), ink_, "WOMAN VETERAN")
for title_, pre_ in (("VETERAN", "Veteran"), ("WOMAN VETERAN", "Women Veterans")):
    veteran(f"{pre_} Coast Guard", fit("medals.coast_ring", 39, 70, h=82, c="#4a78b0"), "#1f1a3a", title_)


def talker():
    o = "#c8622c"
    t = circle(0, 0, 33, "#2a5a5e", stroke=INK, sw=2) + path("M-32 6C-10 0 12 10 32 2A33 33 0 0 1 -32 6Z", "#a84a24") + path("M-20 28C-22 10 -14 0 -6 -4L10 0C16 8 14 20 18 26Z", "#3f9ac0", stroke=INK, sw=1.4) + circle(-1, -13, 8.6, o, stroke=INK, sw=1.2) + path("M-11 -14C-12 -26 10 -28 9 -13L6 -16H-8Z", "#6fc0d8", stroke=INK, sw=1.4) + path("M-12 -12C-18 -4 -18 6 -12 8M8 -6L18 -2L14 10L2 4", "none", stroke=INK, sw=2.6) + path("M4 -12L14 -10L12 -2L4 -4Z", "#2a2a2c") + path("M14 -12L24 -26", "none", stroke=INK, sw=1.2) + path("M-22 2L-14 -2L-12 14L-20 16Z", "#8a7a4a", stroke=INK, sw=1.2)
    return t + ins.arc_text("UNITED STATES", 25, 0, 7, WHITE, span=128, family=SANS) + ins.arc_text("CODE TALKERS", 25, 180, 7, WHITE, span=118, inside=True, family=SANS)


veteran("Veteran Code Talker", g(talker(), 41, 72, 1.0), "#141a4c")
veteran("Women Veterans", g(path("M-7 -26C-11 -24 -13 -20 -13 -12L-11 8H11L13 -12C13 -20 11 -24 7 -26L3 -28H-3Z", "#3f4045", stroke=INK, sw=.9) + path("M-11 8H11L10 27H-10Z", "#4a4b50", stroke=INK, sw=.9) + path("M-5 27L-4 46M5 27L4 46", "none", stroke="#c8b8ac", sw=3.4) + path("M-9 48H-2V44H-6ZM9 48H2V44H6Z", INK) + path("M-10 -23L-21 -30L-6 -41", "none", stroke="#3f4045", sw=4.4, cap="round", join="round") + ellipse(0, -36, 5.4, 6.6, "#e4d0c0") + path("M-7 -36C-8 -46 7 -46 7 -36L5 -40H-5Z", "#2a2220") + path("M-7 -42L6 -48L8 -43L-6 -39Z", "#3f4045", stroke=INK, sw=.7) + path("M11 -22L17 -4L14 8", "none", stroke="#3f4045", sw=4.4, cap="round", join="round") + path("M0 -26L-3 -20L0 -8L3 -20ZM0 -8V6M-6 -14H-2M2 -14H6", "none", stroke="#d8d8dc", sw=.9) + path("M10 47C20 45 24 40 30 42M14 49C22 48 26 45 32 47", "none", stroke="#b8b8bc", sw=1.4), 32, 66, 1.0), "#1c2f6c", "WOMEN VETERANS", True, yr=dict(c=RED))
plate("Veterans of Foreign Wars", "#fefefe", fit("clubs.vfw", 41, 72, h=72, gold="#d8964a", red="#b86a3a", dk="#4a1a1c"), dict(fill=INK, w=148, size=17, y=26), T("VETERANS OF FOREIGN WARS", 12.6, 216, fill=INK, y=128), yr=dict(c=INK), num=dict(fill=INK, x0=86, y=38, h=62))
plate("Veterans of Foreign Wars Auxiliary Arizona", "#fefefe", "".join(line(41 - 30 * a, 73 - 30, 41 + 30 * a, 73 + 30, "#d8b46a", 2.4) for a in (-1, 1)) + "".join(circle(x, y, 5, "none", stroke="#d8b46a", sw=1.6) for x, y in ((12, 46), (70, 46), (12, 100), (70, 100))) + fit("clubs.vfw", 41, 73, h=66, gold="#c8302c", red="#a8202a", dk="#3a0f14") + lab(41, 92, "AUXILIARY", 6, "#f0d08a", 32, SANS, "800", stroke="#1c1a2a", sw=2), dict(fill="#c8302c", w=148, size=16, y=27, weight="800"), T("VFW  AUXILIARY", 12, 142, fill="#c8302c", y=134), yr=dict(c="#d8706a"), num=dict(fill="#a8202a", x0=88, y=40, h=62))

# ------------------------------------------------------------------ the services

plate("U.S. Army", "#211f20", rect(2.4, 2.4, 295.2, 145.2, "none", stroke="#f8c81c", sw=2.4, rx=9) + rect(9, 37, 58, 56, "none", stroke="#f8c81c", sw=2, rx=4) + star(38, 67, 25, "#f8c81c", .4) + star(38, 67, 20.6, "#211f20", .4) + star(38, 67, 16.6, WHITE, .4) + rect(9, 99, 58, 17, "none", stroke="#f8c81c", sw=2, rx=4) + lab(38, 111.6, "U.S.ARMY", 11, WHITE, 47, SANS, "800"), dict(fill="#f8c81c", w=156, size=27, y=30, weight="400"), [T("1775", 19, 43, fill="#f8c81c", y=143, family=ITAL, weight="400", x=150), T("★", 10, 10, fill="#f8c81c", y=140, x=116), T("★", 10, 10, fill="#f8c81c", y=140, x=184)], num=dict(fill="#f8c81c", x0=86, y=44, h=64))
plate("U.S. Marine Corps", "#fefefe", rect(2, 2, 296, 146, "none", stroke="#8a8a8c", sw=.8, rx=9) + ins.seal("marine", 40, 72, 32), dict(fill="#a8242c", w=134, size=20, y=25), T("MARINE CORPS", 24, 164, fill="#a8242c", y=139, weight="800", x=150, family=SANS), yr=dict(c="#a8242c"), num=dict(fill="#a8242c", x0=82, y=40, h=64), bolts=True)
plate("National Guard", "#231f1c", "".join(path(f"M44 34L{44 + 110 * math.cos(math.radians(a)):.0f} {34 + 110 * math.sin(math.radians(a)):.0f}L{44 + 110 * math.cos(math.radians(a + 9)):.0f} {34 + 110 * math.sin(math.radians(a + 9)):.0f}Z", "#4a4643", .7) for a in range(180, 360, 18)) + star(43, 32, 28, "#c8703a", .4) + star(43, 32, 28, "none", .4, stroke="#f0a86a", sw=1) + fit("honors.minuteman", 38, 72, h=78, hat="#3a3c40", skin="#b8babe", coat="#8a8c90", vest="#c4c6ca", legs="#6a6c70"), dict(w=137, size=23, y=30, x=151), T("ALWAYS READY, ALWAYS THERE", 11.4, 155, y=138, family=CON), num=dict(x0=84, y=42, h=64))


def luke(k):
    k.add("".join(ellipse(130 + (i * 61) % 170, 40 + (i * 29) % 60, 40, 14, c, .3) for i, c in enumerate(["#8a94b4", "#6a749c", "#b4bcd4"] * 6)))
    jet = "M0 -46C4 -38 6 -30 7 -20L12 -12L13 -2L34 14L34 22L13 18L12 28L22 36V42L9 40L6 46H-6L-9 40L-22 42V36L-12 28L-13 18L-34 22V14L-13 -2L-12 -12L-7 -20C-6 -30 -4 -38 0 -46Z"
    k.add(g(path(jet, "#6a707c", stroke="#23262e", sw=1.4, join="round") + path("M0 -46C-4 -38 -6 -30 -7 -20L-12 -12L-13 -2L-34 14V22L-13 18L-12 28L-22 36V42L-9 40L-6 46H0Z", "#4a505c") + path("M0 -34C3 -28 4 -22 3 -14H-3C-4 -22 -3 -28 0 -34Z", "#1f2a44", stroke="#c4a86a", sw=1) + path("M-9 0L-13 16M9 0L13 16M-5 -4V34M5 -4V34M10 26L16 38M-10 26L-16 38", "none", stroke="#8f96a4", sw=1) + path("M-7 -14L-14 -4M7 -14L14 -4", "none", stroke="#23262e", sw=1.6), 42, 72, 1.05, .92, rotate=128), ring(29, 24, 17, "#e4e8f0", "#cfd6e4", "#3a4a74", "FIGHTER COUNTRY", "FOUNDATION", inner=10.6, size=3.8, rim="#3a4a74", spans=(190, 120)), path("M20 26L38 20L34 26L24 28Z", "#5a6a94"))


plate("Luke Air Force Base", [(0, "#33426c"), (.4, "#5a688f"), (.7, "#4a5880"), (1, "#26325a")], luke, dict(w=112, size=20, y=28), T("THE SOUND OF FREEDOM", 10.4, 150, y=132, weight="600"), num=dict(x0=98, y=42, h=62), bolts=True)
plate("Military Support/Freedom", "#fdfdfd", lambda k: k.add(ins.wave(-16, -14, 340, 166, amp=.1, phase=2.8, cycles=.85, red="#eaa0a0", white="#fdfdfd", blue="#a9abb2", canton=.5, skew=-.12), rect(0, 0, 300, 150, k.lin([(0, "#fff", 0), (.7, "#e04a54", 0), (1, "#d8303c", .5)], 0, 0, 1, 0)), rect(0, 0, 14, 150, "#77797f", opacity=.35)), dict(fill="#1c3a7c", w=150, size=18, y=27, edge=WHITE, ew=2), T("FREEDOM", 19, 162, fill="#1c3a7c", y=140, weight="800", edge=WHITE, ew=2), yr=dict(c="#d85a64"), num=dict(fill="#1c3a7c", edge=WHITE, ew=1.8, x0=60, x1=282, y=42, h=64), bolts=True)

# ------------------------------------------------------------------ police and fire


@az("Firefighter")
def firefighter(k):
    cross = fire_union("#c8302c", "#2a1a1c", WHITE, ("A", "F", "", "I"), ink=INK, mid="F", rim=None, sw=1.2, ring_words="INTERNATIONAL ASSOCIATION FIRE FIGHTERS", ring_fill=WHITE, size=13, foot=("AFL-CIO", "CLC"))
    s = dusk(g(cross, 45, 72, 1.08), "PROFESSIONAL FIRE FIGHTERS", "#a8382a", 12.6, 216, 138)
    paint(k, s["face"], s["art"], s["hd"], s["yr"], s["ft"], dict(fill="#a8302a", x0=88, y=40, h=62), True)


@az("Fraternal Order of Police")
def fop(k):
    art = circle(41, 72, 31, "#c0a06a", stroke="#7a6034", sw=1) + circle(41, 72, 25.6, "#1f5a9c", stroke="#e8e0d0", sw=1) + star(41, 73, 23, "#1c3f7c", .46, stroke=WHITE, sw=1.4) + circle(41, 73, 9, WHITE) + star(41, 73, 7, "#1f5a9c", .42) + ins.arc_text("ACTIVE MEMBER", 26.4, 0, 5, "#2a2014", span=96, cx=41, cy=72, family=SANS) + ins.arc_text("FRATERNAL ORDER OF POLICE", 26.6, 180, 5, "#2a2014", span=170, inside=True, cx=41, cy=72, family=SANS)
    s = dusk(art, "FRATERNAL ORDER OF POLICE", "#1f5a9c", 12, 222, 130, weight="600")
    paint(k, s["face"], s["art"], s["hd"], s["yr"], s["ft"], dict(fill="#1f4a8c", x0=86, y=40, h=62), True)


def bw_flag(k):
    k.add("".join(rect(120 if y < 62 else 0, y, 180, 10, k.lin([(0, "#6a6a6c"), (1, "#3a3a3c")], 0, 0, 1, 0)) if y < 62 else rect(0, y, 300, 10, k.lin([(0, "#5f5f61"), (1, "#2a2a2c")], 0, 0, 1, 0)) for y in (16, 40, 88, 112)), rect(0, 0, 120, 62, "#1a1a1c"), "".join(star(8 + (i % 6) * 20 + (10 if (i // 6) % 2 else 0), 6 + (i // 6) * 11.6, 5, "#9a9a9c") for i in range(30)), rect(0, 65, 300, 5.4, "#1f6ac0"), rect(0, 70.4, 300, 5, "#d02c30"))
    k.add(g(path("M-10 -10L10 -10L14 -2L16 14L8 8L0 14L-8 8L-16 14L-14 -2Z", "#7a7c80", stroke="#3a3c40", sw=1) + path("M-9 -9H9V2C9 8 4 11 0 12C-4 11 -9 8 -9 2Z", "#c4c6ca", stroke="#3a3c40", sw=1) + lab(0, 1, "100", 8, INK, 14, SANS, "800") + lab(0, 6, "CLUB", 3.8, INK, 10), 279, 122, 1.0))


plate("First Responder", "#161617", bw_flag, dict(w=110, size=22, y=26, edge="#0a0a0b", ew=2), T("SUPPORTING PUBLIC SAFETY", 9.4, 115, y=135, style="italic", weight="600"), num=dict(edge="#0a0a0b", ew=1.8, x0=62, x1=282, y=42, h=62), bolts=True)


def torn_flag(k):
    gr, bl = "#5a5c60", "#24358c"
    for x0, x3, y, h, c, dip in ((140, 262, 30, 9, gr, 4), (132, 246, 57, 11, bl, 5), (46, 236, 83, 14, bl, -4), (28, 244, 112, 12, gr, -5)):
        w = x3 - x0
        k.add(path(f"M{x0} {y + 4}L{x0 + 8} {y - 2}C{x0 + w * .3:.0f} {y - 6 - dip} {x0 + w * .55:.0f} {y + 7} {x3} {y - 2}L{x3 - 10} {y + 4}L{x3 - 4} {y + 6}C{x0 + w * .55:.0f} {y + h + 8} {x0 + w * .3:.0f} {y + h - 8 - dip} {x0 + 4} {y + h + 2}L{x0 + 10} {y + h - 4}Z", c))
    k.add(path("M66 34C86 24 108 26 132 20L128 34L134 42L126 58C108 60 88 64 58 70L68 62L60 54L70 46Z", gr), "".join(star(78 + (i % 4) * 14, 38 + (i // 4) * 10 - (i % 4) * 2, 4.4, "#1c1b1c") for i in range(12)))
    k.add(path("M268 112H288V136H278L266 130L268 124L266 118Z", WHITE), circle(278, 122, 8, "#4a8ab8"), circle(278, 122, 5, "#1c3f7c"), path("M274 121H282L278 126Z", WHITE))


plate("Honoring Fallen Police Officers", "#1f1e1f", torn_flag, dict(w=150, size=24, y=31), T("HONORING FALLEN OFFICERS", 11.6, 155, y=137.6, family=CON, x=149, edge="#1f1e1f", ew=2), num=dict(edge="#141314", ew=2, x0=66, x1=286, y=42, h=62))

# ------------------------------------------------------------------ tribal nations


def maze(cx, cy, r):
    """A ring of stepped key pattern, as woven round the Gila River plate's seal."""
    o = circle(cx, cy, r, "#8a8886")
    for i in range(8):
        a = i * 45
        o += g(path(f"M-9 {-r + 3}H5V{-r + 11}H-3V{-r + 7}M9 {-r + 5}V{-r + 15}H-10", "none", stroke="#1d1a19", sw=2.2), cx, cy, rotate=a)
    return o


def small_seal(cx, cy, r, band, words, foot_, body, ink=INK, rim="#2a2018"):
    return ring(cx, cy, r, band, WHITE, ink, words, foot_, inner=r * .7, size=r * .17, rim=rim, spans=(200, 116), family=SANS) + body


plate("Gila River Indian Community", "#1d1a19", maze(33, 69, 37) + circle(33, 69, 24, "#1d1a19") + small_seal(33, 69, 23, "#f0b45c", "GILA RIVER INDIAN COMMUNITY", "ARIZONA", circle(33, 69, 15.6, "#8fc8e4") + path("M18 68L26 62L33 66L40 60L48 68Z", "#8a5a8c") + path("M17.6 68H48.4A15.6 15.6 0 0 1 17.6 68Z", "#d8a05a") + path("M20 76C28 70 36 80 46 74L42 81L26 81Z", "#3a8ab8") + path("M25 72V62M23 66V64M27 68V65", "none", stroke="#2f7a3a", sw=1.8, cap="round") + circle(40, 60, 2.4, "#f8d84a")), dict(w=136, size=22, y=29), T("GILA RIVER INDIAN COMMUNITY", 14.6, 155, y=135, family=CON), num=dict(x0=84, y=42, h=64))


def hualapai(k):
    k.add("".join(ellipse((i * 73) % 300, 26 + (i * 23) % 80, 70, 7, c, .3, rotate=-8) for i, c in enumerate(["#f8d0a0", "#b87a9c", "#f0a88a", "#8a7aa8"] * 6)), circle(60, 128, 36, k.rad([(0, "#fff0a8"), (1, "#fff0a8", 0)], .5, .5, .5)), path("M0 134C40 126 70 132 110 126L150 122L190 128L240 124L300 128V150H0Z", "#1c0f10"))
    k.add(small_seal(36, 70, 30, "#7fc8e4", "GREAT SEAL OF HUALAPAI TRIBE", "PEACH SPRINGS ARIZONA", circle(36, 70, 20.4, "#f8e8c8") + path("M20 72C20 58 28 52 36 50C44 52 52 58 52 72Z", "#f0a03a") + path("M28 72V60C28 54 34 52 34 58V72ZM38 72V58C38 52 44 54 44 60V72Z", "#1c1410") + path("M30 62L42 62L38 70H34Z", "#c8402c") + path("M17 74H55L50 84L36 90L22 84Z", "#1f7ab0") + path("M24 78H48M26 82H46", "none", stroke=WHITE, sw=1.2)))
    k.add(path("M258 118L266 114L270 122L276 124L282 116L284 108L288 110L287 134L276 142L262 136L264 128Z", "#f4f0ea"), lab(272, 138, "1883", 8.6, INK, 16, OLDSERIF, "700"))


plate("Hualapai Tribe", [(0, "#8a84ac"), (.4, "#b88a9c"), (.7, "#e09a6a"), (.86, "#f0b85a"), (1, "#5a2a1c")], hualapai, dict(w=134, size=23, y=28, weight="600"), num=dict(x0=82, edge="#4a2a3a", y=42, h=64))
plate("Navajo Nation", "#fefefe", rect(0, 113, 300, 37, "#e09a3a") + "".join(rect(0, y, 300, 1, WHITE, opacity=.7) for y in (118, 123, 140, 144)) + path("M8 113L14 104V84H40L42 104L50 113ZM18 84V80H22V84Z", "#c8762c") + path("M14 84H40V88H14ZM20 88V108M27 88V106M34 88V106", "none", stroke="#8a4a1c", sw=1.2) + path("M58 113L64 108V101L74 100V108L80 113Z", "#c8762c") + ring(32, 55, 22, "#e8d8a0", "#f8f4e4", INK, "GREAT SEAL OF THE", "NAVAJO NATION", inner=14, size=4, rim=INK, spans=(150, 120)) + "".join(poly([(32 + 22 * math.cos(math.radians(a - 4)), 55 + 22 * math.sin(math.radians(a - 4))), (32 + 26 * math.cos(math.radians(a)), 55 + 26 * math.sin(math.radians(a))), (32 + 22 * math.cos(math.radians(a + 4)), 55 + 22 * math.sin(math.radians(a + 4)))], INK) for a in range(0, 360, 12)) + circle(32, 55, 11, "#f8f4e4", stroke="#2f8ac8", sw=1.4) + circle(32, 55, 9, "none", stroke="#c8302c", sw=1.2) + path("M24 58L32 48L40 58Z", "#6a8a4a") + rect(27, 57, 10, 5, "#8a5a34"),
      dict(fill="#d8862c", w=150, size=19, y=25), T("NAVAJO NATION", 14.6, 153, fill=INK, y=136, x=150), yr=dict(c="#d8862c"), num=dict(fill="#6a3a14", x0=84, y=38, h=62), bolts=True)


def apache(k):
    k.add("".join(rect(x0, 44, 34, 2, "#8a5a2c") + "".join(path(f"M{x0 + 2 + i * 8} 46H{x0 + 8 + i * 8}L{x0 + 5 + i * 8} 60Z", "#d8702c", stroke="#7a3a1c", sw=.6) for i in range(4)) for x0 in (2, 262)))
    k.add(path("M12 60V76M20 60V92M28 60V74", "none", stroke="#3a2a22", sw=.9), path("M18 76C14 82 14 90 18 98C22 90 24 82 20 76Z", WHITE, stroke=INK, sw=1), path("M4 98C10 92 22 90 30 100L34 124H6Z", "#e8e0d4", stroke=INK, sw=1), "".join(path(f"M{6 + i * 4} {100 + i}L{8 + i * 4} 122M4 {104 + i * 4}H33", "none", stroke=INK, sw=.7) for i in range(6)), "".join(path(f"M{x} 138L{x - 3} 126M{x} 138L{x + 3} 125", "none", stroke="#4a4a3a", sw=1) for x in (6, 16, 26, 36, 44)))
    k.add(path("M262 72C262 60 290 58 292 72L294 104L288 112H266L260 104Z", "#2a2422"), path("M266 72C268 66 286 66 288 72C290 84 286 96 277 98C268 96 264 84 266 72Z", "#d8c0a8", stroke=INK, sw=.8), path("M264 72H290M264 75H290", "none", stroke="#c8402c", sw=1.6), path("M269 80L275 79M280 79L286 80M277 80L275 87H279M272 92H282M268 86L272 92M286 86L282 92", "none", stroke=INK, sw=1), "".join(path(f"M{x} 140L{x - 5} 124M{x} 140L{x + 1} 122M{x} 140L{x + 6} 126", "none", stroke="#4a4a3a", sw=1.2) for x in (258, 272, 286)), path("M250 140C262 134 282 134 296 140", "none", stroke="#4a4a3a", sw=1.6))


plate("San Carlos Apache Tribe", [(0, "#e0382c"), (.2, "#f8a02c"), (.38, "#f8dc3a"), (.62, "#fdfaf0"), (.8, "#d4e8f4"), (1, "#5fb4dc")], apache, dict(fill="#e0302c", w=172, size=20, y=28, edge=WHITE, ew=2.2, weight="800"), T("Home of the Apache", 14, 151, fill="#2a9ad0", y=125, x=147, family=OLDSERIF, style="italic", edge=WHITE, ew=2.4), yr=dict(c=WHITE), num=dict(fill="#8a2a1c", edge="#fdf6e0", x0=46, x1=256, y=42, h=58), bolts=True)


def mountain_apache(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#0f1a12"), (.2, "#0f3a1c"), (.28, "#0f9a3c"), (.42, "#2aa83a"), (.52, "#f8f01c"), (.72, "#f8ec1c"), (.9, "#fefef0"), (1, "#ffffff")])))
    k.add(circle(51, 78, 43, INK, stroke="#2f6a2c", sw=1), ins.arc_text("GREAT SEAL", 33, 0, 9, WHITE, span=106, cx=51, cy=78, family=SANS), ins.arc_text("WHITE MOUNTAIN APACHE TRIBE", 33, 180, 6.4, WHITE, span=190, inside=True, cx=51, cy=78, family=SANS), star(51, 41, 4, "#f8d02c", .4, points=4), star(51, 114, 4, "#2f9ad8", .4, points=4), star(14, 72, 4, WHITE, .4, points=4), star(88, 72, 4, "#2f8a3c", .4, points=4))
    k.add(circle(51, 78, 27, "#8fc4e4"), "".join(path(f"M{51 - r} 80A{r} {r} 0 0 1 {51 + r} 80", "none", stroke=c, sw=2.6) for r, c in ((25, "#c8302c"), (22.4, "#f8a02c"), (19.8, "#f8e02c"), (17.2, "#3a9a4a"), (14.6, "#4a4ac0"))), path("M26 82L36 72L44 78L54 68L66 78L77 84V90H26Z", "#8a7ab0"), path("M48 74L54 68L60 73L55 72Z", WHITE), path("M25 86H77A27 27 0 0 1 25 86Z", "#2f7a34"), path("M36 90L31 74L26 88Z", "#1c4a24"), path("M47 104C42 98 44 92 48 90V87H54V90C58 92 60 98 55 104Z", "#c8602c", stroke=INK, sw=.8), path("M34 92L40 98L37 99L42 104M68 92L62 98L65 99L60 104", "none", stroke="#f8d02c", sw=1.6))


plate("White Mountain Apache Tribe", "#f8f01c", mountain_apache, dict(w=154, size=24, y=27, family="'Bookman Old Style','Rockwell',Georgia,serif"), T("White Mountain Apache", 13, 163, fill=INK, y=138, family="'Bookman Old Style',Georgia,serif", x=151), yr=dict(c="#a8b0a8"), num=dict(fill="#0f2a14", edge="#f8f4a0", x0=100, x1=288, y=44, h=62), bolts=True)
