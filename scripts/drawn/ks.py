"""Kansas's plates, drawn against the images on the Division of Vehicles' plate
pages (ksrevenue.gov/dovplates.html), the Department of Wildlife and Parks'
plate page and the sponsors' own pages; references are in
reference-images/kansas/. This module holds the shared sheet and the state,
wildlife and college plates; ks_causes.py the causes, cities and clubs, and
ks_service.py the military and veteran plates."""

from co import oval
from fitted import fit
from greatlakes import INK, NARROW, WHITE, WIDE, rows, spread
from kit import OLDSERIF, SANS, SERIF, SLAB, circle, drawn, g, line, path, poly, rect
from lettering import lab
from newengland import blob

MARKER = "'Marker Felt','Chalkboard SE','Comic Sans MS',cursive"
GEO = [(0, 0), (92, 0), (95, 3), (93, 7), (97, 12), (100, 14), (100, 52), (0, 52)]


def ks(design):
    return drawn("Kansas", design)


def outline(x, y, w, fill="none", **kw):
    """The state's shape, w wide, from its top left."""
    s = w / 100
    return poly([(round(x + a * s, 1), round(y + b * s, 1)) for a, b in GEO], fill, **kw)


def decal(x=252, y=15, w=26, h=11, fill="#17171a", ink=WHITE):
    """The month sticker box."""
    return rect(x, y, w, h, fill) + lab(x + w / 2, y + 5, "MONTH", 4, ink, 15) + lab(x + w / 2, y + 9.4, "DECAL", 4, ink, 14)


def inset(c, sw=1.4, d=5):
    """A rule just inside the edge."""
    return rect(d, d, 300 - d * 2, 150 - d * 2, "none", rx=8, stroke=c, sw=sw)


def number(k, form="0000"):
    import dies
    n, abc = iter(k.number(6)), iter(dies.letters(k.slug, 3) + dies.letters(k.slug + "/2", 3))
    return "".join(next(n) if c == "0" else next(abc) if c == "A" else c for c in form)


def sheet(k, art="", form="0000", x0=126, x1=270, y=42, h=66, s=8.4, ink=INK, face=WHITE, head=INK, hx=150, hy=29, hw=122, hs=22, hf=SLAB,
          foot=None, foot_c=None, fw=None, fx=150, fy=137, fs=11.6, ff=SANS, month=True, over="", hkw=None, fkw=None, body="KANSAS"):
    k.face = face(k) if callable(face) else face
    k.add(art(k) if callable(art) else art)
    k.over(lab(hx, hy, body, hs, head, hw, hf, "900", **(hkw or {})))
    if form:
        spread(k, number(k, form), x0, x1, y, h, s, ink, .72)
    if foot:
        k.over(lab(fx, fy, foot, fs, foot_c or head, fw, ff, "700", **(fkw or {})))
    k.over((decal(**(month if isinstance(month, dict) else {})) if month else "") + over)


def plate(design, art="", **kw):
    @ks(design)
    def paint(k):
        sheet(k, art, **kw)
    return paint


# ------------------------------------------------------------------ state designs

plate("Blackout", rect(13, 11, 40, 38, WHITE, rx=4), form="000AAA", x0=44, x1=248, y=54, h=68, ink=WHITE, face="#0f0f11", head=WHITE, hf=SANS, month=dict(fill=WHITE, ink=INK))

COIL = (path("M28 98C32 90 44 96 56 92C70 90 86 100 104 96C98 102 80 104 62 104S34 104 28 98Z", "#2f3a16") + "".join(oval(66, y, w, 7, "#c9b81e", stroke=INK, sw=2) for y, w in ((93, 22), (83, 19), (73, 16), (64, 12))) + path("M58 60C50 52 56 42 64 44C72 46 74 38 66 34C60 32 54 34 50 36", "none", stroke=INK, sw=8, cap="round") + path("M58 60C50 52 56 42 64 44C72 46 74 38 66 34C60 32 54 34 50 36", "none", stroke="#c9b81e", sw=5, cap="round") +
        path("M54 30L42 36L46 40L54 41C58 38 58 32 54 30ZM43 37L34 36M43 38L35 41", "#c9b81e", stroke=INK, sw=1.4) + circle(51, 34.6, 1.2, INK) + "".join(path(f"M{x} {y}l4 -4l4 4l-4 4z", INK) for x, y in ((48, 94), (62, 95), (76, 94), (52, 84), (66, 85), (54, 74), (68, 74), (60, 65))) + path("M86 92C96 90 100 86 104 88", "none", stroke=INK, sw=4, cap="round"))
