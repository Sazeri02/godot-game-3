## V4 destinations, loading points and through roads. All positions are local
## to a metre-scale model. Animation is sampled at absolute time, in seconds.
class_name DeliveryLandmarks
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Routes := preload("res://inspection/routes.gd")
const Fit := preload("res://inspection/loadout.gd")
const FLOOR_GAP := 0.0021
const SHELF_GAP := 0.0009

var library: Library
var routes: Routes
var _shapes := {}

func _init(source: Library) -> void:
    library = source
    routes = Routes.new(source)

func record(model: Node3D) -> Dictionary:
    return library.assets.get(model.get_meta("site_id", 0), {}) if model else {}

func site(id: int, collision := false) -> Node3D:
    var row: Dictionary = library.assets.get(id, {})
    if row.get("book") != "landmarks" or not row.has("site_boxes"):
        return null
    var model := library.instance(id)
    if not model:
        return null
    model.set_meta("site_id", id)
    # DeliveryRoutes can sample the flying jump, tram berths and turning deck.
    if row.has("courses"):
        model.set_meta("route_id", id)
    if collision:
        solid(model)
    return model

## Install low-cost proxies for masonry, posts and moving machinery. The
## jump uses the profiled road surface. A site never supplies the street
## or water surface under a through lane. Call once per instance.
func solid(model: Node3D) -> int:
    var row := record(model)
    if row.is_empty() or model.has_meta("site_solid"):
        return 0
    var count := 0
    var bodies := {}
    for spec: Dictionary in row.site_boxes:
        var key: String = spec.part
        var fixed := key == "Hull"
        if not bodies.has(key):
            var parent := model if fixed else model.find_child(key, true, false) as Node3D
            assert(parent, "Missing landmark part %s" % key)
            var body: StaticBody3D
            if fixed:
                body = StaticBody3D.new()
            else:
                var moving := AnimatableBody3D.new()
                moving.sync_to_physics = false
                body = moving
            body.name = "SiteBody"
            parent.add_child(body)
            bodies[key] = body
        var size := Library.vector(spec.size)
        if not _shapes.has(size):
            var volume := BoxShape3D.new()
            volume.size = size
            volume.margin = 0.001
            _shapes[size] = volume
        var shape := CollisionShape3D.new()
        shape.shape = _shapes[size]
        # The exporter bakes the box centre in site space and the pivot
        # in the same coordinate system, including for nested travellers.
        shape.position = Library.vector(spec.p)
        if not fixed:
            shape.position -= Library.vector(row.pivots[key])
        shape.rotation_degrees.y = float(spec.get("yaw", 0))
        bodies[key].add_child(shape)
        count += 1
    if row.has("jump_course") and routes.surfaces(model):
        count += 1
    model.set_meta("site_solid", count)
    return count

## Continuous rotation or a bounded oscillation. The lap board pauses
## on each number and eases in and out as it flips between them.
static func cycle_value(cycle: Dictionary, seconds: float) -> float:
    var start := float(cycle.get("start", 0))
    var amount := seconds * float(cycle.speed)
    if not cycle.has("wave"):
        return start + amount
    var u := sin(TAU * (amount + float(cycle.get("phase", 0))))
    if cycle.has("snap"):
        u = clampf(u * float(cycle.snap), -1.0, 1.0)
        u *= 1.5 - 0.5 * u * u
    return start + u * float(cycle.wave)

func animate(model: Node3D, seconds: float) -> bool:
    var row := record(model)
    if row.is_empty():
        return false
    for key in row.get("site_cycle", {}):
        if not Motion.pose(model, row, key, cycle_value(row.site_cycle[key], seconds)):
            return false
    return true

## The launch is a one-way action under explicit control, separate from
## ambient motion. Pass zero to put the stack back on its launch mount.
func liftoff(model: Node3D, seconds: float) -> bool:
    var row := record(model)
    if not row.has("launch_stack"):
        return false
    var t := maxf(0.0, seconds)
    return Motion.pose(model, row, row.launch_stack, 1.8 * t * t)

