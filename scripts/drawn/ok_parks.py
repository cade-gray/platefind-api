"""Oklahoma wildlife, state park, zoo and tree plates."""

import math
import random

from kit import OLDSERIF, SANS, circle, ellipse, g, path, pine, rect
from lettering import lab
from ok import INK, WORD_W, WORDMARK, _a, frame, holes, num, ok, panel, split, stack, stickers, tag, word
from tn_college import span

WHITE = "#ffffff"
ARIAL_B = "'Arial Black','Helvetica Neue',Arial,sans-serif"


def _art(s):
    """Art drawn 622 by 300 across the panel, set into it."""
    return g(s, 7.4, 7.6, .4585, .45)


def _dept(k, fill, stroke=None, x=150):
    for y, t, w in ((123.6, "Department of", 92), (137, "Wildlife Conservation", 137)):
        k.over(lab(x, y, t, 12.4, fill, w, SANS, "800", stroke=stroke, sw=.8 if stroke else None))


def _cloud(x, y, w, h, c=WHITE, o=1):
    puffs = ((.1, .75, .16), (.26, .45, .2), (.45, .28, .24), (.64, .42, .2), (.82, .62, .18), (.95, .82, .12))
    return "".join(ellipse(round(x + w * a, 1), round(y + h * b, 1), round(w * r_, 1), round(h * r_ * 1.9, 1), c, o) for a, b, r_ in puffs) + ellipse(x + w / 2, y + h * .9, w * .56, h * .24, c, o)


def scissortail():
    """A scissor-tailed flycatcher banking left, wings spread, two long tail plumes behind; in panel art units."""
    dk, gr = "#1d1b20", "#d9d8dd"
    out = path("M110 178C140 200 220 222 322 222C330 227 326 236 316 236C230 238 158 220 114 192Z", dk) + path("M108 184C140 214 200 250 266 284L254 291C190 264 128 226 102 192Z", dk) + path("M118 188C150 208 210 224 300 230M112 192C140 218 190 248 246 280", "none", stroke="#f0eef0", sw=2.4)
    out += path("M58 150C40 158 20 176 10 204C6 222 5 240 7 252C22 238 42 224 58 212C76 204 90 190 94 174C84 162 70 154 58 150Z", "#3c3a42", stroke=dk, sw=1.6, join="round") + path("M58 152C44 160 32 174 26 190C40 190 62 184 88 172C78 162 68 156 58 152Z", "#ec8a72")
    out += path("M52 178L12 236M60 180L24 230M68 180L40 220M76 178L56 210M46 176L10 218", "none", stroke="#d9d6da", sw=1.8)
    out += path("M60 126C74 102 96 84 130 76C150 70 170 66 186 66C178 86 168 102 156 116C148 134 136 152 116 166C98 164 80 150 60 126Z", "#3c3a42", stroke=dk, sw=1.6, join="round") + path("M60 126C74 104 94 88 124 80C132 92 130 116 110 138C92 146 76 142 60 126Z", "#ec8a72")
    out += path("M112 92L176 72M114 102L166 90M114 112L160 104M112 122L152 120M108 132L144 134M104 142L132 150", "none", stroke="#d9d6da", sw=2) + path("M76 116C88 104 102 96 118 90", "none", stroke="#f7b8a4", sw=3)
    out += path("M12 95L27 91C33 84 47 85 53 95C61 108 74 128 92 148C106 164 118 176 126 186L112 190C92 186 70 174 58 158C46 140 34 120 27 104Z", gr, stroke="#77757d", sw=1.4, join="round")
    out += path("M34 108C42 128 56 150 76 168C64 164 52 150 44 136C38 126 34 116 34 108Z", "#ffffff", .7) + path("M12 95L27 91L28 99Z", dk) + circle(32, 95, 2.5, dk) + path("M72 170C80 176 92 176 98 168C92 160 82 158 76 160Z", "#f09a80")
    return out + path("M94 186L92 210L84 220M92 210L96 222M106 188L106 208L100 216M106 208L112 218", "none", stroke="#55505a", sw=2.6, cap="round", join="round")


@ok("Wildlife conservation")
def scissor(k):
    sky = k.lin([(0, "#6a9ad0"), (.5, "#b4d0ea"), (.7, "#dce8f2"), (1, "#dce8f2")])
    r = random.Random(2)
    land = path("M0 104C40 98 90 108 150 104C210 98 250 96 300 104V150H0Z", "#7a9a62") + path("M0 112C60 108 130 116 300 110V150H0Z", "#5a7a48")
    land += "".join(path(f"M{r.uniform(26, 284):.0f} {r.uniform(110, 124):.0f}h{r.uniform(3, 9):.0f}", "none", stroke="#b8303a", sw=.9) for _ in range(50))
    land += "".join(circle(round(x, 1), round(r.uniform(129, 141), 1), 1.9, "#b8242c") + circle(round(x, 1), round(r.uniform(129, 141), 1), 1.1, "#7a1218") for x in [r.uniform(9, 56) for _ in range(22)] + [r.uniform(222, 290) for _ in range(28)])
    cl = _cloud(66, 34, 150, 62) + _cloud(180, 36, 120, 56)
    frame(k, "#1f3f78", sky, cl, land, sticker=INK, hole="#8aa8c4", edge="#a4bcd4")
    num(k, 100, 273, 5, 46, 63)
    k.over(_art(scissortail()))
    _dept(k, WHITE)


def bass():
    """A largemouth bass curling downward, mouth open to the lower right; panel art units."""
    dk, gn, lt = "#1d2414", "#6f8a3c", "#eceed8"
    out = path("M58 118C52 92 54 62 66 40C72 62 90 82 110 94C98 100 88 108 80 120Z", "#7f8a5a", stroke=dk, sw=2, join="round") + path("M66 48L68 112M66 52C72 74 82 90 98 96M60 72L62 112", "none", stroke=dk, sw=1.2)
    out += path("M96 108L100 82L112 92L122 90L134 112L142 134Z", "#6a7848", stroke=dk, sw=1.8, join="round") + path("M106 88L112 108M118 92L124 116", "none", stroke=dk, sw=1.2) + path("M36 148L12 158L20 200L42 188Z", "#8a9560", stroke=dk, sw=1.8, join="round") + path("M16 164L38 160M18 178L40 172M20 190L40 182", "none", stroke=dk, sw=1.1)
    out += path("M56 116C84 96 122 104 144 132C160 152 170 172 176 194L152 206L172 214C168 232 156 244 140 240C110 238 80 228 58 208C36 190 28 168 32 150C36 134 44 122 56 116Z", lt, stroke=dk, sw=2.4, join="round")
    out += path("M56 116C84 96 122 104 144 132C160 152 170 172 176 194L152 204C132 202 112 194 98 180C78 162 60 146 50 122Z", gn) + path("M56 116C84 98 122 104 144 132C156 148 166 166 172 184C150 170 128 150 108 136C90 124 72 118 56 116Z", "#46602a")
    r = random.Random(5)
    out += "".join(path(f"M{60 + i * 6.4:.0f} {136 + i * 5.2:.0f}l{r.uniform(5, 9):.0f} {r.uniform(-6, 0):.0f}l-1 {r.uniform(7, 11):.0f}Z", dk) for i in range(11)) + "".join(path(f"M{x} {y}q4 2 3 7", "none", stroke=dk, sw=1, opacity=.7) for x, y in ((74, 116), (86, 112), (98, 114), (110, 120), (86, 124), (98, 128), (112, 134), (124, 134), (128, 146), (50, 160), (56, 176), (68, 190), (60, 152), (72, 170), (84, 190), (90, 204)))
    out += path("M118 172C112 190 116 210 128 226", "none", stroke=dk, sw=2.2) + circle(136, 176, 9, "#d8b83a", stroke=dk, sw=2) + circle(137, 176, 4.4, dk) + path("M152 206C146 212 144 224 148 238C160 236 170 226 172 214Z", "#a8302c", stroke=dk, sw=2, join="round") + path("M154 212C158 218 162 222 166 224", "none", stroke="#e88a80", sw=2.4)
    return out + path("M92 218L48 244L62 252L106 240Z", "#8a9560", stroke=dk, sw=1.8, join="round") + path("M88 224L56 246M96 228L66 250", "none", stroke=dk, sw=1.1)


