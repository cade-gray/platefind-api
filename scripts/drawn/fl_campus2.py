"""Florida's collegiate plates, second half: Jacksonville University to Webber
International University. See fl_campus.py."""

import math

import varsity as v
from al_college import blob, lion_front, sm, stroke
from fauna import shark
from fl_base import INK, decal, fl, number, plate, slots
from fl_campus import NARROW, ROCK, WHITE, clip, dark, halo
from insignia import arc_text
from kit import OLDSERIF, SANS, circle, ellipse, g, path, poly, rect
from lettering import lab

BLACK = "'Arial Black','Helvetica Neue',Arial,sans-serif"


@fl("Jacksonville University")
def jacksonville(k):
    gr, gold = "#1c5a44", "#c9b27a"
    c = clip(k, "swell", "M20 40H90V80Q54 72 20 80Z")
    for dy, col in ((1.8, gold), (0, gr)):
        k.add(g(c + path("M37 50H51.4V71.4C51.4 84 28 84 28 72V65H37.6V71.6H41V54.6H36Z M54 50H66V71.6H69.6V50H80V72C80 84 54 84 54 72Z", col) + "</g>", 0, dy))
    k.add(blob("24,87.4! 52,84.6 80,87! 52,88.6", gold))
    # the name dips in the middle, letters all upright
    word, x = "JACKSONVILLE", 13.0
    wid = {"I": 4.2, "J": 6.6}
    for ch in word:
        w = wid.get(ch, 7.6)
        t = (x + w / 2 - 54) / 44
        k.add(g(lab(0, 0, ch, 17.4, gr, w, NARROW, "800", stroke=gr, sw=.7), x + w / 2, 106.4 - 7 * t * t, rotate=-9 * t))
        x += w + .5
    plate(k, "JACKSONVILLE UNIVERSITY", y=137.8, size=11.6, w=151, x=150)


@fl("Keiser University")
def keiser(k):
    navy, blue, pale = "#172a72", "#3f8fd0", "#eef1f6"
    k.add(v.word("K", 7, 28, 41, 56, navy, "#a3abbd", s=11.6, ew=.9), v.word("U", 65, 56, 36.6, 58, navy, "#a3abbd", s=11, ew=.9))
    # a sea hawk stooping to the right between the letters, talons first
    wing2 = sm("64,76! 64,66 69,54! 72,53! 73,58! 76,56! 77.6,66 80,76! 72,82")
    body = sm("38,87! 48,87 52,84! 50,78! 45,76! 47,72! 42,68! 45,65! 41,60! 45,58.6! 42,51! 47,53! 46,41! 51,48! 53,38 60,29! 61,42 63,56 66,68! 74,74 82,76 89,79 91.6,87! 87,91 80,92! 72,94 69,99! 75,99 77,105 72,111 65,110 62,104! 56,98! 58,95! 53,92! 49,92")
    k.add(halo(wing2, blue, (navy, 5), (pale, 2.6)), blob("66,74! 67,64 70,58! 71,66 76,76!", pale), halo(body, navy, (navy, 6), (pale, 3.4)),
          path("M49 57L56 72M50 47L58 68M58 36L60.4 62M46 63L54 74", "none", stroke="#6f86bd", sw=1.3), blob("52,66! 58,72 66,77 75,77.4! 72,81 82,80! 77,87 70,91 62,93! 57,86 56,78", pale),
          blob("72,78! 80,77.4 88,80.4 91,87! 86,85.6 80,84!", blue), blob("88,80! 93.4,84 93,91.4! 90.6,88 86,87.4!", pale, stroke=navy, sw=1), path("M80 81.6L85.6 82L83.4 84Z", WHITE), circle(83.6, 82.8, .7, navy), stroke("70,89 78,89.6 86,90", blue, 1.2),
          stroke("64,102 69,101 73,105 70,108.4 66,106", pale, 1.4), stroke("60,98 65,99", pale, 1.1))
    plate(k, "KEISER UNIVERSITY", y=136.8, size=12.6, w=113, x=148)


