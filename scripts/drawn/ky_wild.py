"""Kentucky Special License Plates from Law Enforcement Memorial to Zeta Phi
Beta: wildlife, health, safety and clubs. The Masonic compass, POW/MIA badge,
whitetail, strutting turkey and fraternity crests are the shared ones."""

import math

import emblems as em
import greek as gk
import insignia as ins
import motifs as mo
from emblems import ellipse
from insignia import arc_text
from kit import OLDSERIF, SANS, SERIF, circle, g, line, path, poly, rect, star, text
from ky import COPPER, FUT, HAND, INK, WHITE, blob, clip, grass, ky_shape, lab, panel, pen, plate, sm, small_caps
from ky_special import GROT

ARIAL_BLACK = "'Arial Black'," + SANS
PAL = "Palatino,'Book Antiqua'," + SERIF
BANK = "Impact,'Bebas Neue','Arial Narrow'," + SANS


@plate("Law Enforcement Memorial", "#c5eafc", sx=(97, 284))
def law_enforcement(k):
    b, gn = "#0a77c4", "#5cb562"
    k.add(blob("45,38.6! 46,43 50,46 58,46 64,44! 72,53.6! 68,58 66,63 69,70 72,78 72,88 67,97 58,103 49,107 45,111.4! 41,107 32,103 23,97 18,88 18,78 21,70 24,63 22,58 18.4,53.6! 26,44! 32,46 40,46 44,43", b, stroke=INK, sw=1.4))
    k.add(pen("15,111 28,89 42,76 56,66.6 67,62.6", INK, 3.4), pen("15,111 28,89 42,76 56,66.6 67,62.6", gn, 1.8), pen("29,88 38,85 48,86 54,86.6", INK, 1), pen("28,89 22,83 18,78", INK, 1))
    k.add(blob("50,87! 54,83 60,83 63,81.4! 61,86 56,88", gn, stroke=INK, sw=1), blob("18,79! 12.6,74 13,69 15.4,65! 16,70 19,74", gn, stroke=INK, sw=1))
    k.add(blob("70,60! 72,54 78,50 85,49.6! 84.6,54 88.6,57 87,60! 89,63 88,66! 86,68 87,72! 80,72 73,69", "#ee2430", stroke=INK, sw=1.2), blob("67,62! 65.6,57 70,53 75,48! 75,54 71,59! 72,65 78,65 84,66! 78,68 74,67.6! 73,71 77,74! 71,72 66.6,66", gn, stroke=INK, sw=1.1))
    k.over(lab(150, 137.6, "REMEMBERING FALLEN OFFICERS", 14, INK, 151, GROT, "800"))


@plate("Lexington Sporting Club", "#050505", "#21a84b", sx=(92, 284), ink="#21a84b", decal_ink=WHITE)
def lexington_sc(k):
    c = "#21a84b"
    k.add(path("M27.6 35.6 L80.6 35.6 L80.6 86 C80.6 102 70 113 54 121.6 C38 113 27.6 102 27.6 86 Z", "none", stroke=c, sw=1.3), lab(54, 51.6, "LEXINGTON", 13.6, c, 41, BANK, "400"))
    k.add(blob("47,55! 52,53 58,54 61.6,52.4! 62,54.6! 65.4,58 66.6,63 65.6,68! 62,70 60,73! 63,78 64.6,84 63,90 59,94! 59,97 62,99.6! 58,102 57,106 56.4,110.6! 50.6,110.6! 51,108 54,107! 54,103 56,99.6! 52,97 50.6,92! 51,87 48,82! 44,80 43,77.6! 38,77.6 36,80! 37,84 "
                 "34,85.4! 33.6,79 34,74.6! 40,73.6 47,73! 47.6,67 51,64 54,62! 52,60 49.6,60! 47,58.6", c))
    k.add(blob("33.6,60! 37,60 40,60.4 42.6,63 46,66! 44,69 43.6,70! 40,67 38.6,63.6! 37,64.6 37.4,67! 34.6,67.6! 33.6,64", c), blob("41,83! 45,82.4 48,84! 48.6,88 45,91.6 42.6,94! 46,96 49.4,98.6! 47,100! 42,99 39,99.6! 36.6,98.6 37.4,96.6! 40,96 42.6,91.6 41.6,88!", c),
          blob("76,65! 71,62.6 67,65 65,70 67,75 69,79 69,85 66,91 62.6,94! 68,95 73,91 75,85 74,79 71,74 70.4,70! 72,66.6", c), text(47, 106, "S", 7, c, "700", BANK), text(62.6, 106, "C", 7, c, "700", BANK))
    k.add(pen("55.6,56.4 58,56.6", "#050505", .8), pen("48,57.4 50.4,58", "#050505", .5))
    k.over(lab(150, 130, "LEXINGTON SPORTING CLUB", 13.4, c, 108, BANK, "400"), lab(150, 138.6, "KENTUCKY’S SOCCER CLUB", 8.6, c, 78, BANK, "400"))


@plate("Linemen", lambda k: k.lin([(0, "#8fb2e4"), (.12, "#d9e6f8"), (.3, "#a9c2ec"), (.55, "#93a9de"), (1, "#a3b2e2")], 0, 0, 1, .2), WHITE, decal=True, sx=(93, 284), head_edge="#1d2436", ink=INK)
def linemen(k):
    c = "#07080c"
    k.add(panel(k, rect(6, 7, 90, 140, k.rad([(0, "#f4f9ff", .95), (1, "#f4f9ff", 0)], .75, .45, .45))))
    k.add(panel(k, "".join(line(a, b, d, e, c, w) for a, b, d, e, w in ((0, 32, 34, 44, .9), (58, 43, 120, 48, .5), (10, 5, 60, 8, .5), (0, 134, 32, 132, .5), (55, 90, 68, 93, 1), (56, 98, 66, 102, 1.4), (22, 42, 36, 46, 1), (24, 60, 36, 60, 1)))))
    k.add(panel(k, path("M35 0 L57 0 L58 20 L59 45 L56 60 L54 96 L57 105 L52 143 L32 143 L34 80 Z", c) + "".join(rect(56, y, 3.6, 3, c, 1) for y in (12, 19, 26, 33))))
    # the man on the left, seen from behind the crossarm
    k.add(panel(k, blob("0,24! 8,20 13,17! 15,13.6 20,13 25,15 28,20 27,26 24.6,29! 23,31 27,36 33,41 38,45! 37,48.6! 30,45 24,41! 26,50 24,57! 30,58 36,56! 36,60 30,64! 32,74 34,84 37,91! 34,95 30,94! 28,84 24,75 18,66 8,60 0,56!", c)))
    # the climber on the right
    k.add(panel(k, blob("74,68! 75,63 80,60.6 85,63 87.4,68! 85.6,71 86,75 85,78! 88,82 89,90 87.4,98! 90,103 88,109! 85,111 82,109! 81,114 79,118! 77,116 77.6,109! 73,110 68,115 62,120 58,128 54,134 48,136! 48,126 53,118 58,110! 63,105 69,99 72,93! 70,88 72,83! 67,85 63.6,83 62,79! "
                             "60,74 58,67! 60,65.6 62,68 64,75! 65,72 66,68! 68,69 67.6,75 69,79! 73,78 75,76! 74,72", c)))
    k.add(panel(k, pen("76,111 77,122 74,128", c, .7) + pen("78,112 80,124", c, .7)))
    k.over(lab(151, 133.6, "Power For Your Community", 12.4, INK, 133, OLDSERIF, "700"))


