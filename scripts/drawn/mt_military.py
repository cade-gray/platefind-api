"""Montana's military plates and the amateur radio plate: one blue face with the
state in white outline, TREASURE STATE above, MONTANA - 10 below the number, the
service's emblem at the left and a word or two at the foot."""

import dies
import insignia as ins
from fitted import fit
from kit import OLDSERIF, SANS, circle, g, path, rect, star
from mt import T, mt, oval, tab
from northwest import INK, WHITE, border, flag

EXT = "'Helvetica Neue','Arial Black',Arial,sans-serif"
GOLD = "#e0a02c"


def service(design, art, foot=None, layout="A0000", face="#2b2f8c", dv=False, gold=False, y=0):
    @mt(design)
    def fn(k):
        k.face = face
        k.add(border(7, 5, 285, 141, WHITE, 3, top=(62, 238), foot=((78, 236) if gold else (128, 234)) if foot else None))
        if foot:
            k.add(rect(76 if gold else 131, 129, 162 if gold else 100, 20, face))
        k.add(T("TREASURE STATE", 13.4, WHITE, 154, x=150, y=18.4, family=EXT, weight="900"), tab("#8a8ed0"))
        L = dies.letters(k.slug, 3)
        if layout == "AAA 000":
            p = 30.5
            n = dies.run(L, 87, 47, 23, 59, 6.2, p, WHITE) + dies.run(k.number(3), 203, 47, 23, 59, 6.2, p, WHITE)
        elif layout == "AAA000":
            n = dies.fit(L + k.number(3), 90, 268, 42, 60, 6.6, WHITE, .74)
        else:
            n = dies.fit(L[:1] + k.number(4), 116 if dv else 104, 230 if dv else 256, 36, 66, 7, WHITE, .72)
        k.over(n, art, T("MONTANA - 10", 15.4, WHITE, 168, x=180, y=121, family=EXT, weight="900"))
        if dv:
            k.over(T("D", 27, WHITE, 19, x=88, y=59, family=EXT, weight="900"), T("V", 27, WHITE, 19, x=88, y=99, family=EXT, weight="900"))
        if foot:
            k.over(T(foot, 16.4 if not gold else 15.4, GOLD if gold else WHITE, 154 if gold else 98 if foot == "VETERAN" else 156 if foot == "AMATEUR RADIO" else 76, x=157 if gold else 153 if foot == "AMATEUR RADIO" else 183 if foot == "VETERAN" else 173, y=145.4, family=EXT, weight="900"))
    return fn


seal = lambda kind, r=36: ins.seal(kind, 42, 75, r)


def purple(cy=80):
    drop = g(rect(-14, -24, 28, 24, "#6a2a8a") + rect(-14, -24, 3, 24, WHITE) + rect(11, -24, 3, 24, WHITE) + path("M0 34C-20 20 -18 2 -8 2C-3 2 -1 5 0 8C1 5 3 2 8 2C18 2 20 20 0 34Z", "#5a1f7a", stroke="#e8c02a", sw=3) + circle(0, 14, 6, "#e8c02a") + path("M-4 0L0 -6L4 0Z", "#e8c02a"), 42, cy)
    return drop + T("PURPLE HEART", 8.4, WHITE, 52, x=42, y=cy - 27, family=EXT, weight="900", stroke="#5a1f7a", sw=1.4) + ins.arc_text("COMBAT WOUNDED", 38, 180, 7.6, WHITE, span=112, family=SANS, inside=True, cx=42, cy=cy - 2)


