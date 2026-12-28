"""New Mexico's veteran, police, fire and college plates; the frame and the
other plates are in nm.py. The veteran base is navy inside a yellow border
that drops a tab at the top centre and a sticker panel at the lower right."""

import math

import insignia as ins
import medals
from clubs import fire_union
from fitted import fit
from greatlakes import INK, WHITE
from kit import OLDSERIF, SANS, circle, g, line, path, rect, star
from lettering import lab
from newengland import stack
from nm import CHANCERY, IMPACT, SLAB, nm, notch, number, outline, plate, side, slots, yellow, zia

NAVY, LEMON = "#23315f", "#f1e52b"


# ------------------------------------------------------------------ veterans

def navy(k, art, chars, x0, x1, letters="", lx=110, script="", sw_=(150, 180), tab="", home="New Mexico USA", panel=None, y=25, h=67, ly=(25, 91), lw=16, ls=3.6, edge="#cfd2c0", field=NAVY, sy=109, hy=134):
    k.face = LEMON
    k.add(path("M8 4H76V13Q76 18.5 82 18.5H219Q225 18.5 225 13V4H292Q296 4 296 8V113Q296 117 292 117H254Q247 117 247 124V142Q247 146 243 146H8Q4 146 4 142V8Q4 4 8 4Z", field, stroke="#141c3c", sw=.8), art)
    if tab:
        k.add(lab(150, 15, tab, 12, "#d0402c", None, CHANCERY, style="italic", stretch=1.0))
    if chars:
        number(k, chars, x0, x1, y, h, 6.8, LEMON, edge, edge_w=.7)
    if letters:
        stack(k, letters, lx, ly[0], ly[1], lw, ls, LEMON, .84)
    if script:
        k.over(lab(sw_[0], sy, script, 14, LEMON, sw_[1], CHANCERY, "400", style="italic"))
    c = dict(fill="#d23a22", stroke=LEMON, sw=2.6) if home.endswith("USA") else dict(fill=LEMON)
    k.over(lab(150 if home.endswith("USA") else 148, hy, home, 17, c.pop("fill"), 154 if home.endswith("USA") else 138, CHANCERY, "700", style="italic", **c))
    if panel == "dash":
        k.over(rect(260, 121, 15, 4.6, INK))
    elif panel:
        k.over(lab(271, 135, panel, 5.6, "#c8402c", 40, SANS))
    slots(k, "#14204a")


def branch(design, word, letters, art, mark="star", **kw):
    @nm(design)
    def paint(k):
        navy(k, art, k.number(4), 92, 236, letters, script="Armed Forces Veteran", sw_=(148, 236), home="New Mexico", panel="dash", y=26, h=62, lx=260, ly=(30, 87), lw=19, ls=4.6, field="#141d4e", sy=104, hy=121, edge="#5a5a2a", **kw)
        flank = {"star": lambda x: star(x, 11, 3.6, "#d0402c"), "anchor": lambda x: fit("medals.anchors", x, 11, h=7, c="#d0402c", paper=LEMON), "disc": lambda x: circle(x, 11, 2.8, "#d0402c")}[mark]
        w = max(28, len(word) * 5.4)
        k.add(lab(148, 14.6, word, 9.6, "#d0402c", w, CHANCERY, "700", style="italic"), flank(148 - w / 2 - 11), flank(148 + w / 2 + 11))
    return paint


branch("Air Force Veteran", "Air Force", "AF", ins.seal("air", 47, 56, 32))
branch("Army Veteran", "Army", "AR", ins.seal("army", 47, 56, 32))
branch("Coast Guard Veteran", "Coast Guard", "CG", fit("medals.coast_ring", 47, 56, h=68), "anchor")
branch("Marine Veteran", "Marine Corps", "MC", ins.egA(50, 52, .55, c="#e8dcb0", dk="#3a3420"), "disc")


@nm("Navy Veteran")
def navy_veteran(k):
    navy(k, ins.seal("navy", 47, 56, 32), k.number(4) + "N", 92, 270, script="Armed Forces Veteran", sw_=(148, 236), home="New Mexico", panel="dash", y=26, h=62, field="#141d4e", sy=104, hy=121, edge="#5a5a2a")
    k.add(lab(148, 14.6, "Navy", 9.6, "#d0402c", 28, CHANCERY, "700", style="italic"), "".join(fit("medals.anchors", x, 11, h=7, c="#d0402c", paper=LEMON) for x in (120, 176)))


def shield_eagle(cx, cy, w, c="#c4c3bb", dk="#26282e"):
    """An engraved eagle, wings raised, over a U.S. shield."""
    o = ins.eagle_up(c, dk, "#f2f1ea", "#b9b4a0", shield=False)
    barbs = "".join(path(f"M{8 + i * 6} {-10 - i * 4}L{16 + i * 6} {-4 - i * 3}M{12 + i * 6} {-18 - i * 4}L{20 + i * 5} {-12 - i * 4}", "none", stroke=dk, sw=.7) for i in range(4))
    o += barbs + g(barbs, s=-1, sy=1) + path("M-14 16L-24 24M14 16L24 24M-24 24l-5 -1m5 1l-2 5M24 24l5 -1m-5 1l2 5", "none", stroke=dk, sw=2, cap="round")
    return g(o + ins.shield_us(0, 0, 13, 32), cx, cy, round(w / 92, 3))


@nm("Military")
def military(k):
    navy(k, shield_eagle(52, 57, 78), "", 0, 0, "VET", script="Armed Forces Veteran", sw_=(150, 244), sy=108)
    number(k, k.number(3), 136, 243, 25, 67, 6.8, LEMON, "#cfd2c0")
    import dies
    k.over(dies.run("A", 251, 24, 30, 74, 8, 30, "#101116"))