@plate("Louisville Zoo", lambda k: k.lin([(0, "#2a8fd0"), (.3, "#3b9dda"), (.62, "#a6cdee"), (1, "#cfe4f8")], 0, 0, 1, 0), WHITE, sx=(94, 284), head_edge="#0c1a26", ink=INK)
def louisville_zoo(k):
    lt, md, dk = "#e3effc", "#a9cdf0", "#4aa0dc"
    k.add(panel(k, blob("46,84! 56,74 70,70 80,66! 78,80 72,96 68,110 78,128 84,146! 60,146!", "#08324e", opacity=.75) + blob("4,2! 40,2 30,8 14,14 6,30!", "#0f3c5c")))
    body = "0,20! 12,14 24,11 34,8 46,10 58,18 66,26 74,33 80,38 82,42 79,48 80,54 78,58! 84,56 86,60 80,68 70,72 58,74 50,78! 48,86 56,98 64,112 72,128 76,146! 0,146!"
    d = sm(body)
    k.add(panel(k, path(d, lt)))
    k.add(panel(k, clip(k, d, blob("0,120! 20,126 44,128 60,134 74,140! 74,150! 0,150!", dk, opacity=.8) + blob("0,136! 24,138 40,144 30,150! 0,150!", "#0f3c5c") + blob("16,26 24,40 28,56 34,70 42,80 34,86 26,76 20,60 14,44", md) + blob("28,62 40,66 46,74 42,84 34,92 28,82", dk, opacity=.75) +
                        blob("52,52 62,58 76,58 86,58 80,70 64,74 52,72 46,62", md) + blob("62,56 74,58 82,60 76,68 64,68", dk, opacity=.6) + blob("0,60! 12,70 20,86 34,96 50,100 62,112 70,126! 74,146! 60,146! 48,122 30,110 12,100 0,96!", md, opacity=.8) +
                        blob("40,96 54,104 64,120 60,126 48,116", dk, opacity=.55) + blob("46,22 56,26 64,34 58,36 48,30", md, opacity=.7) + "".join(pen(f"{x},{y} {x + 5},{y + 9}", dk, .8, opacity=.6) for x, y in ((8, 104), (16, 108), (24, 112), (32, 116), (40, 120), (12, 118), (20, 120), (30, 100), (6, 84), (14, 90), (22, 60), (30, 48), (36, 56))))))
    k.add(blob("15,30! 16,23 22,20.6 27,25 27,33 23,37 18,36!", lt, stroke=md, sw=1), blob("19.4,28 22.6,24.6 24.4,29 22,33.4", "#0a1c2a"), blob("46.6,34.6! 49,30.6 53,30.6 55,33.4 52,36 48.6,36.6", "#0a1218"), circle(51.4, 32.4, .8, lt),
          blob("66,40! 70,36.4 77,36.6 82,40 82.4,44.6 78,49 76,53 70,57! 64,58.6 59,56.6! 62,54 68,52.6! 67,47", "#0a1218"), pen("59,56.6 66,57 74,60", "#0a1218", .8))
    k.over(lab(151, 134.6, "GO WILD! SUPPORT OUR ZOO", 10.6, WHITE, 150, "Skia,'Trebuchet MS'," + SANS, "900", stroke=WHITE, sw=2), lab(151, 134.6, "GO WILD! SUPPORT OUR ZOO", 10.6, INK, 150, "Skia,'Trebuchet MS'," + SANS, "900"))


def cloud(x, y, s, c=WHITE, o=.9):
    return g(blob("-22,6! -20,0 -13,-2 -10,-8 -2,-11 6,-9 9,-4 16,-4 21,1 23,6!", c, opacity=o), x, y, s)


@plate("Masonic Order", lambda k: k.lin([(0, "#9aa8cc"), (.4, "#b9c3dd"), (1, "#8792ba")]), "#1d5596", decal=True, sx=(97, 284), ink="#1d5596", decal_ink="#1d5596")
def masonic(k):
    ray = k.lin([(0, "#ffffff", .75), (1, "#ffffff", 0)])
    k.add(panel(k, "".join(poly([(92, 2), (100, 2), (x + w, 118), (x, 118)], ray) for x, w in ((-40, 24), (10, 20), (56, 26), (110, 30), (168, 34), (236, 40))) + rect(60, 0, 80, 60, k.rad([(0, "#ffffff", .9), (1, "#ffffff", 0)], .45, .1, .6))))
    k.add(panel(k, cloud(268, 76, 1.5) + cloud(286, 60, 1.2) + cloud(200, 112, .9, o=.8) + cloud(236, 90, .9, o=.7) + cloud(20, 126, 1.3, "#e6eaf4") + cloud(70, 134, 1.4, "#dfe4f0", .8) + cloud(150, 138, 1.6, "#dfe4f0", .6)))
    k.add(g(em.compass("#e6a91c", "#1d4a8a"), 48.6, 76, 1.12))
    k.over(lab(150, 136, "MAKING GOOD MEN BETTER", 13, "#1d5596", 151, SANS, "800"))


@plate("Mental Health Awareness", "#3d7d3b", WHITE, sx=(93, 284))
def mental_health(k):
    k.add(line(16.6, 53, 26.6, 110, "#e8dcc0", 1.5), blob("15,51 17,49 18.4,51 17,54", "#e8dcc0"))
    d = sm("18,54! 26,50 36,51 46,53 56,53 66,51 77,51! 80,64 83,78 86,91! 76,93 66,91 56,88 46,88 38,92 25,99!")
    k.add(clip(k, d, rect(10, 40, 90, 70, "#2f9e41") + blob("10,40! 50,40! 62,60 66,96! 10,110!", "#46b24c") + blob("10,64! 30,66 46,76 54,110! 10,110!", "#1f6f34") + blob("10,80! 26,76 36,84 40,110! 10,110!", "#12301c") + blob("52,40! 90,40! 92,100! 74,98! 66,76 52,50", "#f1d428") + blob("60,40! 72,40! 84,98! 76,98!", "#f8e66a", opacity=.7)),
          path(d, "none", stroke="#1c4a24", sw=.6))
    k.over(lab(150, 134, "MENTAL HEALTH AWARENESS", 14, "#f3dc2c", 149, "Didot,'Bodoni 72'," + OLDSERIF, "800"))


@plate("Never Alone Nick", lambda k: k.lin([(0, "#0d0b18"), (.4, "#1c1740"), (1, "#33246e")]), WHITE, sx=(93, 284))
def never_alone(k):
    k.add(circle(49.6, 67.6, 35.4, "#060608", stroke=WHITE, sw=1), clip(k, "M23 64 A26.6 26.6 0 0 1 76.4 64 L76.4 80 L23 80 Z", rect(20, 40, 60, 40, k.lin([(0, "#2a1244"), (1, "#7a4a9e")])) + blob("15,74! 22,68 28,63 34,65 40,60 46,56 50,54.6 54,58 60,62 66,66 72,63 78,70 84,74! 84,90! 15,90!", "#060608")))
    k.add(blob("50,54.6! 53,57 56,60 61,62.6! 60,66 64,69! 60,69 62,75! 57,70 55,75! 52,69 49,74! 46,69 42,76! 44,68 40,70! 42,64 46,60", WHITE), blob("30,68! 34,65 38,63! 36,69 38,74! 33,72 31,75!", WHITE), blob("66,68! 72,64! 74,70 78,73! 71,72 70,74!", WHITE), pen("15,74 22,68 28,63 34,65 40,60 46,56 50,54.6 54,58 60,62 66,66 72,63 78,70 84,74", WHITE, .8))
    k.add(arc_text("NEVER ALONE", 28.6, 0, 7.2, WHITE, span=140, family=FUT, weight="900", cx=49.6, cy=67.6))
    for i, (w, n) in enumerate((("NICK", 12), ("RUCKER", 19), ("FOUNDATION", 33))):
        k.add(lab(49.6, 82.4 + i * 4.8, w, 4.8, WHITE, n, FUT, "800"))
    k.add(lab(49.6, 98.6, "EST.2021", 4.2, WHITE, 21, FUT, "800"))
    did = "Didot,'Bodoni 72'," + OLDSERIF
    k.over(lab(50.6, 113.4, "STIGMA KILLS", 7.4, WHITE, 43, did, "800", style="italic"), lab(52, 121.4, "SILENCE IS DEADLY", 7.4, WHITE, 57, did, "800", style="italic"), lab(151, 136.4, "FENTANYL CHANGES EVERYTHING", 11.6, WHITE, 148, did, "800", style="italic"))


@plate("Norton Children's Hospital", lambda k: k.lin([(0, "#ffffff"), (.35, "#ffffff"), (1, "#f6a368")]), "#1b62ad", decal=True, sx=(99, 284))
def norton(k):
    r, o, b, gn, i = "#ee3e44", "#f58431", "#0f62b2", "#0f9a72", INK
    d = sm("0,46! 6,38 16,31 30,27 46,27 62,30 76,38 86,50 92,64 92,78 86,92 76,106 68,116! 64,124! 64,146! 46,146! 46,126! 40,120 24,112 0,97!")
    k.add(panel(k, path(d, i, stroke=i, sw=2)))
    k.add(panel(k, blob("0,48! 6,41 10,37! 12,50 13,58! 6,58 0,62!", "#167f8f") + blob("12,36! 20,32 30,29.6! 34,40 36,46! 28,48 15,56! 13,46", o) + blob("33,29! 41,27.6 50,28.6! 56,38 59,44! 50,45 39,46.4! 35,38", b) + blob("53,29! 63,32 72,38! 75,44 76,48! 68,46 61,44.6! 58,36", r) +
                blob("74,39.6! 84,50 90,63 90.6,77 85,90 75,104 68,113! 64,112! 71,99 78,88 82,75 82,62 78,48", gn) + blob("0,86! 7,92 20,103 38,116! 36,117.4! 20,110 0,98!", r)))
    k.add(panel(k, blob("0,62! 14,58 30,50 50,47.6 68,48.6 78,53 80,64 78,78 70,90 58,91 40,94 26,102! 14,94 4,86 0,82!", WHITE, stroke=i, sw=1.6)))
    k.add(panel(k, path("M27 104 L35 98 L42 112 L38 114 Z", "#167f8f") + path("M37 97 L47 94 L49 112 L43.6 112.4 Z", o) + path("M49 93.6 L58 93 L55.6 112 L51 112 Z", b) + path("M60.4 92.6 L69 92 L62 111 L57.4 112 Z", r) + blob("42,117! 52,115 66,114! 64,121 50,124 45,122", b) + path("M47 126.6 L54 126 L55 143 L48 143 Z", "#167f8f") + path("M56 126 L62.6 125 L62.6 143 L57 143 Z", b)))
    for ch, x, y, s, c, a in (("J", 20, 72, 17, r, -8), ("u", 29.6, 71, 14, b, -4), ("s", 37, 69, 13, o, -8), ("t", 43.4, 66, 14, b, -10), ("f", 15, 86, 13, gn, -4), ("o", 20.6, 86, 12, r, 0), ("r", 27, 84.6, 12, b, -4), ("K", 37, 86, 20, r, -14), ("i", 46, 81, 14, b, -8), ("d", 53, 79, 15, o, -4), ("s", 62.4, 75, 14, gn, -8)):
        k.add(g(text(0, 0, ch, s, c, "900", HAND), x + 1.6, y, 1, rotate=a))
    k.add(text(71, 62.6, "SM", 3.4, INK, "700", SANS))
    k.over(lab(105, 131, "Norton", 8.4, INK, 24, FUT, "500"), lab(147, 131, "Children’s", 9.6, INK, 56, FUT, "800"), lab(192.6, 131, "Hospital", 8.4, INK, 29, FUT, "500"), lab(151, 138, "Supported by the Children’s Hospital Foundation", 4.8, INK, 108, SANS, "600"))


