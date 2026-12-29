# Delivery cargo

[180 models](books/03_cargo.md) · [Original and revised views](comparison/03_cargo/README.md) · [Which loads fit](CARGO_FIT.md) · [Editable packs](../authoring/blends/03_cargo) · [Asset records](../game/catalog/03_cargo.json)

![Bluebell pickup carrying the wedding cake](gallery/cake-drive.jpg)

## Start with a loaded pickup

In a Godot Node3D, after the first import, use the same ID to select both the scene and the record. This creates the parked display. Use the pose controls only when there is room to move.

```gdscript
const Library := preload("res://inspection/library.gd")
const Placement := preload("res://inspection/loadout.gd")
const Pose := preload("res://inspection/motion.gd")
const Water := preload("res://inspection/liquid.gd")
const Fabric := preload("res://inspection/fabric.gd")

func show_tank() -> void:
    var db := Library.new()
    var pickup := db.instance(1)
    var tank := db.instance(303)
    add_child(pickup)
    if not Placement.new().mount(pickup, 1, tank, db.assets[303]):
        tank.free()
        return
    Pose.pose(tank, db.assets[303], "Goldfish_1", 13.0)
    Pose.pose(tank, db.assets[303], "Tail_1", -15.0)
    Water.tilt(tank, db.assets[303], Vector2(0.4, -0.6))
```

`mount` will leave unsupported loads unparented. It centers the actual bounds on the carrier. A small Y allowance clears raised fasteners below the footprint. It applies the listed yaw, including a half turn on the wedding cake, to suit the rear chase view. Consult the [deck table](CARGO_FIT.md) before opening a door or moving a load. The table covers the parked configuration. It does not rate mass, stability, bending strength or restraints.

[![Wedding cake comparison](gallery/wedding.jpg)](gallery/wedding.jpg)

### What can move

The 87 cargo models with a `motion` record have 175 controllable joints between them. Pass the model root, its record and a node name to `Pose.pose`. Angles use degrees and slides use metres in local Godot space. `Pose.reset` returns that instance to rest. See [moving parts](MOVING_PARTS.md) for units, drive ratios and custom axes. Keep nested objects under their parent when lifting or rotating an assembly. The exported scenes are useful at rest with no script.

| IDs | Handling and pose notes |
|---|---|
| 0210–0229 | On 0210 leave `Tier_1` at zero while the travel straps are fitted. Hide `Harness` for the plated cake. Parent motion carries the smaller tiers and the couple. Lift a pie from 0216, the slice from 0211 or the lid on 0226. Remove the shallow basket from 0218 after unloading. |
| 0230–0245 | On the grand piano adjust `Lid` and let the stay follow. For 0245 use `Tambour` from 0 to 0.281 m to roll the ten slats into the return track. The drawers have separate pivots. Mattress removal starts at the top, with `Mattress_5`. |
| 0246–0260 | The chandelier hangs from `Mount_Hang`. Preserve the world transform of `Chandelier` when removing the gantry. The service, porcelain stack, snow globe and sign have separate cups, plates, snow and travel feet. |
| 0261–0272 | Seat the bale on its chocks. Carry the six churns on pickup 0001 and fit net 0123 with [the workshop helper](GARAGE.md). Remove the net before lifting the lids. Upper egg trays, beehive roof, cheese press and coop ramp have separate controls. |
| 0273–0302 | Use the slots on the building loads and machine skids. For 0280 lift `Upper` off `Lower`. On 0290 the carriage turns the traverse handwheel. On 0292 the bowl spins about its inclined spindle inside the tipping frame. |
| 0303–0312 | The aquarium, cistern and fishbowl accept a water pose. Their meshes and markers are separate from the water shader. Fish and tails use nested pivots. Switch off the aquarium harness for a home display. |
| 0313–0324 | Remove the pan and spoon from the giant magnet or make them children of a moving prop. On 0322 the inner heart and rotor turn within the gimbal. The glowing drum, coals and lights use emissive materials. |
| 0325–0339 | 0325 fits the keel rollers on 0087. 0333 has separate azimuth and elevation axes. The tram wheel treads match the rail heads on 0690. Use the exact same jaw control on 0334 and the full fossil mount 0383. |
| 0340–0349 | Carry the harp on its removable shoes. The cello on its stand fits the small clubhouse cart when turned around and moved back 74 mm. The gong striker comes off its clips. |
| 0350–0359 | The telescope slides, the microscope turret and stage have separate controls, and each mass on the seismic recorder swings independently. Keep the guard on the centrifuge while posing its rotor. |
| 0360–0369 | Open the wardrobe doors separately. The lantern bail, floating shard, mimic jaw, mirror insert and suspended cauldron can move. The time machine links the two hands at a 12 to 1 ratio. |
| 0370–0379 | Drive the toaster with `Lever`. The slices move with it. Release the fourteen bowling balls by their individual pivots. Lift the chairs vertically in the order in `unstack`. For the bull, pose the turntable first. |
| 0380–0389 | Start with tractor 0013 and the full-width 0090 rack. The farmhouse roof, boat supports, saucer bubble, rocket cradle and turbine saddles can be hidden. On the bell pose `Clapper` relative to `Bell`. Spin the fishing net with `NetDrum`. |

