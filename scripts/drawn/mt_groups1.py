"""Montana's sponsored plates, pages 1 and 2 of the state's list."""

import insignia as ins
from clubs import donate_life
from fitted import fit
from kit import OLDSERIF, SANS, circle, ellipse, g, path, rect, star
from lettering import lab
from mt import BRUSH, CON, COPPER, DK, FAT, H, MY, ROUND, SCRIPT, SLAB, T, WEST_, montana, plate
from northwest import ANGLER, BULL, GRIZ, INK, LION, RIDER, SKULL, WHITE, angler, blooms, border, bull, clouds, conifer, flag, griz, heart, horse, lion, meadow, montana as outline, packer, peaks, put, rider, skull, spires, stars
from varsity import word

X = lambda a, b, **kw: dict(x0=a, x1=b, **kw)
XD = lambda a, b, **kw: X(a, b, fill=DK, **kw)
XI = lambda a, b, **kw: X(a, b, fill=INK, **kw)

# ------------------------------------------------------------------ page 1

def pow_disc(cx, cy, c=WHITE, dk="#3d4042"):
    """The POW/MIA emblem as a disc: a bowed head, a watchtower, words above and below."""
    b = circle(0, 0, 29, c) + path("M-6 29C-8 16 -2 10 4 6C0 4 -2 0 0 -4L-3 -9L2 -14C6 -22 20 -22 24 -12C27 -2 22 4 20 8C24 14 26 18 26 14A29 29 0 0 1 -6 29Z", dk)
    b += path("M-22 14L-19 -8H-12L-9 14M-21 4H-10M-22 14L-11 4M-9 14L-20 4M-22 -8H-9V-15H-22ZM-24 -15L-15.5 -20L-7 -15Z", "none", stroke=dk, sw=1.4) + T("POW ★ MIA", 17, c, 62, x=0, y=-34, family=CON)
    return g(b + ins.arc_text("YOU ARE NOT FORGOTTEN", 34.6, 180, 6.4, c, span=130, family=SANS, inside=True), cx, cy)


plate("Veterans Monument", "#3d4042", pow_disc(34, 80), H(WHITE, 156, 150, 30, 34, OLDSERIF, "400"), X(90, 280),
      T("DUTY ★ HONOR ★ COUNTRY", 19, WHITE, 170, x=149, y=139, family=SLAB, weight="800") + rect(64, 122.4, 170, .9, WHITE) + rect(64, 142.4, 170, .9, WHITE))

plate("Veterans Navigation Network", [(0, "#0c1a2c"), (.4, "#1d4a6a"), (.8, "#3f86ae"), (1, "#5aa0c4")],
      stars(60, 0, 0, 300, 70, seed=4, r=(.3, .9)) + path("M0 0H24L30 40L40 62L36 84L52 104L60 124L74 150H0Z", "#070a10") + spires(76, 300, 152, 24, 74, "#070c14", 9, 5) + put(skull("#8f969e", "#10141c", "#22262e"), SKULL, 50, 74, w=112),
      H(), X(86, 268, y=66, h=54))

plate("Vital Ground Foundation", [(0, "#4ab0e4"), (.45, "#d8eef8"), (.75, "#f4f8f6"), (1, "#8fbf6a")],
      peaks(0, 300, 122, 104, 22, 4, "#5f86ae", WHITE) + rect(0, 120, 300, 30, "#7fae5a") + path("M0 126C90 118 200 130 300 124V136H0Z", "#5aa0c8") + spires(196, 300, 128, 10, 34, "#2f5a34", 14, 6) + spires(0, 90, 126, 6, 14, "#3a6a3a", 9, 3) +
      put(griz("#a8562a", "#d88a4a", "#7a3a1c", False), GRIZ, 140, 74, w=224, flip=True) + blooms(40, 0, 132, 300, 146, ("#e8d84a", "#d85a6a", WHITE), 3, (.8, 1.6)) + rect(2, 2, 296, 146, "none", rx=13, stroke="#2a86c8", sw=2.4) + rect(4, 4, 292, 142, "none", rx=11, stroke=WHITE, sw=1.4),
      H("#c8743a", 166, 150, 30, 30, COPPER, "800", INK, 2.4), XI(64, 238, y=50, h=60), T("VITALGROUND.ORG", 17, "#f2f4ee", 158, x=150, y=139, family=ROUND, stroke="#2a4a34", sw=2.6))

plate("Walleyes Unlimited of Montana", [(0, "#a8a48e"), (.5, "#cfc9b4"), (1, "#a39c84")],
      path("M0 40C60 60 110 100 160 150H60C50 110 20 80 0 70Z", "#8a836a", .5) + path("M0 110C50 100 90 60 130 0H160C120 70 70 120 0 130Z", "#958e76", .5) +
      g(path("M0 26C30 4 80 0 116 20L136 6L134 28L138 48L114 34C80 52 30 48 0 26Z", "#7a7238", stroke="#3f3a1c", sw=1) + path("M4 28C34 46 80 48 112 32C80 38 40 38 4 28Z", "#e8dcae") + path("M36 8L56 -10L72 6ZM78 8L92 -4L100 14Z", "#6a6230", stroke="#3f3a1c", sw=.8) + circle(13, 22, 3.4, "#e8d88a", stroke=INK, sw=1), 146, 64, 1.05, rotate=-12) +
      path("M272 22C282 18 288 24 284 30L278 32Z", "#d8a030", stroke="#5a3a1c", sw=.8) + put(angler("#23241f", False), (0, 0, 32, 60), 16, 124, h=34) + put(angler("#23241f"), (0, 0, 54, 60), 34, 130, h=26) + ellipse(24, 146, 34, 8, "#23241f"),
      H("#e8742a", 162, 152, 28, 28, SLAB, "800", "#2f7a3c", 3), XD(60, 250), T("Walleyes Unlimited of Montana", 11.4, "#f0a83a", 170, x=150, y=133, stroke="#4a3a1c", sw=1.8) + T("Take a Kid Fishing!", 10.6, "#f0a83a", 104, x=150, y=145, stroke="#4a3a1c", sw=1.8), low=True)

plate("Warriors & Quiet Waters Foundation", "#08090b", peaks(0, 300, 118, 30, 9, 12, "#4a5054", None, "#30363a") + peaks(0, 300, 150, 76, 11, 3, "#3b4145", None, "#262b2f") + spires(0, 74, 152, 16, 44, "#030405", 8, 3) + spires(70, 300, 152, 8, 24, "#030405", 7, 9), H(weight="600"), X(60, 244, y=51), bolts=WHITE)


