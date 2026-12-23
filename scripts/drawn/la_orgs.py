"""Louisiana's organisation plates: lodges, service clubs, police, fire and
rescue, youth and professional groups. See la.py for the frame. Organisations'
marks are lettering or generic badges in the right colours (badges.py)."""

import badges as b
import emblems as em
import insignia as ins
from kit import CONDENSED, OLDSERIF, SANS, W, circle, g, line, path, poly, rect, star
from la import NAVY, RED, boot, code, la, num, plain, rim, script, slots, words
from la_college import PALE, SLABF, bands, ring_words
from lettering import lab

BLK = "#1a1b1e"


def org(design, cd=None, cx=97, x0=135, n=4, x1=None, face="#f2f4f8", head=RED, edge=NAVY, digits=NAVY, cfill=None, cw=25, ctop=44, cbot=110, mark=True, cfam=SANS,
        cweight="700", y=45, h=64, hole=True):
    """An organisation plate on the uniform white frame; the decorated function
    adds its emblem and words."""
    def deco(fn):
        @la(design)
        def draw(k):
            plain(k, face, head, edge, mark, hole)
            fn(k)
            if cd:
                code(k, cd, cx, cw, ctop, cbot, cfill or digits, cweight, 5, cfam)
            if n:
                num(k, n, x0, x1, y, h, digits)
        return draw
    return deco


# --------------------------------------------------------------- fire and police

@org("Association of Firefighters", "FF", 83, 114, head=None, edge="#4a4c52", digits=BLK, cw=12.6, ctop=53, cbot=96, mark=False, face="#ecebe8")
def iaff(k):
    k.over(lab(148, 27, "LOUISIANA", 19, "#a3222c", 143, SLABF, "900"), lab(149, 137, "Union Firefighter", 16, "#4a4b50", 123, OLDSERIF, "400"))
    k.add(g(b.fire_cross("#e6a32e", BLK, "#a81f26", "F", (("A", 0, -18.6), ("I", -22.6, 4.6), ("F", 22.6, 4.6)), ("AFL-CIO", "CLC"), words=True), 42, 74, .93))


@org("Professional Firefighters", "PF", 104, 133)
def professional_fire(k):
    k.add(g(b.fire_cross("#cd8a3a", "#3a3020", "#a8341f", "F", ring="#f2f4f8", pointed=False, lc="#ecc27a", sw=1.9), 49, 74, 1.04))
    for i, (t, w_) in enumerate((("PROFESSIONAL", 131), ("FIREFIGHTER", 117))):
        words(k, t, w_, 14.4, 123 + i * 15, 150, family=OLDSERIF)


@org("Retired Firefighters", "FM", 95, 135, digits="#2c4378", face="#e6eaee")
def retired_fire(k):
    c = "#c0555c"
    k.add(g(b.fire_helmet("#f0f2f4", c), 38, 45, 1.12), g(b.fire_cross("#f0f2f4", c, "#f0f2f4", "F", ring="#f0f2f4", lc=c, sw=1.3), 43, 101, .84))
    for i, (t, w_) in enumerate((("RETIRED", 94), ("FIREFIGHTER", 140))):
        words(k, t, w_, 14.4, 122 + i * 14.6, (150, 149)[i], "#33497e", OLDSERIF)


@org("Commissioned Police Officer", "LO", 92, 130, face="#dfe4e9", digits="#2f3766", mark=False)
def commissioned(k):
    bl, d = "#5f9bd8", "#2a3150"
    k.add(rect(3.6, 115, 292.8, 31, "#2b3354"), boot(4, 49, 1.72, bl, "#4a86c4", .8), circle(20.6, 66, 17, d, stroke="#e8eef4", sw=.6), star(20.6, 66, 15.6, bl, .42), circle(20.6, 66, 4.6, d), star(20.6, 66.2, 3.4, "#e8d27a"),
          lab(33, 93.6, "LOUISIANA LAW ENFORCEMENT", 3.6, d, 52, SANS, "800"), lab(33, 97.8, "OFFICERS", 3.6, d, 18, SANS, "800"))
    slots(k)
    k.over(lab(146, 135, "Law Enforcement Officer", 16, "#eef1f6", 156, SANS, "500"))


