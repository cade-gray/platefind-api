"""Wyoming's plates, drawn against the 2025 series images the University of
Wyoming publishes for its parking office (uwyo.edu, Dec 2026); references are in
reference-images/wyoming/. Most put an emblem at the left of the navy buffalo
sheet: a bucking horse, two stacked letters and four numbers."""

import math

from fitted import fit
from greatlakes import INK, WHITE, WIDE, flag_stripes, rows, seal, spread
from insignia import arc_text, pow_mia, wave
from kit import BRUSH, SANS, SLAB, circle, drawn, ellipse, g, line, path, rect, star
from lettering import lab
from newengland import put, stack

NAVY, RED, GREY = "#14284f", "#c8213f", "#a3a7ab"
VET = "TRAVELWYOMING.COM"


def wy(design):
    return drawn("Wyoming", design)


def bucker(c):
    """A generic rider, hat on and one arm up, on a horse bucking head down to the
    right; 58 wide and 88 tall from the top left. Not the state's trademark."""
    o = path("M8 46C9 38 17 34 26 35C32 36 36 38 41 40C49 44 55 52 56 62C57 68 57 74 55 80L50 84L46 80L47 72C46 67 44 64 41 63C40 70 40 76 42 84L36 87L34 84L35 66C30 65 25 62 22 59C19 62 17 65 16 67L22 73L29 84L24 87L16 77L9 69L11 60C7 56 7 51 8 46Z", c)
    o += path("M10 42C4 38 2 30 5 25C8 21 13 24 13 29L17 38Z", c) + path("M4 28C1 34 2 42 0 48C6 45 8 40 8 35Z", c)          # tail
    o += path("M24 37C23 30 24 24 26 19L34 18C38 22 39 28 39 33L44 40L38 45L33 36L34 46L30 56L25 54L27 44Z", c)                 # rider
    o += circle(32.4, 13.6, 4.4, c) + path("M24.6 11.4C28 11 28 6 31 6C34 5.6 36 6 36.6 9.4C39 10 41 9.6 42.4 9C40.4 13 28 14.6 24.6 11.4Z", c)  # hat
    return o + path("M27 21L18 15L19 4", "none", stroke=c, sw=3.6, cap="round", join="round") + path("M40 41L46 38L50 48", "none", stroke=c, sw=1)


def horse(cx, cy, h, c=WHITE):
    return put(bucker(c), (0, 0, 58, 88), cx, cy, h=h)


def head(k, fill=WHITE, edge=NAVY, y=24, w=146, size=25, sw=5):
    k.over(lab(151, y, "WYOMING", size, fill, w, SLAB, "900", stroke=edge, sw=sw))


def decal(k, fill=WHITE, ink=NAVY):
    k.over(rect(5, 5, 30, 15, fill, stroke="#8f959d", sw=.4), rows(20, ("VALIDATION", 11, 5, 26), ("DECAL HERE", 17, 5, 26), fill=ink))


def sheet(k, foot, letters, art="", num=None, foot_c=NAVY, horse_x=92):
    """The navy buffalo sheet, framed in white and red."""
    k.face = RED
    k.add(rect(7, 10, 286, 131, WHITE, rx=2), rect(10.5, 13.5, 279, 124, NAVY))
    seal_ = circle(0, 0, 25, "none", stroke="#6f757c", sw=1.4) + circle(0, 0, 17, "none", stroke="#6f757c", sw=1) + arc_text("GREAT SEAL OF THE STATE OF WYOMING", 18.6, 0, 5, "#6f757c", span=320, family=SANS) + path("M-9 10V-8H9V10M-12 11H12M0 -13V8", "none", stroke="#6f757c", sw=1.6)
    k.add(path("M118 60C120 44 134 32 154 30C176 28 190 34 206 41C222 38 238 42 252 44L262 42L268 50C280 56 286 66 284 78C282 92 274 100 266 98L258 92C252 100 244 104 238 104L236 128H226L222 106C206 110 190 108 176 104L166 112L168 130H156L152 112C146 122 142 128 142 134H132L134 104C122 96 114 78 118 60Z", GREY), g(seal_, 143, 60))
    k.add(art, horse(horse_x, 73, 84))
    k.over(rect(64, 132, 178, 14, WHITE, rx=3), lab(153, 142, foot, 9.4 if foot != VET else 8.6, foot_c, 162 if len(foot) > 30 or foot in (VET, "EMERGENCY MEDICAL TECH", "EASTERN SHOSHONE TRIBE", "NORTHERN ARAPAHO TRIBE") else None, WIDE, "900"))
    k.over(rect(245, 131, 52, 15, NAVY, rx=4), lab(270, 143, "That’sWY", 13, WHITE, 48, BRUSH, "700", rotate=-3))
    if letters:
        stack(k, letters, 135, 38, 108, 18, 5, WHITE, .88)
        spread(k, num or k.number(4), 150, 281, 38, 71, 9.4, WHITE, .84)
    head(k)
    decal(k)