def bluegill(c="#8a9a5a", belly="#e88a2c"):
    """A small sunfish facing right; 84 wide, 56 tall in panel art units."""
    dk = "#1f2414"
    out = path("M16 28L0 14C4 24 4 34 0 46Z", "#9aa46a", stroke=dk, sw=1.6, join="round") + path("M22 16C32 2 52 0 66 12L60 18H26ZM30 42C36 54 48 56 56 48Z", "#7a8850", stroke=dk, sw=1.6, join="round")
    out += path("M12 28C20 12 40 8 58 12C72 16 80 24 82 30C78 40 66 48 52 49C34 50 20 42 12 28Z", c, stroke=dk, sw=1.8, join="round") + path("M34 48C44 42 60 40 76 38C68 46 58 49 50 49Z", belly) + "".join(path(f"M{x} 14C{x - 4} 24 {x - 4} 34 {x} 45", "none", stroke="#46522a", sw=3, opacity=.8) for x in (26, 34, 42, 50))
    return out + circle(70, 25, 3.6, "#f4f0d8", stroke=dk, sw=1.2) + circle(70.4, 25, 1.8, dk) + ellipse(59, 29, 3.6, 4.4, dk)


def weeds(x, y, h, c="#2f6a5a", seed=0):
    r = random.Random(seed)
    out = ""
    for i in range(5):
        dx = (i - 2) * h * .16
        d = f"M{x} {y}Q{x + dx * .4:.1f} {y - h * .5:.1f} {x + dx * 1.7:.1f} {y - h * r.uniform(.7, 1):.1f}"
        out += path(d, "none", stroke=c, sw=.8)
        for t in (.35, .5, .65, .8, .95):
            px, py = x + dx * 1.7 * t * t + dx * .2 * t, y - h * .85 * t
            out += path(f"M{px - 2.6:.1f} {py - 1.6:.1f}L{px:.1f} {py:.1f}L{px + 2.6:.1f} {py - 1.6:.1f}", "none", stroke=c, sw=.8)
    return out


@ok("Wildlife Conservation - Bass")
def wl_bass(k):
    bg = k.lin([(0, "#1f86c8"), (.6, "#3a9cd6"), (1, "#1a72b4")], 0, 0, 1, 1)
    ray = path("M150 0L90 150H140L200 0ZM240 0L170 150H230L290 0Z", WHITE, .16)
    frame(k, WHITE, bg, ray, weeds(22, 143, 34, seed=1), weeds(60, 143, 26, seed=2), weeds(150, 143, 26, seed=3), weeds(284, 143, 66, seed=4), weeds(246, 143, 18, seed=5), sticker=INK, hole="#5aa4d4", edge="#7ab4da")
    num(k, 104, 278, 5, 44, 63)
    k.over(_art(bass()))
    _dept(k, WHITE)
    k.over(_art(g(bluegill(), 446, 238, .84) + g(bluegill("#a0a878"), 528, 234, .92)))


def buck():
    """A whitetail buck's head and neck, face turned to the right; in reference pixels, see wl_deer."""
    c, dk, lt, horn = "#a5744c", "#3a2618", "#f0e4d0", "#b8916a"
    out = path("M2100 800C2094 850 2088 890 2060 915C2010 930 1965 945 1920 975V1060H2150L2184 985L2190 905Z", c, stroke=dk, sw=6, join="round") + path("M2128 880C2140 920 2160 930 2188 900L2186 985L2150 1060H2136C2150 1000 2146 940 2128 880Z", lt) + path("M2096 850C2090 890 2076 920 2040 945C2000 960 1970 975 1940 1005M2110 890C2104 940 2090 980 2060 1020", "none", stroke="#7a5236", sw=5, opacity=.7)
    beam = (("M2128 768C2090 748 2040 728 2020 690C2004 655 2010 620 2014 588", 17), ("M2022 696C2040 662 2060 636 2076 614", 11), ("M2016 650C2020 636 2030 610 2040 592", 9), ("M2064 732C2078 700 2080 670 2084 640", 10), ("M2104 756C2112 730 2110 710 2108 690", 9),
            ("M2190 768C2230 745 2290 722 2314 684C2330 650 2308 610 2282 588", 17), ("M2320 668C2330 640 2322 620 2314 604", 9), ("M2296 706C2290 660 2270 620 2262 596", 11), ("M2262 730C2256 690 2240 640 2232 600", 11), ("M2218 752C2212 722 2204 700 2198 680", 9))
    out += "".join(path(d, "none", stroke=dk, sw=w + 7, cap="round") for d, w in beam) + "".join(path(d, "none", stroke=horn, sw=w, cap="round") for d, w in beam) + "".join(path(d, "none", stroke="#e0c49c", sw=3.6, cap="round") for d, w in beam)
    out += path("M2116 792C2084 750 2060 742 2038 740C2046 780 2074 806 2112 812ZM2214 786C2240 752 2266 744 2288 744C2284 778 2256 800 2220 806Z", c, stroke=dk, sw=6, join="round") + path("M2106 796C2086 766 2070 756 2054 754C2064 778 2084 796 2104 804ZM2224 790C2244 766 2260 758 2274 756C2266 776 2248 790 2226 798Z", "#f0d4c4")
    out += path("M2108 800C2112 768 2140 756 2166 758C2194 758 2216 772 2220 800C2220 822 2212 836 2208 850C2204 872 2202 888 2194 900C2182 910 2164 908 2154 898C2144 882 2138 862 2126 846C2114 832 2106 818 2108 800Z", c, stroke=dk, sw=6, join="round")
    out += path("M2146 764C2154 792 2160 820 2164 846L2196 844C2196 818 2198 792 2200 768C2182 756 2160 756 2146 764Z", "#7f5636", .6) + path("M2152 866C2158 852 2198 848 2206 860C2204 880 2202 892 2194 900C2182 910 2164 908 2154 898C2150 888 2148 876 2152 866Z", lt)
    out += path("M2154 860C2158 846 2194 844 2200 858C2202 874 2192 886 2180 888C2168 888 2154 878 2154 860Z", "#1a1310") + path("M2164 860C2168 854 2176 854 2180 858", "none", stroke="#8a8078", sw=4, cap="round") + path("M2160 893C2172 899 2186 898 2196 890", "none", stroke=dk, sw=4, cap="round")
    for x in (2130, 2203):
        out += path(f"M{x - 17} 808C{x - 8} 794 {x + 10} 794 {x + 16} 806C{x + 8} 818 {x - 8} 818 {x - 17} 808Z", "#17110d", stroke=lt, sw=5) + circle(x + 3, 802, 3.6, WHITE)
    return out