@org("Fraternal Order of Police", "FP", 118, 137, digits="#2e4568", face="#f1effa", edge="#6a86a8")
def fop(k):
    k.add(g(b.fop_star(), 50, 69, .98))
    words(k, "FRATERNAL ORDER OF POLICE", 236, 17, 131, 139, "#4a6c92", OLDSERIF)


@org("Retired Law Officer", "RL", 39, 69, head="#c2541f", digits="#36362c", cfill=NAVY, edge="#8a8f9c")
def retired_law(k):
    for i, ch in enumerate("RETIRED"):
        k.over(lab(14, 36.6 + i * 12.4, ch, 11.4, NAVY, None, SANS, "800"))
    k.add(g(b.police_shield("#2f3a66"), 235, 47, 1.32), g(b.sheriff_star("#2f3a66"), 268, 74, 1.12), boot(217, 78, .98, "#2f3a66", "#2f3a66", .6), circle(228, 89.4, 5.6, "#f4f5f8"), star(228, 89.6, 4.4, "#2f3a66"),
          rect(220, 99.6, 28, 4, "#f4f5f8", 1), lab(234, 102.8, "STATE POLICE", 3, "#2f3a66", 24))
    words(k, "LAW OFFICER", 148, 17, 138, 153, "#b8531f", OLDSERIF)


@org("K9s4COPS", "CK", 99, 136, head=None, digits="#333538", edge="#4a4c50", mark=False, hole=False)
def k9(k):
    cid = k.id("in")
    k.defs.append(f'<clipPath id="{cid}"><rect x="4" y="4" width="292" height="142" rx="9"/></clipPath>')
    r = "#ae3a44"
    k.add(f'<g clip-path="url(#{cid})">' + path("M0 0 L82 0 C72 14 62 34 60 60 C62 84 66 100 74 118 L0 118 Z", "#35373b") + rect(0, 114, 300, 40, r) + rect(0, 113, 300, 1.6, "#f4f4f6") + "</g>")
    s = "M0 -48 C8 -43 22 -40 31 -39 C36 -8 26 28 0 48 C-26 28 -36 -8 -31 -39 C-22 -40 -8 -43 0 -48 Z"
    cs = k.id("sh")
    k.defs.append(f'<clipPath id="{cs}"><path d="{s}"/></clipPath>')
    k.add(g(path(s, "#ece8de", stroke="#35373b", sw=1.2) + f'<g transform="scale(.87)"><g clip-path="url(#{cs})">' + rect(-40, -50, 80, 100, r) + g(b.shepherd_head("#ece8de"), -27, -3, .98) + "</g></g>" +
            lab(0, -17, "K9's", 21, "#f6f4ee", 46, "'Arial Black',Arial,sans-serif", "900") + lab(0, -7.4, "4 COPS", 9.4, "#f6f4ee", 44, "'Arial Black',Arial,sans-serif", "900"), 48, 75, .98))
    script(k, "#b3303a", 158, 36, .9, 2.4)
    slots(k, "#8a8c92", "#5a5c62")
    k.over(lab(152, 135, "SUPPORTING LAW ENFORCEMENT K9 UNITS", 11.6, "#f6f4f2", 150, CONDENSED, "700"))


# ---------------------------------------------------------------- the armed forces' kin

