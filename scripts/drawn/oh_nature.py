"""Ohio wildlife, park, lake, history and place plates. Animals and flowers come from
fauna.py, emblems.py, motifs.py and flora.py where another state has them."""

import math

import clubs
import emblems
import flora
import motifs
import tx_service
from clubs import INK, SLABF, blob, circle, g, lab, oval, path, pen, pol, rect, star
from insignia import arc_text
from kit import BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT
from oh import WHITE, cap, into, mark, oh, state, still

FUT = "Futura,'Avenir Next','Century Gothic',sans-serif"
ERIE = dict(family=OLDSERIF, weight="800", size=12.4)


@oh("Cardinal", "WILDLIFE", weight="900")
def cardinal():
    gr, r, dk = "#5f8f3c", "#d8262c", "#8c1418"
    leaf_ = path("M0 0C-14 -20 -14 -44 0 -62C14 -44 14 -20 0 0Z", gr, stroke="#33521c", sw=1.6) + pen("0,0 0,-54", "#cfe0a0", 1.6)
    out = "".join(g(leaf_, x, y, s, rotate=a) for x, y, s, a in ((92, 176, 1, -62), (92, 184, .9, -100), (80, 150, .9, -40), (96, 186, .95, 62), (110, 170, .9, 40), (76, 112, .8, -12), (104, 186, .7, 100)))
    out += pen("92,206 94,186 102,150", "#7a4a2a", 5) + circle(92, 206, 11, "#8a5a34", stroke=INK, sw=1.6) + circle(110, 204, 8, "#a8743c", stroke=INK, sw=1.4) + circle(90, 204, 4, "#e8c08a")
    bird = path("M150 96C156 90 166 94 170 104L160 106C158 124 146 140 126 146L104 152L70 166L40 170L36 152L64 134C62 116 72 104 92 100C86 78 90 56 110 44L142 26C146 40 138 52 142 62C142 78 138 90 134 98Z", r, stroke=dk, sw=2, join="round")
    bird += "".join(pen(p, dk, 2) for p in ("98,98 104,72 138,34", "108,100 114,78 140,52", "118,100 124,86 140,72", "64,136 88,130 110,136", "44,156 72,150 98,140", "46,164 72,158", "86,112 104,118 120,132"))
    return out + bird + path("M146 86C152 82 158 86 160 92L150 98L142 94Z", r) + path("M150 100C156 98 162 100 164 106L156 114L148 110Z", INK) + path("M162 100L176 106L162 112Z", "#e8902c") + circle(155, 98, 2, INK)


@oh("Lake Erie Lighthouse", "ERIE...OUR GREAT LAKE", **ERIE)
def lighthouse():
    b, r, y = "#2a52a0", "#c83c34", "#f0c83c"
    out = path("M46 214C44 190 52 170 50 138H104C106 166 112 190 116 214L104 206V172L84 170L82 214L70 206Z", b, stroke="#1a2c5c", sw=2) + path("M52 144C60 158 60 186 54 208L48 212C52 186 52 160 52 144Z", WHITE) + rect(86, 178, 16, 26, WHITE, stroke=b, sw=2)
    out += rect(34, 126, 86, 12, r, stroke="#5a1814", sw=2) + rect(40, 112, 74, 12, r, stroke="#5a1814", sw=2) + rect(34, 102, 86, 7, r) + "".join(rect(x, 109, 4, 18, "#5a1814") for x in range(38, 118, 10))
    out += rect(50, 74, 52, 28, y, stroke="#1a2c5c", sw=2) + "".join(rect(x, 76, 9, 24, c) for x, c in ((53, b), (66, "#8ab4e0"), (79, b), (91, r))) + path("M42 74L58 52L76 42L96 52L110 74Z", b, stroke="#1a2c5c", sw=2) + path("M60 72L74 48L82 72Z", r) + path("M88 72L82 52L98 60L104 72Z", y) + path("M72 42L76 20L80 42Z", b)
    return out + g(motifs.gull(b, 12), 34, 62) + g(motifs.gull(b, 11), 112, 38) + g(motifs.gull(b, 12), 114, 54)


@oh("Bald Eagle", "SUPPORT WILDLIFE", family="Impact,'Arial Narrow',sans-serif", weight="700", size=14.6)
def eagle():
    out = path("M22 40C44 30 64 34 84 28C92 28 104 34 112 32L118 48L60 88L34 80Z", "#2a4a9c") + "".join(star(x, y, 4, WHITE) for x, y in ((34, 48), (48, 42), (62, 40), (40, 62), (54, 56), (68, 52), (48, 74), (76, 38)))
    out += "".join(path(d, "#d8303c") for d in ("M30 92L62 84L60 92L32 102ZM34 112L60 102L58 112L38 122ZM118 34C126 40 130 44 132 52L112 50Z", "M118 104C132 98 146 108 160 102L160 110C146 116 134 106 120 112ZM120 118C134 112 146 122 160 116V124C148 130 136 120 122 126ZM128 132C140 128 150 136 162 130V138C152 144 142 136 132 140Z"))
    out += path("M46 196C38 172 46 146 60 126L120 128C132 150 146 178 152 206L138 198L134 210L122 196L112 204L100 190L88 200L78 186L66 200L58 188Z", "#6a4024", stroke=INK, sw=2, join="round") + "".join(pen(p, INK, 1.8) for p in ("60,150 70,166", "76,146 84,164", "92,150 98,168", "108,146 114,164", "122,160 128,178", "64,172 72,184", "88,172 94,184", "110,174 118,188"))
    out += path("M58 140C44 110 48 70 74 50C96 36 124 42 136 60C142 66 144 74 138 80L118 90C122 112 124 124 122 142L112 130L104 146L94 132L84 148L74 134Z", WHITE, stroke=INK, sw=2, join="round")
    out += path("M112 62C130 54 152 62 158 84C160 94 156 104 150 108C148 96 140 90 126 90C118 88 112 78 112 62Z", "#e8b83a", stroke=INK, sw=2) + pen("120,84 134,82 146,88", INK, 2) + circle(104, 68, 5, "#f0d85a", stroke=INK, sw=2) + circle(105, 68, 2, INK) + pen("90,62 104,58 114,64", INK, 3)
    return out + "".join(pen(p, "#a9aeb8", 2) for p in ("66,74 62,96 68,120", "78,66 76,92 82,118", "90,84 92,108 98,126", "104,92 106,112"))


@oh("Beaver Creek Wetlands", "Preserve Our Wetlands", family="'Avenir Next Condensed','Arial Narrow',Arial,sans-serif", weight="800")
def beaver_creek():
    dk = "#16404a"
    tu = "".join(path(d, dk) for d in ("M58 56L44 46L40 62L52 68Z", "M106 56L120 46L124 62L112 68Z", "M52 104L38 112L44 120L58 114Z", "M112 104L126 112L120 120L106 114Z", "M78 34C74 24 90 24 86 34L88 46H76ZM80 122L82 138L85 122Z"))
    tu += circle(82, 80, 40, "#3a6a4c", stroke=dk, sw=4) + "".join(circle(82 + x, 80 + y, 2.8, "#c8d04a") for x, y in ((0, -14), (0, 0), (0, 14), (-14, -8), (14, -8), (-14, 8), (14, 8), (-26, 0), (26, 0), (0, -28), (0, 28), (-16, -24), (16, -24), (-16, 24), (16, 24)))
    return circle(82, 86, 63, "#a9d8ee") + circle(82, 92, 46, "#cfeaf6") + tu + "".join(cap(t, 82 - w / 2, 82 + w / 2, y, 20, "#1f4a6c", OLDSERIF, "700") for t, w, y in (("BEAVER CREEK", 128, 176), ("WETLANDS", 96, 194), ("ASSOCIATION", 122, 212)))