for _name in ("Gadsden Flag", "Gadsden Flag motorcycle"):
    plate(_name, COIL + lab(66, 116, "DONT TREAD ON ME", 10, INK, 104, OLDSERIF, "400"), form="0000", x0=130, x1=262, face="#ecd90f", hf=OLDSERIF, hw=102, foot="Kansas State Rifle Association", fw=146, ff=OLDSERIF, fkw=dict(), month=dict(fill=WHITE, ink=INK))


def wildlife(design, sky, ground, animal):
    """The Department of Wildlife and Parks' series: a photograph sky, gold name, gold strip."""
    def art(k):
        band = rect(0, 129, 300, 21, "#f0a81c") + outline(131, 126, 40, WHITE) + rows(151, ("KANSAS", 141, 8, 32), fill=INK) + rows(111, ("SUPPORT", 143, 7.6, 34), fill=INK) + rows(192, ("WILDLIFE", 143, 7.6, 36), fill=INK)
        return rect(0, 0, 300, 150, k.lin(sky)) + "".join(oval(x, y, w, 6, WHITE, opacity=.5) for x, y, w in ((230, 24, 46), (180, 52, 60), (270, 70, 50), (120, 34, 30))) + ground + animal + band
    plate(design, art, form="AA0AA0", x0=98, x1=290, y=46, h=66, ink="#0f1c2c", head="#f0a81c", hx=152, hy=31, hw=134, hs=24, month=False, hkw=dict(stroke="#6a3c08", sw=1.4))


def deer(k=None):
    c, dk = "#a8784c", "#3a2416"
    horns = path("M40 46C30 40 14 34 12 18C12 12 14 6 16 2M20 34C14 32 6 30 4 20M30 40C26 30 26 18 30 8M58 46C68 40 84 34 86 18C86 12 84 6 82 2M78 34C84 32 92 30 94 20M68 40C72 30 72 18 68 8", "none", stroke="#7a5a34", sw=4.4, cap="round", join="round") + path("M40 45C30 39 15 33 13 18C13 12 15 7 17 3M58 45C68 39 83 33 85 18C85 12 83 7 81 3", "none", stroke="#d8b888", sw=1.4)
    neck = blob([(22, 92), (30, 78), (68, 78), (76, 92), (90, 116), (96, 140), (4, 140), (10, 116)], c) + blob([(34, 90), (49, 84), (64, 90), (60, 112), (49, 126), (38, 112)], "#e6d3b8") + path("M34 98C40 104 58 104 64 98", "none", stroke="#b89670", sw=1.4)
    ears = path("M34 54C24 46 12 46 6 52C12 62 24 66 34 62ZM64 54C74 46 86 46 92 52C86 62 74 66 64 62Z", c, stroke=dk, sw=1) + path("M30 56C22 52 16 51 11 53C18 59 24 61 31 60ZM68 56C76 52 82 51 87 53C80 59 74 61 67 60Z", "#e6d3b8")
    face = path("M49 42C60 42 66 50 65 60C64 72 59 80 57 90C55 97 43 97 41 90C39 80 34 72 33 60C32 50 38 42 49 42Z", c, stroke=dk, sw=1) + path("M41 84C43 80 55 80 57 84C57 94 54 97 49 97S41 94 41 84Z", "#ece0cc") + path("M43 80H55C56 85 52 87 49 87S42 85 43 80Z", "#1c1412") + "".join(oval(x, 63, 3.2, 2.8, "#17100c") + path(f"M{x - 5} 59C{x - 2} 56 {x + 2} 56 {x + 5} 59", "none", stroke="#ece0cc", sw=1.4) for x in (39, 59)) + path("M49 46V62", "none", stroke="#7a5230", sw=3)
    return neck + ears + horns + face


