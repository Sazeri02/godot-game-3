# Loading and recovery stations

[All 21 assets](books/16_logistics.md) · [Before and after](comparison/16_logistics/README.md) · [Godot inspector](../game/inspection/logistics_view.tscn) · [Rig helpers](../game/inspection/logistics.gd)

![The cake artist waits for the courier at Miette](gallery/16-miette.jpg)

Open `game/project.godot`, then open `inspection/logistics_view.tscn` and press **F6**. Use **←** and **→** to change stations, **Space** to pause, **Tab** for the wider approach and **N** to toggle night. Drag to orbit and scroll to zoom. **F** tracks the load. At the brickworks and port, **T** swaps a forklift or crane for the pickup.

The thirteen suppliers and Rosehill each have a dedicated cargo mount. Seven service stations cover weighing, towing, winching, washing, repair, fuel and dispatch. [View the yards in Godot](gallery/16-collection.jpg) · [Freight and scales](gallery/16-freight.jpg) · [Recovery and the reception](gallery/16-recovery.jpg)

## Transfer an existing load

Use a single `DeliveryLogistics` instance per library. The station can be translated and rotated. Coordinates use metres in Godot with +Y up and +Z toward the truck's front. The helper preserves the load's scale and uses the same cargo and vehicle sockets as [the deck fitter](../game/inspection/loadout.gd).

```gdscript
var bays := DeliveryLogistics.new(DeliveryLibrary.new())
var counter := bays.station(1480, true)
add_child(counter)
var pickup := bays.stand(counter)
var cake := bays.stock(counter)

# Call once per frame with the desired fraction from zero to one.
bays.handoff(counter, pickup, fraction)
# After reaching one the pickup owns the original cake.
DeliveryLogistics.release(pickup, self)
```

* `stand(station, vehicle_id, existing_vehicle)` accepts an entire rig. Omit the last two arguments to instantiate the recommended truck. `park_transform(station, vehicle_id)` gives the equivalent local transform for a vehicle parented elsewhere. In that case keep both nodes in the scene tree and pass the vehicle ID to `handoff`.
* `stock(station)` creates one display load. `receive(station, existing_item)` moves an existing matching item directly to an empty mount. `collect(station, vehicle)` loads the vehicle immediately. Invalid IDs, occupied sockets and unsuitable cargo return null.
* `handoff(station, vehicle, t, false, vehicle_id)` runs the same path toward the platform. Both directions accept arbitrary seeks. The first call captures the resting pose of any item already on the truck. Park first, with the suspension and cargo at rest.
* `operate(station, t)` samples the station's own mechanisms. Use it while displaying the load. Return to zero before calling `handoff`, which controls clearance moves itself. `recover(station, truck, t)` moves an attached pickup with the weighbridge, winch or tilt bed.
* Passing `true` to `station` adds coarse static and moving collision bodies for the structure. Movable proxies follow their parent joints. This is a scripted transfer. Loads do not simulate gravity, hydraulics or fluid flow.

## Reference frames

`Mount_Approach` remains the original pickup berth. Timber, loft freight and the gondola use `Mount_Rig` for the long vehicle. The pallet shuttle also accepts forklift **0020** at Z **4.29**, facing −Z. The gantry accepts crane truck **0011** at **(−0.087, 0, 6.45)**. The recommended vehicles below are the defaults for the helper. The F6 scene also demonstrates both specialist vehicles.

`Mount_Cargo` follows the working platform. The helper places the loaded socket 0.9 mm above it. Unfasten the aquarium hose before crossing the counter and open both timber dogs before raising the logs. On the scale and tilt bed, `Mount_VehicleSeat` and the original `Mount_Vehicle` coincide and move together. The winch eye follows the truck hitch. All 19 rinse sockets travel with the overhead bar and have local spray directions in [the catalog](../game/catalog/16_logistics.json).

