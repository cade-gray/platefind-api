"""New Jersey's dedicated plates, sold to pay for one state program each, with
full artwork. Pictures are drawn in the pixel grid of the enlarged reference and
scaled down by px()."""

import math
import random

import flora
import insignia as ins
from clubs import blob, circle, g, lab, oval, path, pen, rect, star
from kit import SANS, drawn, line, poly
from nj import INK, NAME, NJ, big, digits, name, sheet, small, tag

WHITE = "#ffffff"
SERIF = "'Hoefler Text',Garamond,'Palatino Linotype',Palatino,Georgia,serif"
FUTURA = "Futura,'Avenir Next','Century Gothic',sans-serif"


def px(body, x0=28, y0=20, k=4.147):
    """Artwork in reference pixels (panel x 60-1241, y 48-613) to plate units."""
    return g(body, round(-x0 / k, 3), round(-y0 / k, 3), round(1 / k, 5))


def bands(cols, y0=6.6, y1=143.2):
    """The stepped colour bands some of the panels print."""
    h = (y1 - y0) / len(cols)
    return "".join(rect(0, round(y0 + i * h, 2), 300, round(h + .3, 2), c) for i, c in enumerate(cols))


GULL = "0,0! 4,-14 18,-16 34,-4! 40,0 46,2 50,4! 62,-10 84,-14 104,-8! 116,-4 118,8 116,18! 110,4 98,-2 84,0! 70,2 62,14 58,26! 48,14 34,6 20,-2! 10,-4 4,2 2,10!"


@drawn(NJ, "Historic")
def historic(k):
    sheet(k)
    name(k)
    big(k, "6" + k.number(4) + "QQ", 17, 283)
    tag(k, "HISTORIC", 86, 17.4)


@drawn(NJ, "Shore to Please")
def shore(k):
    red = k.lin([(0, "#5a1420"), (.2, "#c02040"), (.5, "#e2335a"), (.8, "#8a1a34"), (1, "#3a0c16")], x2=1, y2=0)
    wh = k.lin([(0, "#8a8a84"), (.18, "#f4f3ee"), (.6, "#ffffff"), (.85, "#c4c3bc"), (1, "#4a4a48")], x2=1, y2=0)
    sand = k.lin([(0, "#efd98a"), (.7, "#cdb46a"), (1, "#3a3420")])
    art = rect(40, 508, 1210, 130, "#8fc3ea") + path("M40 522L440 520C540 526 600 536 660 552C730 572 770 592 800 630H40Z", "#f7e08e")
    t = path("M203 230H290L320 482C290 500 210 500 178 482Z", red) + path("M190 366C230 382 270 382 307 372L322 490C280 506 210 506 176 486Z", wh)
    t += rect(222, 254, 18, 38, INK) + path("M219 292H243L240 298H222Z", "#8a8a84") + rect(219, 250, 24, 6, "#b8b8b0")
    t += path("M200 218H294L288 240H206Z", "#17150f") + path("M196 188H300V216H196Z", "#3a3524", opacity=.55) + path("M196 190H300M196 204H300M200 188V218M214 188V218M228 188V218M242 188V218M256 188V218M270 188V218M284 188V218M297 188V218", "none", stroke="#17150f", sw=3)
    t += rect(210, 158, 76, 56, "#6a6440") + path("M212 158V214M228 158V214M244 158V214M260 158V214M276 158V214", "none", stroke="#17150f", sw=5) + path("M204 160C214 148 232 140 246 138C262 140 280 148 292 160L286 166H210Z", "#17150f") + path("M216 158C224 150 236 146 246 144V160Z", "#8a845a")
    t += path("M240 140C236 132 238 126 246 122C254 126 256 132 252 140Z", "#17150f")
    t += path("M56 524C90 500 130 488 180 484C210 482 230 492 250 502C280 486 330 480 360 488C392 498 420 510 442 526C380 530 330 524 300 528C220 520 120 530 56 524Z", sand, stroke="#4a4228", sw=2)
    t += "".join(circle(x, y, r, "#2a2618", opacity=.5) for x, y, r in ((130, 512, 2), (150, 516, 2.5), (172, 518, 2), (190, 514, 2), (210, 517, 3), (330, 516, 2), (352, 520, 2.5), (374, 519, 3), (396, 522, 2), (240, 519, 2.4), (110, 518, 2), (300, 520, 2)))
    birds = "".join(g(blob(GULL, INK), x, y, s, sy, r) for x, y, s, sy, r in ((94, 574, 1.1, 1.0, 8), (210, 542, .9, .8, 2), (340, 598, .86, .8, -42), (910, 528, .74, .7, 62), (1036, 544, .84, .9, 30), (1112, 566, .92, .8, -14)))
    sheet(k, px(art + t + birds))
    name(k)
    small(k, "SA", 103.4)
    big(k, digits(k), 135.6, 279.6)
    k.over(lab(113.4, 139.2, "Shore", 14.6, INK, 42, FUTURA, "700", style="italic"), lab(172.4, 139.2, "to Please", 14.6, INK, 69, FUTURA, "700"))


@drawn(NJ, "Law Enforcement Memorial")
def fallen(k):
    b = "#0b5aa2"
    sh = "M0 -30C6 -30 12 -28 18 -24C20 -22 23 -22 25 -20C22 -10 22 0 25 8C24 20 14 26 0 32C-14 26 -24 20 -25 8C-22 0 -22 -10 -25 -20C-23 -22 -20 -22 -18 -24C-12 -28 -6 -30 0 -30Z"
    art = circle(54.4, 81, 43, WHITE) + g(path(sh, k.lin([(0, "#0b4c94"), (.5, "#3f86c8"), (1, "#0b3c80")], x2=1, y2=1), stroke=b, sw=1) + path(sh, "none", stroke="#9ac0e4", sw=1.6) + path(sh, "none", stroke=b, sw=.6), 55, 81, .98)
    bloom = pen("26,117 42,102 58,86 71,75", "#5aae6a", 1.8) + "".join(pen(p, "#5aae6a", 1.2) for p in ("40,104 35,96 31,95", "50,94 52,102 60,104", "46,98 42,92", "56,88 50,82 45,82")) + pen("26,117 42,102 58,86 71,75", "#c8ecd0", .5)
    bloom += blob("66,74! 64,66 68,62 72,64! 74,58 82,56 85,60! 88,64 84,72 78,77! 72,80 68,78!", "#e0202c", stroke="#7a0c14", sw=.6) + pen("70,66 74,70 80,66", "#7a0c14", .7) + pen("74,64 78,68 83,64", "#7a0c14", .6) + pen("69,72 74,75 80,71", "#7a0c14", .6) + blob("62,78! 66,74 72,79! 80,78! 73,82 66,82!", "#5aae6a")
    art += g(bloom, 7.4, 17, .84)
    sheet(k, art)
    name(k)
    k.add(g(ins.arc_text("FALLEN LAW ENFORCEMENT", 34, 0, 7.6, b, span=178, family="'Times New Roman',Times,serif", weight="800") + ins.arc_text("OFFICERS", 34, 180, 8, b, span=70, family="'Times New Roman',Times,serif", weight="800", inside=True), 54.4, 81))
    big(k, digits(k), 102.6, 245.6)
    small(k, "LE", 257.6)
    tag(k, "PRICE OF HONOR", 153, 17.4, 138, 150, b, "'Times New Roman',Times,serif", "800", "italic")