@ok("Wildlife Conservation - Deer")
def wl_deer(k):
    sky = k.lin([(0, "#9ac4d8"), (.45, "#d6e4e2"), (.62, "#f0e6cc"), (.7, "#d9b47a"), (.8, "#e8cfa0"), (1, "#c49a5a")])
    r = random.Random(8)
    trees = "".join(ellipse(round(r.uniform(6, 294), 1), round(r.uniform(89, 104), 1), round(r.uniform(7, 14), 1), round(r.uniform(5, 10), 1), r.choice(("#e8a82c", "#d9862c", "#f0bc4a", "#c86a28")), .85) for _ in range(62)) + "".join(ellipse(x, y, 9, 11, "#c84a2c", .85) for x, y in ((274, 94), (284, 97), (290, 90)))
    frame(k, "#b03020", sky, trees, path("M0 108C80 102 200 106 300 102V150H0Z", "#dcbd86"), path("M0 122C90 114 200 118 300 112V150H0Z", "#c9a266"), g(buck(), 7 - 1922 * .235, 148 - 1060 * .235, .235), sticker=INK, hole="#c4b08a", edge="#c9c4ac")
    num(k, 114, 277, 5, 47, 62)
    _dept(k, "#5a1f12")


def mallard():
    """A drake mallard dropping in to land, facing left, one wing up and one down; panel art units."""
    dk = "#2a2523"
    out = path("M520 170C530 130 550 92 604 54C612 70 612 104 604 130C600 152 586 176 566 198Z", "#a9a29c", stroke=dk, sw=2, join="round") + "".join(path(f"M{544 - i * 4} {176 - i * 2}L{604 + (i % 2) * 2 - i * 5} {70 + i * 14}", "none", stroke="#6a625c", sw=1.8) for i in range(8)) + path("M522 168C534 148 548 128 568 112C578 134 578 158 564 186Z", "#c4bdb6")
    out += path("M488 196C470 204 440 224 414 262C406 276 404 284 408 288C430 284 458 280 480 266C504 250 520 232 530 214Z", "#8a6a50", stroke=dk, sw=2, join="round") + "".join(path(f"M{500 - i * 3} {214 + i * 5}L{418 + i * 9} {270 + i * 2}", "none", stroke="#4a3628", sw=1.8) for i in range(8)) + path("M500 214C486 222 476 232 468 246L484 252C500 244 512 232 520 218Z", "#3a5ab0", stroke=WHITE, sw=2)
    out += path("M490 172C520 160 556 172 584 200C602 216 612 224 620 226C614 238 600 246 580 244C546 246 508 236 490 212Z", "#d9d4cd", stroke=dk, sw=2, join="round") + path("M580 208C598 216 612 220 622 222C616 238 600 248 578 246C582 234 584 220 580 208Z", "#1f1c1c") + path("M596 214L624 212L618 224Z", "#f0ece6", stroke=dk, sw=1.2)
    out += path("M470 186C476 170 494 162 508 172C520 184 522 206 510 220C494 226 476 214 470 202Z", "#6a2a24", stroke=dk, sw=2, join="round") + path("M462 186C466 194 474 200 480 200L486 172C478 168 470 168 466 172Z", WHITE)
    out += path("M440 178C442 164 456 158 468 164C478 170 480 180 474 190C464 194 450 192 440 186Z", "#1f6a44", stroke=dk, sw=2, join="round") + path("M441 178L424 187C424 192 430 193 442 190Z", "#d9b03a", stroke=dk, sw=1.6, join="round") + circle(454, 174, 2.6, dk)
    return out + path("M556 244L562 262L548 272L574 276L570 258L566 244ZM582 242L592 252L588 266L610 256L600 246L590 240Z", "#ee7a24", stroke="#8a3a10", sw=1.6, join="round")


@ok("Wildlife Conservation - Mallard")
def wl_mallard(k):
    sky = k.lin([(0, "#e8807a"), (.3, "#f2a878"), (.6, "#f7cf7a"), (.72, "#f4d88a"), (.76, "#c89a5a"), (.78, "#4a90b8"), (1, "#2a6a9a")])
    r = random.Random(6)
    reeds = "".join(path(f"M{x:.0f} 112l{r.uniform(-1, 1):.1f} -{r.uniform(5, 15):.0f}", "none", stroke="#8a5a2c", sw=.8) for x in [r.uniform(8, 292) for _ in range(110)])
    water = "".join(path(f"M{r.uniform(4, 270):.0f} {r.uniform(114, 141):.0f}h{r.uniform(10, 30):.0f}", "none", stroke=r.choice(("#8ac0dc", "#1f5a8a")), sw=.8, opacity=.7) for _ in range(60))
    frame(k, "#6a141c", sky, reeds, water, sticker=INK, hole="#c49a6a", edge="#d9ac8a")
    num(k, 21, 186, 5, 46, 63)
    k.over(_art(g(mallard(), 6, -14)))
    _dept(k, "#1f3a4c", x=142)


def bobwhite():
    """A bobwhite quail in flight, head right, wings spread; panel art units."""
    dk, gr = "#2a2320", "#a4a09e"
    out = path("M62 128C44 112 22 88 14 44C22 36 34 38 46 46C66 58 84 78 92 110Z", gr, stroke=dk, sw=2, join="round") + "".join(path(f"M{66 + i * 3} {122 - i * 2}L{18 + i * 8} {48 + i * 1.4:.0f}", "none", stroke="#5a5552", sw=1.8) for i in range(8)) + path("M62 118C58 100 66 84 78 80C88 92 92 104 92 114Z", "#b5653c")
    out += path("M106 160C122 150 140 146 154 150C164 170 166 194 160 218C142 214 124 200 110 184Z", gr, stroke=dk, sw=2, join="round") + "".join(path(f"M{112 + i * 4} {166 - i * 1.5:.0f}L{134 + i * 5} {206 - i * 6}", "none", stroke="#5a5552", sw=1.8) for i in range(7)) + path("M106 160C120 148 136 146 148 148C140 160 126 168 112 170Z", "#b5653c")
    out += path("M54 154C40 164 26 170 12 182C22 194 44 198 64 186Z", "#8f8a88", stroke=dk, sw=2, join="round") + path("M20 182L50 168M30 188L58 176", "none", stroke="#5a5552", sw=1.6)
    out += path("M108 104C122 104 132 116 132 132C130 152 116 172 92 184C74 192 56 188 50 174C46 156 58 134 78 120Z", "#efe6da", stroke=dk, sw=2, join="round") + path("M108 104C90 110 66 126 54 150C66 146 86 138 104 126Z", "#9a5a3a")
    out += "".join(path(f"M{x} {y}l5 5l5 -5", "none", stroke=dk, sw=2) for x, y in ((66, 152), (80, 146), (94, 140), (108, 136), (62, 166), (76, 162), (90, 156), (104, 152), (70, 178), (84, 172), (98, 166)))
    out += path("M104 112C104 100 114 94 126 96C138 98 146 106 146 114C142 126 130 134 118 132C108 128 104 120 104 112Z", "#f7f2ea", stroke=dk, sw=2, join="round") + path("M106 108C108 98 118 94 128 96C134 98 138 102 140 105C130 102 118 102 106 108Z", dk) + path("M108 118C118 110 132 110 144 113L143 117C132 116 122 118 114 126Z", dk) + path("M110 128C118 136 130 134 138 124C132 126 122 126 116 122Z", dk)
    return out + path("M144 111L158 118C156 124 150 125 143 122Z", "#4a3a34", stroke=dk, sw=1.4) + circle(131, 113.6, 2.2, dk) + circle(131.8, 113, .8, WHITE)


@ok("Wildlife Conservation - Quail")
def wl_quail(k):
    sky = k.lin([(0, "#f2a868"), (.35, "#f7cfa0"), (.7, "#fbf0e0"), (1, "#fbf0e0")])
    streaks = "".join(path(f"M{x} {y}C{x + 40} {y - 10} {x + 80} {y - 12} {x + 130} {y - 24}C{x + 90} {y - 4} {x + 50} {y} {x} {y}Z", "#fdf4ea", .6) for x, y in ((90, 60), (150, 74), (190, 50), (60, 84), (20, 44), (210, 84)))
    hill = path("M0 114C40 106 90 112 130 118C180 108 240 104 300 114V150H0Z", "#9aa070") + path("M0 124C50 114 110 122 160 124C210 116 260 118 300 124V150H0Z", "#7c8450")
    frame(k, "#6a3a14", sky, streaks, hill, sticker=INK, hole="#c4a884", edge="#d9bfa0")
    far = path("M0 206L10 210L12 200L18 208L26 212L16 218L8 224L6 214ZM62 206L78 214L84 206L98 208L104 216L92 220L88 232L78 230L74 220Z", "#5a3f24")
    num(k, 108, 279, 5, 48, 62)
    k.over(_art(far + bobwhite()))
    _dept(k, "#4a4a1c")


