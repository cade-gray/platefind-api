"""Ohio plates for health, children, animals, memorials and other causes. Ribbons,
hearts, children and pets come from shapes.py, badges.py, motifs.py and clubs.py."""

import clubs
import motifs
import ok_general
import shapes as sh
import tx_causes
import tx_groups
from clubs import INK, SLABF, blob, circle, g, lab, oval, path, pen, pol, rect, ring, spin, star
from insignia import arc_text
from kit import BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT
from oh import WHITE, cap, into, mark, oh, state, still

FUT = "Futura,'Avenir Next','Century Gothic',sans-serif"
CRAYON = "'Comic Sans MS','Marker Felt',cursive"


def loop(c="#e2457a", lt=None, dk=None, cx=86, top=26, h=184, w=None, edge=None):
    """An awareness ribbon, loop up, crossed tails: h tall about cx on the emblem grid."""
    a = "M50 0C74 0 84 22 76 46C68 74 40 116 16 160L0 134C22 98 44 70 50 44C54 30 44 24 38 34C34 44 44 64 62 88L100 140L82 162L40 104C18 74 10 54 16 32C20 12 34 0 50 0Z"
    back = "M50 0C28 0 14 16 16 36C18 58 34 80 50 104L84 162L100 138L64 90C46 66 34 46 40 34C44 26 56 26 60 34C64 44 58 58 50 72L62 90C78 64 88 42 82 24C78 8 64 0 50 0Z"
    front = "M82 24C88 42 78 64 62 90L18 162L0 138L38 86C50 68 64 46 60 34L82 24Z"
    s = h / 162
    kw = dict(stroke=edge, sw=1.6 / s, join="round") if edge else {}
    out = path(back, c, **kw) + path(front, lt or c, **kw) + (path("M60 34C56 26 44 26 40 34C36 26 30 12 40 4C56 -4 76 4 82 24Z", dk, opacity=.45) if dk else "")
    return g(out, cx - 50 * (w or h * .62) / 100, top, round((w or h * .62) / 100, 4), round(s, 4))


@oh("Ohio Pets", "Pet Friendly", family="'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900", extra=lambda k: g(motifs.paw_print("#b81c2c"), 78, 127, 1.1) + g(motifs.paw_print("#b81c2c"), 211, 127, 1.1), x=(92, 208), base=138.6)
def ohio_pets():
    r, b = "#d8202c", "#1f5a8c"
    out = rect(28, 26, 118, 158, r, stroke=INK, sw=3)
    dog = blob("50,30 72,24 96,30 104,48 112,66 104,86 88,92 80,110 62,112 48,100 36,104 22,88 20,64 34,42", WHITE, stroke=INK, sw=3) + path("M22 86C14 80 16 56 36 44C42 58 36 84 30 94ZM96 32C116 22 140 34 142 52C128 48 116 60 108 68Z", WHITE, stroke=INK, sw=3)
    dog += circle(58, 60, 4, INK) + circle(84, 58, 4, INK) + oval(10, 7, INK, 72, 76) + path("M56 92C64 100 78 98 86 90C84 106 74 114 66 112Z", "#e87a8a", stroke=INK, sw=2)
    cat = path("M84 134L82 98L98 108C108 104 120 104 128 108L142 98L142 136C138 152 92 152 84 134Z", WHITE, stroke=INK, sw=3, join="round") + oval(4, 6, "#7ac04a", 102, 122, stroke=INK, sw=1.6) + oval(4, 6, "#7ac04a", 124, 122, stroke=INK, sw=1.6) + path("M108 132H118L113 138Z", "#e87a8a") + pen("104,142 113,138 122,142", INK, 2)
    return out + dog + cat + path("M46 124L62 132L46 142ZM78 124L62 132L78 142Z", "#f0d02c", stroke=INK, sw=2) + path("M16 164L154 158L152 206L18 200Z", b, stroke=INK, sw=2) + cap("PETSOHIO.COM", 22, 150, 194, 25, WHITE, "'Arial Narrow',Impact,sans-serif", "900") + path("M100 160C108 152 120 152 126 160Z", "#f0d02c")


oh("A Kid Again", "Where Illness stops and Adventure begins", family=FUT, weight="700", size=8.6)(still(
    cap("A Kid", 26, 98, 108, 30, "#e8743c", FUT, "600") + cap("Again.", 14, 100, 134, 30, "#e8743c", FUT, "600")
    + "".join(path(f"M{x} {y}C{x + r * 1.1} {y} {x + r * 1.1} {y + r * 1.1} {x + r * .7} {y + r * 1.6}C{x + r * .4} {y + r * 1.95} {x + r * .16} {y + r * 2.05} {x} {y + r * 2.3}C{x - r * .16} {y + r * 2.05} {x - r * .4} {y + r * 1.95} {x - r * .7} {y + r * 1.6}C{x - r * 1.1} {y + r * 1.1} {x - r * 1.1} {y} {x} {y}Z", c, opacity=o) for x, y, r, c, o in ((124, 72, 27, "#a8c83c", 1), (164, 72, 27, "#e8743c", 1), (144, 84, 31, "#2fb4c4", .95)))))


def _als(x, y, r):
    d, y_ = "#7a5a14", "#f0c03c"
    return "".join(path("M-5 -14L0 -26L5 -14Z", y_, stroke=d, sw=1.4).replace("<path ", f'<path transform="translate({x} {y}) scale({r / 20:.2f}) rotate({a})" ', 1) for a in range(0, 360, 24)) + circle(x, y, r * .82, "#f4d88a", stroke=d, sw=2)


oh("ALS Awareness", "OhioALS.org", family="'Trebuchet MS','Lucida Grande',sans-serif", weight="800")(still(
    rect(26, 24, 145, 146, "#ecb42c") + "".join(path(f"M98 24L{98 + x} {y}L{98 + x + 9} {y - 2}Z", "#fbeec0", opacity=.9) for x, y in ((-62, 90), (-44, 130), (-20, 160), (8, 166), (32, 140), (54, 100)))
    + path("M56 170C60 150 60 140 62 134M136 170C132 150 134 144 132 134", "none", stroke="#7a5a14", sw=4) + _als(98, 62, 30) + _als(62, 132, 28) + _als(134, 132, 26) + cap("DEFEAT ALS", 26, 171, 206, 38, "#6a5414", "'Arial Narrow',Impact,sans-serif", "900")))
oh("American Foundation for Suicide Prevention", "American Foundation for Suicide Prevention", family="'Arial Black',Arial,sans-serif", size=7.4)(still(
    circle(44, 111, 26, "none", stroke="#3a62b0", sw=15) + "".join(g(rect(-5, -35, 10, 17, WHITE), 44, 111, rotate=a) for a in range(0, 360, 60)) + circle(44, 111, 34, "none", stroke="#3a62b0", sw=2) + circle(44, 111, 18, "none", stroke="#3a62b0", sw=2)
    + "".join(lab(91, y, t, 19, INK, w, FUT, "800", "start") for t, y, w in (("American", 92, 70), ("Foundation", 111, 82), ("for Suicide", 129, 80), ("Prevention", 147, 82))) + rect(91, 156, 82, 2, INK) + lab(91, 172, "Ohio", 11, INK, 22, FUT, "600", "start")))
oh("American Red Cross", "PROUD SUPPORTER", family=FUT, weight="500")(still(path("M85 30H121V69H161V105H121V145H85V105H45V69H85Z", "#e4242c") + cap("American", 34, 172, 178, 31, INK, weight="800") + cap("Red Cross", 32, 173, 206, 31, INK, weight="800")))


