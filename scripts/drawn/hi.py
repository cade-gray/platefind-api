"""Hawaii's plates. The four state specialty designs are drawn against the
pictures on Honolulu's special plates page; the organization plates against the
decals in its Organization License Plate Decal Program guidelines (Dec 2025);
the veteran plates against the Office of Veterans' Services examples (all Dec
2026). References are in reference-images/hawaii/. An organization plate is the
rainbow plate with a four-inch decal at the left; Honolulu publishes the decals
but no whole plate, so where the decal sits is our reading of that rule."""

import math
import random

import dies
import insignia as ins
from badges import fire_cross
from clubs import rope_ring
from kit import SANS, circle, drawn, g, line, path, rect, star
from mt import CON, MY, SLAB, T, oval
from newengland import blob
from northwest import WHITE, clouds

INK = "#17171b"
ROUND = "'Gotham','Montserrat','Avenir Next','Helvetica Neue',Arial,sans-serif"


def hi(design):
    return drawn("Hawaii", design)


def num(k, chars, x0, x1, c=INK, y=43, h=70, s=8, ratio=.76, **kw):
    return dies.fit(chars, x0, x1, y, h, s, c, ratio, **kw)


def bolts(c="#d9dadd", low=True, edge=None):
    return "".join(circle(x, y, 3.4, c, stroke=edge, sw=.6 if edge else None) for x, y in ((66, 13), (236, 13), *(((66, 137), (236, 137)) if low else ())))


def bow(o=.62):
    """The pastel rainbow: soft bands from pink outside to blue inside."""
    out = ""
    for i, c in enumerate(("#ee7f98", "#f3a87c", "#f7cf5e", "#f5e08a", "#cfe3b0", "#a9d4ea")):
        r = i * 4.4
        out += path(f"M{8 + r * .9:.1f} {106 + r * .2:.1f}C{54 + r * .7:.1f} {-20 + r * 1.5:.1f} {246 - r * .7:.1f} {-20 + r * 1.5:.1f} {292 - r * .9:.1f} {106 + r * .2:.1f}", "none", o, stroke=c, sw=5.4)
    return out


def rainbow(k, name="HAWAII", c=INK):
    k.face = "#f4f3f1"
    k.add(bow(), bolts("#e3e2df", edge="#bdbcb8"), T(name, 17, c, 84, x=151, y=24, weight="600"), rect(259, 13, 17, 10, "none", stroke="#4a4a50", sw=.9))
    k.over(T("ALOHA STATE", 17, c, 142, x=150, y=141, weight="600"))


# ---------------------------------------------------- state specialty plates

def palm(x, y, s, c, seed=1, lean=6):
    r = random.Random(seed)
    o = path(f"M0 0Q{lean} -30 {lean * .4} -62L{lean * .4 + 3} -62Q{lean + 5} -30 5 0Z", c)
    for a in range(-20, 210, 23):
        t = math.radians(a + r.uniform(-6, 6))
        ex, ey = 30 * math.cos(t), -22 * math.sin(t)
        hx, hy = lean * .4 + 1.5, -62
        o += path(f"M{hx:.1f} {hy}Q{hx + ex * .55:.1f} {hy + ey - 9:.1f} {hx + ex:.1f} {hy + ey + 9:.1f}Q{hx + ex * .5:.1f} {hy + ey * .8 + 3:.1f} {hx:.1f} {hy + 3}Z", c)
    return g(o, x, y, s)