@nm("Woman Veteran")
def woman_veteran(k):
    navy(k, shield_eagle(49, 60, 82, "#c9cacc", "#3a4468"), k.number(4), 95, 242, script="Proudly She Served", sw_=(150, 142), y=26, h=67, sy=114, field="#3a4775")
    k.add(lab(149, 17.4, "Woman Veteran", 13, "#d0502c", 140, CHANCERY, "400", style="italic"))
    stack(k, "WV", 267, 25, 88, 21, 5, LEMON, .88)


@nm("Pearl Harbor Survivor")
def pearl_harbor(k):
    ship = path("M-22 6L22 6L17 14L-17 14Z", "#4a4d50") + path("M-12 6V-2H12V6ZM-5 -2V-10H5V-2ZM-1 -10V-18H1V-10ZM8 -2V-12M-9 -2V-12", "#5a5d60", stroke="#5a5d60", sw=1.2) + path("M-20 4L-11 1M20 4L11 1", "none", stroke="#4a4d50", sw=1.8) + path("M-24 17C-16 14 -10 20 -2 17S14 20 24 16", "none", stroke="#4a4d50", sw=1.4) + path("M4 -14C10 -22 18 -18 22 -10C16 -14 10 -12 6 -6Z", "#7a7d80")
    art = circle(52, 54, 38, "none", stroke="#2f8a5a", sw=4) + circle(52, 54, 35, "#b9b6ac", stroke="#5a5a54", sw=1.2) + circle(52, 54, 27, "#dcd8cb", stroke="#5a5a54", sw=.8) + g(ship, 52, 56, .98) + ins.arc_text("PEARL HARBOR SURVIVORS", 28.6, 0, 5, INK, span=230, cx=52, cy=54, family=SANS) + ins.arc_text("DECEMBER 7, 1941", 29, 180, 4.4, INK, span=110, inside=True, cx=52, cy=54, family=SANS)
    art += path("M14 92C30 98 74 98 92 92L88 102C70 106 34 106 18 102Z", WHITE, stroke="#2a4a8c", sw=.8) + lab(53, 101, "LEST WE FORGET", 4.6, "#b8322c", 46) + zia(150, 55, 9.4, LEMON, arm=.6, w=.28, gap=.52)
    navy(k, art, k.number(3), 173, 282, "PHS", ls=2.4, lw=14, script="Pearl Harbor Survivor", sw_=(190, 178), y=24, h=65, sy=107)


@nm("Medal of Honor")
def medal_of_honor(k):
    ribbon = path("M15 26C34 30 68 30 87 24L83 44C70 52 34 54 21 46Z", "#5a96d0", stroke=WHITE, sw=1) + path("M36 29H66V52H36Z", "#3f7cc0") + "".join(star(x, y, 1.9, WHITE) for x, y in ((44, 34), (51, 33), (58, 34), (47, 39), (55, 39), (44, 45), (51, 44), (58, 45), (51, 49)))
    art = ribbon + fit("insignia._m_moh_army", 51, 77, h=46) + zia(229, 55, 10, LEMON, arm=.6, w=.28, gap=.52)
    navy(k, art, "MOH", 95, 200, script="Medal of Honor", sw_=(192, 176), y=24, h=65, sy=107)
    number(k, "2", 252, 284, 24, 65, 6.8, LEMON, "#cfd2c0", ratio=1)


@nm("Prisoner of War")
def pow_plate(k):
    navy(k, medals.medal("pow", 53, 20, 1.62), k.number(4), 134, 284, "POW", script="Ex-Prisoner of War", sw_=(191, 186), panel="PERMANENT", y=24, h=66, lw=15, sy=107)


@nm("50% Disabled Veteran")
def disabled_vet(k):
    ring = "".join(circle(round(53 + 36 * math.cos(math.radians(a)), 1), round(59 + 36 * math.sin(math.radians(a)), 1), 4.6, WHITE, stroke="#1c2650", sw=.8) for a in range(0, 360, 24))
    art = ring + circle(53, 59, 35, WHITE) + circle(53, 59, 31, "#1f2c5c") + circle(53, 57, 25, "#e0602c") + path("M53 32A25 25 0 0 1 78 57H53Z", "#f0a83a", .8)
    art += "".join(star(round(53 + 28 * math.cos(math.radians(a)), 1), round(59 + 28 * math.sin(math.radians(a)), 1), 1.8, WHITE) for a in range(20, 170, 15)) + g(ins.eagle_up("#f4f4f2", "#2a3350", shield=False), 53, 62, .92)
    navy(k, art, "2" + k.number(3), 134, 284, "DV", lx=108, lw=17, ls=5, script="Disabled Veteran", sw_=(189, 176), panel="PERMANENT", y=24, h=66, sy=107)


@nm("Gold Star Family")
def gold_star(k):
    k.face = "#fbfbf9"
    k.add(rect(3.4, 3.4, 293.2, 143.2, "none", stroke="#c9ccd0", sw=1.4, rx=6))
    notch(k, "#8a8d94", dash=None, inset=5)
    k.add(rect(24, 34, 33, 82, WHITE, stroke="#b01f28", sw=6), star(40.5, 73, 11, "#c98f2c", stroke="#7a5214", sw=.8), star(40.5, 73, 5, "#e8b84a"), lab(148, 21, "Gold Star Family", 15, "#a5782a", 148, OLDSERIF, "700", style="italic"))
    number(k, k.number(4), 98, 243, 34, 65, 6.8, "#bf2630", "#e6b0b4")
    side(k, "GS", "#bf2630", x=267, y0=35, y1=100, w=20, s=5.4)
    k.over(lab(149, 116, "Warriors Who Gave All", 12, "#a5782a", 160, OLDSERIF, "700", style="italic"), lab(149, 132, "New Mexico USA", 14, "#bf2630", 146, CHANCERY, "700", style="italic"))
    slots(k)


