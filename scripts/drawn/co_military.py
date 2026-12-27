"""Colorado's military, veteran and medal plates, on the mountain frame of co.py."""

import math

import insignia as ins
import medals
from co import ROUND, big_c, digits, plate
from fitted import fit
from greatlakes import INK, WHITE, seal
from insignia import arc_text, wave
from kit import SLAB, circle, drawn, g, line, path, pine, poly, rect, star
from lettering import lab

BLUE_RULES = dict(rules=("#e0503c", "#c8d4e4"), band="#1f4a9c")
ROYAL_RULES = dict(rules=("#e8702c", "#c8d0e4"), band="royal")


def flag(x=132, y=50, w=42, h=27, pole=True, stars=True, r=8):
    return g(wave(0, 0, w, h, .1, 0, .9, stars=stars), x, y, rotate=r) + (line(x - 1, y - 4, x + 3, y + 48, "#b8923a", 1.8) + circle(x - 1, y - 5, 1.8, "#d8b24a") if pole else "")


def award(design, name, words, sky="blue", s=1.0, w=None, y=47, tone=None, **kw):
    kw = {**(ROYAL_RULES if sky == "royal" else BLUE_RULES), **kw}
    plate(design, sky, medals.medal(name, 150, y, s, **(tone or {})), words, cap=dict(w=w) if w else None, **kw)


award("Bronze Star", "bronze_star", "BRONZE STAR", "royal", .98, 102)
award("Bronze Star for Valor", "bronze_star", "BRONZE STAR OF VALOR", "royal", .98, 154, tone=dict(v=True))
award("Distinguished Service Cross", "dsc", "DISTINGUISHED SERVICE CROSS", "royal", 1, 168)
award("Navy Cross", "navy_cross", "NAVY CROSS", "blue", 1, 86)
award("Purple Heart", "purple_heart", "PURPLE HEART", "purple", 1, 104, rules=("#e2c83a",), band="purple")
award("Air Force Cross", "af_cross", "AIR FORCE CROSS", "blue", 1, 124)
award("Distinguished Flying Cross", "dfc", "DISTINGUISHED FLYING CROSS", "blue", 1, 192)
award("Silver Star", "silver_star", "SILVER STAR", "blue", 1, 98)
plate("Medal of Honor", "blue", fit("insignia._m_moh_army", 150, 86, h=48) + path("M138 50C142 54 146 54 150 50C154 54 158 54 162 50L160 62H140Z", "#a8483c", stroke="#5a1c14", sw=1), "MEDAL OF HONOR", cap=dict(w=124, size=12), **BLUE_RULES)

for name, kind, words in (("Fallen Army", "army", "FALLEN SOLDIER"), ("Fallen Marine", "marine", "FALLEN MARINE"), ("Fallen Air Force", "air", "FALLEN AIRMAN"), ("Fallen Coast Guard", "coast", "FALLEN GUARDSMAN"), ("Fallen Navy", "navy", "FALLEN SAILOR")):
    navy = kind == "navy"
    plate(name, [(0, "#4a2a5c"), (1, "#3b1a66")], circle(150, 78, 28, "#d8b04a") + seal(kind, 150, 78, 27), words, rules=("#e0a53a",), band="#371a5c", cap=dict(w=138 if kind == "coast" else 108, size=12),
          sky_art="".join(star(x, y, 5.6, "#e4c79a") for x, y in ((20, 24), (58, 24), (242, 24), (280, 24), (150, 39))), style="XXX X00" if navy else "000 XXX")


def four_leaves(k):
    leaf = path("M0 -4C-6 -6 -11 -10 -8 -14C-11 -16 -10 -20 -6 -20C-6 -24 -2 -27 0 -29C2 -27 6 -24 6 -20C10 -20 11 -16 8 -14C11 -10 6 -6 0 -4Z", "#3f7a3c", stroke="#1c3f1c", sw=.8)
    return poly([(150, 42), (186, 76), (150, 110), (114, 76)], "#c9b77e", stroke=INK, sw=2.4) + "".join(g(leaf, 150, 76, 1.06, rotate=a) for a in (0, 90, 180, 270)) + circle(150, 76, 5, "none", stroke="#1c3f1c", sw=1.6)


