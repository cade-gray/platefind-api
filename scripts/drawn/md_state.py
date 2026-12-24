"""The state's own picture plates: Chesapeake Bay, Agricultural, 1910 Vintage, amateur
radio, disabled veteran, and the generic organizational sheet. See md.py."""

import dies
from kit import OLDSERIF, circle, drawn, g, path, rect, star
from lettering import lab
from md import INK, MD, RED, WHITE, arms, clip, digits, foot, sheet, stack


def md(design):
    return drawn(MD, design)


def holes(k, c="#f4f4f2"):
    k.over("".join(circle(x, y, 3, c, stroke="#8a8a86", sw=.7) for x in (62, 238) for y in (12, 138)))


def script(k, fill, edge, dx=0, dy=0, s=1.0):
    """The state's name in slanted serif letters with a swash capital, edged."""
    for c, w in ((edge, 3.2), (None, 0)):
        k.over(g(path("M101 26C104 17 106 11 108 6.4C110 12 112 18 114 24.6C118 18 122 11 127 5.6C126 13 124 20 124 24C124 26.4 125.6 26.8 127.6 25.4M108 6.4C101 5 92 8 88 15C85 21 88 27 94 26C98 25 99 21 96 19", "none", stroke=c or fill, sw=2 + w, cap="round", join="round")
                 + lab(168.5, 27, "aryland", 27, c or fill, 81, OLDSERIF, "700", style="italic", **({"stroke": c, "sw": w} if c else {})), dx, dy, s))


