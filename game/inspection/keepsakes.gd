## Place Book 14 prizes in metres. Local +Z points toward the viewer.
## The pose sampler uses absolute seconds so it can be paused or replayed.
class_name DeliveryKeepsakes
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const CABS := [1, 4, 6, 7]
const CAB_SURFACES := {
    "Pad": Vector3(.352, 1.287, .938),
    "Clip": Vector3(.37, 1.185, .8065),
    "Cord": Vector3(0, 1.8195, .812),
}
const OUTWARD := {"Pad": Vector3.UP, "Clip": Vector3.FORWARD, "Cord": Vector3.DOWN}
const GAP := .00027
var library: Library


func _init(source: Library) -> void:
    library = source


func record(model: Node3D) -> Dictionary:
    return library.assets.get(model.get_meta("keepsake_id", 0), {}) if model else {}


func spawn(id: int) -> Node3D:
    var row: Dictionary = library.assets.get(id, {})
    if row.get("book") != "keepsakes" or not row.has("display_socket"):
        return null
    var model := library.instance(id)
    if model:
        model.set_meta("keepsake_id", id)
    return model


## 'at' is a socket transform in parent coordinates. The marked surface lands
## exactly at the supplied point, including the backplate of a wall piece.
func place(parent: Node3D, id: int, at: Transform3D = Transform3D.IDENTITY) -> Node3D:
    if not parent or not at.is_finite():
        return null
    var model := spawn(id)
    if not model:
        return null
    var row := record(model)
    var anchor := Library.vector(row.anchors[row.display_socket])
    model.transform = at.translated_local(-anchor)
    model.set_meta("keepsake_surface", at)
    parent.add_child(model)
    return model


## This cab is shared by the pickup, orchard truck, long flatbed and bogger.
## Seat height carries the bogger's suspension lift and its actual ground offset.
func cab_surface(vehicle_id: int, id: int) -> Transform3D:
    if not vehicle_id in CABS or id < 1370 or id > 1379:
        return Transform3D.IDENTITY
    var row: Dictionary = library.assets[id]
    var key: String = row.display_socket
    var point: Vector3 = CAB_SURFACES[key]
    var height: float = library.assets[vehicle_id].anchors.Passenger[1]
    point += Vector3.UP * (height - 1.098) + OUTWARD[key] * GAP
    return Transform3D(Basis(Vector3.UP, PI), point)


func fit_cab(vehicle: Node3D, vehicle_id: int, id: int) -> Node3D:
    if not vehicle or not vehicle_id in CABS or id < 1370 or id > 1379:
        return null
    return place(vehicle, id, cab_surface(vehicle_id, id))


func pose(model: Node3D, key: String, value: float) -> bool:
    var row := record(model)
    return not row.is_empty() and Motion.pose(model, row, key, value)


func reset(model: Node3D) -> void:
    var row := record(model)
    if row.is_empty():
        return
    Motion.reset(model)
    if model.has_meta("keepsake_surface"):
        var at: Transform3D = model.get_meta("keepsake_surface")
        model.transform = at.translated_local(-Library.vector(row.anchors[row.display_socket]))


func _around_mount(model: Node3D, row: Dictionary, axis: Vector3, angle: float) -> void:
    if model.has_meta("keepsake_surface"):
        var at: Transform3D = model.get_meta("keepsake_surface")
        var base := Library.vector(row.anchors[row.display_socket])
        model.transform = at.rotated_local(axis, deg_to_rad(angle)).translated_local(-base)


## A rocker follows its circular runner and translates by the arc rolled.
func rock(model: Node3D, degrees: float) -> bool:
    var row := record(model)
    if not row.has("rock_radius") or not model.has_meta("keepsake_surface"):
        return false
    var at: Transform3D = model.get_meta("keepsake_surface")
    var angle := deg_to_rad(clampf(degrees, -12, 12))
    var radius: float = row.rock_radius
    var center := Vector3.UP * radius
    var roll := Vector3.BACK * angle * radius
    model.transform = at.translated_local(center + roll).rotated_local(Vector3.RIGHT, angle).translated_local(-center)
    return true


## Smooth acceleration with a rest at each end of travel.
static func _cycle(t: float, period: float) -> float:
    return .5 - .5 * cos(t * TAU / period)


## Each reel stops exactly on an illustrated panel. One slot per sixty degrees.
func jackpot(model: Node3D, elapsed: float, faces: Vector3i = Vector3i(0, 0, 0)) -> void:
    var t := maxf(elapsed, 0)
    pose(model, "Lever", 68 * (smoothstep(0, .39, t) - smoothstep(.45, .78, t)))
    for i in 3:
        var stop := (faces[i] - 2 * i + 6) % 6
        var q := smoothstep(.28, 1.82 + i * .56, t)
        pose(model, "Drum" + str(i), -(720 + 360 * i + 60 * stop) * q)


