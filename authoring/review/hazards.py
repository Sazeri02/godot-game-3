"""Replacements for the 65 level apparatus in book 12. All lengths in metres."""

from railstock12 import *
from crossings12 import *
from machinery12 import *
from hillside12 import *
from weather12 import *
from midway12 import *
from roadworks12 import *

RECIPES = (
    steam12,  # 1205
    diesel12,  # 1206
    express12,  # 1207
    stock_car12,  # 1208
    hopper12,  # 1209
    tank_car12,  # 1210
    timber12,  # 1211
    alpine12,  # 1212
    caboose12,  # 1213
    handcar12,  # 1214
    crossing_arm12,  # 1215
    bascule12,  # 1216
    swing12,  # 1217
    teeter12,  # 1218
    lift_bridge12,  # 1219
    disc12,  # 1220
    shutter12,  # 1221
    bollards12,  # 1222
    checkpoint12,  # 1223
    chain_gate12,  # 1224
    conveyor12,  # 1225
    magnet12,  # 1226
    shear12,  # 1227
    skip12,  # 1228
    stamp12,  # 1229
    waterwheel12,  # 1230
    pipe12,  # 1231
    mine_cage12,  # 1232
    wash12,  # 1233
    ball12,  # 1234
    shale_rotor12,  # 1235
    fallen12,  # 1236
    log_chute12,  # 1237
    potholes12,  # 1238
    apple_cart12,  # 1239
    rockfall12,  # 1240
    bales12,  # 1241
    ruts12,  # 1242
    fallen_power12,  # 1243
    devil12,  # 1244
    lock12,  # 1245
    water_main12,  # 1246
    net12,  # 1247
    bell_buoy12,  # 1248
    dinghy12,  # 1249
    avalanche12,  # 1250
    cutter12,  # 1251
    snowball12,  # 1252
    cornice12,  # 1253
    floe12,  # 1254
    cannon12,  # 1255
    sweep12,  # 1256
    mallet12,  # 1257
    bumper12,  # 1258
    doughnut12,  # 1259
    launch12,  # 1260
    polarity12,  # 1261
    fan12,  # 1262
    flux12,  # 1263
    mirror12,  # 1264
    road_mill12,  # 1265
    cover12,  # 1266
    trailer12,  # 1267
    kettle12,  # 1268
    trench12,  # 1269
)


def build(ident, family, index, name, fn):
    assert 1205 <= ident <= 1269, name
    RECIPES[ident - 1205]()


def finish(ident, family, index, name):
    meta = source.model.info
    meta.setdefault("ground", 0)
    assert meta["hazard"]["bodies"], name
    if meta.get("motion"):
        assert meta["hazard"]["moves"], name
        assert all(k in meta["motion"] for k in meta["hazard"]["moves"]), name