def striper():
    """A striped bass leaping up to the right, mouth open, tail curled beneath; panel art units."""
    dk, sil = "#2f343a", "#d4d8da"
    out = path("M100 214C120 216 150 208 184 196C176 212 172 226 174 240C172 258 164 270 156 280C140 262 118 246 96 238Z", "#8f979c", stroke=dk, sw=2, join="round") + path("M112 224L176 206M112 230L168 232M110 234L158 264", "none", stroke=dk, sw=1.2)
    out += path("M16 128C8 112 4 100 6 86C16 86 30 92 42 100ZM34 104C34 88 40 78 50 72C62 76 74 82 82 86Z", "#8a9298", stroke=dk, sw=2, join="round") + path("M10 92L22 120M20 92L30 110M44 80L48 98M58 80L62 90", "none", stroke=dk, sw=1.2) + path("M70 178L98 196L104 170Z", "#a9b0b4", stroke=dk, sw=1.6, join="round")
    out += path("M168 100L196 82C190 72 180 68 166 70C132 68 88 72 54 92C22 112 6 148 12 178C20 212 58 240 104 246L118 220C100 206 92 190 98 174C108 154 140 142 164 128C172 120 180 112 186 104Z", sil, stroke=dk, sw=2.4, join="round")
    out += path("M166 70C132 68 88 72 54 92C22 112 6 148 12 178C18 206 46 230 82 240C54 222 36 200 34 176C32 146 52 118 86 102C112 90 140 82 170 80Z", "#5a6a5c")
    out += "".join(path(f"M{138 - i * 4} {90 + i * 7}C{104 - i * 3} {92 + i * 8} {60 + i * 5} {112 + i * 8} {42 + i * 9} {150 + i * 4}C{38 + i * 9} {180 + i} {56 + i * 9} {210 - i * 2} {84 + i * 5} {232 - i * 3}", "none", stroke=dk, sw=2.2, opacity=.85) for i in range(5))
    out += path("M134 76C122 92 122 116 138 138", "none", stroke=dk, sw=2.4) + path("M140 84C152 78 168 78 180 82L168 100L184 106C172 118 156 126 142 130C132 112 132 96 140 84Z", "#b9c0b4", .8) + circle(150, 90, 7, "#e8d27a", stroke=dk, sw=2) + circle(150, 90, 3.6, dk)
    return out + path("M168 100L196 82L187 104Z", "#8a4a44", stroke=dk, sw=2, join="round")


def minnow(c="#c9b48a"):
    return path("M0 10C14 -2 36 -2 52 8C60 4 66 2 72 0C68 8 68 14 74 22C66 20 58 16 52 13C36 22 14 20 0 10Z", c, stroke="#4a3f2c", sw=1.4, join="round") + path("M6 10C22 6 38 6 54 10", "none", stroke="#f0e2b4", sw=2.4) + circle(9, 8.4, 2, "#17120c")


@ok("Wildlife Conservation - Striper")
def wl_striper(k):
    bg = k.lin([(0, "#4ab0e0"), (.3, "#1f8acc"), (1, "#0f62a8")])
    waves = "".join(path(f"M0 {y}C60 {y - 6} 110 {y + 7} 170 {y}C220 {y - 6} 260 {y + 5} 300 {y - 2}", "none", stroke="#a4dcf4", sw=1.2, opacity=.6) for y in (15, 22, 29, 38)) + path("M170 30L110 150H160L215 30ZM250 40L205 150H240L280 40Z", WHITE, .1)
    frame(k, WHITE, bg, waves, sticker=INK, hole="#4a94c8", edge="#6aacd8")
    num(k, 114, 279, 5, 48, 62)
    k.over(_art(striper() + g(minnow(), 550, 58, .9) + g(minnow("#8a9a9c"), 440, 248, .74) + g(minnow("#d9a45a"), 504, 234, 1.25) + g(minnow("#8a9a9c"), 560, 272, .6)), "")
    _dept(k, WHITE)


def horned_lizard():
    """A Texas horned lizard propped on its forelegs, looking right; panel art units."""
    dk, c, lt = "#4a3826", "#c9b48a", "#f0e4bc"
    out = path("M54 196C30 208 10 226 -2 252C14 246 36 238 60 232Z", c, stroke=dk, sw=2, join="round") + path("M62 236C50 250 52 262 66 270L76 288L88 292L84 282L98 288L86 270L94 246Z", c, stroke=dk, sw=2, join="round")
    out += path("M138 214C152 226 160 236 170 246L188 248L206 244L200 254L184 260L168 258C152 250 138 240 126 230Z", c, stroke=dk, sw=2, join="round")
    out += path("M44 208C62 186 100 168 134 162C150 162 160 170 160 184C158 202 142 220 116 230C90 240 58 244 42 236C34 228 36 216 44 208Z", c, stroke=dk, sw=2.2, join="round") + path("M48 238C80 242 118 230 144 212C152 204 158 196 160 184C164 198 156 216 140 226C114 240 74 248 48 238Z", "#ecdc9a")
    out += "".join(f'<g transform="translate({x} {y}) rotate(-22)">' + path("M0 0C2 -7 7 -9 9 -4C11 -9 17 -8 18 -1C14 3 11 2 9 -1C7 3 3 4 0 0Z", "#5a4430") + path("M1 3C4 6 7 5 9 2C11 5 15 5 18 2", "none", stroke=lt, sw=2.2) + "</g>" for x, y in ((54, 212), (78, 199), (102, 188), (126, 178), (72, 224), (98, 212), (122, 200)))
    out += "".join(circle(x, y, 1.5, "#8a6a48") for x, y in ((66, 206), (90, 194), (114, 184), (64, 220), (88, 210), (112, 198), (136, 188), (92, 224), (116, 214), (138, 202), (56, 228)))
    out += "".join(path(f"M{x} {y}l-3 -10l8 6Z", lt, stroke=dk, sw=1) for x, y in ((46, 206), (58, 196), (72, 187), (87, 179), (103, 172), (120, 165), (38, 218))) + "".join(path(f"M{x} {y}l-5 7l9 -4Z", lt, stroke=dk, sw=1) for x, y in ((56, 240), (76, 240), (96, 236), (116, 229)))
    out += path("M134 164C138 152 150 146 164 148C178 146 192 152 200 162C202 170 196 176 184 178C172 188 154 190 142 182C134 178 132 172 134 164Z", c, stroke=dk, sw=2.2, join="round") + path("M146 184C158 190 174 186 184 178L198 172C190 170 170 172 152 176Z", lt)
    return out + path("M140 158L126 146L148 150ZM150 151L142 134L160 147ZM162 148L160 134L172 148Z", lt, stroke=dk, sw=1.6, join="round") + ellipse(176, 160, 4.4, 4, dk) + circle(177.4, 158.8, 1.2, WHITE) + circle(196, 164, 1.3, dk) + path("M184 172C190 172 196 170 199 167", "none", stroke=dk, sw=1.6)


