"""Iowa's collegiate plates, drawn against the DOT's plate pages (Dec 2026).
Every school uses one sheet in its own colours: a logo at the top left, a small
square and a slab IOWA run into a double bar, and a solid bar along the foot."""

from fitted import BOX, fit
from greatlakes import NARROW, WHITE, WIDE, spread
from ia import SMALLCAPS, ia
from insignia import arc_text
from kit import OLDSERIF, SANS, SLAB, circle, g, line, path, rect
from lettering import lab
from mascots import stinger
from newengland import put


def college(design, face, bar, ink, ser, logo, band="", foot="", iowa=None, foot_fam=WIDE, band_fam=WIDE, chars=None, square=None, n=(3, 3)):
    @ia(design)
    def paint(k):
        word = iowa or bar
        k.face = face
        k.add(rect(53, 11, 21, 25, square or bar), path("M151 10H293V14H153ZM154 17.6H293V36.6H164Z", bar), path("M7 128H293V135A9 9 0 0 1 284 144H16A9 9 0 0 1 7 135Z", bar))
        k.add(g(logo(k) if callable(logo) else logo, 28, 23))
        k.over(lab(84, 36.6, "I", 37, word, None, SMALLCAPS, "900"), lab(124, 36.6, "OWA", 26, word, 66, SMALLCAPS, "900"))
        if band:
            k.over(lab(230, 32.4, band, 14, ink, min(118, len(band) * 11), band_fam, "700"))
        if foot:
            k.over(lab(150, 141.4, foot, 14, ink, min(200, len(foot) * 11.4), foot_fam, "700"))
        spread(k, chars or k.number(*n), 46, 254, 46, 74, 10, ser, .8)
    return paint


GOLD = "#f2b21f"

college("University of Iowa", "#d9a21b", "#171513", "#d9a21b", "#171513",
        path("M-22 0A22 14 0 1 1 22 0A22 14 0 1 1 -22 0Z", "#d9a21b", stroke="#171513", sw=2.4) + path("M-18 2C-14 -8 0 -11 12 -7C18 -5 19 1 15 5L17 9L9 6C4 8 0 5 2 1C-4 4 -8 9 -12 8C-10 5 -8 3 -8 1C-12 4 -16 5 -18 2Z", "#171513") + circle(9, -2, 2.2, "#d9a21b"), "", "HAWKEYES")
college("Iowa State University", "#f4c417", "#b81f2c", "#f4c417", "#b81f2c", lab(0, 13, "I", 32, "#b81f2c", 16, SLAB, "900", stroke="#f4c417", sw=1.4) + lab(0, 4, "STATE", 11, "#b81f2c", 38, SLAB, "900", stroke="#f4c417", sw=2.4), "ISU", "CYCLONES")
college("Allen College", "#0f5c96", GOLD, "#0f5c96", WHITE, circle(0, 0, 16, "none", stroke="#c9dcec", sw=1.6) + circle(0, 0, 11, "none", stroke="#c9dcec", sw=.8) + arc_text("ALLEN COLLEGE", 12.6, 0, 3.6, "#c9dcec", span=210, family=SANS) + path("M-6 6H6M0 7V-7L-3 -2M0 -7L3 -2M-5 2C-3 -2 3 -2 5 2", "none", stroke="#c9dcec", sw=1.3), "", "ALLEN COLLEGE")
college("Briar Cliff University", "#1f3f8a", GOLD, "#1f3f8a", GOLD, lab(-7, 6, "B", 30, GOLD, 22, SLAB, "900", stroke="#122554", sw=1.4) + lab(7, 15, "C", 26, GOLD, 20, SLAB, "900", stroke="#122554", sw=2.4), "BRIAR CLIFF UNIVERSITY", "CHARGERS", band_fam=NARROW)


def beaver(k):
    y, dk = GOLD, "#0d1f38"
    return path("M-20 2C-24 -10 -10 -18 0 -14C6 -18 12 -14 10 -9C18 -8 22 -2 20 4L12 8L14 14L2 14L-8 18L-6 12Z", y, stroke=WHITE, sw=1) + path("M8 7V14H12.6V7Z", WHITE, stroke=dk, sw=.7) + circle(5, -6, 1.8, dk) + path("M14 -4L21 -2L17 2Z", dk) + path("M-14 -2L-4 2M-14 5L-4 6M-1 -10L7 -8M-2 6C4 9 10 7 14 5", "none", stroke=dk, sw=1.4)


