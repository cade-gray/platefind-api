"""Virginia's military and veteran plates, drawn against the DMV plate search
pages. The frame, the Marine Corps, Purple Heart and Support Our Troops plates
are in va.py. Most plates here are one layout (`MEDALS`): the award on its
ribbon at the left and its name along the bottom. Medals, seals and emblems
come from insignia.py, ok_service.py and ok_art.py, all drawn as plain shapes."""

import insignia as ins
import ok_art
import ok_service
from emblems import ellipse
from kit import OLDSERIF, SANS, circle, g, line, path, poly, rect, star, text
from va import (GOUDY, GREY, INK, MYRIAD, NAVY, RED, ROMAN, WHITE, caps, chars, clip, ega, frame, lab, number, stickers, tag, va, virginia)

BRICK = "#b03a30"
GOLD = "#dcab3c"
HIGH = "'Highway Gothic','Interstate','DIN Alternate','Avenir Next',Arial,sans-serif"

ins.MEDAL_RIBBON.setdefault("va_afem", ins._mirror([("#1f7a4a", 2.4), ("#f2d58a", 2.6), ("#5a3a20", 3.4), ("#6a9fd4", 8)], [("#27408c", 2.6), ("#ffffff", 2.2), ("#c8303a", 2.6)]))


# ------------------------------------------------------------------ medal plates

# design: (medal, ribbon, x, y, scale, (serial x0, x1), tag rows, tag colour, family, width, frame options, serial colour)
S = (78, 278)
MEDALS = {
    "Air Force Cross": ("af_cross", None, 40, 40, 1.2, S, ("AIR FORCE CROSS",), "#a8323a", ROMAN, 148, dict(dots=True, face="#fdfdf8", head="#2f3fd0", box="#3b46c8"), INK),
    "Air Medal": ("air", None, 30, 29, 1.45, (70, 268), ("AIR MEDAL",), "#9a2a4a", MYRIAD, 98, dict(head="#2f7fc4", box="#2f8fd0"), NAVY),
    "Armed Forces Expeditionary Medal": ("campaign", "va_afem", 34, 43, 1.22, (84, 262), ("Armed Forces Expeditionary",), "#c0483f", GOUDY, 154, dict(face=GREY, head="#3a6ab0", box="#3a72b8"), "#33335c"),
    "Bronze Star": ("bronze_star", None, 42, 43, 1.4, (76, 278), ("BRONZE STAR",), RED, "Rockwell,'Roboto Slab',Georgia,serif", 104, dict(face="#fdfdfd", head="#2f3fd0", box="#3b46c8"), NAVY),
    "Bronze Star Awards (multiple)": ("bronze_star", None, 42, 49, 1.42, (76, 278), ("TWO AWARDS", "BRONZE STAR"), "#b8403a", "Rockwell,'Roboto Slab',Georgia,serif", 104, dict(face=GREY, head="#3f64b0", box="#4a6cb4"), NAVY),
    "Bronze Star Valor": ("bronze_star", None, 38, 47, 1.4, (76, 278), ("BRONZE STAR ★ VALOR",), RED, "Rockwell,'Roboto Slab',Georgia,serif", 154, dict(face="#fdfdfd", head="#2f55c0", box="#3b56c8"), NAVY),
    "Distinguished Flying Cross": ("dfc", None, 34, 42, 1.22, (76, 276), ("DISTINGUISHED FLYING CROSS",), "#3b4fc0", ROMAN, 158, dict(face="#fdfdf8", head="#2f3fd0", box="#3b46c8", dots=True), INK),
    "Distinguished Service Cross": ("dsc", None, 30, 43, 1.24, (68, 278), ("DISTINGUISHED SERVICE CROSS",), "#d83a34", ROMAN, 176, dict(face="#fdfdfd", head="#2f3fd0", box="#3b46c8", dots=True), INK),
    "Korean War Veteran": ("campaign", "korea", 30, 43, 1.3, (68, 280), ("KOREAN  WAR  VETERAN",), "#d8303c", SANS, 172, dict(head="#2f3fd0", box="#2f3fd0"), "#1f3fa8"),
    "Legion of Merit": ("legion_of_merit", None, 32, 40, 1.24, S, ("LEGION OF MERIT",), BRICK, MYRIAD, 158, dict(face=GREY, head="#3f62b8", box="#4a6cb4"), "#2a3a78"),
    "Legion of Merit Awards (multiple)": ("legion_of_merit", None, 32, 39, 1.24, S, ("TWO AWARDS", "LEGION OF MERIT"), BRICK, MYRIAD, 158, dict(face=GREY, head="#3f62b8", box="#4a6cb4"), "#2a3a78"),
    "Navy & Marine Corps Medal": ("hex", "navy_marine", 36, 46, 1.34, (82, 262), ("NAVY & MARINE CORPS MEDAL",), "#b8482f", MYRIAD, 160, dict(face=GREY, head="#3a5ea8", box="#4a66ac"), "#3a3a68"),
    "Navy Cross": ("navy_cross", None, 38, 38, 1.22, (78, 276), ("NAVY CROSS",), "#a02c30", ROMAN, 100, dict(face="#fdfdf8", head="#2f3fd0", box="#3b46c8", dots=True), INK),
    "Purple Heart Awards (multiple)": ("purple_heart", None, 39, 46, 1.22, S, ("TWO AWARDS", "COMBAT WOUNDED"), "#c03a34", ROMAN, 146, dict(face=GREY, head="#3a5ab0", box="#4a66ac"), "#2a3a78"),
    "Silver Star": ("silver_star", None, 34, 47, 1.26, (76, 278), ("SILVER STAR",), RED, "Rockwell,'Roboto Slab',Georgia,serif", 98, dict(face="#fdfdfd", head="#2f55c0", box="#3b56c8"), NAVY),
    "Vietnam Veteran": ("campaign", "vietnam", 30, 39, 1.32, (68, 280), ("VIETNAM VETERAN",), RED, SANS, 176, dict(head="#2f3fd0", box="#3b46c8"), NAVY),
    "World War II Veteran": ("campaign", "ww2", 38, 40, 1.32, S, ("WORLD WAR II VETERAN",), "#1f3a68", "Optima,'Gill Sans',sans-serif", 166, dict(head="#3a55c8", box="#4a5cc8"), NAVY),
}