@fl("Lynn University")
def lynn(k):
    blue, sil, pale = "#22369a", "#b3b8bf", "#eceeec"
    outer = "M47 24C56 36 70 43 87 43C87 64 82 82 71 97L74 98.6C66 104 56 116 47 130C38 116 28 104 20 98.6L23 97C12 82 7 64 7 43C24 43 38 36 47 24Z"
    inner = "M47 31.6C56 42 68 48 81.6 49.4C81 66 76 80 67 96L69.6 99.4C62 105 54 114 47 126C40 114 32 105 24.4 99.4L27 96C18 80 13 66 12.4 49.4C26 48 38 42 47 31.6Z"
    k.add(path(outer, sil), path(inner, blue))
    # a closed helmet, dark on the left half and light on the right
    k.add(path("M47 36L48.6 45C58 47 65 53 68 63L49.4 58.6V64L68.4 68L65.8 78L69.6 80C68 92 58 98 53 103C50 108 48.4 114 47 121Z", pale), path("M50.6 59.6C57 60.6 63 62.6 67.6 65.4L66.4 59L58 56Z", blue),
          path("M52 69L53.4 86L55 69.6ZM57 70L58 86L60 71ZM61.8 71.4L61.6 84L64.6 72.6Z", blue), path("M52.6 99C60 95 65 89 66.6 81.6L69 81C67.6 91 60 98 52 102Z", blue),
          path("M42.6 59C36 61.4 30 62.4 23.6 66L27 70C32 67.6 38 66.6 42 65.4Z", pale), path("M31 71L33.4 85L35 71ZM36 70L37.4 87L39.4 70ZM41 69.4L42.4 88L44.6 69.4Z", pale), path("M27 71C26 83 31 92 41 97C35 90 31 84 30 71Z", pale))
    plate(k, "LYNN UNIVERSITY", y=137.4, size=11.8, w=104, x=147)


@fl("New College of Florida")
def new_college(k):
    navy, gold, pale = "#17195e", "#b98d52", "#e8ebf0"
    k.face = navy
    k.add(rect(0, 125.6, 300, 25, gold))
    # a banyan with a scowling face, flexing two trunks, aerial roots hanging from its elbows
    k.add(path("M50 62L38 50M44 57L33 52M70 62L82 50M76 57L87 52M48 56L44 47M72 56L76 47", "none", stroke=gold, sw=2.6, cap="round"))
    leaves = ""
    for ring_, (rx, ry, n) in enumerate(((33, 9.4, 24), (24, 6.6, 18), (15, 4, 13), (6, 1.6, 6))):
        for i in range(n):
            a = 2 * math.pi * (i + ring_ * .4) / n
            x, y = 60 + rx * math.cos(a), 42.4 + ry * math.sin(a)
            leaves += g(path("M-4.4 0Q0 -3 4.4 0Q0 3 -4.4 0Z", pale if (i + ring_) % 4 else "#c9ab7c", stroke=navy, sw=.7), round(x, 1), round(y, 1), rotate=round(math.degrees(math.atan2(math.sin(a) * 1.5, math.cos(a)))))
    trunk = sm("47,50! 50,60 48,68! 50,74 56,78! 64,78 70,74! 72,68 70,60 73,50!")
    k.add(path("M31 82V104M35.6 82V104M41 80V104M89 82V104M84.4 82V104M79 80V104", "none", stroke=gold, sw=1.9, cap="round"))
    arm = blob("46,72! 38,72 34,64! 37,60 41,63 41,57! 30,55.6 27,62 26,74 28,84! 34,86 42,83 46,86!", gold, stroke=navy, sw=1.2) + blob("30,57! 31,54.4 41,54 42.4,59 38,61.4 31,61", gold, stroke=navy, sw=1.2) + stroke("33,55 33,59", navy, .8) + stroke("36,54.4 36,59", navy, .8) + stroke("39,54.4 39,58.6", navy, .8)
    arm += stroke("30,70 33,76 40,77 44,73", navy, 1)
    k.add(blob("44,72! 52,69 60,70 68,69 76,72! 75,84 71,90 70,104! 50,104! 49,90 45,84", gold), arm, g(arm, 120, 0, -1, 1), path(trunk, gold, stroke=navy, sw=1.2), leaves,
          path("M50 57.6L58 61.4L57 64L51.4 62.4ZM70 57.6L62 61.4L63 64L68.6 62.4Z", navy), path("M52.6 60.6L56 62.2L53.6 62.6ZM67.4 60.6L64 62.2L66.4 62.6Z", "#8fc4e4"), stroke("49.4,55.6 54,58 58.6,60", navy, 1.4), stroke("70.6,55.6 66,58 61.4,60", navy, 1.4),
          blob("53,67! 60,65.6 67,67! 66.6,71 60,72.4 53.4,71", pale, stroke=navy, sw=1), path("M53.6 69H66.4M56.6 66.6V71.6M60 66V72M63.4 66.6V71.6", "none", stroke=navy, sw=.7),
          stroke("48,82 54,85.6 60,82.6 66,85.6 72,82", navy, 1), path("M60 86V101M52 90Q56 92 59 90M68 90Q64 92 61 90M52 95Q56 97 59 95M68 95Q64 97 61 95", "none", stroke=navy, sw=.8))
    k.add(path("M21.6 105C46 97 74 97 98.4 105L96 121C74 113 46 113 24 121Z", navy, stroke=pale, sw=1),
          arc_text("THE MIGHTY BANYANS", 116, 0, 11.6, pale, span=33.4, family=NARROW, weight="800", cx=60, cy=227.6))
    dark(k, None, "#dfe2ea", "#fafbfd", navy, box="#dfe3ea")
    k.over(lab(149, 144.6, "NEW COLLEGE OF FLORIDA", 20, navy, 228, "Impact,'Arial Narrow',sans-serif", "400"))


