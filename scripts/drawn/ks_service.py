"""Kansas's military and veteran plates, on the sheet of ks.py."""

import math

import insignia as ins
import medals
from fitted import fit
from greatlakes import INK, WHITE, WIDE, rows, seal
from insignia import arc_text, wave
from kit import OLDSERIF, SANS, SERIF, SLAB, circle, g, line, path, rect, star
from ks import decal, inset, ks, number, plate
from lettering import lab

BLUE, STEEL = "#1f4a94", "#d6dde0"
OCCUPATION = [("#eceef0", 6), ("#17161a", 17), ("#ab1c2e", 17), ("#eceef0", 6)]
SHEET = dict(month=False, face=STEEL, hs=24, hw=146)


def ad_astra(k, sky=("#c3cae6", "#e4e2ec", "#f2e6c4")):
    """The state sheet: the seal's rays and ring faint behind the number."""
    c = "#c9b68a"
    return rect(0, 0, 300, 150, k.lin([(0, sky[0]), (.55, sky[1]), (1, sky[2])])) + circle(172, 150, 100, "none", stroke=WHITE, sw=10, opacity=.4) + "".join(circle(172, 150, r, "none", stroke=c, sw=1.4, opacity=.7) for r in (105, 82)) + arc_text("AD ASTRA PER ASPERA", 90, 0, 12, c, span=120, family=OLDSERIF, cx=172, cy=150) + "".join(line(round(264 + 12 * math.cos(a), 1), round(150 + 12 * math.sin(a), 1), round(264 + 36 * math.cos(a), 1), round(150 + 36 * math.sin(a), 1), c, 1.6) for a in (math.radians(d) for d in range(186, 360, 14))) + circle(264, 150, 12, "none", stroke=c, sw=1.6)


plate("Disabled Veteran", lambda k: ad_astra(k, ("#c6c8da", "#dcdce6", "#e2dfe4")) + ins.wheelchair(24, 46, 1.9, "#2a2c40"), form="00000", x0=98, x1=280, ink="#2a2c40", head="#2a2c50", foot="DISABLED VETERAN", fw=130, ff=SLAB, hw=134)
plate("Amateur Radio Operator", ad_astra, form="W00AA", x0=54, x1=252, head="#1f2a5c", hw=130, hkw=dict(stroke=WHITE, sw=2))


# ------------------------------------------------------------------ branches

def branch(design, words, top, low, badge, ink="#f0c42c", edge="#f0b81c"):
    """A coloured header with the branch's seal over a white field ruled in gold."""
    @ks(design)
    def paint(k):
        k.face = WHITE
        k.add(rect(5, 4, 290, 142, WHITE, rx=8, stroke=edge, sw=2.6), path("M6.4 30V13C6.4 8 9 5.4 13 5.4H287C291 5.4 293.6 8 293.6 13V30Z", top), rect(6.4, 30, 287.2, 19, low), rect(6.4, 48.4, 287.2, 2, edge), badge)
        k.over(lab(156, 26, "KANSAS", 21, WHITE, 130, SANS, "900"), lab(156, 44, words, 13.4, ink, min(158, len(words) * 9.6), SANS, "700"), decal(254, 11, 28, 12, WHITE, INK))
        from greatlakes import spread
        spread(k, number(k, "00AAA"), 58, 246, 58, 72, 8.8, INK, .72)
    return paint


def crest(kind):
    return circle(34, 29, 23, "#c9a24a") + seal(kind, 34, 29, 22)


branch("U.S. Army", "UNITED STATES ARMY", "#111113", "#2f4a24", crest("army_mark"))
branch("U.S. Marine Corps", "U.S. MARINE CORPS", "#3a2c2c", "#e04434", crest("marine"))
branch("U.S. Navy", "UNITED STATES NAVY", "#111113", "#1c4664", crest("navy"), WHITE)
branch("U.S. Coast Guard", "U.S. COAST GUARD", "#d8202a", "#1f4a8c", circle(34, 28, 20, WHITE) + fit("medals.coast_ring", 34, 28, h=46, c="#2a6ab0"), WHITE)
branch("U.S. Air Force", "U.S. AIR FORCE", "#111113", "#1f4a94", crest("air"), WHITE)
branch("U.S. Space Force", "U.S. SPACE FORCE", "#111113", "#1f3a54", path("M34 7L45 41L34 33L23 41Z", "#c9ced6") + path("M34 14L40 34L34 30L28 34Z", "#111113") + lab(34, 47, "SPACE FORCE", 5.6, "#e4e7ec", 34), WHITE)


