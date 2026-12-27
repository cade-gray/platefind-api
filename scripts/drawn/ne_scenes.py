"""Nebraska's plates with their own backgrounds: wildlife, parks, museums, farm
and city scenes, on the sheet of ne.py."""

from co import oval
from greatlakes import HAND, INK, NARROW, WHITE, WIDE, rows
from insignia import arc_text, wave
from kit import BRUSH, SANS, SERIF, SLAB, circle, g, line, path, rect, star
from lettering import lab
from ne import NAVY, plate
from newengland import blob

GOLD = "#f0b84a"


def speckle(cols, x0, y0, x1, y1, n, r=(2, 5), op=.6, seed=0):
    """Loose dabs of colour over an area."""
    return "".join(oval(round(x0 + ((i + seed) * 61.803) % (x1 - x0), 1), round(y0 + ((i + seed) * 37.1) % (y1 - y0), 1), round(r[0] + (i * .618 % 1) * (r[1] - r[0]), 1), round((r[0] + (i * .377 % 1) * (r[1] - r[0])) * .7, 1), cols[i % len(cols)], opacity=op) for i in range(n))


def grass(y, c, h=8, step=4, x0=0, x1=300, seed=0, foot=150):
    return path(f"M{x0} {foot}V{y}" + "".join(f"L{x} {y + (x * 7 + seed) % 4}L{x + step / 2} {y - h + (x * 11 + seed) % h}" for x in range(x0, x1, step)) + f"L{x1} {y}V{foot}Z", c)


# ------------------------------------------------------------------ wildlife

def lion(k):
    c, dk = "#a88c68", "#4a3a2a"
    trees = speckle(("#5a7a5c", "#3f5c48", "#7f9a7a"), 0, 4, 60, 50, 50, (4, 9), .7)
    body = blob([(-6, 92), (10, 80), (40, 82), (70, 88), (98, 100), (116, 112), (120, 124), (96, 132), (40, 136), (-6, 136)], c, stroke=dk, sw=.8) + path("M70 104C88 104 108 112 122 118C128 124 122 130 112 129C96 127 82 124 70 122Z", "#bfa27c", stroke=dk, sw=.7) + path("M114 120L118 128M108 118L112 128", "none", stroke=dk, sw=.8) + path("M20 92C28 100 30 116 26 132M50 92C58 102 58 118 54 132", "none", stroke="#8a6e4c", sw=2)
    ears = path("M30 40C24 28 30 22 36 24C42 28 44 34 44 38ZM74 40C80 28 74 22 68 24C62 28 60 34 60 38Z", c, stroke=dk, sw=1) + path("M33 36C30 30 33 27 36 29L40 36ZM71 36C74 30 71 27 68 29L64 36Z", "#4a3830")
    face = path("M52 32C66 32 76 40 77 54C78 66 72 74 66 80C62 88 42 88 38 80C32 74 26 66 27 54C28 40 38 32 52 32Z", c, stroke=dk, sw=1)
    mask = path("M52 62C60 60 68 66 67 74C66 82 60 85 52 85S38 82 37 74C36 66 44 60 52 62Z", "#f2ebdd") + path("M40 68C38 72 38 78 41 81M64 68C66 72 66 78 63 81", "none", stroke="#3a2a20", sw=2.6) + path("M34 47L44 45L46 52M70 47L60 45L58 52", "none", stroke="#efe4d0", sw=2.4)
    eyes = "".join(path(f"M{x - 4.6} 54L{x} 50.6L{x + 4.6} 54L{x} 57Z", "#d8c45a", stroke=INK, sw=1.4) + circle(x, 53.8, 1.3, INK) for x in (41, 63))
    nose = path("M46.6 65H57.4L52 71.4Z", "#8a4a44", stroke=INK, sw=.8) + path("M52 71V75C49 79 45 79 43 77M52 75C55 79 59 79 61 77M46 40L48 48M58 40L56 48M52 38V46", "none", stroke=dk, sw=1.1) + path("M38 74L22 71M38 77L22 78M66 74L82 71M66 77L82 78", "none", stroke="#f6f2ea", sw=.8)
    return rect(0, 0, 300, 150, k.lin([(0, "#a9bfd0"), (.35, "#c9d6d4"), (1, "#dfe5e2")])) + trees + speckle(("#c3ccc4", "#e9eeea", "#a8b8b0"), 90, 60, 300, 150, 60, (6, 14), .35) + oval(250, 38, 60, 8, "#7f9fc0", opacity=.5) + body + ears + face + mask + eyes + nose


plate("Mountain Lion Conservation", lion, x0=122, x1=282, foot="Mountain Lion Conservation", foot_w=148, hd=dict(family=SERIF, w=160, c="#4a5a8c"), edge=None, year=(276, 134))