# the metals as each reference shows them: recolour insignia.py's greens and reds
METAL = {
    "bronze": (("#8e8a2a", "#c8823c"), ("#d6d07a", "#eebb7e"), ("#b8b048", "#d8944e"), ("#eeeaa8", "#f6d4a4"), ("#4a4410", "#4a2810")),
    "copper": (("#8e8a2a", "#b4602c"), ("#d6d07a", "#dc9258"), ("#b8b048", "#c8743c"), ("#eeeaa8", "#eebc90"), ("#4a4410", "#40200e")),
    "rust": (("#a8a040", "#8a4a30"), ("#e8e29a", "#c07a58"), ("#c8c062", "#a86444"), ("#4e4810", "#3a1a0e")),
    "dark": (("#b8ae32", "#6e2a1c"), ("#ece68c", "#a04a34"), ("#5a5410", "#2c0e08")),
    "yellow": (("#b08a4a", "#e4c82c"), ("#e2c78c", "#f6ea8a"), ("#6a4c20", "#6a540c")),
    "gold": (("#b08a4a", "#d8b03a"), ("#e2c78c", "#f4dc8c")),
}
TINT = {"Bronze Star": "bronze", "Bronze Star Awards (multiple)": "bronze", "Bronze Star Valor": "copper", "Silver Star": "rust", "Distinguished Flying Cross": "dark",
        "Korean War Veteran": "yellow", "Vietnam Veteran": "gold", "World War II Veteran": "gold", "Armed Forces Expeditionary Medal": "gold", "Navy Cross": "yellow",
        "Air Medal": "gold"}
RIBBON = {"Korean War Veteran": (("#4f8fd0", "#1f45d0"),), "Legion of Merit": (("#cc2448", "#a02c44"),), "Legion of Merit Awards (multiple)": (("#cc2448", "#a02c44"),),
          "Air Force Cross": (("#7fb4c4", "#1a1a26"),), "Navy Cross": (("#26396e", "#17171f"),), "Distinguished Service Cross": (("#2a5cb4", "#1d2a6c"),)}


def _tinted(design, body):
    for a, b in METAL.get(TINT.get(design), ()) + RIBBON.get(design, ()):
        body = body.replace(a, b)
    return body


def _medal_plate(design, medal, ribbon, x, y, s, sx, rows, ink, family, w, opts, digits):
    @va(design)
    def draw(k):
        frame(k, **opts)
        k.add(_tinted(design, ins.medal(medal, x, y, s, ribbon)))
        if len(rows) == 1:
            number(k, *sx, digits)
            tag(k, rows[0], ink, 17 if w < 160 else 15, w, family, y=137)
        else:
            number(k, *sx, digits, h=62)
            k.over(lab(150, 122, rows[0], 11, ink, w * .56, family))
            tag(k, rows[1], ink, 16.5, w, family, y=137.6)


for _design, _row in MEDALS.items():
    _medal_plate(_design, *_row)


# ------------------------------------------------------------------ campaigns

@va("Desert Shield/Storm Veteran")
def desert_storm(k):
    frame(k, head="#d8202c", box="#17171b", low=False)
    k.add(ins.medal("campaign", 34, 38, 1.12, "southwest_asia"), rect(4, 124, 292, 15, "#2436a4"))
    number(k, 80, 280, y=41, h=62)
    k.over(lab(150, 120, "OPERATION DESERT SHIELD/STORM", 9.6, RED, 172, SANS, "800"), lab(150, 136, "VETERAN", 13, WHITE, 72, OLDSERIF),
           "".join(star(x, 131.8, 5, WHITE) for x in (12, 27, 42, 57, 72, 87, 102, 198, 213, 228, 243, 258, 273, 288)))


@va("Iraqi Freedom Veteran")
def iraqi_freedom(k):
    frame(k, "#f6f8fb", "#d8485a", "#d8485a", low=False)
    k.add(ins.medal("campaign", 34, 44, 1.14, "iraq_medal"))
    for y, c in ((122.4, BRICK), (126.2, INK), (130, "#8a8f94"), (133.8, INK), (137.6, BRICK)):
        k.add(rect(18, y, 264, 1.9, c))
    k.over(rect(74, 124.8, 152, 12, "#f6f8fb"))
    number(k, 80, 280, "#23518c")
    k.over(lab(150, 135, "IRAQI FREEDOM VETERAN", 12, INK, 146, GOUDY))


def bald_eagle(dk="#2b2320"):
    """A bald eagle's head and shoulders facing right, about 62 wide and 60 tall."""
    return (path("M0 34C2 22 10 12 20 10L46 34C46 44 48 54 44 62C28 66 8 62 2 52C-1 46 -1 40 0 34Z", "#4f5257", stroke=dk, sw=1) +
            path("M4 38L12 46M4 48L16 54M14 36L22 46M18 54L30 58M26 44L34 54M36 46L40 56", "none", stroke="#8d939a", sw=1.4, cap="round") +
            path("M8 24C10 10 20 0 34 0C46 0 54 6 56 14L52 22C48 26 44 28 42 34L36 32L34 40L28 34L24 44L19 35L12 40L13 32L4 34Z", "#fbfbf9", stroke=dk, sw=1) +
            path("M18 14L26 22M14 20L22 28M28 26L32 30M24 8L30 14", "none", stroke="#c3c7cc", sw=1.1, cap="round") +
            path("M48 10C56 6 66 12 67 20C67.6 26 65 30 62 30C62 25 58 23 52 23L46 20Z", "#f0a92a", stroke=dk, sw=1) + path("M46 20C52 22 57 21 61 24C57 27 51 27 47 24Z", "#d8871c", stroke=dk, sw=.8) +
            circle(43, 13, 2.8, "#f3d34a", stroke=dk, sw=.8) + circle(43.6, 13, 1.4, INK) + path("M37 9C41 6.6 46 7.6 49 11", "none", stroke=dk, sw=1.6) + circle(54, 15.4, .8, dk))


@va("Enduring Freedom Veteran")
def enduring_freedom(k):
    frame(k, "#eef0f4", "#a82a3a", "#c0485a", low=False)
    k.add(g(ins.wave(0, 0, 56, 32, phase=.6), 14, 39, 1, rotate=4), line(15, 38, 24, 72, "#8a8f96", 1.4), g(bald_eagle(), 15, 47, .98))
    for y, h, c in ((117, 4, "#3f7fd0"), (123, 2.4, "#efc24a"), (127, 2, BRICK), (133, 2, BRICK), (136.4, 2.4, "#efc24a"), (140, 3.4, "#3f7fd0")):
        k.add(rect(4, y, 292, h, c))
    k.over(rect(82, 126, 136, 10, "#eef0f4"))
    number(k, 80, 282, "#26428c", y=42, h=62)
    k.over(lab(150, 134.2, "ENDURING FREEDOM VETERAN", 8.6, "#a82a3a", 128, ROMAN))


# ------------------------------------------------------------------ units and services

