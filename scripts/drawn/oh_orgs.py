"""Ohio plates for organizations: fraternities and sororities, lodges, service and
veterans' clubs, unions, professions and hobbies. Emblems that repeat from state
to state come from clubs.py, badges.py, greek.py and motifs.py."""

import badges
import clubs
import greek
import motifs
import tx_causes
from build_plate_svgs import STATE_SHAPES
from clubs import INK, SLABF, blob, both, circle, g, lab, oval, path, pen, pol, rect, ring, spin, star
from insignia import arc_text, egA, pow_mia, wave
from kit import CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF
from oh import WHITE, cap, into, mark, oh, state, still

FUT = "Futura,'Avenir Next','Century Gothic',sans-serif"


@oh("One Nation Under God", "One Nation Under God")
def one_nation():
    x0, y0, w, h = 14, 91, 146, 80
    out = "".join(rect(x0, y0 + i * h / 13, w, h / 13 + .3, "#d8202c" if i % 2 == 0 else WHITE) for i in range(13)) + rect(x0, y0, 60, h * 7 / 13, "#2a5aa8")
    return out + "".join(star(x0 + 6 + c * 9.6 + (4.8 if r % 2 else 0), y0 + 5 + r * 8, 2.8, WHITE) for r in range(5) for c in range(6 - r % 2)) + rect(x0, y0, w, h, "none", stroke="#b9bcc4", sw=1)


@oh("Professional Firefighters", "Ohio Association of Professional Firefighters", family=OLDSERIF, weight="600", size=10)
def iaff():
    r = "#e0202c"
    out = clubs.fire_union(WHITE, INK, r, ("A", "F", "", "I"), r, "", rim=INK, sw=1.1, size=15, family=OLDSERIF, r=15)
    out += circle(0, 0, 15, WHITE, stroke=INK, sw=.9) + circle(0, 0, 11.4, r) + lab(0, 6.6, "F", 19, WHITE, None, OLDSERIF, "800") + arc_text("AFL · CIO", 21, 180, 5, r, span=52, inside=True) + lab(0, 28.6, "CLC", 5, r, None, OLDSERIF)
    return g(out, 88, 122, 2.16)


oh("Alpha Kappa Alpha Sorority", "Alpha Kappa Alpha Sorority Incorporated", family=SCRIPT, weight="500", size=11.6)(still(
    path("M44 72C58 66 74 64 82 60H106C114 64 130 66 144 72C150 96 146 128 128 150C116 162 104 168 94 174C84 168 72 162 60 150C42 128 38 96 44 72Z", "#1f9a52", stroke=INK, sw=2)
    + path("M80 60H108V160L94 172L80 160Z", "#f0a8bc", stroke=INK, sw=2) + "".join(lab(94, y, c, 26, INK, None, OLDSERIF, "800") for c, y in (("A", 92), ("K", 120), ("A", 148)))
    + pen("54,88 64,84 72,92 64,100 56,112 68,118 72,128", WHITE, 4) + pen("134,86 122,84 116,94 126,102 132,112 122,120 116,130", WHITE, 4) + blob("80,58! 76,50 88,46 94,52 100,46 112,50 108,58!", "#d8d8dc", stroke=INK, sw=1.6)
    + path("M22 146C34 154 40 160 48 166C76 190 112 190 140 166C148 160 154 154 166 146L170 160C158 168 152 176 142 184C112 204 76 204 46 184C36 176 30 168 18 160Z", WHITE, stroke="#1f7a46", sw=2, join="round")
    + arc_text("BY CULTURE AND BY MERIT", 66, 180, 9, INK, span=106, inside=True, cx=94, cy=126)))


@oh("Alpha Phi Alpha", "Alpha Phi Alpha", family=OLDSERIF, weight="800")
def alpha(k):
    return into(greek.alpha_crest(k, "#e8c22c", INK, "#c8303a"), (-38.3, -41, 38.3, 43), (24, 40, 146, 212), True)


oh("Amaranth Grand Chapter Order of the Eastern Star", "ORDER OF EASTERN STAR", weight="500", size=11.6)(still(
    into(badges.oes_star(30, cols=("#f6f6f8", "#2a9a4a", "#d8262e", "#2438a0", "#f0dc2c")), (-28.5, -24.3, 28.5, 30), (14, 50, 180, 206))
    + "".join(cap(t, x - w / 2, x + w / 2, y, 12, "#c8202c", weight="700") for t, x, w, y in (("Hope", 94, 28, 66), ("Faith", 30, 28, 110), ("Charity", 156, 40, 110)))))
oh("Amateur Radio", "AMATEUR RADIO", size=16, left=54, x=(82, 214))(lambda: "")
oh("Commodore", "COMMODORE", size=16, left=54, x=(97, 201))(lambda: "")
oh("American Legion", "VETERANS STRENGTHENING AMERICA", weight="800", size=9)(still(g(clubs.american_legion(blue="#2a5a8c", maroon="#d9a82c"), 92, 119, 2.3)))
oh("American Legion Auxiliary", "AMERICAN LEGION AUXILIARY", size=10.6)(still(g(clubs.american_legion("auxiliary", blue="#1f4f94"), 92, 117, 2.45)))


@oh("American Motorcyclist Association", None, extra=lambda k: lab(101, 142, "AMERICAN", 9, "#d8202c", 39, SANS, "700") + lab(147, 142, "MOTORCYCLIST", 9, "#2458a8", 50, SANS, "700") + lab(195, 142, "ASSOCIATION", 9, "#d8202c", 43, SANS, "700"))
def ama():
    r, b = "#d8202c", "#2458a8"
    a = "M0 50L30 0H52V50H38V40H20L14 50ZM26 30H38V12Z"
    out = path(a, b) + g(path("M4 50L18 0H36L38 24L56 0H74L62 50H48L56 20L40 42H30L27 20L18 50Z", r), 50, 0) + g(path(a, b), 104, 0)
    out += "".join(rect(4 + i * 0, 8 + i * 9, 160, 1.4, "#eef2fa", opacity=.5) for i in range(1, 5))
    return g(out, 14, 97) + cap("AMERICAN MOTORCYCLIST ASSOCIATION", 14, 170, 156, 8.4, r, weight="700")


oh("Antioch Shrine Foundation", "SHRINERS", weight="400", size=17.6)(still(
    path("M104 74C120 66 132 74 134 90C132 112 142 128 168 142C176 154 168 174 154 180C126 184 118 160 110 130Z", "#26343c", stroke=INK, sw=1.6)
    + path("M30 72C52 60 104 58 128 66L126 100L118 186C88 194 44 194 22 184Z", "#8c1a22", stroke="#4a0c10", sw=2) + path("M118 186L126 100L132 180Z", "#5a1016") + oval(5, 3, INK, 84, 57) + pen("84,58 104,64 118,84", INK, 3)
    + g(badges.scimitar("#f2dcae", "#d89a4a", "#f4e0b0"), 74, 128, 1.05)))