func gate(model: Node3D, fraction: float) -> bool:
    var row := record(model)
    if not row.has("landmark_lane"):
        return false
    var info: Dictionary = row.passages[row.landmark_lane]
    if not info.has("driver"):
        return true
    var value := lerpf(float(info.closed), float(info.open), clampf(fraction, 0.0, 1.0))
    return Motion.pose(model, row, info.driver, value)

## Drive from the near side to the far side or back in the opposite direction.
## This just returns a pose, so the vehicle can be controlled independently.
func lane_pose(model: Node3D, progress: float, reverse := false) -> Transform3D:
    var row := record(model)
    if not row.has("landmark_lane"):
        return Transform3D.IDENTITY
    var start := Library.vector(row.anchors[row.landmark_lane]) + Vector3.BACK * 3.3
    var end := Library.vector(row.anchors.Exit) + Vector3.FORWARD * 3.3
    var u := clampf(1.0 - progress if reverse else progress, 0.0, 1.0)
    var yaw := 0.0 if reverse else PI
    return Transform3D(Basis(Vector3.UP, yaw), start.lerp(end, u) + Vector3.UP * FLOOR_GAP)

## Build the loaded pickup at the measured road approach or launch lip.
## The vehicle stays a direct child so callers can animate it locally.
func arrival(model: Node3D, cargo := 210, at_lip := false) -> Node3D:
    var row := record(model)
    if row.is_empty() or (at_lip and not row.has("launch")):
        return null
    var key: String = row.launch.slot if at_lip else "Arrival"
    var yaw := float(row.launch.yaw) if at_lip else float(row.get("arrival_yaw", 0))
    var truck := routes.loads.loaded(1, cargo)
    if truck:
        truck.transform = Transform3D(Basis(Vector3.UP, deg_to_rad(yaw)),
            Library.vector(row.anchors[key]) + Vector3.UP * FLOOR_GAP)
        model.add_child(truck)
    return truck

func accepts(model: Node3D, item_id: int) -> bool:
    var row := record(model)
    if not row.has("receive") or not library.assets.has(item_id):
        return false
    return item_id == int(row.receive.default) or (row.has("rail_stop") and item_id in [336, 1204])

## One fitted item per receiver. Choose zero for the catalogued delivery.
## Hand in an existing item to move it from a truck, preserving its identity.
## Failure leaves a supplied item and its previous parent untouched.
func receive(model: Node3D, item_id := 0, item: Node3D = null) -> Node3D:
    var row := record(model)
    if not row.has("receive"):
        return null
    var fit: Dictionary = row.receive
    if item_id == 0:
        item_id = int(fit.default)
    if not accepts(model, item_id):
        return null
    var mount := model.find_child("Mount_" + fit.slot, true, false) as Node3D
    if not mount or mount.get_child_count() or (item and (item == model or item.is_ancestor_of(model))):
        return null
    var payload: Dictionary = library.assets[item_id]
    var center := (Library.vector(payload.minimum) + Library.vector(payload.maximum)) * 0.5
    center.y = float(payload.minimum[1])
    var gap := SHELF_GAP
    if row.has("rail_stop") or fit.get("origin", false):
        center = Vector3.ZERO
    if fit.has("attach"):
        if not payload.anchors.has(fit.attach):
            return null
        center = Library.vector(payload.anchors[fit.attach])
        gap = 0.0
    var turn := Basis(Vector3.UP, deg_to_rad(float(fit.yaw)))
    if not item:
        item = library.instance(item_id)
        if not item:
            return null
    if item.get_parent():
        item.get_parent().remove_child(item)
    for transport: Dictionary in payload.get("transport", {}).values():
        Fit.set_stowed(item, transport.stow, false)
    # Undo the straps when the cake is plated or the tank is on its rack.
    # Other travel parts can be structural and stay with their cargo.
    if payload.get("travel_part") == "Harness":
        Fit.set_stowed(item, ["Harness"], true)
    item.transform = Transform3D(turn, Vector3.UP * gap - turn * center)
    mount.add_child(item)
    return item
