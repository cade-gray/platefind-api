"""South Carolina's military plates, drawn against the SCDMV plate gallery
(Dec 2026) on the shared frame in `sc.py`. Medal plates show the medal on its
ribbon at the left; service plates show a generic seal or badge in the
service's colours, never the service's own emblem."""

import math

from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star, text
from sc import (GOLD, INK, NAVY, WHITE, eagle, kneeler, minuteman, palmetto, plate, ribbon_medal, saluter, sc_map,
                seal, shield, us_flag)

R = "#c8202e"
B = "#1f3a8a"
LB = "#5a9ad8"
W = WHITE
Y = "#e8c02a"
BRONZE = "#b0864a"
PX, PY = 30, 112.5  # pendant centre of ribbon_medal


def medal(head, design, stack, stripes, pendant="disc", metal=GOLD, n=5, flag=False, extra="", **kw):
    plate(design, head, ribbon_medal(stripes, pendant, metal) + extra, stack, n, flag=flag, **kw)


def wreath(cx, cy, r, c="#3a7a3a"):
    return "".join(ellipse(cx + r * math.cos(a / 10), cy + r * math.sin(a / 10), 2.6, 1.2, c, rotate=a * 5.7 + 90)
                   for a in range(-28, 3, 3)) + \
        "".join(ellipse(cx - r * math.cos(a / 10), cy + r * math.sin(a / 10), 2.6, 1.2, c, rotate=-a * 5.7 - 90)
                for a in range(-28, 3, 3))


def moh(design, stack, pendant_metal=GOLD):
    """The Medal of Honor: light blue ribbon with white stars, a VALOR bar and a star in a green wreath."""
    art = (rect(10, 40, 40, 26, "#5aa0d8") + "".join(star(15 + i * 10, 47 + j * 10, 3, W) for i in range(4) for j in range(2)) +
           rect(14, 69, 32, 8, GOLD) + text(30, 75.6, "VALOR", 6.4, INK, "800", SANS) + line(30, 77, 30, 85, GOLD, 2) +
           star(30, 108, 24, pendant_metal, .45, stroke="#6a5418", sw=1) + wreath(30, 108, 17) + circle(30, 108, 7, GOLD, stroke="#6a5418", sw=.8))
    plate(design, "MEDAL OF HONOR", art, stack, 4, flag=True)


def service_seal(ring, field, mark, edge=None, band=None):
    return seal(44.5, 75, 34, ring, field, mark=mark, edge=edge, band=band)


def anchor(x, y, s=1.0, c=GOLD):
    """A fouled-free anchor, 24 wide and 40 tall, top-left at (x, y)."""
    return g(circle(12, 4, 3.4, "none", stroke=c, sw=2) + line(12, 7, 12, 38, c, 2.8) + line(4, 12, 20, 12, c, 2.4) +
             path("M0 28 C2 38 22 38 24 28 L21 30 C18 35 6 35 3 30 Z", c), x, y, s)


# ------------------------------------------------------------------ plates, in the gallery's order

plate("Air Force", "AIR FORCE",
      g(path("M0 10 L22 26 L30 18 L38 26 L60 10 L44 30 L36 30 L30 40 L24 30 L16 30 Z", "#2a52a8") + star(30, 26, 6, W) +
        path("M22 34 L30 44 L38 34", "none", stroke="#2a52a8", sw=3), 14, 46) + text(44.5, 106, "U.S. AIR FORCE", 9, "#2a52a8", "800", SANS, fit=70),
      "AE")
medal("AIR FORCE CROSS", "Air Force Distinguished Service Cross", "DCF", [R, W, LB, LB, LB, LB, W, R], "cross", flag=True, n=4,
      extra=wreath(PX, PY, 17))
medal(("AIR FORCE", "DISTINGUISHED SERVICE MEDAL"), "Air Force Distinguished Service Medal", "DMF", [B, Y, W, W, W, W, Y, B], "compass", n=4, flag=True)
medal("AIR MEDAL", "Air Medal", "AW", [B, Y, B, B, B, B, Y, B], "compass")
plate("Air National Guard", "AIR NATIONAL GUARD",
      service_seal("#f4f4f4", "#5a8ad0", g(minuteman("#1f2a5a"), 32, 46, .82) + "".join(star(44.5 + 28 * math.cos(a / 10), 75 + 28 * math.sin(a / 10), 2.2, "#1f3a8a")
                                                                                   for a in range(5, 30, 3)), edge="#e8c02a") +
      text(44.5, 52, "AIR NATIONAL GUARD", 5, "#1f3a8a", "800", SANS),
      "NJ")
