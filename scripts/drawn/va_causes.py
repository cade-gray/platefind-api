"""Virginia's special interest plates, NASA Langley to Zeta Phi Beta, in the
DMV's order, with the wildlife conservationist series; va_orgs.py holds the
first half and the rules on marks."""

import math
import random

import badges
import fauna
import greek
import insignia as ins
import motifs
import tn_more
from emblems import ellipse, monarch
from kit import SANS, circle, g, line, path, poly, rect, star, text
from va import GOUDY, GREY, INK, ROMAN, WHITE, band, caps, clip, lab, plate, stickers, tag, virginia
from va_campus import COND, spots, stretch
from va_college import AZURE, FUT, OPT, SLABF
from va_orgs import _gothic, dashed, firs, flip

COMIC = "'Comic Sans MS','Comic Neue','Chalkboard SE',sans-serif"


def _nasa(x, y, r, b, red="#d2343c"):
    """A blue disc with the agency's initials, stars and a red swoosh."""
    s = circle(0, 0, 24, b) + "".join(circle(a, c, .8, "#dfe7fb") for a, c in ((-12, -13), (-5, -18), (6, -15), (-16, 9), (-6, 15), (4, 17), (13, 11), (16, -4), (0, -11)))
    s += ellipse(0, 0, 19, 8, "none", stroke="#dfe7fb", sw=1.1, rotate=62) + path("M-22 21C-10 12 2 4 14 2C20 -2 26 -10 30 -20C31 -8 24 4 14 8C4 8 -10 14 -22 21Z", red)
    return g(s + lab(0, 5, "NASA", 14, WHITE, 36, SANS, "800"), x, y, r / 24)


# ------------------------------------------------------------------ N

@plate("NASA Langley Research Center", head=None, box=None, digits="#1f4a80", sx=(80, 283), face=lambda k: k.lin([(0, "#7cc0e4"), (.4, "#b9def0"), (.7, "#dceef4"), (1, "#a9d8ec")]))
def _(k):
    k.add(ellipse(60, 40, 60, 18, "#f2f9fc", opacity=.55), ellipse(120, 96, 80, 22, "#f4fafc", opacity=.6), ellipse(60, 120, 70, 16, "#f4fafc", opacity=.6), path("M250 36C200 60 160 80 90 104", "none", stroke="#f4fafc", sw=1.8, opacity=.8), path("M248 30L264 32L268 28L266 33L256 39L255 35Z", "#eef5fa", stroke="#7a9cc0", sw=.6), _nasa(40, 77, 23, "#1f30b0"))
    k.over(text(150, 26, "Langley Research Center", 14, "#2a4a9c", "700", COND, fit=128), virginia("#c42c44", 150, 121, 19, 128))
    stickers(k, "#cc3044", y=126)


@plate("NASA Wallops Flight Facility", digits="#33365f", sx=(80, 262), low=False, face=lambda k: k.lin([(0, "#cfd2d8"), (.5, "#c6cedb"), (1, "#c2cfe0")]), head="#2f66b0", box=INK)
def _(k):
    b, r = "#2f62b0", "#c83c40"
    k.add(path("M60 104C100 84 130 96 160 90C200 80 220 96 296 82V100C220 106 130 104 60 104Z", "#d9dee6", opacity=.8), path("M120 128C160 112 220 122 296 112V124H120Z", "#d9dee6", opacity=.8), _nasa(38, 92, 22, b, r),
          path("M25 45L34 47L46 44L47 46L38 49L40 52L36 50L27 51L30 48Z", b), path("M66 42L56 60L58 62L52 68L50 64L48 63L54 58L64 41Z", b), path("M15 53C20 53 21 59 18 63L16.4 66H13.6L12 63C9 59 10 53 15 53ZM13.8 67.4H16.2V70H13.8Z", b), path("M12 80C10 76 14 72 16 72", "none", stroke=b, sw=1),
          path("M4 122C14 118 22 122 30 124C40 122 48 128 56 128C64 128 72 132 80 134L100 136V146H4Z", "#4f9a5c"), path("M4 128C20 126 40 134 60 134L100 137V146H4Z", "#2f7a48"), path("M90 137H296V146H86Z", "#2a5ca8"), path("M60 140C80 136 100 137 120 137", "none", stroke="#e8e2c8", sw=1.4))
    k.over(lab(150, 133, "WALLOPS FLIGHT FACILITY", 10.8, "#1c1d22", 148, "'Copperplate',Optima,sans-serif", "800"), spots((60, 137), (240, 137)))


@plate("National Air and Space Museum", digits="#1f4474", sx=(82, 283), face="#cfdbee", head="#1c2434", box="#2a3a58", low=False)
def _(k):
    d, m, hi = "#2c2e36", "#454851", "#7a7e88"
    k.add(path("M4 4H120C110 20 86 18 80 34C60 40 30 34 4 60Z", "#a4b7dc"), ellipse(90, 104, 90, 24, "#eef3fa", opacity=.8), ellipse(220, 40, 80, 20, "#e2eaf6", opacity=.8), path("M4 110C30 98 60 110 90 126C130 138 210 140 296 124V146H4Z", "#b9c9e6"), path("M284 12C274 20 280 34 292 40V12Z", "#a4b7dc"),
          # a delta-winged twin-engine jet seen from below, nose down to the right
          path("M34 70L46 66L60 78C70 86 74 96 73 106L70 107C60 106 50 98 46 90Z", m, stroke=d, sw=1), path("M10 80L22 75L38 66L48 60L62 52L72 48L64 60L60 72L52 84L42 80L34 88L24 86Z", d), path("M8 81L20 76L26 74L31 78L28 88L22 86ZM54 52L60 50L74 44L66 54L68 60L60 63Z", m, stroke=hi, sw=.7), path("M20 70L24 80M64 40L62 54", "none", stroke=d, sw=2.4), path("M34 72L37 86M44 65L56 76", "none", stroke="#c83c54", sw=1.4), path("M46 72C56 80 64 90 70 104", "none", stroke=hi, sw=1.4), path("M73 106L76 112", "none", stroke=d, sw=1))
    k.over(lab(150, 127, "National Air and Space Museum", 11, "#23283a", 176, ROMAN, "500"), lab(150, 138.4, "UDVAR-HAZY CENTER", 10.4, "#23283a", 122, ROMAN, "500"), spots((60, 134), (240, 134)))


@plate("National Rifle Association", mid=(17, 283, 110, 190), digits="#1f3058", head="#2436c0", box="#2f45c4", face="#fdfdfe")
def _(k):
    b, r, o = "#2a3fd4", "#e8403c", "#c8974a"
    k.add(ellipse(150, 78, 28, 30, "#1c2030"), ellipse(150, 78, 24, 26, r), dashed(path("M150 50.4A25.8 27.8 0 1 1 149.9 50.4", "none", stroke=b, sw=4), "15 5.2"), "".join(line(150 + 25.8 * math.cos(a), 78 + 27.8 * math.sin(a), 150 + 25.8 * math.cos(a + .06), 78 + 27.8 * math.sin(a + .06), "#e8ecfb", 1.2) for a in [i * .21 for i in range(30)]),
          path("M136 94L164 74M164 94L136 74", "none", stroke="#6a4a24", sw=2.2), g(ins.eagle_up(o, "#5a3a18", "#f3eee2", "#f0c04a", shield=False), 150, 75, .4), path("M146 78H154V84C154 88 150 90 150 90C150 90 146 88 146 84Z", "#e8ecfb", stroke="#2a3f8c", sw=.8), path("M146 78H154V81H146Z", "#2a3fb0"))
    tag(k, "The National Rifle Association", "#e2444a", 12.6, 158, "'Times New Roman Condensed','Times New Roman',serif", y=137, weight="700")


@plate("Natural Bridge", dots=True, digits="#26207c", sx=(80, 283), face="#d3d0e4", head="#c8343c", box="#d04a50", low=False)
def _(k):
    br, dk, gr = "#a86a3c", "#7a4424", "#8fa394"
    rnd = random.Random(215)

    def seed(x0, x1, y0, y1, n, cs, rr):
        return "".join(circle(round(rnd.uniform(x0, x1), 1), round(rnd.uniform(y0, y1), 1), rnd.choice(rr), rnd.choice(cs)) for _ in range(n))
    k.add(rect(4, 4, 292, 142, "#d6d2e8"), seed(6, 36, 44, 124, 190, (gr, "#7a9484", "#a9b8aa", "#c4b9c0"), (3.2, 2.2, 2.8)), seed(230, 294, 24, 62, 90, ("#a9b8aa", "#8fa394", "#c4c4d4"), (2.6, 1.8, 2.2)), seed(236, 294, 84, 144, 190, ("#8fa394", "#7a9484", "#b9b4a4", "#a9b8aa"), (2.6, 1.8, 2.2)) + seed(200, 240, 116, 144, 50, ("#a9b8aa", "#b9b4a4"), (2, 1.5)), seed(6, 56, 6, 40, 90, ("#d8c4bc", "#c49a7c", "#b9a9a4"), (2.8, 2)),
          path("M22 38C34 30 62 28 80 30L82 60C80 78 76 86 72 92C70 84 70 72 66 66C62 82 56 92 46 98L42 118H36L38 96C46 88 50 78 50 66C44 60 34 58 24 60C18 54 18 44 22 38Z", br), path("M24 60C34 58 44 60 50 66C50 78 46 88 38 96L30 90C24 82 22 70 24 60Z", "#cfd0ee"), path("M54 40C56 56 58 70 54 86M64 36C66 48 64 58 68 66M74 34C76 50 76 70 72 90M34 42C40 46 48 46 52 56", "none", stroke=dk, sw=2.2), path("M28 44L44 40M60 48L70 46M56 66L62 62", "none", stroke="#d4a47c", sw=1.8),
          path("M28 114C38 108 50 112 60 118C68 124 70 134 66 146H4V128C14 124 22 120 28 114Z", "#2f36c8"), path("M12 134C24 126 40 128 56 122M10 142C28 134 46 138 62 130M30 120C40 118 48 120 54 118", "none", stroke="#a9b4f0", sw=1.5))
    k.over(text(152, 138, "NATURAL BRIDGE", 17, "#c8303a", "700", "'Times New Roman Condensed','Times New Roman',serif", fit=158), spots((64, 134), (244, 134), fill="#17181c", r=2.8))


