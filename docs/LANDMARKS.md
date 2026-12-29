# Landmarks and delivery stops

[Browse all 55 models](books/13_landmarks.md) · [Front and back comparisons](comparison/13_landmarks/README.md) · [Catalogue](../game/catalog/13_landmarks.json) · [Godot helper](../game/inspection/landmarks.gd)

![The wedding cake on the platter in the orchard marquee](gallery/13-reception.jpg)

Open [landmark_view.tscn](../game/inspection/landmark_view.tscn) in Godot 4.8, select the root and press **F6**. **Left** and **Right** switch destinations. **F** follows the delivered item where the site accepts one. **Space** pauses the action. Drag to orbit, scroll to zoom and press **Tab** for a wide view. The **Landmark** field accepts IDs 1270–1324. **Pose** sets the initial time as a fraction of 13 seconds. **Moving** lets you hold that pose.

These pictures come from Godot’s Compatibility renderer. Each destination uses a model at its authored size. The inspection scene adds the landscape, lamps, visitors, traffic and demonstration paths.

## Deliver the cake

The receiving socket turns with the platter. Hand in the same cake that rode on the truck. It keeps its identity, loses the transport straps and turns with the platter, including when you move or rotate the whole reception.

```gdscript
extends Node3D

const Library := preload("res://inspection/library.gd")
const Sites := preload("res://inspection/landmarks.gd")

var library := Library.new()
var sites := Sites.new(library)
var reception: Node3D
var truck: Node3D
var seconds := 0.0

func _ready() -> void:
    reception = sites.site(1271, true)
    add_child(reception)
    truck = sites.arrival(reception, 210)

func _physics_process(delta: float) -> void:
    seconds += delta
    sites.animate(reception, seconds)

func deliver() -> bool:
    var deck := truck.find_child("Mount_Deck", true, false)
    if not deck or deck.get_child_count() == 0:
        return false
    var cake := deck.get_child(0) as Node3D
    return sites.receive(reception, 210, cake) == cake
```

Connect `deliver()` to the delivery event. The example positions a loaded Bluebell pickup at the measured approach. In a driving level, pass the cargo node from the player's truck. Remove any gameplay restraints before handing it over. The landmark helper manages models, sockets and travel straps. Scoring, release conditions and rigid-body ownership belong to the calling scene.

- `sites.accepts(site, id)` checks the item against that site's fit list. Use its real catalogue ID when handing in an existing instance.
- `sites.receive(site)` creates the default item. A missing receiver, incompatible ID or occupied mount returns `null`. An unsuccessful attempt leaves an existing item where it was.
- The accepted item becomes a child of the receiving socket. Reparent it before freeing the site if it must persist. When loading the plated cake or delivered fish tank again, show its `Harness` node.
- `sites.arrival(site, cargo_id)` uses truck 0001 and the existing [loadout](../game/inspection/loadout.gd) fit table. Use 0 for an empty truck. The list below describes what fits at the site. A helicopter, tram or gondola arrives separately.

## Drive through

![A courier takes the cake under the yeti at Frostpeak](gallery/13-yeti.jpg)

All 55 models have `Mount_Entry` and `Mount_Arrival`. Ten also have a measured lane to `Mount_Exit`. Use local metres, +Y up, and align the top of the road or the water surface at site Y = 0. A vehicle child can use `vehicle.transform = sites.lane_pose(site, fraction, true)` to travel from the far side toward +Z. Omit the last argument to travel the other way. The guide extends 3.3 m past each end.

| District | Routes and controls |
|---|---|
| Buttercup | 1275 Sunflower Maze Gate and 1276 Poppy Keep. Raise the portcullis with `sites.gate(site, 1.0)`. Use 0 for closed and clear the lane before lowering it. |
| Pinewood | 1281 Century Tree Arch and 1282 Bear Sanctuary. The lanterns move above the vehicle envelope. |
| Clementine | 1291 Lighthouse Regatta and 1292 Salt Fort. The regatta is a floating finish line. The viewer runs boat 1196 between the buoys. |
| Frostpeak | 1298 Yeti Pass. The eyes move independently of the roadway. |
| Dustbowl | 1307 Thunderbone Arch. The jaw moves over the approach. |
| Riverton | 1311 Monorail Stop and 1315 Conservatory Arcade. The upper decks remain clear of the road. |