pearl = flag(12, 54, 62, 34, "#d8242c", WHITE, "#23307a", n=(5, 5)) + T("PEARL HARBOR", 11, "#e8c02a", 70, x=43, y=62, family=EXT, weight="900", stroke="#23307a", sw=2) + T("SURVIVOR", 13.6, "#e8c02a", 66, x=43, y=98, family=EXT, weight="900", stroke="#23307a", sw=2)
kin = fit("clubs.folded_flag", 43, 50, w=44)
kin += circle(43, 90, 30, "#e0b050", stroke="#8a6414", sw=1) + circle(43, 90, 18, "none", stroke="#8a6414", sw=1) + ins.arc_text("NEXT OF KIN", 21, 0, 7, "#3a2a0c", span=150, family=SANS, cx=43, cy=90) + ins.arc_text("OF DECEASED PERSONNEL", 25.4, 180, 5, "#3a2a0c", span=150, family=SANS, inside=True, cx=43, cy=90) + "".join(oval(43 + 8 * ins.math.cos(ins.math.radians(a)), 90 + 8 * ins.math.sin(ins.math.radians(a)), 4.6, 4.6, "#b8862c", stroke="#6a4a10", sw=.8) for a in range(30, 390, 60)) + star(43, 90, 6, "#f2d07a", stroke="#6a4a10", sw=.6)
fallen = fit("clubs.folded_flag", 43, 50, w=44) + circle(43, 90, 30, WHITE, stroke="#5a5a6a", sw=1) + circle(43, 90, 17, "#5a2a7a") + circle(43, 90, 14, "#e0b050") + circle(43, 90, 11, "#5a2a7a") + star(43, 90, 9.4, "#e8c02a") + ins.arc_text("FALLEN HERO", 21, 0, 7, INK, span=150, family=SANS, cx=43, cy=90) + ins.arc_text("KILLED IN ACTION", 25.8, 180, 6, INK, span=140, family=SANS, inside=True, cx=43, cy=90)
guard = oval(43, 80, 30, 41, WHITE) + fit("insignia.minuteman", 44, 80, h=66, f="#d8d8da", k="#3a3a40", wood="#a8a8ac", fold="#6a6a70") + "".join(T(c, 6.4, INK, x=23, y=62 + i * 6.6) for i, c in enumerate("NATIONAL")) + "".join(T(c, 6.4, INK, x=65, y=66 + i * 7.4) for i, c in enumerate("GUARD"))
marine_reserve = fit("insignia.egA", 43, 78, h=52) + T("SEMPER FI", 6.4, WHITE, 32, x=43, y=50, family=OLDSERIF) + T("MARINE CORPS", 7.6, WHITE, 54, x=43, y=112, weight="900") + T("RESERVE", 7.6, WHITE, 34, x=43, y=120, weight="900")
valor = g("".join(path(f"M0 38C{f * 20} 38 {f * 38} 20 {f * 36} -2C{f * 36} -14 {f * 32} -24 {f * 26} -30", "none", stroke=c, sw=w) for f in (-1, 1) for c, w in (("#8a6414", 11), ("#e0a82c", 9.4))) + path("M-24 -26H24V-4C24 16 14 28 0 34C-14 28 -24 16 -24 -4Z", WHITE, stroke="#e0a82c", sw=2.6) + path("M-22 -24H22V-10H-22Z", "#2a4a9a") + "".join(star(x, -17, 3, WHITE) for x in (-14, -5, 5, 14)) + "".join(path(f"M{x} -10H{x + 6}V{y}L{x} {y - 3}Z", c) for x, y, c in ((-18, 16, "#c8242c"), (-3, 32, "#c8242c"), (12, 14, "#c8242c"))) + T("LEGION", 6.4, INK, 26, x=-29, y=6, rotate=74) + T("OF VALOR", 6.4, INK, 28, x=29, y=4, rotate=-74), 43, 80, 1)
pow_ = rect(20, 44, 48, 64, INK, stroke="#8a8a94", sw=1.4) + path("M20 107H68L44 120Z", INK, stroke="#8a8a94", sw=1.4) + fit("insignia.pow_mia", 44, 80, h=70, c=INK)
dvl = T("D", 30, WHITE, 20, x=42, y=79, family=EXT, weight="900") + T("V", 30, WHITE, 22, x=42, y=115, family=EXT, weight="900")
army_reserve = circle(42, 75, 36, "#1f8ac0", stroke="#e8d02a", sw=2) + circle(42, 75, 24, "none", stroke="#e8d02a", sw=1) + ins.arc_text("UNITED STATES ARMY RESERVE", 27.4, 0, 7, "#e8d02a", span=250, family=SANS, cx=42, cy=75) + fit("honors.minuteman", 42, 76, h=36, hat="#e8d02a", skin="#e8d02a", coat="#e8d02a", vest="#1f8ac0", legs="#e8d02a", ink="#1f6a94") + "".join(oval(42 + 19 * ins.math.sin(ins.math.radians(a)), 75 + 19 * ins.math.cos(ins.math.radians(a)), 2, 4, "#e8d02a", rotate=-a) for a in range(-100, 101, 20) if abs(a) > 30)
af_reserve = path("M14 46H70V74C70 92 60 104 42 112C24 104 14 92 14 74Z", "#e8c02a", stroke="#5a5a6a", sw=1.4) + path("M17 49H67V64H17Z", "#8a8e9a") + fit("medals.af_wings", 42, 76, w=46, c="#b8302a", edge="#6a1a14", ink=WHITE) + path("M10 100C24 110 60 110 74 100L70 114C56 122 28 122 14 114Z", WHITE, stroke="#5a5a6a", sw=1) + T("AIR FORCE RESERVE", 7, "#23307a", 52, x=42, y=114.4)
coast = seal("coast")