@drawn(NJ, "Conquer Cancer")
def cancer(k):
    gr, dk = "#7fc49a", "#1f3a2a"
    art = "".join(pen(p, c, w) for p, c, w in (("225,500 205,340 180,250", gr, 7), ("232,500 236,340 240,240", "#a8dcb8", 7), ("238,500 262,320 300,160", gr, 8), ("246,500 262,360 290,290", "#a8dcb8", 6), ("215,500 200,440 175,372", gr, 6), ("268,496 280,400 310,352 330,346", gr, 6)))
    art += "".join(g(flora.leaf(l, w, gr, dk, dk, 7, 5), x, y, 1, rotate=r) for x, y, l, w, r in ((215, 640, 150, 70, -80), (250, 610, 140, 90, 62), (240, 600, 130, 92, -30), (170, 640, 110, 60, -46), (300, 650, 120, 60, 40), (240, 640, 80, 60, 0)))
    for x, y, s, r in ((330, 108, 4.2, 12), (138, 224, 4.2, -10), (250, 212, 4.4, 4), (332, 268, 4.2, 20), (126, 342, 4.2, -4), (1066, 542, 3.7, -8), (1168, 560, 4, 10)):
        art += g(flora.violet("#9a86cc", "#3f3470", "#c4b4e6"), x, y, s, rotate=r)
    art += blob("318,340! 350,336 366,356 366,378! 340,372 324,360!", "#a8dcb8", stroke=dk, sw=2) + blob("356,372! 376,366 394,384 396,404! 376,400 360,390!", "#9a86cc", stroke="#3f3470", sw=2)
    art += pen("1000,600 1006,540 990,500 966,500", gr, 6) + blob("918,528! 930,506 956,498 974,504! 966,522 942,532!", "#9a86cc", stroke="#3f3470", sw=2) + blob("956,498! 978,484 1000,492 1004,502! 984,512 968,516!", "#a8dcb8", stroke=dk, sw=2)
    art += "".join(g(flora.leaf(l, w, gr, dk, dk, 6, 4), x, y, 1, rotate=r) for x, y, l, w, r in ((1040, 640, 100, 44, -50), (1090, 640, 70, 44, 20), (1180, 640, 80, 50, 60), (1140, 640, 60, 40, -30)))
    sheet(k, px(art))
    k.over(g(path(NAME, INK), 22.4, 0, .845, 1))
    small(k, "CC", 99.2)
    big(k, digits(k), 133.6, 277.4)
    f = "'Lucida Calligraphy','Apple Chancery','Monotype Corsiva',cursive"
    k.over(lab(26, 110.4, "We", 18, INK, 33, f, "700", rotate=-10), lab(68.4, 106.6, "Care", 17, INK, 41, f, "700", rotate=6))
    tag(k, "CONQUER CANCER", 131, 18, 139, 153, family="'Times New Roman',Times,serif", weight="700")


@drawn(NJ, "United We Stand")
def united(k):
    b, r = "#0a76bd", "#cf2233"
    art = rect(0, 0, 300, 32, b) + rect(0, 32, 300, 3.2, WHITE) + rect(0, 33.4, 300, 1.1, r) + rect(0, 135.2, 300, 8, WHITE) + rect(0, 135.8, 300, 1.1, r) + rect(0, 138.4, 300, 10, b)
    art += star(80, 21, 6.8, WHITE) + star(221, 21, 6.8, WHITE)
    art += line(15.6, 48, 29.4, 126, INK, 3.4) + line(15.4, 48, 28.8, 124, "#a8a49a", .8) + circle(15.4, 47.4, 2.4, INK)
    art += g(ins.wave(0, 0, 72, 52, .1, .6, 1.05, r, WHITE, b, .5, True, .14), 18.4, 47.4, rotate=10)
    sheet(k, art)
    name(k, WHITE, 37, 2.7, .755)
    small(k, "UW", 103.4)
    big(k, digits(k), 135.6, 279.6)
    f = "'Times New Roman',Times,serif"
    k.over(*(lab(x, 131.8, t, s, "#1a78b8", w, f, "400", "start") for x, t, s, w in ((81, "U", 20, 14), (95.4, "NITED", 15.4, 41), (141.4, "W", 20, 18.4), (160, "E", 15.4, 9), (174.6, "S", 20, 9.6), (185, "TAND", 15.4, 36))))


@drawn(NJ, "Animal Friendly")
def animals(k):
    """The real plate prints a comic strip's cat and dog; these are two plain cartoon animals in the same poses."""
    dk, w = INK, WHITE
    tr = path("M66 700H104L100 1000C112 988 150 984 190 976C220 966 240 948 262 946C276 946 284 952 288 960L280 962C268 952 254 958 240 966C200 992 140 992 104 1006L106 1256H62Z", "#6a3a24", stroke=dk, sw=3) + "".join(pen(p, dk, 2) for p in ("74,720 72,840 78,960 72,1100 76,1240", "88,720 92,860 86,1000 92,1140 88,1250", "80,900 84,1010 80,1100"))
    tr += blob("282,956! 300,960 306,974 300,988! 284,982 278,968!", "#a8d0b8", stroke=dk, sw=3)
    bird = blob("226,908! 218,930 220,946 236,950! 250,946 254,930 248,912!", "#f0a83c", stroke=dk, sw=3) + oval(17, 19, w, 240, 886, stroke=dk, sw=3) + path("M252 890L316 893L262 908Z", "#f0a83c", stroke=dk, sw=3) + path("M262 905L290 918L254 910Z", "#d88a2a", stroke=dk, sw=2.4) + path("M222 920C208 916 200 906 196 898L214 902L210 896L226 908Z", "#6a4a24", stroke=dk, sw=2.4) + circle(246, 886, 4, dk) + pen("240,866 248,858 252,852", dk, 3)
    dog = blob("140,1130! 132,1190 140,1230 150,1250! 170,1256 200,1250 208,1240! 206,1190 200,1150 196,1120!", w, stroke=dk, sw=4) + oval(37, 40, w, 168, 1076, stroke=dk, sw=4) + oval(17, 34, "#1c5f94", 126, 1046, stroke=dk, sw=4) + oval(13, 32, "#1c5f94", 206, 1040, stroke=dk, sw=4)
    dog += "".join(oval(5, 9, dk, x, y) for x, y in ((156, 1084), (184, 1082))) + oval(15, 10, "#7a4632", 170, 1108, stroke=dk, sw=3) + pen("150,1120 168,1130 192,1118", dk, 3) + path("M150 1140C166 1150 184 1150 200 1138", "none", stroke="#e2a72c", sw=5) + circle(172, 1156, 7, "#e2a72c", stroke=dk, sw=2.4) + pen("146,1146 140,1160 150,1166", dk, 3) + oval(17, 10, w, 146, 1248, stroke=dk, sw=3) + oval(17, 10, w, 192, 1250, stroke=dk, sw=3)
    cat = blob("226,1140! 214,1190 216,1230 224,1250! 244,1256 270,1250 276,1240! 278,1190 270,1150 266,1130!", "#1c4f7a", stroke=dk, sw=4) + blob("228,1040! 228,1020 240,1008 246,1000! 254,1014 258,1024! 270,1024 276,1012 288,1000! 294,1020 292,1040 292,1060! 296,1090 286,1112 260,1116! 230,1112 222,1090 224,1062!", "#1c4f7a", stroke=dk, sw=4)
    cat += blob("238,1052! 250,1042 272,1042 284,1054! 296,1074 300,1100 284,1112! 262,1122 240,1118 228,1104! 226,1080!", w, stroke=dk, sw=3) + "".join(oval(5, 9, dk, x, y) for x, y in ((250, 1078), (272, 1078))) + oval(15, 10, "#7a4632", 262, 1102, stroke=dk, sw=3) + pen("300,1092 334,1078", dk, 2.4) + pen("302,1102 338,1100", dk, 2.4) + blob("276,1220! 288,1210 290,1190 280,1182! 294,1186 300,1210 290,1236!", "#1c4f7a", stroke=dk, sw=3)
    cat += path("M238 1132C250 1140 264 1140 272 1132", "none", stroke="#e2a72c", sw=5) + pen("204,1130 230,1126 262,1132 280,1144", dk, 12) + pen("204,1130 230,1126 262,1132 280,1144", w, 6) + "".join(pen(p, dk, 2) for p in ("234,1160 230,1190", "246,1156 242,1200", "258,1160 258,1200", "268,1166 270,1200", "240,1210 238,1236", "256,1210 256,1240"))
    tig = blob("1122,1206! 1118,1240 1124,1250 1132,1250! 1134,1238 1144,1234 1152,1238! 1154,1250 1166,1250 1170,1240! 1172,1216 1160,1206 1140,1204!", "#f3b43c", stroke=dk, sw=3) + path("M1168 1212C1190 1206 1198 1186 1192 1164C1204 1184 1198 1212 1172 1222Z", "#f3b43c", stroke=dk, sw=3) + path("M1096 1190L1112 1170L1120 1150L1128 1166L1136 1150L1138 1186C1136 1200 1122 1208 1108 1204Z", "#f3b43c", stroke=dk, sw=3) + oval(13, 9, "#7a4632", 1096, 1186, stroke=dk, sw=2.4) + circle(1116, 1182, 3, dk)
    tig += "".join(path(f"M{x} 1206L{x + 3} 1228", "none", stroke=dk, sw=4) for x in (1134, 1146, 1158)) + pen("1190,1200 1198,1196", dk, 3) + pen("1192,1184 1200,1182", dk, 3) + pen("1080,1180 1062,1170", dk, 2) + pen("1080,1190 1060,1190", dk, 2) + pen("1138,1186 1162,1178", dk, 2) + pen("1138,1194 1160,1194", dk, 2)
    rnd = random.Random(2)
    grass = rect(40, 1228, 1230, 90, "#a8d0ae") + path("M50 1232" + "".join(f"L{x} {rnd.randint(1214, 1226)}L{x + 7} 1232" for x in range(54, 1250, 10)), "#a8d0ae", stroke="#a8d0ae", sw=2)
    sheet(k, px(grass + tr + bird + dog + cat + tig, 24, 690, 4.18))
    name(k)
    small(k, "IM", 104)
    big(k, digits(k), 136, 279.6)
    tag(k, "Animal Friendly", 149, 20, 137, 152, family=FUTURA, weight="800")