@va("173rd Airborne")
def airborne_173(k):
    b = "#1b35a8"
    frame(k, "#dfe7f1", "#26389c", "#33479c")
    k.add(path("M18 65H63V119C48 126 33 126 18 119Z", b, stroke="#f0f3fa", sw=1.2), path("M16 56C32 48 49 48 65 56V66C49 59 32 59 16 66Z", b, stroke="#f0f3fa", sw=1.2),
          ins.arc_text("AIRBORNE", 78, 0, 9, WHITE, cx=40.5, cy=139, span=33, family=SANS, weight="900"),
          path("M32 114L50 107", "none", stroke="#d8303c", sw=3.4, cap="round"),
          # a white wing rising from a hand grip, the red bayonet across its foot
          path("M44 116C36 112 27 106 27 97C27 89 34 86 37 80C40 74 38 69 41 64C49 68 56 77 54 87C53 95 44 98 42 104C41 108 44 111 47 113Z", WHITE),
          path("M41 70C46 76 48 82 46 88M44 72C50 78 51 84 49 90M36 86L46 94M33 91L42 99M31 96L40 104M39 78C42 84 42 88 40 92", "none", stroke=b, sw=1.1),
          path("M27 111L56 117", "none", stroke="#d8303c", sw=2.6, cap="round"), circle(40, 118.6, 2.6, WHITE))
    number(k, 80, 283, "#1f3a8a")
    tag(k, "173 ABN BDE Sky Soldiers", "#c03a48", 15, 156, GOUDY, y=138, weight="400")


@va("Air Force Reserve")
def af_reserve(k):
    n, gold = "#1a2a4a", "#a8a03a"
    frame(k, "#fdfdf6", "#2f3fd0", "#3b46c8", dots=True)
    k.add(path("M12 60C22 60 30 58 38 56C46 58 54 60 64 60C65 72 62 80 62 88C54 98 46 103 38 107C30 103 22 98 14 88C14 80 11 72 12 60Z", n, stroke=gold, sw=2),
          # the reserve's eagle face on, wings raised
          path("M38 70L33 64L34 72C28 70 26 64 27 60C21 66 21 76 26 82C22 82 20 80 19 78C19 88 27 95 38 97C49 95 57 88 57 78C56 80 54 82 50 82C55 76 55 66 49 60C50 64 48 70 42 72L43 64Z", gold, stroke="#5a5a1c", sw=.8),
          path("M38 74C33 74 31 80 34 85L38 91L42 85C45 80 43 74 38 74Z", "#f6f3dc", stroke="#5a5a1c", sw=.8), circle(35.6, 79.6, 1.3, n), circle(40.4, 79.6, 1.3, n), poly([(36, 83), (40, 83), (38, 89)], "#e0a82a"),
          path("M8 86L14 84C22 96 30 101 38 105C46 101 54 96 62 84L69 86L66 92L69 96C58 106 48 112 38 116C28 112 18 106 7 96L10 92Z", gold, stroke=n, sw=1.2),
          ins.arc_text("AIR FORCE RESERVE", 60, 180, 6, n, cx=38, cy=49, span=54, inside=True, family=SANS, weight="800"))
    number(k, 80, 280, INK, st="AF" + k.number(4))
    tag(k, "U. S. AIR FORCE RESERVE", "#2f3fd0", 13, 162, ROMAN, y=137, weight="400")


@va("Amateur Radio")
def amateur_radio(k):
    frame(k, "#f8f9fb", None, None)
    k.over(lab(150, 29, "VIRGINIA", 20, "#24508f", 106, HIGH, "500", ls=1))
    number(k, 50, 252, "#1f3f8a", y=42)
    tag(k, "AMATEUR RADIO", "#24508f", 19, 160, HIGH, y=138, weight="500")


@va("Army")
def army(k):
    frame(k, GREY, "#2a6aa8", "#2f74b0")
    k.add(circle(34, 78, 29, INK), circle(34, 78, 22, "#f0bd2e"), rect(20, 61, 28, 27, INK, rx=1.5, stroke="#6a5a20", sw=.8), star(34, 75, 11, "#c9b26a", .4), star(34, 75, 8.6, WHITE, .4),
          rect(20, 89, 28, 9, INK, rx=1.2, stroke="#6a5a20", sw=.6), lab(34, 96, "U.S.ARMY", 6.6, WHITE, 24, SANS, "800"),
          ins.arc_text("SOLDIER FOR LIFE", 23.4, 180, 5.4, "#f0bd2e", cx=34, cy=78, span=150, inside=True, family=SANS, weight="800"))
    number(k, 76, 283, "#33365f")
    tag(k, "WWW.GOARMY.COM", INK, 14.5, 150, "Rockwell,'Bookman Old Style',Georgia,serif", y=136)


@va("Army Reserve")
def army_reserve(k):
    n, gold = "#2f3c62", "#ddb04a"
    frame(k, "#f3f4f6", "#3f62b8", "#4a6cb4")
    k.add(circle(48, 76, 28.4, gold), circle(48, 76, 27, n), circle(48, 76, 20.6, "none", stroke=gold, sw=1),
          ins.arc_text("UNITED STATES ARMY RESERVE", 22.4, 0, 5.4, "#f0d28a", cx=48, cy=76, span=196, family=SANS, weight="800"),
          # the reserve's gold bust in a cocked hat between laurel branches
          "".join(g(ellipse(0, 0, 4, 1.8, "#c98a3a", stroke="#8a5a1c", sw=.4), 48 + sx * x, y, 1, rotate=sx * r) for sx in (-1, 1) for x, y, r in ((7, 93, 20), (11, 90, 35), (14, 86, 50), (16, 81, 65), (17, 75, 80), (17, 69, 95), (15, 64, 110))),
          path("M34 66C38 62 44 61 48 63C52 61 58 62 62 66L57 72L54 70L55 78C55 84 53 87 48 92C43 87 41 84 41 78L42 70L39 72Z", gold, stroke="#8a5a1c", sw=.7),
          path("M42 71C46 73 50 73 54 71M46 78L48 82L51 80", "none", stroke="#8a5a1c", sw=.8), circle(48, 95, 2.6, gold))
    number(k, 80, 283, "#242b54")
    tag(k, "U. S.   ARMY   RESERVE", "#34406c", 14, 156, GOUDY, y=138, weight="400")


@va("Chosin Reservoir Survivor")
def chosin(k):
    frame(k, "#f8fafd", None, None)
    k.over(lab(150, 29, "VIRGINIA", 21, "#24508f", 138, HIGH, "500", ls=1))
    number(k, 50, 252, "#1f3f8a", y=41)
    tag(k, "CHOSIN RESERVOIR SURV.", "#24508f", 19, 236, HIGH, y=138, weight="500")