def puzzled(cx=98, top=18, h=192, cols=("#d8303c", "#f0c82c", "#2f7ac8", "#7ac0e0")):
    """The awareness ribbon in jigsaw pieces."""
    pts = ((44, 16), (58, 8), (70, 18), (74, 40), (32, 32), (28, 44), (70, 52), (36, 60), (62, 66), (48, 76), (58, 84), (36, 88), (72, 96), (28, 102), (80, 112), (62, 106), (20, 118), (86, 128), (34, 116), (12, 134), (74, 126), (24, 136), (92, 142), (12, 148), (84, 146))
    pieces = "".join(sh.puzzle(x, y, 7.6, cols[i % 4], i * 40) for i, (x, y) in enumerate(pts))
    return loop("#2f7ac8", "#f0c82c", None, cx, top, h, edge=INK), pieces, cx, top, h


@oh("Autism Awareness", "AUTISMOHIO.ORG", family=FUT, weight="700", size=14)
def autism(k):
    base, pieces, cx, top, h = puzzled()
    cid = k.id("rib")
    s, sx = h / 162, h * .62 / 100
    k.defs.append(f'<clipPath id="{cid}"><path d="M50 0C28 0 14 16 16 36C18 58 34 80 50 104L84 162L100 138L64 90C78 64 88 42 82 24C78 8 64 0 50 0ZM40 34C44 26 56 26 60 34C64 44 58 58 50 72C42 58 36 44 40 34Z" clip-rule="evenodd"/><path d="M62 90L18 162L0 138L38 86L50 72Z"/></clipPath>')
    return base + g(f'<g clip-path="url(#{cid})">{pieces}</g>', cx - 50 * sx, top, round(sx, 4), round(s, 4))


@oh("Baseball for All", "BASEBALL FOR ALL", family=SLABF, weight="800")
def buddy_ball():
    o, dk = "#e8702c", "#4a1c14"
    ht = "M98 88C86 54 44 52 34 84C26 122 62 160 98 198C134 160 170 122 162 84C152 52 110 54 98 88Z"
    out = path(ht, dk, stroke=INK, sw=2) + g(path(ht, WHITE), 6.4, 7.4, .934, .934) + "".join(pen(p, "#d8202c", 3) for p in ("50,64 62,84 60,112", "146,64 134,84 136,112")) + "".join(pen(f"{x},{y} {x + 9},{y - 5}", "#d8202c", 2) for x, y in ((50, 76), (54, 86), (56, 98), (132, 76), (130, 86), (130, 98)))
    return out + path("M16 118C70 104 126 104 180 118L172 162C126 150 70 150 24 162Z", o, stroke=dk, sw=5, join="round") + cap("BUDDY BALL", 34, 162, 142, 30, dk, "'Arial Narrow',Impact,sans-serif", "900") + cap("BASEBALL FOR ALL", 62, 134, 154, 8, dk) + path("M52 160L98 208L144 160L98 152Z", o, stroke=dk, sw=3)


oh("Bottoms Up Diaper Drive", "www.bottomsup.life", "#b8a0b4", family=FUT, weight="400", size=13)(still(
    "".join(path(d, "none", stroke="#c98ab0", sw=4, cap="round", join="round") for d in ("M66 66C62 50 74 44 98 44C122 44 134 50 130 66L132 84C126 88 70 88 64 84Z", "M64 84C52 88 46 104 56 112M132 84C144 88 150 104 140 112", "M66 92C64 122 78 134 98 134C118 134 132 122 130 92", "M82 60C84 66 92 68 96 62M114 60C112 66 104 68 100 62"))
    + rect(74, 46, 48, 20, "#dcaccc", 8) + circle(86, 110, 3, "#c98ab0") + circle(110, 110, 3, "#c98ab0") + pen("90,120 98,124 106,120", "#c98ab0", 3)
    + cap("Bottoms Up", 20, 164, 168, 28, "#c08ab4", SLABF, "600") + cap("DIAPER DRIVE", 44, 142, 184, 10, "#c08ab4", weight="500")))
oh("Breakthrough T1D", "FOR A WORLD WITHOUT TYPE 1 DIABETES", family=FUT, weight="700", style="italic", size=8)(still(
    "".join(g(path("M-1.6 -12L0 -30L1.6 -12Z", "#3a7ac8"), 48, 113, rotate=a) for a in range(-170, 0, 17)) + path("M48 96A17 17 0 0 0 48 130L50 126A14 14 0 0 1 50 100Z", "#3a7ac8") + cap("Breakthrough T1D", 48, 178, 118, 20, "#1f4a9c", FUT, "600") + cap("Formerly JDRF", 124, 176, 132, 8, "#3a7ac8", FUT, "500")))
oh("Breast Cancer Awareness", "Breast Cancer Fund of Ohio", family=OLDSERIF, style="italic", weight="600")(still(loop("#e0629a", "#f08cb8", "#a83a6c", 78, 26, 188, 96, edge="#b8447c")))
oh("CASA Celebrate Kids", "CELEBRATE KIDS!", family=CRAYON, weight="900")(still(
    path("M28 74L56 58L74 66L84 52L104 60L116 50L120 92L128 120L100 150L70 164L40 152L30 110Z", WHITE, stroke="#b8bcc4", sw=2)
    + path("M34 124L42 100H72L78 124Z", "#d8303c", stroke=INK, sw=1.6) + circle(52, 86, 24, "#f0b884", stroke=INK, sw=1.6) + path("M28 82C28 58 76 58 76 82C64 72 40 72 28 82Z", "#a8502c", stroke=INK, sw=1.6)
    + path("M98 126L104 102H132L134 124L114 142Z", "#8a6ac8", stroke=INK, sw=1.6) + circle(112, 88, 22, "#f4c49a", stroke=INK, sw=1.6) + path("M88 88C86 60 134 58 136 86C122 70 104 70 88 88ZM138 74L152 68L146 86Z", "#e8782c", stroke=INK, sw=1.6)
    + path("M60 176L64 148H98L104 176Z", "#e87ab0", stroke=INK, sw=1.6) + path("M54 150L70 148L66 172L50 166ZM96 148L112 150L112 164L100 170Z", "#4ab04a", stroke=INK, sw=1.6) + circle(82, 136, 25, "#9a5a34", stroke=INK, sw=1.6) + path("M56 136C54 108 110 108 108 136C96 122 68 122 56 136Z", INK)
    + "".join(circle(x + dx, y, 2.2, INK) for x, y in ((52, 88), (112, 90), (82, 138)) for dx in (-8, 8)) + "".join(pen(f"{x - 9},{y} {x},{y + 6} {x + 9},{y}", "#a8202c", 2.2) for x, y in ((52, 97), (112, 99), (82, 147)))))
oh("CASA Ad Litem", None, extra=lambda k: lab(150, 134.6, "OhioCASA.ORG", 7.4, "#d8402c", 56, OLDSERIF, "700") + rect(75, 136.6, 150, 7.4, "#1f4a7c") + lab(150, 142.6, "BE A VOICE FOR A CHILD. VOLUNTEER.", 6, WHITE, 144, SANS, "800"))(still(
    into(tx_causes.casa_child("#1f5a94", "#e0402c"), (-1, -1, 46.1, 53.8), (34, 22, 148, 146)) + cap("CASA", 38, 162, 196, 42, "#1f5a94", FUT, "700")))