@drawn(NJ, "Agriculture")
def farm(k):
    gd, gr = "#fdd94e", "#cfd62e"
    rays = "".join(poly([(210, 960), (210 + 900 * math.sin(math.radians(a)), 960 - 900 * math.cos(math.radians(a))), (210 + 900 * math.sin(math.radians(a + 7)), 960 - 900 * math.cos(math.radians(a + 7)))], WHITE) for a in range(-80, 60, 14)) + circle(210, 916, 122, WHITE)
    hill = path("M60 920C120 886 220 876 290 888C330 892 356 900 372 916C390 960 360 1040 200 1010C120 996 60 990 60 960Z", k.lin([(0, "#dfe03a"), (.6, "#f1e76a"), (1, "#fdf0a0", 0)]))
    rows = "".join(pen(f"{66 + i * 30},{930 - i * 6} {90 + i * 30},{964 - i * 7} {116 + i * 26},{992 - i * 6}", INK, 7) for i in range(6)) + "".join(pen(f"{66 + i * 30},{930 - i * 6} {90 + i * 30},{964 - i * 7} {116 + i * 26},{992 - i * 6}", "#dfe03a", 2) for i in range(6))
    barn = "".join(circle(x, y, r, INK) for x, y, r in ((74, 894, 14), (92, 880, 15), (112, 884, 16), (80, 908, 12), (104, 898, 13), (122, 876, 10))) + path("M126 890L138 852L168 836L196 838L212 852L214 884Z", INK) + path("M212 884L212 850H236V880Z", INK) + path("M210 850C212 836 236 836 238 850Z", INK) + line(224, 840, 224, 822, INK, 3) + path("M138 850L168 836L196 838", "none", stroke=WHITE, sw=2.4) + rect(184, 866, 22, 16, "none", stroke=WHITE, sw=2) + path("M184 866L206 882M206 866L184 882", "none", stroke=WHITE, sw=1.6) + rect(218, 858, 10, 8, WHITE)
    horse = path("M258 850L262 828L268 832L280 838C288 846 290 852 306 852C322 850 334 852 338 858C348 860 352 868 354 878C346 878 342 874 338 872C336 884 328 890 326 900L320 916L314 914L318 898L306 888L292 890L290 904L280 918L274 914L282 900L278 886C272 876 274 864 272 858L262 862Z", INK)
    fence = "".join(line(x, y - 26, x, y + 18, INK, 5) for x, y in ((298, 950), (332, 936), (360, 924), (388, 914))) + pen("280,952 332,928 390,906", INK, 5) + pen("286,972 338,948 392,926", INK, 5)
    fruit = g(flora.tomato("#d2203c", INK), 146, 1092, 4.3, rotate=-6) + g(flora.peach(), 320, 1186, 2.7) + g(flora.corn(), 112, 1262, 3.7, rotate=40)
    berries = "".join(circle(x, y, 16, "#d2203c", stroke=INK, sw=3) + circle(x + 3, y - 2, 6, "#f7a8a4", opacity=.8) for x, y in ((182, 1248), (216, 1250), (246, 1226), (250, 1258), (278, 1244), (310, 1250))) + "".join(g(flora.leaf(24, 12, gr, INK), x, y, 1, rotate=r) for x, y, r in ((206, 1228, -20), (226, 1214, 10), (262, 1212, 30), (330, 1236, 60), (330, 1250, 100), (198, 1236, -60)))
    sheet(k, px(rays + hill + rows + barn + horse + fence + fruit + berries + g(flora.tomato("#d2203c", INK), 1202, 1220, 1.8, rotate=14) + g(flora.tomato("#d2203c", INK), 1118, 1222, 2.9), 14, 682, 4.247), paint=k.lin([(0, "#fddc50"), (1, "#fff8d2")]))
    name(k)
    small(k, "GS", 104)
    big(k, digits(k), 131, 275)
    tag(k, "Garden State", 123, 20, 137.6, 161.4, family=SANS, weight="700")


@drawn(NJ, "Conserve Wildlife")
def eagle(k):
    dk, md = "#1c1812", "#5a5030"
    wing = path("M186 452C172 420 160 380 156 330C146 240 134 180 136 120C140 80 150 60 158 44H236L236 150C242 200 256 270 286 350C300 390 318 402 330 412L290 470L200 480Z", "#3a3424")
    feathers = "".join(path(f"M{136 + i * 1.6} {72 + i * 34}C{170} {74 + i * 33} {196} {84 + i * 32} {206} {100 + i * 31}C{180} {100 + i * 32} {150} {98 + i * 34} {138 + i * 1.6} {94 + i * 34}Z", "#6a6244", stroke=dk, sw=3) for i in range(11))
    feathers += "".join(pen(f"{206 + i * 3},{60 + i * 34} {214 + i * 4},{90 + i * 34} {216 + i * 5},{112 + i * 34}", "#8a8258" if i % 2 else dk, 5) for i in range(10)) + pen("230,60 228,160 246,280 296,392", "#0d0b08", 8) + pen("216,60 212,160 226,280 262,400", md, 4)
    body = path("M170 470C200 440 250 412 300 404C322 402 330 408 340 416L348 470C420 478 480 500 540 516C590 528 640 526 680 520C650 534 630 540 640 544L600 546C560 550 510 548 470 544C400 536 340 526 290 524C250 524 220 524 200 518Z", dk) + pen("360,482 440,506 540,530 610,540", "#4a4230", 4) + pen("300,470 400,516 480,534", "#3a3424", 4) + pen("220,470 300,440 330,440", "#3a3424", 4)
    head = path("M318 446C314 428 330 414 356 410C376 408 392 412 398 420L400 440C390 452 376 456 366 474C346 470 328 460 318 446Z", "#fbfbf8", stroke="#8a8a88", sw=2) + path("M390 418C402 418 412 424 412 438C404 436 398 440 390 440L384 430Z", "#e2b21e", stroke="#7a5a10", sw=2) + circle(380, 422, 3.4, INK) + pen("330,440 342,452 356,462", "#a8a8a6", 2.4)
    tail = "".join(g(path("M0 0C-14 -30 -16 -80 -4 -104C6 -112 16 -100 16 -80C18 -50 12 -20 6 0Z", "#e4e4e4", stroke="#5a5a5c", sw=2.4) + path("M2 -10L4 -92M8 -20L10 -80", "none", stroke="#9a9a9c", sw=2.4), 184, 490, 1, rotate=r) for r in (-44, -62, -82, -102, -122, -142, -160, 188))
    legs = blob("136,498! 156,486 182,490 184,510! 176,528 160,536 144,530!", "#c8a01e", stroke="#4a3a10", sw=2.4) + pen("140,520 152,512 168,516", "#4a3a10", 3) + pen("146,506 166,500", "#4a3a10", 3)
    pine = "".join(pen(p, "#4a3018", 7) for p in ("1190,40 1110,70 1010,150", "1150,40 1060,60 990,66", "1250,90 1236,200 1220,340", "1250,470 1210,560 1180,612", "1240,40 1180,90 1130,130"))
    for i, (x, y, r) in enumerate(((1190, 60, 200), (1150, 70, 170), (1110, 74, 200), (1070, 96, 210), (1040, 120, 230), (1010, 150, 240), (1130, 44, 230), (1080, 56, 250), (1030, 62, 270), (1000, 66, 260), (1180, 92, 180), (1150, 116, 200), (1130, 130, 190), (1225, 100, 190), (1246, 130, 220), (1240, 190, 200), (1232, 250, 190), (1224, 310, 200), (1240, 500, 230), (1222, 540, 250), (1200, 580, 240), (1184, 606, 260), (1230, 60, 170))):
        pine += g(flora.needles(11, 62, "#3aa878", 110, i, 4.4, 0, "#1f7a58"), x, y, 1, rotate=r)
    sheet(k, px(rect(40, 520, 1230, 110, "#a3cce6") + tail + wing + feathers + body + head + legs + pine))
    name(k)
    big(k, digits(k), 103.6, 247)
    small(k, "WC", 257.4)
    k.over(lab(117, 139.2, "Conserve", 14.8, INK, 68, SANS, "700"), lab(190, 139.2, "Wildlife", 14.8, INK, 53, SANS, "700"))


