"""Florida's environment and wildlife plates, drawn against the FLHSMV license
plate brochure (FLORIDA LICENSE PLATES, rev. Oct 2026, pages 6-8). The plates
of this group already in the top 20 are in fl.py."""

import math

from kit import SANS, SCRIPT, SERIF, circle, ellipse, g, hills, line, path, poly, rect, text
import shapes as sh
from fl_college import fish_leaping
from fl import butterfly, decal, dolphin, fl, holes, palm, split, tortoise

INK = "#141414"


def five(k, fill=INK, x=196, y=110, size=66, stroke=None, sw=None):
    k.serial(x, y, size, fill, chars=k.number(2, 3), sx=.66, stroke=stroke, sw=sw)


def frame(k, head_c=INK, hole="#ffffff", head_size=26, family=SANS, ls=1.2, style=None, stroke=None, sw=None,
          head_y=33):
    holes(k, hole, .85)
    decal(k)
    k.head("FLORIDA", head_y, head_size, head_c, family, "700", ls, style, stroke=stroke, sw=sw)


def rays(cx, cy, c, n=9, spread=140, length=260, opacity=.25):
    out = ""
    for i in range(n):
        a = -90 - spread / 2 + spread * i / (n - 1)
        r1, r2 = math.radians(a - 3), math.radians(a + 3)
        out += poly([(cx, cy), (cx + length * math.cos(r1), cy - length * math.sin(-r1)),
                     (cx + length * math.cos(r2), cy - length * math.sin(-r2))], c, opacity)
    return out


def grass(y, c, n=30, h=18, x0=0, x1=300):
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / n
        out += path(f"M{x:.0f} {y} Q{x + 3:.0f} {y - h * .6:.0f} {x + 6 + (i % 3) * 2:.0f} {y - h - (i % 4) * 3:.0f}",
                    "none", stroke=c, sw=1.6)
    return out


def fish(body, belly, fin, w=90):
    """A generic game fish swimming left, w x w/2.6."""
    s = w / 90
    return g(path("M0 18 C14 4 44 0 66 8 L88 0 L82 18 L88 36 L66 28 C44 36 14 32 0 18 Z", body) +
             path("M4 20 C20 30 44 32 66 26 C44 30 20 28 4 20 Z", belly) +
             path("M30 6 C40 -2 52 0 56 6 Z", fin) + circle(10, 16, 2.4, "#ffffff") + circle(10, 16, 1.2, INK),
             0, 0, s)


def tarpon(c="#b8c4cc", dark="#6a7a86"):
    """Tarpon leaping up and left, 100x60."""
    return (path("M2 30 C10 14 40 4 70 10 L96 0 L90 20 L100 36 L72 28 C50 40 20 44 2 30 Z", c, stroke=dark, sw=1.4) +
            "".join(path(f"M{30 + i * 8} 14 C{34 + i * 8} 20 {34 + i * 8} 28 {30 + i * 8} 34", "none", stroke=dark,
                         sw=.8) for i in range(5)) + circle(10, 26, 2.4, INK) + path("M4 32 L14 34", "none",
                                                                                     stroke=dark, sw=1.4))


def shark(c="#7a8a96", belly="#e8eef2"):
    """A shark swimming left, 110x50."""
    return (path("M2 26 C20 12 50 8 80 14 L104 2 L98 22 L108 40 L82 32 C56 42 24 40 2 26 Z", c) +
            path("M6 28 C30 36 56 36 80 30 C56 40 24 40 6 28 Z", belly) +
            poly([(46, 12), (58, -6), (64, 12)], c) + poly([(46, 34), (40, 48), (58, 36)], c) +
            circle(16, 22, 1.8, INK))


def whale_tail(c="#1a1a1a"):
    """A whale's flukes rising from the water, 80x90."""
    return path("M36 90 C38 70 36 50 30 40 C20 34 6 20 0 2 C14 10 28 14 40 26 C52 14 66 10 80 2 "
                "C74 20 60 34 50 40 C44 50 42 70 44 90 Z", c)


