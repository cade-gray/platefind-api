"""Ohio college and university plates and professional team plates. Marks are plain
letters in the school's or team's colours and generic mascots from varsity.py and
mascots.py."""

import mascots
import nj_orgs
import sports
import varsity
from clubs import SLABF, blob, circle, g, lab, oval, path, pen, rect, star
from insignia import arc_text
from kit import CONDENSED, OLDSERIF, SANS, SERIF
from oh import INK, WHITE, cap, into, mark, oh, still

FUT = "Futura,'Avenir Next','Century Gothic',sans-serif"
EXT = "'Helvetica Neue Extended','Arial Black','Helvetica Neue',Arial,sans-serif"


def block_o(x0, y0, x1, y1, w, c="#c4203c", edge="#8f9499", ink=WHITE, sw=5):
    """A block O with cut corners and an inner line, for Ohio State's two plates."""
    def oct_(a, b, c_, d, k):
        return f"M{a + k} {b}H{c_ - k}L{c_} {b + k}V{d - k}L{c_ - k} {d}H{a + k}L{a} {d - k}V{b + k}Z"
    k = (x1 - x0) * .2
    hole = oct_(x0 + w, y0 + w, x1 - w, y1 - w, k * .42)
    out = path(oct_(x0, y0, x1, y1, k), WHITE, stroke=edge, sw=sw * .6, join="round") + path(oct_(x0 + sw, y0 + sw, x1 - sw, y1 - sw, k * .9), c)
    return out + path(oct_(x0 + w - sw, y0 + w - sw, x1 - w + sw, y1 - w + sw, k * .5), WHITE) + path(hole, "#eef2fa", stroke=edge, sw=sw * .5)


oh("Ohio State University", "OHIO STATE", size=14)(still(block_o(20, 28, 157, 212, 46)))


@oh("Ohio State University Spirit Mark", "OHIO STATE", size=14)
def spirit_mark():
    out = block_o(48, 40, 150, 197, 36)
    return out + mark("OHIO", 18, 92, 160, 82, INK, WHITE, 9) + mark("STATE", 92, 180, 144, 74, INK, WHITE, 9)


@oh("University of Cincinnati", "UNIVERSITY of CINCINNATI", family=OLDSERIF, style="italic", weight="800")
def cincinnati():
    c = "M118 88C104 76 72 78 54 104C34 132 26 168 46 182C62 192 88 186 104 170L98 158C84 170 70 172 64 162C58 150 66 124 80 106C90 94 100 96 98 108L96 116L114 112Z"
    claw = "".join(path(d, INK) for d in ("M44 72C46 56 60 52 64 60C68 68 60 82 48 82C44 80 43 76 44 72ZM58 54L70 38L66 56Z", "M68 62C70 46 84 42 88 50C92 60 84 74 72 74C68 72 67 66 68 62ZM84 44L98 28L91 48Z", "M94 58C96 42 108 38 112 46C116 56 108 70 98 70C94 68 93 62 94 58ZM109 40L122 26L115 46Z", "M118 64C120 48 128 46 132 52C136 62 130 74 122 76C118 74 117 68 118 64ZM128 46L140 34L134 52Z"))
    return path(c, INK) + claw + path("M34 191H88L80 215H26Z", "#e0122c")


@oh("Ohio University", "OHIO UNIVERSITY", family=OLDSERIF, weight="800")
def ohio_u():
    gr, tan = "#0c5a3c", "#c8a06a"
    out = mark("OHIO", 24, 172, 142, 108, gr, "#0a3a28", 5)
    face = path("M46 112L52 92L74 104C88 98 106 98 120 104L142 92L148 112C154 128 146 146 132 158C122 172 72 172 62 158C48 146 40 128 46 112Z", tan, stroke=INK, sw=3)
    face += path("M54 108L58 100L70 110ZM140 108L136 100L124 110Z", "#3a2a1a") + path("M66 124L88 132L84 138C76 138 70 132 66 124ZM128 124L106 132L110 138C118 138 124 132 128 124Z", INK) + path("M88 118C94 114 100 114 106 118L104 136L108 146H86L90 136Z", "#e8d0a8") + path("M88 142H106L97 150Z", INK)
    face += path("M80 152H114L110 172C104 178 90 178 84 172Z", INK) + path("M83 153L87 164L91 153ZM103 153L107 164L111 153ZM88 175L92 167L96 174ZM98 174L102 167L106 175Z", WHITE) + path("M90 164H104V172H90Z", "#c8303a")
    face += "".join(pen(p, INK, 2) for p in ("84,148 60,146 36,154", "84,152 62,154 40,168", "110,148 134,146 158,154", "110,152 132,154 154,168", "62,112 78,120", "132,112 116,120", "97,104 97,114"))
    return out + face


oh("Miami University Block M", "MIAMI UNIVERSITY", family=OLDSERIF, weight="700")(still(
    varsity.word("M", 25, 48, 120, 98, "#cc2233", INK, s=27, ew=5) + mark("MIAMI", 22, 158, 187, 46, INK, WHITE, 3)))


