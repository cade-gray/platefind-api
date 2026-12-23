"""Louisiana's special interest plates, second half: Black Bear to WWOZ. See
la.py for the frame and motifs.py for the shared pictures. Emblems are generic
drawings or lettering in the right colours, never an organisation's artwork."""


import badges as b
import emblems as em
import insignia as ins
import motifs as m
import varsity as v
from kit import CONDENSED, OLDSERIF, SANS, circle, g, line, path, poly, rect, star
from la import NAVY, boot, code, fleur, la, num, plain, rim, script, slots, state_flag, state_seal, words
from la_college import PALE, SLABF, bands, ring_words
from la_orgs import org
from la_special import BLK, CURSIVE, HAND, caps_words, inside
from lettering import lab

ORANGE_RED = "#c0561f"


def footprint(x, y, a, c="#1c1c20", s=1):
    """A bear's hind print."""
    return g(path("M0 5 C-3 4 -3 -1 -1 -3 C1 -5 4 -4 4 -1 C4 2 3 5 0 5 Z", c) + "".join(circle(-2.6 + i * 1.9, -5.4 - (i in (1, 2, 3)) * .8, .9, c) for i in range(5)), x, y, s, rotate=a)


# ------------------------------------------------------------------ wildlife

@org("Louisiana Black Bear", "BB", 110, 138, x1=282, head=None, digits="#2c2a30", edge="#4a4c54", mark=False, cw=24, ctop=43, cbot=106)
def black_bear(k):
    k.over(lab(148, 32, "Louisiana", 27, "#a53028", 150, CURSIVE, "600"))
    k.add(g(m.bear_palmetto("#3d2b14", "#f4f5f8", "#23452c"), 11, 41, 1.0), "".join(footprint(x, y, a, s=.96) for x, y, a in ((258, 23, 70), (286, 22, 80), (212, 40, 60), (237, 38, 75))))
    k.over(lab(36, 114, "S", 19, BLK, 11, OLDSERIF), lab(55.4, 114, "AVE", 14, BLK, 27, OLDSERIF))
    caps_words(k, "The Louisiana Black Bear", 31, 133.6, 201, 18.4, 14, BLK)


@org("Large Mouth Bass", "LM", 96, 130, x1=284, face="#dde5e6", digits="#27305c", edge="#5a7aa0", mark=False, hole=False, ctop=45, cbot=108)
def bass_angler(k):
    w = "".join(f"M{x} {y} q6 -2 12 0" for x, y in ((70, 96), (130, 100), (180, 94), (240, 98), (110, 118), (210, 120), (260, 112), (20, 132), (90, 138), (150, 140)))
    inside(k, path("M4 4 L38 4 L40 60 C42 72 46 78 48 84 L4 84 Z", "#8f979c") + path("M9 4 L8 84 M15 4 L16 70 M21 4 L20 60 M27 4 L28 66 M33 4 L33 70 M12 20 L12 60 M24 30 L24 60", "none", stroke="#5f676e", sw=1.3) + rect(0, 82, 300, 68, k.lin([(0, "#5f8cc6"), (1, "#3d68ac")])) + path(w, "none", stroke="#a9c6e6", sw=.9) +
           "".join(em.fir(x, 60, h, "#3a4644") for x, h in ((56, 26), (63, 34), (71, 28), (79, 20))) + rect(44, 59, 60, 2, "#3a4644"))
    slots(k, "#c4ccd2", "#6a747c")
    bass_leap(k, 42, 80, .96)
    words(k, "Bass Angler", 124, 21, 136, 144, "#dfe8ee", OLDSERIF)


def bass_leap(k, x, y, s=1.0):
    """A largemouth curling out of the water, jaws open to the right; about 70
    wide and 66 tall round (x, y)."""
    dk, g1, g2 = "#23301f", "#5f8a35", "#c9dc8a"
    out = path("M-12 22 C-22 24 -28 32 -30 42 C-22 42 -12 38 -6 32 Z", g2, stroke=dk, sw=.9) + path("M12 32 C16 40 18 50 16 56 C24 50 32 42 36 32 C30 28 24 24 20 24 Z", g2, stroke=dk, sw=.9)
    out += path("M-32 -10 C-30 -26 -14 -36 2 -34 C12 -33 22 -30 28 -24 C24 -22 20 -22 18 -20 C24 -18 26 -12 24 -8 C18 -8 10 -4 4 0 C-4 6 -2 14 6 20 C12 24 20 26 24 28 C18 32 10 32 2 30 C-18 26 -34 10 -32 -10 Z", g1, stroke=dk, sw=1.2, join="round")
    out += path("M-24 -4 C-22 10 -10 22 10 28 C4 24 -4 18 -6 8 C-6 2 0 -4 6 -6 C2 -12 -8 -14 -14 -12 C-20 -12 -24 -10 -24 -4 Z", g2) + path("M-26 -14 C-26 4 -12 20 8 27", "none", stroke=dk, sw=2.6, cap="round")
    out += path("M18 -20 C24 -18 26 -12 24 -8 C18 -8 12 -10 10 -14 Z", "#8a3a34", stroke=dk, sw=.8) + path("M-6 -30 C-10 -36 -18 -40 -24 -38 C-28 -34 -30 -28 -30 -22 Z", g1, stroke=dk, sw=1) + path("M-10 -36 L-16 -28 M-17 -38 L-22 -26 M-23 -37 L-27 -23", "none", stroke=dk, sw=.8)
    out += path("M0 -30 C-6 -24 -6 -16 0 -10", "none", stroke=dk, sw=1.2) + path("M-8 -6 C-2 -4 2 2 0 8 C-6 6 -10 0 -8 -6 Z", g2, stroke=dk, sw=.8)
    k.add(g(out + circle(9, -25, 3, "#f4e7a0", stroke=dk, sw=.7) + circle(9.4, -25, 1.6, dk), x, y, s))


@org("Protect Our Forest", "OF", 105, 134, x1=287, face="#d5d1de", head="#0f2a26", digits="#27305c", cfill="#1c2350", mark=False, hole=False, cw=29, ctop=44, cbot=106)
def forestry(k):
    inside(k, path("M0 128 C40 118 80 124 120 128 C170 130 220 116 300 122 L300 150 L0 150 Z", "#9a7a4e"))
    slots(k)
    k.add(g(m.pine("#14332f", "#3a1f18"), 13, 13, 1.03), g(m.oak("#1f6a2c", "#124a1c", "#3a1f18", seed=8, w=62, h=62), 28, 63))
    k.over(lab(149, 131, "FORESTRY", 16, BLK, 91, OLDSERIF), lab(149, 141, "RENEWABLE•SUSTAINABLE", 9.6, BLK, 135, OLDSERIF))