@oh("Circleville Pumpkin Show", "Circleville Pumpkin Show", "#b85a1c", family=BRUSH, weight="700", style="italic")
def pumpkin():
    o, dk = "#e8782c", "#8a3a10"
    out = blob("34,60 46,44 70,40 86,42 104,38 128,46 142,64 146,86 138,108 118,124 88,128 58,124 38,108 30,84", o, stroke=INK, sw=3) + "".join(pen(p, dk, 2) for p in ("52,46 44,80 56,120", "72,42 70,56", "106,42 110,56", "126,48 134,82 122,120"))
    out += path("M44 52C48 30 78 24 88 40C96 32 108 34 110 44L94 52L78 48Z", "#3f9a3c", stroke=INK, sw=2.4) + path("M60 82C66 74 76 74 80 82C74 80 66 80 60 82Z", INK) + oval(7, 9, WHITE, 110, 80, stroke=INK, sw=2) + circle(110, 82, 4, INK) + path("M86 86L92 96H80Z", dk) + path("M58 102C74 118 106 118 120 100C108 110 72 112 58 102Z", INK)
    return out + "".join(cap(t, 88 - w / 2, 88 + w / 2, y, 28, "#e8682c", BRUSH, "800", stroke="#7a2c0c", sw=1.2) for t, w, y in (("Circleville", 118, 152), ("Pumpkin", 104, 176), ("Show", 64, 198)))


@oh("Cuyahoga Valley National Park", "CUYAHOGA VALLEY", weight="800")
def cuyahoga():
    out = rect(32, 46, 128, 166, "#8a5a34") + path("M34 48H158V92C140 86 128 100 116 94V60H76V98C62 90 48 104 34 96Z", "#e8782c") + "".join(circle(x, y, r, c) for x, y, r, c in ((46, 60, 10, "#f0a83c"), (62, 78, 9, "#d8502c"), (44, 86, 8, "#f0c03c"), (134, 58, 11, "#f0b03c"), (148, 76, 9, "#d8502c"), (128, 80, 8, "#f0c84c"), (66, 56, 6, "#f0c03c")))
    out += path("M78 62H114L118 130L126 138H66L74 130Z", "#5ab4d8") + "".join(path(f"M{x} 64V134", "none", stroke=WHITE, sw=2.6) for x in (84, 92, 101, 109))
    out += path("M34 100L74 108L68 134L56 150L34 146ZM118 106L158 98V150L132 146L122 130Z", "#5a4438") + path("M34 100L74 108L72 116L34 112ZM118 106L158 98V110L120 118Z", "#a87a50") + path("M60 140H132C140 160 120 166 116 176C112 190 128 196 130 210H46C58 196 88 192 84 176C80 162 60 158 60 140Z", "#4a9cc8") + path("M70 146C90 152 108 144 124 148M92 176C100 180 108 176 112 180M70 202C86 196 104 204 118 200", "none", stroke=WHITE, sw=3)
    return out + "".join(circle(x, y, r, c) for x, y, r, c in ((46, 168, 12, "#e8702c"), (62, 180, 9, "#c8482c"), (44, 190, 10, "#f0a83c"), (138, 164, 11, "#e8702c"), (150, 182, 12, "#c8482c"), (138, 194, 9, "#f0b03c"))) + rect(32, 46, 128, 166, "none", stroke=INK, sw=3)


@oh("Cuyahoga Valley Scenic Railroad", "CUYAHOGA VALLEY SCENIC RAILROAD", "#d8352c", size=10)
def railroad():
    y, r = "#f2d22c", "#d8302c"
    out = rect(36, 56, 122, 166, "#3a86cc", 0) + path("M36 100C56 78 74 84 84 94C100 74 128 80 158 96V122H36Z", "#f4f8fc") + path("M36 118H158V126H36ZM42 126L52 170H58L50 126ZM84 126L78 170H86L92 126ZM126 126L122 168H130L134 126Z", "#4a6a9c") + path("M46 126A20 24 0 0 1 86 126M90 126A18 24 0 0 1 128 126", "none", stroke="#4a6a9c", sw=4)
    out += path("M36 176L96 168C116 164 140 168 150 182L154 206H36Z", y, stroke=INK, sw=2) + path("M36 180L98 172V184L36 192Z", r) + path("M36 194L98 188V206H36Z", INK) + path("M118 176H138L142 186H118Z", "#23303c") + circle(136, 196, 5, WHITE, stroke=INK, sw=1.6) + rect(36, 206, 122, 16, "#23508c")
    out += path("M8 44C40 40 60 44 96 44C132 44 152 40 186 44C172 62 150 72 122 72H70C44 72 22 62 8 44Z", y, stroke=INK, sw=2) + "".join(pen(p, INK, 1.6) for p in ("20,50 60,52", "30,58 60,59", "42,66 66,66", "174,50 132,52", "164,58 132,59", "152,66 126,66"))
    return out + circle(96, 54, 26, r, stroke=INK, sw=3) + circle(96, 54, 22, "none", stroke=y, sw=2) + rect(56, 46, 80, 17, INK) + cap("CUYAHOGA", 60, 132, 60, 15, y)


oh("Ducks Unlimited", "DUCKS UNLIMITED", family=OLDSERIF, weight="500", size=13.4)(still(
    state(86, 88, 126, "#1d3c7c", 124) + path("M52 118C64 96 56 76 74 64C92 56 104 66 108 76C120 82 130 84 134 92C122 96 110 94 100 92C94 104 96 112 100 118", "none", stroke=WHITE, sw=5, cap="round", join="round") + circle(86, 76, 4, WHITE)
    + cap("SAVING", 24, 150, 190, 38, "#26282c", OLDSERIF, "500") + cap("WETLANDS", 24, 152, 210, 26, "#26282c", OLDSERIF, "500")))
oh("Fallen Timbers Battlefield", "Fallen Timbers Battlefield", family=OLDSERIF, weight="700", x=(94, 206), base=133.4, size=9.6, second=("August 20, 1794", 116, 184, 142.8, 9.6))(still(
    "".join(rect(30, 24 + i * 13, 128, 6.6, "#e04a50") for i in range(7)) + "".join(rect(30, 30.6 + i * 13, 128, 6.4, WHITE) for i in range(6)) + rect(30, 24, 45, 46, "#26389c") + "".join(star(*pol(15, a * 360 / 13, 52, 47), 3.4, WHITE) for a in range(13))
    + path("M36 184V166L44 162V128L40 112L48 92L54 88L60 74L68 76L70 90L78 96L80 70L90 60L100 66L102 88L112 92L116 82L124 82L128 96L136 104L142 128L140 162L148 166V184Z", "#4a62b4") + "".join(pen(p, WHITE, 2.6) for p in ("58,94 54,122 60,156", "72,98 74,130 70,158", "86,84 92,116 88,158", "102,100 104,130 102,158", "120,98 122,130 118,158", "44,136 50,158", "134,122 130,156")) + "".join(circle(x, y, 4, WHITE) for x, y in ((64, 82), (90, 70), (120, 88), (48, 100), (132, 106)))
    + cap("Maumee, Ohio", 26, 160, 206, 25, "#3a4a9c", OLDSERIF, "700")))