@fl("Nova Southeastern University")
def nova(k):
    navy, tl, sil = "#22408f", "#1c4a55", "#aeb4ba"
    w = lambda c, e, ew, dy=0: v.word("NSU", 15, 74 + dy, 78, 27, c, e, s=6.8, ew=ew, gap=4.6, skew=13, lift=(0, 4, 0))
    k.add(w(tl, tl, 5), w("#e6eaec", "#e6eaec", 3.8), w(sil, sil, 2.8), w(navy, "#eef0f2", 1.2))
    k.add(g(shark("#7d868e", "#1a2329", "#eef0f1"), 24, 38.6, .8, .66))
    plate(k, "NOVA SOUTHEASTERN UNIVERSITY", y=133.4, size=12.6, w=202, x=149)


@fl("Palm Beach Atlantic University")
def palm_beach_atlantic(k):
    navy, pale = "#141f42", "#c9d2dc"
    # a sailfish leaping, bill up to the right, sail spread, tail curled under
    sail = sm("21,40! 32,42 42,48 51,53! 42,56 34,62 28,70 24,78! 14,74 9,66 9,60 15,52 20,47")
    k.add(path(sail, navy), path("M24 44Q32 47 46 54M21 49Q30 51 40 56.6M17 54Q26 55 35 61M14 59.6Q22 60 31 65.4M12 65.4Q19 65.4 28 70.6M14 71Q20 71 25.6 75", "none", stroke="#a9b6c4", sw=1.1))
    k.add(path(sm("102,38! 84,49 72,54.6 62,55.4 50,53 38,58 29,67 23,77! 24,86 30,94! 36,99 44,101! 50,100 55,97! 59,103 62,108 67,113! 60,104 58,95! 60,87 67,75! 59,80 54,88 52,94! 46,95 42,93! 44,86 47,79 46,74! 54,75 62,72! 68,71 72,69 78,66.4! 70,66.4 66,65! 76,57 88,48"), navy),
          blob("40,63! 50,57.4 60,58.6 66,57.4! 62,63 64,67 70,68.6! 60,71 52,71 45,72 40,75! 34,72", pale), blob("30,76! 36,72 42,75 44,79! 40,87 40,92! 32,88 28,82", "#e3e8ec"),
          path("M44 60.6Q43 67 47 71M49.4 58.6Q47.6 66 52 70.6", "none", stroke=navy, sw=1.5), circle(57.6, 60.6, 2, navy), circle(57, 60, .6, WHITE), path("M60 64.6Q66 64 74 58", "none", stroke=pale, sw=.8),
          blob("5,79! 16,72 30,69 44,71! 38,76 26,74.6 16,76", navy, stroke="#eceeea", sw=1), blob("48,77! 55,79 57,85 52,90! 50,84", navy, stroke="#eceeea", sw=.8), path("M33 76.4Q31 83 35 91M37 75.4Q34.4 82 37.6 91M41 76.4Q37.6 82 39.6 89", "none", stroke="#7f8ea6", sw=1))
    k.add(blob("38,97! 41,103 46,106! 45,100", navy), blob("34,95! 36,101 39,104! 39,98", navy))
    plate(k, "PALM BEACH ATLANTIC UNIVERSITY", y=135.4, size=10.4, w=164, x=148)


