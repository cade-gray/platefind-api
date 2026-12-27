"""Kansas's cause, city, zoo and club plates, on the sheet of ks.py."""

import math

from co import oval
from fitted import fit
from greatlakes import INK, WHITE, WIDE, ribbon, rows, shield
from insignia import arc_text
from kit import BRUSH, SANS, SERIF, SLAB, circle, g, line, path, poly, rect, star
from ks import MARKER, inset, plate
from lettering import lab
from newengland import blob, clip
from shapes import canter

BUTTER = "#f7f0dc"


def bloom(cx, cy, r, petal="#f5b81c", centre="#5a3416", n=16, inner=.5, edge="#d88a0c"):
    """A sunflower with pointed petals."""
    out = "".join(g(path(f"M0 {-r * inner * .9:.1f}C{-r * .17:.1f} {-r * .7:.1f} {-r * .1:.1f} {-r * .9:.1f} 0 {-r}C{r * .1:.1f} {-r * .9:.1f} {r * .17:.1f} {-r * .7:.1f} 0 {-r * inner * .9:.1f}Z", petal, stroke=edge, sw=.7), cx, cy, rotate=round(i * 360 / n, 1)) for i in range(n))
    return out + circle(cx, cy, round(r * inner, 1), centre)


def folk_star(cx, cy, r, inner, n, fill, rot=-90):
    return poly([(round(cx + (r if i % 2 == 0 else inner) * math.cos(math.radians(rot + i * 180 / n)), 1), round(cy + (r if i % 2 == 0 else inner) * math.sin(math.radians(rot + i * 180 / n)), 1)) for i in range(n * 2)], fill)


# ------------------------------------------------------------------ causes

plate("Firefighter", inset("#8a6a2c", 1.4) + fit("badges.fire_cross", 54, 82, h=74, fill="#b02a1c", edge="#3a1a10", centre="#d8b04a", letter="K", lc="#7a1c10", words=("FIRE", "FIGHTER")), x0=110, x1=258, ink="#b8281c", face="#c9a860", head="#b8281c", hw=154, hs=25, foot="FIREFIGHTER", fw=134, fs=15, ff=SLAB, month=False)


def horse(k):
    return (rect(0, 0, 300, 150, k.lin([(0, "#8fd4e0"), (.3, "#d8c8e0"), (.5, "#e89ac0"), (.64, "#f4a05c"), (.76, "#f0c860"), (.84, "#a8c860"), (1, "#6aa848")])) + path("M0 74C60 64 140 80 300 66V84C200 92 80 82 0 92Z", "#b88ad0", opacity=.5) + path("M0 92C80 84 180 98 300 86V100C200 106 90 98 0 106Z", "#f07850", opacity=.6) +
            canter(50, 78, .92, "#6a2f18", "#3a1408"))


plate("Horse Council", horse, form="00000", x0=96, x1=276, hs=24, hw=146, foot="KANSAS HORSE COUNCIL", foot_c="#1f3a1c", fw=164, fs=13.4, ff=SLAB)


def arts(k):
    sheaf = "".join(path(f"M{54 + d * .2:.1f} 142C{54 + d * .4:.1f} 122 {54 + d * .8:.1f} 108 {54 + d} {100 + abs(d) * .3:.1f}", "none", stroke="#f0b440", sw=2) + "".join(g(oval(0, 0, 1.5, 3.8, "#f6cf74"), round(54 + d * (.76 + j * .06) + s * 3, 1), round(124 - j * 6 + abs(d) * .3, 1), rotate=s * 34 + d * .5) for j in range(4) for s in (-1, 1)) for d in (-38, -16, 16, 38))
    return rect(0, 0, 300, 150, "#0f2a5e") + rect(5, 5, 290, 140, k.rad([(0, "#f4f6fc"), (.5, "#8fa0cc"), (1, "#173a78")], .68, .55, .62), rx=8, stroke="#e8a83c", sw=2.4) + folk_star(54, 70, 24, 15, 18, "#f0b440") + circle(54, 70, 10, "#17387a", stroke="#f6cf74", sw=2) + "".join(star(round(54 + 41 * math.cos(a), 1), round(74 + 41 * math.sin(a), 1), 4, WHITE) for a in (math.radians(180 + i * 22.5) for i in range(-1, 10))) + sheaf