def exchange(k):
    return (peaks(0, 110, 60, 16, 7, 3, "#a5bcdc", "#e9f0f8") + path("M0 62C80 50 200 66 300 50V100H0Z", "#cfdc98") + blooms(60, 215, 34, 290, 50, ("#7aa06a", "#c89a6a", "#94b47a"), 2, (3, 6)) + path("M110 74C160 70 200 84 160 92C200 104 240 100 300 112V122C220 112 150 110 128 94C150 88 130 80 110 80Z", "#a8cfe4") +
            path("M0 112C80 96 200 120 300 116V150H0Z", "#d8c089") + g(path("M0 30L24 8L62 0L92 18V48H4Z", "#c98a5a") + path("M-4 32L22 6L36 22L32 34ZM22 6L62 -2L98 22L36 22Z", "#8a6a5a") + rect(12, 32, 12, 16, "#6a4a3a") + rect(52, 28, 14, 20, "#8a5a3a"), 14, 100))


plate("Western Sustainability Exchange", [(0, "#a9cdea"), (.4, "#eef3e4"), (.7, "#dfe2a0"), (1, "#c9ab7a")], exchange,
      T("M", 44, "#cf2a22", 32, x=90, y=32, family=OLDSERIF, weight="900") + T("ONTANA", 30, "#cf2a22", 128, x=171, y=31, family=OLDSERIF), XD(76, 236, y=39, h=66, s=6.4), T("Sustaining The Legacy", 17, "#2f3338", 146, x=151, y=122, family=BRUSH), low=True)


def meadowlark(s=1):
    """A western meadowlark singing, facing right; 44 wide, 66 tall."""
    return g(path("M6 62L2 40C2 22 14 10 26 8C34 6 40 12 38 20L34 26C40 38 34 54 22 60L10 66Z", "#8a744a", stroke=INK, sw=1) + path("M24 14C34 12 38 20 34 26C40 38 34 52 24 56C16 44 18 26 24 14Z", "#f2d02a") + path("M22 26C28 34 34 34 36 28L34 38C28 42 22 36 20 32Z", INK) +
             path("M36 13L52 4L38 17ZM37 18L50 16L37 21Z", INK) + circle(31, 13.4, 1.6, INK) + path("M8 34L18 32M6 42L17 40M6 50L16 49", "none", stroke=INK, sw=1.6) + path("M20 60V68M26 57V66", "none", stroke="#6a4a2a", sw=1.4), 0, 0, s)


def bitterroot(cx, cy, r, c="#f08ac0", dk="#c84a90", eye="#f4d04a", n=11):
    """A bitterroot, the state flower, from above."""
    leaf = path(f"M0 0C-{r * .26:.1f} -{r * .4:.1f} -{r * .2:.1f} -{r * .86:.1f} 0 -{r}C{r * .2:.1f} -{r * .86:.1f} {r * .26:.1f} -{r * .4:.1f} 0 0Z", c, stroke=dk, sw=.7)
    return g("".join(g(leaf, rotate=round(i * 360 / n)) for i in range(n)) + circle(0, 0, round(r * .2, 1), eye) + circle(0, 0, round(r * .32, 1), "none", stroke=dk, sw=.7), cx, cy)


plate("Wild Montana", [(0, "#a8d4cf"), (.35, "#e6eecb"), (1, "#f0e8b8")],
      peaks(180, 300, 40, 12, 7, 3, "#cfe4e4", WHITE) + peaks(60, 300, 80, 34, 9, 5, "#9fc8b4", o=.7) + path("M14 0C34 30 50 60 60 96L76 150H0V0Z", "#7a5a34") + path("M20 0L30 40L54 100", "none", stroke="#4a341c", sw=3) + "".join(path(f"M{x} {y}l-14 -12M{x} {y}l-2 -18M{x} {y}l12 -14M{x} {y}l16 -4M{x} {y}l-18 -2", "none", stroke="#3f6a34", sw=1.6) for x, y in ((14, 18), (44, 14), (70, 20), (60, 8), (28, 34))) + g(meadowlark(), 14, 26, 1.1) +
      path("M150 134C170 116 210 116 226 132L230 150H146Z", "#b8925a") + put(griz("#a07a46", "#c8a468", "#7a5a30"), GRIZ, 190, 126, w=56, flip=True) + spires(120, 156, 150, 14, 28, "#4a6a3a", 9, 2) + spires(236, 300, 148, 14, 30, "#3f6238", 9, 4) + "".join(path(f"M40 150Q{x} {130 - abs(x - 60) * .1} {x + 14} 118", "none", stroke="#2f5a2c", sw=2) for x in range(30, 100, 9)) + bitterroot(40, 128, 25) + bitterroot(16, 118, 17),
      H(WHITE, 154, 151, 30, 34, CON, "800", INK, 3.4), XI(78, 280, s=5.6, chars="KTM.247"), T("WILDERNESS", 18, WHITE, 94, x=154, y=139, family=CON, stroke=INK, sw=3), low=True)

plate("Windhorse Equine Learning", "#5a2f8a",
      "".join(path(f"M{x} 0H{x + 17}V14H{x}Z", c, stroke=INK, sw=1.4) for x, c in zip(range(0, 300, 17), ("#e8a82a", "#1f7ab0", "#c8342a", "#2f9a8a") * 5)) + "".join(path(f"M{x} 150L{x + 11} 134L{x + 22} 150Z", c, stroke=INK, sw=1.4) for x, c in zip(range(0, 300, 22), ("#c8342a", "#e8a82a", "#1f7ab0", "#6a3a9a") * 4)) + rect(262, 14, 38, 120, "#c8342a", stroke=INK, sw=1.6) + "".join(path(f"M262 {y}L300 {y + 12}V{y + 26}L262 {y + 18}Z", c, stroke=INK, sw=1.4) for y, c in ((18, "#e8a82a"), (56, "#1f7ab0"), (92, "#e8a82a"))) + path("M100 60L150 26L210 52L262 30V120H100Z", "#7a4ab0", stroke=INK, sw=1.4) + circle(150, 60, 16, "#f2c43a") +
      g(horse("#a86a3c", "#1c1412", None, "#1c1412"), 6, 12, 1.52) + circle(66, 60, 8, "#e8d04a", stroke=INK, sw=1.6) + ellipse(66, 60, 4, 5, INK) + "".join(circle(x, y, 1.9, "#4a5a9a") for x, y in ((30, 74), (40, 84), (28, 92), (44, 98), (36, 108), (52, 92))) + path("M8 20L18 42L14 58L6 40Z", WHITE, stroke=INK, sw=1) + path("M8 52L16 60L12 74Z", "#3aa0c8", stroke=INK, sw=1),
      H(weight="600", x=150, w=162), X(100, 276, y=44, h=62), rect(104, 118, 170, 15, INK) + T("Windhorse Equine Learning", 11, WHITE, 152, x=192, y=129.6))