college("Buena Vista University", "#0d1f38", GOLD, "#0d1f38", GOLD, beaver, "BEAVERS", "BUENA VISTA UNIVERSITY")
college("Central College", "#c81f30", WHITE, "#c81f30", WHITE, lab(0, 3, "C", 25, WHITE, 20, SLAB, "900") + lab(0, 13, "CENTRAL", 9, WHITE, 38, SLAB, "900"), "DUTCH", "CENTRAL COLLEGE")
college("Clarke University", "#1f3568", "#cfa233", "#1f3568", "#cfa233", path("M0 -17L7 -10L0 -3L-7 -10ZM0 17L7 10L0 3L-7 10ZM-10 -8L-18 0L-10 8M10 -8L18 0L10 8M-6 8V-6L6 8V-6", "none", stroke="#cfa233", sw=2.4, join="round"), "", "CLARKE UNIVERSITY")
college("Coe College", "#7a1620", "#c6ab74", "#7a1620", "#eef2f4", fit("varsity.eagle_head", 0, 0, w=44, flip=True, c="#7a1620", white="#c6ab74", grey="#a8905c", beak="#c6ab74", edge="#c6ab74"), "COE COLLEGE", "KOHAWKS")
college("Cornell College", "#4f2585", WHITE, "#4f2585", WHITE, path("M-14 -14H14V4C14 12 6 16 0 18C-6 16 -14 12 -14 4Z", "none", stroke=WHITE, sw=2) + lab(0, -7, "1853", 6, WHITE, 14, SANS) + path("M-10 -2C-6 -5 -2 -4 0 -2C2 -4 6 -5 10 -2V8C6 6 2 6 0 8C-2 6 -6 6 -10 8ZM0 -2V8", "none", stroke=WHITE, sw=1.4), "RAMS", "CORNELL COLLEGE")
college("Des Moines University", "#e6e6ee", "#231d52", "#e6e6ee", "#231d52", line(0, -13, 0, 17, "#231d52", 1.8) + circle(0, -14, 2, "#231d52") + path("M0 -9C-8 -15 -14 -12 -18 -8C-10 -8 -6 -5 0 -6C6 -5 10 -8 18 -8C14 -12 8 -15 0 -9Z", "#231d52") + path("M0 -3C7 -1 7 4 0 6C-6 8 -5 12 0 14", "none", stroke="#231d52", sw=1.6), "DMU", "DES MOINES UNIVERSITY", foot_fam=SANS)
college("Dordt University", "#1a181a", WHITE, "#1a181a", WHITE, path("M-16 -13H-8V8H8V-13H16V8C16 13 12 15 8 15H-8C-12 15 -16 13 -16 8Z", "none", stroke="#e9e4d2", sw=2.4) + path("M-3 -17H3V-8H9V-2H3V10H-3V-2H-9V-8H-3Z", "#d9a92e", stroke="#1a181a", sw=1), "DEFENDERS", "DORDT UNIVERSITY")
college("Drake University", "#f6f7f9", "#1b63cf", WHITE, "#1b63cf", lab(9, 14, "D", 36, "#1b63cf", 26, SLAB, "900", stroke="#a9b2bd", sw=1.6) + put(fit("varsity.bulldog_face", 0, 0, h=22, c=WHITE, shade="#b9c2cc", dark="#1b3a7a"), (-11, -11, 22, 22), -11, 4, h=22), "DRAKE", "BULLDOGS")
college("Emmaus University", "#17264a", "#c9b07c", "#17264a", WHITE, path("M-17 -14C-10 -12 -4 -16 0 -18C4 -16 10 -12 17 -14C18 2 12 14 0 19C-12 14 -18 2 -17 -14Z", "#17264a", stroke=WHITE, sw=1.8) + fit("varsity.eagle_head", 1, 0, w=26, c="#17264a", white=WHITE, grey="#c9d2dc", beak="#c9b07c"), "EAGLES", "EMMAUS UNIVERSITY")
college("Graceland University", "#0d3f86", "#f0a22a", "#0d3f86", "#f0a22a", lab(-8, 5, "G", 27, "#f0a22a", 22, SLAB, "900", stroke=WHITE, sw=1.4) + lab(9, 14, "U", 22, "#f0a22a", 21, SLAB, "900", stroke=WHITE, sw=1.6), "YELLOWJACKETS", "GRACELAND UNIVERSITY", band_fam=SANS)


