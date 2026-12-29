## Assembly tools for the road, rail and water crossings. Godot metres.
## Attach the returned segments as siblings. Meshes stay at native scale.
class_name DeliveryRoutes
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Passages := preload("res://inspection/passages.gd")

var library: Library
var loads: Passages

func _init(source: Library) -> void:
    library = source
    loads = Passages.new(source)

func record(model: Node3D) -> Dictionary:
    return library.assets.get(model.get_meta("route_id", 0), {}) if model else {}

func segment(id: int, collision := false, lit := true) -> Node3D:
    var row: Dictionary = library.assets.get(id, {})
    if row.get("book") != "routes":
        return null
    var model := library.instance(id)
    if model:
        model.set_meta("route_id", id)
        for key in row.get("signals", {}):
            aspect(model, key, row.signals[key])
        lights(model, lit)
        if collision:
            surfaces(model)
    return model

func lights(model: Node3D, lit := true) -> int:
    var fixtures: Dictionary = record(model).get("fixtures", {})
    var count := 0
    for key in fixtures:
        var socket := model.find_child("Mount_" + key, true, false)
        if not socket:
            continue
        var point := socket.get_node_or_null("Bulb") as OmniLight3D
        if not point:
            var lamp: Dictionary = fixtures[key]
            point = OmniLight3D.new()
            point.name = "Bulb"
            point.omni_range = float(lamp.range)
            point.light_energy = float(lamp.energy)
            point.light_color = Color.from_string(lamp.color, Color.WHITE)
            socket.add_child(point)
        point.visible = lit
        count += 1
    return count

func aspect(model: Node3D, head: String, state: String) -> bool:
    var options := ["Go", "Caution", "Halt"]
    if state not in options or not record(model).get("signals", {}).has(head):
        return false
    var unlit := StandardMaterial3D.new()
    unlit.albedo_color = Color("#382e30")
    unlit.roughness = 0.21
    for key in options:
        var lens := model.find_child(head + "_" + key, true, false) as MeshInstance3D
        if not lens:
            return false
        lens.material_override = null if key == state else unlit
    return true

func _port(model: Node3D, key: String) -> Dictionary:
    var row := record(model)
    var link: Dictionary = row.get("links", {}).get(key, {})
    if link.get("launch", false) or link.get("internal", false):
        return {}
    for course in row.get("courses", {}).values():
        if course.get("stopped", false) and course.get("limit") != null and course.end == key:
            return {}
        if key == course.start or key == course.end:
            var i: int = 0 if key == course.start else course.strip.size() - 2
            if not _delta(model, row, _section(course, i)).is_equal_approx(Transform3D.IDENTITY):
                return {}
    return link

## Join with a yaw rotation and a translation, preserving gravity and gauge.
## Models must share the same parent or both be detached.
func snap(first: Node3D, next: Node3D, exit := "Out", entry := "In", allow_step := false) -> bool:
    if not first or not next or first == next or first.get_parent() != next.get_parent():
        return false
    var a := _port(first, exit)
    var b := _port(next, entry)
    if a.is_empty() or b.is_empty() or a.mode != b.mode:
        return false
    if (not allow_step or a.mode != "road") and absf(float(a.width) - float(b.width)) > 0.0005:
        return false
    if not first.scale.is_equal_approx(Vector3.ONE) or not first.basis.y.is_equal_approx(Vector3.UP):
        return false
    var start := Library.vector(record(first).anchors[exit])
    var end := Library.vector(record(next).anchors[entry])
    var angle := Library.vector(b.normal).signed_angle_to(-Library.vector(a.normal), Vector3.UP)
    var turn := Basis(Vector3.UP, angle)
    next.transform = first.transform * Transform3D(turn, start - turn * end)
    return true

func park(model: Node3D, key: String, cargo := 0) -> Node3D:
    var row := record(model)
    var slot: Dictionary = row.get("laybys", {}).get(key, {})
    if slot.is_empty():
        return null
    var vehicle := loads.loaded(int(slot.vehicle), cargo)
    if vehicle:
        vehicle.transform = Transform3D(Basis(Vector3.UP, deg_to_rad(float(slot.degrees))),
            Library.vector(row.anchors[key]))
        model.add_child(vehicle)
    return vehicle