@oh("Glen Helen", "Glen Helen", weight="800")
def glen_helen():
    out = rect(26, 32, 128, 178, "#5ab4e4") + rect(26, 32, 48, 178, "#a89a5a") + "".join(rect(x, 32, 3, 178, "#7a6c3a") for x in (34, 46, 58, 68)) + "".join(rect(x, y, w, h, "#7a2c34") for x, y, w, h in ((26, 32, 30, 12), (26, 82, 24, 26), (26, 172, 18, 38), (56, 196, 40, 14))) + path("M112 196L152 160V188L130 210H112Z", "#e8dcc0")
    out += path("M98 104C84 104 72 118 74 140C74 156 84 164 94 160L122 120Z", "#ecd82c", stroke=INK, sw=2) + path("M118 96L136 88L132 128L112 158L86 210L80 204L92 168C88 148 96 118 118 96Z", INK) + "".join(pen(p, WHITE, 3) for p in ("120,110 128,108", "114,122 126,120", "108,134 120,134", "102,148 112,148", "96,162 104,162"))
    out += path("M96 100C94 82 108 70 124 74L150 86L136 92C130 104 112 110 96 100Z", INK) + path("M106 78C108 62 124 56 116 50C130 56 138 68 136 78Z", "#d8303c") + path("M108 92C116 86 124 88 132 90C124 100 112 102 106 98Z", WHITE) + circle(120, 82, 3, WHITE)
    return out + path("M132 82L150 86L134 90Z", INK) + rect(26, 32, 128, 178, "none", stroke=INK, sw=1.6)


oh("History", "Preserve Ohio's History", family=SLABF, weight="700")(still(
    path("M24 126C18 100 34 74 60 72C78 62 104 60 118 70C128 62 142 62 148 74C152 90 146 102 152 112C160 112 162 96 160 78L158 66L166 68C172 92 168 122 152 122C142 120 138 110 134 102L132 106L124 158H108L106 124L74 122L68 132L66 158H46L42 126L34 112L30 128Z", "#7a4430", stroke="#4a2418", sw=2, join="round") + path("M136 100C152 110 162 104 170 92C168 108 150 120 134 110Z", "#f0e8d8", stroke="#4a2418", sw=1.6) + circle(134, 82, 2.4, INK) + pen("118,74 110,92 118,108", "#4a2418", 2.4)
    + mark("MASTODON", 18, 168, 204, 56, "#a87850", "#5a3020", 3, "'Arial Narrow',Impact,sans-serif")))


def horse_bridled(line_c=INK, w=WHITE):
    """A horse's head, nose down to the right, in a halter."""
    out = path("M30 200C32 160 40 118 58 88C64 70 78 56 92 50L98 36L108 48L118 40L120 56C132 72 136 92 142 112L160 160C164 176 156 192 142 192C128 192 122 180 114 170L88 146C86 170 92 188 100 204H30Z", w, stroke=line_c, sw=3, join="round")
    return out + path("M92 50C72 66 60 92 56 122M84 60C76 90 74 116 76 140M70 74C52 100 44 140 44 170", "none", stroke="#9aa0a8", sw=2) + path("M104 86L114 82L112 92Z", line_c) + circle(148, 172, 3.4, line_c) + pen("134,184 144,184 152,178", line_c, 2)


oh("Ohio's Horses", "Ohio's Horses", family=SCRIPT, style="italic", weight="700", size=17)(still(
    "".join(rect(104, 32 + i * 24, 58, 12, "#d8202c") for i in range(8)) + "".join(rect(104, 44 + i * 24, 58, 12, WHITE) for i in range(7)) + rect(30, 32, 74, 92, "#23307c") + "".join(star(40 + c * 13, 42 + r * 14, 4, WHITE) for r in range(6) for c in range(5)) + rect(30, 124, 74, 86, WHITE)
    + g(horse_bridled(), 2, 6) + path("M66 122L122 116L148 142M122 116L108 164L148 142M66 122L108 164", "none", stroke="#2458a8", sw=6, join="round") + circle(122, 116, 5, "#d8b03c") + rect(30, 32, 132, 178, "none", stroke=INK, sw=4)))
oh("Ohio's Horses Mane", "Ohios Horses.com", family=SCRIPT, style="italic", weight="700", size=15)(still(
    path("M112 48C86 38 58 48 34 44C52 56 44 70 26 80C48 82 44 96 30 110C52 108 52 122 36 138C58 132 60 150 46 168C70 158 72 174 58 196C84 186 90 196 80 210C100 200 112 184 112 160L120 90Z", WHITE)
    + "".join(pen(p, c, w) for p, c, w in (("116,48 84,40 58,50 34,44", INK, 5), ("112,60 78,58 56,70 28,62", "#d8303c", 4), ("112,72 74,74 52,90 26,84", INK, 5), ("108,86 74,92 58,110 32,112", "#d8303c", 4), ("108,100 78,108 66,130 38,140", INK, 5), ("110,114 84,128 74,150 48,164", "#d8303c", 4), ("112,132 90,150 82,172 60,190", INK, 5), ("114,152 98,172 94,190 80,206", "#d8303c", 4)))
    + path("M104 84L108 58L118 40L126 56L144 48L150 62C164 80 160 104 150 126L142 164C136 178 118 178 112 166L108 130C98 114 98 98 104 84Z", WHITE, stroke=INK, sw=3.4, join="round") + path("M120 96L130 98L123 105ZM150 94L155 98L148 103ZM118 158L124 160L122 167ZM136 160L140 156L140 164Z", INK) + pen("118,72 126,62 134,74", "#d8303c", 3) + pen("116,120 122,146", INK, 2)))


@oh("Keep Ohio Beautiful", None, extra=lambda k: lab(102, 141.6, "Keep", 12, "#46504c", 30, SANS, "700") + lab(134.6, 141.6, "Ohio", 12, "#d8542c", 28, SANS, "700") + lab(183.6, 141.6, "Beautiful", 12, "#46504c", 62, SANS, "700"))
def keep_ohio():
    out = rect(20, 32, 144, 178, "#f4dcc8") + path("M20 44C50 34 70 50 100 40C124 34 144 46 164 40V62C130 70 80 56 20 68Z", "#d8c0b4") + circle(92, 70, 21, "#d8603c")
    out += path("M20 96C40 76 60 104 84 96C110 86 140 96 164 74V140H20Z", "#9ab4a4") + path("M20 104L40 88L62 112L84 116L106 114L130 92L164 88V210H20Z", "#5a7a6a") + "".join(path(f"M{x} {y}l-7 18h14z", "#3a5a4c") for x, y in ((28, 104), (40, 112), (52, 118), (150, 100), (138, 110), (160, 112), (126, 116)))
    return out + path("M84 124H98L160 210H26Z", "#dfe6e6") + path("M89 126H91.6L88 210H76ZM93 126H94.6L108 210H98Z", "#d8603c") + rect(20, 32, 144, 178, "none", stroke="#c8ccd0", sw=1)