# ------------------------------------------------------------------ medals

def medal_plate(design, name, small, form, x0=120, x1=272, top=28, s=1.08, **kw):
    """A white sheet with the campaign medal at the left over a small caption."""
    cap = rows(38, *((t, 104 + i * 6.6, 5.4, w) for i, (t, w) in enumerate(small)), family=OLDSERIF)
    kw = {"head": "#2f3a9c", "hw": 122, **kw}
    plate(design, inset("#d3d6dc", 1) + medals.medal(name, 38, top, s) + cap, form=form, x0=x0, x1=x1, y=46, h=70, s=6.8, **kw)


medal_plate("Korean War Veteran", "korea_service", (("VETERAN", 24), ("OF THE", 18), ("KOREAN WAR", 36)), "AA", 126, 224)
medal_plate("Operation Desert Storm", "sw_asia", (("VETERAN OF", 32), ("OPERATION", 30), ("DESERT STORM", 42)), "00A")
medal_plate("Operation Enduring Freedom", "afghanistan", (("VETERAN OF", 32), ("OPERATION", 30), ("ENDURING", 28), ("FREEDOM", 26)), "0AA")
medal_plate("Operation Iraqi Freedom", "iraq", (("VETERAN OF", 32), ("OPERATION", 30), ("IRAQI", 17), ("FREEDOM", 26)), "AA0")
plate("Vietnam Veteran", inset("#d3d6dc", 1) + medals.medal("vietnam", 38, 34, 1.4), form="00000", x0=94, x1=278, y=44, s=7.4, ink="#2f9a54", head="#d8283a", hw=122, foot="VIETNAM VETERAN", foot_c="#d8283a", fw=156, fs=13.6, ff=SERIF)
plate("Purple Heart", inset("#d3d6dc", 1) + lab(38, 22, "PURPLE", 9, "#7a4ab0", 36, SERIF) + medals.medal("purple_heart", 38, 26, 1.5) + lab(38, 122, "HEART", 9, "#7a4ab0", 30, SERIF), form="00000", x0=84, x1=276, y=42, ink="#6a48a8", head="#5a3f98", hf=SERIF, hw=112, foot="COMBAT WOUNDED", foot_c="#5a3f98", fw=158, fs=13.6, ff=SLAB, month=False)
plate("Armed Services Occupation Medal", inset("#c3c6cc", 1) + g(ins.bar(-13, 0, 26, 42, OCCUPATION, edge="none", sw=0) + circle(0, 60, 17, "#b88a4c", stroke="#5a3c18", sw=1.4) + path("M-9 64H9V58H-9ZM-6 58V52H6V58M-10 68H10", "none", stroke="#5a3c18", sw=1.4), 32, 32) + g(ins.bar(-13, 0, 26, 42, OCCUPATION, edge="none", sw=0) + circle(0, 60, 17, "#a8763c", stroke="#4a2f14", sw=1.4) + path("M-9 56C-4 50 4 50 9 56V66C4 62 -4 62 -9 66Z", "none", stroke="#4a2f14", sw=1.4) + lab(0, 71, "OCCUPATION", 4, "#3a240c", 24), 66, 38), form="AAA000", x0=94, x1=284, y=40, face="#e9e9e9", head="#a83a30", hw=150, hs=24, foot="ARMED SERVICES OCCUPATION MEDAL", foot_c=INK, fw=150, fs=9.6, ff=OLDSERIF)
plate("Congressional Medal of Honor", lambda k: line(16, 14, 24, 134, "#a87c3c", 3) + circle(16, 14, 3, "#d8b04a") + wave(18, 26, 88, 62, .1, .6, .9) + g(path("M-26 -14C-16 -6 16 -6 26 -14L22 2C12 8 -12 8 -22 2Z", "#5a8ac8", stroke="#2a4a80", sw=1) + "".join(star(x, y, 2, WHITE) for x, y in ((-14, -4), (-7, -1), (0, 1), (7, -1), (14, -4))) + rect(-8, 6, 16, 8, "#c9a24a", stroke="#6a4a14", sw=.8) + circle(0, 32, 19, "#3a6a44") + star(0, 32, 19, "#d8b04a", rot=90, stroke="#6a4a14", sw=1) + circle(0, 32, 7.6, "#c89a3c", stroke="#6a4a14", sw=1), 128, 56), form="0", x0=214, x1=240, y=50, h=60, ink=BLUE, head=BLUE, **SHEET, foot="Medal of Honor", foot_c="#17375c", fw=92, fx=180, fs=13, fkw=dict())