@hi("Polynesian Voyaging Society")
def voyaging(k):
    k.face = k.lin([(0, "#3c8f98"), (.35, "#7fb49c"), (.62, "#f0d48a"), (1, "#f0d48a")], 0, 0, .5, 1)
    k.add(clouds(((250, 30, 46), (210, 60, 40), (280, 62, 30)), "#f4e2a8", .35))
    k.add(path("M0 112V40C10 28 20 36 28 26C38 18 50 34 62 30C74 22 86 34 96 40C108 40 118 56 130 62C146 74 160 86 178 96C196 104 214 108 230 114Z", "#2a6a80"), path("M0 112V58C12 50 22 60 34 52C46 46 56 62 70 60C82 58 92 74 106 80C120 88 136 98 150 114Z", "#2f7a62"),
          path("M28 30C32 54 30 80 24 110M62 32C68 60 66 84 60 110M96 42C100 66 104 90 100 112M130 64C132 80 136 96 134 112M46 40L44 100M80 40L82 104M114 58L118 108", "none", stroke="#1c5268", sw=4, opacity=.6, cap="round"))
    k.add(path("M262 114L272 106L280 111L288 114Z", "#2a5a68"), rect(0, 112, 300, 26, k.lin([(0, "#4fb8a4"), (1, "#7cc8a8")])), path("M20 120H120M150 118H240M60 127H180M200 126H290M10 133H90", "none", stroke="#a8e0c0", sw=1.4, opacity=.8), path("M0 136C60 130 120 138 180 134S260 134 300 136V150H0Z", "#d8bc7c"))
    sail = lambda s: path("M0 0C-4 -22 -2 -46 4 -62C14 -44 16 -20 12 0Z", "#b8392c", stroke="#6a1a18", sw=.8) + path("M4 -58C6 -38 6 -18 5 -1", "none", stroke="#7a221c", sw=.8)
    boat = path("M-4 -4C4 4 12 6 24 6H62C70 6 76 2 80 -6C82 4 78 12 70 13H16C6 12 -2 6 -4 -4Z", "#6a2a1c") + path("M-2 -1C6 5 14 7 24 7H62C70 6 75 3 78 -2", "none", stroke="#f0dca8", sw=1.8) + rect(14, -4, 44, 9, "#3a2018") + "".join(rect(18 + i * 7, -9, 2.4, 6, "#241410") for i in range(6)) + line(4, -34, 26, 0, "#3a2018", .7) + line(56, -66, 74, 2, "#3a2018", .7)
    k.add(g(boat + g(sail(1), 24, -2) + g(sail(1), 44, -2, 1.12), 20, 111, .92), palm(16, 146, 1.32, "#1c3034", 3, 5), palm(-6, 150, 1.0, "#14262a", 7, 9), g("".join(path(f"M0 0Q{x} {-16} {x * 2} {-6}Q{x} {-9} 0 0", "#14262a") for x in (-8, 8, -5, 5, 11)), 14, 148, 1.2))
    bird = path("M0 6C5 2 9 2 12 5C14 1 18 -2 24 -3C20 1 17 4 15 8C18 9 20 11 21 14C17 12 14 11 11 10C7 11 3 9 0 6Z", WHITE)
    k.add(T("HAWAIʻI", 19, WHITE, 78, x=152, y=27, family=ROUND, weight="800"), g(bird, 92, 14, .52), g(bird, 212, 14, -.52, .52), bolts("#eef0ea", edge="#8aa09a"))
    k.over(num(k, "PV482", 97, 278, WHITE, 39, 73, 7.8), circle(95, 131, 7.6, "none", stroke=WHITE, sw=1.2) + path("M90 132C91 127 94 125 96 126C99 127 99 131 96 132M89 134Q95 137 101 134", "none", stroke=WHITE, sw=1.3, cap="round"), T("ALOHA STATE", 13.4, WHITE, 91, x=152, y=134.6, family=ROUND, weight="800"), T("POLYNESIAN VOYAGING SOCIETY", 5.2, WHITE, 91, x=152, y=141, family=ROUND), rect(202, 124, 17, 14, "none", stroke=WHITE, sw=.9) + path("M205 127H216M205 131H216M205 135H216M208 126V136M213 126V136", "none", stroke=WHITE, sw=.8))


