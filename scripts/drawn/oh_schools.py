"""Ohio high school and school district plates. Each is the school's letters and a
generic mascot in its colours; repeated faces come from varsity.py and mascots.py."""

import mascots
import varsity
from clubs import SLABF, blob, circle, g, lab, oval, path, pen, rect, ring, star
from insignia import arc_text
from kit import BRUSH, CONDENSED, OLDSERIF, SANS, SERIF
from oh import INK, WHITE, cap, into, mark, oh, state, still

FUT = "Futura,'Avenir Next','Century Gothic',sans-serif"


@oh("Archbishop Moeller High School", "CRUSADERS", family="'Avenir Next Condensed','Helvetica Neue',Arial,sans-serif", weight="800")
def moeller():
    n, y = "#13294b", "#f2d22c"
    sh = "M40 60C60 58 78 52 92 44C106 52 124 58 144 60V110C144 140 120 156 92 170C64 156 40 140 40 110Z"
    return rect(23, 20, 142, 187, n) + path(sh, y) + g(path(sh, n), 10.2, 11.4, .889, .889) + varsity.word("M", 62, 82, 62, 50, y, s=15)


@oh("Blanchester Wildcats", "BLANCHESTER WILDCATS")
def blanchester():
    n = "#1d3a72"
    out = oval(76, 60, WHITE, 97, 115, stroke=n, sw=3) + oval(70, 54, n, 97, 115)
    out += path("M54 160C36 140 36 106 58 90L56 78L74 84C96 72 122 76 138 92L152 104L146 116L126 112L138 126L146 122L142 136L124 142C112 140 100 146 94 160C80 168 64 168 54 160Z", WHITE)
    out += path("M60 152C50 134 52 112 68 100C84 90 104 88 118 96L100 100C84 104 72 118 70 136C68 146 66 152 60 152Z", n) + path("M112 104L128 104L120 110ZM126 114L136 126L128 132L112 124Z", n) + path("M126 114L130 121L133 116ZM124 130L128 125L132 130Z", WHITE) + pen("60,96 66,108", n, 3) + pen("92,150 98,128 112,124", n, 3)
    return out


@oh("Brecksville-Broadview Heights City Schools", "WHERE FINE EDUCATION IS A HERITAGE", family=SANS, weight="900", size=9.4)
def brecksville():
    out = g(ring("BRECKSVILLE-BROADVIEW HTS", "", 71, 50, "#f0e02c", "#cc2230", INK, sw=4, size=16, spans=(216, None), family=CONDENSED, weight="800"), 94, 113)
    return out + into(mascots.hornet_strike("#f0e02c"), (-6, -4, 60, 74), (62, 82, 128, 146))


oh("Canton Bulldogs", "CANTON McKINLEY BULLDOGS", family=SLABF, weight="800")(still(
    path("M40 78C56 56 88 50 112 56L142 70C152 84 146 96 134 98L126 122C104 134 76 132 62 118L48 124C34 118 30 94 40 78Z", "#cc2230", stroke=INK, sw=3)
    + path("M34 90C20 96 18 110 30 118L44 114M66 122C46 134 34 150 40 164L56 158L70 140ZM96 130C96 146 104 152 118 148L132 138L140 122L126 112Z", WHITE, stroke=INK, sw=3, join="round")
    + path("M40 164C30 172 28 188 36 196L56 200L54 190L46 188L60 172L58 158ZM134 100C146 110 142 128 132 136L144 140L150 120L146 98Z", WHITE, stroke=INK, sw=3, join="round")
    + into(varsity.bulldog_face(dark=INK), (-48, -40, 48, 46), (70, 14, 148, 82)) + mark("MCK", 60, 120, 116, 30, WHITE, INK, 3)))


@oh("Chagrin Falls Exempted Village Schools", "WE ARE CHAGRIN", family="Futura,'Avenir Next','Century Gothic',sans-serif", weight="500")
def chagrin():
    o = "#e8702c"
    return  into(mascots.tiger_crouch(o), (0, 0, 62, 58), (26, 88, 160, 204), True) + mark("C", 106, 138, 84, 52, o, INK, 3) + mark("F", 126, 156, 104, 52, o, INK, 3)


