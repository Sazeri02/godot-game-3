# Street and countryside props

[Browse all 160](books/08_street.md) · [Before and after](comparison/08_street/README.md) · [Catalogue](../game/catalog/08_street.json) · [Godot helper](../game/inspection/street.gd)

![Morning market](gallery/market-morning.jpg)

Open [street_view.tscn](../game/inspection/street_view.tscn) in Godot 4. Select the root and choose a **View**, then run the scene with **F6**. Change **Pose** to re-stage the vehicle, crane, chair, bell or other moving assembly in views that use it. **At Night** switches the lighting. Run again after edits. The photographs here are rendered in Godot 4.8 Compatibility using the GLBs, scene lights, a ground plane and the supplied assembly scripts.

## A first street corner

```gdscript
extends Node3D

const Library := preload("res://inspection/library.gd")
const Street := preload("res://inspection/street.gd")
const Motion := preload("res://inspection/motion.gd")

var kit := Street.new(Library.new())

func _ready() -> void:
    var rack := kit.prop(908, true)
    add_child(rack)
    kit.park(rack, 1, false, true)
    kit.park(rack, 3, true, true)

    var signal := kit.prop(884, true)
    add_child(signal)
    signal.position = Vector3(4, 0, 0)
    kit.lights(signal, "Stop")

    var lockers := kit.prop(914, true)
    add_child(lockers)
    lockers.position = Vector3(-4, 0, 0)
    var shelf := kit.locker(lockers, 7, true)
    if shelf:
        print(shelf.global_position)
```

Use the same library instance for props and their surroundings. Assets use metres, Y up, and local +Z facing the viewer. Look up the record via `kit.record(model)`. For a named mount use `Street.marker(model, "Seat")` or the corresponding name in `anchors`. Contact points are stored in model space. Read the marker’s global transform after placing or posing an instance.

* `kit.prop(id)` returns a visual model. Pass `true` as the second argument to install the authored static colliders or call `kit.solid(model)` once later. 155 models include simple bounds. Wires, suspended string lights, maize and squash rows, and the kite have none.
* Colliders follow the named rigid parts. Set a pose before the next physics tick. Dynamic loads, suspension and physical interactions need your own bodies and logic. Decorative foliage, fabric, ropes, water and small fittings can extend beyond these simplified shapes.
* `Motion.pose(model, kit.record(model), key, value)` uses degrees for rotation and metres for travel. Consult `motion` for the stop positions. Start from a known reference with `Motion.reset(model)`. Use dedicated calls below to reset the entire folding chair, hay roll or a transferred piece.
* `kit.collect(model, hand)` moves a designated piece to another node while preserving the world pose. Both must be in the tree. Move the item from there. `kit.restore(model)` returns it to its original parent and exact pose. Keep those nodes alive. One transfer at a time per source.

## Riverton

| Range | What fits together | Godot views |
|---|---|---|
| 0860–0879 | Twenty signs with original printed diagrams and legible destination names. Approach from local +Z to see the front. | [Riverton](gallery/welcome-to-riverton.jpg) · [Approach](gallery/road-sign-test.jpg) |
| 0880–0889 | Lanterns and road signals. The floodlight can tilt. Fit 0889 between two eyes using `kit.festoon(a,b)`. The points are relative to the parent receiving the returned node. | [Traffic](gallery/orchard-lane.jpg) · [Dusk](gallery/miette-after-dark.jpg) |
| 0890–0899 | Telephone lines, transformer, pylon, water and electric utilities. `kit.wires(a,b,tier,end_tier)` joins the ordered insulators of sibling poles. Add the returned cable assembly beside both poles. | [Crossarm](gallery/overhead-wires.jpg) |
| 0900–0911 | Benches, stops, clock, telephone kiosk and café. `kit.park(rack, space, reverse)` adds 0930 to one of four spaces on 0908 and rejects an occupied bay. | [Quay](gallery/riverton-quay.jpg) · [Bicycles](gallery/bakery-bike-rack.jpg) · [Coffee](gallery/coffee-at-miette.jpg) |
| 0912–0919 | Post boxes, newspaper dispenser, recycling and refuse. `kit.locker(model, number, open, size)` checks a parcel’s full dimensions and returns a shelf marker for doors 01–16. | [Collection](gallery/riverton-parcels.jpg) |
| 0920–0931 | Park furniture, play equipment, bicycle and sundial. `kit.seat(model, index)` returns the sitting frame with +Z as the gaze direction. Index starts at zero. The frame follows its moving part. | [Fountain](gallery/three-carp-fountain.jpg) · [Swings](gallery/pendulums.jpg) |
| 0932–0939 | Stalls, handcarts and weighing scales. Drive `Yoke` on 0939 to keep both pans level as the beam tips. | [Market](gallery/market-morning.jpg) · [Flowers](gallery/market-carts.jpg) |