def surfer():
    """An unnamed smiling waterman, shoulders up. Box 0,0,96,122."""
    s, d, h = "#a8683c", "#5a2c18", "#141014"
    o = blob([(2, 124), (6, 104), (20, 92), (40, 86), (62, 86), (84, 92), (100, 100), (102, 124)], s) + path("M22 90C22 106 26 116 30 124H48C38 112 34 100 36 86ZM76 88C78 104 78 114 76 124H92C94 110 92 98 88 92Z", "#1b1a22")
    o += path("M38 74H70V96C60 104 46 102 38 92Z", "#8a5030")
    o += blob([(32, 34), (31, 54), (36, 72), (46, 84), (56, 87), (66, 82), (76, 68), (80, 50), (78, 32), (56, 20)], s) + oval(80.6, 52, 4, 8, "#9a5c34")
    o += path("M66 84C78 74 82 56 78 32C76 46 72 62 60 76Z", d, .35)
    o += path("M31 40C28 28 30 18 38 14C40 9 48 9 52 11C58 6 68 8 72 12C82 14 86 28 82 46C80 40 79 36 76 30C72 24 64 24 58 20C50 20 40 24 36 30Z", h) + path("M40 18C48 13 58 14 66 18M52 14C62 11 72 16 78 26M44 22C52 18 60 20 68 24", "none", stroke="#3a343c", sw=1.6, cap="round")
    o += path("M36 42Q42 37 49 41M58 41Q66 36 73 42", "none", stroke=h, sw=2.8, cap="round") + path("M38 48Q43 44.6 48 48Q43 50 38 48ZM60 48Q65 44.6 71 48Q65 50 60 48Z", WHITE, stroke=h, sw=.8) + circle(43.6, 47.4, 1.8, h) + circle(65.6, 47.4, 1.8, h)
    o += path("M54 46C52 54 49 58 50 61Q55 64 60 61", "none", stroke=d, sw=1.4, cap="round") + path("M42 66Q55 71 69 65Q64 78 55 78Q46 77 42 66Z", WHITE, stroke="#7a2a20", sw=1.5) + path("M37 62Q38 70 43 74M74 60Q74 68 69 74", "none", stroke=d, sw=1)
    return o


@hi("Duke Kahanamoku")
def duke(k):
    k.face = k.lin([(0, "#1f7cc8"), (.4, "#8fcbec"), (.62, "#e0eef4"), (1, "#e0eef4")])
    k.add(clouds(((60, 34, 60), (170, 26, 70), (30, 60, 40), (240, 44, 40)), "#d8eef8", .55))
    k.add(path("M0 90V82L20 80L50 78C64 68 78 62 96 60C112 56 128 56 138 58C152 64 162 74 172 78L206 86V92Z", "#5f8a74"), path("M52 80L70 68L78 78L90 62L100 78L116 60L122 78L138 60L146 78L160 72L172 82", "none", stroke="#3c6452", sw=2.4, opacity=.7), path("M0 86Q40 80 90 84T206 88V94H0Z", "#2c5a3a"), rect(0, 92, 300, 58, k.lin([(0, "#58b8d8"), (.4, "#1f78c8"), (1, "#1450a0")])))
    k.add("".join(path(f"M{x} {y}q20 -5 44 0t44 0", "none", stroke="#8fd4ee", sw=1.4, opacity=.7) for x, y in ((0, 104), (100, 110), (20, 120), (130, 126), (60, 138), (180, 142), (-20, 132))))
    k.add(path("M176 110C200 104 214 84 226 74C240 62 260 66 270 60V140H190Z", "#3a98d8") + path("M172 110C196 100 206 86 226 72C220 88 208 104 194 112Z", WHITE, .85) + path("M206 108C220 98 232 84 250 76M214 116C230 106 240 96 256 90", "none", stroke="#a8dcf4", sw=2, opacity=.8))
    k.add(path("M194 104L232 88L236 90L198 107Z", "#8a4a24"), g(path("M0 0L2 -10L0 -18L-6 -14L-7 -16L0 -22L3 -26H7L8 -22L15 -20L14 -18L8 -18L7 -10L10 -1L7 0L4 -8L3 0Z", "#8a5030") + circle(5, -28, 2.6, "#2a1a14"), 214, 96, .92))
    k.add(g(surfer(), 199, 20, 1.08), T("HAWAIʻI", 20, WHITE, 90, x=150, y=28, family="'Futura','Avenir Next Condensed','Helvetica Neue',Arial,sans-serif"), rect(261, 15, 18, 10, "none", stroke=WHITE, sw=1.6), bolts(WHITE, low=False, edge="#3a6a90"))
    k.over(num(k, "AK482", 12, 206, "#0a0a0c", 36, 78, 10.6), T("ALOHA STATE", 9, WHITE, 68, x=150, y=129), T("OUTRIGGER DUKE KAHANAMOKU FOUNDATION", 7, WHITE, 164, x=150, y=140, family=MY, weight="500"))


def arrow(c="#f0dcc8"):
    """A park shield outline with the founding year."""
    return path("M-16 -8C-16 -14 -10 -14 -10 -18C-4 -20 4 -20 10 -18C10 -14 16 -14 16 -8M-20 -6H20M-20 10H20M-9 14C-6 20 -3 20 0 24C3 20 6 20 9 14", "none", stroke=c, sw=1.1) + T("SINCE 1916", 9, c, 36, x=0, y=5.4, family=CON, weight="600") + circle(0, -11, 1, "#e87a4a") + circle(0, 15, 1, "#e87a4a")