@plate("Off-Highway Vehicles for Kentucky", "#151515", "#fbae1c", sx=(92, 284), ink="#fbae1c")
def ohv4ky(k):
    lug = "M-9 -8 L-1 -9 L0 -2 L8 -3 L9 4 L2 7 L1 2 L-7 3 Z"
    out = ""
    for i in range(10):
        for j in range(4):
            out += g(path(lug, "#6b6b6b" if j < 3 else "#4a4a4a"), 14 + i * 14 - j * 3, 122 - i * 15 + j * 17, 1.02, rotate=-28 if j % 2 else 30)
    k.add(panel(k, clip(k, "M0 60 L60 0 L170 0 L150 40 L110 70 L96 110 L70 150 L0 150 Z", out)))
    k.add(panel(k, rect(90, 0, 210, 150, k.lin([(0, "#151515", 0), (.35, "#0b0b0b", .92), (1, "#0b0b0b", 1)], 0, 0, 1, 0)) + "".join(pen(p, "#6a6a6a", .5) for r in range(6) for p in (f"{198 + r * 9},7 {206 + r * 9},{20 - r} {232 + r * 6},{28 - r * 3} {262 + r * 3},{22 - r * 3} 293,{34 - r * 5}",
                                                                                                                                                                    f"{270 + r * 3},146 {262 + r * 4},{120 - r * 2} {276 + r * 2},{100 - r * 3} 293,{92 - r * 5}")) +
                "".join(pen(p, "#4a4a4a", .5) for r in range(4) for p in (f"{250 - r * 4},{70 + r * 3} {262},{60 - r * 3} {276 + r * 3},{70} {268},{84 + r * 3} {250 - r * 4},{70 + r * 3}",))))
    k.add(ky_shape(11.4, 54, 80, "#fbae1c"))
    k.over(lab(148, 136.4, "OHV4KY", 23, "#fbae1c", 113, FUT, "900"), lab(149, 141.4, "OFF-HIGHWAY VEHICLES FOR KENTUCKY", 4.8, "#fbae1c", 112, FUT, "800"))


@plate("Omega Psi Phi Fraternity", lambda k: k.lin([(0, "#5b4a9e"), (.26, "#5d4b9c"), (.6, "#e6cd84"), (.75, "#e0c77c"), (1, "#c3a85a")], 0, 0, 1, 0), INK, sx=(98, 284))
def omega_psi_phi(k):
    k.add(g(gk.omega_crest(letters=False), 50, 74, 1.0))
    k.over(lab(152, 124, "Omega Psi Phi Fraternity, Inc.", 13, "#5a3f94", 173, FUT, "500"), lab(149, 134.6, "Friendship Is Essential to the Soul", 9.4, "#5a3f94", 133, SANS, "500"))


@plate("Operation Lifesaver", sx=(98, 284), decal=True)
def operation_lifesaver(k):
    fade = k.lin([(0, "#ffffff", 0), (.55, "#ffffff", 0), (1, "#ffffff", 1)], 0, 0, 1, 0)
    art = rect(0, 0, 100, 122, k.lin([(0, "#ead9b4"), (.2, "#c9cf8c"), (.5, "#9bb75e"), (.8, "#a9b878"), (1, "#e6e6d2")])) + mo.foliage(((8, 8, 26, 60, 20), (42, 8, 58, 30, 20), (8, 60, 30, 74, 16)), "#6f8f3e", 5, (2, 6))
    art += rect(0, 84, 100, 5, "#8a7f6a") + rect(28, 78, 72, 6, "#2f2a28")
    art += path("M40 52 L42 49 L70 49 L72 52 L100 52 L100 77 L34 77 L34 66 L37 64 Z", "#c8202c") + rect(37, 66, 63, 9, "#b9b8b8") + path("M34 70 L46 70 L46 82 L30 82 L30 76 Z", "#c8202c") + rect(42, 52, 5, 6, "#dfeaf0", .6) + rect(49, 52, 5, 6, "#dfeaf0", .6) + rect(60, 52, 6, 6, "#dfeaf0", .6)
    art += circle(41, 63, 1, WHITE) + circle(44, 63, 1, WHITE) + rect(56, 47.6, 6, 2, "#c8202c") + "".join(circle(x, 82, 2.4, "#1a1a1a") for x in (54, 61, 78, 85, 92)) + rect(72, 58, 28, 1, "#8e1620")
    art += "".join(rect(0, y, 100, 1.2, "#eceae2") for y in (92, 95.6, 99.2, 109, 113)) + "".join(rect(x, 90, 1.4, 12, "#dcdad0") for x in range(6, 100, 11)) + "".join(rect(x, 107, 1.6, 11, "#f4f2ea") for x in range(2, 100, 14))
    k.add(panel(k, art + rect(0, 0, 100, 122, fade)))
    k.add(blob("20,9 28,14 36,9 37,14 32,18 36,24 34,32 24,32 19,28 20,22 24,18 18,14", WHITE), line(20, 11, 35, 24, INK, 3), line(35, 11, 20, 24, INK, 3), line(27.4, 17, 27.4, 34, INK, 1.8), line(21, 28.6, 34, 28.6, INK, 1.2), circle(22, 29, 2.7, "#d8222e", stroke=INK, sw=.9), circle(33, 29, 2.7, "#9aa0a6", stroke=INK, sw=.9))
    k.add(rect(9.6, 34, 35.6, 11.6, WHITE, 1.4), lab(27.4, 39.4, "OPERATION", 4.9, "#d8222e", 33, SANS, "900"), lab(27, 44.6, "LIFESAVER", 4.9, "#d8222e", 33, SANS, "900"), lab(27, 50, "Kentucky", 4.6, WHITE, 21.6, SANS, "700"))
    k.add(panel(k, rect(0, 119, 300, 2, INK) + rect(0, 121, 300, 30, "#eccb2a")))
    k.over(lab(113, 136.4, "See Tracks?", 14.6, INK, 62, GROT, "600"), lab(185, 136.4, "THINK TRAIN!", 14.6, INK, 77, GROT, "900"))


def tulip(x, y, s, c):
    return g(blob("-13,-22! -5,-17 6,-8 9,4 5,16 -2,21! -10,18 -16,6 -13,-8", c) + blob("-28,-15.4! -22,-13 -17,-11! -20,2 -18,12 -9,21! -18,18 -24,0", c) + blob("13,-22! 9,-20 2,-14! 10,-8 13,4 11,12 6,18! 14,12 17,0 14,-10", c) + blob("27,-15! 21,-14 16.6,-12! 18,-2 18,8 14,15! 20,10 24,0", c), x, y, s)


@plate("Parkinson's Awareness", sx=(84, 262))
def parkinsons(k):
    r = "#d3213d"
    k.add(tulip(40, 31, .56, "#f8d3d8"), lab(39, 29, "NATIONAL", 4.6, INK, 33, FUT, "800"), lab(39.6, 34, "PARKINSONS", 5.8, r, 45, SANS, "900"), lab(39, 38.8, "INSTITUTE", 4.6, INK, 33, FUT, "800"))
    k.add(tulip(40, 75, .96, r), tulip(39.6, 119.6, .42, r), arc_text("RED TULIP", 12.4, 0, 3.6, r, span=92, family=SANS, weight="900", cx=39.6, cy=120), arc_text("FOR PARKINSON’S AWARENESS", 11.8, 180, 2.9, r, span=214, family=SANS, weight="800", inside=True, cx=39.6, cy=120))
    k.over(lab(150, 130.6, "Parkinson’s Awareness", 13.4, INK, 149, FUT, "900"), lab(150, 138.6, "Fighting Back Against Parkinson’s · Red Tulip for Parkinson’s", 5.2, INK, 149, SANS, "700"))


