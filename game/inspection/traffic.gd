## Book 11. Root faces +Z. Travel is signed distance in metres, time is seconds.
## The caller moves the root or lets follow() fit both axles to a route.
class_name DeliveryTraffic
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Routes := preload("res://inspection/routes.gd")
const Street := preload("res://inspection/street.gd")
const Residents := preload("res://inspection/people.gd")
const Cab := preload("res://inspection/cab.gd")

## Vehicle station, resident, unit scale, local offset, yaw and seat posture.
## Seated passengers face inward on opposite benches. Stand on the two work
## platforms. The aircraft has a solid lower fuselage and an open cockpit.
const RIDERS := {
    1170: {"Platform": [1092, .847, Vector3(0, -.006, 0), 31.0, "stand"]},
    1177: {"Platform": [1085, .854, Vector3(0, -.006, 0), 167.0, "stand"]},
    1196: {"Ride": [1065, .685, Vector3(.015, -.014, .115), 0.0, "sit"]},
    1197: {
        "Seat_L": [1071, .529, Vector3(.008, -.005, .171), 0.0, "sit"],
        "Seat_R": [1065, .529, Vector3(-.008, -.005, .171), 0.0, "sit"]
    },
    1201: {"Cockpit": [1088, .608, Vector3(0, .002, 0), 0.0, "cockpit"]},
    1202: {"Ride": [1104, .937, Vector3(-.061, .001, .073), 0.0, "stand"]},
    1203: {
        "Uphill_L": [1099, .794, Vector3(.038, .002, -.044), 180.0, "sit"],
        "Uphill_R": [1071, .771, Vector3(-.038, .002, -.044), 180.0, "sit"],
        "Valley_L": [1065, .786, Vector3(-.038, .002, .044), 0.0, "sit"],
        "Valley_R": [1088, .781, Vector3(.038, .006, .044), 0.0, "sit"]
    },
    1204: {"Aisle": [1090, .817, Vector3(0, .002, -.121), 0.0, "stand"]}
}

var library: Library
var cast: Residents
var _boxes := {}


func _init(source: Library) -> void:
    library = source
    cast = Residents.new(source)


func record(model: Node3D) -> Dictionary:
    if model == null:
        return {}
    return library.assets.get(int(model.get_meta("fleet_id", 0)), {})


func spawn(id: int, collision := false) -> Node3D:
    var row: Dictionary = library.assets.get(id, {})
    if row.get("book") != "traffic" or int(row.get("revision", 0)) < 4:
        return null
    var model := library.instance(id)
    if not model:
        return null
    model.set_meta("fleet_id", id)
    if collision:
        solid(model)
    for key in row.get("stowed", {}):
        Motion.pose(model, row, key, row.stowed[key])
    if row.has("treads"):
        _tracks(model, row.treads, 0.0)
    return model


## Return a named attachment in the model hierarchy. Its parent motion is live.
static func socket(model: Node3D, label: String) -> Node3D:
    return model.find_child("Mount_" + label, true, false) as Node3D if model else null


## Position a vehicle by its wire hanger or another moving mount. The pin and
## resulting root transform are expressed in the coordinate frame of the parent.
static func align_socket(model: Node3D, label: String, pin: Vector3) -> bool:
    var mount := socket(model, label)
    if not mount or not pin.is_finite():
        return false
    model.position = pin - model.basis * Motion.position_in_asset(model, mount)
    return true


## Board a detached farm animal at a signed distance from the middle of the
## livestock deck. Each animal keeps its own rig and occupies its full length.
## Remove it with passenger.get_parent().remove_child(passenger).
func board(model: Node3D, passenger: Node3D, along := 0.0, face_tail := true) -> bool:
    var row := record(model)
    if not row.has("deck_m") or not passenger or passenger.get_parent() or not is_finite(along):
        return false
    var stock: Dictionary = library.assets.get(int(passenger.get_meta("animal_id", 0)), {})
    if stock.get("book") != "animals" or not stock.get("anchors", {}).has("Stall"):
        return false
    var deck := socket(model, "Deck")
    var stall := socket(passenger, "Stall")
    if not deck or not stall:
        return false
    var turn := Basis(Vector3.UP, PI) if face_tail else Basis.IDENTITY
    var floor_pin := Vector3(0.0, .001, along)
    var offset := floor_pin - turn * Motion.position_in_asset(passenger, stall)
    var frame := Transform3D(turn, offset)
    var bounds := frame * AABB(Library.vector(stock.minimum), Library.vector(stock.size))
    var width := float(row.deck_m[0])
    var length := float(row.deck_m[1])
    var space := AABB(Vector3(-.5 * width, 0.0, -.5 * length), Vector3(width, float(row.headroom), length))
    if bounds.size.x > float(row.ramp_width) or not space.encloses(bounds):
        return false
    for other: Node3D in deck.get_children():
        var occupant: Dictionary = library.assets.get(int(other.get_meta("animal_id", 0)), {})
        if occupant.get("book") != "animals":
            return false
        var occupied := other.transform * AABB(Library.vector(occupant.minimum), Library.vector(occupant.size))
        if bounds.grow(.036).intersects(occupied):
            return false
    passenger.transform = frame
    deck.add_child(passenger)
    return true