def folds():
    """The flag corner of the service plates: stars above, stripes below."""
    dots = "".join(star(x, y, 2.6, WHITE, opacity=o) for x, y, o in ((44, 22, 1), (54, 28, 1), (66, 24, .8), (62, 38, .8), (78, 33, .5), (86, 26, .5), (18, 28, 1), (60, 50, .5), (92, 38, .35), (74, 46, .4)))
    bars = "".join(path(f"M11 {88 + i * 17}L{29 + i * 13} 137H{40 + i * 13}L11 {96 + i * 17}Z", c) for i, c in ((0, WHITE), (1, RED), (2, WHITE)))
    return dots + path("M11 96L52 137H11Z", WHITE) + path("M11 102L46 137H36L11 112ZM11 119L29 137H20L11 128Z", RED)


def service(design, letters, art, foot):
    @wy(design)
    def paint(k):
        sheet(k, foot, letters, folds() + (art(k) if callable(art) else art))
    return paint


def veteran(design, letters, kind, body=None):
    art = path("M38 20L48 44L74 44L55 62L64 92L38 76L10 90L18 60L11 50V40H28Z", WHITE) + (body or circle(38, 71, 26.6, "#d8b24a") + seal(kind, 38, 71, 25.6))
    service(design, letters, art + rect(12, 99, 54, 16, WHITE, rx=1) + lab(39, 109, "VETERAN", 11, INK, 48, WIDE, "900") + lab(39, 113.4, "PROUD TO HAVE SERVED", 3.4, "#5a5f66", 42), VET)


veteran("Veterans", "AR", "army")
veteran("Air Force Veteran", "AF", "air")
veteran("Coast Guard Veteran", "CG", "coast", fit("medals.coast_ring", 38, 70, h=56))
veteran("Marine Corps Veteran", "MC", "marine")
veteran("Merchant Marine Veteran", "MM", "merchant")
veteran("Navy Veteran", "NA", "navy")
veteran("Space Force Veteran", "SF", "space")

service("National Guard", "NG", g(flag_stripes(0, 0, 36, 32), 6, 60, rotate=-14) + path("M42 50L70 58L58 92L34 84Z", "#1f4a9c", stroke=RED, sw=2.6) + path("M48 64C54 60 62 66 62 72L56 78L48 74Z", WHITE) + fit("honors.minuteman", 37, 68, h=46) +
        lab(37, 103, "ARMY  AIR", 11, RED, 62, WIDE, "900", stroke=WHITE, sw=2.4) + star(38, 99, 5, NAVY, stroke=WHITE, sw=1), "NATIONAL GUARD")
service("Purple Heart", "PH", fit("insignia._m_purple", 38, 88, h=52) + rect(24, 38, 28, 26, "#5b2f8c", stroke="#d9c7ef", sw=1.6) + path("M29 38V64M47 38V64", "none", stroke="#8a62b8", sw=1.6) + rect(12, 116, 54, 9, NAVY) + lab(39, 123, "PURPLE HEART", 7.4, WHITE, 50, WIDE, "900"), "COMBAT WOUNDED")
service("Prisoner of War", "PW", path("M10 40H66V88L38 112L10 88Z", RED, stroke=WHITE, sw=2) + path("M14 44H62V86L38 106L14 86Z", "#1f3f8c") + pow_mia(17, 47, .76), "PRISONER OF WAR")
service("Gold Star Family", "GS", arc_text("REMEMBER", 33, 0, 11, WHITE, span=104, family=SANS, weight="900", cx=38, cy=76) + star(38, 78, 28, "#c89a3c", stroke="#f0dc9a", sw=1.6) +
        "".join(path(f"M38 78L{38 + 28 * math.sin(a):.1f} {78 - 28 * math.cos(a):.1f}L{38 + 11 * math.sin(a + .628):.1f} {78 - 11 * math.cos(a + .628):.1f}Z", "#8a641c", opacity=.7) for a in (math.radians(72 * i) for i in range(5))) +
        lab(39, 111, "THE FALLEN", 9.6, INK, 56, SANS, "900", stroke=WHITE, sw=2.6), "GOLD STAR FAMILY")