def pricklypear(cx, base, s, blooms, seed=0):
    """A clump of prickly pear pads with yellow flowers, in plate units."""
    r = random.Random(seed)
    out = ""
    for dx, dy, rx, ry, a in ((-15, -16, 11, 15, -12), (13, -14, 11, 14, 14), (0, -30, 12, 16, 4), (-4, -10, 13, 13, 0), (20, -30, 9, 12, 24)):
        x, y = cx + dx * s, base + dy * s
        out += f'<g transform="translate({x:.1f} {y:.1f}) rotate({a})">' + ellipse(0, 0, rx * s, ry * s, "#3a7a44") + ellipse(-1.6 * s, -1.4 * s, rx * s * .82, ry * s * .82, "#5a9a58") + "".join(circle(round(u * rx * s * .55, 1), round(v * ry * s * .6, 1), .6, "#e8e4b0") for u in (-1, 0, 1) for v in (-1, -.3, .4, 1)) + "</g>"
    for _ in range(blooms):
        x, y = cx + r.uniform(-24, 22) * s, base + r.uniform(-24, 4) * s
        out += "".join(circle(round(x + 2.1 * s * math.cos(a), 1), round(y + 2.1 * s * math.sin(a), 1), round(1.6 * s, 1), "#f7d81c") for a in (0, 1.26, 2.5, 3.8, 5.0)) + circle(round(x, 1), round(y, 1), round(1.3 * s, 1), "#d99a1c")
    return out


@ok("Wildlife Conservation - Texas Horned Lizard")
def wl_lizard(k):
    sky = k.lin([(0, "#5f8198"), (.4, "#9ab0b4"), (.62, "#e0dcb4"), (1, "#e0dcb4")])
    r = random.Random(12)
    grass = "".join(path(f"M{x:.0f} 116Q{x + r.uniform(-3, 3):.0f} {100:.0f} {x + r.uniform(-7, 7):.0f} {116 - r.uniform(24, 48):.0f}", "none", stroke=r.choice(("#e0cc7a", "#c9b05a", "#f0e2a8", "#a8a05a")), sw=.9) for x in [r.uniform(96, 292) for _ in range(150)])
    dirt = path("M0 92C30 84 64 86 100 98C140 106 200 110 300 108V150H0Z", "#a8643c") + path("M0 104C40 96 84 100 120 112C180 120 240 118 300 118V150H0Z", "#c4824e") + path("M0 128C80 118 180 130 300 126V150H0Z", "#9a5a34")
    frame(k, "#f7cf1c", sky, grass, dirt, pricklypear(38, 88, 1.42, 13, 3), pricklypear(272, 144, 1.05, 14, 5), sticker=INK, hole="#a49a7a", edge="#a9b4b0")
    num(k, 116, 280, 5, 47, 62)
    k.over(_art(g(horned_lizard(), 6, 2)))
    _dept(k, INK)


def rainbow():
    """A rainbow trout leaping, head to the upper left, body curling down to the right; panel art units."""
    dk, gn, pk = "#1c2414", "#93a64a", "#d8449a"
    out = path("M548 246C552 262 548 280 540 290C556 282 566 272 574 262C582 270 590 272 602 270C598 256 594 246 592 234Z", "#8fc0cc", stroke=dk, sw=2, join="round") + path("M556 252L546 284M572 250L570 264M582 246L598 266", "none", stroke=dk, sw=1.2)
    out += path("M516 92C536 84 566 88 590 104L598 134L566 118Z", "#6fb0c4", stroke=dk, sw=2, join="round") + path("M536 92L548 108M556 94L566 116M576 102L582 124", "none", stroke=dk, sw=1.3) + path("M468 146C458 156 458 170 466 182C476 176 484 166 486 154ZM528 178C520 188 520 202 530 214C538 206 542 196 542 186Z", "#b9c0a0", stroke=dk, sw=2, join="round")
    out += path("M390 88C402 74 426 70 456 74C500 78 548 92 578 126C600 154 606 196 598 236C592 244 562 252 546 248C552 224 546 200 526 180C500 158 466 150 432 136C424 134 416 130 412 126L424 116L398 104Z", "#f0f0e0", stroke=dk, sw=2.4, join="round")
    out += path("M390 88C402 74 426 70 456 74C500 78 548 92 578 126C600 154 606 196 598 236L584 240C586 206 576 170 548 146C520 124 480 112 440 104L398 100Z", gn) + path("M392 87C404 75 428 71 456 74C500 78 548 92 578 126C592 144 600 168 601 192C590 160 566 130 530 114C496 98 440 86 392 90Z", "#55702a")
    out += path("M436 108C480 114 520 126 548 150C570 170 580 200 580 232L568 236C566 206 554 180 534 162C508 142 470 130 434 122Z", pk) + "".join(circle(round(x, 1), round(y, 1), 2, dk) for x, y in ((470, 84), (484, 90), (498, 90), (512, 98), (526, 100), (538, 110), (552, 114), (562, 126), (574, 136), (584, 152), (590, 170), (594, 188), (596, 206), (504, 104), (522, 112), (540, 124), (556, 138), (568, 152), (578, 172), (584, 192), (456, 84), (444, 80), (588, 216), (560, 150)))
    out += path("M440 78C430 92 430 114 442 132", "none", stroke=dk, sw=2.2) + path("M426 104C432 98 438 100 438 108C436 118 430 122 424 118Z", pk) + circle(418, 90, 6.4, "#e8c83a", stroke=dk, sw=1.8) + circle(418, 90, 3.2, dk)
    return out + path("M390 90L400 102L424 116L412 126C402 122 394 112 388 98Z", "#c9ccb0", stroke=dk, sw=2, join="round") + path("M394 94C404 100 414 108 422 114", "none", stroke="#8a2a3a", sw=2.4)


@ok("Wildlife Conservation - Trout")
def wl_trout(k):
    r = random.Random(4)
    cl = _cloud(14, 40, 120, 62) + _cloud(96, 48, 120, 58) + _cloud(186, 26, 120, 76)
    trees = "".join(path(f"M{x:.0f} 112L{x - w:.0f} 112L{x - w * .5:.0f} {112 - h:.0f}L{x + 0:.0f} 112Z", r.choice(("#9aac5a", "#7f944a", "#b0bc72"))) for x, w, h in [(r.uniform(8, 300), r.uniform(8, 16), r.uniform(12, 26)) for _ in range(70)]) + "".join(ellipse(x, 108, rx, 6, c) for x, rx, c in ((60, 40, "#8a9a50"), (150, 50, "#a9a48c"), (250, 60, "#9aa27a")))
    water = rect(0, 111, 300, 40, "#4ab4e0") + "".join(path(f"M{r.uniform(4, 250):.0f} {r.uniform(114, 140):.0f}h{r.uniform(10, 34):.0f}", "none", stroke="#a4e0f4", sw=1, opacity=.8) for _ in range(30))
    splash = "".join(path(f"M{262 + 26 * math.cos(a):.0f} {138 + 12 * math.sin(a):.0f}l{8 * math.cos(a):.1f} {8 * math.sin(a) - 3:.1f}", "none", stroke=WHITE, sw=2.2, cap="round") for a in [math.pi + i * .32 for i in range(11)]) + ellipse(262, 141, 34, 7, WHITE, .9)
    frame(k, "#1f7ab0", "#5ac0ea", cl, trees, water, splash, sticker=INK, hole="#5a9ab8", edge="#8ac8e4")
    num(k, 16, 186, 5, 47, 62)
    k.over(_art(rainbow()))
    _dept(k, "#1f6a9a", x=150)


