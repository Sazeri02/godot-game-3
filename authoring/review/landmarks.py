"""Second review of Buttercup Valley’s seven districts."""

from sights13 import final_site
import buttercup13
import pinewood13
import limone13
import summit13
import mesa13
import metro13
import rocket13

SITES = {
    1270: buttercup13.chapel,
    1271: buttercup13.wedding_feast,
    1272: buttercup13.dairy,
    1273: buttercup13.four_sails,
    1274: buttercup13.peach_wheel,
    1275: buttercup13.maze_entry,
    1276: buttercup13.poppy_keep,
    1277: buttercup13.balloon_field,
    1278: pinewood13.flume,
    1279: pinewood13.weir,
    1280: pinewood13.ranger_hut,
    1281: pinewood13.elder_arch,
    1282: pinewood13.bear_sanctuary,
    1283: pinewood13.hatchery,
    1284: pinewood13.firefly,
    1285: pinewood13.pinewood_halt,
    1286: limone13.swallow_light,
    1287: limone13.limone_bells,
    1288: limone13.sardines,
    1289: limone13.aquarium,
    1290: limone13.drydock,
    1291: limone13.regatta,
    1292: limone13.salt_fort,
    1293: limone13.gelato,
    1294: summit13.ice_citadel,
    1295: summit13.cable_station,
    1296: summit13.ski_jump,
    1297: summit13.bronze_sled,
    1298: summit13.yeti_pass,
    1299: summit13.fishing_village,
    1300: summit13.medevac,
    1301: summit13.ice_house,
    1302: mesa13.bootspur,
    1303: mesa13.red_rock,
    1304: mesa13.hoodoo,
    1305: mesa13.ram_spout,
    1306: mesa13.sundown,
    1307: mesa13.thunderbone,
    1308: mesa13.prospector,
    1309: metro13.exchange_clock,
    1310: metro13.grand_central,
    1311: metro13.skytrain,
    1312: metro13.riverside,
    1313: metro13.orbit_cinema,
    1314: metro13.museum,
    1315: metro13.conservatory,
    1316: metro13.brass_crown,
    1317: rocket13.countdown,
    1318: rocket13.shuttle_hall,
    1319: rocket13.whisper,
    1320: rocket13.moonwalk,
    1321: rocket13.synchrotron,
    1322: rocket13.capsule,
    1323: rocket13.airship,
    1324: rocket13.stratosphere,
}


def build(ident, family, index, name, fn):
    SITES[ident]()


def finish(ident, family, index, name):
    final_site(ident, family)