## Water and flexible surfaces

![Goldfish tank in Godot](gallery/aquarium-godot.png)

`Water.tilt` accepts a Vector2 gradient. It limits the corner rise to each asset’s `liquid.max_rise`. `Water.reset` returns the original surface overrides and culling margin. The tank crest follows the same slope as the water.

`Fabric.press(trampoline, db.assets[377], 0.5)` depresses the central fabric and `Mount_Center` by half the 277 mm stroke. The outer stitches and the springs remain in place. `Fabric.reset(trampoline)` restores the selected instance. Both controls are visual. Set any acceleration response, timing or contact behavior separately.

![Trampoline center and four points on the coaster in Godot](gallery/moving-cargo.jpg)

On 0388, move `Travel` from 0 to −1.381 m. Its child `Car` turns through 360 degrees while crossing from one end of the helix to the other. At −0.6905 m the car is inverted. Keep the original part hierarchy and drive only `Travel`. The seats and restraints move with the car. The wheel meshes follow the rails without individual spin.

## Forklift, boat and wide trailer

![Churns and fitted cargo net](gallery/milk.jpg)

For the 35 cargo skids and eight containers marked `fork_shoes`, align the asset root with `Mount_PalletRoot` on either 0020 or 0098. Both sets of forks enter the same channels. The seven checked approach distances range from 1.518 m in front of the root to fully seated. Use the [garage guide](GARAGE.md) for loading equipment.

![Lobster boat seated on the trailer](gallery/marina.jpg)

For the lobster boat call `Placement.new().mount(bunk, 87, boat, db.assets[325])`. The helper aligns `Mount_Keel` with the trailer’s `Mount_Load` and hides the timber cradle. Detach the boat from its parent before moving it to an ordinary deck. The helper restores the cradle on the new mount.

![A full fossil skeleton on the flat rack](gallery/dinosaur.jpg)

The ten largest loads have their own measurements in the output of `heavy_check.py`. With both side extensions fitted, the farmhouse has 70 mm per side on trailer 0090. Leave the trailer wings in place. Allow more road and overhead clearance than the tractor alone needs.

## More views

| Small and careful | Heavy and awkward |
|---|---|
| [Clubhouse cart and cello](gallery/cello.jpg) | [Moving a farmhouse](gallery/farmhouse.jpg) |
| [Preserves and fruit](gallery/preserves.jpg) | [Magnet and cookware](gallery/magnet.jpg) |
| [Fish and tank](gallery/goldfish.jpg) | [Crystal chandelier](gallery/crystal-run.jpg) |
| [Furniture opened](gallery/furniture.jpg) | [Machine tools](gallery/machine-shop.jpg) |
| [Museum collection](gallery/haul.jpg) | [Landscape painting](gallery/valley.jpg) |
| [Midnight deliveries](gallery/midnight.jpg) | [Observatory dome](gallery/observatory.jpg) |

## Recheck the assets

Run these commands in the repository root. The mesh checks use the distributed GLBs. Run the fit generator first when a deck, a fitting or any load changes.

```sh
python authoring/audit.py --only cargo
python authoring/loadout.py
for job in deck_check crossfit cake_check machine_check coaster_check fish_check boat_check rail_check heavy_check tambours sweep
do
    blender -b -t 2 --factory-startup --python-exit-code 1 -P "authoring/$job.py" -- || exit 1
done
blender -b -t 2 --factory-startup --python-exit-code 1 -P authoring/heavy_check.py -- --all
blender -b -t 2 --factory-startup --python-exit-code 1 -P authoring/check_native.py -- cargo
godot --headless --path game -s check.gd -- 03_cargo 180
for job in motion loadout liquid fabric
do
    godot --headless --path game -s "inspection/check_$job.gd" || exit 1
done
```

Append `-- --packed` to the Godot checks after the editor imports the project. `deck_check` checks triangle intersections at the fitted height with a 0.05 mm separation to distinguish intended surface contact. `heavy_check --all` checks the rack against the parked tractor at 21 angles per load. Motion checks use sampled poses. Test dynamics and the full loading path in the target scene.