oh("Boy Scouts of America", "BOY SCOUTS OF AMERICA")(still(into(badges.scout_fleur("#d8303c", "#2a5a9c", WHITE), (-35, -37, 35, 36), (44, 50, 146, 168)) + cap("Prepared. For Life.", 18, 172, 194, 20, "#d8303c", OLDSERIF, "700")))


@oh("Buckeye Corvettes", "Buckeye Corvettes", family=OLDSERIF, style="italic", weight="700")
def corvettes():
    r, b = "#d8402c", "#3a3f9c"
    out = g(ring("BUCKEYE", "CORVETTES", 70, 52, WHITE, WHITE, b, r, 4, 17, (84, 112)), 92, 116)
    flag = "".join(rect(100 + i * 9, 84 + j * 9 - i * 2, 9, 9, b if (i + j) % 2 == 0 else WHITE) for i in range(4) for j in range(4))
    return out + path("M50 88L78 78L90 108L74 122L56 118Z", WHITE, stroke=b, sw=2.4) + state(70, 98, 26, r, 26) + flag + path("M50 124C70 132 82 134 92 144C102 134 116 130 138 122L128 134C112 142 102 148 92 162C82 148 70 142 58 136Z", b) + path("M60 142L92 170L126 140L92 156Z", r) + pen("52,126 92,112 134,124", b, 2.4)


oh("Civil Air Patrol", "CIVIL AIR PATROL", size=15)(still(
    g(ring("UNITED STATES AIR FORCE AUXILIARY", "CIVIL AIR PATROL", 70, 52, "#e9edf0", "#9fb4c0", "#2a4a8c", "#d8b83a", 4, 12, (196, 110), family=OLDSERIF), 89, 113)
    + g(badges.cap_shield("#26468c", "#d8303c", WHITE), 90, 124, 1.5) + g(path("M0 0C10 -10 26 -14 40 -10C34 -2 22 4 12 6L6 14H-6L-12 6C-22 4 -34 -2 -40 -10C-26 -14 -10 -10 0 0Z", "#c9922c", stroke="#5a3a0c", sw=1.4) + circle(0, -5, 5, WHITE, stroke="#5a3a0c", sw=1), 89, 88)))


oh("Disabled American Veterans", "KEEPING OUR PROMISE TO", "#7a7c80", x=(92, 208), base=133.6, size=8.6, weight="500", second=("AMERICA'S VETERANS", 92, 208, 143, 10.4, "#b8c82c"))(still(
    path("M14 80H40C56 80 62 90 62 109C62 128 56 138 40 138H14ZM32 94V124H36C42 124 44 120 44 109C44 98 42 94 36 94Z", "#7a7c80") + path("M66 138L82 80H102L118 138H100L98 128H86L84 138ZM89 114H95L92 100Z", "#7a7c80") + path("M112 80H132L142 114L152 80H172L152 138H132Z", "#b8c82c")
    + cap("KEEPING OUR PROMISE TO", 40, 172, 151, 11, "#7a7c80", weight="500") + cap("AMERICA'S VETERANS", 40, 172, 165, 13, "#b8c82c", weight="700")))
oh("Delta Sigma Theta", "DELTA SIGMA THETA", size=14)(still(into(greek.delta_crest("#d8202e", "#ffffff"), (-30, -42, 30, 43), (30, 30, 156, 214))))


@oh("Eagle Scout", "EAGLE SCOUTS", family=FUT, weight="800", x=(77, 224), size=12.6)
def eagle_scout():
    s_, dk = "#aab0b8", "#3a3e46"
    out = path("M48 40C56 46 66 48 76 44C86 40 104 40 114 44C124 48 134 46 142 40L146 52C136 60 122 62 112 56C102 52 88 52 78 56C68 62 54 60 44 52Z", s_, stroke=dk, sw=2, join="round")
    out += path("M60 58H81V120L60 112Z", "#d8262e") + rect(81, 56, 28, 66, "#f4f4f6") + path("M109 58H130V112L109 120Z", "#23408c") + path("M60 58V112L95 126L130 112V58", "none", stroke=dk, sw=1.6)
    out += circle(95, 130, 5, "none", stroke=dk, sw=2) + path("M95 138C100 138 104 142 104 148C116 140 130 140 140 146C136 156 128 162 120 166C116 178 110 186 104 192L108 206H82L86 192C80 186 74 178 70 166C62 162 54 156 50 146C60 140 74 140 86 148C86 142 90 138 95 138Z", s_, stroke=dk, sw=2, join="round")
    return out + "".join(pen(p, dk, 1.6) for p in ("108,152 126,150", "108,160 122,160", "82,152 64,150", "82,160 68,160", "90,192 88,204", "100,192 102,204", "95,168 95,186")) + circle(98, 146, 1.6, dk) + path("M86 156H104V170L95 178L86 170Z", "#d8dce2", stroke=dk, sw=1.6)


@oh("East Europeans of Ohio", None, INK, extra=lambda k: lab(119, 142, "EAST EUROPEANS", 10.6, INK, 84, SANS, "800") + lab(166.6, 142, "of", 10.6, INK, 9, OLDSERIF, "600", style="italic") + lab(190, 142, "OHIO", 10.6, INK, 34, SANS, "800"))
def embroidery():
    r = "#d84a54"
    dia = lambda x, y, a, b, w: path(f"M{x} {y - b}L{x + a} {y}L{x} {y + b}L{x - a} {y}Z", "none", stroke=r, sw=w)
    out = rect(36, 20, 126, 186, WHITE)
    for y in (66, 112, 158):
        out += dia(99, y, 34, 34, 7) + dia(99, y, 21, 21, 4) + path(f"M99 {y - 10}L109 {y}L99 {y + 10}L89 {y}Z", r)
    for x in (46, 152):
        out += "".join(path(f"M{x} {y - 9}L{x + 8} {y}L{x} {y + 9}L{x - 8} {y}Z", r) + rect(x - 1.6, y - 13, 3.2, 26, r) for y in range(32, 206, 23))
    out += "".join(path(f"M99 {y}L{99 + s * 36} {y + t * 36}", "none", stroke=r, sw=3) for y in (20, 206) for s in (1, -1) for t in ((1,) if y == 20 else (-1,)))
    out += "".join(g(spin(path("M0 0L3 -8L0 -11L-3 -8Z", r), 8), x, y) for x in (68, 130) for y in (90, 136, 30, 196))
    return out + "".join(rect(x, 20, 2.6, 186, r) for x in (57, 138.6))


