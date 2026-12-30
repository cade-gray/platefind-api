"""Florida's collegiate plates, first half: University of Florida to Florida
Southern College, drawn against the FLHSMV license plate brochure (rev. Oct
2026). The second half is fl_campus2.py. School marks are never traced: each
becomes lettering in the school's colours or this file's own drawing of the
animal, in the size and place of the real mark."""

import varsity as v
from al_college import blob, gator, sm, stroke, tiger_profile
from fl_base import INK, PAPER, decal, fl, number, plate, slots
from insignia import arc_text
from kit import OLDSERIF, SANS, circle, ellipse, g, path, rect, star
from lettering import lab

WHITE = "#ffffff"
ROCK = "Rockwell,'Roboto Slab',Georgia,serif"
NARROW = "'Arial Narrow','Helvetica Neue Condensed Bold','Roboto Condensed',Arial,sans-serif"


def clip(k, name, d):
    """A clip path; returns the opening tag of a group that uses it."""
    k.defs.append(f'<clipPath id="{k.id(name)}"><path d="{d}"/></clipPath>')
    return f'<g clip-path="url(#{k.id(name)})">'


def halo(d, fill, *edges):
    """A shape with coloured outlines round it, widest first: (colour, width)."""
    return "".join(path(d, c, stroke=c, sw=w, join="round") for c, w in edges) + path(d, fill)


def dark(k, face, head=WHITE, num=WHITE, line_=WHITE, bottom=None, box="#e9eaee", boxink="#33363c", **kw):
    """A plate with its own dark ground: pale number and a pale DECAL box."""
    plate(k, bottom, face=face, head=head, num=num, line=line_, box=box, boxink=boxink, **kw)


# ------------------------------------------------------------------ plates

@fl("University of Florida")
def florida(k):
    k.face = "#1717a0"
    slots(k)
    decal(k, "#e9eaee", "#33363c")
    k.add(g(lab(150, 34.4, "FLORIDA", 27, "#f04e28", 93, "Impact,'Arial Black',sans-serif", "400", style="italic", stroke="#f3e9ee", sw=1.8)))
    k.add(g(ellipse(52, 36, 54.6, 34.6, WHITE), 14, 47.4, .84), g(gator() + path("M23 13.6L43 20.6L42 24L25 18.4Z", "#0f3a1c"), 14, 47.4, .84))
    number(k, WHITE)


@fl("Florida State University")
def florida_state(k):
    garnet, tan = "#710b17", "#cdb68f"
    dark(k, garnet, tan, WHITE, tan, "FLORIDA STATE UNIVERSITY", y=141.6, size=11, w=151, weight="500", x=151)
    c = clip(k, "disc", "M15 82A36 36 0 1 0 87 82A36 36 0 1 0 15 82Z")
    k.add(circle(51, 82, 38, WHITE), circle(51, 82, 37, "#17171b"), circle(51, 82, 34.4, "none", stroke=tan, sw=1.8), circle(51, 82, 32.4, garnet),
          c + path("M10 40H54L50 60L46 84L56 96L62 120H10Z", "#17171b") + "</g>")
    # an anonymous man in profile, head back and shouting
    k.add(blob("43,55! 50,49 58,49 63,54! 64,58 67,64 72,69! 72,72 68,73! 70,77! 65,79 63,83 67,88! 71.4,91! 72.4,96 68,99 62,97.6 57,95.4! 56,102 60,107! 50,103 45,97! 47,88 41,86 40,80 44,77! 45,68 41,62", "#f7f5f2", stroke="#17171b", sw=1),
          path("M45 50C48 44 54 43 58 46C54 47 52 49 53 53C48 53 44 56 42 62C38 56 40 52 45 50Z", "#17171b"),
          stroke("42,80 45,79 46,83 43,85", "#17171b", 1.1), blob("52,61! 57,56 63,57! 62,60 57,60", "#17171b"), blob("55,64! 59,62 63,64! 59,66", "#17171b"),
          stroke("63,83 58,82 55,79", "#17171b", 1.2), stroke("57,96 53,93 51,88", "#17171b", 1.1), stroke("66,72 63,71", "#17171b", 1),
          stroke("50,82 54,74 59,70", "#a3202c", 2.6), stroke("54,84 57,77 61,73", "#a3202c", 2.6), stroke("64,66 68,65", "#a3202c", 1.8))
    # a feather hung from a round bead
    k.add(blob("28,92! 40,95 56,102 66,110 81,118! 66,120 50,114 38,105", tan, stroke=WHITE, sw=2.4), blob("28,92! 40,95 56,102 66,110 81,118! 66,120 50,114 38,105", tan, stroke="#17171b", sw=.8),
          blob("32,95! 46,104 60,112 80,118! 64,118 48,112 38,104", "#b02a34"), path("M29 93L78 117.6M40 97L43 102M47 100L50 105.6M55 104L58 109.6M42 106L44 102.6M52 112L53 107.6", "none", stroke="#17171b", sw=.8),
          circle(27, 88, 6.4, tan, stroke="#17171b", sw=.9), circle(27, 88, 4.6, "none", stroke="#a3202c", sw=1), lab(27, 89.9, "FSU", 5, "#a3202c", 7.4, SANS, "800"))