def panther(c="#b88a5a", dark="#5a3a1a"):
    """A Florida panther standing, facing right, 100x56."""
    return (path("M8 22 C20 14 50 14 72 16 C78 10 88 8 94 12 L98 18 L92 22 C88 26 86 30 84 34 L82 56 L76 56 "
                 "L74 38 C64 40 50 40 40 38 L36 56 L30 56 L28 40 C22 42 18 40 16 36 L14 56 L8 56 L10 34 "
                 "C4 30 2 26 8 22 Z", c) +
            path("M8 24 C-2 30 -6 42 0 52", "none", stroke=c, sw=4, cap="round") +
            circle(90, 15, 1.4, dark) + path("M90 8 L92 2 L94 9", c))


def spoonbill(c="#e88aa8", dark="#b84a6a"):
    """Roseate spoonbill standing, facing right, 60x90."""
    return (ellipse(28, 40, 20, 13, c) + path("M40 34 C46 26 46 16 44 8", "none", stroke=c, sw=5, cap="round") +
            circle(44, 8, 6, "#f2e8e0") + path("M48 8 L62 18 C64 22 60 24 56 20 Z", "#9a9a7a") +
            path("M14 44 C8 46 4 44 2 40 C8 40 12 38 16 36 Z", dark) +
            line(24, 52, 22, 90, dark, 2) + line(32, 52, 34, 90, dark, 2))


def horse(c=INK):
    """A horse standing with its head up, facing left, 90x100."""
    return (path("M14 4 L20 0 L22 6 C28 10 32 18 34 28 C38 38 46 40 60 40 C72 40 82 44 84 56 C86 64 84 70 80 72 "
                 "L82 100 L76 100 L72 74 C64 76 54 76 46 74 L42 100 L36 100 L36 72 C32 68 30 62 30 56 "
                 "C26 48 22 40 18 34 C14 30 8 32 4 30 C0 28 0 22 4 20 Z", c) +
            path("M82 50 C90 56 92 70 88 84 C86 76 84 66 80 60 Z", c) +
            path("M20 6 C26 14 30 24 32 34 L28 30 C26 22 22 14 18 10 Z", c))


def wood_duck():
    """A wood drake's head and breast, facing right, 70x80 (not the DU mark)."""
    return (path("M10 80 C6 56 14 40 28 36 L30 30 C24 20 28 6 42 4 C56 2 66 12 64 22 L70 26 C70 30 66 32 62 32 "
                 "L56 36 C62 48 60 66 52 80 Z", "#6a2a2a") +
            path("M28 30 C26 18 32 8 44 6 C54 6 62 14 62 22 L48 26 Z", "#2a6a4a") +
            path("M30 18 C40 10 54 10 62 20 M32 26 C40 22 50 22 58 26", "none", stroke="#ffffff", sw=1.6) +
            path("M62 22 L70 25 L64 30 Z", "#d84a2a") + circle(50, 20, 3, "#d84a2a") + circle(50, 20, 1.4, INK) +
            path("M28 40 C36 46 46 46 54 40 L54 46 C44 52 36 52 28 46 Z", "#ffffff"))


def oak(c="#3a2a1a", leaf="#2a4a1a"):
    """A spreading live oak, 140x110."""
    return (path("M60 110 C62 90 60 70 52 56 C40 48 20 46 4 50 C20 40 40 40 56 46 C56 34 50 24 40 18 "
                 "C54 20 64 32 68 44 C74 30 86 22 100 20 C88 30 80 42 78 56 C90 52 110 54 130 62 C110 60 90 62 "
                 "78 68 C74 82 74 96 78 110 Z", c) +
            "".join(ellipse(x, y, rx, 14, leaf, .92) for x, y, rx in
                    ((20, 30, 26), (56, 14, 34), (98, 16, 32), (130, 36, 24), (40, 40, 18), (110, 46, 20))))


def tree_line(y, c, n=12, seed=0):
    return "".join(ellipse(10 + i * 26 + (seed + i * 7) % 9, y - (i * 13 + seed) % 10, 16, 12, c)
                   for i in range(n))


# ------------------------------------------------------------------ plates

