"""Alabama's "generic distinctive" plates (roster 67-104), drawn against the
Department of Revenue's gallery. They share one base: a white plate, ALABAMA
across the top, the shared serial dies, the sponsor's emblem at the left and a
red heart at the bottom right. Sponsors' logos are never copied: each emblem is
plain lettering or a generic picture in the logo's colours."""

import math

from kit import OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, line, path, poly, rect, star, text
from al_causes import head, heart, num, ribbon, state

WHITE = "#ffffff"
INK = "#141414"
RED = "#d8202a"


def generic(design, x0=68):
    """Register a plate: fn(k) draws the emblem in the box x 4-64, y 40-124."""
    def wrap(fn):
        @drawn("Alabama", design)
        def plate(k):
            k.face = "#f4f4f2"
            head(k, INK, 150, 32)
            fn(k)
            num(k, x0, 288, 44, 114)
            k.over(heart(270, 132, 20, RED))
        return plate
    return wrap


def words(k, rows, x, y, size, fill, gap=None, family=SANS, weight="800", width=56, style=None):
    for i, row in enumerate(rows):
        k.add(text(x, y + i * (gap or size * 1.1), row, size, fill, weight, family, "middle", 0, style, fit=width))


@generic("Alabama Is Aviation")
def aviation(k):
    k.add(state(10, 42, 76, k.lin([(0, "#f8c030"), (.5, "#e8602a"), (1, "#8a1a1a")])))
    for x, y, s in ((24, 82, 1), (40, 96, .8), (22, 106, .7)):
        k.add(g(path("M0 0L16 -2L22 -8L24 -2L30 -1L30 1L24 2L22 8L16 2L0 1Z", INK), x, y, s, rotate=-14))
    words(k, ("ALABAMA", "IS", "AVIATION"), 34, 52, 6, WHITE, 7, SERIF, "700", 40, "italic")


@generic("Mental Health Matters")
def mental_health(k):
    k.add(g(heart(0, 0, 40, "none", stroke="#e8402a", sw=4) + heart(0, 0, 30, "none", stroke="#3a8ad8", sw=3), 34, 64),
          path("M22 64L32 74L48 56", "none", stroke="#3aa040", sw=3, cap="round"))
    words(k, ("mental", "health", "matters"), 34, 94, 10, "#d8402a", 10, SANS, "700", 54)
    k.add(text(34, 104, "health", 10, "#3a6ad8", "700", SANS, fit=54), text(34, 114, "matters", 10, "#3aa040", "700", SANS, fit=54))


@generic("Saraland City Schools")
def saraland(k):
    c = "#d8202a"
    k.add(path("M20 84C20 66 32 58 42 60C52 62 54 74 52 88L50 100H42V90H34L32 100H22Z", c),
          path("M24 62C28 50 46 48 52 58", "none", stroke=c, sw=7, cap="round"), path("M26 76H44V82H34L32 90H28Z", WHITE))
    k.add(text(36, 54, "SARALAND", 7.4, c, "800", SANS, fit=46), text(36, 112, "CITY SCHOOLS", 6.6, c, "800", SANS, fit=50))


@generic("Atlanta Braves")
def braves(k):
    k.add(text(34, 84, "BRAVES", 15, "#c8202a", "900", SERIF, fit=58, stroke="#1f2a5a", sw=1.2),
          path("M8 92C24 98 44 98 60 92", "none", stroke="#1f2a5a", sw=2.4), text(34, 106, "ATLANTA", 7, "#1f2a5a", "800", SANS, fit=44))


@generic("Pirate Foundation")
def pirate(k):
    k.add(text(32, 98, "B", 64, "#5a1a1a", "700", OLDSERIF, stroke="#2a0a0a", sw=1),
          text(32, 110, "PIRATE", 8, INK, "900", SANS, fit=46), text(32, 119, "FOUNDATION", 7.4, INK, "900", SANS, fit=54))