plate("Armed Forces Surviving Spouse", "Armed Forces Surviving Spouse",
      lambda k: rect(9, 40, 71, 60, k.lin([(0, "#f2c26a"), (.5, "#f6dcaa"), (1, "#7aa0c8")], x2=1, y2=0)) + us_flag(9, 46, 26, 26, 3) +
      g(saluter("#1a1a1a"), 34, 56, 1.0) + rect(44, 82, 18, 10, "#1f3a8a"),
      "TY", hs=11)
plate("Army", "ARMY", star(44.5, 70, 30, Y, .4, stroke=INK, sw=2.6) + text(44.5, 108, "U.S. ARMY", 11, INK, "900", SANS, fit=70), "AA")
plate("Army Chief Warrant Officer", "US Army Warrant Officer",
      g(eagle(GOLD, "#6a5418"), 9, 50, 1.2) + wreath(44.5, 86, 18, "#8a6a2a"), "CWO", 4, hs=12)
medal("ARMY CROSS", "Army Distinguished Service Cross", "DCA", [R, W, B, B, B, B, W, R], "cross", BRONZE, n=4, flag=True)
medal(("ARMY", "DISTINGUISHED SERVICE MEDAL"), "Army Distinguished Service Medal", "DMA", [R, B, W, W, W, W, B, R], "disc", n=4, flag=True,
      extra=circle(PX, PY, 13, "#2a3a8a"))
plate("Army National Guard", "ARMY NATIONAL GUARD",
      service_seal("#1f3a8a", "#f2f2f2", g(minuteman("#3a4a2a"), 32, 46, .82) + path("M18 92 C30 104 60 104 72 92 L72 104 L18 104 Z", "#1f3a8a") +
                   "".join(star(26 + i * 9, 99, 2, W) for i in range(5))),
      "NH")
medal("Bronze Star", "Bronze Star", "SB", [R, R, R, W, B, W, R, R, R], "star", BRONZE)
medal("BRONZE STAR WITH VALOR", "Bronze Star with Valor", "BV", [R, R, R, W, B, W, R, R, R], "star", BRONZE, flag=True,
      extra=text(30, 70, "V", 15, GOLD, "900", OLDSERIF))
plate("Coast Guard", "COAST GUARD",
      line(16, 50, 72, 104, "#1f3a8a", 3) + line(72, 50, 16, 104, "#1f3a8a", 3) +
      seal(44.5, 76, 24, W, W, edge="#1f3a8a", mark=circle(44.5, 76, 24, "none", stroke="#1f3a8a", sw=1.4) + circle(44.5, 76, 16, "none", stroke="#1f3a8a", sw=1) +
           g(rect(0, 0, 14, 6, "#1f3a8a") + "".join(rect(i * 2.8, 6, 1.4, 10, "#c8202e") for i in range(5)), 37.5, 69)) +
      text(44.5, 58, "COAST GUARD", 3.8, "#1f3a8a", "800", SANS),
      "CI")
medal(("COAST GUARD", "DISTINGUISHED SERVICE MEDAL"), "Coast Guard Distinguished Service Medal", "DMC", [NAVY, "#2aa89a", "#2aa89a", W, "#2aa89a", "#2aa89a", NAVY],
      "disc", "#a89a4a", n=4, flag=True)
plate("Combat Related Disabled Veteran", "Combat Disabled Veteran", g(kneeler("#141414"), 12, 52, 1.3), "CD")
plate("Disabled Female Veteran", "Disabled Female Veteran",
      star(44.5, 72, 34, "#1f3a8a", .5) + star(44.5, 72, 30, W, .5) + "".join(rect(16, 60 + i * 6, 58, 3, "#c8202e") for i in range(4)) +
      g(saluter("#141414"), 30, 52, .7) + path("M12 94 L77 94 L72 104 L77 114 L12 114 L17 104 Z", "#1f3a8a") + text(44.5, 108, "VETERAN", 8, W, "800", SANS),
      "FD")