def kid_faces(heart=None):
    out = path("M96 80C84 30 8 24 14 82C18 118 50 150 62 206C74 160 156 128 154 72C152 28 104 30 96 80Z", heart, stroke=INK, sw=2.4) if heart else ""
    out += blob("28,88 34,62 56,52 78,62 86,88 82,118 62,136 42,130 28,112", WHITE if heart else "#fdf6e8", stroke=INK, sw=3) + "".join(circle(x, y, 9, INK) for x, y in ((28, 80), (30, 66), (40, 56), (52, 50), (66, 52), (78, 60), (86, 72), (26, 94)))
    out += blob("90,130 96,112 112,106 128,114 138,132 134,156 114,168 96,156", "#c98a4c" if not heart else "#e0a878", stroke=INK, sw=3) + path("M88 146C80 120 92 98 112 96C136 96 148 118 146 156L136 160C142 136 130 120 112 116C100 118 96 128 94 154L84 158Z", INK)
    out += path("M102 98L88 86L104 84L114 94L128 82L138 90L118 102Z", "#e88ab0" if heart else "#6a7ac8", stroke=INK, sw=1.6)
    return out + "".join(circle(x, y, 3, INK) for x, y in ((46, 88), (66, 86), (106, 134), (124, 134))) + pen("44,106 58,114 72,102", INK, 3) + pen("104,146 114,152 126,144", INK, 3)


CHOOSE = dict(family=CRAYON, weight="900", size=17)
oh("Choose Life Adoption", "Choose life", **CHOOSE)(still(rect(24, 30, 136, 180, "#f0b84c", 6, stroke="#7a6a8c", sw=3) + lab(92, 64, "Adoption", 30, INK, 104, CRAYON, "800", rotate=9) + g(kid_faces(), 2, 14, .96) + lab(92, 192, "builds a family", 23, INK, 126, CRAYON, "800", rotate=12)))
oh("Choose Life Heart", "Choose life", **CHOOSE)(still(g(kid_faces("#e0202c"), 0, 0)))


@oh("Cleveland Clinic Children's", None, extra=lambda k: rect(74, 131, 9.4, 11.4, "#1f7ac0") + path("M74 138L83.4 135V142.4H74Z", "#2f9a4c") + lab(120.4, 141, "Cleveland Clinic", 11.6, "#4a4c50", 70, FUT, "600") + lab(193, 141, "Children's", 11.6, "#1f7ac0", 66, FUT, "600"))
def cleveland_clinic():
    b, gr = "#1f82cc", "#2f9a4c"
    hand = path("M48 118C40 110 26 112 24 120C34 124 44 142 56 152C62 166 64 176 64 190H110C110 170 124 158 128 136C130 118 126 104 122 96L118 62C114 54 106 58 108 68L108 98L96 96L90 46C86 38 78 42 80 52L84 98L72 102L58 66C52 60 46 66 50 74L62 116C62 126 56 126 48 118Z", WHITE)
    return rect(20, 40, 146, 90, b, 6) + path("M20 128L166 128V184Q166 190 160 190H26Q20 190 20 184Z", gr) + path("M20 132C60 150 130 120 166 100V132L20 140Z", gr) + path("M20 40H166V104C130 122 60 146 20 130Z", b) + hand + g(path("M0 0C6 -8 18 -4 14 6C12 14 4 16 0 22C-4 16 -12 14 -14 6C-18 -4 -6 -8 0 0Z", gr), 94, 128)


oh("Conquer Child Cancers", "STBALDRICKS.ORG", family=OLDSERIF, weight="600", size=13.6)(still(
    cap("#KIDSAREGOLD", 22, 148, 62, 17, "#a8a8ac", weight="900") + circle(117, 56, 7, "#ecc02c") + pen("82,82 70,74 52,76 46,90 56,102 74,106 80,120 72,134 54,136 44,126", "#8ab42c", 8) + pen("98,78 98,136", "#8ab42c", 8) + pen("98,78 118,78 122,92 112,102 98,104 118,106 126,120 116,136 98,136", "#8ab42c", 8)
    + "".join(cap(t, 85 - w / 2, 85 + w / 2, y, 24, "#4a8ac0", OLDSERIF, "700") for t, w, y in (("Conquer", 78, 170), ("Childhood", 94, 189), ("Cancers", 78, 208)))))
oh("Continue Your Story", "continue your story.org", family=SCRIPT, weight="600", size=13)(still(
    arc_text("MENTAL HEALTH AWARENESS", 58, 0, 18, INK, span=318, family="'Comic Sans MS',Arial,sans-serif", weight="800", cx=96, cy=116)
    + circle(90, 86, 13, "#4a4ab8") + circle(94, 82, 5, "#3ab0c8") + blob("76,118 90,108 106,114 108,130 98,150 82,158! 92,142 90,134 80,132", "#6a3aa8") + blob("82,118 92,112 98,120 90,126", "#3a8ac8")))


oh("Creative Ohio", "Creatives Drive Ohio", family=OLDSERIF, weight="700", size=13)(still(
    path("M106 62C70 56 38 84 38 124C38 158 62 180 90 176C74 172 60 154 60 126C60 94 78 70 112 74Z", "#6a7a4a") + path("M106 62C126 60 134 66 134 74C128 84 118 78 106 78Z", "#6a7a4a") + path("M106 88C126 88 136 104 132 122C128 142 110 150 96 144C82 138 78 120 84 106C88 94 98 88 106 88ZM104 100C96 102 90 114 94 126C98 136 110 138 116 128C122 116 116 100 104 100Z", "#6a7a4a")
    + cap("CreativeOhio", 26, 148, 206, 22, "#3a3c38", FUT, "600")))
oh("Dolly Parton's Imagination Library", "IMAGINATION LIBRARY", "#2a2a2c", family="'Arial Narrow',Impact,sans-serif", weight="800", x=(92, 206), base=142.4, size=13, second=("Dolly Parton's", 112, 176, 132.6, 11, "#d8402c"))(still(
    rect(22, 120, 134, 78, "#d8402c", 5) + path("M89 126C70 110 44 108 28 114V188C46 182 70 184 89 198C108 184 132 182 150 188V114C134 108 108 110 89 126Z", "#fdfaf0", stroke="#8a2418", sw=3, join="round") + path("M89 126V196", "none", stroke="#8a2418", sw=2.4) + "".join(pen(f"38,{y} 60,{y - 1} 80,{y + 9}", "#c8b8a0", 2.4) + pen(f"140,{y} 118,{y - 1} 98,{y + 9}", "#c8b8a0", 2.4) for y in (128, 142, 156, 170))
    + "".join(path(f"M89 116C{89 + dx * .3:.0f} {100} {89 + dx * .8:.0f} {90} {89 + dx} {y + 10}", "none", stroke="#e8a83c", sw=3) + star(89 + dx, y, r, c) for dx, y, r, c in ((-54, 74, 13, "#3a8ac8"), (-26, 46, 15, "#f0c02c"), (8, 34, 17, "#d8402c"), (40, 52, 14, "#5aa84c"), (62, 82, 12, "#8a5ab0")))))