plate("Support the Arts", arts, x0=128, x1=268, ink="#16306a", head="#f0a83c", hs=25, hw=134, hx=152, foot="State of the Arts", foot_c="#16306a", fw=92, fs=13, fx=170, fy=138, ff=SERIF, month=False)
plate("Breast Cancer Research", rect(8, 8, 284, 9, "#ec1e8c") + rect(8, 124, 284, 18, "#ec1e8c") + ribbon(46, 84, 64, "#f07ab4", "#d8408c", "#f8b0d4", rotate=14) + bloom(66, 50, 22), x0=90, x1=240, ink="#ec1e8c", face="#f8ecd8", head="#3a54a8", hf=SANS, hs=22, hy=34, hw=124, foot="DRIVEN TO CURE", foot_c=WHITE, fw=112, fs=12, ff=SLAB, month=False)
plate("Donate Life", lambda k: rect(0, 0, 300, 150, k.lin([(0, "#b4d878"), (.5, "#fbfdf6"), (1, "#c3e090")], 0, 0, 1, 1)) + fit("clubs.donate_life", 46, 74, w=64, sky="#a9cce4", grass="#7ab83c"), form="000 AAA", x0=104, x1=282, y=48, h=52, s=6.6, hf=WIDE, hw=140, hs=20, foot="Be an Organ, Eye and Tissue Donor", fw=236, fs=14, month=False)


def shattered(k):
    return (rect(0, 0, 300, 30, "#111114") + rect(0, 30, 300, 16, "#2450a4") + rect(0, 46, 300, 82, k.lin([(0, "#e6eaf2"), (.5, WHITE), (.8, "#7f9ccc"), (1, "#2450a4")])) + rect(0, 127, 300, 23, "#111114") + circle(38, 86, 25, "#1f3f8a", stroke="#c3cde2", sw=2) + circle(38, 86, 17, "#e4eaf4") + arc_text("CONCERNS OF POLICE SURVIVORS", 19.4, 0, 4, WHITE, span=280, cx=38, cy=86, family=SANS) +
            g(shield(0, 0, 22, 25, "#1f3f8a", "#c3cde2"), 38, 87) + star(38, 86, 6, WHITE))


plate("Back the Blue", shattered, form="AAA000", x0=72, x1=286, y=50, h=68, head=WHITE, hf=SANS, hs=20, hy=23, hw=118, foot="HONOR THE FALLEN", foot_c=WHITE, fw=122, fs=12, fy=142, month=dict(y=10, fill=WHITE, ink=INK), over=lab(150, 42, "REBUILDING SHATTERED LIVES", 11.4, WHITE, 196))


def farm(k):
    sun = "".join(path(f"M42 76L{42 + 27 * math.cos(math.radians(a - 7)):.1f} {78 + 27 * math.sin(math.radians(a - 7)):.1f}L{42 + 33 * math.cos(math.radians(a)):.1f} {78 + 33 * math.sin(math.radians(a)):.1f}L{42 + 27 * math.cos(math.radians(a + 7)):.1f} {78 + 27 * math.sin(math.radians(a + 7)):.1f}Z", "#f0b41c") for a in range(190, 360, 20))
    return path("M0 0H300V50C200 28 100 28 0 50Z", "#6ac4ee") + path("M0 51C100 29 200 29 300 51", "none", stroke="#f2b41c", sw=2.6) + sun + path("M18 80A24 24 0 0 1 66 80Z", "#a8541c") + rect(8, 80, 68, 26, "#3aa84a") + path("M8 92C24 84 44 86 76 80V88C52 90 40 94 34 106H8Z", "#7ad06a") + path("M44 106C40 98 54 94 76 92V98C62 100 56 102 56 106Z", "#4aa4dc") + lab(42, 122, "KFAC", 17, "#2f9a3c", 66, SLAB, "900")


plate("Ag in the Classroom", farm, x0=92, x1=268, y=48, h=70, head=WHITE, hs=25, hy=28, hw=160, foot="AGRICULTURE", foot_c="#2f9a3c", fw=138, fs=15, fy=142, ff=SLAB, month=False)
plate("Emergency Medical Services", inset("#2f3f9c", 2.4) + fit("motifs.star_of_life", 42, 76, h=72, blue="#2f3f9c", gold="#f4ecd8"), x0=112, x1=252, ink="#2f3f9c", face="#f3e8d6", head="#5a5aac", hw=122, foot="EMS", foot_c="#2f3f9c", fw=62, fs=19, fy=139, ff=SLAB)


