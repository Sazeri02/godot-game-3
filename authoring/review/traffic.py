"""Traffic redesign. Preserve issued IDs and the original attachment names."""

import clay as source
from clay import note
import cars11 as cars
import coach11 as coach
import works11 as service
import plant11 as plant
import cycles11 as bike
import harbor11 as harbor
import skyline11 as skyline


def build(ident, family, index, name, fn):
    if ident < 1160:
        (
            cars.pebble,
            cars.summer,
            cars.cruiser,
            cars.rally,
            cars.taxi,
            cars.patrol,
            cars.roadster,
            cars.bubble,
            cars.ridge,
            cars.wedding,
        )[index]()
    elif ident < 1170:
        (
            coach.ambulance,
            coach.baker,
            coach.florist,
            coach.camper,
            coach.ice_cream_van,
            coach.hotel,
            coach.school,
            coach.double_decker,
            coach.trolley_bus,
            coach.library_bus,
        )[index](coach.transit(ident))
    elif ident < 1180:
        (
            service.fire,
            service.sweeper,
            service.refuse,
            service.cement,
            service.tanker,
            service.dolly,
            service.livestock,
            service.picker,
            service.snowplow,
            service.timber,
        )[index](service.crew(ident))
    elif ident in (1180, 1186, 1188):
        plant.tractor(ident)
    elif ident in (1192, 1193, 1194):
        bike.pedal(ident - 1192)
    else:
        builders = {
            1181: plant.combine,
            1182: plant.excavator,
            1183: plant.dozer,
            1184: plant.roller,
            1185: plant.quarry_loader,
            1187: plant.tug,
            1189: plant.forwarder,
            1190: bike.postbike,
            1191: bike.sidecar,
            1195: harbor.mackerel,
            1196: harbor.runabout,
            1197: harbor.swan_boat,
            1198: harbor.harbor_tug,
            1199: harbor.regatta,
            1200: skyline.rescue,
            1201: skyline.biplane,
            1202: skyline.sunrise,
            1203: skyline.gondola,
            1204: skyline.streetcar,
        }
        builders[ident]()


def finish(ident, family, index, name):
    parts = source.model.info["motion"]
    note(clearance=list(parts), distant_error=0.031)