oh("Eastern Star", "Eastern Star", family=OLDSERIF, weight="800")(still(into(badges.oes_star(30, cols=("#f6f6f8", "#3a8a5a", "#a83a44", "#3a62a8", "#ecdc5a")), (-28.5, -24.3, 28.5, 30), (22, 40, 178, 192))))
oh("Fraternal Order of Police", "FRATERNAL ORDER OF POLICE", family=CONDENSED, weight="700")(still(into(badges.fop_star("#c9a03c", "#1f4f94", WHITE), (-35.2, -37, 35.2, 29.9), (16, 42, 156, 180))))
oh("Fraternal Order of Police Associate Member", "ASSOCIATE MEMBER")(still(
    oval(76, 53, "#23406c", 91, 118, stroke="#a8a03c", sw=3) + oval(50, 32, WHITE, 91, 118, stroke="#a8a03c", sw=2) + into(badges.fop_star("#c9a03c", "#1f4f94", WHITE), (-35.2, -37, 35.2, 29.9), (60, 88, 122, 146))
    + cap("FRATERNAL ORDER OF POLICE", 48, 134, 80, 8, "#d8c85a") + cap("ASSOCIATE MEMBER", 58, 124, 163, 8, "#d8c85a")))
oh("Freemason", "FREEMASON", size=15.6)(still(g(clubs.freemason("#2a7ac0"), 90, 126, 1.9, 2.5)))
oh("Friends of Coal", "COAL KEEPS THE LIGHTS ON")(still(g(clubs.friends_of_coal(), 97, 116, 2.36)))
oh("FFA Agricultural Education", "AGRICULTURAL EDUCATION", family=OLDSERIF, weight="600")(still(into(badges.corn_seal("#e8c82c", "#7a5a10", "#23499c"), (-31.4, -51.7, 31.4, 43.4), (28, 58, 158, 220), True)))
oh("Girl Scouts", "Proud to support Girl Scouts", weight="800")(still(path("M88 42C104 34 126 44 126 66C126 74 124 80 120 86C142 74 162 88 162 110C162 136 134 150 112 140C110 156 100 172 88 184C76 172 68 156 66 140C42 150 14 136 14 110C14 88 34 74 56 86C52 80 50 74 50 66C50 44 72 34 88 42Z", "#12a04c")))


@oh("Sons of the American Revolution", "SONS OF THE AMERICAN REVOLUTION", size=9.4)
def sar():
    r, b = "#d8303c", "#23468c"
    out = path("M24 76C24 60 40 48 58 50C74 52 82 60 84 70L74 66C64 60 48 64 40 78L30 82Z", WHITE, stroke=b, sw=3, join="round") + circle(50, 60, 2, b) + pen("38,72 30,74", b, 2)
    out += "".join(path(f"M{74 + i * 6} {52 + i * 9}C100 {40 + i * 9} 130 {66 + i * 9} 178 {48 + i * 10}L176 {54 + i * 10}C132 {74 + i * 9} 104 {50 + i * 9} {78 + i * 6} {60 + i * 9}Z", r) for i in range(4))
    return out + cap("SAR", 34, 172, 162, 84, b, OLDSERIF, "700") + cap("SONS OF THE AMERICAN REVOLUTION", 34, 174, 174, 8, r, weight="700")


oh("Iota Phi Theta", "IOTA PHI THETA FRATERNITY, INCORPORATED", family=CONDENSED, x=(84, 216), base=137.6, size=6.6, second=("BUILDING A TRADITION, NOT RESTING UPON ONE", 78, 222, 143.6, 6.6))(still(
    path("M94 32C104 40 124 44 146 40C140 56 148 66 156 80C154 92 148 98 150 112C156 140 132 176 98 194C64 176 38 140 44 112C46 98 40 92 38 80C46 66 54 56 48 40C68 44 84 40 94 32Z", "#4a2414", stroke="#e8902c", sw=4, join="round")
    + path("M78 72H118V124C118 134 108 142 98 146C88 142 78 134 78 124Z", "#4a2414", stroke="#e8c03c", sw=3) + "".join(lab(98, y, c, 22, "#e8c03c", None, OLDSERIF, "800") for c, y in (("I", 92), ("Φ", 112), ("Θ", 132))) + path("M64 62V88M56 70H72", "none", stroke=INK, sw=5) + path("M126 62C136 58 142 64 138 74C130 78 122 72 126 62Z", "#4a9a3c") + path("M92 60H104L98 48Z", "#d8303c")
    + "".join(star(x, y, 7, "#e8c03c") for x, y in ((60, 152), (78, 158), (98, 172), (118, 158), (136, 152))) + cap("Founded in 1963", 48, 146, 212, 15, "#4a2414", SLABF, "800")))


@oh("Kappa Alpha Psi", "Kappa Alpha Psi Fraternity, Inc.", family=SLABF, weight="500", x=(74, 224), size=11)
def kappa(k):
    return into(greek.kappa_crest("#c8303c", "#e8dfc0"), (-31.7, -36.6, 31.7, 44.4), (24, 24, 156, 212), True)


oh("Kiwanis", "Kiwanis", family=FUT, weight="800", size=17)(still(g(clubs.kiwanis(blue="#1f3a80", gold="#c9a03c"), 90, 125, 2.7)))
oh("Knights of Columbus", "KNIGHTS OF COLUMBUS")(still(g(clubs.knights_of_columbus(gold="#e8a02c", dk="#23489c"), 95, 118, 2.4)))
oh("Lakeside Chautauqua", "LAKESIDE CHAUTAUQUA", weight="600")(still(
    "".join(path(d, "#4a7894") for d in ("M94 30L98 46H90ZM84 48H104L108 60H80Z", "M58 82L82 62H112L148 82L144 88H44Z")) + path("M48 90H92V126H48ZM98 90H142V126H98Z", "#6a94ac") + "".join(rect(x, 96, 8, 20, WHITE) for x in (54, 66, 78, 104, 116, 128)) + path("M40 130H146L150 138H36Z", "#4a7894") + rect(82, 54, 26, 5, WHITE)
    + cap("Lakeside", 22, 170, 184, 44, "#4a7894", OLDSERIF, "700") + cap("CHAUTAUQUA", 22, 170, 206, 22, "#7a9cb0", OLDSERIF, "500")))