@plate("Phi Beta Sigma", "#14498e", WHITE, sx=(82, 284), decal_ink=WHITE)
def phi_beta_sigma(k):
    k.add(g(gk.sigma_crest("#14498e", WHITE), 43, 79, 1.26).replace('fill="#14498e"', 'fill="#14498e"'))
    k.over(lab(161, 126, "PHI BETA SIGMA FRATERNITY, INC.", 10.6, WHITE, 166, FUT, "700"), lab(159, 136.6, "BROTHERHOOD | SCHOLARSHIP | SERVICE", 8.4, WHITE, 132, GROT, "800", style="italic"))


@plate("POW-MIA", "#050505", WHITE, sx=(93, 284))
def pow_mia(k):
    k.add(ins.pow_mia(9.6, 34, 1.34, "#050505"))
    k.over(small_caps(150, 134, "NEVER FORGOTTEN", 15.4, WHITE, 151, COPPER, "600", 1))


@plate("Promote Peace", lambda k: k.lin([(0, "#5a7f94"), (.3, "#d9a27a"), (.46, "#f3c27a"), (.55, "#7fb0bc"), (1, "#5a86a0")]), WHITE, sx=(94, 284), ink=WHITE, edge="#2a5a72")
def promote_peace(k):
    k.add(panel(k, rect(0, 0, 300, 70, k.lin([(0, "#3f7da0"), (.35, "#8aa0a4"), (.7, "#eaa766"), (1, "#f6cf7a")])) + rect(0, 70, 300, 80, k.lin([(0, "#e8b070"), (.3, "#6fa6b8"), (1, "#3f6f8c")]))))
    k.add(panel(k, "".join(blob(p, c, opacity=.8) for p, c in (("0,18! 40,12 90,16 60,24 20,26 0,30!", "#7a6474"), ("70,28 120,22 180,26 230,20 200,32 130,34", "#8a6f78"), ("190,14 240,8 300,10! 300,20! 250,20", "#6a6478"), ("0,40! 30,36 60,40 30,46 0,48!", "#c87a5a"), ("60,46 100,42 140,46 100,52", "#e8955a")))))
    k.add(panel(k, circle(54, 66, 17, "#fff0b0", opacity=.5) + circle(54, 66, 6, "#fffbe4") + blob("0,72! 0,62! 10,58 20,62 34,63 44,68 80,69 150,68 220,70 300,68! 300,73! 0,73!", "#4a3f44") + mo.foliage(((0, 52, 18, 66, 20),), "#3a3034", 4, (1.6, 4))))
    k.add(panel(k, "".join(line(54 - w, 74 + i * 3.4, 54 + w, 74 + i * 3.4, "#ffe9a0", 1.1, opacity=.75) for i, w in enumerate((8, 6, 9, 5, 7, 4, 6))) + "".join(line(x, y, x + w, y, c, .8, opacity=.6) for x, y, w, c in ((10, 86, 50, "#f0c48a"), (70, 92, 60, "#c9dbe2"), (20, 104, 70, "#b9d0da"), (150, 118, 70, "#a9c4d2"), (220, 128, 60, "#9ab8c8"), (30, 130, 60, "#9ab8c8")))))
    k.add(panel(k, rect(88, 38, 210, 76, k.lin([(0, "#3fb2da", 0), (.12, "#3fb2da", .95), (1, "#3fb2da", .95)], 0, 0, 1, 0)) + grass(8, 40, 146, 28, "#3a3a34", 3, .7, 4) + grass(210, 292, 146, 14, "#4a5a5c", 3, .6, 8)))
    k.over(lab(150, 135, "PROMOTING PEACE", 13, WHITE, 126, HAND, "500", style="italic"))


def bobwhite(k, cock=True):
    """A bobwhite standing, facing right, native to plate 69's coordinates."""
    dk, br, lt = "#2a1c16", "#7d4a34", "#d9cbb2"
    d = sm("50,40! 52,46 58,50 60,58 63,68 64,80 62,92 55,104 44,112 30,118 16,121 4,122 -4,118! -4,78! 8,68 20,60 32,54 42,48 44,42!")
    o = path(d, br, stroke=dk, sw=.8)
    q = "".join(pen(f"{x - 2},{y - 1.4} {x},{y + 1.2} {x + 2},{y - 1.4}", c, w) for y, xs, c, w in ((58, range(30, 50, 5), dk, 1), (64, range(18, 50, 5), "#c9b396", .6), (68, range(12, 48, 5), dk, 1), (74, range(6, 48, 5), "#c9b396", .6), (79, range(4, 46, 5), dk, 1), (85, range(2, 44, 5), "#c9b396", .6), (90, range(4, 42, 5), dk, 1),
                                                                                                    (96, range(0, 40, 5), "#c9b396", .6), (101, range(4, 34, 5), dk, 1), (107, range(0, 30, 5), "#c9b396", .6), (112, range(2, 26, 5), dk, .9)) for x in xs)
    q += "".join(ellipse(x, y, 1.1, 2.4, lt, rotate=20, stroke=dk, sw=.4) for x, y in ((52, 60), (57, 63), (53, 68), (59, 71), (55, 76), (60, 79), (51, 82), (57, 86), (47, 92), (54, 95), (43, 99), (49, 103), (36, 106), (42, 110), (30, 112), (48, 74), (47, 84)))
    q += blob("46,40! 58,50 62,56 54,60 46,56 42,50", dk, opacity=.7)
    o += clip(PLK[0], d, q)
    face = WHITE if cock else "#d9a86a"
    o += path(sm("44,50! 44,38 46,30 50,26.6 56,25.6 61,28 63.6,32! 61.6,36 60,40 61,46 58,51! 52,48"), dk) + blob("50,33! 54,31.4 60,30.6 63.4,31.6! 60,33 55,34 50,37", face) + blob("52,41! 56,38.4 60.6,37.4 60.6,44 58,49.6 53,48", face)
    o += pen("49,36 54,35.6 61,35", dk, 1.6) + blob("62.4,31! 66,32 69,34.6! 65,36 66.6,38.6! 62.6,37.6 61.6,34", "#3a3434") + circle(57, 34, 1.5, "#120c0a", stroke="#b9a48a", sw=.4) + circle(57.4, 33.6, .4, WHITE)
    return o


PLK = [None]


@plate("Quail Unlimited", lambda k: k.lin([(0, "#7a8160"), (.4, "#7f8562"), (1, "#8a8c66")]), WHITE, sx=(97, 284), decal_ink=WHITE)
def quail(k):
    PLK[0] = k
    k.add(panel(k, mo.foliage(((0, 6, 70, 60, 50), (50, 40, 110, 90, 20)), "#66704e", 4, (3, 9)) + mo.foliage(((0, 6, 44, 40, 30),), "#4f5a3e", 9, (2, 6)) + blob("0,122! 24,118 40,126 50,146! 0,146!", "#4a5230") + mo.foliage(((8, 128, 44, 142, 20),), "#6f7c3a", 3, (1.6, 4))))
    k.add(panel(k, pen("20,118 22,132", "#a58a6a", 1.8) + pen("24,117 27,131", "#a58a6a", 1.8) + bobwhite(k)))
    k.add(panel(k, f'<g transform="translate(24 55) scale(.98)">{bobwhite(k, False)}</g>'))
    k.add(panel(k, rect(228, 0, 80, 40, "#7f8562", opacity=.01)), g(blob("0,-9 8,-8 11,-3 6,0! 9,4 5,9 -5,10 -11,6! -4,6 1,3! -6,1 -9,-4", "#e6bb62"), 252, 21, .88), text(265, 13.6, "KENTUCKY", 3.4, "#e6bb62", "700", SANS, "start"), lab(275.6, 21.6, "QUAIL", 8, "#e6bb62", 22, SANS, "800"), text(265, 26.4, "PROJECT", 3.4, "#e6bb62", "700", SANS, "start"))
    k.add(blob("104,130! 112,122 140,121 230,121 233,124 230,132 226,137 180,138 110,138", "#4b5236"))
    k.over(lab(162, 134.6, "Promoting Wildlife", 14, "#f0cd7a", 109, "'Brush Script MT','Snell Roundhand',cursive", "700", style="italic"))


