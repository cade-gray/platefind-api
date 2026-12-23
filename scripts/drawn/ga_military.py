"""Georgia's military and veteran plates: a gold header, a faded flag, and a gold
name plate over a blue band. Medal plates split the serial round the medal;
service plates put the branch seal (and campaign ribbon) at the left."""

import insignia as ins
from ga import INK, PX0, decal, finish, ga, head, holes, number, panel, rect, split_number
from kit import BLOCK, CONDENSED, SANS, circle, g, line, path, poly, star
from lettering import lab, width

GOLD = "#d4c478"
BRANCHES = {"Air Force": ("air", "U.S. AIR FORCE"), "Army": ("army", "U.S. ARMY"), "Coast Guard": ("coast", "U.S. COAST GUARD"),
            "Marine": ("marine", "U.S. MARINE CORPS"), "Navy": ("navy", "U.S. NAVY")}


def _gold(k, mid="#f6f2e2"):
    return k.lin([(0, "#d0c172"), (.22, GOLD), (.5, mid), (.78, GOLD), (1, "#cabb6c")], x2=1, y2=0)


def flag_ground(k, field):
    """The faded flag behind the serial. `field` puts the blue canton behind the
    letters (service plates); without it the canton fades off at the left (medals)."""
    red = k.lin([(0, "#efc3c6"), (1, "#f8e4e5")])
    out = rect(PX0, 36, 288, 88, k.lin([(0, "#dfe2e9"), (.35, "#f2f4f7"), (1, "#fbfbfc")]))
    if field:
        blue = k.lin([(0, "#8f95a8"), (1, "#bcc1ce")])
        out += path("M7 90 C34 80 58 76 84 84 C112 92 140 98 176 98 C140 108 70 104 7 118 Z", red)
        out += path("M84 36 C96 52 106 68 126 76 C150 82 180 74 212 58 C206 50 198 42 190 36 Z", blue)
        out += path("M212 58 C190 72 166 78 140 78 C166 84 200 74 230 66 Z", "#ffffff", .8)
        out += "".join(star(x, y, r, "#eef0f5", rot=-80) for x, y, r in ((90, 47, 7), (122, 61, 9), (164, 41, 8), (62, 42, 5)))
        out += path("M226 50 C246 56 268 64 294 70 L294 106 C272 104 250 96 238 84 C232 74 230 62 226 50 Z", red)
        out += path("M230 58 C250 70 270 76 294 80 M236 76 C252 88 272 96 294 98", "none", .55, "#ffffff", 3)
        out += path("M236 36 L294 36 L294 56 C276 48 258 44 236 36 Z", k.lin([(0, "#d8a4a8"), (1, "#eec9cc")]))
        out += path("M160 100 C190 106 214 94 246 92 C270 98 286 108 294 120 C256 112 206 122 160 100 Z", red)
    else:
        blue = k.lin([(0, "#a9b3c0"), (1, "#eef1f5")], x2=1, y2=.4)
        out += path("M6 36 L120 36 C104 46 96 58 70 64 C48 68 26 62 6 66 Z", blue, .8)
        out += "".join(star(x, y, r, "#f4f6f9", rot=-70) for x, y, r in ((22, 46, 6), (42, 42, 4.6), (66, 48, 5), (30, 58, 4)))
        out += path("M7 92 C34 78 62 74 92 84 C108 90 120 92 132 92 C104 106 60 110 7 120 Z", red)
        out += path("M222 42 C246 48 270 58 294 62 L294 96 C268 92 246 84 236 70 C230 60 228 50 222 42 Z", red)
        out += path("M226 50 C250 62 272 70 294 74 M238 72 C254 80 274 88 294 90", "none", .6, "#ffffff", 3)
        out += path("M196 104 C220 92 246 90 262 96 C276 102 288 110 294 122 C262 112 230 114 196 104 Z", red)
        out += path("M250 36 L294 36 L294 50 C280 44 266 42 250 36 Z", "#e3b9bc", .8)
        out += rect(120, 36, 62, 88, k.lin([(0, "#ffffff", 0), (.5, "#ffffff", .95), (1, "#ffffff", 0)], x2=1, y2=0))
    return out