@org("Wild Dolphins", "DP", 115, 131, x1=284, head=None, digits="#1c1c22", edge="#5a6a8a", mark=False, hole=False, cw=23, ctop=46, cbot=104)
def dolphins(k):
    gl, o = "#f0c25c", "#df8c34"
    inside(k, rect(0, 0, 300, 112, "#ecc566") + path("M0 6 C40 2 90 12 160 6 C220 2 260 10 300 6 L300 16 C240 20 180 12 120 18 C70 22 30 14 0 20 Z M0 30 C40 24 70 32 110 28 C160 24 230 34 300 26 L300 40 C240 44 200 36 150 42 C100 46 40 36 0 42 Z M80 58 C130 50 200 60 300 52 L300 66 C240 70 160 62 100 70 Z M100 80 C160 74 230 84 300 76 L300 96 C230 98 170 92 100 96 Z", o) +
           rect(0, 108, 300, 42, k.lin([(0, "#5b7fc0"), (1, "#3d62ac")])) + "".join(path(f"M{x} {y} l{w_} -1.6 l{w_ * .6} 1.6 Z", gl) for x, y, w_ in ((66, 122, 14), (92, 130, 10), (130, 114, 16), (170, 122, 12), (206, 112, 18), (240, 124, 14), (262, 134, 12), (150, 134, 10), (28, 134, 12), (190, 136, 14))))
    slots(k)
    c, dk, lt = "#a9acb8", "#23252d", "#eef0f4"
    k.add(path("M4 112 C2 80 4 50 18 38 C28 30 40 28 48 24 C54 20 60 18 62 21 C64 26 56 32 52 40 C50 52 56 64 64 74 C72 84 80 98 84 112 Z", c, stroke=dk, sw=1, join="round"),
          path("M62 21 C64 26 56 32 52 40 C50 52 56 64 60 72 C50 78 44 70 41 58 C38 46 42 34 48 27 C54 21 60 18 62 21 Z", lt), path("M47 28 C52 26 56 24 60 21.6", "none", stroke=dk, sw=.8), path("M14 46 C20 40 28 38 34 42 C30 46 24 46 20 52 C16 58 12 64 8 70 C8 60 10 52 14 46 Z", lt), circle(36, 45, 1.8, dk),
          path("M12 80 C16 92 26 104 40 112 L4 112 C4 100 6 88 12 80 Z", dk), path("M44 86 C58 94 72 104 80 116 C64 114 50 106 44 86 Z", dk, stroke=lt, sw=.6))
    k.add(path("M56 78 C60 72 68 66 76 68 C86 70 98 84 104 112 L66 112 C72 100 70 90 64 82 Z", c, stroke=dk, sw=1), path("M56 78 C62 80 68 78 74 76 C82 80 80 92 72 100 C72 92 68 86 62 82 Z", lt), circle(75, 74, 1.4, dk))
    inside(k, path("M4 110 C30 106 60 114 110 109 L110 114 C70 118 30 112 4 116 Z", "#5b7fc0"))
    script(k, "#14151a", edge="#ecd9a0", esw=.8, sw=3)
    k.over(lab(149, 136, "Protect Wild Dolphins", 15.6, "#1f2c50", 134, CURSIVE, "600"))


@org("Quail Forever", "BU", 77, 98, 3, x1=206, head=ORANGE_RED, digits="#44443c", edge="#6a6d78", ctop=44, cbot=108, cw=25)
def quail_forever(k):
    k.add(g(m.longleaf(h=122), 4, 18, 1.0), g(m.quail_wings(), 211, 37, 1.0))
    slots(k)
    words(k, "Bring Back The Bobwhite", 151, 17.6, 137.6, 150, "#4a4d5c", CONDENSED)


@org("White Tail Deer", "WD", 118, 137, x1=286, face="#e4eaec", digits="#27356e", edge="#6a86b0", ctop=48, cbot=106, cw=25)
def white_tail(k):
    k.add(boot(8, 28, 2.24, "#d8502c", BLK, 1), g(m.whitetail("#7d6252", BLK, "#5f4a3c"), 7, 28, .92))
    k.over(lab(150, 137, "Preserve Our Hunting Heritage", 15.6, "#2c3f7c", 180, CURSIVE, "600"))


@org("Wild Turkey Federation", "WT", 105, 134, x1=280, digits="#33395a", edge="#7a8094", ctop=44, cbot=108, cw=26)
def wild_turkey(k):
    k.add(g(m.strutter(), 10, 41, .98))
    words(k, "PRESERVE THE", 112, 12.4, 127, 152, "#3f4450", OLDSERIF)
    words(k, "WILD TURKEY", 104, 12.4, 139, 150, "#3f4450", OLDSERIF)


# -------------------------------------------------------------- work and trades

@org("Louisiana Motor Transport", "MT", 84, 117, x1=265, face="#cdc7bb", digits="#27304a", edge="#3a4258", mark=False, cw=29, ctop=48, cbot=112)
def motor_transport(k):
    inside(k, path("M60 92 C120 84 170 60 200 4 C214 30 240 52 296 66 L296 84 C240 88 220 110 200 130 C180 118 120 112 40 146 L4 146 L4 118 Z", "#a3a19c") + path("M60 100 C130 92 190 88 296 74 C230 96 180 116 150 146 L90 146 C100 130 90 112 60 100 Z", "#b7b3aa"))
    slots(k, "#dedad0", "#8a8880")
    k.add(g(m.rig_front("#28314c", "#ddd5c4"), 6, 49, .94))
    k.over(lab(122, 138, "THANK A TRUCKER", 12.4, "#26304c", 98, "Impact,'Arial Narrow',sans-serif", "700"), lab(198, 138, "LMTA", 13.4, "#26304c", 42, "Impact,'Arial Narrow',sans-serif", "700"))
    k.add(rect(176, 139.4, 50, 2, "#26304c"), "".join(circle(x, 142, 1.9, "#26304c") for x in (182, 187, 204, 209, 219)), path("M220 139.4 L220 130 L225 130 L228 135 L228 139.4 Z", "#26304c"))


def notary_fleur(k):
    d, f = "#5a4620", "#d9a862"
    k.add(fleur(43, 78, 76, f, d, 1.1, band=f), path("M43 44 L43 66", "none", stroke=d, sw=.8), state_seal(43, 84, 14, "#6a6d74", "#f6f6f8"))


@org("Louisiana Notary", "NP", 98, 126, 3, x1=230, head=ORANGE_RED, digits="#44443c", edge="#6a6d78", cw=26, ctop=44, cbot=108)
def notary(k):
    notary_fleur(k)
    k.add(state_flag(246, 14, 41, 32, "#3a3446"))
    words(k, "CIVIL LAW", 102, 15.6, 127, 150, "#4a4d54", OLDSERIF)
    words(k, "Louisiana Notary", 104, 13, 139.6, 151, "#4a4d54", OLDSERIF)


@org("Louisiana Notary Association", "LN", 107, 137, x1=280, head=ORANGE_RED, digits="#54543e", edge="#6a6d78", ctop=48, cbot=106, cw=24)
def notary_association(k):
    r, y = "#a8511f", "#c9b04a"
    k.add(boot(15, 40, 1.96, r, r, .6), circle(48, 76, 32, "none", stroke=y, sw=2), circle(48, 76, 30.4, "none", stroke="#8a7424", sw=.6), circle(48, 76, 19.6, r, stroke=y, sw=1.4),
          ring_words(48, 76, 32, "LOUISIANA", "NOTARY ASSOCIATION", "#e6cf6a", 20, 132, 168, OLDSERIF, "700", .7), path("M46 92 L46 70 L47 64 L48 58 L49 64 L50 70 L50 92 Z M34 92 L34 85 L42 85 L42 80 L46 80 L46 92 Z M62 92 L62 85 L54 85 L54 80 L50 80 L50 92 Z", "#e6cf6a", stroke="#8a7424", sw=.4), rect(32, 91.4, 32, 1.8, "#e6cf6a"))
    words(k, "Civil Law Notary", 158, 18.4, 138, 150, "#4a4d5c", OLDSERIF)