@nm("Purple Heart")
def purple_heart(k):
    p = "#4a46a8"
    k.face = "#fcfcfd"
    notch(k, "#8a8d9c", dash=None)
    bow = path("M12 40C22 34 32 36 39 40L37 48C30 44 22 42 16 48L18 43ZM88 40C78 34 68 36 61 40L63 48C70 44 78 42 84 48L82 43Z", "#2f5f9c", stroke="#1c3a6a", sw=.7) + path("M37 40C44 36 56 36 63 40L61 47C54 43 46 43 39 47Z", "#4a80c0", stroke="#1c3a6a", sw=.7)
    k.add(lab(149, 18, "Purple Heart", 11.4, p, 70, CHANCERY, "400", style="italic"), bow, fit("insignia._m_purple", 50, 64, h=44))
    number(k, k.number(4), 95, 243, 24, 66, 6.8, p, "#c4c2e4")
    side(k, "PH", p, x=266, y0=26, y1=92, w=20, s=5.4)
    k.over(lab(150, 109, "Some gave all...all gave some", 15, p, 226, CHANCERY, "400", style="italic"), lab(150, 134, "New Mexico USA", 16, p, 154, CHANCERY, "400", style="italic"), lab(270, 131, "PERMANENT", 6, "#b8323a", 40, OLDSERIF))
    slots(k)


@nm("National Guard")
def national_guard(k):
    k.face = k.lin([(0, "#e3e6e6"), (.2, "#ecebc8"), (.5, "#e8d84a"), (.78, "#eeb04a"), (1, "#dc5a34")])
    notch(k, "#7a6a4a", dash=INK)
    jet = path("M0 -13L2.4 -4L9 3V6L2.6 4L3 9L6 12V13.6L0 12L-6 13.6V12L-3 9L-2.6 4L-9 6V3L-2.4 -4Z", INK)
    man = fit("honors.minuteman", 42, 64, h=78, skin="#e8dca0", coat="#4a4632", vest="#e8dca0", legs="#7a7048")
    k.add(lab(149, 16, "National Guard", 13, INK, 113, OLDSERIF, "700", style="italic"), g(jet, 24, 40, 1.0, rotate=24), g(jet, 66, 58, .9, rotate=24), path("M22 100L40 96L62 99L58 105L42 111L26 105Z", INK), man)
    number(k, k.number(4), 94, 242, 32, 68, 7, "#141516", "#d8b84a")
    side(k, "NG", "#141516", x=266, y0=34, y1=100, w=20, s=5.4)
    k.over(lab(151, 126, "New Mexico USA", 16.6, INK, 176, OLDSERIF, "700", style="italic", stroke=INK, sw=.4), lab(150, 138.6, "Land of Enchantment", 10.4, INK, 120, OLDSERIF, "700", style="italic"))
    slots(k)


@nm("Active Duty")
def active_duty(k):
    red = "#e2295f"
    art = ins.wave(11, 42, 78, 46, amp=.09, phase=.4, red=red, blue="#4a4a9c", canton=.44) + fit("va_military.bald_eagle", 36, 72, h=50)
    yellow(k, "AD", "ACTIVE DUTY", art, bands=True, face="#f1ea5a", title_kw=dict(size=12.6, w=109, y=20, family=OLDSERIF, fill=red), num=dict(fill=red, edge="#f7b8c4"), side_kw=dict(fill=red), dash=red, foot_kw=dict(top=red, low="#2f9a8a"))


# ------------------------------------------------------------------ police and fire

def tools(c="#e8d24a", dk=INK):
    """A fire helmet over crossed axes, pike poles and a ladder, about 34 across, centred."""
    o = "".join(g(rect(-1, -17, 2, 34, c, stroke=dk, sw=.5), rotate=a) for a in (-45, 45)) + "".join(g(path("M-1 -17H1V-15L7 -18V-8L1 -11V-9H-1Z", c, stroke=dk, sw=.6), rotate=a) for a in (-45, 45))
    o += rect(-3, -18, 1.4, 34, c) + rect(1.6, -18, 1.4, 34, c) + "".join(rect(-3, y, 6, 1.2, c) for y in range(-15, 16, 4))
    return o + path("M-13 7C-10 2 -9 -7 0 -7C9 -7 10 2 13 7C6 5 -6 5 -13 7Z", c, stroke=dk, sw=.8) + path("M-3 -5L0 -10L3 -5V3H-3Z", c, stroke=dk, sw=.7)


def rescue_cross(cx, cy, w, red="#d02f3c"):
    """A red fire-rescue cross edged in black, 'FIRE' and 'RESCUE' on its arms."""
    o = fire_union(red, INK, red, ("", "", "", ""), mid="", rim=WHITE, sw=1.4, pointed=False, r=17) + g(tools("#f3e7cc"), 0, 0, .66)
    o += lab(0, -21.4, "FIRE", 6, WHITE, 14) + lab(0, 25.6, "RESCUE", 5.6, WHITE, 19) + g(ins_star(), 23.4, 0, .1) + path("M-28 -4H-19V4H-28ZM-23.5 -6V6", "none", stroke=WHITE, sw=1.2)
    return g(o, cx, cy, round(w / 74, 3))


def ins_star():
    import motifs
    return g(motifs.star_of_life("#ffffff", "#d02f3c"), -36, -36)




plate("Retired Firefighter", "RF", "Retired Firefighter", rescue_cross(48, 64, 70), bands=True, title_kw=dict(size=11.6, w=134, y=18.6, family=SLAB, weight="800"), side_kw=dict(s=5.4))


@nm("Firefighter")
def firefighter(k):
    yellow(k, "", "", rescue_cross(54, 58, 68), bands=True, face="#efe542", num=dict(x0=136, x1=280, y=24, h=64, fill="#e03a5a", edge="#f6b8b0"))
    stack(k, "FF", 110, 22, 87, 21, 5.4, "#e03a5a", .88)
    k.over(lab(149, 107, "FIREFIGHTER", 13, "#e03a5a", 137, "'Eurostile','Helvetica Neue',Arial,sans-serif", "700"))