def base(k, field=True):
    """Gold header, flag, blue foot with its gold rule."""
    panel(k, "#f6f7f9", flag_ground(k, field), rect(PX0, 6, 288, 31, _gold(k)), line(6, 37.4, 294, 37.4, "#a89a58", .5),
          rect(PX0, 124.6, 288, 3.2, GOLD), rect(PX0, 127.6, 288, 17, k.lin([(0, "#0b3f7e"), (.3, "#0a4a94"), (1, "#0a4a94")])))


PLAQUE = ("M81.5 114.4 L218.5 114.4 C218.5 118 221 120.4 225 120.6 L225 132.8 C221 133 218.5 135.4 218.5 139 L81.5 139 C81.5 135.4 79 133 "
          "75 132.8 L75 120.6 C79 120.4 81.5 118 81.5 114.4 Z")


def plaque(k, main, small=None, w=None):
    """The gold name plate. One line fills it; a medal's name sits above its branch."""
    k.over(g(path(PLAQUE, "#0a1c34", .28), 1.4, 1.5), path(PLAQUE, _gold(k), stroke="#e6dca4", sw=.6),
           g(path(PLAQUE, "none", stroke="#a3954e", sw=.6), 150 * .035, 126.7 * .1, .965, .9))
    if isinstance(small, tuple):       # two equal lines
        for i, t in enumerate(small):
            k.over(lab(150, 125.4 + i * 9.8, t, 10, INK, stretch=1.14, weight="600"))
    elif small:
        k.over(lab(150, 122.4, small, 5.6, INK, min(136, 1.22 * len(small) * 4.3), weight="600"), lab(150, 134.9, main, 13.2, INK, min(132, 1.13 * width(main, 13.2)), weight="600"))
    else:
        k.over(lab(150, 131.9, main, 15.2, INK, w or min(137, len(main) * 11.6), weight="600"))


def close(k):
    head(k)
    holes(k)
    decal(k)


# ------------------------------------------------------------------ medals
MEDALS = [  # design stem, medal, words on the plaque, x offset
    ("Air Medal", "air", "AIR MEDAL"),
    ("Bronze Star", "bronze_star", "BRONZE STAR"),
    ("{b} Defense Distinguished Service Medal", "defense_dsm", "DEFENSE DISTINGUISHED SERVICE MEDAL"),
    ("Defense Superior Service Medal", "defense_ssm", "DEFENSE SUPERIOR SERVICE MEDAL"),
    ("Distinguished Flying Cross", "dfc", "DISTINGUISHED FLYING CROSS"),
    ("Homeland Security Service Medal", "homeland", "HOMELAND SECURITY DISTINGUISHED SERVICE MEDAL"),
    ("Legion of Merit", "legion_of_merit", "LEGION OF MERIT"),
    ("Meritorious Service Medal", "msm", "MERITORIOUS SERVICE MEDAL"),
    ("Purple Heart", "purple_heart", "PURPLE HEART - COMBAT WOUNDED"),
    ("Silver Star", "silver_star", "SILVER STAR"),
]
ONE_OFFS = [
    ("Air Force Cross", "af_cross", "AIR FORCE CROSS", "Air Force"),
    ("Distinguished Service Medal Air Force", "af_dsm", "DISTINGUISHED SERVICE MEDAL", "Air Force"),
    ("Distinguished Service Medal Coast Guard", "cg_dsm", "DISTINGUISHED SERVICE MEDAL", "Coast Guard"),
    ("Distinguished Service Medal Navy", "navy_dsm", "DISTINGUISHED SERVICE MEDAL", "Navy"),
    ("Distinguished Service Medal Army", "army_dsm", "DISTINGUISHED SERVICE MEDAL", "Army"),
    ("Distinguished Service Cross Army", "dsc", "DISTINGUISHED SERVICE CROSS", "Army"),
    ("Medal of Honor Air Force", "moh_air", "MEDAL OF HONOR", "Air Force"),
    ("Medal of Honor Army", "moh_army", "MEDAL OF HONOR", "Army"),
    ("Medal of Honor Coast Guard", "moh_navy", "MEDAL OF HONOR", "Coast Guard"),
    ("Medal of Honor Marine", "moh_navy", "MEDAL OF HONOR", "Marine"),
    ("Medal of Honor Navy", "moh_navy", "MEDAL OF HONOR", "Navy"),
    ("Navy Cross", "navy_cross", "NAVY CROSS", "Navy"),
    ("Navy Cross Coast Guard", "navy_cross", "NAVY CROSS", "Coast Guard"),
    ("Navy Cross Marine", "navy_cross", "NAVY CROSS", "Marine"),
    ("Soldier's Medal", "soldiers", "SOLDIER'S MEDAL", "Army"),
]