@oh("Lake Erie Toledo Harbor Lighthouse", "ERIE...OUR GREAT LAKE", **ERIE)
def toledo_light():
    gr, b = "#4a9a5c", "#4a78a8"
    out = oval(62, 86, WHITE, 92, 116, stroke=gr, sw=3) + oval(50, 73, "#e4eef8", 92, 116, stroke=b, sw=2) + oval(56, 79, "none", 92, 116, stroke="#d8505a", sw=1)
    out += path("M58 156V112H72V96H84V78H78V72H84V60L92 46L100 60V72H106V78H100V96H112V112H126V156Z", b) + path("M58 112L66 98H118L126 112Z", "#23508c") + "".join(rect(x, 120, 7, 14, "#f0d88a") for x in (66, 78, 90, 102, 114)) + rect(88, 62, 8, 9, "#f4e8a8") + path("M44 156H140L136 172H50Z", "#6a7a88") + path("M46 172C62 166 78 178 94 172C110 166 124 178 138 172L130 182C108 190 74 190 54 182Z", "#3a6aa8")
    return out + arc_text("TOLEDO HARBOR LIGHTHOUSE", 56, 0, 10, "#d8404c", span=210, family=OLDSERIF, weight="800", cx=92, cy=100)


oh("Lake Erie Life Ring", "OUR GREAT LAKE", "#c81c24", size=14)(still(g(clubs.lifebuoy(30, "#e0242c", words=("LAKE", "ERIE"), body=circle(0, 0, 20, "#f0a03c") + path("M-20 2A20 20 0 0 0 20 2C12 6 6 -2 0 2S-12 6 -20 2Z", "#3a9ac8") + pen("-16,8 -8,5 0,9 8,5 16,8", WHITE, 1.6) + pen("-12,13 -4,10 4,14 12,11", WHITE, 1.4) + g(motifs.gull(WHITE, 16), -9, -10) + g(motifs.gull(WHITE, 9), 2, -4)), 83, 132, 2.2)))


@oh("Lake Erie Life on Lake Erie", "ERIE...OUR GREAT LAKE", **ERIE)
def sunset_kayak(k):
    cid = k.id("oval")
    k.defs.append(f'<clipPath id="{cid}"><path d="M96 28C140 28 166 60 166 118C166 178 140 210 96 210C52 210 26 178 26 118C26 60 52 28 96 28Z"/></clipPath>')
    art = rect(20, 20, 160, 100, "#f2b84c") + path("M20 20H180V62C140 54 120 70 90 60S44 66 20 56Z", "#8a8cb4") + path("M20 50C50 60 70 52 96 62S150 52 180 62V76C140 68 120 82 90 74S44 82 20 70Z", "#e8885c")
    art += "".join(path(f"M96 124L{96 + 130 * math.cos(a):.0f} {124 - 130 * math.sin(a):.0f}L{96 + 130 * math.cos(a + .12):.0f} {124 - 130 * math.sin(a + .12):.0f}Z", "#f8dc7a", opacity=.7) for a in (.2, .55, .9, 1.25, 1.6, 1.95, 2.3, 2.65)) + circle(96, 122, 18, "#fbe89c")
    art += rect(20, 122, 160, 90, "#4a9c9c") + "".join(path(f"M20 {y}C50 {y - 7} 70 {y + 7} 100 {y}S150 {y - 7} 180 {y}", "none", stroke="#8ac8c0", sw=3) for y in (134, 148, 164, 180, 196))
    nv = "#23386c"
    art += path("M50 182C70 190 92 190 112 180C104 200 62 202 50 182Z", nv) + circle(78, 154, 8, nv) + path("M70 164H88L92 184H66Z", nv) + path("M54 178L118 148", "none", stroke=nv, sw=4) + path("M112 142L128 140L124 154Z", nv) + path("M92 40C104 46 112 56 122 58C132 50 146 48 158 52C146 56 140 64 134 72C124 76 112 72 108 64C104 56 98 48 92 40Z", nv)
    return f'<g clip-path="url(#{cid})">{art}</g>'


@oh("Lincoln Highway", "FIRST COAST-TO-COAST ROAD", family=CONDENSED, weight="800", size=14.6)
def lincoln_highway():
    b, r = "#23407c", "#c8242c"
    out = path("M36 24H140Q152 24 152 36V198Q152 210 140 210H36Q24 210 24 198V36Q24 24 36 24Z", WHITE, stroke="#5a86b4", sw=3) + rect(32, 32, 112, 34, r, 4) + rect(32, 168, 112, 34, b, 4)
    return out + cap("LINCOLN", 36, 140, 94, 25, b, OLDSERIF, "700") + cap("L", 72, 106, 140, 52, b, OLDSERIF, "800") + cap("HIGHWAY", 36, 140, 163, 22, b, OLDSERIF, "700")


oh("Medina County Historical Society", "HEART OF THE WESTERN RESERVE", family=CONDENSED, weight="600", size=11.4)(still(
    cap("MEDINA", 24, 150, 64, 36, "#1f4a5c", FUT, "600") + cap("COUNTY", 24, 150, 92, 34, "#1f4a5c", FUT, "600") + lab(87, 118, "Established", 30, "#8a9a5a", 128, SCRIPT, "700") + path("M22 140H34V130H54V140H60V162H22Z", "#c8303c") + "".join(rect(x, 146, 6, 16, WHITE) for x in (28, 42)) + cap("1818", 62, 150, 162, 42, "#1f4a5c", FUT, "800")
    + path("M22 170L46 174C76 182 104 182 128 172L152 168L148 188C116 202 64 204 30 194Z", "#7a7a3c") + cap("A HERITAGE OF HISTORY", 40, 138, 191, 10, WHITE) + cap("MEDINA COUNTY HISTORICAL SOCIETY", 50, 146, 207, 7, "#1f4a5c", weight="600")))


@oh("Monarch Butterfly", "Keeping Monarchs in Flight", family=SANS, weight="500", size=12)
def monarch_wings():
    out = rect(22, 52, 130, 168, "#fbf6ee", 14, stroke="#d89a6a", sw=4) + circle(112, 88, 34, "#f8e4c8") + path("M52 160L92 126L148 98", "none", stroke="#6a4a24", sw=4)
    out += into(emblems.monarch(), (-32, -30.7, 40, 43), (30, 58, 146, 164))
    return out + rect(66, 164, 60, 18, "#c8a82c") + "".join(rect(x, 164, 3, 18, "#7a5a14") for x in range(70, 126, 9)) + cap("Monarch Wings", 40, 142, 200, 20, INK, "'Arial Narrow',Arial,sans-serif", "900") + cap("Across Ohio", 50, 136, 215, 18, INK, "'Arial Narrow',Arial,sans-serif", "900")