plate("Yaak Valley Forest", [(0, "#4a8a9a"), (.5, "#9fb87a"), (1, "#3f7a34")],
      rect(0, 96, 300, 54, "#4f8f3c") + "".join(rect(x, 0, w, 60 + w * 4, c) for x, w, c in ((8, 9, "#8a4f2c"), (26, 16, "#a05a30"), (62, 7, "#7a452a"), (84, 14, "#8f5230"), (120, 8, "#7a452a"), (142, 12, "#9a5630"), (184, 7, "#7a452a"), (206, 14, "#8f5230"), (238, 9, "#7a452a"), (262, 18, "#a05a30"), (288, 8, "#7a452a"))) +
      blooms(120, 0, 88, 300, 118, ("#3f7a34", "#6aa84a", "#2f6a2c", "#8fbf5a"), 6, (3, 7)) + put(bull("#b8743c", "#8a5228", "#e8d0a0"), BULL, 52, 98, h=36) + rect(0, 126, 90, 9, "#8a7a68", rx=4) + fit("shapes.bear", 262, 112, w=34) + meadow(0, 300, 146, "#2f6a2c", 3, 12, 90),
      H(weight="500"), X(118, 294), T("Saving Montana Forests - Yaak", 11.6, WHITE, 146, x=150, y=138, weight="400", stroke="#23401c", sw=1.6))

plate("Yellowstone Forever", [(0, "#4a4a2c"), (.35, "#6a6238"), (.5, "#b89a78"), (1, "#a86a3a")],
      spires(80, 300, 40, 6, 16, "#3a3f22", 6, 4) + path("M60 92C130 66 230 66 300 84V130C220 140 120 138 60 124Z", "#e8722a") + path("M66 94C130 72 230 72 296 88V122C220 132 130 130 66 116Z", "#f2c02c") + path("M74 98C130 78 220 78 270 92C290 104 230 122 170 122C120 122 84 114 74 98Z", "#2fa08a") + path("M84 100C130 84 210 84 250 96C260 106 210 116 166 116C126 116 92 110 84 100Z", "#2a86c8") +
      g(path("M0 20C10 -6 50 -6 64 20C74 40 74 70 66 96C62 116 44 132 30 134C12 130 4 110 -4 96Z", "#4a3424") + path("M0 20C10 -6 50 -6 64 20C72 34 74 50 72 62C50 34 24 34 0 60Z", "#6a4c34") + path("M12 34C-2 26 -2 12 8 2C6 16 14 22 26 24Z", "#d8ccb0", stroke="#6a5a44", sw=.8) + ellipse(46, 60, 3, 2.4, INK) + path("M44 108C52 102 64 102 68 108C66 120 52 122 44 116Z", INK), -2, 22, .95),
      H(x=152), X(86, 276), T("YELLOWSTONE NATIONAL PARK", 8.4, WHITE, 126, x=150, y=141, weight="400", stroke="#4a2a14", sw=1.2))

plate("Yellowstone Wildlife Sanctuary", [(0, "#8fb4dc"), (.4, "#a8b8c8"), (.6, "#a8a04a"), (1, "#b8a83a")],
      peaks(0, 300, 76, 4, 9, 22, "#7f93b4", "#e8eef4", "#5f7498") + spires(0, 300, 92, 8, 26, "#5a6a2c", 9, 3, 110) + blooms(70, 0, 112, 220, 148, ("#d8402a", "#e8a83a", "#c8b83a", "#8aa03a"), 5, (1.2, 2.6)) + put(lion(), LION, 252, 80, h=96) + path("M206 150C210 124 222 112 234 118L252 128L274 116C288 112 300 124 300 150Z", "#c08f5e"),
      H("#f4d8c8", 162, 152, 31, 36, CON, "800", "#5a4a4a", 2), X(12, 200), T("YELLOWSTONE WILDLIFE SANCTUARY", 15, "#4a9a2c", 172, x=150, y=140, family=CON, stroke="#1c3a10", sw=2), low=True)

plate("Youth Overcoming Life's Obstacles", "#050505", spires(-4, 306, 152, 20, 52, WHITE, 12, 8) + rect(0, 143, 300, 8, WHITE), H(weight="600", w=162), X(60, 242, y=39, h=66))

plate("ZooMontana", "#060606", put(__import__("varsity").tiger_face("#d8862e", "#0c0a08", "#efe6d8", "#d8b04a"), (-49, -44.5, 98, 93.5), 48, 80, h=112, opacity=.95) + path("M-10 0H20C10 50 10 100 30 150H-10Z", "#060606", .75) + path("M70 20C92 60 92 110 60 150H110V10Z", "#060606", .85),
      H("#8f8f8f", 150, 150, 29, 32, CON, "800"), X(100, 290, y=43, h=66), T("ZooMontana", 25, "#a8a8a8", 128, x=150, y=140, family=CON))

plate("Wildlife Crossings - MT FWP", [(0, "#cdd9e4"), (.4, "#d9b8a8"), (.7, "#a8c0d4"), (1, "#7f9fb8")],
      peaks(0, 300, 92, 20, 8, 9, "#d8a08c", "#f0d4c4", "#8a90a8") + peaks(0, 300, 110, 74, 13, 4, "#9fb4c8", o=.8) + spires(0, 300, 116, 8, 22, "#5f7f92", 10, 5) + path("M0 112C70 100 110 112 150 108C200 100 250 116 300 108V150H0Z", "#e4edf4") + path("M126 134C132 106 206 106 214 134Z", "#5a6a78") + path("M140 150C146 116 196 116 204 150Z", "#3f4c58") + path("M150 150C156 124 188 124 196 150Z", "#c8d4dc") + put(bull("#9a6a40", "#6a4630", "#4a3424", "#5a3a28"), BULL, 28, 80, h=66),
      H(INK, 150, 150, 27, 32, SLAB, "800"), X(74, 258, y=43, h=64, edge="#5a7088", ew=.6), T("WILDLIFE CROSSINGS - SAFE TRAVELS", 11.6, WHITE, 236, x=150, y=128, family=ROUND, stroke=INK, sw=2.4))

plate("Selway Bitterroot Frank Church Foundation", [(0, "#6f95c4"), (.4, "#c4a89a"), (1, "#7f9a6a")],
      peaks(0, 300, 84, -8, 9, 14, "#c87a48", "#e8b078", "#6a5a7a") + spires(0, 300, 98, 18, 40, "#3f5a50", 12, 5) + blooms(90, 30, 50, 90, 96, ("#e8b82a", "#f2d04a", "#c89a1c"), 6, (3, 6)) + blooms(70, 230, 46, 280, 96, ("#e8b82a", "#f2d04a", "#c89a1c"), 7, (3, 6)) + path("M0 96H300V150H0Z", "#7a8a74") + path("M0 104C90 96 200 112 300 100V122H0Z", "#94a49a") +
      put(bull("#7a5a3c", "#4a3626", "#d8c4a0", "#4a3020"), BULL, 70, 110, h=68) + put(bull("#8a6844", "#4a3626", "none", "#5a3c28"), BULL, 128, 122, h=50) + put(bull("#8a6844", "#4a3626", "none", "#5a3c28"), BULL, 164, 124, h=46, flip=True) + put(bull("#8a6844", "#4a3626", "none", "#5a3c28"), BULL, 216, 122, h=48),
      H(), X(92, 276), T("THE WILDEST PLACE", 11.6, WHITE, 144, x=150, y=147, weight="400", stroke="#3a4a3c", sw=1.4))