@la("Louisiana Nurses Foundation")
def nurses(k):
    bl, r, n = "#1d55b4", "#b8242e", "#2f4470"
    k.face = "#fdfdfe"
    rim(k, BLK, 1.4)
    k.over(lab(146, 31, "Louisiana", 25, r, 107, OLDSERIF, "700"))
    slots(k, "#ffffff", "#2a2c34", x0=66, x1=232)
    k.add(g(boot(0, 0, 1, bl, bl, .2), 6, 24, 2.8, sy=2.3), rect(121, 47, 172, 56, "#c9d0dc"))
    k.add(path("M10 82 L30 82 L31 92 L33 64 L35 102 L37 78 L38.4 84 L40 82 L63 82 L64 92 L66 64 L68 102 L70 78 L71.4 84 L73 82 L102 82", "none", stroke="#c01f3c", sw=1.7, join="round"))
    k.over(lab(33, 52, "NURSE", 15.6, "#f6f8fc", 57, OLDSERIF, "700"), lab(145, 129, '"Caring for Louisiana"', 19, n, 202, OLDSERIF, "600"), lab(150, 143, "Louisiana Nurses", 15.4, r, 126, OLDSERIF, "700"))
    code(k, "NF", 134, 20, 49, 100, n)
    num(k, 4, 168, 290, 49, 51, n, 7)


@org("Professional Geoscientist", "GO", 82, 97, 5, x1=275, head="#2c2e34", digits="#4a4d50", edge="#5a5d64", mark=False, ctop=47, cbot=106, cw=23)
def geoscientist(k):
    c = "#3f4246"
    k.add(circle(37, 76, 28, c), circle(37, 76, 19.6, PALE), ins.arc_text("Louisiana Board of Professional Geoscientists", 21.6, 0, 5.4, "#eef0f2", span=262, family=SANS, weight="700", cx=37, cy=76), boot(23.4, 62, .74, "#fafbfc", c, .8))
    k.add(g(path("M-6 6 L5 -5 M6 6 L-5 -5", "none", stroke=c, sw=1.2) + path("M3 -8 C6 -7 8 -5 8 -3 M-3 -8 L-8 -3", "none", stroke=c, sw=2), 32, 70, .8))
    words(k, "Professional Geoscientist", 166, 14, 130, 150, "#3f4246", SANS, "700")


@org("Volunteer Firefighters", "VF", 88, 102, 5, x1=278, head=ORANGE_RED, digits="#44443c", edge="#6a6d78", ctop=44, cbot=108, cw=24)
def volunteer_fire(k):
    c = "#c8502c"
    k.add(g(b.fire_cross("#fbf6f4", c, "#fbf6f4", "F", ring="#fbf6f4", lc=c, sw=1.4), 42, 75, .88), g(b.fire_cross("none", c, "none", "", ring="none", sw=.7), 42, 75, .76))
    words(k, "VOL. FIREFIGHTER", 150, 17.6, 137, 151, "#44464c", OLDSERIF)


# -------------------------------------------------------------- health and causes

@org("Louisiana Organ Donation", "DL", 113, 139, x1=289, digits="#1f2a2c", edge=BLK, cw=28, ctop=43, cbot=112, face="#e6eef2")
def organ_donation(k):
    ink = "#22282c"
    k.over(lab(57, 48, "Donate", 13, ink, 44, HAND, "800"), lab(56, 61, "Life.", 13, ink, 27, HAND, "800"))
    k.add(g(m.heart("#b8432f"), 24, 68, 1.05))
    k.over(ins.arc_text("Leave a Legacy.", 190, 180, 13.4, ink, span=30, cx=62, cy=-60, family=HAND, weight="800", inside=True))


@la("Lung Cancer")
def lung_cancer(k):
    w = "#e2e8f0"
    k.face = k.lin([(0, "#2f6cb8"), (1, "#2660aa")])
    rim(k, "#8aa8d0", 1.2)
    k.over(lab(150, 31, "Louisiana", 25, w, 142, SANS, "400", ls=1.5))
    slots(k)
    lung = "M46 47 C28 47 8 58 6 78 L6 98 C26 99 40 90 44 78 C46 70 46 56 46 47 Z"
    k.add(g(path(lung, "none", stroke=w, sw=5, join="round"), 1, 1), g(path(lung, "none", stroke=w, sw=5, join="round"), 99, 1, -1, sy=1))
    code(k, "LU", 113, 22, 44, 106, w, "400")
    num(k, 4, 136, 288, 44, 63, "#f4f6f8")
    k.over(lab(152, 134, "Shine a Light on Lung Cancer", 14.6, w, 157, CONDENSED, "600"))


@org("Motorcycle Awareness", "WM", 108, 128, x1=284, face="#e2e9ec", digits="#3f4c78", edge="#6a86b0", cw=26, ctop=46, cbot=108)
def motorcycle(k):
    y, dk = "#e8a727", "#2c2b2a"
    k.add(poly([(45, 34), (90, 77), (45, 120), (0.6, 77)], y), poly([(45, 39), (84.6, 77), (45, 115), (5.6, 77)], "none", stroke=dk, sw=1.3), g(m.moto(dk), 12, 54, 1.0))
    k.over(lab(21, 131, "MAE", 13, "#3a4668", 38, "'Arial Black',Arial,sans-serif", "900"), lab(21, 136.4, "MOTORCYCLE AWARENESS", 3.6, "#3a4668", 38, SANS, "700"))
    words(k, "Watch for motorcycles", 157, 17.6, 137.6, 145, "#33395e", CONDENSED, "800", style="italic")


@org("Seymore D. Fair", "SF", 97, 131, x1=282, head=None, digits=BLK, edge=BLK, face="#e2e4e8", mark=False, hole=False, cw=19, ctop=46, cbot=106)
def seymore(k):
    bl, dk, w, o, y = "#4ba3dc", "#1f2430", "#f2f3f6", "#dd9a38", "#eadb8a"
    slots(k, BLK, "#4a4c54")
    k.over(lab(152.6, 33.4, "LOUISIANA", 22, BLK, 147, "'Arial Black',Arial,sans-serif", "900"), lab(151, 32, "LOUISIANA", 22, "#c8242e", 147, "'Arial Black',Arial,sans-serif", "900"), lab(151, 41.6, "IS BETTER WITH", 6.4, "#c8242e", 78, SANS, "800"))
    # a pelican ringmaster in top hat and tails, holding a sign
    k.add(path("M12 82 C6 92 10 108 14 122 L18 126 L22 120 C20 106 24 92 22 84 Z", bl, stroke=dk, sw=.9), path("M10 100 L22 98 M11 108 L21 107", "none", stroke=y, sw=2),
          path("M33 102 C28 108 28 118 34 126 L48 126 L46 118 C50 112 52 106 50 100 Z", bl, stroke=dk, sw=.9), path("M34 126 C40 122 52 120 60 124 C60 128 50 130 36 129 Z", o, stroke=dk, sw=.8), path("M50 100 L54 114 L48 118 Z", o, stroke=dk, sw=.7),
          path("M22 72 C24 62 34 54 42 54 C50 56 54 66 56 76 C58 88 54 98 48 102 C42 104 32 104 26 98 C22 90 20 80 22 72 Z", w, stroke=dk, sw=.9), path("M22 72 C24 62 32 55 40 54 L36 76 L32 98 L22 104 L16 98 C20 90 20 80 22 72 Z M44 55 C52 58 56 66 57 78 L50 80 Z", bl, stroke=dk, sw=.9), path("M39 56 L36 76 L32 98 M46 57 L50 79", "none", stroke=y, sw=2),
          path("M24 64 C14 66 8 74 10 80 L18 80 L28 74 Z", bl, stroke=dk, sw=.9), circle(13, 81, 4, w, stroke=dk, sw=.8), path("M54 62 L64 72 L60 78 L52 72 Z", bl, stroke=dk, sw=.9), circle(66, 77, 3.6, w, stroke=dk, sw=.8),
          path("M28 40 C26 32 34 26 42 28 C48 30 50 36 46 42 C42 46 40 50 42 56 L34 56 C32 50 30 46 28 40 Z", w, stroke=dk, sw=.9), path("M38 38 C48 36 60 32 63 27 C66 38 60 50 50 54 C42 54 38 46 38 38 Z", o, stroke=dk, sw=.9), path("M39 40 C48 40 58 36 63 29", "none", stroke=dk, sw=.7), circle(40, 34, 2.4, "#fff", stroke=dk, sw=.7), circle(40.8, 34.2, 1.1, dk), circle(28, 38, 3, w, stroke=dk, sw=.6),
          path("M20 30 C28 34 42 32 52 24 L50 20 C42 26 28 28 20 26 Z", bl, stroke=dk, sw=.9), path("M22 25 L16 8 C24 10 36 8 42 4 L46 20 C38 26 28 27 22 25 Z", w, stroke=dk, sw=.9), path("M16 8 C19 9 22 9 25 8.6 L30 26 L22 25 Z M33 7 L42 4 L46 20 L39 24 Z", bl), path("M21 22 C30 24 40 21 45.6 17.6 L46 21 C38 26 28 27 22 25 Z", y, stroke=dk, sw=.6),
          rect(52, 79, 34, 24, w, 3, stroke=dk, sw=.9), lab(69, 90, "ME", 10, "#c8242e", 17, SLABF, "900"), lab(69, 100, "100%", 9.6, "#c8242e", 28, SLABF, "900"), path("M36 56 L44 58 L38 62 L32 60 Z", y, stroke=dk, sw=.6))
    k.over(lab(28, 136, "Seymore D'Fair", 6.6, BLK, 40, HAND, "700"), lab(24, 142, "Foundation", 6.6, BLK, 30, HAND, "700"), lab(150, 137, "drug-free!", 23, BLK, 139, "'Marker Felt','Comic Sans MS',cursive", "700", style="italic"))
    k.add(em.ribbon(273, 13, 28, "#c8242e", "#8a161e", 12), star(272, 27, 5.6, "#e8c860", .8, points=8, stroke="#7a5a20", sw=.5), lab(272, 29, "KC", 5, BLK, 7))