@fl("Advent Health University")
def advent_health(k):
    leaf = sm("55,39.4! 56.6,46 51.6,51.6 45.4,56 44.6,64! 40.4,59 41,52.4 49.6,46.6")
    for i, c in enumerate(("#1d4595", "#3bb3cc", "#0f5c63", "#66b22e")):
        k.add(g(path(leaf, c), i * 4.3, i * 4.1))
    k.add(lab(55.4, 102.6, "AHU", 28.6, "#1c3f92", 71, ROCK, "700"))
    plate(k, "ADVENTHEALTH UNIVERSITY", y=133.6, size=11.4, w=155, x=149)


@fl("Auburn University")
def auburn(k):
    navy, orange = "#0c1e4e", "#e87722"
    k.face = "#f1f2f4"
    k.add(rect(0, 0, 300, 32.6, orange), rect(0, 122.4, 300, 28, navy))
    # a wide U with a slab A standing in front of it
    k.add(v.word("U", 38.6, 56, 36, 24.6, navy, orange, s=7, ew=1.1), path("M56.6 52.4L68.6 74.6H44.6Z", "#f1f2f4"),
          v.word("A", 42.4, 52.4, 28.4, 21.6, navy, orange, s=6.2, ew=1.1), lab(55.2, 102, "AUBURN", 15.6, navy, 85, SANS, "400"))
    plate(k, "WAR EAGLE", face=None, head="#f6f0ec", line="#f1f2f4", y=143, size=17.6, w=90, x=150)


@fl("Ave Maria University")
def ave_maria(k):
    navy, green, sil = "#10164a", "#1c8a4e", "#b9bcc4"
    whole = sm("64,41 44,40.4 30,45 20,54! 25,54 17,68 14.4,86 17,102 28,112 43,114 58,108 65,97 69.4,83.4! 66,77.4! 78,81 91,80 96,66 94,56 87,51 83,43 74,39.6")
    k.add(halo(whole, navy, (green, 6), ("#eef0f0", 3)))
    # the G's counter and the gap above its bar
    k.add(path("M69.4 76.8L52 81.2C41 79 34.6 87 36.4 95.4C38 101 45 101.6 51 97.4L45.4 97V86.2H70L70.6 83.4Z", "#eef0f0"), blob("50,81.4! 42,80.6 36,86 36,95 40,100! 41,92 44,86", green))
    k.add(blob("28,65! 36,53 50,47 64,50! 52,52 47,55! 53,58 40,59", sil), stroke("30,72 21,82 19,96 23,106", sil, 1.5))
    # the bulldog: brow, folded ear, wrinkled muzzle and heavy jowl
    k.add(blob("62,45! 76,41 84,45 87,53! 93,57 94,66 90,77! 82,79 70,75 62,66 60,55", sil),
          blob("63,43! 77,41! 76,50 70,55! 66,49", sil, stroke=navy, sw=1.8),
          path("M78 51L87 55L82 57.4L78 55.6Z", navy), circle(82.6, 55, .9, "#f4f4f6"),
          stroke("70,57 73,66 82,67 87,60", navy, 1.5), stroke("66,58 69,70 80,72 86,69", navy, 1.6), stroke("80,60 85,59 90,61", navy, 1.2),
          blob("88,58! 93.6,57 94.6,61 90,62.6", navy), path("M86 69L88 63.4L90.4 67.4L93.4 65.6V69.4Z", "#f4f4f6", stroke=navy, sw=.8))
    plate(k, "AVE MARIA UNIVERSITY", y=137, size=11.8, w=134, x=149)


@fl("Barry University")
def barry(k):
    red, bk = "#c51f3c", "#19181b"
    k.add(lab(46, 47, "Barry", 23, red, 66, ROCK, "700", stroke=red, sw=6.4), lab(46, 47, "Barry", 23, bk, 66, ROCK, "700", stroke=bk, sw=4.6), lab(46, 47, "Barry", 23, "#f4f4f2", 66, ROCK, "700"))
    u = "M12.6 54.6H43.4V67H37.6V90C37.6 102 57.4 102 57.4 90V67H51.6V54.6H81V67H74.6V94C74.6 127 19.6 127 19.6 94V67H12.6Z"
    k.add(halo(u, "#f4f4f2", (red, 6.6), (bk, 4.6)))
    # a parrot in a cocked hat with a red plume
    k.add(blob("54,68 62,62 73,64 74,70! 68,77 58,78", "#a8283a", stroke=bk, sw=.7), stroke("56,71 64,67 71,68", "#5a1420", .9), stroke("58,75 65,72 70,73", "#5a1420", .9),
          blob("34,83! 44,78 54,82 57,90 53,101 42,105! 38,98", "#c9202f", stroke=bk, sw=1.4), blob("50,84! 58,84 60,92 54,101 46,106! 52,96", bk),
          blob("33,66! 37,74 45,69 55,71 63,80! 52,79 42,81 31,86! 29,74", bk, stroke="#4a4a50", sw=.6), stroke("34,82 43,77 54,77 61,80", "#e9e7e4", .8), circle(43.4, 73.4, 1.9, "#e9e7e4"),
          path("M41 76.4L46 76.4", "none", stroke="#e9e7e4", sw=1), blob("40,83 45,83 45,88 41,88", "#f4f4f2"), circle(42, 85.4, 1.2, bk),
          blob("40,86! 32,84 27,88 28,94 33,98! 34,93 39,94", "#eab52a", stroke=bk, sw=1), blob("35,95! 39,95 40,101 36,101", "#c98a1c", stroke=bk, sw=.8))
    plate(k, "Barry University", y=142, size=19, w=154, x=147, family=ROCK, weight="700")