@oh("Chillicothe Paints", "PAINTS BASEBALL", family=SLABF, weight="800")
def paints():
    nv = "#1d2a56"
    out = path("M52 126C54 92 74 68 104 60L112 48L118 60C136 64 148 76 160 92C166 102 160 112 148 110L132 104C130 120 134 130 140 140L60 170Z", WHITE, stroke=nv, sw=5, join="round")
    out += "".join(path(d, c) for d, c in (("M100 60C76 66 56 88 50 118L38 110C44 82 70 60 100 60Z", nv), ("M62 80L40 78L58 90Z", "#e8c82c"), ("M52 94L30 98L52 104Z", "#d8303c"), ("M80 66L62 60L72 76Z", "#3a78c8")))
    out += path("M120 76L134 78L126 84Z", nv) + circle(154, 98, 2.6, nv) + pen("132,104 144,108", nv, 2) + pen("104,72 98,96 104,118", nv, 2)
    return out + g(mark("PAINTS", 0, 130, 46, 58, WHITE, nv, 13, style="italic"), 34, 134, rotate=-9)


oh("Dayton Dragons", "DAYTON DRAGONS", weight="800")(still(
    path("M70 152C52 146 40 122 46 96C50 74 62 60 78 54L58 48L84 42L74 26L98 38L98 22L112 40L130 34L124 48C138 52 150 60 158 72L166 74L162 86L150 90L128 92L124 98L152 98L150 106C142 114 130 116 120 112C108 122 108 140 124 152Z", "#1f8a3c", stroke=INK, sw=3, join="round")
    + "".join(path(d, "#0c4a20") for d in ("M58 60L34 56L50 72L30 78L46 86L28 98L46 102L34 118L52 118L54 86L66 66Z", "M78 54L98 60L88 68Z", "M84 104C76 120 78 138 90 152H76C62 136 66 116 84 104Z")) + path("M106 58L128 62L114 70Z", "#f0d83c", stroke=INK, sw=1.8) + circle(119, 64, 2.2, INK) + path("M112 92L150 90L128 92L124 98L152 98", "none", stroke=INK, sw=2)
    + path("M130 92L133 99L137 92ZM143 91L146 98L149 91ZM136 104L139 98L142 104Z", WHITE) + circle(153, 76, 2.2, INK) + path("M92 88L108 92L98 104Z", "#0c4a20")
    + path("M22 136C54 146 116 146 166 134L160 170C140 182 70 186 32 172Z", INK) + mark("DRAGONS", 30, 160, 168, 34, WHITE, "#1f7a3c", 5)))


@oh("Toledo Mud Hens", "TOLEDO MUD HENS", "#1d2c5a", family=CONDENSED, weight="800")
def mud_hens():
    nv, gd, r = "#1d2c5a", "#e8a83a", "#c8303c"
    bird = path("M58 86C56 62 74 46 96 48C120 48 134 62 134 82L118 98H66Z", nv, stroke=gd, sw=3) + path("M62 64C66 44 118 40 130 62L150 70L126 74C104 64 82 64 62 64Z", r, stroke=nv, sw=2.4) + path("M100 78L152 84L126 96L96 94Z", gd, stroke=nv, sw=2.4) + path("M100 88L142 87", "none", stroke=nv, sw=2) + oval(9, 8, WHITE, 92, 76, stroke=nv, sw=2) + circle(95, 77, 3.4, INK) + pen("80,66 100,68", INK, 4) + path("M40 92L54 60L62 62L58 94Z", "#b8763a", stroke=nv, sw=2)
    return bird + path("M18 100C62 84 132 84 176 100L166 158C150 156 140 166 97 176C54 166 44 156 28 158Z", nv, stroke=gd, sw=5, join="round") + cap("TOLEDO", 66, 128, 108, 12, gd) + mark("MUD HENS", 32, 162, 146, 42, WHITE, r, 4, "'Arial Narrow',Impact,sans-serif")


oh("University of Alabama", "THE UNIVERSITY OF ALABAMA", "#4a4a4e", family=SERIF, weight="500", size=10.6)(still(
    rect(20, 46, 150, 152, "#8a8c92") + rect(26, 52, 138, 140, "#d8dade") + rect(31, 57, 128, 130, "#a01c36") + mark("A", 42, 142, 172, 130, WHITE, WHITE, 1, "Snell Roundhand,'Brush Script MT',cursive", "900") + pen("46,150 60,142 92,140 132,144", WHITE, 7)))
oh("University of Notre Dame", "NOTRE DAME", "#1d2f5c", family=SLABF, weight="700")(still(g(nj_orgs.notre_dame("#1d2f5c"), 88, 124, 2.02)))
oh("West Virginia University", "Let's Go Mountaineers!", "#5a6a7c", family=SERIF, style="italic", weight="700", size=12.4)(still(
    path("M22 48H66V66H58L74 98L92 66H86V48H112V66L128 98L142 66H134V48H166V66H158L128 128H142V146H134L104 184L74 146H66V128H80L36 66H22ZM92 128L104 150L118 128L104 98Z", "#1d3f70") + path("M88 128H98V146H92ZM112 128H122L114 146H110Z", "#1d3f70")))


# ------------------------------------------------------------------ colleges and universities