@hi("Haleakalā National Park")
def haleakala(k):
    k.face = k.lin([(0, "#f08a5a"), (.55, "#f4b87c"), (1, "#8f98a8")], 0, 0, 1, .2)
    k.add(path("M0 46H300V80H0Z", k.lin([(0, "#f0c8b0"), (1, "#b8a8d8")])), path("M0 50C30 44 50 56 80 52L130 60L300 60V150H0Z", "#a89cd0", .8), path("M0 54L30 48L56 58L90 66L140 74L200 78V150H0Z", "#7a78b8"), path("M170 62C190 50 214 46 236 34L262 40L300 32V150H150Z", "#5f62a0"), path("M186 56C200 50 212 52 224 46C230 54 212 58 200 62Z", "#3c3f78"),
          path("M0 84C40 78 70 92 120 88C170 84 200 70 300 76V150H0Z", "#5a56a4"), path("M60 104C110 96 170 104 230 92C260 88 280 92 300 90V150H40Z", "#403c84"), path("M80 124C140 112 210 124 300 110V150H70Z", "#302c68"), path("M112 100C150 94 190 100 226 86", "none", stroke="#8a88cc", sw=1.6, opacity=.6))
    sword = "".join(line(0, 0, round(11 * math.cos(math.radians(a)), 1), round(-11 * math.sin(math.radians(a)), 1), "#c8d0e4", 1.3) for a in range(0, 181, 15))
    k.add(g(sword, 232, 137), g(sword, 262, 141, .42), g(sword, 196, 125, .38), g(sword, 276, 137, .3))
    goose = blob([(-6, 152), (-6, 96), (10, 92), (30, 88), (52, 94), (72, 108), (86, 128), (94, 152)], "#a89a92") + path("M14 104Q34 98 52 106M8 116Q34 108 62 120M10 128Q40 120 72 134M14 140Q44 132 80 146", "none", stroke="#7a6c68", sw=2, cap="round")
    goose += blob([(8, 92), (10, 66), (8, 42), (12, 28), (26, 30), (24, 50), (26, 70), (34, 92), (20, 98)], "#f2e8dc") + path("M12 50Q16 54 14 62M20 48Q22 56 19 66M14 70Q18 74 16 84M22 74Q26 80 25 88", "none", stroke="#b8a898", sw=1.1)
    goose += blob([(9, 34), (8, 22), (15, 16), (24, 17), (31, 24), (40, 29), (40, 33), (31, 37), (20, 40)], "#1f1a1c") + circle(22, 25, 2.1, "#f2e8dc") + circle(22, 25, 1.1, INK)
    k.add(goose, g(arrow("#e4d8ec"), 57, 72), T("HAWAII", 15.4, WHITE, 74, x=150, y=25.6, family=ROUND, weight="800"), bolts("#26222c"))
    k.over(num(k, "AK482", 92, 282, "#fdfaf8", 42, 71, 7.4), T("ALOHA STATE", 8.4, WHITE, 68, x=150, y=130, family=ROUND, weight="800"), T("HALEAKALĀ NATIONAL PARK", 7.4, WHITE, 134, x=150, y=140, family=ROUND, weight="500"))