def _medal_plate(design, medal, words, branch):
    @ga(design)
    def draw(k):
        base(k, False)
        k.over(g(ins.medal(medal, 0, 0), 150, 45.4))
        split_number(k)
        plaque(k, BRANCHES[branch][1], words)
        close(k)


for stem, med, words in MEDALS:
    for b in BRANCHES:
        _medal_plate(stem.format(b=b) if "{b}" in stem else f"{stem} {b}", med, words, b)
for design, med, words, b in ONE_OFFS:
    _medal_plate(design, med, words, b)


# ------------------------------------------------------------ service plates
def _service(design, seal, main, ribbon=None, two=None):
    @ga(design)
    def draw(k):
        base(k)
        k.add(ins.seal(seal, 44, 73.4 if ribbon else 74.4, 31.4))
        if ribbon:
            k.add(ins.bar(19.6, 108.4, 47.6, 12, ins.RIBBONS[ribbon]))
        number(k)
        plaque(k, main, two)
        close(k)


for b, (seal, _) in BRANCHES.items():
    _service(f"Desert Storm {b}", seal, "DESERT STORM", "southwest_asia")
    _service(f"Global War on Terrorism {b}", seal, "", "gwot", ("GLOBAL WAR", "ON TERRORISM"))
    _service(f"Korean War {b}", seal, "KOREAN WAR", "korea")
    _service(f"Reserve {b}", seal, "RESERVE")
    _service(f"Reserve {b} - Retired", seal, "RETIRED RESERVE")
    _service(f"Retired {b}", seal, "RETIRED")
    _service(f"Veteran {b}", seal, "VETERAN")
    _service(f"Vietnam {b}", seal, "VIETNAM WAR", "vietnam")
    _service(f"War in Afghanistan {b}", seal, "WAR IN AFGHANISTAN", "afghanistan")
    _service(f"War in Iraq {b}", seal, "WAR IN IRAQ", "iraq")
    _service(f"Woman Veteran {b}", seal, "WOMAN VETERAN")
    if b != "Air Force":
        _service(f"World War II {b}", seal, "WORLD WAR II", "ww2")
_service("National Guard (active or retired)", "guard", "NATIONAL GUARD")
_service("National Guard - Retired", "guard", "RETIRED")


@ga("Allied Veteran")
def allied(k):
    base(k)
    k.add(ins.infantryman(23.4, 47, 1.05, INK), line(20, 86.8, 66.6, 86.8, INK, .9),
          lab(43.6, 98, "PROUD TO", 11.8, INK, 42, BLOCK, "400"), lab(43.6, 108.6, "HAVE SERVED", 11.8, INK, 57, BLOCK, "400"))
    number(k, x0=79.6)
    plaque(k, "ALLIED VETERAN", w=128)
    close(k)


@ga("Army Ranger")
def ranger(k):
    base(k)
    pts = [(11.5, 76), (43.5, 57), (75.5, 76), (43.5, 95)]
    k.add(g(poly(pts, "#1a1a1a", .25), 1.2, 1.4), poly(pts, "#b07f3c", stroke="#5e4018", sw=.8),
          poly([(17.5, 76), (43.5, 60.6), (69.5, 76), (43.5, 91.4)], "#262a78", stroke="#dcb878", sw=.7),
          lab(43.5, 79.2, "RANGERS", 9, "#dfae66", 39, SANS, "600"))
    number(k, x0=78.6)
    plaque(k, "U.S. ARMY RANGER", w=133)
    close(k)