@oh("Ashland University", "ASHLAND UNIVERSITY", "#4a2f8c", family=OLDSERIF, weight="700", size=12.4)
def ashland():
    p, gd, gr = "#4a2f8c", "#d8c05a", "#1f6a3c"
    out = circle(100, 115, 79, p, stroke=gd, sw=3) + circle(100, 115, 58, "#fbfbf6", stroke=gd, sw=2) + arc_text("ASHLAND UNIVERSITY", 63, 0, 18, "#efe4b0", span=206, family=OLDSERIF, weight="800", cx=100, cy=115) + arc_text("ASHLAND, OHIO", 63, 180, 15, "#efe4b0", span=104, family=OLDSERIF, weight="800", inside=True, cx=100, cy=115)
    out += path("M100 62L112 88H106L116 104H84L94 88H88Z", gr) + path("M97 104H103V168H97ZM84 172L97 160H103L116 172Z", "#5a4a24") + path("M56 100C70 96 86 98 100 104C114 98 130 96 144 100V140C130 136 114 138 100 144C86 138 70 136 56 140Z", p, stroke=gd, sw=2) + path("M97 104H103V142H97ZM86 116H114V122H86Z", WHITE)
    return out + cap("18", 66, 84, 128, 18, gd, OLDSERIF) + cap("78", 116, 134, 128, 18, gd, OLDSERIF) + "".join(path(f"M{x} 92C{x - 8} 82 {x} 74 {x + 2} 66C{x + 10} 76 {x + 8} 86 {x} 92Z", "#d8443c") for x in (72, 128)) + "".join(blob(f"{x},150 {x + 8},148 {x + 14},154 {x + 8},162 {x - 2},158", gd) for x in (72, 116))


oh("Bowling Green State University", "Bowling Green State University", "#5a2a1c", family=CONDENSED, weight="800", size=13)(still(
    into(mascots.falcon_mark("#e8682c", "#4a2014", "#e8682c"), (0, .5, 78.8, 62), (88, 46, 164, 124), True) + mark("B", 22, 88, 128, 112, "#5a2a1c", "#e8682c", 14) + mark("G", 50, 112, 182, 96, "#5a2a1c", "#e8682c", 14) + mark("B", 22, 88, 128, 112, "#5a2a1c", WHITE, 7) + mark("G", 50, 112, 182, 96, "#5a2a1c", WHITE, 7)))
oh("Capital University", "CAPITAL UNIVERSITY", "#4a3a94", family=CONDENSED, weight="700")(still(
    g("".join(path("M130 20L86 28C40 36 8 66 6 100C6 130 40 140 78 126L108 114L112 94C82 110 58 110 52 94C50 78 66 62 92 56L124 50Z", c, stroke=e, sw=w, join="round") for c, e, w in (("#4a2f9c", "#4a2f9c", 14), (WHITE, WHITE, 8), ("#a8aab0", "#a8aab0", 1))), 22, 42)
    + path("M116 96L122 112L176 70L130 118L172 100L134 126L160 126L122 138L112 152L108 136L88 142L102 124L90 112L108 114Z", "#4a2f9c", stroke=WHITE, sw=3, join="round")))
oh("Case Western Reserve University", "CASE WESTERN RESERVE", "#1f3f7c", family=OLDSERIF, weight="600", x=(84, 216), base=133.8, size=10.2, second=("UNIVERSITY", 112, 188, 141.2, 7))(still(
    rect(22, 55, 156, 155, "#1d3f7c") + "".join(g(path(f"M-6.4 -24L0 {-r}L6.4 -24Z", WHITE), 100, 172, rotate=a) for a, r in ((-76, 64), (-57, 76), (-38, 84), (-19, 90), (0, 88), (19, 90), (38, 84), (57, 76), (76, 64))) + path("M56 162C70 136 130 136 144 162C120 154 80 154 56 162Z", WHITE)))


@oh("Central State University", "CENTRAL STATE UNIVERSITY", "#5a2a1c", family=CONDENSED, weight="700", size=13)
def central_state():
    y, dk = "#f0a82c", "#4a1c14"
    out = path("M34 112C30 76 40 62 64 62C86 46 104 40 122 52C142 58 148 74 142 88C120 78 96 84 74 96L46 112Z", dk, stroke=INK, sw=2) + path("M42 78C62 62 100 56 132 72L128 86C100 76 70 82 46 98Z", y) + g(cap("CENTRAL STATE", 0, 84, 0, 13, dk, weight="900"), 46, 92, rotate=-14)
    out += path("M58 106C80 92 112 84 132 92L140 112L150 128L142 134L144 150L134 168L108 176L84 160L62 164L48 188L40 204L36 176L44 150Z", y, stroke=dk, sw=3, join="round")
    out += path("M106 112C114 106 128 106 134 112L128 118L110 118ZM118 138C128 132 144 134 152 142C142 146 128 148 116 146ZM112 152C122 156 136 156 142 152L134 176L118 180L108 168Z", dk) + path("M66 104C72 122 74 142 70 158L56 160C52 140 54 120 66 104ZM82 156L108 176L98 190L78 176Z", dk) + circle(72, 160, 7, "none", stroke=y, sw=3)
    return out + path("M44 184C52 176 64 178 70 186L54 200L36 208Z", "#d8303c")