plate("Disabled Veteran", "DISABLED VETERAN",
      seal(44.5, 75, 34, "#f6f6f6", W, edge="#8a8a8a", mark=us_flag(28, 52, 15, 11) + us_flag(46, 52, 15, 11) +
           "".join(circle(x, y, 5, c, stroke="#c9a23a", sw=.8) for x, y, c in ((32, 76, "#3a5a2a"), (44.5, 76, "#1f3a8a"), (57, 76, "#c8202e"),
                                                                                  (38, 88, "#2a4a8a"), (51, 88, "#e8c02a")))),
      "DV")
medal("DISTINGUISHED FLYING CROSS", "Distinguished Flying Cross", "DFC", [B, W, R, R, W, B], "flycross", BRONZE, n=4, flag=True, hs=12)
plate("Female Veteran", "Female Veteran",
      path("M14 52 L44.5 42 L75 52 L75 92 L14 92 Z", "#1f3a8a") + path("M17 55 L44.5 46 L72 55 L72 90 L17 90 Z", W) +
      "".join(rect(17, 62 + i * 7, 55, 3.5, "#c8202e") for i in range(4)) + g(saluter("#141414"), 30, 50, .78) +
      path("M10 92 L79 92 L74 100 L79 108 L10 108 L15 100 Z", "#1f3a8a") + text(44.5, 104, "VETERAN", 8, W, "800", SANS),
      "FW")
plate("Gold Star Family", "Gold Star Family",
      star(20, 56, 8, "#f2c21e") + poly([(12, 88), (44, 60), (76, 88)], "#8a5a2a") + poly([(17, 85), (44, 63), (71, 85)], "#1f3a8a") +
      "".join(star(x, y, 2.2, W) for x, y in ((34, 76), (44, 72), (54, 76), (40, 81), (50, 81))) +
      text(44.5, 98, "Honoring Our", 7.4, INK, "700", OLDSERIF) + text(44.5, 107, "Fallen Heroes", 7.4, INK, "700", OLDSERIF),
      "GS", flag=True)
medal("Korean Veteran", "Korean Veteran", "KV", [LB, LB, W, W, LB, LB], "disc", GOLD, extra=rect(PX - 6, PY - 6, 12, 12, "none", stroke="#6a5418", sw=1))
medal("LEGION OF MERIT", "Legion of Merit", "LM", [W, "#a8203a", "#a8203a", "#a8203a", "#a8203a", W], "legion", flag=True, extra=wreath(PX, PY, 19))
plate("Marine Corps", "MARINE CORPS",
      service_seal("#c9a23a", "#c8202e", circle(44.5, 72, 10, "#e8c26a") + anchor(32.5, 60, .9, "#e8c26a") + g(eagle("#e8c26a"), 34, 54, .35)),
      "LT")
medal(("MARINE CORPS", "DISTINGUISHED SERVICE MEDAL"), "Marine Corps Distinguished Service Medal", "DMM", [B, B, Y, B, B], "disc", n=4, flag=True)
moh("Medal of Honor Air Force", "MHF")
moh("Medal of Honor Army", "MHA")
moh("Medal of Honor Navy", "MHN", "#c8a86a")
medal("SOUTH CAROLINA MEDAL OF VALOR", "Medal of Valor", "MV", [B, R, R, R, R, B], "star", flag=True, hs=11, extra=g(eagle(GOLD), 15, 72, .5))
medal("MERITORIOUS SERVICE MEDAL", "Meritorious Service Medal", "DT", ["#a8203a", W, "#a8203a", "#a8203a", "#a8203a", W, "#a8203a"], "star", hs=11,
      extra=g(eagle("#8a6a2a"), 18, 104, .4))
plate("Navy", "NAVY",
      service_seal("#c9a23a", "#f6f6f6", anchor(32.5, 55, 1, "#1f3a8a") + g(eagle("#4a4a4a"), 26, 56, .6) + rect(30, 90, 30, 4, "#1f3a8a")),
      "NV")