@plate("Red River Gorge", lambda k: k.lin([(0, "#3f56a4"), (.3, "#7f9fd0"), (.45, "#eef3f8"), (.62, "#e3e8e6"), (.8, "#8fa27c"), (1, "#6f8a5a")]), WHITE, decal=True, sx=(101, 284), head_edge="#12182c", ink=INK)
def red_river_gorge(k):
    rk, rd, rl, bk = "#c9985a", "#7a4c28", "#e6c48a", "#2a221e"
    k.add(panel(k, blob("90,70! 130,62 170,66 220,60 300,64! 300,84! 90,90!", "#c3cfd6") + blob("90,92! 150,82 210,86 300,82! 300,120! 90,120!", "#c9d6c4", opacity=.8) + mo.foliage(((100, 108, 296, 142, 90),), "#7f9468", 3, (3, 7)) + mo.foliage(((100, 118, 296, 144, 60),), "#5f7a4c", 8, (2, 6))))
    k.add(panel(k, rect(80, 34, 216, 74, k.rad([(0, "#ffffff", .95), (.6, "#ffffff", .75), (1, "#ffffff", 0)], .5, .5, .5))))
    # the arch: a dark underside between sunlit rock
    k.add(panel(k, blob("0,0! 44,0! 48,12 56,24 66,34 72,46 80,56 88,70 92,86 96,104 110,130 116,146! 60,146! 50,100 20,96 0,110!", bk)))
    k.add(panel(k, blob("13,44! 22,46 32,52 42,60 47,66 40,74 30,84 22,94! 12,94", "#6f9ad6", stroke="#4a3a2c", sw=.6) + "".join(line(x, 60, x, 88, "#4a3a2a", .9) for x in (17, 21, 25, 29)) + mo.foliage(((14, 54, 34, 70, 22), (12, 70, 24, 80, 10)), "#3f7a3a", 5, (2, 5)) + mo.foliage(((66, 32, 98, 56, 18),), "#3f7a4a", 6, (2, 5)) + "".join(line(x, 48, x + 1, 66, "#4a3a2a", .8) for x in (72, 78, 84, 90, 95))))
    k.add(panel(k, blob("0,0! 30,0! 26,16 20,30 18,50 14,72 12,94 0,100!", rk, stroke=rd, sw=.7) + blob("18,0! 46,0! 50,14 58,26 68,36 74,46 80,52 86,62 90,76 88,88! 78,86 74,74 74,64! 66,56 56,44 48,32 40,22 30,22 22,28!", rk, stroke=rd, sw=.7) + blob("26,4 36,4 34,16 26,20", rl) + blob("48,18 58,30 70,44 62,42 50,30", rl) +
                blob("6,20 14,24 12,50 8,76 4,60", rl, opacity=.7) + "".join(pen(p, rd, .6) for p in ("76,60 84,62 88,68", "75,66 84,69 89,74", "76,72 86,76", "54,24 60,34 66,40", "28,8 38,10", "10,30 8,60"))))
    k.add(panel(k, pen("20,92 34,74 50,62 58,56", "#4a3c34", .6) + pen("40,90 54,70 66,62", "#4a3c34", .6)))
    for x, y, a, b, r in ((26, 96, 12, 5, -6), (46, 90, 10, 6, 10), (58, 86, 9, 5, 24), (66, 94, 9, 6, 30), (34, 106, 12, 6, 4), (52, 101, 10, 6, 12), (14, 112, 13, 9, 10), (40, 121, 14, 10, 6), (60, 113, 13, 8, 24), (68, 124, 13, 9, 34), (18, 134, 18, 10, 4), (50, 137, 16, 9, 8), (76, 139, 13, 8, 20)):
        k.add(panel(k, ellipse(x, y, a, b, rk, rotate=r, stroke=bk, sw=1.2) + ellipse(x - a * .16, y - b * .3, a * .62, b * .42, rl, rotate=r, opacity=.8)))
    k.over(lab(150, 137, "RED RIVER GORGE", 16.4, WHITE, 132, GROT, "900", stroke=WHITE, sw=2.4), lab(150, 137, "RED RIVER GORGE", 16.4, INK, 132, GROT, "900"))


def torn(pts, fill, k, body=""):
    d = sm(pts)
    return panel(k, path(d, "#c9cdd4", stroke="#e9ecf0", sw=2.2) + path(d, fill) + (clip(k, d, body) if body else ""))


@plate("ROCK Cares", head="#22407f", ink="#22407f", sx=(97, 284), decal=True)
def rock_cares(k):
    r, b = "#e4213f", "#1c3f88"
    k.add(torn("0,0! 66,0! 64,8 70,16 68,22 73,28! 66,34 58,33 60,42 52,48 54,56 44,60 36,66 30,72! 20,70 10,76 0,74!", "#2d4d68", k, blob("0,0! 40,0! 30,20 40,40 20,60 0,64!", "#46667f", opacity=.7) + "".join(star(x, y, s, "#b9cad6", rot=a) for x, y, s, a in ((23, 27, 7.4, 14), (48, 32, 7, -10), (27, 46, 7, 24), (57, 10, 5, 10), (12, 16, 5, 10), (36, 10, 4, 0)))))
    k.add(torn("0,96! 12,94 20,98 28,96 32,102 36,106 34,114 26,120 24,130 16,136 8,146! 0,146!", "#b83438", k, blob("0,110! 14,112 20,122 6,130 0,130!", "#8f2228", opacity=.6)))
    k.add(torn("236,0! 300,0! 300,40! 288,36 284,26 272,24 262,14 248,12", "#ece9ea", k, blob("280,16! 300,14! 300,34! 286,30", "#b83438") + blob("236,0! 262,0! 270,8 256,10", "#b83438")), torn("300,104! 290,108 278,112 280,120 262,126 246,136 236,146! 300,146!", "#ece9ea", k, blob("282,112! 300,108! 300,122! 286,120", "#b83438") + blob("240,142! 270,136 300,136! 300,146! 236,146!", "#b9c2d0")))
    k.add(blob("48,36! 56,44 63,54 62,66 55,74 49.6,79! 51,70 57,62 54,52 49,46", r), blob("46.6,40! 47,52 53,60 50,70 46.6,79! 40,72 38,62 42,52", r), blob("49.6,48! 55,56 53,66 48.6,74! 50,64 47,56", WHITE), *(star(x, y, s, b, stroke=WHITE, sw=.4) for x, y, s in ((53.4, 50, 2), (51, 57, 2.4), (43, 64, 3), (41, 75.4, 3.8), (49, 83.6, 3.6))))
    k.add(line(33, 83, 45, 83, b, .5), line(53, 83, 66, 83, b, .5), lab(49, 101, "ROCK", 20, b, 57, OLDSERIF, "700"), lab(63, 111, "Cares", 16, r, 57, "'Brush Script MT','Snell Roundhand',cursive", "700", style="italic"))
    k.over(small_caps(150, 136, "IN GOD WE TRUST", 16, "#22407f", 149, OLDSERIF, "700", 1))


@plate("Ryder Cup", lambda k: k.lin([(0, "#eef1f8"), (.45, "#a9bbdc"), (1, "#7f9ac8")]), decal=True, sx=(98, 284))
def ryder_cup(k):
    n, gd = "#1d4a92", "#c9a21c"
    d = "M0 0 L62 0 C82 18 93 44 93 72 C93 100 84 128 66 150 L0 150 Z"
    k.add(panel(k, path(d, k.rad([(0, "#ffffff"), (.6, "#ececee"), (1, "#c9cace")], .45, .5, .7)) + clip(k, d, "".join(ellipse(2 + c * 12.6 + (6.3 if r % 2 else 0), 6 + r * 9.6, 4.4, 3.6, "#cfd0d4", rotate=-30) + ellipse(2.8 + c * 12.6 + (6.3 if r % 2 else 0), 6.9 + r * 9.6, 3.4, 2.7, "#e6e6e9", rotate=-30) for r in range(15) for c in range(8)))))
    k.add(arc_text("RYDER CUP", 62, 0, 12.4, n, span=66, family=OLDSERIF, weight="700", cx=49, cy=111))
    k.add(line(27, 67, 44, 104, INK, 1.1), line(71, 67, 54, 104, INK, 1.1))
    fl = sm("26,68! 20,70 16,78 12,84 9,92! 14,92 16,98 17,103! 24,98 26,92 31,89!")
    k.add(clip(k, fl, rect(0, 60, 40, 50, WHITE) + "".join(g(rect(-20, i * 4.4, 50, 2.2, "#d8263c"), 14, 70, 1, rotate=24) for i in range(10)) + blob("18,64! 34,64! 30,84 20,82", n)) + path(fl, "none", stroke=n, sw=.5), "".join(star(x, y, 1, WHITE) for x, y in ((23, 72), (26, 74), (22, 77), (25.6, 79), (27, 70))))
    k.add(blob("71,67! 76,68 80,72 82,80 88,86 92,90! 84,92 84,100 82,103! 76,98 70,96 68,90! 72,84 68,78", n), *(star(round(78 + 5 * math.cos(math.radians(a)), 1), round(85.6 + 5 * math.sin(math.radians(a)), 1), 1, "#f0d02c") for a in range(0, 360, 30)))
    cup = path("M37 67 L61 67 C61 78 57 84 51.6 86 L51.6 90 L53 93 L50.4 96 L50.4 101 L47.6 101 L47.6 96 L45 93 L46.4 90 L46.4 86 C41 84 37 78 37 67 Z", gd, stroke=INK, sw=.8) + path("M37.4 70 C28 68 30 79 40 79 M60.6 70 C70 68 68 79 58 79", "none", stroke=INK, sw=2.2) + path("M37.4 70 C28 68 30 79 40 79 M60.6 70 C70 68 68 79 58 79", "none", stroke=gd, sw=1.1)
    cup += path("M36 67 L62 67 L62 64.6 L36 64.6 Z", gd, stroke=INK, sw=.7) + path("M42 64.6 C43 61 46 59.6 49 59.6 C52 59.6 55 61 56 64.6 Z", gd, stroke=INK, sw=.7) + circle(49, 51.6, 1.1, INK) + path("M47.6 53 L50.4 53 L50.8 57 L50.2 60 L47.8 60 L47.4 57 Z M50 54 L46 57", INK, stroke=INK, sw=.7) + pen("40,72 46,74 58,72", "#f0dc7a", .8)
    k.add(cup, path("M41 106 L57 106 L58.6 116 L39.4 116 Z", gd, stroke=INK, sw=.8), path("M41 109.6 L57 109.6 L58 113.6 L40 113.6 Z", INK))
    k.add(path("M24 104 L12 110 L16 117 L30 112 Z M74 104 L86 110 L82 117 L68 112 Z", WHITE, stroke=INK, sw=.7), path("M24 104 C40 96 58 96 74 104 L72 111 C58 104 40 104 26 111 Z", WHITE, stroke=INK, sw=.7), arc_text("VALHALLA", 60, 0, 6, n, span=36, family=SANS, weight="800", cx=49, cy=162), lab(50, 127, "2008", 10.6, n, 27, SERIF, "700"))
    k.add(circle(105.4, 129, 12, gd, stroke=n, sw=.7), circle(105.4, 129, 8.6, n), circle(105.4, 129, 7.6, gd), arc_text("PROFESSIONAL GOLFERS’ ASSOCIATION", 9.3, 0, 2, n, span=250, family=SANS, weight="800", cx=105.4, cy=129), line(101, 124, 110, 135, n, .8), line(110, 124, 101, 135, n, .8), rect(97.4, 126.6, 16, 5, gd), lab(105.4, 131.2, "PGA", 5.8, n, 14.6, OLDSERIF, "700"))
    k.over(lab(173.6, 132.6, "A PGA OF AMERICA EVENT", 7.8, WHITE, 103, OLDSERIF, "700"))