oh("Lions Club", "We Serve", size=17, weight="600")(still(g(clubs.lions(gold="#f0d02c", blue="#23479c"), 91, 118, 2.2, 2.6)))
oh("Loyal Order of Moose", "OHIO MOOSE LODGES", weight="500")(still(
    state(56, 112, 74, "#8c2350", 78) + path("M22 100C30 108 34 108 42 104L52 110L66 108L62 120L50 124L40 134L38 120L26 116Z", WHITE) + pen("24,96 32,104 30,92", WHITE, 3) + pen("44,104 50,92 58,100", WHITE, 3) + cap("OHIO STATE", 92, 160, 98, 10, "#b8a8b0", weight="500") + mark("MOOSE", 80, 178, 123, 30, "#8c2350", WHITE, 3) + cap("ASSOCIATION", 92, 172, 135, 9, "#b8a8b0", weight="500")))
oh("Marine Corps League", "MARINE CORPS LEAGUE", weight="500")(still(into(egA(0, 0, 1), (-68, -46, 55, 70), (28, 56, 162, 188))))
oh("National Council of Negro Women", "National Council of Negro Women, Inc.", "#6a4a9c", weight="500", size=10, x=(81, 218), base=139.6)(still(
    "".join(path(f"M96 {60 - i}C{96 + s * 20} {50 - i * 2} {96 + s * 28} {40 - i * 3} {96 + s * 22} {28 + i * 3}", "none", stroke="#c8b8dc", sw=1.6) for s in (1, -1) for i in range(4)) + cap("NCNW", 21, 158, 104, 42, "#7a4aa8", OLDSERIF, "800") + rect(21, 109, 137, 1.6, "#7a4aa8") + cap("COMMITMENT. UNITY. SELF-RELIANCE.", 21, 158, 119, 8, "#7a4aa8", OLDSERIF, "600")))
oh("NRA Foundation", "The NRA Foundation", weight="800", size=13)(still(
    cap("THE", 16, 42, 122, 20, "#23346c", weight="800") + cap("NRA", 44, 94, 122, 33, "#d8202c", weight="900") + cap("FOUNDATION", 97, 186, 122, 20, "#23346c", weight="800") + rect(16, 127, 170, 11, "#23346c") + cap("TEACH FREEDOM", 54, 148, 135.6, 8, WHITE)))


@oh("Ohio Ancient Order of Hibernians", "Ancient Order of Hibernians", family=SERIF, weight="600", size=12)
def hibernians():
    gd, gr = "#c9a03c", "#1f8a4a"
    out = path("M22 44L88 160", "none", stroke="#6a4a24", sw=4) + path("M138 44L76 160", "none", stroke="#6a4a24", sw=4)
    out += path("M24 48L70 118L62 150L40 158L20 120Z", "#2a4a9c") + "".join(star(x, y, 5, WHITE) for x, y in ((30, 76), (40, 92), (32, 106), (50, 110), (40, 126), (54, 134), (30, 120))) + path("M62 150L70 118L82 138L76 164Z", "#d8303c")
    out += path("M136 48L94 114L104 134L148 66Z", gr) + path("M148 66L104 134L116 150L158 96Z", WHITE) + path("M158 96L116 150L132 160L164 120Z", "#e88a2c")
    out += path("M56 100H108V138C108 152 94 160 82 166C70 160 56 152 56 138Z", "#f4f0e4", stroke=INK, sw=2) + path("M56 100H82V132H56Z", "#8ab4d8") + path("M82 100H108V132H82Z", gr) + path("M92 106C90 116 92 124 100 126L104 108Z", gd) + pen("60,124 68,114 78,124", "#d8a878", 4) + path("M62 146C74 138 90 138 102 146L98 152C88 146 76 146 66 152Z", gd)
    out += path("M58 96C54 74 70 64 82 62C94 64 110 74 106 96Z", gr, stroke=INK, sw=2) + circle(82, 82, 9, gd, stroke=INK, sw=1.4) + "".join(circle(x, y, 7, gr, stroke=INK, sw=1.2) for x, y in ((56, 98), (108, 98), (66, 72), (98, 72)))
    return out + path("M54 168C70 178 94 178 110 168L104 184L92 180L96 200H84V186H78L74 200H66L70 180Z", "#d8303c", stroke=INK, sw=1.4) + path("M60 172L74 180L70 196L64 186Z", "#23408c") + path("M104 172L92 180L96 196L102 186Z", gr)


@oh("Ohio Association of Chiefs of Police", "OACP", "#5a8ac8", size=14)
def oacp():
    b, gd = "#2f6ab8", "#f0b83c"
    out = "".join(g(path("M-3.4 -62L0 -73L3.4 -62Z", gd), 92, 116, rotate=a) for a in range(0, 360, 10)) + circle(92, 116, 62, b, stroke=gd, sw=3) + circle(92, 116, 42, "#8ac0e8", stroke=WHITE, sw=2)
    sc = path("M50 112C62 98 76 104 92 98C108 92 122 100 134 112A42 42 0 0 1 50 118Z", "#8a5a9c") + path("M80 100A12 12 0 0 1 104 98Z", "#f0b03c") + "".join(path(f"M92 98L{92 + dx} {74 + abs(dx) * .4}", "none", stroke="#f8d87a", sw=2) for dx in (-30, -18, -6, 6, 18, 30)) + path("M50 116C70 108 110 108 134 114A42 42 0 0 1 128 138C104 130 78 130 56 138A42 42 0 0 1 50 116Z", "#e0b04c") + path("M56 138C78 130 104 130 128 138A42 42 0 0 1 56 138Z", "#7a9a3c")
    sc += path("M66 146C64 134 70 126 76 122C82 126 88 134 86 146Z", "#a8702c", stroke="#5a3a10", sw=1.4) + path("M94 146L98 124M100 146L101 122M106 146L104 124M112 146L107 126", "none", stroke="#5a3a10", sw=2.4) + rect(94, 134, 18, 4, "#c83c34")
    return out + sc + arc_text("ASSOCIATION OF CHIEFS OF", 47, 0, 14, WHITE, span=226, family=SANS, weight="800", cx=92, cy=116) + arc_text("OHIO ★ POLICE", 47, 180, 14, WHITE, span=98, family=SANS, weight="800", inside=True, cx=92, cy=116)