# ------------------------------------------------------------------ service and family

RED = "#b0283a"
plate("Ex-Prisoner of War", g(path("M-40 -36H40C42 -4 30 24 0 42C-30 24 -42 -4 -40 -36Z", "none", stroke=RED, sw=3.4) + path("M-26 -28L-32 -4M-26 -28L-20 -4M26 -28L20 -4M26 -28L32 -4M0 -36V26M-27 -28H27", "none", stroke=RED, sw=2.4) + path("M-34 -4C-32 4 -20 4 -18 -4ZM18 -4C20 4 32 4 34 -4Z", RED) + lab(-14, 14, "P", 14, RED, None, SERIF) + lab(14, 14, "W", 14, RED, None, SERIF) + arc_text("NON SOLUM ARMIS", 58, 180, 10, RED, span=94, family=SANS, cx=0, cy=-8, inside=True), 58, 66, .84), form="000", x0=132, x1=238, ink=BLUE, head=RED, foot="EX-PRISONER OF WAR", fw=160, fs=14, ff=SLAB, **SHEET)


def fallen(k):
    def rose(cy, c, dk, petals):
        return "".join(circle(round(42 + 21 * math.cos(i * math.tau / petals), 1), round(cy + 21 * math.sin(i * math.tau / petals), 1), 6.4, c, stroke=dk, sw=.8) for i in range(petals)) + circle(42, cy, 21, c)
    return rect(0, 0, 300, 150, "#2a68c0") + rect(5, 5, 290, 140, "#7aa8e0", rx=10) + rect(10, 10, 280, 130, WHITE, rx=9) + rose(48, "#f0a83c", "#a8641c", 10) + circle(42, 48, 17, "#5a2a7c") + star(42, 48, 15, "#f5c22c", stroke="#a8641c", sw=1) + rose(103, "#f2b45a", "#b8742c", 8) + "".join(path(f"M42 103C{42 + 16 * math.cos(a - .5):.1f} {103 + 16 * math.sin(a - .5):.1f} {42 + 16 * math.cos(a + .5):.1f} {103 + 16 * math.sin(a + .5):.1f} 42 103Z", "none", stroke="#b8742c", sw=1.2) for a in (i * math.tau / 6 for i in range(6)))


plate("Families of the Fallen", fallen, form="AA00", x0=112, x1=252, y=42, ink="#2f5aa4", head="#d8303a", hs=22, hw=130, foot="FAMILIES OF THE FALLEN", foot_c="#d8303a", fw=158, fs=12.4, fx=158, fy=138, ff=SLAB, month=dict(y=18))


def mother(k):
    return (rect(0, 0, 300, 24, "#17235c") + rect(0, 24, 300, 95, "#a4b0c8") + rect(0, 119, 300, 31, "#c88a1c") + "".join(circle(round(36 + 23 * math.cos(i * math.tau / 12), 1), round(76 + 23 * math.sin(i * math.tau / 12), 1), 6, "#e8b43c") for i in range(12)) + circle(36, 76, 24, "#e8b43c") + circle(36, 76, 19, "#7a2478") + star(36, 76, 16, "#f5c83c") + arc_text("GOLD STAR", 34, 0, 10.4, "#d8303a", span=104, family=WIDE, cx=36, cy=76) + arc_text("MOTHER", 34, 180, 10.4, "#d8303a", span=70, family=WIDE, cx=36, cy=77, inside=True) +
            path("M2 149L20 122L38 149Z", "#17235c", stroke="#c8202e", sw=2.4) + star(20, 141, 6, "#f5c83c") + path("M104 36H262L268 44L274 48V108H104Z", "#8a98b8"))