oh("Donate Life", "Organ Donors Save Lives", family=OLDSERIF, weight="600")(still(into(clubs.donate_life(w=46), (-23, -23, 23, 23), (20, 52, 162, 196))))
oh("Down Syndrome Awareness", "downsyndromeohio.org", size=12.4)(still(g(clubs.down_syndrome(), 86, 104, 1.95) + cap("DOWN SYNDROME", 14, 146, 188, 17, "#2a7ac8", FUT, "600") + cap("AWARENESS", 40, 122, 204, 14, "#8ab4dc", FUT, "500")))
oh("Fallen Lineworker", "HONORING FALLEN LINEWORKERS", size=10.6, family=CONDENSED)(still(
    rect(86, 14, 13, 196, INK) + rect(24, 34, 138, 9, INK) + path("M42 43L86 74M146 43L99 74", "none", stroke=INK, sw=4) + "".join(rect(x, 24, 7, 11, INK) + rect(x - 1, 21, 9, 4, INK) for x in (28, 44, 62, 116, 134, 150)) + pen("4,30 40,22 90,28 150,20 192,28", INK, 1.2) + pen("8,60 34,30", INK, 1.2)
    + "".join(g(circle(0, 0, 9, INK) + path("M-9 -2H12V1H-9Z", INK) + path("M-10 10H8L10 38L22 40L24 46L6 46L8 64L18 82L10 86L-4 66L-10 44Z", INK) + path("M4 14L26 26L24 32L2 24Z", INK) + pen("-8,40 14,48 32,38", INK, 3), x, y, s, 1) for x, y, s in ((50, 112, 1), (136, 90, -1)))))
oh("Folds of Honor", "FREEDOM IS NOT FREE", family=SLABF, weight="800", size=12.4)(still(g(clubs.folded_flag("#26488c", stars=6, w=60), 90, 108, 2.1) + lab(48, 169, "FOLDS", 22, "#8a8c90", 60, OLDSERIF, "500") + lab(91, 168, "of", 15, "#8a8c90", 15, OLDSERIF, "500", style="italic") + lab(139, 169, "HONOR", 22, "#8a8c90", 74, OLDSERIF, "500")))
oh("Girls on the Run", None, extra=lambda k: lab(137.4, 141.6, "learn. dream. live.", 13.4, "#d0389c", 116 * .95, OLDSERIF, "600") + lab(210, 141.6, "run.", 13.4, "#d0389c", 24, OLDSERIF, "700", style="italic"))(still(
    circle(150, 74, 11, "none", stroke="#c02a94", sw=4) + pen("136,84 146,92 162,88", "#c02a94", 3) + pen("80,112 100,100 118,82 134,96", "#7ac04a", 5) + pen("130,92 126,116 140,126 166,118 176,102", "#c02a94", 7) + pen("126,118 104,124 72,118", "#c02a94", 7) + pen("140,126 158,140 152,160", "#c02a94", 5) + pen("164,146 172,130", "#7ac04a", 4)
    + cap("Girls", 14, 92, 166, 40, "#c02a94", FUT, "800") + lab(104, 166, "on", 18, "#c02a94", None, FUT, "600") + lab(50, 188, "the", 20, "#7ac04a", None, FUT, "600") + cap("run", 68, 134, 194, 44, "#c02a94", FUT, "800")))
oh("Gold Ribbon Awareness", "Childhood Cancer Awareness", family="'Trebuchet MS','Lucida Grande',sans-serif", weight="800", size=12)(still(
    loop("#f0c04c", "#f4d07a", "#c8902c", 96, 32, 162, 122) + into(ok_general.monarch_open(), (-30.4, -27, 30.4, 27.4), (42, 78, 146, 172)) + cap("Friends of Faith Pruden Foundation", 20, 178, 204, 12, "#3a3a3c", FUT, "600")))
oh("Gold Star Family", "GOLD STAR FAMILY", size=14, weight="700")(still(
    cap("Vietnam", 38, 132, 53, 24, INK) + star(86, 128, 66, "#f2cc2c", stroke=INK, sw=2.6) + "".join(path(f"M86 128L{pol(66, a, 86, 128)[0]} {pol(66, a, 86, 128)[1]}L{pol(28, a + 36, 86, 128)[0]} {pol(28, a + 36, 86, 128)[1]}Z", "#d8a01c") for a in range(0, 360, 72)) + "".join(star(x, y, 12, "#f2cc2c", stroke="#a87c14", sw=1.4) for x, y in ((50, 84), (122, 84), (26, 148), (140, 148), (84, 188)))))
oh("Habitat for Humanity")(still(g(clubs.habitat(), 86, 80, 1.94) + cap("Habitat", 24, 154, 170, 40, "#1f7a9c", FUT, "800") + cap("for Humanity", 24, 158, 194, 25, "#1f7a9c", FUT, "800")))
oh("Healthy New Albany")(still("".join(path("M-1.6 0L-2.6 -30L0 -33L2.6 -30L1.6 0Z", "#8ab43c").replace("<path ", f'<path transform="translate(97 96) rotate({a})" ', 1) for a in range(0, 360, 11)) + circle(97, 96, 24, "#7aa82c") + circle(97, 96, 13, "#a8cc5a", opacity=.8) + cap("HEALTHY", 16, 180, 156, 42, "#26406c", OLDSERIF, "500") + cap("NEW ALBANY", 38, 158, 176, 22, "#26406c", OLDSERIF, "500")))


@oh("Honor Our Fallen", "HONOROURFALLEN.US", family=CONDENSED, weight="800", size=15)
def fallen_police():
    out = circle(88, 98, 64, INK, stroke="#8a8c94", sw=2) + circle(88, 98, 45, "#8a94a8", stroke="#e0702c", sw=2) + g(spin(path("M0 -64L6 -48L22 -44H-22L-6 -48Z", "#e87a3c"), 6), 88, 98) + path("M56 62C78 82 98 82 120 62L122 74C100 90 76 90 54 74Z", "#dfe4ee") + path("M54 122C76 106 100 106 122 122L118 134C98 120 78 120 58 134Z", "#dfe4ee")
    out += rect(46, 84, 84, 28, INK) + rect(46, 95, 84, 5, "#2a62c0") + cap("NATIONAL POLICE", 52, 124, 93, 9, WHITE) + cap("MEMORIAL DAY", 56, 120, 109, 9, WHITE)
    return out + arc_text("NATIONAL · POLICE · MEMORIAL · DAY", 50, 0, 10, WHITE, span=250, family=SANS, weight="800", cx=88, cy=98) + "".join(cap(t, 88 - w / 2, 88 + w / 2, y, 15, "#26282c") for t, w, y in (("NATIONAL POLICE", 98, 182), ("MEMORIAL DAY", 82, 197), ("MAY 15th", 48, 212)))


@oh("KylerStrong Foundation", "EndDIPG.ORG", size=15, x=(107, 193), extra=lambda k: "".join(g(loop("#3a3a3c", "#6a6a70", None, 86, 26, 184), x, 127.4, .085) for x in (84, 201)))
def dipg():
    r = "#d8202c"
    out = path("M56 66C44 78 38 96 46 104L100 96L142 110C160 100 158 80 140 78L112 84L84 70Z", r) + path("M52 104C40 100 30 92 26 82L44 74L58 88Z", r) + path("M96 92C110 74 140 76 156 98L160 116L120 118Z", "#f0d02c", stroke=INK, sw=2)
    out += blob("44,40 58,28 78,30 92,44 92,64 80,78 62,80 46,68", "#f4c8a0", stroke=INK, sw=2.4) + path("M40 52C36 28 62 18 82 24C100 28 104 48 94 58C88 44 70 40 56 44C50 48 46 54 40 52Z", "#e0b04c", stroke=INK, sw=2) + oval(5, 6.4, WHITE, 62, 56, stroke=INK, sw=1.6) + oval(5, 6.4, WHITE, 80, 57, stroke=INK, sw=1.6) + circle(63, 57, 3, "#3a7a4c") + circle(80, 58, 3, "#3a7a4c") + pen("64,70 72,73 80,70", INK, 2) + "".join(circle(x, y, 5, "#f4c8a0", stroke=INK, sw=1.4) for x, y in ((104, 104), (112, 103), (120, 105)))
    return out + cap("DIPG", 18, 156, 154, 64, INK, "'Arial Narrow',Impact,sans-serif", "900") + cap("NO CURE", 18, 156, 202, 48, INK, "'Arial Narrow',Impact,sans-serif", "900") + loop(r, r, None, 98, 118, 80, 44).replace('fill="#d8202c"', 'fill="#d8202c" fill-opacity=".92"')