def ohio_burgee(x, y, w, h):
    """The state's swallowtail flag, w wide and h tall at the hoist."""
    cid = [(0, 0), (w, h * .16), (w * .84, h * .5), (w, h * .84), (0, h)]
    d = "M" + "L".join(f"{x + a:.1f} {y + b:.1f}" for a, b in cid) + "Z"
    out = path(d, WHITE)
    for t0, t1, c in ((0, .2, "#d8303c"), (.4, .6, "#d8303c"), (.8, 1, "#d8303c")):
        a0, a1 = h * (.5 + (t0 - .5)), h * (.5 + (t1 - .5))
        b0, b1 = h * .5 + (a0 - h * .5) * .68, h * .5 + (a1 - h * .5) * .68
        e = w * .84 if t0 == .4 else w
        out += path(f"M{x} {y + a0:.1f}L{x + e:.1f} {y + b0:.1f}L{x + (e if t0 != .4 else e):.1f} {y + b1:.1f}L{x} {y + a1:.1f}Z", c)
    out += path(f"M{x} {y}L{x + w * .56:.1f} {y + h / 2:.1f}L{x} {y + h}Z", "#23408c") + circle(x + w * .2, y + h / 2, h * .2, WHITE) + circle(x + w * .2, y + h / 2, h * .11, "#d8303c")
    return out + "".join(star(x + w * a, y + h * b, h * .045, WHITE) for a, b in ((.06, .18), (.06, .82), (.12, .24), (.12, .76), (.34, .44), (.34, .56), (.4, .5), (.05, .34), (.05, .66)))


@oh("Ohio Battleflag", "IN GOD WE TRUST", family=OLDSERIF, weight="500")
def battleflag():
    return rect(45, 22, 6, 190, "#8a9098") + circle(48, 20, 5, "#c9ccd2") + wave(52, 34, 76, 62, .08, .2, .9, "#d8303c", WHITE, "#2a4a94", .44, True, .16) + g(ohio_burgee(0, 0, 78, 60), 52, 108, rotate=5)


oh("Ohio Carpenters", "PROUD UNION MEMBER", weight="600")(still(
    path("M54 46C80 38 104 38 130 46C140 50 146 56 150 66L166 134C168 148 160 158 148 162C112 172 72 172 36 162C24 158 16 148 18 134L34 66C38 56 44 50 54 46Z", "#e88a94", stroke="#c84a5a", sw=3)
    + path("M62 66C82 60 102 60 122 66C130 68 134 74 136 80L146 126C148 138 142 146 132 150C106 156 78 156 52 150C42 146 36 138 38 126L48 80C50 74 54 68 62 66Z", "#f4e0a8", stroke="#c84a5a", sw=2) + path("M66 76C80 86 104 86 118 76L126 96C120 120 112 136 92 148C72 136 64 120 58 96Z", "#3a9ad0", stroke="#23508c", sw=3)
    + path("M92 82L74 134H82L92 104L102 134H110Z", "#e8a83c", stroke="#7a4a10", sw=1.6) + path("M84 92H100V100H84ZM89 100H95V132H89Z", "#d8303c", stroke="#7a1a1c", sw=1.2) + path("M50 160C78 170 106 170 134 160L138 176C108 186 76 186 46 176Z", "#e8c85a", stroke="#a8782c", sw=1.6) + arc_text("UNITED BROTHERHOOD OF CARPENTERS", 200, 0, 9, WHITE, span=26, family=SANS, weight="800", cx=92, cy=256)
    + cap("LABOR OMNIA VINCIT", 62, 122, 177, 8, "#5a3a10")))


@oh("Ohio COPS", "Ohio C.O.P.S.", size=17)
def cops(k):
    cid, (bw, bh, d) = k.id("oh"), STATE_SHAPES["Ohio"]
    k.defs.append(f'<clipPath id="{cid}"><path transform="translate(18 34) scale({154 / bw:.4f} {164 / bh:.4f})" d="{d}"/></clipPath>')
    return f'<g clip-path="url(#{cid})">{rect(10, 20, 180, 190, "#2a5ac0")}{path("M10 210L30 210L180 60V20H160L10 170Z", INK)}</g>' + g(ring("CONCERNS OF POLICE SURVIVORS", "OHIO", 66, 48, "#23408c", WHITE, WHITE, WHITE, 2, 13, (230, 40)), 91, 116) + path("M58 98C70 98 80 92 91 84C102 92 112 98 124 98C124 124 110 140 91 150C72 140 58 124 58 98Z", "#23408c") + cap("C.O.P.S.", 66, 116, 116, 15, WHITE) + star(91, 132, 8, WHITE)


oh("Ohio Natural Energy Foundation", "Abundant. Affordable. American Made.", "#1f7a94", family=CONDENSED, weight="700", size=9.6)(still(
    circle(98, 118, 74, "#dfe8ec") + rect(0, 158, 200, 60, "#fbfcfe") + g(ohio_burgee(0, 0, 66, 36), 60, 36) + g(cap("ESSENTIAL", 0, 124, 0, 34, "#2a9ac0", CONDENSED, "800", style="italic"), 32, 108, rotate=-9) + g(cap("OHIO ENERGY", 0, 148, 0, 38, "#2a9ac0", CONDENSED, "800", style="italic"), 20, 146, rotate=-9)
    + g(rect(0, 0, 158, 24, "#5aa87a") + cap("NATURAL OIL & GAS", 8, 150, 18, 17, WHITE, SANS, "800"), 16, 156, rotate=-9)))


@oh("Ohio Nurses Association", "SUPPORT NURSING")
def nurses():
    r = "#e02430"
    out = state(92, 124, 178, r, 124) + rect(30, 34, 124, 38, r) + rect(35, 39, 114, 26, WHITE) + cap("CARING FOR OHIO", 40, 144, 59, 17, "#26406c", weight="800")
    return out + path("M28 142H46L54 122L64 158L74 110L82 176V88L106 172V96L114 160L122 132L128 142H156", "none", stroke=WHITE, sw=5, join="round")


oh("Daughters of the American Revolution", None, extra=lambda k: lab(150, 135, "HISTORIC PRESERVATION · EDUCATION · PATRIOTISM", 5.4, "#4a4c50", 138, SANS, "600") + lab(150, 142, "DAR.ORG", 5, "#4a4c50", 36, SANS, "600"))(still(
    star(62, 80, 40, "#2f62a8") + "".join(path(f"M{88 - i * 6} {28 + i * 25}C104 {18 + i * 25} 122 {38 + i * 25} 150 {22 + i * 25}V{36 + i * 25}C122 {52 + i * 25} 104 {32 + i * 25} {90 - i * 6} {42 + i * 25}Z", "#d8404c") for i in range(4)) + cap("DAR", 32, 154, 164, 62, INK, OLDSERIF, "500") + cap("Daughters of the", 40, 146, 186, 15, "#6a8ab8", OLDSERIF, "500") + cap("American Revolution", 30, 156, 202, 15, "#6a8ab8", OLDSERIF, "500")))


def lungs(c="#e8808a", dk="#c8505e"):
    """A pair of lungs under a windpipe; 40 wide, 38 tall."""
    lobe = path("M-3 -4C-10 -14 -18 -8 -20 6C-20 16 -16 20 -10 16C-4 14 -3 8 -3 -4Z", c, stroke=dk, sw=1)
    return both(lobe + pen("-3,-2 -9,2 -12,10", dk, 1)) + path("M-1.6 -18H1.6V-6L6 -1L4 1L0 -4L-4 1L-6 -1L-1.6 -6Z", dk)