oh("NASA Glenn Research Center", "NASA Glenn Research Center", size=11, weight="600")(still(
    circle(96, 116, 60, "#23409c") + "".join(circle(x, y, r, WHITE) for x, y, r in ((74, 76, 1.8), (120, 84, 1.6), (62, 138, 1.6), (108, 152, 2), (132, 140, 1.6), (90, 92, 1.3), (80, 158, 1.5))) + oval(46, 18, "none", 0, 0, stroke=WHITE, sw=3).replace("<path ", '<path transform="translate(96 114) rotate(-44)" ', 1) + mark("NASA", 40, 150, 128, 36, WHITE, "#23409c", 3, FUT)
    + path("M164 60C140 78 116 104 98 110L84 122C64 128 44 142 30 166C46 146 66 134 86 128L104 118C126 110 150 86 164 60Z", "#e0303c")))


@oh("National Aviation Hall of Fame", "National Aviation Hall of Fame", weight="700", size=11.4, second=("Home of the", 130, 170, 129.6, 6))
def aviation_hall():
    gd, dk = "#dcb23c", "#8a6414"
    out = circle(97, 116, 72, gd, stroke=dk, sw=2) + circle(97, 116, 52, "#ecc95c", stroke=dk, sw=1.6) + arc_text("NATIONAL AVIATION HALL OF FAME", 56, 0, 11, dk, span=236, family=SANS, weight="800", cx=97, cy=116) + arc_text("DAYTON, OHIO", 57, 180, 11, dk, span=74, family=SANS, weight="800", inside=True, cx=97, cy=116)
    return out + path("M84 72H92C92 96 82 118 60 130H58L60 120C76 110 84 94 84 72Z", "#2a5aa8", stroke=WHITE, sw=2) + path("M110 72H102C102 96 112 118 134 130H136L134 120C118 110 110 94 110 72Z", "#d8303c", stroke=WHITE, sw=2) + rect(94, 74, 6, 50, WHITE) + path("M58 132H136L140 144H54Z", INK) + circle(97, 72, 4, WHITE)


@oh("Nature Preserves", "Nature Preserves", "#5a8a5c", family="'Trebuchet MS',Verdana,sans-serif", weight="500", style="italic")
def nature_preserves():
    stem = path("M66 130C70 160 78 190 88 214", "none", stroke="#4a8a3c", sw=5) + path("M80 178C94 170 100 160 104 150C92 154 82 164 80 178Z", "#5a9a44")
    pet = "".join(g(path("M0 0C-7 12 -7 38 -2 50C2 52 6 48 7 40C9 24 7 10 0 0Z", "#d8447c" if i % 2 else "#e86a98", stroke="#a82c5c", sw=1.4), x, 118, rotate=r) for i, (x, r) in enumerate(((40, 26), (50, 16), (60, 6), (70, 0), (82, -8), (92, -18))))
    return stem + pet + path("M36 120C38 104 52 96 66 96C82 96 96 104 96 120C82 128 50 128 36 120Z", "#5a2a1c", stroke="#33140c", sw=1.6) + "".join(circle(x, y, 2, "#c86a3c") for x, y in ((46, 112), (56, 106), (66, 103), (76, 106), (86, 112), (52, 118), (66, 114), (80, 118))) + g(into(emblems.monarch(), (-32, -30.7, 40, 43), (66, 34, 150, 122)), 0, 0)


@oh("Ohio Bird Sanctuary", "OHIO BIRD SANCTUARY", weight="600", family="'Trebuchet MS',Verdana,sans-serif", size=11.6)
def owl():
    out = path("M34 52L52 40C64 28 88 22 100 28L110 24L112 44C130 66 136 104 128 142C126 168 112 186 92 192C64 194 44 172 38 140C28 108 30 80 34 52Z", "#f4f4f4", stroke=INK, sw=3, join="round")
    out += path("M100 28C120 50 132 100 122 150C118 172 104 188 92 192C108 164 112 120 104 90C100 70 96 50 100 28Z", INK) + path("M34 52C48 60 58 60 68 54C80 48 92 46 104 50L100 60C88 56 78 62 74 72C64 64 48 66 38 74Z", INK)
    out += oval(9, 10, WHITE, 54, 80, stroke=INK, sw=4) + circle(55, 80, 4.4, INK) + oval(9, 10, WHITE, 90, 74, stroke=INK, sw=4) + circle(89, 74, 4.4, INK) + path("M68 82L78 80L74 98Z", INK)
    out += "".join(pen(f"{x},{y} {x + 5},{y + 9} {x + 2},{y + 17}", INK, 3) for y, xs in ((104, (46, 58, 70, 84)), (124, (48, 60, 72, 86, 96)), (144, (54, 66, 78, 90)), (162, (64, 76, 88))) for x in xs)
    return out + path("M56 196C66 190 72 198 78 196C84 190 92 198 100 194L106 204L88 200L80 208L68 202L54 206Z", INK) + pen("40,208 80,206 126,210", INK, 5) + "".join(pen(f"{x},{y} {x + 6},{y + 12}", WHITE, 2) for x, y in ((108, 70), (114, 92), (116, 114), (114, 136), (106, 156)))


@oh("Ohio Bullfrog", "OHIO WETLANDS")
def bullfrog():
    gr, dk, lt = "#7a8f3c", "#3a4a1c", "#c3cf7a"
    out = path("M18 126C60 118 150 120 192 104C190 130 150 142 110 142C80 150 40 162 16 168C12 150 12 136 18 126Z", "#b8d08a", opacity=.6)
    out += path("M20 118C24 96 44 86 66 78C80 66 92 58 108 56C118 50 134 50 142 60C158 66 172 72 172 80C166 92 150 98 136 98C136 110 128 122 116 126L132 140L146 146L120 148L104 132C92 138 74 140 60 140L74 152L50 158L34 148C20 142 16 130 20 118Z", gr, stroke=dk, sw=2.4, join="round")
    out += path("M172 80C166 92 150 98 136 98C124 100 112 96 104 90C126 90 150 90 172 80Z", lt, stroke=dk, sw=1.4) + path("M34 104C52 92 72 96 78 110C82 124 70 134 54 134C40 132 28 120 34 104Z", "#8fa44a", stroke=dk, sw=2) + pen("48,128 64,118 76,122", dk, 2)
    return out + circle(128, 64, 8, "#d8c04a", stroke=dk, sw=2) + oval(3, 4.4, INK, 129, 64) + circle(112, 78, 6, "#6a7c34", stroke=dk, sw=1.6) + "".join(circle(x, y, 2.6, dk, opacity=.6) for x, y in ((74, 88), (86, 80), (94, 92), (60, 84), (92, 108), (108, 106), (44, 112)))