def plain(design, letters, art, foot, **kw):
    @wy(design)
    def paint(k):
        sheet(k, foot, letters, art(k) if callable(art) else art, **kw)
    return paint


plain("Firefighter", "FF", fit("badges.fire_cross", 38, 73, h=62, fill=RED, edge="#f2d36b", centre="#f2d36b", letter="", ring="#8f1428", arms=(("F", -23, 4), ("D", 23, 4))) +
      fit("badges.fire_helmet", 38, 72, h=17, fill="#c8213f", c="#f2d36b", n="") + rows(38, ("FIRE FIGHTER", 53, 5.6, 27), ("DEPARTMENT", 98, 5, 25), fill="#f2d36b"), "FIRE FIGHTER")
plain("EMT", "ET", fit("motifs.star_of_life", 36, 70, h=54, blue="#4fb6e8") + lab(36, 109, "EMT", 11, WHITE, 34, WIDE, "900"), "EMERGENCY MEDICAL TECH")
plain("Disabled Veteran", "DV", g(wave(0, 0, 84, 38, .12, 0, .9), 44, 26, rotate=72), "DISABLED VETERAN")
plain("Donate Life", "DL", fit("clubs.donate_life", 35, 74, w=56) + rect(7, 46, 56, 56, "none", stroke=INK, sw=2.4), "BE AN ORGAN, EYE, AND TISSUE DONOR", foot_c="#1f9ad6")
plain("Tribal", "AA", circle(37, 72, 27, "#f3d62c", stroke="#a83a1c", sw=1) + arc_text("EASTERN SHOSHONE TRIBE", 20.4, 0, 6.4, "#8f1f1c", span=210, family=SANS, cx=37, cy=72) + arc_text("WIND RIVER RESERVATION", 20.4, 180, 6, "#8f1f1c", span=130, family=SANS, cx=37, cy=72, inside=True) +
      path("M28 60C30 54 44 54 46 60L50 58L48 68L45 78C42 84 32 84 29 78L26 68L24 58Z", "#c8482c", stroke="#6a1c14", sw=1) + path("M31 66H43M37 58V80M32 72L42 72", "none", stroke="#f3d62c", sw=1.4) + circle(33, 64, 1.4, INK) + circle(41, 64, 1.4, INK), "EASTERN SHOSHONE TRIBE")


def arapaho(k):
    feathers = "".join(g(path("M0 0C5 6 6 22 1 36C-4 24 -5 8 0 0Z", WHITE, stroke=INK, sw=.7) + path("M4 18C4 26 3 32 1 36C-2 31 -3 25 -3.6 18Z", c), x, y, rotate=r) for x, y, r, c in ((24, 68, 24, INK), (32, 80, 8, "#c8213f"), (44, 82, -12, INK), (20, 58, 34, INK)))
    disc = circle(38, 58, 25, WHITE, stroke=INK, sw=1.2) + "".join(path(f"M38 58L{38 + 25 * math.cos(math.radians(a - 9)):.1f} {58 + 25 * math.sin(math.radians(a - 9)):.1f}A25 25 0 0 1 {38 + 25 * math.cos(math.radians(a + 9)):.1f} {58 + 25 * math.sin(math.radians(a + 9)):.1f}Z", c) for a, c in ((0, "#2a7ac0"), (90, "#d8302c"), (180, "#e8c62c"), (270, "#2f8a45"))) + circle(38, 58, 20.6, WHITE)
    skull = path("M20 46C22 54 28 56 32 54L34 64L37 74H39L42 64L44 54C48 56 54 54 56 46C52 50 46 50 43 48C40 46 36 46 33 48C30 50 24 50 20 46Z", "#1c1a1c") + circle(35.4, 57, 1.5, WHITE) + circle(40.6, 57, 1.5, WHITE)
    return feathers + disc + skull


plain("Northern Arapaho Tribe", "AA", arapaho, "NORTHERN ARAPAHO TRIBE")


@wy("Amateur Radio")
def amateur(k):
    sheet(k, "AMATEUR RADIO TRUCK", None, horse_x=48)
    spread(k, "WY7KRB", 82, 281, 38, 71, 9.4, WHITE, .86)