@ga("Chosin Reservoir Campaign")
def chosin(k):
    base(k)
    k.add(lab(43, 75.4, "CHOSIN", 12, INK, 64, SANS, "900"), lab(43, 88.4, "NOV-1950-DEC", 9.4, INK, 64, SANS, "600"))
    number(k)
    plaque(k, "KOREAN WAR", w=122)
    close(k)


@ga("Disabled Veteran")
def disabled(k):
    red, white = "#f3d3d4", "#fbfafb"
    panel(k, k.lin([(0, "#eaf2fa"), (1, "#f8fafc")]),
          ins.wave(14, 26, 280, 86, .1, .6, 1.1, red, white, "#cfcfe0", .4, True, .06, 14),
          ins.wave(128, 100, 160, 52, .16, 2.4, .9, red, white, "#cfcfe0", .42, True, 0, 12),
          path("M12 24 L28 110 M118 90 L132 150", "none", stroke="#e3e5ea", sw=3))
    k.add(rect(15, 47, 56, 56, "#0a8ad2", 4), ins.wheelchair(26, 54, 1.32, "#ffffff"))
    finish(k)
    k.over(lab(150, 131, "DISABLED VETERAN", 13, INK, 148, SANS, "400"))


@ga("Former Prisoner of War")
def pow_(k):
    base(k)
    k.add(ins.pow_mia(15.6, 43, 1))
    number(k)
    plaque(k, "FORMER P.O.W.", w=131)
    close(k)


@ga("Gold Star Family")
def gold_star(k):
    base(k)
    k.add(path("M23 47 L66 47 L65 105 L25 105 Z", "#1a1a1a", .25), rect(22.6, 44, 41, 56, "#d8262c"), rect(31.4, 55, 23.4, 33, "#ffffff"),
          star(43.1, 71.6, 9.4, "#dcbc62", stroke="#2a4a7c", sw=1.1), rect(18.4, 42.6, 49.4, 2.6, "#b8913a", 1.2, stroke="#7a5a1c", sw=.4),
          path("M24 45 C30 57 56 57 62 45", "none", stroke="#8a7a3a", sw=1.1), circle(18, 43.9, 1.8, "#d9b45a"), circle(68.2, 43.9, 1.8, "#d9b45a"),
          rect(22, 99.6, 42.2, 5.6, "#e2b62c"), path("".join(f"M{x} 99.8 L{x} 105.2" for x in range(23, 64, 2)), "none", stroke="#a87c14", sw=.6),
          path("M20.6 45 L20 58 M66 45 L66.6 58", "none", stroke="#e2b62c", sw=1.7))
    number(k)
    plaque(k, "GOLD STAR FAMILY", w=132)
    close(k)


@ga("Pearl Harbor Survivor")
def pearl(k):
    base(k)
    cid = k.id("pearl")
    k.defs.append(f'<clipPath id="{cid}"><circle cx="43.6" cy="72" r="23"/></clipPath>')
    k.add(circle(43.6, 72, 30, "none", stroke=INK, sw=.8).replace("/>", ' stroke-dasharray=".8 1.3"/>'), circle(43.6, 72, 23, "#ffffff"),
          f'<g clip-path="url(#{cid})">' + path("M18 76 C24 73 28 79 34 76 C40 73 44 79 50 76 C56 73 62 78 70 75 L70 100 L18 100 Z", "#6fbce8", stroke=INK, sw=.5) +
          path("M44 97 C44 88 50 88 54 84 C58 80 64 82 70 80 L70 100 L44 100 Z", "#e8262c", stroke=INK, sw=.5) + "</g>",
          circle(43.6, 72, 23, "none", stroke=INK, sw=.8),
          path("M24 57 C32 58 38 62 42 66 L50 63 C52 60 57 59 59 63 L62 66.4 L58 66.4 C57 72 52 76 46 77 L41 81 L41 77 C34 74 28 66 24 57 Z", "#ffffff", stroke=INK, sw=.9),
          path("M42 66 C44 60 41 53 34 49 C46 50 53 55 52 62 M27 59.4 C33 62 37 66 40 70 M30 63 C34 66 37 70 39 73", "none", stroke=INK, sw=.8),
          circle(56.4, 63, .8, INK),
          ins.arc_text("PEARL HARBOR SURVIVORS", 24.6, 0, 5.4, INK, span=212, family=SANS, cx=43.6, cy=72),
          lab(43.6, 107.6, "+DECEMBER 7, 1941+", 5, INK, 62, "Georgia,serif", "700"))
    number(k)
    plaque(k, "PEARL HARBOR SURVIVOR", w=134)
    close(k)