![Signals in the evening](gallery/riverton-signals.jpg)

For 0884 the vehicle states are `Stop`, `Wait`, `Go` and `Hold`. Only Stop displays a walking person. Hold keeps the vehicle signal red and asks pedestrians to wait. For 0885 use Stop, Wait or Go. Most other lights accept `On` or `Off`. Use `kit.lights(model, state, false)` for emissive surfaces without local lighting. This changes one instance. [See the lens test](gallery/signal-colours.jpg).

## From the farm to the lake

![Hay wagon behind the pickup](gallery/on-the-farm.jpg)

* **0940–0949.** `kit.water(model, filled, running)` switches on the basin and spray layers where present on 0920, 0927 and 0940. Add a fence section with `kit.fence(gate, side, degrees)`. Use −1 or +1. The returned bay can be extended, sharing the joining post. Couple 0944 to 0001 with [the workshop helper](GARAGE.md). Use `kit.stock(wagon, 261, 269)` for the two cargo stations, 0 for an empty station, or `kit.stock(wagon, 0, 0, true)` to restore the hay. Both stations take 0261–0269. [Ranch](gallery/buttercup-ranch.jpg) · [Roundtrip](gallery/on-the-farm.jpg)
* **0950–0959.** `kit.unroll(model, metres)` changes the radius, laid length and private collision shapes of 0950. Pass 0 to rewind. On 0951–0959, `kit.pick(model, basket)` detaches one piece at the Harvest marker. Use the record’s `crop.exit` direction in model space and `crop.release` distance to move it clear. [Allotment](gallery/kitchen-garden.jpg) · [Straw](gallery/wheat-harvest.jpg)
* **0960–0969.** `kit.moor(pier)` adds two sets of fenders, a rescue station, rods and mooring bitts to 0969. Update the meter with `kit.litres(pier, amount)`. Use `kit.tide(model, level)` for the channel marker, tide staff or pontoon. The height is relative to its parent. `kit.life_ring(station, hand)` removes the ring from 0967. [Gull](gallery/gull-marine.jpg) · [Minnow](gallery/minnow.jpg) · [Landing](gallery/net-loft.jpg)
* **0970–0979.** `kit.hang(chair, a, b, fraction)` attaches the chairlift to an inclined cable and keeps its seats level. Set the safety bar separately. Collect skis, the snowman's letter, the aid bag or a tube from 0970, 0974, 0977 or 0979. Fully open Door before removing or returning the bag. [Letter](gallery/special-delivery.jpg) · [Patrol](gallery/ski-patrol.jpg) · [Summit](gallery/pine-run.jpg)
* **0980–0989.** `kit.furnish(tent)` installs the lantern and sleeping roll. `kit.fold(chair, amount)` collapses the chair from 0 to 1 and keeps the feet level. Call `kit.lights(fire, "Off")` to douse a fire ring or barbecue. Open Lid before taking out the food. Use `kit.launch(stand, river, destination, heading)` for the dinghy on 0965 or the canoe on 0989. Use a position on the water surface in the new parent's coordinates. Heading is in radians. Return either with `kit.restore(stand)`. [Kindling](gallery/campfire.jpg) · [Midsummer](gallery/midsummer.jpg) · [LoonLake](gallery/loon-lake.jpg)

![Lantern and fire ring at the tent](gallery/campfire.jpg)


## Red Rock and the equipment yard

![The mine cars on 0690](gallery/red-rock-rail.jpg)

Put the ore cart on a child node of the track. Distance is in metres from the beginning of the selected rail course. The helper aligns both axles and turns the wheels. It rejects a road course or a position beyond the track.

```gdscript
const Routes := preload("res://inspection/routes.gd")

func siding() -> void:
    var tracks := Routes.new(kit.library)
    var track := tracks.segment(690)
    add_child(track)
    var cart := kit.prop(991)
    track.add_child(cart)
    kit.roll_cart(cart, tracks, "Main", 6.0)
```