@oh("Chardon High School Football", "HILLTOPPERS", family=SLABF, weight="900")
def chardon():
    r = "#cc2230"
    leaf_ = path("M0 -14L4 -6L12 -8L8 2L12 6L4 7L0 16L-4 7L-12 6L-8 2L-12 -8L-4 -6Z", INK, stroke=WHITE, sw=1)
    out = g(leaf_, 36, 82, 1.2, rotate=-20) + g(leaf_, 156, 82, 1.2, rotate=20) + lab(97, 96, "Chardon", 34, r, 84, BRUSH, "800", rotate=-6, stroke=INK, sw=.8) + cap("FOOTBALL", 62, 130, 110, 11, INK, SLABF, "900")
    out += "".join(state(x, 137, 34, INK, 32) + state(x, 136, 15, r, 14) for x in (54, 94, 134))
    return out + cap("STATE CHAMPS", 26, 172, 192, 32, INK, "'Arial Narrow',Impact,sans-serif", "900")


@oh("Saint Ignatius High School", "SAINT IGNATIUS", family=OLDSERIF, weight="700", base=138.6, second=("HIGH SCHOOL", 134, 166, 144.4, 5, "#1d4a7c"))
def ignatius():
    b, y = "#1d4a7c", "#ecc02c"
    sh = "M94 46C110 58 130 62 146 60V122C146 160 124 182 94 196C64 182 42 160 42 122V60C58 62 78 58 94 46Z"
    out = path(sh, y, stroke=b, sw=5) + path("M44 62C60 64 78 60 94 48V112H44Z", b) + "".join(path(f"M{x} 62L{x + 14} 62L{x - 26} 112H{x - 40}Z", b) for x in (134, 160)) + ""
    out += cap("AM", 56, 84, 76, 15, WHITE, OLDSERIF) + cap("DG", 56, 84, 91, 15, WHITE, OLDSERIF)
    out += path("M22 116C54 92 134 92 166 116L160 140C134 120 54 120 28 140Z", WHITE, stroke=b, sw=4, join="round")
    out += "".join(lab(94 + (i - 6.5) * 9.4, 122 - (1 - ((i - 6.5) / 7) ** 2) * 14, ch, 13, b, None, OLDSERIF, "800", rotate=(i - 6.5) * 3.2) for i, ch in enumerate("SAINT IGNATIUS"))
    lion = path("M0 0C4 -10 14 -12 16 -20L22 -22L24 -14L20 -8L26 -2L24 12L18 12V4L10 4L8 12H2Z", b)
    return out + g(lion, 60, 160) + g(lion, 128, 160, -1, 1) + path("M86 148H102L98 164H90ZM84 146C82 138 106 138 104 146Z", b) + path("M94 176L88 184H100Z", b)


def pair_mark(a, b, box_a, box_b, fill, edge, s=13, edge2=None):
    """Two varsity letters overlapping."""
    return varsity.word(b, *box_b, fill, edge, s=s, ew=2.4, edge2=edge2, ew2=2) + varsity.word(a, *box_a, fill, edge, s=s, ew=2.4, edge2=edge2, ew2=2)


oh("Cuyahoga Heights Schools", "CUYAHOGA HEIGHTS SCHOOLS", family=SLABF, weight="900")(still(pair_mark("C", "H", (32, 46, 70, 102), (74, 86, 64, 98), "#a81c2a", WHITE, 21, INK)))
oh("Cuyahoga Valley Career Center", "CUYAHOGA VALLEY", family=FUT, weight="500", base=134, size=8, x=(101, 199), second=("CAREER CENTER", 102, 198, 142.6, 9.6))(still(
    path("M20 126L92 48L130 86L106 110V142L130 166L92 204Z", "#8c2436") + path("M106 128H168L132 164L128 148Z", "#8a9094")))