def tom():
    """A wild turkey standing tall, head to the right; panel art units."""
    dk, c = "#14161a", "#262c30"
    out = path("M36 196C20 214 6 234 2 262C16 268 34 262 48 248L70 226Z", "#6a4226", stroke=dk, sw=2, join="round") + "".join(path(f"M{52 + i * 3} {214 + i * 3}L{8 + i * 9} {252 + i * 2}", "none", stroke="#c89a62", sw=2.4) for i in range(5))
    out += path("M78 224L74 250L82 292M96 226L98 254L92 296M82 292L70 296M82 292L90 298M92 296L104 298", "none", stroke="#8a5a50", sw=4.4, cap="round", join="round")
    out += path("M112 86C118 96 126 108 128 122C142 146 142 180 130 206C118 226 92 236 66 232C44 228 28 212 30 190C34 156 60 128 88 114C98 106 106 98 112 86Z", c, stroke=dk, sw=2.2, join="round") + path("M34 188C42 162 62 142 86 132C98 150 96 180 80 202C64 214 44 208 34 188Z", "#4a3a2c", stroke=dk, sw=1.6)
    out += "".join(path(f"M{x} {y}q8 7 16 0", "none", stroke=col, sw=2) for x, y, col in ((100, 116, "#3f7a68"), (96, 130, "#4a8a78"), (112, 132, "#3f7a68"), (104, 146, "#5a7a9a"), (118, 150, "#3f7a68"), (106, 164, "#4a8a78"), (116, 180, "#5a7a9a"), (100, 184, "#3f7a68"), (96, 202, "#4a8a78"), (110, 200, "#3f7a68"), (44, 180, "#8a6a48"), (58, 166, "#8a6a48"), (60, 184, "#8a6a48"), (74, 172, "#8a6a48"), (72, 152, "#8a6a48")))
    out += path("M130 150L142 190L134 236L126 200Z", "#0d0e10") + path("M108 92C112 80 116 70 122 62L140 72C136 84 132 100 128 120C120 114 112 104 108 92Z", "#c8282e", stroke=dk, sw=1.6, join="round") + path("M114 92L126 102M118 82L130 90", "none", stroke="#8a141c", sw=1.8)
    return out + path("M120 66C118 54 128 46 140 50C148 54 150 62 146 70C140 78 128 78 120 66Z", "#7f9cc4", stroke=dk, sw=1.6, join="round") + path("M146 60L158 66L146 70Z", "#d9b46a", stroke=dk, sw=1.2, join="round") + path("M142 66C148 74 148 86 144 92C140 86 138 76 138 70Z", "#d8303a") + circle(138, 60, 2.6, dk) + path("M132 50C140 48 150 52 152 60", "none", stroke="#d8303a", sw=3.4, cap="round")


@ok("Wildlife Conservation - Turkey")
def wl_turkey(k):
    sky = k.lin([(0, "#8ea8c4"), (.4, "#c4ccd4"), (.62, "#b9bfa8"), (.72, "#7f8a5c"), (1, "#5f6c40")])
    r = random.Random(7)
    blur = "".join(ellipse(x, y, rx, ry, c, .55) for x, y, rx, ry, c in ((22, 60, 30, 44, "#6f8468"), (50, 88, 30, 26, "#7a8c66"), (276, 74, 28, 34, "#8a9a82"), (246, 96, 34, 18, "#8f9c7a"), (150, 104, 80, 10, "#8f9a70")))
    weed = "".join(path(f"M{x:.0f} 143l{r.uniform(-4, 4):.0f} -{r.uniform(8, 22):.0f}m-2 4l3 2l2 -4", "none", stroke="#c9b86a", sw=.7) for x in [r.uniform(50, 80) for _ in range(12)] + [r.uniform(240, 291) for _ in range(26)])
    frame(k, "#1f3a70", sky, blur, weed, sticker=INK, hole="#94a094", edge="#a4b0b0")
    num(k, 78, 288, 6, 47, 62)
    k.over(_art(tom()))
    _dept(k, "#3f4418")


# ------------------------------------------------------------- state parks

def _parkhead(k, x0, x1, y, ink, tree, trunk="#8a5a2c", n=1.0):
    """OKLAHOMA with a pine tree standing in for its first A."""
    s = round((x1 - x0) / WORD_W, 4)
    k.over(g(path(WORDMARK.replace(_a(349), ""), ink, stroke=ink, sw=4, join="round"), x0, y, s))
    cx, base, h = x0 + 349 * s, y + 122 * s, 150 * s * n
    t = rect(cx - .9, base - 3, 1.8, 4.6, trunk)
    for i in range(5):
        yy, w = base - 3 - h * (.0 + i * .17), h * (.36 - i * .055)
        t += path(f"M{cx - w:.1f} {yy:.1f}L{cx - w * .3:.1f} {yy - h * .24:.1f}H{cx + w * .3:.1f}L{cx + w:.1f} {yy:.1f}L{cx + w * .45:.1f} {yy - 1.2:.1f}L{cx:.1f} {yy + .8:.1f}L{cx - w * .45:.1f} {yy - 1.2:.1f}Z", tree)
    k.over(t + path(f"M{cx - h * .1:.1f} {base - 2 - h * .82:.1f}L{cx:.1f} {base - 4 - h:.1f}L{cx + h * .1:.1f} {base - 2 - h * .82:.1f}Z", tree))


@ok("State Parks Supporter - Golf")
def park_golf(k):
    bg = k.rad([(0, "#f6fbfd"), (.5, "#d4ecf6"), (1, "#8cc6e2")])
    cup = k.lin([(0, "#2a7eae"), (.55, "#8ac4de"), (1, "#f2fafd")], .2, 0, .8, 1)
    dim = ""
    for row in range(-1, 7):
        for col in range(-1, 12):
            x, y = col * 28 + (row % 2) * 14, row * 25 + 4
            d = min(1, math.hypot((x - 150) / 150, (y - 72) / 88))
            dim += ellipse(round(x, 1), y, 12.4, 11, cup, round(.06 + .62 * d * d, 2))
    panel(k, bg, dim, edge="#8ab8d0", box=(6, 7, 294, 143))
    holes(k, "#8ab4cc")
    _parkhead(k, 79, 220, 15.4, INK, "#7ab82c", "#7ab82c")
    stickers(k)
    num(k, 52, 247, 6, 50, 63)
    k.over(span(72, 226, 137, "Parks, Resorts & Golf", 14, "#1f4a5c", OLDSERIF, "500", small=.82))