@org("Marine Corps League", "ML", 94, 134, 3)
def marine_league(k):
    k.add(circle(46, 77, 30.6, PALE, stroke=BLK, sw=1), circle(46, 77, 21.4, "#a5272d", stroke=BLK, sw=.8), g(ins.egA(0, 0, .3, "#e8cf9a", "#6a4a24", "#f4ead2", "#b89a70"), 46, 78.6),
          ring_words(46, 77, 30.6, "MARINE CORPS LEAGUE", "SEMPER FIDELIS", BLK, 18, 176, 126, SANS, "800", .755), star(20.6, 84, 2, BLK), star(71.4, 84, 2, BLK))
    words(k, "MARINE CORPS LEAGUE", 234, 15.6, 132, 142, "#25235e", "Optima,'Gill Sans',Candara,sans-serif", "800")


@org("Merchant Marine Kings Point", "KP", 95, 135, digits="#1f2326", edge=BLK, cfam=OLDSERIF, cw=24, ctop=43, cbot=104)
def kings_point(k):
    b_ = "#3f9fd2"
    k.over(lab(44, 33, "USMMA", 9.6, "#3a86b8", 41, OLDSERIF, "700"))
    k.add(circle(44, 74, 30.6, b_), circle(44, 74, 21, PALE, stroke="#d9e9f2", sw=1), circle(44, 74, 29.6, "none", stroke="#e6f2f8", sw=.6),
          ring_words(44, 74, 30.6, "UNITED STATES MERCHANT MARINE ACADEMY", "KINGS POINT", "#f6fafc", 14, 250, 74, SANS, "800", .77))
    k.add(em.laurel(44, 76, 13, "#e8c23a", "#8a6a1c", 78, -40, 7, .9), em.laurel(44, 76, 13, "#e8c23a", "#8a6a1c", 102, 220, 7, .9), ins.shield_us(44, 70.6, 8, 17, 7),
          g(ins.eagle_up("#6a3f26", "#3a2010", "#f4f0e8", "#e8b030", shield=False), 44, 65, .24), lab(44, 92.8, "1943", 4.4, "#3a86b8"))
    words(k, "KINGS POINT", 127, 18, 138, 152, "#b8242e", OLDSERIF)


@org("Gold Star", "GF", 93, 118, head=None, mark=False)
def gold_star(k):
    cid = k.id("in")
    k.defs.append(f'<clipPath id="{cid}"><rect x="3.6" y="3.6" width="292.8" height="142.8" rx="9"/></clipPath>')
    k.add(f'<g clip-path="url(#{cid})">' + rect(0, 0, W, 40, k.lin([(0, "#dcc291"), (1, "#eadcbb")])) + "</g>")
    script(k)
    k.over(lab(45, 40.6, "GOLD", 11.4, NAVY, 35, OLDSERIF), lab(45, 113, "STAR", 10.6, NAVY, 31, OLDSERIF), lab(45, 125, "FAMILY", 10.6, NAVY, 45, OLDSERIF))
    k.add(g(b.wreath_star(), 45, 72.6, 1.03))
    k.over(lab(150, 129, "REMEMBER THE FALLEN", 17, "#c02530", 156, CONDENSED, "800"))
    k.add(path("M248 134 L272 111 L296 134 Z", "#26339c", stroke="#c02530", sw=1.4, join="round"), star(262, 130, 2, "#fff"), star(283, 130, 2, "#fff"), star(272, 116.6, 1.6, "#fff"), star(256, 131.4, 1.2, "#fff"), star(289, 131.4, 1.2, "#fff"),
          path("M269 133.4 L269 127 L267.6 124 C267.6 121 269 120 270.6 120 C269.8 117.6 273.6 117 274 119.4 L273.4 121 L276 123.4 L280 122 L280.4 123.2 L276 125.6 L274 124.6 L274.6 133.4 Z", "#14161c"))