plate("4th Infantry", [(0, "#cdb47c"), (1, "#c4a868")], four_leaves, "4th INFANTRY DIVISION", rules=("#3a6a8c", "#4a9a6c"), band="#c4a868", hd=("#d9c89c", "#4a4a4c"), cap=dict(w=156, size=12))
plate("Civil Air Patrol", "#14306c", path("M150 48L176 54C176 82 170 98 150 108C130 98 124 82 124 54Z", "#1a2f7a") + poly([(150, 56), (172, 95), (128, 95)], WHITE) + "".join(g(path("M0 0C-4 -5 -4 -12 0 -17C4 -12 4 -5 0 0Z", "#c8202e"), 150, 82, rotate=a) for a in (0, 120, 240)) + circle(150, 82, 2, "#c8202e"), "CIVIL AIR PATROL", rules=("#14306c",), band="#a31c26", hd=(WHITE, "#14306c"), cap=dict(w=118, size=12))
plate("Honorably Discharged Veteran", [(0, "#3f9ad4"), (.5, "#1f64ac"), (1, "#1f4a9c")], circle(150, 76, 27, WHITE, stroke="#2a3a6c", sw=1.2) + g(ins.eagle_up("#6a4a2a", "#2a1c10"), 150, 82, .54) + circle(150, 56, 5, "#2a4a9c", stroke="#c9a23a", sw=1), "HONORABLY DISCHARGED VETERAN", cap=dict(w=190), **BLUE_RULES)
plate("Disabled Veteran", "royal", lab(141, 74, "D", 36, "#2a3f9c", 23, "'DIN Condensed','Arial Narrow',Arial,sans-serif", "900") + lab(158, 104, "V", 36, "#2a3f9c", 25, "'DIN Condensed','Arial Narrow',Arial,sans-serif", "900"), "DISABLED VETERAN", cap=dict(w=134, size=12), **ROYAL_RULES)
plate("Pearl Harbor", "blue", flag(130, 54, 44, 29), "PEARL HARBOR SURVIVOR", cap=dict(w=154), **BLUE_RULES)
plate("Prisoner of War", "blue", flag(132, 52, 42, 26) + lab(150, 108, "POW", 16, INK, 26, "'DIN Condensed','Arial Narrow',Arial,sans-serif", "400"), "LEST THEY BE FORGOTTEN", cap=dict(w=162), **BLUE_RULES)
plate("Submarine Service", "#1a8ed4", fit("medals.dolphins", 150, 74, w=62), "SUBMARINE SERVICE", rules=("#8d9bb0",), band="#0f8ad0", style="XXX X00", hd=(WHITE, "#1a8ed4"), cap=dict(w=124))
plate("U.S. Air Force", "blue", "".join(g(path("M4 28L2 16L-10 6L-34 -26L-14 -8L-30 -30L-6 -10L6 8L8 24ZM-28 -8L-10 12L-4 14L0 22L-14 14Z", "#2a66b0", stroke="#14406e", sw=.7), 150 + d * 4, 78, d, 1) for d in (1, -1)) + circle(150, 88, 4.6, "#2a66b0") + path("M150 94L141 107L150 102L159 107Z", "#2a66b0"), "U.S. AIR FORCE", cap=dict(w=108, size=12), **BLUE_RULES)


def tenth(k):
    return rect(129, 58, 42, 50, "#26357c", rx=13, stroke="#d8d4c8", sw=2) + path("M137 66L163 102M163 66L137 102", "none", stroke="#d8302c", sw=6.4) + path("M134 60C140 48 160 48 166 60L162 57C156 53 144 53 138 57Z", "#26357c", stroke="#26357c", sw=5) + arc_text("MOUNTAIN", 15, 0, 5.4, WHITE, span=106, cx=150, cy=67)