# ------------------------------------------------------------------ plates with their own backgrounds

@wy("University of Wyoming Mountain Plate")
def uw(k):
    brown, gold = "#3d2620", "#f3b41b"
    k.face = "#f4f4f6"
    k.add(rect(5, 7, 290, 136, "none", rx=5, stroke=brown, sw=2.6), rect(66, 3, 168, 9, "#f4f4f6"))
    k.add(path("M6 128L24 108L36 116L52 92L66 108L82 96L102 118L122 100L140 116L168 94L184 110L206 74L226 104L244 92L262 112L278 100L294 118V141H6Z", gold))
    k.add(path("M52 92L46 106L54 102L58 110L66 108ZM82 96L76 108L86 106L94 114L98 114ZM168 94L160 108L170 104L176 112L184 110ZM206 74L196 96L206 90L212 102L220 98L226 104ZM244 92L238 106L248 102L254 110L262 112Z", "#f4f4f6"))
    k.over(rect(10, 11, 30, 14, brown), rows(25, ("VALIDATION", 17, 4.6, 25), ("DECAL HERE", 22.6, 4.6, 25), fill="#d9d2cf"))
    k.over(rows(150, ("UNIVERSITY OF", 14.6, 12, 132), ("WYOMING", 32, 20, 132), fill=brown, family=WIDE, weight="900"), horse(120, 78, 76, brown), lab(150, 136, "GO POKES", 13.4, brown, 100, WIDE, "900"))
    spread(k, k.number(1) + "B", 25, 88, 43, 62, 8.4, brown, .8)
    spread(k, k.number(4), 151, 277, 43, 62, 8.4, brown, .8)


@wy("Wildlife Conservation")
def wildlife(k):
    b = "#5a2f18"
    k.face = k.lin([(0, "#f3efe2"), (.45, "#e9e3cf"), (.62, "#c9c193"), (1, "#8f9a4c")])
    k.add(ellipse(230, 66, 90, 18, "#d8d2b0", opacity=.6), path("M0 118C60 108 180 112 300 104V150H0Z", "#8a8f48", opacity=.7))
    k.add(path("M4 150C2 122 14 108 18 96L16 78C10 74 10 66 16 64L22 66C26 58 40 58 44 64L52 62C56 66 52 72 48 74L46 92C46 100 60 116 66 150Z", "#c98d4e", stroke="#7a4a22", sw=1), path("M24 98C30 104 40 104 44 98L52 116C46 124 30 124 22 114ZM22 128C32 134 48 134 58 128L62 144C48 150 30 150 18 144Z", "#f4ecd9"))
    k.add(path("M20 66C12 50 6 40 12 26C14 34 18 40 22 42C22 50 24 58 27 64ZM42 64C46 54 54 46 50 28C46 36 44 40 40 44C38 52 36 58 36 63Z", "#2a2220"), path("M28 74L30 96C32 100 38 100 40 96L42 74C38 68 32 68 28 74Z", "#f1e4cb"), path("M29 90H41L38 99H32Z", "#2a2220"), circle(24, 76, 2.4, INK), circle(44, 76, 2.4, INK))
    k.add("".join(path(d, "#6b4a2c", stroke="#3f2a18", sw=.8) for d in ("M52 126L296 122V127L52 131Z", "M40 140L296 135V140L40 145Z", "M86 118L98 146H104L92 116ZM104 116L90 146H96L110 118Z", "M184 118H192V146H184Z", "M262 114L276 142H282L268 112ZM282 112L266 142H272L288 114Z")))
    k.add(horse(88, 70, 80, b))
    stack(k, "WC", 139, 32, 114, 20, 5.6, b, .86)
    spread(k, k.number(4), 160, 291, 38, 74, 9.4, b, .84)
    head(k, "#f0a01e", b, 26, 158, 27, 3)
    decal(k, b, "#f3efe2")
    k.over(lab(150, 140, "WILDLIFE CONSERVATION", 12.6, "#f0a01e", 176, SLAB, "900", stroke=b, sw=2.6))