@fl("Aquaculture")
def aquaculture(k):
    k.face = k.lin([(0, "#7ad0f2"), (.6, "#bde8f6"), (1, "#5ab0d8")])
    k.add(rays(150, -20, "#ffffff", 11, 120, 200, .35), grass(150, "#3a9a4a", 40, 22),
          ellipse(150, 76, 20, 13, "#f27a1e"), poly([(166, 76), (178, 66), (178, 86)], "#f27a1e"),
          rect(138, 64, 5, 24, "#ffffff", rx=2), rect(154, 63, 5, 26, "#ffffff", rx=2), circle(136, 73, 2, INK),
          path("M144 63 C150 54 158 56 160 64 Z", "#f27a1e"))
    holes(k, "#ffffff", .85)
    decal(k)
    k.head("FLORIDA", 33, 26, "#f2a01e", SANS, "900", 1, "italic", stroke="#c8202a", sw=1.6)
    split(k, INK, y=110, size=60)
    k.tag("AQUACULTURE", 141, 15, "#f2a01e", SANS, "900", 1, stroke="#c8202a", sw=1.2)


@fl("Bonefish & Tarpon Trust")
def bonefish(k):
    k.face = k.lin([(0, "#2a6ab0"), (.5, "#8ac8e8"), (1, "#2a5a9a")], x2=1, y2=0)
    k.add("".join(path(f"M{-20 + i * 36} 150 C{10 + i * 36} 100 {-10 + i * 36} 60 {40 + i * 36} 0", "none",
                       stroke=c, sw=10, opacity=.55) for i, c in
                  enumerate(("#ffffff", "#1f4f9a", "#5ab0e0", "#ffffff", "#2a6ab0", "#c8e8f8", "#1f4f9a", "#ffffff",
                             "#5ab0e0", "#2a6ab0"))),
          circle(30, 30, 24, "#c8a04a"), circle(30, 30, 16, "#2a2a1a"), circle(26, 26, 5, "#ffffff", .8))
    frame(k, "#ffffff")
    five(k)
    k.tag("Bonefish&Tarpon Trust", 141, 14, "#ffffff", SANS, "700", 0)


@fl("Conserve Florida's Fisheries")
def conserve_fisheries(k):
    k.face = k.lin([(0, "#e8d8a0"), (.45, "#d8c890"), (.7, "#8a9a6a"), (1, "#3a5a4a")])
    k.add(tree_line(70, "#2a3a2a", 12), rect(0, 70, 300, 50, "#5a7a6a", opacity=.6),
          "".join(line(14 + i * 22, 30, 14 + i * 22 + 6, 72, "#2a3a2a", 1.4) for i in range(13)),
          path("M150 98 C136 76 132 60 150 44 C168 60 164 76 150 98 Z", "#e86a2a"),
          circle(150, 70, 3, INK), rect(0, 124, 300, 16, "#f2e8c8", opacity=.9))
    frame(k, "#ffffff", stroke="#2a3a2a", sw=1)
    split(k, INK, y=110, size=60)
    k.tag("CONSERVE FLORIDA'S FISHERIES", 136, 9.5, "#c8202a", SERIF, "700", .6)


@fl("Discover Florida's Horses")
def discover_horses(k):
    k.face = k.lin([(0, "#cfe8f6"), (.55, "#f6e8c8"), (.75, "#3a9ad0"), (1, "#f2e2b0")])
    k.add(circle(260, 30, 20, "#f6c24a", .8), sh.sun_rays(260, 30, 22, 40, "#f6c24a", 180, 360, 9, 2),
          path("M0 100 C80 96 200 96 300 92 L300 112 L0 116 Z", "#2a8ac8"),
          g(horse(INK), 4, 40, 1.0), path("M210 30 l6 4 l6 -4 M230 24 l5 3 l5 -3", "none",
                                                          stroke=INK, sw=1.2))
    frame(k, "#ffffff", stroke="#2a5a9a", sw=1)
    five(k)
    k.tag("Discover Florida's Horses", 141, 15, "#1f4fa8", SANS, "800", 0)