def bighorn(k):
    c, dk = "#6a5444", "#2f241c"
    horn = path("M66 38C44 30 20 40 18 62C16 84 36 96 54 88C68 82 70 66 58 62C50 60 46 68 52 72C44 76 34 70 34 60C36 48 54 46 72 56Z", "#b89a74", stroke=dk, sw=1.6, join="round")
    ridges = path("M50 34L48 50M36 38L42 54M24 48L36 58M18 64L34 62M22 80L36 70M38 90L42 74M54 88L50 73M66 76L55 71", "none", stroke="#7a5e40", sw=1.2)
    return (rect(0, 0, 300, 150, k.lin([(0, "#dfe3df"), (1, "#eceee9")])) + speckle(("#a9b09a", "#8f9a80", "#c9cdbc"), 0, 0, 300, 60, 70, (5, 14), .4) + speckle(("#f8f9f7", "#d8dcd4"), 90, 60, 300, 150, 40, (8, 20), .5) + blob([(-6, 70), (20, 58), (58, 60), (80, 78), (84, 110), (74, 150), (-6, 156)], c) + speckle(("#7f6858", "#54402f"), 0, 80, 70, 146, 40, (3, 8), .4) +
            blob([(60, 40), (76, 38), (90, 54), (100, 74), (106, 92), (98, 102), (84, 98), (70, 82), (58, 66)], "#7a6250", stroke=dk, sw=.8) + path("M94 84C104 84 110 94 104 102C96 106 88 102 86 96Z", "#e6ddd0") + circle(103, 92, 1.8, dk) + circle(82, 58, 3, "#e2b84a", stroke=dk, sw=1.4) + horn + ridges)


plate("Bighorn Sheep", bighorn, x0=120, x1=276, foot="Bighorn Sheep", foot_w=62, foot_size=9, hd=dict(family=SERIF, w=162), edge=None, year=(26, 20), foot_kw=dict(style="italic"))


def turtle(k):
    shell = path("M6 92C2 60 26 46 52 52C78 58 88 78 80 96C60 104 30 106 6 92Z", "#5a4a34", stroke="#2f2618", sw=1.6)
    marks = "".join(path(f"M{x} {y}L{x + a} {y + b}", "none", stroke="#d8b45a", sw=1.6) for x, y in ((24, 66), (44, 60), (62, 70), (20, 86), (42, 80), (62, 88)) for a, b in ((-8, 6), (-3, 9), (3, 9), (8, 6), (-6, -4), (6, -4)))
    head_ = blob([(66, 74), (80, 58), (96, 56), (104, 66), (102, 78), (90, 86), (74, 92)], "#8a7a4a", stroke="#2f2618", sw=1.2) + speckle(("#e2c85a",), 76, 62, 98, 84, 10, (1.2, 2), .9) + circle(94, 66, 2.6, "#d8401c", stroke=INK, sw=1.2) + path("M104 72C98 76 92 76 88 74", "none", stroke="#2f2618", sw=1.2)
    legs = blob([(60, 96), (80, 92), (90, 104), (96, 122), (84, 126), (70, 114)], "#6f6040", stroke="#2f2618", sw=1) + blob([(12, 96), (30, 100), (34, 120), (20, 128), (8, 114)], "#6f6040", stroke="#2f2618", sw=1) + "".join(circle(x, y, 1.6, "#e2b84a") for x, y in ((74, 102), (80, 110), (86, 118), (20, 108), (24, 116)))
    return rect(0, 0, 300, 150, k.lin([(0, "#c9a98c"), (.5, "#b8987a"), (1, "#c3a488")])) + speckle(("#a88868", "#d8bca0", "#96785a"), 0, 0, 300, 150, 90, (2, 6), .35) + oval(56, 126, 56, 7, "#7a5e44", opacity=.5) + legs + shell + marks + head_


plate("Ornate Box Turtle", turtle, x0=118, x1=276, foot="Ornate Box Turtle", foot_c="#4a3a34", foot_w=74, foot_size=9, foot_x=152, hd=dict(family=SERIF, w=160), edge=None, year=(40, 16), foot_kw=dict(style="italic"))


def crane(k):
    return (rect(0, 0, 300, 150, k.lin([(0, "#8cc0e4"), (.5, "#6aa8d8"), (1, "#4f90c6")])) + "".join(path(f"M{x} {y}C{x + 14} {y - 2} {x + 26} {y + 2} {x + 40} {y}", "none", stroke="#a9d0ec", sw=1.2) for x, y in ((130, 60), (220, 90), (150, 112), (240, 124), (10, 118), (90, 134), (200, 52), (20, 90))) +
            path("M54 112L52 146M66 112L66 146", "none", stroke="#3a3f44", sw=3) + blob([(20, 118), (30, 90), (52, 74), (76, 72), (86, 84), (76, 104), (54, 114), (34, 124)], "#8d8f90", stroke="#4a4c4e", sw=.8) + path("M24 116C36 100 52 92 72 92M30 104C42 92 56 84 74 82M38 118C48 108 60 104 72 102", "none", stroke="#c0a890", sw=2) +
            path("M80 84C90 70 84 58 80 46C78 36 84 30 90 32", "none", stroke="#9a9c9e", sw=7, cap="round") + circle(90, 33, 5.6, "#c9cbcc") + path("M85 32C86 26 94 26 96 32Z", "#c8302c") + path("M95 32L114 38L95 37Z", "#5a5e62") + circle(91, 33, 1.2, INK))


plate("Sandhill Crane", crane, x0=108, x1=268, foot="Sandhill Crane", foot_w=62, foot_size=9, foot_c="#2f3f6c", hd=dict(family=SERIF, w=160), edge=None, year=(30, 18), foot_kw=dict(style="italic"))