@wy("Rodeo")
def rodeo(k):
    k.face = "#c9cacb"
    k.add(rect(0, 0, 300, 58, "#e6e7e8"), path("M0 58C60 50 120 56 180 50C230 48 270 52 300 50V66H0Z", "#a9abad"), rect(0, 62, 300, 88, k.lin([(0, "#b9bbbd"), (.5, "#cfd0d1"), (1, "#bfc1c3")])), "".join(ellipse(x, y, w, 1.6, "#8f9193", opacity=.6) for x, y, w in ((30, 80, 16), (74, 118, 26), (180, 126, 40), (250, 90, 26), (120, 78, 20), (40, 104, 18))))
    k.add(rect(4, 3, 292, 144, "none", rx=8, stroke=INK, sw=1.2))
    # a saddle bronc, head down and back arched, and its rider
    k.add(path("M16 78C17 66 30 60 44 64C54 64 64 68 72 80C78 84 84 90 82 96L74 110L69 108L73 98C67 98 64 94 62 90L68 104L74 118L68 119L58 102C54 96 50 94 46 94L38 93L42 106L50 118L44 119L34 106L30 94L28 106L38 114L35 117L22 108L21 94C16 90 15 84 16 78Z", "#2a2b2d"),
          path("M17 72C11 76 9 86 12 98L17 90L18 78Z", "#17181a"), path("M80 88L88 86L82 92Z", "#2a2b2d"))
    k.add(path("M32 62C31 52 30 44 34 38C38 34 44 35 46 38L50 50L60 58L57 62L46 56L46 62L56 66L58 80L52 82L48 72L36 70Z", "#46484b"), circle(42, 31, 4.8, "#8d8f92"), path("M37 32C36 26 42 24 46 27L47 30C44 29 41 29 40 34Z", "#1c1d1f"), path("M44 60C50 56 58 60 60 66L56 74L48 72Z", "#e4e5e6"), path("M62 70C68 76 72 84 72 92", "none", stroke="#8d8f92", sw=.9))
    k.over(lab(151, 25, "WYOMING", 22, INK, 132, "'Playbill','Rockwell Extra Bold',Rockwell,Georgia,serif", "900"), horse(24, 126, 24, INK), horse(268, 126, 24, INK))
    stack(k, "WR", 91, 42, 108, 16, 5, INK, .84)
    spread(k, k.number(5), 108, 282, 38, 70, 9.4, INK, .82)
    k.over(lab(148, 129, "RODEO", 16, INK, 88, SLAB, "900"), lab(148, 140, "THE OFFICIAL SPORT OF WYOMING", 9, INK, 156, SLAB, "700"))


@wy("Search and Rescue")
def rescue(k):
    b, r = "#2b2fa0", "#c81f2c"
    k.face = k.lin([(0, "#2f8fd0"), (.18, "#6fb6e2"), (.32, WHITE), (1, WHITE)])
    k.add("".join(ellipse(x, y, w, h, WHITE, opacity=.95) for x, y, w, h in ((14, 20, 22, 9), (40, 27, 26, 9), (90, 34, 40, 9), (180, 38, 60, 11), (260, 32, 40, 12), (284, 24, 26, 10), (20, 34, 40, 10))))
    k.add(path("M0 104L18 84L26 92L40 76L56 90L64 82L76 96L70 98L56 92L46 88L40 86L30 98L18 92L6 104Z", INK))
    k.add(path("M14 50C24 44 38 45 46 50L66 47L70 42L72 48L70 53L46 57C36 62 22 62 14 56Z", INK), line(4, 42, 64, 45, INK, 1.6), line(33, 43, 32, 48, INK, 2), path("M18 64H44M22 60V64M40 60V64", "none", stroke=INK, sw=1.4))
    k.add(rect(18, 108, 38, 9, r, rx=2), path("M36 108L39 100H52L55 108Z", r, stroke=INK, sw=.8), rect(16, 116, 40, 7, INK, rx=3.5), "".join(circle(x, 119.6, 1.8, "#c9cdd2") for x in (21, 28, 35, 42, 49)), rect(41, 102, 10, 5, "#cfe4ef"))
    k.add("".join(circle(x, y - 6, 1.6, INK) + line(x, y - 5, x, y, INK, 2) + line(x, y, x + 2, y + 5, INK, 1.4) for x, y in ((8, 98), (60, 104), (14, 100))))
    k.add(horse(96, 78, 82, b))
    stack(k, "RS", 141, 36, 112, 17, 5, b, .86)
    spread(k, k.number(4), 158, 291, 36, 76, 9.4, b, .84)
    k.over(lab(150, 26, "WYOMING", 24, INK, 158, WIDE, "900", stroke=WHITE, sw=1.6), lab(149, 137, "SEARCH AND RESCUE", 14.4, r, 164, WIDE, "900"))