@generic("Mizpah Grand Chapter OES")
def mizpah(k):
    k.add(state(14, 42, 76, "none", stroke="#3a3a3a", sw=1.2))
    pts = [(36 + 22 * math.cos(math.radians(-90 + i * 72)), 78 + 22 * math.sin(math.radians(-90 + i * 72))) for i in range(5)]
    for (x, y), c in zip(pts, ("#3a6ad8", "#f2d23a", "#ffffff", "#3aa040", "#d8202a")):
        k.add(poly([(36, 78), (x, y), (36 + (x - 36) * .4 + (y - 78) * .25, 78 + (y - 78) * .4 - (x - 36) * .25)], c, stroke=INK, sw=.6),
              poly([(36, 78), (x, y), (36 + (x - 36) * .4 - (y - 78) * .25, 78 + (y - 78) * .4 + (x - 36) * .25)], c, stroke=INK, sw=.6))
    k.add(text(10, 58, "P", 13, INK, "400", SERIF), text(10, 78, "H", 13, INK, "400", SERIF), text(10, 98, "A", 13, INK, "400", SERIF))


@generic("Alabama Golf Association")
def golf(k):
    k.add(circle(34, 78, 26, "#1f2a6a"), circle(34, 78, 18, WHITE), path("M32 90V66L44 70L32 74", "none", stroke=INK, sw=1.4),
          path("M32 66L44 70L32 74Z", RED), ellipse(34, 92, 8, 2, "#3aa040"))
    from al_military import arc
    k.add(arc(34, 78, 21.6, "ALABAMA", -90, 5.4, WHITE), arc(34, 78, 21.6, "GOLF ASSOCIATION", 90, 4.6, WHITE, up=False))


@generic("The World Games 2022")
def world_games(k):
    for (a, c) in ((0, "#e8402a"), (72, "#f2b830"), (144, "#3aa040"), (216, "#1f6ad8"), (288, "#8a3ab0")):
        k.add(g(path("M0 0L0 -18A18 18 0 0 1 17 -5Z", c), 34, 70, rotate=a))
    words(k, ("THE WORLD", "GAMES 2022"), 34, 102, 8.6, "#1f2a6a", 10, SANS, "900", 56)


@generic("Supporting Our Sheriffs")
def sheriffs(k):
    k.add(circle(34, 80, 26, "#1f2a6a"), circle(34, 80, 21, "#e8d8a0"), star(34, 80, 16, "#c8a040", .5, stroke="#6a4a10", sw=.8),
          circle(34, 80, 6, "#1f2a6a"))


@drawn("Alabama", "Oneonta Redskin Tag")
def oneonta(k):
    k.face = "#ffffff"
    k.add(rect(5, 5, 290, 36, "#2a6ab0", rx=8), rect(5, 22, 290, 19, "#2a6ab0"), rect(5, 116, 290, 3, "#2a6ab0"))
    k.add(text(150, 34, "ALABAMA", 28, WHITE, "400", OLDSERIF), circle(32, 80, 26, "#e8d8b0", stroke="#c8202a", sw=2.4),
          circle(32, 80, 18, "#2a6ab0"), text(32, 84, "ONEONTA", 6.4, WHITE, "800", SANS, fit=32))
    num(k, 66, 288, 46, 112)
    k.over(rect(120, 121, 84, 14, WHITE, stroke="#c8202a", sw=1.6), text(162, 132.6, "GO 'SKINS", 12, "#c8202a", "900", SERIF, fit=74),
           line(20, 128, 118, 128, "#c8202a", 2), line(206, 128, 280, 128, "#c8202a", 2),
           text(150, 143, "The Oneonta Foundation for Educational Resources", 6.6, "#2a6ab0", "400", SCRIPT, fit=190))


@generic("Vulcan Park and Museum")
def vulcan(k):
    c = "#2a8a8a"
    k.add(path("M26 120L28 92L22 72C22 64 30 60 34 62L40 66L42 92L44 120Z", c), circle(32, 56, 5, c),
          path("M36 64L24 30", "none", stroke=c, sw=3.4, cap="round"), path("M22 28L26 36", "none", stroke=c, sw=5),
          rect(18, 120, 30, 4, c), text(33, 132, "VULCAN", 6.4, INK, "800", SANS))


@generic("Children's Trust Fund")
def childrens_trust(k):
    k.add(rect(6, 84, 54, 34, "#5aa040"), text(30, 56, "preventing", 7, INK, "400", SCRIPT), text(30, 66, "child abuse", 7, INK, "400", SCRIPT),
          text(30, 76, "and neglect", 7, INK, "400", SCRIPT), circle(30, 92, 4, "#e8a040"), path("M30 96V108M24 100L36 100M30 108L26 116M30 108L34 116", "none", stroke="#e8a040", sw=2))