@plate("Newport News Shipbuilding", digits="#30356c", sx=(80, 283), low=False, face=lambda k: k.lin([(0, "#e0b06a"), (.18, "#e2c9a0"), (.34, "#dfe1e5"), (1, "#e3e5e9")]), head="#3a62b0", box="#3f66b2")
def _(k):
    n, y = "#30367c", "#e0a23c"
    k.add(ellipse(38, 71, 20, 27, "#e8eaee", stroke=n, sw=1.8), path("M38 48V72M32 54V62C32 66 44 66 44 62V54", "none", stroke=y, sw=2.4), path("M38 44L41 50H35ZM32 50L34 55H30ZM44 50L46 55H42Z", y), lab(28, 64, "N", 13, n, None, SANS, "800"), lab(48, 64, "N", 13, n, None, SANS, "800"), path("M38 70V98", "none", stroke=y, sw=1.8), "".join(rect(36.6, 72.4, 2.8, 20, y).replace("<rect ", f'<rect transform="rotate({a} 38 82.4)" ') for a in range(0, 180, 30)), circle(38, 82.4, 8, y), circle(38, 82.4, 5.4, "#e8eaee"), path("M38 77V88M32.6 82.4H43.4", "none", stroke=y, sw=1.6), circle(38, 82.4, 2, y))
    crane = lambda x, s=1: path(f"M{x} 134V{126}L{x + 4 * s} 126M{x} 126L{x + 11 * s} {115}M{x + 11 * s} 115V121M{x} 126L{x - 4 * s} 120", "none", stroke=n, sw=1.3)
    k.add(path("M31 134V108H66V134M29 108H68M35 134V112M62 134V112M48 104V116L42 120H54L48 116", "none", stroke=n, sw=2), crane(84), crane(118, -1), crane(150), crane(196, -1), crane(226), crane(258, -1), "".join(path(f"M{x} 128H{x + 14}L{x + 11} 134H{x + 3}ZM{x + 5} 122H{x + 9}V128H{x + 5}Z", n) for x in (92, 164, 206, 238)), path("M4 132H22V129H30V132H76V129H84V132H132V127H138V132H176V128H188V132H276V130H282V126H288V132H296V146H4Z", n))
    k.over(stretch(150, 140.6, "Newport News Shipbuilding", 9, "#e8eaf4", 1.18, SANS, "700"), spots((60, 137), (238, 137)))


@plate("Next of Kin", sx=(17, 222), digits="#2a3468", face=lambda k: k.lin([(0, "#dcdee3"), (.3, "#dfd8cc"), (.6, "#e3b878"), (1, "#e09a3a")]), head="#3f66b0", box="#4a70b6")
def _(k):
    o, d = "#e8a03c", "#4a4a34"
    k.add("".join(circle(258 + dx, 78 + dy, 15.4, o, stroke="#34466c", sw=1.8) for dx, dy in ((-11, -11), (11, -11), (-11, 11), (11, 11))), circle(258, 78, 20, o), "".join(path(f"M{258 + a} {78 + b}C{258 + a * 1.9:.1f} {78 + b * .6:.1f} {258 + a * 1.9:.1f} {78 + b * 1.7:.1f} {258 + a * .8:.1f} {78 + b * 1.9:.1f}M{258 + a * .8:.1f} {78 + b * 1.3:.1f}C{258 + a * 1.4:.1f} {78 + b * 1.1:.1f} {258 + a * 1.6:.1f} {78 + b * 1.5:.1f} {258 + a * 1.2:.1f} {78 + b * 1.8:.1f}", "none", stroke=d, sw=1) for a, b in ((-12, -12), (12, -12), (-12, 12), (12, 12))), circle(258, 78, 14.6, o, stroke=d, sw=1.3), star(258, 79.4, 13.4, "#f0ae48", stroke=d, sw=1.2),
          lab(258, 47, "NEXT", 12, "#3a5a94", 38, ROMAN, "800"), lab(258, 118, "OF KIN", 12, "#2f3f5c", 46, ROMAN, "800"))
    k.over(text(150, 137.6, "Honor the Fallen", 15.4, "#d8402c", "600", ROMAN, style="italic", fit=126))


@plate("Northern Neck", digits="#1f2a80", sx=(80, 283), low=False, face=lambda k: k.lin([(0, "#8fc0ee"), (.16, "#cfe0d8"), (.26, "#f0d890"), (.34, "#e8d48c"), (.36, "#f0dc9c"), (.55, "#c4dce0"), (.8, "#8fc4f0"), (1, "#5fa4ea")]), head="#2436b0", box="#1c2240")
def _(k):
    n, gr = "#1f2a5c", "#2f7a4c"
    k.add(path("M4 50C40 46 80 50 120 48C180 46 210 50 230 48V53H4Z", gr), path("M228 48C230 38 240 40 244 36C252 32 258 38 264 36C274 32 280 38 296 34V56H236C230 56 228 52 228 48Z", "#3f8a5c"), rect(4, 53, 292, 2, "#5fa4ea"), path("M4 112C30 108 50 116 74 122L60 132C30 124 14 122 4 126Z", "#3f86e4"),
          path("M34 38V82M34 40L22 52M34 42L42 52M22 52H42M22 52L28 82M42 52L36 82M34 40L70 98M34 40L10 84M42 52L62 92", "none", stroke=n, sw=1.3), path("M8 82H22V78H50L54 84L70 99L8 96Z", "#f2f5f8", stroke=n, sw=.9), path("M22 80H50L52 86H22Z", "#dfe6ee"), "".join(path(f"M{x} 81H{x + 7}V86H{x}Z", "#2f55d0") for x in (23, 32.6, 42)), path("M8 95L70 99C66 110 62 116 56 122C38 118 20 112 8 106Z", "#9aa6b4", stroke=n, sw=1.1), path("M8 95L70 99", "none", stroke=WHITE, sw=1.6))
    tag(k, "THE NORTHERN NECK", "#2a3a94", 14, 146, ROMAN, y=135.6, weight="500")
    k.over(spots((62, 134), (240, 134)))


@plate("Nurses Foundation", digits="#3a3474", sx=(80, 280), face=GREY, head="#3f66b0", box="#4a70b6")
def _(k):
    b, r = "#2f5cb0", "#dc3430"
    k.add(path("M46 96C32 88 24 76 25 66C27 54 42 54 46 64C50 54 66 54 67 66C67 78 60 88 46 96Z", r), path("M19 52C10 48 8 58 12 70C14 78 18 82 22 82C28 82 31 78 32 70C35 58 33 48 25 52M22 82V100C22 116 52 116 52 100V88", "none", stroke="#e4e6ea", sw=6), path("M19 52C10 48 8 58 12 70C14 78 18 82 22 82C28 82 31 78 32 70C35 58 33 48 25 52M22 82V100C22 116 52 116 52 100V88", "none", stroke=b, sw=3.2, cap="round"), circle(52, 82, 6.6, "#e4e6ea"), circle(52, 82, 5.2, b))
    tag(k, "Nurses Change Lives", "#3a62ac", 14, 156, SANS, y=136)


# ------------------------------------------------------------------ O to P

@plate("Omega Psi Phi Fraternity", digits="#1f4478", sx=(80, 283), head="#2445c8", box="#2f55cc", face="#fdfdfe")
def _(k):
    k.add(clip(k, "M4 40H80V112.6H4Z", g(greek.omega_crest(), 42, 80, .92)))
    tag(k, "OMEGA PSI PHI FRATERNITY", "#8a3a94", 13, 172, SANS, y=137, weight="600")


@plate("Order of The Eastern Star", digits="#1f3a8a", sx=(76, 282), head="#2436c0", box="#2f45c4", face="#fdfdfe")
def _(k):
    k.add(g(badges.oes_star(28), 40, 80))
    tag(k, "ORDER OF THE EASTERN STAR", "#2a45a4", 13.6, 172, ROMAN, y=137.4, weight="800")


@plate("Organ Donor", digits="#26265c", sx=(80, 280), head="#2445c0", box="#2f52c4", face="#fdfdfe", low=False)
def _(k):
    d = "#17191a"
    k.add(rect(20, 42, 42, 41, d, rx=1.5), rect(22.4, 44.4, 37.2, 14, "#8fd0e0"), rect(22.4, 61, 37.2, 19.6, "#dfe8a4"), stretch(41, 56, "DONATE", 9.6, d, .98, COND, "900"), stretch(41, 78, "LIFE", 18, d, .98, COND, "900"), text(40, 105, "Virginia", 20, d, "600", "'Brush Script MT','Segoe Script',cursive", style="italic", fit=60, rotate=-12))
    k.over(lab(150, 135.6, "DonateLifeVirginia", 14.4, "#2f45b0", 150, SANS), lab(32, 135, "WWW", 8.4, "#2f45b0", 30, SANS), lab(262, 135, "ORG", 8.4, "#2f45b0", 24, SANS), spots((62, 133), (240, 133), fill="#e4e8ee"))