@fl("Discover Florida's Oceans")
def discover_oceans(k):
    k.face = "#bfe4f4"
    k.add(path("M150 6 C70 6 30 50 40 92 C50 130 110 146 180 136 C110 130 80 100 90 70 C100 40 140 24 190 30 "
               "C180 14 168 6 150 6 Z", "#1f5fb0"),
          path("M160 14 C100 18 66 50 70 84 C74 112 110 128 150 126 C110 116 96 90 104 66 C112 40 140 28 176 30 Z",
               "#5ab0e0", .8))
    frame(k, "#f2d23a", stroke="#1f3f8a", sw=1.4)
    five(k)
    k.tag("Discover Florida's Oceans", 140, 13, "#1f3f8a", SCRIPT, "700", 0)


@fl("Ducks Unlimited")
def ducks_unlimited(k):
    k.face = k.lin([(0, "#e8ece0"), (.7, "#b8c8a0"), (1, "#5a7a3a")])
    k.add(grass(124, "#7a8a5a", 30, 50), rect(0, 124, 300, 26, "#2a6a3a"), g(wood_duck(), 4, 30, 1.3),
          path("M8 8 C14 4 22 6 24 12 C18 14 12 14 8 8 Z", "#2a6a3a"))
    frame(k, "#2a6a3a")
    five(k)
    k.tag("CONSERVING FLORIDA WETLANDS", 140, 10.5, "#ffffff", SANS, "800", .4)


@fl("Explore Our State Parks")
def state_parks(k):
    k.face = k.lin([(0, "#3ab0a8"), (.55, "#2a9a9a"), (1, "#1f6a6a")])
    k.add(tree_line(80, "#2a6a4a", 12, 3), rect(0, 80, 300, 70, "#2a8a9a"),
          path("M130 150 C136 110 144 80 150 60 C156 80 164 110 170 150 Z", "#d83a2a"),
          path("M150 76 L150 118", "none", stroke="#f2d23a", sw=1.4),
          path("M150 20 C156 14 162 14 168 20 M160 16 L166 6", "none", stroke="#ffffff", sw=1.6))
    frame(k, "#ffffff")
    split(k, "#ffffff", y=110, size=62)
    k.tag("EXPLORE OUR STATE PARKS", 138, 11, "#ffffff", SANS, "800", .8)


@fl("Everglades River of Grass")
def river_of_grass(k):
    k.face = k.lin([(0, "#f6f0d0"), (.6, "#f2d880"), (1, "#c8b05a")])
    k.add(grass(150, "#a89a4a", 50, 40), tree_line(40, "#2a3a2a", 3), rect(0, 40, 70, 80, "#2a3a2a", opacity=.15),
          "".join(line(10 + i * 14, 40, 8 + i * 14, 120, "#2a2a1a", 1.4) for i in range(5)),
          g(spoonbill(), 26, 32, 1.0),
          rect(12, 8, 28, 14, "none", stroke="#c8202a", sw=1), text(26, 18, "MONTH", 6, "#c8202a", "700", SANS))
    frame(k, "#c8202a")
    five(k)
    k.tag("Everglades River Of Grass", 141, 12, "#5a5a4a", SCRIPT, "700", 0)


@fl("Fish Florida")
def fish_florida(k):
    k.face = k.lin([(0, "#f6f8fa"), (.5, "#d8eef8"), (1, "#5ab8e0")])
    k.add("".join(path(f"M0 {70 + i * 14} C60 {62 + i * 14} 120 {78 + i * 14} 300 {66 + i * 14}", "none",
                       stroke="#2a9ad0", sw=4, opacity=.6) for i in range(6)),
          g(fish_leaping("#2a4a7a", "#2a6ab0"), 8, 36, .95))
    frame(k, "#2a3a6a", ls=5)
    five(k, "#1a2a3a")
    k.tag("Fish Florida!", 140, 15, "#1f5fb0", SCRIPT, "700", 0)