## Use the centreline's arc length as the distance coordinate. Lateral
## offsets are in metres, positive toward the second edge of a station.
static func _center(pair: Array) -> Vector3:
    return (Library.vector(pair[0]) + Library.vector(pair[1])) * 0.5

static func length(course: Dictionary) -> float:
    var rows: Array = course.strip
    var s := 0.0
    for i in range(1, rows.size()):
        s += _center(rows[i - 1]).distance_to(_center(rows[i]))
    return minf(s, float(course.get("limit", s)))

static func _section(course: Dictionary, i: int) -> String:
    if course.has("deck"):
        return course.deck
    if course.has("modules"):
        var t := float(i) / float(course.strip.size() - 1)
        return course.modules[floori(t * course.modules.size())]
    if course.has("lid") and i >= int(course.lid.seam_station):
        return course.lid.driver
    for fold in course.get("folds", []):
        if i >= int(fold.start) and i < int(fold.end):
            return fold.driver
    return ""

static func _delta(model: Node3D, row: Dictionary, driver: String) -> Transform3D:
    if driver.is_empty():
        return Transform3D.IDENTITY
    var node := model.find_child(driver, true, false) as Node3D
    return Motion.transform_in_asset(model, node).translated_local(-Library.vector(row.pivots[driver]))

## The local +Z axis follows the course. Return a frame on the actual
## moving section. For a vehicle, sample each axle separately at crests.
func sample(model: Node3D, key: String, distance: float, lateral := 0.0) -> Transform3D:
    var row := record(model)
    var path: Dictionary = row.courses[key]
    var rows: Array = path.strip
    var s := clampf(distance, 0.0, float(path.get("limit", INF)))
    for i in rows.size() - 1:
        var start := _center(rows[i])
        var end := _center(rows[i + 1])
        var span := start.distance_to(end)
        if s > span and i < rows.size() - 2:
            s -= span
            continue
        var t := minf(s / span, 1.0)
        var left := Library.vector(rows[i][0]).lerp(Library.vector(rows[i + 1][0]), t)
        var right := Library.vector(rows[i][1]).lerp(Library.vector(rows[i + 1][1]), t)
        var across := (right - left).normalized()
        var forward := (end - start).normalized()
        var up := across.cross(forward).normalized()
        var frame := Basis(up.cross(forward), up, forward)
        var p := start.lerp(end, t) + across * lateral
        return _delta(model, row, _section(path, i)) * Transform3D(frame, p)
    return Transform3D.IDENTITY

func pickup(model: Node3D, key: String, distance: float, cargo := 210, lateral := 0.0, reverse := false) -> Node3D:
    var path: Dictionary = record(model).get("courses", {}).get(key, {})
    if path.get("mode") != "road" or (reverse and path.get("one_way", false)):
        return null
    var span := length(path)
    if span < 2.56:
        return null
    var truck := loads.loaded(1, cargo)
    if truck:
        var direction := -1.0 if reverse else 1.0
        var s := clampf(distance, 1.304 if reverse else 1.256, span - (1.256 if reverse else 1.304))
        var rear := sample(model, key, s - direction * 1.256, lateral)
        var front := sample(model, key, s + direction * 1.304, lateral)
        var nose := front.origin - rear.origin
        var up := (rear.basis.y + front.basis.y).normalized()
        var axle := rear.origin.lerp(front.origin, 1.256 / 2.56)
        truck.transform = Transform3D(Basis.looking_at(-nose.normalized(), up), axle + 0.0021 * up)
        model.add_child(truck)
    return truck

## Each moving section gets an independent, reusable shape. All other
## triangles can share one concave shape. Road junctions use one apron
## to prevent duplicate contacts where alternative paths overlap.
static func _triangle(faces: PackedVector3Array, a: Vector3, b: Vector3, c: Vector3) -> void:
    var y := (c - a).cross(b - a).y
    if absf(y) < 0.00000001:
        return
    faces.append(a)
    faces.append(b if y > 0 else c)
    faces.append(c if y > 0 else b)

static func _install(body: StaticBody3D, shape: Shape3D, frame: Transform3D, driver := "") -> void:
    var child := CollisionShape3D.new()
    child.shape = shape
    child.transform = frame
    if driver != "":
        child.set_meta("driver", driver)
        child.set_meta("rest", frame)
    body.add_child(child)

