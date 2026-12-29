# Garage assembly guide

[All 185 parts](books/02_parts.md) · [Original and revised models](comparison/02_parts/README.md) · [Wheel swaps](WHEEL_FIT.md) · [Cargo fit](CARGO_FIT.md) · [Godot assembly code](../game/inspection/workshop.gd)

![A ladder-frame truck assembled from individual parts](gallery/orchard.jpg)

## Build a vehicle from parts

Open the game folder in Godot 4 and wait for import. In a Node3D script, use the library to create a build at native scale. Here the truck uses chain wheels, an inline four and the orchard rack.

```gdscript
const Library := preload("res://inspection/library.gd")
const Workshop := preload("res://inspection/workshop.gd")
const Motion := preload("res://inspection/motion.gd")
var art := Library.new()
var shop := Workshop.new(art)

func _ready() -> void:
    var build := shop.build(27, 58, 70)
    if build.is_empty():
        return
    add_child(build.root)
    Motion.pose(build.power, art.assets[58], "Crank", 67.0)
```

The [frame](../game/art/02_parts/structure/0140_ladder_frame.glb) has a sliding rear carriage. The bed's `base_length` determines the slide. Rear hubs, suspension seats and body travel with it. The assembly aligns the four spring units (0045), fits the cab (0141), adds a basket (0142) unless the fourth argument is false, mounts the engine on its cradle, and seats the bed on the carriage. Ride height follows the mounted tires. Left wheels are rotated about the vertical axis so their outer faces point away from the chassis.

* **Wheels** 0025, 0026, 0027, 0028, 0030, 0032, 0038 or 0040
* **Power** Any one of 0057–0066
* **Beds** Any one of 0067–0081

These choices make 1,200 assemblies. The dictionary holds references named `root`, `cab`, `power`, `bed`, `rack`, `tires` and `shocks`. Free the root to remove the assembly. Use a part's own root when posing. For example, use `build.tires.L1` for that wheel’s Spin pivot. Multiple wheels share pivot names. The reference build has no steering or suspension solver.

## Use a finished truck

![Four mounted winter accessories](gallery/winter.jpg)

```gdscript
var truck := art.instance(1)
add_child(truck)
for id in [165, 167, 170, 174]:
    var part := shop.install(truck, 1, id)
    if part == null:
        push_warning("Unsupported part " + str(id))
```

An `install` record specifies the carrier ID and matching host and plug sockets. Check the [parts index](../game/catalog/02_parts.json) before freely mixing pieces. Three groups have also been checked for contact with one another at rest.

| Set | Part IDs |
|---|---|
| Plow and rails | 0165, 0167, 0170, 0174 |
| Rally build | 0163, 0168, 0169, 0178 |
| Street build | 0162, 0173, 0171, 0179 |

* Use `shop.can_swap(1, 26)` and `shop.swap(truck, 1, 26)` for a full wheel set. The factory wheels stay hidden until `shop.restore(truck)`. The original local position and visibility are restored. Wheel swaps can affect hitch height. Couple trailers at stock ride height.
* Attach trailers 0082–0089 or 0091–0095 to pickup 0001. The wide flat rack 0090 uses the fifth wheel on 0013. Use `shop.couple(tractor, 13, 90, -14.0)` and keep the returned trailer reference to mount cargo. Yaw is clamped to ±45°. Each tow pairing was sampled every 5° on level ground.
* To carry the full milk set, place 0263 on the deck of 0001 with [Loadout.mount](../game/inspection/loadout.gd) and call `shop.secure_milk(truck)` once. The four net corners match the tie points on that pickup. Other loads need their own net fit.
* Use [LibraryMotion](MOVING_PARTS.md) for mechanisms. Parts may expose independent pins or a linked control such as the steam crank. For a folding sequence, use the order in `fold_order`, then reverse it to unfold.

![Folding doors and sliding drawers](gallery/storage.jpg)

## Check changes

Run these commands from the repository root. The Blender checks use triangles from the distributed GLBs. `fit_shop.py` checks the common interfaces between independently selectable parts. `sweep.py` checks the listed rigid pivots against fixed bodywork. `sequence.py` checks moving panels against one another in assembly order. `drive_check.py` samples the steam linkage and belt drives at 48 crank positions.

```sh
python authoring/rim_fit.py
python authoring/loadout.py
for check in fit_shop coupling crossfit accessories sweep sequence drive_check
do
    blender -b -t 2 --factory-startup --python-exit-code 1 -P "authoring/$check.py" --
done
godot --headless --path game -s inspection/check_workshop.gd
godot --headless --path game -s inspection/check_motion.gd
godot --headless --path game -s inspection/check_loadout.gd
```

Append `-- --packed` after each Godot command to repeat on imported scenes. These tests cover selected poses and interfaces. They do not certify all combinations under load, simulate material strength, or account for travel beyond the indicated ranges.