college("Grand View University", "#cf1526", "#17171a", WHITE, "#eef2f4", put(fit("ok_college.viking_bust", 0, 0, h=36), (-18, -18, 36, 36), 0, 0, h=36), "GRAND VIEW", "VIKINGS")
college("Grinnell College", "#f8f8f7", "#17171a", WHITE, "#d8202c", path("M0 -4C-5 -9 -10 -10 -16 -9V6C-10 5 -5 7 0 12C5 7 10 5 16 6V-9C10 -10 5 -9 0 -4Z", "#d8202c") + path("M0 -3V11M-14 -4C-9 -5 -5 -3 -2 0M-14 1C-9 0 -5 2 -2 5M14 -4C9 -5 5 -3 2 0M14 1C9 0 5 2 2 5", "none", stroke="#f8f8f7", sw=1.3), "", "GRINNELL COLLEGE", foot_fam=OLDSERIF)
college("Iowa Wesleyan University", "#5a2a86", WHITE, "#5a2a86", WHITE, path("M-19 -14H-10L0 13L10 -14H19L6 16H-6Z", "none", stroke="#d8cfe4", sw=2, join="round") + path("M-5 -17H5V-13H3V13H5V17H-5V13H-3V-13H-5Z", "#5a2a86", stroke="#d8cfe4", sw=1.8), "TIGERS", "IOWA WESLEYAN UNIVERSITY", foot_fam=SANS)
college("Loras College", "#4a3480", "#cbb384", "#4a3480", WHITE, circle(0, 0, 17, "#cbb384") + circle(0, 0, 14, "none", stroke="#4a3480", sw=1) + path("M-9 -8H9V2C9 8 4 11 0 13C-4 11 -9 8 -9 2Z", "#4a3480") + path("M0 -7V11M-8 0H8", "none", stroke="#cbb384", sw=1.6) + arc_text("LORAS COLLEGE", 14.6, 0, 3, "#4a3480", span=200, family=SANS), "DUHAWKS", "LORAS COLLEGE", foot_fam=SANS, chars="PPD628")
college("Luther College", "#0b76ac", WHITE, "#0b76ac", WHITE, path("M-9 -5C-14 -6 -17 -11 -16 -17C-12 -12 -8 -11 -5 -11C-2 -14 2 -14 5 -11C8 -11 12 -12 16 -17C17 -11 14 -6 9 -5L9 1L4 14L0 18L-4 14L-9 1Z", WHITE) + path("M-9 -4H9M0 -12V-4M-6 0H-2M2 0H6M-1 0V6H1V0M-5 9H5M-3 12H3", "none", stroke="#0b76ac", sw=1.5), "NORSE", "LUTHER COLLEGE")
college("Mercy College of Health Sciences", "#fbfbfc", "#5f2a73", WHITE, "#5f2a73", path("M-16 -16L-8 -12V17L-16 13ZM16 -16L8 -12V17L16 13Z", "#5f2a73") + path("M-5 -9L-1 -6V-1L-5 -4ZM5 -9L1 -6V-1L5 -4ZM-5 0L-1 3V8L-5 5ZM5 0L1 3V8L5 5Z", "#7ab648") + path("M-5 8L-1 11V15L-5 12ZM5 8L1 11V15L5 12Z", "#2f9ab8"), "HEALTH SCIENCES", "MERCY COLLEGE", foot_fam=OLDSERIF, band_fam=NARROW)
college("Morningside University", "#7f1f2a", WHITE, "#7f1f2a", WHITE, fit("oh_schools.horse_flat", 0, 0, w=42, c=WHITE, dk="#7f1f2a"), "MUSTANGS", "MORNINGSIDE UNIVERSITY", foot_fam=SANS)
college("Mount Mercy University", "#0f3f7c", "#f0c81e", "#0f3f7c", "#f0c81e", path("M-3 -17H3V-7H12V-1H3V17H-3V-1H-12V-7H-3Z", "none", stroke="#f0c81e", sw=2.2) + path("M-15 -4H-12M12 -4H15M-2 -20H2M-2 20H2", "none", stroke="#f0c81e", sw=1.6), "MUSTANGS", "MOUNT MERCY UNIVERSITY", foot_fam=SANS)
college("Northwestern College", "#eaeff2", "#cf1f2c", "#f4f6f7", "#cf1f2c", lab(-11, 6, "N", 18, "#cf1f2c", 14, OLDSERIF, "700") + lab(12, 6, "W", 18, "#cf1f2c", 17, OLDSERIF, "700") + path("M0 -19L2 -6L0 19L-2 -6ZM-7 -8H7V-5H-7Z", "#cf1f2c"), "RED RAIDERS", "NORTHWESTERN COLLEGE")
college("Palmer College of Chiropractic", "#cfd0da", "#231d52", "#e6e6ee", "#231d52", path("M0 -17C5 -14 5 -9 3 -6H8C12 0 10 12 0 18C-10 12 -12 0 -8 -6H-3C-5 -9 -5 -14 0 -17Z", "#231d52") + path("M-6 0H6M-7 5H7M-5 10H5M0 -4V15", "none", stroke="#cfd0da", sw=1.2) + circle(0, -11, 1.6, "#cfd0da"), "PALMER COLLEGE", "CHIROPRACTIC", foot_fam=SANS, band_fam=NARROW)
college("St. Ambrose University", "#1c3568", WHITE, "#1c3568", WHITE, put(stinger(WHITE, "#1c3568", WHITE), BOX["mascots.stinger"], 0, 0, h=38), "ST. AMBROSE", "FIGHTING BEES")
college("Simpson College", "#b0203c", "#eeb42e", "#b0203c", WHITE, lab(-8, 4, "S", 28, "#eeb42e", 18, SLAB, "900", stroke="#6a0f20", sw=1) + lab(8, 14, "C", 28, "#eeb42e", 20, SLAB, "900", stroke="#6a0f20", sw=1) + path("M4 -14L-6 4H0L-4 16L8 -2H2L7 -14Z", WHITE, stroke="#b0203c", sw=1.4), "", "SIMPSON COLLEGE", foot_fam=SLAB)
college("University of Dubuque", "#1382cc", WHITE, "#1382cc", WHITE, circle(0, 0, 18, "none", stroke=WHITE, sw=1.8) + lab(-4, 6, "U", 22, WHITE, 16, OLDSERIF, "400") + lab(5, 10, "D", 22, WHITE, 17, OLDSERIF, "400"), "SPARTANS", "UNIVERSITY OF DUBUQUE", foot_fam=SANS)