| Station | Vehicle | Load | Action | Working parts |
|---|---|---|---|---|
| [1480 patisserie turntable](../game/art/16_logistics/collection/1480_patisserie_turntable.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | [0210 wedding cake](../game/art/03_cargo/edible/0210_wedding_cake.glb) | Collect a tiered cake | Stand |
| [1481 ranger sling](../game/art/16_logistics/collection/1481_ranger_sling.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | [1021 sleeping bear](../game/art/09_animals/mascots/1021_sleeping_bear.glb) | Move a sleeping bear | CallBell |
| [1482 aquarium fill](../game/art/16_logistics/collection/1482_aquarium_fill.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | [0303 goldfish aquarium](../game/art/03_cargo/liquids/0303_goldfish_aquarium.glb) | Fill an aquarium | Pressure, Float, MainValve, Tap |
| [1483 orchard packing belt](../game/art/16_logistics/collection/1483_orchard_packing_belt.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | [0267 apple bushels](../game/art/03_cargo/farm/0267_apple_bushels.glb) | Sort orchard baskets | PackRoller0, PackRoller1, Grader, Stop |
| [1484 chilled dairy](../game/art/16_logistics/collection/1484_chilled_dairy.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | [0263 milk churns](../game/art/03_cargo/farm/0263_milk_churns.glb) | Collect chilled milk | Paddle, Hatch |
| [1485 timber bunks](../game/art/16_logistics/collection/1485_timber_bunks.glb) | [0012 logging rig](../game/art/01_vehicles/heavy_duty/0012_logging_rig.glb) | [0277 timber bundle](../game/art/03_cargo/construction/0277_timber_bundle.glb) | Lift a timber bundle | DogLeft, DogRight, Roll0, Roll1, Roll2, Roll3 |
| [1486 parcel sorter](../game/art/16_logistics/collection/1486_parcel_sorter.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | [0256 lightbulb box](../game/art/03_cargo/fragile/0256_lightbulb_box.glb) | Sort outgoing parcels | Sorter, Reader |
| [1487 loft freight lift](../game/art/16_logistics/transfer/1487_loft_freight_lift.glb) | [0006 long flatbed](../game/art/01_vehicles/light_duty/0006_long_flatbed.glb) | [0230 grand piano](../game/art/03_cargo/furniture/0230_grand_piano.glb) | Send a piano to a loft | FloorHand, Lift, BrakeShaft |
| [1488 pallet shuttle](../game/art/16_logistics/transfer/1488_pallet_shuttle.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | [0273 brick pallet](../game/art/03_cargo/construction/0273_brick_pallet.glb) | Bring brick pallets to the apron | FrontAxle, RearAxle, Pinion, Shuttle |
| [1489 quayside sling](../game/art/16_logistics/transfer/1489_quayside_sling.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | [0306 water tote](../game/art/03_cargo/liquids/0306_water_tote.glb) | Sling cargo across the quay | Sheave, Slew, Basket |
| [1490 straddle hoist](../game/art/16_logistics/transfer/1490_straddle_hoist.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | [0288 field generator](../game/art/03_cargo/industrial/0288_field_generator.glb) | Transfer a field generator between lanes | TrolleyA, TrolleyB, Traveler, Cradle |
| [1491 ice gondola](../game/art/16_logistics/transfer/1491_ice_gondola.glb) | [0006 long flatbed](../game/art/01_vehicles/light_duty/0006_long_flatbed.glb) | [0337 ice statue](../game/art/03_cargo/oversized/0337_ice_statue.glb) | Receive an alpine ice sculpture | PeakB, PeakA, ValleyB, ValleyA, Gondola |
| [1492 field lock](../game/art/16_logistics/transfer/1492_field_lock.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | [0314 giant magnet](../game/art/03_cargo/hazardous/0314_giant_magnet.glb) | Lower the research magnet into a field lock | Lock, North, South |
| [1493 weighbridge](../game/art/16_logistics/transfer/1493_weighbridge.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | — | Weigh a truck and load | Pan, Needle |
| [1494 canyon winch](../game/art/16_logistics/recovery/1494_canyon_winch.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | — | Recover a truck by the hitch | Drum, Hook |
| [1495 tilt recovery bed](../game/art/16_logistics/recovery/1495_tilt_recovery_bed.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | — | Tip a disabled truck onto a recovery bed | Tilt, Capstan |
| [1496 rain ring](../game/art/16_logistics/recovery/1496_rain_ring.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | — | Rinse road mud from the truck | Rinse |
| [1497 tire cart](../game/art/16_logistics/recovery/1497_tire_cart.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | — | Swap a blown tire | Tray, Pressure, Spindle |
| [1498 lightning fuel](../game/art/16_logistics/recovery/1498_lightning_fuel.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | — | Refuel beside the island | Meter, Hose |
| [1499 tow call box](../game/art/16_logistics/recovery/1499_tow_call_box.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | — | Call the tow dispatcher | Beacon, Receiver |
| [1500 rosehill cake dais](../game/art/16_logistics/recovery/1500_rosehill_cake_dais.glb) | [0001 bluebell pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | [0210 wedding cake](../game/art/03_cargo/edible/0210_wedding_cake.glb) | Present the wedding cake | Dais |

![The couple receives the same cake at Rosehill](gallery/16-rosehill.jpg)

## Recheck a change

The [review entry point](../authoring/review/logistics.py) uses shared [machinery](../authoring/dock16.py) and separate modules for [collection](../authoring/collect16.py), [transfer](../authoring/transfer16.py) and [recovery](../authoring/recovery16.py). Rebuild the related GLBs and catalog before checking them.

Run these commands from the repository root. The last two use imported resources. For standalone GLB checks, use `-- --raw` instead of `-- --packed`.

```sh
python authoring/stations.py
blender -b -t 1 --factory-startup --python-exit-code 1 -P authoring/logistics_check.py
godot --headless --path game -s inspection/check_logistics.gd -- --packed
godot --headless --path game -s inspection/check_logistics_views.gd -- --packed
```

The [static test](../authoring/stations.py) checks 38 placements against triangles and looks for a supporting surface. The [Blender sweep](../authoring/logistics_check.py) samples the mechanisms and 16 transfer paths against the actual meshes. Sampling can miss contacts between steps. The [Godot checks](../game/inspection/check_logistics.gd) cover repeated and out-of-order seeks, cable endpoints, load identity, vehicle mounting, contact queries and release. The [viewer test](../game/inspection/check_logistics_views.gd) accepts `--capture <directory>` on a display and an optional `--ids 1480,1488,1490`.

![Forks entering the brick pallet at the end of the shuttle](gallery/16-brickworks.jpg)