@org("St. Jude Hospital", "SJ", 115, 141, x1=287, digits="#2c3438", edge="#7a7f8c", cw=26, ctop=43, cbot=112)
def st_jude(k):
    y = "#c99a3e"
    k.add(g(m.child_prayer("#dfe1e8", arc=False), 122, 28, 2.6), g(m.child_prayer("#b8282f"), 25, 37, 1.06))
    k.over(lab(45, 85, "St. Jude Children's", 9.6, y, 79, OLDSERIF, "600"), lab(45, 94, "Research Hospital", 9.6, y, 79, OLDSERIF, "600"), lab(45, 101, "ALSAC • Danny Thomas, Founder", 3.4, y, 52, OLDSERIF, "500"))
    words(k, "Finding cures. Saving children.", 172, 15, 128, 148, "#b8282f", OLDSERIF, "600", style="italic")


@org("Unlocking Autism", "AU", 104, 137, x1=291, face="#e6ebec", digits="#27408e", edge="#3a5a9a", cw=26, ctop=44, cbot=108)
def unlocking_autism(k):
    k.add(g(m.stick_child("#2f7a5c", "#7a5a9a", "#7a5648"), 6, 43, 1.02), g(m.stick_child("#7a4f9a", "#c8343c", "#7a5648", girl=True, skirt=True), 41, 43, 1.02))
    k.over(lab(35, 126.6, "www.", 15, "#27356e", 41, SANS, "700"), lab(134, 126.6, "UNLOCKING AUTISM", 18, "#27356e", 154, "Impact,'Arial Narrow',sans-serif", "700"), lab(228, 126.6, ".org", 14, "#27356e", 30, SANS, "700"))


# ------------------------------------------------------- service clubs, faith, towns

@la("Louisiana Rotary")
def rotary(k):
    plain(k, k.lin([(0, "#2f9ae2"), (.4, "#4fb0ee"), (1, "#e2f2fa")]), None, "#3a6aa0", False, False)
    inside(k, path("M0 86 C60 66 120 80 170 74 C220 70 260 66 300 62 L300 150 L0 150 Z", k.lin([(0, "#e4f7fc"), (1, "#d2eef8")])))
    slots(k)
    script(k, "#c0392b")
    k.add(g(m.gear_wheel(), 53, 76, 1.0))
    code(k, "RI", 111, 24, 43, 112, NAVY)
    num(k, 4, 134, 282, 45, 62, "#26305c")
    k.over(lab(152, 138, "Service Above Self", 18, "#22264a", 153, SANS, "600"))


@org("Louisiana Seafood", "LS", 104, 138, x1=280, face="#cfd8e6", head="#4a86c8", digits="#27356e", edge="#4a6a9a", mark=False, hole=False, cw=26, ctop=48, cbot=112)
def seafood(k):
    n = "#2c3666"
    inside(k, path("M0 112 C50 96 90 110 150 112 C210 112 250 98 300 104 L300 150 L0 150 Z", k.lin([(0, "#9cc0e2"), (1, "#5a92cc")])) + path("M0 118 C50 104 90 116 150 118 C210 118 250 106 300 110 M0 128 C60 114 110 126 160 126 C220 126 260 116 300 120", "none", stroke="#dcebf8", sw=1.2) +
           "".join(circle(x, y, r, "none", stroke="#e6f0fa", sw=.7) for x, y, r in ((28, 128, 2), (60, 122, 1.5), (100, 126, 2.4), (190, 126, 2), (230, 122, 1.6), (258, 130, 2.6), (280, 124, 1.6), (150, 124, 1.4), (76, 130, 1.4))))
    slots(k)
    k.over(lab(24, 55, "I", 18, n, 7, OLDSERIF, "700"), lab(43, 71.6, "LOUISIANA", 13, n, 78, "'Palatino Linotype',Palatino,serif", "700"), lab(43, 85, "SEAFOOD", 17, n, 82, "'Palatino Linotype',Palatino,serif", "700"))
    k.add(g(m.heart("#b8202c"), 31, 41, .38), path("M4 62 C2 60 6 58 7 62 L7 72", "none", stroke=n, sw=1.2))
    words(k, "LOUISIANASEAFOOD.COM", 145, 8.8, 137, 146, "#1f2850", SANS, "800")


@org("Louisiana Special Olympics", None, n=5, x0=92, x1=276, digits="#4a4462", edge="#7a8094")
def special_olympics(k):
    r = "#c23a40"

    def fig(s, a):
        return path("M-3 38 L-3 14 L-22 0 M3 38 L3 14 L22 0 M-3 16 L-24 10 M3 16 L24 10 M-3 18 L-20 22 M3 18 L20 22", "none", stroke=r, sw=4.4) + circle(0, 0, 5.6, r)
    k.add(g(fig(1, 0), 45, 73, .94), g(fig(1, 0), 27, 38, .52, rotate=6), g(fig(1, 0), 63, 38, .52, rotate=-6), g(fig(1, 0), 13, 60, .5, rotate=-14), g(fig(1, 0), 77, 60, .5, rotate=14))
    words(k, "SPECIAL OLYMPICS", 193, 16.6, 137, 147, "#3f4264", OLDSERIF, "600")