def peacock(k):
    b = "#1c8ad2"
    return path("M-17 -14C-10 -16 10 -16 17 -14C16 2 10 14 0 19C-10 14 -16 2 -17 -14Z", b, stroke=WHITE, sw=1.8) + path("M-3 -9C3 -12 9 -9 9 -4L14 -2L8 0C8 6 4 12 -1 15C-6 8 -7 0 -3 -9Z", WHITE) + circle(4, -5, 1.4, b) + "".join(line(-2, -8, -4 + i * -3, -13 + i * 2.4, WHITE, 1.1) + circle(-4 + i * -3, -13 + i * 2.4, 1.2, WHITE) for i in range(4)) + path("M-1 0L3 4L-1 8", "none", stroke=b, sw=1.4)


college("Upper Iowa University", "#1c8ad2", WHITE, "#1c8ad2", WHITE, peacock, "UPPER IOWA", "PEACOCKS", foot_fam=SANS)
college("Wartburg College", "#ee3322", "#17171a", "#ee3322", "#17171a", lab(0, 13, "W", 36, "#17171a", 38, OLDSERIF, "400"), "WARTBURG", "KNIGHTS")
college("William Penn University", "#eec81c", "#1b2f6a", WHITE, "#1b3f8c", lab(-4, 4, "W", 26, "#1b3f8c", 32, SLAB, "900", stroke=WHITE, sw=2) + lab(6, 17, "P", 24, "#1b3f8c", 18, SLAB, "900", stroke=WHITE, sw=2), "STATESMEN", "WILLIAM PENN")


def uni(k):
    p = "#3b2064"
    return put(path("M-18 4L-12 -8L-14 -14L-4 -11L8 -13C14 -12 18 -8 18 -4L12 -2L14 4L4 3L-4 8Z", p, stroke="#f0c01c", sw=1), (-18, -14, 36, 22), 0, 3, w=36) + lab(0, -3, "UNI", 15, "#f0c01c", 38, WIDE, "900", style="italic", stroke=p, sw=3)


college("University of Northern Iowa", "#eebc18", "#3b2064", "#eebc18", "#3b2064", uni, "UNI", "PANTHERS", chars="UNI2047")