## Add one of the fitted crew members or visitors. The rider moves with the
## anchor. Free the returned actor before using the same station again.
func ride(model: Node3D, station: String) -> Node3D:
    var id := int(record(model).get("id", 0))
    var fit: Array = RIDERS.get(id, {}).get(station, [])
    var mount := socket(model, station)
    if fit.is_empty() or not mount or mount.get_child_count():
        return null
    var actor := cast.person(int(fit[0]))
    if not actor:
        return null
    var row := cast.record(actor)
    var unit := float(fit[1]) / float(row.avatar_scale)
    actor.scale = Vector3.ONE * unit
    actor.rotation.y = deg_to_rad(float(fit[3]))
    actor.position = fit[2]
    if fit[4] != "stand":
        Cab.legs(actor, row, fit[4] != "cockpit", id == 1197)
        actor.position -= actor.basis * Library.vector(row.anchors.Seat)
    if id == 1201:
        Motion.pose(actor, row, "Shoulder_L", -62.0)
        Motion.pose(actor, row, "Elbow_L", -39.0)
    for key in ["Backpack", "Tool_L", "Tool_R", "Tray"]:
        var item := actor.find_child(key, true, false) as Node3D
        if item:
            item.hide()
    mount.add_child(actor)
    return actor


static func _rest_frame(model: Node3D, joint: Node3D) -> Transform3D:
    var frame := Transform3D.IDENTITY
    while joint and joint != model:
        var part: Transform3D = joint.get_meta("library_rest", joint.transform)
        frame = part * frame
        joint = joint.get_parent() as Node3D
    return frame


## Hull boxes follow the vehicle. A gate, bucket or sliding door has a separate
## body under the live joint. Shape resources are shared across copies.
func solid(model: Node3D, layer := 1, mask := 1) -> int:
    var row := record(model)
    if row.is_empty() or model.has_meta("fleet_shapes"):
        return 0
    var carriers := {}
    var count := 0
    for spec: Dictionary in row.bodies:
        var key: String = spec.part
        var carrier := model if key == "Hull" else model.find_child(key, true, false) as Node3D
        if not carrier:
            continue
        if not carriers.has(key):
            var body := AnimatableBody3D.new()
            body.name = "FleetBody"
            body.sync_to_physics = false
            body.collision_layer = layer
            body.collision_mask = mask
            carrier.add_child(body)
            carriers[key] = body
        var slot := Vector2i(int(row.id), count)
        if not _boxes.has(slot):
            var box := BoxShape3D.new()
            box.size = Library.vector(spec.size)
            _boxes[slot] = box
        var shape := CollisionShape3D.new()
        shape.shape = _boxes[slot]
        var axes := Basis.IDENTITY
        if spec.has("basis_columns"):
            var m: Array = spec.basis_columns
            axes = Basis(Library.vector(m[0]), Library.vector(m[1]), Library.vector(m[2]))
        shape.transform = _rest_frame(model, carrier).affine_inverse() * Transform3D(axes, Library.vector(spec.p))
        carriers[key].add_child(shape)
        count += 1
    model.set_meta("fleet_shapes", count)
    return count


## Authoring and playback share the same arc-length parametrization. Each shoe
## has a rigid local frame. At the bottom it moves backward at road speed.
static func shoe(spec: Dictionary, distance: float) -> Transform3D:
    var l := float(spec.half)
    var r := float(spec.radius)
    var b := float(spec.base)
    var s := fposmod(distance, 4.0 * l + TAU * r)
    var p: Vector3
    var angle := 0.0
    if s < 2.0 * l:
        p = Vector3(0, b, l - s)
    elif s < 2.0 * l + PI * r:
        angle = (s - 2.0 * l) / r
        p = Vector3(0, b + r * (1.0 - cos(angle)), -l - r * sin(angle))
    elif s < 4.0 * l + PI * r:
        angle = PI
        p = Vector3(0, b + 2.0 * r, s - 3.0 * l - PI * r)
    else:
        angle = (s - 4.0 * l) / r
        p = Vector3(0, b + r * (1.0 - cos(angle)), l - r * sin(angle))
    return Transform3D(Basis(Vector3.RIGHT, angle), p)