@md("Chesapeake Bay")
def chesapeake(k):
    k.face = "#8ed4f2"
    k.add(rect(0, 0, 300, 78, k.lin([(0, "#3fa9e0"), (.55, "#9bdcf6"), (1, "#eefaff")])))
    for x, y, s, o in ((40, 24, 1.1, .85), (232, 22, 1.3, .9), (196, 50, 1, .8), (96, 54, 1.1, .8), (278, 54, .9, .85), (140, 40, .8, .5)):
        k.add(g("".join(circle(a, b, r, WHITE) for a, b, r in ((-20, 3, 8), (-9, -3, 11), (5, -5, 12), (18, 1, 9), (28, 4, 6), (-2, 5, 10))), x, y, s, opacity=o))
    # the Bay Bridge, small and pale, running off to the left
    b = "#a88f84"
    k.add(path("M0 62C20 57 50 54 96 60", "none", stroke=b, sw=2.2) + "".join(path(f"M{x} {y}V74M{x + 7} {y}V74M{x} {y + 8}H{x + 7}M{x} {y + 18}H{x + 7}", "none", stroke=b, sw=1.7) for x, y in ((20, 32), (74, 42)))
          + path("M0 48C8 46 16 40 23 32C36 56 58 60 77 42C84 52 92 58 100 60", "none", stroke=b, sw=1.2) + "".join(path(f"M{x} {y}V{59 if x < 60 else 57}", "none", stroke=b, sw=.6) for x, y in ((30, 43), (36, 49), (42, 53), (56, 55), (62, 52), (68, 48), (84, 50))))
    k.add(path("M0 77C24 71 46 80 72 76C98 71 122 79 150 75C178 71 204 80 230 75C256 70 280 78 300 74V150H0Z", k.lin([(0, "#48bfe6"), (.45, "#2ba0d2"), (1, "#1c86b4")])))
    k.add("".join(path(f"M{150 + i * 9} 82L{150 + i * 34 - 9} 142H{150 + i * 34 + 9}Z", WHITE, .13) for i in range(-3, 4)))
    k.add(path("M0 77C24 71 46 80 72 76C98 71 122 79 150 75C178 71 204 80 230 75C256 70 280 78 300 74V80C280 84 256 77 230 82C204 86 178 78 150 82C122 86 98 78 72 83C46 86 24 78 0 83Z", "#c8f0fb", .75))
    k.add(path("M0 138C40 128 80 136 130 139C190 143 240 134 300 137V150H0Z", "#b8a468") + path("M0 144C60 138 120 146 180 146C230 146 270 142 300 144V150H0Z", "#9a8648"))
    grass = "".join(path(f"M{x} 142C{x + dx * .2} {142 - h * .5} {x + dx} {142 - h * .7} {x + dx * 1.3} {142 - h}C{x + dx * 1.1 + 4} {142 - h * .6} {x + 5} {142 - h * .4} {x + 4} 142Z", c) for x, dx, h, c in (
        (246, -10, 24, "#3f8a3a"), (254, -6, 36, "#5aa83f"), (262, 4, 30, "#3f8a3a"), (268, 12, 42, "#6cb84a"), (276, 8, 26, "#3f8a3a"), (282, 14, 36, "#5aa83f")))
    k.add(grass)
    o, dk, bl = "#8a7a48", "#3f3518", "#5a9ac8"
    leg = "".join(path(d, "none", stroke=c, sw=w, cap="round", join="round") for c, w in ((dk, 5.2), ("#6fa6c4", 3.4)) for d in ("M12 122L4 132L0 140", "M22 128L14 138L12 146", "M34 131L28 140L30 147"))
    claw = path("M58 116C68 108 80 108 88 112", "none", stroke=dk, sw=8, cap="round") + path("M58 116C68 108 80 108 88 112", "none", stroke=bl, sw=6, cap="round")
    claw += path("M84 106C92 98 104 98 113 108C116 112 117 118 115 122C110 116 104 113 98 113C102 117 106 122 106 128C98 126 88 120 84 114Z", bl, stroke=dk, sw=1.1) + path("M104 101C110 104 116 112 115 122C112 117 109 114 105 112ZM100 116C104 120 106 124 106 128C101 127 97 124 94 121Z", "#e0603a")
    claw2 = path("M46 130C54 136 60 138 64 138", "none", stroke=dk, sw=7, cap="round") + path("M46 130C54 136 60 138 64 138", "none", stroke=bl, sw=5, cap="round") + path("M60 133C68 128 78 132 84 140C78 139 74 139 70 140C74 142 77 144 78 148C70 148 60 144 60 133Z", bl, stroke=dk, sw=1) + path("M74 132C80 134 83 137 84 140C80 139 77 139 74 139Z", "#e0603a")
    shell = path("M0 112C8 102 26 98 42 102L62 110L54 116L56 121L49 122L48 127C38 134 14 133 0 126Z", o, stroke=dk, sw=1.3, join="round") + path("M6 113C18 106 34 106 48 112M14 121C22 117 32 117 40 121", "none", stroke="#5c4f28", sw=1.4) + "".join(circle(x, y, 1.1, "#c8b878") for x, y in ((12, 109), (22, 106), (34, 108), (26, 113), (10, 118), (38, 116), (20, 124)))
    k.add(g(leg + claw + claw2 + shell + circle(53, 108.6, 1.9, INK) + circle(48, 105.6, 1.7, INK), 0, 32, .8))
    k.over(lab(151, 25, "MARYLAND", 22, INK, 132, "'Avenir Next','Futura','Century Gothic',sans-serif", "800", stroke=INK, sw=.6))
    digits(k, k.number(4).replace("69", "68") + "CB", 74, 270)
    f = "'Avenir Next','Futura','Century Gothic',sans-serif"
    k.over(lab(160, 130.6, "Protect the", 9.4, WHITE, None, f, "600") + lab(160, 141.4, "Chesapeake & Coastal Bays", 9.4, WHITE, 138, f, "600"))
    holes(k)