@va("Coast Guard")
def coast_guard(k):
    n = "#232a5c"
    frame(k, k.lin([(0, "#e4e4e8"), (.55, "#d3d4d9"), (1, "#bdbfc6")]), n, None)
    stickers(k, INK, "#9aa0ac", y=16)
    k.add(path("M150 132L156 122L188 120V108H196V92H204V72H207V92H212V106H222L226 114H252L262 122L296 118L284 134Z", "#a5a8b0", .8), path("M120 136C170 130 240 138 296 132V146H120Z", "#c9cbd1"),
          clip(k, "M4 0H300V150H4Z", poly([(28, 4), (96, 4), (48, 146), (4, 146), (4, 78)], "#d8232c") + poly([(16, 4), (26, 4), (4, 66), (4, 38)], n)),
          g(ok_service.cg_emblem(0, 0, 1), 40, 74, .19))
    number(k, 78, 280, "#1c2650")


@va("Coast Guard Reserve")
def coast_guard_reserve(k):
    frame(k, "#fbfcfe", "#2f62c4", "#2f6fc8")
    k.add(g(ok_service.cg_emblem(0, 0, 1), 37, 74, .222))
    number(k, 78, 284, "#1f3278", y=41, h=62)
    k.over(lab(150, 123, "U. S. COAST GUARD", 11.6, "#2a4a94", 120, GOUDY), lab(150, 136, "RESERVE", 11.6, "#2a4a94", 56, GOUDY))


@va("Combat Infantryman")
def combat_infantryman(k):
    frame(k, "#fdfdfe", "#2f4fc4", "#3a55c8")
    k.add(lab(41, 53, "United States", 11, "#d8303c", 50, ROMAN, "400"), g(ok_art.cib("#24449c", "#8d929a", "#26282e"), 41, 78, .82), lab(41, 114, "ARMY", 13, "#d8303c", 30, ROMAN, "400"))
    number(k, 80, 282, "#26438f")
    tag(k, "COMBAT INFANTRYMAN", "#2a4aa0", 20, 166, "'Times New Roman Condensed','Times New Roman',serif", y=139)


@va("Disabled Veteran")
def disabled_veteran(k):
    r = "#dc3c34"
    frame(k, "#f1f2f4", r, r)
    k.add(path("M17 45H40C46 45 49 48 49 53V66C49 72 46 75 40 75H17ZM28 54V66H38V54Z", r), path("M17 84H28L33 104L38 84H49L39 114H27Z", r))
    k.add(rect(27, 54, 12, 12, "#f1f2f4", rx=1.5))
    number(k, 78, 282, "#2c3f86")
    tag(k, "Disabled Veteran", "#cf4238", 17, 138, ROMAN, y=138, weight="400")


@va("Eyes on the Road")
def eyes_road(k):
    frame(k, "#b1dbe4", "#1f62a0", INK, ink="#c9e6ec", low=False)
    k.add(path("M22 88L50 84L134 146H52Z", "#a9a5a8"), "".join(poly(p, "#efb83c") for p in (((40, 88), (46, 87.4), (55, 97), (48, 98)), ((58, 107), (67, 105), (82, 118), (72, 121)), ((86, 130), (98, 127), (116, 141), (102, 144)))),
          path("M8 74C18 62 40 60 54 76C42 88 20 90 8 74Z", WHITE), circle(33, 75, 10.4, "#3a74b8", stroke=INK, sw=1), circle(33, 75, 4.6, INK), circle(36, 71.6, 2, WHITE),
          path("M4 78C14 60 40 54 56 76L52 77C40 62 20 62 10 76C22 90 40 88 50 79L51 81C38 94 18 92 4 78Z", INK),
          path("M12 65L6 60M19 60L15 52M28 57L27 48M37 58L39 49M45 62L50 54M51 67L58 62", "none", stroke=INK, sw=2.4, cap="round"))
    number(k, 78, 280, "#34538c")
    tag(k, "Eyes on the Road", INK, 19, 146, GOUDY, y=138, weight="400")


@va("Former Prisoner of War")
def former_pow(k):
    n = "#1f3f86"
    frame(k, "#dfd09a", "#283a94", "#5a6a9c")
    k.add(rect(7, 51, 62, 62, "#2848a0"), clip(k, "M7 51H69V113H7Z", "".join(path(f"M{34 + i * 8} 51L{69} {51 + 28 - i * 7}V{51 + 24 - i * 7}L{38 + i * 8} 51Z", c) for i, c in enumerate((WHITE, RED, WHITE, RED))) +
                                                               "".join(path(f"M7 {88 + i * 6}C16 {94 + i * 6} 24 {104 + i * 6} 28 113H20C16 {106 + i * 6} 12 {98 + i * 6} 7 {93 + i * 6}Z", c) for i, c in enumerate((RED, WHITE, RED)))),
          circle(38, 82, 25.6, "#e8edf4", stroke=n, sw=1.2), circle(38, 82, 18, "#2f5cae", stroke=n, sw=.8),
          ins.arc_text("AMERICAN EX-PRISONERS OF WAR", 19.6, 0, 5, n, cx=38, cy=82, span=290, family=SANS, weight="800"),
          path("M26 88H50L47 74H42V70H34V74H29Z", "#dfe6f0", stroke=n, sw=.7), path("M29 80H47M33 74V88M43 74V88", "none", stroke=n, sw=.8), star(38, 94.6, 3, "#f0c84a"), circle(38, 77, 2.4, n))
    number(k, 80, 282, "#24366e")
    tag(k, "Former Prisoner Of War", "#2a3c80", 14.6, 158, GOUDY, y=137.5)