oh("Heidelberg University", "Heidelberg University", INK, family=OLDSERIF, weight="600", size=13)(still(path("M20 58C36 52 50 58 66 52C82 46 98 58 96 74C92 96 80 124 76 148C74 164 80 176 96 184L88 194C70 188 52 190 36 200C28 194 24 190 22 186C40 180 48 168 52 150C58 124 70 96 70 80C70 70 60 70 50 72C38 74 28 68 20 58ZM76 112C96 92 128 86 138 100C148 118 132 146 132 166C132 178 142 182 152 176L156 184C146 200 122 204 112 192C100 172 120 138 116 118C112 106 92 114 76 130Z", "#e8682c")))
oh("Kent State University", "YOU BELONG HERE!", "#1d3a6c", weight="900", style="italic", size=11.4)(still(
    path("M30 96C28 66 56 50 88 56C66 58 52 72 56 92L44 108C38 108 32 104 30 96Z", "#d8a83c", stroke="#1d3a6c", sw=3) + path("M96 56C130 46 166 58 176 88L172 108L158 96L162 116L146 104L132 108C136 92 128 72 96 56Z", "#d8a83c", stroke="#1d3a6c", sw=3) + path("M144 82L156 82L150 88Z", "#1d3a6c")
    + mark("K", 56, 130, 128, 76, "#1d4a8c", WHITE, 7, SLABF, style="italic") + cap("KENT STATE", 22, 176, 162, 27, "#1d3a6c", weight="900", style="italic")))
oh("Miami University RedHawk", "MIAMI UNIVERSITY", "#c8303c", family=OLDSERIF, weight="600", size=13.6)(still(
    path("M28 116C26 84 46 58 82 56C116 54 146 74 162 110L166 142H60C62 128 58 120 48 122L34 134C28 130 28 122 28 116Z", "#c8202c", stroke=INK, sw=4, join="round") + path("M28 116C34 98 50 92 66 96C60 104 54 110 48 122L34 134C28 130 26 124 28 116Z", "#e8a83c", stroke=INK, sw=3) + path("M68 82L94 86L80 96Z", WHITE, stroke=INK, sw=2.4) + circle(82, 88, 3, INK) + path("M62 74C78 66 96 70 104 84L70 80Z", INK) + "".join(pen(p, INK, 4) for p in ("112,72 124,96 122,124", "132,82 144,104 142,128", "96,104 104,120 102,134"))
    + mark("MIAMI", 28, 166, 172, 46, WHITE, INK, 8) + cap("RedHawks", 30, 164, 194, 26, "#c8202c", "'Marker Felt','Comic Sans MS',cursive", "900", style="italic")))
oh("Ohio Northern University", "OHIO NORTHERN", "#c8783c", family=OLDSERIF, weight="500", size=14.6, x=(80, 218))(still(
    path("M44 132C42 104 56 86 80 82L88 74L98 80C120 76 144 84 152 100L176 112L178 126L160 138L132 150H60Z", WHITE, stroke=INK, sw=3, join="round") + circle(174, 114, 4, INK) + path("M136 98L148 100L140 106Z", INK) + pen("178,128 160,126 150,132", INK, 2.4) + path("M112 92C108 86 114 80 120 84", "none", stroke=INK, sw=2.4) + "".join(pen(p, "#8a8c90", 2) for p in ("70,94 60,112 60,130", "88,90 82,110 86,128", "118,104 112,124"))
    + "".join(mark(c, a, b, y, 60, "#e8702c", "#5a2414", 6) for c, a, b, y in (("O", 28, 76, 160), ("N", 72, 116, 172), ("U", 112, 156, 184)))))
oh("Ohio University Marching 110", "MARCHING 110", "#1f6a4c", weight="900", size=12, x=(80, 220))(still(
    "".join(g(circle(0, -66, 7, "#1f5a44"), 94, 120, rotate=a) for a in range(0, 360, 30)) + circle(94, 120, 66, "#1f5a44", stroke=INK, sw=2) + circle(94, 120, 44, WHITE, stroke=INK, sw=2) + arc_text("OHIO UNIVERSITY", 50, 0, 13, WHITE, span=140, family=SANS, weight="800", cx=94, cy=120) + arc_text("MARCHING BAND", 50, 180, 13, WHITE, span=130, family=SANS, weight="800", inside=True, cx=94, cy=120)
    + path("M56 100L64 90L136 138L128 148Z", WHITE, stroke="#1f5a44", sw=3) + g(cap("OHIO", -32, 32, 8, 23, "#1f5a44", weight="900"), 96, 119, rotate=33) + arc_text("THE MOST EXCITING BAND IN THE LAND", 80, 0, 10, "#1f5a44", span=128, family=SANS, weight="700", cx=94, cy=120)))
oh("Otterbein University", "OTTERBEIN UNIVERSITY", INK, family=OLDSERIF, weight="500", size=11.6)(still(
    circle(92, 134, 58, "none", stroke="#d84428", sw=14) + path("M72 66H112V84H72ZM68 190H116V204H68Z", "#fafbfd") + path("M92 42L102 104L98 100V120L84 124L88 100Z", INK) + path("M64 124L82 108L80 130C78 156 74 180 66 202C68 176 70 150 64 124Z", INK) + path("M92 130L106 116C122 120 126 134 122 158V200L108 192V158C108 142 104 138 92 142Z", INK)))


def script_ohio(fill, edge, x0=0, w=144):
    """The word Ohio in one looping monoline."""
    d = "M34 8C14 8 4 22 4 38C4 54 16 64 32 62C52 60 58 44 54 28C50 14 40 8 30 14C24 20 28 28 38 28C52 30 62 24 68 6V62M68 44C72 32 88 32 88 44V62C96 62 102 54 102 46V34M102 46V58C104 64 110 62 114 56C112 40 122 32 132 34C144 38 144 58 132 62C120 62 114 54 116 46C120 40 134 42 146 38"
    return "".join(path(d, "none", stroke=c, sw=s, cap="round", join="round") for c, s in ((edge, 15), (WHITE, 11), (fill, 7.4))) + circle(102, 20, 6, WHITE, stroke=edge, sw=2) + circle(102, 20, 3.6, fill)