@oh("Ohio Society for Respiratory Care", "BE•AN•RT", weight="900", size=17, x=(82, 190), extra=lambda k: g(lungs("#e88a94"), 206, 136, .42))
def respiratory():
    b = "#2f7090"
    out = g(ring("RESPIRATORY", "THERAPIST", 72, 47, b, WHITE, WHITE, b, 3, 20, (128, 108)), 94, 116) + g(lungs(), 94, 106, 1.5) + "".join(circle(x, 116, 6, "none", stroke=WHITE, sw=2.4) for x in (34, 154))
    return out + mark("RT", 74, 116, 152, 32, WHITE, b, 5, SANS)


oh("Omega Psi Phi", "Omega Psi Phi", "#5a3a8c", family=CONDENSED, weight="600", size=14)(still(
    circle(92, 126, 62, "none", stroke="#3a4a50", sw=15) + "".join(g(oval(4.6, 9, "#5a6c70"), *pol(62, a, 92, 126), rotate=a + 40) for a in range(0, 360, 15)) + path("M26 52L36 48L92 116L148 48L158 52L104 126L156 196L146 202L92 136L38 202L28 196L80 126Z", "#6a7078", stroke=INK, sw=2)
    + path("M70 60C76 48 108 48 114 60L110 82H74Z", "#8a8f9c", stroke=INK, sw=2) + path("M78 54C86 40 104 42 108 56Z", "#5a3a8c", stroke=INK, sw=1.6) + path("M58 86C74 92 84 86 92 80C100 86 110 92 126 86C130 122 122 154 92 178C62 154 54 122 58 86Z", "#a8905a", stroke=INK, sw=3) + path("M70 102H114C114 132 108 146 92 158C76 146 70 132 70 102Z", "#5a3a8c", stroke="#e8d8a0", sw=2) + pen("80,118 92,112 104,118", "#e8d8a0", 3) + star(92, 132, 7, "#e8d8a0")))
oh("P.A.W.S.", "RESCUE SAVES LIVES", weight="800")(still(
    path("M24 74C28 60 44 54 54 62C64 66 64 78 56 82L54 94C68 104 74 122 74 142L82 150H36C30 150 32 142 38 138C32 118 34 100 36 88C28 90 20 84 24 74Z", "#3a78c0") + path("M36 62C30 72 30 84 36 92", "none", stroke=WHITE, sw=2) + path("M142 98L148 104L156 98L158 112C162 118 162 126 160 132L164 148H138C134 134 136 122 140 114Z", "#3a78c0") + pen("162,146 170,138 166,128", "#3a78c0", 4)
    + cap("P.A.W.S.", 82, 140, 112, 22, "#3a78c0", weight="900") + rect(28, 152, 136, 3, "#3a78c0") + cap("Adoption Center", 38, 150, 166, 13, "#3a78c0", SERIF, "600", style="italic")))


@oh("Patrol Supporter")
def patrol():
    gd = "#c9a03c"
    out = path("M34 56C52 46 70 52 88 46C106 52 124 46 142 56C140 86 126 130 116 158C106 170 98 174 88 178C78 174 70 170 60 158C50 130 36 86 34 56Z", "#5a5e64", stroke=INK, sw=5, join="round") + path("M42 62C58 54 72 58 88 52C104 58 118 54 134 62L126 92H50Z", INK) + path("M62 144H114L108 160L88 170L68 160Z", INK)
    out += "".join(cap(t, 88 - w / 2, 88 + w / 2, y, 13, gd) for t, w, y in (("STATE", 34, 66), ("HIGHWAY", 54, 78), ("PATROL", 44, 90))) + cap("OHIO", 72, 104, 160, 14, gd)
    out += path("M96 96C80 98 74 112 82 126C88 134 88 140 80 142L96 144C106 134 100 124 94 118C90 110 92 102 104 100Z", gd, stroke=INK, sw=1.6) + circle(94, 106, 3, INK)
    return out + cap("SUPPORTER", 30, 146, 206, 22, INK, SLABF, "900")


oh("Little Brown Jug", "Little Brown Jug", "#6a3a24", family=SLABF, weight="800")(still(
    rect(36, 24, 90, 122, "#e4e0dc", stroke=INK, sw=3) + path("M38 144C44 100 52 74 72 58L84 50L94 28L102 24L104 44C116 54 122 72 122 92L126 128C124 142 108 144 102 134L88 112C84 124 86 134 90 144Z", "#6a4434", stroke=INK, sw=2.4, join="round") + path("M94 34L102 28L102 42Z", INK) + path("M72 58C56 78 46 110 42 144H54C54 112 60 84 80 56Z", "#2a1c18") + circle(102, 72, 3.4, INK) + path("M84 84L120 80L124 86L86 92ZM96 52L100 84", "none", stroke="#c8b898", sw=3) + circle(116, 128, 3, INK)
    + cap("Little", 60, 110, 170, 22, "#6a3a24", SLABF, "700") + cap("Br", 28, 68, 198, 42, INK, SLABF, "900") + cap("wn", 88, 142, 198, 42, INK, SLABF, "900") + path("M72 174H84L82 180C92 184 90 200 78 200C66 200 64 184 74 180Z", "#8a5a34", stroke=INK, sw=1.6) + lab(126, 212, "Jug", 20, "#6a3a24", None, SCRIPT, "700")))
oh("Ohio Craft Brewers", "DRINK BEER MADE HERE", "#d8901c", family=CONDENSED, weight="700")(still(
    path("M140 62H152C166 62 172 70 172 82V126C172 140 166 148 152 148H140V134H150C156 134 158 130 158 124V86C158 80 156 76 150 76H140Z", "#ec921c") + path("M26 32H140V148L128 176L108 182L96 196L84 184L66 194L52 178L26 172Z", "#ec921c") + path("M40 98L56 90L72 96L90 90H128V140L116 164L104 168L96 180L86 170L68 178L56 164L40 160Z", "#fdfdfb")
    + cap("OHIO", 40, 126, 82, 34, "#fdfdfb", weight="900") + cap("ON", 46, 90, 126, 34, "#ec921c", weight="900") + cap("TAP", 46, 116, 158, 34, "#ec921c", weight="900")))