| IDs | Example | Godot views |
|---|---|---|
| 0990–0999 | Use `Motion.pose(jack, kit.record(jack), "Crank", 115.0)` on 0992. The crank, connecting rod, walking beam, bridle and telescoping rod follow one four-bar mechanism. Remove ore from 0991 or a tray from 0993 with `collect`. Stop 0999 with `kit.wash(sluice, false)` before taking the pan. | [RedRock](gallery/red-rock.jpg) · [Fairlead](gallery/red-rock-rail.jpg) · [Assay](gallery/assay.jpg) |
| 1000–1003 | `kit.aim_sun(panel, to_sun)` expects a world direction toward the sun. Tilt stops at 12 degrees above the horizon. Set Wind and Cups independently on 1001. Use Safe, Key or Test with `kit.console` on 1002. Lift Dome from 1003 via `collect` to see Scanner. | [Cirrus](gallery/cirrus.jpg) |
| 1004–1007 | `kit.rinse(shower, true)` lowers the pull ring and shows the sprays. Take Carrier from 1005 and use the four pipe mouth markers on 1006. Slide ReaderWest from 0 to 3.036 m on 1007. ReaderEast follows it. Set both sides with `kit.lights(gate, "Go")`. | [Cleanroom](gallery/field-equipment.jpg) · [Customs](gallery/inspection.jpg) |

![Laboratory delivery](gallery/inspection.jpg)

## Wedding and festival

![The cake arrives](gallery/rose-garden.jpg)

* **1008–1010** use the pinks from 0210. Swing Bell on the arch. Collect the flowers on 1009. Each row of 1010 accepts four seated figures. [RoseGarden](gallery/rose-garden.jpg) · [BestSeat](gallery/best-seat.jpg)
* **1011–1014** include raised pennants, a parquet floor, the photo booth and balloons. Feed the pennant poles' Left and Right markers to `festoon`. On 1013 use `kit.curtain(booth, 1.0)` to open all five moving panels, switch the flash with `lights`, and take PrintOut with `collect`. The print is an illustration. Rotate Bundle on 1014 to lean the bunch. [Snapshots](gallery/snapshots.jpg)
* **1015–1019** finish the set. Bass moves both speaker cones. The beaters on 1016 can be moved separately. `kit.place_kite(kite, point, basis)` puts Tow on a parent-space point. Add a line if desired. `kit.burst(rack, amount)` stages five sprays from hidden at 0 to full at 1. Use the origin and aim markers in `confetti` for custom effects. Use Finish on 1019 for a timing line. [LastDance](gallery/last-dance.jpg) · [Finish](gallery/finish.jpg)

## Road openings

Align the Passage marker with the path centre at road level. These dimensions describe a clear rectangle. Allow extra clearance on an approach slope and for the width of a turning load. For 0997 cut the road bed to the record’s `cutout` dimensions. Its deck collider bridges the gaps between the grating bars.

| Asset | Width (m) | Height (m) |
|---|---:|---:|
| 0885 overhead signals | 9.310 | 4.570 |
| 0941 ranch gate | 6.293 | 4.412 |
| 0997 cattle grid | 5.772 | 4.611 |
| 1007 inspection | 3.490 | 4.100 |
| 1008 wedding arch | 3.382 | 3.773 |
| 1011 pennants | 8.166 | 4.124 |
| 1019 finish banner | 8.064 | 4.278 |

## Verify changes

The Blender test reads the exported GLBs in Godot coordinates. It samples moving assemblies, loads, seats and clearances, including 129 positions in each direction per opening for 0001 carrying 0210. Godot checks the emitted colours, pose updates, wire fittings, launch and return, transfers, contact rays and paired mechanisms. Tests use discrete poses. Before accepting new cargo or a faster route, test the intended path with that assembly.

```sh
blender -b --factory-startup --python-exit-code 1 -P authoring/street_check.py
blender -b --factory-startup --python-exit-code 1 -P authoring/rail_check.py
godot --headless --path game -s inspection/check_street.gd
godot --headless --path game --import
godot --headless --path game -s inspection/check_street.gd -- --packed
godot --rendering-method gl_compatibility --resolution 864x540 --path game -s inspection/check_signals.gd
```

The last test needs a rendered viewport. It checks the actual displayed colours on 0884 and 0885.

