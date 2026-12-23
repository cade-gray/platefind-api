"""Texas military, veteran and service plates (roster 155-377). Nearly all share
one layout, so they are a table: an emblem placed where the state prints it,
then its lines of lettering. The few with a picture panel follow the table.

Emblems come from medals.py, honors.py, insignia.py and ok_art.py."""

import dies
import honors as hon
import insignia as ins
import medals as md
import ok_art as oa
from kit import g, line, path, rect, star, text
from tx import BLUE, HEAD, INK, RED, STAR, WHITE, blob, clip, frame, head, line_of, lone_star, num, pen, tx

SEALS = ("army", "navy", "marine", "air", "coast", "space")


def emblem(key):
    """An emblem by name, drawn round its own origin; "+v" adds the V device."""
    name, v = key.replace("+v", ""), key.endswith("+v")
    if name in md.BADGES:
        return md.BADGES[name]()
    if name in SEALS and name != "coast":
        return ins.seal(name, 0, 0, 34)
    if name in ("usna", "usma", "uscga", "usmma", "usafa", "cavalry_shield", "winged_sword", "arrowhead_t", "ranger_shield", "ranger_tab"):
        return hon.usafa("#26439c") if name == "usafa" else getattr(hon, name)()
    if name == "cib":
        return oa.cib()
    if name == "cab":
        return oa.cab()
    return md.medal(name, 0, 0, 1, v)