@fl("Beacon College")
def beacon(k):
    b, ink = "#24457f", "#33507f"
    body = circle(0, 0, 44, "#eef0ee", stroke=b, sw=2.2) + circle(0, 0, 34, "#eadfca", stroke=b, sw=1.3)
    body += arc_text("SIGILLUM COLLEGII BEACON", 36.4, 0, 7.4, ink, span=148, family=OLDSERIF, weight="400")
    body += arc_text("lumen vitae abundantiorem", 35.6, 180, 7.6, ink, span=124, family=OLDSERIF, weight="400", inside=True).replace("<g ", '<g font-style="italic" ', 1)
    for s in (-1, 1):
        body += g("".join(ellipse(-39.2 + abs(i) * .5 + d, i * 3.2 + 3, 1.1, 2.4, ink, rotate=r) for i in range(-3, 4) for d, r in ((-1.4, 24), (1.4, -24))) + path("M-38 -9Q-40.4 3 -38 14", "none", stroke=ink, sw=.7), s=s, sy=1)
    body += arc_text("MCMLXXXIX", 24.4, 180, 7, "#2f3a52", span=84, family=OLDSERIF, weight="400", inside=True)
    k.add(g(body, 50, 74.6, .85, 1))
    # an open book on a column, a flame above
    k.add(path("M36.4 66L49.6 70L63 66V83L49.6 87L36.4 83Z", "#5d82ab", stroke=b, sw=1.2), path("M34 69.6L49.6 90L65.4 69.6V85L49.6 98L34 85Z", "#5d82ab", stroke=b, sw=.8),
          path("M38 64.6C42 63 46.6 64 49.6 67.4C52.6 64 57 63 61.4 64.6V81C57 79.6 52.6 80.6 49.6 84C46.6 80.6 42 79.6 38 81Z", "#f2f3f0", stroke=b, sw=1),
          path("M49.6 67.4V84M40.6 69.6Q44 68.6 47.4 71M40.6 73Q44 72 47.4 74.4M40.6 76.4Q44 75.4 47.4 77.8M58.8 69.6Q55.4 68.6 52 71M58.8 73Q55.4 72 52 74.4M58.8 76.4Q55.4 75.4 52 77.8M42 88L49.6 91.6L57.4 88M49.6 88V97", "none", stroke=b, sw=.8),
          blob("49.6,46! 52,53 55.4,58 53,63.6 49,65 45,62.6 44.4,57 48,52", "#c98237"), blob("49.8,54! 52,59 50.6,63.4 48,63 47.4,59.4", "#eebf78"))
    plate(k, "BEACON COLLEGE", y=138.6, size=13.4, w=123, x=144)


@fl("Bethune-Cookman University")
def bethune_cookman(k):
    red, tan = "#d2393c", "#c6a56c"
    k.face = tan
    k.add(circle(57, 82, 41, "none", stroke=red, sw=1.3), circle(57, 82, 39.4, "none", stroke=red, sw=.6), circle(57, 82, 30.6, "none", stroke=red, sw=1.1),
          arc_text("BETHUNE · COOKMAN UNIVERSITY", 32, 0, 7.6, red, span=262, family=SANS, weight="700", cx=57, cy=82), arc_text("2007", 31.6, 180, 7.8, red, span=32, family=SANS, weight="700", inside=True, cx=57, cy=82),
          star(38, 112.6, 2.4, red), star(76, 112.6, 2.4, red),
          path("M31.4 67.4H82.6L57 111Z M57 82L31.4 67.4 M57 82L82.6 67.4 M57 82V111", "none", stroke=red, sw=1.5, join="round"),
          lab(57, 64.6, "1923", 7.4, red, 17), lab(57, 75, "HEAD", 5, red, 14), g(lab(0, 2, "1904", 7.4, red, 17), 36.4, 92, rotate=60), g(lab(0, 2, "1872", 7.4, red, 17), 77.6, 92, rotate=-60),
          g(lab(0, 2, "HEART", 5, red, 16), 48.6, 86.4, rotate=60), g(lab(0, 2, "HAND", 5, red, 14), 65.6, 86.4, rotate=-60))
    plate(k, "BETHUNE-COOKMAN UNIVERSITY", red, None, box=red, boxink="#b52c30", slot="#7f8586", y=141.4, size=11.6, w=164, x=147)


