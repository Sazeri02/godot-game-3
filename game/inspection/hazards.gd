## Machinery for delivery routes. All geometry, attachment points and travel
## limits come from book 12. The caller owns time, translation and game rules.
class_name DeliveryHazards
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Routes := preload("res://inspection/routes.gd")

var library: Library
var routes: Routes

func _init(source: Library) -> void:
    library = source
    routes = Routes.new(source)

func record(model: Node3D) -> Dictionary:
    if not model:
        return {}
    return library.assets.get(int(model.get_meta("hazard_id", 0)), {})

func apparatus(id: int, solid := false, lit := true) -> Node3D:
    if not library.assets.get(id, {}).has("hazard"):
        return null
    return bind(library.instance(id), id, solid, lit)

## Bind a previously instanced GLB, for example in an existing level.
func bind(model: Node3D, id: int, solid := false, lit := true) -> Node3D:
    var row: Dictionary = library.assets.get(id, {})
    if not model or not row.has("hazard"):
        return null
    model.set_meta("hazard_id", id)
    model.set_meta("route_id", id)
    lights(model, lit)
    if solid and not model.has_meta("hazard_solid"):
        _collision(model, row)
        model.set_meta("hazard_solid", true)
    return model

func lights(model: Node3D, lit := true) -> int:
    if not model:
        return 0
    model.set_meta("hazard_lit", lit)
    return routes.lights(model, lit)

## Arrange sibling vehicles on straight, level track. +Z is the front.
func couple(first: Node3D, next: Node3D, gap := 0.0) -> bool:
    if not first or not next or first == next or first.get_parent() != next.get_parent():
        return false
    var a := first.find_child("Mount_RearCoupler", true, false) as Node3D
    var b := next.find_child("Mount_FrontCoupler", true, false) as Node3D
    if not a or not b or gap < 0:
        return false
    var delta := Motion.position_in_asset(first, a) - Motion.position_in_asset(next, b)
    next.transform = first.transform.translated_local(delta + Vector3.FORWARD * gap)
    return true

static func _rest(node: Node3D) -> Transform3D:
    if not node.has_meta("library_rest"):
        node.set_meta("library_rest", node.transform)
    return node.get_meta("library_rest")

func reset(model: Node3D) -> void:
    if not model:
        return
    Motion.reset(model)
    lights(model, bool(model.get_meta("hazard_lit", true)))

## Apply one named control in degrees or metres. Followers, cables and
## collision bodies are mounted on the same hierarchy as the visual parts.
func pose(model: Node3D, key: String, value: float) -> bool:
    var row := record(model)
    if not row.get("motion", {}).has(key) or not is_finite(value):
        return false
    var spec: Dictionary = row.motion[key]
    if spec.range != null:
        value = clampf(value, float(spec.range[0]), float(spec.range[1]))
    if not Motion.pose(model, row, key, value):
        return false
    var h: Dictionary = row.hazard
    if h.has("belt") and key == h.belt.get("driver", "FeedRoller0"):
        _belt(model, h.belt, deg_to_rad(value))
    if h.get("logs", {}).has(key):
        var log_data: Dictionary = h.logs[key]
        var overhang := maxf(0.0, value - float(log_data.lip))
        var fall := value * float(log_data.slope) + 1.024 * overhang * overhang
        if not Motion.pose(model, row, log_data.vertical, -minf(fall, float(log_data.drop))):
            return false
    if h.has("line"):
        _tow(model, row)
    if h.has("stone"):
        # The rolling profile includes the carrot, scarf, icing and rocks.
        # Recover the lowest support point every frame, including after seeks.
        var c := cos(deg_to_rad(value))
        var s := sin(deg_to_rad(value))
        var height := 0.0
        for p in h.stone.profile:
            height = maxf(height, -float(p[0]) * s - float(p[1]) * c)
        var roller := model.find_child(key, true, false) as Node3D
        roller.position.y = height
    if h.moves.get(key, {}).get("style") == "fruit":
        var fruit := model.find_child(key, true, false) as Node3D
        fruit.position.z += deg_to_rad(value) * 0.166
    return true

## Move a barrier or bridge to an absolute fraction of its clear position.
## 0 obstructs the path. 1 clears the lane, lowering the bridge when needed.
## The lock controls boat passage. The caller checks vehicle clearance.
func passage(model: Node3D, fraction: float) -> bool:
    if not is_finite(fraction):
        return false
    var row := record(model)
    var keys: Array
    var amount := clampf(fraction, 0.0, 1.0)
    match int(row.get("id", 0)):
        1215, 1221, 1222, 1223, 1224, 1245, 1250:
            keys = row.hazard.moves.keys()
        1216, 1217, 1219:
            keys = ["Span"]
            amount = 1.0 - amount
        _:
            return false
    for key in keys:
        var drive: Dictionary = row.hazard.moves[key]
        if not pose(model, key, lerpf(float(drive.off), float(drive.on), amount)):
            return false
    return true