@fl("Ringling College of Art and Design")
def ringling(k):
    # overlapping slabs of colour with a white picture frame laid over them
    for c, p in (("#7f9fd0", "10 58,29 47.6,68 68,68 85,56 92,29 78,29 62"), ("#26b0ac", "10 58,22.6 51,22.6 64"), ("#c98f6c", "68.6 47.6,97.6 33.4,97.6 73,68.6 73"), ("#d9702a", "71 66,71 53,82 50.6,92 52,97 57,97 67"), ("#8d9280", "68.6 67,87 67,87 78,68.6 86"),
                 ("#4a3aa0", "42.6 61.6,57 61.6,68.6 68,68.6 81,42.6 74.6"), ("#4a3aa0", "78 82,87 78,87 88,82 88"), ("#8aa8d6", "57 93,68 86,87 84,87 93"), ("#c97f5c", "10 78.4,16 80,10 84"), ("#1f9a3c", "10 86,20 80.6,24 84,24 90,10 90"), ("#d9b02a", "10 90,38 90,25.6 104,10 97"),
                 ("#c01f78", "25.6 104,36 98.4,48.6 98.4,48.6 116.6"), ("#17171a", "48.6 100,58 113.6,50.6 116.6,48.6 113"), ("#cfd0d4", "51 100,58 100,64 109,58 112"), ("#17171a", "58 100,62.6 100,68 107,64 109"), ("#26b0ac", "62 100,72 100,80 112,68 106.6"), ("#7f9fd0", "72 100,92 100,106.4 107,87.6 116.6,80 112.6"),
                 ("#17171a", "30 90,48.6 77.6,48.6 93.6,34 93.6"), ("#17171a", "94 84,97.6 82,97.6 102,94 100"), ("#17171a", "78 93.6,87 88.6,87 93.6")):
        k.add(poly([tuple(map(float, q.split())) for q in p.split(",")], c))
    k.add(path("M22.6 54.6H94V100H22.6ZM29 61.4V93.6H87.4V61.4Z", "#eceeea").replace("<path ", '<path fill-rule="evenodd" '))
    plate(k, "RINGLING COLLEGE OF ART + DESIGN", y=139, size=10.4, w=161, x=150)


@fl("Rollins College")
def rollins(k):
    blue, gold = "#2a4a9c", "#c9b273"
    k.add(lab(55, 81.6, "Rollins", 25, blue, 75, "'Bodoni 72','Playfair Display',Georgia,serif", "500"), rect(17.6, 87.8, 21, .9, gold), rect(71, 87.8, 21, .9, gold), lab(54.8, 90, "EST. 1885", 5.2, blue, 25, SANS, "800"))
    plate(k, "ROLLINS COLLEGE", y=137, size=11.8, w=109, x=150)


@fl("Saint Leo University")
def saint_leo(k):
    gr, gold = "#1c6a42", "#d9971e"
    c = clip(k, "sun", "M30 75.6V40H86V75.6Z")
    k.add('<g transform="translate(2.6 0)">')
    k.add(c + circle(58, 65.4, 22.6, gr) + circle(58, 65.4, 21, "#eceeea") + circle(58, 65.4, 19.8, gold),
          # a lion's head looking left, mane blowing back in waves
          blob("51,50.4! 47.4,53.4 44,57.6 40,60.6! 38.4,63.4 39.6,67.4! 39.6,70.8 42,73.4! 47,73 50,77 74,77! 78,72 78,60! 70,54 62,48 56,46 53,48.4!", gr),
          "".join(stroke(f"{x},{y} {x + 6},{y - .6} {x + 12},{y + 4} {x + 19},{y + 3} {x + 25},{y + 6}", "#eceeea", 1.5) for x, y in ((55, 51), (53, 56), (51.6, 61), (51, 66), (49.6, 71))), stroke("55,48 51.6,56 51,64 48,72", "#eceeea", 1.2),
          path("M45 58.6L49 57.6L47.4 60Z", gold), stroke("39.4,67.4 43,66.6 46.6,68.4", gold, 1.1), stroke("39,62.4 40.6,62.4 41,64", gold, .8), path("M52 50L55.4 47L57 52L53.6 54Z", gr, stroke=gold, sw=.7), "</g>")
    k.add(rect(14, 74.4, 24.6, 1.4, gr), rect(77.4, 74.4, 26.6, 1.4, gr), lab(9.6, 95, "S", 25, gr, 12.6, OLDSERIF, "400"), lab(38.4, 95, "AINT", 20, gr, 46, OLDSERIF, "400"), lab(85, 95, "LEO", 20.6, gr, 38, OLDSERIF, "400"),
          lab(59, 105, "UNIVERSITY", 9.6, gr, 88, OLDSERIF, "400", ls=2.2))
    k.add("</g>")
    plate(k, "SAINT LEO UNIVERSITY", y=138, size=11.8, w=138, x=150)