@fl("Eckerd College")
def eckerd(k):
    t, dk = "#4a9a9c", "#2a5a64"
    # a spiral sea shell above the wordmark
    k.add(blob("46,56! 50,54 53,58 52,64! 47,64", "#a9cfcd"), blob("50,55 55,53.4 59,57 62,64! 52,64.4 49,60", t), blob("56,54 60,58 63.4,64.4! 58,64.4", dk),
          stroke("54,62 52,59.6 54,57 57,59 55.6,62", "#e4efec", 1), stroke("45.4,55 43.6,59 46,64", dk, .9), stroke("47.6,57 47,60 48.6,63", t, .8), stroke("59.6,60 60,63", "#a9cfcd", .7))
    k.add(lab(11, 83.6, "E", 15.4, "#26282c", 9, OLDSERIF, "400"), lab(33.6, 83.6, "CKERD", 11.8, "#26282c", 35, OLDSERIF, "400"), lab(60, 83.6, "C", 15.4, "#26282c", 10, OLDSERIF, "400"),
          lab(83, 83.6, "OLLEGE", 11.8, "#26282c", 36, OLDSERIF, "400"))
    plate(k, "ECKERD COLLEGE", y=139.4, size=13, w=121, x=149)


@fl("Edward Waters University")
def edward_waters(k):
    pu, o = "#5b2a86", "#f0922c"
    back = sm("42,49! 52,44 64,46 74,52 79,61 86,70! 92,66 88,58 91,56 97,60 101,70 98,80! 101,84! 100,105! 92,111! 33,111! 22,105! 24,96! 19,84! 34,82! 32,76 23,74 18,67 21,59 31,57 37,64! 44,60! 48,55!")
    k.add(halo(back, pu, (o, 5)))
    # raised paw, shoulders, tail
    k.add(blob("40,82! 38,75 30,73 25,69 24,62 30,60 36,66 42,72 48,70 52,82!", o), "".join(ellipse(x, y, 1.9, 2.5, pu, rotate=r) for x, y, r in ((23.4, 65, -40), (25.8, 61.4, -15), (29.8, 60, 5), (33.6, 62, 30))) + ellipse(30, 67, 3, 2.4, pu),
          stroke("89,83 95,79 96,70 92,62 89.6,59", o, 5), path("M91.4 80.6L97.6 80M93.4 75L98.8 73.6M92.6 69L97 66.6M90.4 63.8L94.6 61.4", "none", stroke=pu, sw=1.8),
          blob("50,82! 50,74 54,66 60,72 72,74 82,78 86,82!", o), path("M55 82L57 74L60 82ZM63 82L66 76L69 82ZM73 82L75 77.6L79 82ZM44 80L46 73L48.6 79Z", pu))
    # the head, jaws parted, turned to the right
    k.add(g(tiger_profile(pu, o), 83.4, 45.6, -.42, .42))
    k.add(lab(61, 86.4, "EDWARD", 9.4, WHITE, 49, SANS, "900"), path("M23 87.6H100.6L98.6 105.4H27L25.6 97Z", pu), lab(61.4, 101.6, "WATERS", 18.8, WHITE, 74, "'Arial Black',Rockwell,sans-serif", "900"),
          path("M32 104H91L89 110.6H34Z", o), lab(61.6, 109.6, "UNIVERSITY", 6.2, WHITE, 51, SANS, "900"))
    plate(k, "EDWARD WATERS UNIVERSITY", y=131.6, size=11.2, w=155, x=150)


@fl("Embry-Riddle Aeronautical University")
def embry_riddle(k):
    navy, gold = "#1d2f7c", "#b98032"
    k.add(circle(49, 75.6, 42.6, "#eef0ee", stroke=gold, sw=1.8), circle(49, 75.6, 40, navy), circle(49, 75.6, 28, "#f0f1ee"),
          arc_text("EMBRY-RIDDLE", 30, 0, 10, WHITE, span=150, family=SANS, weight="800", cx=49, cy=75.6),
          arc_text("AERONAUTICAL UNIVERSITY", 30.6, 180, 6.8, "#dfe3f0", span=162, family=SANS, weight="400", inside=True, cx=49, cy=75.6), lab(49, 54, "1926", 5.4, navy, 12, SANS, "800"))
    # an eagle stooping, wings raised and talons down
    eagle = (path(sm("46,74! 40,70 34,62 31,54! 34,56! 32,49.6! 36,53! 36,47.6! 40,52! 41,48.6! 45,55 47.6,62 49,67! 53,62 60,59 71,56.6! 67.4,60! 71,60.6! 66,63.6! 69,65! 64,67.6! 65.6,70! 60,72.6 "
               "56,75.6! 60.6,78.6 65.4,79.6 68,83! 65.4,83 64,85.4! 60,86.4 56.6,87.6! 57,91 60,94! 63,93.6! 61,96! 62.6,98.6! 59,97.4! 58,99.6! 56,96 52.6,91.6! 52,95 54.6,98! 51.6,97.4! 49.4,99.4! 49,95 48,90.6! 43,90 "
               "38,92.4! 39,89.6! 33,91! 35,87.4! 29.6,87! 35,83 41,80.4!"), gold),
          path("M36.6 56L45 69M40.4 54L47 67M67 59L56 68.6M66.6 64L56 71.6M35 87L43 84.4M39 89.6L45 86", "none", stroke="#f0f1ee", sw=.7), circle(63, 81.4, .8, "#f0f1ee"))
    k.add(g(eagle, 6.4, 9.4, .88))
    k.over(lab(144, 131, "EMBRY-RIDDLE", 9, INK, 71), lab(145, 141, "AERONAUTICAL UNIVERSITY", 9, INK, 130))
    plate(k)


