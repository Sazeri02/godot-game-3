# Loading and recovery stations

The station is the parent. Place the truck and load as separate instances using the transforms of the two mounts below. Markers are exported as nested Node3D objects. Each example uses pickup [0001](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb).

* **Mount_Approach** accepts the complete truck root, facing positive Z in Godot. Back up to a collection point or start at rest in the service bay.
* **Mount_Cargo** accepts the named cargo root at its authored size. Parent the load here to follow the pallet or turntable. For a powered transfer use [the pose helper](MOVING_PARTS.md).
* Stations **1493** and **1495** have a second vehicle marker named **Mount_Vehicle**. Use it in place of Approach to follow the moving scale or tilt bed.

The rest-pose check in [stations.py](../authoring/stations.py) tests station triangles against a box around each mounted object. It allows floor contact and checks for support beneath the load. It does not sweep motion or guarantee a route for the truck. Oversize loads, including the piano and ice sculpture, require a suitable vehicle for transport.

| Station | Example on platform | Use | Movable parts |
|---|---|---|---|
| [1480 patisserie turntable](../game/art/16_logistics/collection/1480_patisserie_turntable.glb) | [0210 wedding cake](../game/art/03_cargo/edible/0210_wedding_cake.glb) | Collect a tiered cake | Stand |
| [1481 ranger sling](../game/art/16_logistics/collection/1481_ranger_sling.glb) | [1021 sleeping bear](../game/art/09_animals/mascots/1021_sleeping_bear.glb) | Move a sleeping bear | — |
| [1482 aquarium fill](../game/art/16_logistics/collection/1482_aquarium_fill.glb) | [0303 goldfish aquarium](../game/art/03_cargo/liquids/0303_goldfish_aquarium.glb) | Fill an aquarium | Tap, MainValve |
| [1483 orchard packing belt](../game/art/16_logistics/collection/1483_orchard_packing_belt.glb) | [0267 apple bushels](../game/art/03_cargo/farm/0267_apple_bushels.glb) | Sort orchard baskets | PackRoller0, PackRoller1, Stop |
| [1484 chilled dairy](../game/art/16_logistics/collection/1484_chilled_dairy.glb) | [0263 milk churns](../game/art/03_cargo/farm/0263_milk_churns.glb) | Collect chilled milk | Hatch |
| [1485 timber bunks](../game/art/16_logistics/collection/1485_timber_bunks.glb) | [0277 timber bundle](../game/art/03_cargo/construction/0277_timber_bundle.glb) | Lift a timber bundle | DogLeft, DogRight |
| [1486 parcel sorter](../game/art/16_logistics/collection/1486_parcel_sorter.glb) | [0256 lightbulb box](../game/art/03_cargo/fragile/0256_lightbulb_box.glb) | Sort outgoing parcels | Sorter |
| [1487 loft freight lift](../game/art/16_logistics/transfer/1487_loft_freight_lift.glb) | [0230 grand piano](../game/art/03_cargo/furniture/0230_grand_piano.glb) | Send a piano to a loft | Lift |
| [1488 pallet shuttle](../game/art/16_logistics/transfer/1488_pallet_shuttle.glb) | [0273 brick pallet](../game/art/03_cargo/construction/0273_brick_pallet.glb) | Bring brick pallets to the apron | Shuttle |
| [1489 quayside sling](../game/art/16_logistics/transfer/1489_quayside_sling.glb) | [0306 water tote](../game/art/03_cargo/liquids/0306_water_tote.glb) | Sling cargo across the quay | Slew, Basket |
| [1490 straddle hoist](../game/art/16_logistics/transfer/1490_straddle_hoist.glb) | [0288 field generator](../game/art/03_cargo/industrial/0288_field_generator.glb) | Transfer a field generator between lanes | Traveler, Cradle |
| [1491 ice gondola](../game/art/16_logistics/transfer/1491_ice_gondola.glb) | [0337 ice statue](../game/art/03_cargo/oversized/0337_ice_statue.glb) | Receive an alpine ice sculpture | Gondola |
| [1492 field lock](../game/art/16_logistics/transfer/1492_field_lock.glb) | [0314 giant magnet](../game/art/03_cargo/hazardous/0314_giant_magnet.glb) | Lower the research magnet into a field lock | Lock, North, South |
| [1493 weighbridge](../game/art/16_logistics/transfer/1493_weighbridge.glb) | — | Weigh a truck and load | Pan, Needle |
| [1494 canyon winch](../game/art/16_logistics/recovery/1494_canyon_winch.glb) | — | Recover a truck by the hitch | Drum, Hook |
| [1495 tilt recovery bed](../game/art/16_logistics/recovery/1495_tilt_recovery_bed.glb) | — | Tip a disabled truck onto a recovery bed | Tilt |
| [1496 rain ring](../game/art/16_logistics/recovery/1496_rain_ring.glb) | — | Rinse road mud from the truck | Rinse |
| [1497 tire cart](../game/art/16_logistics/recovery/1497_tire_cart.glb) | — | Swap a blown tire | Spindle |
| [1498 lightning fuel](../game/art/16_logistics/recovery/1498_lightning_fuel.glb) | — | Refuel beside the island | Hose |
| [1499 tow call box](../game/art/16_logistics/recovery/1499_tow_call_box.glb) | — | Call the tow dispatcher | — |
| [1500 rosehill cake dais](../game/art/16_logistics/recovery/1500_rosehill_cake_dais.glb) | [0210 wedding cake](../game/art/03_cargo/edible/0210_wedding_cake.glb) | Present the wedding cake | Dais |