def elephant(k):
    c, dk = "#8f8a8c", "#4a4648"
    ear = blob([(36, 40), (14, 36), (2, 56), (6, 82), (24, 92), (38, 76)], "#a39c9c", stroke=dk, sw=1)
    ear2 = blob([(78, 40), (100, 36), (112, 56), (108, 82), (92, 90), (78, 76)], "#a39c9c", stroke=dk, sw=1)
    body = blob([(18, 80), (40, 64), (76, 64), (98, 82), (100, 150), (16, 150)], "#7f7a7c")
    face = path("M36 44C42 30 74 30 80 44C84 58 80 72 74 82C70 96 70 116 72 134C70 144 60 146 56 138L60 132C58 118 56 100 50 88C40 78 34 60 36 44Z", c, stroke=dk, sw=1)
    return (rect(0, 0, 300, 150, k.lin([(0, "#b9b6dc"), (.4, "#c9c8e6"), (.62, "#dfe2ea"), (.66, "#7fae5c"), (1, "#4a7a3c")])) + speckle(("#5a8a4a", "#3a6a34", "#8fb87a"), 0, 100, 300, 118, 40, (6, 12), .5) + body + ear + ear2 + face + path("M46 84C42 94 42 104 46 112L50 98ZM72 84C78 92 80 102 76 112L71 100Z", "#f2ead8", stroke=dk, sw=.6) +
            path("M60 92H70M60 100H70M61 108H71M61 116H71M62 124H72M44 50L50 46M66 46L72 50M48 38H66", "none", stroke=dk, sw=1) + circle(46, 60, 1.8, INK) + circle(70, 60, 1.8, INK) + rect(86, 112, 128, 30, "#3f4f8c", rx=3) + rows(150, ("OMAHA’S HENRY DOORLY", 124, 9, 110), ("ZOO & AQUARIUM", 136, 9.6, 98), fill=WHITE, family=WIDE))


plate("Henry Doorly Zoo", elephant, x0=126, x1=286, hd=dict(family=SERIF, w=160), edge=None, year=(20, 16), foot=None)


# ------------------------------------------------------------------ land

plate("Cattlemen Research and Education Foundation", lambda k: rect(0, 0, 300, 90, k.lin([(0, "#7a92c4"), (.6, "#a9b8d6"), (1, "#c3cbdc")])) + "".join(oval(x, y, w, h, WHITE, opacity=.8) for x, y, w, h in ((40, 36, 40, 12), (120, 60, 50, 12), (210, 44, 44, 12), (276, 62, 40, 12), (170, 26, 30, 7))) + path("M0 76C40 78 60 72 90 84C140 90 200 96 300 98V150H0Z", "#5a8a5c") + path("M0 104C80 98 200 110 300 106V150H0Z", "#4a7a3c") +
      "".join(path(f"M{x} {y}h8l2 -2v4l-2 1v4h-1.4v-3h-5v3h-1.4z", c) for x, y, c in ((20, 116, "#8a3a24"), (40, 124, "#2a1c18"), (62, 118, "#8a3a24"), (84, 126, "#7a4a34"), (110, 118, "#2a1c18"), (134, 126, "#8a3a24"), (160, 120, "#7a4a34"), (186, 126, "#2a1c18"), (212, 119, "#8a3a24"), (238, 126, "#8a3a24"), (262, 120, "#2a1c18"), (280, 128, "#7a4a34"), (50, 134, "#8a3a24"), (150, 136, "#2a1c18"), (226, 135, "#7a4a34"))) + rows(46, ("THE", 54, 16, 36), ("BEEF", 71, 16, 46), ("STATE", 88, 16, 60), fill="#3f4f9c"),
      x0=94, x1=252, edge="#5a5f68", hd=dict(w=130), year=(18, 134), small_c=WHITE)


def corn(k):
    ear = "".join(oval(8 + c * 11 + (r % 2) * 1.5, 6 + r * 10.4, 5.4, 5.2, "#e8952c" if (r + c) % 3 else "#f2ae4a", stroke="#a8541c", sw=.8) for r in range(15) for c in range(5))
    return (rect(0, 0, 300, 150, k.lin([(0, "#2f7ec0"), (.6, "#8fc4e2"), (.72, "#e2c46a"), (1, "#c87a24")])) + "".join(oval(x, y, w, 7, WHITE, opacity=.55) for x, y, w in ((230, 40, 30), (270, 58, 34), (180, 30, 26))) + grass(112, "#d8923a", 12, 4, 70) + grass(126, "#b8641c", 12, 5, 70, seed=3) +
            ear + path("M56 0C70 40 66 100 50 150H84C96 110 96 40 78 0Z", "#d8a45a", stroke="#8a4e1c", sw=1) + path("M64 4C78 50 74 104 62 148M72 4C86 50 84 100 74 146", "none", stroke="#a8702c", sw=1.2))


plate("Corn Growers Association", corn, x0=94, x1=252, foot="Growing Nebraska", foot_c="#4a5496", foot_w=148, foot_size=15, foot_kw=dict(family=SLAB, weight="900"), hd=dict(family=SLAB, w=150, c="#4a5496"), edge=None, year=(272, 134), small_c="#f4dca0")