## One lap is one complete demonstration of each repeating gate. Pass
## distance_m in metres to roll the wheels at the actual speed of a vehicle.
## Without a distance, the drive wheel turns once per lap.
func cycle(model: Node3D, turns: float, distance_m := NAN) -> bool:
    var row := record(model)
    if not row.has("hazard") or not is_finite(turns):
        return false
    var h: Dictionary = row.hazard
    for key in h.moves:
        var m: Dictionary = h.moves[key]
        var phase := turns * float(m.rate) + float(m.phase)
        var t := fposmod(phase, 1.0)
        var v := 0.5 - 0.5 * cos(t * TAU)
        var a := float(m.off)
        var b := float(m.on)
        match m.style:
            "roll":
                if not pose(model, key, phase * 360.0 if is_nan(distance_m) else distance_m * b):
                    return false
                continue
            "spin":
                # Keep full turns for fractional gear ratios and the cleats.
                v = phase
            "gate":
                v = smoothstep(0.08, 0.33, t) - smoothstep(0.64, 0.89, t)
            "unload":
                # A mine cage can only unload after the lift has stopped.
                v = smoothstep(0.34, 0.44, t) - smoothstep(0.53, 0.63, t)
            "press":
                v = smoothstep(0.26, 0.38, t) - smoothstep(0.48, 0.86, t)
            "launch":
                v = smoothstep(0.25, 0.34, t) - smoothstep(0.37, 0.88, t)
            "drop":
                var fall := clampf((t - 0.14) / 0.37, 0.0, 1.0)
                v = fall * fall - smoothstep(0.72, 0.99, t)
                if key != "Lip":
                    v = 1.0 - v
            "stopper":
                v = smoothstep(0.01, 0.19, t) - smoothstep(0.87, 1.0, t)
            "chute", "fruit":
                v = smoothstep(0.21, 0.68, t) - smoothstep(0.73, 0.86, t)
            "swing":
                pass
            _:
                return false
        if not pose(model, key, lerpf(a, b, v)):
            return false
    if h.has("blink") and model.get_meta("hazard_lit", true):
        var active := floori(fposmod(turns * 5.0, 1.0) * h.blink.size())
        for bank in h.blink.size():
            for key in h.blink[bank]:
                var socket := model.find_child("Mount_" + key, true, false)
                if socket:
                    var bulb := socket.get_node_or_null("Bulb") as OmniLight3D
                    if bulb:
                        bulb.visible = bank == active
    if h.has("jets"):
        _water(model, row, turns)
    if h.has("burst"):
        _burst(model, row, turns)
    return true


## Return the local roll angle and the two coordinates of a point along
## the track. A cleat remains tangent while passing either end roller.
static func _belt_frame(distance: float, span: float, radius: float) -> Vector3:
    var d := fposmod(distance, 2.0 * span + TAU * radius)
    if d < span:
        return Vector3(0, radius, span * 0.5 - d)
    d -= span
    if d < PI * radius:
        var a := d / radius
        return Vector3(-a, radius * cos(a), -span * 0.5 - radius * sin(a))
    d -= PI * radius
    if d < span:
        return Vector3(-PI, -radius, d - span * 0.5)
    var a := (d - span) / radius
    return Vector3(-PI - a, -radius * cos(a), span * 0.5 + radius * sin(a))

static func _belt(model: Node3D, b: Dictionary, angle: float) -> void:
    var span := float(b.length)
    var radius := float(b.radius)
    var step := (2.0 * span + TAU * radius) / float(b.names.size())
    var lean := Basis(Vector3.RIGHT, float(b.tilt))
    for i: int in b.names.size():
        var tread := model.find_child(b.names[i], true, false) as Node3D
        var rest := _rest(tread)
        var s := (i + float(b.phase)) * step
        var start := _belt_frame(s, span, radius)
        var now := _belt_frame(s - angle * radius, span, radius)
        var turn := Basis(Vector3.RIGHT, now.x - start.x)
        var shift := lean * Vector3(0, now.y - start.y, now.z - start.z)
        tread.transform = Transform3D(turn * rest.basis, rest.origin + shift)