def ems_patch(x, y, h):
    """The state's outline as an EMS patch: a Zia sun, a mesa and the Star of Life."""
    s = h / 100
    o = outline(0, 0, 100, "#4a72b0", stroke="#c8402c", sw=4) + lab(52, 14, "NEW", 9, "#1f2a4a", 22, OLDSERIF) + lab(56, 23, "MEXICO", 9, "#1f2a4a", 40, OLDSERIF) + circle(34, 34, 10, "#f0b83a") + zia(34, 32, 6, "#c8402c", arm=1.2, w=.26, gap=.55, core="#f0d23a")
    o += path("M5 44L20 40L38 46L54 38L70 44L87 40V56H5Z", "#8a6ab0") + path("M4 52C30 46 60 56 87 50V70H4Z", "#c86a3a") + rect(3, 70, 84, 17, "#4a72b0") + lab(26, 82, "E M S", 11, "#1f2a4a", 34, OLDSERIF)
    return g(o + circle(63, 64, 23, "#f0b83a", stroke="#1f2a4a", sw=1.6) + fit("motifs.star_of_life", 63, 64, h=38, blue="#2a3f9c", gold=WHITE), x, y, round(s, 3))


plate("Emergency Medical Technician", "EMT", "", ems_patch(15, 24, 84) + lab(150, 15, "EMERGENCY MEDICAL", 10, "#b0501f", 128, OLDSERIF, "700") + lab(150, 27.6, "TECHNICIAN", 10, "#b0501f", 72, OLDSERIF, "700"), bands=True, face="#e9dd3a", num=dict(edge="#d8c05a", fill="#a8282a"), side_kw=dict(s=2.8, w=15, ratio=.8, y0=31, y1=100, fill="#c0442c"))
plate("Fraternal Order of Police", "FOP", "Fraternal Order of Police", fit("badges.fop_star", 48, 63, h=74, gold="#d8b43a", navy="#1f3a5c"), bands=True, face="#dfd02c", title_kw=dict(size=9.6, w=136, y=16.6, family=SLAB, weight="800", fill="#b03a24"), num=dict(fill="#9c2a24", edge="#c8a84a"), side_kw=dict(s=2.6, w=14, ratio=.8, fill="#a8402a"))


@nm("Retired New Mexico State Police")
def state_police(k):
    red = "#ee2a24"
    art = lab(47, 34, "NMSP", 7.6, red, 28, OLDSERIF) + path("M23 38C36 32 60 32 71 38L49 94H45Z", WHITE, stroke=INK, sw=2.4, join="round") + lab(47, 48, "STATE", 8.4, INK, 34, SANS) + lab(47, 57.4, "POLICE", 8.4, INK, 30, SANS) + lab(47, 66.4, "N.MEX.", 7.6, INK, 21, SANS) + path("M47 70L51 77L47 84L43 77Z", INK) + lab(47, 105, "RETIRED", 7.6, red, 46, OLDSERIF)
    yellow(k, "SPR", "New Mexico State Police Retired", art, bands=True, face="#f6ef2c", title_kw=dict(size=9, w=134, y=16.4, family="'Brush Script MT','Snell Roundhand',cursive", fill=red), num=dict(fill=red, edge="#f7a08a"), side_kw=dict(s=3.8, w=15, ratio=.82, fill="#b83a2c"), foot_kw=dict(words=("", "Land of Enchantment")))
    k.over(lab(150, 121, "New Mexico . USA", 16, red, 139, "'Brush Script MT','Snell Roundhand',cursive", "700"))


@nm("Retired Law Enforcement")
def retired_le(k):
    k.face = "#eae23c"
    cp = k.id("d")
    k.defs.append(f'<clipPath id="{cp}"><path d="M0 0H284L0 146Z"/></clipPath>')
    k.add(zia(192, 92, 23, "#e6505c", arm=1.75, w=.27, gap=.48), f'<g clip-path="url(#{cp})">{ins.wave(-26, -26, 330, 190, amp=.09, phase=2.6, cycles=.8, red="#e0506c", white="#f2f0f4", blue="#4a5088", canton=.52, skew=.12)}</g>', line(284, 0, 0, 146, "#6a6a6a", 1.6))
    notch(k, "#8a8a4a", dash=None)
    badge = path("M0 -27C5 -25 9 -26 13 -23C13 -18 18 -14 18 -8C16 0 18 6 16 12C14 20 6 24 0 28C-6 24 -14 20 -16 12C-18 6 -16 0 -18 -8C-18 -14 -13 -18 -13 -23C-9 -26 -5 -25 0 -27Z", "#6f9cc8", stroke="#2a3f6a", sw=1.2) + lab(0, -12, "NEW MEXICO", 5, "#1c2a4a", 25) + circle(0, 0, 7.4, "#e8d24a", stroke="#2a3f6a", sw=.8) + zia(0, 0, 2.4, "#c8303a", arm=1.1) + lab(0, 15, "POLICE", 7, "#1c2a4a", 27)
    gold = star(0, 0, 27, "#b8863a", .62, points=7, stroke="#5a3a14", sw=1.2) + circle(0, 0, 14.4, "#d8b04a", stroke="#5a3a14", sw=.9) + circle(0, 0, 7, "#c8402c") + zia(0, 0, 2.4, "#f2d23a", arm=1.1) + ins.arc_text("NEW MEXICO", 9, 0, 4.4, INK, span=150, family=SANS) + ins.arc_text("SHERIFF", 9.4, 180, 4.4, INK, span=100, inside=True, family=SANS)
    k.add(g(badge, 28, 63), g(gold, 265, 63), lab(150, 19, "NEW MEXICO", 13.4, "#3a3a68", 121, SANS, "700"))
    number(k, k.number(4), 62, 206, 28, 64, 6.6, "#3f4676", "#c4c4d8")
    side(k, "RLE", "#3f4676", x=228, y0=32, y1=98, w=14, s=3.4, ratio=.82)
    k.over(lab(150, 125, "LAW ENFORCEMENT", 11.6, "#3a3a58", 124, SANS), lab(150, 137, "RETIRED", 11.6, "#3a3a58", 47, SANS))
    slots(k)