@ok("State Parks Supporter - Pavilion")
def park_pavilion(k):
    sky = "#c4d2ea"
    far = "".join(pine(x, 96, h, c) for x, h, c in [(120 + i * 11, 58 + (i * 13) % 22, "#8fae96") for i in range(16)] + [(114 + i * 13, 44 + (i * 11) % 18, "#6f967c") for i in range(15)])
    hill = path("M100 40L130 22L170 38L210 18L250 36L300 22V110H100Z", "#a9c0ac")
    land = path("M90 88H300V120H90Z", "#a9c4a4") + path("M150 104C200 100 250 108 300 104V120H150Z", "#c4d8b8") + path("M0 112C60 104 130 112 200 122C230 128 260 140 300 150H0Z", "#0f6a34") + path("M96 112C140 108 190 116 214 124L250 150H140C150 136 120 122 96 112Z", "#0d1410")
    fall = path("M150 106C200 104 250 112 300 118V150H234C224 138 204 124 150 112Z", "#0d1410") + path("M190 112C230 112 266 118 300 124V150H244C234 138 214 124 190 112Z", "#eaf2fa")
    for i, c_ in enumerate(("#6a94cc", "#a9c4e8", "#4a7ab8", "#8ab0dc", "#6a94cc", "#a9c4e8", "#4a7ab8", "#8ab0dc")):
        x, y = 208 + i * 11.4, 116 + i * 1.3
        fall += path(f"M{x:.1f} {y:.1f}C{x + 9:.1f} {y + 3:.1f} {x + 13:.1f} {y + 12:.1f} {x + 14:.1f} {y + 22:.1f}", "none", stroke=c_, sw=2.2, cap="round")
    near = "".join(pine(x, b, h, "#0f5a30") for x, b, h in ((20, 74, 62), (52, 70, 60), (76, 90, 80), (96, 106, 80), (112, 112, 60), (4, 80, 66)))
    log, dk = "#c99a5a", "#17120c"
    roof = path("M62 40L118 74L112 80L62 50L8 72L4 66Z", log, stroke=dk, sw=1.6, join="round") + path("M22 66H104L98 72H20ZM56 44L62 66L68 44M40 56L48 66M84 56L76 66", log, stroke=dk, sw=1.4, join="round") + path("M16 74H30L32 92H18ZM86 74H98L96 96H84Z", log, stroke=dk, sw=1.4) + rect(8, 72, 86, 32, "#17201a", opacity=.55) + path("M16 74H30L32 92H18ZM86 74H98L96 96H84Z", log, stroke=dk, sw=1.4)

    def stones(x, y, w, h, seed):
        r = random.Random(seed)
        out = rect(x, y, w, h, "#3a3f44")
        yy = y
        while yy < y + h - 1:
            xx = x + r.uniform(0, 2)
            while xx < x + w - 2:
                ww = min(r.uniform(5, 10), x + w - xx - .6)
                out += rect(round(xx, 1), round(yy + .5, 1), round(ww, 1), 3.9, r.choice(("#9aa0a4", "#c4c8ca", "#7f868c")), .8)
                xx += ww + .9
            yy += 4.8
        return out
    dark = path("M8 70L62 46L112 76L96 98H16Z", "#10150f") + path("M-2 58L50 32L64 40L4 68L-2 70Z", "#8a8f94", stroke=dk, sw=1.2) + path("M0 62L54 35M2 66L58 38M14 51L22 60M28 44L36 53M42 37L50 46", "none", stroke="#4a4f54", sw=.8)
    base = stones(38, 80, 26, 26, 1) + stones(46, 74, 10, 8, 4) + stones(8, 92, 36, 26, 2) + stones(76, 96, 30, 26, 3)
    panel(k, sky, hill, far, land, fall, near, dark, roof, base, edge="#17201a", box=(7, 7.6, 293, 142.4), sw=1.6)
    holes(k, "#6a8a74")
    _parkhead(k, 90, 208, 16.6, INK, "#1f8a4a")
    stickers(k)
    stack(k, 132, "OP", 48, 60, 13, INK, 3.4, .24)
    num(k, 168, 266, 3, 48, 60)
    k.over(span(114, 194, 138.4, "State Parks", 13.4, "#f4ecd4", OLDSERIF, "500", small=.8))


def motorhome():
    """A motor home from its front corner in black and white line; 116 wide, 82 tall."""
    dk = "#111113"
    out = path("M0 20L54 6L98 10L110 34L114 66L104 72L56 74L0 66Z", "#fbfaf2", stroke=dk, sw=2.4, join="round") + path("M56 74L50 34L54 6", "none", stroke=dk, sw=2)
    out += path("M58 14H94L102 36L56 38Z", dk) + path("M61 17H76L77 35L59 36ZM80 17H92L98 34L81 35Z", "#dfe3dc") + path("M64 34L73 18M84 33L90 20", "none", stroke=dk, sw=1)
    out += path("M4 24L18 21V38L4 38.6ZM22 20L46 15L45 36L22 38Z", dk) + path("M6 26L16 23.6V36H6ZM24 22L43 18L42.4 34L24 36Z", "#dfe3dc") + path("M0 46L50 47M0 51L51 53M0 57L52 60", "none", stroke=dk, sw=1.9)
    out += path("M58 44H110M60 50H112M62 56H112", "none", stroke=dk, sw=1.7) + rect(62, 52, 9, 6, "#fbfaf2", stroke=dk, sw=1.3) + rect(98, 51, 9, 6, "#fbfaf2", stroke=dk, sw=1.3) + path("M57 64H114L112 70H58Z", dk) + path("M60 8L92 11L94 6L62 3Z", dk) + path("M56 6L52 -8M98 10L100 -6", "none", stroke=dk, sw=1.4)
    for x, y, r_ in ((42, 70, 11), (8, 64, 9)):
        out += ellipse(x, y, r_ * .74, r_, dk) + ellipse(x, y, r_ * .4, r_ * .56, "#fbfaf2") + ellipse(x, y, r_ * .16, r_ * .24, dk)
    return out


@ok("State Parks Supporter - RV")
def park_rv(k):
    bg = k.lin([(0, "#e6e6c8"), (.5, "#dadab8"), (1, "#a9ab84")])
    c = "#c4c69c"
    rays = "".join(path(f"M44 74L{44 + 330 * math.cos(math.radians(a)):.0f} {74 + 330 * math.sin(math.radians(a)):.0f}L{44 + 330 * math.cos(math.radians(a + 5)):.0f} {74 + 330 * math.sin(math.radians(a + 5)):.0f}Z", "#f2f1d8", .5) for a in range(-80, 0, 13))
    mts = path("M90 90L140 60L170 74L210 50L250 72L300 56V110H90Z", c) + path("M140 60L150 76L160 70L170 74M210 50L220 68L234 64L250 72", "none", stroke="#a4a67c", sw=1.2) + path("M100 104C160 92 230 100 300 94V118H100Z", "#b4b68c")
    grass = "".join(path(f"M{x} 143Q{x + 4} {128 - (x * 7) % 14} {x + 12} {118 - (x * 5) % 12}", "none", stroke="#8a8c62", sw=1.3) for x in list(range(8, 60, 5)) + list(range(196, 290, 9)))
    frame(k, INK, bg, rays, mts, grass, sticker=INK, hole="#a4a684", edge="#8f916a", x0=-900, x1=-800)
    _parkhead(k, 92, 209, 18, INK, "#6fa88a")
    k.add(g(motorhome(), 7, 51, .98))
    num(k, 153, 282, 4, 55, 62)
    k.over(span(122, 190, 137, "State Parks", 14, "#f7f0c4", OLDSERIF, "500", small=.8))


@ok("Urban Forestry and Beautification")
def trees(k):
    sky = k.lin([(0, "#8ad0dc"), (.4, "#c4e8d4"), (.62, "#d9e8a4"), (.75, "#5aa85a"), (1, "#1f7a4a")])
    r = random.Random(21)

    def crown(cx, cy, rx, ry, n, cols, s):
        out = ""
        for _ in range(n):
            a, d = r.uniform(0, 6.283), r.random() ** .6
            out += ellipse(round(cx + rx * d * math.cos(a), 1), round(cy + ry * d * math.sin(a), 1), round(r.uniform(s * .6, s), 1), round(r.uniform(s * .4, s * .7), 1), r.choice(cols), .9)
        return out
    tr = path("M38 118C42 100 40 86 34 70L40 74L46 90L52 70L56 74C50 90 50 104 58 120Z", "#7a5a48") + path("M44 92L24 72M50 88L66 70", "none", stroke="#7a5a48", sw=2) + crown(66, 30, 56, 24, 210, ("#3fa85a", "#5ac07a", "#2f8a4a", "#7ad09a"), 4.4) + crown(38, 62, 34, 32, 270, ("#e0608a", "#c8406e", "#f0a0b8", "#d8507c"), 3.6)
    tr += crown(268, 40, 40, 36, 230, ("#4ab8a4", "#6fd0bc", "#2f9a88", "#8ae0cc"), 4) + path("M262 124C264 112 262 106 256 98M270 124C270 112 276 104 282 96", "none", stroke="#6a4a5a", sw=2.4) + crown(250, 106, 40, 18, 170, ("#d86aa8", "#e8a0c8", "#c04a8c", "#f0c0dc"), 3)
    frame(k, INK, sky, path("M0 118C70 110 180 116 300 112V150H0Z", "#3a9a5a"), tr, hole="#8ac4b0", edge="#a4d0c0")
    num(k, 107, 242, 4, 50, 62)
    stack(k, 259, "LE", 52, 62, 15, INK, 2.6, .24)
    tag(k, "Trees Make a Difference", WHITE, 137.4, 14, 68, 228, "'Times New Roman',serif", "500")