def donate(k):
    leaves = ("#1f6a5a", "#2f8a4a", "#5f3a8a", "#c8408a", "#e8602a", "#f2a03a")
    b = "".join(g(path("M0 0C-6 -8 -5 -18 0 -24C5 -18 6 -8 0 0Z", leaves[i % 6]), x, y, 1, rotate=r) for i, (x, y, r) in enumerate([(x, 150, -40 + (x * 7) % 80) for x in range(0, 300, 13)] + [(x, 0, 150 + (x * 5) % 70) for x in range(6, 90, 14)] + [(x, 0, 150 + (x * 5) % 70) for x in range(232, 300, 14)]))
    wing = path("M0 0C-14 -24 -30 -22 -26 -4C-24 8 -10 8 0 4C-10 12 -14 26 -4 24C2 20 2 8 0 0Z", "#4ab0e0", stroke="#1c5a8a", sw=1.4)
    return b + bitterroot(20, 118, 24, "#f07a4a", "#a83a2a", "#5a2a1c", 9) + bitterroot(284, 56, 24, "#c86ab8", "#6a2a7a", "#f2c04a", 7) + g(wing + g(wing, s=-1, sy=1) + ellipse(0, 6, 1.8, 14, INK), 26, 54, 1.05, rotate=14)


plate("Serve Montana - Donate Life", [(0, "#d8c4ec"), (.35, WHITE), (1, "#c4dc6a")], donate, H(WHITE, 158, 150, 32, 39, MY, "600", INK, 3), XI(60, 236), put(donate_life("#6ab0e0", "#a8cc5a"), (-23, -22.5, 46, 45.1), 278, 127, w=36) + heart(72, 139.6, 10, "#e02a2a") + heart(228, 139.6, 10, "#e02a2a") + T("ORGAN, EYE & TISSUE DONATION SAVES LIVES", 8, INK, 140, x=150, y=142))


def red_line_state(k):
    k.defs.append(f'<clipPath id="{k.id("st")}">{outline(27, 16, 244, 122, WHITE)}</clipPath>')
    return g(flag(27, 16, 244, 105, "#6a5f58", "#3f3c3c", "#4a4542", "#7d7670", (7, 5), .42) + rect(27, 81, 244, 9.6, "#d42a30") + rect(27, 120, 90, 20, "#4a4340"), 0, 0).replace("<g>", f'<g clip-path="url(#{k.id("st")})">', 1) + outline(27, 16, 244, 122, "none", stroke="#d8d4d0", sw=1)


plate("Somers Volunteer Firefighters Association", "#413d3c", red_line_state, H(), X(74, 256))


def mental(k):
    hand = lambda x, y, s, c, r: g(path("M-7 24L-9 4L-15 -6C-16 -10 -12 -12 -10 -8L-6 -2L-8 -18C-8 -22 -4 -22 -3 -18L-1 -5L0 -22C0 -26 5 -26 5 -22L5 -5L8 -18C9 -22 13 -21 12 -17L10 -3L14 -10C16 -13 19 -11 18 -7L11 8L9 24Z", c), x, y, s, rotate=r)
    return border(16, 5, 278, 138, INK, 2, top=(68, 232), foot=(150, 210)) + ellipse(278, 88, 62, 60, "#62b33f") + hand(262, 78, 1.1, WHITE, -14) + hand(284, 104, 1.3, "#dff0d4", -8) + hand(238, 112, .9, WHITE, -24) + path("M0 122C16 108 34 118 44 134V150H0Z", "#62b33f") + circle(24, 40, 4, "none", stroke="#8fc46a", sw=1) + circle(46, 28, 3, "none", stroke="#8fc46a", sw=1) + circle(58, 18, 4, "#62b33f")


plate("South Central Montana Regional Mental Health Center", "#fefefe", mental, H(INK), XI(60, 244, y=39, h=64), rect(78, 113, 32, 24, "#62b33f", rx=2) + T("988", 17, WHITE, 26, x=94, y=131.4) + T("MENTAL HEALTH AWARENESS", 11.4, INK, 138, x=183, y=121.6) + T("SUPPORTING OUR COMMUNITIES AND FUTURE", 6, INK, 132, x=183, y=130) + T("#EndtheStigma", 9.4, INK, 70, x=155, y=143), bolts=INK)

plate("South Kalispell Volunteer Firefighter Association", "#393b3d", rect(0, 65, 300, 30, "#d8262c") + rect(0, 72, 300, 16, "#2f2a2c") + rect(0, 75, 300, 10, "#1f1c1e"), H(weight="700", w=160), X(54, 246))

plate("Stafford Animal Shelter", [(0, "#f6b48a"), (.5, "#f8dcc4"), (1, "#d8dce8")],
      circle(52, 62, 38, "#fbf4e6") + put(fit("motifs.paw_print", 0, 0, h=20, c="#d8cbb4"), (-10, -10, 20, 20), 58, 40, h=22) + path("M0 112L110 78L170 56L230 22L262 14L300 40V150H0Z", "#a9aed6") + path("M0 122C100 104 200 128 300 112V150H0Z", "#9fbfb4") + path("M252 98C250 82 252 64 262 58C264 48 276 44 280 52L276 58C284 68 288 88 284 104L276 106L272 92L266 106H256Z", "#f2c096"),
      H("#e08a5c", 170, 154, 32, 36, OLDSERIF, "400", "#5a5a6a", 1), XI(80, 244, y=41, h=66, s=6.2), T("ADOPT A FRIEND FOR LIFE", 14, "#a8543a", 172, x=153, y=138, family=OLDSERIF, stroke="#f6e4d4", sw=1.4), low=True)

plate("Sustainable Montana", "#fdfdfd", peaks(-20, 320, 150, 34, 9, 31, "#c6c7c9", WHITE, "#a4a6a9") + heart(13, 14, 19, "#8f9193") + T("406", 17, INK, 28, x=37, y=21, family=FAT), H(INK, 156, 150, 31, 33, ROUND, "800"), XI(54, 250, y=66))

plate("Sweet Grass Community Foundation", [(0, "#b8a8ac"), (.3, "#8a8084"), (.6, "#3a3a3c"), (1, "#2f3032")], peaks(0, 300, 62, 28, 13, 6, "#4a4a4c", "#eceef0", "#2f3032") + spires(0, 300, 82, 4, 10, "#1f2022", 6, 5, 96), H(INK, 158, 152, 27, 32, SLAB, "500"), X(54, 246, y=56, h=68), T("BIG SKY COUNTRY", 15, "#dcdee0", 158, x=150, y=143, weight="800"))