oh("LifeTown", "UNLEASHING A", x=(120, 180), base=133.4, size=8.6, weight="800", second=("CHILD'S SUPERPOWERS", 102, 198, 142.6, 9))(still(
    cap("Super Buddy", 48, 128, 54, 20, "#26405c", FUT, "800") + "".join(pen(p, c, 3) for p, c in (("34,86 48,94", "#f0b03c"), ("40,70 52,80", "#3ab0a0"), ("142,74 156,64", "#3a9ad0"), ("148,92 164,88", "#f0b03c"), ("146,108 162,112", "#3ab0a0"), ("136,58 142,46", "#f0b03c"), ("32,104 46,106", "#3a9ad0")))
    + path("M90 94C66 98 44 116 32 134C54 132 72 142 88 134Z", "#d8303c", stroke="#7a141c", sw=2) + path("M84 92H112L118 130H82Z", "#f0b03c", stroke=INK, sw=1.8) + path("M108 94L124 62L134 66L118 104Z", "#c88a5a", stroke=INK, sw=1.8) + circle(130, 62, 7, "#c88a5a", stroke=INK, sw=1.8) + path("M84 98L70 112L80 120L90 110Z", "#c88a5a", stroke=INK, sw=1.8) + path("M82 130H118L128 160H112L102 142L86 164L74 156Z", "#2a5a9c", stroke=INK, sw=1.8) + path("M74 156L86 164L78 172H62ZM112 160H128L138 166H112Z", "#d8303c", stroke=INK, sw=1.6)
    + circle(98, 78, 16, "#c88a5a", stroke=INK, sw=1.8) + path("M80 80C76 58 116 52 116 74C104 68 92 70 80 80Z", "#3a2418") + circle(94, 80, 2, INK) + circle(106, 79, 2, INK) + pen("94,87 100,90 107,85", INK, 2) + arc_text("LifeTown", 118, 180, 32, "#26405c", span=56, family=FUT, weight="800", inside=True, cx=98, cy=74)))
oh("Military Sacrifice", "MILITARY SACRIFICE", family=SLABF, weight="800", size=12.4)(still(into(clubs.folded_flag("#2a52b0", stars=6, w=60), (-30, -15.6, 30, 15.6), (12, 84, 166, 164)) + "".join(star(x, y, 19, "#f0cc3c", stroke="#a87c14", sw=1.6) for x, y in ((87, 60), (33, 99), (145, 99), (35, 182), (139, 182)))))


def flutter(c, dk, lt=None):
    """A small butterfly in flight, wings half open; 60 wide, 50 tall."""
    lt = lt or c
    return path("M0 4C-10 -18 -28 -26 -32 -16C-34 0 -20 12 -4 10C-18 14 -22 26 -14 28C-6 28 0 18 2 10Z", c, stroke=dk, sw=2.4, join="round") + path("M2 4C8 -16 22 -24 28 -16C30 -4 20 8 6 10C18 14 18 24 10 24C6 24 2 18 2 10Z", lt, stroke=dk, sw=2.4, join="round") + path("M-3 -8L6 20", "none", stroke=dk, sw=3.4) + "".join(pen(p, dk, 1.2) for p in ("0,4 -22,-12", "-2,8 -24,2", "4,4 20,-12", "-2,12 -12,22"))


oh("Nationwide Children's Hospital", "Nationwide Children's Hospital", "#26282c", family=CONDENSED, weight="700", size=11.4)(still(
    g(flutter("#3a9ae0", INK, "#6ac0f0"), 82, 136, 1.12, rotate=-10) + g(flutter("#e86a34", "#6a2410"), 46, 102, .72, rotate=20) + g(flutter("#f0c03c", "#a86a14", "#f8dc6a"), 140, 76, .9, rotate=8) + g(flutter("#f8f8fa", "#5a5e66", "#e86a5a"), 82, 66, .6, rotate=-16) + g(flutter("#f0a83c", "#a8601c"), 96, 178, .42, rotate=14)))
oh("Ohio Children's Alliance Kids First", None, extra=lambda k: "".join(lab(x, 141.6, ch, 19, c, None, CRAYON, "800") for ch, x, c in zip("kidsfirst", (113, 122, 131, 141, 156, 163, 170, 178, 186), ("#e8402c", "#2a9ad8", "#8a4ab0", "#7ac03c", "#e8702c", "#e8402c", "#2a9ad8", "#8a4ab0", "#7ac03c"))))(still(g(clubs.handprint(), 104, 124, 1.86)))


@oh("Ohio House Rabbit Rescue", "Ohio House Rabbit Rescue", weight="900", size=10.4)
def rabbit():
    out = rect(29, 26, 140, 200, "#8ac4e4") + path("M60 98C44 82 36 62 40 50C54 48 70 66 80 86ZM88 86C86 62 106 36 138 34C140 54 126 80 108 94Z", INK) + path("M62 94C50 82 44 66 46 56C56 60 68 74 74 86Z", "#4a4448")
    out += path("M52 106C60 88 82 82 104 88C126 92 140 108 142 128C142 146 132 158 116 162C100 166 80 160 66 150Z", WHITE) + path("M52 106C60 88 82 82 104 88C94 100 92 116 100 132C92 148 78 156 66 150C50 140 46 122 52 106ZM114 90C130 96 140 108 142 124C132 122 122 112 114 90Z", INK) + path("M66 150C44 160 30 176 29 226H169C170 190 150 168 116 162C98 166 80 160 66 150Z", WHITE) + path("M29 226C28 196 34 176 50 162C52 186 58 206 72 226Z", INK)
    return out + circle(88, 116, 6, "#5a3a24", stroke=WHITE, sw=1.4) + circle(88, 116, 3, INK) + path("M124 134L136 132L132 142Z", "#e8a0a8") + pen("132,142 128,150 120,148", "#5a5a60", 1.6) + rect(29, 26, 140, 200, "none", stroke="#4a4c54", sw=3)