oh("Ohio State University Marching Band", "TBDBITL", "#c8203c", family=SLABF, weight="800", size=17)(still(
    circle(128, 72, 34, "#e4eaf2", stroke="#5a6470", sw=5) + circle(128, 72, 20, "#a8bcd4") + circle(128, 72, 9, WHITE, stroke="#5a6470", sw=2) + path("M84 88L104 82L132 118L120 134L98 120Z", "#26303c", stroke=INK, sw=2) + path("M72 56L84 46L104 92L92 100Z", "#26303c", stroke=INK, sw=2) + path("M66 58L78 44L84 52L74 66Z", WHITE, stroke=INK, sw=2) + circle(110, 80, 9, "#e8b890", stroke=INK, sw=1.6) + path("M100 74H120V66H102Z", "#c8203c", stroke=INK, sw=1.4)
    + path("M20 110L84 104L88 122L24 128Z", "#c8203c", stroke=INK, sw=2) + cap("SCRIPT", 28, 80, 121, 13, WHITE, weight="900") + g(script_ohio(INK, INK), 24, 134, .84)))
oh("Ohio State University Brutus Buckeye", "GO BUCKEYES", "#c8203c", weight="800", size=14)(still(
    path("M36 96C36 60 60 44 92 44C126 44 148 60 148 96L156 104C130 92 54 92 28 104Z", "#8a9098", stroke=INK, sw=4, join="round") + path("M26 100C54 86 130 86 160 100L156 112C130 100 54 100 30 112Z", "#c8203c", stroke=INK, sw=3) + mark("O", 82, 102, 78, 30, "#c8203c", WHITE, 4)
    + path("M36 108C54 98 130 98 150 108C162 124 158 154 140 170C118 186 66 186 46 170C28 154 24 124 36 108Z", "#8a5234", stroke=INK, sw=4) + path("M54 120C70 108 116 108 132 120C146 140 136 164 116 172C100 178 84 178 70 172C50 164 40 140 54 120Z", "#e8c49a") + "".join(oval(9, 11, WHITE, x, 130, stroke=INK, sw=2.4) + circle(x + 1, 132, 5, INK) for x in (76, 110)) + pen("62,116 76,112 86,120", INK, 4) + pen("124,116 110,112 100,120", INK, 4) + path("M68 150C84 158 104 158 120 150C116 170 72 170 68 150Z", WHITE, stroke=INK, sw=2.6) + pen("90,138 94,144 98,138", "#8a5234", 2.4)))
oh("Ohio State University Script Ohio", "How firm thy friendship", "#c8203c", family=OLDSERIF, style="italic", weight="700", size=11)(still(g(script_ohio("#d8344c", "#c8203c"), 14, 76, .98)))


@oh("Tiffin University", None, extra=lambda k: lab(84, 141.4, "TU", 12, "#1f5a3c", 14, SLABF, "900") + lab(156, 141.4, "TIFFIN UNIVERSITY", 13, "#3a3e40", 126, OLDSERIF, "500"))
def tiffin():
    gr, gd = "#2a6a44", "#e0b84c"
    out = path("M94 90H164V150C164 174 128 186 116 194C104 186 70 176 66 150Z", WHITE, stroke="#1f4a34", sw=4)
    out += path("M112 150C90 142 84 116 100 98C80 104 66 110 58 118L40 114L36 100L52 88L70 78L82 60L96 66L112 40L112 62L134 60L124 76L150 88L134 96L152 112L134 114L148 132L128 134L136 150Z", gr, stroke="#143a26", sw=3, join="round") + path("M36 100L52 94L64 102L44 108L40 114Z", gd) + path("M92 78L78 82L88 88Z", gd, stroke=INK, sw=1.4) + "".join(path(d, "#143a26") for d in ("M112 80C100 100 100 124 114 146C108 120 112 100 124 86Z",)) + path("M62 106L68 118L72 106ZM76 102L80 112L86 100Z", WHITE)
    out += path("M100 98C88 116 92 140 112 150L100 150C84 138 82 116 100 98Z", gd)
    return out + path("M18 136L168 140L176 170C140 164 116 168 104 180C84 166 50 162 14 166Z", INK) + mark("DRAGONS", 26, 166, 166, 32, WHITE, "#1f5a3c", 4)


oh("University of Akron Seal", "The University of Akron", "#1f3f8c", weight="800", size=12.4)(still(
    "".join(g(circle(0, -56, 8, "#2a5ab0"), 82, 116, rotate=a) for a in range(0, 360, 18)) + circle(82, 116, 57, "#2a5ab0") + circle(82, 116, 53, WHITE) + circle(82, 116, 36, "#eef2fa", stroke="#2a5ab0", sw=2) + arc_text("UNIVERSITY OF AKRON", 40, 0, 13, "#2a5ab0", span=222, family=SANS, weight="800", cx=82, cy=116) + arc_text("1870", 40, 180, 13, "#2a5ab0", span=48, family=SANS, weight="800", inside=True, cx=82, cy=116)
    + path("M60 92L104 138M104 92L60 138", "none", stroke="#d8b03c", sw=5) + path("M66 98H98V120C98 132 88 138 82 142C76 138 66 132 66 120Z", "#d8b03c", stroke="#2a5ab0", sw=2) + path("M80 100H84V136H80ZM68 112H96V116H68Z", "#2a5ab0") + "".join(star(x, y, 5, "#d8b03c") for x, y in ((82, 90), (56, 116), (108, 116)))))