@fl("Everglades University")
def everglades(k):
    gr = "#17503a"
    k.add(lab(31.6, 82, "E", 73, gr, 46, OLDSERIF, "400"), lab(79, 82, "U", 73, gr, 48, OLDSERIF, "400"),
          lab(54, 98.6, "Everglades", 18.6, gr, 88, OLDSERIF, "400"), lab(54, 113.6, "University", 18.6, gr, 87, OLDSERIF, "400"))
    # a heron in flight across the E, neck folded
    bird = sm("4,40! 12,42 21,47 26,53! 22,44 21,33! 28,38 33,46 36,57! 39,60 42,57 41,53 38,50 41,47.4 45.6,49! 56,54! 46.6,53 44.4,54.4 46.6,60 44,66 36,70 28,70.6! 20,71.6 6,67! 16,65 20,63.6! 15,62.6 13,60.4! 15.4,60.4! 10.6,57 9.4,54.4! "
              "12,55! 7.4,51 6.6,48.4! 9,49! 5,44.6!")
    k.add(path(bird, "#eef0ec", stroke="#eef0ec", sw=2.6, join="round"), path(bird, gr),
          path("M26 53C29 56 30 59 30 62M20 62.6C24 64 28 64.6 33 64M25 40.6C28.6 45 30.6 50 31.6 55", "none", stroke="#eef0ec", sw=.8), circle(42.4, 49.8, .7, "#eef0ec"))
    plate(k, "EVERGLADES UNIVERSITY", y=135.8, size=12, w=158, x=147)


@fl("Flagler College")
def flagler(k):
    red, gold = "#b0202a", "#e0a51f"
    d = "M50 34L80 43C80 78 72 108 50 127C28 108 20 78 20 43Z"
    k.add(halo(d, red, ("#80838a", 5.6), (gold, 3)), path(d, "none", stroke=gold, sw=3))
    # a lion rearing to the right, forepaws raised, tail curled up behind
    k.add(path(sm("40,49! 42,45! 44.6,47! 47,44.6! 49,47 53,48.6 55,51! 53.6,53.4 50.6,54! 53,57 55,60 58,58 59.6,53 59,50! 62,48! 63,49.4! 66,49! 65.6,51.6! 67,53! 64,56 62,62 58,67 56,69! 62,71 65,69! 65,66! 68,66.4! 70,68.4! "
                  "71.6,71! 69.6,72.4! 69,75! 66,74.6 60,76.4 55,77 53,82! 57,84 60,89 59,93! 62.4,92! 64.6,94! 64.4,96.4! 65.6,98.6! 62.6,98.6! 60.6,100.4! 57.4,98.6 55.6,94 53,90 47,90! 46.6,94 42,95.6 41,98! 44,100! 44.6,102.6! 42,103.4! "
                  "40,105! 37.6,103! 35,102.6! 37,97 37.6,92.6! 41,90 41.4,84 41,76 41.6,69 39.4,64! 36.6,62! 39,59.6! 36,57! 39,55! 36.6,51.6! 40,52!"), gold),
          stroke("42,87 34,88 32,81 36,74 37,67 33,63 34,58", gold, 1.8), blob("34,60! 31,57 33,53! 35,54! 37,53! 36.6,57", gold),
          path("M50 50.6H52M44 56C46 58 46 62 44 65M48 57C50 60 50 63 48.6 66M52.6 53L55 53.6", "none", stroke="#7c4a10", sw=.8), circle(49.6, 49.8, .8, "#7c4a10"))
    plate(k, "FLAGLER COLLEGE", y=139.6, size=16.2, w=156, x=147)


def _scales(c, y0, y1, w=300):
    """Loose snakeskin: offset rows of rounded diamonds."""
    d, r = "", 0
    y = y0
    while y < y1:
        x = -8 + (r % 2) * 8
        while x < w:
            d += f"M{x} {y}Q{x + 7} {y + 1.4} {x + 8} {y + 6}Q{x + 9} {y + 1.4} {x + 16} {y}"
            x += 16
        y, r = y + 6, r + 1
    return path(d, "none", stroke=c, sw=1.2)