@oh("Ohio Pupil Transportation", "OHIO PUPIL TRANSPORTATION... SAFETY FIRST!!!", family=CONDENSED, weight="700", size=8.8)
def school_bus():
    y = "#f2bc2c"
    f = "'Comic Sans MS','Marker Felt',cursive"
    out = lab(56, 68, "Flashing", 28, INK, 82, f, "900") + lab(118, 68, "Red", 28, "#e0202c", 40, f, "900") + lab(44, 214, "Stop", 32, "#e0202c", 56, f, "900") + lab(112, 214, "Ahead!", 32, INK, 74, f, "900")
    out += path("M36 100C36 84 44 80 60 78H112C128 80 136 84 136 100V180H36Z", y, stroke=INK, sw=3) + rect(44, 104, 40, 36, "#a8d0e8", 3, stroke=INK, sw=2.4) + rect(88, 104, 40, 36, "#a8d0e8", 3, stroke=INK, sw=2.4) + rect(56, 86, 60, 11, INK, 2) + cap("SCHOOL BUS", 60, 112, 95, 9, y) + "".join(circle(x, 91, 4.4, "#e8202c", stroke=INK, sw=1.4) for x in (46, 126)) + rect(54, 146, 64, 24, y, 3, stroke=INK, sw=2.4) + "".join(rect(58, yy, 56, 2.4, INK) for yy in (151, 156, 161, 166)) + "".join(circle(x, 158, 5, "#fbf4c8", stroke=INK, sw=1.8) for x in (45, 127))
    return out + rect(32, 174, 108, 9, INK, 2) + rect(40, 183, 16, 9, INK) + rect(116, 183, 16, 9, INK) + "".join(oval(5, 9, "#4a4c54", x, 116, stroke=INK, sw=1.6) for x in (28, 144)) + "".join(pen(p, "#e0202c", 2.4) for p in ("34,82 28,76", "40,76 38,70", "138,82 144,76", "132,76 134,70"))


oh("Ohio Suicide Prevention", "Ohio Suicide Prevention Foundation", family=CONDENSED, weight="500", size=11, x=(84, 216))(still(g(clubs.nine_eight_eight(), 88, 110, 2.36, 2.5) + cap("CALL, TEXT, CHAT", 16, 160, 210, 17, "#23346c", weight="900")))
oh("Ovarian Cancer", "Ovarian Cancer - A Silent Killer", family=CONDENSED, style="italic", weight="700", size=13.4)(still(loop("#1f8a84", "#2aa8a0", "#0f5a56", 92, 34, 178, 130, edge="#0f5a56") + path("M106 166C116 160 130 160 138 168L154 166L140 176C134 184 116 186 106 180L114 174Z", "#eef6f6")))
oh("Pancreatic Cancer Foundation", "National Pancreatic Cancer Foundation", "#8a5aa8", weight="500", size=8.8, x=(74, 226), base=139)(still(
    loop("#7a4a9c", "#a87ac0", None, 72, 80, 62, 36) + path("M14 142C44 128 70 146 96 138C120 130 146 140 162 142C130 150 60 152 14 142Z", "#a87ac0") + path("M118 140C122 124 120 112 116 104L124 108L128 98L134 108L142 102C136 114 134 128 138 140Z", "#5a3a7c") + "".join(circle(x, y, r, "#8a5ab0") for x, y, r in ((110, 98, 10), (122, 88, 12), (138, 86, 11), (150, 98, 10), (130, 100, 11), (146, 110, 7), (104, 108, 6)))
    + cap("NATIONAL PANCREATIC CANCER FOUNDATION", 12, 166, 160, 8, "#5a3a7c", weight="800")))
oh("Pediatric Brain Tumor Awareness", "PrayersFromMaria.org", "#d8302c", weight="700", size=12.4)(still(
    g(spin(path("M-9 -38C-12 -56 -6 -68 0 -74C6 -68 12 -56 9 -38Z", "#f6c82c", stroke="#e89a1c", sw=1.6), 16), 88, 92) + circle(88, 92, 43, "#d8302c") + circle(88, 92, 35, "#6a3a20", stroke="#a81c1c", sw=2) + pen("68,94 72,78 84,70", "#e8c8a0", 4)
    + "".join(lab(x, 192, ch, 52, c, None, CRAYON, "900") for ch, x, c in (("H", 46, "#d8302c"), ("o", 76, "#d8302c"), ("p", 104, "#3a9a4c"), ("e", 130, "#d8302c")))))
oh("Pediatric Cancer Awareness", "CHILDHOOD CANCER AWARENESS", "#d8242c", family=CONDENSED, weight="800", x=(80, 220), base=142, size=13.4)(still(
    loop("#e8a82c", "#f4c44c", "#a86a14", 90, 26, 184, 112) + "".join(cap(t, x0, x1, y, 23, "#d8302c", FUT, "800", stroke=WHITE, sw=4) + cap(t, x0, x1, y, 23, "#2a86c4" if t != "LITTLEST" else "#d8302c", FUT, "800") for t, x0, x1, y in (("THE", 78, 116, 106), ("LITTLEST", 78, 158, 126), ("HEROES", 78, 150, 146))) + cap("PEDIATRIC CANCER FOUNDATION", 26, 156, 160, 8, "#2a86c4")
    + "".join(path(f"M{x} {y}l10 -4l2 6l8 -2l-6 8l4 6l-9 -3l-7 5l1 -8l-8 -3z", c) for x, y, c in ((40, 80, "#2a86c4"), (56, 92, "#d8302c"), (34, 104, "#d8302c"), (58, 112, "#2a86c4"), (30, 126, "#2a86c4"), (48, 128, "#d8302c")))))
PF = dict(family=CRAYON, weight="900", size=15, x=(94, 206), base=140.4)


def paws(c):
    return lambda k: g(motifs.paw_print(c), 80, 129.6, 1.1) + g(motifs.paw_print(c), 209, 129.6, 1.1)


@oh("Pet Friendly Cat", "Cat Friendly", "#1f5a94", extra=paws("#1f5a94"), **PF)
def kitten():
    o, dk = "#d89a5a", "#3a281c"
    out = rect(26, 52, 148, 148, "#1f6ab0") + path("M174 74C150 70 126 78 112 92L70 104L44 98L50 130C44 150 54 176 74 190L90 200H174Z", dk) + path("M132 90L142 28L164 22L170 80Z", "#f0d0a8", stroke=dk, sw=2.4) + path("M48 126L40 94L74 104Z", "#f0c8a8", stroke=dk, sw=2.4)
    out += path("M64 128C68 108 84 100 104 104C100 122 92 134 80 142ZM120 100C142 92 160 100 166 116C160 132 146 134 134 128Z", o) + blob("96,150 114,142 140,148 146,170 130,190 106,192 90,176", "#fdf6ea") + path("M104 104C110 118 112 130 110 144L122 142C120 126 120 112 118 100Z", "#fdf6ea")
    out += "".join(circle(x, y, 13, "#3a9ae0", stroke=INK, sw=3) + circle(x, y, 6.4, INK) + circle(x + 3, y - 4, 2.4, WHITE) for x, y in ((88, 144), (138, 134))) + path("M112 162L124 160L119 170Z", "#e8909a", stroke=dk, sw=1.4) + pen("119,170 114,178 106,176", dk, 2) + pen("119,170 126,177 134,172", dk, 2)
    return out + "".join(pen(p, WHITE, 1.4) for p in ("100,172 60,176", "102,178 66,190", "138,168 172,166", "136,174 170,182")) + rect(26, 52, 148, 148, "none", stroke=INK, sw=4)