@ga("Georgia State Defense Force")
def defense_force(k):
    panel(k)
    k.add(circle(43.4, 43, 23.6, "#24407c", stroke="#c9a24a", sw=1.6), circle(43.4, 43, 16.6, "#e9e6da", stroke="#c9a24a", sw=1),
          g(path("M33 74 L33 58 L31 58 L31 55 L56 55 L56 58 L54 58 L54 74 L50 74 L50 60 L46 60 L46 74 L41 74 L41 60 L37 60 L37 74 Z", "#ffffff", stroke="#5a5a5a", sw=.7) +
          path("M32 55 C36 49 51 49 55 55 Z", "#d8d4c4", stroke="#5a5a5a", sw=.6) + path("M30 63 C38 59 40 67 46 63 C50 60 53 65 57 62 L57 66 C52 69 50 64 46 67 C40 71 38 63 30 67 Z", "#c8281e"), 0, -20.4),
          ins.arc_text("STATE OF GEORGIA", 18.4, 0, 5, "#f4e9b8", span=150, cx=43.4, cy=43),
          ins.arc_text("DEPARTMENT OF DEFENSE", 18.6, 180, 4.6, "#f4e9b8", span=172, inside=True, cx=43.4, cy=43))
    red, yel = "#e2231f", "#f4b41e"
    k.add(g(path("M25 90 C36 87.4 51 87.4 62 90 L62 97 C51 94.6 36 94.6 25 97 Z", red, stroke=yel, sw=1.2) + lab(43.4, 94.6, "PARATI SERVIRE", 4.6, yel, 31) +
            path("M25.6 99 C36 96.4 51 96.4 61.4 99 L62 116 C61.6 126 52 133 43.5 139 C35 133 25.4 126 25 116 Z", red, stroke=yel, sw=1.4) +
            path("M32 108.6 L55 108.6 M35 108.4 C35 99.6 52 99.6 52 108.4 M36 109 L36 125 M43.5 109 L43.5 128 M51 109 L51 125 M31 122.6 L56 122.6", "none", stroke=yel, sw=1.7), 0, -17.6, 1, 1.03))
    finish(k, x0=78)
    k.over(lab(150, 132.6, "STATE DEFENSE FORCE", 17.4, INK, 133, CONDENSED, "900"))


MAN = ("M5.3 57 L3.4 55.4 C3 51 7 48 14.4 47.4 C20 47.4 22 51 20.6 56 L19.2 58.6 L19.6 61 L18.4 65.6 C18 68.6 17 69.6 16 70.4 L19.4 73.6 L24 74 L30.6 76.8 L31.6 73.8 "
       "L25 68.4 L22.4 63.6 L20.4 59.6 L22 58.4 L25.6 59.6 L30 64 L34.6 68.4 L36 75.4 L40 76.8 C36 80 33 83 30.4 84.4 L25.6 86 L25.6 112 L22.8 138.4 L0 138.4 L0 73 L7.2 70 "
       "C7.6 67 5.6 65 5.5 62 Z")