oh("University of Akron Zips", "The University of Akron", "#1d2a4c", weight="800", size=12.4)(still(mark("A", 26, 172, 160, 112, "#1d2f5c", "#c8a85a", 7, SLABF, style="italic") + mark("A", 26, 172, 160, 112, "#1d2f5c", WHITE, 3, SLABF, style="italic")))
oh("University of Dayton", "THE UNIVERSITY of DAYTON", "#d8203c", size=11.6, weight="600")(still(
    "".join(path(f"M{16 + i * 8} {82 + i * 15}H94V{93 + i * 15}H{24 + i * 8}Z", "#e0203c") for i in range(5)) + path("M84 82H144C164 82 174 96 172 118L168 154C166 172 154 180 138 180H88L92 154H80V130H94V110H88ZM118 104L112 156H128C136 156 138 152 139 146L142 114C142 106 138 104 134 104Z", "#e0203c", stroke=WHITE, sw=3) + path("M70 128H150V134H70Z", WHITE)))
oh("University of Findlay", "UNIVERSITY OF FINDLAY", "#4a4c50", weight="400", size=10.4)(still(
    mark("U", 22, 80, 142, 100, "#e8882c", INK, 3) + mark("F", 94, 160, 142, 100, "#e8882c", INK, 3) + path("M86 72H98L118 164H108L104 148H82L78 164H66Z", INK) + "".join(path(d, "none", stroke="#f4f4f4", sw=2) for d in ("M88 78L100 92L84 106L104 120L80 134L108 148", "M96 78L84 92L100 106L80 120L104 134L78 148")) + rect(82, 66, 20, 7, INK)))
oh("University of Mount Union", "UNIVERSITY OF MOUNT UNION", "#6a3fa0", family=OLDSERIF, weight="700", size=8.6, x=(84, 216))(still(
    mark("M", 24, 178, 180, 188, "#6a2f9c", INK, 12) + mark("M", 24, 178, 180, 188, "#6a2f9c", WHITE, 7) + rect(24, 88, 156, 40, WHITE, stroke=INK, sw=3) + cap("RAIDERS", 40, 164, 120, 38, "#6a2f9c", CONDENSED, "900", style="italic") + rect(40, 122, 124, 2.4, "#6a2f9c")))
SH = "M26 60C46 62 66 56 82 44C98 56 118 62 146 60C152 104 140 156 84 194C30 156 20 104 26 60Z"
oh("University of Toledo", "The University of Toledo", "#1f4a9c", family=CONDENSED, weight="800", size=12.6)(still(path(SH, "#1f4a9c") + g(path(SH, "none", stroke="#d8c85a", sw=3), 6.8, 9, .92, .92) + cap("U", 48, 82, 128, 58, "#e8d84c", OLDSERIF, "600") + cap("T", 82, 120, 140, 58, "#e8d84c", OLDSERIF, "600") + path("M84 150L78 162C84 160 84 160 90 162ZM76 160C80 156 82 162 84 168C86 162 88 156 92 160C92 166 86 168 84 172C82 168 76 166 76 160Z", "#e8d84c")))
oh("University of Toledo Rockets", "The University of Toledo", "#1d2f5c", family=CONDENSED, weight="800", size=12.6)(still(
    path("M154 68C132 68 104 78 84 94L54 100L74 104L62 118L88 112L94 124L108 104C128 96 146 84 154 68Z", "#1d3f7c", stroke=INK, sw=2, join="round") + path("M154 68C144 70 134 74 126 78L134 86C144 80 150 74 154 68Z", "#e8d83c") + pen("80,98 118,84", WHITE, 3) + g(mark("TOLEDO", 0, 150, 0, 58, "#f0d82c", "#1d3f7c", 6, "'Arial Narrow',Impact,sans-serif", style="italic"), 22, 164, rotate=-7)))
oh("Wilmington College", "Wilmington College", "#2a5a4c", family=FUT, weight="600", size=14)(still(
    path("M92 26C100 40 98 66 88 84L114 60C120 74 112 96 98 108L128 90C132 104 122 122 106 130L132 122C134 136 122 146 108 150C96 160 102 176 116 174C126 172 132 168 138 162V194C120 210 84 204 66 180C46 152 46 112 60 82C68 60 80 42 92 26Z", "#7ac030", stroke="#1f4a34", sw=4, join="round") + "".join(pen(p, "#1f4a34", 4) for p in ("88,84 78,98 70,116", "98,108 84,122 76,136", "106,130 94,140 86,152"))))
oh("Wittenberg University", "WITTENBERG", "#c8302c", family=OLDSERIF, weight="700", size=16)(still(path("M22 78H156V186H78C64 186 58 178 58 166V94H30Z", "#d8382c") + path("M76 92V160C76 170 80 174 88 174V92ZM108 92V174H124V92Z", "#fbfcfe")))