oh("Ohio State Beekeepers Association", "Save the Honey Bee", family=OLDSERIF, weight="700", size=13)(still(
    circle(88, 88, 54, WHITE, stroke="#c8242c", sw=6) + path("M22 60H64V34H40Z", "#eef3fb") + g(motifs.honeybee("#8a8c94", INK, "#dfe3e8"), 30, 24, 1.2, 1.2, rotate=14) + "".join(g(path("M0 0C-14 -10 -14 -30 0 -40C14 -30 14 -10 0 0Z", "#2f9a4c", stroke="#1c6a30", sw=1.6), 86, 124, rotate=a) for a in (-70, -24, 24, 70, 180)) + "".join(circle(x, y, 5, "#2f9a4c") for x, y in ((118, 56), (126, 66), (112, 70), (128, 80), (116, 84), (122, 94), (108, 58))) + pen("118,56 118,80 104,108", "#2f9a4c", 2.4)
    + "".join(cap(t, 88 - w / 2, 88 + w / 2, y, 21, "#c83c44", OLDSERIF, "600") for t, w, y in (("Ohio State", 84, 174), ("Beekeepers", 94, 192), ("Association", 90, 209)))))
oh("Ohio State Parks", "OHIO STATE PARKS", "#c8242c")(still(
    circle(76, 116, 22, "#f2d82c") + into(motifs.oak("#1f5a2c", "#123c1c", "#3a2a1a"), (-1, 0, 85.2, 74), (28, 30, 152, 160)) + path("M30 152C56 142 124 142 148 152V170H30Z", "#1f5a2c") + path("M102 124H140V130H102ZM98 138H146V143H98ZM112 130L106 152H111L117 130ZM126 130L132 152H137L131 130Z", "#a8343c") + path("M30 160C52 150 70 168 90 160S128 150 148 160V196C128 204 112 188 90 196S52 204 30 194Z", "#2f8ac0") + path("M30 170C52 160 70 178 90 170S128 160 148 170V176C128 168 112 186 90 178S52 168 30 178Z", "#5ac0a0")))


@oh("Ohio Statehouse", "Ohio Statehouse", family=OLDSERIF, weight="600", size=14.4)
def statehouse():
    dk, md, lt = "#3a3c42", "#8a8e96", "#dfe1e6"
    out = path("M20 122L60 112L170 118V186L120 196L22 184Z", lt, stroke=dk, sw=2) + path("M16 116L62 104L176 112V120L62 113L16 124Z", md, stroke=dk, sw=1.4) + path("M66 104V82H150V110Z", lt, stroke=dk, sw=1.6)
    out += path("M78 82V62C78 52 92 46 110 46C128 46 142 52 142 62V84H78Z", lt, stroke=dk, sw=2) + path("M74 82H146V88H74ZM76 60H144V66H76Z", md, stroke=dk, sw=1) + "".join(rect(x, 66, 5, 16, dk) for x in range(82, 140, 9))
    out += "".join(rect(x, 122, 6, 58, WHITE, stroke=dk, sw=1.2) for x in range(26, 62, 10)) + "".join(rect(x, y, 9, 16, dk) for y in (126, 152) for x in range(72, 166, 15)) + "".join(rect(x, 92, 6, 10, dk) for x in range(74, 146, 12))
    return out + path("M14 188C60 200 130 204 178 188V196C130 212 60 210 14 196Z", md) + "".join(circle(x, y, 7, md) for x, y in ((24, 190), (40, 194), (150, 194), (166, 188))) + "".join(path(f"M{x} {y}V{y - 26}L{x + 18} {y - 30}V{y - 20}L{x} {y - 16}", md, stroke=dk, sw=1.6) for x, y in ((36, 106), (110, 46)))


@oh("Ohio Zoos", "Visit Our Zoos", weight="600", size=13)
def leopard():
    o, k, w = "#e8a04a", INK, "#fdf4e2"
    out = path("M36 64C28 46 44 36 58 46C76 36 102 36 116 46C130 36 146 46 138 64C146 86 142 110 130 126C126 150 132 176 124 214H28C22 180 26 150 40 130C30 108 28 84 36 64Z", o, stroke=k, sw=3, join="round")
    out += path("M44 60C40 50 50 48 56 54ZM130 60C134 50 124 48 118 54Z", k) + path("M62 108C70 98 104 98 112 108C118 126 104 140 87 140C70 140 56 126 62 108Z", w) + path("M78 106H96L87 118Z", "#c86a5a", stroke=k, sw=1.6) + pen("87,118 87,128 76,134", k, 2.4) + pen("87,128 98,134", k, 2.4)
    out += "".join(path(f"M{87 + s * 34} 82L{87 + s * 14} 92C{87 + s * 16} 100 {87 + s * 28} 100 {87 + s * 34} 82Z", "#cfe0a0", stroke=k, sw=2.4) + circle(87 + s * 23, 92, 3.4, k) + path(f"M{87 + s * 12} 94C{87 + s * 10} 108 {87 + s * 16} 116 {87 + s * 20} 124", "none", stroke=k, sw=3) for s in (1, -1))
    spots = ((52, 66), (64, 58), (76, 52), (87, 58), (98, 52), (110, 58), (122, 66), (70, 70), (104, 70), (87, 72), (46, 84), (128, 84), (44, 104), (130, 104), (54, 122), (120, 122), (40, 144), (56, 142), (72, 150), (88, 156), (104, 150), (118, 144), (36, 164), (50, 160), (64, 170), (80, 174), (96, 172), (112, 164), (122, 172), (34, 186), (50, 182), (66, 190), (84, 194), (100, 190), (116, 188), (40, 204), (58, 206), (76, 208), (94, 208), (112, 206))
    return out + "".join(g(blob("-3,-2 0,-4 4,-2 3,2 -1,4 -4,2", k), x, y, 1 + (i % 3) * .22, rotate=i * 47) for i, (x, y) in enumerate(spots)) + "".join(pen(f"{87 + s * 18},{y} {87 + s * 44},{y + d}", WHITE, 1.4) for s in (1, -1) for y, d in ((122, -4), (127, 2), (132, 8)))


oh("Ottawa National Wildlife Refuge", "Ottawa National Wildlife Refuge", "#5a7a70", weight="500", size=10.4)(still(
    path("M30 118C50 104 72 100 88 96C108 92 128 98 134 118Z", "#7ab49a") + path("M60 112C62 92 72 84 84 80C92 72 88 60 92 52C96 46 104 46 108 52L128 56L106 58C98 62 100 72 98 82C94 98 84 108 74 112L60 124Z", "#3a7a64") + "".join(pen(p, "#3a7a64", 2.4) for p in ("76,110 76,136", "84,106 84,136", "44,132 40,96", "50,132 52,90", "122,132 126,92", "116,132 114,98")) + path("M108 32C116 30 122 34 126 40C132 36 138 36 142 38C136 44 130 48 122 48C116 44 112 38 108 32Z", "#3a7a64") + path("M26 130H140C120 142 50 142 26 130Z", "#a8d0c0")
    + cap("FRIENDS OF", 60, 106, 160, 10, "#5a8a7c", OLDSERIF, "500") + cap("OTTAWA", 20, 154, 190, 36, "#3a7a64", OLDSERIF, "600") + cap("NATIONAL WILDLIFE REFUGE", 22, 152, 202, 10, "#5a8a7c", OLDSERIF, "500")))