@nm("Volunteer Firefighter")
def volunteer_ff(k):
    c = "#e0415a"
    k.face = "#f3f4f6"
    k.add(rect(3.4, 3.4, 293.2, 143.2, "none", stroke="#d3d6da", sw=1.2, rx=6), circle(52, 57, 31, "#e8dc3a", stroke="#3a3a2a", sw=1), circle(52, 57, 26, "#e03a48", stroke="#3a3a2a", sw=1), g(tools("#efe04a"), 52, 57, 1.2))
    number(k, "2" + k.number(3), 97, 243, 22, 67, 6.6, c, "#f6c4cc")
    side(k, "VF", c, x=266, y0=22, y1=89, w=19, s=4.4, ratio=.8)
    for y, t, w in ((104, "Volunteer", 91), (121, "Firefighter", 102), (138, "New Mexico USA", 152)):
        k.over(lab(152, y, t, 15.4, c, w, SLAB, "800", stroke=c, sw=.5))
    slots(k)


@nm("Mounted Patrol")
def mounted_patrol(k):
    n = "#24365c"
    k.face = k.lin([(0, "#8fc0e4"), (.35, "#d9ebf2"), (.6, "#f6f4c4"), (.75, "#f3ea6a"), (1, "#f3ea6a")])
    k.add(path("M0 104L18 106L30 103L46 112L62 117H232L246 108L262 104L300 102V150H0Z", n), path("M0 112L30 116M250 114L300 110", "none", stroke="#4a5a7c", sw=1))
    notch(k, "#8a9aac", dash=None)
    number(k, "MP", 38, 104, 24, 66, 7, n, "#c8d4dc")
    k.add(zia(130, 57, 9, n, arm=.7, w=.28, gap=.52))
    number(k, k.number(3), 157, 262, 24, 66, 7, n, "#c8d4dc")
    k.over(lab(149, 109, "MOUNTED  PATROL", 12, n, 145, SANS, "700"), lab(149, 136, "New Mexico USA", 17, "#f3ea5a", 143, "'Chalkboard SE','Gill Sans','Helvetica Neue',Arial,sans-serif", "700"), lab(269, 129, "PERMANENT", 5, "#d8d49a", 38, SANS))
    slots(k)


@nm("Ranger")
def ranger(k):
    yellow(k, "", "", "", bands=True, num=dict(x0=78, x1=226, y=30, h=62))
    k.over(lab(151, 107, "RANGER", 12, "#c83a44", 90, "'Eurostile','Helvetica Neue',Arial,sans-serif", "700"))


# ------------------------------------------------------------------ colleges

def wolf(c="#1c1c1e", hi="#e9eaec", mid="#8f9398"):
    """A wolf's face from the front, 60 wide and 70 tall, centred."""
    half = path("M0 -20L12 -24L26 -36L25 -12L31 2L24 6L26 16L16 16L10 28L0 36Z", c) + path("M4 -14L13 -18L22 -26L20 -10L24 0L14 2L6 -2Z", mid) + path("M6 2L18 0L12 7Z", hi) + path("M0 6L6 10L8 20L0 32Z", hi) + path("M14 8L20 10L13 18Z", hi)
    return half + g(half, s=-1, sy=1) + path("M-5 20H5L0 27Z", c) + path("M0 -18V4", "none", stroke=c, sw=2)


@nm("Collegiate")
def unm(k):
    k.face = "#c1283f"
    k.add(rect(0, 126, 300, 24, "#97989a"), rect(0, 0, 300, 12, "#97989a"), g(wolf("#a81e35", "#b3243a", "#ad2238"), 156, 78, 1.7))
    notch(k, "#5a1a24", dash=None)
    k.add(lab(149, 36, "THE UNIVERSITY OF NEW MEXICO", 11.4, WHITE, 244, SANS, "700"))
    slab = "'Rockwell','Bookman Old Style','Roboto Slab',Georgia,serif"
    k.add(lab(52, 82, "U", 58, WHITE, 40, slab, "700", stroke="#c1283f", sw=2.4), lab(26, 88, "N", 46, WHITE, 38, slab, "700", stroke="#c1283f", sw=2.4), lab(74, 88, "M", 46, WHITE, 36, slab, "700", stroke="#c1283f", sw=2.4))
    k.add(path("M8 104L26 98L44 104L40 130L26 142L12 130Z", INK, stroke="#e9eaec", sw=1.2), g(wolf("#1c1c1e"), 26, 122, .42), lab(26, 107, "LOBOS", 5.6, "#d8303f", 24, SANS, "800"))
    number(k, k.number(5), 98, 282, 43, 66, 7.4, "#e4e3e2", "#8a8a8c")
    slots(k)


def greyhound():
    """A greyhound at full stretch, facing right; 134 wide and 30 tall from the top left."""
    d = "M0 27C16 27 26 24 36 20C42 12 52 8 64 9C78 9 92 4 104 2C110 0 116 1 120 4L134 9C132 12 124 11 118 11C112 13 106 14 100 17C106 20 114 22 122 24L132 28L126 29L114 26C104 24 94 22 86 21C80 22 74 21 70 20C64 24 56 24 50 25C44 30 34 31 22 30L16 28L30 26C22 28 10 29 0 27Z"
    return path("M6 22C18 14 30 14 42 14M0 27C16 28 28 24 38 19", "none", stroke="#8a8d90", sw=2, cap="round") + path(d, "#a9abad", stroke="#15161a", sw=1.2, join="round") + path("M50 13C60 11 70 14 78 18M96 8C102 7 106 8 110 6", "none", stroke="#6a6d70", sw=1.2) + circle(116, 5, .9, INK)


