"""Oklahoma special interest plates, clubs and memberships (F to N)."""

import random

import badges
import insignia as ins
from kit import OLDSERIF, SANS, SERIF, SLAB, circle, ellipse, g, line, path, rect, text
from lettering import lab
from ok import HUMAN, INK, frame, head, holes, num, ok, panel, split, stickers, tag
from ok_general import FUT, NARROW, WHITE
from ok_medals import border

NAVY = "#1f3a86"


@ok("Future Farmers of America")
def ffa(k):
    frame(k, INK, sticker="#1f7a3e")
    split(k, (18, 114), (186, 281), 49, 61)
    k.add(g(badges.corn_seal(), 150, 84, .84, .72))
    tag(k, "FFA IS OK", "#2a78b0", 138, 18, 81, 219, SERIF, "500")


def eagle_front(w="#fbfaf6", dk="#1b1a1e", y="#f2b51c"):
    """A bald eagle's head seen from the front, brows down; 52 wide, 50 tall."""
    half = path("M0 -24C10 -25 18 -20 21 -10L25 2L22 2L27 14L23 13L28 26H0Z", w, stroke=dk, sw=1.2, join="round") + path("M5 -3C8 -6 13 -9 21 -12C19 -5 14 -1 8 0Z", dk) + path("M9.4 -3.4C11 -6 14 -7 16.4 -7.4C15.4 -4 13 -2.4 9.4 -3.4Z", y) + circle(13, -4.8, 1.1, dk)
    half += path("M18 2L20 10M14 8L17 18M22 14L23 22M9 14L12 24", "none", stroke="#9a9ca4", sw=1.1, cap="round")
    return g(half, 0, 0, -1, 1) + half + path("M0 -8C5 -8 8 -4 8 1C8 8 3 14 0 19C-3 14 -8 8 -8 1C-8 -4 -5 -8 0 -8Z", y, stroke=dk, sw=1.2, join="round") + path("M-7 2C-3 5 3 5 7 2M-3 -3L-4 -1M3 -3L4 -1", "none", stroke=dk, sw=1.1, cap="round")


@ok("Global War on Terrorism")
def gwot(k):
    r = random.Random(11)
    cols = ("#e2cfa4", "#cdb27e", "#f3e8cc", "#d9c08e")
    camo = ""
    for _ in range(95):
        x, y, c = r.randrange(0, 50) * 6, r.randrange(0, 25) * 6, r.choice(cols)
        for _ in range(r.randint(2, 6)):
            camo += rect(x, y, 6 * r.randint(1, 4), 6 * r.randint(1, 2), c)
            x += 6 * r.randint(-1, 2)
            y += 6 * r.randint(-1, 1)
    frame(k, INK, "#efe2c2", camo, hole="#b8a47a", edge="#cbb98e")
    b = "#16324a"
    s = path("M12 50L30 44V112H12ZM38 44L58 50V112H38Z", b, stroke=INK, sw=1, join="round") + "".join(line(x, 50, x, 108, "#4a7a9a", .8) for x in (15, 18, 21, 24, 27, 41, 44, 47, 50, 53, 56)) + line(22, 47, 22, 36, INK, 1)
    s += g(eagle_front(), 36, 92, 1.0) + path("M6 122L10 112C26 106 48 106 66 112L70 122L62 121L64 130C46 124 28 124 12 130L14 121Z", "#c8242c", stroke="#e8b82c", sw=1.2, join="round")
    k.add(g(s, 5, 0), lab(43, 120.4, "9-11", 9.6, WHITE, 24, SLAB, "900", stroke=INK, sw=1.2))
    num(k, 82, 244, 5, 52, 64)
    k.over(lab(148, 130.4, "GLOBAL WAR ON", 9.6, INK, 102, SANS, "900"), lab(148, 140.6, "TERRORISM", 9.6, INK, 74, SANS, "900"))