def good_life(k):
    fig = lambda x, y: circle(x, y - 13, 2, NAVY) + path(f"M{x - 2} {y - 11}H{x + 2}L{x + 3} {y - 4}L{x + 4} {y}M{x} {y - 5}L{x - 3} {y}", "none", stroke=NAVY, sw=2)
    bike = circle(-8, 0, 6, "none", stroke=NAVY, sw=1.4) + circle(10, 0, 6, "none", stroke=NAVY, sw=1.4) + path("M-8 0L-2 -8H8L0 0ZM8 -8L10 0", "none", stroke=NAVY, sw=1.2) + path("M-3 -9L2 -18L8 -10M2 -9L0 -2", "none", stroke=NAVY, sw=2.4) + circle(4, -22, 2.8, NAVY)
    return (rect(0, 0, 300, 50, "#cfe6ee") + path("M0 22C60 12 120 20 180 14C230 10 270 18 300 14V60H0Z", "#9cc7a0") + path("M0 40C70 30 160 46 300 34V70H0Z", "#6aa66c") + path("M0 48C80 44 180 56 300 50V66C200 70 80 58 0 62Z", "#b9d8b0") + rect(0, 60, 300, 90, "#8cc67c") + path("M0 72C90 62 210 78 300 68V150H0Z", "#a4d494") + path("M0 120C100 108 200 126 300 114V150H0Z", "#7ab86c") +
            fig(56, 42) + fig(68, 44) + g(bike, 236, 48, 1.1) + rows(50, ("THE", 74, 12, 28), ("GOOD LIFE", 87, 14, 84), fill="#2f7a4c", family=NARROW, weight="900") + lab(52, 109, "is Outside", 20, "#2f5a3c", 84, "'Snell Roundhand','Apple Chancery',cursive", "700"))


plate("The Good Life Is Outside", good_life, x0=114, x1=270, hd=dict(w=154, family=WIDE), edge=None, year=(278, 136))


def history(k):
    return (rect(0, 0, 300, 150, "#3f8055") + rect(106, 40, 186, 74, "#eef2ec", rx=16) + rect(112, 46, 174, 62, "#f6f8f5", rx=12) + rows(52, (". . . the", 38, 15, 60), fill=WHITE, family=HAND, weight="400") + lab(60, 56, "good life", 17, WHITE, 76, HAND, "400") + circle(54, 78, 19, "#c9a45a") + path("M18 134L30 122L36 112L46 106L52 78L56 74L60 80L62 104L70 110L78 122L92 134Z", WHITE, stroke="#2a4a38", sw=1.6, join="round") + path("M54 80L52 104L44 114M58 90L60 110L70 120M36 118L46 122M52 112L54 130", "none", stroke="#2a4a38", sw=1.2) +
            lab(148, 138, "history.nebraska.gov", 10, WHITE, 100, SANS, "400"))


plate("Nebraska History", history, x0=116, x1=274, hd=dict(c="#e9efe9", weight="400", w=146), edge=None, year=(272, 134), small_c=WHITE)


def czech(k):
    return (rect(0, 0, 300, 150, k.lin([(0, "#c9ddec"), (.5, "#e9eef0"), (1, "#f2f4ee")])) + speckle(("#a9c49a", "#8fae84", "#c3d6b4"), 0, 26, 60, 90, 40, (6, 12), .6) + path("M0 112C40 106 90 110 130 122C90 134 40 134 0 130Z", "#b8c49a", opacity=.8) + path("M140 60C190 84 240 90 300 96V124C230 122 180 118 140 140Z", "#e8a49a", opacity=.35) + path("M140 60L196 100L140 140Z", "#8fa4d4", opacity=.35) +
            path("M62 62C70 52 86 54 94 58C100 48 110 44 114 52L120 62L112 66L106 62C108 74 106 82 104 88L108 116H102L98 92H78L76 118H70L70 92C64 86 60 74 62 62Z", "#8a5a34", stroke="#4a2c18", sw=1) + path("M96 58C98 48 108 42 114 50L108 56L104 66Z", "#d8b07a") + path("M62 66C54 74 56 88 58 98C62 90 64 82 66 74Z", "#d8b07a") + path("M70 60L98 62M74 60V88", "none", stroke="#3a2a1c", sw=1.6) +
            circle(38, 62, 6, "#e2b48c") + path("M30 60C30 50 46 50 46 60Z", "#8fa4c0") + path("M30 70H46L50 96H28Z", "#4a6aa4") + path("M28 96H50L56 122H22Z", "#6a84b4") + rect(32, 74, 12, 26, "#e9e4dc") + circle(54, 58, 5, "#e2b48c") + path("M48 56C48 48 60 48 60 56Z", "#c8403c") + path("M48 64H60L62 92H46Z", "#c84a44") + path("M46 92H62L66 120H44Z", "#7a8ab4") + circle(20, 56, 5, "#e2b48c") + path("M10 54H30L25 48H15Z", "#a8885c") + path("M12 62H28L30 90H12Z", "#c9d4e2") + path("M14 90H28V120H23V96H20V120H14Z", "#4a5a7c"))


plate("Czech Heritage", czech, x0=118, x1=288, foot="My Czech Home - Domov Můj", foot_c="#d8583c", foot_w=142, foot_size=9.6, hd=dict(c="#6a7a4c", weight="700", w=146), edge=None, year=(270, 136))


