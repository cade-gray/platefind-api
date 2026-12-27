"""North Dakota's plates, drawn against the images in the DOT's Special Request
Plate Search (apps.nd.gov/dot/mv, Dec 2026); references are in
reference-images/north-dakota/. Nearly all of them put an emblem at the left of
the Legendary sheet: a blue sky over a badlands sunset with a bison at the right."""

import math

import insignia as ins
from fitted import BOX, fit
from greatlakes import INK, NARROW, WHITE, WIDE, ring, rows, seal, spread
from insignia import arc_text, wave
from kit import OLDSERIF, SANS, SLAB, circle, drawn, ellipse, g, line, path, rect, star
from lettering import lab
from newengland import blob, put
from ok_college import viking_profile

NAVY = "#17284f"


def nd(design):
    return drawn("North Dakota", design)


def sticker(k, fill="#10161c", c="#8fb4c4", words=("PLACE", "STICKER", "HERE"), x=256, y=8):
    k.over(rect(x, y, 28, 20, fill, stroke="#0c0f12", sw=.6), "".join(lab(x + 14, y + 6.8 + i * 5.6, t, 5, c, w, SANS, "400") for i, (t, w) in enumerate(zip(words, (16, 21, 13)))))


def head(k, c="#a85524", edge=INK, y=33, w=162, legend=INK):
    if legend:
        k.over("".join(lab(108 + i * 10.6, 15, ch, 7, legend, None, OLDSERIF, "400") for i, ch in enumerate("LEGENDARY")))
    k.over(lab(150, y, "NORTH DAKOTA", 20, c, w, "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif", "700", stroke=edge, sw=2.6 if edge else None))


def wheat(x, y, r, flip=1):
    grain = "".join(path(f"M{s * .2} {-i * 4}C{s * 2.2} {-i * 4 - 1} {s * 2.4} {-i * 4 - 5} {s * .9} {-i * 4 - 6.4}C{s * .1} {-i * 4 - 5} 0 {-i * 4 - 2} {s * .2} {-i * 4}Z", "#a8622a") for i in range(4) for s in (-1, 1))
    return g(line(0, 16, 0, -20, "#c99a5c", .8) + grain, x, y, flip, 1, rotate=r)


def sheet(k):
    """The Legendary base: sky, cloud edge, sunset, badlands and bison."""
    k.face = k.lin([(0, "#9ed3e8"), (.12, "#6fc0dd"), (.4, "#9dd4e6"), (.62, "#c9dbdd"), (.74, "#e2a878"), (.86, "#ef8f35"), (1, "#c5531c")])
    k.add(blob([(-6, -6), (74, -6), (52, 3), (34, 6), (22, 12), (10, 15), (5, 24), (-6, 28)], WHITE, opacity=.6), blob([(306, -6), (258, -6), (268, 3), (286, 5), (294, 14), (306, 20)], WHITE, opacity=.5))
    k.add("".join(ellipse(x, y, w, h, WHITE, opacity=o) for x, y, w, h, o in ((18, 38, 7, 2.4, .7), (30, 34, 4, 1.6, .6), (14, 47, 8, 2, .5), (200, 6, 20, 1.6, .5), (120, 88, 120, 3, .16), (200, 98, 90, 2.4, .2))))
    k.add(rect(0, 118, 300, 14, k.lin([(0, "#f7b24a", 0), (.6, "#fbbf45", .75), (1, "#f3a03a", 0)], 1, 0)), circle(230, 132, 9, "#fdd84e"))
    k.add(path("M0 134L10 130L20 131L26 136L40 135L52 131L70 133L84 129L96 132L120 130L140 133L166 131L186 134L204 133L222 136L240 134L300 138V150H0Z", "#4b2519"), path("M0 140L24 139L44 142L70 137L100 141L132 138L160 142L200 140L240 143L300 142V150H0Z", "#2a1610"))
    k.add(path("M28 134V142M56 133L52 141M88 131L92 140M128 134L124 142M170 133V141M190 136L194 142", "none", stroke="#8a4a26", sw=.8))
    k.add(fit("ok_general.bison", 266, 129, w=50, flip=True, body="#8a5f2c", mane="#4f3216", dk="#241409", lt="#c08c48"))
    k.add("".join(wheat(x, y, r) for x, y, r in ((52, 25, -46), (58, 22, -24), (63, 30, -62), (248, 25, 46), (242, 22, 24), (237, 30, 62))))
    head(k)
    sticker(k)
    k.over(lab(46, 143, "PEACE GARDEN STATE", 6.6, WHITE, 66, SLAB, "900"))