def warship(dk="#17161a", lt="#f3f2ea", yellow="#e2a81e", hull="62"):
    """A battleship coming on, bow to the lower left, in pen and ink: about 330 wide and 520 tall, in reference pixels."""
    o = path("M268 750V800M226 830H316M210 836H324M246 800H288M232 846L220 930M300 840L318 940M320 836L306 950M214 840L236 940", "none", stroke=dk, sw=4) + rect(246, 798, 42, 18, dk, 6) + path("M254 816H282L288 880H246Z", lt, stroke=dk, sw=3) + path("M236 838H300L296 852H240Z", dk)
    o += path("M240 880H290L300 960H232Z", lt, stroke=dk, sw=3) + "".join(rect(x, y, w, 8, dk) for x, y, w in ((236, 894, 58), (232, 914, 66), (228, 938, 74), (246, 866, 38))) + circle(258, 926, 8, dk) + circle(276, 952, 9, dk) + rect(226, 956, 86, 14, dk)
    o += path("M208 1000L216 968H320L340 1000L356 1030H196Z", lt, stroke=dk, sw=3) + "".join(rect(x, y, w, h, dk) for x, y, w, h in ((212, 984, 120, 8), (206, 1000, 40, 10), (260, 996, 24, 16), (300, 996, 40, 10), (330, 968, 20, 34), (200, 1012, 160, 8), (190, 990, 12, 24), (320, 950, 8, 30), (222, 972, 14, 10)))
    o += path("M160 1050L200 1022H372L384 1034C380 1080 330 1100 260 1112L166 1116L156 1090Z", yellow, stroke=dk, sw=3) + path("M330 1040L380 1036M300 1070L372 1052M180 1100L330 1080", "none", stroke=dk, sw=5)
    o += "".join(path(f"M{x} {y}L{x + 6} {y - 26}H{x + 56}L{x + 62} {y}Z", lt, stroke=dk, sw=3) + rect(x + 8, y - 16, 48, 7, dk) for x, y in ((190, 1052), (260, 1050), (180, 1096), (250, 1094)))
    o += "".join(line(x, y, x - 18, y - 26, dk, 9) + line(x, y, x - 18, y - 26, lt, 4) for x, y in ((206, 1048), (226, 1046), (246, 1044), (196, 1094), (218, 1092), (240, 1090))) + "".join(circle(x, y, 5, lt, stroke=dk, sw=3) for x, y in ((300, 1086), (318, 1080), (336, 1074), (290, 1022), (350, 1024)))
    o += path("M78 1108L166 1114L330 1080L384 1036C384 1080 360 1120 320 1144C260 1180 180 1210 140 1226L124 1250C112 1226 100 1190 92 1160Z", lt, stroke=dk, sw=4, join="round") + path("M78 1108L166 1114L330 1080L384 1036L380 1056L330 1100L170 1136L88 1130Z", dk) + path("M124 1250L112 1130M92 1160L132 1200", "none", stroke=dk, sw=3)
    o += path("M106 1034V1108M152 978V1108M144 980H164M100 1062H112", "none", stroke=dk, sw=4) + "".join(circle(x, y, 9, dk) for x, y in ((90, 1130), (104, 1146), (136, 1142), (80, 1116))) + "".join(pen(p, dk, 2) for p in ("200,1160 260,1144 330,1104", "190,1176 260,1160 340,1110", "220,1180 300,1146"))
    o += lab(178, 1174, hull, 30, dk, 34, SANS, "800", rotate=-10) + "".join(pen(p, dk, 2.4) for p in ("60,1070 110,1068", "70,1076 90,1074"))
    return o + blob("92,1226! 88,1206 110,1202 124,1214! 142,1200 172,1196 184,1212! 178,1230 184,1244 166,1250! 150,1246 140,1258 126,1256! 110,1250 98,1244!", WHITE, stroke=dk, sw=4) + pen("104,1222 118,1230 126,1246", dk, 3) + pen("150,1212 164,1222 154,1238", dk, 3)


def swells(x0, x1, y0, y1, n, c, seed=1, w=60, sw=2.6):
    rnd = random.Random(seed)
    out = ""
    for _ in range(n):
        x, y, l = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(.5, 1.4) * w
        out += path(f"M{x:.0f} {y:.0f}q{l * .25:.0f} -8 {l * .5:.0f} 0t{l * .5:.0f} -2", "none", stroke=c, sw=round(sw * rnd.uniform(.6, 1.2), 1), cap="round")
    return out


@drawn(NJ, "Battleship USS New Jersey")
def battleship(k):
    b = bands(("#fcea6c", "#fce678", "#fcec92", "#fdf3b4", "#fbf6d6", "#f6f5e8", "#eaf0ee", "#d8e6ee", "#bcd6ec", "#98c4ea"))
    art = swells(60, 1200, 1184, 1282, 95, INK, 5, 80, 2.8) + swells(300, 420, 1060, 1170, 26, INK, 3, 30, 2.4) + swells(420, 1200, 1186, 1240, 14, WHITE, 8, 90, 5)
    sheet(k, b + px(art, 28, 690) + px(warship(), 28, 690))
    k.over(g(path(NAME, INK), 22.4, 0, .845, 1), lab(75.6, 30, "USS", 11.6, INK, 20.6, SERIF, "500"))
    small(k, "BB", 103.4)
    big(k, digits(k), 135.6, 279.6)
    tag(k, "BATTLESHIP", 159, 18.6, 139, 149, family="'Helvetica Neue',Arial,sans-serif", weight="800")


@drawn(NJ, "Treasure Our Trees")
def trees(k):
    gr = k.lin([(0, "#8fae84"), (1, "#c2d4b4")])
    art = path("M40 432C200 436 330 470 460 500C700 516 1000 508 1260 512V640H40Z", gr) + blob("90,520! 150,480 210,474 300,486! 400,500 420,520 340,540! 360,560 320,580 240,576! 200,600 120,580 160,556! 100,552!", "#5f5a4a", opacity=.8)
    art += g(flora.tree(280, 400, ("#e2783a", "#ee8f52", "#d8662c", "#f0a368"), "#3a2620", 3, 560, 13), 212, 484) + g(flora.tree(204, 190, ("#ffffff", "#8fc49a", "#f4faf4", "#4f8f62", "#ffffff"), "#2a221e", 9, 520, 7.4), 312, 520)
    oak = "M0 0C-20 -14 -30 -34 -60 -30C-56 -46 -70 -58 -92 -52C-86 -70 -104 -84 -128 -72C-124 -88 -140 -100 -170 -84C-160 -72 -176 -62 -196 -52C-176 -46 -168 -36 -172 -20C-150 -30 -140 -22 -132 -2C-118 -20 -104 -18 -92 0C-80 -16 -62 -14 -52 6C-40 -2 -20 0 0 0Z"
    art += g(path(oak, "#e2864a", stroke="#8a3c18", sw=3) + pen("0,0 -60,-14 -130,-44 -190,-54", "#8a3c18", 4) + pen("-60,-14 -70,-36", "#8a3c18", 2.4) + pen("-100,-30 -120,-62", "#8a3c18", 2.4) + pen("-86,-24 -92,-6", "#8a3c18", 2.4), 1180, 104, 1.14, 1.0, rotate=2)
    art += g(path(oak, "#cf6c30", stroke="#8a3c18", sw=3) + pen("0,0 -60,-14 -130,-44 -190,-54", "#8a3c18", 4), 1190, 110, .78, rotate=-118) + pen("1250,64 1200,84 1160,100", "#7a5a3a", 7)
    art += "".join(circle(x, y, 13, "#c9a878", stroke="#5a3a20", sw=3) + path(f"M{x - 15} {y - 6}C{x - 12} {y - 20} {x + 12} {y - 20} {x + 15} {y - 6}Z", "#6a4a2e") for x, y in ((1182, 110), (1206, 106)))
    lf = lambda x, y, l, w, r: g(flora.leaf(l, w, "#4f9462", "#1f4a2e", "#a8d0b0"), x, y, 1, rotate=r)
    art += pen("1130,620 1160,520 1200,460 1218,420", "#6aa070", 6) + lf(1060, 520, 70, 44, -34) + lf(1090, 540, 90, 60, 24) + lf(1170, 610, 110, 70, 30) + lf(1200, 600, 100, 60, 4) + lf(1204, 440, 54, 40, 160) + lf(1214, 440, 60, 30, 28) + lf(1090, 620, 60, 40, -30)
    art += g(flora.dogwood(tip="#d88a4a"), 1024, 556, 4.3, rotate=16) + g(flora.dogwood(tip="#d88a4a"), 1136, 536, 4.6, rotate=40)
    sheet(k, px(art, 30, 22, 4.177))
    name(k)
    small(k, "WE", 103.6)
    big(k, digits(k), 136, 280)
    tag(k, "Treasure Our Trees", 141, 17, 139, 150.6, family="Optima,Candara,'Gill Sans',sans-serif", weight="500", style="italic")