@oh("Wright State University", "WRIGHT STATE UNIVERSITY", INK, family=CONDENSED, weight="900", size=12.6)
def wright_state():
    gr, gd = "#1f5a3c", "#c8a85a"
    out = path("M68 142C62 122 66 100 80 88L76 62L92 76L102 60L108 80C120 84 128 92 132 100L142 104L140 114L122 120L114 118C110 128 112 136 118 144Z", gd, stroke=INK, sw=3, join="round") + path("M104 90L114 94L106 98ZM136 104L142 106L140 112L134 110Z", INK) + path("M92 96C100 104 104 114 102 128C96 134 90 138 88 144H76C72 122 78 106 92 96Z", WHITE) + path("M50 148C46 128 54 112 68 104L66 144Z", gr) + pen("122,118 132,112", INK, 2)
    return out + g(mark("WRIGHT", 0, 74, 0, 36, WHITE, INK, 7, SLABF), 14, 166, rotate=-4) + g(mark("STATE", 0, 60, 0, 32, WHITE, INK, 7, SLABF), 90, 162, rotate=2) + path("M16 176C60 164 110 164 154 170L150 176C110 170 60 172 20 184Z", gr)


oh("Xavier University", "XAVIER UNIVERSITY", "#2f5aa8", weight="400", size=15)(still(path("M24 60H70L92 98L112 60H158V72H148L108 118L148 162H160V174H114L90 136L66 174H22V162H34L76 118L38 72H24Z", "#1f4a9c", stroke="#8a98b8", sw=2) + "".join(path(d, "none", stroke="#8aa8d8", sw=2) for d in ("M80 62L92 82L102 62Z", "M80 172L90 152L102 172Z"))))
oh("Youngstown State University", "YOUNGSTOWN STATE", "#d8202c", weight="600", size=14)(still(varsity.word("Y", 24, 74, 136, 84, "#d8202c", WHITE, s=27, ew=4, edge2=INK, ew2=4)))


@oh("Youngstown State University Pete the Penguin", "YOUNGSTOWN STATE", "#d8202c", weight="600", size=14)
def penguin():
    out = path("M54 74C44 92 34 120 30 160L42 158C40 176 46 190 58 198H116C134 180 136 150 124 122C118 104 112 90 112 76Z", INK) + path("M66 92C54 116 50 160 62 192C80 200 104 198 114 190C126 164 118 126 102 100Z", WHITE) + path("M54 72C52 54 66 46 82 46C100 46 112 56 112 72C110 90 100 98 86 98C68 98 56 88 54 72Z", INK) + path("M74 74C72 62 82 58 88 66C94 60 104 62 104 72C100 86 80 88 74 74Z", WHITE) + circle(86, 72, 2.8, INK) + circle(96, 71, 2.8, INK) + path("M88 80L114 92L94 102Z", "#f0b02c", stroke=INK, sw=1.6)
    out += path("M52 66C54 48 72 38 92 40C108 42 116 54 114 66C94 56 74 56 52 66Z", WHITE, stroke=INK, sw=2) + path("M56 52C64 42 104 40 110 54C94 48 72 46 56 52Z", "#d8202c") + circle(92, 34, 10, "#d8202c", stroke=INK, sw=2) + path("M84 132L98 120L112 136L108 160H84Z", "#d8202c", stroke=INK, sw=2) + rect(82, 140, 26, 26, WHITE, stroke="#8a8c90", sw=1.6)
    return out + path("M48 200C44 210 72 210 76 200ZM94 200C92 210 122 210 124 198Z", "#f0b02c", stroke=INK, sw=2) + path("M64 106C70 130 60 154 46 164C42 144 50 120 64 106Z", INK)


# ------------------------------------------------------------------ professional teams

def _stripes(k):
    return "".join(path(f"M{x} 131.6L{x + 4.6} 131.6L{x + 9} 141L{x + 6} 141Z", INK) for x in (75, 81, 87)) + "".join(path(f"M{x + 9} 131.6L{x + 4.4} 131.6L{x} 141L{x + 3} 141Z", INK) for x in (204, 210, 216))


oh("Cincinnati Bengals", "WHO DEY!", INK, weight="900", x=(104, 198), base=141, size=13, extra=_stripes)(still(
    path("M42 68H142C162 68 174 78 172 94C170 104 166 110 158 114C168 118 172 126 172 138C172 158 158 168 138 168H36L46 144L52 118L46 92Z", "#e8542c") + path("M132 88H146C150 96 146 104 138 106H128ZM128 124H144C152 130 150 144 142 148H126Z", "#fbfcfe") + "".join(path(d, "#141a24") for d in ("M52 66H76C84 96 82 134 68 170H60C70 130 66 96 52 66Z", "M86 68H128C116 80 104 82 100 100C116 100 122 98 130 92C128 110 118 116 100 116C98 140 104 152 120 168H96C82 150 80 100 86 68Z", "M36 66L46 92L40 94Z"))))
oh("Cleveland Cavaliers", "CLEVELAND CAVALIERS", "#6a2438", family=CONDENSED, weight="800", size=12.6)(still(
    "".join(path("M144 58L160 62L148 104H128C130 88 116 84 98 98C74 116 66 142 82 148C96 152 112 142 124 128L142 130C122 162 86 182 54 172C22 160 34 116 72 84C96 64 120 56 134 62Z", c, stroke=c, sw=w, join="round") for c, w in (("#c8a86a", 12), ("#7a2440", 1)))))