def plate(design, art, x0=98, n=(3, 2), chars=None):
    """One emblem on the Legendary sheet."""
    @nd(design)
    def paint(k):
        sheet(k)
        k.add(art(k) if callable(art) else art)
        spread(k, chars or k.number(*n), x0, 280, 44, 64, 9, INK, .82)
    return paint


def oval(x, y, rx, ry, fill, stroke=None, sw=1):
    return path(f"M{x - rx} {y}A{rx} {ry} 0 1 1 {x + rx} {y}A{rx} {ry} 0 1 1 {x - rx} {y}Z", fill, stroke=stroke, sw=sw)


def norseman(cx, cy, h, helmet, beard, horn="#9da2aa"):
    return put(viking_profile(helmet, w=beard, sil=horn), BOX["ok_college.viking_profile"], cx, cy, h=h)


def glow(k, x, y, rx, ry, o=.85):
    return ellipse(x, y, rx, ry, k.rad([(0, WHITE, o), (.6, WHITE, o * .7), (1, WHITE, 0)]))


# ------------------------------------------------------------------ colleges

plate("Collegiate", path("M34 66C40 58 58 56 70 62C80 64 86 74 82 86L76 98L68 90L58 92L46 84L34 82Z", "#0a5a3c", stroke="#f3c62f", sw=2.2, join="round") + path("M66 64C68 56 74 54 76 58C75 62 73 66 70 68Z", "#f6e6a0", stroke="#0a3c28", sw=.8) +
      path("M66 76L73 74M70 88L77 86", "none", stroke="#f3c62f", sw=2) + circle(72, 78, 1.6, WHITE) + path("M60 92C62 100 68 104 72 102C70 98 72 96 76 98L78 90Z", "#0a5a3c", stroke="#f3c62f", sw=1.6, join="round") + path("M50 62C56 66 58 74 56 82M42 62C46 68 48 74 46 80", "none", stroke="#1b7a54", sw=2) + lab(36, 92, "NDSU", 21, "#f3c62f", 50, SANS, "900", style="italic", stroke="#0a3c28", sw=3))
plate("University of North Dakota", path("M10 58H34L46 74L42 58H60C78 56 86 62 88 74C88 86 78 92 62 91H46L30 72V91H24L16 66Z", "#0c9a48", stroke=WHITE, sw=3, join="round") +
      path("M50 62C60 58 72 62 78 72L70 71L76 82C70 76 64 78 56 78L62 86L48 82L50 92L42 76Z", WHITE) + path("M62 69L69 70L65 72Z", INK) + path("M78 72L70 71L74 77Z", "#b9c0c4"), 100)
plate("Minot State University", put(path("M-12 -2C-14 -20 -4 -34 10 -34C24 -34 30 -26 28 -18C26 -12 16 -12 8 -10L6 6Z", "#7a4a28", stroke="#2a160c", sw=1.4) + circle(4, -35, 3.6, "#7a4a28", stroke="#2a160c", sw=1) + circle(15, -26, 2, INK) + path("M26 -24L32 -20L28 -16Z", "#2a160c") + rect(23, -15, 5, 6, WHITE, stroke="#2a160c", sw=.8), (-16, -40, 50, 48), 45, 56, w=42) +
      path("M21 98V93H25V68H21V63H36L46 82L56 63H70V68H66V93H70V98H54V93H57V76L46 95L35 76V93H38V98Z", "#0d7a44", stroke=WHITE, sw=3.6) + path("M21 98V93H25V68H21V63H36L46 82L56 63H70V68H66V93H70V98H54V93H57V76L46 95L35 76V93H38V98Z", "#0d7a44", stroke="#b0202c", sw=.9) +
      blob([(24, 74), (34, 82), (44, 96), (48, 106), (36, 106), (26, 94), (20, 82)], "#3b3230", stroke=INK, sw=1) + path("M27 78L42 104M32 80L45 100", "none", stroke="#8a807a", sw=.8), 94)