medal("NAVY AND MARINE CORPS MEDAL", "Navy and Marine Corps Medal", "MS", [B, B, Y, Y, R, R], "disc", BRONZE, hs=10, flag=True)
medal("NAVY CROSS", "Navy Distinguished Service Cross", "DCN", [B, B, B, W, B, B, B], "navycross", n=4, flag=True)
medal(("NAVY", "DISTINGUISHED SERVICE MEDAL"), "Navy Distinguished Service Medal", "DMN", [B, B, Y, B, B], "disc", n=4, flag=True)
medal("NORMANDY INVASION", "Normandy Invasion Survivor", "NI", [B, R, LB, LB, LB, R, B], "disc", "#b8b8b8",
      extra=rect(11, 60, 38, 7, "#d8d8d8") + text(30, 65.6, "NORMANDY", 5, INK, "800", SANS) + anchor(PX - 9, PY - 15, .75, "#5a5a5a"))
medal("OPERATION DESERT SHIELD/DESERT STORM", "Operation Desert Shield - Desert Storm", "DD",
      ["#c8a46a", "#2a6a3a", W, INK, "#c8a46a", "#c8a46a", INK, W, "#2a6a3a", "#c8a46a"], "disc", BRONZE, hs=10.5)
medal("OPERATION ENDURING FREEDOM", "Operation Enduring Freedom", "EN", ["#2a6a3a", W, INK, R, W, R, INK, W, "#2a6a3a"], "disc", BRONZE, hs=11)
medal("Inherent Resolve", "Operation Inherent Resolve", "IR", [B, "#e8902a", "#c8a46a", "#c8a46a", "#e8902a", B], "disc", BRONZE)
medal("OPERATION IRAQI FREEDOM", "Operation Iraqi Freedom", "IF", [R, W, INK, "#c8a46a", "#c8a46a", INK, W, R], "disc", BRONZE, hs=11)
medal("Palmetto Cross", "Palmetto Cross", "PA", ["#2a4ab8"] * 4, "cross", GOLD, flag=True)
plate("Pearl Harbor", "Pearl Harbor Survivors",
      circle(30, 74, 13, W, stroke="#1f3a8a", sw=1.4) + g(path("M0 8 L14 4 L24 0 L20 6 L28 10 L18 10 L12 14 Z", "#1f3a8a"), 18, 66) +
      text(12, 72, "PEARL", 4.4, "#1f3a8a", "800", SANS, anchor="start") + text(12, 77, "HARBOR", 4.4, "#1f3a8a", "800", SANS, anchor="start") +
      text(12, 82, "SURVIVOR", 4.4, "#1f3a8a", "800", SANS, anchor="start"),
      chars="PHS8000", cx=180)
plate("Prisoner of War", "Prisoner of War", ribbon_medal([INK, W, B, W, R, INK, INK], "disc", GOLD) + g(eagle("#8a6a2a"), 18, 104, .4),
      chars="8000", right="POW", flag=True)
medal("Purple Heart", "Purple Heart", "PH", [W, "#6a2a9a", "#6a2a9a", "#6a2a9a", "#6a2a9a", W], "heart", flag=True)
plate("Retired National Guard", "RETIRED",
      service_seal("#c9a23a", "#f4f4f4", us_flag(26, 60, 18, 24) + g(minuteman("#3a3a3a"), 47, 54, .6), band="#e8d48a"),
      "NR", hs=17)
medal("Silver Star", "Silver Star", "SS", [B, W, R, R, W, B], "star", GOLD, flag=True, extra=star(PX, PY, 8, "#d8d8d8"))
medal("SOLDIER'S MEDAL", "Soldier's Medal", "MD", [B, B, W, R, W, R, W, R, W, B, B], "disc", GOLD, flag=True,
      extra=g(eagle("#8a6a2a"), 18, 104, .4))
plate("Space Force", "SPACE FORCE",
      path("M44.5 42 L64 92 L44.5 80 L25 92 Z", "#b8bcc4", stroke="#5a5e66", sw=1.2) + path("M44.5 52 L56 84 L44.5 76 L33 84 Z", "#2a2e36") +
      star(44.5, 66, 4, W, .42, points=4) +
      text(44.5, 101, "UNITED STATES", 4.6, "#8a8e96", "700", SANS) + text(44.5, 108, "SPACE FORCE", 7.6, "#8a8e96", "700", SANS),
      "BA", 3)
plate("State Guard", "SOUTH CAROLINA STATE GUARD",
      sc_map(14, 52, 66, "#1f4f9a") + palmetto(48, 58, .6, W) + g(minuteman(INK), 8, 46, .95),
      "BF", hs=11)