wildlife("Hunting", [(0, "#4a90c8"), (.45, "#a9cce0"), (.7, "#f0d4a0"), (1, "#e2a85a")], "".join(path(f"M{x} 130l{(x * 7) % 5 - 2} -{16 + (x * 11) % 9}", "none", stroke="#b8803c", sw=1.6) for x in range(0, 300, 5)) + rect(0, 120, 300, 12, "#a86c2c"), deer())
wildlife("Fishing", [(0, "#4a90c4"), (.4, "#b4d0de"), (.56, "#d8d4b8"), (.6, "#8fa8b0"), (1, "#5f7f8c")], "".join(path(f"M{x} {y}c12 -3 24 3 36 0", "none", stroke="#c3d4d8", sw=1.2) for x, y in ((110, 100), (170, 112), (230, 98), (250, 118), (140, 122), (20, 124))) + "".join(circle(x, y, r, "#e6eef0", opacity=.8) for x, y, r in ((20, 108, 3), (32, 116, 2.4), (62, 114, 3), (74, 106, 2), (10, 118, 2), (50, 120, 3))),
         path("M8 118C2 98 8 76 22 62C32 50 44 42 58 40L74 34C80 32 84 36 82 40L74 48L84 54C84 60 78 62 74 62C70 78 56 96 40 106C28 112 20 114 8 118Z", "#7a8a3c", stroke="#2f3a18", sw=1.4) + path("M14 112C18 96 34 78 50 66C60 60 68 60 74 62C70 78 56 96 40 106C30 111 22 112 14 112Z", "#dfe0b0") + path("M12 100C20 80 36 62 56 52", "none", stroke="#33421c", sw=4, cap="round") + path("M74 48C66 46 62 50 64 56C68 58 76 56 84 54", "#c87a6a", stroke="#2f3a18", sw=1.2) + circle(62, 47, 3.6, "#e2c23a", stroke=INK, sw=1.6) +
         path("M20 64C16 52 22 44 30 42L34 54ZM8 88C-2 82 -4 72 2 68L14 76ZM34 86L30 100L44 90Z", "#5a6a2c", stroke="#2f3a18", sw=1) + path("M52 58C48 66 50 74 56 78", "none", stroke="#2f3a18", sw=1.4))
wildlife("Nongame Wildlife", [(0, "#3f94d0"), (.5, "#a9d4ea"), (.78, "#e9f0ea"), (.8, "#8fae84"), (1, "#7a9a6a")], "".join(oval(x, 122, 16, 6 + x % 4, "#5f7f54") for x in range(90, 300, 18)),
         path("M4 128C24 118 50 116 78 100L82 106C60 122 30 128 8 138Z", "#7a5a40", stroke="#3a281c", sw=1) + path("M6 120C-2 122 -6 130 -8 138L4 134L20 112Z", "#4a5058") + path("M10 104C10 84 22 66 40 58C56 50 76 54 80 68C82 84 70 100 54 108C38 116 16 118 10 104Z", "#e6e2dc", stroke="#4a4c50", sw=1) + path("M12 102C12 84 24 70 40 66C50 72 48 90 36 102C26 112 14 112 12 102Z", "#7f8890") + path("M16 104C18 90 26 80 36 74M22 108C26 96 32 88 40 82M12 98C14 88 20 78 30 72", "none", stroke="#c9ced2", sw=1.6) +
         path("M38 62C44 46 66 40 78 50C84 56 84 62 80 66C68 62 52 62 38 62Z", "#17181c") + path("M52 66C62 62 76 64 84 68C78 74 64 76 52 66Z", WHITE) + path("M62 72C70 70 78 72 82 72C78 82 68 84 60 80Z", "#17181c") + path("M82 58L94 62L82 65Z", "#26282c") + circle(74, 58, 2, "#17181c", stroke="#8a8e94", sw=.8) + path("M46 108L48 120M56 106L58 118", "none", stroke="#3a3c42", sw=2))


def state_park(k):
    stars = "".join(circle(round((i * 61.8) % 300, 1), round((i * 23.7) % 80, 1), .5 + i % 3 * .3, WHITE, opacity=.9) for i in range(110))
    way = "".join(oval(round(x + (i * 13) % 26, 1), y, 12, 5, c, opacity=.22) for i, (x, y) in enumerate(((30 + j * 6, 110 - j * 7) for j in range(17))) for c in ("#c3c4e0", "#8f8fc0"))
    folk = path("M8 150V92C6 82 12 74 20 74C28 74 32 82 30 92L40 60L44 62L36 98L32 150ZM36 150V112C34 104 38 98 44 98C50 98 52 104 50 112V150Z", "#0c0d14") + circle(20, 66, 7, "#0c0d14") + circle(44, 91, 5.4, "#0c0d14")
    tent = path("M62 128C64 108 74 94 86 94C98 94 106 108 108 128Z", "#f29a1c") + path("M86 94C80 104 76 116 76 128H96C96 116 92 104 86 94Z", "#d87a0c") + path("M86 98C82 108 82 118 82 128H90C90 118 90 108 86 98Z", "#5a2c08")
    return rect(0, 0, 300, 150, k.lin([(0, "#0f1838"), (.45, "#5a6488"), (.75, "#c3c8d4"), (1, "#8a909c")])) + stars + way + path("M0 116C60 106 140 122 300 112V150H0Z", "#3a4048", opacity=.45) + folk + tent + rect(254, 8, 38, 34, WHITE)