static func _box(body: StaticBody3D, center: Vector3, size: Vector3, basis := Basis.IDENTITY, driver := "") -> void:
    var box := BoxShape3D.new()
    box.size = size
    _install(body, box, Transform3D(basis, center), driver)

static func _railings(body: StaticBody3D, row: Dictionary) -> void:
    var fence: Dictionary = row.barrier
    var h := float(fence.height)
    var w := float(fence.width)
    if fence.has("blocks"):
        for q in fence.blocks:
            _box(body, Vector3(q[0], q[1] + q[3] * 0.5, 0), Vector3(q[2], q[3], w))
        return
    if row.has("gate"):
        var radius := absf(float(fence.path[0][2]))
        var opening := float(row.gate.width) * 0.5
        for s in [-1, 1]:
            _box(body, Vector3(0, h * 0.5, s * (radius + opening) * 0.5), Vector3(w, h, radius - opening))
        _box(body, Vector3(0, h * 0.5, 0), Vector3(w, h, opening * 2.0), Basis.IDENTITY, row.gate.driver)
        return
    var line: Array = fence.path
    if int(row.id) == 689:
        var front := Library.vector(line[0]).z
        var shift := float(row.motion.Cartridge_1.range[0])
        _box(body, Vector3(0, h * 0.5, 0.5 * shift), Vector3(w, h, 2 * front + shift))
        _box(body, Vector3(0, h * 0.5, front + 0.5 * shift), Vector3(w, h, -shift), Basis.IDENTITY, "Cartridge_1")
        return
    for i in range(1, line.size()):
        var a := Library.vector(line[i - 1])
        var b := Library.vector(line[i])
        _box(body, (a + b + h * Vector3.UP) * 0.5, Vector3(w, h, a.distance_to(b)), Basis.looking_at(b - a))

func surfaces(model: Node3D) -> StaticBody3D:
    var body := model.get_node_or_null("RouteSurface") as StaticBody3D
    if body:
        return body
    var row := record(model)
    var groups := {}
    for course in row.get("courses", {}).values():
        if course.mode != "road" or course.get("apron", false):
            continue
        var rows: Array = course.strip
        for i in rows.size() - 1:
            var key := _section(course, i)
            if not groups.has(key):
                groups[key] = PackedVector3Array()
            var a := Library.vector(rows[i][0])
            var b := Library.vector(rows[i][1])
            var c := Library.vector(rows[i + 1][0])
            var d := Library.vector(rows[i + 1][1])
            _triangle(groups[key], a, c, d)
            _triangle(groups[key], a, d, b)
    for apron in row.get("aprons", []):
        if not groups.has(""):
            groups[""] = PackedVector3Array()
        for tri in apron.faces:
            _triangle(groups[""], Library.vector(tri[0]), Library.vector(tri[1]), Library.vector(tri[2]))
    if groups.is_empty() and not row.has("barrier"):
        return null
    body = StaticBody3D.new()
    body.name = "RouteSurface"
    for key in groups:
        var mesh := ConcavePolygonShape3D.new()
        mesh.set_faces(groups[key])
        _install(body, mesh, Transform3D.IDENTITY, key)
    if row.has("barrier"):
        _railings(body, row)
    if row.has("crossing"):
        for key in ["Boom_E", "Boom_W"]:
            # Measure along the raised arm. An axis-aligned bounding box
            # would fill the space underneath the angled counterweight.
            var side := 1.0 if key == "Boom_E" else -1.0
            var arm := Vector3(0, sin(1.449), side * cos(1.449))
            var at := Library.vector(row.pivots[key]) + 1.603 * arm
            _box(body, at, Vector3(0.166, 0.19, 3.976), Basis.looking_at(arm), key)
    model.add_child(body)
    _update(model, row)
    return body

static func _update(model: Node3D, row: Dictionary) -> void:
    var body := model.get_node_or_null("RouteSurface")
    if body:
        for child in body.get_children():
            if child.has_meta("driver"):
                child.transform = _delta(model, row, child.get_meta("driver")) * child.get_meta("rest")

## Set preview poses outside physics callbacks. The same shapes are reused.
func pose(model: Node3D, driver: String, value: float) -> bool:
    var row := record(model)
    if not Motion.pose(model, row, driver, value):
        return false
    _update(model, row)
    return true