@drawn(NJ, "Meadowlands")
def meadow(k):
    water = k.lin([(0, "#1f7cc8"), (.35, "#9ad0ea"), (.6, "#cfe8d4"), (1, "#d8ecd4")])
    edge = "M50 932H398" + "".join(f"C{412 + (i % 2) * 8} {940 + i * 22} {398 + (i % 2) * 6} {950 + i * 22} {404 + i * 2.4:.0f} {956 + i * 22}" for i in range(10)) + "C470 1180 560 1184 640 1192C820 1196 960 1186 1100 1190H1260V1300H50Z"
    art = path("M56 924V906H98V896H112V884H122V906H176C190 900 220 896 260 902C280 890 310 894 326 902L334 920V932H56Z", "#b9bcc2") + path("M326 906L340 900H394V906H392V928H384V908H372V928H364V908H350V928H342V908Z", "#c9ccd2") + path(edge, water) + rect(56, 928, 344, 12, "#7fb48a")
    art += swells(200, 400, 960, 1180, 34, "#5aa8d4", 4, 50, 2.6) + swells(400, 1000, 1200, 1276, 26, "#7fbccc", 6, 70, 2.6)
    art += path("M940 1290C1000 1250 1040 1210 1090 1196C1150 1184 1210 1200 1260 1204V1300H930Z", "#d8b49a") + path("M50 1230C140 1250 300 1250 450 1300H50Z", "#dcb49c") + "".join(oval(9, 3, "#b08a74", x, y) for x, y in ((1010, 1262), (1040, 1274), (1180, 1240), (1206, 1256), (1130, 1272), (1170, 1262)))
    for i, x in enumerate(range(1170, 1240, 9)):
        art += path(f"M{x} 1212C{x - 4} {1180 - i % 3 * 12} {x - 14 + i * 2} {1160 - i % 3 * 10} {x - 24 + i * 4} {1140 - i % 4 * 12}C{x - 6 + i * 2} {1160} {x + 6} {1180} {x + 7} 1212Z", "#8fd4a0" if i % 2 else "#b4e4ba")
    art += "".join(pen(p, "#7ac48e", 5) for p in ("1206,1206 1216,1060 1212,940", "1212,1206 1234,1000 1242,900", "1196,1206 1202,1120 1200,1050", "1190,1206 1190,1140 1190,1084")) + "".join(rect(x, y, 11, h, "#e8b22a", 5) for x, y, h in ((1206, 894, 46), (1195, 1004, 40), (1185, 1050, 34)))
    art += g(flora.egret("#2a84c8"), 128, 944, 4.05, 4.0)
    reeds = "".join(pen(p, c, w) for p, c, w in (("70,1240 84,1040 106,860 116,820", "#c49a5a", 6), ("90,1240 104,1060 150,920 190,850", "#dcc07a", 6), ("80,1240 90,1100 140,1010 160,960", "#c49a5a", 5), ("100,1240 116,1130 170,1050 196,1000", "#dcc07a", 5), ("76,1240 70,1000 90,880", "#e4d08a", 5)))
    plume = lambda x, y, r, s: g(blob("0,0! -16,-40 0,-90 24,-120! 34,-90 26,-40 10,2!", "#c89478", stroke="#8a5640", sw=2.4) + pen("4,-6 8,-60 22,-110", "#8a5640", 2.4) + "".join(pen(f"6,{-20 - i * 18} {22},{-34 - i * 17}", "#8a5640", 2) for i in range(4)), x, y, s, rotate=r)
    reeds += plume(112, 838, 10, .96) + plume(186, 860, 30, .98) + plume(150, 1010, 6, .72) + plume(178, 1030, 24, .74)
    for i, (x, y, r, l) in enumerate(((104, 900, 60, 100), (96, 960, -30, 80), (110, 1010, 70, 110), (88, 1080, 50, 120), (100, 1110, 80, 110), (84, 1140, 30, 90), (120, 1050, 100, 90), (150, 940, 70, 90), (96, 1190, 86, 130), (90, 1210, 100, 150), (130, 1220, 76, 180), (90, 1230, 64, 120), (180, 1230, 96, 130))):
        reeds += g(blob(f"0,0! {l * .3},-14 {l * .7},-8 {l},8! {l * .7},4 {l * .3},0!", ("#d4a468", "#c08a5a", "#e2c88a")[i % 3], stroke="#8a5640", sw=1.6), x, y, 1, rotate=round(r - 90 + 20))
    sheet(k, px(art + reeds + g(flora.pond_turtle(), 1102, 1220, 3.0), 28, 688))
    name(k)
    small(k, "MC", 103.4)
    big(k, digits(k), 135.6, 279.6)
    tag(k, "The  Meadowlands", 125, 15.6, 137.6, 149.6, family=SERIF, weight="500")