@oh("Perry's Monument", "PUT-IN-BAY", family=SLABF, weight="800")
def perry():
    y, dk = "#f2d82c", "#4a5058"
    out = circle(66, 58, 38, y) + path("M42 64H66L70 160H38Z", "#8a9098", stroke=dk, sw=2) + path("M52 66V158M59 66V158M46 66V158", "none", stroke=dk, sw=1.4) + path("M36 56H72V64H36ZM42 46H66V56H42ZM48 40H60V46H48Z", "#6a7078", stroke=dk, sw=1.4)
    out += path("M18 178C40 156 70 160 90 166C110 158 140 162 162 176H18Z", "#3a8a4c") + "".join(circle(x, y_, 7, "#2a6a38") for x, y_ in ((84, 164), (96, 158), (108, 164), (28, 172), (120, 168))) + path("M100 166C124 164 150 168 164 176H112Z", "#3a9ad0") + rect(16, 176, 150, 4, INK) + pen("84,46 108,48 120,40 144,32", INK, 5)
    return out + cap("PERRY'S MONUMENT", 14, 172, 202, 18, "#26282c", SLABF, "800")


oh("Pro Football Hall of Fame", "PRO FOOTBALL HALL OF FAME", "#d8303c", family=CONDENSED, weight="800", size=12.4)(still(
    rect(24, 36, 124, 124, "#e4f0f8", stroke="#e07a6a", sw=4) + rect(28, 40, 116, 60, "#3a9ad8") + path("M56 100C58 74 78 62 88 40C98 62 116 74 118 100Z", "#f0d03c", stroke="#a87c14", sw=1.6) + "".join(rect(x, 66, 7, 34, "#c8a02c") for x in (34, 46, 122, 134)) + path("M76 72L98 68L100 88L80 92Z", INK) + rect(28, 100, 116, 26, "#e8e4d4") + "".join(rect(x, 104, 5, 22, "#a8a494") for x in range(34, 144, 12)) + path("M28 126H144V156H28Z", "#5aa84c")
    + path("M86 126L122 144V178H50V144Z", "#1f6ab0", stroke="#12305c", sw=2.4) + path("M86 132L96 146L112 148L100 160L102 174H70L72 160L60 148L76 146Z", "#8ac0e8") + rect(40, 180, 92, 30, "#23303c") + cap("PRO FOOTBALL", 46, 126, 191, 10, WHITE) + cap("HALL of FAME", 44, 128, 206, 15, WHITE)))
oh("Rock and Roll Hall of Fame", "LONG LIVE ROCK", family=SLABF, weight="800", size=14)(still(
    rect(22, 30, 132, 172, "#26262a", stroke="#5a5c62", sw=3) + path("M88 40L130 78H46Z", "none", stroke=WHITE, sw=2.4) + "".join(path(f"M88 40L{x} 78", "none", stroke=WHITE, sw=1.6) for x in (58, 72, 88, 104, 118)) + "".join(path(f"M{88 - w} {y}H{88 + w}", "none", stroke=WHITE, sw=1.4) for w, y in ((14, 53), (28, 65)))
    + cap("ROCK", 32, 144, 116, 42, WHITE, weight="900") + cap("&", 80, 96, 131, 16, WHITE) + cap("ROLL", 32, 144, 166, 42, WHITE, weight="900") + rect(32, 171, 112, 2, "#d8303c") + cap("HALL OF FAME", 32, 144, 190, 16, WHITE, weight="800")))


@oh("Scenic Rivers Great Blue Heron", "SCENIC RIVERS", "#1f7a70", weight="500", size=14.6)
def heron_teal():
    out = rect(28, 34, 128, 170, "#1f8a7c")
    out += path("M28 204C30 176 46 160 66 156C84 148 88 130 76 114C62 98 62 76 78 66C92 60 106 66 112 76L148 86L110 90C96 88 84 92 86 104C100 122 104 146 92 164C84 180 84 192 86 204Z", "#a9b2bc", stroke="#4a5058", sw=2) + path("M112 76L150 85L112 88Z", "#e8d08a", stroke="#5a4a1c", sw=1.4) + path("M60 62C76 58 96 62 108 72C92 72 78 70 60 62ZM56 74C70 72 80 74 90 78C76 82 66 80 56 74Z", "#1f242c") + path("M82 66C94 62 104 68 110 76L96 78Z", "#eef0f2") + circle(100, 74, 3, "#f0d03c", stroke=INK, sw=1.2)
    return out + "".join(pen(p, "#6a727c", 2) for p in ("40,200 52,176 70,164", "54,202 64,184 80,172", "82,120 92,142 84,158")) + path("M34 190C44 170 60 164 74 166L48 204H30Z", "#7a848e")


@oh("Scenic Rivers Fish", "SCENIC RIVERS", "#1f7ab8", weight="800", size=14.6)
def trout():
    out = circle(98, 78, 46, "#f8f0a0") + path("M30 190C60 150 120 128 160 110V166C130 196 70 214 30 190Z", "#4aa0d8", opacity=.75) + path("M24 72C60 56 110 62 158 58L150 70C110 70 70 74 28 84Z", "#7ab84a", opacity=.8)
    out += path("M118 66C134 66 142 76 140 88C146 92 144 100 134 102C122 106 112 122 104 140C94 162 78 176 62 184L70 208L48 196L30 202C36 184 44 176 50 168C56 140 66 104 90 80C100 70 108 66 118 66Z", "#4a7a4c", stroke="#23381c", sw=2.4, join="round") + path("M134 102C122 106 112 122 104 140C94 162 78 176 62 184C82 158 94 132 106 110C114 100 124 98 134 102Z", "#e88a2c") + path("M88 82L64 74L72 100ZM108 132L128 146L104 148ZM70 172L82 194L64 184Z", "#d86a2c", stroke="#23381c", sw=1.6)
    return out + circle(124, 80, 4, "#f0d85a", stroke=INK, sw=1.6) + circle(124, 80, 1.8, INK) + pen("140,88 128,92", INK, 2) + "".join(circle(x, y, 2.4, c) for x, y, c in ((104, 86, "#f0d86a"), (94, 96, "#f0d86a"), (100, 104, "#d8403c"), (84, 108, "#f0d86a"), (90, 118, "#d8403c"), (76, 124, "#f0d86a"), (82, 134, "#d8403c"), (68, 142, "#f0d86a"), (74, 152, "#d8403c"), (60, 160, "#f0d86a"))) + "".join(circle(x, y, r, "#a8d8f0") for x, y, r in ((124, 156, 4), (136, 144, 3), (112, 170, 3), (142, 160, 2.4)))


oh("Smokey Bear", "More Trees, Healthy Forests", "#1e6c5c", family=CONDENSED, weight="700", size=13)(still(into("".join(tx_service.ranger_bear()), (8.6, 41, 76, 112.4), (24, 20, 152, 174), True) + cap("Only You", 28, 150, 206, 32, INK, weight="900")))


def wild_ohio(k):
    """The Division of Wildlife's bottom line: "Wild" in script, "Ohio" in heavy type."""
    return lab(127, 141, "Wild", 21, "#a81c24", 36, SCRIPT, "800") + lab(171, 141, "Ohio", 19, "#c8202c", 46, "'Arial Black',Arial,sans-serif", "900")