WOMAN = ("M35 64.4 C35 58 42 54.6 47.8 54 C51 54.6 52 58 51 61.6 L51.2 66.4 L49.8 73.6 C49.4 75.4 48 75.6 47.4 76 L49 79 L55.6 79.4 L62.8 81.2 L67.2 79.4 L60.6 72.4 "
         "L54.6 67.8 L50.6 62.6 L59 66.8 L63 69.4 L65.8 70 L75 80.6 L69 85 L56.8 91.4 C57 95 56.6 98 56 100 C54 104 54.6 107 56 110 L57.4 116 L55 138.4 L34 138.4 "
         "C33.6 134 31 130 31.7 127.6 C29.6 122 28.6 112 28.4 102 C28.4 95 30 90 31.8 84.4 L41 78 L41.6 75.4 C38 76.4 35.4 73.6 36 69 Z")
MEDIC = ("M234 38 C234 28 246 28 246.4 38 L245.6 46 L246 49 L255 56.6 C260 62 262 68 262.4 74 L257.6 96 L255 139 L243.8 139 L240.8 119 L239 139 L229 139 "
         "L228.6 130 L217.6 133 L209.8 131 L209.6 111.6 L217 110 L221 95.6 L223.8 70.6 C224 62 226 58 229 55.4 L236 49 L236 46 Z")
FIREMAN = ("M265.6 34.6 L267.4 31 C267 26 270 23 272.6 22.6 C278 23 282 27 283 32.6 L288.8 37 L284.6 39.4 L283.8 43.6 L287 47 L296 54 L300 58 L300 139 L287 139 L278.8 117 "
           "L273.8 139 L260 139 L257 118 L258.8 101.6 L263 83 L259.4 61 C262 55 266 51 270 49 L270 39.4 Z")


@ga("Georgia Veterans Plate")
def veterans(k):
    navy, red = "#20335e", "#b9232c"
    ghost, rose, slate = "#8e99ae", "#cd6a74", "#67778f"
    k.face = "#fdfdfd"
    cid = k.id("globe")
    k.defs.append(f'<clipPath id="{cid}"><ellipse cx="166" cy="77.4" rx="27" ry="41.6"/></clipPath>')
    # a flag blown into a globe, a blue eagle's profile along its edge
    k.add(path("M112 18 C124 17 133 25 135 39 C131 47 130 54 129.6 64 L126 66 C131 70 132 78 131 84 L122 92 L131 98 C134 94 140 91 144 95 C150 102 146 111 138.6 113.4 "
               "C122 113 109 97 109.4 77 C110 62 116 50 122 46 C124 38 121 28 112 18 Z", slate),
          f'<g clip-path="url(#{cid})">' + "".join(path(f"M130 {52 + i * 17} C146 {38 + i * 17} 170 {30 + i * 17} 196 {24 + i * 17} L196 {33 + i * 17} C172 {39 + i * 17} 150 {48 + i * 17} 134 {63 + i * 17} Z", rose)
                                                   for i in range(0, 7)) + "</g>",
          path(MEDIC, ghost), path(FIREMAN, ghost, stroke="#fdfdfd", sw=.8), circle(271.4, 28.6, 2, "#fdfdfd"),
          path("M264 84 L275 83 M259 101 L296 101 M228 62 L229.4 68 L232 62", "none", stroke="#fdfdfd", sw=1.6),
          rect(0, 0, 300, 8.4, red), "".join(star(9 + i * 17.6, 4.4, 2.7, "#ffffff") for i in range(17)),
          rect(0, 138, 300, 12, navy), "".join(star(9 + i * 17.6, 142.6, 2.7, "#ffffff") for i in range(17)))
    k.add(path(MAN, navy), path(WOMAN, navy, stroke="#fdfdfd", sw=.9), path("M36 96.6 L39.6 104.4 C37 110 36 115 34.4 119 C33.4 111 34 103 36 96.6 Z", "#fdfdfd"))
    number(k, x0=77)
    head(k, y=33)
    k.over(lab(151, 128.6, "SELFLESS SERVICE", 13.4, "#c1272d", 88, CONDENSED, "700"))
    decal(k)