![A runabout crosses the line between the regatta buoys](gallery/13-regatta.jpg)

## Deliveries and berths

![The piano delivery at Firefly Amphitheater](gallery/13-firefly.jpg)

Read `row.receive.slot`, `row.receive.default` and `row.receive.yaw` from `sites.record(site)`. The table gives the default fit. The three railway stops accept both 0336 and 1204. A moving mount, such as the hoist on 1280, carries its load through the motion.

| Landmark | Mount | Default fit |
|---|---|---|
| 1271 Orchard Reception | `Cake` | 0210 wedding cake |
| 1272 Buttercup Milk House | `Dairy` | 0263 milk churns |
| 1273 Four Sails Mill | `Grain` | 0268 seed sacks |
| 1277 Meadow Balloon Launch | `Basket` | 1202 sunrise balloon |
| 1278 Cedar Log Flume | `Skid` | 0277 timber bundle |
| 1280 Canopyside Ranger Hut | `Hoist` | 0227 picnic hamper |
| 1284 Firefly Amphitheater | `Stage` | 0230 grand piano |
| 1285 Pinewood Halt | `Stop` | 1204 Riverton streetcar |
| 1286 Cape Swallow Light | `Lamps` | 0256 lightbulb box |
| 1287 Limone Campanile | `Lemonade` | 0305 lemonade jug |
| 1289 Whale Aquarium | `Tank` | 0303 goldfish aquarium |
| 1290 Drydock Crane | `Boat` | 0325 fishing boat |
| 1293 Gelato Coil | `Sundae` | 0213 ice cream sundae |
| 1294 Ice Citadel | `Statue` | 0337 ice statue |
| 1295 Summit Cable Station | `Cable0` | 1203 glacier gondola |
| 1300 Medevac Platform | `Touchdown` | 1200 lookout helicopter |
| 1301 Northern Igloo | `Globe` | 0258 snow globe |
| 1302 Bootspur Inn | `Order` | 0226 pizza tower |
| 1303 Red Rock Headframe | `Ore` | 0340 bullion stack |
| 1304 Hoodoo Outlook | `Lookout` | 0350 telescope |
| 1305 Springhead Ram | `Tote` | 0306 water tote |
| 1306 Sundown Drive-In | `Snacks` | 0215 popcorn cart |
| 1308 Prospector Turntable | `Stop` | 1204 Riverton streetcar |
| 1309 Tram Exchange Clock | `Repair` | 0235 grandfather clock |
| 1310 Grand Central Concourse | `Stop` | 0336 rail car |
| 1311 Monorail Stop | `Platform` | 0352 robot helper |
| 1312 Riverside Grandstand | `Gong` | 0347 ceremonial gong |
| 1313 Orbit Cinema | `Arrow` | 0260 neon arrow |
| 1314 Tilted Museum | `Fossil` | 0334 dinosaur skull |
| 1315 Conservatory Arcade | `Collection` | 0324 cactus cluster |
| 1316 Brass Crown Tower | `Crystal` | 0246 crystal chandelier |
| 1317 Countdown Pad | `Gas` | 0315 pressure bottles |
| 1318 Shuttle Museum | `Stasis` | 0355 cryo pod |
| 1319 Whisper Array | `Feed` | 0358 seismic array |
| 1320 Moonwalk Crater | `Rover` | 0351 research rover |
| 1321 Synchrotron Ring | `Experiment` | 0322 unstable core |
| 1322 Capsule Visitors Center | `Forecast` | 0356 weather balloon |
| 1323 Zeppelin Mooring | `Silk` | 0349 silk bolts |
| 1324 Stratosphere Radar | `Spare` | 0338 radio dish |

![A popcorn cart ready for the evening show at Sundown](gallery/13-sundown.jpg)

## Rail, lift and launch