oh("Sportsmen's White-tailed Deer", None, extra=wild_ohio)(still(into(motifs.whitetail("#a88a64", "#3a2c20", "#c8a468", "#f6efe2"), (1, 0, 65, 88), (18, 24, 150, 204))))
oh("Sportsmen's Wild Turkey", None, extra=wild_ohio)(still(into(motifs.strutter("#3a3a3c", "#1c1c20", "#a83a24", "#d8b87a", "#7a9cc8", "#d8303c"), (-2.5, 1.4, 68.5, 75), (14, 42, 166, 194), True) + "".join(pen(f"{x},206 {x + 4},{190 - x % 7} {x + 2},182", "#8a8a5a", 2) for x in range(28, 160, 11))))


@oh("Sportsmen's Smallmouth Bass", "Fish Ohio", "#b81c24", family="'Arial Black',Arial,sans-serif", weight="900", size=17)
def smallmouth(k):
    g_, dk, bl = "#7a8a4a", "#3a4422", "#e8e2c4"
    out = path("M172 86C150 58 108 52 78 66C54 76 40 96 40 120L42 164L26 190L48 184L62 198L62 164C64 140 76 124 94 116C122 116 152 112 168 100L160 94Z", g_, stroke=dk, sw=2.6, join="round") + path("M168 100C152 112 122 116 94 116C76 124 64 140 62 164L54 162C54 136 66 114 88 104C116 104 142 104 160 94Z", bl)
    out += path("M112 58C96 44 74 50 62 60L56 82L78 66ZM52 92L34 88L42 112Z", "#e8904a", stroke=dk, sw=2) + path("M100 116L92 138L110 118ZM66 132L82 146L70 128ZM128 96L112 110L120 92Z", "#e8904a", stroke=dk, sw=1.8)
    return out + circle(148, 78, 5, "#d8502c", stroke=INK, sw=2) + circle(148, 78, 2, INK) + pen("172,88 156,90 146,96", dk, 2.4) + pen("134,64 126,80 130,98", dk, 2.4) + "".join(path(f"M{x} {y}l4 18l6 -16z", "#5a6a34") for x, y in ((112, 64), (98, 68), (84, 74), (70, 84), (58, 98), (48, 118), (46, 140)))


oh("Stan Hywet Hall and Gardens", "STAN HYWET HALL & GARDENS", "#26503c", size=9)(still(
    cap("STAN", 52, 126, 46, 27, "#1f5a3c", weight="800") + cap("HYWET", 38, 140, 72, 27, "#1f5a3c", weight="800") + rect(28, 82, 60, 122, "#a89e90") + rect(88, 82, 62, 122, "#1f5a3c") + path("M28 134L50 112L58 118V104H64V122L88 98V176C66 176 46 186 28 204Z", WHITE) + path("M46 146L60 132L74 146V172H46Z", "#a89e90") + path("M28 204C60 176 110 168 150 178C130 196 96 200 70 190C96 188 120 184 134 180C100 178 60 186 40 204Z", WHITE) + path("M88 98L96 106L102 96L108 110L116 104L118 120L128 126L122 140L134 150H88Z", WHITE)))
oh("Summit Metro Parks", "WE'RE YOUR BACK YARD", INK, family=CONDENSED, weight="800", size=12.4)(still(
    arc_text("SUMMIT METRO PARKS", 69, 0, 17, "#26282c", span=132, family=SANS, weight="800", cx=96, cy=118) + arc_text("SINCE 1921", 74, 180, 17, "#26282c", span=62, family=SANS, weight="800", inside=True, cx=96, cy=116) + circle(96, 118, 58, "#7a9a2c") + g(path("M0 44L-3 24L-22 28L-18 20L-42 2L-34 -2L-38 -20L-26 -16L-22 -24L-12 -12L-14 -36L-6 -32L0 -48L6 -32L14 -36L12 -12L22 -24L26 -16L38 -20L34 -2L42 2L18 20L22 28L3 24Z", "#f0a82c"), 98, 118, .98, rotate=14) + "".join(pen(p, "#c87a14", 1.4) for p in ("98,140 104,80", "98,136 70,112", "100,136 132,118"))))
oh("Terrace Park", "TERRACE PARK", "#1f5a3c", family=CONDENSED, weight="700")(still(
    circle(92, 113, 73, "#1f5a3c") + circle(92, 113, 68, "none", stroke=WHITE, sw=2.4) + path("M126 90L134 96C138 100 134 106 126 106L118 110C124 116 128 122 124 128L112 124C118 136 120 146 116 154L124 158H88C62 160 54 140 60 122C64 110 60 104 54 104C46 106 46 92 52 82C60 66 82 66 88 82C92 96 82 104 84 116C90 100 100 92 108 90L112 80L118 84L120 78Z", WHITE) + circle(122, 95, 2, "#1f5a3c")))


@oh("The Leader in Flight", "THE LEADER IN FLIGHT", "#c8242c", family=OLDSERIF, weight="800", size=10.4)
def leader_in_flight():
    b = "#2f62a8"
    out = path("M86 28C92 34 96 46 96 58V104L108 128V146H100L96 138H76L72 146H64V128L76 104V58C76 46 80 34 86 28Z", WHITE, stroke=b, sw=3, join="round") + path("M96 88L124 134L122 142H108ZM76 88L48 134L50 142H64Z", WHITE, stroke=b, sw=3, join="round") + path("M82 50H90M76 66H96M76 84H96M86 66V136M80 104V136M92 104V136", "none", stroke=b, sw=1.8) + path("M78 142H94L92 156H80Z", "#d8303c")
    fly = "".join(path(d, "#e4eefa", stroke=b, sw=2) for d in ("M26 158L140 164L142 176L28 170Z", "M30 188L142 194L144 206L32 202Z")) + "".join(path(f"M{x} {162 + (x - 26) * .05}V{198 + (x - 26) * .05}", "none", stroke=b, sw=1.8) for x in (36, 52, 68, 84, 100, 116, 132)) + "".join(path(f"M{x} 164L{x + 16} 198M{x + 16} 166L{x} 198", "none", stroke=b, sw=1) for x in (36, 68, 100)) + path("M70 178L104 180L102 188L68 186Z", b) + path("M28 176L12 172M28 184L12 188M10 168V192", "none", stroke=b, sw=2)
    return out + fly


oh("Trees4Ohio", "Trees4ohio.org", "#d8303c", weight="800", family="'Trebuchet MS','Lucida Grande',sans-serif", size=14.6)(still(g(flora.tree(118, 146, ("#3f7a3c", "#5a9a4c", "#2f5f30", "#7ab060"), "#6a4a30", 5, 170, 8), 87, 208)))


oh("Westerville Parks Foundation", "WESTERVILLE", "#2a4a40", family=OLDSERIF, weight="500", size=15)(still(cap("W", 34, 150, 212, 172, "#1f5a4c", weight="900") + g(cap("Westerville", 0, 136, 0, 46, "#1f5a4c", BRUSH, "700"), 22, 78, rotate=-3)))