@plate("Parrotheads", digits="#26406c", sx=(82, 283), low=False, face=lambda k: k.lin([(0, "#b9c4ec"), (.35, "#c4d0f0"), (.46, "#f2ecb0"), (.7, "#f0e9ac"), (1, "#c9d8ea")]), head="#2a45b0", box="#2f4aac")
def _(k):
    n, y, r = "#3a4aa0", "#f2e07c", "#e0404c"
    k.add(path("M150 146C180 120 220 104 296 96V146Z", "#b4c8ee"), path("M160 146C190 122 230 108 296 102", "none", stroke="#f6f8fc", sw=2.4), path("M214 8C240 2 270 6 292 20C284 24 276 20 270 26C276 32 272 40 264 40C258 32 250 30 244 26C240 36 246 50 240 64C232 50 236 34 230 24C222 26 214 20 214 8Z", "#b4e0d0", opacity=.9), path("M258 134C262 122 270 116 280 114C280 124 284 130 290 134Z", "#4a62b0"),
          path("M20 48H66V54H20ZM18 46V118H24V46ZM62 46V90H68V46Z", y, stroke=n, sw=1.2), path("M16 46H26M60 46H70M16 72H26M60 72H70", "none", stroke=n, sw=2.6), rect(24, 54, 38, 60, "#a4b8ec"), path("M22 118C18 108 22 100 30 96L38 88L54 96C60 102 66 108 72 114C64 122 40 124 22 118Z", r, stroke=n, sw=1), path("M27 98C32 90 42 92 44 100L40 108C34 108 28 104 27 98Z", "#f8d4cc", stroke=n, sw=.8),
          path("M30 72C28 86 34 98 46 104C50 100 50 92 48 86C54 84 56 76 54 68Z", r, stroke=n, sw=1.1), path("M36 70C40 66 50 66 52 72C52 80 46 84 40 82C36 80 34 74 36 70Z", "#f8f6f0"), circle(44, 74, 1.5, n), path("M50 66C62 62 70 72 64 90C62 84 58 82 52 82C48 78 48 70 50 66Z", "#f0dc2c", stroke=n, sw=1), path("M28 66C30 54 48 50 56 60L66 60C66 65 60 66 54 65C46 62 36 64 28 68Z", "#f4ecc0", stroke=n, sw=1), path("M52 60C58 58 64 58 68 61C64 66 58 66 52 65Z", "#3f9a6c"))
    k.over(text(152, 138, "PARROTHEADS", 17, "#3a55b0", "600", "'Papyrus','Bradley Hand',fantasy", fit=138), spots((62, 134), (240, 134)))


@plate("Peace", sx=(17, 214), digits="#26407c", face="#f0f4f8", head="#a83044", box="#2a3a84")
def _(k):
    b, lt, gr = "#2f3f94", "#5fa8e4", "#4fae8c"
    fe = lambda x, y, ln, r, c: g(path(f"M0 0C{ln * .3:.1f} -3.4 {ln * .7:.1f} -3.6 {ln} 0C{ln * .7:.1f} 1.8 {ln * .3:.1f} 1.2 0 0Z", c), x, y, 1, rotate=r)
    k.add("".join(fe(262 + i * 1.2, 60 + i * 5.4, 24 + i * 2 - i * i * .55, -62 + i * 13, (b, lt)[i % 2]) for i in range(8)), "".join(fe(236 + i * 5.6, 94 + math.sin(i / 2.2) * 5, 22, 112 - i * 14, (b, lt)[i % 2]) for i in range(8)), path("M232 60C236 50 242 54 246 60C254 64 262 60 270 44C274 34 278 28 288 22C284 40 280 58 262 66C252 70 244 68 240 72C236 78 238 84 240 90C234 86 232 76 234 68L228 66Z", lt), path("M232 60C236 50 242 54 246 60C254 64 262 60 270 44M240 90C234 86 232 76 234 68L228 66L232 60", "none", stroke=b, sw=1.4), circle(236, 60, .9, b),
          path("M242 84H224", "none", stroke="#8a7a6a", sw=1.2), "".join(g(path("M0 0C3 -5 9 -5 12 -1C8 2 3 2 0 0Z", "#d3efe2", stroke=gr, sw=1), 232, 84, 1, rotate=a) for a in (150, 205, 250)), g(path("M0 0C3 -5 9 -5 12 -1C8 2 3 2 0 0Z", "#d3efe2", stroke=gr, sw=1), 226, 85, 1, rotate=170), text(243, 88, "PEACE", 12, gr, "500", FUT, "start", fit=42))
    tag(k, "COMMUNITY PEACEBUILDING", "#3a4468", 11, 158, OPT, y=136, weight="500")


@plate("Peace Begins at Home", sx=(44, 252), digits="#30386c", face=lambda k: k.lin([(0, "#cfe2ea"), (.5, "#dcE6e8"), (1, "#cfdfe4")]), head="#3a5cac", box="#3f66b4")
def _(k):
    k.add("".join(ellipse(x, y, w, h, "#e6ecec", opacity=.8) for x, y, w, h in ((60, 50, 50, 10), (200, 62, 60, 12), (110, 90, 70, 10), (250, 104, 40, 8))), path("M10 146C80 128 200 126 290 146Z", "#d2d63a"))
    tag(k, "peace begins at home", "#c8304c", 14, 150, FUT, y=136.6, weight="700")


@plate("Phi Beta Sigma Fraternity", low=False, digits="#1f4a86", sx=(80, 280), face="#f5f6f8", head=AZURE, box="#2f7ab4")
def _(k):
    b, w = "#5a6cb4", "#f5f6f8"
    k.add("".join(line(34 + 11 * math.cos(math.radians(a)), 56 + 9 * math.sin(math.radians(a)), 34 + 27 * math.cos(math.radians(a)), 56 + 20 * math.sin(math.radians(a)), b, 1.1) for a in range(184, 360, 11)), path("M24 57C28 50 32 54 34 52C38 48 42 54 46 53C42 58 36 58 32 60C28 60 26 59 24 57Z", w, stroke=b, sw=1.1), path("M15 62C20 65 24 61 28 63H42C46 61 50 65 55 62V98C54 102 48 104 35 108C22 104 16 102 15 98Z", w, stroke=b, sw=1.3), path("M18 66L26 63L54 92V100L50 101L17 70Z", b), path("M22 67L52 96", "none", stroke=w, sw=1.6), path("M40 70L50 72M42 76H50M20 86V96H30M22 82L26 86", "none", stroke=b, sw=1.1), star(46, 80, 2.4, b), path("M12 98C18 108 26 104 28 108H42C44 104 52 108 58 98L60 106C52 116 44 112 35 116C26 112 18 116 10 106Z", w, stroke=b, sw=1.1), lab(35, 113, "ΦΒΣ", 6, b, 15, ROMAN))
    band(k, "#2447a0", 119, 25)
    k.over(stretch(150, 129.6, "PHI BETA SIGMA FRATERNITY INC.", 7.6, "#f0f3fb", 1.24, SLABF, "700", ls=2.2), spots((60, 137.4), (240, 137.4)))