@org("Civil Air Patrol", None, x0=128, x1=272, head=None, digits="#2b2c30", edge="#8a8d96", mark=False)
def civil_air_patrol(k):
    c, r = "#2f3136", "#b8452c"
    for x, t, w_, big in ((79, "C", 13, 1), (102, "IVIL", 28, 0), (126.6, "A", 13, 1), (141.6, "IR", 14, 0), (158.6, "P", 12, 1), (192, "ATROL", 50, 0)):
        k.over(lab(x, 23.4, t, 18.6 if big else 15, r if big else c, w_, OLDSERIF, "700"))
    k.add(circle(63, 75, 51, PALE, stroke=c, sw=1.6), circle(63, 75, 48.6, "none", stroke=c, sw=.7), circle(63, 75, 37.4, "none", stroke=c, sw=1),
          ins.arc_text("UNITED STATES AIR FORCE AUXILIARY", 40.6, 0, 7.8, c, span=236, family=SANS, weight="700", cx=63, cy=75), ins.arc_text("CIVIL AIR PATROL", 40.6, 180, 7.8, c, span=92, family=SANS, weight="700", inside=True, cx=63, cy=75))
    for i in range(13):
        x, y = b.pol(31.6, (i - 6) * 23)
        k.add(star(63 + x, 75 + y, 2.6, c))
    k.add(g(ins.eagle_up("#8c9096", c, "#e6e8ec", "#5a5c62", shield=False), 63, 60, .5), rect(50, 68.6, 26, 2.4, c, 1), g(b.cap_shield(c), 63, 88, .84))
    words(k, "LOUISIANA", 122, 19.4, 138, 150, c, OLDSERIF)


# -------------------------------------------------------------- lodges and orders

@org("Grand Lodge", "GL", 109, 137, ctop=42, cbot=106)
def grand_lodge(k):
    k.add(g(em.compass("#d9a45a", "#2a2f66"), 50, 68, .98))
    k.over(lab(48, 116, "Freemasonry", 9.6, "#c23a30", 53, SANS, "700"), lab(134, 129, "The  Grand  Lodge  of  the  State  of  Louisiana,  F&AM", 11, "#2a3160", 250, SANS, "700"),
           lab(151, 140, "Established  1812", 9.4, "#2a3160", 70, SANS, "500", style="italic"))


@org("M.W. Prince Hall", "MW", 103, 136, digits="#2f4a8c", mark=False, face="#fafbfe", edge="#3a4a8a", head="#d8303a")
def prince_hall(k):
    c = "#2f4a86"
    k.add(circle(48, 74, 36, "#fdfdff", stroke=c, sw=1.4), circle(48, 74, 25.4, "none", stroke=c, sw=1),
          ins.arc_text("M.W. PRINCE HALL GRAND LODGE, F. & A.M.", 28.6, 0, 6, c, span=238, family=SANS, weight="700", cx=48, cy=74),
          ins.arc_text("OF LOUISIANA INCORPORATED 1869", 21.6, 0, 3.4, c, span=196, family=SANS, weight="700", cx=48, cy=74))
    for x in (37, 59):
        k.add(rect(x - 2, 62, 4, 19, c), rect(x - 3.2, 80, 6.4, 2.4, c), rect(x - 3.2, 60, 6.4, 2.4, c), circle(x, 57.6, 2.4, c))
    k.add(g(em.compass("#f4f6fb", c), 48, 72, .27), path("M36 88 L43 86.6 L48 88.4 L53 86.6 L60 88 L60 92 L54 93.4 L49 95 L44 93.4 L36 92 Z", "#fdfdff", stroke=c, sw=.9), path("M44 89 L49 92 L53 90.6", "none", stroke=c, sw=.7),
          path("M22 90 C27 98 34 103 41 105 M74 90 C69 98 62 103 55 105", "none", stroke=c, sw=1.4), star(48, 105, 3, c))
    words(k, "PRINCE HALL AFFILIATED", 156, 14.4, 139, 153, "#c4303a", OLDSERIF)