@hi("Hawaiʻi Volcanoes National Park")
def volcanoes(k):
    k.face = k.lin([(0, "#6aa882"), (.35, "#a8ac7c"), (.7, "#d8a074"), (1, "#e0935e")], 0, .6, 1, 0)
    r = random.Random(2)
    k.add(clouds(((100, 40, 50), (240, 50, 50), (40, 26, 44)), "#c8bc90", .25), path("M160 14C152 32 146 60 146 94H176C178 60 172 30 160 14Z", "#ee5a38"), "".join(circle(round(161 + r.gauss(0, 9), 1), round(r.uniform(18, 92), 1), round(r.uniform(.6, 1.8), 1), r.choice(("#ee5a38", "#f58a4a", "#d8402c"))) for _ in range(70)))
    k.add(path("M0 108C30 104 70 100 100 92C122 84 134 76 146 70L160 88L174 66C196 72 214 84 236 94C260 100 280 102 300 104V150H0Z", "#26302e"), path("M16 114C44 106 60 110 86 102C70 112 44 114 20 118Z", "#ee5a38"), path("M158 88C164 100 172 108 188 112C210 118 232 124 234 134C238 142 246 148 254 150H200C204 140 196 132 184 124C170 116 158 106 158 88Z", "#ee5a38"), path("M270 90C262 86 268 76 276 80C276 70 288 68 290 78C298 74 304 82 298 90L300 100H266Z", "#f4eee4"))
    fern = path("M0 0Q-10 -20 -30 -30" + "".join(f"M{-i * 3.4:.1f} {-i * 6 + i * i * .3:.1f}l-9 1M{-i * 3.4:.1f} {-i * 6 + i * i * .3:.1f}l2 -9" for i in range(1, 9)), "none", stroke="#141e1c", sw=2, cap="round")
    k.add(g(fern, 40, 146, 1.1), g(fern, 8, 150, -1.1, 1.1), g(fern, 290, 150, .9), g(fern, 262, 152, -.9, .9), g(fern, 80, 152, .7), rect(0, 142, 300, 8, "#141e1c", opacity=.6))
    k.add(g(arrow(), 51, 72), T("HAWAII", 15.4, WHITE, 74, x=150, y=25.6, family=ROUND, weight="800"), bolts("#1c2422"))
    k.over(num(k, "AK482", 92, 278, "#fdfaf8", 42, 71, 7.4), T("ALOHA STATE", 8.4, WHITE, 68, x=150, y=130, family=ROUND, weight="800"), T("HAWAIʻI VOLCANOES NATL. PARK", 7.4, WHITE, 146, x=150, y=140, family=ROUND, weight="500"))


# ------------------------------------------------------- organization decals

def org(design, art, face="#f3efe2", chars=None):
    """A decal 100 units square, set at the left of the rainbow plate."""
    @hi(design)
    def fn(k):
        rainbow(k)
        body = art(k) if callable(art) else art
        k.over(g(rect(0, 0, 100, 100, face, rx=1.5, stroke="#b8b6ae", sw=.8) + body, 9, 34, .86))
        k.over(num(k, chars or dies.letters(k.slug, 2) + k.number(3), 104, 289, INK, 41, 74, 7.8))
    return fn


def honu():
    o = blob([(47, 14), (32, 24), (24, 42), (28, 62), (42, 74), (56, 72), (66, 58), (69, 38), (62, 20)], INK) + blob([(36, 20), (24, 18), (20, 8), (28, 4), (38, 12), (42, 18)], INK)
    o += blob([(58, 20), (62, 8), (74, 4), (84, 12), (74, 14), (66, 20)], INK) + blob([(24, 40), (12, 44), (8, 62), (12, 62), (22, 50)], INK) + blob([(60, 66), (70, 74), (74, 78), (74, 70), (66, 62)], INK) + blob([(36, 72), (30, 82), (34, 88), (42, 82), (46, 74)], INK) + path("M50 74L52 82L54 74Z", INK)
    return o + path("M46 38C38 38 38 26 46 25C54 24 56 34 49 36C44 36 45 30 48 30M58 24C60 34 54 42 44 42C34 42 31 38 30 34C30 50 34 62 48 68V46M52 68V46C54 42 58 38 63 38C64 42 58 44 53 47M53 52C57 47 62 46 64 48C63 52 58 52 53 57M53 62C57 56 61 55 63 57C61 62 57 62 53 67", "none", stroke="#f3efe2", sw=1.4, cap="round", join="round")


org("Bishop Museum", honu() + T("BISHOP", 8.4, INK, 56, x=50, y=92, family=SLAB, weight="900") + T("MUSEUM", 6.6, INK, 56, x=50, y=98.4, family=SLAB, weight="900"))