plate("Valley City State University", rect(8, 61, 62, 40, "#5a1626", rx=3, stroke="#2a0a12", sw=1.4) + rows(33, ("Valley City", 73, 10, 44), ("State", 83, 10, 22), ("University", 93, 8.6, 36), fill=WHITE, family=SANS, style="italic") +
      norseman(71, 76, 64, "#6a1c30", "#e8b24a"), 100)
plate("Dickinson State University", arc_text("BLUE HAWKS", 34, 0, 11.4, NAVY, span=146, family=SANS, cx=51, cy=80) + fit("la_military._swoop", 51, 78, h=40) + rect(16, 99, 70, 12, NAVY) + lab(51, 108, "DICKINSON STATE", 8.6, WHITE, 64, SANS, "700"), 98)
plate("University of Jamestown", path("M18 44H46V49H41V88C41 96 48 98 52 98V104C34 104 26 100 26 86V49H18Z", INK, stroke=WHITE, sw=1.4) + path("M56 44H84V49H76V86C76 98 66 104 52 104V98C58 98 62 96 62 88V49H56Z", "#ee5a24", stroke=WHITE, sw=1.4) +
      fit("mascots.knight_charging", 50, 74, w=54, flip=False, c=WHITE, dk=INK, lance=INK), 98)
plate("University of Mary", fit("mascots.pirate_hat", 52, 60, h=40, c="#1c2b52", red="#d2622c") + lab(52, 97, "U MARY", 18, WHITE, 68, SLAB, "900", stroke="#1c2b52", sw=3.4) + rect(28, 99, 48, 7.4, "#1c2b52") + lab(52, 105, "MARAUDERS", 6.6, WHITE, 42, WIDE, "700"), 98)


# ------------------------------------------------------------------ service plates

def veteran(design, art):
    plate(design, lambda k: art + (lambda a: path(a, "none", stroke=INK, sw=15) + arc_text("VETERAN", 37.4, 0, 13, WHITE, span=78, family=SANS, cx=50, cy=82))("M22.8 49.5A42.4 42.4 0 0 1 77.2 49.5"), 100)


for name, kind in (("Air Force", "air"), ("Army", "army"), ("Coast Guard", "coast"), ("Marine", "marine"), ("Navy", "navy"), ("Space Force", "space")):
    veteran("Veteran " + name, circle(50, 82, 32, INK) + seal(kind, 50, 82, 30))
veteran("Veteran Non-Branch", circle(50, 82, 32, NAVY, stroke="#c9a43a", sw=1.6) + "".join(star(50 + 27.5 * math.cos(a), 82 + 27.5 * math.sin(a), 2.2, WHITE) for a in (math.radians(d) for d in range(-160, 200, 24))) + circle(50, 82, 23, WHITE) + "".join(rect(50 - w, y, 2 * w, 3.6, "#c8303a") for y, w in ((63, 13), (70.2, 19.6), (77.4, 22.4), (84.6, 22.4), (91.8, 20), (99, 14))) + fit("varsity.eagle_head", 52, 83, w=38, c="#6a4a30", white=WHITE, grey="#c9d0d8", beak="#f0b32a"))
veteran("Veteran Purple Heart", circle(50, 82, 32, INK) + circle(50, 82, 30, "#cbb04a", stroke=INK, sw=1) + arc_text("COMBAT WOUNDED", 23.6, 180, 6.6, INK, span=128, family=SANS, cx=50, cy=82, inside=True) + fit("insignia._m_purple", 50, 80, h=44))
plate("Gold Star Family", circle(32, 71, 18, "#1f5a96", stroke="#c98a2c", sw=2.6) + star(32, 72, 14, "#d99a34", stroke=WHITE, sw=1.4) + arc_text("COURAGE", 20.6, 0, 7, INK, span=96, family=SANS, cx=32, cy=71) + arc_text("HONOR", 20.8, 180, 7, INK, span=58, family=SANS, cx=32, cy=71, inside=True) +
      lab(64, 68, "G", 24, INK, 18, SANS) + lab(64, 91, "S", 24, INK, 17, SANS), 88, (4, 0))
plate("Military Sacrifice", fit("clubs.folded_flag", 44, 64, w=58, blue="#1d4a80") + "".join(star(x, y, 2.8, c) for x, y, c in ((26, 53, WHITE), (31, 46, "#c8303a"), (45, 42, "#1d4a80"), (58, 46, WHITE), (64, 53, "#c8303a"), (15, 66, "#7a8a9a"), (74, 66, "#c9a23a"))) +
      rows(44, ("MILITARY", 89, 10, 48), ("SACRIFICE", 98, 10, 50), fill=INK, family=SANS, weight="700"), 96)


