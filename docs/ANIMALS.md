# Wildlife, animal cargo and companions

[All 45 models](books/09_animals.md) · [Before and after](comparison/09_animals/README.md) · [Catalogue](../game/catalog/09_animals.json) · [Godot helper](../game/inspection/animals.gd)

![The sleeping bear on the road](gallery/sleepy-bear-pass.jpg)

Open [animal_view.tscn](../game/inspection/animal_view.tscn), select the root and choose a **View**. Run with **F6**. Disable **Demonstrate** and set **Pose** between 0 and 1 to inspect a particular moment. The images below are Godot 4.8 Compatibility renders. The examples use a ground or water plane, inspection lights and other models from this library.

## Place and pose a courier

```gdscript
extends Node3D

const Library := preload("res://inspection/library.gd")
const Animals := preload("res://inspection/animals.gd")
const Motion := preload("res://inspection/motion.gd")
var library := Library.new()
var animals := Animals.new(library)

func _ready() -> void:
    var dog := animals.animal(1058, true)
    add_child(dog)
    var start := dog.transform
    var metres := .23
    var row := animals.record(dog)
    dog.transform = start.translated_local(Animals.stride_axis(row) * metres)
    animals.walk(dog, metres)
    animals.cycle(dog, .32)
    animals.blink(dog, .15)
```

* The GLBs contain rigid mesh parts and named markers. The pose functions drive those parts directly. Import the scripts and catalogue along with the GLBs to use these procedures. Your scene controls movement, timing, routes and interaction.
* Positions are in metres. Godot uses Y up and these animals face local +Z. Use `animals.animal(id)` for a visual instance. The optional second argument installs simple contact shapes on the body and selected joints. When using these, change poses in physics time. The proxies leave out extremities such as ears, feathers and whiskers.
* For 30 walkers, pass signed distance in metres to both the root and `walk`. Keep the start transform separate. The leg solver plants each sole for 56% of its stride and counter-rotates the ankle. `stride_axis` handles the sideways crab. Use a flat floor or adapt the target contact points to your terrain.
* `animals.cycle(model, phase)` plays authored gestures for 29 animals and a special breathing motion on the bear. Phase advances one turn per cycle. For individual gestures call `Motion.pose(model, row, part, value)` with a named stop in `row.motion`. Rotations use degrees and slides use metres. `Motion.reset(model)` restores the local poses.
* `animals.blink(model, amount)` closes the eyes from 0 to 1. The lid follows the head tilt. For the joey use `"JoeyEyes"` as the third argument. Find a gaze point on a head with `Animals.marker(model, "Look")` where present. Read a marker's global transform after posing.
* `animals.hop(roo, fraction, start_transform)` for 1044 moves the root and the haunches from takeoff to touchdown. Set the fourth argument to false for the vertical arc only.

## Carry a sleeping bear

```gdscript
var pickup := library.instance(1)
add_child(pickup)
var bear := animals.carry(pickup, 1, 1021)
if bear:
    animals.sleep_cycle(bear, .5)
```

The padded frame stays on the deck. The bear faces the tailgate and the chest rises up to 24 mm. Use the same mounting call on trailer 0086 with 1020, 1022, 1023, 1025, 1026 or 1027. Each uses a separate stall offset. Fit one animal per empty trailer. Keep the legs in their neutral position during transport.

![Sleeping bear and cushion](gallery/gentle-cargo.jpg)

* **Removable items** — Place the animal and a receiving node in the scene. With the animal at rest call `animals.pick(model, label, receiver)`. Labels are `Freight_L` and `Freight_R` on 1027, `Carpet_L` and `Carpet_R` on 1048, and `Letter` on 1058. The bundle lifts free before transfer. Keep the owner and receiving node alive. `animals.restore(model)` puts it back. Transfer one bundle at a time per animal.
* **Aquarium** — On tank 0303, `animals.stock(tank, slot)` replaces one of the three original fish with 1050 at the correct size and heading. Slot numbering starts at 1. Keep the returned fish and call `animals.tank_pose(fish, yaw_degrees, phase)` to turn and undulate it. `animals.unstock(fish)` frees that fish and restores the original. Each tank keeps its own occupants.
* **Shore** — On an animal with a `waterline` field use `animals.waterline(model, surface_height)` to put it at the parent-space water level. Pass false as the third argument and supply the bank height to bring a walking bird ashore. This is a placement helper. Floating forces and waves belong to the caller.
* **Wings** — For 1060–1063 use `animals.flight(model, extension, phase)`. Increase extension from 0 to 1 to turn the wrists, fan out the feathers and trail the feet. Phase drives the wing beat. Position the body in the air and allow space for the full span. Resume walking after folding. The bat 1064 uses its own membrane stroke through `cycle`.