@fl("St. Thomas University")
def st_thomas(k):
    navy, red = "#1f2560", "#b52a3c"
    for body, x, y, w, h, s in (("S", 6.6, 59.6, 29, 31.6, 8.4), ("U", 66.6, 59.6, 33.6, 31.6, 8.8), ("T", 29.4, 40.6, 48, 50.6, 14)):
        k.add(v.word(body, x, y, w, h, navy, "#e9e4e6", s=s, ew=.8, edge2=red, ew2=1.6))
    k.add(lab(52, 107.6, "ST.THOMAS", 17, navy, 92, OLDSERIF, "700"), lab(51.6, 116.8, "UNIVERSITY", 9.4, navy, 91, OLDSERIF, "400", ls=2.6))
    plate(k, "ST. THOMAS UNIVERSITY", y=138.4, size=12.6, w=143, x=147)


@fl("Southeastern University")
def southeastern(k):
    bk, red = "#1b1a1d", "#d2233c"
    k.add(lab(53.4, 64, "SOUTHEASTERN", 6.6, bk, 52, SANS, "800", style="italic"), lab(82, 70, "UNIVERSITY", 6, bk, 39, SANS, "800", style="italic"))
    k.add(path("M29 66H61.4L59.4 73H41L39.6 76.6H53L51 83H37L33 90H19.6Z", bk), lab(73.4, 90, "ire", 32, bk, 54, BLACK, "900", style="italic", stroke=bk, sw=.6),
          blob("4.6,81.6! 14,74 24,76 30,75.4! 25,73 20.6,74! 26,69.6 34,72 41,73 46,72.6! 50,76 46,82 38,83.4! 28,80 18,78.4 10,79.4", red, stroke="#eceeea", sw=.8), stroke("14,77.4 24,77.6 32,79.6 40,79", "#f5a0a8", .8))
    plate(k, "SOUTHEASTERN UNIVERSITY", y=138.2, size=11.6, w=152, x=148)


@fl("Stetson University")
def stetson(k):
    gr, gy = "#17573f", "#4d524f"
    k.add(circle(50, 75, 43, "#eceeea", stroke=gr, sw=1), circle(50, 75, 40.6, gr), circle(50, 75, 25, "#eceeea"),
          arc_text("STETSON UNIVERSITY", 28.4, 0, 11, "#eceeea", span=262, family=OLDSERIF, weight="400", cx=50, cy=75), arc_text("·FLORIDA·", 28.6, 180, 7.6, "#dfe5e0", span=64, family=OLDSERIF, weight="400", inside=True, cx=50, cy=75),
          arc_text("PRO DEO ET VERITATE", 18.6, 0, 6, gy, span=206, family=OLDSERIF, weight="400", cx=50, cy=75), lab(50, 94.4, "1883", 7.4, gy, 14, OLDSERIF, "400"))
    # an oil lamp burning on a stack of books
    k.add(path("M41 74C44 73 45.6 75.6 48 76.6H55C58 75 59 72 57 71L58.4 69.6C61.6 71 60 76.6 56 79C54.6 80 53.6 80.4 53 81L54.6 83.4H46.6L48.4 81C45 79.6 44 76.4 40.6 75.6ZM47.6 75.6C48 72.4 54.6 72.4 55 75.6ZM50.4 70.4H52.2V72.8H50.4Z", gy),
          stroke("41,73 39.4,70 42,67.6 40.4,64.6", gy, .9), path("M36 83.4L62 81.6L66 83.4V86.4L42 90L35.6 87Z", gy), path("M36.6 85L42 87.6L65 84.4M42 87.6V89.6M36.4 86.6L42 89", "none", stroke="#eceeea", sw=.6), stroke("48,78.4 54,78.4", "#eceeea", .5))
    plate(k, "STETSON UNIVERSITY", y=138, size=14, w=156, x=149, weight="700")