@fl("Florida A&M University")
def florida_am(k):
    gr, dk, o = "#1c5a38", "#0f3320", "#ef6a26"
    k.face = "#101112"
    k.add(rect(0, 0, 300, 31.4, gr), rect(0, 121, 300, 30, gr), clip(k, "skin", "M0 0H300V31H0ZM0 121H300V150H0Z") + _scales(dk, -4, 150) + "</g>", rect(0, 31.4, 300, 2.8, o), rect(0, 118.6, 300, 2.8, o))
    # a rattlesnake's head and neck, jaws wide
    upper = sm("16,104! 24,96 22,88! 20,76 25,64 34,56! 38,47 50,43 60,45 68,42.4 80,42.4 92,43 101,48 102,52 98,55! 84,60 70,64 58,69 52,73! 60,80 72,88 84,95! 86,97 82,99 72,96 60,89 52,82! 49,90 51,100 49,107! 38,107 28,104 22,107!")
    k.add(blob("53,74! 60,69 72,63 88,59 96,56! 95,64 90,64! 84,63 74,66 68,70 74,78 82,84 86,95! 76,89 62,82", "#1f7a48"), blob("66,78 74,78 82,86 84,93! 74,87", "#0f3a24"),
          path(upper, o))
    c = clip(k, "hide", upper)
    marks = "".join(path(f"M{x - 2.6} {y}Q{x} {y - 3.4} {x + 2.6} {y}", "none", stroke="#16130f", sw=1.5)
                    for x, y in ((26, 70), (31, 67), (36, 63), (24, 76), (29, 74), (34, 71), (39, 68), (44, 65), (23, 82), (28, 81), (33, 78), (38, 75), (43, 72), (41, 58), (46, 60), (51, 61), (45, 53), (51, 55), (56, 56), (52, 49),
                                 (58, 50), (27, 88), (32, 86), (37, 83), (24, 95), (29, 94), (34, 92), (21, 101), (27, 100), (33, 99), (84, 47), (89, 48), (94, 48), (87, 52), (92, 53), (97, 51), (82, 53)))
    k.add(c + marks + path("M52 82C44 84 38 92 39 108M39.4 90L50 87M38.4 94.4L50.4 91M38 98.6L50.6 95.6M38 103L51 100.4", "none", stroke="#16130f", sw=1.6) +
          path("M99 54.6C84 57 62 64 50 73C62 83 74 91 88 97", "none", stroke="#16130f", sw=1) + "</g>",
          blob("64,50! 69,46.6 77,47 80,50 76,56 68,58", "#16130f"), blob("67,50.6! 71,48.4 76,49 77.4,51 74,54.6 69,55", "#5f6b60"), ellipse(72.6, 51.4, 1, 3.2, "#f2f1ec"), stroke("60,49 69,44.6 80,47.4", "#16130f", 2.2), circle(97, 47.6, 1, "#16130f"),
          path("M88.6 60C87.4 68 88.6 73 88 77.6C92 73 93.6 66 93 59Z", "#f2f1ec"), path("M95.4 58C95 65 96.4 70 97 74.6C99.4 69 99.8 62 98.4 56.6Z", "#f2f1ec"))
    plate(k, "A&M UNIVERSITY", face=None, head="#d5dcd8", num="#fafafa", line="#d5dcd8", box="#d9dedb", boxink="#33363c", chars="SVT79", y=139.6, size=15.6, w=155, x=150)


@fl("Florida Atlantic University")
def florida_atlantic(k):
    navy, red, sil = "#141f5c", "#c8202c", "#b9bfca"
    k.face = k.lin([(0, "#bb1420"), (.36, "#b01420"), (.62, "#4a1036"), (.8, "#161650"), (1, "#131348")], 0, .1, 1, 0)
    # an owl's glare, seen head on
    half = sm("55,60! 66,59 76,59 84,57 90,53! 90,58! 94,60! 92,64 98,70 101,78 97,87 88,93 76,96 66,95! 61,99 55,104!")
    whole = path(half, sil, stroke=sil, sw=4, join="round")
    face = path(half, navy, stroke=navy, sw=.6)
    face += blob("59,77! 64,70 74,64 85,61! 78,67 68,71 61,79!", red)
    face += blob("61,80! 68,80 74,78 80,74! 79,80 73,84 66,84", "#e9ecf2") + circle(71.6, 79.6, 2.9, navy) + blob("83,73! 88,76 84,86 75,90 64,87! 74,86.6 81,82", sil) + blob("91,70! 95,79 89,88 77,92 68,91! 80,90 88,84 91,77", "#e9ecf2")
    k.add(whole, g(whole, 110, 0, -1, 1), face, g(face, 110, 0, -1, 1), blob("55,82! 58.6,87 58,94 55,101! 52,94 51.4,87", "#d9dde4", stroke=navy, sw=1), path("M55 84V99L52.6 93L52.8 88Z", "#9aa2b2"))
    plate(k, "FLORIDA ATLANTIC UNIVERSITY", face=None, head="#ddd6dc", num="#fbfbfd", line="#ddd6dc", box="#e9eaee", boxink="#33363c", y=141.6, size=11, w=160, x=150, weight="500")


@fl("Florida College")
def florida_college(k):
    b = "#1b1b1d"
    k.face = "#dedfdf"
    # a falcon's head in profile, black line on the bare plate
    k.add(blob("12,66! 24,57 40,50 56,48.6 66,51 73,57! 86,56.6 92,61 91,68 86,73 80.6,78! 81.6,71 78,69! 66,69 57,73 52,82 51.6,103! 44,92 30,77 20,70!", b),
          blob("19,65.6! 30,58.6 44,54 58,53.4 66,55 71,60! 62,62 50,59 45,60! 47,65 55,66 65,63 73,62.6! 75,65 71,66.6 62,67 53,71 48,79 45.6,86! 38,77 28,69.6", "#f1f1f0"),
          stroke("84,59.4 88.4,62.6 87.6,67 85.4,70.6", "#f1f1f0", 1.7), blob("46,60.6! 53,59.6 58,63! 52,65.4 47,64", "#f1f1f0"), circle(52, 62.2, 2.2, b), circle(51.4, 61.6, .6, WHITE),
          stroke("28,72 32,67 38,64", b, 1.5), stroke("33,74.6 36,70 41,67", b, 1.4), stroke("38,77 40,73 43,71", b, 1.2), stroke("79,59.6 77.4,63 78.6,66.4", "#f1f1f0", .8))
    plate(k, "FLORIDA COLLEGE", face=None, y=137, size=14.4, w=151, x=145, ls=.4)