plate("U.S. Army 10th Mountain Division", "royal", tenth, "10th MOUNTAIN DIVISION", rules=("#d8302c",), band="#1c2c80", hd=(WHITE, "#1c2c80"), cap=dict(w=156, size=12))
plate("U.S. Coast Guard", "blue", path("M136 50H176L164 106H124Z", "#d8302c") + path("M130 50H136L124 106H118Z", "#1f4a9c") + circle(148, 78, 22, WHITE, opacity=.35) + fit("medals.coast_ring", 148, 78, h=44, c="#2a4a9c"), "U.S. COAST GUARD", rules=("#e0503c",), band="royal", cap=dict(w=128, size=12))
plate("U.S. Navy", [(0, "#8aa8d8"), (.5, "#3f6cb0"), (1, "#2f64a8")], circle(150, 78, 27, "#d8b04a") + seal("navy", 150, 78, 26), "U.S. NAVY", rules=("#e0503c", "#c8d4e4"), band="#1f62a4", style="XXX X00", hd=(WHITE, "#4a70a8"), cap=dict(w=66, size=12))
plate("U.S. Navy Seabees", [(0, "#8aa8d8"), (.5, "#3f6cb0"), (1, "#2f64a8")], circle(150, 78, 26, "#1f4a9c", stroke="#d8b04a", sw=2) + g(fit("mascots.stinger", 0, 0, h=36, gold="#f0c02c", dk=INK), 150, 77) + arc_text("SEABEES", 19.6, 180, 6, "#f0c02c", span=90, cx=150, cy=78, inside=True), "SEABEES", rules=("#e0503c", "#c8d4e4"), band="#1f62a4", style="XXX X00", hd=(WHITE, "#4a70a8"), cap=dict(w=46, size=10))
plate("USS Colorado", "#0f3f74", circle(150, 77, 30, WHITE, stroke="#14406e", sw=1.6) + path("M124 62A30 30 0 0 1 176 62ZM124 92A30 30 0 0 0 176 92Z", "#14406e") + big_c(148, 77, 22) + path("M134 78C144 72 164 72 180 78C166 82 146 82 134 78ZM154 74V68H162V74Z", "#8a9cb0", stroke="#3a4a5c", sw=1), "USS COLORADO (SSN 788)", rules=("#c9a23a",), band="#0f3a70", hd=(WHITE, "#0f3f74"), cap=dict(w=156, size=12))

IRAQ = [(-14, -22), (2, -26), (12, -14), (10, -2), (22, 8), (28, 20), (18, 22), (6, 24), (-12, 8), (-26, 0), (-22, -10)]
AFG = [(-34, 2), (-30, -14), (-18, -12), (-4, -22), (8, -20), (20, -26), (34, -28), (24, -20), (18, -8), (12, 6), (-2, 16), (-4, 26), (-22, 26), (-28, 14)]


def service(design, sky, art, words, w, **kw):
    plate(design, sky, art, words, cap=dict(w=w, size=10.8, **kw.pop("capt", {})), **{**dict(rules=("#e2c04a",), band="#26409a"), **kw})


service("Veteran of Iraq War", [(0, "#8a90c4"), (.5, "#3a4a9c"), (1, "#2c3c94")], poly([(150 + x, 78 + y) for x, y in IRAQ], WHITE, stroke="#6a6e74", sw=1) + medals.medal("iraq", 150, 48, .92), "VETERAN OF THE IRAQ WAR", 116)
service("Veteran of Afghanistan War", "royal", poly([(150 + x, 78 + y) for x, y in AFG], WHITE, stroke=INK, sw=1.4) + medals.medal("afghanistan", 152, 48, .92), "VETERAN OF THE AFGHANISTAN WAR", 150, rules=("#e0503c",))
service("Veteran of World War II", "violet", medals.medal("ww2", 150, 47, 1), "WORLD WAR II VETERAN", 142, rules=("#e0503c",), band="purple")
service("Veteran of Operation Desert Storm/Shield", [(0, "#e2bc6a"), (1, "#d2a04a")], ins.bar(118, 66, 64, 15, ins.MEDAL_RIBBON["southwest_asia"]), "OPERATIONS DESERT SHIELD/STORM", 200, rules=(INK,), band="#d2a656", hd=("#ecd9a4", "#5a4a24"),
        sky_art=path("M6 26L40 18L56 22L74 24L58 28L46 38L30 34Z", "#2a2a2c") + path("M248 28L252 20H270L274 24H282L284 28H290V36H246V30ZM250 24L226 20", "#4a4234", stroke="#2a241a", sw=1.4) + "".join(circle(x, 37, 3.4, "#2a241a") for x in range(250, 290, 8)))