for name, art, foot, kw in (
    ("Purple Heart Veteran", purple(), "VETERAN", {}), ("Purple Heart Disabled Veteran", purple(), "VETERAN", dict(dv=True)), ("Pearl Harbor Survivor", pearl, "VETERAN", {}),
    ("Next of Kin of Deceased Personnel", kin, "GOLD STAR FAMILY", dict(gold=True)), ("Marine Corps Active Duty", seal("marine"), "ACTIVE", {}), ("Navy Veteran", seal("navy"), "VETERAN", {}),
    ("Navy Reserve", seal("navy"), None, dict(layout="AAA 000")), ("Navy Active Duty", seal("navy"), "ACTIVE", {}), ("National Guard Retired", guard, "VETERAN", {}), ("National Guard", guard, None, dict(layout="AAA000")),
    ("Marine Corps Veteran", seal("marine"), "VETERAN", {}), ("Marine Corps Reserve", marine_reserve, None, dict(layout="AAA 000")), ("Air Force Active Duty", seal("air"), "ACTIVE", {}),
    ("Legion of Valor", valor, None, dict(face="#05086a")), ("Gold Star Family", fallen, "GOLD STAR FAMILY", dict(gold=True)), ("Ex-Prisoner of War", pow_, "VETERAN", {}), ("Disabled Veteran", dvl, "VETERAN", {}),
    ("Coast Guard Veteran", coast, "VETERAN", {}), ("Coast Guard Active Duty", coast, "ACTIVE", {}), ("Army Veteran", seal("army"), "VETERAN", {}), ("Army Reserve", army_reserve, None, dict(layout="AAA 000")),
    ("Army Active Duty", seal("army"), "ACTIVE", {}), ("Air Force Veteran", seal("air"), "VETERAN", {}), ("Air Force Reserve", af_reserve, None, dict(layout="AAA 000"))):
    service(name, art, foot, **kw)


@mt("Amateur Radio Operators")
def radio(k):
    k.face = "#2b2f8c"
    k.add(border(7, 5, 285, 141, WHITE, 3, top=(62, 238), foot=(66, 236)), rect(70, 129, 166, 20, "#2b2f8c"), T("TREASURE STATE", 13.4, WHITE, 154, x=150, y=18.4, family=EXT, weight="900"), tab("#8a8ed0"))
    k.over(dies.fit("000000", 92, 256, 36, 66, 7, WHITE, .72), T("MONTANA - 10", 15.4, WHITE, 168, x=180, y=121, family=EXT, weight="900"), T("AMATEUR RADIO", 16, WHITE, 156, x=153, y=145.4, family=EXT, weight="900"))