@nm("Eastern New Mexico University")
def enmu(k):
    k.face = "#0a6b3d"
    k.add(rect(0, 0, 300, 24, "#231f20"), rect(0, 23.4, 300, .9, WHITE), rect(3, 3, 294, 144, "none", stroke=WHITE, sw=5, rx=7), path("M300 116H255Q247 116 247 124V150H300Z", WHITE))
    k.add("".join(g("".join(rect(11, round(-5.4 + i * 3.4, 1), 18 if i in (1, 2) else 13, 1.4, "#1d1b1c") for i in range(4)), 51, 60, sy=1, s=1, rotate=a) for a in (0, 90, 180, 270)),
          rect(41, 49, 21, 22, "#0a6b3d", rx=3, stroke=WHITE, sw=2.2), path("M57 54H46V66H57M46 60H56", "none", stroke=WHITE, sw=2.6), lab(150, 21, "Eastern New Mexico University", 12, WHITE, 154, SANS, "400"))
    number(k, "9" + k.number(3), 96, 243, 35, 64, 6.8, WHITE)
    side(k, "ENMU", WHITE, x=267, y0=29, y1=110, w=10, s=2.2, ratio=.84)
    k.add(g(greyhound(), 82, 107, 1.0))
    slots(k)


@nm("New Mexico Military Institute")
def nmmi(k):
    k.face = "#faf01c"
    k.add(rect(3, 3, 294, 144, "none", stroke="#f3f0dc", sw=6, rx=8))
    notch(k, "#a89a2c", dash=None, inset=8)
    r, d = "#a8241f", "#4a1210"
    crest = (path("M-2 -44H2V46H-2Z", "#c9c4b0", stroke=d, sw=.7) + path("M0 -32C-8 -30 -16 -36 -15 -46C-10 -42 -6 -42 0 -36C6 -42 10 -42 15 -46C16 -36 8 -30 0 -32Z", r, stroke=d, sw=1) + path("M-26 20C-34 24 -34 10 -24 6M26 20C34 24 34 10 24 6", "none", stroke=r, sw=7) + path("M-26 20C-12 32 12 32 26 20L24 32C12 42 -12 42 -24 32Z", r, stroke=d, sw=1) +
             path("M-19 -20C-8 -28 8 -28 19 -20C22 -2 16 14 0 22C-16 14 -22 -2 -19 -20Z", "#8a2f22", stroke=d, sw=1.6) + path("M-14 -17C-6 -22 6 -22 14 -17C16 -4 12 8 0 15C-12 8 -16 -4 -14 -17Z", "#6a2018") + path("M-14 -8H14M0 -20V15", "none", stroke="#c9a05a", sw=1.6) + star(-6, -13, 3, "#e8c86a") + star(6, 1, 3, "#e8c86a") + lab(0, 33, "NMMI", 7, "#f3e6c0", 24, OLDSERIF))
    k.add(g(crest, 48, 70, .92), lab(148, 26, "NEW MEXICO", 12, "#3a1f0c", 110, "'Copperplate','Rockwell',Georgia,serif", "900", stroke="#3a1f0c", sw=.8))
    number(k, k.number(4), 99, 236, 34, 60, 6.6, "#d0311f", "#f0a03a")
    side(k, "MI", "#d0311f", x=260, y0=36, y1=94, w=17, s=5)
    k.over(lab(147, 118, "MILITARY INSTITUTE", 12, "#3a1f0c", 174, "'Copperplate','Rockwell',Georgia,serif", "900", stroke="#3a1f0c", sw=.8))
    slots(k)


@nm("New Mexico Highlands University")
def highlands(k):
    k.face = k.lin([(0, "#6a3a78"), (.5, "#5f2f72"), (1, "#5a2a6c")], 0, 0, 1, .6)
    k.add("".join(path(f"M{x} 0L{x + 60} {60 + 6 * (i % 3)}L{x + 52} {66 + 6 * (i % 3)}L{x - 12} 0Z", "#8a5a94", .38) for i, x in enumerate(range(-40, 140, 24))), "".join(path(f"M{x} 50L{x + 90} 150H{x + 76}L{x - 10} 54Z", "#7f4a8a", .35) for x in range(-50, 100, 30)))
    notch(k, "#2f1440", dash=None)
    p = "#4a1f60"
    k.add(g(fit("mascots.bronc_rider", 0, 0, w=78, c=WHITE), 49, 69), path("M24 72C30 68 40 70 48 66M58 60C66 58 70 66 78 72", "none", stroke=p, sw=1.3), path("M46 42L54 58M52 38L60 46", "none", stroke=p, sw=1.4), lab(150, 23, "GO COWBOYS!", 15, WHITE, 136, "'Futura','Avenir Next','Gill Sans',Arial,sans-serif", "700"))
    number(k, k.number(4), 95, 243, 33, 67, 7, WHITE, "#3a1a48", edge_w=1)
    side(k, "HU", WHITE, x=267, y0=34, y1=100, w=20, s=5)
    k.over(lab(148, 126, "New Mexico", 11.4, WHITE, 69, "'Gill Sans','Futura','Arial Narrow',Arial,sans-serif", "700"), lab(149, 140, "HIGHLANDS UNIVERSITY", 14, WHITE, 136, "'Gill Sans','Futura','Arial Narrow',Arial,sans-serif", "700"))
    slots(k)