oh("Dublin City Schools", "DUBLIN SCHOOLS", weight="800", family="'Avenir Next','Helvetica Neue',Arial,sans-serif")(still(
    path("M28 46H86C132 46 170 76 170 120C170 166 132 196 84 196H60C44 196 28 184 28 160Z", "#1f7a5a") + "".join(g(path("M0 0C-6 -14 -30 -20 -28 -38C-26 -48 -8 -48 0 -36C8 -48 26 -48 28 -38C30 -20 6 -14 0 0Z", WHITE), 98, 118, rotate=a) for a in (0, 118, 240)) + path("M98 118C88 140 66 156 34 164L30 152C58 148 82 136 98 118Z", WHITE)))
oh("Elder High School", "ELDER HIGH SCHOOL", family=SLABF, weight="800")(still(into(varsity.cat_profile("#6a3f9c", "#6a3f9c", WHITE), (-50, -46.8, 50, 48), (18, 56, 162, 186))))
oh("Gilmour Academy", "Educating the Mind. Empowering the Heart.", family=SERIF, weight="500", size=8.4)(still(
    path("M94 36A57 57 0 0 0 94 150V104H78V88H94ZM94 36", "#2f5f94") + circle(96, 93, 57, "#2f5f94") + path("M66 60A38 38 0 0 0 82 126V96H70V84H94V146H88V136A46 46 0 0 1 60 58Z", WHITE) + path("M100 36H108V84H122V60A40 40 0 0 0 108 52V44A50 50 0 0 1 134 66V130L122 140V98H108V148H100Z", WHITE)
    + cap("GILMOUR", 34, 154, 178, 26, INK, FUT, "500") + cap("ACADEMY", 34, 154, 204, 26, INK, FUT, "500")))


@oh("Harrison Central Huskies", "HUSKIES", family=SLABF, weight="900")
def harrison():
    b = "#2438b8"
    c = path("M166 82C140 58 90 62 78 104C66 146 92 186 136 186C150 186 160 182 168 176V148C150 164 122 166 108 146C96 126 104 98 126 92C142 88 156 96 166 108Z", b, stroke=WHITE, sw=4) + path("M166 82C140 58 90 62 78 104C66 146 92 186 136 186C150 186 160 182 168 176V148C150 164 122 166 108 146C96 126 104 98 126 92C142 88 156 96 166 108Z", "none", stroke=INK, sw=2)
    return c + varsity.word("H", 30, 54, 96, 148, INK, WHITE, s=25, ew=3, edge2=INK, ew2=2) + path("M108 92C106 104 104 128 108 146L122 160C104 142 102 108 122 92Z", b)


@oh("Hudson City Schools", "Dedicated to Excellence in Education", family=FUT, weight="600", size=9.4)
def hudson():
    b = "#2f4a94"
    out = "".join(star(x, y, 13, b) for x, y in ((62, 48), (110, 46), (32, 66), (134, 66), (24, 112), (158, 112)))
    out += path("M46 142H140L128 160H60Z", b) + "".join(path(f"M{x} {y}C{x + w} {y - 2} {x + w + 6} {y + h * .6} {x + w} {y + h}C{x + w * .5} {y + h - 6} {x + 4} {y + h - 4} {x - 4} {y + h}C{x + 4} {y + h * .6} {x + 3} {y + 6} {x} {y}Z", b) for x, y, w, h in ((60, 98, 22, 34), (62, 78, 16, 16), (88, 88, 26, 42), (90, 68, 18, 16), (118, 98, 18, 32)))
    return out + pen("56,138 40,132 30,120", b, 3) + "".join(path(f"M{x} 166C{x + 10} 160 {x + 16} 172 {x + 30} 166", "none", stroke=b, sw=2.4) for x in (44, 78, 112)) + lab(96, 184, "Hudson City Schools", 13, b, 114, SANS, "500", style="italic")


oh("Independence Local Schools", "INDEPENDENCE SCHOOLS", weight="700", family=CONDENSED)(still(
    path("M74 76H116V92H106V158H116V172H74V158H84V92H74Z", "#f0dc3c", stroke="#4a7ab8", sw=2) + cap("PR", 28, 80, 140, 52, "#4a8ac8", SLABF, "900") + cap("DE", 108, 162, 140, 52, "#4a8ac8", SLABF, "900") + cap("INDEPENDENCE SCHOOLS", 14, 176, 148, 9.6, "#4a7ab8", CONDENSED, "700")))