oh("Ohio Mountain Bike Alliance", "MOUNTAIN BIKE OHIO", weight="800", size=12.4)(still(
    circle(94, 110, 62, "#dfeef8") + path("M34 122C60 92 84 104 100 92C120 80 140 90 156 108A62 62 0 0 1 34 122Z", "#4a9a3c") + path("M36 130C70 124 110 124 152 134A62 62 0 0 1 40 142Z", "#a8702c") + "".join(path(f"M94 88L{94 + dx} 52L{102 + dx} 54Z", "#f0c83c") for dx in (-36, -18, 0, 18, 34)) + "".join(g(path("M-6 -68L-4 -78H4L6 -68Z", "#2a3a8c"), 94, 110, rotate=a) for a in range(0, 360, 20)) + circle(94, 110, 66, "none", stroke="#2a3a8c", sw=6)
    + circle(64, 126, 30, "none", stroke="#23307c", sw=5) + circle(118, 138, 24, "none", stroke="#23307c", sw=5) + path("M64 126L84 88L122 96L118 138M84 88L98 130L64 126M98 130L122 96M80 78L86 92M70 78H92M122 96L126 76M112 72C122 66 134 70 142 76", "none", stroke="#23307c", sw=6, join="round")
    + "".join(circle(64, 126, r, "none", stroke="#23307c", sw=1) for r in (12, 20)) + arc_text("WWW.OMBA.BIKE", 76, 180, 10, "#2a3a8c", span=100, family=SANS, weight="800", inside=True, cx=94, cy=110)))


oh("Ohio 4-H", "HEAD, HEART, HANDS, HEALTH", family=OLDSERIF, weight="600", size=11.6)(still(into(tx_causes.clover_4h(), (10.2, 21.9, 94.4, 106), (26, 38, 160, 174)) + cap("OHIO 4-H", 20, 162, 208, 40, "#1f7a4a", OLDSERIF, "500")))
oh("Ohio Beef", "Ohio Beef", weight="800", size=17)(still(
    path("M70 208L72 168C64 150 64 128 72 112L82 92C78 86 78 76 82 70L70 66C68 58 76 54 86 56L94 44C102 38 116 38 124 44L132 54C142 50 150 52 150 60L138 68C142 74 142 80 140 86C156 92 168 108 170 130C172 156 164 180 160 208H144L142 176L122 172L118 208H102L100 172L88 170L86 208Z", "#7a3418", stroke="#4a1c0c", sw=2, join="round")
    + path("M96 78H128L124 98C118 104 106 104 100 98Z", "#9a5030", stroke="#4a1c0c", sw=1.6) + circle(106, 96, 2, INK) + circle(118, 96, 2, INK) + circle(94, 66, 2.6, INK) + circle(128, 66, 2.6, INK) + path("M106 42L112 60L118 42Z", "#fdfaf6")
    + path("M20 206L22 168C16 154 18 140 24 130L16 124C14 116 22 114 30 116L36 108C42 104 52 104 58 108L64 116C72 112 80 116 78 122L70 128C78 142 80 160 74 176L72 206H62L58 178H36L32 206Z", "#8a4424", stroke="#4a1c0c", sw=2, join="round") + path("M36 132H58L56 144C52 148 42 148 38 144Z", "#a86040", stroke="#4a1c0c", sw=1.4) + circle(36, 124, 2.2, INK) + circle(58, 124, 2.2, INK) + circle(43, 142, 1.4, INK) + circle(51, 142, 1.4, INK)
    + "".join(pen(p, "#c89878", 2) for p in ("146,96 156,120 154,150", "132,106 138,130 134,156", "86,120 90,140 88,160", "30,150 32,168", "66,146 66,168"))))


oh("Phi Beta Sigma", "CULTURE FOR SERVICE, SERVICE FOR HUMANITY", weight="800", size=8, x=(74, 226))(still(
    circle(92, 118, 76, "#3a7ab8") + circle(92, 118, 73, "none", stroke=WHITE, sw=1.4) + circle(92, 118, 55, "#f4f7fb") + arc_text("PHI BETA SIGMA FRATERNITY, INC. · FOUNDED 1914 · HOWARD UNIVERSITY ·", 60, 0, 11, WHITE, span=350, family=SANS, weight="700", cx=92, cy=118) + g(greek.sigma_crest("#5a8ac8", "#f4f7fb"), 92, 120, 1.06)))
oh("Phi Theta Kappa Honor Society", "Phi Theta Kappa", family=OLDSERIF, weight="800", size=15.6)(still(
    circle(88, 119, 72, WHITE, stroke="#2a5aa8", sw=4) + circle(88, 119, 68, "none", stroke="#c9a03c", sw=1.6) + state(88, 122, 66, "#8a744a", 70) + cap("ΦΘΚ", 60, 116, 128, 25, WHITE, OLDSERIF, "800") + arc_text("Phi Theta Kappa", 52, 0, 20, "#23479c", span=126, family=OLDSERIF, weight="800", cx=88, cy=119) + arc_text("Honor Society", 56, 180, 16, "#23479c", span=88, family=OLDSERIF, weight="800", inside=True, cx=88, cy=119)))
oh("Physician", "PHYSICIAN", size=15.6, left=54, x=(110, 190))(lambda: "")


@oh("Play Golf Ohio", "PLAY GOLF OHIO", "#1d2a5c", family=CONDENSED, weight="800")
def golf():
    nv = "#1d2648"
    out = state(94, 128, 152, WHITE, 136, stroke="#c8303c", sw=2)
    return out + into(motifs.golfer(nv), (1, .8, 61, 117.5), (64, 34, 146, 202))


oh("Playhouse Square", "Playhouse Square", weight="400", family=FUT, size=13.4)(still(
    path("M18 74L128 38L174 154L64 194Z", "#a81c54") + g(oval(46, 15, "none", 0, 0, stroke=WHITE, sw=4), 88, 104, rotate=-17) + path("M34 118C40 126 60 124 84 116L82 112C62 118 46 120 34 118Z", WHITE) + g(path("M-6 -34H6L3 18H-3Z", WHITE) + star(0, 32, 9, WHITE), 94, 122, rotate=-8)))
oh("POW/MIA", "NOT FORGOTTEN", weight="500", size=12.6)(still(into(pow_mia(0, 0), (0, 0, 56, 67), (24, 34, 156, 196), True)))
oh("Prince Hall Freemason", "Prince Hall Masons Est. 1849", "#3a6a4c", family=OLDSERIF, weight="700", size=11.4, x=(76, 226))(still(
    g(clubs.freemason("#e8c83c"), 92, 132, 1.8, 2.3) + lab(94, 138, "G", 40, "#23508c", None, OLDSERIF, "900") + arc_text("Faith", 72, -38, 26, "#3a5a94", span=38, family=FUT, weight="600", cx=92, cy=126) + arc_text("Hope", 72, 38, 26, "#3a5a94", span=38, family=FUT, weight="600", cx=92, cy=126) + arc_text("Charity", 68, 180, 26, "#3a5a94", span=56, family=FUT, weight="600", inside=True, cx=92, cy=128)))