def fire_decal():
    red = "#d4242c"
    c = fire_cross(red, INK, red, "", foot=(), pointed=False, sw=2)
    o = g(c, 50, 50, 1.4) + ins.arc_text("HAWAII", 33, 0, 9.4, INK, span=52, family=SANS, weight="800", cx=50, cy=50) + ins.arc_text("FIREFIGHTER", 34, 180, 7.6, INK, span=68, family=SANS, weight="800", inside=True, cx=50, cy=50)
    gold = "#c8862c"
    o += circle(50, 50, 17, red, stroke=INK, sw=1.6) + "".join(g(rect(-1.4, -16, 2.8, 32, gold, stroke=INK, sw=.6), 50, 50, rotate=a) for a in (45, -45)) + path("M36 56C36 44 42 38 50 38S64 44 64 56L68 60C58 57 42 57 32 60Z", gold, stroke=INK, sw=1) + path("M46 43H54V52L50 56L46 52Z", "#7a4a14", stroke=INK, sw=.7)
    ladder = path("M-9 -3H9M-9 3H9M-6 -3V3M-2 -3V3M2 -3V3M6 -3V3", "none", stroke=INK, sw=1.2)
    hyd = path("M-3 9V-5C-3 -9 3 -9 3 -5V9ZM-5 -1H5M-5 9H5", "none", stroke=INK, sw=1.4)
    return o + g(ladder, 17, 50, .9, rotate=50) + g(ladder, 17, 50, .9, rotate=-50) + g(hyd, 83, 50)


org("Hawaiʻi Firefighters", lambda k: fire_decal())
org("America United", rect(1, 1, 98, 98, "#2438a8") + rect(50, 1, 49, 49, "#f3f1ea") + rect(50, 50, 49, 49, "#d8262c") + star(16, 16, 12, "#f3f1ea") + star(33, 38, 12, "#f3f1ea") + star(17, 61, 12, "#f3f1ea") + star(33, 83, 12, "#f3f1ea")
    + g(T("AMERICA", 14, "#2438a8", 40, x=0, y=5), 74, 28, 1, 3) + g(T("UNITED", 14, "#f3f1ea", 40, x=0, y=5), 74, 68, 1, 2.8) + T("SEPT. 11, 2001", 6, "#f3f1ea", 40, x=74, y=95), chars="AU482")


def block_h():
    d = "M8 16H42V38H58V16H92L86 26L92 34L86 42L92 50L86 58L92 66L86 74L96 88H58V64H42V88H4L14 74L8 66L14 58L8 50L14 42L8 34L14 26Z"
    g_ = "#14452c"
    return path(d, "none", stroke="#a9acb0", sw=9, join="miter") + path(d, "none", stroke=INK, sw=4.4) + path(d, "none", stroke=WHITE, sw=2) + path(d, g_) + path("M20 26L30 34L20 42L30 50L20 58L30 66L20 74M80 26L70 34L80 42L70 50L80 58L70 66L80 74", "none", stroke=WHITE, sw=2.6, join="miter")


org("University of Hawaiʻi", g(block_h(), 4, 3, .92))

GRN = "#4a9a4c"
HS = "".join(T(t, 11.6, INK, w, x=50, y=y, family="'Optima','Gill Sans','Helvetica Neue',Arial,sans-serif", weight="800") for t, w, y in (("Hawaiian", 50, 70), ("Humane", 44, 81.5), ("Society", 40, 93)))
animal = lambda d, extra="": path(d, "none", stroke=GRN, sw=4.4, join="round", cap="round") + extra + HS
org("Hawaiian Humane Society - Dog", animal("M12 12C16 17 24 18 32 19C44 21 56 21 64 16L68 8L74 6L73 12L82 17L78 24L68 26C62 30 62 38 66 50H57C54 44 54 38 50 35C44 36 40 36 36 35C34 40 32 44 34 50H25C25 42 24 36 24 26C18 24 12 20 12 12Z"), WHITE)
org("Hawaiian Humane Society - Cat", animal("M22 4C16 10 18 18 24 22C26 30 24 40 22 50H31C32 44 34 38 38 37C44 39 50 39 55 37C56 42 57 46 57 50H66C66 40 66 34 69 29C76 28 80 24 80 20L80 8L73 13C68 13 65 14 63 16C54 24 42 24 34 21C30 18 26 12 28 6Z", path("M80 20L90 17M80 22L90 24", "none", stroke=GRN, sw=2)), WHITE)
org("Hawaiian Humane Society - Bird", animal("M30 26C36 20 36 12 46 6C54 2 62 6 64 12C62 14 58 18 58 24C64 24 70 20 76 20C76 28 70 32 66 36L74 46C64 48 56 46 50 46C38 46 32 42 32 36L22 30Z"), WHITE)