@generic("Zeta Phi Beta Sorority")
def zeta(k):
    blue = "#1f4ab0"
    k.add(path("M10 52H58V84C58 100 44 108 34 112C24 108 10 100 10 84Z", blue, stroke="#a8c0e8", sw=2),
          text(34, 86, "ΖΦΒ", 13, WHITE, "700", OLDSERIF), heart(48, 112, 10, blue))


@generic("Alabama Yoga & Love")
def yoga(k):
    for a in range(0, 360, 45):
        k.add(g(path("M0 0C-6 -8 -6 -18 0 -24C6 -18 6 -8 0 0Z", "#c83a1a"), 32, 78, rotate=a))
    k.add(circle(32, 78, 10, "#f2a030"), circle(32, 72, 2.6, INK), path("M24 86C28 80 36 80 40 86L32 82Z", INK), path("M32 74V82", "none", stroke=INK, sw=2),
          text(32, 118, "Yoga & Love", 9, INK, "400", SCRIPT, fit=56))


@generic("Whitetail Warrior Project")
def whitetail(k):
    k.add(path("M28 62C28 58 40 58 40 62L38 88C36 94 32 94 30 88Z", INK))
    for d in (-1, 1):
        k.add(path(f"M{34 + d * 4} 60C{34 + d * 12} 52 {34 + d * 22} 46 {34 + d * 24} 32M{34 + d * 14} 52L{34 + d * 12} 40M{34 + d * 20} 46L{34 + d * 22} 36M{34 + d * 23} 40L{34 + d * 30} 36",
                   "none", stroke=INK, sw=2.6, cap="round"))
    k.add(text(34, 106, "WHITE TAIL WARRIORS", 5.4, INK, "900", SANS, fit=56), rect(10, 110, 48, 5, RED))


@generic("United Ability")
def united_ability(k):
    for pts, c in (([(10, 72), (34, 44), (34, 72)], "#e8602a"), ([(34, 44), (58, 72), (34, 72)], "#8a3ab0"),
                   ([(10, 72), (34, 72), (34, 96)], "#f2b830"), ([(34, 72), (58, 72), (34, 96)], "#3a6ad8")):
        k.add(poly(pts, c))
    words(k, ("UNITED", "ABILITY"), 34, 110, 9, INK, 10, SANS, "900", 50)


@generic("Thank a Lineman")
def lineman(k):
    k.add(circle(34, 70, 18, WHITE, stroke="#1f3a8a", sw=3), path("M28 84L34 58L40 84M30 72H38M26 62H42", "none", stroke="#d8402a", sw=2))
    words(k, ("ENERGY INSTITUTE", "OF ALABAMA"), 34, 98, 5.6, "#1f3a8a", 6.6, SANS, "900", 56)
    k.add(text(34, 113, "THANK A LINEMAN", 5.6, RED, "900", SANS, fit=56))


@generic("Support Our Troops")
def support_troops(k):
    k.add(rect(6, 54, 56, 52, WHITE), "".join(rect(6, 60 + i * 7, 56, 3.5, RED) for i in range(7)), rect(6, 54, 24, 22, "#1f2a6a"),
          path("M34 106C34 90 40 84 48 84C56 84 60 92 60 106Z", "#1f2a6a"), circle(48, 78, 6, "#1f2a6a"),
          text(34, 50, "SUPPORT OUR TROOPS!", 5, "#1f2a6a", "900", SANS, fit=56))


@generic("Prostate Cancer Research")
def slive(k):
    k.add(rect(6, 56, 56, 46, "#1f2a6a"), text(14, 66, "The", 7, WHITE, "400", SERIF, "start"), text(34, 80, "Mike", 13, WHITE, "400", SERIF, fit=50),
          text(34, 92, "Slive", 13, WHITE, "400", SERIF, fit=50), text(34, 100, "Foundation", 6, WHITE, "400", SERIF), ribbon(54, 58, 14, "#5ab0e8"))


@generic("Omega Psi Phi Fraternity")
def omega(k):
    k.add(circle(30, 82, 22, "#2a7a3a"), circle(30, 82, 16, "#f2d23a"), text(30, 86, "ΩΨΦ", 10, "#5a2a8a", "700", OLDSERIF),
          text(30, 54, "ΩΨΦ", 9, "#5a2a8a", "700", OLDSERIF), text(30, 116, "1911", 10, "#5a2a8a", "700", SERIF))