@va("Heritage - State Bird")
def heritage_bird(k):
    k.face = k.lin([(0, "#cfe9f4"), (.6, "#eaf5fa"), (1, "#f5fafc")])
    red = "#d8232c"
    stickers(k, red, y=121.4)
    k.over(virginia(red, y=117, h=21, w=142))
    lf = lambda x, y, r, s=1: g(path("M0 0C4 -6 11 -6 15 0C11 5 4 5 0 0Z", "#2f7a3e", stroke="#12301a", sw=.6) + path("M1 0H13", "none", stroke="#12301a", sw=.5), x, y, s, rotate=r)
    fl = lambda x, y, r=0, s=1: g("".join(path("M0 0C-5 -3 -6 -9 -2 -10L0 -8.6L2 -10C6 -9 5 -3 0 0Z", WHITE, stroke="#3a3f44", sw=.7) if a == 0 else g(path("M0 0C-5 -3 -6 -9 -2 -10L0 -8.6L2 -10C6 -9 5 -3 0 0Z", WHITE, stroke="#3a3f44", sw=.7), rotate=a)
                                          for a in (0, 90, 180, 270)) + circle(0, 0, 2, "#d9cf5a", stroke="#5a5a1c", sw=.4), x, y, s, rotate=r)
    k.add(path("M78 30C86 24 94 18 104 17C128 14 150 20 172 28M120 15C126 10 134 8 142 9", "none", stroke="#4a3626", sw=2.2, cap="round"),
          lf(108, 17, 30), lf(134, 18, -30), lf(154, 21, 30), lf(168, 26, 10), lf(142, 9, 0, .8), 
          fl(92, 17, 10), fl(104, 26, 30, .9), fl(120, 14, 0, .95), fl(136, 24, 20, .9), fl(152, 13, 40, .8),
          path("M4 60L18 47M6 61C24 62 40 62 56 60M20 56L30 60M42 62L52 70M62 38L78 30L104 17M40 26L46 22M33 22L36 17", "none", stroke="#17201c", sw=2.4, cap="round"),
          lf(38, 21, -40, 1.1), lf(46, 25, -8, .95), lf(43, 24, 60, .8), lf(40, 77, -20, .9), lf(51, 69, 10, .85),
          # a cardinal braking onto the branch: one wing up, tail fanned below, crest swept back
          path("M28 58L11 72C8 76 9 82 12 85C20 89 32 88 37 84L38 78C38 72 36 66 34 60Z", "#b01a28", stroke="#1c080a", sw=1.2),
          path("M29 62L14 82M31 62L21 86M32 62L29 87M33 62L35 84", "none", stroke="#3a0c10", sw=1.1),
          path("M36 48L26 55C18 50 13 40 13 28C13 22 14 17 17 13L19 18L21 9L24 17L27 12C27 20 31 26 36 31L41 40Z", "#a81a26", stroke="#1c080a", sw=1.2),
          path("M17 18C17 32 22 44 29 52M21 16C21 28 26 40 33 47M25 18C26 28 30 36 36 43M15 34L24 36M17 41L27 42M15 27L24 29", "none", stroke="#2c0a0c", sw=1),
          path("M33 28L40 36L38 44L31 34Z", "#d8232c"),
          path("M27 59C28 50 31 42 39 36C45 33 52 34 57 27C59 31 59 35 57 38C52 46 48 55 42 59C37 62 31 62 27 59Z", "#e02330", stroke="#1c080a", sw=1.1),
          path("M53 37C57 34 60 36 59 41C56 44 51 46 49 48C49 43 50 39 53 37Z", "#17171b"), path("M58 37L65 36L59 41.6Z", "#e8502c", stroke="#1c080a", sw=.7), circle(53.4, 35.4, 1, "#17171b"), path("M32 60V64M38 60V64", "none", stroke="#17201c", sw=1.6))
    number(k, 70, 282, "#232f68", y=43, h=62)


@va("Legion of Valor of the USA")
def legion_valor(k):
    b = "#24408c"
    frame(k, "#fbfcfe", "#2f5fc0", "#3a62c0", low=False)
    k.add(lab(40, 48, "Legion of", 12, b, 54, MYRIAD), lab(40, 110.5, "Valor", 11, b, 30, MYRIAD),
          path("M16 58C22 60 28 58 32 56H48C52 58 58 60 64 58C62 70 58 74 54 78V84C54 92 48 98 40 102C32 98 26 92 26 84V78C22 74 18 70 16 58Z", "#8fd0dc", stroke="#c79a3a", sw=1.2),
          path("M27 66H53V84C53 91 47 96 40 100C33 96 27 91 27 84Z", WHITE, stroke="#8a6a24", sw=.8), "".join(rect(28.6 + i * 6.6, 72, 3.2, 20 + (4 if i in (1, 2) else 0), RED) for i in range(4)), rect(27, 66, 26, 7, b),
          "".join(star(31 + i * 6, 69.6, 2, WHITE) for i in range(4)))
    number(k, 78, 282, "#24427c", y=41, h=62)
    k.over("".join(lab(x, 126, s, 13, "#24427c", w, GOUDY) for x, s, w in ((42, "MOH", 36), (118, "DSC", 32), (188, "NC", 24), (258, "AFC", 32))), "".join(star(x, 121.6, 6.6, "#e9b063") for x in (80, 154, 222)))


@va("Marine Corps League")
def marine_league(k):
    frame(k, "#fbfbfd", "#2f55c0", "#2f55c0")
    k.add(circle(37, 78, 31, WHITE, stroke=INK, sw=1.6), circle(37, 78, 21.4, "#d8202a", stroke=INK, sw=1.2), g(ega("#ecb84a", "#5a3a08", "#ecb84a", "#f6f3ea"), 37, 78, .38),
          ins.arc_text("MARINE CORPS LEAGUE", 24, 0, 7.4, INK, cx=37, cy=78, span=176, family=SANS, weight="800"),
          ins.arc_text("SEMPER FIDELIS", 24, 180, 6.4, INK, cx=37, cy=78, span=110, inside=True, family=SANS, weight="800"))
    number(k, 78, 282, "#1f3578")
    tag(k, "Marine Corps League", RED, 15.5, 154, SANS, y=137)


@va("Marine Corps Reserve")
def marine_reserve(k):
    frame(k, "#fbfbfe", "#2f45c8", "#3a4cc8")
    k.add(circle(38, 78, 29, WHITE, stroke=INK, sw=1.5), circle(38, 78, 20.4, "#fbf4d4", stroke=INK, sw=1), g(ega("#e8c22c", "#3a2c08", "#e8c22c", "#fdfaf0"), 38, 78, .38),
          ins.arc_text("MARINE FORCES", 22.6, 0, 6.6, INK, cx=38, cy=78, span=130, family=SANS, weight="800"),
          ins.arc_text("RESERVE", 22.6, 180, 6.6, INK, cx=38, cy=78, span=74, inside=True, family=SANS, weight="800"))
    number(k, 78, 280, "#1a2350")
    tag(k, "U. S. MARINE RESERVE", "#5a78cc", 14, 162, ROMAN, y=137, weight="400")


@va("National Guard")
def national_guard(k):
    n, r = "#24447c", "#d83a44"
    frame(k, "#fbfcfd", r, r)
    k.add(circle(40, 80, 31, "#fdfdfd", stroke=n, sw=2.6), g(ok_art.militia(n, "#fdfdfd"), 20, 50, .99))
    number(k, 82, 268, "#1f3a7c", st=chars(k, 2, 3))
    tag(k, "NATIONAL GUARD", r, 17, 160, SANS, y=138)


@va("National Guard Retired")
def national_guard_retired(k):
    gr = "#1f8a3c"
    frame(k, "#fbfdfb", None, None)
    k.add(circle(38, 76, 28, "#fdfefd", stroke=gr, sw=2.4), g(ok_art.militia(gr, "#fdfefd"), 20.5, 48, .9), path("M8 98C22 112 54 112 68 98L72 108C56 124 20 124 4 108Z", gr),
          ins.arc_text("★ RETIRED ★", 66, 180, 8, WHITE, cx=38, cy=47, span=44, inside=True, family=SANS, weight="800"))
    k.over(lab(150, 29, "VIRGINIA", 21, gr, 124, HIGH, "600", ls=1))
    number(k, 78, 282, gr, y=42)
    tag(k, "NATIONAL GUARD", gr, 19, 184, HIGH, y=138, weight="600")