plate("U.S. Submarine Veterans", "U.S. SUBMARINE VETERANS",
      ellipse(44.5, 75, 30, 14, "#1f3a8a") + text(44.5, 73, "UNITED STATES", 4.4, W, "700", SANS) +
      text(44.5, 80, "SUBMARINE VETERANS", 4, W, "700", SANS) +
      path("M14 52 C26 44 36 50 44.5 50 C53 50 63 44 75 52 C64 50 54 58 44.5 56 C35 58 25 50 14 52 Z", "#c9a23a") +
      path("M14 98 C26 106 36 100 44.5 100 C53 100 63 106 75 98 C64 100 54 92 44.5 94 C35 92 25 100 14 98 Z", "#c9a23a"),
      "SV", hs=11)
plate("US Air Force Reserve", "US AIR FORCE RESERVE",
      service_seal("#1f4a9a", "#2a5aa8", circle(44.5, 75, 23, "none", stroke=W, sw=1.2) + g(eagle("#e8c02a"), 30, 62, .48) +
                   rect(40, 80, 9, 12, "#e8c02a")),
      "NN")
plate("US Armed Forces Retired", "US ARMED FORCES",
      line(16, 96, 52, 52, "#8a6a3a", 1.4) + line(73, 96, 37, 52, "#8a6a3a", 1.4) + us_flag(14, 52, 28, 20, 2) + us_flag(47, 52, 28, 20, 2) +
      g(eagle("#6a4a2a"), 30, 46, .5) +
      path("M12 90 L77 90 L74 96 L77 102 L12 102 L15 96 Z", W, stroke="#3a3a3a", sw=.8) + text(44.5, 99, "RETIRED", 6.6, INK, "800", OLDSERIF),
      "AF")
plate("US Army Reserve", "US ARMY RESERVE",
      service_seal("#141414", "#f2c21e", path("M34 94 C30 80 32 66 40 60 C48 56 58 62 56 72 C56 78 60 82 58 86 L50 88 L52 94 Z", INK) +
                   wreath(44.5, 80, 22, "#141414"), edge="#f2c21e"),
      "NK")
plate("US Coast Guard Reserve", "US COAST GUARD RESERVE",
      service_seal("#c9a23a", "#1f3a8a", shield(36, 60, 17, 22, W, "#c9a23a", 1) + rect(36, 60, 17, 7, "#1f3a8a") +
                   "".join(rect(37.5 + i * 3.2, 67, 1.6, 13, "#c8202e") for i in range(5)) + text(44.5, 96, "RESERVE", 5, W, "800", SANS)),
      "AJ")
plate("US Marine Corps Reserve", "US MARINE CORPS RESERVE",
      service_seal("#c9a23a", "#c8202e", circle(44.5, 72, 10, "#e8c26a") + anchor(32.5, 60, .9, "#e8c26a") + g(eagle("#e8c26a"), 34, 54, .35),
                   band="#2a8a4a"),
      "NL")
plate("US Navy Chief Petty Officer", "US Navy Chief Petty Officer",
      anchor(10, 42, .7, GOLD) + text(18.5, 54, "USN", 5, "#7a5a1a", "900", SANS) + palmetto(30, 44, 1.25, "#1f3a8a"),
      "US", pre="N", n=4, cx=230, hs=12)
plate("US Navy Reserve", "US NAVY RESERVE",
      service_seal("#1f2f5a", "#f2f2f2", anchor(32.5, 55, 1, "#1f2f5a") + g(eagle("#6a5a3a"), 26, 56, .6) + rect(30, 90, 30, 4, "#c9a23a"), edge="#c9a23a"),
      "NM")
plate("Veteran", "VETERAN",
      seal(44.5, 75, 36, "#d8d8d8", "#6a7a9a", edge="#8a8a8a",
           mark=us_flag(22, 56, 46, 34, 3) + g(saluter("#2a2a2a"), 20, 58, 1.0)),
      right="VT", hs=17)
medal("Vietnam Veteran", "Vietnam Veteran", "VV", ["#2a6a3a", Y, Y, R, Y, R, Y, R, Y, Y, "#2a6a3a"], "disc", BRONZE)
plate("World War II", "WWII Veteran",
      circle(44.5, 75, 20, "none", stroke="#d8b84a", sw=4) + g(eagle("#e8c85a", "#a8882a"), 10, 58, 1.15),
      "WW")
