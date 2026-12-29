"""Second art review of the cast. Keep all previous IDs and attachment names."""

from pelt import *
from milliner import *
from handprops import *
from packs import *
from townsfolk import *


def build(ident, family, index, name, fn):
    if ident == 1065:
        bluebell()
    elif 1066 <= ident <= 1069:
        [chief, dispatch, towman, scout][ident - 1066]()
    elif 1070 <= ident <= 1074:
        [manager, moped, apprentice, champion, owner][ident - 1070]()
    elif 1075 <= ident <= 1079:
        [bride, groom, florist, photographer, decorator][ident - 1075]()
    elif 1080 <= ident <= 1084:
        [chef, gelataio, painter, antiques, crier][ident - 1080]()
    elif 1085 <= ident <= 1089:
        [grower, herder, orchardist, postie, marshal][ident - 1085]()
    elif 1090 <= ident <= 1094:
        [keeper, doctor, fire_chief, foreman, skater][ident - 1090]()
    elif 1095 <= ident <= 1099:
        [skipper, fisher, ferryhand, lifeguard, expedition][ident - 1095]()
    elif 1100 <= ident <= 1104:
        [patroller, woodman, rancher, miner, balloonist][ident - 1100]()
    elif 1105 <= ident <= 1109:
        [engineer, rocketeer, naturalist, stunt, emcee][ident - 1105]()
    elif 1110 <= ident <= 1114:
        [drummer, juggler, illusionist, queen, alchemist][ident - 1110]()
    elif 1115 <= ident <= 1117:
        [courier_cap, beanie, hard_hat][ident - 1115]()
    elif ident == 1118:
        sun_hat()
    elif 1119 <= ident <= 1121:
        [pastry_toque, captain_peak, artists_beret][ident - 1119]()
    elif 1122 <= ident <= 1123:
        [aviator, stetson][ident - 1122]()
    elif 1124 <= ident <= 1127:
        [silk_top, wizard_hat, carnival_crown, scout_hat][ident - 1124]()
    elif 1128 <= ident <= 1129:
        [wool_flaps, oilskin][ident - 1128]()
    elif 1130 <= ident <= 1131:
        [manifest, field_radio][ident - 1130]()
    elif 1132 <= ident <= 1134:
        [wedding_posy, crossing_paddle, checkered_flag][ident - 1132]()
    elif 1135 <= ident <= 1137:
        [press_camera, megaphone, handheld_beacon][ident - 1135]()
    elif 1138 <= ident <= 1141:
        [route_map, baking_whisk, enamel_kettle, marshal_baton][ident - 1138]()
    elif 1142 <= ident <= 1143:
        [postal_satchel, camping_pack][ident - 1142]()
    elif 1144 <= ident <= 1145:
        [air_tanks, rescue_bundle][ident - 1144]()
    elif 1146 <= ident <= 1147:
        [stunt_jetpack, parachute_pack][ident - 1146]()
    elif ident == 1148:
        florist_hod()
    elif ident == 1149:
        guitar_case()
    else:
        raise ValueError((ident, name))


def finish(ident, family, index, name):
    bind_pages()
    if ident >= 1115:
        slot = "Hat" if ident < 1130 else ("Back" if ident >= 1142 else "Grip_R")
        note(ground=0, mount=slot)
        if slot == "Grip_R":
            note(alternative="Grip_L")
    else:
        base = min(v.z for p in source.model.parts.values() for v in p.v)
        if abs(base) > 0.00001:
            raise ValueError(("off floor", name, base))