@fl("University of Alabama")
def alabama(k):
    c, pale = "#a3182c", "#f0f1f1"
    k.face = pale
    k.add(rect(0, 0, 300, 32.6, c), rect(0, 120.6, 300, 30, c), circle(54.6, 76.6, 38.4, "#1b1a1c"), circle(54.6, 76.6, 37, pale), circle(54.6, 76.6, 35.6, "#ac1b30"), circle(54.6, 76.6, 23, pale),
          arc_text("ALABAMA", 26, 0, 9.6, pale, span=140, family=ROCK, weight="800", cx=54.6, cy=76.6), arc_text("CRIMSON TIDE", 26, 180, 8.8, pale, span=168, family=ROCK, weight="800", inside=True, cx=54.6, cy=76.6),
          stroke("39,87 43,90 48,85 55,71 60,62.4 63,61 62,68 62,82 64,88.4 68,88", "#ac1b30", 4), stroke("46,79 54,76.6 65,77", "#ac1b30", 3), stroke("39,87.4 40,84 43,84", "#ac1b30", 2.4), stroke("53,65 56,61.6 63,61.4", "#ac1b30", 2.4))
    plate(k, "ROLL TIDE", face=None, head=pale, num=INK, line=pale, box="#eceff0", boxink="#9a3a44", y=143, size=18.6, w=131, x=147, ls=1)


@fl("University of Central Florida")
def central_florida(k):
    gold, bk, pale = "#b98d3c", "#2b2823", "#dfe3e8"
    dark(k, bk, gold, "#fafbfd", gold, box="#e2e6e9", slot="#8b8a86")
    k.over(lab(152, 143, "UNIVERSITY OF CENTRAL FLORIDA", 13.4, gold, 256, NARROW, "400", ls=1))
    # gold block letters stepping down to the right, leaning, in a pale outline
    lets = (("U", 28, 44, 32, 37, 9), ("C", 52, 58.4, 28, 35, 8.6), ("F", 75.6, 73, 29, 36, 8.4))
    lay = lambda col, edge, ew, dx=0, dy=0: "".join(v.word(b, x + dx, y + dy, w, h, col, edge, s=s, ew=ew, skew=9, foot=False) for b, x, y, w, h, s in lets)
    k.add('<g transform="translate(4.6 6.6) scale(.9)">', path("M34 39.6H11L25 51Z", pale, stroke=pale, sw=2.4), lay(pale, pale, 5.6), lay(bk, bk, 4.2), path("M42 40.4H15.4L27.6 51.4H40ZM41 41H52L46 74H36ZM60 64H78L74 86H57Z", bk),
          lay("#e3c078", None, 0, -.5, -.7), lay("#7a5a22", None, 0, .8, .9), lay(gold, None, 0), "</g>")


@fl("University of Georgia")
def georgia(k):
    bk, red, pale = "#1d1c1e", "#b8122e", "#f0f1f2"
    k.face = pale
    k.add(path("M0 0H300V37Q150 21 0 37Z", bk), path("M0 150V118Q150 134 300 118V150Z", red), ellipse(53, 78, 44.4, 29.4, red), ellipse(53, 78, 42.8, 27.8, pale),
          clip(k, "oval", "M12.6 78A40.4 25.4 0 1 0 93.4 78A40.4 25.4 0 1 0 12.6 78Z") + rect(10, 50, 90, 60, bk) + ellipse(53, 78.4, 21, 16.4, pale) + rect(66, 69.4, 30, 5.4, pale) + rect(46, 74.6, 50, 8.4, bk) + "</g>",
          circle(88.6, 101, 1, "#6a6a6e"))
    plate(k, "THE UNIVERSITY OF GEORGIA", face=None, head=pale, num=INK, line="#f4e9eb", box="#e9ebee", boxink="#33363c", y=141.6, size=10.4, w=160, x=149)