@org("Esther Grand Chapter, Order of the Eastern Star", "EG", 88, 119, digits="#263c8e", x1=265)
def eastern_star(k):
    c = "#2a3f9c"
    k.add(b.arch_ribbon(40, 76, 32, "OES", c, "#f0f2fa", 7.4, 82, 9.6), b.arch_ribbon(40, 65, 38, "PHA", c, "#f0f2fa", 7.4, 68, 9.6, up=False), g(b.oes_star(21.6), 40, 72))
    words(k, "Esther Grand Chapter", 154, 17.6, 139, 155, "#b0343a", OLDSERIF)


@org("Knights of Columbus", None, x0=97, n=5, x1=282)
def knights_columbus(k):
    k.add(g(b.kc_emblem(), 52, 72, 1.16))
    words(k, "KNIGHTS OF COLUMBUS", 149, 16, 135, 152, "#3a4160", CONDENSED)


@org("Knights and Ladies of Peter Claver", None, x0=102, n=3, x1=206, mark=False, edge="#8a93a8", face="#f8f9fc")
def peter_claver(k):
    y, d = "#e2b62e", "#5a4a12"
    k.add(path("M24 58 L35 60 L39 53 L43 60 L54 58 L51 64 L51 84 L39 98 L27 84 L27 64 Z", y, stroke=d, sw=1.2, join="round"), line(27, 64.6, 51, 64.6, d, .8), path("M31 69 L47 86 M47 69 L31 86", "none", stroke=d, sw=1.8),
          path("M39 68 L39 88 M31 82 C32 89 46 89 47 82 M35.6 71.6 L42.4 71.6", "none", stroke=d, sw=1.4))
    k.add(poly([(271, 54), (286, 77), (271, 100), (256, 77)], y, stroke=d, sw=1.2), poly([(271, 59), (282.6, 77), (271, 95), (259.4, 77)], "none", stroke=d, sw=.6), rect(269.2, 66, 3.8, 22, "#3a3020"), rect(263.6, 71.6, 15, 3.8, "#3a3020"))
    words(k, "KNIGHTS/LADIES OF PETER CLAVER", 272, 15.4, 132, 154, "#4a5570", SANS, "600")


@org("Private Shriner", "PS", 110, 137, digits="#26457e", face="#eef1ee", edge="#5a7a96", x1=275)
def private_shriner(k):
    k.add(g(b.scimitar(), 51, 76, 1.22))
    words(k, "SHRINER", 97, 17.6, 138, 151, NAVY, OLDSERIF)


@org("Shriner", None, x0=78, n=4, x1=222, face="#eff0ec", head="#c84a24", edge="#5a6a86")
def shriner(k):
    from la import dies
    k.over(dies.fit("SHRINER", 101, 211, 124.6, 13.6, 2.3, "#2c3442", .74))


@org("Grotto", None, n=0, head=None, edge=None, mark=False, hole=False)
def grotto(k):
    from la import dies
    c = "#2b2a18"
    k.face = "#a59a28"
    k.add(rect(5.4, 5.4, 289.2, 139.2, k.rad([(0, "#f3e02a"), (1, "#e6cd17")], .5, .45, .75), 9))
    k.over("".join(circle(x, y, 6, "#e9e8dc", stroke="#a08f1c", sw=.9) for x, y in ((22, 25), (278, 25), (22, 126), (278, 126))))
    k.over(dies.fit("GROTTO", 86, 216, 14, 27, 5.2, c, .74), dies.fit("LOUISIANA", 54, 246, 106, 27, 5.2, c, .74))
    num(k, 4, 97, 203, 51, 45, c, 6.4, light="#fff6a0")


# ---------------------------------------------------- professions, causes, clubs

@org("Agricultural Education", "AE", 98, 137, ctop=45, cbot=112, cw=27)
def ag_education(k):
    k.add(g(b.corn_seal(), 41, 81, 1.02))
    words(k, "LEADERSHIP GROWTH SUCCESS", 152, 10.6, 137.6, 150, "#2b3052", style="italic")