oh("Jackson Local Schools", "JACKSON POLAR BEARS", family=SLABF, weight="800")(still(
    circle(96, 120, 68, WHITE, stroke="#5a3a8c", sw=6) + circle(96, 120, 60, "#5a3a8c") + path("M52 146C40 128 40 104 52 90C50 80 62 74 70 80C88 72 112 76 122 90C132 96 134 112 128 122L132 138C126 152 116 160 106 168C86 174 64 166 52 146Z", WHITE) + "".join(blob(p, "#5a3a8c") for p in ("80,106 90,102 88,112", "110,106 118,106 114,114", "96,130 108,124 118,132 108,142", "96,150 110,146 114,154 104,162"))
    + "".join(pen(p, "#8a72b0", 2) for p in ("60,92 66,100", "64,116 60,136 70,156", "76,128 82,146", "88,84 92,92", "106,142 106,150"))))


@oh("Jesup W. Scott High School", "TOLEDO SCOTT", family=SANS, weight="900")
def scott():
    m = "#8c1c24"
    out = circle(96, 126, 66, m, stroke=INK, sw=2) + circle(96, 126, 47, "#d8d4d2", stroke=WHITE, sw=2) + arc_text("ONCE A BULLDOG ALWAYS A BULLDOG", 51, 180, 12, WHITE, span=230, family=SANS, weight="800", inside=True, cx=96, cy=126)
    out += into(varsity.bulldog_face("#a8a4a4", "#6a6668", INK), (-48, -40, 48, 46), (56, 90, 136, 164))
    return out + path("M22 72C60 44 132 44 170 72L166 108C130 82 62 82 26 108Z", m, stroke=INK, sw=2, join="round") + "".join(lab(96 + (i - 5.5) * 12, 90 - (1 - ((i - 5.5) / 6) ** 2) * 18, ch, 19, WHITE, None, SANS, "900", rotate=(i - 5.5) * 4.4) for i, ch in enumerate("TOLEDO SCOTT"))


oh("St. Edward High School", "ST. EDWARD HIGH SCHOOL", family=OLDSERIF, weight="700", base=138, second=("FAITH · EXCELLENCE · RELATIONSHIPS · SERVANT LEADERSHIP", 78, 222, 143.8, 4))(still(
    oval(69, 44, WHITE, 90, 121, stroke="#1f6a3c", sw=2) + oval(67, 42, "#f0d02c", 90, 121) + oval(64, 39, "#1f6a3c", 90, 121) + varsity.word("E", 56, 94, 66, 54, WHITE, s=17)))


oh("La Salle High School", "La Salle High School", weight="700")(still(mark("L", 18, 98, 152, 124, "#d8202e", INK, 9, SLABF, style="italic") + mark("L", 18, 98, 152, 124, "#d8202e", WHITE, 4, SLABF, style="italic") + mark("S", 90, 170, 184, 124, "#d8202e", INK, 9, SLABF, style="italic") + mark("S", 90, 170, 184, 124, "#d8202e", WHITE, 4, SLABF, style="italic")))