static func _tracks(model: Node3D, spec: Dictionary, travel: float) -> void:
    var track := model.get_node_or_null("RunningTracks") as MultiMeshInstance3D
    if not track:
        var master := model.find_child("TreadMaster", true, false) as MeshInstance3D
        var others := model.find_child("TreadRest", true, false) as Node3D
        if not master or not others:
            return
        track = MultiMeshInstance3D.new()
        track.name = "RunningTracks"
        var chain := MultiMesh.new()
        chain.transform_format = MultiMesh.TRANSFORM_3D
        chain.mesh = master.mesh
        chain.instance_count = int(spec.links)
        track.multimesh = chain
        model.add_child(track)
        master.hide()
        others.hide()
    var spacing := (4.0 * float(spec.half) + TAU * float(spec.radius)) / float(spec.links)
    for j in track.multimesh.instance_count:
        track.multimesh.set_instance_transform(j, shoe(spec, travel + spacing * j))


static func _spin(model: Node3D, row: Dictionary, key: String, radians: float) -> void:
    Motion.pose(model, row, key, rad_to_deg(fposmod(radians, TAU)))


## Drive an absolute pose, with no accumulated error across pauses or reverse.
## steer is normalized: +1 turns the nose toward the model's own +X side.
func drive(model: Node3D, distance_metres: float, steer := 0.0, time_seconds := 0.0) -> bool:
    var row := record(model)
    if row.is_empty() or not is_finite(distance_metres) or not is_finite(steer) or not is_finite(time_seconds):
        return false
    var groups: Dictionary = row.get("traffic", {})
    var direction := clampf(steer, -1.0, 1.0)
    var id := int(row.id)
    for key in groups.get("steer", []):
        var limits: Array = row.motion[key].range
        var fraction := -direction if id in [1181, 1196, 1199, 1201] else direction
        Motion.pose(model, row, key, lerpf(float(limits[0]), float(limits[1]), .5 + .5 * fraction))
    for table in ["roll", "idlers", "carriers"]:
        for key in row.get(table, {}):
            _spin(model, row, key, distance_metres / float(row[table][key]))
    if row.has("treads"):
        _tracks(model, row.treads, distance_metres)
    if row.has("crank"):
        _spin(model, row, "Crank", distance_metres * float(row.crank) / float(row.roll.RearWheel))
    for i in groups.get("rattle", []).size():
        var phase := distance_metres * 8.31 + float(i) * 2.4
        Motion.pose(model, row, groups.rattle[i], 5.0 + 6.0 * sin(phase))
    match id:
        1171:
            _spin(model, row, "Broom_L", time_seconds * 5.4)
            _spin(model, row, "Broom_R", -time_seconds * 5.4)
        1173:
            _spin(model, row, "Mixer", time_seconds * .846)
        1181:
            _spin(model, row, "Reel", -distance_metres / .57)
        1195:
            _spin(model, row, "NetDrum", time_seconds * .69)
        1196:
            _spin(model, row, "Prop", distance_metres * 7.9)
        1197:
            _spin(model, row, "PedalWheel", distance_metres / .244)
        1198:
            _spin(model, row, "Capstan", time_seconds * .55)
        1199:
            Motion.pose(model, row, "Mainsail", sin(time_seconds * .55) * 7.0 + direction * 15.0)
        1200:
            _spin(model, row, "Rotor", time_seconds * 8.65)
            _spin(model, row, "TailRotor", -time_seconds * 13.81)
        1201:
            _spin(model, row, "Propeller", time_seconds * 17.36)
            Motion.pose(model, row, "Aileron_L", direction * 19.0)
        1202:
            Motion.pose(model, row, "Ballast_L", 14.0 * sin(time_seconds * 1.85))
            Motion.pose(model, row, "Ballast_R", 14.0 * sin(time_seconds * 1.85 + 1.18))
    return true


## Pose one named catalog joint in degrees or metres. Linked equipment,
## counterweights and cable lengths follow the authored driver.
func operate(model: Node3D, key: String, value: float) -> bool:
    var row := record(model)
    if not row.get("motion", {}).has(key) or not is_finite(value):
        return false
    return Motion.pose(model, row, key, value)


## Open just a selected group of doors. Pass the door names directly to
## operate() for independent boarding and luggage access.
func doors(model: Node3D, fraction: float, group := "doors") -> bool:
    var row := record(model)
    var keys: Array = row.get("traffic", {}).get(group, [])
    if keys.is_empty() or group not in ["doors", "entry", "awning"] or not is_finite(fraction):
        return false
    for key in keys:
        _open(model, row, key, clampf(fraction, 0.0, 1.0))
    return true