def tiger_roar(c="#3f7f74", y="#f2c55a"):
    """A snarling tiger face in two colours, native to plate 73 (centre x 50)."""
    def m(p, col, **kw):
        q = [t.split(",") for t in p.split()]
        return path(sm(p), col, **kw) + path(sm(" ".join(f"{100 - float(u):g},{v}" for u, v in q)), col, **kw)
    r = "50,39 58,39.6 66,43! 70,41 79,42 80,50 78,56! 84,64 85,72 88,78! 86,84 84,88! 80,87 74,92 68,100 63,108 58,113 50,117"
    q = [t.split(",") for t in r.split()][1:-1]
    left = " ".join(f"{100 - float(u):g},{v}" for u, v in reversed(q))
    o = path(sm(r + " " + left), y, stroke=y, sw=4) + path(sm(r + " " + left), c)
    o += m("68,45! 73,43.6 77,45 76.6,51 74,55! 72,49", y)                                          # inside the ears
    o += m("50,41.4! 57,41.6 63,44.6! 57,45.6 50,45!", y) + m("50,48! 56,47.6 63,49.6 67,53! 60,52.4 54,52 50,52.6!", y) + m("50,55.6! 55,54.6 61,56 65,59! 59,59 54,59.6 51.6,61.6! 50,59", y)
    o += m("67,49! 72,55 76,63! 71,60 67,55!", y) + m("73,62! 79,66 82,74! 77,72 73,67!", y) + m("70,70! 77,75 83,80! 75,80 69,76!", y)
    o += m("53.6,68.6! 58,64.4 64,63.6 67.6,64.6! 65,69.4 59,71!", y) + "".join(circle(50 + d * 9.6, 67, 1.5, c) for d in (1, -1))
    o += m("50,64! 51.6,66 53,72 55,76! 52,77 50,77!", y)                                          # bridge of the nose
    o += m("51.6,82.6! 56,80 62,79 68,81 71,85! 68,89 62,87.6 57,85 52,85.6!", y)                   # whisker pads
    o += m("66,91! 72,88 77,86! 73,91 68,97 62,105! 63,98", y)
    o += path(sm("45,77.6! 50,76.4 55,77.6! 54,81 50,83 46,81"), c, stroke=y, sw=.7)
    o += path(sm("50,86 57,87.4 62,90! 62,98 58,106 50,110 42,106 38,98 38,90! 43,87.4"), c, stroke=y, sw=1.3)
    o += path(sm("44,102! 47,97 50,96 53,97 56,102! 53,106 50,107 47,106"), y)
    o += "".join(path(f"M{50 + d * 10.4} 89.6 L{50 + d * 6} 88.4 L{50 + d * 7.6} 97 Z M{50 + d * 9.4} 103 L{50 + d * 5.4} 105.6 L{50 + d * 7} 98 Z", y) for d in (1, -1)) + "".join(rect(x, 88, 2, 2.6, y, .5) for x in (45.4, 49, 52.6))
    o += "".join(pen(f"{50 + d * 20},{v} {50 + d * 30},{v - 1.4 + i} {50 + d * 40},{v - 5 + i * 3}", y, .9) for d in (1, -1) for i, v in enumerate((82.6, 85, 87.4)))
    return o


@plate("Saint Xavier High School", sx=(97, 284), ink="#2f7b68")
def saint_xavier(k):
    gn = "#3f8a78"
    k.add(tiger_roar())
    k.over(lab(150, 133, "Saint Xavier", 19, gn, 92, OLDSERIF, "500"), lab(150, 141, "HIGH SCHOOL", 5.4, gn, 35, SANS, "700"), line(104, 139, 129, 139, "#f2c55a", .7), line(171, 139, 196, 139, "#f2c55a", .7))


@plate("Shaker Village", head="#1c3a22", ink="#1c3a22", decal=True, sx=(66, 288), sy=46, sh=62)
def shaker_village(k):
    gr, gn, r = "#b9c0bd", "#1c3a22", "#d2452a"
    b = rect(78, 62, 36, 50, gr) + rect(93, 56, 5, 8, gr) + path("M124 76 L137 66 L150 76 L150 112 L124 112 Z", gr) + rect(134, 62, 5, 8, gr) + rect(161, 70, 56, 42, gr) + rect(166, 62, 5, 9, gr) + rect(217, 60, 41, 52, gr) + rect(217, 49, 4, 12, gr) + path("M260 70 h0", gr) + circle(278, 75.6, 11, gr) + rect(276.6, 86, 2.8, 26, gr)
    b += "".join(rect(x, 94, 1.6, 18, gr) for x in (116, 119, 122, 152, 155, 158, 260, 264, 268, 272, 284, 288, 292)) + "".join(rect(x, y, w, 1.4, gr) for x, w in ((114, 10), (150, 11), (258, 36)) for y in (97, 102, 107)) + path("M150 112 L150 100 L156 94 L162 100 L162 112 Z", gr)
    b += "".join(rect(x, y, 3.6, 7.6, WHITE) for x in (84, 92, 104) for y in (73, 88)) + rect(96, 100, 5, 12, WHITE) + rect(78, 70, 36, .8, WHITE) + "".join(rect(x, y, 3.6, 7, WHITE) for x in (130, 141) for y in (80, 96)) + "".join(rect(x, y, 3.6, 7.6, WHITE) for x in (167, 178, 189, 200, 209) for y in (77, 93)) + "".join(rect(x, y, 3.8, 8, WHITE) for x in (224, 235, 247) for y in (69, 86)) + rect(161, 74, 56, .7, WHITE)
    b += "".join(line(267, y, 289, y, WHITE, .6) for y in (70, 75, 80))
    k.add(b)
    k.add(rect(13.6, 21.6, 43, 51, WHITE, stroke=gn, sw=2.4), path("M35 72 C35 60 34.6 56 35 50 M35 58 C28 54 22 52 18 46 M35 56 C42 53 48 50 52 44 M35 50 C30 44 26 40 24 32 M35 49 C40 44 45 40 46 30 M35 48 L35 30", "none", stroke=gn, sw=1.3), path("M27 72 C33 70 33.6 66 34 60 L36 60 C36.4 66 37 70 43 72 Z", gn))
    k.add("".join(ellipse(x, y, 1.9, .9, gn, rotate=a) for x, y, a in ((20, 50, 40), (23, 47, -30), (28, 50, 30), (20, 56, 20), (26, 57, -30), (44, 54, 30), (50, 50, -40), (42, 47, 50), (48, 58, 10), (52, 55, 60), (22, 38, 60), (28, 36, -30), (31, 41, 40), (38, 38, -40), (42, 34, 40), (48, 36, -30), (50, 31, 30), (18, 32, 40), (32, 28, 20), (38, 26, -20), (46, 26, 40), (24, 27, -40), (53, 40, 80), (17, 42, 80))),
          *(circle(x, y, 3.2, r) for x, y in ((34, 29.4), (18, 40.6), (31.6, 43.6), (49.6, 45), (31, 52.6), (17, 55), (46.4, 54), (53, 28.6), (42.6, 40))))
    k.add(lab(35, 88, "SHAKER", 13.4, gn, 45, GROT, "900"), line(12.6, 92, 57.4, 92, gn, .7), lab(35, 107, "VILLAGE", 13.4, gn, 45, GROT, "900"), lab(35, 113.6, "of Pleasant Hill", 5.4, r, 30, SERIF, "700", style="italic"), line(12, 112, 17.6, 112, r, .6), line(52.4, 112, 58, 112, r, .6))
    k.add(panel(k, rect(0, 118, 300, 40, gn)))
    k.over(lab(150, 137, "shakervillageky.org", 15.4, WHITE, 141, "Optima," + SANS, "600"))