![The Riverton tram at Pinewood Halt](gallery/13-halt.jpg)

- **Rail.** Pinewood Halt 1285 and Grand Central 1310 have `In` and `Out` ports at the 1.447 m rail spacing. Put a 0690 straight and the station under the same parent and call `sites.routes.snap(site, straight)`. Pinewood's road approach is behind the ticket office. The 1308 turntable uses `TrackIn` and `TrackOut`. Align `Table` to zero degrees before snapping. The moving `Main` course follows the deck.
- **Cable.** Station 1295 matches gondola 1203 by the actual `Wire` marker, so the rollers meet the overhead line. `Cable0` sits at Y = 6.133 m. The platform is 1.084 m high. The helicopter at 1300 uses its skid origin. These fits preserve the full vehicle scale.
- **Jump.** Stage a loaded truck at the starting lip with `sites.arrival(site, 210, true)` on 1296. The road profile is `row.courses.FlyingFox`. Use `sites.routes.sample(site, "FlyingFox", metres)` for a frame on the strip. The [inspection scene](../game/inspection/landmark_view.gd) samples the two axles separately before a scripted flight. A driving level needs its own landing area and vehicle simulation.
- **Launch.** The rocket on 1317 rises with `sites.liftoff(site, seconds)`, up to 42 m of travel. Zero resets it. The adjacent pressure bottles stay on the platform.

![A rover delivery at Moonwalk Crater](gallery/13-moonwalk.jpg)

## Animation and collision

`sites.animate(site, elapsed_seconds)` samples the catalogue's ambient cycles at absolute time. Fifty-two sites use these cycles. The portcullis, jump signal and rocket use explicit controls. The other moving parts are addressable through [Motion.pose](../game/inspection/motion.gd). For example, `Motion.pose(chapel, sites.record(chapel), "Doors_A", -95.0)` opens both front doors on 1270. Angles use degrees. Slides use metres.

![The fairground wheel, ticket booth and visitors at Peach Promenade](gallery/13-wheel.jpg)

Turn the wheel on 1274 through its `Wheel` control. Each passenger cabin counter-rotates to stay upright. Use the live `Mount_Rider0` through `Mount_Rider11` nodes for the twelve floors. The positions in `row.anchors` describe the rest pose. The same distinction applies to the lift on 1280, the crane on 1290 and the ore skip on 1303.

`sites.site(id, true)` adds collision. The full set uses 564 box shapes and a profiled jump surface. Fixed shapes sit on static bodies. Shapes on moving parts use animatable bodies. These proxies cover major masses and barriers for driving. The proxies omit fine ornament, individual leaves, seats and many interior surfaces. Add road, water, terrain and any pedestrian navigation separately.

![The neon arrow at Orbit Cinema](gallery/13-orbit.jpg)

## Rebuild and verify

The [recipe map](../authoring/review/landmarks.py) assigns each ID to one of seven district files. [Shared construction helpers](../authoring/sights13.py) declare stops, collision boxes, clocks, through lanes and motion. The [revision records](revisions/13_landmarks.jsonl) describe the individual art changes.

Run these checks from the repository root. The two Godot scripts below read the GLBs directly.

```sh
python authoring/audit.py --only landmarks
blender -b --factory-startup -t 1 --python-exit-code 1 -P authoring/landmark_check.py
godot4.8 --headless --path game -s inspection/check_landmarks.gd
godot4.8 --headless --path game -s inspection/check_landmark_views.gd -- --raw
```

The Blender contact check uses the exported triangles and the real vehicle and cargo models. It samples the mechanism travel, both directions through each aperture, rail clearances and landing surfaces. The Godot check exercises physics rays, every motion control, repeated time samples and a complete cake handoff. The view check opens each destination with its actors and props.

After editor import, add `-- --packed` to the first Godot command and remove `-- --raw` from the second. On a computer with a display you can capture a single pose directly.

```sh
godot4.8 --path game --resolution 1400x875 res://inspection/landmark_view.tscn -- 1271 --pose 0.57 --still /tmp/reception.png
```