@drawn(NJ, "Baymen's Heritage")
def baymen(k):
    b = bands(("#fcea6c", "#fce678", "#fbe886", "#fcee96", "#fdf4b0", "#fcf8d0", "#f6f7ee", "#dfeaf6", "#bcd4f0", "#92b8e6"))
    dk, w = INK, "#ececec"
    rf = "#8f8f92"
    h = path("M104 326L150 268L196 310V486H104Z", w, stroke=dk, sw=3) + path("M196 312H372V486H196Z", "#f4f4f4", stroke=dk, sw=3) + path("M148 266L322 276L376 330L196 316Z", rf, stroke=dk, sw=3) + path("M146 264L200 314L94 330Z", "none", stroke=dk, sw=4)
    h += "".join(line(160 + i * 9, 272 + i * 6, 336 + i * 5, 282 + i * 6, dk, 1.6) for i in range(7)) + rect(148, 220, 18, 50, "#b4552a", stroke=dk, sw=2.4) + rect(312, 262, 14, 36, "#b4552a", stroke=dk, sw=2.4) + path("M170 186V262", "none", stroke=dk, sw=9) + path("M170 186V262", "none", stroke="#d8d8d8", sw=4)
    h += path("M200 232H292V300L226 292L200 280Z", "#c4622e", stroke=dk, sw=3) + "".join(line(202, y, 290, y + 3, "#7a3414", 1.6) for y in range(240, 294, 7)) + path("M186 206H306L300 234H194Z", "#e4e4e4", stroke=dk, sw=3) + "".join(line(x, 206, x, 234, dk, 2) for x in range(194, 304, 9)) + path("M224 206V188L246 164L270 188V206Z", "#c4c8cc", stroke=dk, sw=3) + line(246, 164, 246, 150, dk, 4) + "".join(line(x, 188, x, 206, dk, 2) for x in (234, 246, 258)) + path("M216 190H276L246 162Z", "#4a4a4e", stroke=dk, sw=2)
    win = lambda x, y, ww=22, hh=38: rect(x - 8, y, ww + 16, hh, "#7fa02a", stroke=dk, sw=2) + rect(x, y, ww, hh, "#ffffff", stroke=dk, sw=2.4) + rect(x + 3, y + hh * .5, ww - 6, hh * .5 - 3, dk) + line(x + ww / 2, y, x + ww / 2, y + hh, dk, 2)
    h += "".join(win(*p) for p in ((122, 336), (164, 330), (122, 406), (164, 402))) + "".join(win(x, 334, 16, 34) for x in (230, 268, 306, 338)) + rect(262, 250, 14, 28, "#7fa02a", stroke=dk, sw=2) + rect(206, 244, 14, 26, "#7fa02a", stroke=dk, sw=2)
    h += path("M196 412L236 380H400L418 414Z", rf, stroke=dk, sw=3) + "".join(line(208 + i * 8, 408 - i * 6, 412 - i * 3, 410 - i * 6, dk, 1.6) for i in range(5)) + rect(228, 416, 14, 24, dk) + rect(290, 414, 24, 60, "#d8d8d8", stroke=dk, sw=2) + rect(332, 414, 20, 60, w, stroke=dk, sw=2) + "".join(rect(x, 412, 6, 76, w, stroke=dk, sw=2) for x in (196, 250, 318, 364, 408))
    h += "".join(path(f"M{a} 446H{b_}M{a} 466H{b_}", "none", stroke=dk, sw=2.4) + "".join(line(x, 446, x, 466, dk, 1.6) for x in range(a, b_, 7)) for a, b_ in ((200, 318), (368, 412), (74, 104))) + rect(196, 468, 220, 20, "#c8c8c8", stroke=dk, sw=2) + "".join(line(x, 468, x + 10, 488, dk, 1.4) + line(x + 10, 468, x, 488, dk, 1.4) for x in range(200, 410, 11)) + path("M326 470H356L364 488H322Z", w, stroke=dk, sw=2) + path("M74 400L104 396V486H74Z", w, stroke=dk, sw=2.4) + path("M88 350L104 344V398L72 404Z", w, stroke=dk, sw=2.4)
    shore_ = path("M120 498C240 484 420 480 520 492C570 498 610 504 640 508C560 514 300 516 160 512Z", "#eab690") + "".join(circle(x, y, r, "#9ab83c") for x, y, r in ((82, 488, 16), (108, 492, 17), (134, 494, 16), (160, 498, 14), (188, 498, 12), (216, 500, 10), (96, 502, 12), (238, 502, 8))) + "".join(circle(x, y, 3, "#5a7a1a") for x, y in ((80, 480), (96, 492), (112, 484), (126, 500), (146, 490), (164, 502), (188, 494), (206, 504)))
    goose = blob("1066,560! 1080,530 1120,514 1160,520! 1190,528 1210,532 1232,530! 1220,546 1190,560 1150,568! 1110,572 1084,572!", "#e0a070", stroke=dk, sw=3.4) + "".join(pen(f"{1096 + i * 13},{562 - i % 2 * 3} {1106 + i * 13},{546} {1118 + i * 13},{540 - i}", dk, 3) for i in range(6)) + pen("1100,530 1150,528 1210,540", dk, 4) + pen("1096,540 1140,534 1190,544", "#fff1dc", 3) + blob("1190,560! 1214,546 1232,530! 1226,556 1200,570!", "#f2f2f2", stroke=dk, sw=3)
    goose += blob("1064,564! 1072,544 1066,520 1052,516! 1040,520 1028,522 1018,520! 1030,504 1044,494 1060,496! 1084,500 1098,524 1098,546! 1084,560!", dk) + blob("1042,508! 1050,500 1060,506 1058,520! 1046,520!", "#ffffff") + rect(1060, 566, 170, 5, dk, 2) + pen("1086,578 1130,582 1120,598 1070,592", dk, 3) + path("M1040 596C1040 570 1056 568 1056 596M1034 598H1064", "none", stroke=dk, sw=3)
    sheet(k, b + px(shore_ + swells(110, 980, 524, 606, 60, "#3a5a8a", 7, 90, 2.4) + h + goose))
    name(k)
    big(k, digits(k), 103.6, 247.4)
    small(k, "BH", 257.6)
    tag(k, "BAYMEN'S HERITAGE", 155, 14.6, 138.4, 150, family="'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900", stroke="#a8c8ec", sw=2.4)
    tag(k, "BAYMEN'S HERITAGE", 155, 14.6, 138.4, 150, family="'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900")


@drawn(NJ, "Deborah Heart and Lung Center")
def deborah(k):
    b, r = "#1ea0dc", "#e23a5e"
    art = circle(0, 0, 31.6, "none", stroke="#1a3a5a", sw=7.4) + circle(0, 0, 31.6, "none", stroke=b, sw=6) + path("M-32 6H-3.4V34H-32Z", "#fbe98c") + path("M-3.4 -30H3.4V31.4L-3.4 31.4Z", b, stroke="#1a3a5a", sw=.7) + path("M3.4 28H14V31H3.4Z", b)
    hrt = "M-7 32C-7 14 -4 2 -14 -3.4C-22 -6 -28 0 -26 8C-36 6 -42 14 -37 22C-32 28 -20 30 -7 32Z"
    art += path(hrt, r, stroke="#7a1a30", sw=.8) + path("M-9.6 27C-10 16 -10 7 -15 3.6C-20 1.6 -22.6 6 -19.6 12L-9.6 27C-20 24 -30 24 -33 18.4C-34 13 -29 11 -23 14.6Z", "none", stroke="#fbe98c", sw=1.7, join="round")
    k_ = "'Hobo Std','Arial Narrow',Impact,sans-serif"
    sheet(k, g(art, 59, 74))
    name(k)
    k.over(lab(48, 119.4, "DEBORAH", 17.6, b, 65, k_, "800"), lab(48, 128.6, "Heart and Lung Center", 9.4, b, 66, "'Arial Narrow',Arial,sans-serif", "700"), lab(74, 101, "®", 5, b))
    small(k, "DH", 103.6)
    big(k, digits(k), 135.6, 279)
    tag(k, "Healing Hearts", 102, 18.6, 134.4, 149, family="'Hoefler Text',Palatino,Georgia,serif", weight="900")


@drawn(NJ, "Discover NJ History")
def history(k):
    gn, dg, rd, dk, gy = "#a9b594", "#76836a", "#d8202c", INK, "#b8bcc4"
    st = dict(stroke=dk, sw=3, join="round")
    box = dict(stroke=dk, sw=3)
    h = path("M56 270H292L304 330L300 420H56Z", rd, **st) + path("M56 196L120 174L160 250L140 280L56 290Z", "#8a1018", **st) + path("M120 174L290 206L304 246L296 300L150 282L112 260Z", "#7a8272", **st) + path("M118 172L294 206L296 216L122 184Z", gn, **st) + path("M112 262L150 286L308 322V332L148 298L110 274Z", gn, **st)
    for x, y, s in ((128, 206, 1), (200, 206, 1), (256, 220, .92)):
        h += path(f"M{x} {y + 78 * s}L{x + 2} {y + 26 * s}L{x + 24 * s} {y}L{x + 46 * s} {y + 28 * s}L{x + 44 * s} {y + 82 * s}Z", gn, **st) + rect(x + 11 * s, y + 28 * s, 23 * s, 42 * s, WHITE, stroke=dk, sw=2.4) + line(x + 11 * s, y + 49 * s, x + 34 * s, y + 49 * s, dk, 2.4)
    h += rect(140, 246, 22, 22, "#b46a3c")
    arch = lambda x, y, w, hh: path(f"M{x} {y + hh}V{y + w * .5}A{w / 2} {w / 2} 0 0 1 {x + w} {y + w * .5}V{y + hh}Z", gn, **st) + path(f"M{x + 4} {y + hh - 4}V{y + w * .5}A{w / 2 - 4} {w / 2 - 4} 0 0 1 {x + w - 4} {y + w * .5}V{y + hh - 4}Z", gy, stroke=dk, sw=2) + line(x + 4, y + hh * .55, x + w - 4, y + hh * .55, dk, 2.4)
    h += arch(60, 294, 30, 78) + rect(136, 326, 28, 66, gn, **box) + rect(141, 332, 18, 28, WHITE, stroke=dk, sw=2) + rect(141, 362, 18, 26, WHITE, stroke=dk, sw=2) + arch(206, 332, 32, 68) + arch(252, 340, 24, 62)
    h += path("M56 392L168 390L206 384L286 404L382 440L390 452L56 440Z", "#a86a58", **st) + rect(56, 436, 330, 110, rd) + rect(122, 442, 28, 100, gy, **box) + rect(200, 440, 34, 74, gn, **box) + rect(206, 446, 22, 62, WHITE, stroke=dk, sw=2) + path("M158 440L240 446V556H158Z", "#a81420", opacity=.6)
    h += path("M56 408L150 400L206 390L258 440L236 462L206 424L168 456H56Z", gn, **st) + path("M172 452L206 414L236 452Z", dg, stroke=dk, sw=2.4) + path("M78 556V452A34 34 0 0 1 144 452V556", "none", stroke=dk, sw=9) + path("M78 556V452A34 34 0 0 1 144 452V556", "none", stroke=gn, sw=5) + path("M236 436L390 444L394 460L236 458Z", gn, **st)
    h += rect(56, 440, 16, 110, gy, **box) + "".join(rect(x, 450, 9, 106, gn, stroke=dk, sw=2.4) for x in (70, 148, 160, 238, 266, 330, 374)) + rect(276, 474, 54, 54, WHITE, stroke=dk, sw=2.4) + rect(340, 476, 34, 50, WHITE, stroke=dk, sw=2.4)
    h += "".join(rect(a, 526, b - a, 26, gn, stroke=dk, sw=2.4) + "".join(line(x, 528, x, 550, dk, 1.8) for x in range(a + 5, b, 7)) for a, b in ((162, 200), (236, 272), (276, 380))) + rect(236, 552, 146, 28, "#c8ccd2", **box) + path("M84 540H140L150 590H56V566Z", "#8a8e96", **st) + "".join(line(60, y, 148, y, dk, 2.4) for y in (556, 568, 580)) + path("M176 552H214L226 586H178Z", "#8a8e96", **st) + line(178, 564, 220, 564, dk, 2) + line(178, 576, 224, 576, dk, 2)
    ground = path("M56 592C400 576 600 584 800 588C1000 566 1140 582 1260 592V640H56Z", k.lin([(0, "#d4ddc0"), (1, "#c2ccb0")]))
    sheet(k, px(ground + h))
    name(k)
    small(k, "ZZ", 89.6)
    big(k, digits(k), 130.6, 275)
    tag(k, "Discover NJ History", 134, 19.6, 138, 160.6, "#e0202c", "'Palatino Linotype',Palatino,Georgia,serif", "800")


