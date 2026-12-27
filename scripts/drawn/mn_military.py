"""Minnesota's veteran, service and first responder plates on the Explore
Minnesota.com sheet (dps.mn.gov, Dec 2026)."""

import medals
from build_plate_svgs import state_shape
from fitted import fit
from greatlakes import INK, WHITE, rows
from insignia import arc_text, minuteman, wave
from kit import SANS, circle, g, line, path, rect, star
from lettering import lab
from mn import BLUE, plate

SOLDIER = "#1f5f9e"


def award(design, name, words, chars="2+4", s=1.22, y=50, **kw):
    plate(design, medals.medal(name, 47, y, s), words, chars, **kw)


award("Afghanistan War Veteran", "afghanistan", "Afghan War Vet", "A4071", x0=108, x1=272)
award("Combat Wounded Veteran", "purple_heart", "Combat Wounded Vet", "CW3164", x0=86)
award("Global War on Terrorism Expeditionary Medal", "gwot_exp", "GWOT Veteran")
award("Global War on Terrorism Service Medal", "gwot_service", "GWOT Veteran")
award("Gulf War Veteran (Medal)", "sw_asia", "Gulf War Vet")
award("Korean Defense Service Medal", "korea_defense", "Korean Defense Service", "KD417", x0=100, x1=278)
award("Silver Star Veteran", "silver_star", "Silver Star Vet", s=1.26)
award("Armed Forces Expeditionary Medal", "armed_exp", "Armed Forces Expeditionary", size=11.6)
award("Korean War Veteran (Medal)", "korea_service", "Korean Vet", "KV2850", x0=86)
award("Medal of Honor", "moh_army", "Congressional Medal Of Honor", "CMOH7", y=62, x0=96, size=11, wc=BLUE)
award("Vietnam Veteran (Medal)", "vietnam", "Vietnam Vet", "4+2")
award("World War II Veteran (Medal)", "ww2", "World War Vet", "WWII1942", x0=78)
award("Bronze Star Veteran", "bronze_star", "Bronze Star Vet", s=1.26)
award("Ex-Prisoner of War", "pow", "Ex-POW", "POW1138", x0=82, ww=60)
award("Iraq War Veteran", "iraq", "Iraq War Vet", "4+2")


def laos(k):
    gold, dk = "#e0b83a", "#5a430c"
    o = path("M-20 0H20L6 24H-6Z", WHITE, stroke="#c9ccd0", sw=.6) + path("M-20 0H-10L-4 16L-6 24ZM20 0H10L4 16L6 24Z", "#d0252c") + circle(0, 27, 3, "none", stroke=dk, sw=1.4) + circle(0, 49, 20, gold, stroke=dk, sw=1.2) + circle(0, 49, 12.6, "#f0d06a", stroke=dk, sw=.7)
    return g(o + arc_text("LAO VETERANS", 14.4, 0, 4.6, dk, span=150, family=SANS, cx=0, cy=49) + arc_text("OF AMERICA INC", 14.4, 180, 4.4, dk, span=140, family=SANS, cx=0, cy=49, inside=True) + path("M-9 48C-6 42 -3 44 0 46C3 44 6 42 9 48L4 52L0 58L-4 52Z", dk), 47, 50, .98)


plate("Laos War Veteran", laos, "Laos War Vet", "2+4")


def soldier(k):
    ship = path("M10 57H34L31 60H13ZM18 57V54H25V57M22 54V51M27 56L31 54", SOLDIER, stroke=SOLDIER, sw=.8)
    plane = g(path("M0 -9L2 -3L10 3V5L2 3L1 8L4 11H-4L-1 8L-2 3L-10 5V3L-2 -3Z", SOLDIER), 77, 56, .8, rotate=40)
    rifle = path("M34 92L60 66M38 92L34 98", "none", stroke=SOLDIER, sw=2.6, cap="round")
    return ship + plane + fit("motifs.soldier", 46, 86, h=68, c=SOLDIER) + rifle


for name, words, chars in (("Ready Reserve", "Ready Reserve", "RR2716"), ("Gulf War Veteran (Soldier)", "Gulf War Vet", "2+4"), ("World War II Veteran (Soldier)", "World War Vet", "WWII1945"), ("Korean War Veteran (Soldier)", "Korean Vet", "KW953"), ("Vietnam Veteran (Soldier)", "Vietnam Vet", "4+2")):
    plate(name, soldier, words, chars, x0=80 if chars[:2] == "WW" else 90, x1=270 if chars == "KW953" else 286, wc=BLUE)

plate("Veterans of Foreign Wars", fit("clubs.vfw", 47, 85, h=68), "Veteran of Foreign Wars", "2+4")
plate("Disabled American Veterans", fit("clubs.dav", 47, 85, h=68), "Disabled American Veterans", "2+4")
plate("American Legion", fit("clubs.american_legion", 47, 85, h=68), "American Legion", "2+4")
plate("Pearl Harbor Survivor", rows(47, ("PEARL", 68, 17, 38), ("HARBOR", 89, 17, 52), ("SURVIVOR", 110, 17, 60), fill=SOLDIER, family=SANS, weight="700"), "Pearl Harbor Survivor", "2+4")