def native(k):
    feather = g(path("M0 0C10 -6 26 -6 34 4C24 10 8 10 0 0Z", "#f0ece4", stroke="#3a3440", sw=1) + path("M18 -5C28 -5 32 0 34 4C28 7 22 8 18 8Z", "#3a3440") + line(-6, -3, 32, 4, "#3a3440", 1), 14, 18, 1, rotate=32)
    def bull(x, y, s, body, op=1, detail=""):
        hide = path("M2 18C-4 14 -10 10 -16 14L-12 18C-8 16 -4 20 0 24C2 32 0 38 -4 42L-14 50L-10 54L6 46L16 38C26 42 38 44 50 42L58 52L70 58L73 54L62 46L64 40C70 46 78 48 86 44C94 42 98 34 96 26C98 20 94 14 90 14C84 2 72 -8 58 -8C42 -6 30 4 18 8C10 8 4 12 2 18Z", body)
        return g(hide + detail, x, y, s, opacity=op)
    mane = path("M58 -8C46 0 44 20 50 40C58 46 66 44 72 44C80 50 88 46 92 40C98 34 98 24 94 18C88 4 74 -8 58 -8Z", "#33283f") + path("M80 12C78 4 84 0 88 4C86 6 86 10 88 14ZM92 16C94 10 99 10 100 15C98 16 97 19 96 21Z", "#e9dfc8") + circle(86, 24, 1.6, "#e9dfc8") + path("M74 44L76 56L82 46L86 54L88 44Z", "#33283f") + path("M56 4L60 14M64 0L68 12M54 20L60 30M66 20L72 32M58 34L64 42", "none", stroke="#5f5070", sw=1.6)
    horse_ = g(path("M0 10L8 6L20 6L26 0L30 2L28 6L24 10L22 14L30 22L28 24L20 16L10 16L0 24L-2 22L6 14ZM0 10L-8 8L-2 13Z", "#e9d9b0", stroke="#5a3a1c", sw=1), 252, 116, 1.2)
    return rect(0, 0, 300, 150, k.lin([(0, "#6a86c0"), (.45, "#a9b4d0"), (.7, "#e2c49c"), (1, "#e0a45c")])) + bull(160, 52, .8, "#8a90b0", .45) + bull(200, 50, .7, "#a49cae", .4) + path("M0 116C80 104 200 120 300 110V150H0Z", "#d8944a") + path("M0 128C80 120 160 132 230 124", "none", stroke="#b86a34", sw=1.4) + bull(22, 60, .96, "#6a4e4c", 1, mane) + feather + horse_


plate("Native American Cultural Awareness and History", native, x0=126, x1=286, foot="NEBRASKA’S FIRST PEOPLE", foot_c="#7a4424", foot_w=164, foot_size=13, foot_kw=dict(family=SERIF, weight="400"), hd=dict(family=SERIF, weight="400", c="#7a4a34", w=162, size=24), edge=None, year=(22, 136))


# ------------------------------------------------------------------ University of Nebraska State Museum

MUSEUM = dict(edge=None, hd=dict(c=WHITE, w=152, family=WIDE))


def museum(title, others):
    return lab(150, 131, title, 13, WHITE, None if len(title) > 12 else 66, WIDE, "900") + lab(150, 141, others, 7.4, WHITE, 128, SANS, "400")


plate("Ashfall Fossil Beds", lambda k: rect(0, 0, 300, 150, k.lin([(0, "#d8b45a"), (.3, "#e2c67c"), (.5, "#c9a45a"), (1, "#5a3a1c")])) + path("M0 40C60 30 130 50 200 40C250 34 280 44 300 38V62H0Z", "#f0e2b8") + path("M0 58C80 50 200 66 300 54V90H0Z", "#a87c3c") + path("M0 92C100 84 200 100 300 90V150H0Z", "#6a4a22") + path("M20 6V48M20 20C10 14 6 18 0 14M20 16C32 8 40 14 52 10M20 26L38 20", "none", stroke="#6a4a24", sw=3) +
      blob([(206, 100), (210, 74), (230, 60), (256, 60), (272, 70), (292, 80), (298, 96), (284, 108), (278, 128), (266, 128), (262, 112), (240, 112), (236, 130), (224, 130), (220, 112)], "#7a6a52", stroke="#3a2c1c", sw=1.2) + path("M282 78L288 64L292 80ZM274 72L276 62L280 74Z", "#c9b48c", stroke="#3a2c1c", sw=.8) + circle(276, 84, 1.6, INK) + path("M230 66C224 80 226 96 236 106M258 64C252 82 254 98 262 108", "none", stroke="#4a3c28", sw=1.2) +
      blob([(2, 150), (4, 118), (12, 100), (22, 96), (26, 104), (24, 124), (20, 150)], "#3a2a24") + path("M22 98L34 104L24 106Z", "#d8a43a") + path("M12 98C10 88 14 86 16 92C18 84 24 86 22 96Z", "#d8602c") + circle(21, 101, 1.3, WHITE), x0=44, x1=196, year=(52, 134), small_c="#2a1c10", over=museum("Ashfall Fossil Beds", "Trailside Museum & Morrill Hall"), **MUSEUM)