@ok("Hallett Motor Racing Circuit")
def hallett(k):
    chk = "".join(rect(c * 34.4 - 33, r_ * 33 - 20, 34.4, 33, "#d3d4d8") for c in range(10) for r_ in range(6) if (c + r_) % 2 == 0)
    panel(k, "#fbfbfc", chk, edge="#b4b6bc", box=(3.6, 3.6, 296.4, 146.4), rx=11)
    holes(k, "#7a7c82", 12, 137, 61, 238)
    head(k, INK, 73, 225, 11)
    stickers(k, y=11, x0=16, x1=253.6, w=29, h=19)
    k.add(path("M18 49C28 48 42 48 50 50C56 54 58 72 62 88C62 94 56 96 52 92C46 86 42 74 38 64C36 60 32 64 32 70C34 76 30 80 24 82C18 88 14 96 8 98C4 96 6 88 10 82C14 78 20 78 20 72C18 66 12 62 13 55C14 51 15 49 18 49Z", "none", stroke=INK, sw=2, join="round"))
    num(k, 78, 280, 6, 42, 65, "#e8242c")
    k.over(lab(150, 128.6, "HALLETT MOTOR", 11, INK, 83, HUMAN, "700"), lab(150, 142, "RACING CIRCUIT", 11, INK, 82, HUMAN, "700"))


@ok("Heart of the Heartland")
def heartland(k):
    b, bd = "#1f8ad0", "#174f94"
    frame(k, b, "#c6e6f8", hole="#8ab8d4", edge="#9ac8e2")
    split(k, (12, 112), (190, 289), 51, 61)
    cid = k.id("ok")
    k.defs.append(f'<clipPath id="{cid}"><path d="M139 69C137 58 149 51 157 62C163 50 177 56 175 69V108H141Z"/></clipPath>')
    s = path("M119.6 76H139V84H119.6Z", bd) + "".join(line(120, 77.4 + i * 1.7, 139, 77.4 + i * 1.7, "#5a9ad4", .6) for i in range(4))
    s += f'<g clip-path="url(#{cid})">' + rect(136, 52, 42, 60, k.lin([(0, "#f0785a"), (.4, "#dc2c34"), (1, "#c8202c")])) + "".join(rect(136, y, 42, 3.4, "#fbe4de") for y in (84, 91, 98, 105)) + "</g>"
    s += path("M133 111L149 80C156 68 166 60 168 58C166 55 158 58 154 66C149 76 154 92 159 106", "none", stroke=bd, sw=5.4, join="round") + path("M133 111L149 80C156 68 166 60 168 58C166 55 158 58 154 66C149 76 154 92 159 106", "none", stroke=b, sw=3.4, join="round")
    k.add(s)
    k.over(path("M80 141C70 133 69 127 74 125C77 124 79 126 80 129C81 126 83 124 86 125C91 127 90 133 80 141Z", "#d8242c"), lab(160, 134, "OF THE HEARTLAND", 11.6, b, 120, FUT, "700"),
           path("M90 139C130 134 170 142 226 136", "none", stroke="#d8242c", sw=1.2), path("M92 141C134 137 180 144 224 139", "none", stroke=b, sw=1.1))