@fl("Florida Bay Forever")
def bay_forever(k):
    k.face = k.lin([(0, "#e89a3a"), (.5, "#d8862a"), (1, "#8a4a1a")])
    k.add(rect(0, 96, 300, 54, "#a85a1a", opacity=.6),
          path("M10 106 L80 106 L76 112 L14 112 Z", INK),
          path("M26 106 L28 64 C26 58 32 56 34 60 L34 106 Z M60 106 L62 70 C60 64 66 62 68 66 L68 106 Z", INK),
          line(66, 66, 76, 20, INK, 1.6), line(30, 60, 50, 110, INK, 1),
          path("M200 50 l6 4 l6 -4 M230 64 l5 3 l5 -3", "none", stroke=INK, sw=1.2))
    frame(k, INK, family=SERIF, ls=6, head_size=24)
    five(k)
    k.tag("FLORIDA BAY FOREVER", 141, 11, INK, SERIF, "700", 1)


@fl("Go Fishing")
def go_fishing(k):
    k.face = k.lin([(0, "#f2f8fa"), (.4, "#bfe4f2"), (1, "#4ab0d8")])
    k.add("".join(path(f"M0 {84 + i * 12} C80 {76 + i * 12} 200 {92 + i * 12} 300 {80 + i * 12}", "none",
                       stroke="#ffffff", sw=4, opacity=.7) for i in range(5)),
          g(sh.bass("#5a8a3a", "#e8e0a0", "#2a4a1a"), 104, 40, -1.15, 1.15))
    frame(k, "#d8202a")
    five(k, "#d8202a")
    k.tag("GO FISHING", 141, 17, "#d8202a", SANS, "900", 1.2, stroke="#ffffff", sw=1)


@fl("Indian River Lagoon")
def indian_river(k):
    k.face = k.lin([(0, "#bfe8e0"), (.5, "#5ab8b0"), (1, "#2a8a8a")])
    k.add(grass(150, "#3a8a4a", 40, 26), g(fish("#a8a88a", "#e8e8d8", "#6a6a4a", 90), 10, 58, 1.0))
    frame(k, "#2a7a3a", stroke="#ffffff", sw=1)
    five(k)
    k.tag("Indian River Lagoon", 140, 14, "#2a7a3a", SANS, "800", 0, stroke="#ffffff", sw=.6)


@fl("Protect Florida Springs")
def florida_springs(k):
    k.face = k.lin([(0, "#e8f4fa"), (.5, "#a8d8f0"), (1, "#5aa8d8")])
    k.add(path("M0 40 C40 30 60 60 100 50 C140 40 160 70 200 56 C240 44 270 60 300 52 L300 150 L0 150 Z",
               "#5aa8d8", .6),
          path("M150 48 C164 52 170 66 166 82 C176 92 178 104 170 110 C160 106 154 100 150 92 C146 100 140 106 130 110 "
               "C122 104 124 92 134 82 C130 66 136 52 150 48 Z", "#1f3f8a"),
          rect(0, 0, 300, 10, "#1f3f8a", opacity=.6))
    frame(k, "#1f3f8a")
    split(k, INK, y=110, size=60)
    k.tag("Protect Florida Springs", 140, 12, "#c8e8f8", SANS, "700", 0, "italic")


@fl("Protect Florida Whales")
def florida_whales(k):
    k.face = k.lin([(0, "#2a4a8a"), (.5, "#3a6ab0"), (.62, "#1f3f7a"), (1, "#5a9ad8")])
    k.add(circle(52, 60, 30, "#f2f6fa", .9), rect(0, 96, 300, 54, "#2a5aa0", opacity=.7),
          g(whale_tail(INK), 14, 50, .8))
    frame(k, "#c8d8e8", stroke="#1f2f5a", sw=1.4)
    five(k)
    k.tag("PROTECT FLORIDA WHALES", 141, 12, "#ffffff", SANS, "800", .4, "italic")


@fl("Protect Marine Wildlife")
def marine_wildlife(k):
    k.face = k.lin([(0, "#1f3f6a"), (.5, "#0e1e3a"), (1, "#0a1428")], x2=1, y2=0)
    k.add(rect(0, 0, 110, 150, "#2a6ab0", opacity=.6), g(dolphin("#8aa8c0", "#e0eaf2"), 2, 70, .95),
          path("M10 30 C30 20 60 24 90 30 C60 34 30 36 10 30 Z", "#5ab0e0", .6),
          rect(0, 124, 300, 26, "#0e1e3a", opacity=.8))
    frame(k, "#ffffff")
    five(k, "#ffffff")
    k.tag("PROTECT MARINE WILDLIFE", 140, 12, "#ffffff", SANS, "700", .4)