@oh("Massillon Tigers", "MASSILLON TIGERS", family="Impact,'Arial Narrow',sans-serif", weight="800")
def massillon():
    o = "#e86a24"
    out = path("M48 116C28 106 24 78 40 58L34 52", "none", stroke=INK, sw=12, cap="round") + path("M48 116C28 106 24 78 40 58L34 52", "none", stroke=o, sw=8, cap="round") + "".join(pen(p, INK, 3) for p in ("28,92 38,90", "28,78 38,80", "34,64 42,70"))
    out += path("M60 146C36 150 26 168 32 186L56 182L88 164ZM110 150C130 168 152 172 164 160L156 142L128 132Z", o, stroke=INK, sw=3, join="round") + "".join(pen(p, INK, 4) for p in ("44,152 54,176", "58,146 70,170", "126,140 122,160", "140,138 142,164")) + oval(16, 11, WHITE, 32, 186, stroke=INK, sw=3) + oval(12, 16, WHITE, 164, 146, stroke=INK, sw=3)
    out += path("M54 100C70 90 120 90 134 100C144 120 138 146 124 158C100 166 72 164 58 152C48 134 46 114 54 100Z", INK) + path("M54 104C42 112 36 104 42 92L58 96ZM132 100C150 100 162 112 156 126L136 122Z", o, stroke=INK, sw=2.4) + oval(10, 9, WHITE, 42, 94, stroke=INK, sw=2.4) + oval(10, 9, WHITE, 156, 124, stroke=INK, sw=2.4)
    out += mark("M", 78, 112, 140, 38, o, WHITE, 3)
    return out + into(varsity.tiger_face(o, INK), (-49, -44.5, 49, 49), (62, 36, 142, 108)) + path("M74 58C70 30 118 20 130 48L148 54L128 60C110 52 92 52 74 58Z", o, stroke=INK, sw=3, join="round") + cap("M", 92, 110, 50, 20, INK, SLABF)


oh("North Royalton City Schools", "NORTH ROYALTON CITY SCHOOLS", size=11)(still(mark("N", 28, 118, 104, 88, "#4a2f8c", "#d8b83a", 7, SLABF, style="italic") + mark("R", 60, 162, 186, 98, "#4a2f8c", "#d8b83a", 7, SLABF, style="italic")))
oh("Padua Franciscan High School", "PADUA FRANCISCAN", family=OLDSERIF, weight="800", base=137.6, size=13, second=("HIGH SCHOOL", 128, 172, 143.4, 5.4))(still(
    g(ring("PADUA FRANCISCAN", "HIGH SCHOOL", 74, 54, WHITE, WHITE, "#4a2824", "#4a2824", 5, 16, (170, 96), family=OLDSERIF), 88, 121)
    + path("M54 96H122V132C122 152 104 160 88 168C72 160 54 152 54 132Z", "#4a2824") + path("M60 102H85V126H60ZM91 102H116V126H91ZM60 132H85V158C72 152 60 146 60 132ZM91 132H116C116 146 104 152 91 158Z", WHITE) + path("M66 108H79V120H66ZM97 120L103 106L110 120ZM66 138H80V148H70ZM96 138H110L102 150Z", "#4a2824") + path("M70 92C70 78 78 72 88 70C98 72 106 78 106 92Z", "#4a2824") + path("M85 62H91V88H85ZM80 68H96V73H80Z", "#4a2824")))


oh("Revere Local Schools", "REVERE LOCAL SCHOOLS", "#3a5aa0", weight="800", style="italic", size=10.4)(still(mark("R", 28, 166, 156, 152, "#d8203a", "#2a4a9c", 8, SLABF, style="italic") + mark("R", 28, 166, 156, 152, "#d8203a", WHITE, 3, SLABF, style="italic") + cap("MINUTEMEN", 24, 160, 188, 24, "#2a4a9c", weight="900", style="italic")))
oh("Ross High School", "GO ROSS RAMS!", family="'Helvetica Neue',Arial,sans-serif", weight="800", size=12.6)(still(
    "".join(path("M112 60C84 44 48 58 42 90C38 118 62 134 82 124C98 114 94 92 78 92", "none", stroke=c, sw=w, cap="round") for c, w in (("#6a2434", 36), ("#f0ac2c", 31), ("#6a2434", 17))) + mark("R", 74, 166, 186, 146, "#6a2434", "#6a2434", 15) + mark("R", 74, 166, 186, 146, "#6a2434", "#f0ac2c", 10)))


def horse_flat(c="#f0d83c", dk="#23408c"):
    """A horse's head and streaming mane in two flat colours, facing right; 128 wide, 92 tall."""
    out = path("M2 78C6 50 24 24 54 14L60 0L70 10C88 12 102 24 112 40L126 62C130 72 124 82 114 82L104 78C98 72 88 70 80 66C76 78 68 88 58 92L4 90Z", c, stroke=dk, sw=4, join="round")
    out += "".join(path(d, dk) for d in ("M52 16C30 22 12 44 8 74C18 50 34 32 58 24Z", "M50 32C34 38 22 58 18 84C28 64 40 50 58 42Z", "M50 50C40 58 34 72 32 90C42 78 50 68 58 60Z", "M74 32L88 36L78 42Z")) + circle(118, 68, 2.4, dk)
    return out + pen("124,76 112,72 104,72", dk, 2.4) + pen("82,64 74,56 72,46", dk, 2.4)