@generic("Letter Carrier")
def letter_carrier(k):
    k.add(circle(32, 78, 26, "#c8202a"), circle(32, 78, 21, WHITE), rect(18, 70, 28, 18, "#f2f2f2", stroke="#1f3a8a", sw=1.4),
          path("M18 70L32 80L46 70", "none", stroke="#1f3a8a", sw=1.2), text(30, 86, "USA", 5, "#1f3a8a", "800", SANS))


@generic("Kruzn for a Kure")
def kruzn(k):
    k.add(path("M8 84C8 76 16 72 24 72L30 64H44L52 72C58 72 62 76 62 84Z", RED), circle(18, 86, 5, INK), circle(52, 86, 5, INK),
          circle(30, 58, 4, "#f0c8a0"), circle(42, 58, 4, "#f0c8a0"), text(34, 104, "KRUZN FOR A KURE", 6, INK, "900", SANS, fit=56),
          text(34, 113, "Foundation", 8, "#d8402a", "400", SCRIPT))


@generic("Kappa Alpha Psi Fraternity, Inc.")
def kappa(k):
    k.add(path("M14 60H54V82C54 96 42 102 34 106C26 102 14 96 14 82Z", "#a8202a", stroke="#e8d8b0", sw=2),
          text(34, 84, "ΚΑΨ", 10, WHITE, "700", OLDSERIF), heart(34, 114, 10, RED))


@generic("K9 for Vets")
def k9(k):
    k.add(circle(26, 52, 5, INK), path("M18 58H32L36 90H14Z", INK), path("M36 70C42 64 52 64 56 70L58 90H40Z", INK),
          path("M54 66L60 60L60 70Z", INK), rect(10, 90, 50, 4, INK))
    words(k, ("BEST FRIEND.", "WARRIOR.", "HERO."), 40, 102, 5.6, INK, 6.4, SANS, "900", 38)


@generic("I Share the Road Alabama")
def share_road(k):
    k.add(state(14, 42, 80, "#3aa040"), circle(22, 84, 8, "none", stroke=INK, sw=1.6), circle(48, 84, 8, "none", stroke=INK, sw=1.6),
          path("M22 84L32 72L48 84M32 72L40 72M28 66H34M40 72L46 64", "none", stroke=INK, sw=1.4))


@generic("Huntsville Hospital")
def huntsville_hospital(k):
    k.add(g(path("M0 0H10V14H22V0H32V36H22V22H10V36H0Z", "#1f6a3a") + path("M30 0H40V14H52V0H62V36H52V22H40V36H30Z", "#1f6a3a", .8),
            4, 62, .9, rotate=-8))


@generic("GYN Cancer Awareness")
def gyn(k):
    k.add(ribbon(32, 62, 46, "#2a8a8a"), g(ribbon(0, 0, 46, "#8a3ab0"), 34, 64, .86),
          text(32, 56, "GYN CANCER", 6, "#2a8a8a", "900", SANS), text(32, 62, "AWARENESS", 5, "#2a8a8a", "900", SANS),
          text(32, 118, "ACCELERATE THE FIGHT", 4.6, "#2a8a8a", "900", SANS, fit=56))


@generic("Donate Life Alabama")
def donate_life(k):
    k.add(rect(10, 56, 46, 38, "#3a8a3a"), rect(13, 59, 40, 32, "#1f5ab0"), text(33, 72, "DONATE", 9, "#f2d23a", "900", SANS, fit=36),
          text(33, 87, "LIFE", 14, WHITE, "900", SANS, fit=36), text(32, 108, "Alabama", 13, INK, "400", SCRIPT), heart(22, 116, 6, RED))


@generic("Alabama Poultry Foundation")
def poultry(k):
    k.add(state(12, 44, 64, "#1f4ab0"), path("M30 72C30 64 38 62 42 66C46 70 46 78 42 82H30C26 82 26 76 30 72Z", WHITE),
          path("M40 64L44 60L42 66Z", RED), text(34, 108, "ALABAMA", 8, "#1f4ab0", "900", SANS, fit=48), text(34, 118, "POULTRY", 8, "#1f4ab0", "900", SANS, fit=48))


@generic("Alabama Home Builders")
def home_builders(k):
    k.add(path("M8 98V66L32 46L56 66V98H46V70L32 58L18 70V98Z", INK), circle(32, 72, 4, INK), path("M28 80H36L38 98H26Z", INK),
          text(32, 110, "Alabama", 7, INK, "400", SERIF), text(32, 118, "Home Builders", 7, INK, "400", SERIF, fit=54))