@la("St. Vincent de Paul")
def st_vincent(k):
    bl = "#3f6cc8"
    bands(k, PALE, (38, bl), (119, bl))
    rim(k, "#8a94a8", 1)
    k.over(lab(150, 31.6, "LOUISIANA", 22, "#f4f6fa", 131, OLDSERIF, "500"), lab(147, 138, "SERVING IN LOVE", 15.6, "#f4f6fa", 145, SANS, "700"))
    slots(k, "#6a7078", "#4a5260")
    k.add(circle(53, 78, 44, PALE, stroke=bl, sw=1.2), circle(53, 78, 32.6, "none", stroke=bl, sw=2.6), ins.arc_text("SOCIETY of ST. VINCENT de PAUL", 35.4, 0, 7.6, bl, span=228, cx=53, cy=78), ins.arc_text("LOUISIANA", 35.4, 180, 7.6, bl, span=68, inside=True, cx=53, cy=78),
          path("M25 65 L46 107 L62 65 L62 109 M62 66 L72 66 C86 68 86 92 72 92 L62 92", "none", stroke=bl, sw=2.8, join="round"), path("M56 56 C50 48 38 52 40 60 C42 68 56 66 55 76 C54 84 42 84 38 76", "none", stroke=bl, sw=3))
    k.over(lab(62, 62, "T", 14, bl, 9, SANS, "400"), lab(73, 85, "de", 14, bl, 15, SANS, "400"))
    code(k, "SV", 118, 22, 44, 106, "#3a3d40")
    num(k, 4, 142, 284, 45, 62, "#4a4d50")


@org("Town of Ball", "TB", 98, 133, x1=282, face="#cfcbdc", digits="#23264a", edge="#3a3f58", cw=25, ctop=48, cbot=112)
def town_of_ball(k):
    n, y, r = "#22264a", "#d6c22c", "#b8432c"
    k.add(circle(45, 79, 38, n), circle(45, 79, 29.4, "#e9e8ee", stroke="#17181f", sw=.8), "".join(path(m.ring_part(28, 24.4, a, a + 50, 45, 79), r) for a in (65, 245)),
          circle(45, 79, 21, y, stroke="#5a5210", sw=.7), boot(33, 66, .62, "#1d2028", "#1d2028", .4), ins.arc_text("GREAT PLACE TO RAISE A FAMILY", 31.4, 0, 5.4, y, span=176, cx=45, cy=79), ins.arc_text("1972 - 2022", 31.4, 180, 5, y, span=56, inside=True, cx=45, cy=79), ins.arc_text("TOWN OF BALL", 22.6, 0, 5.4, n, span=112, cx=45, cy=79),
          path("M26 96 L32 94 C40 98 50 98 58 94 L64 96 L62 103 C52 106 38 106 28 103 Z", n), lab(45, 102, "50 YEARS", 4.6, y, 20))
    words(k, "TOWN OF BALL", 146, 13.4, 138.6, 144, "#26263c", OLDSERIF)


@org("Sons of Confederate Veterans", "CV", 100, 128, x1=273, face="#dcdcf0", digits="#4a6290", edge="#8a9cc0", mark=True, cw=24, ctop=46, cbot=110)
def sons_confederate(k):
    r, n, dk = "#c23a3e", "#33416e", "#5a5a64"
    k.add(rect(19, 55, 52, 48, r, stroke=n, sw=1), path("M19 55 L71 103 M71 55 L19 103", "none", stroke="#eef0f6", sw=8), path("M19 55 L71 103 M71 55 L19 103", "none", stroke=n, sw=6), "".join(star(45 + sx * i * 7, 79 + sy * i * 6.4, 2, "#eef0f6") for i in (1, 2, 3) for sx in (-1, 1) for sy in (-1, 1)), star(45, 79, 2, "#eef0f6"), rect(19, 55, 52, 48, "none", stroke=n, sw=1.2))
    for d, t, x, y, a, w_ in (("M20 42 L70 42 L73 47 L70 52 L20 52 L17 47 Z", "CONFEDERATE", 45, 49.4, 0, 42), ("M20 106 L70 106 L73 111 L70 116 L20 116 L17 111 Z", "1896", 45, 114.4, 0, 21), ("M7 58 L11 55 L16 58 L16 100 L11 103 L7 100 Z", "SONS OF", 13.6, 79, -90, 27), ("M74 58 L79 55 L83 58 L83 100 L79 103 L74 100 Z", "VETERANS", 76.4, 79, 90, 31)):
        k.add(path(d, "#ecebf6", stroke=dk, sw=.7), g(lab(0, 0, t, 6.6 if t != "1896" else 9, dk, w_), x, y, rotate=a) if a else lab(x, y, t, 6.6 if t != "1896" else 9, dk, w_))
    words(k, "SONS OF CONFEDERATE VETERANS", 208, 12.6, 129, 131, "#6a7088", OLDSERIF, "600")


@org("Washington Artillery", "WA", 114, 133, x1=284, digits="#27356e", edge="#3a4a80", face="#dcd9ea", cw=29, ctop=44, cbot=108)
def washington_artillery(k):
    r, t, dk = "#8a2228", "#d9c08a", "#33261a"
    gun = path("M-44 -4 L-36 -6 L30 -5 L34 -7 L40 -6 L40 6 L34 7 L30 5 L-36 6 L-44 4 Z", t, stroke=dk, sw=1) + path("M-36 -6 L-36 6 M-30 -6 L-30 6 M30 -5 L30 5 M34 -7 L34 7", "none", stroke=dk, sw=1) + circle(-46, 0, 2.4, t, stroke=dk, sw=.8)
    k.add(g(gun, 48, 77, .98, rotate=-38), g(gun, 48, 77, -.98, sy=.98, rotate=38), circle(48, 76, 33.6, r, stroke=dk, sw=1.2), circle(48, 76, 32, "none", stroke=t, sw=.7), circle(48, 76, 22.6, PALE, stroke=t, sw=1.2),
          ins.arc_text("WASHINGTON", 25, 0, 6.6, "#f2e8d8", span=80, cx=48, cy=76), ins.arc_text("BATTALION", 25, -100, 6, "#f2e8d8", span=70, cx=48, cy=76), ins.arc_text("ARTILLERY", 25, 100, 6, "#f2e8d8", span=66, cx=48, cy=76))
    k.add(em.laurel(48, 78, 17.6, "#4a6a44", "#26402a", 72, -46, 8, .8), em.laurel(48, 78, 17.6, "#4a6a44", "#26402a", 108, 226, 8, .8), g(v.tiger_face(), 48, 76, .34), path("M42 103 C46 99 54 99 58 103 L58 108 C54 112 46 112 42 108 Z", r, stroke=t, sw=1.4))
    words(k, "WASHINGTON ARTILLERY", 121, 10.6, 128, 147, "#8a2228", OLDSERIF, "700")
    words(k, '"TRY US"', 53, 10.4, 139, 147, "#8a2228", OLDSERIF, "700")


# ------------------------------------------------------------------- the coast