plate("Morrill Hall", lambda k: rect(0, 0, 300, 150, k.lin([(0, "#6ab4d8"), (.25, "#f0c07a"), (.4, "#e8864a"), (.5, "#a8a04a"), (1, "#5a7a34")])) + path("M0 60C50 40 100 62 150 54C200 46 260 60 300 50V90H0Z", "#c9b44a") + path("M0 78C80 64 160 90 300 74V150H0Z", "#8a9a3c") + path("M0 98C70 92 130 96 190 112C150 118 80 112 0 120Z", "#e8a07a") + path("M0 118C100 108 200 130 300 120V150H0Z", "#4a6a2c") +
      blob([(228, 146), (226, 100), (222, 70), (232, 50), (250, 40), (268, 44), (284, 62), (292, 90), (294, 146), (278, 146), (274, 116), (252, 116), (248, 146)], "#6a3a20", stroke="#3a1c10", sw=1.2) + path("M226 72C216 90 218 112 226 128L232 126C228 108 230 92 236 80Z", "#7a4628", stroke="#3a1c10", sw=1) + path("M230 76C214 88 202 78 198 60C206 72 218 74 230 66ZM238 80C232 100 210 108 200 92C212 98 226 92 232 78Z", "#f2ead2", stroke="#8a744a", sw=.8) + circle(238, 62, 1.6, INK) + path("M250 50C244 70 250 90 258 100M268 56C264 74 270 92 278 102", "none", stroke="#4a2614", sw=1.4), x0=32, x1=190, year=(26, 134), small_c="#2a3010", over=museum("Morrill Hall", "Trailside Museum & Ashfall Fossil Beds"), **MUSEUM)
plate("Trailside Museum", lambda k: rect(0, 0, 300, 150, k.lin([(0, "#7ac4e0"), (.24, "#c9e0d0"), (.3, "#f0c83a"), (1, "#c89a1c")])) + path("M0 40C40 28 70 42 110 34C160 28 220 44 300 32V70H0Z", "#e8b83a") + grass(66, "#f2d04a", 14, 5) + grass(96, "#d8aa24", 16, 6, seed=4) + grass(124, "#a87c14", 16, 6, seed=2) + blob([(40, 120), (52, 108), (76, 106), (88, 116), (84, 128), (50, 130)], "#6a5a3c", opacity=.8) +
      path("M206 74C206 64 214 58 222 56C230 46 250 40 266 44C284 48 296 60 296 74C294 84 284 84 276 82C270 90 258 92 250 88L246 82C238 88 226 88 218 86C210 84 206 80 206 74Z", "#b07a48", stroke="#5a3414", sw=1.4, join="round") + path("M288 80C292 92 288 104 278 110C264 118 244 120 230 118C222 116 220 108 226 106C244 108 262 104 272 94Z", "#b07a48", stroke="#5a3414", sw=1.4) + path("M214 84C212 98 216 112 222 120C227 110 228 98 226 86Z", "#f4e8c8", stroke="#5a3414", sw=1) + path("M230 87L232 94L236 87L240 94L243 86M244 107L246 100L250 107L254 99L258 105L262 97L266 101", "none", stroke="#f4e8c8", sw=2.2, join="round") + circle(240, 62, 6.4, "#3a1c0c") + path("M258 62C264 56 278 60 282 70C274 76 262 74 258 62Z", "#4a2610") + path("M209 72C210 66 216 64 219 68C218 73 213 76 209 72Z", "#3a1c0c") + path("M226 56C238 50 252 48 264 50", "none", stroke="#d8a870", sw=2), x0=28, x1=186, year=(26, 134), small_c="#4a3a10", over=museum("Trailside Museum", "Morrill Hall & Ashfall Fossil Beds"), **MUSEUM)


# ------------------------------------------------------------------ causes and service

def husker(k):
    return (rect(0, 0, 300, 150, "#c9c9cc") + speckle(("#b0b1b5", "#dddde0", "#a3a4a8"), 0, 34, 300, 124, 80, (6, 18), .4) + rect(0, 0, 300, 36, "#cf3a34") + rect(0, 128, 300, 22, "#cf3a34") + path("M0 36C60 44 120 34 160 40C220 46 260 36 300 40V34H0ZM0 128C80 122 180 132 300 124V130H0Z", "#cf3a34") + "".join(line(x, 0, x + 14, 36, "#b82e2a", 1, opacity=.6) for x in range(-10, 300, 16)) +
            path("M114 48H142L162 96V58H154V48H186V58H178V122H158L136 74V112H144V122H114V112H122V58H114Z", "#e08a86", opacity=.75))


plate("Husker Spirit", husker, x0=42, x1=272, foot="GO BIG RED", foot_c=WHITE, foot_w=88, foot_kw=dict(family=SLAB, weight="900"), hd=dict(c=WHITE, family=SLAB, w=154), edge=None, year=(270, 139), small_c="#f4dcd8", chars="HUSKERS", ink=INK)