def huey(k):
    return flag(128, 50, 48, 30, stars=False, r=4) + path("M136 90C138 82 150 80 160 82L176 84L180 80L181 88L162 92C156 98 142 98 136 90Z", "#24281c") + path("M130 78L176 74", "none", stroke="#24281c", sw=1.8) + line(152, 76, 152, 82, "#24281c", 2) + path("M136 102H164M142 97V102M156 96V102", "none", stroke="#24281c", sw=1.6) + rect(141, 85, 7, 6, "#c9d3c0")


plate("Vietnam Veteran", "blue", huey, "VIETNAM VETERAN", cap=dict(w=130, size=13, fill="#2f6a3c"), **BLUE_RULES)
plate("Korean War Veteran", "blue", path("M150 50L166 46L172 54L162 62L156 72L166 78L170 92L160 100L150 102L146 90L150 80L142 74L136 66L144 60Z", "#f0dc3a", stroke=INK, sw=1.2, join="round") + "".join(lab(154, 62 + i * 8, c, 7, INK, None) for i, c in enumerate("KOREA")) + lab(128, 78, "25 June", 5.4, INK, 17) + lab(128, 84, "1950", 5.4, INK, 12) + lab(177, 76, "27 July", 5.4, INK, 15) + lab(178, 82, "1953", 5.4, INK, 12) + lab(150, 109, "The Forgotten War", 6.4, INK, 50), "KOREAN WAR VETERAN", cap=dict(w=150, size=12), **BLUE_RULES)
plate("National Guard", "blue", fit("honors.minuteman", 150, 78, h=64, hat=INK, coat="#2a4a9c", vest="#e4d9c0", legs="#8a6a48") + "".join(path(f"M{x} {y}L{x + d * 14} {y - 5}L{x + d * 9} {y}L{x + d * 15} {y + 5}L{x + d * 6} {y + 3}L{x + d * 2} {y + 6}Z", INK) for x, y, d in ((120, 66, 1), (180, 64, -1))), "NATIONAL GUARD", cap=dict(w=120, size=12), **BLUE_RULES)
plate("U.S. Army", [(0, "#f08a7a"), (.4, "#ec4a34"), (1, "#ea4430")], circle(150, 78, 27, "#d8b04a") + seal("army", 150, 78, 26), "U.S. ARMY", rules=(INK,), band="#c49a3c", hd=("#f2cfc4", "#6a2a20"), cap=dict(w=68, size=12))
plate("U.S. Army Special Forces", [(0, "#2a94dc"), (1, "#3f9ae0")], path("M150 46C164 48 174 58 174 74C174 92 162 104 150 109C138 104 126 92 126 74C126 58 136 48 150 46Z", INK, stroke="#b9bcc2", sw=1.4) + path("M130 58L170 90M170 58L130 90", "none", stroke="#d9dbe0", sw=2.6) + path("M150 50L153 56V88H147V56ZM141 88H159V91H141ZM148 91H152V101H148Z", "#e6e8ec", stroke="#55585f", sw=.6) + arc_text("DE OPPRESSO LIBER", 21, 180, 6, "#e6e8ec", span=120, cx=150, cy=78, inside=True), "U.S. ARMY SPECIAL FORCES", rules=("#d8302c",), band="#0c0c0e", hd=("#f2e23a", "#4a4a1c"), cap=dict(w=130))
plate("U.S. Marine Corps", [(0, "#f08a7a"), (.4, "#ec4a34"), (1, "#ea4430")], fit("insignia.egA", 150, 72, h=52, c="#b8862c", dk="#5a1c10", globe="#c8482c") + arc_text("SEMPER FIDELIS", 40, 180, 7.6, INK, span=88, cx=150, cy=66, inside=True), "U.S. MARINE CORPS", rules=("#e8b23a",), band="#ea4430", hd=("#f2cfc4", "#6a2a20"), cap=dict(w=132, size=12))
plate("U.S. Space Force", "#2b2a2c", fit("medals.space_delta", 150, 76, h=62, word=False), "UNITED  STATES  SPACE  FORCE", rules=(), band="#2b2a2c", ground="#e9e8e6", style="XXX X00", hd=(WHITE, "#2b2a2c"), cap=dict(w=172, family=ROUND, size=9.6), foot=128, sky_art=star(264, 20, 6, WHITE) + g(rect(-3, -3, 6, 6, WHITE) + rect(-12, -3, 7, 6, WHITE) + rect(5, -3, 7, 6, WHITE), 30, 20, rotate=-40))