@org("Sabine Pass Lighthouse", "SL", 96, 137, x1=280, face="#eef1f7", head="#dc3038", digits="#2a2b30", edge=BLK, mark=False, hole=False, ctop=33, cbot=97, cw=22)
def sabine(k):
    bk, s, gn, bl = "#1b1b20", "#efe0ac", "#b9dfa4", "#4ba3e0"
    inside(k, path("M4 98 C30 90 60 94 104 100 L104 150 L4 150 Z", s, stroke=bk, sw=.6) + path("M4 118 C30 104 80 98 128 106 L128 150 L4 150 Z", gn, stroke=bk, sw=.6) + path("M50 146 C70 116 110 108 160 112 C210 116 260 108 300 110 L300 150 L46 150 Z", bl) +
           "".join(path(f"M{x} {y} l1.4 -2.6", "none", stroke="#2f7a4a", sw=1) for x, y in ((20, 122), (30, 116), (42, 124), (54, 112), (66, 118), (80, 108), (94, 106), (16, 134), (32, 138), (46, 134), (60, 128), (72, 106), (12, 142), (26, 128))))
    slots(k, bk, "#4a4c54")
    k.add(circle(47, 84, 17, "#d8303a"), poly([(40, 80), (22, 110), (32, 106), (40, 104)], "#f6f7fa", stroke=bk, sw=.8), poly([(54, 80), (71, 98), (62, 99), (54, 98)], "#f6f7fa", stroke=bk, sw=.8))
    k.add(rect(39, 32, 16, 70, "#f6f7fa", stroke=bk, sw=1), rect(39, 46, 16, 13, bk), rect(39, 72, 16, 14, bk), path("M39 86 L55 86 L57 104 L37 104 Z", "#f6f7fa", stroke=bk, sw=1), rect(43, 86, 2.4, 18, bk), rect(49, 86, 2.4, 18, bk), rect(45, 76, 3, 5, "#f6f7fa"),
          rect(36, 28, 22, 4.4, bk, 1), rect(36.6, 24, 20.8, 4, "none", stroke=bk, sw=.8), rect(41, 14, 12, 14, "#f6f7fa", stroke=bk, sw=1), path("M45 14 L45 28 M49 14 L49 28", "none", stroke=bk, sw=1.4), path("M40 14 L47 7 L54 14 Z", bk), circle(47, 6, 1.4, bk), path("M43 32 L43 72 M51 32 L51 72", "none", stroke="#b9bcc6", sw=.7))
    k.over(lab(148, 121, "SAVE THE", 7, "#eef4fa", 34, SANS, "500", style="italic"), lab(146, 130.6, "SABINE PASS LIGHTHOUSE", 9.4, "#f4f8fc", 125, SANS, "800"))
    k.add(line(110, 118.6, 128, 118.6, "#dcebf8", .7), line(168, 118.6, 188, 118.6, "#dcebf8", .7))


@la("Tchefuncte Lighthouse")
def tchefuncte(k):
    bk, r, bl = "#141216", "#6e2a18", "#5fb0d0"
    k.face = "#fbfbfc"
    rim(k, bk, 3, 3)
    leaf = m.foliage([(4, 100, 60, 108, 30), (24, 92, 50, 104, 30), (60, 94, 120, 108, 60), (74, 88, 104, 100, 34), (120, 102, 210, 108, 50), (248, 44, 262, 66, 24), (258, 34, 296, 100, 150), (248, 84, 296, 108, 60)], r, 3)
    dark = m.foliage([(4, 104, 60, 110, 22), (28, 96, 46, 106, 18), (64, 98, 116, 110, 50), (80, 92, 98, 104, 20), (120, 105, 210, 110, 34), (270, 30, 296, 90, 90), (262, 60, 290, 100, 40)], bk, 5)
    inside(k, leaf + dark + m.foliage([(256, 50, 290, 100, 12)], "#fbfbfc", 8, (1.6, 4)) + rect(0, 107, 300, 18, r) + path("M282 60 L286 60 L287 108 L281 108 Z", bk) + path("M0 124 C80 118 200 126 300 120 L300 150 L0 150 Z", bl) +
           "".join(path(f"M{x} {y} q4 -1.6 9 0", "none", stroke="#2c6a86", sw=1) for x, y in ((14, 130), (40, 138), (70, 132), (220, 130), (246, 138), (270, 130), (230, 142), (24, 143))))
    slots(k, "#fbfbfc", "#8a8c94")
    k.add(g(m.lighthouse(36, 106, ((.32, .5, "#fbfbfc"),), bk, "#fbfbfc"), 211, 16), path("M236 46 L242 46 L247 122 L236 122 Z", bl, opacity=.85), path("M218 46 L222 46 L219 122 L211 122 Z", bk, opacity=.75), path("M224 104 L232 104 L232 121 L223 121 Z", bk))
    script(k, "#7a1a18", 146, 33, .92)
    num(k, 4, 60, 196, 44, 56, "#26262c")
    k.over(lab(105, 120.6, "SAVE THE TCHEFUNCTE LIGHTHOUSE", 10.4, "#fbfbfc", 196, OLDSERIF, "800"), lab(149.6, 141, "SHINE ON", 18, bk, 110, "'Arial Black',Arial,sans-serif", "900", stroke=bk, sw=1.6), lab(149, 140, "SHINE ON", 18, "#fbfbfc", 110, "'Arial Black',Arial,sans-serif", "900"))


# ------------------------------------------------------------------- the teams

PURPLE, LGOLD = "#4a2470", "#edb92e"


def lsu_champs(design, x0, x1, tag=150):
    def deco(fn):
        @la(design)
        def draw(k):
            k.face = k.lin([(0, "#4d2674"), (1, "#3f1d62")])
            rim(k, "#e2dcea", 1.4)
            script(k, LGOLD, tag - 2, 32, .84, 3)
            slots(k)
            fn(k)
            num(k, 5, x0, x1, 46, 60, "#f6f4f8", light="#1c0c30")
            k.over(lab(tag, 137.6, "LSU", 23, LGOLD, 76, "'Arial Black',Arial,sans-serif", "900"))
        return draw
    return deco


@lsu_champs("LSU Baseball National Champs", 91, 277)
def lsu_baseball(k):
    w = "#f4f2f6"
    bat = path("M-40 -5 C-30 -7 -18 -5 -8 -3 L30 -2 L32 -4 L35 -4 L35 4 L32 4 L30 2 L-8 3 C-18 5 -30 7 -40 5 C-43 3 -43 -3 -40 -5 Z", LGOLD, stroke=PURPLE, sw=1)
    for wd in (w, None):
        for a, sx in ((38, 1), (-38, -1)):
            body = bat if wd is None else path("M-41 -8 L-6 -6 L30 -5 L38 -7 L38 7 L30 5 L-6 6 L-41 8 C-46 4 -46 -4 -41 -8 Z", w)
            k.add(g(body, 48, 78, sx * .98, sy=.98, rotate=a))
    k.add(path("M16 74 L20 56 C38 48 58 48 76 56 L80 74 L82 90 L74 94 L22 94 L14 90 Z", w), path("M22 72 L25 58 C40 52 56 52 71 58 L74 72 Z", PURPLE), path("M16 76 C36 68 60 68 80 76 L80 90 C60 82 36 82 16 90 Z", LGOLD, stroke=PURPLE, sw=1))
    k.over(ins.arc_text("NATIONAL", 60, 0, 9.4, w, span=40, cx=48, cy=125), ins.arc_text("CHAMPIONS", 78, 0, 9.4, PURPLE, span=40, cx=48, cy=159.4), ins.arc_text("BASEBALL", 76, 0, 4.4, PURPLE, span=16, cx=48, cy=130.6))
    k.add(circle(48, 98, 12.6, w), circle(48, 98, 10.6, "#fbfbfc", stroke=PURPLE, sw=.9), path("M41 91 C44.6 95 44.6 101 41 105 M55 91 C51.4 95 51.4 101 55 105", "none", stroke="#c23a3e", sw=.9), lab(48, 100.6, "LSU", 6, PURPLE, 9))