@generic("Friends of Coal")
def friends_coal(k):
    k.add(rect(8, 52, 54, 66, k.lin([(0, "#3a6ab8"), (.6, "#f8e8a0"), (1, "#3a3a2a")])), path("M13 62A22 7 0 1 0 57 62A22 7 0 1 0 13 62Z", WHITE, stroke="#1f3a8a", sw=1),
          text(35, 64.4, "Friends of Coal", 6.4, "#1f3a8a", "800", SANS, fit=40),
          circle(20, 92, 3, INK), path("M16 96H24L26 116H14Z", INK), path("M40 110L60 112L44 104Z", "#2a2a1a"))


@generic("Colon Cancer Awareness")
def colon(k):
    k.add(path("M34 52C24 52 22 66 30 70C38 74 46 66 40 60L20 96M40 72L52 92", "none", stroke="#1f3aa8", sw=5, cap="round"),
          text(34, 108, "Colon Cancer", 6.4, INK, "700", SANS), text(34, 116, "Awareness", 6.4, INK, "700", SANS))


@generic("Alpha Phi Alpha Fraternity, Inc")
def alpha_phi_alpha(k):
    shield = "M12 54H56V84C56 100 42 108 34 112C26 108 12 100 12 84Z"
    k.add(path(shield, "#f2c21c", stroke=INK, sw=2), path("M12 54H34V84H12Z", INK), path("M34 84H56C56 100 42 108 34 112Z", INK),
          text(34, 76, "ΑΦΑ", 10, WHITE, "700", OLDSERIF, stroke=INK, sw=.4), text(34, 120, "Alpha Phi Alpha Fraternity, Inc", 3.6, INK, "700", SANS, fit=56))


@generic("Alabama Tennis Foundation")
def tennis(k):
    k.add(rect(6, 46, 56, 74, "#1f2a6a"), text(34, 64, "PLAY", 11, WHITE, "800", SANS), text(34, 78, "TENNIS!", 11, WHITE, "800", SANS, fit=50),
          "".join(line(6 + i * 5, 96, 6 + i * 5 + 10, 120, "#c8c8d0", .8) for i in range(11)) + "".join(line(6 + i * 5 + 10, 96, 6 + i * 5, 120, "#c8c8d0", .8) for i in range(11)),
          circle(30, 94, 9, "#e8e830", stroke="#a8a820", sw=1))


@generic("Stop Domestic Violence")
def domestic_violence(k):
    k.add(state(12, 46, 50, "#3a2a8a"), ribbon(34, 52, 36, WHITE, "#3a2a8a"),
          text(34, 104, "STOP", 9, INK, "900", SANS), text(34, 112, "Domestic", 6.4, "#3a2a8a", "800", SANS), text(34, 119, "Violence", 6.4, "#3a2a8a", "800", SANS))


@generic("Habitat for Humanity")
def habitat(k):
    k.add(path("M8 72L34 52L60 72", "none", stroke="#2a8a3a", sw=4), circle(22, 72, 4, "#1f5ab0"), circle(34, 70, 4, "#2a8a3a"), circle(46, 72, 4, "#1f5ab0"),
          path("M17 78H27V94H17ZM29 76H39V94H29ZM41 78H51V94H41Z", "#1f5ab0"),
          text(34, 108, "Habitat", 11, "#1f3a8a", "800", SANS), text(34, 117, "for Humanity", 6.6, "#1f3a8a", "700", SANS))


def checks(x, y, w, h, n=6):
    s = w / n
    return rect(x, y, w, h, WHITE) + "".join(rect(x + c * s, y + r * s, s, s, INK) for r in range(int(h / s)) for c in range(n) if (r + c) % 2 == 0)


@generic("Ford Racing")
def ford_racing(k):
    k.add(checks(8, 52, 52, 66, 7), rect(8, 76, 52, 16, WHITE, rx=8, stroke="#1f3a8a", sw=1.2),
          text(34, 88, "FORD RACING", 8, RED, "900", SANS, style="italic", fit=46))


@generic("Alabama Gang")
def alabama_gang(k):
    k.add(rect(8, 46, 52, 76, INK, rx=3), checks(10, 92, 30, 26, 5), text(36, 64, "THE", 7, WHITE, "800", SANS),
          text(34, 78, "ALABAMA", 9, WHITE, "900", SANS, fit=46), text(44, 90, "GANG", 9, WHITE, "900", SANS, fit=28))