## 'response' is a signed road impulse in [-1, 1]. Mirror motion keeps the
## top eyelet fixed. 'seconds' should advance monotonically between resets.
func animate(model: Node3D, seconds: float, response: float = 0.0) -> bool:
    var row := record(model)
    if row.is_empty():
        return false
    var id := int(row.id)
    var t := seconds
    var road := clampf(response, -1, 1)
    match id:
        1325:
            pose(model, "Turn", t * 14)
        1326:
            pose(model, "Head", sin(t * 1.4) * 3)
        1329:
            pose(model, "Hub", -54 * t)
        1330:
            pose(model, "Beam", 10 * sin(t * 1.49))
        1331:
            pose(model, "Seconds", -6 * t)
            pose(model, "Minutes", -.1 * t)
        1332:
            pose(model, "Carriage", -.078 + .13 * _cycle(t, 5.1))
        1335:
            pose(model, "Turn", t * 18)
            pose(model, "Fan", -84 * t)
            pose(model, "Key", t * 32)
        1336:
            pose(model, "Clapper", 18 * sin(t * 5) * (.55 + .45 * cos(t * 1.6)))
        1340:
            pose(model, "Index", 32 * sin(t * .64))
        1341, 1349:
            pose(model, "Hour", -t / 120.0)
            pose(model, "Minute", -t / 10.0)
            if id == 1341:
                pose(model, "Pendulum", sin(PI * t) * 27)
                var beat := fposmod(t, 12.0)
                pose(model, "Cuckoo", -.014 + .03 * (smoothstep(9, 9.82, beat) - smoothstep(11, 11.78, beat)))
            else:
                pose(model, "Second", -floorf(t) * 6.0)
        1344:
            pose(model, "Rowel", -71 * t)
        1345:
            pose(model, "Pole", 7 * sin(t * .94))
        1347:
            pose(model, "Wave", 16 * sin(t * 4.1) * (.6 + .4 * cos(t * 1.19)))
        1348:
            for i in 4:
                pose(model, "Orbit" + str(i), (53.0 * t) / (i + 1))
        1357:
            for i in [1, 3, 4]:
                pose(model, "Key" + str(i), 3.6 * sin(3.85 * t + i))
        1360:
            pose(model, "Head", 36 * sin(t * 1.13))
        1361:
            # The fan and smaller pulley follow via drive_ratios.
            pose(model, "Flywheel", -178 * t)
        1363:
            for i in 6:
                var name := "Wax" + str(i)
                var travel: float = row.motion[name].range[1]
                pose(model, name, travel * sin(t * (.88 + i * .1) + i))
        1364:
            var beat := fposmod(t, 4.6)
            pose(model, "Ball", -.059 + .181 * _cycle(beat, 2.3))
            pose(model, "FlipperL", 35 * exp(-pow((beat - 1.18) / .15, 2)))
            pose(model, "FlipperR", -35 * exp(-pow((beat - 3.48) / .15, 2)))
            pose(model, "Plunger", .026 * exp(-pow((beat - .46) / .18, 2)))
        1365:
            pose(model, "Crank", -180 * smoothstep(.65, 2.11, fposmod(t, 4)))
        1366:
            var advance := t / 2.7
            var step := fposmod(advance, 1.0)
            pose(model, "Reel", -22.5 * (floorf(advance) + smoothstep(.65, .87, step)))
            pose(model, "Advance", -17 * (smoothstep(.57, .82, step) - smoothstep(.82, .99, step)))
        1368:
            pose(model, "Axle", -152 * t)
            pose(model, "Wind", 32 * t)
        1369:
            pose(model, "Paw", -5.5 + 9.5 * sin(2.83 * t))
        1370:
            pose(model, "Nod", 3 * sin(t * 5.17) + 8 * road)
        1371:
            pose(model, "Flipper", 45 * _cycle(t, 4.6) + 17 * road)
        1372:
            pose(model, "Needle", 12 * sin(t * .82) + 48 * road)
        1374, 1375, 1376:
            _around_mount(model, row, Vector3.BACK, 2 * sin(3.1 * t) + 8 * road)
        1378:
            pose(model, "Rock", 5 * sin(2.73 * t) + 7 * road)
        1379:
            pose(model, "Bloom", 9 * sin(2.34 * t) + 10 * road)
        1381:
            rock(model, 5 * sin(1.6 * t))
        1382:
            jackpot(model, fposmod(t, 8.0), Vector3i(0, 2, 4))
        1383:
            pose(model, "Record", -35 * t)
        1384:
            pose(model, "Door", 31 * pow(_cycle(t, 5.7), 7))
        1385:
            pose(model, "Stick", 16 * sin(1.56 * t))
        1387:
            pose(model, "Deck", -200 * t)
            pose(model, "Arm", 10 + 12 * sin(t * .323))
            pose(model, "Cover", -11 + 7 * cos(t * .43))
        1388:
            for i in 2:
                pose(model, "Spool" + str(i), -93 * t)
        1389:
            pose(model, "Tango", -.047 * sin(t * .93))
            pose(model, "Comet", .047 * sin(t * .83))
    return true