oh("Realtor", None, extra=lambda k: g(clubs.realtor("#3a5a6c", WHITE, False), 88, 136.4, .2) + lab(155.6, 141, "OHIO REALTORS", 13, "#23404c", 118, FUT, "700"))(still(into(clubs.realtor("#1f86c8", WHITE, False), (-20, -20, 20, 20), (20, 44, 134, 160)) + cap("REALTOR", 20, 134, 186, 26, "#6a9ac0", FUT, "500")))
oh("Rotary International", "SERVICE ABOVE SELF", "#1f5aa8", style="italic", weight="800", size=12.4)(still(into(motifs.gear_wheel("#3a96d8", WHITE), (-36, -36, 36, 36), (18, 34, 172, 188))))


@oh("Sigma Gamma Rho", "Sigma Gamma Rho Sorority, Inc.", "#26282c", weight="600", size=10.4)
def sigma_gamma_rho():
    b, gd = "#23409c", "#d89a3c"
    out = "".join(g(path("M-2 -78H2V80H-2ZM-7 60H7V64H-7Z", "#8a8c90", stroke=INK, sw=1), 92, 122, rotate=a) for a in (32, -32))
    out += path("M38 72C54 76 62 62 74 64C82 66 88 60 92 52C96 60 102 66 110 64C122 62 130 76 146 72C150 88 148 100 144 110C140 146 120 170 92 184C64 170 44 146 40 110C36 100 34 88 38 72Z", WHITE, stroke=INK, sw=3, join="round")
    out += path("M62 94C74 86 84 88 92 94C100 88 110 86 122 94V120C110 114 100 116 92 122C84 116 74 114 62 120Z", "#f4e4c0", stroke=gd, sw=3) + "".join(lab(x, y, c, s, b, None, OLDSERIF, "900") for c, x, y, s in (("Σ", 52, 118, 28), ("Γ", 92, 116, 30), ("Ρ", 132, 118, 28)))
    out += path("M92 126L102 146H82Z", gd, stroke=INK, sw=1.4) + "".join(circle(x, 138, 5, WHITE, stroke=INK, sw=1.4) for x in (66, 118)) + path("M84 34H100L104 52H80Z", INK) + circle(92, 34, 7, "#c8303c", stroke=INK, sw=1.4)
    return out + cap("Greater Service, Greater Progress", 26, 168, 202, 11, "#26282c", OLDSERIF, "600", style="italic")


oh("Sons of the American Legion", "Ohio Sons of The American Legion", weight="600", size=9.8)(still(g(clubs.american_legion("sons", gold="#e2a82c", blue="#3a86a8", maroon="#e2b84c"), 91, 118, 2.1, 2.62)))
oh("Street Rod", "STREET ROD", "#d8303c", family=OLDSERIF, weight="600", size=15)(still(
    path("M26 98C24 82 34 74 50 72L58 48L104 44L112 66L150 72C168 74 178 86 178 104L172 116L150 120C148 108 136 104 128 110L122 122L80 128C78 112 60 106 48 114L40 118L28 112Z", "#d83c44") + path("M62 68L68 54H98L102 66Z", WHITE) + "".join(circle(x, y, r, "#d83c44", stroke=WHITE, sw=2) + circle(x, y, r * .42, WHITE) for x, y, r in ((62, 122, 16), (142, 120, 15), (34, 112, 9), (172, 110, 9))) + pen("112,74 140,78 166,88", WHITE, 3) + "".join(path(f"M{x} 84L{x + 4} 100", "none", stroke=WHITE, sw=2) for x in (116, 124, 132)) + "".join(circle(x, 90, 5, WHITE) for x in (152, 172))
    + "".join(lab(x, y, ch, 31, "#d83c44", None, OLDSERIF, "700", rotate=r) for ch, x, y, r in (("S", 24, 156, 6), ("T", 40, 160, 4), ("R", 57, 163, 2), ("E", 74, 164, 0), ("E", 89, 163, -2), ("T", 104, 161, -6), ("R", 124, 168, 0), ("O", 142, 170, 8), ("D", 160, 175, 14)))))


oh("Volunteer Firefighter")(still(g(clubs.fire_union(WHITE, "#23529c", WHITE, ("", "", "", ""), INK, "", rim="#23529c", sw=3, r=17) + circle(0, 0, 17, WHITE, stroke="#23529c", sw=2.6) + lab(0, 6.4, "FD", 18, "#23529c", 25, FUT, "700"), 92, 111, 2.14)))


@oh("U.S. Power Squadrons", None, extra=lambda k: "".join(lab(x, 141.2, t, 12.6, c, w, OLDSERIF, "700") for t, x, w, c in (("United", 91, 36, "#d8303c"), ("States", 126, 30, "#d8303c"), ("Power", 160, 33, "#23407c"), ("Squadrons", 203, 48, "#23407c"))))
def power_squadrons():
    nv = "#26306c"
    out = "".join(g(path("M-2.6 -54H2.6V-40H-2.6ZM-4 -60H4L3 -54H-3Z", "#c9a03c", stroke="#5a3a0c", sw=1.2), 94, 122, rotate=a) for a in range(0, 360, 45)) + circle(94, 122, 38, WHITE, stroke="#c9a03c", sw=7) + "".join(path(f"M{68 + i * 9} {104 + i * 1.5}C{66 + i * 9} {118 + i} {74 + i * 9} {128 + i} {70 + i * 9} {144 + i * 1.5}H{75 + i * 9}C{79 + i * 9} {128 + i} {71 + i * 9} {118 + i} {73 + i * 9} {104 + i * 1.5}Z", nv) for i in range(3, 8)) + path("M58 100L92 96L96 122L62 126Z", "#d8303c", stroke=nv, sw=1.6) + circle(77, 111, 7, "none", stroke=WHITE, sw=2) + "".join(star(*pol(4, a, 77, 111), 1.8, WHITE) for a in range(0, 360, 90))
    return out + arc_text("United States", 66, 0, 24, nv, span=128, family=FUT, weight="800", cx=94, cy=126) + arc_text("Power Squadrons", 66, 180, 24, nv, span=166, family=FUT, weight="800", inside=True, cx=94, cy=118)


oh("Zeta Phi Beta", "Zeta Phi Beta Sorority", "#2a4a9c", family="'Trebuchet MS',Verdana,sans-serif", weight="500", size=13)(still(into(greek.zeta_crest("#23409c", "#e8eefa"), (-23, -35, 23, 30), (24, 38, 146, 212))))