def police():
    y, b = "#e6cf3c", "#2440a0"
    o = circle(0, 0, 46, WHITE) + rope_ring(45, y, "#3a3410", 4.4, 46) + circle(0, 0, 30, b, stroke=INK, sw=1) + ins.arc_text("HONOLULU POLICE", 32.6, 0, 9, INK, span=146, family="Georgia,'Times New Roman',serif") + ins.arc_text("RELIEF ASSOCIATION", 32.6, 180, 9, INK, span=160, family="Georgia,'Times New Roman',serif", inside=True) + star(-37.6, 0, 3, b) + star(37.6, 0, 3, b)
    o += path("M-18 -10C-16 -14 -10 -14 -8 -18C-12 -22 -16 -22 -18 -20C-14 -28 -6 -26 0 -28C6 -26 14 -28 18 -20C16 -22 12 -22 8 -18C10 -14 16 -14 18 -10C22 2 20 14 12 18L8 26H-8L-12 18C-20 14 -22 2 -18 -10Z", y, stroke="#3a3410", sw=1)
    o += rect(-16, -15, 32, 7, "#4a4210", rx=2) + T("HONOLULU", 5.4, y, 28, x=0, y=-9.6) + rect(-10, -6, 20, 14, "#f4e88a", stroke="#3a3410", sw=.8) + path("M0 -6V8M-10 1H10M-10 -4H0M-10 -2H0M0 4H10M0 6H10", "none", stroke="#3a3410", sw=.7) + rect(-18, 9, 36, 8, INK, stroke=y, sw=.8) + T("POLICE", 7, y, 28, x=0, y=15.6) + T("1932", 5, "#3a3410", 11, x=0, y=23)
    return g(o, 50, 50, 1.03)


org("Honolulu Police Relief Association", lambda k: police())


def kamehameha():
    b = "#1c3aa0"
    # letters round an oval: set on a circle, then squeezed
    ringed = circle(0, 0, 48, b) + circle(0, 0, 45.6, "none", stroke=WHITE, sw=1) + circle(0, 0, 33, WHITE, stroke=WHITE, sw=1) + ins.arc_text("KAMEHAMEHA SCHOOLS · 1887", 36.4, 0, 9, WHITE, span=226, family=SANS, weight="800") + ins.arc_text("IMUA", 36.4, 180, 9.6, WHITE, span=40, family=SANS, weight="800", inside=True)
    o = g(ringed, 0, 0, .74, .98)
    o += path("M-13 27H14V24H8L7 6C12 0 11 -8 7 -13L4 -17C5 -24 -4 -25 -4 -17L-9 -14L-19 -22L-21 -20L-12 -6L-13 24Z", b) + path("M-5 -8C-6 2 -7 12 -8 23M4 -8C5 4 5 14 4 24M-2 -10V4H3V-10ZM-3 24V10M0 10V24M-11 0L-11 20", "none", stroke=WHITE, sw=1.1) + path("M-5 -18C-8 -28 4 -31 6 -20", "none", stroke=b, sw=2.4) + line(12, -46, 10, 25, b, 1.4) + path("M7 -10L11 -6", "none", stroke=b, sw=3)
    return g(o, 50, 50)


org("Kamehameha Schools", lambda k: kamehameha(), "#f6f6f2")


def iiwi():
    o = circle(50, 50, 47, "#fbfaf4", stroke=INK, sw=1) + ins.arc_text("PROTECT OUR", 37.4, -4, 9.6, INK, span=92, family=SANS, weight="800", cx=50, cy=50) + ins.arc_text("NATIVE SPECIES", 37.4, 180, 9.6, INK, span=112, family=SANS, weight="800", inside=True, cx=50, cy=50)
    o += path("M62 34L88 23L89 28L70 38Z", INK) + blob([(24, 34), (28, 27), (38, 25), (54, 29), (70, 32), (68, 42), (56, 52), (44, 50), (34, 40)], "#d8303a") + path("M42 44C48 34 60 32 74 30C70 38 58 46 42 44Z", "#17181c") + path("M24 33C16 32 12 36 12 43C15 38 18 37 26 37Z", "#e0803c", stroke="#a84a1c", sw=.5) + circle(28.6, 32.4, 1.5, INK)
    o += "".join(line(28, 63, round(28 + 21 * math.cos(math.radians(a)), 1), round(62 + 19 * math.sin(math.radians(a)), 1), "#b84a68", .9) for a in range(150, 300, 6))
    o += "".join(path("M0 0C5 -5 10 -4 13 0C10 4 5 4 0 0Z", "#2f7a3c", stroke="#1c4a24", sw=.4).replace("<path ", f'<path transform="translate({x} {y}) rotate({a})" ') for x, y, a in ((40, 60, -70), (43, 60, -30), (45, 64, 8), (43, 70, 50), (41, 74, 80), (50, 64, -20), (44, 80, 100)))
    return o + "".join(circle(x, y, 2.5, "#e8dce0", stroke="#6a4a54", sw=.5) for x, y in ((28, 64), (33, 62), (37, 65), (31, 68), (36, 70), (41, 68), (32, 73), (38, 74)))