static func _open(model: Node3D, row: Dictionary, key: String, f: float) -> void:
    var limits: Array = row.motion[key].range
    var lo := float(limits[0])
    var hi := float(limits[1])
    var start := float(row.get("stowed", {}).get(key, 0.0))
    var end := lo if absf(lo - start) > absf(hi - start) else hi
    Motion.pose(model, row, key, lerpf(start, end, f))


## Synchronized parked actions. The caller can still operate individual
## joints afterwards, e.g. raise a ladder and then aim its turntable.
func deploy(model: Node3D, fraction: float) -> bool:
    var row := record(model)
    if row.is_empty() or not is_finite(fraction):
        return false
    var f := clampf(fraction, 0.0, 1.0)
    var driven := {}
    for parent in row.get("drive_ratios", {}):
        for child in row.drive_ratios[parent]:
            driven[child] = true
    var groups: Dictionary = row.get("traffic", {})
    for group in ["steer", "rattle", "trim", "bank", "swing"]:
        for key in groups.get(group, []):
            driven[key] = true
    for key in row.motion:
        if row.motion[key].range == null or driven.has(key):
            continue
        if key in groups.get("poles", []):
            Motion.pose(model, row, key, f * float(row.motion[key].range[0]))
        elif key in ["Turntable", "Crane_Slew", "Grapple_Slew", "Slew"]:
            Motion.pose(model, row, key, f * .63 * float(row.motion[key].range[1]))
        elif key in ["Crane_Hook", "Grapple_Hook"]:
            Motion.pose(model, row, key, f * float(row.motion[key].range[0]))
        else:
            _open(model, row, key, f)
    return true


## Only allocate dynamic beams when requested. The glass itself remains
## emissive even when the light budget is reserved for the player.
func lights(model: Node3D, enabled := true) -> int:
    var row := record(model)
    if row.is_empty():
        return 0
    var count := Street.headlights(model, enabled)
    var chin := socket(model, "Beam")
    if not chin:
        return count
    var lamp := chin.get_node_or_null("SearchBeam") as SpotLight3D
    if not lamp:
        lamp = SpotLight3D.new()
        lamp.name = "SearchBeam"
        lamp.spot_range = 24.0
        lamp.spot_angle = 15.0
        lamp.light_color = Color("ffeaab")
        lamp.light_energy = 12.0
        lamp.basis = Basis.looking_at(Vector3(0, -.206, 1), Vector3.UP)
        chin.add_child(lamp)
    lamp.visible = enabled
    return count + 1


## Follow a road or rail stretch. Parent the model to the route segment.
## The distance is from the start of the course, including when reversed.
## Supply total_trip on stitched routes so wheel travel continues at joins.
func follow(model: Node3D, routes: Routes, key: String, distance: float, lateral := 0.0,
        reverse := false, time_seconds := 0.0, total_trip := NAN) -> bool:
    var row := record(model)
    if row.is_empty() or not is_finite(distance) or not is_finite(lateral):
        return false
    var surface := model.get_parent() as Node3D
    if not surface:
        return false
    var path: Dictionary = routes.record(surface).get("courses", {}).get(key, {})
    var rail := row.has("rail_spacing")
    if path.get("mode") != ("rail" if rail else "road") or (reverse and path.get("one_way", false)):
        return false
    var front := 0.0
    var rear := 0.0
    if rail:
        front = float(row.pivots.BogieA[2])
        rear = -float(row.pivots.BogieB[2])
    elif row.has("treads"):
        front = float(row.treads.half)
        rear = front
    else:
        for wheel in row.get("roll", {}):
            var z := float(row.pivots[wheel][2])
            front = maxf(front, z)
            rear = maxf(rear, -z)
    var span := Routes.length(path)
    if front <= .0 or rear <= .0 or span < front + rear:
        return false
    var direction := -1.0 if reverse else 1.0
    var s := clampf(distance, front if reverse else rear, span - (rear if reverse else front))
    var a := routes.sample(surface, key, s - direction * rear, lateral)
    var b := routes.sample(surface, key, s + direction * front, lateral)
    var up := (a.basis.y + b.basis.y).normalized()
    var nose := (b.origin - a.origin).normalized()
    if up.cross(nose).length_squared() < .00001:
        return false
    var center := a.origin.lerp(b.origin, rear / (front + rear))
    model.transform = Transform3D(Basis.looking_at(-nose, up), center + .001 * up)
    var angle := a.basis.z.signed_angle_to(b.basis.z, up)
    var steer := rad_to_deg(angle) / (18.0 if rail else 20.0)
    var trip := total_trip if is_finite(total_trip) else (span - s if reverse else s)
    return drive(model, trip, steer, time_seconds)