@va("Naval Aviator")
def naval_aviator(k):
    n = "#27317c"
    k.face = k.lin([(0, "#a9b6dc"), (.5, "#b9c5e4"), (1, "#a3b2dc")])
    stickers(k, "#6a7cb8", "#d6def0", y=16)
    w = "".join(path(f"M4 {-5 + i * 2.6}C14 {-9 + i * 2.8} 26 {-9 + i * 2.4} {38 - i * 5} {-7 + i * 2.4}C{30 - i * 4} {-3 + i * 2.2} 16 {-2 + i * 2.6} 4 {-1 + i * 2.4}Z", c, stroke="#5a3a10", sw=.6)
                for i, c in enumerate(("#c98a34", "#b9742a", "#a8601f")))
    k.over(g(w, 150, 18), g(w, 150, 18, -1, 1), line(150, 9, 150, 28, "#c98a34", 2.2), path("M142 22C144 28 156 28 158 22M146 12H154", "none", stroke="#c98a34", sw=2),
           path("M144 13H156V20C156 25 152 27 150 28C148 27 144 25 144 20Z", "#d8a044", stroke="#5a3a10", sw=.7), rect(144, 13, 12, 4, "#a8501f"))
    k.over(lab(141, 36, "NAVAL", 10.6, n, 44, SANS, "800", anchor="end"), lab(162, 36, "AVIATOR", 10.6, n, 52, SANS, "800", anchor="start"), virginia(n, y=119, h=20, w=136))
    number(k, 50, 250, "#332848", y=44, h=66)


@va("Navy Reserve")
def navy_reserve(k):
    gold, dk = "#dcab5a", "#7a5418"
    frame(k, GREY, "#3a5ea8", "#4a66ac")
    wing = path("M6 -4C14 -14 24 -16 32 -13C38 -10 42 -6 45 -6C41 0 36 1 32 1C30 6 25 8 20 7C17 12 11 12 6 10Z", gold, stroke=dk, sw=.9) + path("M10 0C18 -7 26 -9 34 -7M10 4C17 -1 24 -3 31 -2M10 8C15 5 20 3 24 4", "none", stroke=dk, sw=.7)
    # a gold eagle spread above crossed laurel, a plain shield on its breast
    k.add(g(wing + g(wing, 0, 0, -1, 1) + path("M-6 -8C-6 -15 6 -15 6 -8L8 4L0 12L-8 4Z", gold, stroke=dk, sw=.9) + path("M-3 -13C-4 -20 6 -20 6 -14L10 -12L5 -10Z", "#f3dca4", stroke=dk, sw=.8) +
            ins.shield_us(0, 4, 6, 7.5) + path("M-6 12L-12 20M6 12L12 20M-14 21C-6 16 6 16 14 21", "none", stroke=dk, sw=1.6), 38, 78, .74))
    number(k, 78, 282, "#27407c")
    tag(k, "U.S. NAVY RESERVE", "#2f4078", 15, 140, GOUDY, y=137.5, weight="400")


@va("Navy, U.S")
def navy(k):
    frame(k, "#f3f3f4", "#1f6cb0", "#1f7ab8")
    gr = "#c2c4c8"
    k.add(circle(150, 14, 9, "none", stroke=gr, sw=5), path("M150 22V136M116 40H184", "none", stroke=gr, sw=10), path("M100 92L108 78L120 92C116 94 112 96 111 98C116 114 132 126 150 130C168 126 184 114 189 98C188 96 184 94 180 92L192 78L200 92C198 118 176 140 150 146C124 140 102 118 100 92Z", gr),
          path("M158 4C176 24 128 44 142 66C150 80 168 86 152 108C142 122 128 128 132 140", "none", stroke="#b2b4b9", sw=4), path("M158 4C176 24 128 44 142 66C150 80 168 86 152 108C142 122 128 128 132 140", "none", stroke="#dcdde0", sw=2),
          ins.seal("navy", 41, 76, 27.5))
    number(k, 80, 278, "#1f3f80")
    tag(k, "U.S.   NAVY", "#26406f", 18, 142, GOUDY, y=138, weight="600")


def _strike_fighter():
    """A twin-tailed carrier fighter seen from above, nose right, about 52 by 66."""
    c, dk, lt = "#aab0ac", "#4a5048", "#cfd3cf"
    return (path("M19 26L3 21L2 23L16 29ZM16 37L-1 36L-1 38L17 40Z", "#7c8278", stroke=dk, sw=.8) +
            path("M20 0L24 0L29 16L32 20C42 16 50 15 54 17C52 24 42 29 32 32L26 36L22 48L8 62L6 61L14 40L15 32L17 25Z", c, stroke=dk, sw=.9) +
            path("M20 1L22 1L26 18L20 40L8 59L15 40L18 26Z", lt) + path("M24 26C32 22 44 18 53 17.6C48 24 38 29 26 31Z", "#6f7566", stroke=dk, sw=.6) +
            path("M24 22L36 16L34 20L26 25Z", "#22281f") + path("M40 20C44 18 48 17.4 51 18C49 20 45 22 41 23Z", "#b9beb8") +
            path("M25 34L32 32L30 37L26 39Z", "#22281f") + ellipse(30, 11, 1.6, 2.4, dk, rotate=60) + ellipse(20, 45, 2.6, 1.6, dk))


@va("Oceana Naval Air Station")
def oceana(k):
    b = "#1f47c4"
    frame(k, k.lin([(0, "#6f9be8"), (.3, "#a9c6f2"), (.7, "#e6eef9"), (1, "#f0f4fb")]), "#2236a8", "#3a52b8", dots=True, ink="#c9d6f4")
    k.add(g(_strike_fighter(), 13, 38, .95), g(_strike_fighter(), 28, 76, .8, rotate=14), rect(8, 116, 284, 26, b),
          "".join(path(f"M{x0} 142C{x0 + 4} 124 {x0 + 6 + b0} 106 {x0 + b0} {y}", "none", stroke="#d8b83a", sw=1.3) + "".join(ellipse(x0 + b0 + (1.8 if j % 2 else -1.8), y + j * 2.6, 2.3, 1.2, "#f0d44a", rotate=-50 if j % 2 else 50) for j in range(7))
                  for x0, b0, y in ((246, 8, 100), (254, 12, 88), (262, 8, 80), (270, 12, 92), (276, 10, 84), (282, 8, 98), (238, 4, 116))))
    number(k, 78, 280, "#22398c", y=41, h=64)
    k.over(lab(150, 128, "OCEANA", 13, "#f3dc4a", 62, ROMAN), lab(150, 140, "NAVAL AIR STATION", 12, "#f3dc4a", 134, ROMAN))