@lsu_champs("2019 LSU National Champions", 95, 272, 152)
def lsu_football(k):
    w = "#d9d2e2"
    k.add(path("M46 38 C60 40 72 44 82 42 C82 50 84 54 88 58 C84 84 84 104 46 116 C8 104 8 84 4 58 C8 54 10 50 10 42 C20 44 32 40 46 38 Z", PURPLE, stroke=LGOLD, sw=2.4, join="round"), path("M46 43 C58 45 68 48 77 47.4 C78 53 80 57 83 60 C80 82 78 100 46 111 C14 100 12 82 9 60 C12 57 14 53 15 47.4 C24 48 34 45 46 43 Z", "none", stroke=w, sw=.8))
    k.over(lab(46, 57, "LSU", 10.6, LGOLD, 22, "'Arial Black',Arial,sans-serif", "900"), lab(46, 68, "NATIONAL", 9.6, w, 41, CONDENSED, "800"), lab(46, 81.6, "CHAMPIONS", 14, LGOLD, 66, "Impact,'Arial Narrow',sans-serif", "700"), lab(46, 88.4, "1958 • 2003 • 2007 • 2019", 4.6, w, 46))
    k.add(path("M20 92 L72 92 M24 97 L68 97", "none", stroke=w, sw=.8), em.ellipse(46, 100, 9.6, 5.6, LGOLD, stroke=w, sw=.9), lab(46, 102, "LSU", 5.4, PURPLE, 11))


@lsu_champs("LSU Women's Basketball", 77, 278, 146)
def lsu_womens(k):
    w = "#d5d2da"
    s = [(29, 41), (38, 61), (70, 64), (56, 84), (66, 112), (38, 103), (29, 107), (20, 103), (4, 110), (4, 64), (20, 61)]
    inside(k, poly(s, "#e2dfe8", stroke="#e2dfe8", sw=4) + poly(s, PURPLE, stroke=LGOLD, sw=1.6))
    k.add("".join(rect(17 + i * 5, 64 - (i % 2) * 2, 3.6, 7, LGOLD) for i in range(5)), rect(13, 71.6, 34, 2.4, LGOLD))
    k.over(lab(31, 83, "NATIONAL", 8.4, w, 40, SANS, "800"), lab(31, 91.6, "CHAMPIONS", 8.6, w, 47, SANS, "800"), lab(31, 100.6, "LSU", 8, LGOLD, 18, "'Arial Black',Arial,sans-serif", "900"))
    k.add(rect(12, 96, 8, 1.2, LGOLD), rect(42, 96, 8, 1.2, LGOLD))


@la("New Orleans Pelicans")
def pelicans(k):
    n, r, gd = "#1f3560", "#c02638", "#b89a5e"
    bands(k, "#dfe2ea", (40, n), (116, n))
    rim(k, r, 1.4)
    slots(k)
    script(k, "#dfe3ec", 150, 32, .94)
    k.add(g(path("M0 -8 C10 -14 34 -14 46 -5 C36 2 26 12 12 12 L4 6 Z", n, stroke=gd, sw=1.4, join="round") + path("M8 -5 C20 -8 32 -8 42 -5 M9 -1 C18 -2 26 -2 34 0 M10 3 C16 3 22 4 27 6", "none", stroke="#dfe2ea", sw=1.7) + g(path("M0 -8 C10 -14 34 -14 46 -5 C36 2 26 12 12 12 L4 6 Z", n, stroke=gd, sw=1.4, join="round") + path("M8 -5 C20 -8 32 -8 42 -5 M9 -1 C18 -2 26 -2 34 0 M10 3 C16 3 22 4 27 6", "none", stroke="#dfe2ea", sw=1.7), s=-1, sy=1) +
                circle(0, 8, 7.6, n, stroke=gd, sw=1) + path("M-7 6 C-3 9 3 9 7 6 M0 1 L0 15 M-5 13 C-3 9 -3 6 -5 3 M5 13 C3 9 3 6 5 3", "none", stroke="#dfe2ea", sw=.8) + path("M-4 -6 C-4 -12 4 -12 4 -6 L2 0 L0 8 L-2 0 Z", "#dfe2ea", stroke=n, sw=.9) + path("M-1.6 -4 L0 7 L1.6 -4 Z", r), 34, 74, .68))
    num(k, 5, 80, 280, 45, 62, r)
    k.over(lab(148, 137.6, "NEW ORLEANS PELICANS", 17.6, "#e6e9f0", 162, "Impact,'Arial Narrow',sans-serif", "500"))


@la("2009 World Champions New Orleans Saints")
def saints(k):
    gd, r, bl = "#a88a5e", "#d8402c", "#2c3f7c"
    k.face = "#eeeef6"
    rim(k, BLK, 1.8)
    inside(k, path("M0 0 L300 0 L300 45 C200 33 110 40 0 70 Z", BLK) + path("M0 0 L300 0 L300 40 C200 28 110 34 0 62 Z", gd))
    slots(k)
    k.over(lab(148, 28, "LOUISIANA", 21, "#1c1a1a", 122, OLDSERIF, "500"))
    k.add(m.tall_fleur(48, 62, 92, BLK, BLK, 9), m.tall_fleur(48, 62, 92, "#eeeef6", "#eeeef6", 4.4), m.tall_fleur(48, 62, 92, BLK, BLK, 2.6), m.tall_fleur(48, 62, 92, gd))
    num(k, 5, 97, 285, 45, 63, "#1c1c20")
    k.over(lab(51, 133, "WORLD", 16, BLK, 73, SLABF, "900"), lab(220, 133, "CHAMPIONS", 16, BLK, 121, SLABF, "900"))
    k.add(path("M92 114 L108 112 L124 109 L140 112 L156 114 L153 128 L140 131 L124 135 L108 131 L95 128 Z", r), path("M100 113 L106 121 L100 129 M112 111.4 L112 132 M120 110 L120 134 M128 110 L128 134 M136 111.4 L136 131 M142 113 L146 121 L150 113", "none", stroke=bl, sw=2.6), rect(95, 118.4, 58, 6, r), lab(107, 123, "SUPER", 5.4, "#f4e6e2", 20, SLABF, "800"), lab(142, 123, "BOWL", 5.4, "#f4e6e2", 19, SLABF, "800"), em.ellipse(124, 121, 1.9, 3.4, r, stroke=bl, sw=.6))


# ----------------------------------------------------------------- the people

@org("Seniors Our Heritage", "SO", 111, 130, x1=277, face="#e2e8ec", digits="#27408e", edge="#6a86b0", cw=24, ctop=46, cbot=106)
def seniors(k):
    k.add(g(m.oak("#2f6a50", "#1d4a36", "#8a5a48"), 6, 42, 1.03), g(ins.eagle_up("#5a5d6a", "#3a3d48", "#e2e8ec", "#5a5d6a", shield=False), 25, 27, .2))
    words(k, "SENIORS-OUR HERITAGE", 153, 18.4, 137.6, 145, "#2c3f7c", CONDENSED)


@org("Share The Road", "SB", 79, 95, 5, x1=286, digits="#1f2a66", hole=False, cw=23, ctop=46, cbot=112)
def share_road(k):
    o, bk = "#d98a34", "#141416"
    inside(k, rect(0, 0, 63, 150, o) + path("M0 106 L63 66 L63 126 L42 150 L0 150 Z", bk) + "".join(g(rect(-7.6, -2.6, 15.2, 5.2, "#f4f4f6"), x, y, rotate=-33) for x, y in ((11, 136), (27, 122.6), (43, 109.6), (58, 97))) + line(63, 0, 63, 150, "#f4f4f6", 1.2))
    slots(k)
    k.add(cyclist_up(bk), runner(bk), boot(262, 10, .66, o, "#1f2a66", .8))
    words(k, "SHARE  THE  ROAD", 138, 13.4, 137.6, 150, "#1f2a66", SANS, "800")