@nm("New Mexico State University")
def nmsu(k):
    c = "#99114a"
    k.face = k.lin([(0, c), (.17, c), (.27, "#ffffff"), (.7, "#ffffff"), (.79, c), (1, c)])
    k.add(rect(3, 3, 294, 144, "none", stroke="#f2f2f4", sw=4, rx=7))
    notch(k, "#5a0a2c", dash=None, inset=6)
    k.add(outline(22, 34, 62, c), lab(50, 65, "NM", 29, WHITE, 50, OLDSERIF, "700"), lab(50, 79, "STATE", 13.4, WHITE, 52, OLDSERIF, "700"), lab(150, 25, "GO AGGIES!", 15, WHITE, 99, "'Gill Sans','Optima',Arial,sans-serif", "400"))
    number(k, "A" + k.number(3), 97, 242, 35, 66, 7.6, "#121214", "#b9babd", edge_w=1)
    side(k, "NMSU", "#2a1520", x=265, y0=24, y1=107, w=14, s=2.8, ratio=.84)
    k.over(lab(150, 123, "New Mexico State University", 11.6, WHITE, 185, "'Gill Sans','Optima',Arial,sans-serif", "400"))
    slots(k)


@nm("New Mexico Tech")
def tech(k):
    k.face = "#fdfdfe"
    k.add(path("M0 66L12 62L44 78L70 72L104 60L128 50L142 58L152 48L200 98L238 72L272 58L300 72V150H0Z", "#abaeb6"), path("M128 50L142 58L152 48L200 98L190 104L150 60Z", "#c4c7cd", .6))
    notch(k, "#7a7f8a", dash=None)
    n = "#1d2c54"
    k.add(path("M80 25L112 8L136 20L150 8L155 4L162 12L176 20L194 8L220 25L204 23L190 17L176 25L160 18L150 24L132 18L112 24L100 19Z", n), lab(155, 11, "M", 4, "#8f9ab8", 4), lab(150, 37, "NEW MEXICO TECH", 14, n, 140, OLDSERIF, "700", stroke=n, sw=.3))
    number(k, k.number(2) + "NMT" + k.number(4)[2:], 15, 285, 42, 70, 7.8, "#17294f", "#c9ccd2")
    slots(k)


def pines(x0, x1, base, h, c, n, seed=3):
    """A row of fir tops as one path."""
    d = f"M{x0} 150V{base}"
    w = (x1 - x0) / n
    for i in range(n):
        x, hh = x0 + i * w, h * (.55 + .45 * abs(math.sin(i * 2.3 + seed)))
        d += f"L{x + w * .12:.1f} {base:.1f}L{x + w * .3:.1f} {base - hh * .3:.1f}L{x + w * .22:.1f} {base - hh * .32:.1f}L{x + w * .42:.1f} {base - hh * .66:.1f}L{x + w * .36:.1f} {base - hh * .68:.1f}L{x + w * .5:.1f} {base - hh:.1f}L{x + w * .64:.1f} {base - hh * .68:.1f}L{x + w * .58:.1f} {base - hh * .66:.1f}L{x + w * .78:.1f} {base - hh * .32:.1f}L{x + w * .7:.1f} {base - hh * .3:.1f}L{x + w * .88:.1f} {base:.1f}"
    return path(d + f"L{x1} {base}V150Z", c)


@nm("Western New Mexico University")
def wnmu(k):
    k.face = "#eceef3"
    k.add(path("M0 62L50 14L92 46L160 8L232 40L252 26L300 58V150H0Z", "#b9a4d8"), path("M0 62L50 14L70 30L40 60L0 84Z", "#cdbce4"), path("M0 82L70 60L118 46L170 44C220 56 260 62 300 60V150H0Z", "#9f83cc"), path("M0 100L80 92L130 62L170 70L230 78L300 74V150H0Z", "#7f5cb8"))
    k.add(pines(0, 300, 98, 20, "#6a42a8", 30), pines(180, 300, 116, 44, "#3f1f78", 9, 1.2), pines(0, 60, 120, 30, "#3f1f78", 5, 2), pines(60, 190, 130, 22, "#3f1f78", 11, 4), rect(0, 128, 300, 22, "#3a1a70"), rect(3, 3, 294, 144, "none", stroke="#2f155c", sw=1.6, rx=6))
    k.add(fit("oh_schools.horse_flat", 70, 64, w=80, c="#c9c3d6", dk="#32175f"))
    k.add(path("M34 86C56 82 82 82 104 86L98 104C80 100 58 100 40 104Z", "#3a1a70", stroke="#cfc9dc", sw=2.4, join="round"), lab(69, 98.6, "WNMU", 13.4, "#f0b82c", 52, IMPACT, "400"))
    sc = "'Copperplate',Georgia,'Times New Roman',serif"
    k.add(lab(90, 27, "W", 25, "#1c1624", 25, OLDSERIF), lab(160, 27, "ESTERN", 21, "#1c1624", 114, OLDSERIF), lab(152, 39, "New Mexico University", 10, "#1c1624", 127, sc))
    number(k, k.number(4), 136, 280, 44, 60, 6.4, WHITE, "#2f155c")
    notch(k, "#1c0c40", dash=None, inset=5)
    k.over(lab(150, 136, "HOME OF THE MUSTANGS", 9.6, "#f0a83a", 143, sc, "700"))
    slots(k)