![Three moving fish in the aquarium](gallery/three-comets.jpg)

## View index

| Animals | Select a view in Godot |
|---|---|
| Sheep and sleeping bear | [SleepyPass](gallery/sleepy-bear-pass.jpg) · [GentleCargo](gallery/gentle-cargo.jpg) · [Buttercup](gallery/buttercup-sheep.jpg) |
| Cow, piglet, hen, goat, pony, donkey and rabbit | [Pasture](gallery/barnyard.jpg) · [Paddock](gallery/paddock.jpg) · [RuralPost](gallery/rural-post.jpg) · [Coop](gallery/hens-and-rabbits.jpg) |
| Mallards and goose | [Millpond](gallery/millpond.jpg) |
| Stag, moose, fox, raccoon, wolf, squirrel, badger, hedgehog and beaver | [Antlers](gallery/antlers.jpg) · [Foxglove](gallery/foxglove.jpg) · [Timber](gallery/timber.jpg) · [Acorn](gallery/acorn.jpg) · [Sett](gallery/sett.jpg) · [Riverbank](gallery/riverbank.jpg) |
| Elephant, giraffe, kangaroo, panda, zebra, ostrich, llama, camel and crocodile | [Acacia](gallery/acacia.jpg) · [Outback](gallery/outback.jpg) · [Panda](gallery/panda.jpg) · [Runners](gallery/runners.jpg) · [Barranca](gallery/barranca.jpg) · [Caravan](gallery/caravan.jpg) · [Swamp](gallery/swamp.jpg) |
| Goldfish and the aquarium pickup | [NewTank](gallery/aquarium-delivery.jpg) · [Comets](gallery/three-comets.jpg) |
| Reef shark, sea turtle, octopus, crab, lobster and dolphin | [Reef](gallery/reef.jpg) · [Shallows](gallery/sea-turtle.jpg) · [Coral](gallery/octopus.jpg) · [Cove](gallery/sand-crab.jpg) · [Lobsters](gallery/lobster.jpg) · [Shoal](gallery/dolphins.jpg) |
| Seal and penguin | [IceShelf](gallery/ice-shelf.jpg) |
| Mail dog and tabby | [PostHound](gallery/delivery-dog.jpg) · [Marmalade](gallery/marmalade.jpg) |
| Pigeons, gulls, owl, macaw and bats | [Pigeon](gallery/depot-pigeons.jpg) · [Airmail](gallery/airmail.jpg) · [Quayside](gallery/quayside.jpg) · [Thermal](gallery/thermal.jpg) · [Ruff](gallery/tawny-owl.jpg) · [Canopy](gallery/canopy.jpg) · [Cavern](gallery/cavern.jpg) |

![The courier's satchel](gallery/delivery-dog.jpg)

## Verify a change

```sh
blender -b --factory-startup --python-exit-code 1 -P authoring/animal_check.py
godot --headless --path game -s inspection/check_animals.gd
godot --headless --path game --import
godot --headless --path game -s inspection/check_animals.gd -- --packed
godot --headless --path game -s inspection/check_animal_views.gd
```

The Blender checks use exported triangles for specific poses and assemblies. These include the bear on the pickup and on forks, the horse trailer and ramp, lifted bundles, the aquarium, jaws, trunks, necks and wings. Godot checks contacts, stride reversal, gesture seams, transfers and the scene setups. Tests sample the intended ranges. Overlap at soft shoulders, hocks, necks and other rigid joints is intentional. Verify any new combination of movements in its intended scene.