def jigsaw(k):
    cols = ("#2f7ac4", "#d8342c", "#3a9a4a", "#f0a01c")
    cells = "".join(rect(24 + i % 4 * 20, 34 + i // 4 * 18, 20, 18, cols[(i * 3 + i // 4) % 4], stroke=WHITE, sw=1) for i in range(12)) + "".join(circle(24 + i % 3 * 20 + 20, 43 + i // 3 * 18, 4.4, cols[(i * 5 + 1) % 4], stroke=WHITE, sw=1) for i in range(9))
    return clip(k, g(cells, 0, 0), "M30 40L46 36L52 42L62 34L72 40L86 36L98 48L92 58L100 70L90 84L74 80L62 88L48 80L34 86L26 70L36 60Z") + "".join(lab(x, y, t, s, "#f0c02c", w, BRUSH, "700", stroke="#8a6a0c", sw=1) for x, y, t, s, w in ((72, 88, "Autism", 26, 70), (64, 109, "Awareness", 24, 92)))


plate("Autism Awareness", jigsaw, form="0AA", x0=124, x1=284, y=36, h=72, head="#2f5ab0", foot=None)
plate("Eisenhower Foundation", inset("#c9ced6", 1) + path("M23 72A35 35 0 0 1 93 72Z", "#c8283a") + path("M23 72A35 35 0 0 0 93 72Z", "#1f3f6c") + path("M28 54H88A35 35 0 0 1 88 90H28A35 35 0 0 1 28 54Z", WHITE) + rows(58, ("I LIKE", 69, 15, 50), ("IKE", 87, 21, 46), fill="#1f3f6c", weight="900"),
      x0=130, x1=274, ink="#1f3f6c", head="#1f3f6c", hw=106, hx=152, hs=20)
plate("Braden's Hope", rect(4, 4, 292, 142, "none", rx=9, stroke="#d8283a", sw=4) + arc_text("BradensHope.org", 43, 0, 11, "#d8283a", span=130, family=SANS, cx=56, cy=74) + arc_text("for Childhood Cancer", 43, 180, 11, "#2a4a9c", span=170, family=SANS, cx=56, cy=74, inside=True) + circle(56, 74, 31, "#d8382c") + path("M56 98C36 84 34 66 44 60C50 57 55 62 56 66C57 62 62 57 68 60C78 66 76 84 56 98Z", "#f5c83c") + path("M28 66C36 74 40 86 56 94C72 86 76 74 84 66", "none", stroke="#f5c83c", sw=5, cap="round") + "".join(ribbon(x, 131, 18, "#f0b43c", "#c88a1c") for x in (90, 238)),
      x0=126, x1=274, ink="#2a4a9c", head="#2a4a9c", hw=128, foot="Delivering HOPE", foot_c="#d8283a", fw=122, fs=18, fx=164, fy=137, ff="'Snell Roundhand','Apple Chancery',cursive", month=False)


def drawing(k):
    c = "#2f3aa4"
    def kid(x, y, s, dress):
        return g(circle(0, 0, 7, WHITE, stroke=c, sw=1.8) + path("M-6 -3C-10 -10 8 -12 7 -3", "none", stroke=c, sw=1.6) + path("M-7 8H7L11 30H-11Z", dress, stroke=c, sw=1.4) + path("M-5 30V42H-9M5 30V42H9M-8 12L-16 22M8 12L16 20", "none", stroke=c, sw=1.6) + circle(-2, -1, .8, c) + circle(3, -1, .8, c) + path("M-2 3C0 5 2 5 3 3", "none", stroke=c, sw=1), x, y, s)
    return rect(0, 0, 300, 150, "#2a2f98") + rect(9, 9, 282, 132, "#eef6fa", rx=5) + kid(28, 38, 1, c) + kid(48, 48, .84, "#d8342c") + kid(66, 40, .9, "#2f9a5a") + kid(82, 46, .8, "#f0c42c") + path("M16 100C22 88 34 86 44 98M50 100C58 90 70 90 76 100", "none", stroke=c, sw=1.6) + "".join(circle(x, y, 3.4, "#f5c81c") for x, y in ((66, 24), (234, 24))) + rect(242, 27, 36, 15, "none", stroke="#f5c81c", sw=1.6) + rows(54, ("Children's", 116, 14.5, 80), ("Trust Fund", 131, 14.5, 80), fill="#d8342c", family=SLAB, weight="400")


plate("Children's Trust Fund", drawing, x0=112, x1=250, ink="#3a3f9c", head="#3a3f9c", hf=SERIF, hw=104, hy=33, hs=20, month=False)


def lucky(k):
    big = bloom(44, 76, 74, "#f5b01c", "#f5b01c", 18, .5, "#c87a0c")
    return rect(0, 0, 300, 150, k.lin([(0, WHITE), (.5, "#f4f8fe"), (1, "#2a68b8")], 0, 0, 1, 0)) + big + circle(46, 78, 37, "#2a5a94") + "".join(lab(46, y, t, 13.6, WHITE, w, MARKER, "700", rotate=-8) for y, t, w in ((66, "Down", 34), (81, "Syndrome", 58), (96, "Awareness", 60))) + "".join(path(f"M100 {y}L111 {y - 11}L122 {y}", "none", stroke=INK, sw=3, cap="round") for y in (64, 80, 96))


plate("Down Syndrome", lucky, form="00000", x0=128, x1=282, hf=MARKER, hw=152, hs=24, body="Kansas", foot="The Lucky Few", fw=116, fs=15, ff=MARKER, fx=164, month=False)
plate("Kansas 4H Foundation", rect(4, 4, 292, 142, "none", rx=9, stroke="#0f9a5c", sw=2) + path("M8 20H78M224 20H250", "none", stroke="#0f9a5c", sw=1.6) + rect(5, 126, 290, 19, "#0f9a5c") + fit("motifs.clover", 60, 72, h=82, c="#0f9a5c"), form="AA0", x0=162, x1=268, head="#0f9a5c", hw=136, hs=23, foot="TO MAKE THE BEST BETTER", foot_c=WHITE, fw=196, fs=12.4, fy=140, ff=SLAB, month=dict(fill="#0f9a5c"))


def crayon(k):
    hatch = "".join(path(f"M{(i * 61.8) % 300:.0f} {(i * 37.1) % 150:.0f}l{8 + i % 7} -{14 + i % 9}", "none", stroke=c, sw=1.6, opacity=.55) for i in range(150) for c in [("#5aa8dc", "#a4d4f0", "#7ac0e8")[i % 3]])
    bow = "".join(path(f"M{100 + i * 5} 118A{80 - i * 5} {76 - i * 5} 0 0 1 {260 - i * 5} 118", "none", stroke=c, sw=5) for i, c in enumerate(("#f08a94", "#f6b46a", "#f6e07a", "#a4d890", "#8fc0ec", "#c0a4e0")))
    rib = path("M20 122C44 104 62 76 62 50C62 28 28 28 28 50C28 76 50 104 90 122C150 134 220 118 292 124", "none", stroke="#c89410", sw=13, cap="round") + path("M20 122C44 104 62 76 62 50C62 28 28 28 28 50C28 76 50 104 90 122C150 134 220 118 292 124", "none", stroke="#f5c83c", sw=10, cap="round")
    return rect(0, 0, 300, 150, "#b4dcf2") + hatch + bow + rib + rows(48, ("CHILDHOOD", 70, 13, 80), ("CANCER", 86, 13, 56), family=SANS, weight="900", stroke="#d8ecf6", sw=2)


plate("Love Chloe Foundation", crayon, form="000", x0=136, x1=258, y=38, s=10, hf=WIDE, hs=19, hy=26, hw=140, foot="FUELING THE FIGHT.ORG", fw=150, fs=12, month=False, fkw=dict(stroke="#f5d86a", sw=2))
plate("Masonic Lodge", inset("#c9ced2", 1) + "".join(line(46, 68, round(46 + 40 * math.cos(math.radians(a)), 1), round(66 + 38 * math.sin(math.radians(a)), 1), "#1f5aa4", 1) for a in range(-172, 0, 12)) + circle(46, 68, 26, "#dfe3e6") + fit("clubs.freemason", 46, 74, h=62, c="#1f5aa4") + rows(47, ("KANSAS FREEMASONS", 120, 9.6, 88), ("ON THE LEVEL", 128, 5.6, 34), fill="#1f5aa4", weight="400"), x0=130, x1=280, y=50, ink="#1f5aa4", face="#dfe3e6", head="#1f5aa4", hw=154, hs=25, month=False)


def educator(k):
    book = lambda x, y, w, c: rect(x, y, w, 10, c, rx=2, stroke=INK, sw=1) + rect(x + 4, y + 2.4, w - 8, 5.2, "#fbf4ea")
    return rect(0, 0, 300, 150, k.lin([(0, "#8f9ce0"), (.3, "#6a74c0"), (.55, "#b89ad8"), (.8, "#f0b0a8"), (1, "#f6d8a4")])) + "".join(path(f"M{x} {y}c40 -5 80 5 120 0", "none", stroke=c, sw=2, opacity=.5) for x, y, c in ((60, 60, "#4a54a4"), (170, 74, "#e4b4e0"), (30, 90, "#f4c4d0"), (150, 100, "#a48ad0"), (90, 46, "#c4ccf4"))) + bloom(26, 14, 66, "#f8e23c", "#6a3f1c", 15, .36, "#c89a0c") + path("M0 0H54C52 26 30 40 0 40Z", "#5a3416") + "".join(path(star_d(x, y, r), "none", stroke=WHITE, sw=1.2) for x, y, r in ((222, 34, 6), (246, 26, 5), (262, 44, 7), (282, 30, 5), (276, 60, 5), (238, 52, 4))) + book(112, 118, 148, "#d8545c") + book(40, 131, 236, "#7ab0dc") + lab(186, 126, "PROUD", 11, INK, 66, MARKER) + lab(158, 140, "educator", 14, INK, 172, "'Snell Roundhand','Apple Chancery',cursive", "400")


def star_d(x, y, r):
    pts = [(x + (r if i % 2 == 0 else r * .42) * math.cos(math.radians(-90 + i * 36)), y + (r if i % 2 == 0 else r * .42) * math.sin(math.radians(-90 + i * 36))) for i in range(10)]
    return "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "Z"


plate("Proud Educator", educator, form="00000", x0=78, x1=256, y=48, h=60, hf=MARKER, hx=166, hy=26, hs=19, hw=84, month=False)
plate("Special Olympics", "".join(path(f"M150 75L{150 + 260 * math.cos(math.radians(a)):.0f} {75 + 260 * math.sin(math.radians(a)):.0f}L{150 + 260 * math.cos(math.radians(a + 14)):.0f} {75 + 260 * math.sin(math.radians(a + 14)):.0f}Z", "#f2f2f4") for a in range(0, 360, 36)) + "".join(g(circle(0, -8, 4, "#e01f34") + path("M-9 -20C-10 -12 -4 -4 -3 2V12M9 -20C10 -12 4 -4 3 2V12", "none", stroke="#e01f34", sw=2.6, cap="round"), 56, 50, 1, rotate=a) for a in (0, 72, 144, 216, 288)) + rows(56, ("Special", 94, 14.6, 54), ("Olympics", 109, 14.6, 66), ("Kansas", 122, 11, 38), family=WIDE, style="italic", weight="700"),
      x0=112, x1=280, head="#e01f34", hf=SANS, hw=112, foot="KSSO.ORG", foot_c="#e01f34", fw=72, fs=13, fy=140, ff=SANS)
plate("Choose Life", rect(9, 9, 282, 132, "none", rx=12, stroke="#f08ac0", sw=5) + rect(13, 13, 274, 124, WHITE, rx=9, stroke="#4aa8dc", sw=2.4) + bloom(62, 78, 43, "#f8b81c", "#5a2f18", 16, .56, "#e8941c") + "".join(g(path("M0 10C-4 6 -5 -2 -3 -7C0 -10 5 -8 5 -3C5 2 4 8 0 10Z", "#fbf0ea") + "".join(circle(x, y, r, "#fbf0ea") for x, y, r in ((-4, -11, 1.8), (-.4, -12.6, 1.5), (2.8, -12, 1.4), (5.4, -10, 1.2))), x, y, s, abs(s), rotate=a) for x, y, s, a in ((54, 76, 1, -10), (71, 76, -1, 10))) + path("M62 94C56 90 55 85 59 84C61 84 62 86 62 87C62 86 63 84 65 84C69 85 68 90 62 94Z", "#e8348a"),
      x0=118, x1=262, ink="#2f94cc", head="#2f94cc", hf=WIDE, hs=20, hy=36, hw=124, foot="Choose LIFE", foot_c="#e84a94", fw=128, fs=17, fy=131, ff=WIDE, month=False)


def trust(k):
    ear = lambda x, y, s, a: g(line(0, 40, 0, 0, "#e8b41c", 1.6) + "".join(oval(d * 4, y0, 2.6, 6, "#f4cc3c", stroke="#c88a0c", sw=.5) for y0 in (0, -8, -16, -24) for d in (-1, 1)) + "".join(line(d, -26, d * 3, -46, "#f4cc3c", .9) for d in (-3, -1, 1, 3)), x, y, s, rotate=a)
    return rect(0, 0, 300, 150, k.lin([(0, "#5a9adc"), (.5, "#8fbcea"), (1, "#6aa4e0")])) + "".join(oval(x, y, w, h, WHITE, opacity=.45) for x, y, w, h in ((90, 50, 60, 24), (150, 80, 70, 26), (110, 110, 50, 18), (200, 40, 40, 14))) + ear(22, 118, 1, -14) + ear(72, 60, .8, 26) + ear(84, 96, .9, 38) + ear(60, 132, .9, 60) + "".join(lab(x, y, t, 26, "#f6e08a", w, SERIF, "900", stroke="#1f3f8a", sw=3) for x, y, t, w in ((38, 48, "IN", 24), (42, 74, "GOD", 52), (38, 99, "WE", 38), (52, 125, "TRUST", 82)))


plate("In God We Trust", trust, form="00000", x0=112, x1=286, ink="#17306a", head="#c9d8f0", hx=174, hw=126, hs=25, hy=34, month=dict(fill="#2f4a8c"), hkw=dict(stroke="#2a4a94", sw=2.4))
plate("Support the Troops", path("M12 86C14 62 42 44 66 48C92 52 104 74 92 92C84 104 68 112 50 118L20 150H-4C20 132 40 114 52 100C62 86 60 70 46 68C30 68 22 84 30 96L18 106C12 100 11 94 12 86Z", "#f2b41c", stroke="#a87408", sw=1) + path("M66 48C92 52 104 74 92 92C84 104 68 112 50 118C66 104 82 88 78 72C76 60 72 52 66 48Z", "#fbd65a") + path("M28 98C44 116 90 126 150 126C210 126 260 116 296 122L292 144C240 136 200 146 140 146C80 144 40 128 16 104Z", "#f5bc2c", stroke="#a87408", sw=1), form="AAA000", x0=86, x1=276, y=44, h=68, face="#efeeec", hf=SANS, hw=126, hs=23, foot="SUPPORT OUR TROOPS", fw=132, fs=12.6, ff=WIDE)


# ------------------------------------------------------------------ cities, zoos and clubs

GOLD, NAVY = "#ffcf0a", "#0f1f94"
plate("City of Hutchinson", rect(0, 0, 300, 36, NAVY) + rect(0, 36, 90, 114, WHITE) + rect(90, 36, 104, 114, GOLD) + rect(194, 36, 106, 114, NAVY) + folk_star(246, 92, 46, 20, 8, GOLD), form="A0000", x0=10, x1=186, y=54, h=72, head=GOLD, hf=SANS, hy=28, hw=116, month=False)
plate("City of Topeka", lambda k: rect(0, 0, 300, 150, k.rad([(0, "#e4e2f4"), (.6, "#5a58b0"), (1, "#3a3a94")], .62, .7, .8)) + rect(0, 0, 72, 86, WHITE) + folk_star(60, 74, 62, 36, 11, GOLD) + folk_star(60, 74, 38, 24, 11, "#1f2f7c") + star(236, 28, 17, WHITE), form="AAA000", x0=104, x1=284, y=48, h=66, head=WHITE, hf=SANS, hx=156, hw=104, month=False)
plate("City of Wichita", lambda k: rect(0, 0, 300, 150, "#e02a30") + path("M34 90L0 60V36H84ZM34 90L84 150H120L300 150V150H140ZM34 90L140 36H200L300 36V36H110Z", WHITE) + path("M34 90L0 128V150H20Z", WHITE) + rect(0, 0, 300, 34, "#2a4a94") + rect(0, 34, 300, 2.4, WHITE) + circle(34, 90, 33, "#2a4a94") + circle(34, 90, 10, "none", stroke=WHITE, sw=4) + "".join(g("".join(line(x, -15, x, -h, WHITE, 3.4, cap="butt") for x, h in ((-7.5, 21), (-2.6, 27), (2.6, 27), (7.5, 21))), 34, 90, rotate=a) for a in (0, 90, 180, 270)),
      form="A000", x0=106, x1=278, y=44, h=72, ink=WHITE, head=WHITE, hf=SANS, hy=25, hw=118, hs=21, foot="WICHITA FLAG est. 1937", foot_c=WHITE, fw=100, fs=9.6, fx=196, month=dict(y=10, fill="#2a4a94"))


def lion(k):
    mane = path("M0 52L10 36L16 48L34 26L38 44L58 34L58 52L78 52L70 66L88 80L72 86L82 104L64 104L66 122L48 116L38 138L26 122L12 132L8 122L0 126Z", "#f28a0c", stroke=WHITE, sw=5, join="round")
    stipple = "".join(circle(round(4 + (i * 17.3) % 62, 1), round(108 + (i * 7.7) % 18, 1), 1.3, "#a83c10") for i in range(60))
    face = path("M10 72L24 66M54 66L40 70M32 72L30 88M18 76H26M42 76H50", "none", stroke="#a83c10", sw=2.6, cap="round") + path("M24 88H42L33 98Z", "#a83c10") + path("M33 98V106M18 108C26 112 40 112 48 108", "none", stroke="#a83c10", sw=2.4) + "".join(circle(x, y, 1.4, "#a83c10") for x, y in ((16, 98), (20, 102), (46, 102), (50, 98)))
    weave = "".join(path(f"M{x} {y}l28 28M{x + 56} {y}l-28 28", "none", stroke="#e8780c", sw=2.4) for x in range(60, 320, 56) for y in range(-10, 120, 18))
    return rect(0, 0, 300, 150, "#f59a1c") + weave + path("M0 122C60 114 140 124 300 112V150H0Z", "#c8480f") + mane + stipple + face + lab(150, 135, "SEDGWICK COUNTY", 10, WHITE, 92, WIDE, "900") + lab(224, 138, "ZOO", 22, WHITE, 48, BRUSH, "900")


plate("Sedgwick County Zoo", lion, x0=126, x1=254, head=WHITE, hf=WIDE, hs=17, hy=26, hx=158, hw=136, month=dict(fill=WHITE, ink=INK))


def carry(k):
    return (path("M26 32L38 30L40 42H26Z", "#8a1c2c") + path("M38 31C44 32 44 40 42 44", "none", stroke=INK, sw=1.2) + circle(33, 47, 6, "#d8a888") + path("M20 56C28 52 40 52 46 58L48 88H22Z", "#d3d4da", stroke="#4a4a5a", sw=1) + path("M46 58C52 66 52 78 46 86L42 84L42 66Z", "#d3d4da", stroke="#4a4a5a", sw=1) + path("M22 86H48L46 106L44 136H36L35 108L32 136H24Z", "#3a3458") + path("M22 136H34L33 141H20ZM36 136H48L48 141H35Z", "#5a3a28") + circle(19, 44, 5.6, "#c89470") + path("M13 42C13 34 25 34 25 42Z", "#5a3420") + path("M12 50H24L26 72L14 76Z", "#a8503c") + path("M14 74L10 96L15 98L22 76Z", "#4a5a7c") + path("M50 90L52 138", "none", stroke="#8a5a34", sw=2))


plate("Shriner", carry, x0=78, x1=226, ink="#8a2a3c", face="#e6e4da", head="#7a2434", hf=SERIF, hs=24, hw=142, foot="SHRINERS HELP KIDS", foot_c="#6a2434", fw=128, fs=13, month=False, over=fit("badges.scimitar", 264, 78, h=44, blade="#6a5a54", hilt="#8a2a3c", gold="#c9b48a", dk="#3a2a24"))


def pitch(k):
    body = clip(k, rect(16, 50, 64, 80, "#1f2b48") + "".join(path(f"M-10 {y}L56 {y - 40}V{y - 33}L-10 {y + 7}Z", "#5a74a4", opacity=.7) for y in range(90, 200, 16)), "M16 58C28 58 38 56 48 50C58 56 68 58 80 58V96C80 112 64 122 48 130C32 122 16 112 16 96Z")
    return rect(0, 0, 300, 150, "#8fb0e4") + "".join(path(f"M{x} 150L{x + 60} 0H{x + 80}L{x + 20} 150Z", "#9dbbea") for x in range(-60, 300, 46)) + inset(INK, 2, 6) + rect(16, 14, 32, 32, WHITE, rx=3) + body + path("M16 58C28 58 38 56 48 50C58 56 68 58 80 58V96C80 112 64 122 48 130C32 122 16 112 16 96Z", "none", stroke=INK, sw=3) + lab(48, 75, "SPORTING", 10.6, WHITE, 52, SANS, "900") + lab(48, 106, "KC", 26, WHITE, 38, SERIF, "900")


plate("Sporting Kansas City", pitch, x0=112, x1=246, s=9, head="#17233c", hf=WIDE, hs=21, hw=134, hx=154, foot="SPORTING KANSAS CITY", foot_c="#17233c", fw=152, fs=12, ff=WIDE, fkw=dict(style="italic"), month=dict(fill=WHITE, ink=INK))


def giraffe(k):
    c, dk = "#d8a868", "#5a3418"
    neck = path("M62 150C58 128 54 112 48 100L82 84C98 104 108 128 116 150Z", c) + "".join(blob([(x, y), (x + 9, y - 4), (x + 15, y + 5), (x + 8, y + 13), (x - 2, y + 9)], "#8a5228") for x, y in ((62, 104), (78, 96), (68, 122), (86, 114), (76, 140), (96, 134)))
    head_ = path("M30 62C26 50 34 40 46 42C58 42 70 46 76 56C84 70 86 84 78 94C70 102 56 104 50 112C46 124 38 132 28 128C18 124 18 112 24 104C32 92 34 78 30 62Z", c, stroke=dk, sw=1.2) + path("M24 106C32 102 44 106 48 114C44 126 36 131 28 128C20 124 19 114 24 106Z", "#e9d2ac") + "".join(oval(x, y, 1.6, 2.4, dk) for x, y in ((27, 114), (37, 117))) + path("M24 123C30 126 36 126 42 121", "none", stroke=dk, sw=1.2)
    horns = path("M40 44L36 26M56 44L58 26", "none", stroke=c, sw=6, cap="round") + circle(36, 25, 4.6, dk) + circle(58, 25, 4.6, dk)
    ears = path("M72 52C84 42 98 44 102 50C94 60 82 62 76 60Z", c, stroke=dk, sw=1) + path("M32 54C22 46 12 48 8 54C16 62 26 62 32 60Z", c, stroke=dk, sw=1)
    return rect(0, 0, 300, 150, k.lin([(0, "#2f6ab4"), (.3, "#3f8ad0"), (1, "#2f7ac4")])) + rect(0, 0, 300, 32, "#24386c") + neck + ears + horns + head_ + oval(62, 66, 4.6, 4, INK) + circle(63.4, 64.8, 1.2, WHITE) + oval(36, 66, 2.8, 3.6, INK) + "".join(blob([(x, y), (x + 6, y - 2), (x + 8, y + 4), (x + 2, y + 7)], "#a86a38") for x, y in ((46, 78), (56, 84), (66, 80), (44, 92))) + "".join(circle(x, y, 7, "none", stroke="#f2c22c", sw=2.4) for x, y in ((258, 132), (272, 126), (284, 134), (270, 140))) + rect(12, 10, 32, 32, WHITE, rx=3)


plate("Topeka Zoo", giraffe, form="AAA00", x0=112, x1=280, y=40, h=62, ink=WHITE, head=WHITE, hf=SANS, hy=23, hs=17, hw=94, hx=156, foot="topeka zoo", foot_c=WHITE, fw=102, fs=16, fx=166, fy=126, ff=WIDE, month=dict(y=10, fill=WHITE, ink=INK))