plate("State Park", state_park, form="A0A00", x0=94, x1=280, y=48, ink="#0c0d14", head=WHITE, hw=146, hs=25, hy=31, month=False, foot="SUPPORT KANSAS STATE PARKS", foot_c=INK, fw=152, fs=10.4, ff=WIDE)
plate("Ducks Unlimited", path("M36 116C8 96 6 62 24 46C42 32 68 38 78 54C84 62 98 66 116 68C122 70 120 75 114 76C98 78 84 78 72 74C62 72 54 78 52 88", "none", stroke=INK, sw=4.4, cap="round", join="round") + path("M36 116C40 114 42 110 40 106", "none", stroke=INK, sw=4.4, cap="round") + circle(58, 56, 3.4, INK) + path("M76 66C90 71 102 72 114 72", "none", stroke=INK, sw=1.6), x0=128, x1=278, hs=23, hw=134, foot="DUCKS UNLIMITED", fw=138, fs=12.4, ff=OLDSERIF, month=False, face="#f8f8f8")


def pet(k):
    dog = path("M40 118C36 96 40 82 46 74C40 74 34 70 34 64C40 60 42 54 48 50L56 42L64 48C74 56 80 74 80 94C80 104 78 112 74 118Z", "#6a3a9c")
    cat = path("M30 118C22 112 20 98 28 90C24 84 25 76 28 70L34 75H41L47 70C50 78 50 84 47 90C54 98 54 112 48 118Z", "#b9a0dc", stroke=WHITE, sw=2)
    return rect(8, 18, 284, 12, "#f0cf96") + rect(76, 12, 150, 24, WHITE) + dog + cat + path("M22 116C12 114 12 104 20 102", "none", stroke="#b9a0dc", sw=4, cap="round")


plate("I'm Pet Friendly", pet, form="AA000", x0=96, x1=276, head="#7a4ab4", hs=23, hw=134, foot="I’m Pet Friendly", foot_c="#6a3a9c", fw=130, fs=13.6, ff=SLAB)
plate("Kansas FFA", lambda k: rect(0, 104, 300, 10, "#f5c518") + rect(0, 114, 300, 36, "#0f4c96") + circle(50, 78, 40, WHITE) + fit("badges.corn_seal", 50, 66, h=98, gold="#f0c42c", dk="#3a4a6c", ink="#0f4c96"), form="00000", x0=108, x1=276, y=38, h=62, head="#0f4c96", foot="AGRICULTURAL EDUCATION", foot_c=WHITE, fw=188, fs=13, fx=178, fy=136, ff=SLAB, month=False)


# ------------------------------------------------------------------ colleges

GREY = "#eeeeec"
plate("Benedictine College", path("M22 36H56C72 36 78 46 74 58C71 65 66 67 62 69C72 72 80 78 78 90C76 100 68 104 56 104H22L28 98V42Z", INK) + path("M48 44H54V58H66V64H54V94H48V64H38V58H48Z", GREY, stroke="#a8202c", sw=2), form="00000", x0=92, x1=276, face=GREY, head="#a8202c", foot="BENEDICTINE COLLEGE", fw=138, ff=OLDSERIF, month=dict(fill="#2a2a2e"))
plate("Emporia State University", path("M92 48V66L80 60C64 60 50 66 40 78C52 92 66 96 80 96L92 88V108H58C34 108 14 96 12 78C16 60 36 48 58 48Z", INK) + path("M88 54V60C66 54 44 62 32 78C44 96 66 102 88 98V102H60C40 102 20 92 18 78C24 62 42 54 60 54Z", "none", stroke="#b8924a", sw=1.8) + path("M42 78L92 70V86Z", INK) + path("M50 78L88 73V83Z", "none", stroke="#b8924a", sw=1.6) + rows(54, ("EMPORIA STATE", 122, 10, 82), ("UNIVERSITY", 131, 7.4, 82), family=OLDSERIF), form="00000", x0=102, x1=284, face=GREY, hs=23, hw=138)
plate("Fort Hays State University", fit("mascots.lion_face", 40, 66, h=60, mane="#2a2a2c", face="#f0c81c", dark=INK, grey="#e6e6e8") + rows(40, ("FORT HAYS STATE", 110, 7.6, 62), ("UNIVERSITY", 119, 7.6, 42), family=NARROW, weight="900"), x0=104, x1=260, head="#4a4a4c", hs=24, hw=134, month=False)