@fl("Protect Our Oceans")
def our_oceans(k):
    k.face = k.lin([(0, "#3a9ae0"), (.6, "#2a7ac8"), (1, "#1f5ab0")])
    k.add(g(path("M4 30 C10 6 40 0 66 10 L92 2 L86 22 L94 42 L66 34 C40 46 10 46 4 30 Z", "#e8d82a") +
            path("M4 28 C10 10 36 4 56 12 C40 16 20 20 4 28 Z", "#2ab08a") +
            path("M20 8 C34 0 52 0 64 8 Z", "#2a9ab0") + circle(14, 22, 2.4, INK), 20, 50, .95))
    frame(k, "#ffffff")
    five(k)
    k.tag("Protect Our Oceans", 128, 12, "#ffffff", SANS, "700", 0, "italic", x=110)


@fl("Protect Our Reefs")
def our_reefs(k):
    k.face = k.lin([(0, "#e8f6f8"), (.6, "#bfe8ec"), (1, "#8ad0d8")])
    k.add(path("M10 120 C8 100 20 92 16 80 C24 84 26 92 30 86 C34 78 28 66 36 62 C40 72 40 82 46 80 "
               "C52 78 48 66 56 64 C60 74 56 92 66 120 Z", "#e8862a"),
          path("M40 120 C40 104 46 96 44 88 C52 92 54 100 58 98", "none", stroke="#c8402a", sw=3),
          circle(70, 64, 5, "#f2d23a"), circle(84, 80, 4, "#2a6ab0"), circle(30, 50, 4, "#e8402a"),
          rect(0, 124, 300, 18, "#ffffff", opacity=.9), rect(8, 126, 22, 14, "#d8202a"),
          line(8, 126, 30, 140, "#ffffff", 3))
    frame(k, "#2a4a8a")
    five(k, "#2a4a8a")
    k.tag("Protect Our Reefs", 137, 14, "#2a4a3a", SANS, "800", 0)


@fl("Protect the Panther")
def protect_panther(k):
    k.face = k.lin([(0, "#3a4a2a"), (.5, "#2a3a1a"), (1, "#1a2410")])
    k.add(tree_line(60, "#4a5a3a", 12), "".join(line(8 + i * 22, 0, 10 + i * 22, 110, "#1a1a10", 2, .6)
                                                for i in range(14)),
          g(panther("#c8a070", "#5a3a1a"), 4, 64, .95), rect(0, 124, 300, 26, "#1a2410", opacity=.8))
    frame(k, "#ffffff")
    five(k, "#ffffff")
    k.tag("PROTECT THE PANTHER", 140, 12, "#ffffff", SANS, "800", .8)


@fl("Save Our Seas")
def save_our_seas(k):
    k.face = k.lin([(0, "#bfe4f2"), (.5, "#7ac0e0"), (1, "#2a7ab0")])
    k.add(rays(40, -10, "#ffffff", 7, 70, 180, .35), g(shark(), 6, 66, 1.0, rotate=-12),
          rect(0, 126, 300, 24, "#1f5a9a", opacity=.7))
    frame(k, "#f2d23a", stroke="#1f3f8a", sw=1.6, style="italic")
    five(k)
    k.tag("SAVE OUR SEAS", 142, 15, "#f2d23a", SANS, "800", 1, stroke="#1f3f8a", sw=.8)


@fl("Protect the Gopher Tortoise")
def gopher_tortoise(k):
    k.face = k.lin([(0, "#f2e8c8"), (.6, "#e8d8a8"), (1, "#b8a06a")])
    k.add(grass(110, "#8a9a5a", 30, 20), rect(0, 108, 300, 42, "#d8c08a", opacity=.7),
          g(tortoise("#8a7a5a", "#4a3a2a"), 6, 60, 1.35))
    frame(k, INK)
    five(k)
    k.tag("PROTECT THE GOPHER TORTOISE", 139, 8.5, "#3a3020", SANS, "800", .6)