oh("Saint Albert the Great", "SAINT ALBERT THE GREAT", family=OLDSERIF, weight="600", size=11.6)(still(g(horse_flat(), 26, 70)))
oh("Solon City Schools", None, extra=lambda k: lab(124, 141.4, "SOLON", 15, "#1f3f94", 52, SANS, "900", style="italic") + lab(176, 141.4, "comets", 15, "#e8a82c", 50, SANS, "700", style="italic"))(still(
    oval(60, 46, "#1f3f94", 106, 112) + path("M22 88C40 74 66 74 86 82C60 80 44 86 38 96C46 118 66 142 92 152C56 144 24 116 22 88Z", "#e8b83a") + path("M20 104C28 130 48 146 70 154C48 144 34 126 30 104Z", "#e8b83a") + mark("S", 80, 142, 152, 108, WHITE, "#1f3f94", 6, SLABF, style="italic")))
oh("St. Charles Preparatory School", "ST. CHARLES, HAIL!", "#e0303c", family=OLDSERIF, weight="600", size=14.6)(still(
    circle(92, 126, 80, "#e0303c") + circle(92, 126, 76, "none", stroke=WHITE, sw=1.6) + circle(92, 126, 52, WHITE) + arc_text("SAINT CHARLES PREPARATORY SCHOOL", 60, 0, 13, WHITE, span=268, family=OLDSERIF, weight="800", cx=92, cy=126) + arc_text("OHIO", 60, 180, 13, WHITE, span=40, family=OLDSERIF, weight="800", inside=True, cx=92, cy=126)
    + path("M52 90H132V132C132 154 112 164 92 170C72 164 52 154 52 132Z", "#e0303c") + rect(89, 90, 6, 78, WHITE) + rect(52, 122, 80, 6, WHITE) + path("M62 106L70 98L78 104L74 114L64 114Z", WHITE) + "".join(rect(x, 102, 3, 12, WHITE) for x in (106, 112, 118)) + path("M69 134H73V150H69ZM64 138H78V142H64Z", WHITE) + path("M106 134H120L118 144H108ZM112 144H114V152H112ZM108 152H118V155H108Z", WHITE)))
oh("St. John's Jesuit High School and Academy", "ST. JOHN'S JESUIT", "#26447c", family=OLDSERIF, weight="600", size=13.4)(still(
    "".join(path(d, "#b89a5a") for d in ("M90 26H98V54H112V62H98V112H90V62H76V54H90Z", "M36 208L54 160H134L152 208Z", "M60 156C58 140 54 124 46 112C60 116 70 124 76 134L78 112L86 130L94 108L102 130L110 112L112 134C118 124 128 116 142 112C134 124 130 140 128 156Z")) + "".join(path(f"M{94 + dx * .6} 160L{94 + dx} 208", "none", stroke="#8a6f34", sw=2) for dx in (-44, -30, -16, 0, 16, 30, 44)) + "".join(path(f"M{40 - i * 0 + (3 - i) * 4} {172 + i * 12}H{148 - (3 - i) * 4}", "none", stroke="#8a6f34", sw=1.6) for i in range(3)) + path("M88 134L94 122L100 134L98 148H90Z", "#fdfaf0")))
oh("St. Xavier High School", "THE LONG BLUE LINE", family=OLDSERIF, weight="700", size=12)(still(
    cap("X", 32, 150, 176, 158, "#2f66ac", OLDSERIF, "900") + mark("ST.", 14, 62, 136, 40, "#2f66ac", WHITE, 7, OLDSERIF, "600") + mark("XAVIER", 64, 184, 136, 40, "#2f66ac", WHITE, 7, OLDSERIF, "600") + cap("Men for Others", 24, 164, 202, 23, "#2f66ac", OLDSERIF, "600")))