@plate("Share The Road", lambda k: k.lin([(0, "#bfe4f8"), (.4, "#eaf6fd"), (1, "#a9daf4")]), decal=True, sx=(64, 236))
def share_the_road(k):
    k.add(panel(k, rect(60, 14, 180, 120, k.rad([(0, "#ffffff", 1), (1, "#ffffff", 0)], .5, .5, .5))))

    k.add(panel(k, f'<g transform="translate(75 80) scale(-.74 .66)">{em.cyclist("#4fb648")}</g>' + f'<g transform="translate(57 80) scale(-.74 .66)">{em.cyclist("#0f8ed8")}</g>'))
    k.add(blob("271,78! 272,72 271,66 275,63 281,63 284.6,67 284,73! 282,78 277.6,79! 279,85 281,91 278,98! 283,100 288,98.6 291,102! 289,106 284,106! 278,104 273,101! 272,107 275,113 280,119 285,127 284,134 286,143! 277,143! 277,134 272,126 262,122 254,132 244,136 232,138 222,143! "
                 "218,143! 220,137 232,133 242,128 248,118 254,112! 252,106 254,103! 250,97 247.4,90! 254,84 262,81", "#ee402f"), blob("254,90! 258,90.6 260,96 258,101! 255,96", "#d9effa"))
    k.over(lab(150, 138, "SHARE THE ROAD", 15.4, INK, 121, OLDSERIF, "700"))


def smallmouth(k):
    """A smallmouth bass in profile, facing left, native to plate 76."""
    gd, dk, lt = "#b8903c", "#4a3c1a", "#e6d6a0"
    d = sm("5,75! 10,70 18,67 28,64 40,61 54,62 66,68 76,72! 82,70 89,64! 91,74 90,85! 83,79 76,78! 66,83 54,87 42,89 30,89 20,86 12,83! 7,79")
    o = blob("36,61! 44,56 54,58 62,57 69,63 68,70! 54,63", "#c0964a", stroke=dk, sw=.6) + blob("29,86! 36,88 38,96 33,97 30,92", "#c78f4a", stroke=dk, sw=.6) + blob("54,86! 62,82 68,82! 69,88 62,90 58,89", "#c0964a", stroke=dk, sw=.6)
    o += path(d, k.lin([(0, "#6a5420"), (.4, gd), (.8, "#cdb06a"), (1, lt)]), stroke=dk, sw=.8)
    o += clip(k, d, "".join(rect(x, 60, 2.6, 24, dk, 1, opacity=.35) for x in range(34, 78, 6)) + "".join(circle((i * 37) % 48 + 30, 62 + (i * 23) % 24, .5, dk, opacity=.5) for i in range(70)))
    o += pen("5,76 12,78 18,79.6", dk, .8) + pen("26,66 30,74 27,84", dk, .8) + pen("22,68 24,76 21,82", dk, .5) + circle(18, 71.6, 1.7, "#a8402a", stroke=dk, sw=.6) + circle(18, 71.6, .7, INK) + blob("34,77 42,76 43,80 36,82", "#c78f4a", stroke=dk, sw=.5)
    o += "".join(pen(p, dk, .4) for p in ("40,61 43,57", "46,60 48,57", "52,61 54,58", "60,64 62,58", "82,74 89,68", "82,75 90,75", "82,76 89,82"))
    return o