@fl("Florida Gulf Coast University")
def florida_gulf_coast(k):
    blue, gr = "#1d3f9a", "#1a8a57"
    k.face = PAPER
    k.add(rect(0, 126.4, 300, 24, k.lin([(0, "#1a2f86"), (.35, "#1a3a80"), (.75, "#15684f"), (1, "#167848")], 0, 0, 1, 0)))
    # slanting capitals with a green drop, all inside one blue edge
    tf = '<g transform="translate(6 109) skewY(-14) skewX(-16)">'
    word = [v.word("FGCU", 1 + dx, -23 + dy, 88, 24, c, edge, s=6.2, ew=ew, gap=3.6, foot=False) for dx, dy, c, edge, ew in ((1.6, 1.8, blue, blue, 3.6), (0, 0, blue, blue, 3.6), (1.6, 1.8, gr, None, 0), (0, 0, "#f3f5f4", None, 0))]
    k.add(tf + word[0] + word[1] + word[2] + word[3] + "</g>")
    # an eagle's head bent down to the left, crest feathers streaming up
    head = sm("50,79! 47,76 44,68 46,60 48,57! 47,54! 53,55! 56,50 60,47! 60,43! 65,47! 67,40.6! 71,46 73,39.4! 77,46 80,45! 81,51 84,51! 83,58 85,60! 81,66 74,71 64,73 56,71! 53,73")
    k.add('<g transform="translate(1 -3.4)">', halo(head, WHITE, (blue, 3)), path("M64 48L68 56M71 47L72.6 55M77 47.6L77 55M81 52L79 59M82 60L76 64", "none", stroke="#a8bcdc", sw=1.2),
          blob("47,68! 50,64 57,66 57,71! 53,72 52,76 50,79! 46,74", "#b48e4e", stroke=blue, sw=.8), blob("56,71! 62,69.6 62,72 57,73.4", "#8a6a34"),
          blob("54,64! 59,65.6 65,61.6! 63,67 57,68", gr, stroke=blue, sw=.8), circle(60, 65.4, 1.1, blue), stroke("50,61 56,64 66,60.6", blue, 1.8), "</g>")
    plate(k, "FLORIDA GULF COAST UNIVERSITY", face=None, head=blue, num=gr, line="#e6eceb", y=140.4, size=10.4, w=160, x=149)


@fl("Florida Institute of Technology")
def florida_tech(k):
    m, tan, bk = "#7a1a2b", "#a8987a", "#26242a"
    # a comet's track swinging round to an eight-pointed star
    k.add(blob("45,42.6! 36,37.4 24,37 13,41 6,49 6,57 12,63 27,66! 26,68! 11,66 4,59 4,48 11,39.6 24,35.6 37,36", tan), star(46, 45, 7, tan, inner=.34, points=8), path("M46 35.6L47.2 43L46 45ZM54.6 39.6L48 44.6Z", tan, stroke=tan, sw=.6),
          lab(59.6, 76.4, "FLORIDA", 29.6, m, 82, NARROW, "800", stroke=m, sw=.7), lab(76, 100.6, "TECH", 29.6, m, 49, NARROW, "800", stroke=m, sw=.7),
          lab(31.6, 113, "FLORIDA’S", 6.8, bk, 28, NARROW, "400"), lab(56, 113, "STEM", 6.8, bk, 16.6, NARROW, "800"), lab(83.6, 113, "UNIVERSITY", 6.8, bk, 35, NARROW, "400"))
    plate(k, "FLORIDA INSTITUTE OF TECHNOLOGY", y=136.4, size=10.8, w=161, x=147)


@fl("Florida International University")
def florida_international(k):
    navy, gold = "#0c1030", "#b8923f"
    k.face = navy
    # a panther head on, one side of the brow in shadow, fangs bared
    half = blob("56,34! 66,33 75,40 78,47! 84,44 90,40! 88,47 82,52! 86,62 84,74 80,81! 80,72 76,66 73,68! 66,74 60,76! 56,76!", gold)
    half += blob("61,66! 67,60 77,57! 74,66 66,69", navy) + blob("63,66! 68,63 73,62.4! 70,67.4 66,68", "#e9ebf2") + circle(68.4, 65, 1.6, navy)
    ear = blob("80,49! 84,46.6 88,43! 86,48 82,51", navy)
    cheek = blob("56,83! 62,79 70,78 75,82 74,90 67,93 60,90 56,91!", gold) + path("M65 83.6L73.6 81.6M65 86.6L74 86.2M64.6 89L71.6 90.6", "none", stroke=navy, sw=1.2)
    k.add(half, g(half, 112, 0, -1, 1), ear, g(ear, 112, 0, -1, 1), blob("55,34.6! 45,36 39,43 37,52! 44,49 50,47! 43,53 42,56! 49,60 55,68! 56,52", navy),
          rect(55.4, 36, 1.2, 40, gold), cheek, g(cheek, 112, 0, -1, 1), path("M46.6 91.6H65.4L66 104L62 112H50L46 104Z", navy), blob("46,96! 47,110 53,114.6 60,114.6 65.6,109 66.6,94! 70,100 68,112 62,118 50,118 44,111", gold),
          path("M46 91L50.6 93.4L49 101ZM66 91L61.4 93.4L63 101ZM50 111L51 104.6L54 108.4H58L61 104.6L62 111Z", "#eef0f4"), path("M50.6 93H61.4L60.6 96H51.4Z", "#eef0f4"), blob("52,104 56,100 60,104 58,108 54,108", "#8a6a28"),
          blob("49,77! 56,75.6 63,77! 60,82 56,85 52,82", "#dfe1ea", stroke=navy, sw=1.1), path("M56 85V91", "none", stroke=navy, sw=1.4))
    k.add(lab(31.6, 143.4, "FIU", 15.4, "#e9ebf2", 25, "Rockwell,'Arial Black',serif", "900"), g(v.paw("#dfe1ea"), 273.6, 136.6, .155))
    plate(k, "FLORIDA INTERNATIONAL UNIVERSITY", face=None, head=gold, num="#fbfbfd", line=gold, box="#e9eaee", boxink="#33363c", y=143, size=10.8, w=160, x=149.4, weight="500")