# ------------------------------------------------------------------ organisations

def cowboy(k):
    c = "#23477c"
    horse = path("M-13 24L-11 6C-14 2 -14 -4 -8 -6L6 -7L10 -15L16 -18L19 -13L22 -8L17 -6L14 -4L13 6L12 24H9L8 8H-3L-7 24Z", c) + path("M-3 -6L-2 -18C-4 -22 4 -23 5 -18L5 -6L7 4H3L1 -4Z", c) + path("M-6 -22C-2 -22 -2 -28 2 -28S6 -22 10 -22C6 -20 -2 -20 -6 -22Z", c) + path("M-9 -4C-14 0 -14 8 -15 14", "none", stroke=c, sw=2)
    return g(horse, 40, 58, .94) + arc_text("NORTH DAKOTA", 24, 0, 6.6, c, span=236, family=SANS, cx=42, cy=62) + rect(16, 80, 52, 2, c) + lab(42, 97, "COWBOY", 15, c, 52, SLAB, "900", stroke=WHITE, sw=.8) + lab(42, 106, "HALL OF FAME", 6.4, c, 42, SANS, "900") + path("M18 81L28 78L38 80L50 77L66 81", "none", stroke=c, sw=1.6)


plate("ND Cowboy Hall of Fame", cowboy, 92)
plate("Ducks Unlimited", fit("motifs.duck_line", 48, 60, w=44, c=INK) + lab(48, 87, "DUCKS", 13, INK, 44, OLDSERIF, "400") + lab(48, 99, "UNLIMITED", 13, INK, 70, OLDSERIF, "400"), 98)