def cyclist_up(c):
    """A racing cyclist from the front quarter."""
    return circle(14, 33, 6, c) + path("M9 33 C11 26 18 25 21 31 L19 34 Z", c) + path("M17 36 C26 30 38 38 39 50 C39 58 36 62 32 64 L34 76 L30 88 L26 88 L28 76 L24 66 L20 78 L24 90 L20 92 L14 78 L18 62 C20 54 18 48 12 52 L7 62 L4 60 L9 46 Z", c) + \
        "".join(em.ellipse(x, y, rx, ry, "none", stroke=c, sw=1.5, rotate=a) for x, y, rx, ry, a in ((13, 84, 8, 17, 14), (36, 76, 8, 15, 22))) + path("M8 62 L18 66 L14 84 M18 66 L32 70 L36 76 M20 88 L32 70", "none", stroke=c, sw=1.8)


def runner(c):
    """A runner coming toward you, beyond the cyclist."""
    return circle(53, 25, 3.6, c) + path("M49 30 L57 30 L59 38 L56 42 L56 50 L60 60 L63 70 L59 71 L55 60 L52 52 L49 60 L45 69 L42 72 L41 69 L46 58 L49 46 L48 40 L46 34 Z M49 31 L46 38 L52 38 M57 31 L60 37 L55 39", c, stroke=c, sw=1.1)


@la("Support Our Troops")
def support_troops(k):
    k.face = "#eef0f6"
    rim(k, "#8a919c", 1.6)
    stripes = "".join(path(f"M0 {74 + i * 12} C80 {60 + i * 12} 180 {40 + i * 10} 300 {18 + i * 10} L300 {23 + i * 10} C180 {46 + i * 10} 80 {66 + i * 12} 0 {80 + i * 12} Z", "#f3d5d8") for i in range(6))
    inside(k, path("M0 0 L76 0 L76 52 L0 66 Z", "#c3cfe2") + "".join(star(x, y, 4, "#eef0f6") for x, y in ((8, 12), (42, 10), (56, 22), (66, 38), (48, 34), (8, 34), (70, 12), (52, 48), (4, 54), (64, 52))) + stripes + rect(0, 117, 300, 33, "#dc4a52"))
    slots(k, "#6a7078", "#4a5058")
    script(k, "#d83a42", 146, 32, .92)
    k.add(g(m.soldier("#3f4648"), 9, 10, 1.0))
    code(k, "OT", 95, 26, 47, 106, "#3f5278")
    num(k, 4, 131, 279, 46, 61, "#4a6088")
    k.over(lab(148, 138, "SUPPORT OUR TROOPS", 16.6, "#f8f4f4", 148, CONDENSED, "800"))


@la("Support Our Veterans")
def support_veterans(k):
    k.face = "#dcdcec"
    rim(k, "#23264e", 2)
    stripes = "".join(path(f"M0 {70 + i * 16} C70 {58 + i * 16} 120 {78 + i * 14} 190 {52 + i * 14} C230 {38 + i * 14} 260 {40 + i * 14} 300 {34 + i * 14} L300 {42 + i * 14} C260 {48 + i * 14} 230 {46 + i * 14} 190 {60 + i * 14} C120 {86 + i * 14} 70 {66 + i * 16} 0 {78 + i * 16} Z", "#eec3cb") for i in range(5))
    inside(k, path("M0 0 L300 0 L300 30 C200 24 120 60 0 60 Z", "#c3c8e2") + "".join(star(x, y, 3.4, "#e9e9f4") for x, y in ((6, 14), (48, 8), (64, 12), (8, 36), (74, 30), (250, 14), (270, 20), (284, 10), (262, 32), (284, 30), (240, 28))) + stripes + rect(0, 117, 300, 33, "#a3161e"))
    slots(k)
    script(k, "#b0202a", 158, 32, .92)
    k.add(g(m.soldier("#121218"), 6, 9, 1.0), g(m.service_woman("#121218"), 46, 19, 1.0))
    code(k, "OV", 92, 25, 46, 104, "#26305c")
    num(k, 4, 136, 284, 46, 61, "#26305c")
    k.over(lab(148, 138, "SUPPORT OUR VETERANS", 16.4, "#f2dede", 152, CONDENSED, "700"))


@la("Team Gleason")
def team_gleason(k):
    c, w = "#4a4b49", "#d2cfc6"
    bands(k, "#bdb9ae", (31, c, (w, 28.4, 1.4)), (114, c, (w, 115.6, 1.4)))
    rim(k, "#d9d6ce", 1)
    slots(k, "#8f8d86", "#5a5a56")
    k.over(lab(149, 25, "LOUISIANA", 19, w, 141, SANS, "800"), lab(148, 134, "NO WHITE FLAGS", 13.4, w, 137, SANS, "800"))
    k.add(path("M24 12 C26 9 32 9 34 13 L33 19 C32 28 32 36 36 43 L42 41 C36 34 38 26 46 25 C54 25 56 33 52 40 L51 44 C58 48 62 52 62 58 L60 78 L36 78 C36 66 30 56 27 46 C24 36 24 24 24 12 Z", c, stroke=w, sw=1.2, join="round"),
          rect(25, 77, 47, 13, c, stroke=w, sw=.8), rect(12, 90, 73, 14, c, stroke=w, sw=.8))
    k.over(lab(50, 72, "37", 15, w, 17, SANS, "800"), lab(48.6, 87, "TEAM", 9, w, 34, SANS, "700"), lab(48.6, 100.6, "GLEASON", 9.4, w, 60, SANS, "700"))
    code(k, "SG", 97, 21, 44, 102, "#4a4b49")
    num(k, 4, 130, 272, 44, 61, "#4a4b49")


@org("WWOZ Guardians of The Groove", "OZ", 107, 133, x1=283, face="#e2e0f0", digits="#26305c", edge="#26305c", ctop=46, cbot=110, cw=25)
def wwoz(k):
    p, t, gd = "#42305c", "#1f7a74", "#c9964a"
    k.add(path("M40 36 C48 32 58 36 60 46 L54 48 C52 42 46 40 40 41 Z", gd), path("M24 32 C28 34 34 38 37 42 C32 45 26 42 24 32 Z", BLK, stroke="#f4f4f6", sw=.8), path("M36 40 L42 36", "none", stroke=gd, sw=4), g(m.saxophone(gd, "#f0dcae"), 21, 72, 1.0), path("M56 46 C56 58 48 70 42 76", "none", stroke=gd, sw=4))
    for ch, x, y, s, a in (("W", 21, 72, 23, -24), ("W", 39, 60, 25, -16), ("O", 57, 55, 27, -8), ("Z", 72, 58, 25, 2)):
        k.over(g(lab(0, 0, ch, s, p, None, "'Marker Felt','Arial Black',sans-serif", "900", stroke="#e2e0f0", sw=2.4) + lab(0, 0, ch, s, p, None, "'Marker Felt','Arial Black',sans-serif", "900"), x, y, rotate=a))
    k.over(g(lab(0, 0, "New", 14, t, 22, "'Marker Felt','Comic Sans MS',cursive", "900"), 27, 87, rotate=-32), g(lab(0, 0, "Orleans", 15, t, 44, "'Marker Felt','Comic Sans MS',cursive", "900"), 62, 71, rotate=-9))
    k.over(lab(113, 137.6, "90.7 FM", 14.6, NAVY, 60, SANS, "800"), rect(149, 125, 1.6, 14, NAVY), lab(195, 137.6, "wwoz.org", 14.6, t, 78, SANS, "800"))