plate("The Way Home MT", [(0, "#7fa3dc"), (.45, "#dfe8f6"), (.7, WHITE), (1, WHITE)], path("M68 24C40 22 20 22 9 20C10 34 16 46 22 56C28 68 32 74 26 84L30 100L46 112C48 124 60 128 78 126L80 120L138 122", "none", stroke="#1d4f8f", sw=2.6, cap="round", join="round"), H(DK), XD(70, 250, y=34, h=66), T("The Way Home", 27, "#1d4f8f", 142, x=213, y=137, family=BRUSH, weight="700"))


def pink_rope(k):
    r = "".join(f"M{x} 3.4l5 5" for x in range(6, 294, 6)) + "".join(f"M{x} 141.6l5 5" for x in range(6, 294, 6)) + "".join(f"M3.4 {y}l5 5M291.6 {y}l5 5" for y in range(8, 140, 6))
    return (path("M4 28C100 0 200 0 296 28V6H4Z", "#c04a9a", .9) + peaks(0, 300, 124, 96, 11, 5, "#c9a8dc") + peaks(0, 300, 142, 118, 13, 8, INK, floor=142) + path("M130 24C112 44 150 62 152 84C154 104 170 110 172 128M152 26C176 40 138 66 138 90", "none", stroke="#e8a8cc", sw=7, cap="round") +
            rect(6, 6, 288, 138, "none", rx=10, stroke=INK, sw=6.4) + rect(6, 6, 288, 138, "none", rx=10, stroke="#f2e02a", sw=5) + path(r, "none", stroke=INK, sw=.9) + rect(17, 44, 40, 30, INK) + T("TOUGH", 9, "#f08ac0", 32, x=37, y=54, family=SLAB) + T("ENOUGH", 9, "#f08ac0", 32, x=37, y=63, family=SLAB) + T("TO WEAR PINK", 5, WHITE, 32, x=37, y=71) + T("MONTANA", 14, "#f2e02a", 50, x=36, y=94, family=SLAB, stroke=INK, sw=1.6))


plate("Tough Enough to Wear Pink of Montana", WHITE, pink_rope, H("#3a3326", 128, 150, 32, 28, SLAB, "800", "#c8b98a", 1), XI(72, 250, y=46, h=62), low=True)

# ------------------------------------------------------------------ page 2

plate("Two Percent for Conservation", "#45bfe0", path("M0 32C80 22 200 40 300 24V150H0Z", "#fbe90a") + path("M0 74C60 60 150 84 300 58V150H0Z", "#f4b63a") + path("M0 96C90 78 180 100 300 80V150H0Z", "#ee9024") + path("M0 116C100 100 200 132 300 118V150H0Z", "#4a3764") + put(packer("#4a3764"), (0, -2, 46, 78), 26, 66, h=108) + put(angler("#4a3764"), ANGLER, 276, 72, h=94, flip=True) + path("M16 142L30 122L44 142ZM24 142L30 133L36 142", "none", stroke="#cfc6dc", sw=1.2),
      H(WHITE, 160, 150, 31, 36, ROUND, "800"), dict(fill=DK, x0=56, x1=246), T("CONSERVATION", 16, WHITE, 142, x=150, y=142, weight="800"))


def western(k):
    k.add(rect(0, 0, 300, 40, k.lin([(0, "#c8343a"), (1, "#393b3d")])))
    return border(6, 5, 288, 137, "#a5a7aa", 2.4, top=(66, 212), foot=(100, 296)) + word("W", 8, 66, 74, 48, "#d42a36", "#f4f4f6", ew=1.6, s=17)


plate("University of Montana Western Foundation", "#393b3d", western, H(w=126, x=138, size=32, y=28), X(94, 288), T("THE UNIVERSITY of MONTANA WESTERN", 9, WHITE, 190, x=201, y=126))

plate("United in Light Draft Horse Sanctuary", [(0, "#4a90d4"), (.5, "#cfe2f2"), (1, "#7a9a5a")], clouds(((70, 34, 40), (180, 24, 46), (250, 60, 40), (130, 76, 40))) + peaks(60, 300, 122, 76, 7, 5, "#5f7f94", None, "#4a687c") + spires(230, 300, 152, 20, 50, "#2f4a34", 9, 4) + path("M0 124C90 112 200 128 300 118V150H0Z", "#6f9a4c") + g(horse("#d8985a", "#f4e6cc", "#fbf6ea", "#f4e6cc", "#e8b47a"), 14, 16, 1.4),
      H("#2f4420", 166, 154, 31, 36, ROUND, "800"), dict(fill=INK, x0=88, x1=272, y=43), T("United in Light", 21, WHITE, 90, x=150, y=134, family=SCRIPT, stroke="#5a7a8a", sw=.6) + T("DRAFT HORSE SANCTUARY", 7.4, WHITE, 96, x=150, y=146) + T("draftrescue.com", 7, WHITE, 50, x=271, y=144))

plate("United Property Owners of Montana", [(0, "#8fa3b4"), (.4, "#d8cdb0"), (.75, "#e4c988"), (1, "#5a6458")], clouds(((60, 20, 50), (230, 40, 60)), "#7f90a0", .4) + path("M74 118H92L100 108H170L186 118L300 116V150H0V130Z", "#5f6a68") + path("M0 124C80 116 200 128 300 120V150H0Z", "#141616") + put(rider("#141616"), RIDER, 38, 100, h=62) + put(packer("#141616", False), (0, 0, 40, 76), 80, 104, h=46, flip=True) + rect(210, 112, 40, 14, "#141616", rx=6),
      H("#f2c56a", 162, 152, 29, 31, OLDSERIF, "800", "#6a5a3a", 1.4), dict(fill=INK, x0=94, x1=258, s=6), T("GLORY OF THE WEST", 11.6, "#f0a84a", 142, x=150, y=142, weight="400"), low=True)


def alumni(k):
    b, gold = "#8a4a1e", "#e0a02a"
    return rect(0, 0, 300, 33, "#a5582a") + border(10, 7, 278, 137, "#f2b32a", 3, top=(8, 292), foot=(112, 256)) + g(path("M20 6C26 -2 40 -2 46 6L52 4L54 14C60 8 74 14 72 26C70 36 62 38 58 36L54 48C62 60 64 76 60 92L64 104H40L42 90L34 88L30 104H8L14 88C6 76 6 60 14 48L4 40C-4 32 0 20 10 22L16 28Z", b) + path("M18 14C26 8 40 10 44 20L36 32L20 30ZM20 48C30 42 44 46 46 58C46 72 36 80 26 78C16 72 14 58 20 48Z", gold) + path("M18 20L6 24L8 32L22 32Z", gold) + path("M8 27L20 28", "none", stroke=INK, sw=1.4) + ellipse(9, 24, 2.6, 2, INK) + circle(25, 17, 1.6, INK) + path("M12 88L16 84M20 90V85", "none", stroke=INK, sw=1), 224, 42, .98)