def clock_tower():
    brick, dk = "#8a3428", "#4a1a14"
    return (path("M50 30L52 14L54 30L62 70H42Z", "#3a5450") + path("M42 70L46 60L48 70ZM56 70L58 60L62 70Z", "#2a403c") + rect(41, 70, 22, 60, brick) + rect(39, 68, 26, 4, dk) + circle(52, 82, 6.4, WHITE, stroke=dk, sw=1.4) + path("M52 78V82L55 84", "none", stroke=INK, sw=1.2) + rect(39, 92, 26, 3, dk) + "".join(path(f"M{x} 112V101C{x} 97 {x + 5} 97 {x + 5} 101V112Z", "#26180f") for x in (44, 55)) + rect(39, 114, 26, 3, dk) + "".join(path(f"M{x} 130V121H{x + 5}V130Z", "#26180f") for x in (44, 55)))


plate("Friends University", g(lab(0, 0, "FRIENDS", 22, "#8a2a24", 96, OLDSERIF), 21, 82, rotate=-90) + g(lab(0, 0, "UNIVERSITY", 11, "#8a2a24", 96, SANS, "400"), 34, 82, rotate=-90) + clock_tower(), x0=104, x1=262, head="#8a2a24", hx=156, hs=25, hw=150, month=False)


def busters(k):
    rays = "".join(path(f"M150 80L{x1} {y1}L{x2} {y2}Z", "#fbd25a") for x1, y1, x2, y2 in ((-40, -20, 20, -60), (70, -60, 110, -60), (150, -60, 190, -60), (230, -60, 290, -60), (340, -10, 340, 30), (340, 66, 340, 98), (340, 130, 320, 190), (250, 210, 200, 210), (150, 210, 110, 210), (60, 210, 0, 210), (-40, 170, -40, 130), (-40, 96, -40, 60)))
    letter = path("M40 44H88L84 62H46C40 62 38 68 38 74C36 82 38 86 44 86H60L62 80H50L54 68H84L78 104H34C18 104 12 94 16 76C20 56 26 44 40 44Z", WHITE, stroke=INK, sw=5, join="round")
    return rays + letter + path("M40 44H88L84 62H46C40 62 38 68 38 74C36 82 38 86 44 86H60L62 80H50L54 68H84L78 104H34C18 104 12 94 16 76C20 56 26 44 40 44Z", WHITE, stroke="#8a5a1c", sw=1.4, join="round")


plate("Garden City Community College", busters, form="000000", x0=98, x1=280, face="#f5b81c", hw=134, foot="BRONCBUSTERS", fw=182, fs=17, ff=SLAB, fy=136, month=False)
plate("Kansas State University", fit("mascots.wildcat_swept", 56, 62, w=74, c="#4a2a8c") + lab(54, 114, "K-STATE", 17, "#4a2a8c", 72, WIDE, "900"), form="00000", x0=102, x1=280, face="#f0f0ee", head="#4a2a8c", hs=25, hw=154, foot="GO WILDCATS", fw=124, fs=14, ff=SLAB, month=False)
plate("Pittsburg State University", rect(20, 34, 64, 74, "#c8202e") + rect(52, 34, 32, 74, "#f5c518") + path("M36 66C36 50 44 44 52 44V98C42 98 34 92 34 84C30 82 30 74 36 72Z", "#f5c518") + path("M52 44C60 44 68 50 68 66C74 72 74 82 70 84C70 92 62 98 52 98Z", "#c8202e") + path("M38 62L50 66V70L38 68ZM42 74A3 3 0 1 0 48 74ZM40 88C44 85 48 84 52 84V88C48 88 44 89 40 91Z", "#c8202e") + path("M66 62L54 66V70L66 68ZM56 74A3 3 0 1 0 62 74ZM64 88C60 85 56 84 52 84V88C56 88 60 89 64 91Z", "#f5c518") + lab(52, 122, "PITT STATE", 12.4, "#c8202e", 66, NARROW, "900"), form="AAA000", x0=96, x1=282, head="#c8202e", hs=24, hw=150, foot="OAGAAG", fw=64, fs=14, ff=SERIF, fy=138, month=False)