plate("Gold Star Mother", mother, form="0000", x0=116, x1=262, y=43, h=60, ink="#17235c", head="#e8b43c", hs=19, hy=20, hw=118, foot="HONORING THOSE WHO HAVE FALLEN", foot_c="#17171a", fw=164, fs=10.6, fx=138, fy=138, ff=SANS, month=dict(y=8, fill=WHITE, ink=INK))
plate("National Guard", fit("honors.minuteman", 46, 78, h=92, hat=RED, skin="#e6d8d4", coat=STEEL, vest=RED, legs="#c8606c", ink=RED) + "".join(g(path("M0 -14L4 -4V8H-4V-4ZM-4 2L-9 9H9L4 2Z", RED), x, y, rotate=a) for x, y, a in ((16, 52, 34), (78, 62, 34), (80, 100, 34))), form="000", x0=136, x1=240, y=46, ink=BLUE, head=RED, foot="NATIONAL GUARD", fw=162, fs=15, ff=SLAB, **SHEET)
plate("Pearl Harbor Survivor", inset("#24406c", 1.6) + circle(60, 76, 50, "#eef0f2", stroke="#17375c", sw=2) + circle(60, 76, 34, "#dfe4e8", stroke="#17375c", sw=1.4) + arc_text("PEARL HARBOR SURVIVORS", 38.4, 0, 9, "#17375c", span=236, family=SANS, cx=60, cy=76) + arc_text("DECEMBER 7, 1941", 38.4, 180, 6.6, "#17375c", span=86, family=SANS, cx=60, cy=76, inside=True) + g(ins.eagle_up("#e8ecf0", "#17375c", shield=False), 60, 74, .62) + path("M40 96C52 90 66 100 82 90L80 98C66 106 54 98 42 102Z", "#c8283a"), form="000", x0=150, x1=250, y=46, ink="#c8283a", head="#c83a3c", hf=SANS, hy=26, hx=154, foot="Pearl Harbor Survivor", foot_c="#a8283a", fw=136, fs=13.6, fx=150, **{**SHEET, "hw": 124, "hs": 22})
plate("U.S. Veteran", lab(48, 54, "U.S.", 13, "#1f4a7c", 24, SLAB) + g(ins.eagle_up("#4a7a94", "#1f4a64", "#e6ecee", "#c9a24a"), 48, 84, .74) + "".join(star(x, y, 5, "#c0808c") for x, y in ((22, 66), (74, 66), (14, 84), (82, 84), (22, 102), (74, 102))) + arc_text("VETERAN", 48, 180, 12, "#1f4a7c", span=78, family=SLAB, cx=48, cy=76, inside=True), form="00000", x0=98, x1=280, y=50, ink=BLUE, head=BLUE, **SHEET)


def first_division(k):
    camo = "".join(rect((i * 53) % 300 - 10, (i * 29) % 150, 18 + i * 7 % 26, 4 + i % 3 * 2, c, opacity=.75) for i in range(150) for c in (("#a3a5a8", "#d3d4d6", "#8d9094", "#e4e5e6")[i % 4],))
    badge = path("M32 64H70V92C70 102 60 106 51 110C42 106 32 102 32 92Z", "#1c1c1e", stroke="#5a5c60", sw=1.4) + path("M38 70H64V90C64 97 57 100 51 103C45 100 38 97 38 90Z", "#4a5234") + lab(51, 95, "1", 24, "#d8283a", None, SERIF, "900")
    return rect(0, 0, 300, 150, "#bcbec1") + camo + rect(16, 12, 38, 38, WHITE, rx=4) + badge + arc_text("1ST INFANTRY DIVISION", 40, 0, 10.4, "#7a2c24", span=170, family=SLAB, cx=51, cy=96) + star(20, 100, 7, "#e2c89a", stroke="#5a4a2c", sw=.8) + star(82, 100, 7, "#e2c89a", stroke="#5a4a2c", sw=.8) + lab(48, 125, "FORT RILEY", 7.4, "#a8803c", 42, SERIF)


plate("1st Infantry Division", first_division, form="AAA000", x0=98, x1=284, y=40, h=66, head="#1c1c1e", hw=150, hs=24, hkw=dict(stroke="#c9b45a", sw=1.6), over="".join(lab(x, y, t, s, c, w, f, "900") for x, y, t, s, c, w, f in ((152, 114, "GARRISON-FORT RILEY", 7.6, "#4a6a34", 82, SERIF), (210, 118, "1IDSB", 12, INK, 36, SERIF), (140, 126, "2ABCT", 12, INK, 46, SERIF), (196, 131, "DIVARTY", 11, "#5a7a3c", 54, SLAB), (110, 142, "1CAB", 16, INK, 52, SLAB), (166, 142, "1ABCT", 12, INK, 48, SERIF))))