@fl("University of Miami")
def miami(k):
    o, gr, pale = "#e2502a", "#1f7a3c", "#e9ecee"
    k.face = "#0c0c0e"
    u = "M27.6 56H51.6V82C51.6 90 57 92.6 69 92.6C81 92.6 86.4 90 86.4 82V56H110.4V88C110.4 100.6 98 105.6 69 105.6C40 105.6 27.6 100.6 27.6 88Z"
    k.add(g(path(u, pale, stroke=pale, sw=2.6) + clip(k, "l", "M20 40H68V120H20Z") + path(u, o) + "</g>" + clip(k, "r", "M70.4 40H120V120H70.4Z") + path(u, gr) + "</g>", 1.4, 3.6, .935))
    dark(k, None, "#e4e6e8", "#fafbfd", "#e4e6e8", "UNIVERSITY OF MIAMI", y=140.6, size=12.4, w=148, x=150)


@fl("University of North Florida")
def north_florida(k):
    navy, lt, pale = "#14164a", "#3aa0e0", "#e2e6ee"
    k.face = navy
    k.add(rect(0, 120.4, 300, 30, lt), rect(0, 119.6, 300, 1, "#a9c4dc"))
    slots(k)
    decal(k, "#dfe3ea", "#33363c")
    k.add(lab(149, 27.4, "FLORIDA", 25, "#5ab0e4", 97, "Impact,'Arial Narrow',sans-serif", "400", ls=1.4))
    lets = (("U", 19.6, 42.6, 28, 40, 7.4), ("N", 44.6, 55, 30, 41, 6.6), ("F", 72, 67.4, 25, 41, 7.4))
    lay = lambda c, e, ew: "".join(v.word(b, x, y, w, h, c, e, s=s, ew=ew) for b, x, y, w, h, s in lets)
    k.add(lay(pale, pale, 4.4), lay(navy, navy, 3.2), path("M29 42H38V74H29ZM48 56H71V94H48ZM56 52.6H68V60H56ZM80 73H88V86H80Z", navy), lay(pale, None, 0))
    number(k, "#fafbfd")
    k.over(lab(150, 140.6, "UNIVERSITY OF NORTH FLORIDA", 19, navy, 289))


@fl("University of South Florida")
def south_florida(k):
    gr, gold, pale = "#17502f", "#c2b377", "#e9ecea"
    dark(k, gr, gold, "#fafbfa", gold, box=gold, boxink="#8f8250")
    k.add(rect(15, 125.8, 271, 1.2, gold))
    k.over(lab(151, 141.8, "UNIVERSITY OF SOUTH FLORIDA", 15.4, gold, 272))
    # a slab U whose arms sweep out into a bull's horns
    u = ("M36 41C42 48 41 57 31 64.6H56L43 95.6L46.6 99.4H52L62 87L61 81.6L66 79L69 66.4C73 65 79 66 86 65.6C93 63 92 57 87.4 53.4C88 48 92 45 96.4 42.4C94.4 50 96 55 101 59.6C105 68 101 76 92 79.4L79.6 81L73.4 92.4L76 95L60 113H28.4L21 104.4L31.6 92L28.6 86.4L33.4 82L32 78.6"
         "C20 79.4 14.6 74 14.6 66.6C15 58.6 21 54 28 53C33 51 36 47 36 41Z")
    k.add(path(u, gold, stroke=gold, sw=6.4), path(u, gr, stroke=gr, sw=3.4), path(u, pale))


@fl("University of Tampa")
def tampa(k):
    red, bk = "#c01f2e", "#1b1a1c"
    u = "M11.6 34H43V42H36V84C36 92 40 98 47 101V106C30 104 18.6 96 18.6 80V42H11.6ZM56 34H81V42H73.4V80C73.4 92 66 100 55 104V97C61 94 64.4 88 64.4 81V42H56Z"
    t = "M88 40C90 50 82 57.6 72 57.4H56V104H65V112.6H33V104H41V57.4H24C16 57 11 60 9.6 65C6.4 56 12 48.4 22 48.4H70C78 48.6 84 46 88 40Z"
    for d in (u, t):
        k.add(path(d, bk, stroke=bk, sw=3.4, join="miter"), path(d, red))
    # the U's right stem comes back over the T's bar
    k.add(path("M64.4 45H73.4V57H64.4Z", red), path("M64.4 45V57.4M73.4 45V57.4", "none", stroke=bk, sw=1.7), lab(70, 111, "TM", 3.2, bk))
    plate(k, "THE UNIVERSITY OF TAMPA", y=135.4, size=11.8, w=159, x=147)