def liberty(c="#8fd0c4", dk="#1f5a54", gold="#d89a7a"):
    """The Statue of Liberty from the front, torch up at the left: 82 wide, 270 tall, in reference pixels from her top left."""
    o = path("M8 76L14 24H22L26 60L34 92Z", c, stroke=dk, sw=2.4) + rect(10, 18, 16, 8, c, stroke=dk, sw=2) + path("M12 18C6 8 14 6 16 -4C24 4 28 10 24 18Z", gold, stroke=dk, sw=1.6)
    o += path("M20 74C30 96 40 100 46 96L64 96C72 100 78 110 76 124L82 130C80 146 72 154 66 158L66 200L62 262H4C10 210 16 160 16 124Z", c, stroke=dk, sw=2.6, join="round")
    o += oval(12, 15, c, 54, 86, stroke=dk, sw=2.4) + path("M42 78C46 70 62 70 66 78L64 82H44Z", c, stroke=dk, sw=2) + "".join(path(f"M54 74L{x} {y}", "none", stroke=dk, sw=2.6) for x, y in ((36, 66), (42, 58), (50, 54), (59, 54), (67, 58), (73, 66))) + path("M49 86H52M57 86H60M51 94H57", "none", stroke=dk, sw=2)
    o += "".join(pen(p, dk, 2) for p in ("26,96 22,150 10,256", "34,104 32,170 20,256", "46,104 60,130 66,156", "40,120 52,150 54,170", "60,160 46,200 32,256", "64,170 56,210 44,256", "30,130 44,170 48,186", "62,196 58,230 54,256"))
    return o + path("M62 120L78 116L82 146L66 152Z", c, stroke=dk, sw=2.2)


@drawn(NJ, "Liberty State Park")
def liberty_park(k):
    dk = "#5a3428"
    b, bl = "#c98e72", "#dba98e"
    wc = path("M50 1160C120 1090 180 1080 230 1110L370 1090C430 1110 470 1160 520 1220C480 1260 300 1260 200 1300H50Z", "#a8cc84") + path("M330 1190C520 1150 640 1200 780 1184C880 1170 1000 1200 1100 1190V1206H440Z", "#b4d49c") + path("M470 1206H1240V1300H820C700 1262 560 1240 470 1206Z", "#a4c8ec") + "".join(path(f"M{x} {y}q40 -10 {w} 0", "none", stroke="#ffffff", sw=5) for x, y, w in ((620, 1230, 90), (760, 1250, 120), (900, 1226, 90), (860, 1272, 140), (540, 1222, 50))) + path("M56 1070H230V1124H56Z", "#fbf6e4", stroke="#8a7a5a", sw=2) + path("M84 1080H106V1140H84ZM140 1076H226V1100H140Z", "#c98e72")
    rnd = random.Random(4)
    bush = "".join(circle(x, y, r, c) for x, y, r, c in ((rnd.uniform(66, 220), rnd.uniform(1096, 1190), rnd.uniform(9, 20), rnd.choice(("#8fbe5c", "#a8d074", "#7aa84c"))) for _ in range(70))) + "".join(circle(x, y, r, c) for x, y, r, c in ((rnd.uniform(340, 440), rnd.uniform(1100, 1210), rnd.uniform(8, 18), rnd.choice(("#8fbe5c", "#a8d074", "#7aa84c"))) for _ in range(50)))
    fl = "".join(line(x, y, x + 4, 1180 if x < 200 else 1090, "#8a8a92", 4) + g(ins.wave(0, 0, 100, 58, .1, 0, .8, "#e03c4c", WHITE, "#4a78c4", .42, True, .1), x, y + 8, s, rotate=r) for x, y, s, r in ((214, 820, 1.0, 24), (124, 826, 1.06, 22), (84, 890, .98, 24), (150, 950, .7, 28), (114, 970, .62, 26), (350, 898, .72, 14), (340, 950, .66, 26)))
    ped = path("M154 1174L186 1160L194 1140L214 1124H356L364 1140L388 1160L400 1186V1216H162Z", bl, stroke=dk, sw=3) + path("M154 1174L400 1186M186 1160H388M194 1140H372M214 1124H360", "none", stroke=dk, sw=2.4) + path("M224 1008H334L332 1034H336L344 1122H222L230 1034H226Z", b, stroke=dk, sw=3) + path("M230 1034H336M226 1090H342M232 1022H330", "none", stroke=dk, sw=2.4) + rect(264, 1050, 48, 30, bl, stroke=dk, sw=2.4) + "".join(line(x, 1052, x, 1078, dk, 3) for x in (276, 288, 300)) + path("M280 1160V1148A10 10 0 0 1 302 1148V1160Z", dk) + circle(288, 1022, 8, bl, stroke=dk, sw=2)
    term = path("M960 1184L964 1160H1008L1030 1140V1112L1040 1100L1044 1084L1052 1074L1060 1084L1064 1100L1074 1112V1140L1090 1160H1240V1240H960Z", b, stroke=INK, sw=2.4) + path("M964 1180L976 1150L1020 1148L1030 1170L1050 1130L1082 1150L1100 1166L1120 1156H1200L1224 1196H1098L1030 1186Z", "#2a2624") + "".join(rect(x, 1204, 9, 22, "#5a3428", 4) for x in range(968, 1236, 16)) + rect(1022, 1154, 16, 86, b, stroke=INK, sw=2) + rect(1026, 1166, 8, 10, WHITE) + "".join(path(f"M{x} 1172L{x + 7} 1160L{x + 14} 1172Z", b, stroke=INK, sw=1.6) for x in (1096, 1126, 1156, 1184)) + path("M960 1196H1240", "none", stroke=INK, sw=2) + rect(1046, 1092, 12, 40, b, stroke=INK, sw=2)
    sheet(k, px(wc + fl + bush + ped + term + g(liberty(), 250, 742), 28, 687))
    name(k)
    big(k, digits(k), 103.6, 247.4)
    small(k, "LS", 257.6)
    tag(k, "Liberty State Park", 146, 17.4, 138, 149, family="Optima,Candara,'Gill Sans',sans-serif", weight="500", style="italic")


@drawn(NJ, "Olympic Spirit")
def olympic(k):
    r = "#e22a4c"
    f = "'Arial Black','Helvetica Neue',Arial,sans-serif"
    art = "".join(lab(x, 72, c, 24, r, w, f, "900") for x, c, w in ((25.4, "U", 15), (50, "S", 15), (74.4, "A", 17)))
    rings = ((27.4, 85, "#0a6cb4"), (51.6, 85, INK), (75.8, 85, r), (39.5, 95.6, "#f3b830"), (63.7, 95.6, "#1f9a54"))
    art += "".join(circle(x, y, 10.2, "none", stroke=c, sw=2) for x, y, c in rings)
    sheet(k, art + rect(71.6, 123, 155, 22, r))
    name(k)
    k.over(lab(85, 121, "36 USC 380", 4.8, INK, 25, SANS, "700"))
    big(k, digits(k), 102.6, 245.6)
    small(k, "US", 255.6)
    tag(k, "Olympic Spirit", 116, 16.4, 138.4, 149.4, "#fdf6c8", weight="700")