@md("Agricultural")
def agricultural(k):
    k.face = k.lin([(0, "#e8502a"), (.3, "#f08a2c"), (.62, "#f6c22c"), (1, "#f2d23a")])
    k.add(path("M0 132C24 122 54 126 84 130C130 134 176 126 216 124C250 121 280 126 300 129V150H0Z", "#2f7a5a") + path("M0 141C60 136 130 142 190 139C240 137 280 140 300 139V150H0Z", "#dfe6da"))
    k.add(circle(47, 121, 9, "#235c3f") + circle(56, 118, 9.6, "#2a6a4a") + circle(63, 124, 7, "#235c3f") + rect(53, 126, 4, 14, "#4a3420"))
    k.add(rect(17, 106, 15, 36, "#eceae4", stroke=INK, sw=.9) + path("M17 106C17 97 32 97 32 106Z", "#b8b8b4", stroke=INK, sw=.9) + "".join(rect(17, y, 15, 1, "#8a8a86") for y in range(111, 141, 5)))
    red, r2 = "#c8281f", "#e03a2a"
    k.add(path("M34 142V131L64 126L70 131V142Z", red, stroke=INK, sw=.9) + path("M32 131L62 125.6L66 128L36 133.6Z", INK))
    for x, w, t in ((70, 26, 112), (98, 24, 114)):
        k.add(path(f"M{x} 142V124L{x + 4} {t + 5}L{x + w / 2} {t}L{x + w - 4} {t + 5}L{x + w} 124V142Z", r2, stroke=INK, sw=1.1) + path(f"M{x - 2} 125L{x + 3} {t + 4}L{x + w / 2} {t - 2}L{x + w - 3} {t + 4}L{x + w + 2} 125", "none", stroke=INK, sw=2.2) + rect(x + w / 2 - 4, 130, 8, 12, "#7a1812", stroke=WHITE, sw=.7) + rect(x + w / 2 - 2.4, t + 7, 4.8, 5, INK))
    k.add(path("M122 142V128L170 128V142Z", red, stroke=INK, sw=.9) + path("M120 129L126 120H168L174 129Z", INK) + "".join(rect(x, 132, 5, 5, WHITE, stroke=INK, sw=.5) for x in (128, 138, 148, 158)))
    script(k, "#f0c23a", "#5a4a14")
    digits(k, k.number(5).replace("69", "68") + "AG", 30, 270)
    k.over(lab(196, 128, "Our Farms,", 11.5, "#5a4a14", None, OLDSERIF, "700", "start", "italic", stroke="#5a4a14", sw=2.2) + lab(196, 128, "Our Farms,", 11.5, "#f0c23a", None, OLDSERIF, "700", "start", "italic")
           + lab(208, 140, "Our  Future", 11.5, "#5a4a14", None, OLDSERIF, "700", "start", "italic", stroke="#5a4a14", sw=2.2) + lab(208, 140, "Our  Future", 11.5, "#f0c23a", None, OLDSERIF, "700", "start", "italic"))
    holes(k)


@md("Organizational")
def organizational(k):
    sheet(k)
    k.add(g(arms(1.0).draw(k), 39, 78, 1.35))
    stack(k, "ORG")
    digits(k, k.number(4).replace("69", "68"))
    foot(k, "Name of Organization")


@md("1910 Vintage Reproduction")
def vintage(k):
    k.face = "#fdc42a"
    k.add(rect(2.4, 2.4, 295.2, 145.2, "none", 8, stroke=INK, sw=4.8))
    f = "'Arial Black','Helvetica Neue',Arial,sans-serif"
    k.over(lab(150, 25, "MARYLAND", 21, INK, 130, f, "900") + lab(150, 139, "1910 VINTAGE", 17, INK, 134, f, "900"))
    k.over(dies.fit(k.number(5).replace("69", "68"), 40, 260, 42, 68, 7.6, INK, .74))


@md("Amateur Radio Operator")
def amateur(k):
    sheet(k)
    digits(k, "W3XMD", 40, 262)
    foot(k, "Amateur Radio Operator")


@md("Disabled Veteran")
def disabled_veteran(k):
    sheet(k)
    digits(k, "DV" + k.number(5).replace("69", "68"), 18, 282)

    def ribbon(x):
        d = f"M{x} 126C{x + 14} 121 {x + 30} 131 {x + 50} 126V143C{x + 32} 148 {x + 16} 138 {x} 144Z"
        body = rect(x - 1, 118, 54, 13, "#c8283a") + rect(x - 1, 130, 54, 6, WHITE) + rect(x - 1, 136, 54, 14, "#2a3f9c")
        stars = star(x + 10, 133, 6, RED, stroke=INK, sw=.6) + star(x + 25, 135, 6, WHITE, stroke=INK, sw=.6) + star(x + 40, 134, 6, "#2a3f9c", stroke=INK, sw=.6)
        return clip(k, d, body) + path(d, "none", stroke=INK, sw=.9) + stars
    k.add(ribbon(6), ribbon(244))
    k.over(lab(150, 140, "Disabled Veteran", 18, "#a8202e", 146, OLDSERIF, "700", style="italic"))