@fl("Protect Biscayne Bay")
def biscayne_bay(k):
    k.face = k.lin([(0, "#e8508a"), (.25, "#f2a04a"), (.45, "#f6e05a"), (.62, "#3ab0d8"), (1, "#1f7ab8")])
    k.add(g(palm(0, 100, 70, "#1a3a1a"), 0, 0), g(palm(0, 100, 56, "#1a3a1a"), 16, 0),
          rect(26, 66, 40, 20, "#c84a2a"), poly([(22, 66), (46, 54), (70, 66)], "#8a2a1a"),
          "".join(line(30 + i * 12, 86, 30 + i * 12, 104, INK, 1.4) for i in range(4)),
          rect(0, 126, 300, 18, "#ffffff", opacity=.85))
    frame(k, INK)
    five(k)
    k.tag("PROTECT BISCAYNE BAY", 139, 11, INK, SANS, "800", .8)


@fl("Save Wild Florida")
def save_wild_florida(k):
    k.face = k.lin([(0, "#d8ecd8"), (.6, "#bfe0d0"), (1, "#8ac0b0")])
    k.add(g(butterfly("#3a7ab8", INK), 10, 18, 1.3), sh.flower_spray(20, 110, "#f2d23a", 5, 2),
          rect(0, 124, 300, 26, "#2a7ac0"))
    frame(k, "#ffffff", stroke="#5a7a6a", sw=1)
    five(k)
    k.tag("SAVE WILD FLORIDA", 141, 13, "#ffffff", SANS, "700", 1)


@fl("Tampa Bay Estuary")
def tampa_bay_estuary(k):
    k.face = k.lin([(0, "#3ab09a"), (.5, "#5ac0a8"), (1, "#2a8a7a")])
    k.add(rays(150, -10, "#ffffff", 13, 150, 200, .2), g(tarpon(), 0, 70, .95, rotate=-35))
    frame(k, "#ffffff", stroke="#2a6a5a", sw=1)
    five(k)
    k.tag("Tampa Bay Estuary", 140, 15, "#3a2a1a", SERIF, "700", 0)


@fl("Trees are Cool")
def trees_are_cool(k):
    k.face = k.lin([(0, "#f2a03a"), (.5, "#e87a2a"), (.75, "#3a6a3a"), (1, "#2a4a2a")])
    k.add(g(oak("#3a2a1a", "#2a4a1a"), -10, 30, 1.0), hills(118, "#3a5a2a", 6))
    frame(k, "#f2d23a", stroke="#5a3a1a", sw=1)
    five(k)
    k.tag("Trees are Cool", 140, 14, "#f2d23a", SANS, "800", 0, stroke="#3a2a1a", sw=.6)


@fl("Wildlife Foundation of Florida")
def wildlife_foundation(k):
    k.face = k.lin([(0, "#f6e8a0"), (.5, "#f2d870"), (1, "#c8d0a8")])
    k.add(grass(150, "#8a9a5a", 40, 26),
          g(sh.buck("#8a6a4a", "#d9c4a0", "#f2ead8"), 2, 30, 1.4))
    frame(k, INK)
    five(k, "#d8202a")
    k.tag("Wildlife Foundation of Florida", 139, 10, "#3a3a2a", SANS, "700", 0)


@fl("Save the Bees")
def save_the_bees(k):
    k.face = "#c88a3a"
    hexes = ""
    for r in range(8):
        for c in range(16):
            x, y = c * 20 + (10 if r % 2 else 0), r * 18
            hexes += poly([(x + 10, y), (x + 19, y + 5), (x + 19, y + 15), (x + 10, y + 20), (x + 1, y + 15),
                           (x + 1, y + 5)], "none", stroke="#a86a2a", sw=1.2)
    k.add(hexes, sh.sunflower(150, 100, 14, "#ffffff", "#f2c230"), sh.sunflower(166, 82, 10, "#ffffff", "#f2c230"),
          g(sh.bee(), 134, 46, 1.2))
    frame(k, INK)
    split(k, INK, y=110, size=62)
    k.tag("Save The Bees", 141, 15, INK, SCRIPT, "700", 0)