plate("University of Montana Alumni Association", "#fdfdfd", alumni, H(), dict(fill=INK, x0=38, x1=222), T("UNIVERSITY OF MONTANA", 11, "#a5582a", 142, x=182, y=132, style="italic"))


def clock(k):
    br, dk = "#c08a72", "#9a6450"
    hill = path("M0 60C80 10 180 20 300 4V150H0Z", "#d5d2ae") + path("M0 84C100 60 180 70 300 40V150H0Z", "#c9cba0") + path("M0 126C100 118 200 130 300 124V150H0Z", "#b9c493") + g(path("M0 10L6 0L12 5L20 0L26 10L20 10L18 6L12 11L8 6L6 10Z", WHITE), 246, 23, 1.4)
    t = path("M14 60H46V150H14Z", br) + path("M12 60L18 40H42L48 60Z", br) + path("M16 42L30 6L44 42Z", "#93c3bb") + path("M29 6V-2H31V6Z", dk) + "".join(rect(x, 44, 5, 12, "#5a4a44", rx=2) for x in (20, 28, 36)) + rect(10, 58, 40, 4, dk) + rect(14, 96, 32, 3, dk) + circle(30, 78, 12.4, WHITE, stroke="#5a4a44", sw=2) + path("M30 78V69M30 78L36 80", "none", stroke=INK, sw=1.6) + rect(20, 106, 8, 24, "#6a4a40", rx=4) + rect(32, 106, 8, 24, "#6a4a40", rx=4) + path("M0 116H14V150H0ZM46 128H62V150H46Z", dk)
    return hill + g(t, -2, 14, .96)


UM = lambda c: H(c, 162, 153, 31, 38, ROUND, "800")
plate("University of Montana: Clock Tower", "#eef0e6", clock, UM("#8a5058"), dict(fill=DK, x0=84, x1=246, s=6.4), T("UNIVERSITY OF MONTANA", 14, "#8a5058", 178, x=152, y=134, family=ROUND), low=True)

plate("University of Montana", [(0, "#cfcacb"), (1, "#f0eeee")], path("M150 26L190 30L240 60L300 86V150H176L150 60L120 40L60 96L0 150V110Z", WHITE, .8) + g(path("M22 0L32 -4L40 2L50 0L54 8L56 20C60 32 58 44 54 52L58 70L48 72L42 56H26L22 74H10L12 56C4 46 2 30 8 18L12 4Z", "#5a2a20") + path("M20 6L30 3L40 8L48 6L50 18L42 30H28L18 20Z", "#c06a3c") + path("M12 26C10 38 14 48 24 52C20 42 20 32 22 24ZM52 24C54 36 52 46 46 52C46 42 46 34 46 26Z", "#a8502e") + ellipse(34, 22, 5, 4, INK) + circle(26, 14, 1.8, "#f2d03a") + circle(42, 14, 1.8, "#f2d03a") + path("M28 28C32 32 38 32 42 28", "none", stroke=INK, sw=2), 2, 30, .98), UM("#8a4048"), dict(fill=DK, x0=94, x1=288), T("UNIVERSITY OF MONTANA", 15, "#8a4048", 194, x=151, y=136, family=ROUND), low=True)

plate("University of Providence", "#fdfdfd", rect(0, 0, 300, 29, "#21366f") + border(9, 7, 284, 136, "#4ab54a", 2.2, top=(14, 158), foot=(138, 284)) + put(__import__("varsity").spartan("#21366f"), (-45.7, -48.1, 91.7, 98.1), 54, 96, h=62) + path("M44 122L50 104L62 106L60 120Z", "#4ab54a"), H(WHITE, 144, 86, 23.5, 27, FAT, "900"), dict(fill=INK, x0=86, x1=268, y=43, h=66), T("UNIVERSITY OF PROVIDENCE", 10.4, "#21366f", 136, x=211, y=132, weight="800") + T("ARGOS", 12.4, "#21366f", 54, x=211, y=146, weight="800"))


def sub(k):
    dolphin = fit("medals.dolphins", 116, 122, w=46, gold=False) + fit("medals.dolphins", 184, 122, w=46, gold=True)
    return peaks(0, 300, 96, 30, 11, 5, "#d5dfe8", WHITE, "#b9c8d6") + path("M0 92C70 80 90 96 70 112H300V150H0Z", "#c9d8e6") + path("M0 100C30 92 50 110 60 124C40 118 20 112 0 116ZM30 118C60 112 90 128 60 134Z", WHITE) + path("M0 122C20 112 52 126 70 150H0Z", "#101418") + path("M30 122V76L33 66H45L47 78V124Z", "#101418") + rect(35, 50, 1.6, 18, "#101418") + rect(41, 46, 1.4, 22, "#101418") + circle(23, 22, 15, "#22346a") + circle(23, 22, 10, WHITE) + path("M15 24L31 18L29 23L18 26Z", "#22346a") + dolphin + star(150, 120, 12, "#e8b93a", stroke="#8a6414", sw=.8) + g(skull(WHITE, INK, INK), 274, 72, .62) + path("M252 90C262 82 288 82 296 90L292 100H256Z", "#c8242c")


plate("USS Montana Committee", "#e6eef6", sub, H(INK), dict(fill=INK, x0=54, x1=250, y=39, h=70), path("M92 128C126 144 174 144 208 128L204 142C176 154 124 154 96 142Z", "#b9b088", stroke="#5a5334", sw=.8) + lab(150, 146.6, "USS MONTANA", 11, INK, 86, SLAB, "800") + T("SSN 794", 13, INK, 66, x=257, y=137.6, weight="900", family=FAT))

plate("Southeast Montana Area Revitalization Team", "#36342f", border(8, 23, 270, 118, "#8f8c85", 1.6, foot=None) + path("M236 126L252 64L268 126M243 100H262M240 112L264 100M246 84L262 100", "none", stroke="#8f8c85", sw=2) + path("M240 72L292 62L294 67L242 78Z", "#8f8c85") + path("M236 66C246 62 248 84 242 94L236 88Z", "#8f8c85") + path("M286 70V126H296V72M228 128H298", "none", stroke="#8f8c85", sw=2.4), H(w=156, x=148, size=36, y=30), X(48, 236, y=43))