@org("Amateur Radio Operator", None, n=7, x0=17, x1=284, digits="#26345e", y=43)
def amateur_radio(k):
    from la import dies
    k.over(dies.run("AMATEUR", 40, 121, 14.4, 15, 2.5, 18.6, "#2b2f4e"), dies.run("RADIO", 177, 121, 13.6, 15, 2.5, 17, "#2b2f4e"))


@org("Autism Society", "AC", 85, 136, digits="#c8202e", edge="#c8202e", head="#c42430", hole=False)
def autism_society(k):
    slots(k, "#1c1c20", "#4a4a50")
    # the front tail crosses over the back one
    top = [(33, 78), (32, 66), (33, 55), (36, 46), (42, 41), (48, 42), (52.6, 49), (53.6, 58), (51, 68), (46, 78), (38, 91), (24, 114)]
    k.add(b.puzzle_ribbon([(33, 74), (37, 84), (48, 99), (60, 119)], 13), b.puzzle_ribbon(top, 11.4))
    words(k, "AUTISM SOCIETY LA", 148, 15.4, 139, 153, NAVY)


@org("Boy Scouts of America", "BA", 115, 134, head=None, digits=BLK, edge="#c4555e", mark=False, cw=13, cfam=CONDENSED, hole=False, x1=280, ctop=37, cbot=108)
def boy_scouts(k):
    r, bl = "#c0525c", "#5c9fb8"
    bands(k, "#f0eff0", (25, r), (127, bl))
    rim(k, "#c4555e", 1.6)
    slots(k)
    for i, ch in enumerate("LOUISIANA"):
        k.over(lab(82 + i * 17, 21, ch, 19, "#f6f2f2" if i % 3 != 2 else "#9ed0e2", None, OLDSERIF, "400"))
    k.add(g(b.scout_fleur(), 54, 66, .98))
    k.over(lab(56, 117.6, "Prepared. For Life.", 9.6, "#a8424c", 78, SANS, "700"), lab(149, 141.6, "BOY SCOUTS OF AMERICA", 13.6, "#f4f8fa", 160, OLDSERIF, "500"))


@org("LA Coalition Against Violence", "FV", 104, 137, face="#d5d3e0", head="#1d1748", digits="#17171b", edge=BLK, mark=False, ctop=43, cbot=113, cw=28, hole=False)
def coalition(k):
    p, d = "#33204e", "#1f1236"
    cid = k.id("in")
    k.defs.append(f'<clipPath id="{cid}"><rect x="3.8" y="3.8" width="292.4" height="142.4" rx="9"/></clipPath>')
    k.add(f'<g clip-path="url(#{cid})">' + path("M34 87 C24 72 12 56 13 38 C15 20 32 15 46 18 C62 21 74 30 73 48 C71 66 60 78 54 88 C68 104 88 122 106 138 L104 150 L72 150 C62 132 50 118 43 106 C36 118 28 134 22 150 L0 150 L0 112 C10 104 24 96 34 87 Z "
                                                 "M43 68 C49 58 58 46 58 36 C56 24 46 21 36 21 C28 22 22 28 24 38 C27 50 36 60 43 68 Z", p, stroke=d, sw=1).replace("<path ", '<path fill-rule="evenodd" ') + "</g>")
    for x, y, s, c, dress in ((35, 38, 1, "#2c5a56", 0), (57, 38, .98, "#d8bc3c", 0), (46.4, 45, .72, p, 1)):
        body = circle(0, -6, 2.6, c) + path("M-7 -8 L-2 -1 L2 -1 L7 -8", "none", stroke=c, sw=1.9, cap="round", join="round")
        body += path("M-2.6 -2 L2.6 -2 L5 8 L-5 8 Z" if dress else "M-2.6 -2 L2.6 -2 L2.8 6 L-2.8 6 Z", c) + path("M-1.5 6 L-2 15 M1.5 6 L2 15", "none", stroke=c, sw=2)
        k.add(g(body, x, y, s))
    slots(k, "#c9c7d2", "#8a8896")
    k.over(lab(106, 131, "www.lcadv.org", 8.6, "#1d1c26", 57, "Verdana,Arial,sans-serif", "700"), boot(143, 114, .72, p, p, .5), lab(153, 130, "LCADV", 5, "#e6e0f0", 17), g(path("M0 -8 C3 -4 3 0 1 3 L-1 3 C-3 0 -3 -4 0 -8 Z M2 3 C3 -2 7 -2 7 1 C5 1 5 3 3 5 Z M-2 3 C-3 -2 -7 -2 -7 1 C-5 1 -5 3 -3 5 Z", "#b9aed0"), 153, 121.6, .8))
    for i, t in enumerate(("Hope.", "Strength.", "Courage.")):
        k.over(lab(205, 121 + i * 8, t, 7.6, BLK, (24, 38, 35)[i], "Verdana,Arial,sans-serif", "700"))