org("Protect Our Native Species", lambda k: iiwi())
org("Shaka Project", path("M6 40C12 37 22 44 30 47C36 42 36 36 42 34C46 30 50 30 53 32C57 28 63 28 67 32C70 36 72 40 76 39C80 32 80 20 86 14C92 10 96 14 95 22C92 34 91 46 92 58C93 68 91 74 86 78L62 92C48 88 40 78 34 70C26 62 12 56 5 48C2 44 3 41 6 40Z", WHITE, stroke=INK, sw=6, join="round"), WHITE)


# ------------------------------------------------------------ veteran plates

def vet(design, words, n=4, x=None, art="", c=INK, prefix="", y0=None):
    """The rainbow plate with the qualification spelled out at the left."""
    @hi(design)
    def fn(k):
        rainbow(k)
        k.over(art)
        t = y0 or 78 - 9 * (len(words) - 1)
        for i, (w, wd) in enumerate(words):
            k.over(T(w, 16, c, wd, x=59, y=round(t + 5 + i * 18, 1), weight="500"))
        k.over(num(k, prefix + k.number(n), *(x or ((132, 288) if n == 4 else (150, 270))), INK, 41, 74, 8.2))
    return fn


vet("Combat Veteran", (("COMBAT", 82), ("VETERAN", 92)))
vet("Korea Veteran", (("KOREA", 70), ("VETERAN", 92)))
vet("Vietnam Veteran", (("VIETNAM", 86), ("VETERAN", 92)))
vet("Persian Gulf Veteran", (("PERSIAN", 78), ("GULF", 46), ("VETERAN", 84)))
vet("World War II Veteran", (("WORLD", 74), ("WAR II", 66), ("VETERAN", 92)), 3)
vet("Pearl Harbor Survivor", (("PEARL", 64), ("HARBOR", 78), ("SURVIVOR", 100)), 3)
vet("Former Prisoner of War", (("FORMER", 78), ("PRISONER", 92), ("OF WAR", 72)), 3)


@hi("Veteran")
def veteran(k):
    from northwest import flag
    rainbow(k)
    k.over(flag(18, 44, 90, 54, "#cc3a3c", WHITE, "#2f3a70", canton=.42), T("VETERAN", 13, INK, 78, x=63, y=115, weight="600"), num(k, k.number(4), 128, 284, INK, 41, 74, 8.2))


@hi("Combat Wounded")
def wounded(k):
    p = "#5a2a78"
    rainbow(k, "HAWAIʻI")
    k.over("".join(T(ch, 12, p, x=x, y=48 + i * 12.6) for x, w in ((20, "COMBAT"), (38, "WOUNDED")) for i, ch in enumerate(w)), g(ins.medal("purple_heart", 0, 0, 1.3), 70, 38), num(k, k.number(3) + "W", 106, 284, INK, 41, 74, 8.2))


@hi("Gold Star Family")
def goldstar(k):
    p, gd = "#8a2a9a", "#d8a42c"
    rainbow(k)
    s = circle(0, 0, 15, gd, stroke="#8a6414", sw=.8) + circle(0, 0, 11, p) + star(0, 0, 9.6, gd) + "".join(circle(round(13 * math.cos(math.radians(a)), 1), round(13 * math.sin(math.radians(a)), 1), 1.5, "#a87c1c") for a in range(0, 360, 30))
    k.over(T("GOLD STAR", 11.4, p, 72, x=54, y=50), g(s, 54, 75, 1.24), T("FAMILY", 11.4, p, 48, x=54, y=110), num(k, "GS" + k.number(3), 98, 288, INK, 41, 74, 7.8))