@fl("Florida Memorial University")
def florida_memorial(k):
    blue, o = "#2436a4", "#f0922e"
    k.face = "#dfe1e8"
    mane = sm("30,54! 36,51! 36,46! 43,46 50,40 60,38 70,41 77,47! 79,52! 82,55 86,62! 84,65 85,68! 83,71 82,77! 80,82 74,80! 74,88 76,95! 71,91 71,101 60,107! 62,96 56,90! 48,88 38,82 33,74! 35,73! 28,72! 33,64! 30,61! 34,58!")
    k.add(path(mane, blue))
    # the face in profile looking right, locks of mane picked out behind it
    k.add(blob("62,56! 66,51 72,50.6 78,54 84,58.6 88.4,62 89,66 88,71.4 86.4,73.4! 87,77 84.6,81.4 80,82.6 75.6,80! 73,75 66,71 62.6,64", o), blob("56,52! 58,47 64,49! 63.6,54.6 59.4,57.6", o, stroke=blue, sw=1.1),
          blob("82.6,59.4! 87.4,60.6 89.6,64.4 86.6,66.6! 85.4,63", blue), path("M68.6 57.4L75.6 56L79 59.6L73.4 60.2Z", blue), stroke("66.6,55 72,53.4 78,56.6", blue, 1.6), stroke("86.6,66 86,70 88,72.6", blue, 1), stroke("88,73.2 82,73.4 77.4,77", blue, 1.7),
          stroke("76.6,62.6 79.6,65.6 78.6,69.6", blue, 1.1),
          blob("36,61! 44,53 53,50! 46,57", o), blob("41,75! 40,67 46,60 54,56! 48,63 45,70", o), blob("50,79! 47,72 51,64 57,61! 54,68 55,75", o), blob("52,45! 60,41.6 69,43.6! 61,45", o), blob("58,79! 56,72 60,66! 62,73 68,80 70,90! 64,82", o),
          blob("56,86! 62,88 66,94 65,102! 63,94", o))
    k.add("".join(star(x, y, 2.6, o, rot=-90 + r) for x, y, r in ((29, 77.4, 10), (32, 85, 5), (38, 90.4, 0), (45, 94, -5), (53, 97, -5))))
    k.add(lab(57, 113.6, "BIRTHPLACE OF", 6.2, blue, 50, SANS, "900"), lab(57.4, 119.4, "LIFT EV'RY VOICE AND SING", 6.2, blue, 88, SANS, "900"))
    plate(k, "FLORIDA MEMORIAL UNIVERSITY", face=None, y=136, size=11.2, w=160, x=150)


@fl("Florida Southern College")
def florida_southern(k):
    navy, red = "#28409a", "#c8202f"
    k.add(circle(56, 78, 34.6, navy), circle(56, 78, 33, "none", stroke="#eceef2", sw=1), circle(56, 78, 23, "#eceeea", stroke="#eceef2", sw=1.2),
          arc_text("FLORIDA", 25, 2, 7, "#eceef2", span=66, family=SANS, weight="700", cx=56, cy=78), arc_text("SOUTHERN", 26, 147, 5.8, "#eceef2", span=54, family=SANS, weight="700", inside=True, cx=56, cy=78))
    # brush script leaning uphill over a pennant tail
    tail = sm("27,107! 35,99 52,92 74,85 95,78! 81,85.6 66,91.4 56,97 58,99.8! 44,102.8", k=.34)
    letters = lambda c, **kw: g(lab(0, 0, "Mocs", 41, c, 79, "'Brush Script MT','Segoe Script','Snell Roundhand',cursive", "700", **kw), 54, 86, rotate=-17)
    for c, w in ((navy, 5.4), ("#f3f3f1", 2.4)):
        k.add(path(tail, c, stroke=c, sw=w, join="round"), letters(c, stroke=c, sw=w + 1))
    k.add(path(tail, red), letters(red, stroke=red, sw=.6), circle(92, 80, 1.4, navy))
    plate(k, "FLORIDA SOUTHERN COLLEGE", y=138.4, size=11.8, w=163, x=147)