@oh("Pet Friendly Dog", "Pet Friendly", "#b83a44", extra=paws("#b83a44"), **PF)
def flag_dog():
    out = rect(14, 24, 142, 184, WHITE) + "".join(path(f"M14 {30 + i * 27}C50 {20 + i * 27} 100 {44 + i * 27} 156 {30 + i * 27}V{43 + i * 27}C100 {57 + i * 27} 50 {33 + i * 27} 14 {43 + i * 27}Z", "#d8303c") for i in range(7)) + path("M14 24H96V104C70 96 44 90 14 98Z", "#26488c") + "".join(star(22 + c * 15 + (7 if r % 2 else 0), 34 + r * 14, 4.6, WHITE) for r in range(5) for c in range(5))
    out += path("M36 208C30 176 40 156 54 142C44 128 42 104 54 88C66 72 88 66 104 74C120 78 130 90 134 100L148 106C152 114 146 122 136 126L128 142C140 160 146 184 144 208Z", "#e8c48a", stroke="#8a5a2c", sw=2.4, join="round") + path("M54 88C40 100 38 128 48 144C60 140 66 122 66 104Z", "#c8944e", stroke="#8a5a2c", sw=2)
    return out + path("M134 100L150 102L152 112L142 114Z", INK) + path("M112 128C120 134 130 132 138 126L132 144C124 150 116 142 112 128Z", "#e87a8a", stroke="#8a3a44", sw=1.6) + circle(108, 98, 4.4, INK) + "".join(pen(p, "#b8844a", 2) for p in ("72,150 80,176 76,200", "96,152 100,178 98,204", "116,152 122,176 120,200")) + rect(14, 24, 142, 184, "none", stroke="#8a8c94", sw=2)


@oh("Pet Friendly Puppy", "Pet Friendly", "#b86a6a", extra=paws("#b86a6a"), **PF)
def puppy():
    br = "#c87a3c"
    out = path("M28 30C70 22 110 26 152 24C158 80 152 140 156 206C110 212 70 206 26 210C22 150 30 90 28 30Z", "#7aa04a", stroke=INK, sw=4)
    out += path("M40 200C36 170 50 146 64 138H120C140 150 150 176 146 204C110 210 74 208 40 200Z", WHITE, stroke=INK, sw=3)
    out += blob("48,60 64,46 90,42 116,46 132,60 136,86 130,116 114,136 90,142 66,136 50,116 44,86", WHITE, stroke=INK, sw=3) + path("M48 60C58 48 74 42 86 42C80 60 78 84 70 100C58 100 46 96 45 84Z", br) + path("M50 62C32 58 20 66 18 80C34 90 44 82 54 72ZM130 62C146 52 160 58 162 74C150 86 138 80 126 72Z", br, stroke=INK, sw=3, join="round")
    out += circle(66, 80, 5.6, INK) + circle(112, 80, 5.6, INK) + circle(68, 78, 1.8, WHITE) + circle(114, 78, 1.8, WHITE) + path("M78 98C84 92 98 92 104 98C102 108 80 108 78 98Z", "#e8a0a0", stroke=INK, sw=2.4) + pen("91,106 91,114 74,120 60,112", INK, 3) + pen("91,114 108,120 122,112", INK, 3) + path("M80 118C82 138 88 148 94 148C102 148 106 134 104 118Z", "#e87a8a", stroke=INK, sw=2.4) + pen("92,120 93,138", "#a83a4c", 1.6)
    return out + path("M62 140C80 150 104 150 122 140L120 150C104 158 80 158 64 150Z", "#4a7a3c", stroke=INK, sw=2)


oh("Post-Traumatic Stress Awareness", "POST-TRAUMATIC STRESS AWARENESS", "#c8242c", family=CONDENSED, weight="700", size=10.4)(still(
    state(96, 118, 152, "#a81c2a", 142) + path("M58 38C78 26 100 34 100 54C98 88 66 150 24 204L20 196C54 142 78 92 80 58C80 48 70 44 62 50Z", "#2a9a84", stroke="#1a6a5c", sw=1.6) + path("M62 50C48 54 42 72 48 88C58 122 90 160 126 196L150 172C114 146 84 112 74 82C70 68 72 54 80 50C76 44 68 46 62 50Z", "#4ac0a4", stroke="#1a6a5c", sw=1.6) + "".join(lab(x, y, c, 20, WHITE, None, OLDSERIF, "800", rotate=r) for c, x, y, r in (("P", 62, 82, 20), ("T", 68, 104, 30), ("S", 80, 125, 38)))))
oh("Ronald McDonald House", "Keeping families close", weight="500", family=FUT, size=13)(still(
    path("M36 100L84 52L122 94V176H36Z", WHITE, stroke=INK, sw=3, join="round") + path("M92 58L106 38", "none", stroke="#d8303c", sw=2) + g(path("M0 10C-12 0 -12 -12 -5 -12C-1 -12 0 -8 0 -8C0 -8 1 -12 5 -12C12 -12 12 0 0 10Z", "none", stroke="#e0303c", sw=4), 108, 36, 1.1, rotate=16)
    + path("M78 96L98 90L104 118L88 126Z", "#d8303c", stroke=INK, sw=2) + "".join(pen(p, WHITE, 4) for p in ("82,104 100,98", "86,114 102,108")) + path("M50 104L66 98L80 126L68 134Z", "#d8303c", stroke=INK, sw=2) + "".join(pen(p, WHITE, 4) for p in ("56,112 70,106", "62,124 76,116")) + blob("70,130 84,122 100,122 106,134 100,148 92,164 80,166 74,152 68,142", "#f0c02c", stroke=INK, sw=2.4) + pen("84,150 94,142 102,144", INK, 2) + pen("76,142 86,136", INK, 2)
    + cap("RMHC", 34, 122, 204, 26, "#5a7ab0", FUT, "600")))
oh("Save22", "VETERAN & FIRST RESPONDER", "#3a4a6c", x=(108, 192), base=134.6, size=7, family=CONDENSED, weight="800", second=("SUICIDE PREVENTION", 118, 182, 142, 7))(still(
    g(ring("STRUGGLING?", "LET'S TALK", 71, 47, "#1d2a4c", WHITE, WHITE, "#1d2a4c", 2, 20, (156, 118)), 92, 121) + "".join(star(x, 121, 6, "#d8303c") for x in (33, 151)) + lab(80, 130, "SAVE", 24, "#1d2a4c", 38, CONDENSED, "900") + lab(113, 130, "22", 26, "#d8202c", 26, CONDENSED, "900")))
oh("Save a Warrior", "We Came Back For You™", family=OLDSERIF, weight="600", size=12.4)(still(
    path("M95 38C108 46 124 46 134 44L140 60C156 62 164 70 164 84C162 110 160 122 148 142C136 164 114 180 95 200C76 180 54 164 42 142C30 122 28 110 26 84C26 70 34 62 50 60L56 44C66 46 82 46 95 38Z", INK, stroke="#8a8c90", sw=4) + path("M95 50C110 56 122 56 130 56L134 68C148 70 154 76 154 86C152 108 150 118 140 136C130 154 112 168 95 184C78 168 60 154 50 136C40 118 38 108 36 86C36 76 42 70 56 68L60 56C68 56 80 56 95 50Z", "none", stroke="#8a8c90", sw=1.6)
    + cap("SAVE A", 58, 132, 86, 22, WHITE, OLDSERIF, "700") + cap("WARRIOR", 46, 144, 108, 22, WHITE, OLDSERIF, "700") + "".join(path(f"M{x - 9} 114H{x + 9}V130L{x} 138L{x - 9} 130Z", a) + rect(x - 3, 114, 6, 20, b) for x, a, b in ((66, "#d8303c", WHITE), (95, "#3a5ab0", "#d8303c"), (124, WHITE, "#3a5ab0"))) + star(66, 148, 13, "#d8dade") + star(95, 156, 21, "#e4e6ea") + star(124, 148, 13, "#d8dade")))