@nm("Northern New Mexico College")
def northern(k):
    o = "#d4541f"
    k.face = "#f8f6f3"
    k.add(rect(4.4, 4.4, 291.2, 141.2, "none", stroke=o, sw=3.4, rx=7), g(fit("varsity.eagle_head", 0, 0, w=102, c="#17181c", grey="#a9adb4", beak="#e0561f", edge="#8f9298"), 45, 60, 1, 1.18))
    k.add("".join(rect(228 + dx, 59 + i * 3.6, ln, 2.2, "#f3cf6a") for dx, ln, i in ((0, 26, 1), (0, 26, 2), (6, 20, 0), (6, 20, 3), (45, 24, 1), (45, 24, 2), (45, 18, 0), (45, 18, 3))), "".join(rect(257.6 + i * 3.6, y0 + (4 if i in (0, 3) else 0), 2.2, 24 - (4 if i in (0, 3) else 0), "#f3cf6a") for y0 in (27,) for i in range(4)), "".join(rect(257.6 + i * 3.6, 78, 2.2, 24 - (6 if i in (0, 3) else 0), "#f3cf6a") for i in range(4)),
          circle(264, 65.4, 13.4, "#f3cf6a", stroke="#c8542a", sw=2.4))
    notch(k, "#8a7a6a", dash=None, inset=6)
    k.add(lab(150, 26, "GO EAGLES!", 13, o, 101, SANS, "800"))
    number(k, k.number(4), 108, 226, 32, 60, 6.2, "#1a1a1c", "#c9c9cc")
    k.over(lab(150, 128, "NORTHERN", 28, o, 184, SANS, "800", stroke=o, sw=1), lab(151, 139, "NEW MEXICO COLLEGE", 9.4, o, 154, SANS, "700"))
    slots(k, "#c9b8a8")


def suncat():
    """A grinning wildcat standing with its fists on its hips, 58 wide and 112 tall from the top left."""
    y, dk, n = "#efb82c", "#4a2a12", "#24305c"
    o = path("M8 92C-6 90 -8 76 0 70C-2 80 4 86 12 86Z", y, stroke=dk, sw=1.2) + path("M14 108L22 66H40L48 108H34L31 84L28 108Z", y, stroke=dk, sw=1.4) + path("M8 112L14 98L20 104L24 98L29 108L34 98L40 104L46 98L54 112Z", "#e0542a", stroke=dk, sw=1)
    o += path("M14 40C6 46 2 56 4 62L18 68M46 40C54 46 58 56 56 62L42 68", "none", stroke=dk, sw=9.4, cap="round", join="round") + path("M14 40C6 46 2 56 4 62L18 68M46 40C54 46 58 56 56 62L42 68", "none", stroke=y, sw=6.8, cap="round", join="round")
    o += path("M14 36C22 32 38 32 46 36C46 50 44 62 42 74H18C16 62 14 50 14 36Z", y, stroke=dk, sw=1.4) + path("M22 38C20 50 20 62 24 70C28 74 34 74 37 70C41 62 41 50 39 38C34 42 27 42 22 38Z", n, stroke="#141a38", sw=1)
    o += path("M12 16L8 2L20 8C26 5 34 5 40 8L52 2L48 16C50 26 42 36 30 37C18 36 10 26 12 16Z", y, stroke=dk, sw=1.4, join="round") + path("M16 14L26 16M34 16L44 14", "none", stroke=dk, sw=2) + "".join(circle(x, 19, 2.2, WHITE, stroke=dk, sw=.7) + circle(x + .4, 19.2, 1, INK) for x in (23, 37)) + path("M27 23H33L30 26Z", dk)
    return o + path("M20 27C26 30 34 30 40 27C38 34 34 35 30 35C26 35 22 34 20 27Z", WHITE, stroke=dk, sw=1) + path("M24 29V33M28 30V35M32 30V35M36 29V33", "none", stroke=dk, sw=.6) + path("M8 24L16 25M8 29L16 28M52 24L44 25M52 29L44 28", "none", stroke=dk, sw=.7)


@nm("Central New Mexico Community College")
def cnm(k):
    n, gold = "#1f2a5a", "#fbb91c"
    k.face = "#e3e9ef"
    k.add(rect(3.6, 103, 293, 43.4, gold), path("M300 117H255Q248 117 248 124V150H300Z", "#e3e9ef"))
    notch(k, "#6a727c", dash=None)
    k.add(lab(150, 28, "CENTRAL NEW MEXICO COMMUNITY COLLEGE", 9.6, n, 269, "'Avenir Next','Futura','Gill Sans',Arial,sans-serif", "700"), g(suncat(), 6, 31, 1.0))
    number(k, k.number(5), 82, 282, 36, 60, 6.6, n)
    flame = "".join(path(f"M{x - 2.4} 32C{x - 5} 24 {x - 4} 18 {x - 1} 13C{x} 9 {x} 6 {x - 1} {y}C{x + 4} {y + 6} {x + 5} 16 {x + 3} 22C{x + 3} 26 {x + 2.6} 30 {x + 2.4} 32Z", n) for x, y in ((-9, 8), (-3, 0), (3, 3), (9, 6)))
    k.over(lab(130, 138, "CNM", 42, n, 100, "'Futura','Avenir Next','Helvetica Neue',Arial,sans-serif", "800", stroke=n, sw=1.6), g(flame, 204, 106))
    slots(k)


@nm("New Mexico Junior College")
def nmjc(k):
    y = "#f7bd2c"
    k.face = k.rad([(0, "#94302e"), (.6, "#83252a"), (1, "#6a1c22")], .5, .5, .7)
    notch(k, "#3a0c10", dash=None)
    k.add(lab(149, 26, "NEW MEXICO", 17, y, 120, IMPACT.replace("Impact,", "'Helvetica Neue Condensed Bold','Arial Narrow',"), "700"), lab(71, 65, "NM", 35, y, 78, SANS, "400"), lab(71, 97, "JC", 37, y, 62, SANS, "400"))
    number(k, k.number(4), 133, 282, 34, 66, 7, WHITE, "#4a1014", edge_w=1)
    k.over(lab(149, 136, "JUNIOR COLLEGE", 16.6, y, 157, "'Helvetica Neue Condensed Bold','Arial Narrow',Arial,sans-serif", "700"))
    slots(k)
