"""The shared emblems by name, each with its measured box, so a plate can say
which drawing it wants, where, and how big, whatever origin the drawing uses.

    fit("clubs.lions", 48, 74, h=64)           centred at (48, 74), 64 tall
    fit("shapes.eagle_head", 40, 70, w=50, flip=True, body="#222222")

Boxes are (x, y, width, height) of each drawing with its default arguments."""

from importlib import import_module

from kit import g
from newengland import put

BOX = {
    "shapes.apple_books": (2, 0, 54, 56), "shapes.badge_star": (1, 1, 54, 54), "shapes.barn": (2, 4, 56, 42), "shapes.basketball": (1, 1, 38, 38),
    "shapes.bass": (4, 6, 86, 54), "shapes.bear": (5.6, 6, 93.4, 49), "shapes.bear_head": (3, 3, 54, 55), "shapes.bee": (0, -2.1, 30, 23.1),
    "shapes.bluebird_branch": (0, 15.5, 80, 52.2), "shapes.buck": (6, -2, 64, 70), "shapes.campus": (0, 0, 130, 60), "shapes.cannon": (2, 9, 68, 31),
    "shapes.canoe_people": (2, 15, 116, 66.5), "shapes.cartoon_fish": (10, -1, 248, 80.6), "shapes.cat_sitting": (4.3, 8, 30, 36), "shapes.child": (0,
    0.3, 22, 39.8), "shapes.claw": (4, 4, 55.1, 34), "shapes.cool_cat": (10, 0, 73.1, 90), "shapes.crest": (2.7, 10.5, 50.6, 47.5),
    "shapes.deer_head": (10, 0, 61.6, 90), "shapes.dog_head": (5, 3.7, 38.3, 38.3), "shapes.dog_sitting": (13.3, 3.5, 36.8, 58.5),
    "shapes.duck_head_outline": (2, 4, 56, 44), "shapes.eagle_head": (3, 5, 61, 59), "shapes.figure": (2, 9.5, 66, 80.5), "shapes.flower_spray":
    (-25.6, -17.8, 48, 39.7), "shapes.guitar": (5.4, 9.3, 194.6, 64.9), "shapes.guitar_player": (11.6, 0.2, 54.4, 89.8), "shapes.heart": (3.6, 4.5,
    52.7, 47.5), "shapes.helmet": (-6, 1.8, 64.4, 46.2), "shapes.hiker": (1, 1.5, 24.4, 58.5), "shapes.horse_head": (5.5, 12, 64.5, 88),
    "shapes.horse_running": (2, 9.9, 108, 50.1), "shapes.horse_standing": (8, 0, 92, 80), "shapes.horse_walking": (7, 2, 73.1, 74), "shapes.house":
    (2, 0, 66, 50), "shapes.house_ring": (2, 2, 46, 46), "shapes.hummingbird": (0, -2.1, 60, 33.4), "shapes.iris": (-1.2, 0, 32.4, 60),
    "shapes.jeep_outline": (6, 10, 72, 44), "shapes.kids_circle": (2, 2, 66, 66), "shapes.kite": (10, 4, 60, 62), "shapes.kneeling_officer": (8, 3,
    38, 61), "shapes.lineman_pole": (-10, 0, 90, 110), "shapes.maltese_cross": (4, 4, 48, 48), "shapes.paper_dolls": (2, 1, 48, 45),
    "shapes.praying_child": (8.8, 7.3, 75.2, 102.7), "shapes.realtor_sign": (4, 0, 54, 90), "shapes.ribbon_loop": (23.6, 17.5, 112.7, 182.5),
    "shapes.skull": (1.6, 2, 46.8, 51.4), "shapes.skyline_nash": (0, 6, 300, 54), "shapes.snake": (2, 5.2, 66, 52.8), "shapes.soccer_crest": (0, 0,
    44, 56), "shapes.soldier_child": (6, 3, 44, 57), "shapes.square_compass": (6, 2, 38, 42), "shapes.teddy": (4, 2, 82, 88),
    "shapes.three_feet_sign": (1, 1, 68, 42), "shapes.tiger_face": (5, 3, 70, 75), "shapes.trout": (4, -0.1, 274, 64.4), "shapes.truss_bridge": (0,
    10, 120, 24), "shapes.turkey": (-6.9, -5.2, 69.9, 65.2), "emblems.compass": (-32, -37.6, 64, 75.6), "emblems.deer": (-39.6, -46, 75.6, 71),
    "emblems.dolphin": (-33, -41.2, 56, 81.2), "emblems.monarch": (-32, -30.7, 72, 73.7), "emblems.quail": (-32.8, -35.1, 75.9, 67.1),
    "emblems.turkey": (-17, -17, 34, 35), "badges.cap_shield": (-15.9, -19.2, 31.8, 39.3), "badges.corn_seal": (-31.4, -51.7, 62.8, 95.1),
    "badges.fire_cross": (-32.4, -32.4, 64.8, 64.8), "badges.fire_helmet": (-27, -20.5, 53, 41.5), "badges.fop_star": (-35.2, -37, 70.4, 66.9),
    "badges.kc_emblem": (-36, -36, 72, 72), "badges.oes_star": (-28.5, -24.3, 57, 54.3), "badges.police_shield": (-11.6, -17, 23.2, 34),
    "badges.scimitar": (-29.9, -28.9, 59.9, 60.2), "badges.scout_fleur": (-35, -37, 70, 73), "badges.shepherd_head": (0, 0, 46.8, 50.4),
    "badges.sheriff_star": (-15.4, -17.5, 30.8, 35), "badges.wreath_star": (-28.5, -29.4, 58, 58.3), "insignia.egA": (-68, -45.6, 122.6, 115.6),
    "insignia.infantryman": (3, 0, 36.2, 37), "insignia.minuteman": (-36, -66, 78, 136), "insignia.pow_mia": (0, 0, 56, 67), "insignia.wheelchair":
    (0.6, 0, 25.4, 32.2), "greek.beta_oval": (-33.6, -43.6, 67.2, 87.2), "greek.delta_crest": (-30, -42, 60, 85), "greek.ivy": (-42.1, -42.1, 84.2,
    82.2), "greek.kappa_crest": (-31.7, -36.6, 63.4, 81), "greek.omega_crest": (-35.3, -35.3, 69.9, 94.3), "greek.sigma_crest": (-27, -40, 54, 77.5),
    "greek.zeta_crest": (-23, -35, 46, 65), "honors.arrowhead_t": (-25.1, -37, 50.1, 79), "honors.cadet_command": (-31, -39.8, 62, 80.6),
    "honors.cavalry_shield": (-30, -36, 60, 74), "honors.crossed_anchors": (-40.8, -42.4, 81.6, 81.6), "honors.eagle_patch": (-31, -40.3, 62, 81.9),
    "honors.flash": (-32.5, -42.5, 65, 85.4), "honors.minuteman": (-22, -41.1, 49, 82.7), "honors.pentagon_soldier": (-41.6, -40, 83.2, 78),
    "honors.ranger_shield": (-29.1, -34, 58.3, 71), "honors.ranger_tab": (-29, -8.5, 58, 20.5), "honors.rearing_horse": (18.4, 45.4, 50.9, 62.1),
    "honors.recruiting": (-38.7, -42.6, 77.4, 80.6), "honors.star_pentagon": (-39, -39, 78, 78), "honors.usafa": (-40.1, -42.3, 80.2, 81.3),
    "honors.uscga": (-40, -40, 80, 80), "honors.usma": (-38, -30, 76, 61), "honors.usmma": (-40, -40, 80, 80), "honors.usna": (-26.5, -40.4, 53.1,
    81.4), "honors.winged_rider": (-36.5, -39, 73, 79), "honors.winged_sword": (-26, -49.2, 52, 90.3), "medals.af_wings": (-32, -30, 64, 62),
    "medals.anchors": (-12.2, -12.7, 24.5, 24.5), "medals.army_star": (-27, -34, 54, 68), "medals.aviator": (-33, -15.6, 66, 24.6),
    "medals.borinqueneer": (-27, -27, 54, 54), "medals.cap_wing": (-33, -29, 66, 59), "medals.cg_auxiliary": (-40.8, -42.4, 81.6, 82.9),
    "medals.coast_ring": (-40.8, -42.4, 81.6, 81.6), "medals.coin": (-13.6, -13.6, 27.2, 27.2), "medals.combat_medical": (-31, -19.8, 62, 42.4),
    "medals.dolphins": (-31, -10, 62, 19.4), "medals.hexagon": (-12.1, -14, 24.2, 28), "medals.jump_wings": (-44, -18.6, 88.1, 49.6),
    "medals.lone_star_dsm": (-27, -45, 54, 79.9), "medals.mc_league": (-28, -28, 56, 56), "medals.merchant_marine": (-28.2, -31, 56.3, 68),
    "medals.octagon": (-12.9, -12.9, 25.8, 25.8), "medals.presidential": (-26, -26, 52, 51.8), "medals.space_delta": (-22, -36, 47, 72.6),
    "medals.special_forces": (-31.3, -44.2, 62.5, 88.3), "medals.spread_eagle": (-10, -7.4, 20, 15.2), "medals.star_wreath": (-9.6, -9.6, 19.1, 19.1),
    "medals.superior": (-28, -44, 56, 80.4), "medals.tomb_guard": (-29.2, -28.2, 58.4, 56.7), "clubs.american_legion": (-30.4, -30.4, 60.8, 60.8),
    "clubs.amvets": (-32.6, -32.1, 65.2, 80.7), "clubs.crossed_heart_kids": (-32.1, -27, 64.2, 61), "clubs.dav": (-30, -30, 60, 60),
    "clubs.donate_life": (-23, -22.5, 46, 45.1), "clubs.down_syndrome": (-23, -30, 49.7, 58), "clubs.folded_flag": (-20, -10.4, 40, 20.8),
    "clubs.freemason": (-30, -30, 60, 61), "clubs.friends_of_coal": (-33, -22, 66, 44), "clubs.habitat": (-32, -26, 66, 51.6), "clubs.handprint":
    (-36.3, -35.3, 78.5, 75.7), "clubs.horse_team": (-22.1, -26, 44.2, 26), "clubs.kiwanis": (-30.1, -30.1, 60.2, 60.2), "clubs.knights_of_columbus":
    (-31, -31, 62, 62), "clubs.lifebuoy": (-24.9, -24.9, 49.8, 49.8), "clubs.lions": (-33.8, -28, 67.7, 56), "clubs.nine_eight_eight": (-30, -31, 60,
    62), "clubs.pearl_harbor": (-30, -30, 60, 60), "clubs.realtor": (-20, -24, 40, 52.6), "clubs.teamsters": (-22.1, -32, 44.2, 65),
    "clubs.telephone_pioneers": (-30, -30, 60, 56.6), "clubs.vfw": (-30, -30, 60, 60), "clubs.vva": (-30, -30, 60, 60), "mascots.alligator": (0, 3,
    104, 26), "mascots.anchor": (-38, -39, 76, 80), "mascots.bronc_rider": (-6.3, 3, 86.3, 87), "mascots.bulldog_lying": (1.6, 0.4, 58.4, 35.6),
    "mascots.bulldog_running": (0, -4, 84.5, 62), "mascots.devil": (0, -4, 52, 72), "mascots.eagle_strike": (2, -2, 82.5, 72), "mascots.falcon_mark":
    (0, 0.5, 78.8, 61.5), "mascots.gator_upright": (-4, 1.4, 74, 77.6), "mascots.hornet_strike": (0, 0, 74, 76), "mascots.hound": (1.5, -0.5, 73.5,
    71.5), "mascots.jaguar_crouch": (2, -0.9, 91, 46.9), "mascots.jaguar_walk": (1.6, 1, 61.5, 84), "mascots.jay": (-2, 0, 62, 56),
    "mascots.knight_charging": (-2, 0.1, 92, 83.9), "mascots.leaping_tiger": (1.5, 0.5, 79.5, 43.5), "mascots.lion_face": (-47, -50, 94, 108),
    "mascots.mustang": (-6, -1, 92, 59), "mascots.pirate_hat": (2, -0.5, 80, 65.5), "mascots.plume_helm": (-6, 1, 48, 45), "mascots.privateer": (-54,
    -52, 108, 105), "mascots.roaring_bear": (-1.8, -5.1, 84.8, 57.8), "mascots.split_panther": (-38.2, -40.5, 76.3, 86.5), "mascots.stinger": (-6,
    -6.2, 65, 82.2), "mascots.swept_eagle": (-53, -25.2, 105.1, 50.2), "mascots.tiger_crouch": (2.5, -2.2, 53.2, 60.2), "mascots.tomcat": (1.6, -4,
    77.4, 65), "mascots.wildcat_swept": (0, -0.6, 86.4, 51), "varsity.bear_face": (-43, -45, 86, 97), "varsity.bulldog_face": (-48, -39.5, 96, 85.5),
    "varsity.bulldog_standing": (-44.4, -55.5, 92.4, 103.5), "varsity.cat_profile": (-50, -42.4, 98.8, 102.4), "varsity.eagle_head": (-50, -31.3, 104,
    63.3), "varsity.gator": (-50, -30, 100, 60.3), "varsity.panther_face": (-50, -46.7, 100, 94.8), "varsity.paw": (-47.3, -53.3, 101.6, 93.1),
    "varsity.profile_roundel": (11.6, 47.6, 56.8, 56.8), "varsity.ram": (-48.2, -39.8, 94.2, 83.8), "varsity.rattler": (-45.1, -40.5, 92.1, 88.5),
    "varsity.rooster": (-48.3, -46.1, 95.3, 98.1), "varsity.spartan": (-45.7, -48.1, 91.7, 98.1), "varsity.tiger_eye": (-48, -31, 96.2, 58.8),
    "varsity.tiger_face": (-49, -44.5, 98, 93.5), "sports.baseball": (-30, -30, 60, 60), "sports.basketball": (-30, -30, 60, 60), "fauna.bass_leap":
    (1.1, 3, 90.9, 89.7), "fauna.buck_profile": (2, 2, 73.4, 96), "fauna.buck_standing": (2.5, 0, 71.5, 95), "fauna.canvasback": (1, 1, 65, 39),
    "fauna.cattle_drive": (-0.4, 0, 75, 75), "fauna.cottontail": (-1, 0, 49.3, 45.6), "fauna.daisies": (0.2, -0.8, 63.6, 83.9),
    "fauna.dolphin_upright": (0, 0.9, 57, 61.1), "fauna.dove_flying": (-2, 0, 50, 46), "fauna.gobbler": (0, 0.8, 77, 80.2), "fauna.hummingbird": (0,
    0, 84, 74), "fauna.lab_bust": (-0.2, 1.9, 66.2, 102.1), "fauna.leaping_dolphin": (0, 2.2, 57, 66.8), "fauna.lighthouse_iron": (2, 0, 12, 56),
    "fauna.log_truck": (2, 0, 76, 72), "fauna.mallard_rising": (0, 0, 95, 96), "fauna.maple_canopy": (-11.7, -1.1, 76.3, 46.8), "fauna.pelican_flat":
    (0, 2, 114.9, 90), "fauna.pine_and_oak": (1, 3, 66.9, 98.8), "fauna.potato_barrel": (-2.7, -0.4, 58.5, 37.7), "fauna.red_drum_logo": (2, 2, 69,
    68), "fauna.sea_turtle": (0, 2, 80, 73), "fauna.seatrout": (0, 1.3, 104, 37.7), "fauna.shark": (1, 0, 87, 76), "fauna.sprout": (-40, -14, 80, 54),
    "fauna.swallowtail": (2.8, 0, 86.5, 84.5), "fauna.tiger_portrait": (0, 3.3, 40, 67.1), "fauna.trumpet_vine": (-5.1, -10.8, 64.4, 115.7),
    "fauna.turtle_side": (0, 3.7, 91.6, 52.3), "fauna.wood_duck_head": (2, 1.6, 68, 47.4), "flora.berry": (-5, -5, 10, 10.7), "flora.corn": (-24.1,
    -98, 50.3, 100), "flora.dogwood": (-14.8, -14.8, 29.7, 29.7), "flora.egret": (0, 0.5, 68, 71.6), "flora.peach": (-22.3, -26, 49.1, 46.6),
    "flora.pinecone": (-32.4, -28.6, 64.8, 57.7), "flora.pond_turtle": (-22, -19, 46.1, 36.3), "flora.rose": (-31.7, -28.1, 63.7, 57), "flora.tomato":
    (-20.2, -21, 40.3, 40.8), "flora.violet": (-16, -15.6, 32.1, 30.4), "motifs.apple": (0, 0, 24, 25.1), "motifs.bear_palmetto": (-3.8, 0.9, 83.2,
    59.1), "motifs.bee_side": (0, 0.5, 18.6, 14.9), "motifs.child_prayer": (0, -0.1, 46, 33.1), "motifs.clover": (-2.8, -1.1, 59.6, 63.1),
    "motifs.crane": (0.8, 6.9, 64.2, 95.1), "motifs.dog_cat": (4.6, 7, 76, 95.1), "motifs.duck_flight": (0, 0, 66, 48.1), "motifs.duck_line": (-0.1,
    0, 76.1, 54), "motifs.gear_wheel": (-36, -36, 72, 72), "motifs.golfer": (1, 0.8, 60, 116.7), "motifs.gull": (0, -0.6, 14, 5.6), "motifs.heart":
    (0, -0.2, 60, 52.2), "motifs.honeybee": (1, 0, 50, 48), "motifs.iris_bloom": (-0.1, 0, 58.3, 69), "motifs.lighthouse": (0, 0, 22, 90),
    "motifs.longleaf": (-4.7, -2, 66.6, 120), "motifs.moto": (2, -0.2, 62.4, 37.6), "motifs.oak": (-1, 0.2, 86.2, 73.8), "motifs.paw_print": (-0.2,
    0.4, 10.5, 9.6), "motifs.pelican_post": (2, 2, 62, 92), "motifs.pine": (-1.1, -0.8, 57.2, 112.8), "motifs.quail_wings": (0, 4, 77, 68),
    "motifs.redfish_panel": (0, 4, 70, 88), "motifs.rig_front": (1, 2, 61, 69), "motifs.saxophone": (0, 0, 52.8, 46.5), "motifs.service_woman": (3,
    1.8, 25, 89.8), "motifs.soldier": (2, 2.3, 38.3, 89.8), "motifs.star_of_life": (-0.2, 0, 72.4, 72), "motifs.stork_heart": (0, 2.4, 76, 69.6),
    "motifs.strutter": (-2.5, 1.4, 71, 73.6), "motifs.tractor": (1, 2, 53.4, 30.4), "motifs.trefoil": (0, 0, 60, 56), "motifs.utensils": (0.8, 0,
    37.7, 76), "motifs.wheat": (1, 2.2, 17, 59.8), "motifs.whitetail": (1, 0, 64.1, 88), "newengland.baseball": (-19, -19, 38, 38),
    "newengland.basketball": (-19, -19, 38, 38), "newengland.hockey": (-29, -28, 58, 52), "newengland.loon_bust": (1, 0.9, 69, 77.1),
    "newengland.loon_swimming": (1.2, 0, 70.8, 48.8), "newengland.moose": (3.3, 9, 81.7, 76),
    "ok_general.bison": (0, 2.2, 97.6, 75.8), "ok_college.viking_profile": (2, -2, 64, 92), "il_scenes.pheasant": (15.7, 40, 128.3, 95),
    "va_military.bald_eagle": (-0.6, 0, 67.7, 63.5), "la_military._swoop": (1, 0, 52, 56), "insignia._m_purple": (-13.8, 26.6, 27.5, 35.7),
    "ky_causes.buck_head": (10.3, 43.4, 84, 95.2), "ok_college.viking_bust": (-0.6, -8, 50.6, 52), "insignia._m_moh_air": (-16.6, 20, 33.1, 41.6),
    "insignia._m_moh_army": (-14.8, 17.7, 29.3, 42.7), "insignia._m_moh_navy": (-17.5, 24.7, 35, 37), "oh_schools.horse_flat": (2, 0, 125.3, 92),
    "ky_causes.foal_portrait": (-1.1, 18.6, 141.1, 127.4),
}


def fit(name, cx, cy, w=None, h=None, *args, flip=False, rotate=None, **kw):
    """The drawing `name` ("module.function") scaled to `w` or `h` and centred at (cx, cy)."""
    module, fn = name.split(".")
    if name in ("insignia.wheelchair", "insignia.pow_mia", "insignia.infantryman", "insignia.egA"):
        args = (0, 0)                                      # these four take a position first
    art = put(getattr(import_module(module), fn)(*args, **kw), BOX[name], 0, 0, w=w, h=h)
    if flip:
        art = g(art, s=-1, sy=1)
    return g(art, cx, cy, rotate=rotate)