# ------------------------------------------------------------- the two zoos

@ok("Oklahoma City Zoo")
def okc_zoo(k):
    b, y = "#1fa8d0", "#f2d41c"
    rays = "".join(path(f"M20 6L{20 + 380 * math.cos(math.radians(a)):.0f} {6 + 380 * math.sin(math.radians(a)):.0f}L{20 + 380 * math.cos(math.radians(a + 3)):.0f} {6 + 380 * math.sin(math.radians(a + 3)):.0f}Z", y) for a in (2, 13, 23, 33, 44, 56, 70))
    wig = "".join(path(f"M{40 + i * 16} {14 + (i * 29) % 70}q9 -5 18 1t18 0t18 1", "none", stroke="#0f6a9a", sw=2.4, opacity=.75) for i in range(16)) + "".join(path(f"M{60 + i * 19} {94 + (i * 17) % 34}q8 6 16 0t16 0", "none", stroke="#0f6a9a", sw=2.2, opacity=.7) for i in range(12))
    sun = circle(20, 6, 30, "#e8502c") + circle(20, 6, 22, "#f28a1c") + circle(20, 6, 13, "#f7c81c")

    def swirl(x, yy, r_, cols):
        return "".join(circle(x, yy, round(r_ * (1 - i / 5), 1), cols[i % 2]) for i in range(5))
    pk, gn = ("#e03a8a", "#f48ab8"), ("#7ac22c", "#3f8a1c")
    sw = "".join(swirl(*p) for p in ((92, 140, 21, pk), (78, 150, 12, gn), (224, 132, 20, pk), (252, 144, 22, gn), (282, 128, 21, gn), (198, 146, 14, gn), (112, 128, 10, gn), (290, 146, 14, pk)))
    dark = "#111113"
    el = path("M-4 34C6 24 24 24 36 30C48 34 58 44 62 58C64 70 62 80 60 92C58 104 54 112 50 120C46 128 38 132 32 128C28 124 30 118 36 118C40 118 41 121 39 123C44 122 46 114 46 106C44 96 40 92 34 92C34 104 30 118 24 150H-4Z", dark, stroke="#f7f0dc", sw=2, join="round")
    el += "".join(path(d, "none", stroke="#f0e6cc", sw=1.9, cap="round", join="round") for d in (
        "M2 40C10 32 26 32 34 38C40 44 38 56 30 58C22 60 16 54 20 48C24 44 30 48 27 52", "M0 50C6 44 12 44 14 52C16 64 26 68 36 64C44 60 46 48 42 42", "M0 62C6 58 10 62 14 70C20 78 34 76 42 70C50 64 52 56 50 48",
        "M0 74C8 72 12 80 20 84C30 88 44 84 52 74", "M0 86C8 84 14 92 24 92M0 98C8 96 18 102 28 102M0 110C8 108 16 114 24 112M0 122C6 120 14 126 22 124M0 134C6 132 12 138 18 136", "M54 86L46 90M56 94L48 97M54 102L49 104M52 109L48 110M57 64L52 70M58 74L50 82"))
    el += ellipse(50, 60, 3, 2.4, "#f0e6cc") + circle(50, 60, 1.3, dark)
    panel(k, b, wig, rays, sun, sw, rect(98, 121, 98, 24, "#0f3a34"), el, edge="#8ac0d0", box=(7, 7.6, 293, 142.4))
    holes(k, "#3a94b0")
    stickers(k)
    k.over(lab(150, 34, "OKLAHOMA", 26, WHITE, 148, "'Times New Roman',Garamond,serif", "700", stroke=INK, sw=2.6))
    num(k, 85, 281, 6, 47, 62)
    paw = ellipse(0, 2.6, 5, 4.2, "#7ac22c") + "".join(ellipse(x, yy, 2, 2.8, "#7ac22c") for x, yy in ((-6, -1.6), (-2.3, -5.4), (2.3, -5.4), (6, -1.6)))
    k.over(lab(119, 137, "OKC", 14, WHITE, 36, OLDSERIF, "600"), g(paw, 149, 131, 1.1), lab(180, 137, "ZOO", 14, WHITE, 36, OLDSERIF, "600"))


@ok("Tulsa Zoo")
def tulsa_zoo(k):
    r, c, dk, lt = "#d8303a", "#c98a4e", "#5a3318", "#f4e2c4"

    def z(col, line_c):
        return path("M0 0C14 -3 32 -3 46 0L44 10C36 18 28 24 24 30C32 32 42 34 48 42L46 58C30 62 14 62 0 58L2 48C8 40 16 34 20 28C12 26 4 20 0 12Z", col) + circle(12, 11, 5, "none", stroke=line_c, sw=1.4) + circle(34, 47, 6, "none", stroke=line_c, sw=1.4) + circle(34, 47, 2.4, "none", stroke=line_c, sw=1.1) + path("M24 8H40M8 50H22M20 16L34 10", "none", stroke=line_c, sw=1.4)
    neck = path("M182 26C200 14 230 6 300 4V42C260 34 226 38 196 52Z", lt)
    spots = "".join(path(d, "#a8622c") for d in ("M190 24L204 16L212 28L200 36ZM208 14L230 9L234 22L218 27ZM234 8L258 6L260 19L240 22ZM262 5L290 3L290 17L266 19ZM204 38L218 31L226 38L210 45ZM222 28L240 25L246 36L230 37ZM246 24L268 22L272 36L252 36ZM274 21L294 20V38L278 37Z",))
    hd = path("M152 14C156 8 160 9 162 16L170 12C182 14 190 24 188 34C182 44 168 48 158 54C150 60 144 66 136 68C128 68 126 62 128 54C130 40 138 26 152 14Z", c, stroke=dk, sw=1.3, join="round") + path("M129 56C132 48 140 44 148 44C152 50 148 60 138 66C130 68 127 62 129 56Z", lt)
    hd += path("M160 12L158 2M170 12L172 1", "none", stroke=dk, sw=3.4, cap="round") + path("M178 14C186 8 196 8 202 12C196 20 188 24 180 22Z", c, stroke=dk, sw=1.2, join="round") + path("M154 28C158 24 166 25 168 30C164 34 157 34 154 28Z", "#1a120c") + circle(161, 28.4, 1, WHITE) + path("M151 24C156 20 164 20 170 25", "none", stroke=dk, sw=1.4)
    hd += path("M131 60C136 62 142 60 147 55", "none", stroke=dk, sw=1.2) + ellipse(134, 52, 1.2, 1.8, dk) + "".join(path(d, "#a8622c", .8) for d in ("M172 34L180 30L182 38L174 42ZM160 42L168 38L168 46L160 49ZM146 32L150 30L150 37L146 38Z",))
    panel(k, WHITE, neck, spots, hd, edge="#b4b6bc")
    holes(k)
    k.add(g(z("#f8e6cc", WHITE), 125, 62, 1.0, .92))
    k.add(g(z(r, WHITE), 30, 21, .48, .38))
    k.over(span(56, 126, 33.4, "TulsaZoo", 15, r, OLDSERIF, "700", small=.82), lab(92, 41.6, "AND LIVING MUSEUM", 5.8, r, 61, OLDSERIF, "700"))
    split(k, (18, 118), (184, 283), 49, 61)
    k.over(word(76, 119, 147, INK))
    stickers(k, y=121)