@drawn(NJ, "Organ Donor")
def donor(k):
    gr, dk, lt = "#4f8f58", "#14281c", "#a8cc9a"
    lf = lambda x, y, l, w, r: g(flora.leaf(l, w, gr, dk, dk), x, y, 1, rotate=r)
    rib = k.lin([(0, "#1a2c20"), (.5, "#3a6a4a"), (.75, "#c8d8c0"), (1, "#1f3a2a")], x2=1, y2=0)
    art = path("M296 878L336 824L344 852L374 846L330 906Z", rib, stroke=dk, sw=3) + lf(110, 950, 90, 44, -30) + lf(300, 1010, 110, 50, 52) + lf(120, 1080, 100, 56, 200) + path("M84 1008C80 1040 96 1070 130 1078L120 1100C88 1090 72 1050 78 1010Z", rib, stroke=dk, sw=3)
    art += pen("232,1020 222,1070 196,1130 196,1190 214,1270", dk, 13) + pen("232,1020 222,1070 196,1130 196,1190 214,1270", "#b4704a", 7) + lf(196, 1160, 130, 62, 70) + lf(196, 1196, 140, 70, 108) + lf(210, 1150, 60, 34, 20)
    art += path("M130 1070C160 1092 210 1090 260 1066C300 1046 330 1036 356 1050C390 1070 392 1110 376 1150C366 1172 340 1186 320 1180C350 1160 366 1130 352 1104C336 1084 300 1096 262 1110C206 1130 150 1126 118 1108Z", rib, stroke=dk, sw=3) + path("M64 1230L110 1228L160 1210L150 1240L96 1276L100 1250Z", rib, stroke=dk, sw=3)
    bud = lambda x, y, s, r: g(blob("0,0! -20,-20 -16,-50 0,-66! 16,-50 20,-20!", "#e87a5a", stroke=dk, sw=3) + blob("0,0! -24,-14 -26,-40 -12,-54! -10,-30!", gr, stroke=dk, sw=3) + blob("0,0! 24,-14 26,-40 12,-54! 10,-30!", gr, stroke=dk, sw=3) + pen("0,-6 0,-50", "#f7d27a", 4), x, y, s, rotate=r)
    art += bud(160, 1226, 1, -40) + g(flora.rose("#f6b878", "#fde0a8", "#5a2418", "#e88e62"), 200, 946, 4.15)
    art += path("M1226 928C1206 930 1210 960 1220 990L1236 1046L1222 1040L1216 1050L1212 1000C1208 960 1204 930 1226 924C1248 930 1246 960 1236 990L1218 1050L1226 1090C1244 1120 1236 1160 1222 1190L1204 1210C1220 1160 1226 1130 1212 1100L1206 1050L1226 980C1236 956 1238 932 1226 928Z", rib, stroke=dk, sw=2.4) + bud(1160, 1252, 1, -6) + bud(1170, 1262, .9, 62) + bud(1150, 1262, .7, -50) + path("M1056 1240L1130 1238L1134 1256L1060 1274L1078 1256Z", rib, stroke=dk, sw=2.4)
    sheet(k, px(art, 26, 687, 4.17))
    name(k)
    k.over(lab(49.6, 98.6, "Donate Life", 10.4, WHITE, 43, "'Lucida Calligraphy','Apple Chancery',cursive", "500", rotate=-10))
    small(k, "DL", 103.4)
    big(k, digits(k), 135.6, 279.6)
    tag(k, "Organ Donors Save Lives", 143, 13.8, 134, 154, family=SERIF, weight="500")


@drawn(NJ, "Pinelands")
def pinelands(k):
    g1, g2, dk = "#3f9a56", "#86b48a", "#2f6a42"
    art = "".join(g(flora.needles(n, l, g1, sp, s, 4.6, 0, g2), x, y, 1, rotate=r) for x, y, n, l, sp, s, r in ((146, 236, 15, 230, 74, 1, 10), (146, 250, 9, 130, 60, 2, -80), (150, 316, 14, 280, 28, 3, 74), (130, 330, 8, 100, 60, 4, -100), (128, 420, 6, 90, 40, 5, -60)))
    art += pen("146,240 134,330 138,430", "#b08a64", 17) + pen("142,250 130,340", "#8a6644", 4) + pen("170,430 230,360 320,332 356,360", "#c49a74", 8) + pen("170,420 220,392 262,420", "#c49a74", 7)
    lf = lambda x, y, l, w, r, c="#6fb07a": g(flora.leaf(l, w, c, dk, dk, veins=0), x, y, 1, rotate=r)
    art += lf(240, 350, 130, 50, -52) + lf(250, 348, 165, 56, 34) + lf(270, 350, 126, 42, 72) + lf(206, 378, 96, 48, -52) + lf(214, 392, 100, 34, -84) + lf(250, 380, 50, 30, 118)
    art += "".join(g(flora.berry(20), x, y) for x, y in ((228, 416), (252, 418), (284, 434), (328, 432), (336, 378), (366, 362), (384, 410))) + g(flora.berry(22) + circle(0, 0, 9, "#9cc4ec") + star(0, 0, 8, "#0f3a78"), 358, 390)
    art += pen("300,600 290,540 360,470 350,440", g1, 7) + pen("270,560 340,540 400,560", g1, 6) + pen("230,600 330,610 440,606", g1, 7)
    for i, (x, y, r) in enumerate(((352, 480, 10), (336, 480, -60), (362, 492, 80), (380, 500, 40), (300, 520, -50), (320, 500, 30), (292, 540, -80), (300, 560, 60), (270, 576, -40), (246, 590, -60), (260, 604, 90), (300, 604, 20), (420, 604, 30), (440, 606, 80), (400, 606, -30), (236, 560, 10), (330, 560, 20), (310, 590, 110))):
        art += lf(x, y, 46, 18, r, "#8fc49a" if i % 2 else "#5aa86c")
    art += g(oval(21, 27, "#d8203c", 0, 0) + oval(6, 8, "#f59aa4", -5, -9), 408, 536, rotate=-20) + g(oval(21, 27, "#d8203c", 0, 0) + oval(6, 8, "#f59aa4", -5, -9), 378, 584, rotate=8) + g(flora.pinecone("#b0906a", "#6f543a", "#d2b894"), 166, 520, 3.9, rotate=12)
    art += "".join(pen(p, c, 6) for p, c in (("854,514 960,518 1090,550", g1), ("830,550 960,548 1090,556", "#9cc8a0"), ("834,598 960,592 1090,562", g1), ("918,608 1020,602 1130,600", g1), ("976,602 1040,580 1100,566", "#9cc8a0")))
    f, fd, br = "#4fa06a", "#2f7a4a", "#b89a84"
    frog = blob("1096,520! 1100,500 1120,488 1140,494! 1170,506 1200,520 1222,544! 1232,560 1222,580 1204,580! 1190,584 1150,586 1134,576! 1120,570 1116,550!", f, stroke=fd, sw=2) + blob("1092,506! 1086,514 1090,526 1104,534! 1112,556 1120,576 1140,584! 1130,560 1126,534 1118,520!", br) + blob("1140,582! 1150,560 1180,546 1216,552! 1232,566 1224,582 1200,586! 1170,592 1150,592!", "#6fb884", stroke=fd, sw=2) + blob("1130,600! 1170,592 1210,582 1226,560! 1232,574 1210,594 1160,612! 1130,614!", br)
    frog += pen("1112,540 1130,560 1120,576 1092,560", br, 11) + pen("1112,540 1130,560 1120,576 1092,560", f, 5) + oval(12, 12, f, 1128, 502) + oval(8, 9, "#17130f", 1121, 514) + circle(1119, 511, 2.4, WHITE) + pen("1118,520 1144,540 1190,552", "#6a4a3a", 4)
    sheet(k, px(art + frog, 30, 25, 4.15))
    name(k)
    small(k, "PL", 103.4)
    big(k, digits(k), 135.6, 279.6)
    tag(k, "Pinelands", 77.6, 17, 139, 150.6, family="'Times New Roman',Times,serif", weight="800")