static func _tow(model: Node3D, row: Dictionary) -> void:
    var q: Dictionary = row.hazard.line
    var rope := model.find_child(q.key, true, false) as Node3D
    var a := model.find_child("Mount_" + q.start, true, false) as Node3D
    var b := model.find_child("Mount_" + q.end, true, false) as Node3D
    var home := _rest(rope)
    var old := Library.vector(row.anchors[q.end]) - Library.vector(row.anchors[q.start])
    var start := Motion.position_in_asset(model, a)
    var span := Motion.position_in_asset(model, b) - start
    var swing := Basis(Quaternion(old.normalized(), span.normalized()))
    var scale := span.length() / old.length()
    rope.transform = Transform3D((swing * home.basis).scaled(Vector3.ONE * scale), start)

static func _water(model: Node3D, row: Dictionary, turns: float) -> void:
    var source := Library.vector(row.pivots.Fountain)
    for jet in row.hazard.jets:
        var drop := model.find_child(jet.key, true, false) as Node3D
        var home := _rest(drop)
        var t := 0.682 + fposmod(float(jet.t) - 0.682 + turns * 2.1, 0.318)
        var height := lerpf(0.38, 0.056, t) + (float(jet.h) - 0.218) * 4.0 * t * (1.0 - t)
        var pos := Vector3(float(jet.u) * t, height, -float(jet.v) * t)
        drop.transform = Transform3D(home.basis, pos - source)

static func _burst(model: Node3D, row: Dictionary, turns: float) -> void:
    var barrel := model.find_child("Barrel", true, false) as Node3D
    var muzzle := (Library.vector(row.anchors.Pop) - Library.vector(row.pivots.Barrel)).normalized()
    var base := Library.vector(row.pivots.Barrel)
    var m: Dictionary = row.hazard.moves.Barrel
    var local := Motion.transform_in_asset(model, barrel).affine_inverse()
    for i: int in row.hazard.burst.size():
        var key: String = row.hazard.burst[i]
        var kernel := model.find_child(key, true, false) as Node3D
        var home := _rest(kernel)
        var launch := 0.265 + 0.014 * i
        var u := (fposmod(turns, 1.0) - launch) / 0.55
        if u < 0.0 or u > 1.0:
            kernel.transform = home
            continue
        # Sample the barrel angle when fired. Later aim changes cannot
        # pull the kernels around in midair.
        var q := lerpf(float(m.off), float(m.on), 0.5 - 0.5 * cos(launch * TAU))
        var aim := Basis(Vector3.RIGHT, deg_to_rad(q))
        var start := base + aim * home.origin
        var speed := 5.7 + 0.83 * sin(2.77 * i)
        var direction := aim * muzzle
        var fan := Vector3(1.846 * sin(i * 4.23), 0.0, cos(i * 3.04))
        var velocity := direction * speed + fan
        var duration := (velocity.y + sqrt(velocity.y * velocity.y + 19.62 * (start.y - 0.149))) / 9.81
        var t := duration * u
        var pos := start + velocity * t + Vector3.DOWN * (4.905 * t * t)
        kernel.transform = Transform3D(home.basis.rotated(Vector3.FORWARD, u * TAU * (i + 1)), local * pos)

## Query local road frames measured from In toward Out. Use the same distances
## as DeliveryRoutes.sample(). Hinged covers and ice sections transport the
## frame with their deck. Ruts and potholes use the supporting triangle.
func sample(model: Node3D, distance: float, lateral := 0.0) -> Transform3D:
    var row := record(model)
    if not row.get("courses", {}).has("Main"):
        return Transform3D.IDENTITY
    var h: Dictionary = row.hazard
    if h.has("road"):
        return _surface(h.road, distance, lateral)
    var length := Routes.length(row.courses.Main)
    var p := Vector3(lateral, 0.0, 0.5 * length - clampf(distance, 0.0, length))
    var ground := Transform3D(Basis(Vector3.UP, PI), p)
    if h.has("split"):
        var q: Dictionary = h.split
        var step := float(q.step)
        var i := floori(2.0 - p.z / step)
        if i < 0 or i > 3 or lateral < float(q.left) or lateral > float(q.right):
            return ground
        return Routes._delta(model, row, "Plate" + str(i)) * ground
    if h.has("planes"):
        # The end aprons stay on land when the disc or canal bridge turns.
        for face in h.planes.Hull:
            if _inside(p, face):
                return ground
    return routes.sample(model, "Main", distance, lateral)

static func _inside(point: Vector3, face: Array) -> bool:
    var p := Vector2(point.x, point.z)
    var polygon := PackedVector2Array()
    for a in face:
        polygon.append(Vector2(a[0], a[2]))
    return Geometry2D.is_point_in_polygon(p, polygon)

static func _point(road: Dictionary, x: int, z: int) -> Vector3:
    var nx := int(road.across)
    var ny := int(road.along)
    var h := float(road.height[z * (nx + 1) + x])
    return Vector3(-3.0 + 6.0 * x / nx, h, float(road.length) * (0.5 - float(z) / ny))