def bird(k):
    """A cartoon bird in the school's colours: blue body, red head, yellow beak and boots."""
    blue, red, gold = "#1f3f94", "#d8242c", "#f5c01c"
    return (path("M34 112L30 124H22L18 128H36L42 114ZM58 112L62 122L56 128H78L74 122L66 120L66 110Z", gold, stroke=INK, sw=1.2) + blob([(20, 86), (30, 78), (54, 76), (70, 86), (72, 102), (62, 114), (40, 116), (24, 106)], blue, stroke=INK, sw=1.2) + path("M22 88L8 80L14 94L6 98L22 104Z", blue, stroke=INK, sw=1.2) + blob([(38, 80), (34, 66), (42, 54), (58, 50), (70, 58), (72, 70), (62, 80)], red, stroke=INK, sw=1.2) + path("M46 54L42 44L52 50L54 42L60 52Z", red, stroke=INK, sw=1) + path("M66 60C76 58 86 62 92 72C82 72 76 74 72 80C66 78 62 70 66 60Z", gold, stroke=INK, sw=1.2) + path("M70 70C78 68 86 70 92 72", "none", stroke=INK, sw=1.2) + circle(60, 62, 4.4, WHITE, stroke=INK, sw=1) + circle(61.4, 62, 2, INK) + lab(48, 103, "KU", 17, WHITE, 26, SERIF, "900"))


plate("University of Kansas", bird, form="00000", x0=100, x1=278, face="#f0f0ee", head="#3a3480", hs=25, hw=154, foot="ROCK CHALK", fw=112, fs=14, fy=138)


def walker(k):
    c = "#1f3f8a"
    return (path("M46 24H60L62 36H68V39H42V36H46Z", c) + path("M46 40H62C64 48 60 56 54 56C48 56 46 50 46 40Z", c) + path("M40 58L62 56C70 64 70 78 64 86L44 88C36 80 34 68 40 58Z", c) + path("M42 60C30 66 22 72 14 74L24 82L38 78ZM62 58C70 56 74 48 70 40L64 44L62 54ZM64 84L74 96L82 94L84 102L76 106L52 88ZM44 86L40 104L24 122H16L20 112L30 98L32 84Z", c) + path("M54 58L50 72L56 84M44 66L52 62", "none", stroke=WHITE, sw=1.6) + path("M50 45H52M58 45H60M51 51H57", "none", stroke=WHITE, sw=1.4))


plate("Washburn University", g(walker(None), 0, -6, .92) + rows(52, ("WASHBURN", 122, 11, 78), ("ICHABODS", 132, 10.4, 68), fill="#1f3f8a", family=SLAB, weight="900"), form="00000", x0=106, x1=268, ink="#23448f", face="#fbfbfd", head="#4a5a9c", hf=SERIF, hs=23, hw=134, month=False)


def shock(k):
    gold = "#f5c81c"
    ears = "".join(g(line(0, 0, 0, -20, INK, 4.6) + line(0, 0, 0, -20, gold, 3) + "".join(oval(x, y, 3.4, 5.4, gold, stroke=INK, sw=1) for x, y in ((-4, -20), (4, -20), (-4, -28), (4, -28), (0, -35))), 54, 62, rotate=a) for a in (-72, -44, -18, 10, 38, 66))
    body = path("M36 62L72 62L76 74L68 94L62 112H46L40 94L32 74Z", gold, stroke=INK, sw=1.6) + path("M34 80H74L70 90H38Z", INK) + rows(54, ("WSU", 88.4, 8.4, 20), fill=gold, family=SLAB) + "".join(line(x, 64, x + (54 - x) * .3, 78, INK, 1) for x in (42, 48, 54, 60, 66)) + "".join(line(54 + (x - 54) * .7, 92, 54 + (x - 54) * .5, 111, INK, 1) for x in (42, 48, 54, 60, 66))
    return ears + body + lab(54, 126, "WICHITA STATE", 9.4, INK, 60, NARROW, "900")


plate("Wichita State University", shock, x0=110, x1=262, hs=25, hw=150, month=False)