def woman(k):
    return "".join(rect(8, 54 + i * 13, 74, 6.6, "#e06a70", rx=3) for i in range(5)) + rect(8, 52, 26, 24, "#6f9fd0", rx=5) + "".join(star(x, y, 2.4, WHITE) for x, y in ((14, 58), (22, 62), (14, 68), (28, 57))) + state_shape("Minnesota", 14, 52, 64, fill=WHITE, stroke=INK, sw=1.6) + path("M28 76C28 66 48 64 50 74L58 79L48 79C52 84 50 90 48 92L52 94L46 98C46 102 56 104 58 116H22C22 104 30 102 32 98C28 92 28 84 28 76Z", INK)


plate("Woman Veteran", woman, "Woman Veteran", "4+2")


def guard(k):
    b = "#1f5a96"
    return circle(47, 84, 33.4, b, stroke="#9fb4c8", sw=1.2) + circle(47, 84, 23, WHITE) + arc_text("MINNESOTA NATIONAL GUARD", 25.6, 0, 6, WHITE, span=216, family=SANS, cx=47, cy=84) + arc_text("ALWAYS READY", 25.4, 180, 6, WHITE, span=92, family=SANS, cx=47, cy=84, inside=True) + state_shape("Minnesota", 33, 66, 30, fill="#d8606a") + g(minuteman("#f4f2ea", INK, "#cfc6b0", "#8d9096"), 49, 85, .3)


plate("Minnesota National Guard", guard, "Always Ready", "NG4082", x0=86)
plate("Proud to be a Veteran", line(18, 56, 32, 118, "#8a6a3a", 2.4) + g(wave(0, 0, 60, 44, .1, .3, 1.1), 19, 58, rotate=-6), "Proud to be a Veteran", "2+4")


# ------------------------------------------------------------------ first responders

def cross(k):
    r = "#c5262e"
    arm = path("M-17 -35C-8 -38 8 -38 17 -35L10 -19H-10Z", r)
    ring = "".join(g(arm, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 21, r, stroke=WHITE, sw=1.4) + circle(0, 0, 15.6, WHITE)
    return g(ring + lab(0, -25, "FIRE", 8.4, WHITE, 17, SANS) + lab(0, 31, "FIGHTER", 6.4, WHITE, 22, SANS) + path("M-33 6L-24 -8M-30 8L-21 -6M-31 1L-28 3M-28 -3L-25 -1", "none", stroke=WHITE, sw=1.4) + path("M26 8V-4C26 -8 32 -8 32 -4V8ZM24 1H34M24 8H34", WHITE, stroke=WHITE, sw=1.2), 47, 85, .95) + state_shape("Minnesota", 37.6, 74.6, 21, fill=r)


plate("Firefighter", cross, "Firefighter", ww=80)
plate("Volunteer Ambulance Attendant", fit("motifs.star_of_life", 47, 85, h=70, blue="#1f86c4", gold=WHITE), "10,000 lakes", ww=112, size=16.6, x0=88)


def retired_fire(k):
    r = "#d8323a"
    tools = path("M-15 15L15 -15M-15 -15L15 15", "none", stroke=r, sw=2, cap="round") + path("M12 -18L20 -10L17 -6L9 -13ZM-18 -12L-10 -20", WHITE, stroke=r, sw=1.4) + path("M-7 -18V18M-3 -18V18M-7 -13H-3M-7 -7H-3M-7 12H-3", "none", stroke=r, sw=1)
    return g(tools, 47, 84) + fit("badges.fire_helmet", 47, 84, w=30, c=r, fill=WHITE, n="") + arc_text("RETIRED", 27, 0, 8.6, r, span=92, family=SANS, cx=47, cy=84) + arc_text("FIREFIGHTER", 28, 180, 8.6, r, span=122, family=SANS, cx=47, cy=84, inside=True)


plate("Retired Firefighter", retired_fire, "Retired Firefighter")


def officer(k):
    go, dk = "#d9b24a", "#4a3410"
    o = path("M0 -36C8 -36 12 -32 20 -30C18 -22 24 -14 23 0C22 18 12 28 0 35C-12 28 -22 18 -23 0C-24 -14 -18 -22 -20 -30C-12 -32 -8 -36 0 -36Z", go, stroke=dk, sw=1.6) + path("M-18 -20C-8 -16 8 -16 18 -20L20 -10C8 -6 -8 -6 -20 -10Z", "#f0d48a", stroke=dk, sw=.8) + lab(0, -10.6, "OFFICER", 6.4, dk, 28, SANS) + path("M-9 -28L0 -33L9 -28L5 -22H-5Z", "#f0d48a", stroke=dk, sw=.8)
    return g(o + circle(0, 7, 12.6, "#2c3f8a", stroke=dk, sw=1.6) + path("M-15 20C-8 28 8 28 15 20", "none", stroke=dk, sw=1.4), 47, 85, .96) + state_shape("Minnesota", 40, 83.6, 16, fill=INK)


plate("Retired Law Enforcement", officer, "Retired Law Enforcement", "2+4")