@plate("Smallmouth Bass", "#4f6a74", "#6ab4cc", ink=WHITE, sx=(98, 284), decal_ink=WHITE, full=True, sy=43, sh=56)
def smallmouth_bass(k):
    lb, wd = "#69b4cc", "#465f68"
    k.face = k.lin([(0, "#4f6a74"), (.45, "#4a626b"), (.68, "#3c4246"), (.8, "#0d0d0f"), (1, "#050505")])
    k.add(blob("0,0! 72,0! 78,20 74,34 80,48 74,58 78,70 68,84 58,94 58,102 50,108 40,118 36,126 22,130 12,150! 0,150!", lb), blob("226,0! 300,0! 300,26! 288,18 276,20 264,16 256,24 248,28 246,14", lb))
    k.add(blob("0,12! 6,20 16,24 28,28 38,30! 38,24 41,22! 45,30 56,34 66,42 80,54 74,58! 60,48 46,40 30,36 14,32 0,28!", wd), g(blob("0,4! 6,0 16,-1 26,2! 34,0! 33,8! 26,6 16,9 6,8", "#4d8da2"), 40, 46, -1).replace("scale(-1)", "scale(-1 1)"))
    for i, x in enumerate((6, 12, 18, 24, 30)):
        k.add(pen(f"{x},148 {x + 2},{126 - (i * 7) % 12} {x - 3},{104 + i * 5}", "#1f4a58", .9), "".join(pen(f"{x + (j % 2) * 1.2},{144 - j * 5} {x + (4 if j % 2 else -4)},{139 - j * 5}", "#1f4a58", .8) for j in range(6 - i // 2)))
    k.add(smallmouth(k))
    k.add(*(lab(28, 14.6 + i * 3.8, w, 3.9, WHITE, n, OLDSERIF, "700") for i, (w, n) in enumerate((("KENTUCKY", 19), ("FISH AND WILDLIFE", 31), ("FOUNDATION", 23)))))
    k.over(lab(152, 122.6, "Home of the", 8.6, WHITE, 43, "'Brush Script MT','Snell Roundhand',cursive", "500", style="italic"), lab(150, 131, "WORLD RECORD SMALLMOUTH BASS", 8.8, "#69b4cc", 151, "Rockwell,'Roboto Slab'," + SERIF, "700"), lab(152, 139, "kentuckywildlife.com", 6.2, "#f2dc7a", 62, SANS, "700"))


@plate("Spay/Neuter", lambda k: k.lin([(0, "#034a38"), (.4, "#0a6a48"), (.75, "#1fa860"), (1, "#2cb36a")]), WHITE, sx=(98, 284))
def spay_neuter(k):
    # the cat hangs upside down from the top edge
    c, dk = "#8d8f92", "#3a3b3e"
    cat = blob("6,2! 72,2! 74,14 73,28 70,36! 76,46 78,58 75,63! 68,60 58,52! 48,50 38,50 30,52! 26,62 18,68 13,69! 10,58 11,46 13,38! 8,28 5,14", c, stroke="#2c2d30", sw=1) + blob("14,44! 22,42 26,48 22,58 14,64!", dk) + blob("72,42! 64,40 60,46 66,54 75,58!", dk)
    cat += "".join(pen(p, dk, .7) for p in ("30,48 32,42", "36,49 37,42", "42,49 42,42", "48,49 47,42", "54,49 52,43", "12,20 18,22", "12,26 18,27", "70,18 64,20", "70,24 64,25", "26,16 28,22", "56,14 54,20", "24,8 26,12", "60,8 57,12"))
    cat += circle(28, 30, 5.6, "#17130c") + circle(28, 30, 5, "#ecd62c") + circle(28.6, 30, 3.9, INK) + circle(26.6, 32, 1, WHITE) + circle(53.6, 28, 5.6, "#17130c") + circle(53.6, 28, 5, "#ecd62c") + circle(53, 28, 3.9, INK) + circle(51.6, 30, 1, WHITE)
    cat += blob("36,14 40,12 43.6,14 40,18.6", "#e79aa6", stroke=INK, sw=.6) + pen("40,12 40,8", INK, .8) + pen("40,8 34,5 28,7", INK, .8) + pen("40,8 46,5 52,7", INK, .8) + "".join(pen(p, WHITE, .5) for p in ("30,10 18,9 8,14", "30,8 20,5 10,7", "50,9 60,7 72,12", "50,7 62,3 70,5"))
    k.add(panel(k, cat))
    w = WHITE
    dog = blob("12,146! 8,132 10,116 16,106! 9,100 8,86 13,74 20,68! 28,76 33,86 34,95! 42,91 52,91 60,95! 66,86 76,74 86,65 90,64! 92,78 88,94 82,103 74,107! 78,118 78,132 76,146!", "#0b0c0e") + blob("14,100! 13,88 17,78 21,73! 27,82 28,92 22,98", "#f0a3a8", stroke="#8a4a50", sw=.5) + blob("66,96! 68,88 78,78 85,73! 86,84 81,98 74,101", "#f0a3a8", stroke="#8a4a50", sw=.5)
    dog += pen("16,97 20,94 18,90", "#c0606c", .8) + pen("72,97 76,94 73,90", "#c0606c", .8)
    dog += blob("44,92 51,91 54,96 52,106 54,116 60,124 66,132 66,146! 24,146! 26,132 32,124 38,118 42,108", w) + blob("34,124 40,120 48,120 55,124 56,132 50,138 53,146! 36,146! 40,138 33,132", "#0b0c0e") + blob("38,123 44,120.6 51,123 52,128 47,130 44,134 41,130 37,128", "#2c2d31") + ellipse(41, 127, 1.4, 1, "#050505") + ellipse(48.6, 127, 1.4, 1, "#050505")
    for x, s in ((25, 1), (64, -1)):
        dog += blob(f"{x - 6},117 {x},112.6 {x + 6},116 {x + 5},120.6 {x - 2},121.6", w) + circle(x, 117, 3.9, "#1c1512") + circle(x, 117, 2.4, "#050505") + circle(x + 1.2, 115.8, .9, w) + pen(f"{x - 7 * s},{106} {x},{102.6} {x + 8 * s},{104}", "#6a6b70", 1.8)
    dog += "".join(circle(x, y, .45, "#0b0c0e") for x, y in ((29, 134), (31, 137), (28, 139), (59, 134), (61, 137), (58, 139)))
    k.add(panel(k, dog))
    k.over(lab(94, 131, "Spay", 11.4, WHITE, 26, "Chalkboard,'Trebuchet MS'," + HAND, "700"), circle(112, 122.6, 0, WHITE), path("M121 143 C108 134 109 122 115.6 122 C118.6 122 120.4 124 121 126 C121.6 124 123.4 122 126.4 122 C133 122 134 134 121 143 Z", "#e0244c"), *(ellipse(x, y, 2.2, 3, "#e0244c", rotate=a) for x, y, a in ((111.6, 119.6, -24), (117.6, 115.6, -8), (124.6, 115.6, 8), (130.6, 119.6, 24))),
           lab(121, 131.6, "or", 9.6, WHITE, 12, "Chalkboard," + HAND, "700"), lab(180, 131, "neuter your pets", 11.4, WHITE, 95, "Chalkboard,'Trebuchet MS'," + HAND, "700"))


@plate("Suicide Prevention", sx=(99, 284), ink=INK)
def suicide_prevention(k):
    b = "#82aadb"
    k.add(rect(7.4, 20.6, 66, 10.6, b), lab(40.4, 28.8, "CALL or TEXT", 7.6, WHITE, 60, SANS, "800"), panel(k, rect(7.4, 34, 84.6, 110, b)), lab(49.6, 65.4, "988", 38, WHITE, 76, ARIAL_BLACK, "900"))
    for i, (w, y, wt) in enumerate((("SUICIDE", 82, "300"), ("&CRISIS", 95, "300"), ("LIFELINE", 108, "800"))):
        k.add(lab(49.6, y, w, 13.4, WHITE, 78, GROT if i < 2 else SANS, wt))
    k.add(ky_shape(20, 114, 59, WHITE))
    k.over(lab(158, 134, "YOU MATTER!", 18.6, "#7aa6da", 124, SANS, "800", style="italic"))


@plate("Trust for Life", sx=(98, 284))
def trust_for_life(k):
    bl, gn = "#8fb8e8", "#94cb68"
    k.add(circle(51, 93, 43, gn), circle(86, 124, 18, bl))
    k.add(rect(9.6, 39.6, 76, 75, INK), rect(12.8, 42.8, 69.6, 68.6, bl), blob("12.8,76! 24,70.6 34,70 44,72 54,70 66,69 76,71 82.4,75! 82.4,111.4! 12.8,111.4!", gn), path("M12.8 77 C24 70.6 32 71 38 73 C44 75 52 70 60 69.6 C70 69 78 72 82.4 76", "none", stroke=INK, sw=2))
    k.add(circle(38.6, 69, 5, bl, stroke=INK, sw=1.4), path("M38.6 69 m-1 0 a1.4 1.4 0 1 1 1.6 1.4 a2.8 2.8 0 1 1 1.6 -4", "none", stroke=INK, sw=1.2))
    k.add(lab(47.6, 62, "DONATE", 16.4, INK, 62, GROT, "900"), lab(47.6, 106, "LIFE", 30, INK, 62, SANS, "900"))
    k.over(lab(150, 130, "Organ, Eye & Tissue Donation", 9.6, INK, 151, ARIAL_BLACK, "900"), lab(151, 138.6, "Saves Lives", 9.6, INK, 58, ARIAL_BLACK, "900"))


@plate("USA Cares", "#050505", None, sx=(98, 284), ink=WHITE, decal_ink=WHITE)
def usa_cares(k):
    sten = "'Stencil Std',Stencil,Impact," + SANS
    k.add(lab(150, 27, "KENTUCKY", 18, WHITE, 84, GROT, "700"))
    k.add(lab(45, 60, "USA", 22, WHITE, 40, sten, "700"), lab(57, 84, "CARES", 22, WHITE, 66, sten, "700"), "".join(line(x, y - 17, x, y, "#050505", .9) for x, y in ((31, 60), (45.4, 60), (60, 60), (30.6, 84), (43.4, 84), (57, 84), (70, 84), (83.6, 84))))
    k.add(g(rect(-5.6, -8, 11.2, 16, "#1d3a78", 5.4, stroke="#d9dce0", sw=1) + star(0, 1, 3.6, WHITE), 18, 96, 1, rotate=20), rect(21.6, 86, 11.4, 21, WHITE, 5.4, stroke="#d9dce0", sw=1), clip(k, "M27.3 87 A4.8 4.8 0 0 1 32 92 L32 101 A4.8 4.8 0 0 1 22.6 101 L22.6 92 A4.8 4.8 0 0 1 27.3 87 Z", "".join(rect(x, 86, 1.6, 22, "#c0262e") for x in (22.6, 26, 29.4))), pen("18,88 22,83 27,86", "#d9dce0", .8))
    k.add(lab(63.6, 95.4, "VETERAN & FAMILY", 5.6, WHITE, 55, SANS, "500"), lab(61, 102.6, "SUPPORT SYSTEM", 5.6, WHITE, 50, SANS, "500"))
    k.over(lab(150, 138.6, "SUPPORT VETERANS", 17, "#b9323a", 99, GROT, "500"))


@plate("Wild Turkey Federation", lambda k: k.rad([(0, "#fffdf2"), (.55, "#ece3a4"), (1, "#e3d88c")], .55, .55, .5), WHITE, decal=True, sx=(97, 284), sy=43, sh=66, ink=INK)
def wild_turkey(k):
    gn = "#1c5a34"
    k.add(panel(k, rect(0, 0, 300, 36, gn) + rect(0, 117, 300, 40, gn)))
    k.add(lab(34, 28.6, "NWTF", 10.6, WHITE, 28, SANS, "900"), blob("22,18! 27,15 33,16 38,13 44,15 48,14! 47,18 40,19.6 30,20", WHITE), lab(35, 32.4, "Conserve. Hunt. Share.", 2.9, WHITE, 29, SANS, "700"))
    k.add(panel(k, f'<g transform="translate(-6 61) scale(.62)">{mo.whitetail()}</g>'))
    k.add(blob("16,92 24,90 32,92 40,98 44,116! 38,117! 34,108 26,106 22,117! 16,117!", "#9a7448"))
    k.add(g(
        "".join(pen(p, "#8a7f78", 1.5) for p in ("78,71 70,69 62,64 54,62", "71,69.6 66,63 63,59", "66,66 58,67 53,66", "74,70 72,63 70,57")) + blob("75,74! 78,70.6 82,70.4 86,72.4 91,74.4 94,77! 93.6,80 90,81! 86,81.6 84,84! 83,92 83,102! 78,110 70,112! 70,98 73,84", "#6b4a34", stroke="#2f2018", sw=.6) + blob("76.6,74! 72.6,70.4 69.6,72 72,76 75.6,77!", "#8a6448", stroke="#2f2018", sw=.5) + blob("90.6,75.4! 93.6,76.6 93,79 91,79.6", "#231610") + circle(84.4, 74.8, .8, INK) + pen("74,88 76,98 73,106", "#4a3020", .8), 0, 0, 1))
    k.add(g(em.turkey(), 50, 96, 1.24))
    k.over(lab(150, 134.6, "NATIONAL WILD TURKEY FEDERATION", 11.4, WHITE, 152, SANS, "800"))


@plate("Zeta Phi Beta Sorority", "#050505", WHITE, sx=(97, 284))
def zeta_phi_beta(k):
    k.add(*(text(18.4, 53 + i * 16.8, c, 12, WHITE, "700", SANS) for i, c in enumerate("FINER")), g(gk.zeta_crest("#1b7ac4", WHITE), 59, 77, 1.34))
    k.over(lab(155, 129, "Zeta Phi Beta Sorority, Incorporated", 11.4, WHITE, 147, "'Brush Script MT','Snell Roundhand',cursive", "600", style="italic"), lab(153, 135.6, "• Scholarship • Service • Sisterhood • Finer Womanhood •", 5.8, WHITE, 154, SANS, "500"))