def cheyenne(k):
    face = lambda x, s: g(path("M0 0C18 -8 34 6 34 26L42 40L36 44C38 60 30 68 18 70L20 90H-14C-20 60 -18 20 0 0Z", "#fbefc4", .6) + path("M20 24L30 26M16 46L30 48", "none", stroke="#d8b06a", sw=1.6), x, 24, s)
    star8 = lambda: "".join(rect(-3, -10, 6, 20, "#22306a") if i == 0 else g(rect(-3, -10, 6, 20, "#22306a"), rotate=45 * i) for i in range(2))
    return path("M0 0H300V10L150 24L0 10Z", "#d8c49a", .7) + face(20, 1) + g(face(0, 1), 300, 0, -1, 1) + peaks(60, 260, 130, 98, 7, 6, "#c89a7a", o=.6) + circle(27, 113, 23, WHITE, stroke="#22306a", sw=1.6) + circle(27, 113, 16, WHITE, stroke="#22306a", sw=1) + path("M27 100L40 113L27 126L14 113ZM27 106L20 113L27 120L34 113Z", "#22306a")


plate("Northern Cheyenne Tribe", [(0, "#f6e88a"), (.35, "#fbf6dc"), (.65, "#d8a88a"), (1, "#a8381c")], cheyenne, H("#7a4a1c", 162, 150, 31, 34, WEST_, "800", "#f4e09a", 1), dict(fill=INK, x0=64, x1=240, y=48, h=58), T("The Northern Cheyenne Nation", 15, WHITE, 196, x=152, y=133, family=OLDSERIF, stroke="#5a2a1c", sw=1.6) + T("TSETSEHESTAHESE & SO'TAEO'O PEOPLE", 7.6, WHITE, 172, x=152, y=144, family=OLDSERIF))

plate("One Heart Warriors", "#343539", border(6, 8, 286, 132, WHITE, 3, top=(66, 232), foot=(292, 292)) + path("M126 123H226M146 112L158 123L146 134M156 112L168 123L156 134", "none", stroke=WHITE, sw=3.4) + path("M222 112L246 122L222 134L230 122Z", WHITE), H(w=158, size=34, y=30, family=SLAB, weight="700"), X(56, 248, y=40), low=True)

plate("Our Montana, Inc.", "#dce7f6", rect(12, 10, 270, 116, "#e8d8e4") + peaks(12, 282, 84, 58, 11, 3, "#8f9cc4", "#dfe6f4") + rect(12, 82, 270, 44, "#b9bcd0") + rect(8, 4, 33, 50, "#1f2f7a") + T("OUR MONTANA", 5.4, WHITE, 28, x=24.5, y=16) + peaks(8, 41, 40, 24, 5, 3, "#5a8ac8", WHITE, floor=44) + rect(8, 40, 33, 8, "#3f7a4a") + "".join(g(path("M0 0C-7 -6 -7 -14 0 -18C7 -14 7 -6 0 0Z", "#f4c0c8", stroke="#b84a6a", sw=.8), 32, 88, 1.1, rotate=a) for a in range(0, 360, 60)) + circle(32, 88, 3, "#e8b03a") + g(meadowlark(), 254, 62, .9) + path("M250 124L292 116L294 122L262 132Z", "#8a5a34"), H("#1f2a6a", 156, 150, 27, 32, "'Broadway','Bodoni 72',Georgia,serif", "800"), dict(fill=INK, x0=58, x1=250), T("OUR MONTANA", 17, "#1f2a6a", 154, x=150, y=146, family=OLDSERIF, weight="400"))

plate("Outlaw Baseball Club", "#3b3c3e", montana(26, 8, 252, 136, "#4a4648") + lab(152, 128, "406", 104, "#4a4648", 258, SLAB, "900", stroke="#8a8784", sw=2.4), H(w=154, family=FAT, weight="900", size=31, y=29), X(54, 246), bolts=WHITE)


def patriot(k):
    return (flag(20, 0, 280, 126, "#f0603a", WHITE, "#2438a0", n=(6, 5), canton=.34) + path("M0 124C60 110 120 120 300 128V150H0Z", "#2a5ac0") + peaks(60, 300, 150, 130, 13, 4, "#5f8fd8", WHITE) +
            put(__import__("shapes").eagle_head("#3a2a20"), (3, 5, 61, 59), 40, 92, w=84, flip=True) + path("M268 40C280 10 296 0 298 8C300 16 280 24 262 44L272 34L292 58", "none", stroke="#f2d22a", sw=7, join="round") + g(flag(0, 0, 14, 24, "#c8242c", WHITE, "#2438a0", n=(3, 2)), 272, 34, 1, rotate=10))


plate("Patriot: Montana Veteran Affairs", WHITE, patriot, H(INK, 188, 152, 31, 36, SLAB, "800", WHITE, 3), dict(fill=INK, x0=90, x1=246, y=43, h=64, s=6.2, edge=WHITE), T("LIBERTY AND JUSTICE FOR ALL", 11.4, INK, 178, x=163, y=127, family=SLAB, stroke=WHITE, sw=2.4))

plate("Patrol Base Abbate", "#fefefe", peaks(60, 240, 100, 8, 5, 5, "#d5d1cd") + conifer(40, 146, 104, "#b4aca6") + conifer(266, 146, 104, "#b4aca6") + conifer(18, 148, 60, "#c4bdb8") + conifer(288, 148, 64, "#c4bdb8") + path("M96 62L150 34L212 62V68H200V134H106V68H96Z", "#c4bdb8") + rect(112, 104, 20, 14, WHITE) + rect(170, 104, 22, 14, WHITE) + "".join(put(packer(WHITE, False), (0, 0, 40, 76), x, 120, h=32) for x in (88, 142, 216)) + rect(26, 134, 248, 14, "#b4aca6"), H(INK), dict(fill=INK, x0=60, x1=244), T("RETURN TO BASE", 9.6, INK, 98, x=150, y=145, weight="800"))

plate("Pheasants Forever", [(0, WHITE), (.6, "#fdf4dc"), (1, "#f0b878")], circle(94, 70, 48, "#f6d27a") + fit("il_scenes.pheasant", 214, 76, w=170, flip=True) + meadow(0, 300, 142, "#d88a5a", 4, 26, 150, 1) + rect(2.6, 2.6, 294.8, 144.8, "none", rx=12, stroke="#b8401f", sw=5) + rect(10, 38, 54, 72, WHITE, rx=9, stroke=INK, sw=1.4) + circle(37, 64, 18, "#f2a02a") + rect(16, 64, 42, 22, WHITE) + path("M20 62C34 48 48 52 56 46L50 58L38 64Z", "#5a3020") + rect(14, 65, 46, 10, INK) + T("PHEASANTS", 7.6, WHITE, 42, x=37, y=73, family=OLDSERIF) + T("forever", 17, INK, 40, x=36, y=91, family=SCRIPT) + T("The Habitat Organization", 4.6, INK, 34, x=40, y=102, weight="400"), H(INK, 150, 154, 28, 30, SLAB, "800"), dict(fill=INK, x0=70, x1=234, y=45, h=66, s=6), T("THINK HABITAT", 14, INK, 134, x=151, y=139, family=COPPER, weight="800"), low=True)