@org("Louisiana Water & Wastewater Operators", "WE", 109, 131, digits="#2a3f96", edge="#2c3a6e", cw=23, ctop=46, cbot=109)
def water_operators(k):
    y = "#e6c63a"
    k.add(boot(12, 31, 2.02, "#16150f", y, 1.2))
    k.over(lab(36, 49, "WATER", 10.6, y, 37, SANS, "600"), lab(47, 98, "WASTEWATER", 8.6, y, 58, SANS, "600"))
    k.add(g(path("M-3 -16 C-1 -20 4 -19 4 -15 C4 -11 1 -8 2 -4 C7 -3 9 4 6 10 C3 14 -5 14 -8 8 C-9 2 -5 -2 -2 -5 C-1 -9 0 -12 -1 -14 L-9 -7 Z M-3 13 L-3 18 L-6 19 M2 13 L2 18 L-1 19", "#c4302c", stroke="#7a1a18", sw=.7, join="round"), 34, 69, .95))
    words(k, "Professional  Operator", 155, 19, 139, 148, "#2f4aa0", "'Snell Roundhand','Apple Chancery',Georgia,serif", "600", style="italic")


@org("Louisiana AIDS Advocacy", "AL", 90, 118, digits=BLK, cw=27)
def aids_advocacy(k):
    r = "#ab262e"
    k.add(em.ribbon(38, 21, 88, r, "#6a1218"))
    k.over(lab(42, 118, "Louisiana AIDS", 9, r, 72, SANS, "800"), lab(42, 126, "Advocacy Network", 7.6, r, 69, SANS, "800"))
    words(k, "HIV AWARENESS", 126, 16.4, 140.6, 153, "#8a1c26", SANS, "800")


@org("Louisiana Realtors", "FS", 92, 138, digits="#24508c", head=None, edge="#24508c", mark=False, hole=False, face="#eef2f5")
def realtors(k):
    n, gr = "#1d4a86", "#2c8a5e"
    cid = k.id("in")
    k.defs.append(f'<clipPath id="{cid}"><rect x="4" y="4" width="292" height="142" rx="9"/></clipPath>')
    k.add(f'<g clip-path="url(#{cid})">' + path("M0 0 L300 0 L300 48 C220 34 90 34 0 54 Z", n) + path("M0 54 C90 34 220 34 300 48 L300 53 C220 39 90 39 0 60 Z", gr) +
          path("M0 122 C90 130 210 126 300 112 L300 150 L0 150 Z", gr) + path("M0 118 C90 127 210 123 300 109 L300 113 C210 127 90 131 0 123 Z", n) + "</g>")
    slots(k, "#c4ccd4", "#4a6a8a")
    k.over(lab(148, 34, "Louisiana", 32, "#f6f8fa", 150, "'Snell Roundhand','Apple Chancery',cursive", "700"))
    k.add(rect(26, 59, 42, 42, n), lab(47, 95, "R", 42, "#f4f6f8", 30, SANS, "800"), lab(47, 110, "REALTOR", 9.4, n, 45, SANS, "500"))
    k.over(lab(146, 138.6, "Proud Member of Louisiana REALTORS", 7.8, "#f4f8f6", 137, SLABF, "800"))