@plate("Professional Firefighter - International", digits="#1f3f8c", sx=(80, 280), head="#2445c8", box="#2f52cc", face="#fdfdfe")
def _(k):
    r, d = "#d8283c", "#1c1416"
    seg = path("M-18 -26C-8 -26 -4 -30 0 -31C4 -30 8 -26 18 -26L11 -13C5 -17 -5 -17 -11 -13Z", r, stroke=d, sw=1.6, join="round")
    k.add(g("".join(g(seg, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 16, "#e9ebee", stroke=d, sw=1.4) + circle(0, 0, 12, r, stroke=d, sw=1.4) + lab(0, 6, "F", 17, d, None, SLABF, "900") + lab(0, -18.6, "A", 10, d, None, SLABF, "900") + lab(23, 3.6, "F", 10, d, None, SLABF, "900") + lab(-23, 3.6, "I", 10, d, None, SLABF, "900") + lab(0, 25, "F", 10, d, None, SLABF, "900"), 42, 78, .92))
    tag(k, "Professional Firefighter", "#2c2e3c", 13.4, 152, SANS, y=136)


@plate("Protect Pollinators", digits="#1f2a9c", sx=(80, 283), low=False, face=lambda k: k.lin([(0, "#f2f8e4"), (.3, "#d9ecb0"), (.6, "#c4e08a"), (1, "#a9d234")]), head="#2430d0", box=INK)
def _(k):
    gr, pk = "#6fae34", "#e85ab4"
    k.add(path("M4 80C60 60 110 90 170 70C220 56 260 66 296 60V146H4Z", "#cfe59a", opacity=.8), path("M4 60C24 70 40 90 34 146H4Z", gr, opacity=.7), path("M14 4C20 12 26 22 22 34M6 20C14 24 18 30 18 38", "none", stroke="#4f8a34", sw=1.6), path("M12 14C20 12 26 18 28 26C22 28 14 24 12 14ZM24 30C30 28 34 32 34 38C28 40 24 36 24 30ZM30 8C36 10 40 16 38 22C32 20 30 14 30 8Z", "#e8482c"),
          g(fauna.hummingbird(back="#8fbe34", throat="#d83a2c"), 28, 34, .52, sy=.6), "".join(circle(20 + 13 * math.cos(i * 2.4) * (i / 26) ** .5, 60 + 10 * math.sin(i * 2.4) * (i / 26) ** .5, 2, ("#e87ac0", "#d8a83c")[i % 3 == 0]) for i in range(26)), g(fauna.swallowtail(), 6, 57, .5, rotate=16),
          "".join(circle(24 + 17 * math.cos(i * 2.4) * (i / 44) ** .5, 112 + 14 * math.sin(i * 2.4) * (i / 44) ** .5, 2.4, (pk, "#f08aca", "#d8409c")[i % 3]) for i in range(44)), g(monarch(), 44, 104, .56, rotate=-10), g(motifs.honeybee(), 14, 126, .44), g(motifs.honeybee(), 228, 22, .3), g(motifs.honeybee(), 58, 118, .28),
          "".join(g("".join(ellipse(0, -5, 3.2, 4.6, "#fbeef6", stroke="#e8a4cc", sw=.6, rotate=0).replace("<ellipse", f'<ellipse transform="rotate({a})"', 1) for a in range(0, 360, 72)) + circle(0, 0, 2, "#e85aa0"), x, y, s) for x, y, s in ((258, 138, .9), (276, 134, 1), (288, 140, .9))), g(motifs.honeybee(), 256, 124, .3), g(motifs.honeybee(), 276, 122, .3))
    k.over(text(152, 139, "Protect Pollinators", 16.4, "#e87a2c", "900", "'Arial Rounded MT Bold','Arial Black',Arial,sans-serif", fit=158, stroke="#2f4a1c", sw=1.6), spots((60, 137), (238, 137)))


@plate("Protect Sea Life", digits="#33406c", sx=(80, 262), face=lambda k: k.lin([(0, "#d9ecf4"), (.4, "#bfe2f2"), (1, "#8fcdea")]), head="#1f72ae", box="#2a7ab4")
def _(k):
    k.add("".join(path(f"M{x} {y}C{x + 14} {y - 5} {x + 28} {y + 4} {x + 46} {y - 2}", "none", stroke=c, sw=1.4) for x, y, c in ((60, 30, "#f0f9fd"), (120, 40, "#9fd2ea"), (190, 34, "#f0f9fd"), (236, 48, "#a9d8ee"), (90, 100, "#e4f4fb"), (150, 116, "#a9d8ee"), (210, 108, "#e4f4fb"), (240, 90, "#7fc2e2"), (20, 120, "#e4f4fb"), (110, 70, "#e4f4fb"))))
    k.add(g(fauna.sea_turtle(shell="#9a5a30", edge="#6a3a1c", skin="#d8a678"), 4, 64, .82, rotate=-20))
    tag(k, "PROTECT SEA LIFE", "#2a72b0", 15, 154, OPT, y=137, weight="600")


# ------------------------------------------------------------------ R to S

@plate("Rescue Squad", head=None, box=None, digits="#1f2f74", sx=(78, 283), face="#fdfdfe", low=False)
def _(k):
    arm = [(-6.6, -25), (6.6, -25), (6.6, -11.4)]
    pts = [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for a in (math.radians(60 * i) for i in range(6)) for x, y in arm]
    k.add(g(poly(pts, "none", stroke="#2a3f8c", sw=2.2) + lab(0, 4.6, "RS", 12.6, "#2a3f8c", 18, SANS, "700"), 43, 76))
    _gothic(k, "RESCUE SQUAD", "#26347c")


@plate("Richmond Planet", digits="#26406c", sx=(82, 283), low=False, face=lambda k: k.lin([(0, "#b98a4c"), (.5, "#c49a5c"), (1, "#a9783c")]), head="#2f66a0", box="#2f6ca4")
def _(k):
    br, d = "#7a4a2c", "#1f1712"
    k.add(path("M88 40L220 30L280 74L276 92L190 126L112 112L74 66Z", "#d8bc84", opacity=.7), "".join(path(f"M{96 + i * 2} {48 + i * 8}L{226 + i * 5} {42 + i * 7}", "none", stroke="#b89860", sw=.9, opacity=.8) for i in range(8)),
          path("M32 46C34 38 46 38 48 46L46 54L42 58L40 74C46 68 54 66 60 66L70 70L76 88L66 100C50 106 28 106 18 98C14 86 22 70 28 56Z", br, stroke=d, sw=1.8, join="round"), path("M34 46L38 52M39 43L42 49M44 43L46 48M28 60C30 74 26 86 24 94M40 74C36 80 36 84 38 88M46 72C52 76 54 84 52 92M30 98C42 100 54 100 62 96", "none", stroke=d, sw=1.3), path("M58 66C66 58 74 64 74 70L80 92C78 100 68 104 62 100C66 90 64 76 58 66Z", "#e8d8b0", stroke=d, sw=1.4), path("M62 68C68 76 70 88 68 98M68 64C74 74 76 84 74 96", "none", stroke=d, sw=1.1))
    k.over(text(38, 118.6, "DREAM", 11, d, "700", "'Bradley Hand','Chalkduster',fantasy", fit=36), text(38, 125, "FOR", 6, d, "700", "'Bradley Hand','Chalkduster',fantasy"), text(38, 134, "PURPOSE", 9, d, "700", "'Bradley Hand','Chalkduster',fantasy", fit=34),
           stretch(150, 131, "THE RICHMOND PLANET", 13.4, d, .98, "'Rockwell','Copperplate',serif", "700"), rect(252, 116, 22, 22, "#d8c48c"), "".join(rect(253.4 + (i % 7) * 2.8, 117.4 + (i // 7) * 2.8, 2.4, 2.4, d) for i in range(49) if (i * i * 7 + i * 3) % 5 < 2 or i in (0, 6, 42)), spots((62, 137), (240, 137)))


@plate("Rotary International (redesign)", plain=True, sx=(80, 280), digits="#2a3560", face="#f6f7f8", head=AZURE, box=AZURE)
def _(k):
    k.add(g(motifs.gear_wheel(gold="#2a72b8", dk="#f6f7f8"), 42, 80, .86))
    tag(k, "Rotary • Service Above Self", "#3a74b4", 11.4, 122, OPT, y=134.6, weight="700", style="italic")


@plate("Shenandoah National Park", digits="#26308c", sx=(72, 285), low=False, face="#a4c8ea", head="#15161a", box=INK)
def _(k):
    d, lg, g2, y = "#17141c", "#a9dc6a", "#5fae34", "#f0e23c"
    k.add(path("M4 52C40 40 70 46 100 40C140 34 170 50 210 40C250 34 280 46 296 40V146H4Z", "#8ba4d8"), path("M60 74C100 56 140 66 180 58C220 54 260 66 296 56V146H60Z", "#6fbe4a"), path("M60 100C110 80 170 92 220 80C250 74 280 82 296 78V146H60Z", "#8fd45c"), path("M60 124C120 112 200 120 296 108V146H60Z", g2), path("M170 66C184 70 178 78 190 82C214 88 206 98 222 104C250 112 240 124 200 128C170 132 150 138 140 146H190C210 134 270 130 268 112C262 100 234 100 230 92C226 84 200 82 198 76C196 70 184 66 170 66Z", y), "".join(path(f"M{x} {q}l8 -4l4 5l9 -3", "none", stroke=y, sw=2) for x, q in ((230, 134), (250, 126), (262, 138), (214, 140), (150, 118), (100, 126))),
          path("M4 40C10 34 18 36 22 42C30 38 38 36 46 38C50 30 62 30 68 36C74 44 72 54 64 58C68 64 70 72 70 80C71 90 68 98 60 100C58 108 62 122 60 134L62 146H4Z", d), path("M25 44C34 37 48 38 57 46C64 54 67 66 68 76C64 70 58 66 53 66C44 64 38 56 30 54C26 52 24 48 25 44Z", "#6fbe3c"),
          path("M46 66C52 62 60 66 64 74C68 82 67 90 60 92C52 92 47 88 47 80Z", lg), path("M56 84C60 81 67 82 68 87C68 92 62 95 58 92C55 90 54 87 56 84Z", d), path("M60 93L58 99M49 90C52 96 58 98 63 96", "none", stroke=lg, sw=1.3), path("M32 61C36 58 41 60 42 64C39 67 35 66 32 61ZM57 60C60 58 63 60 64 63C61 65 58 63 57 60Z", lg), circle(38, 62.6, 1.6, d), circle(61, 61.6, 1.3, d), path("M34 44L38 50M44 42L46 50M52 46L52 54M50 72L54 76M56 70L58 76", "none", stroke=d, sw=1.5), path("M10 44C12 39 18 41 19 47M55 38C60 33 67 39 64 47", "none", stroke="#4a4258", sw=2.4), path("M12 70C10 90 14 110 12 130M30 80C26 100 32 116 28 138M44 104C42 116 46 126 44 140", "none", stroke="#2c2834", sw=1.6))
    k.over(lab(152, 131, "Shenandoah National Park", 13.4, "#1f2436", 162, "'Palatino Linotype',Palatino,Georgia,serif", "600"), spots((60, 137), (236, 137)))


@plate("Shriner", digits="#1f2f8c", sx=(80, 281), head="#2445c8", box="#2f52cc", face="#fdfdfe")
def _(k):
    r = "#c82034"
    k.add(path("M10 46L18 44C20 50 28 54 38 54C54 54 64 48 68 42L76 48C66 60 54 64 44 65L30 65C22 64 14 62 14 58L9 56L13 52Z", r), path("M34 66C16 72 12 100 34 110C26 98 26 82 42 72C58 82 58 98 50 110C72 100 68 72 50 66L42 70Z", r), star(42, 93, 9.6, r), circle(42, 66, 3.6, r))
    tag(k, "SHRINER", "#26389c", 18.6, 106, SANS, y=138, weight="800")


@plate("Smith Mountain Lake", digits="#1f4a80", sx=(80, 285), low=False, face=lambda k: k.lin([(0, "#6fc8e8"), (.3, "#cfecf6"), (.5, "#fbfdfe"), (1, "#fbfdfe")]), head="#2a92cc", box=INK)
def _(k):
    b, gr, y, n = "#2aa8d8", "#2f9a4c", "#f0d82c", "#26406c"
    k.add(clip(k, "M38 36A21 21 0 1 0 38.1 36Z", rect(14, 34, 50, 46, "#fbfdfe") + path("M14 34H64V56C56 46 46 42 38 50C32 44 24 44 14 52Z", b) + path("M26 54C30 46 40 46 42 54L34 60Z", y) + path("M14 56C22 52 28 56 32 60C40 48 48 44 54 48C60 54 60 62 62 66C54 60 44 60 38 64C30 70 22 70 14 74Z", gr)), "".join(path(f"M{22 + i * 2} {68 + i * 4}C30 {63 + i * 4} 38 {72 + i * 4} 46 {67 + i * 4}C50 {64 + i * 4} 54 {65 + i * 4} {57 - i * 2} {66 + i * 4}", "none", stroke=n, sw=2) for i in range(3)),
          stretch(38, 94, "SMITH", 15, b, 1.02, FUT, "500"), stretch(38, 102.4, "MOUNTAIN", 9, gr, .98, FUT, "700"), stretch(38, 119, "LAKE", 18.6, n, 1, FUT, "500"))
    k.over("".join(lab(x, q, t, 6.6, "#3a4048", w, FUT, "700") for x, a, w in ((102, "FRANKLIN", 34), (152, "BEDFORD", 32), (202, "PITTSYLVANIA", 48)) for q, t in ((124, a), (130.4, "COUNTY"))), text(127, 140.6, "CLOSER THAN", 9.6, "#2a9cc0", "600", FUT, fit=62), text(188, 140.6, "YOU THINK!", 9.6, "#3a4a7c", "600", FUT, fit=54))


@plate("Stop Gun Violence", digits="#3a3c74", sx=(80, 284), face=GREY, head="#3f5cac", box="#4a66b0")
def _(k):
    d, r = "#121316", "#d8303c"
    k.add(rect(10, 44, 54, 77, k.lin([(0, "#7f9cd8"), (.6, "#a9bce4"), (1, "#dfe3ec", .6)]), rx=2), path("M18 118C16 106 15 96 15 86V68C15 62 21.6 62 21.6 68V82H23V58C23 52 30 52 30 58V80H31.4V54C31.4 48 38.6 48 38.6 54V80H40V58C40 52 47 52 47 58V92L56 78C60 74 65 78 62 83L46 118Z", d), path("M31 112C20 104 16 96 17 91C19 84 28 85 31 91C34 85 44 84 45 91C46 97 42 104 31 112Z", r), path("M31 91L34 96L29 100L33 105L31 112", "none", stroke=d, sw=1.7))
    tag(k, "Stop Gun Violence", "#d0343c", 16, 142, ROMAN, y=137.6, weight="600")


@plate("Surfrider Foundation", digits="#2f4070", sx=(80, 284), face="#e6e8ec", head="#3a5cac", box="#3f62b0", dots=False)
def _(k):
    b, lt = "#2a5aa8", "#c2cee2"
    k.add(path("M74 132C110 128 146 116 160 92C168 74 180 50 206 40C202 50 216 48 220 58C212 58 206 62 204 68C222 66 236 76 240 92C250 92 258 100 258 112C240 108 220 116 206 130Z", "none", stroke=lt, sw=2.2), "".join(path(f"M{92 + i * 13} {131 - i * .2:.1f}C{128 + i * 10} {126 - i * 1.4:.1f} {158 + i * 6} {112 - i * 3} {168 + i * 5} {88 - i * 3}C{174 + i * 4} {74 - i * 2} {184 + i * 3} {60 - i} {200 + i * 1.4:.1f} {50 + i * 1.6:.1f}", "none", stroke=lt, sw=2.4) for i in range(8)), path("M210 74C220 80 226 92 224 104M218 72C230 80 236 90 234 104", "none", stroke=lt, sw=2.2),
          path("M44 72C44 56 58 48 70 56C76 62 74 72 66 76C70 68 68 60 60 60C52 60 48 66 44 72ZM52 72C54 64 62 62 65 68C66 72 63 75 60 76C61 72 60 69 57 69C54 69 53 71 52 72Z", b), path("M32 82C44 80 54 80 64 78M36 78C44 76 50 76 56 74", "none", stroke="#6a90cc", sw=2), lab(42, 95, "SURFRIDER", 11, b, 62, SANS, "900"), lab(54, 102, "FOUNDATION", 6.4, b, 38, SANS, "800"))
    tag(k, "KEEPERS OF THE COAST", "#2f5cac", 11.6, 134, OPT, y=136.6, weight="700")


# ------------------------------------------------------------------ T to V

@plate("TeamTommie", digits="#26466c", sx=(80, 272), face="#7aa6b2", head="#1f4a78", box="#2f6c9c", low=False)
def _(k):
    br, w, pk, d = "#54301f", "#f6f3ef", "#b89a98", "#2a1810"
    k.add(path("M8 146C8 126 18 116 28 112H60C66 122 66 136 66 146Z", br), path("M32 110C36 124 42 136 48 146H60C60 130 58 116 54 106Z", w), path("M22 76C10 74 4 88 10 104C16 104 18 96 22 94C22 108 30 116 42 114C56 118 66 110 64 100C68 90 64 80 60 74C64 66 62 58 56 54C50 48 42 52 38 60C32 64 26 70 22 76Z", br, stroke=d, sw=1), path("M46 54C52 52 58 58 58 68L52 74C48 70 44 62 46 54ZM20 80C14 82 10 90 11 100L16 90ZM24 92C22 84 24 80 26 80L30 98Z", w), path("M46 70C50 78 62 82 66 96C66 108 58 112 50 110C42 108 40 98 44 90C44 82 44 76 46 70Z", w), path("M50 86C56 82 62 84 63 90C62 96 56 98 52 96C48 94 47 90 50 86Z", pk), circle(54, 90, 1.5, d), circle(60, 90, 1.3, d), path("M50 102C56 104 60 104 65 99C66 108 62 112 56 111C52 110 50 106 50 102Z", pk, stroke=d, sw=1), "".join(ellipse(x, y, 3.4, 2, "#e9e2c4", stroke=d, sw=1.2) + circle(x, y, 1.3, d) for x, y in ((32, 87), (51, 76))))
    k.over(text(149, 137.4, "#teamt", 16, w, "800", FUT, "end", fit=56), path("M157 137C150 132 150 126 154 126C156 126 157 128 157 129C157 128 158 126 160 126C164 126 164 132 157 137Z", "none", stroke=w, sw=1.5), text(166, 137.4, "mmie", 16, w, "800", FUT, "start", fit=48), ellipse(260, 134, 7, 5.6, w), "".join(ellipse(x, y, 2.7, 3.4, w) for x, y in ((251, 128), (256.6, 123.6), (263.4, 123.6), (269, 128))), spots((62, 135), (238, 135)))


@plate("Tobacco Heritage", dots=True, digits=INK, sx=(80, 280), head="#2f3fd0", box="#3b46c8", face="#fdfdf8")
def _(k):
    y, d = "#f0dc28", "#8a7414"
    leaf = lambda x, q, ln, w, a: g(path(f"M0 0C{-w} {ln * .25:.1f} {-w} {ln * .7:.1f} 0 {ln}C{w} {ln * .7:.1f} {w} {ln * .25:.1f} 0 0Z", y, stroke=d, sw=1.1) + path(f"M0 2V{ln - 3}M0 {ln * .3:.1f}L{-w * .5:.1f} {ln * .42:.1f}M0 {ln * .3:.1f}L{w * .5:.1f} {ln * .42:.1f}M0 {ln * .52:.1f}L{-w * .55:.1f} {ln * .64:.1f}M0 {ln * .52:.1f}L{w * .55:.1f} {ln * .64:.1f}", "none", stroke=d, sw=.8), x, q, 1, rotate=a)
    k.add("".join(leaf(*q) for q in ((40, 50, 66, 11, 30), (42, 50, 66, 11, -30), (38, 48, 70, 12, 18), (44, 48, 70, 12, -18), (30, 66, 50, 10, 12), (52, 66, 50, 10, -12), (41, 50, 68, 13, 6), (42, 58, 60, 12, -7))), path("M34 54C34 44 40 40 41 40C44 40 50 44 49 54C45 58 38 58 34 54Z", y, stroke=d, sw=1.2), path("M35 47L48 45M34.4 51L49 49", "none", stroke=d, sw=1.1))
    tag(k, "Tobacco Heritage", "#3a3240", 16, 126, ROMAN, y=138.4, weight="500")


@plate("Trust Women, Respect Choice", digits="#1f4a86", sx=(47, 256), low=False, face=lambda k: k.lin([(0, "#2a82b8"), (.25, "#4f9cc8"), (.5, "#e4eef4"), (.6, "#f0f3f6"), (1, "#eef1f5")]), head="#f2f7fa", box="#eef4f8", ink="#2a6c9c")
def _(k):
    t = "#2a74ac"
    k.over(text(130, 127, "Trust Women.", 14, t, "600", GOUDY, "end", fit=82), text(160, 127, "Respect Choice.", 14, t, "600", GOUDY, "start", fit=90), path("M133 118C142 120 148 126 146 142M156 117C148 120 140 130 136 143M146 130C148 136 150 140 152 142", "none", stroke=t, sw=2.4, cap="round"), circle(144, 119.4, 2.2, "#d8304c"), spots((60, 137), (240, 137), fill="#dfe5ec"))


@plate("United We Stand", sx=(17, 222), low=False, digits="#1f4684", face="#fcfdfe", head="#f4f6fc", box="#e6eaf6", ink="#26389c")
def _(k):
    b, r = "#24309c", "#e4404c"
    band(k, b, 6, 28)
    k.add(rect(6, 35.6, 288, 2, r), rect(6, 119, 62, 2, r), rect(228, 119, 66, 2, r), rect(6, 123.6, 62, 3, b), rect(228, 123.6, 66, 3, b), path("M229 46L240 110L236 112L227 47Z", "#d8944c"), g(tn_more._flag(0, 0, 52, 40, 3).replace("#8a8a8a", "none"), 232, 48, 1.06, rotate=9), path("M240 104L248 114M239 104L240 116", "none", stroke="#e8a45c", sw=1.6))
    caps(k, "UNITED WE STAND", 148, 131.6, 150, 18, "#26389c", ROMAN, "600")


@plate("Unlocking Autism", sx=(17, 222), digits="#1f4684", face="#f3f7f9", head="#17254c", box="#30323a")
def _(k):
    band(k, "#f2e022", 6, 30)
    k.add(rect(6, 37.6, 288, 2.2, "#26389c"), g(motifs.stick_child("#f0dc2c", "#2f4fd0", "#8a4a2c", dk="#3a4aa8"), 234, 58, .82, sy=.84), g(motifs.stick_child("#e8384c", "#f28aa0", "#8a4a2c", dk="#3a4aa8", girl=True, skirt=True), 260, 57, .82, sy=.84))
    tag(k, "Unlocking Autism", "#d8283c", 17, 150, ROMAN, y=136, weight="700")


@plate("Virginia Agriculture", digits="#2c3a5c", sx=(80, 284), low=False, face=lambda k: k.lin([(0, "#4fa8d8"), (.35, "#6fc0dc"), (.62, "#b4dcc4"), (.76, "#d9e4a4"), (1, "#d9e4a4")]), head="#a8304c", box="#a83a50")
def _(k):
    dk, r, w = "#1f5a4c", "#a8242c", "#e9edf0"
    k.add(path("M4 102C20 92 40 96 60 98C76 104 86 116 104 122C150 128 200 126 240 118C262 112 280 118 296 114V146H4Z", dk), "".join(circle(x, y, q, "#2a6a54") for x, y, q in ((10, 100, 5), (46, 97, 4), (56, 98, 5), (66, 102, 5), (76, 108, 5), (88, 115, 4), (230, 119, 4), (248, 115, 5), (264, 113, 5), (284, 115, 5))), path("M4 138C60 126 140 138 200 134C240 132 270 134 296 130V146H4Z", "#2f7a4c"),
          rect(22, 88, 11, 36, w), path("M22 88C22 82 33 82 33 88Z", "#c3ccd4"), rect(28.6, 88, 4.4, 36, "#8f9aa6"), rect(35, 100, 8, 24, "#c3ccd4"), path("M35 100C35 96 43 96 43 100Z", w), path("M10 122L18 114H42L50 122V130H10Z", r), path("M8 122L17 113H43L52 122L48 122L41 116H19L12 122Z", w), path("M46 124L52 116H70L78 124V131H46Z", "#c4343c"), path("M44 124L51 115H71L80 124Z", w), path("M54 118L57 131M64 118L66 131", "none", stroke="#7a1820", sw=1), rect(26, 122, 7, 8, w))
    k.over(lab(154, 138, "FARMING SINCE 1614", 13, "#f2f6ee", 146, OPT, "700"), spots((62, 134), (242, 134)))


@plate("Virginia Breast Cancer Foundation", digits="#34386c", sx=(80, 284), face=GREY, head="#2f6cb0", box="#3a74b4")
def _(k):
    c = "#ee5a9c"
    k.add(path("M50 54L56 64C52 78 40 92 34 98L16 124L8 114L28 92C38 84 46 70 50 54Z", c), path("M16 64C16 40 54 40 56 64L48 58C44 50 28 50 24 58Z", "#e2458c"), path("M24 56C24 74 34 84 44 92L64 108L62 124L36 100C22 88 12 74 16 62Z", c, stroke=GREY, sw=1.2), text(49, 109, "vbcf.org", 7.4, "#fbeaf2", "600", SANS, fit=26, rotate=42))
    tag(k, "VA BREAST CANCER FOUNDATION", "#e0569a", 11.6, 160, COND, y=136, weight="700")


@plate("Virginia Realtors", digits="#30386c", sx=(80, 284), face=GREY, head="#3f62b0", box="#4a6ab4")
def _(k):
    b = "#3a5cb0"
    k.add(rect(18, 53, 46, 48, b), rect(24, 59, 12, 36, "#e8eaee"), path("M42 59H50C60 59 60 76 50 77L60 95H42Z", "#e8eaee"), path("M42 78L52 95M42 77H50", "none", stroke=b, sw=1.6), lab(41, 112, "REALTOR®", 9.4, "#4a5c94", 50, OPT, "600"))
    k.over(text(135, 134.6, "Virginia", 11, "#3f58a4", "500", SANS, "end", fit=42), text(139, 134.6, "REALTORS", 11, "#3f58a4", "800", SANS, "start", fit=62))


@plate("Virginia State Parks", digits="#4a5280", sx=(76, 262), low=False, face=lambda k: k.lin([(0, "#a9c4e2"), (.4, "#dfe9f2"), (.65, "#fbfcfd"), (1, "#fbfcfd")]), head="#2a62a8", box="#3a74b4")
def _(k):
    gr, dk = "#2f6a44", "#1f4f34"

    def tall(x, b, h, c):
        """One ragged spruce: many short drooping boughs."""
        n, left, right = 11, [], []
        for i in range(n):
            y, w = b - h + h * (i + .9) / n, h * .15 * (i + 1.2) / n
            jag = 1 + .22 * ((i * 7 + int(x)) % 3 - 1)
            right += [(x + w * jag, y), (x + w * .5, y - h * .012)]
            left += [(x - w * (2 - jag), y), (x - w * .5, y - h * .012)]
        return poly([(x, b - h)] + right + [(x + 2, b), (x - 2, b)] + left[::-1], c)

    k.add("".join(tall(x, b, h, c) for x, b, h, c in ((8, 130, 88, gr), (20, 134, 106, gr), (32, 132, 92, dk), (42, 136, 98, gr), (13, 140, 84, dk), (26, 142, 92, dk), (50, 142, 78, dk), (57, 146, 50, dk))), path("M4 124C60 118 100 120 140 124C190 132 240 134 296 124V146H4Z", dk), firs(60, 296, 132, 5, 13, dk, 6, 2), firs(278, 296, 132, 14, 22, dk, 7, 2),
          path("M12 102L26 82L38 72L46 88L54 104L46 106L40 90L36 106L18 108Z", "#f0b42c", stroke="#3a2a10", sw=1), path("M12 102L26 82L38 72L30 92L18 108Z", "#f6dc94", stroke="#3a2a10", sw=.8), path("M39 78L36 106L46 106Z", dk), path("M4 90C10 90 14 94 10 100C6 104 4 104 4 104ZM4 112C30 110 56 112 54 122C52 132 30 130 28 146H4V132C10 126 30 124 28 120C24 116 10 118 4 118Z", "#a8743c", stroke="#5a3a1c", sw=.8), path("M222 38C228 30 236 34 242 24C240 34 236 38 230 40L226 46Z", "#7a5a3a"))
    k.over(lab(152, 139, "VIRGINIA STATE PARKS", 12, "#eef3ec", 150, OPT, "700"), spots((62, 137), (238, 137)))


@plate("Virginians for the Arts", plain=True, sx=(20, 230), digits="#26346c", face="#f6f7f8", head=AZURE, box=AZURE, low=False)
def _(k):
    cx, cy = 178, 76
    pt = lambda r, a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    seg = lambda a, b, c: poly([pt(75, a + (b - a) * i / 6) for i in range(7)] + [pt(190, b), pt(190, a)], c)
    k.add(clip(k, "M4 6H290C293 6 294 8 294 10V140C294 143 292 144 290 144H4Z", seg(-76, -46, "#8fc4ea") + seg(-44, -15, "#9a3a94") + seg(-12, 13, "#1f4478") + seg(16, 45, "#e02c2c") + seg(48, 76, "#4a9a4c")))
    k.over(lab(150, 137, "Virginians for the Arts", 14, "#8a3a94", 146, FUT, "700"), spots((60, 134), (255, 134), (255, 19), fill="#fdfdfd"))


# ------------------------------------------------------------------ W to Z

@plate("Washington Capitals", digits="#2a5490", sx=(76, 281), face="#f8fbfd", head="#2a6cb4", box="#2f72b8")
def _(k):
    n, r = "#1f2c4c", "#d82c44"
    wing = path("M42 80C32 70 20 64 8 58C10 70 14 78 18 84L36 98L40 90L42 96Z", n) + path("M11 62C18 68 26 72 34 78L30 80C22 76 14 72 11 62ZM14 73C20 78 28 80 33 84L31 88C24 84 17 80 14 73ZM18 82C24 86 30 88 33 91L34 95C28 92 22 88 18 82Z", r)
    k.add(wing, flip(wing, 42), path("M38 80C36 72 42 68 48 71L50 74L46 75L47 84L42 92Z", WHITE, stroke=n, sw=1), path("M45 72.6L48 73.4", "none", stroke=n, sw=1.2))
    tag(k, "WASHINGTON CAPITALS", "#23344c", 15, 158, "'Avenir Next Condensed',Impact,sans-serif", y=138, weight="800")


def _wild(k, c="#2a3a9c", y=137, w=166):
    k.over(lab(150, y, "WILDLIFE CONSERVATIONIST", 11.6, c, w, ROMAN, "800"))


@plate("Wildlife Bass", digits="#1f2a80", sx=(82, 283), head="#2436c0", box="#2f45c4", face="#fdfdfe")
def _(k):
    k.add(g(fauna.bass_leap(back="#8a7a4a", belly="#f0ecd8"), 4, 38, .84))
    _wild(k)


def _firtree(x, base, h, c, o=1):
    return g(firs(0, 1, 0, h, h, c), x, base, 1, opacity=o)


@plate("Wildlife Bear", dots=False, box=None, digits="#1f2f5c", sx=(68, 266), low=False, head="#2a3aa8", face=lambda k: k.lin([(0, "#dbe8ee"), (.6, "#eef4f6"), (1, "#c9d8d8")]))
def _(k):
    d, br, bh = "#1b1719", "#7a5a52", "#b0948a"
    k.add("".join(_firtree(x, y, h, "#8fb8b0", .8) for x, y, h in ((14, 146, 110), (62, 146, 60), (30, 146, 80), (90, 146, 40), (264, 146, 70))), path("M58 4H74C68 30 62 60 54 90C50 110 48 130 52 146H28C32 120 40 90 46 60C50 40 56 20 58 4Z", br), path("M64 6C58 36 52 66 46 96M70 8C64 40 58 70 50 100L46 144M40 104C36 120 34 134 34 144", "none", stroke=bh, sw=1.8), path("M56 20L40 30L30 28M50 44L38 38", "none", stroke="#5a4640", sw=1.8), path("M282 4C276 40 272 90 268 146H290C292 100 292 50 294 4Z", br, opacity=.75), path("M286 10C282 50 278 100 276 144", "none", stroke=bh, sw=2),
          path("M100 138C140 128 200 140 262 126M180 132L200 118L230 124M140 134L150 124", "none", stroke="#7a6a68", sw=1.6), path("M4 130C60 122 200 138 296 126V146H4Z", "#e9eff0", opacity=.7),
          path("M20 58C18 52 24 50 27 53C32 50 38 52 40 56C44 54 46 60 42 62C43 68 40 72 38 74L52 70C56 70 56 76 52 78L38 84C42 96 40 110 36 120L30 122C32 112 30 106 26 104C20 112 12 110 10 100C8 88 16 78 22 74C18 70 18 62 20 58Z", d), path("M27 60C31 57 36 60 36 66C34 70 28 70 26 66Z", "#6a4a34"), circle(33, 60, 1, "#e8dcc8"), ellipse(31, 65.6, 1.8, 1.3, d), path("M14 92C16 86 22 82 28 82M24 104C28 100 34 98 36 94", "none", stroke="#4a4042", sw=1.4))
    for x, t in ((14, "MONTH"), (253, "YEAR")):
        k.over(rect(x, 130, 29, 8, "#3a45b4"), text(x + 14.5, 136.1, t, 5.6, WHITE, "700", SANS, fit=22))
    _wild(k, "#3a45a8", 137, 156)
    k.over(spots((60, 18), (240, 18), (60, 134), (240, 134), fill="#16171c"))


@plate("Wildlife Bluebird", digits="#1f3a80", sx=(78, 285), low=False, face=lambda k: k.lin([(0, "#6fb8d8"), (.4, "#a4d4dc"), (.65, "#e4e0b4"), (1, "#efcf6a")]), head="#17191c", box=INK)
def _(k):
    d = "#26304c"
    k.add(path("M270 48H296V146H276V60Z", "#d9b98c", stroke="#a8824c", sw=1), circle(278, 74, 4, "#3a2a1c"), path("M276 90H296M276 108H296M274 60H296", "none", stroke="#a8824c", sw=1.2),
          path("M12 122L18 106C28 102 44 104 58 102L68 108L70 146H10Z", "#d8b060"), path("M22 110L20 144M34 106L32 146M46 106V146M58 106L60 146", "none", stroke="#9a7434", sw=1.6),
          path("M20 104L14 118H20L28 100Z", "#7a8a94"), path("M34 42C42 40 48 44 48 50L56 51.6L48 54C50 62 48 76 42 86L30 98C22 100 18 92 20 80C22 66 26 48 34 42Z", "#eb9a4c", stroke=d, sw=.7), path("M34 42C42 40 48 44 48 48C42 48 38 52 36 60C32 76 28 88 22 98C16 90 20 70 24 58C27 48 30 44 34 42Z", "#7fa49c"), path("M30 86C34 92 40 88 42 84L36 98L26 100Z", "#f6f2e8"), circle(43.4, 48, 1.3, INK),
          path("M44 96C40 108 34 120 28 134H36C42 122 50 108 56 100Z", "#2f4f9c"), path("M52 58C60 54 68 58 68 64L77 66L69 69C71 80 66 94 54 104C48 108 40 106 40 98C40 84 44 66 52 58Z", "#3a66b8", stroke=d, sw=.7), path("M64 68C70 74 68 90 54 104C50 106 48 104 48 102C56 94 60 82 58 72Z", "#e8642c"), path("M46 70C42 82 42 94 46 102C54 94 58 82 56 72Z", "#2f529c"), circle(63, 62.4, 1.4, INK), path("M34 104L32 108M50 106V110M40 100L42 106", "none", stroke="#4a3a2c", sw=1.2),
          "".join(ellipse(262 + 7 * math.cos(math.radians(a)), 128 + 7 * math.sin(math.radians(a)), 5.4, 2.6, "#f0c82c", stroke="#c8982c", sw=.6, rotate=a) for a in range(0, 360, 45)), circle(262, 128, 3.2, "#a8642c"), path("M264 134C268 140 272 144 276 146", "none", stroke="#6a7a34", sw=1.6))
    _wild(k, "#26282c", 136.6, 156)
    k.over(spots((60, 134), (238, 134)))


@plate("Wildlife Brook Trout", digits="#1f2a80", sx=(82, 283), head="#2436c0", box="#2f45c4", face="#fdfdfe")
def _(k):
    # head up, leaping, the tail curled under
    ol, bl, rd, w = "#8a8a2c", "#3f66c0", "#e8642c", "#f6f3ea"
    body = "M70 46C62 38 48 40 38 48C22 60 12 76 12 92C14 104 24 108 32 110L30 118C36 114 42 116 48 122C50 112 48 104 46 98C42 102 36 100 34 96C36 86 48 74 60 64C66 60 70 56 68 52Z"
    k.add(clip(k, body, rect(4, 34, 74, 92, ol) + path("M70 52C56 56 36 70 26 100L48 122L34 126L76 60Z", rd) + path("M70 56C58 62 40 78 36 98L60 90L78 60Z", w) + "".join(circle(x, y, 1.5, c) for x, y, c in ((44, 50, "#e8dc6a"), (36, 58, "#e8dc6a"), (28, 68, "#e8dc6a"), (21, 80, "#e8dc6a"), (18, 92, "#e8dc6a"), (40, 60, bl), (32, 70, bl), (25, 82, bl), (24, 94, bl), (36, 66, "#d8283c"), (28, 78, "#d8283c"), (30, 104, bl), (52, 46, "#e8dc6a"), (58, 45, "#5a5a1c"), (46, 56, "#5a5a1c"))) + path("M52 48C54 54 52 60 48 64", "none", stroke="#4a4a1c", sw=1.4)), path(body, "none", stroke="#2c2a1c", sw=1.3, join="round"), path("M70 48C64 50 58 52 54 52", "none", stroke="#2c2a1c", sw=1.2), circle(58.6, 47, 2.4, "#f0e08a", stroke="#2c2a1c", sw=.9), circle(58.8, 47, 1.1, INK),
          path("M24 62C16 58 12 64 10 72L18 76Z", ol, stroke="#2c2a1c", sw=1), path("M40 82C46 86 48 92 46 96L36 90Z", "#e8842c", stroke="#2c2a1c", sw=1), path("M46 98L48 122L30 118Z", "#e8a43c", opacity=.6))
    _wild(k)


@plate("Wildlife Conservationist - Red Salamander", digits="#4a4c70", sx=(80, 262), low=False, face=lambda k: k.lin([(0, "#dfe3e2"), (.45, "#d3dccf"), (.7, "#a4c88f"), (1, "#5f9a4a")]), head="#2a6ca4", box="#2a3030")
def _(k):
    r, d, pk = "#c4482c", "#7a2414", "#ecc4d0"
    bloom = lambda x, y, s, n=5: "".join(circle(x + s * 7 * math.cos(i * 2.4) * (i / 12) ** .5, y + s * 6 * math.sin(i * 2.4) * (i / 12) ** .5, s * 2.6, (pk, "#f4dae2", "#dc9cb0")[i % 3]) for i in range(14))
    lf = lambda x, y, a, s=1: g(path("M0 0C-4 -8 -3 -16 0 -22C3 -16 4 -8 0 0Z", "#3f7a3c"), x, y, s, rotate=a)
    k.add(path("M4 74C30 70 60 80 100 90C160 102 230 96 296 104V146H4Z", "#7ab45c"), path("M4 74C30 72 50 84 80 104C100 118 130 130 160 146H4Z", "#5f9e48"), path("M4 128C100 120 200 132 296 122V146H4Z", "#4a8a3c"),
          "".join(lf(*q) for q in ((26, 30, 160, 1.1), (44, 44, 170, 1.1), (52, 34, 120, 1), (14, 34, 200, 1), (34, 20, 60, 1), (262, 26, 230, 1), (284, 50, 190, 1.1), (270, 14, 250, 1), (290, 34, 160, 1))), "".join(bloom(*q) for q in ((14, 14, 1.2), (30, 12, 1.1), (46, 20, 1.3), (30, 34, 1.3), (48, 40, 1.1), (12, 38, 1), (270, 10, 1.2), (286, 20, 1.2), (276, 32, 1), (290, 46, .9), (280, 118, 1.2), (290, 130, 1.3), (276, 134, 1.1))),
          path("M4 100C16 92 22 86 28 86C34 88 36 92 42 94C48 94 52 91 57 92C62 94 60 99 55 99.6L48 101L53 106L51 108L44 103L40 104L36 112L33 111L34 102C28 100 22 98 18 98L24 104C30 108 32 112 30 116C24 110 14 106 4 110Z", r, stroke=d, sw=.8), path("M4 82C14 76 24 78 30 86C34 90 38 92 42 94L38 99C28 98 20 90 12 90C8 90 6 92 4 94Z", r, stroke=d, sw=.8), "".join(circle(x, y, .8, d) for x, y in ((14, 83), (20, 84), (26, 88), (32, 93), (38, 96), (46, 97), (50, 95))), circle(56, 94.6, 1.1, "#f2d86a"), circle(56, 94.6, .6, INK))
    k.over(lab(150, 137.4, "WILDLIFE CONSERVATIONIST", 11.6, "#f0f3e8", 166, ROMAN, "800"), spots((60, 134), (240, 134)))


@plate("Wildlife Eagle", box=None, digits="#1f3a7c", sx=(76, 284), low=False, face=lambda k: k.lin([(0, "#3fb4e8"), (.45, "#7fcdf0"), (.8, "#cfeaf8"), (1, "#e4f3fb")]), head="#2a3ab0")
def _(k):
    d, w, y = "#33261f", "#f6f6f2", "#eab22c"
    br = "#c9a99c"
    k.add(path("M294 30C260 34 230 26 206 40M250 30C240 50 230 60 210 66M270 146C262 110 264 60 280 10M268 80C250 84 236 78 220 90M272 100C288 90 292 84 296 76M290 10C284 40 280 70 284 146", "none", stroke=br, sw=2.4), "".join(ellipse(x, q, 13, 4, "#a9cfd8", opacity=.75) for x, q in ((214, 40), (232, 30), (250, 24), (222, 66), (240, 56), (268, 34), (228, 90), (288, 60), (246, 78))), path("M4 132C60 120 120 134 180 122C220 116 260 124 296 116V146H4Z", "#b4d2de"), "".join(path(f"M{x} 140l-3 -12M{x} 140l3 -14M{x} 140l8 -9", "none", stroke="#5f8a9c", sw=1) for x in (218, 228, 240, 250, 286)),
          path("M34 72L22 60L12 62L20 54L10 52L24 50C34 54 42 60 46 66C44 46 48 26 56 14L58 20L62 12L63 20L68 14L67 24L72 20C74 40 70 58 66 74C68 82 66 90 64 96L52 104C42 106 36 98 36 88Z", d, stroke="#1a120e", sw=.8), path("M56 24C52 40 52 54 54 66M62 24C60 40 60 52 60 64M68 28C68 42 66 54 64 64M44 76C48 84 48 90 46 98M52 74C56 82 56 90 54 98", "none", stroke="#6a5446", sw=1.2), path("M38 92L22 82L18 86L24 88L18 91L28 94L22 98L40 100Z", w, stroke=d, sw=.7), path("M62 88C68 86 76 88 78 94L74 97C70 100 64 100 60 98Z", w, stroke=d, sw=.7), path("M76 91C81 91 83 95 81 99C79 96 77 96 74 96.6Z", y, stroke=d, sw=.6), circle(73, 92, .9, INK), path("M48 104L46 114M54 103L58 112M44 116L46 113L49 116M56 114L58 111L62 113", "none", stroke=y, sw=1.8))
    k.over(rect(14, 130, 29, 8, "#2f3fc0"), rect(253, 130, 29, 8, "#2f3fc0"), spots((60, 18), (240, 18), (62, 134), (240, 134)))
    _wild(k, "#26369c", 137.6, 164)


@plate("Wildlife Mallard", digits="#1f2a80", sx=(82, 283), head="#2436c0", box="#2f45c4", face="#fdfdfe")
def _(k):
    d, br, gw = "#241c18", "#6a4a38", "#b4a498"
    k.add(circle(38, 66, 25, "#f4e24a"), path("M12 78C12 66 24 58 34 62L52 68C54 74 52 82 46 84C36 86 30 90 22 96L14 92Z", gw, stroke=d, sw=1), path("M18 62C10 60 8 70 10 78L30 84L44 80C36 74 28 64 18 62Z", br, stroke=d, sw=1), path("M30 82C34 92 40 104 46 116L56 124L60 118C58 104 52 90 44 78Z", br, stroke=d, sw=1), path("M32 86L42 80L47 90L37 97Z", "#2f55b0", stroke=WHITE, sw=1.2), path("M42 102L52 98M46 110L56 106M38 74L20 68", "none", stroke="#a48c78", sw=1.3), path("M52 68C48 62 52 54 60 54C68 54 70 62 66 67L58 71Z", "#1f5a40", stroke=d, sw=1), path("M50 68L57 72", "none", stroke=WHITE, sw=2), path("M67 60C72 63 76 68 77 71L68 67Z", "#eac83a", stroke=d, sw=.8), circle(63, 60, 1.1, "#f2f2e8"), path("M22 96L18 104L24 102ZM14 90L8 92L12 96Z", "#e8842c"))
    _wild(k)


@plate("Wildlife Turkey", digits="#26247c", sx=(78, 283), low=False, face=lambda k: k.lin([(0, "#a4aee6"), (.35, "#d4d8f2"), (.62, "#f2eef0"), (.85, "#cfa08c"), (1, "#a8684c")]), head="#2f3cc4", box="#4a55c4")
def _(k):
    br, d = "#a8644a", "#2c2324"
    k.add(path("M12 40L18 146H30L22 38ZM34 36V146M48 40L46 146M22 60L34 54M34 70L48 62M22 84L46 78", br, stroke=br, sw=1.8, opacity=.8), "".join(circle(12 + (i * 23) % 44, 44 + (i * 17) % 78, 1.3, "#c48a72") for i in range(36)), path("M276 40L268 146M286 30L282 146M276 70L290 58M272 100L284 90", "none", stroke=br, sw=2.4, opacity=.8), "".join(circle(266 + (i * 13) % 26, 60 + (i * 19) % 70, 1.3, "#c48a72") for i in range(24)),
          path("M34 104C28 92 28 82 34 74L37 84L40 70L43 82L47 68L49 82L54 69L54 84L61 74L58 88L65 82L60 94C58 100 56 104 52 107Z", "#3a3032", stroke="#17100f", sw=.8), path("M38 100L36 86M43 100L42 82M48 101L49 82M53 101L57 86", "none", stroke="#8d7f7c", sw=1), path("M12 104L22 101L30 104L22 107ZM11 110L21 107L30 107L22 112ZM14 116L23 111L32 109L25 116Z", "#4a3a34", stroke="#17100f", sw=.7),
          path("M24 104C32 98 48 100 58 100C63 99 66 95 70 92L74 90.6C77 90 79 92 78 94L73 97C69 101 66 105 60 109C50 115 34 114 24 110Z", d, stroke="#17100f", sw=.8), path("M32 107C40 110 50 109 58 104M36 103C42 105 48 105 54 103", "none", stroke="#8a5a44", sw=1.2), path("M69 93L74 90.8L77.6 92L73.6 95.6L70 97Z", "#c84440"), path("M77 91.6L81 93L77.4 94.4Z", "#e0b85c"), circle(75, 92.4, .7, INK))
    _wild(k, "#4a3a9c", 137.4, 146)
    k.over(spots((60, 134), (240, 134), (60, 18), (240, 18), fill="#17181c"))


@plate("Zeta Phi Beta Sorority, Inc", digits="#3a3468", sx=(75, 283), face="#d6d9dd", head="#2a6ca4", box="#2f72a8")
def _(k):
    k.add(path("M178 26C188 44 180 64 176 84C172 104 180 120 200 124C190 134 168 132 160 118C140 112 120 112 104 118C124 104 150 104 160 108C162 88 176 60 178 26Z", "#b4c2d2"), path("M166 128C176 116 196 112 212 104C206 118 190 130 166 128Z", "#b4c2d2"), g(greek.zeta_crest(), 40, 79, .94))
    tag(k, "ZETA PHI BETA SORORITY, INCORPORATED", "#3a62a0", 11.4, 220, OPT, y=130, weight="600")