def babies(k):
    def one(x, y, s=1):
        return g(path("M0 -10C8 -10 9 -2 6 2L10 14H-10L-6 2C-9 -2 -8 -10 0 -10ZM-5 6C-2 2 6 2 6 8C4 12 -4 12 -5 6Z", "none", stroke="#a5a7aa", sw=.8), x, y, s)
    return "".join(one(x + (9 if j % 2 else 0), y) for j, y in enumerate(range(8, 150, 25)) for x in range(6, 302, 22) if abs(x - 150) > 84 or y > 142) + "".join(one(98 + 8 * a, 122 + b, .6) for a, b in ((0, -6), (1, -6), (-.6, 3), (.5, 3), (1.6, 3), (.5, 12)))


plate("Postpartum Resource Group", "#3a3c3e", babies, H(), X(68, 236, y=43, h=66), T("Postpartum", 15, WHITE, 88, x=165, y=126, family=SLAB) + T("Resource Group", 11, WHITE, 78, x=160, y=139, family=SLAB, weight="400"), bolts=WHITE)

plate("Prickly Pear Land Trust", [(0, "#3a5f9e"), (.5, "#8fb0d8"), (.68, "#7aa850"), (1, "#a8a03a")], peaks(0, 300, 100, 62, 10, 7, "#8f9cc4", "#eef2f8", floor=104) + path("M0 98C100 90 200 104 300 94V120H0Z", "#5f9a4a", .8) + border(16, 9, 232, 130, "#e4ecf4", 2.6, foot=(150, 166)), H(weight="800", w=160, size=36, family=FAT), dict(fill=INK, x0=60, x1=242), T("FOREVER", 33, WHITE, 144, x=152, y=145, family=FAT, weight="900"))

plate("Project WET Foundation", "#fefefe", "".join(path(d, "none", stroke="#b9bbbf", sw=1.2) for d in ("M0 40C40 30 70 6 90 14C120 24 150 40 190 30C230 20 270 36 300 30", "M0 60C30 50 50 40 80 44C130 54 160 44 200 52C240 58 270 50 300 56", "M0 118C60 104 110 118 160 122C210 126 260 114 300 116", "M300 126C260 122 230 130 256 136C280 140 240 146 230 150M300 131C270 128 244 132 268 138C286 142 256 148 246 150")) + peaks(0, 300, 60, 16, 7, 4, "#ececee") + "".join(ellipse(x, 141 + (x % 3), 3, 1.6, "#c4c6ca") for x in range(10, 130, 11)) + "".join(g(path("M0 0V-20M0 -8L-6 -14M0 -8L6 -14M0 -14L-4 -18M0 -14L4 -18", "none", stroke=INK, sw=3.4, cap="round"), 48, 78, 1, rotate=a) for a in range(0, 360, 60)), H(INK, 160, 151, 31, 36, FAT, "900"), dict(fill=INK, x0=88, x1=282))

plate("Public Land Water Access Association", "#3f4a3d", border(12, 10, 226, 132, WHITE, 2.2, top=(48, 238), foot=(238, 238), right=False) + path("M104 124H235V112", "none", stroke=WHITE, sw=2.2) + path("M8 128C10 116 40 116 42 128Z", "none", stroke=WHITE, sw=1.4) + peaks(10, 40, 128, 118, 5, 3, WHITE, floor=128) + T("PLWA", 11, WHITE, 28, x=25, y=139.6, weight="900"), H(), X(66, 238), T("PUBLIC LANDS", 13, WHITE, 92, x=186, y=120, family=CON, weight="800"))

plate("Ramsey Keller Memorial", "#ec1a8c", rect(6, 5, 288, 139, "none", rx=9, stroke=WHITE, sw=2) + rect(66, 0, 164, 34, "#ec1a8c") + path("M22 116C14 120 14 134 22 136C30 134 30 120 22 116ZM30 114C24 120 26 132 34 134C40 130 38 118 30 114Z", WHITE) + path("M14 138C24 134 34 142 42 136", "none", stroke=WHITE, sw=1.4), H(weight="800", w=160, family=ROUND), X(54, 246), T("KISSES2HEAVEN.COM", 20, WHITE, 158, x=150, y=138, family=CON, weight="800"))

plate("Recycle Montana", [(0, "#8a7f86"), (.35, "#d8a888"), (.7, "#f2c08a"), (1, "#c89a6a")], clouds(((60, 24, 50), (200, 46, 60), (270, 20, 30)), "#f6d8b8", .5) + path("M0 124L60 118L130 126L220 132L300 128V150H0Z", "#15110f") + "".join(g(path("M-26 -34L-8 -46L16 -40L22 -30L30 -34L24 -10L0 -16L8 -20L0 -30L-12 -14L-30 -24Z", "#c3d3b8", stroke="#8aa084", sw=.8), 50, 76, 1, rotate=a) for a in (0, 120, 240)) + montana(250, 16, 44, 24, "none", stroke=INK, sw=1.2) + circle(280, 29, 8, "#dfe8d8", stroke=INK, sw=.8), H("#f4a07a", 138, 146, 26, 28, ROUND, "800", INK, 2.4), dict(fill=INK, x0=78, x1=246, y=42, h=66, s=6), T("RecycleMontana.org", 16, "#b8c89a", 148, x=152, y=126, stroke=INK, sw=2.4) + T("REDUCE   REUSE   RECYCLE", 7.6, "#f08a5a", 116, x=151, y=144), low=True)

SKATER = path("M6 40L16 30L14 20C14 12 22 8 28 12L34 6L38 12L34 18L36 30L30 38L40 52L46 54L44 58L34 56L24 44L16 50L8 62L0 60L10 46Z", INK) + circle(32, 4, 5, INK) + path("M34 28L4 66L-6 66", "none", stroke=INK, sw=2.4)
plate("Richland Youth Hockey", [(0, "#8fc0f4"), (.45, WHITE), (.7, "#cfe2fb"), (1, "#8ab8f4")], peaks(0, 110, 44, 14, 7, 3, "#7a3a8f", WHITE, floor=50) + peaks(220, 300, 46, 26, 4, 5, "#7a3a8f", WHITE, floor=52) + rect(44, 48, 214, 62, WHITE, rx=14, opacity=.8) + g(SKATER, 264, 48, .7) + g(path("M4 40C2 24 12 14 24 14L34 20L36 32L46 36L48 50L40 52L36 44L30 58H14L12 48L2 52Z", INK) + circle(28, 9, 7, INK) + path("M34 40L52 62", "none", stroke=INK, sw=4), 4, 94, .82), H(INK, 146, 150, 30, 32, SLAB, "800", WHITE, 2.4), dict(fill=INK, x0=72, x1=236, y=46, h=62, s=6), T("HOCKEY", 17, INK, 94, x=151, y=127, family=SLAB, weight="900") + path("M112 128L146 144H158M190 128L156 144H144", "none", stroke="#6f9fd8", sw=2.6), low=True)