# --- table
# design: (emblem, x, y, scale), lines, captions, then only where they differ from the usual: header box, star box, (count, centre, top) of the number.
# A line is (words, colour, left, right, baseline, capital height).
PLATES = {
    "11th Armored Cavalry Regiment":
        (("cavalry_shield", 44.2, 79.2, 0.987), (("11TH ARMORED CAVALRY REGIMENT", RED, 73, 225.5, 135, 6.5),), (), (82.5, 16, 218, 40.5), (251.5, 16.5, 285, 46)),
    "173rd Airborne Brigade":
        (("winged_sword", 40.2, 86.1, 0.887), (("173RD AIRBORNE BRIGADE", RED, 73.5, 226.5, 135.5, 6.5),), (), (80, 10.5, 219.5, 35.5), (253.5, 11, 288, 41.5)),
    "36th Infantry Division": (("arrowhead_t", 46.1, 70.3, 1.078), (("36TH INFANTRY DIVISION", RED, 74, 227, 137, 9.5),), (), (83.5, 16.5, 218.5, 41), (252.5, 17, 285.5, 46)),
    "75th Army Ranger Regiment":
        (("ranger_shield", 48, 78, 0.983), (("75TH ARMY RANGER REGIMENT", RED, 76.5, 223, 137, 5),), (), (83, 15, 218.5, 40), (249.5, 14.5, 283, 44.5)),
    "Air Force Cross": (("af_cross", 37.4, 27.5, 1.546), (("AIR FORCE CROSS", RED, 77.5, 222, 136.5, 9.5), ("LEGION OF VALOR", INK, 104, 196, 125.5, 5.5)), ()),
    "Air Medal": (("air_medal", 38.5, 27.2, 1.508), (("AIR MEDAL", RED, 107.5, 193.5, 137, 9.5),), ()),
    "Air Medal with Valor": (("air_medal+v", 38.5, 27.2, 1.508), (("AIR MEDAL WITH VALOR", RED, 76, 222.5, 137, 10),), ()),
    "Airman's Medal": (("airmans", 38.8, 27.2, 1.6), (("AIRMAN’S MEDAL", RED, 95, 200.5, 136, 9.5),), ()),
    "Armed Forces Expeditionary Medal": (("armed_exp", 39.7, 27.5, 1.578), (("ARMED FORCES EXPEDITIONARY MEDAL", RED, 72, 225, 136.5, 6),), ()),
    "Armed Forces Reserve": (("armed_reserve", 45.5, 27.3, 1.757), (("ARMED FORCES RESERVE", RED, 71.5, 227, 136.5, 9.5),), (), None, (253, 16, 287, 46)),
    "Armed Forces Service Medal": (("armed_service", 38.1, 27.5, 1.59), (("ARMED FORCES SERVICE MEDAL", RED, 77, 221, 136.5, 7),), ()),
    "Army Distinguished Service Cross Medal":
        (("dsc", 37.6, 27.2, 1.474), (("DISTINGUISHED SERVICE CROSS", RED, 74, 225.5, 136.5, 9.5), ("LEGION OF VALOR", INK, 106, 194, 125.5, 5.5)), ()),
    "Army Of Occupation Medal": (("occupation", 40.5, 27.3, 1.687), (("ARMY OF OCCUPATION MEDAL", RED, 73, 225.5, 139, 6),), ()),
    "Army Special Forces": (("special_forces", 40.8, 78.2, 0.951), (("ARMY SPECIAL FORCES", RED, 99, 198, 136.5, 7),), (), (81.5, 14, 218.5, 39), (252.5, 14.5, 286, 45.5)),
    "Borinqueneers Congressional Gold Medal":
        (("borinqueneer", 40.7, 75.4, 0.989), (("BORINQUENEERS CONGRESSIONAL GOLD MEDAL", RED, 72.5, 224.5, 137, 5),), (), (81.5, 14.5, 218.5, 39), (252.5, 14.5, 286, 45.5)),
    "Bronze Star Medal": (("bronze_star", 40.8, 27.3, 1.704), (("BRONZE STAR MEDAL", RED, 99.5, 200, 136.5, 9.5),), ()),
    "Bronze Star Medal with Valor": (("bronze_star+v", 40.8, 27.3, 1.704), (("BRONZE STAR MEDAL WITH VALOR", RED, 75, 222.5, 137, 10),), ()),
    "China Service Medal": (("china", 40.6, 27.6, 1.67), (("CHINA SERVICE MEDAL", RED, 71.5, 227.5, 136.5, 8),), ()),
    "Coast Guard Auxiliary": (("cg_aux", 43.8, 82.8, 0.931), (("COAST GUARD AUXILIARY", RED, 73.5, 226, 135.5, 9.5),), (), (83.5, 16.5, 218.5, 41), (252, 17, 285, 46)),
    "Coast Guard Medal": (("coast_guard", 38.7, 27.6, 1.672), (("COAST GUARD MEDAL", RED, 83.5, 218, 136.5, 10),), ()),
    "Combat Action Badge": (("cab", 42.6, 74.5, 1.044), (("COMBAT ACTION BADGE", RED, 75, 224, 137, 10),), (), (82, 14.5, 221.5, 39.5), (256.5, 14.5, 290.5, 45.5)),
    "Combat Action Medal":
        (("combat_af", 42.9, 25.5, 1.614), (("COMBAT ACTION MEDAL", RED, 73.6, 227.5, 136.5, 9.5),), (("AIR FORCE", RED, 21.7, 63, 127.5, 5),), None, (255.5, 14.5, 290, 45.5)),
    "Combat Action Ribbon, Coast Guard":
        (("car_cg", 43.1, 75.1, 1.016), (("COMBAT ACTION RIBBON", RED, 72.5, 225, 136.5, 10),), (("US COAST GUARD", INK, 23, 63.7, 91.3, 3.3),), (83, 14, 220, 39), (253.5, 14.5, 287, 45.5)),
    "Combat Action Ribbon, Navy and Marine Corps":
        (("car_navy", 42.6, 75.1, 1), (("COMBAT ACTION RIBBON", RED, 72, 227, 136.5, 9.5),), (("US NAVY AND MARINE CORPS", INK, 10.3, 76, 92.7, 3.4),), (82, 14.5, 221.5, 39.5), (256, 14.5, 290.5, 45.5)),
    "Combat Infantryman Badge": (("cib", 43.7, 82.2, 0.97), (("COMBAT INFANTRYMAN BADGE", RED, 72, 226.5, 136.5, 8),), (), (82, 15.5, 218, 40), (252, 16, 285, 46)),
    "Combat Medical Badge":
        (("combat_medical", 43.7, 75.3, 1.021), (("COMBAT MEDICAL BADGE", RED, 73, 225.5, 136.5, 9.5),), (), (83, 17.5, 218.5, 41.5), (251.5, 17.5, 285, 46)),
    "Commendation Medal Air Force": (("af_commend", 38.7, 27.2, 1.643), (("AIR FORCE COMMENDATION MEDAL", RED, 71, 227.5, 134, 7),), ()),
    "Commendation Medal Army": (("army_commend", 38.5, 27.8, 1.621), (("ARMY COMMENDATION MEDAL", RED, 82, 216.5, 134, 7),), ()),
    "Commendation Medal Coast Guard":
        (("cg_commend", 41.2, 29.2, 1.574), (("COAST GUARD COMMENDATION MEDAL", RED, 71, 227.5, 132.5, 6),), (), (82, 16.5, 218, 41), (252, 17.5, 285, 46)),
    "Commendation Medal for Joint Services": (("joint_commend", 38.9, 27.5, 1.618), (("JOINT SERVICE COMMENDATION MEDAL", RED, 73, 225.5, 133, 6),), ()),
    "Commendation Medal Navy and Marine Corps": (("navy_commend", 38.2, 27.5, 1.616), (("NAVY AND MARINE CORPS COMMENDATION MEDAL", RED, 72, 227.5, 133, 4.5),), ()),
    "Commendation Medal with Valor, Air Force":
        (("af_commend+v", 41, 28.2, 1.609), (("AIR FORCE COMMENDATION MEDAL WITH VALOR", RED, 73, 225, 135, 5),), (), (82, 15.5, 218.5, 40), (253, 16, 286, 46)),
    "Commendation Medal with Valor, Army":
        (("army_commend+v", 43.4, 29.8, 1.552), (("ARMY COMMENDATION MEDAL WITH VALOR", RED, 73, 226, 134, 5.5),), (), (83.5, 17, 217.5, 41), (250.5, 17.5, 283.5, 46)),
    "Commendation Medal with Valor, Coast Guard":
        (("cg_commend+v", 41, 28.5, 1.581), (("COAST GUARD COMMENDATION MEDAL WITH VALOR", RED, 72, 226.5, 135, 4.5),), (), (82, 15.5, 218.5, 40), (252.5, 16, 286, 46)),
    "Commendation Medal with Valor, Joint Services":
        (("joint_commend+v", 43.2, 26.8, 1.568), (("JOINT SERVICE COMMENDATION MEDAL WITH VALOR", RED, 72.5, 227.5, 132, 4),), (), (83.5, 14.5, 218, 38.5), (251.5, 14.5, 284.5, 44.5)),
    "Commendation Medal with Valor, Navy and Marine Corps":
        (("navy_commend+v", 44.7, 30.2, 1.528), (("NAVY AND MARINE CORPS COMMENDATION MEDAL WITH VALOR", RED, 72.5, 227, 132, 3.5),), (), (84.5, 17.5, 217, 41.5), (249.5, 18, 282.5, 46)),
    "Defense Superior Service Medal": (("defense_ssm", 38.7, 27.8, 1.519), (("DEFENSE SUPERIOR SERVICE MEDAL", RED, 74, 225.5, 137, 9.5),), ()),
    "Desert Storm National Defense Service Medal":
        (("national_defense", 44.5, 28.8, 1.642), (("DESERT SHIELD/STORM/PROVIDE COMFORT", RED, 73, 225.5, 134.5, 4), ("NATIONAL DEFENSE SERVICE MEDAL", INK, 85.5, 207, 129, 4.4)), (), (83.5, 17, 217, 41), (249.5, 17.5, 283, 46)),
    "Desert Storm Southwest Asia Service Medal":
        (("sw_asia", 43.4, 28.5, 1.642), (("DESERT SHIELD/STORM/PROVIDE COMFORT", RED, 72.5, 226, 134.5, 4), ("SOUTHWEST ASIA SERVICE MEDAL", INK, 88, 206, 129, 4.4)), (), (83, 16, 217.5, 40), (250.5, 16.5, 284, 46)),
    "Disabled Veteran": (None, (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73.5, 225.5, 138, 9.5),), (), (82, 15, 219.5, 39.5), None, (8, 150.7, 49.8)),
    "Disabled Veteran - Air Medal":
        (("air_medal", 27.5, 46.3, 1.037), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 226.5, 138.5, 9), ("AIR MEDAL", INK, 112, 170, 128.5, 6.5)), ()),
    "Disabled Veteran - Navy":
        (("navy", 28.9, 81.2, 0.485), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73.5, 226.5, 138.5, 9.5), ("U.S. NAVY", INK, 118, 180.5, 128.5, 7.5)), (), (82, 15, 220, 40)),
    "Disabled Veteran - Surviving Spouse":
        (None, (("SURVIVING SPOUSE DISABLED VETERAN", RED, 74, 225, 136, 9.5),), (), (82.5, 16.5, 218.5, 41), (252.5, 17, 285.5, 46), (8, 150.7, 49.8)),
    "Disabled Veteran - U.S. Air Force":
        (("usafa", 27.7, 82.5, 0.361), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 226, 138.5, 9.5), ("U.S. AIR FORCE ACADEMY", INK, 68, 229.5, 128.5, 7.5)), ()),
    "Disabled Veteran - U.S. Air Force Academy":
        (("usafa", 27.5, 82.2, 0.369), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 226, 138.5, 9.5), ("U.S. AIR FORCE ACADEMY", INK, 68, 230, 128.5, 7.5)), ()),
    "Disabled Veteran - U.S. Army":
        (("army_star", 28.6, 82.2, 0.643), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 227.5, 138.5, 9), ("U.S. ARMY", INK, 118.5, 183, 128.5, 7.5)), (), None, ()),
    "Disabled Veteran - U.S. Army Ranger":
        (("ranger_tab", 31.2, 88.5, 0.568), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 74.5, 224, 138, 9.5), ("U.S. ARMY RANGER", INK, 101.5, 197, 127.5, 6.5)), (), (82.5, 15, 217.5, 39.5), (249, 15.5, 282.5, 46)),
    "Disabled Veteran - U.S. Coast Guard":
        (("coast", 27.7, 82.6, 0.525), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 226.5, 138.5, 9), ("U.S. COAST GUARD", INK, 90.5, 209.5, 128.5, 7.5)), ()),
    "Disabled Veteran - U.S. Coast Guard Academy":
        (("uscga", 26.8, 80.5, 0.412), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("U.S. COAST GUARD ACADEMY", INK, 56.5, 242.5, 128.5, 7.5)), (("USCGA", BLUE, 10.7, 43, 60.3, 6),)),
    "Disabled Veteran - U.S. Marine Corps":
        (("marine", 28.6, 80.2, 0.485), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73.5, 226, 137, 9), ("U.S. MARINE CORPS", INK, 87.5, 211.5, 127, 7.5)), ()),
    "Disabled Veteran - U.S. Merchant Marine Academy":
        (("usmma", 27, 80.7, 0.416), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("KINGS POINT", INK, 115, 182, 128.5, 6)), (("USMMA", BLUE, 11.3, 42.3, 61, 5.7),)),
    "Disabled Veteran - U.S. Military Academy":
        (("usma", 25.6, 81.3, 0.458), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226, 138.5, 9), ("WEST POINT", INK, 110, 188.5, 128.5, 7.5)), (("USMA", BLUE, 11.7, 41.7, 62.3, 6.6),)),
    "Disabled Veteran - U.S. Naval Academy":
        (("usna", 26.8, 81.5, 0.557), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("U.S. NAVAL ACADEMY", INK, 81, 217, 128.5, 7.5)), (("USNA", INK, 11, 42.3, 54, 7.3),)),
    "Disabled Veteran 75th Army Ranger Regiment":
        (("ranger_shield", 28.5, 85.7, 0.538), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 225, 139, 9.5), ("75TH ARMY RANGER REGIMENT", INK, 69.5, 229, 128.5, 6.5)), (), (81.5, 14, 218.5, 39), (251, 15, 284.5, 45.5)),
    "Disabled Veteran with Air Medal with Valor":
        (("air_medal+v", 25.8, 45.6, 1.043), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("AIR MEDAL WITH VALOR", INK, 85.5, 212.5, 128, 6.5)), ()),
    "Disabled Veteran with Airman's Medal":
        (("airmans", 25.8, 47, 1.023), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("AIRMAN’S MEDAL", INK, 111, 188, 128.5, 6.5)), ()),
    "Disabled Veteran with Armed Forces Expeditionary Medal":
        (("armed_exp", 26.1, 45.7, 1.105), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 140, 9.5), ("ARMED FORCES EXPEDITIONARY MEDAL", INK, 73, 226, 128.5, 6)), ()),
    "Disabled Veteran with Armed Forces Service Medal":
        (("armed_service", 26.5, 45.4, 1.15), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 140, 9.5), ("ARMED FORCES SERVICE MEDAL", INK, 86, 209.5, 128.5, 6)), ()),
    "Disabled Veteran with Army of Occupation Medal":
        (("occupation", 26.8, 52.4, 1.098), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 139, 9.5), ("ARMY OF OCCUPATION MEDAL", INK, 69, 229.5, 128.5, 6.5)), ()),
    "Disabled Veteran with Bronze Star Medal":
        (("bronze_star", 26.5, 45.4, 1.066), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("BRONZE STAR MEDAL", INK, 92.5, 206, 128.5, 6.5)), ()),
    "Disabled Veteran with Bronze Star Medal with Valor":
        (("bronze_star+v", 26.3, 45.4, 1.066), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226, 138.5, 9), ("BRONZE STAR MEDAL WITH VALOR", INK, 64.5, 235, 128.5, 6)), ()),
    "Disabled Veteran with China Service Medal":
        (("china", 26.1, 51.7, 1.127), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226, 139, 9.5), ("CHINA SERVICE MEDAL", INK, 86.5, 213.5, 127.5, 6)), ()),
    "Disabled Veteran with Coast Guard Medal":
        (("coast_guard", 26.7, 45.3, 1.04), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("COAST GUARD MEDAL", INK, 100.5, 197.5, 128, 6.5)), ()),
    "Disabled Veteran with Combat Action Badge":
        (("cab", 27.3, 77, 0.548), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("COMBAT ACTION BADGE", INK, 96, 204, 128, 6.5)), ()),
    "Disabled Veteran with Combat Action Medal":
        (("combat_af", 25.5, 46, 0.989), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("COMBAT ACTION MEDAL", INK, 96.5, 204, 128, 6.5)), (("AIR FORCE", RED, 12.7, 40.7, 109, 3.7),)),
    "Disabled Veteran with Combat Action Ribbon, Coast Guard":
        (("car_cg", 27.6, 68.7, 0.537), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("COMBAT ACTION RIBBON", INK, 94, 206, 128, 6.5)), (("US COAST GUARD", INK, 10.3, 44, 82, 3),)),
    "Disabled Veteran with Combat Action Ribbon, Navy and Marine Corps":
        (("car_navy", 30, 68.3, 0.516), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 74, 226, 138.5, 9.5), ("COMBAT ACTION RIBBON", INK, 96, 206.5, 128, 6.5)), (("US NAVY", INK, 22, 36.7, 81.7, 2.7), ("AND MARINE CORPS", INK, 13.3, 46, 85, 2.7)), (82.5, 14, 219.5, 39), (253.5, 15, 287, 45.5)),
    "Disabled Veteran with Combat Infantryman Badge":
        (("cib", 27.3, 79.5, 0.515), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("COMBAT INFANTRYMAN BADGE", INK, 81, 220, 128, 6.5)), ()),
    "Disabled Veteran with Combat Medical Badge":
        (("combat_medical", 27.5, 76.8, 0.549), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("COMBAT MEDICAL BADGE", INK, 91, 205, 128, 6.5)), ()),
    "Disabled Veteran with Commendation Medal with Valor Joint Services":
        (("joint_commend", 26.8, 45.4, 1.179), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226, 140, 9), ("JOINT SERVICE COMMENDATION MEDAL", INK, 72.5, 225, 128, 6)), ()),
    "Disabled Veteran with Commendation Medal with Valor, Air Force":
        (("af_commend+v", 26.4, 45.4, 1.19), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 140, 9.5), ("AIR FORCE COMMENDATION MEDAL WITH VALOR", INK, 58.5, 244, 128.5, 6)), ()),
    "Disabled Veteran with Commendation Medal with Valor, Army":
        (("army_commend+v", 26.3, 45.7, 1.202), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 139.5, 9), ("ARMY COMMENDATION MEDAL WITH VALOR", INK, 66, 232.5, 128, 6)), ()),
    "Disabled Veteran with Commendation Medal with Valor, Coast Guard":
        (("cg_commend+v", 26.3, 45.4, 1.202), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226, 140.5, 10), ("COAST GUARD COMMENDATION MEDAL WITH VALOR", INK, 62, 237, 128.5, 5)), ()),
    "Disabled Veteran with Commendation Medal with Valor, Navy and Marine Corps":
        (("navy_commend+v", 27, 45.4, 1.202), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 226.5, 140.5, 9.5), ("NAVY AND MARINE CORPS COMMENDATION MEDAL WITH VALOR", INK, 47.5, 252.5, 128.5, 5)), ()),
    "Disabled Veteran with Defense Superior Service Medal":
        (("defense_ssm", 26.2, 45.3, 0.935), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("DEFENSE SUPERIOR SERVICE MEDAL", INK, 65.5, 232, 128, 6.5)), ()),
    "Disabled Veteran with Desert Storm National Defense Service Medal":
        (("national_defense", 29.3, 45, 1.046), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 74, 225, 138.5, 9.5), ("DESERT SHIELD/STORM/PROVIDE COMFORT NATIONAL DEFENSE SERVICE MEDAL", INK, 67, 235, 128, 3)), (), (82, 14, 219, 39), (253, 14.5, 286.5, 45.5)),
    "Disabled Veteran with Desert Storm Southwest Asia Service Medal":
        (("sw_asia", 27.5, 45.4, 1.092), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 138.5, 9), ("DESERT SHIELD/STORM/PROVIDE COMFORT SOUTHWEST ASIA SERVICE MEDAL", INK, 67.5, 231, 127, 3)), ()),
    "Disabled Veteran with Distinguised Flying Cross Medal":
        (("dfc", 27.1, 45, 1.005), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 138.5, 9), ("DISTINGUISHED FLYING CROSS MEDAL", INK, 78.5, 220.5, 127.5, 5)), ()),
    "Disabled Veteran with Distinguished Flying Cross Medal with Valor":
        (("dfc", 28.7, 44.6, 1.012), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73.5, 225, 138.5, 9.5), ("DISTINGUISHED FLYING CROSS MEDAL", INK, 79, 218.5, 127.5, 5)), (), (81.5, 14.5, 218.5, 39), (252.5, 14.5, 286, 45.5)),
    "Disabled Veteran with Distinguished Service Medal, Air Force":
        (("af_dsm", 27, 45.3, 0.979), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226, 138.5, 9), ("DISTINGUISHED SERVICE MEDAL", INK, 75.5, 222, 128, 6.5)), ()),
    "Disabled Veteran with Distinguished Service Medal, Army":
        (("army_dsm", 27.4, 45, 0.967), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 139, 9.5), ("DISTINGUISHED SERVICE MEDAL", INK, 76, 222.5, 128, 6.5)), ()),
    "Disabled Veteran with Distinguished Service Medal, Coast Guard":
        (("cg_dsm", 27.9, 45.3, 1.058), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 227, 139, 9.5), ("DISTINGUISHED SERVICE MEDAL", INK, 76.5, 223, 128, 6.5)), ()),
    "Disabled Veteran with Distinguished Service Medal, Department of Defense":
        (("defense_dsm", 26.5, 45, 0.967), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("DISTINGUISHED SERVICE MEDAL", INK, 76, 222, 128, 6.5)), ()),
    "Disabled Veteran with Distinguished Service Medal, Department of Homeland Security":
        (("homeland", 27.5, 45.3, 0.967), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 138.5, 9), ("DISTINGUISHED SERVICE MEDAL", INK, 76.5, 222.5, 128, 6.5)), ()),
    "Disabled Veteran with Distinguished Service Medal, Department of Transportation":
        (("dot", 27.4, 46, 0.994), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 138.5, 9), ("DISTINGUISHED SERVICE MEDAL", INK, 76.5, 222.5, 128, 6.5)), ()),
    "Disabled Veteran with Distinguished Service Medal, Navy":
        (("navy_dsm", 27.5, 45.6, 0.967), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 226.5, 138.5, 9), ("DISTINGUISHED SERVICE MEDAL", INK, 76, 222.5, 128, 6.5)), ()),
    "Disabled Veteran with Global War on Terrorism Expeditionary Medal":
        (("gwot_exp", 26.5, 45.3, 1.058), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 227, 140, 9.5), ("GLOBAL WAR ON TERRORISM EXPEDITIONARY MEDAL", INK, 48.5, 253.5, 128.5, 6)), ()),
    "Disabled Veteran with Global War on Terrorism Service Medal":
        (("gwot_service", 26.9, 45.7, 1.099), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 140, 9.5), ("GLOBAL WAR ON TERRORISM SERVICE MEDAL", INK, 62, 237.5, 128.5, 6)), ()),
    "Disabled Veteran with Inherent Resolve Campaign Medal":
        (("inherent", 26.3, 45.4, 1.115), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 227, 140, 9.5), ("INHERENT RESOLVE CAMPAIGN MEDAL", INK, 75.5, 223.5, 128.5, 6)), ()),
    "Disabled Veteran with Korean Defense Service Medal":
        (("korea_defense", 27, 45.6, 1.023), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 138.5, 9), ("KOREAN DEFENSE SERVICE MEDAL", INK, 72, 228.5, 128, 6.5)), ()),
    "Disabled Veteran with Korean Service Medal":
        (("korea_service", 27.1, 45.6, 1.035), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("KOREAN SERVICE MEDAL", INK, 93.5, 205.5, 128, 6.5)), ()),
    "Disabled Veteran with Korean War National Defense Service Medal":
        (("national_defense", 27, 46.3, 1.006), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("KOREA VETERAN NATIONAL DEFENSE SERVICE MEDAL", INK, 64.5, 233, 127.5, 4.5)), ()),
    "Disabled Veteran with Kosovo Campaign Medal":
        (("kosovo", 26.8, 45.4, 1.174), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 227, 140, 9.5), ("KOSOVO CAMPAIGN MEDAL", INK, 96.5, 199.5, 128.5, 6)), ()),
    "Disabled Veteran with Legion of Merit Medal":
        (("legion_of_merit", 26.8, 45.6, 0.903), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 139, 9.5), ("LEGION OF MERIT MEDAL", INK, 90.5, 209.5, 127.5, 5.5)), ()),
    "Disabled Veteran with Legion of Valor - Air Force Cross Medal":
        (("af_wings", 26.8, 82, 0.485), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 226.5, 139, 9.5),), ()),
    "Disabled Veteran with Legion of Valor - Army Distinguished Service Cross":
        (("army_dsm", 29.9, 45, 0.963), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 74, 225.5, 138.5, 9.5), ("DISTINGUISHED SERVICE MEDAL", INK, 77.5, 221, 128, 6.5)), (), (82, 14, 219, 39), (253, 14.5, 286.5, 45.5)),
    "Disabled Veteran with Legion of Valor - Navy Cross Medal":
        (("navy_cross", 27.1, 45.3, 0.936), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 226.5, 138.5, 9), ("LEGION OF VALOR - NAVY CROSS", INK, 76, 223, 128, 6.5)), ()),
    "Disabled Veteran with Marine Corps Expeditionary Medal":
        (("mc_exp", 26.1, 45.7, 1.122), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 227, 140, 9.5), ("MARINE CORPS EXPEDITIONARY MEDAL", INK, 73.5, 225, 128.5, 6)), ()),
    "Disabled Veteran with Master Army Aviator Badge":
        (("aviator", 28, 84.6, 0.501), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73.5, 226.5, 139, 9.5), ("MASTER ARMY AVIATOR", INK, 91.5, 212.5, 127.5, 6)), (), (82, 15, 220.5, 40)),
    "Disabled Veteran with Medal of Honor - Air Force":
        (("moh_air", 27.5, 48.4, 1.033), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 227, 138.5, 9), ("MEDAL OF HONOR", INK, 105, 195.5, 128.5, 7)), (("AIR FORCE", BLUE, 13.3, 44, 107.3, 4),)),
    "Disabled Veteran with Medal of Honor - Army":
        (("moh_army", 27.1, 48.8, 1.058), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 138.5, 9), ("MEDAL OF HONOR", INK, 103, 193.5, 127.5, 6.5)), (("ARMY", BLUE, 18, 37, 107.3, 4.3),)),
    "Disabled Veteran with Medal of Honor - Navy":
        (("moh_navy", 27.7, 47.1, 1.026), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 226.5, 138.5, 9), ("MEDAL OF HONOR", INK, 104, 194.5, 128, 6.5)), (("NAVY", BLUE, 18, 37.3, 105.7, 4.7),)),
    "Disabled Veteran with Merchant Marine Expeditionary Medal":
        (("mm_exp", 26.1, 45.4, 1.261), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 227, 140, 9.5), ("MERCHANT MARINE EXPEDITIONARY MEDAL", INK, 65, 234, 128.5, 6)), ()),
    "Disabled Veteran with Meritorious Service Medal":
        (("msm", 26.7, 45.3, 1.053), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("MERITORIOUS SERVICE MEDAL", INK, 80, 218, 128, 6.5)), ()),
    "Disabled Veteran with Military Outstanding Volunteer Service Medal":
        (("volunteer", 26.3, 45.7, 1.11), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 140, 9.5), ("MILITARY OUTSTANDING VOLUNTEER SERVICE MEDAL", INK, 46, 254, 128.5, 6)), ()),
    "Disabled Veteran with Navy and Marine Corps Medal":
        (("navy_marine", 27.2, 46, 1.028), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("NAVY AND MARINE CORPS MEDAL", INK, 73.5, 224.5, 128, 6.5)), ()),
    "Disabled Veteran with Navy Expeditionary Medal":
        (("navy_exp", 26.3, 45.7, 1.099), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 227, 140, 9.5), ("NAVY EXPEDITIONARY MEDAL", INK, 90.5, 204.5, 128.5, 6)), ()),
    "Disabled Veteran with Nuclear Deterrence Operations Service Medal":
        (("nuclear", 26.8, 51.7, 1.122), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226, 139, 9.5), ("NUCLEAR DETERRENCE OPERATIONS SERVICE MEDAL", INK, 49.5, 248.5, 128.5, 4.5)), ()),
    "Disabled Veteran with Operation Enduring Freedom Medal":
        (("afghanistan", 27, 45.6, 1.03), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("ENDURING FREEDOM AFGHANISTAN", INK, 69.5, 230.5, 128, 6.5)), (("AFGHANISTAN", RED, 12, 42.3, 109.3, 3.3), ("CAMPAIGN", RED, 16.7, 39, 113.3, 3), ("MEDAL", RED, 20.7, 35.3, 117.7, 3.4))),
    "Disabled Veteran with Operation Iraqi Freedom Medal":
        (("iraq", 26.9, 45.3, 1.04), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("OPERATION IRAQI FREEDOM", INK, 85, 211, 128, 6.5)), (("IRAQ", RED, 21, 33.3, 109.7, 3.7), ("CAMPAIGN", RED, 13.7, 40.7, 116.7, 3.7), ("MEDAL", RED, 19.3, 36.7, 123.7, 3.7))),
    "Disabled Veteran with Prisoner of War Medal":
        (("pow", 26.9, 45.3, 1.04), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 139, 9.5), ("PRISONER OF WAR MEDAL", INK, 91, 207.5, 128, 6.5)), ()),
    "Disabled Veteran with Purple Heart Medal":
        (("purple_heart", 27.3, 45, 0.957), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 226.5, 138.5, 9), ("PURPLE HEART MEDAL", INK, 85.5, 215.5, 128.5, 7)), ()),
    "Disabled Veteran with Silver Star Medal":
        (("silver_star", 27.7, 45.6, 1.007), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 138.5, 9), ("SILVER STAR MEDAL", INK, 93.5, 205.5, 128, 6.5)), ()),
    "Disabled Veteran with Soldier's Medal":
        (("soldiers", 27.2, 45.7, 1.079), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 138.5, 9), ("SOLDIER’S MEDAL", INK, 109, 188.5, 128.5, 6.5)), ()),
    "Disabled Veteran with Vietnam Service Medal":
        (("vietnam", 27.4, 45.3, 1.04), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 226.5, 138.5, 9), ("VIETNAM SERVICE MEDAL", INK, 92.5, 208, 128, 6.5)), ()),
    "Disabled Veteran with Vietnam War National Defense Service Medal":
        (("national_defense", 27, 45.6, 1.023), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72, 226.5, 138.5, 9), ("VIETNAM VETERAN NATIONAL DEFENSE SERVICE MEDAL", INK, 61, 237, 127, 4.5)), ()),
    "Disabled Veteran wth Meritorious Service Medal, Defense":
        (("defense_msm", 27.1, 46, 1.016), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 72.5, 227, 138.5, 9), ("DEFENSE MERITORIOUS SERVICE MEDAL", INK, 76.5, 223.5, 128, 5)), ()),
    "Disabled Veteran, 11th Armored Cavalry Regiment":
        (("cavalry_shield", 27.6, 75.3, 0.552), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 227.5, 140.5, 9.5), ("11TH ARMORED CAVALRY REGIMENT", INK, 68.5, 231, 129, 7)), (), None, (255.5, 14.5, 290, 45.5)),
    "Distinguished Flying Cross Medal": (("dfc", 43.8, 27.2, 1.509), (("DISTINGUISHED FLYING CROSS", RED, 76, 223.5, 136.5, 9.5),), ()),
    "Distinguished Flying Cross Medal with Valor":
        (("dfc+v", 47, 29.8, 1.463), (("DISTINGUISHED FLYING CROSS MEDAL WITH VALOR", RED, 73.5, 226, 135.5, 6),), (), (83, 17.5, 218, 41.5), (251, 18, 285, 46)),
    "Distinguished Service Medal - Air Force": (("af_dsm", 38.3, 27.2, 1.529), (("DISTINGUISHED SERVICE MEDAL", RED, 74, 225, 136.5, 9.5),), ()),
    "Distinguished Service Medal - Army": (("army_dsm", 36.7, 27.2, 1.561), (("DISTINGUISHED SERVICE MEDAL", RED, 74, 225, 136.5, 9.5),), ()),
    "Distinguished Service Medal - Coast Guard": (("cg_dsm", 38.5, 26.9, 1.689), (("DISTINGUISHED SERVICE MEDAL", RED, 74, 225, 136.5, 9.5),), ()),
    "Distinguished Service Medal - Department of Defense": (("defense_dsm", 37.3, 27.2, 1.54), (("DISTINGUISHED SERVICE MEDAL", RED, 73.5, 224.5, 136.5, 9.5),), ()),
    "Distinguished Service Medal - Department of Homeland Security": (("homeland", 38.7, 27.2, 1.54), (("DISTINGUISHED SERVICE MEDAL", RED, 73.5, 224.5, 136.5, 9.5),), ()),
    "Distinguished Service Medal - Department of Transportation":
        (("dot", 40.9, 27.2, 1.636), (("DISTINGUISHED SERVICE MEDAL", RED, 75.5, 223.5, 136.5, 9.5),), (), (82, 14, 219, 39), (253, 14.5, 286.5, 45.5)),
    "Distinguished Service Medal - Navy": (("navy_dsm", 38.4, 27.2, 1.607), (("DISTINGUISHED SERVICE MEDAL", RED, 74, 225, 136.5, 9.5),), ()),
    "DV - Borinqueneers Congressional Gold Medal":
        (("borinqueneer", 29.2, 74.5, 0.596), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 74, 225.5, 138.5, 9.5), ("BORINQUENEERS CONGRESSIONAL GOLD MEDAL", INK, 76.5, 221.5, 128, 4.5)), (), (82, 14, 219, 39), (253, 14.5, 286.5, 45.5)),
    "DV - Navy Submarine Services Enlisted":
        (("dolphins_silver", 28.3, 80.9, 0.543), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 224.5, 140, 9.5), ("U.S. NAVY SUBMARINE SERVICE", INK, 78.5, 219, 129, 7)), (), (81.5, 14.5, 218.5, 39), (252.5, 14.5, 286, 45.5)),
    "DV - Navy Submarine Services Officer":
        (("dolphins_gold", 28.8, 80.7, 0.538), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 74, 225.5, 140, 9.5), ("U.S. NAVY SUBMARINE SERVICE", INK, 79, 219.5, 129, 7)), (), (82, 14, 219, 39), (253, 14.5, 286.5, 45.5)),
    "DV - Presidential Service Badge":
        (("presidential", 28.5, 75.2, 0.665), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73.5, 225, 138.5, 9.5), ("PRESIDENTIAL SERVICE BADGE", INK, 102, 195.5, 128, 4.5)), (), (81.5, 14.5, 218.5, 39), (252.5, 14.5, 286, 45.5)),
    "DV Army Special Forces":
        (("special_forces", 28.3, 77.1, 0.533), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 225, 138, 9.5), ("ARMY SPECIAL FORCES", INK, 97.5, 200, 127, 7)), (), (81.5, 12, 218.5, 37), (252.5, 12.5, 286, 43.5)),
    "DV Federal Humanitarian Service Medal":
        (("humanitarian", 29.4, 46.1, 1.202), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 74, 225.5, 139, 9.5), ("HUMANITARIAN SERVICE MEDAL", INK, 68.5, 231, 128.5, 6.5)), (), (82.5, 14, 219.5, 39), (251.5, 14.5, 285, 45.5)),
    "DV Lone Star Distinguished Service Medal":
        (("lone_star_dsm", 27.3, 80.3, 0.646), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 225, 139, 9.5), ("LONE STAR DISTINGUISHED SERVICE MEDAL", INK, 36.5, 255.5, 128.5, 6.5)), (), (81.5, 14, 218.5, 39), (251, 15, 284.5, 45.5)),
    "DV Operation Freedoms Sentinel":
        (None, (("DISABLED VETERAN U.S. ARMED FORCES", RED, 74, 225.5, 139, 9.5), ("FREEDOM’S SENTINEL", INK, 92.5, 207.5, 128.5, 7)), (), (82.5, 14, 219.5, 39), (251.5, 14.5, 285, 45.5)),
    "DV Texas Homeland Defense Service Medal":
        (("tx_homeland", 28.6, 46, 1.023), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73.5, 225, 138.5, 9.5), ("TEXAS HOMELAND DEFENSE SERVICE MEDAL", INK, 36.5, 256, 128, 6.5)), (), None, (251, 14.5, 285, 45)),
    "DV Texas Humanitarian Service Medal":
        (("tx_humanitarian", 28.3, 82, 0.515), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 225, 139, 9.5), ("TEXAS HUMANITARIAN SERVICE MEDAL", INK, 49.5, 248, 128.5, 6.5)), (), (81.5, 14, 218.5, 39), (251, 15, 284.5, 45.5)),
    "DV Texas Medal of Merit":
        (("tx_merit", 28.6, 45.6, 1.018), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 225, 138.5, 9.5), ("TEXAS MEDAL OF MERIT", INK, 88.5, 210, 128, 6.5)), (), (81.5, 13.5, 218.5, 39), (250.5, 14.5, 284.5, 45)),
    "DV Texas Outstanding Service Medal":
        (("tx_outstanding", 28.9, 46, 1.016), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 225, 139, 9.5), ("TEXAS OUTSTANDING SERVICE MEDAL", INK, 52, 246, 128.5, 6.5)), (), (81.5, 14, 218.5, 39), (251, 15, 284.5, 45.5)),
    "DV Texas Superior Service Medal":
        (("superior", 26.3, 81.5, 0.671), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 225, 139, 9.5), ("TEXAS SUPERIOR SERVICE MEDAL", INK, 63, 235, 128.5, 6.5)), (), (81.5, 14, 218.5, 39), (251, 15, 284.5, 45.5)),
    "DV U.S Paratrooper":
        (("jump", 29, 79.8, 0.371), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73.5, 225, 139, 9.5), ("U.S. PARATROOPER", INK, 99.5, 200, 128.5, 7)), (), None, (251, 14.5, 284.5, 45.5)),
    "DV U.S Paratrooper Master":
        (("jump_master", 28.9, 80.1, 0.377), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73.5, 225, 139, 9.5), ("U.S. PARATROOPER", INK, 99.5, 200, 128.5, 7)), (("MASTER", INK, 19.7, 38.3, 97.7, 3), ("PARACHUTIST", INK, 13, 44.7, 102.3, 3), ("BADGE", INK, 22, 37.3, 107, 3.3)), None, (251, 14.5, 284.5, 45.5)),
    "DV U.S Paratrooper Senior":
        (("jump_senior", 29, 79.8, 0.381), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 225, 139, 9.5), ("U.S. PARATROOPER", INK, 99, 199.5, 128.5, 7)), (("SENIOR", INK, 20.3, 37.3, 96, 3), ("PARACHUTIST", INK, 13, 44.7, 100.7, 3.4), ("BADGE", INK, 21.3, 37.3, 105.3, 3.3)), (81.5, 14, 218.5, 39), (251, 15, 284.5, 45.5)),
    "DV U.S. Space Force":
        (("space", 28.8, 90.1, 0.664), (("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 225, 139.5, 9.5), ("U.S. SPACE FORCE", INK, 96.5, 199.5, 128.5, 7)), (), (81.5, 14, 218.5, 39), (251, 15, 284.5, 45.5)),
    "Federal Humanitarian Service Medal":
        (("humanitarian", 49.9, 27.5, 1.6), (("HUMANITARIAN SERVICE MEDAL", RED, 71.5, 227, 138, 5.5),), (), (81.5, 14, 218.5, 39), (251, 13.5, 285, 44.5)),
    "Global War on Terrorism Expeditionary Medal":
        (("gwot_exp", 42.5, 29.2, 1.422), (("GLOBAL WAR ON TERRORISM EXPEDITIONARY MEDAL", RED, 71, 226.5, 132.5, 4.5),), (), (83, 16, 217.5, 40), (251, 16.5, 283, 46)),
    "Global War on Terrorism Service Medal":
        (("gwot_service", 44.5, 30.5, 1.422), (("GLOBAL WAR ON TERRORISM SERVICE MEDAL", RED, 73, 226, 134, 5),), (), (84.5, 17.5, 217.5, 41), (250.5, 18, 283, 46)),
    "Honorably Discharged U.S. Air Force": (("af_wings", 42.1, 76, 0.948), (), (("HONORABLY", RED, 19.3, 64.3, 115, 5), ("DISCHARGED", RED, 18.3, 65.3, 122, 5))),
    "Honorably Discharged U.S. Army":
        (("army_star", 43.9, 83.2, 0.996), (("U.S. ARMY HONORABLY DISCHARGED", RED, 72.5, 226.5, 135, 4.5),), (), (82, 16, 218.5, 40), (252, 16, 286, 46)),
    "Honorably Discharged U.S. Coast Guard":
        (("coast", 43.4, 76.8, 0.972), (("U.S. COAST GUARD", RED, 71, 226.6, 137.4, 9),), (("HONORABLY", RED, 21.7, 65.7, 115.7, 5), ("DISCHARGED", RED, 20.3, 66.7, 122.3, 5)), (81.5, 16.5, 218.5, 41), (253, 16.5, 286.5, 46)),
    "Honorably Discharged U.S. Marine Corps":
        (("marine", 44.4, 75.2, 0.946), (("U.S. MARINE CORPS", RED, 74, 228, 137, 9),), (("HONORABLY", RED, 22.7, 66.7, 115, 5), ("DISCHARGED", RED, 21.7, 68, 122, 5)), (82.5, 14.5, 219.5, 39), (253.5, 14.5, 287, 45.5)),
    "Honorably Discharged U.S. Navy":
        (("navy", 43.6, 75.3, 0.931), (("U.S. NAVY", RED, 108, 190, 137, 9),), (("HONORABLY", RED, 21.7, 65.7, 115, 5), ("DISCHARGED", RED, 20.7, 67, 122, 5.3)), (81.5, 14, 218.5, 39), (252.5, 14.5, 286, 45.5)),
    "Inherent Resolve Campaign Medal":
        (("inherent", 42, 29.5, 1.469), (("INHERENT RESOLVE CAMPAIGN MEDAL", RED, 71.5, 227, 134.5, 6),), (), (83, 16.5, 218, 40.5), (251.5, 17, 285, 46)),
    "Korean Defense Service Medal":
        (("korea_defense", 45.7, 27.9, 1.746), (("KOREA VETERAN", RED, 74, 224, 138, 10), ("KOREAN DEFENSE SERVICE MEDAL", INK, 80, 215, 127, 4.4)), ()),
    "Korean Service Medal":
        (("korea_service", 41.4, 30.3, 1.682), (("KOREA WAR VETERAN", RED, 72.5, 226.5, 136.5, 8), ("KOREAN SERVICE MEDAL", INK, 92, 204, 127, 5)), (), (82.5, 17, 218, 41), ()),
    "Korean War National Defense Service Medal":
        (("national_defense", 39.9, 27.9, 1.706), (("KOREA ERA VETERAN", RED, 73.5, 226, 138, 8.5), ("NATIONAL DEFENSE SERVICE MEDAL", INK, 79, 220, 127, 4.4)), (), (81.5, 14, 218.5, 39), (252.5, 14.5, 286, 45.5)),
    "Kosovo Campaign Medal": (("kosovo", 38.5, 27.8, 1.538), (("KOSOVO CAMPAIGN MEDAL", RED, 85, 213.5, 136.5, 7.5),), ()),
    "Legion of Merit Medal": (("legion_of_merit", 40.9, 27.5, 1.459), (("LEGION OF MERIT", RED, 77, 223, 136.5, 9.5),), ()),
    "Lone Star Distinguished Service Medal":
        (("lone_star_dsm", 44.7, 77.7, 1.074), (("LONE STAR DISTINGUISHED SERVICE MEDAL", RED, 72, 226, 138, 4),), (), (81.5, 14, 218.5, 39), (251, 13.5, 285, 44.5)),
    "Marine Corps Expeditionary Medal":
        (("mc_exp", 42.3, 29.5, 1.469), (("MARINE CORPS EXPEDITIONARY MEDAL", RED, 72.5, 225.5, 135, 6),), (), (83, 16.5, 219, 40.5), (252.5, 17, 286, 46)),
    "Marine Corps League": (("mc_league", 41.4, 77.3, 0.977), (("MARINE CORPS LEAGUE", RED, 76.5, 222, 136.5, 9.5),), (), (81.5, 14.5, 218.5, 39), ()),
    "Master Army Aviator": (("aviator", 44.2, 78.7, 1.005), (("MASTER ARMY AVIATOR", RED, 72.5, 226.5, 137, 7.5),), (), (81.5, 14.5, 218.5, 39), (252, 15, 286, 45)),
    "Merchant Marine Expeditionary Medal": (("mm_exp", 39.6, 27.8, 1.647), (("MERCHANT MARINE EXPEDITIONARY MEDAL", RED, 72, 226.5, 135.5, 5),), (), None, (256, 14, 290, 45)),
    "Meritorious Service Medal": (("msm", 42.7, 30.6, 1.679), (("MERITORIOUS SERVICE MEDAL", RED, 72.5, 224, 133.5, 6),), (), (83.5, 20.5, 215, 44), (247.5, 21, 280.5, 46)),
    "Meritorious Service Medal - Defense":
        (("defense_msm", 44.5, 28.3, 1.739), (("DEFENSE MERITORIOUS SERVICE MEDAL", RED, 72, 225.5, 132, 4.5),), (), None, (253, 15.5, 287.5, 46)),
    "Military Outstanding Volunteer Service Medal":
        (("volunteer", 42.4, 28.8, 1.457), (("MILITARY OUTSTANDING VOLUNTEER SERVICE MEDAL", RED, 73.5, 224.5, 134, 4),), (), (83, 16, 219, 40.5), (252.5, 16.5, 286, 46)),
    "Navy & Marine Corps Achievement Medal":
        (("navy_achieve", 46.5, 30.5, 1.488), (("NAVY AND MARINE CORPS ACHIEVEMENT MEDAL", RED, 73.5, 223.5, 134.5, 3),), (), (83, 15, 218.5, 40), (249.5, 14.5, 283, 44.5)),
    "Navy and Marine Corps Medal": (("navy_marine", 38.7, 27.2, 1.607), (("NAVY AND MARINE CORPS MEDAL", RED, 76, 221, 134, 6.5),), ()),
    "Navy Cross Medal": (("navy_cross", 37, 27.5, 1.484), (("NAVY CROSS", RED, 85, 214.5, 136.5, 9.5), ("LEGION OF VALOR", INK, 105, 195, 125.5, 5.5)), ()),
    "Navy Expeditionary Medal": (("navy_exp", 38.4, 27.8, 1.481), (("NAVY EXPEDITIONARY MEDAL", RED, 82.5, 215.5, 136.5, 6.5),), ()),
    "Navy Submarine Services Enlisted":
        (("dolphins_silver", 41, 81, 0.98), (("U.S. NAVY SUBMARINE SERVICE", RED, 81, 216, 136.5, 7),), (), (81.5, 14.5, 218.5, 39), (252.5, 14.5, 286, 45.5)),
    "Navy Submarine Services Officer":
        (("dolphins_gold", 40.5, 81, 0.964), (("U.S. NAVY SUBMARINE SERVICE", RED, 81, 216, 136.5, 7),), (), (81.5, 14.5, 218.5, 39), (252.5, 14.5, 286, 45.5)),
    "Operation Enduring Afghanistan Medal":
        (("afghanistan", 38.4, 25.8, 1.654), (("ENDURING FREEDOM AFGHANISTAN", RED, 74, 226, 137, 9.5),), (("AFGHANISTAN CAMPAIGN", RED, 11, 67.5, 125.7, 3.2), ("MEDAL", RED, 31, 45.5, 130, 3.2))),
    "Operation Enduring Freedom": (None, (("ENDURING FREEDOM", RED, 72, 227, 137, 10),), (), None, None, (8, 150.7, 49.8)),
    "Operation Freedom's Sentinel": (None, (("FREEDOM’S SENTINEL", RED, 81.5, 216.5, 138, 7),), (), (81.5, 14, 218.5, 39), (251, 13.5, 285, 44.5)),
    "Operation Iraqi Freedom Medal":
        (("iraq", 37.3, 23.6, 1.739), (("OPERATION IRAQI FREEDOM", RED, 72.5, 227, 136, 10),), (("IRAQ CAMPAIGN", RED, 18.5, 61, 128.4, 3.2), ("MEDAL", RED, 32, 47.5, 134, 3.2)), None, (253.5, 13.5, 288.5, 44.5)),
    "Presidential Service Badge":
        (("presidential", 44.3, 75.3, 0.949), (("PRESIDENTIAL SERVICE BADGE", RED, 76, 224, 136.5, 7.5),), (), (83, 14.5, 220, 39), (254, 15, 287, 45.5)),
    "Prisoner of War Medal": (("pow", 38.6, 27.5, 1.514), (("PRISONER OF WAR MEDAL", RED, 74, 223, 136.5, 9),), ()),
    "Purple Heart Recipient Medal": (("purple_heart", 43.3, 27.5, 1.503), (("PURPLE HEART", RED, 98, 202.5, 136.5, 9.5),), ()),
    "Silver Star Medal": (("silver_star", 38.5, 27.8, 1.61), (("SILVER STAR MEDAL", RED, 76.5, 223, 136.5, 9.5),), ()),
    "Soldier's Medal": (("soldiers", 38.7, 27.6, 1.738), (("SOLDIER’S MEDAL", RED, 93.5, 204, 136.5, 10),), ()),
    "Texas Homeland Defense Service Medal":
        (("tx_homeland", 45.6, 29.5, 1.578), (("TEXAS HOMELAND DEFENSE SERVICE MEDAL", RED, 73.5, 225, 138, 3.5),), (), None, (251, 13.5, 285.5, 44)),
    "Texas Humanitarian Service Medal":
        (("tx_humanitarian", 42.5, 82.3, 0.996), (("TEXAS HUMANITARIAN SERVICE MEDAL", RED, 71.5, 228, 138, 4.5),), (), None, (251, 13.5, 285.5, 44)),
    "Texas Medal of Merit": (("tx_merit", 45.5, 26.8, 1.59), (("TEXAS MEDAL OF MERIT", RED, 82.5, 216.5, 137, 6),), (), (81.5, 13.5, 218.5, 38.5), (251.5, 12.5, 284.5, 43.5)),
    "Texas Outstanding Service Medal":
        (("tx_outstanding", 45, 27.2, 1.613), (("TEXAS OUTSTANDING SERVICE MEDAL", RED, 73, 226.5, 138, 5),), (), (82, 14, 219, 39), (252, 13.5, 285.5, 44)),
    "Texas Superior Service Medal":
        (("superior", 43.6, 78.9, 1.065), (("TEXAS SUPERIOR SERVICE MEDAL", RED, 72.5, 226.5, 138, 5),), (), (81.5, 14, 218.5, 39), (251, 13.5, 285, 44.5)),
    "Tomb Guard": (("tomb_guard", 38.8, 74.2, 0.995), (("TOMB GUARD", RED, 112, 187.5, 136.5, 9),), ()),
    "U.S Master Paratrooper":
        (("jump_master", 54.7, 88, 0.537), (("U.S. PARATROOPER", RED, 74, 225, 137, 9.5),), (("MASTER PARACHUTIST BADGE", INK, 24.3, 78.7, 114.3, 3.3),), (81.5, 14, 218.5, 39), (252.5, 14.5, 286, 45.5), (5, 184.4, 51)),
    "U.S Senior Paratrooper":
        (("jump_senior", 51.5, 86.4, 0.609), (("U.S. PARATROOPER", RED, 74, 225, 137, 9.5),), (("SENIOR PARACHUTIST BADGE", INK, 25.3, 78.7, 114.7, 3.4),), (81.5, 14, 218.5, 39), (252.5, 14.5, 286, 45.5), (5, 184.4, 51)),
    "U.S. Air Force": (("af_wings", 42, 76, 0.948), (), ()),
    "U.S. Air Force - Retired": (("af_wings", 42, 76, 0.948), (), (("RETIRED", RED, 18, 65.7, 122.3, 7),)),
    "U.S. Air Force Academy": (("usafa", 42.5, 86.6, 0.704), (("U.S. AIR FORCE ACADEMY", RED, 72, 225.5, 137, 10),), ()),
    "U.S. Army": (("army_star", 40.5, 80.5, 1.015), (("U.S. ARMY", RED, 107.5, 191.5, 137.5, 10),), ()),
    "U.S. Army - Retired": (("army_star", 41.5, 81.5, 1.015), (("U.S. ARMY RETIRED", RED, 75, 224.5, 138, 9),), ()),
    "U.S. Army Ranger": (("ranger_tab", 47.2, 82.7, 1.062), (("U.S. ARMY RANGER", RED, 76.5, 222, 137, 8.5),), (), (83, 15, 218.5, 40), (249.5, 14.5, 283, 44.5)),
    "U.S. Coast Guard": (("coast", 43, 79, 0.979), (("U.S. COAST GUARD", RED, 72.5, 226, 137.5, 10),), ()),
    "U.S. Coast Guard - Retired": (("coast", 42, 75.9, 0.984), (("U.S. COAST GUARD", RED, 72, 230, 136, 9),), (("RETIRED", RED, 18, 65.7, 119, 7),)),
    "U.S. Marine Corps": (("marine", 42, 79, 0.941), (("U.S. MARINE CORPS", RED, 72.5, 225.5, 137, 10),), ()),
    "U.S. Marine Corps - Retired": (("marine", 41.9, 75.2, 0.946), (("U.S. MARINE CORPS", RED, 71, 229, 136, 9),), (("RETIRED", RED, 18, 65.3, 122.3, 7),)),
    "U.S. Military Academy": (("usma", 40.9, 91.2, 0.865), (("WEST POINT", RED, 100.5, 199, 136.5, 9.5),), (("USMA", BLUE, 13, 73.7, 55.7, 15.7),)),
    "U.S. Naval Academy": (("usna", 44, 84.4, 0.92), (("U.S. NAVAL ACADEMY", RED, 72, 226.5, 136.5, 9.5),), (("USNA", INK, 19.7, 68.7, 44, 12.7),)),
    "U.S. Navy": (("navy", 42.1, 79, 0.932), (("U.S. NAVY", RED, 108, 189, 137.5, 10),), ()),
    "U.S. Navy - Retired": (("navy", 42.1, 75.3, 0.931), (("U.S. NAVY", RED, 108, 192.5, 136, 9),), (("RETIRED", RED, 17.7, 65.3, 122.7, 7),)),
    "U.S. Paratrooper": (("jump", 57.5, 83.4, 1), (("U.S. PARATROOPER", RED, 72.5, 226.5, 137, 9.5),), (), None, None, (5, 184.4, 51)),
    "U.S. Space Force": (("space", 48.2, 79.3, 0.991), (("U.S. SPACE FORCE", RED, 71, 224.5, 138, 8.5),), (), (82, 14, 219.5, 39), (251, 13.5, 285, 44.5)),
    "US Coast Guard Academy": (("uscga", 42.3, 85.2, 0.779), (("U.S. COAST GUARD ACADEMY", RED, 73, 226, 137.5, 10),), (("USCGA", BLUE, 13.7, 71.7, 49.3, 11),)),
    "US Merchant Marine Academy": (("usmma", 42.7, 85.3, 0.766), (("KINGS POINT", RED, 96, 201, 136.5, 9.5),), (("USMMA", BLUE, 11.7, 73.3, 49, 10.3),)),
    "Vietnam Service Medal": (("vietnam", 39.4, 27.8, 1.602), (("VIETNAM WAR VETERAN", RED, 72, 226.5, 138, 9.5), ("VIETNAM SERVICE MEDAL", INK, 95, 201.5, 126.5, 6.5)), ()),
    "Vietnam War National Defense Service Medal":
        (("national_defense", 39.6, 27.2, 1.635), (("VIETNAM ERA VETERAN", RED, 74, 225.5, 138, 9.5), ("NATIONAL DEFENSE SERVICE MEDAL", INK, 91, 207, 127.4, 4.6)), ()),
    "WWII Veterans Medal": (("ww2", 37.6, 24.9, 1.776), (("WWII VETERAN", RED, 91.5, 207, 136.5, 9.5),), ()),
}


def outlined(k, x0, x1, base):
    """U.S. AIR FORCE in the service's grey outline letters."""
    for c, w in (("#4d5259", 2.2), ("#c9ced4", .9), ("#a6acb3", None)):
        k.over(line_of("U.S. AIR FORCE", x0, x1, base, 9.4, c, stroke=c if w else None, sw=w))


def lines(k, rows):
    for body, c, x0, x1, base, cap in rows:
        k.over(line_of(body, x0, x1, base - (.9 if c == INK else 0), cap, c))


AF_LINE = {"Disabled Veteran with Legion of Valor - Air Force Cross Medal": (107, 191, 125.5), "Honorably Discharged U.S. Air Force": (91, 208, 136.5),
           "U.S. Air Force": (91, 208, 136.5), "U.S. Air Force - Retired": (91, 208, 136.5)}


def shared(design, mark, rows, caps, header=None, corner=None, number=None):
    @tx(design)
    def paint(k):
        frame(k)
        if mark:
            k.add(g(emblem(mark[0]), *mark[1:]))
        for body, c, x0, x1, base, cap in caps:
            k.add(line_of(body, x0, x1, base, cap, c))
        k.add(head(header or HEAD))
        if corner != ():
            k.add(lone_star(corner or STAR))
        n, cx, y = number or (6, 184.4, 51)
        num(k, n, cx, y)
        lines(k, rows)
        if design in AF_LINE:
            outlined(k, *AF_LINE[design])
    return paint


for _name, _row in PLATES.items():
    shared(_name, *_row)



# ------------------------------------------------------------------ plates with a picture panel or their own layout

def side(k, x1, body):
    """A picture panel down the left edge, to x1."""
    k.add(clip(k, f"M20 7.6H{x1}V142.4H20C12.6 142.4 7.6 137 7.6 130V20C7.6 13 12.6 7.6 20 7.6Z", body))


def usual(k, header=HEAD, corner=STAR, n=6):
    k.add(head(header), lone_star(corner))
    num(k, n)


@tx("Civil Air Patrol")
def civil_air_patrol(k):
    frame(k)
    k.add(g(md.cap_wing(), 47.6, 69, 1.02), line_of("CIVIL AIR PATROL", 13, 81, 109, 6.8, "#26305f"), line_of("U.S. AIR FORCE AUXILIARY", 13, 81, 115, 4.2, "#85898f", weight="600", family="Arial,sans-serif"))
    k.add(head((93, 15, 206, 39)))
    k.add(path("M256 17 L262 14.4 L268 16 L274 14.4 L280 17 C281.4 24 281 31 278 36 L268 40 L258 36 C255 31 254.6 24 256 17 Z", "#c9282e", stroke="#d2a92e", sw=1))
    k.add(path("M256.6 17.4 L262 15 L268 16.6 L268 39.2 L258.4 35.6 C255.6 31 255.2 24 256.6 17.4 Z", "#1f3a80"), path("M268 16.6 L274 15 L279.4 17.4 C280 20.6 280.2 24 279.6 27 L268 27 Z", WHITE), star(262, 22.6, 4.4, WHITE))
    k.add(path("M253.6 32 C258 42 278 42 282.4 32 L285 35 C280 47 256 47 251 35 Z", "#f3f1e4", stroke="#d2a92e", sw=.7), text(268, 43, "TEXAS WING", 4, INK, "800", "Arial,sans-serif", fit=21))
    num(k)
    k.over(line_of("Texas Wing Civil Air Patrol", 74, 225, 135.6, 7))


STAR5 = "#1f3378"


def saluting(k, dx=0.0, x1=72):
    """A servicewoman's silhouette saluting before a rippling flag; dx moves the scene for the narrower panel."""
    b = path("M0 0H90V150H0Z", "#dce6f0")
    b += blob("0,0! 60,0! 58,14 53,28 55,42! 40,46 24,52 8,59! 0,60!", STAR5) + blob("53,0! 80,0! 80,34! 66,36 54,43! 52,28 57,12", RED) + blob("58,0! 66,0! 62,16 55,36! 53,28 57,14", "#a3141c", opacity=.55)
    b += "".join(pen(p, "#101c4e", 2.4, opacity=.8) for p in ("6,16 14,30 16,50", "24,8 34,20 40,42", "42,30 48,38 52,42", "28,28 30,38 26,48")) + pen("16,8 26,22 24,34", "#3a56a8", 1.4)
    b += star(19, 28, 9.4, WHITE, .42, rot=-82) + star(42, 18, 9.4, WHITE, .42, rot=-80) + star(30, 9, 5, WHITE, .42)
    b += "".join(pen(p, "#a9bfdc", 1.2, opacity=.8) for p in ("8,64 16,72 24,86", "12,60 24,70 30,80", "60,46 66,54 72,62", "66,42 70,48 74,54", "58,112 66,122 74,130", "62,108 70,116 76,122"))
    b += blob("0,96! 8,93 18,91! 22,104 20,121! 12,123 0,121!", RED) + blob("52,84! 62,80 80,78! 80,103! 68,104 56,110! 52,98", RED) + blob("0,128! 10,132 20,141 24,150! 0,150!", RED) + blob("48,150! 58,140 80,137! 80,150!", RED)
    f = "29,56! 28.6,51.6 33,49.6 40,49.6 44.6,51 46,55.6! 46.4,58 49,56.6! 54,59 60,63.4 67,68 73.6,73.6 75,77 72.6,80.4! 64,81 55,81! 55,92 53.6,104 55.6,109 54,122 51.6,136 50,150! 24,150! 25,136 24,124! " \
        "19,118 15.6,108 15,94 17,82 20,75.6! 25,73 30,70.4 31,68! 31,65.6 29.6,65.8! 28.4,64 28.8,62! 28,60.6 29.6,58.6!"
    b += blob(f, INK) + blob("27,95! 25,99 23.6,105 24.6,110! 27,104 28,98", RED) + blob("46.4,70.4! 48,66 47.6,62! 52,65 57,69! 62,71! 54,72.6 48.6,71.4!", "#dce6f0")
    side(k, x1, g(b, dx))


@tx("Woman Veteran")
def woman_veteran(k):
    frame(k)
    saluting(k)
    usual(k)
    k.over(line_of("WOMAN VETERAN", 79, 223, 136.6, 9.4))


@tx("Disabled Woman Veteran")
def disabled_woman_veteran(k):
    frame(k)
    saluting(k, -20.6, 43)
    usual(k)
    lines(k, (("WOMAN VETERAN", INK, 96.5, 191.5, 128, 6.6), ("DISABLED VETERAN U.S. ARMED FORCES", RED, 73, 226.5, 138.5, 9.5)))


def gold_star(design, words):
    @tx(design)
    def paint(k):
        frame(k)
        side(k, 77, rect(0, 0, 80, 150, "#0b57a0"))
        k.add(g(ins.facet_star(0, 0, 34.6, "#b67a22", "#8a5a14", "#f0c455", .4), 41, 78.6), path("M41 44 L41 78.6 M7.9 67.9 L41 78.6 M74 67.9 L41 78.6 M20.6 106.6 L41 78.6 M61.4 106.6 L41 78.6", "none", stroke="#ffe39a", sw=.7))
        usual(k, (85, 15.5, 221, 41) if design == "Gold Star Family" else (85, 14.5, 222, 39.5), n=5)
        k.over(line_of(words, 84, 223, 137, 9.6))


for _n, _w in (("Gold Star Family", "GOLD STAR FAMILY"), ("Gold Star Father", "GOLD STAR FATHER"), ("Gold Star Mother", "GOLD STAR MOTHER"), ("Gold Star Spouse", "GOLD STAR SPOUSE")):
    gold_star(_n, _w)


@tx("Merchant Marine")
def merchant_marine(k):
    frame(k)
    side(k, 68.6, rect(0, 0, 80, 150, "#322f50"))
    k.add(g(md.merchant_marine(), 36.6, 73.4, .98))
    usual(k, (79.5, 14.5, 219.5, 39.5))
    k.over(line_of("U.S. MERCHANT MARINE", 73.5, 222, 136.4, 9))


@tx("Pearl Harbor Survivor")
def pearl_harbor(k):
    frame(k)
    sky = k.lin([(0, "#0a72ae"), (.5, "#2f8cc6"), (.8, "#9ab9e0"), (1, "#a9c4e6")])
    b = rect(0, 0, 80, 118, sky) + rect(0, 115, 80, 40, "#0d68a8")
    b += blob("14,108! 16,101 22,101! 24,93 33,91 40,96! 46,94 52,98! 60,99 66,104! 74,106 77,109!", "#cfe0f2", stroke=WHITE, sw=.8)
    b += rect(48, 116.4, 31, 3, "#26303c") + rect(22, 118, 13, 2.4, "#26303c")
    b += path("M9 107 L17.6 105 C28 108 40 111.4 52 111.4 C60 111.4 66 110.4 70 109.6 L71.4 117.4 L8.4 117.4 Z", "#f4f6f8", stroke=INK, sw=.8, join="round") + line(17.6, 105, 16.4, 117.4, INK, .6)
    b += "".join(rect(x, 112.4, 2.2, 4, "#7d8894", .6, stroke=INK, sw=.3) for x in (40.6, 43.6, 46.6, 50.6, 53.6, 56.6)) + rect(11, 112, 3, 5, "#6a7480") + line(50, 92, 50, 118, "#3a2f2a", .9) + blob("50.4,93! 53,94 54.6,93.6! 54.4,96.4 50.4,96.6!", RED)
    b += "".join(pen(f"{x},{y} {x + 3},{y - 1.2} {x + 6},{y} {x + 9},{y - 1}", WHITE, .8) for x, y in ((12, 124), (30, 122), (50, 124), (64, 122), (20, 129), (40, 130), (60, 129), (12, 135), (32, 136), (54, 135), (22, 140), (46, 141)))
    b += line_of("Pearl Harbor", 10, 77, 51, 7.4, "#eef6fb", "Georgia,'Times New Roman',serif", "700", style="italic") + line_of("Survivor", 20.6, 66, 63, 7.4, "#eef6fb", "Georgia,'Times New Roman',serif", "700", style="italic")
    b += line_of("USS Arizona Memorial", 15, 70, 76, 4.2, "#17529c", "Georgia,'Times New Roman',serif", "700", style="italic")
    side(k, 78.4, b)
    usual(k, (86, 14.5, 226, 39.5), (255, 15, 289, 45.5), n=5)
    k.over(line_of("DECEMBER 7, 1941", 86.4, 223, 136.4, 9.4))


@tx("Texas National Guard")
def national_guard(k):
    frame(k)
    k.add(g(hon.minuteman(INK, INK, INK, INK, INK), 153, 80.6, .86), head((79.5, 14.5, 220, 39.5)), lone_star((254, 15, 289, 45.5)))
    c = dies.letters(k.slug, 3)
    d = k.number(3)
    num(k, cx=76, chars=c[:2] + d[0])
    num(k, cx=230, chars=c[2] + d[1:])
    k.over(line_of("TEXAS GUARD", 91.5, 208, 134.6, 9.4))


@tx("Nuclear Deterrence Operations Service Medal")
def nuclear(k):
    frame(k)
    k.add(g(md.medal("nuclear", 0, 0), 38.6, 26.6, 1.64))
    usual(k, (79.5, 14.5, 220, 39.5))
    lines(k, (("NUCLEAR DETERRENCE", RED, 87.5, 206.5, 127, 5.4), ("OPERATIONS SERVICE MEDAL", RED, 73, 224.5, 137, 5.8)))


def space_force(design, small):
    @tx(design)
    def paint(k):
        frame(k)
        k.add(g(md.space_delta(), 46, 78, .98))
        usual(k)
        lines(k, ((small, RED, 103 if len(small) > 8 else 130, 196 if len(small) > 8 else 170, 126, 4.8), ("U.S. SPACE FORCE", RED, 71, 225, 136.8, 8.4)))


space_force("U.S. Space Force Honorable Discharge", "HONORABLY DISCHARGED")
space_force("U.S. Space Force Retired", "RETIRED")