def arts(k):
    """Dabs of paint: warm across the middle, blue toward the foot and corners."""
    warm, hot, blue = ("#f6d88c", "#f4b45a", "#f8e6b4", "#ee9a5c"), ("#e8704a", "#ee8a4c", "#d85a5c", "#f2a850"), ("#4a6ab8", "#7a9ad4", "#5a5aa4", "#8f7ab4")
    out, dabs = rect(0, 0, 300, 150, "#eeb878"), {}
    for row in range(22):
        for col in range(38):
            n = (row * 97 + col * 57 + (row * col) % 13 * 31) % 100
            x, y = col * 8.2 + (row % 2) * 4 + n % 5 - 4, row * 7 + n % 4
            b = (y - 96) / 40 if y > 96 else (30 - y) / 60 if x < 60 or x > 200 else 0
            band = blue if n < b * 95 else hot if n % 10 < (6 if y < 44 or 84 < y < 104 else 2) else warm
            c = band[n % 4]
            dabs[c] = dabs.get(c, "") + f"M{x + 1.4:.0f} {y + 1.4:.0f}h5.4v3.4h-5.4z"
    return out + "".join(path(d, c, stroke=c, sw=3, join="round") for c, d in dabs.items())   # the stroke rounds each dab


plate("Support the Arts", arts, x0=70, x1=230, foot="SUPPORT THE ARTS", foot_c="#26264a", foot_w=136, foot_size=13, foot_kw=dict(family=NARROW, weight="700", stroke="#f8e6b4", sw=2), hd=dict(w=158), edge=None, year=(34, 30))


def vets_pets(k):
    camo = ("#5a6a3c", "#8a8a5a", "#3f4c2c", "#6a5a3a", "#a8a878")
    return (rect(0, 0, 300, 150, "#76804c") + "".join(blob([(x, y), (x + 20, y - 8), (x + 38, y + 2), (x + 30, y + 16), (x + 10, y + 18), (x - 8, y + 10)], camo[i % 5]) for i, (x, y) in enumerate((((i * 53) % 310 - 12, (i * 41) % 150) for i in range(44)))) + rect(8, 42, 176, 80, "#c3c98a", rx=18, opacity=.9) + rect(16, 48, 158, 68, "#d3d89c", rx=14) +
            circle(254, 82, 37, "#5a6a3c", stroke=WHITE, sw=3.6) + "".join(oval(x, y, 7, 9.6, WHITE) for x, y in ((230, 74), (244, 62), (262, 62), (277, 74))) + path("M254 76C266 78 276 94 270 102C264 108 260 102 254 102S244 108 238 102C232 94 242 78 254 76Z", WHITE) + arc_text("VETS GET PETS", 42, 180, 12, WHITE, span=120, family=NARROW, cx=254, cy=88, inside=True))


plate("Pets for Vets", vets_pets, x0=20, x1=180, foot=None, hd=dict(c=WHITE, w=136, family=NARROW, size=26, stroke="#5a6a3c", sw=2), edge=None, year=(46, 22), small_c="#dfe3c0")


def blue_line(k):
    return (rect(0, 0, 300, 150, "#0c0c0e") + "".join(star(x, y, 8, WHITE) for x, y in ((24, 40), (60, 20), (96, 40), (130, 14), (150, 40), (28, 66))) + path("M170 6L296 20V38L176 26ZM200 52L298 60V80L206 70ZM190 96L298 90V108L200 112Z", WHITE) + path("M190 14L290 28M210 62L296 72M206 102L292 98", "none", stroke="#0c0c0e", sw=1.4) + path("M0 82C60 74 120 90 180 78C220 72 260 84 300 118V150H240C180 120 80 108 0 116Z", "#2a3f9c") +
            rect(64, 44, 186, 78, "#cfd3da", rx=10, opacity=.92) + rect(72, 50, 170, 66, "#dfe2e8", rx=8))


plate("Back the Blue", blue_line, x0=74, x1=232, hd=dict(c=WHITE, stroke="#0c0c0e", sw=5, w=142), edge=None, year=(26, 134), small_c=WHITE)
plate("Choose Life", lambda k: rect(0, 0, 300, 150, k.lin([(0, "#a9a4d0"), (.3, "#d3b8d8"), (.55, "#f0d4dc"), (1, "#c9b4d6")])) + "".join(oval(x, y, w, 7, "#f6e2e4", opacity=.6) for x, y, w in ((190, 60, 60), (250, 84, 50), (150, 100, 60), (110, 44, 40))) + grass(112, "#4c5a9c", 7, 4) + rect(0, 116, 300, 34, "#4c5a9c") +
      g(circle(12, 4, 5.4, "#4c5a9c") + path("M6 4C4 12 2 18 4 22L2 48L-2 92H8L12 62L16 92H25L22 52L24 40C26 30 24 18 18 12C20 6 16 -2 10 -1C6 0 6 2 6 4Z", "#4c5a9c") + path("M20 18C28 28 32 38 34 46", "none", stroke="#4c5a9c", sw=4.4, cap="round"), 22, 24) + g(circle(8, 0, 6, "#4c5a9c") + path("M0 8H16L18 26L14 30V46H9V32H7V46H2V30L-2 26Z", "#4c5a9c") + path("M2 10L-8 4", "none", stroke="#4c5a9c", sw=3.4, cap="round"), 62, 68), x0=100, x1=256, foot="-CHOOSE LIFE-", foot_c=WHITE, foot_w=150, foot_size=14, hd=dict(w=156, weight="700"), edge=None, year=(24, 136), small_c="#cfd4ec")