def nd_fire(k):
    y, r = "#e9c63a", "#c3272e"
    arm = path("M-13 -28C-6 -31 6 -31 13 -28L8 -15H-8Z", y, stroke=INK, sw=1) + path("M-10.4 -26.4C-5 -28.4 5 -28.4 10.4 -26.4L7 -16H-7Z", r)
    o = "".join(g(arm, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 17.4, y, stroke=INK, sw=1) + circle(0, 0, 14.6, r)
    o += path("M-9 8L9 -8M-9 -8L9 8", "none", stroke="#e9e9e9", sw=1.4) + fit("badges.fire_helmet", 0, 0, w=17, fill=WHITE, c="#3a3a3a", n="")
    return g(o + lab(0, -19.4, "NDFA", 6, WHITE, 15, SANS) + lab(0, 25.4, "MEMBER", 5, WHITE, 16, SANS) + g(lab(0, 2, "FIRE", 5.4, WHITE, 12, SANS), -21.6, 0, rotate=-90) + g(lab(0, 2, "DEPT", 5.4, WHITE, 13, SANS), 21.6, 0, rotate=90), 48, 72, 1.04)


plate("Firefighters", nd_fire, 92)
plate("Future Farmers of America", fit("badges.corn_seal", 42, 70, h=66), 90)
plate("Pheasants for the Future", arc_text("Pheasants", 35, -24, 14.4, INK, span=112, family=SANS, cx=53, cy=78, weight="900") +
      path("M22 104C26 90 40 84 48 74C48 62 54 56 62 56C68 56 72 60 73 65L80 66L72 71C66 74 64 80 64 86C62 96 60 102 56 104Z", "#1c2a3c", stroke=INK, sw=1) + ellipse(65, 65, 6.4, 7, "#c8202c") + circle(66, 63, 2, "#f2d23a", stroke=INK, sw=.6) + path("M42 82C48 86 56 88 64 86L63 91C54 92 46 90 38 86Z", WHITE) +
      path("M40 90H60C60 98 58 102 56 104H42C40 100 40 94 40 90Z", "#e8a02c") + rows(77, ("for the", 95, 8, 22), ("Future", 104, 8, 23), fill=INK, family=SANS, style="italic"), 100)
plate("HIT Inc.", path("M12 47C34 38 66 38 80 47L76 56H16Z", "#b7a67c") + path("M21 57H71C70 78 60 92 46 101C32 92 22 78 21 57Z", NAVY, stroke="#b7a67c", sw=2) + path("M24 60H68C67 77 58 89 46 97.4C34 89 25 77 24 60Z", "none", stroke=WHITE, sw=1) + path("M17 43C34 38 58 38 75 43L73 51C58 47 34 47 19 51Z", NAVY) +
      lab(46, 48.6, "INDEPENDENCE", 5.6, WHITE, 42, SANS) + lab(46, 78, "HIT", 20, WHITE, 28, SANS, "700") + path("M20 82C36 90 56 90 72 82L70 91C58 98 34 98 22 91Z", NAVY, stroke="#b7a67c", sw=1) + lab(46, 93, "DIGNITY RESPECT", 5.2, WHITE, 40, SANS), 94)
plate("Choose Life", circle(54, 76, 31, WHITE) + path("M54 85C38 76 32 66 36 58C40 50 50 51 54 59C58 51 68 50 72 58C76 66 70 76 54 85Z", NAVY) + "".join(g(ellipse(0, 0, 3.4, 5.4, WHITE) + "".join(circle(dx, dy, 1.1, WHITE) for dx, dy in ((-4, -6), (-1.6, -7.6), (1.2, -7.8), (3.6, -6.4))), x, 65, .8, rotate=r) for x, r in ((46, -14), (62, 14))) +
      path("M36 74H48L51 68L55 80L58 73H72", "none", stroke="#d23440", sw=1.6) + rows(54, ("CHOOSE", 94, 9.4, 38), ("LIFE", 102.6, 9.4, 21), fill=NAVY, family=SANS, weight="900"), 100)


def yellow_ribbon(k):
    y = "#f4e21c"
    o = path("M-10 46L-18 40L6 -8C12 -20 12 -30 2 -34C-8 -36 -14 -24 -8 -12L16 34L6 38L-16 -8C-26 -30 -14 -44 2 -43C18 -42 22 -26 13 -7Z", y, stroke=INK, sw=1.4, join="round")
    return g(o + g(lab(0, 0, "SUPPORT OUR VETERANS", 5.8, INK, 48, SANS), -1, 16, rotate=-64), 37, 72, .96)


plate("Support Our Veterans", yellow_ribbon, 78)


def coal(k):
    lift = path("M24 80L34 66H46L50 80V96H16V84Z", INK) + path("M16 86C26 80 40 82 52 88L62 96H16Z", INK) + path("M48 78L34 48L66 88M34 48L72 90M30 50L42 78", "none", stroke=INK, sw=1.4) + path("M50 80L58 76L74 92H56Z", INK) + path("M30 50V62M26 62H34L33 68H27Z", "none", stroke=INK, sw=1.4) + path("M40 58L52 72M46 62L60 80", "none", stroke=INK, sw=1)
    return glow(k, 46, 75, 42, 36) + lift + lab(31, 94, "COAL", 12, WHITE, 26, SANS, "900") + path("M14 97H76", "none", stroke=INK, sw=1.6)


plate("Lignite Coal", coal, 96)
plate("Rocky Mountain Elk Foundation", oval(50, 78, 31, 18, WHITE, INK, 2) + path("M34 72C40 66 44 62 46 58C54 58 60 62 70 66L66 70C60 70 58 74 60 80", "none", stroke=INK, sw=2) + path("M45 60C38 54 30 56 24 46M34 55C32 48 32 46 30 42M40 57C40 48 44 46 42 38M50 58C48 48 54 46 54 40M54 48C60 48 62 46 64 42", "none", stroke=INK, sw=2.2, cap="round") + circle(56, 63, 1, INK) + lab(43, 88, "RMEF", 12, "#a8242c", 32, SANS, "900"), 96)


def bowhunters(k):
    r = "#e23020"
    o = path("M-21 -36H21L22 -24L17 -20L18 -12L13 -6L14 4L8 12L8 22L0 38L-8 22L-8 12L-14 4L-13 -6L-18 -12L-17 -20L-22 -24Z", r, stroke=INK, sw=2.6, join="round")
    o += lab(-12, -30, "NORTH", 4.6, INK, 15, SANS) + lab(12, -30, "DAKOTA", 4.6, INK, 16, SANS) + line(0, -32, 0, 28, WHITE, 1.6) + path("M-2.4 26L0 34L2.4 26Z", INK) + circle(-9, -14, 5.6, WHITE, stroke=INK, sw=2.4) + circle(-9, -14, 2, INK)
    o += path("M5 -10L8 -17L14 -14M8 -17L5 -22M9 -18L11 -24M12 -18L17 -22", "none", stroke=INK, sw=1.3) + g(lab(0, 0, "BOWHUNTERS", 4.8, INK, 25, SANS), -9, 6, rotate=68) + g(lab(0, 0, "ASSOCIATION", 4.8, INK, 25, SANS), 9, 6, rotate=-68)
    return g(o, 44, 80)


plate("ND Bowhunters Association", bowhunters, 84)
plate("Sanford Medical Center", lambda k: glow(k, 50, 74, 44, 38, .7) + "".join(rect(x, y, w, h, c) for x, y, w, h, c in ((34, 60, 11, 12, "#7a3a86"), (45, 54, 11, 18, "#2c4f9a"), (56, 60, 11, 12, "#2c4f9a"))) + path("M33 60L39.5 53L46 60Z", "#7a3a86") + path("M44 54L50.5 46L57 54Z", "#2c4f9a") + path("M55 60L61.5 53L68 60Z", "#c8303a") + path("M50.5 46V41L56 43L50.5 45", "#e8762c", stroke="#e8762c", sw=.8) + "".join(path(f"M{x - 2} 72V67A2 2 0 0 1 {x + 2} 67V72Z", WHITE) for x in (39.5, 50.5, 61.5)) +
      lab(50, 87, "SANFORD", 13, "#2a4a80", 70, OLDSERIF, "400") + "".join(lab(28 + i * 5.7, 101 + (i % 2), ch, 13, c, None, "'Comic Sans MS','Chalkboard',sans-serif", "700") for i, (ch, c) in enumerate(zip("Children's", ("#e8762c", "#4aa04a", "#7a3a86", "#c8303a", "#2c4f9a", "#e8762c", "#4aa04a", "#c8303a", "#7a3a86", "#2c4f9a")))), 98)


def hockey(k):
    b = path("M-4 -34C2 -38 10 -34 9 -28L8 -22L16 -16L30 -20L31 -16L16 -10L10 -4L14 8L20 20L14 24L4 10L-6 16L-20 34L-26 30L-14 10L-8 0L-6 -12L-10 -20C-8 -24 -4 -24 -3 -26Z", WHITE, stroke=INK, sw=1.8, join="round")
    b += path("M-6 -12L8 -8M-8 0L10 -2M-10 8L4 6M8 14L16 12M-16 20L-10 24M-3 -30H8M-2 -26H7", "none", stroke=INK, sw=1.8) + line(8, -8, 38, -24, INK, 2) + path("M36 -26L40 -32L42 -30L39 -23Z", INK) + path("M-28 34L-16 36M12 25L24 22", "none", stroke=INK, sw=1.8)
    return glow(k, 52, 74, 40, 40, .8) + g(b, 46, 74, .82) + lab(73, 85, "ND", 14, INK, 20, SLAB, "900") + lab(56, 101, "HOCKEY", 14, INK, 50, SLAB, "900")


plate("Northwood Hockey Boosters", hockey, 98)
plate("North Dakota Farmers Union Foundation", ellipse(54, 72, 44, 23, WHITE) + path("M20 65C34 52 52 54 64 62C54 58 40 58 30 66Z", "#3a7a3a") + path("M28 66C38 60 48 60 56 64L52 66C44 62 36 63 32 67Z", "#7aa63a") + path("M48 60C62 54 78 56 88 64C74 60 62 60 54 64Z", "#d98a2c") + path("M64 58A8 8 0 0 1 80 58Z", "#e8a02c") + lab(40, 70, "NORTH DAKOTA", 4.4, "#3a5a3a", 32, SANS) + lab(54, 80, "Farmers Union", 11, "#26303a", 72, SANS, "700") + lab(76, 87, "Foundation", 5.6, "#26303a", 22, SANS, "400"), 102)
plate("Pheasants Forever", path("M22 104V62A24 22 0 0 1 70 62V104Z", WHITE, stroke=INK, sw=1.4) + path("M25 66C28 46 64 46 67 66Z", "#f2a93a") + circle(46, 60, 6, "#fbe06a") + fit("il_scenes.pheasant", 47, 57, w=32, flip=True) + path("M25 67L30 62L34 66L40 63L46 67L54 63L60 66L67 63V68H25Z", "#6b4a1c") + lab(46, 76, "PHEASANTS", 8.4, INK, 41, OLDSERIF) + lab(44, 88, "forever", 13, INK, 34, "'Brush Script MT','Snell Roundhand',cursive", "400", style="italic") + rows(56, ("The Habitat", 95, 4.4, 20), ("Organization", 100, 4.4, 20), fill=INK, family=OLDSERIF, weight="400"), 90)
plate("North Dakota Center for Nursing", lab(17, 78, "N", 18, INK, 12, SANS, "400") + lab(68, 78, "RSE", 18, INK, 34, SANS, "400") + path("M30 50C28 48 32 46 34 49M54 50C56 48 52 46 50 49M31 50V66C31 78 53 78 53 66V50M42 75V88C42 102 24 98 22 86", "none", stroke=INK, sw=2.4, cap="round") + circle(21, 83, 3.6, INK), 100)


def furry(k):
    dog = path("M22 66C16 66 14 58 20 54C24 50 30 52 32 52C38 50 44 52 48 56C54 60 52 68 46 66C46 72 42 78 34 78C26 78 23 72 22 66Z", WHITE, stroke=INK, sw=1.2) + path("M27 62V64M39 62V64M31 68L34 70L37 68M34 70V73", "none", stroke=INK, sw=1.4, cap="round") + path("M22 66C24 62 24 58 26 54M46 66C44 62 44 58 42 54", "none", stroke=INK, sw=1)
    cat = path("M56 68C54 60 56 56 57 50L64 56H72L79 50C80 56 82 62 79 68C76 76 60 76 56 68Z", WHITE, stroke=INK, sw=1.2) + path("M62 62C63 60 65 60 66 62M70 62C71 60 73 60 74 62M66 67L68 68L70 67M54 64L60 66M54 69L60 68M82 64L76 66M82 69L76 68", "none", stroke=INK, sw=.9)
    return glow(k, 54, 74, 58, 34, .75) + dog + cat + "".join(fit("motifs.paw_print", x, y, w=8) for x, y in ((14, 72), (87, 68))) + lab(54, 89, "FURRY FRIENDS", 13, INK, 90, "'Chalkduster','Marker Felt',Impact,sans-serif", "900", stroke=INK, sw=.5) + lab(54, 98, "rockin' rescue", 8, INK, 50, SANS, "400") + path("M12 95.6H26M82 95.6H96", "none", stroke=INK, sw=1)


plate("Furry Friends Rescue", furry, 106)
plate("ND Masonic Foundation", fit("emblems.compass", 51, 78, h=78) , 94)


def vikings(k):
    v = "#4f2d86"
    return g(ring(0, 0, 33, v, WHITE, WHITE, "MINNESOTA VIKINGS", "FOUNDATION", 20, 6.6, rim=v, sw=1.4) + norseman(0, 0, 38, v, "#f0b53a", "#f1ede2"), 46, 75)


plate("Vikings Foundation", vikings, 90)


def boonie(k):
    d = "#2c3026"
    boot = path("M-3 -14H15L16 14C18 22 16 30 10 30H-20C-24 24 -18 18 -8 15L-3 8Z", d, stroke="#8a8f78", sw=.9) + path("M-3 -8H9M-4 -3H9M-3 2H9M-4 7H8M-8 12H5M-13 16L-2 20", "none", stroke="#a9ae94", sw=1.2) + path("M-22 30H13V34H-22Z", INK)
    hat = path("M-26 -10C-24 -20 -14 -22 -12 -30C-10 -40 12 -42 17 -32C20 -26 20 -20 28 -12C32 -4 26 4 18 0C8 -6 -6 -8 -14 -4C-22 2 -30 -2 -26 -10Z", "#66714f", stroke=INK, sw=1.2)
    hat += blob([(-10, -30), (0, -36), (4, -28), (-4, -22)], "#3a4330") + blob([(8, -34), (15, -30), (13, -22), (5, -24)], "#959b78") + blob([(-22, -12), (-12, -16), (-8, -10), (-18, -4)], "#3a4330") + blob([(10, -10), (22, -12), (22, -4), (14, -6)], "#3a4330") + path("M-13 -19C-2 -24 10 -24 19 -20", "none", stroke=INK, sw=2.4)
    return glow(k, 50, 76, 40, 42, .7) + g(g(boot, 13, 2, .9) + g(boot, -4, 6) + hat, 48, 76, .84)


plate("Boonie Stomper", boonie, 94)
plate("Flag of the United States", lambda k: glow(k, 52, 76, 48, 34, .7) + line(15, 34, 16, 132, "#26262a", 3) + circle(15, 33, 2.6, "#26262a") + g(wave(0, 0, 76, 46, .09, .2, 1.2), 17, 40, rotate=4), 100)
plate("Bald Eagle", lambda k: glow(k, 50, 78, 40, 36, .3) + fit("va_military.bald_eagle", 52, 74, h=68), 98)


@nd("Amateur Radio")
def radio(k):
    sheet(k)
    spread(k, "KD0NDR", 58, 242, 46, 64, 9, INK, .82)
    k.over(lab(158, 137, "AMATEUR RADIO", 15, "#e9e4dc", 146, SANS, "700", stroke="#5a2c1c", sw=1.4))


# ------------------------------------------------------------------ sheets of their own

@nd("Blackout")
def blackout(k):
    k.face = "#050505"
    k.add(rect(5, 5, 290, 140, "none", rx=8, stroke="#e9e9e9", sw=.8))
    head(k, WHITE, None, 31, 160, WHITE)
    sticker(k, WHITE, INK, x=254, y=6)
    spread(k, k.number(3, 3), 26, 274, 46, 72, 10, WHITE, .82)
    k.over(lab(45, 143, "PEACE GARDEN STATE", 6.4, WHITE, 64, OLDSERIF, "700"))


@nd("National Guard")
def national_guard(k):
    b, r = "#3f74b8", "#ab2430"
    k.face = "#fdfdfd"
    k.over(lab(150, 28, "NORTH DAKOTA", 22, b, 156, SANS, "700"), lab(150, 139, "PEACE GARDEN STATE", 12.6, b, 144, SANS, "700"))
    sticker(k, b, WHITE)
    jet = path("M0 -20L3 -8L13 6V10L3 7L6 14V17L0 14L-6 17V14L-3 7L-13 10V6L-3 -8Z", r)
    k.add(g(jet, 26, 40, .92, rotate=34), g(jet, 80, 76, .92, rotate=30), g(ins.minuteman(r, "#fdfdfd", r, "#e9b9bc"), 45, 81, .68))
    k.over(lab(103, 72, "N", 28, b, 19, SANS), lab(103, 101, "G", 28, b, 21, SANS))
    spread(k, k.number(4), 126, 284, 44, 66, 9.4, b, .82)


@nd("Prisoner of War")
def pow_(k):
    r = "#a3282e"
    k.face = "#fdfdfd"
    k.add(path("M6 34V16A11 11 0 0 1 17 5H283A11 11 0 0 1 294 16V34ZM6 112H294V134A11 11 0 0 1 283 145H17A11 11 0 0 1 6 134Z", r))
    k.over(lab(150, 27, "PRISONER-OF-WAR", 21, WHITE, 156, NARROW, "700"), lab(150, 126, "NORTH DAKOTA", 13, WHITE, 104, SANS, "700"), lab(150, 140, "PEACE GARDEN STATE", 13, WHITE, 148, SANS, "700"))
    sticker(k, "#2a0e10", "#a3282e", ("NO", "STICKER", "REQUIRED"), 257, 7)
    spread(k, "POW" + k.number(2), 58, 242, 41, 64, 9.4, INK, .82)


@nd("Volunteer Emergency Responder")
def responder(k):
    k.face = "#c5161d"
    k.add(rect(4, 4, 292, 142, "none", rx=8, stroke=WHITE, sw=1.4))
    head(k, WHITE, None, 35, 160, WHITE)
    k.over(rect(255, 8, 28, 19, WHITE))
    spread(k, k.number(4) + "VR", 30, 270, 43, 66, 10, WHITE, .82)
    k.over(lab(150, 128, "VOLUNTEER EMERGENCY", 13, WHITE, 176, SANS, "700"), lab(150, 143, "RESPONDER", 14.4, WHITE, 102, SANS, "700"), lab(46, 143, "PEACE GARDEN STATE", 6.4, WHITE, 66, SANS, "400"))