@ok("Historic Greenwood District")
def greenwood(k):
    c, d = "#d6d7db", "#bfc1c7"
    s = ""
    for x, y, w, h in ((8, 56, 50, 56), (58, 62, 30, 46), (210, 44, 34, 60), (244, 32, 48, 84)):
        s += rect(x, y, w, h, "#f1f1f3", stroke=c, sw=.9) + "".join(rect(x + 4 + i * 9, y + 6 + j * 14, 5, 8.4, "none", stroke=c, sw=.8) for i in range(int((w - 6) // 9)) for j in range(int((h - 14) // 14))) + path(f"M{x - 1} {y}H{x + w + 1}M{x} {y + h - 12}H{x + w}", "none", stroke=d, sw=1)
    s += path("M88 108L130 84H190L222 108M130 84L120 78M150 84V98M170 84L176 98", "none", stroke=c, sw=.9) + "".join(rect(x, y, 16, 6, "#e4e5e8", 2, stroke=c, sw=.7) + circle(x + 4, y + 7, 1.8, d) + circle(x + 12, y + 7, 1.8, d) for x, y in ((104, 98), (190, 98), (168, 90), (212, 112)))
    s += path("M232 60V140M228 140H236M226 62H238", "none", stroke=d, sw=1.5) + ellipse(232, 57, 4, 5, "#e8e8eb") + path("M8 116H292", "none", stroke=c, sw=.8)
    # a saxophone player seen from the side
    s += path("M28 116C27 98 32 86 42 81L56 80C64 84 68 94 68 116Z", "#dcdde1", stroke=d, sw=1) + path("M42 82C40 78 41 74 42 72C38 66 39 56 47 53C55 50 63 55 62 62L65 67L62 69C62 74 60 77 55 77L56 82Z", "#e6e7ea", stroke=d, sw=1, join="round") + path("M42 72C38 66 39 56 47 53C55 50 62 54 62 60C57 58 54 59 53 63C50 63 49 67 50 70C47 73 45 74 42 72Z", "#c2c4cb")
    s += path("M63 72L72 76C75 78 73 82 71 86L64 108C62 114 54 114 53 107L52 100", "none", stroke="#b4b7bf", sw=3, join="round", cap="round") + path("M49 98L55 103L58 96Z", "#b4b7bf") + path("M34 92L46 104L64 98M60 90L70 88", "none", stroke="#c2c4cb", sw=4, cap="round", join="round")
    frame(k, INK, WHITE, s)
    num(k, 75, 282, 6, 49, 62, body="BWS" + k.number(3))
    tag(k, "Remembering Black Wall Street", INK, 135.4, 12.6, 80, 218, HUMAN, "700")


@ok("Historic Route 66")
def r66(k):
    frame(k)
    d = "M-26 -22C-20 -26 -16 -20 -11 -22C-6 -26 -3 -25 0 -28C3 -25 6 -26 11 -22C16 -20 20 -26 26 -22C22 -14 28 -6 28 4C28 14 20 21 10 22C6 23 3 24 0 27C-3 24 -6 23 -10 22C-20 21 -28 14 -28 4C-28 -6 -22 -14 -26 -22Z"
    s = path(d, WHITE, stroke=INK, sw=2.2, join="round") + path(d, "none", stroke=INK, sw=.9).replace("<path", '<path transform="scale(.9)"') + lab(0, -12.4, "OKLAHOMA", 7.6, INK, 42, SANS, "900") + line(-22.4, -9.6, 22.4, -9.6, INK, 1) + lab(0, -1.4, "U S", 7.4, INK, 15, SANS, "900") + lab(0, 17.4, "66", 23, INK, 32, SANS, "700")
    k.add(g(s, 47.4, 80))
    num(k, 85, 285, 6, 52, 62)
    tag(k, "THE MOTHER ROAD", INK, 131.6, 12.6, 76, 223, FUT, "800")


@ok("Jaycees")
def jaycees(k):
    frame(k)
    d = "M-10 -35C-4 -33 4 -33 10 -35L17 -33C17 -27 11 -24 11 -20C18 -17 24 -13 24 -8C24 10 14 26 0 36C-14 26 -24 10 -24 -8C-24 -13 -18 -17 -11 -20C-11 -24 -17 -27 -17 -33Z"
    s = path(d, WHITE, stroke=INK, sw=2.4, join="round") + circle(0, -5, 11, "#e8c43a", stroke="#6a5010", sw=.8) + "".join(path(f"M{x} 5C{x - 2} 10 {x + 1} 14 {x} 18C{x + 2} 14 {x + 2} 9 {x + 1.6} 5Z", "#efe6d2", stroke="#6a5a3a", sw=.5) for x in (-9, -6, -3, 0, 3, 6, 9))
    s += path("M-13 -13L11 4", "none", stroke="#2f9a4a", sw=3.4, cap="round") + path("M-11 5L12 -14", "none", stroke="#c8303a", sw=1.6, cap="round") + path("M12 -14L15 -19", "none", stroke="#efe6d2", sw=2.4) + lab(0, 21.6, "OKLAHOMA", 3.6, INK, 16) + lab(0, 25.4, "JAYCEES", 3.4, INK, 12)
    k.add(g(s, 45.4, 80.6))
    num(k, 81, 278, 6, 45, 62)
    tag(k, "JAYCEES", INK, 132, 19, 102, 200, OLDSERIF, "400")


@ok("Kiwanis International")
def kiwanis(k):
    b, y = "#1f6aa8", "#e0b52c"
    frame(k)
    border(k, INK, 2.8)
    s = circle(0, 0, 25, y) + circle(0, 0, 24, b, stroke=WHITE, sw=.6) + circle(0, 0, 14.6, y) + circle(0, 0, 13.6, WHITE) + lab(0, 8, "K", 23, b, 18, SLAB, "900") + ins.arc_text("KIWANIS", 16.8, 0, 6, WHITE, span=104, family=SANS) + ins.arc_text("INTERNATIONAL", 16.8, 180, 5.6, WHITE, span=170, inside=True, family=SANS)
    k.add(g(s, 42.4, 82))
    num(k, 78, 275, 6, 51, 61)
    tag(k, "KIWANIS", INK, 136, 15, 109, 192, SERIF, "500")


@ok("Knights of Columbus")
def kofc(k):
    b = NAVY
    frame(k, b)
    r, y, gr = "#c8303a", "#e8b82c", "#1f7a4a"
    s = path("M0 -30L30 0L0 30L-30 0Z", WHITE, stroke=INK, sw=1, join="round") + path("M0 -27L27 0H18L0 -18ZM0 27L-27 0H-18L0 18Z", r) + path("M0 -27L-27 0H-18L0 -18ZM0 27L27 0H18L0 18Z", gr)
    s += path("M-25 -14L-10 -16L0 -22L10 -16L25 -14L16 -5V8C16 15 7 20 0 23C-7 20 -16 15 -16 8V-5Z", y, stroke=INK, sw=1.1, join="round") + path("M-13 -5H13V8C13 13 6 17 0 20C-6 17 -13 13 -13 8Z", b, stroke=INK, sw=.8) + lab(0, -7.4, "K OF C", 8.4, r, 26, SANS, "900")
    s += path("M-7 -1L7 15M7 -1L-7 15M0 -3V15", "none", stroke=WHITE, sw=1.5, cap="round") + path("M-6 10C-5 16 5 16 6 10M-2.6 -1H2.6", "none", stroke=y, sw=1.3, cap="round")
    k.add(g(s, 44.6, 82))
    num(k, 84, 283, 6, 51, 62, b)
    tag(k, "KNIGHTS OF COLUMBUS", b, 136.6, 12.4, 74, 227, FUT, "500")


@ok("Lions Club")
def lions(k):
    b, y = "#17347e", "#ead01c"
    panel(k, WHITE, rect(0, 0, 300, 45.4, b), edge="#a4aeca")
    holes(k, "#6a78a4")
    head(k, WHITE)
    stickers(k, b, "#7a88b4")
    split(k, (19, 115), (186, 280), 53, 61, b)
    lion = path("M-15 -14C-22 -18 -27 -16 -28 -11L-31 -5L-28 -3L-30 1L-26 1C-28 5 -26 8 -23 9L-20 14C-18 10 -16 6 -15 2Z", y, stroke="#1b2140", sw=1.1, join="round") + path("M-26 -9L-23 -8.4M-28 1.6C-26 3 -24 3 -22 1M-20 -13C-18 -6 -18 4 -20 10", "none", stroke="#1b2140", sw=1.1) + path("M-28.4 2L-25 6L-23.6 2.4Z", "#d8303a")
    s = lion + g(lion, 0, 0, -1, 1) + circle(0, 0, 21, "#17265c", stroke=y, sw=1.8).replace("<circle", '<circle transform="scale(.96 1.24)"') + circle(0, 0, 12.6, "#17265c", stroke=y, sw=2) + lab(0, 7, "L", 20, y, 13, OLDSERIF, "800")
    s += ins.arc_text("LIONS", 16.6, 0, 7.4, y, span=74, family=SANS, cy=-1.6) + ins.arc_text("INTERNATIONAL", 16.6, 180, 4.6, y, span=124, family=SANS, inside=True, cy=3)
    k.add(g(s, 149.5, 83.6, .96))
    tag(k, "Lions Clubs", "#1f4a94", 137, 18, 93, 207, SERIF, "700")


@ok("March of Dimes")
def dimes(k):
    p = "#6f2f98"
    panel(k, WHITE, rect(0, 0, 300, 43, p), edge="#c4b0d4")
    holes(k, "#a47ac0")
    head(k, WHITE, 78, 222)
    stickers(k, WHITE, p)
    split(k, (19, 115), (185, 281), 53, 61, p)
    s = path("M4 -14C9 -17 9 -25 1 -26C-7 -26 -9 -17 -3 -13C-13 -10 -20 -2 -19 10C-18 22 -8 28 2 27C13 26 20 17 19 7C18 1 15 -4 10 -7", "none", stroke="#b9a4dc", sw=3, cap="round") + path("M-11 14C-13 6 -7 2 -2 6C2 9 8 9 11 3M-11 14C-4 20 8 18 12 8M-9 -1C-6 -5 1 -5 3 0", "none", stroke="#b9a4dc", sw=3, cap="round")
    k.add(g(s, 150, 82, 1.0))
    tag(k, "march of dimes", p, 137, 17, 80, 217, HUMAN, "700")


@ok("Masonic Fraternity")
def mason(k):
    b, y, dk = "#22a4ec", "#f0c81c", "#a8821c"
    frame(k, b)
    s = path("M-30 25L-27 32L-3 6L0 9L3 6L27 32L30 25L36 26L34 14L24 16L30 22L0 -6L-30 22L-24 16L-34 14L-36 26Z", "none")
    s = path("M0 -34L-26 40L-34 47L-32 36L-6 -34ZM0 -34L26 40L34 47L32 36L6 -34Z", y, stroke=dk, sw=.9, join="round") + circle(0, -34, 8, y, stroke=dk, sw=.9) + circle(0, -34, 4, WHITE, stroke=dk, sw=.8)
    s += path("M-35 13L-24 12L0 38L24 12L35 13L31 21L26 20L0 48L-26 20L-31 21Z", y, stroke=dk, sw=.9, join="round") + lab(0, 20, "G", 27, b, 22, SERIF, "800")
    k.add(g(s, 49.6, 76))
    num(k, 121, 285, 5, 51, 61)
    tag(k, "FREEMASON", b, 139, 19, 85, 215, "'Times New Roman',serif", "700")


@ok("Alliance of Mental Health")
def nami(k):
    p, y = "#e8148c", "#f7d01c"
    r = random.Random(3)
    tex = "".join(path(f"M{r.uniform(8, 280):.0f} {r.uniform(10, 142):.0f}h{r.uniform(10, 40):.0f}", "none", stroke="#dcdcdf", sw=.8, opacity=.7) for _ in range(110))
    panel(k, "#f0f0f2", tex, edge="#d0d1d6", box=(11, 11, 289, 139))
    holes(k, "#8a8c92", 19, 131, 65.6, 233.4)
    head(k, INK, 77, 221, 18)
    stickers(k, y=17, x0=22, x1=249.4, w=27)
    k.add(rect(18.6, 42, 61, 72, y), lab(49, 77, "988", 38, INK, 49, NARROW, "800"), line(25, 82, 73, 82, p, 1.6))
    for i, t in enumerate(("MENTAL", "HEALTH", "LIFELINE")):
        k.add(lab(49, 92.4 + i * 8, t, 9.4, INK, 48, HUMAN, "500"))
    num(k, 96, 275, 6, 50, 65, p)


@ok("Multiple Sclerosis Society")
def ms(k):
    o = "#ee8f1f"
    frame(k)
    k.add(lab(45, 77, "MS", 31, o, 51, HUMAN, "700"), path("M12 65C28 74 58 70 79 55C62 74 28 80 12 69Z", INK))
    for i, t in enumerate((("National", 26), ("Multiple Sclerosis", 50), ("Society", 21))):
        k.add(lab(19.6, 90.6 + i * 7.6, t[0], 6.6, INK, t[1], HUMAN, "700", anchor="start"))
    num(k, 83, 283, 6, 47, 61)
    tag(k, "JOIN THE MOVEMENT", o, 138, 13.6, 85, 224, HUMAN, "700")


@ok("Mustang Club")
def mustang(k):
    b = "#2f33a0"
    cl = "".join(ellipse((i * 71) % 300, (i * 37) % 150, 30, 11, WHITE, .22) for i in range(26))
    frame(k, b, k.lin([(0, "#b4d2ee"), (1, "#c4dcf2")], 0, 0, 1, 1), cl, sticker=INK, hole="#9ab4d0", edge="#a4c0dc")
    s = circle(0, 0, 25.4, b, stroke=WHITE, sw=1) + circle(0, 0, 15.6, "#e8eefa") + ins.arc_text("OKLAHOMA", 18, 0, 6.4, WHITE, span=118, family=SANS) + ins.arc_text("MUSTANG CLUB", 18, 180, 5.6, WHITE, span=136, inside=True, family=SANS)
    s += "".join(rect(-3 + i * 2, y, 2, 6, c) for y in (-14, 8.6) for i, c in enumerate(("#c8303a", WHITE, "#2a56a8")))
    s += path("M-14 2C-10 -1 -7 -2 -3 -2C1 -3 4 -4 7 -6L9 -8L10 -6L14 -3L12.6 -1.6L9 -2C8 1 7 2 6 3L11 5L9 6L3 4L-3 4L-8 7L-12 7L-9 4L-8 1L-14 4Z", b)
    k.add(g(s, 43.4, 84))
    num(k, 76, 275, 6, 52, 62, b)
    tag(k, "OKLAHOMA MUSTANG CLUB", INK, 137.6, 10, 84, 216, NARROW, "900")


@ok("NAACP")
def naacp(k):
    r, y = "#dc2430", "#f0e01c"
    frame(k, INK)
    k.over(rect(76, 13, 150, 25, "#fcfcfd"))
    head(k, r)
    stickers(k, r)
    split(k, (12, 112), (189, 290), 52, 61)
    s = circle(0, 0, 30, y) + circle(0, 0, 18.4, WHITE, stroke=INK, sw=1) + ins.arc_text("NATIONAL ASSOCIATION FOR THE ADVANCEMENT", 23.4, 0, 4, INK, span=290, family=SANS) + ins.arc_text("FOUNDED 1909", 23.4, 180, 4, INK, span=52, family=SANS, inside=True)
    s += path("M0 -14V9M-9 -9H9M-9 -9L-13 -1H-5ZM9 -9L5 -1H13ZM-6 11H6", "none", stroke="#3a3d44", sw=1.2, join="round") + path("M-13.4 -1C-12 2.4 -6 2.4 -4.6 -1ZM4.6 -1C6 2.4 12 2.4 13.4 -1Z", "#3a3d44") + lab(0, 6.4, "NAACP", 5, INK, 15, stroke=WHITE, sw=1.4)
    k.add(g(s, 150.6, 83))
    tag(k, "N.A.A.C.P.", INK, 139.4, 17, 89, 212, "Verdana,'Helvetica Neue',Arial,sans-serif", "800")


@ok("National Rifle Association")
def nra(k):
    r = "#d8242c"
    frame(k, INK, "#f99c1c", hole="#d08a2a", edge="#e8b462")
    for i, (c, f) in enumerate((("N", r), ("R", WHITE), ("A", INK))):
        k.over(text(24.6, 63.6 + i * 27, c, 25, f, "500", OLDSERIF))
    num(k, 81, 219, 4, 50, 62)
    for i, c in enumerate("MEMBER"):
        k.over(text(274, 61.6 + i * 10.8, c, 11, INK, "700", OLDSERIF))
    for x, t, w, f in ((100, "NATIONAL", 51, r), (142.4, "RIFLE", 29, WHITE), (194, "ASSOCIATION", 67, INK)):
        k.over(lab(x, 138.4, t, 8.8, f, w, OLDSERIF, "700"))


@ok("Ninety-Nines")
def ninety_nines(k):
    frame(k)
    border(k, INK, 1.8)
    # two square-cut nines, one laid over the other
    nine = lambda x0, x1, y0, y1, y2, y3: f"M{x1} {y1}H{x0}V{y0}H{x1}V{y2}H{x0}V{y3}"
    k.add(path(nine(27.4, 59.4, 49, 75.4, 115.6, 97), "none", stroke=INK, sw=6, join="miter"), path(nine(17, 71.6, 61.4, 88.4, 104.4, 96.6), "none", stroke=INK, sw=6, join="miter"))
    num(k, 79, 286, 6, 51, 61)
    tag(k, "INTERNATIONAL WOMEN PILOTS", INK, 136, 9.6, 72, 229, OLDSERIF, "600")