def loco(k):
    return (rect(0, 0, 300, 150, k.lin([(0, "#7a9ad0"), (.4, "#c3cde0"), (.6, "#f0d2a4"), (.68, "#d89a4c"), (1, "#a85a2c")])) + rect(0, 0, 300, 34, "#42589c") + path("M0 98H300V104H0Z", "#c8843c") + path("M20 150L70 118H110L300 110V116L120 126L60 150Z", "#6a4a34") + path("M0 140L74 120M44 150L104 120", "none", stroke="#3a2c24", sw=1.6) +
            path("M96 62L128 66V108L92 114Z", "#d8a02c") + path("M128 66L150 70V104L128 108Z", "#b8b4a8") + "".join(rect(x, 74, 14, 30 - i * 2, "#8d8f94") for i, x in enumerate((152, 168))) +
            path("M28 58L40 46H84L94 58V114H28Z", "#f0b82c", stroke="#5a3a14", sw=1.2) + rect(28, 58, 66, 6, "#c8302c") + path("M34 50H54V58H34ZM62 50H82V58H62Z", "#2a3440") + rect(42, 66, 36, 20, "#e8a81c", stroke="#5a3a14", sw=1) + lab(60, 80, "UP", 13, "#c8302c", 20, WIDE, "900") + path("M24 98H98V112L92 122H30L24 112Z", "#5a5e66") + "".join(circle(x, y, 2.6, "#fff6c8") for x, y in ((36, 92), (84, 92), (56, 44), (64, 44))) + path("M28 98L24 122M94 98L98 122M34 104H88M34 110H88", "none", stroke="#d3d6da", sw=1.2))


plate("Friends of the Union Pacific Railroad Museum", loco, x0=128, x1=288, foot="UNION PACIFIC RAILROAD MUSEUM", foot_c="#fff2dc", foot_w=150, foot_size=8.4, foot_kw=dict(family=SERIF, weight="400"), hd=dict(c=WHITE, family=SERIF, w=160, weight="400"), edge=None, year=(30, 22), small_c=WHITE)
plate("Support Our Troops", lambda k: rect(0, 0, 300, 150, k.lin([(0, "#4a82c0"), (.5, "#a4c0dc"), (.62, "#c3d4dc"), (.66, "#7a9a5c"), (1, "#4a7a3c")])) + "".join(oval(x, y, w, 8, WHITE, opacity=.6) for x, y, w in ((40, 30, 30), (240, 40, 40), (270, 74, 40), (170, 26, 30))) + grass(108, "#5a8a44", 8, 4) + wave(26, 28, 246, 84, .035, 0, .8, red="#d89490", white="#f0e4e2", blue="#3f4f94", canton=.34), x0=122, x1=280, foot="Support Our Troops", foot_c="#f2d27a", foot_w=158, foot_size=19, foot_kw=dict(family=BRUSH, stroke="#8a2a24", sw=3), hd=dict(w=160, c="#4a5496", weight="700"), edge=None, year=(24, 20), small_c="#2f3f6c")


def women(k):
    cap = "#1f3f6c"
    return (rect(0, 0, 300, 150, k.lin([(0, "#f4dcb0"), (.5, "#fbeccb"), (1, "#f2cf94")])) + path("M0 0H70C60 24 30 40 0 48Z", "#a9c4dc", opacity=.7) + "".join(star(x, y, 4, WHITE) for x, y in ((14, 14), (34, 10), (54, 12), (22, 30), (8, 40), (42, 26))) + path("M180 0H300V40C260 30 220 24 180 0ZM200 60C240 70 270 66 300 60V74C260 80 230 76 200 60Z", "#f8e2bc") + path("M0 128C80 118 200 134 300 122V150H0Z", "#e2ae5c") +
            path("M4 110C4 96 12 90 24 87L25 80C18 76 15 68 17 60L15 57C16 46 26 40 37 42C45 43 50 48 51 54L56 57L51 58.6L52 66L54 70L51 72C51 78 48 81 42 80L42 87C52 89 58 94 60 102L61 110Z", cap) + circle(17, 70, 4.6, cap) + path("M52 100L74 86L54 59", "none", stroke=cap, sw=6, cap="round", join="round") + path("M56 62L47 55", "none", stroke=cap, sw=4, cap="round") + g(wave(0, 0, 58, 32, .05, 0, .8), 6, 106) +
            path("M268 140V88H264V82H268L272 62V54L274 48L276 54V62L280 82H284V88H280V140Z", "#c8803c") + path("M250 140V112H298V140Z", "#d8944a") + "".join(line(x, 118, x, 138, "#a8602c", 1.4) for x in range(254, 298, 6)) + "".join(path(f"M{x} 146C{x} 134 {x + d} 128 {x + d * 1.4} 118", "none", stroke="#c89a3c", sw=2) for x, d in ((74, -4), (78, 2), (82, 6))) +
            lab(150, 126, "Honoring Her Service", 11, "#1f3f6c", 96, "'Snell Roundhand','Apple Chancery',cursive", "700"))


plate("Honoring Women Veterans", women, x0=80, x1=236, foot="WOMEN VETERAN", foot_c="#1f2f5c", foot_w=126, foot_size=13, foot_kw=dict(weight="900"), hd=dict(c="#a8242c", family=SERIF, w=152), edge=None, year=(278, 135), small_c="#1f2f5c")