@va("Pearl Harbor Survivor")
def pearl_harbor(k):
    r = "#e0475a"
    frame(k, "#f9fafc", "#26346c", None, low=False)
    k.add(circle(42, 74, 32, "none", stroke=r, sw=1.4), circle(42, 74, 22, "none", stroke=r, sw=1),
          ins.arc_text("PEARL HARBOR SURVIVORS", 25, 0, 7.6, r, cx=42, cy=74, span=190, family=SANS, weight="800"),
          ins.arc_text("DEC. 7, 1941", 25, 180, 6.6, r, cx=42, cy=74, span=92, inside=True, family=SANS, weight="800"),
          # an eagle stooping over the harbor
          path("M22 70C28 62 38 60 46 66C50 58 58 56 63 60C60 64 58 68 54 72C58 74 60 78 61 82L52 79C46 84 38 84 34 80L26 84L29 77C25 76 23 73 22 70Z", "#fbeef0", stroke=r, sw=1.3),
          path("M28 70C34 66 40 68 44 72M52 62C50 66 48 70 47 74M36 76C40 78 44 78 48 76M22 90C30 86 36 92 44 88C50 86 56 90 62 88", "none", stroke=r, sw=1), circle(27, 69.6, .8, r))
    number(k, 92, 266, "#26346c", st=chars(k, 2, 3))
    tag(k, "PEARL  HARBOR  SURVIVOR", "#2b3f86", 17, 268, GOUDY, y=131, weight="400")


@va("Special Forces Association")
def special_forces(k):
    frame(k, k.lin([(0, "#e3e9e6"), (.4, "#d6ded6"), (.75, "#8ba08a"), (1, "#5c7560")]), "#2f55b0", "#4a66a8", low=True)
    k.add(path("M8 84C6 78 8 70 14 66C24 56 42 50 54 54C64 58 66 68 62 78C54 80 46 78 38 80C28 82 18 90 10 88Z", "#2c4a3a", stroke="#14241c", sw=1.2), path("M9 84C20 80 28 76 38 74C48 72 56 74 62 74L62 79C54 81 46 79 38 81C28 83 18 91 10 88Z", "#121a16"),
          path("M16 68C24 62 36 58 46 58", "none", stroke="#5d7d6a", sw=1.2), path("M40 58H53V70C53 74 49 76 46.5 77C44 76 40 74 40 70Z", "#d83a34", stroke="#e8c45a", sw=1), path("M46.5 61V73M42.6 65H50.4", "none", stroke="#f0d27a", sw=1.6))
    number(k, 78, 282, "#24406c")
    tag(k, "Special Forces Association", "#1c2a2e", 16, 162, ROMAN, y=139.5, style="italic", weight="400")


@va("Support Women Veterans")
def women_veterans(k):
    n, r = "#24508f", "#d8323a"
    frame(k, "#f4f5f7", "#1f6cae", None)
    k.over(rect(23, 26, 28, 7.6, "#1f6cae"), rect(253, 26, 28, 7.6, "#1f6cae"))
    k.add(lab(45, 66, "Virginia", 13, n, 46, "'Trajan Pro',Georgia,'Times New Roman',serif"), rect(22, 69, 46, 1.6, r), lab(45, 80, "WOMEN", 10.4, n, 46, SANS, "800"), lab(45, 89.6, "VETERANS", 9.4, n, 46, SANS, "800"),
          rect(22, 92.4, 46, 7, r), lab(45, 98.2, "LEAD THE WAY", 5.8, WHITE, 41, ROMAN))
    number(k, 80, 282, serif=False, s=7)
    k.over(lab(153, 134, "Support Women Veterans", 11.4, r, 122, SANS), rect(92, 138.8, 78, 1.6, n), lab(194, 142, "dvs.virginia.gov", 7, n, 42, SANS))


@va("U.S. 3rd Infantry Regiment")
def old_guard(k):
    n, gold = "#2438a4", "#ecd43a"
    frame(k, "#fdfdfe", "#2a3ac8", "#2a3ac8")
    k.add(path("M22 50L70 98M70 50L22 98", "none", stroke=INK, sw=2.2), circle(46, 76, 21, gold, stroke=INK, sw=1.4), circle(46, 76, 14.6, WHITE, stroke=INK, sw=1),
          ins.arc_text("NOLI ME TANGERE", 16.2, 180, 4.8, INK, cx=46, cy=76, span=170, inside=True, family=SANS, weight="800"),
          path("M35 66H57V78C57 85 51 88 46 91C41 88 35 85 35 78Z", WHITE, stroke=INK, sw=1), path("M35 66H57V73H35Z", n), path("M46 73V91M35 78C35 85 41 88 46 91V78Z", RED), path("M40 78H57L56 82H36Z", n), star(46, 69.6, 2.4, WHITE),
          # the old cocked hat with its plume, above
          path("M34 50C36 42 44 38 50 40C56 40 60 45 60 50C52 47 42 47 34 50Z", INK), path("M46 40C44 32 52 30 56 34C52 34 50 38 51 41Z", INK), path("M36 49C44 45.6 52 45.6 58 48.6", "none", stroke="#c8d0e8", sw=.9))
    number(k, 82, 282, "#1b2a8c", y=41, h=62)
    bl = "'UnifrakturCook','Old English Text MT','Engravers Old English BT','Goudy Text MT',Georgia,serif"
    k.over(lab(150, 122, "3rd U.S. Infantry Regiment", 11.6, "#24389c", 132, bl), lab(150, 134, "(The Old Guard)", 11.6, "#24389c", 78, bl))