@fl("University of West Florida")
def west_florida(k):
    blue, navy = "#2f74c4", "#23285f"
    k.face = k.lin([(0, "#2563b0"), (.22, "#2d6fba"), (.42, "#9cbfe2"), (.56, "#e3eaf2"), (.8, "#dfe8f2")])
    k.add(rect(90, 120.6, 210, 30, "#2560ae"))
    # an Argonaut's head in a crested helmet, cropped by the left edge
    edge = sm("0,0! 76,0! 70,12! 64,22! 80,32 92,46 98,64 100,84 96,104! 94,118! 103,124! 94,150! 0,150!")
    k.add(path(edge, "#a9aeb2"), g(path(edge, navy), -5.4, 0), path("M20 0L10 8V18L26 14L30 20L42 9L48 14L60 0Z", "#2f9a68"), path("M8 20L20 14L22 24ZM24 20L36 15L36 24Z", "#2f9a68"),
          blob("0,38! 20,34 40,38 52,49! 56,44! 74,56 84,76 86,100 80,112! 82,122! 76,150! 0,150! 0,110!", blue), path("M0 40C20 34 40 38 53 49L56 44L64 48", "none", stroke=navy, sw=2.4))
    k.add(path("M0 72L48 58L53 56L79 71L80 90L78 112L68 122L66 150H49L46 122L0 98Z", navy), path("M4 74.6L46 64.4L49 96L45 102L58 112L68 104L62 96L60 64L78 74L78 90L75 108L63 119L61 150H54L52 118L8 97Z", navy, stroke=blue, sw=3),
          path("M55.6 62L58.4 98L55 104", "none", stroke=blue, sw=2.2), path("M0 107L42 125V150", "none", stroke=navy, sw=3), path("M86 100L74 122V150", "none", stroke=navy, sw=3),
          path("M22 81L28 86L35 87.4L41.6 84.4L34 84.6L28.6 82.4L23 81.2Z", WHITE, stroke=WHITE, sw=1), path("M67 85L72 86.4L77 80.6L73 83.4Z", WHITE, stroke=WHITE, sw=1))
    slots(k, "#8f9692", "#7d848a")
    decal(k, "#dfe7ef", "#4a6a96")
    k.add(lab(151, 26, "FLORIDA", 25, "#e6eaee", 124, "'Arial Rounded MT Bold','Eurostile','Helvetica Neue',sans-serif", "700"))
    number(k, "#2c2a30")
    k.over(lab(199, 131.6, "UNIVERSITY OF WEST FLORIDA", 9.2, "#e6eef6", 188, "'Eurostile','Helvetica Neue',sans-serif", "500", ls=1))


@fl("Warner University")
def warner(k):
    gold, navy = "#c98f22", "#1f1f52"
    k.add(path("M7 39.4H87C87.4 74 86 108 47 124C8 108 6.6 74 7 39.4Z", gold), g(lion_front(navy, gold), 18.6, 53.6, .568, .54),
          path("M32.6 61L29 50.6L36 52.6L38.4 47L43.6 51L47 44.6L50.4 51L55.6 47L58 52.6L65 50.6L61.4 61Q47 57.4 32.6 61Z", navy, stroke=gold, sw=1), path("M35.6 57L34 53.8L38 55L39.6 50.6L44 54.4L47 49.2L50 54.4L54.4 50.6L56 55L60 53.8L58.4 57Q47 54.4 35.6 57Z", gold))
    tuft = path("M32 60C24 61 19 66 16 71C20 70 23 70 25 71C22 75 20 79 20 84C23 80 27 77 31 76Z", navy)
    k.add(tuft, g(tuft, 94, 0, -1, 1))
    plate(k, "WARNER UNIVERSITY", y=137.4, size=12.4, w=129, x=149)


@fl("Webber International University")
def webber(k):
    gr = "#2b4a22"
    k.add(lab(18.6, 81.6, "W", 29, gr, 26, OLDSERIF, "700"), lab(61, 81.6, "EBBER", 23, gr, 60, OLDSERIF, "700"), path("M82 72L88 72L102 89.6H94.6Z", gr), rect(12, 83.6, 82, .9, "#c7a25a"),
          lab(52.4, 91, "International University", 7.8, "#1b1b1e", 82, OLDSERIF, "700"), circle(98.6, 64.4, .9, "#26282c"))
    plate(k, "WEBBER INTERNATIONAL UNIVERSITY", y=136, size=10.4, w=160, x=149)