oh("Columbus Blue Jackets", "COLUMBUS BLUE JACKETS", "#1d3464", family=CONDENSED, weight="700", size=13)(still(
    path("M20 130C10 98 40 76 84 78L98 56L108 76L166 74L150 98C156 130 126 150 84 152L48 174L58 148C36 146 24 140 20 130Z", "#1d3464", stroke="#8a98a8", sw=3, join="round") + path("M28 122C24 100 50 90 88 94C62 98 50 108 56 122C70 140 116 134 140 108C134 138 98 150 66 144C44 142 32 134 28 122Z", "#d8303c") + path("M36 114C40 104 56 98 74 98C58 104 52 112 56 124C44 124 38 122 36 114Z", WHITE) + star(100, 98, 33, WHITE, stroke="#1d3464", sw=2.4) + "".join(star(x, y, 4, WHITE) for x, y in ((138, 86), (142, 98), (132, 112), (118, 124)))
    + path("M58 148L48 174L82 150ZM118 142L140 168L130 134Z", "#1d3464")))
oh("Cincinnati Reds", "REDS ON RADIO", "#d8202c", family="'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900", style="italic", size=14, x=(86, 214))(still(
    path("M16 114C50 60 110 48 150 78C184 102 180 140 148 156C108 180 50 166 16 114Z", "#d8202c") + path("M26 114C56 70 108 58 144 86C174 106 170 134 144 148C106 168 56 156 26 114Z", WHITE) + path("M40 114C64 80 106 70 138 90L150 82V148L136 138C104 158 66 146 40 114Z", "#d8202c") + rect(64, 98, 98, 36, WHITE, 3) + cap("REDS", 68, 158, 131, 40, "#d8202c", OLDSERIF, "900")))
oh("Cleveland Guardians", "CLEVELAND GUARDIANS", "#c8243c", family=CONDENSED, weight="800", size=13)(still(
    "".join(path("M56 34L104 28L112 20H122L138 34V78L112 86L106 64L82 66L78 82V150L86 162L104 160L112 142L140 146L136 186L118 200L66 196L36 174L46 152V66L36 44Z", c, stroke=e, sw=w, join="round") for c, e, w in (("#1d2f5c", "#1d2f5c", 9), ("#e0243c", "#e0243c", 1)))))
oh("Columbus Crew", "COLUMBUS CREW", "#26282c", family=CONDENSED, weight="700", size=14)(still(
    path("M48 46H146L130 188L98 172L66 188Z", "#f0e02c") + path("M54 52H140L125 178L98 164L71 178Z", INK) + path("M74 62H122L118 98H102L104 78H92L88 140H98L100 122H114L110 150L98 158L80 152L70 138Z", WHITE) + cap("96", 108, 120, 150, 10, WHITE) + cap("COLUMBUS", 52, 142, 38, 20, INK, "'Avenir Next',Arial,sans-serif", "600") + cap("CREW", 72, 122, 206, 20, INK, "'Avenir Next',Arial,sans-serif", "600")))
oh("Cleveland Browns", "CLEVELAND BROWNS", "#4a2414", family=SLABF, weight="800", size=14)(still(into(sports.football_helmet("#e8481c", "#d8dade", INK), (1.7, .7, 69.4, 52.8), (22, 60, 164, 172))))
oh("Columbus Clippers", "COLUMBUS CLIPPERS", "#1d3a6c", family=OLDSERIF, weight="800", size=12)(still(
    "".join(path("M176 56C132 56 88 82 70 122C62 146 76 164 104 162L160 132L156 120C130 134 108 140 104 126C104 104 130 86 160 82Z", c, stroke="#2f5a94", sw=w, join="round") for c, w in (("#2f5a94", 8), (WHITE, 2))) + path("M22 146L84 138L76 160H32Z", WHITE, stroke="#2f5a94", sw=2.4) + "".join(path(f"M{x} {y}C{x + w} {y + 4} {x + w + 2} {y + h - 6} {x + w - 2} {y + h}L{x - 6} {y + h + 2}Z", WHITE, stroke="#2f5a94", sw=2) for x, y, w, h in ((44, 112, 14, 30), (62, 98, 18, 42), (46, 98, 10, 12), (64, 84, 12, 14))) + path("M18 162C34 156 44 166 58 162S80 158 90 162", "none", stroke="#2f5a94", sw=2.4)))


@oh("FC Cincinnati", "ALL FOR CINCY", "#1f3a7c", family=CONDENSED, weight="800", size=14)
def fc_cincinnati():
    b, o = "#23408c", "#e8582c"
    sh = "M34 62C58 60 82 54 100 46C118 54 142 58 166 62L168 128L98 194L30 158Z"
    return path(sh, WHITE, stroke=b, sw=5, join="round") + path("M40 68C60 66 82 60 100 52C112 58 124 60 134 62L38 116Z", b) + path("M36 152L162 76L163 126L98 187Z", o) + cap("FC", 52, 82, 90, 24, WHITE, weight="900") + g(cap("CINCINNATI", 0, 134, 0, 28, b, CONDENSED, "900"), 42, 142, rotate=-31) + path("M92 160C90 148 100 140 112 140L118 128L124 138L134 134L128 146C136 152 132 164 120 166L114 176L110 166L98 172Z", WHITE)