def eagle_ring(cx, cy, r=25):
    """A ring of red stars round a dark eagle with a woman's profile on its breast."""
    wings = path("M0 -6C-8 -14 -16 -16 -21 -13C-19 -11 -20 -9 -22 -8C-20 -6 -20 -4 -21 -2C-18 0 -18 3 -18 5C-14 6 -13 10 -11 12C-6 12 -4 15 0 19C4 15 6 12 11 12C13 10 14 6 18 5C18 3 18 0 21 -2C20 -4 20 -6 22 -8C20 -9 19 -11 21 -13C16 -16 8 -14 0 -6Z", "#1f3f36", stroke="#0f1f1a", sw=.8)
    face = path("M2 -4C-4 -5 -7 0 -5 5C-4 8 -5 10 -7 12H4L3 8C6 8 6 6 6 4L7.6 2.6L6 0C6 -2 5 -3.6 2 -4Z", "#e4ede6")
    ring = "".join(star(round(cx + r * c, 1), round(cy + r * s, 1), 2.6, "#c8202e") for c, s in ins_ring(14))
    return ring + g(wings + path("M-16 -9L-8 -3M-15 -4L-8 1M16 -9L8 -3M15 -4L8 1", "none", stroke="#7a9a8c", sw=1) + face, cx, cy, .92)


def ins_ring(n):
    return [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)) for i in range(n)]


@drawn("Colorado", "Disabled Women Veteran")
def disabled_women(k):
    k.face = "#e6eaee"
    k.add(rect(0, 0, 300, 24, "#dfe5ea"), rect(0, 23, 300, 18, "#1c3a78"), rect(0, 120, 300, 5, "#1c3a78"), rect(0, 114, 300, 6, "#d8202c"), rect(0, 126, 300, 24, "#dfe5ea"))
    k.add(path("M0 58L30 46L60 52L88 43L120 54L150 48L200 44L240 54L270 46L300 56V112H0Z", "#cdd3d9"), eagle_ring(148, 78))
    k.over(lab(150, 18, "DISABLED WOMAN VETERAN", 14, "#e8dc2c", 178, "'DIN Alternate','Arial Narrow',Arial,sans-serif", "700", stroke="#2a2a1c", sw=1.6), lab(150, 143, "COLORADO", 16, INK, 104, ROUND, "900"))
    digits(k, "XXX X00", 6, 296, 43, 70, 9.4)


plate("U.S. Women Veterans", "#c8202e", eagle_ring(150, 80, 21), None, rules=(), style="XXX X00", hd=("#1f1f22", WHITE),
      sky_art=rect(0, 0, 300, 60, "#d8302c") + path("M50 8C120 0 200 26 300 14V26C200 38 120 12 50 20ZM60 34C130 26 200 48 300 36V48H60Z", WHITE) + path("M0 0H62L76 56H0Z", "#2f5fa8") + "".join(star(x, y, 5, WHITE) for x, y in ((12, 12), (34, 14), (54, 10), (22, 30), (46, 32), (64, 36), (10, 46))),
      over=lambda k: k.over("".join(pine(x, 149, h, c) for x, h, c in ((4, 32, "#3f8a48"), (18, 40, "#1f4a2c"), (34, 34, "#2f7a3c"), (48, 26, "#5aa05c"), (62, 18, "#1f4a2c"), (222, 18, "#5aa05c"), (236, 26, "#1f4a2c"), (252, 36, "#3f8a48"), (270, 42, "#1f4a2c"), (288, 34, "#2f7a3c"))), lab(150, 126, "WOMAN VETERAN", 10, "#b8202c", 96, SLAB, "900")))