@va("USS Cole")
def uss_cole(k):
    n, gold = "#232f78", "#e9bf3e"
    frame(k, "#eef1f7", "#2f45b8", "#4a5cc0")
    ln = "#b3bfdd"
    k.add(path("M96 118H278L292 104L270 106H250V98H238V88H226L222 74H214V88H206V80H196V94H178V104H150L146 98H132V106H98L88 104Z", "none", stroke=ln, sw=1.3), path("M218 74V52M210 60H226M202 80V66M196 72H208M182 94V84M88 122C130 126 230 116 294 122M100 110H280M140 98V90M160 104V96H172V104", "none", stroke=ln, sw=1),
          ellipse(42, 74, 25, 34, INK), ellipse(42, 74, 24, 33, n), ellipse(42, 74, 17.4, 26, WHITE), ellipse(42, 74, 16.4, 25, "#24449c"),
          ins.arc_text("USS COLE", 19, 0, 6, "#f0d060", cx=42, cy=66, span=96, family=SANS, weight="800"), ins.arc_text("DDG 67", 18.6, 180, 5.4, "#f0d060", cx=42, cy=82, span=72, inside=True, family=SANS, weight="800"),
          path("M31 56L42 60L53 56L49 66L55 72L47 74L42 84L37 74L29 72L35 66Z", gold, stroke="#5a3a08", sw=.8), path("M33 82H51V90C48 94 45 96 42 97C39 96 36 94 33 90Z", "#d8303a", stroke=WHITE, sw=.8), circle(42, 68, 4.4, "#d8303a", stroke=WHITE, sw=.7), path("M32 90L52 78M52 90L32 78", "none", stroke=gold, sw=1.3),
          lab(42, 121, "OCT 12, 2000", 8, n, 54, SANS))
    number(k, 82, 284, "#222e6a")
    tag(k, "Remember the USS COLE", "#c83a44", 19, 156, "'Times New Roman Condensed','Times New Roman',serif", y=138.5, weight="400")


@va("Veteran Armed Forces")
def veteran_armed_forces(k):
    r = "#e03a48"
    frame(k, "#e9eff6", "#2f62b0", "#4a72b4")
    k.add("".join(lab(24, 62 + i * 28, ch, 23, r, 15 if ch != "E" else 13, SANS, "600") for i, ch in enumerate("VET")))
    number(k, 62, 264, "#2a4a84")
    tag(k, "ARMED FORCES", r, 19, 158, SANS, y=139, weight="600")


@va("Veterans of Foreign Wars")
def vfw(k):
    m = "#8c2c34"
    frame(k, "#e9eff3", "#2f66ae", "#3f70b2")
    arm = path("M-7 -10L-13 -27C-8 -25 -4 -25 0 -28C4 -25 8 -25 13 -27L7 -10Z", m, stroke="#4a1218", sw=1.2) + path("M-4.4 -12L-8 -22M4.4 -12L8 -22M0 -12V-23", "none", stroke="#c88a8a", sw=.8)
    ray = poly([(-3, -12), (0, -26), (3, -12)], "#b4646a", stroke="#4a1218", sw=.7)
    k.add(g("".join(g(ray, rotate=a) for a in (45, 135, 225, 315)) + "".join(arm if a == 0 else g(arm, rotate=a) for a in (0, 90, 180, 270)), 40, 79, 1),
          circle(40, 79, 14.4, "#2f4f94", stroke="#e9d9c0", sw=1), circle(40, 79, 9, "#c9d6ea", stroke="#4a1218", sw=.7), g(ins.eagle_up("#7a4a2a", "#2a1a10", shield=True), 40, 80, .15),
          ins.arc_text("VETERANS OF FOREIGN WARS OF THE U.S.", 10.6, 0, 3.2, WHITE, cx=40, cy=79, span=330, family=SANS, weight="800"))
    number(k, 80, 283, "#2a4a80")
    caps(k, "VETERANS OF FOREIGN WARS", 150, 138, 164, 14.5, "#a8343e", ROMAN, "400")


@va("Vietnam Veterans of America")
def vva(k):
    b, r = "#2f62c0", "#d8303c"
    frame(k, "#fbfcfe", "#2f62c4", "#2f62c4")
    k.add(circle(37, 80, 27, WHITE, stroke=b, sw=1.8), circle(37, 80, 17, "#f0c22c", stroke="#2f8a4a", sw=1.6), clip(k, "M37 64A16 16 0 1 0 37.1 64Z", "".join(rect(30 + i * 5.2, 62, 2.6, 36, r) for i in range(3)) + rect(20, 62, 4, 36, "#2f8a4a") + rect(50, 62, 4, 36, "#2f8a4a")),
          ins.arc_text("VIETNAM VETERANS", 20, 0, 7, r, cx=37, cy=80, span=180, family=SANS, weight="800"), ins.arc_text("OF AMERICA", 20, 180, 6.8, r, cx=37, cy=80, span=100, inside=True, family=SANS, weight="800"))
    number(k, 80, 284, "#1f3f88")
    tag(k, "VIETNAM VETERANS OF AMERICA", "#2a4aa8", 11.4, 170, SANS, y=135)


@va("Virginia Defense Force")
def defense_force(k):
    b, r = "#2447c0", "#e02c34"
    frame(k, "#fbfcfd", None, None)
    stickers(k, b, y=18)
    k.over(clip(k, "M45 5H254V31H45Z", rect(45, 5, 209, 26, "#e9ebf0") + "".join(path(f"M92 {4 + i * 7}C140 {-2 + i * 7} 200 {12 + i * 7} 256 {4 + i * 7}V{7.6 + i * 7}C200 {15.6 + i * 7} 140 {1.6 + i * 7} 92 {7.6 + i * 7}Z", "#b8323c") for i in range(5)) +
                rect(45, 5, 50, 26, "#26356c") + "".join(star(x, y, 4.4, "#eef1f7", rot=q) for x, y, q in ((54, 12, -80), (66, 22, -100), (78, 11, -90), (88, 23, -70), (54, 27, -90))) + rect(45, 5, 209, 26, "none", stroke="#30304a", sw=1.4)))
    script = "'Brush Script MT','Segoe Script',cursive"
    k.over(text(150, 27, "Virginia", 26, WHITE, "700", script, style="italic", fit=108, stroke=WHITE, sw=4), text(150, 27, "Virginia", 26, r, "700", script, style="italic", fit=108))
    k.add(path("M12 50C26 50 32 46 37 43C42 46 48 50 62 50V84C62 98 48 108 37 115C26 108 12 98 12 84Z", b, stroke=INK, sw=1), path("M16.6 54C27 54 33 50 37 48C41 50 47 54 57.4 54V84C57.4 95 46 104 37 109.6C28 104 16.6 95 16.6 84Z", "#d8232c"),
          lab(37, 64, "VIRGINIA", 8.4, WHITE, 34, SANS, "800"), circle(37, 80, 11, WHITE, stroke=INK, sw=.8), path("M37 69C44 72 45 79 37 80C29 81 30 88 37 91C28 90 24 82 27 76C29 72 33 69 37 69Z", b), circle(33, 76, 2.2, "#d8232c"), circle(41, 85, 2.2, b),
          ins.arc_text("DEFENSE FORCE", 40, 180, 5.4, WHITE, cx=37, cy=61, span=46, inside=True, family=SANS, weight="800"))
    number(k, 78, 282, "#22428a")
    tag(k, "VIRGINIA DEFENSE FORCE", "#2447c0", 14.4, 160, "Rockwell,'Bookman Old Style',Georgia,serif", y=138.6)