static func _surface(road: Dictionary, distance: float, lateral: float) -> Transform3D:
    var nx := int(road.across)
    var ny := int(road.along)
    var x := clampf((lateral + 3.0) * nx / 6.0, 0.0, nx)
    var z := clampf(distance * ny / float(road.length), 0.0, ny)
    var i := mini(floori(x), nx - 1)
    var j := mini(floori(z), ny - 1)
    var a := _point(road, i, j)
    var d := _point(road, i + 1, j + 1)
    var right: Vector3
    var forward: Vector3
    if x - i >= z - j:
        var b := _point(road, i + 1, j)
        right = b - a
        forward = d - b
    else:
        var c := _point(road, i, j + 1)
        right = d - c
        forward = c - a
    var pos := a + right * (x - i) + forward * (z - j)
    var up := right.cross(forward).normalized()
    forward = forward.normalized()
    return Transform3D(Basis(up.cross(forward), up, forward), pos)


## Each pivot owns an independently moving body. Deck shapes share the
## exact triangles used by the route sampler. Siblings never need to poll
## a second copy of the motion track to keep the physics pose in sync.
static func _body(model: Node3D, key: String, bodies: Dictionary) -> AnimatableBody3D:
    if not bodies.has(key):
        var parent := model if key == "Hull" else model.find_child(key, true, false) as Node3D
        var body := AnimatableBody3D.new()
        body.name = "HazardBody"
        body.sync_to_physics = false
        body.set_meta("hazard_id", model.get_meta("hazard_id"))
        body.set_meta("part", key)
        parent.add_child(body)
        bodies[key] = body
    return bodies[key]

static func _origin(row: Dictionary, key: String) -> Vector3:
    return Vector3.ZERO if key == "Hull" else Library.vector(row.pivots[key])

static func _shape(body: AnimatableBody3D, shape: Shape3D, frame: Transform3D, label: String) -> void:
    var child := CollisionShape3D.new()
    child.shape = shape
    child.name = label
    child.transform = frame
    body.add_child(child, true)

static func _collision(model: Node3D, row: Dictionary) -> void:
    var h: Dictionary = row.hazard
    var bodies := {}
    for spec in h.bodies:
        var body := _body(model, spec.part, bodies)
        var size := Library.vector(spec.size)
        var p := Library.vector(spec.p) - _origin(row, spec.part)
        var r := Basis.IDENTITY
        if spec.has("rotate"):
            r = Basis.from_euler(Library.vector(spec.rotate))
        var shape: Shape3D
        match spec.form:
            "box":
                var box := BoxShape3D.new()
                box.size = size
                shape = box
            "cylinder":
                var drum := CylinderShape3D.new()
                drum.radius = minf(size.x, size.z) * 0.5
                drum.height = size.y
                shape = drum
            "sphere":
                var sphere := SphereShape3D.new()
                sphere.radius = minf(minf(size.x, size.z), size.y) * 0.5
                shape = sphere
        _shape(body, shape, Transform3D(r, p), "Solid")
    var groups := {}
    if h.has("road"):
        var faces := PackedVector3Array()
        var road: Dictionary = h.road
        for j in int(road.along):
            for i in int(road.across):
                var a := _point(road, i, j)
                var d := _point(road, i + 1, j + 1)
                Routes._triangle(faces, a, _point(road, i + 1, j), d)
                Routes._triangle(faces, a, d, _point(road, i, j + 1))
        groups.Hull = faces
    elif h.has("planes"):
        for key in h.planes:
            var faces := PackedVector3Array()
            for polygon in h.planes[key]:
                var origin := Library.vector(polygon[0])
                for i in range(2, polygon.size()):
                    var b := Library.vector(polygon[i - 1])
                    var c := Library.vector(polygon[i])
                    Routes._triangle(faces, origin, b, c)
            groups[key] = faces
    elif row.has("courses"):
        var path: Dictionary = row.courses.Main
        var strip: Array = path.strip
        for j in strip.size() - 1:
            var key := Routes._section(path, j)
            if key == "":
                key = "Hull"
            if not groups.has(key):
                groups[key] = PackedVector3Array()
            var a := Library.vector(strip[j][0])
            var b := Library.vector(strip[j][1])
            var c := Library.vector(strip[j + 1][0])
            var d := Library.vector(strip[j + 1][1])
            Routes._triangle(groups[key], a, c, d)
            Routes._triangle(groups[key], a, d, b)
    for key in groups:
        var deck := ConcavePolygonShape3D.new()
        deck.backface_collision = true
        deck.set_faces(groups[key])
        var frame := Transform3D(Basis.IDENTITY, -_origin(row, key))
        _shape(_body(model, key, bodies), deck, frame, "Deck")