@oh("Share the Road", None, extra=lambda k: lab(119, 141.6, "Same Roads", 9.6, "#23307c", 56, SANS, "800") + lab(152, 141.6, "→", 10, "#a81c4c", None, SANS, "800") + lab(186, 141.6, "SAME RIGHTS", 9.6, "#23307c", 58, SANS, "900"))
def bike_instead():
    m, nv = "#a81c4c", "#23308c"
    out = rect(18, 18, 146, 192, nv) + rect(18, 18, 146, 34, m) + rect(18, 146, 146, 40, m)
    c = lambda x, y, s, f: g(circle(-20, 20, 15, "none", stroke=f, sw=4) + circle(20, 20, 15, "none", stroke=f, sw=4) + path("M-20 20L-8 0H12L20 20M-8 0L0 20L12 0M0 20H-20M12 0L16 -10L24 -8", "none", stroke=f, sw=3.4, join="round") + path("M-10 -4C-10 -24 0 -30 12 -26L20 -12L16 -8L8 -16L4 -6L6 16L0 18L-4 2Z", f) + circle(12, -36, 7.6, f), x, y, s)
    out += "".join(rect(18, y, 146, 2, "#3a4aa8") for y in range(58, 146, 12)) + c(52, 110, .8, "#7a9ae0") + c(132, 110, .8, "#7a9ae0") + c(94, 114, 1.1, WHITE)
    return out + cap("BIKE INSTEAD", 26, 156, 43, 21, WHITE, weight="800") + cap("Ohio Bicycle", 34, 148, 164, 17, WHITE, weight="800") + cap("Federation", 44, 138, 181, 17, WHITE, weight="800") + cap("www.OhioBike.org", 42, 140, 202, 12, WHITE, weight="700")


oh("Special Olympics Ohio", "www.sooh.org", "#e0202c", weight="500", size=15)(still(into(tx_groups.so_people("#e0202c"), (-21, -21, 21, 21), (46, 36, 130, 118)) + cap("Special", 42, 138, 144, 25, "#e0202c", weight="900", style="italic") + cap("Olympics", 30, 150, 168, 25, "#e0202c", weight="900", style="italic") + cap("Ohio", 72, 114, 190, 18, "#e0202c", weight="400")))
oh("Superman", "Truth, Justice and the American Way", weight="600", size=9.4)(still(
    path("M44 68H138L164 102L92 184L18 102Z", "#e0242c", stroke=INK, sw=4, join="round") + path("M50 78H132L150 102L92 168L32 102Z", "#f4d82c", stroke=INK, sw=2.4, join="round") + mark("S", 58, 126, 146, 84, "#e0242c", INK, 4, SLABF)))
oh("Support Our Troops", "Support Our Troops!", "#d8303c", family=BRUSH, style="italic", weight="800", size=15)(still(
    rect(18, 44, 148, 136, WHITE) + "".join(path(f"M18 {52 + i * 34}C60 {40 + i * 34} 110 {70 + i * 34} 166 {54 + i * 34}V{70 + i * 34}C110 {86 + i * 34} 60 {58 + i * 34} 18 {70 + i * 34}Z", "#d8303c") for i in range(4)) + path("M18 44H92V104C66 96 42 96 18 104Z", "#23408c") + "".join(star(28 + c * 15 + (7 if r % 2 else 0), 54 + r * 13, 4.4, WHITE) for r in range(4) for c in range(5 - r % 2))
    + path("M18 180V162C28 142 44 132 58 128C52 116 50 104 54 96L44 98C46 78 64 68 82 72C98 74 108 86 106 100L96 98C98 112 94 122 90 130C104 134 112 144 116 156C112 146 112 138 120 132C128 126 140 126 146 134C152 142 150 152 144 158C156 162 162 172 166 180Z", "#2f66ac") + path("M32 70L36 160", "none", stroke="#2f66ac", sw=5) + cap("SupportOurTroops.org", 30, 152, 193, 14, "#2f66ac", weight="800")))


@oh("Triple Negative Breast Cancer Awareness", "TRIPLE NEGATIVE BREAST CANCER", "#e83a80", family="Impact,'Arial Narrow',sans-serif", weight="700", x=(76, 222), size=12.6)
def triple_negative():
    p = "#e86aa0"
    out = circle(98, 122, 80, WHITE, stroke=p, sw=2) + circle(98, 122, 58, "none", stroke=p, sw=1.6) + arc_text("ERICA J. HOLLOMAN FOUNDATION, INC.", 66, 0, 15, p, span=318, family=SANS, weight="800", cx=98, cy=122)
    return out + "".join(loop(a, b, "#a83a6c", x, y, h, h * .66) for a, b, x, y, h in (("#f0a0c4", "#f4b8d4", 80, 84, 84), ("#f0a0c4", "#f4b8d4", 118, 84, 84), ("#e0629a", "#ec88b4", 99, 68, 104)))


oh("Weirdo Cat Lovers of Cleveland", "WEIRDO CAT LOVERS OF CLEVELAND", family=CRAYON, weight="800", size=9)(still(
    path("M36 64L46 72L58 70L66 60L70 78C80 76 96 74 110 74C140 74 152 92 152 116C152 146 134 158 140 172C144 184 160 182 162 172C162 164 154 162 150 168L144 164C150 152 170 156 170 174C168 194 136 196 130 176C126 160 142 146 140 128C122 128 60 128 40 122L18 128C24 114 34 112 38 104C32 92 32 78 36 64Z", INK) + circle(46, 84, 3, WHITE) + circle(58, 82, 3, WHITE)
    + g(rect(0, 0, 90, 22, INK), 40, 100) + "".join(g(cap(t, 0, w, 0, s, WHITE if i == 0 else INK, CRAYON, "900"), x, y, rotate=-4) for i, (t, x, y, w, s) in enumerate((("WEIRDO", 62, 114, 60, 18), ("CAT LOVERS of", 28, 144, 102, 17), ("CLEVELAND", 44, 162, 76, 16))))))


@oh("Stop Bullying", "BULLY-FREE CAR", weight="800", size=13.6)
def bully_free():
    f = CRAYON
    cols = ("#e0303c", "#e8782c", "#f0c82c", "#4aa84c", "#2a8ac0", "#5a4ab0")
    out = "".join(path(motifs.ring_part(56, 42, i * 60, i * 60 + 60.6, 92, 112), c) for i, c in enumerate(cols)) + rect(86, 64, 12, 98, "#4aa84c") + "".join(g(rect(-6, 0, 12, 50, c), 92, 112, rotate=r) for c, r in (("#2a8ac0", 44), ("#e8a82c", -44))) + "".join(circle(92, 112, r, "none", stroke=INK, sw=2.4) for r in (57, 41))
    return out + "".join(lab(x, y, ch, 34, INK, None, f, "900", rotate=r) for ch, x, y, r in (("B", 38, 66, -26), ("U", 62, 50, -14), ("L", 86, 44, -2), ("L", 106, 46, 8), ("Y", 130, 56, 24))) + "".join(lab(x, 202, ch, 40, INK, None, f, "900") for ch, x in zip("FREE", (42, 76, 108, 140)))


oh("ZERO Prostate Cancer", "ZERO - THE END OF PROSTATE CANCER", "#26282c", weight="800", size=8, x=(76, 224))(still(loop("#4aa8dc", "#62bcec", "#2a86c0", 92, 26, 186, 132) + g(cap("Prostate Cancer", 0, 128, 0, 21, "#1f2a34", SANS, "800"), 44, 190, rotate=-54)))