@org("National Rifle Association", "TF", 95, 122, face="#d9dce6", digits=BLK, edge=BLK, mark=False, x1=270)
def nra(k):
    k.add(rect(3.6, 124, 292.8, 22.4, "#1d2260"))
    slots(k)
    k.add(circle(44, 80, 33, "#f0f1f5", stroke=BLK, sw=1.2), circle(44, 80, 24.6, "#a81e24", stroke=BLK, sw=1),
          ins.arc_text("NATIONAL RIFLE ASSOCIATION", 26.6, 0, 6, BLK, span=222, family=SANS, weight="800", cx=44, cy=80), ins.arc_text("OF AMERICA", 26.6, 180, 6, BLK, span=72, family=SANS, weight="800", inside=True, cx=44, cy=80))
    k.add(path("M28 92 L60 76 M60 92 L28 76", "none", stroke="#f0f1f5", sw=3.4), path("M28 92 L60 76 M60 92 L28 76", "none", stroke=BLK, sw=2), g(ins.eagle_up("#17171a", "#a81e24", "#f0f1f5", "#e0b040", shield=False), 44, 79, .4))
    k.over(lab(119, 121.4, "THE", 7, BLK, 15, SANS, "900"), lab(141, 121.4, "NRA", 11.6, "#a81e24", 26, SANS, "900"), lab(174, 121.4, "FOUNDATION", 7, BLK, 38, SANS, "900"),
           lab(144, 138.6, "TEACH FREEDOM", 11, "#d9dcea", 93, SANS, "500"))


@org("Zulu Social Aid & Pleasure Club", None, n=5, x0=122, x1=274, head=None, digits="#121214", edge="#121214", mark=False, hole=False, y=46, h=52)
def zulu(k):
    y, bk = "#f0e02c", "#121214"
    bands(k, "#fbfbfb", (36, bk), inset=3.4)
    k.over(lab(148, 29, "Louisiana", 29, y, 133, "'Brush Script MT','Segoe Script',cursive", "400"))
    slots(k)
    # a robed king with a feathered crown and sceptre, in silhouette
    fig = ("M30 100 C27 86 30 76 40 71 L46 68 C42 65 42 60 43 56 C38 54 38 46 44 44 C50 39 62 40 66 46 C70 50 69 55 66 57 C67 62 66 66 62 68 L70 71 C80 75 84 86 83 98 C76 102 68 99 60 102 C50 104 38 104 30 100 Z")
    k.add(path(fig, bk), path("M67 44 C76 44 86 58 84 76 C80 72 74 62 70 56 Z", bk), path("M31 100 L36 60", "none", stroke=bk, sw=2.6), circle(36, 56, 4, bk), path("M36 52 L37.4 44", "none", stroke=bk, sw=1.6, cap="round"),
          circle(43, 64.6, 1.9, "none", stroke=bk, sw=1), circle(66, 64.6, 1.9, "none", stroke=bk, sw=1))
    for x0, x1 in ((3.4, 100), (196, 296.6)):
        k.add(rect(x0, 107, x1 - x0, 12.4, bk), rect(x0, 112.4, x1 - x0, 1.8, y))
    import varsity as v
    k.over(v.word("ZULU", 106, 104, 84, 17.6, "#3a2470", y, s=4.6, ew=1.4, skew=8), lab(148, 131, "SOCIAL AID & PLEASURE CLUB", 7.6, bk, 90, "'Arial Black',Arial,sans-serif", "900", style="italic", stroke=y, sw=1.2),
           lab(148, 131, "SOCIAL AID & PLEASURE CLUB", 7.6, bk, 90, "'Arial Black',Arial,sans-serif", "900", style="italic"))