oh("Stow-Munroe Falls Schools", "GO BULLDOGS!", "#7a1c30", family=SLABF, weight="800")(still(
    into(varsity.bulldog_face("#e0a86a", "#b87a44", INK, "#8c2438"), (-48, -40, 48, 46), (34, 26, 156, 142)) + "".join(path(f"M{x} {y}l6 -10l6 10z", WHITE, stroke=INK, sw=1.6) for x, y in ((40, 138), (62, 146), (114, 146), (138, 138))) + mark("SMF", 28, 166, 206, 68, "#8c2438", "#b8bcc4", 4)))
oh("Twinsburg City Schools", "TIGER PROUD", "#23308c", family=CONDENSED, weight="800")(still(
    into(varsity.tiger_face("#ffffff", "#2a349c", "#ffffff", "#ffffff"), (-49, -44.5, 49, 49), (24, 48, 160, 184))))
oh("University School", "UNIVERSITY SCHOOL", family=SLABF, weight="500", size=10.4)(still(
    varsity.word("U", 38, 58, 90, 132, "#8c2438", WHITE, s=24, ew=3) + varsity.word("S", 20, 84, 128, 82, INK, WHITE, s=23, ew=3) + rect(42, 64, 22, 24, "#8c2438") + rect(102, 64, 22, 24, "#8c2438")))
oh("Walsh Jesuit High School", "WALSH JESUIT", "#7a2434", family=OLDSERIF, weight="600", size=12.6, x=(74, 226))(still(
    circle(96, 122, 74, WHITE, stroke="#8c2438", sw=2) + arc_text("WALSH JESUIT HIGH SCHOOL", 60, 0, 12, "#8c2438", span=214, family=OLDSERIF, weight="600", cx=96, cy=122) + arc_text("FOUNDED IN 1964", 60, 180, 11, "#8c2438", span=108, family=OLDSERIF, weight="600", inside=True, cx=96, cy=122) + circle(96, 122, 48, WHITE, stroke="#8c2438", sw=7)
    + path("M94 86H98V96H108V100H98V128H94V100H84V96H94Z", "#8c2438") + path("M68 128C74 124 78 130 80 138L82 126H86L88 138L92 130H100L104 138L106 126H110L112 138C114 130 118 124 124 128L114 154H78Z", "#8c2438")))
oh("West Technical High School Alumni", None, extra=lambda k: lab(150, 142, "WesTech Alumni", 14.4, INK, 122, SLABF, "900"))(still(
    "".join(g(path("M-7 0C-10 -24 -8 -46 0 -62C8 -46 10 -24 7 0Z", WHITE, stroke=INK, sw=2.4) + path("M-7 -36C-6 -48 -4 -56 0 -62C4 -56 6 -48 7 -36Z", INK) + path("M-6 -6H6V-22H-6Z", "#d8202c"), 84, 116, 1, 1, rotate=a) for a in (-24, -4, 16, 36, 56, 76, 96, 116)) + "".join(g(path("M-6 0C-8 -14 -6 -30 0 -40C6 -30 8 -14 6 0Z", "#d8202c", stroke=INK, sw=2), 124, 150 + i * 14, 1, 1, rotate=112 + i * 8) for i in range(3))
    + path("M40 92C34 104 30 112 22 124L32 130L30 142L36 150C38 162 46 168 60 164L76 180L104 152L92 100C76 84 54 82 40 92Z", "#f4ece2", stroke=INK, sw=3, join="round") + path("M36 92C52 74 84 78 100 100L94 114C78 94 56 90 40 104Z", "#d8202c", stroke=INK, sw=2.4) + "".join(star(x, y, 4, WHITE) for x, y in ((50, 90), (66, 90), (82, 98))) + circle(74, 126, 9, "#d8202c", stroke=INK, sw=2.4) + circle(74, 126, 4, WHITE) + path("M40 114L52 112L48 118Z", INK) + pen("34,146 48,144", INK, 2.4)))
