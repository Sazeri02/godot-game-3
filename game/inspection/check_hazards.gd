## Headless engine integration test, either raw GLBs or imported PackedScenes.
## godot --headless --path game -s inspection/check_hazards.gd [-- --packed]
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Hazards := preload("res://inspection/hazards.gd")
const Routes := preload("res://inspection/routes.gd")

var lib: Library
var kit: Hazards
var failures := 0
var checks := 0
var poses := 0
var rays := 0
var solids := 0
var surfaces := 0
var cars: Array[Node3D] = []

func _initialize() -> void:
    lib = Library.new(OS.get_cmdline_user_args().has("--packed"))
    kit = Hazards.new(lib)
    _test.call_deferred()

func _check(ok: bool, subject) -> void:
    checks += 1
    if not ok:
        failures += 1
        if failures < 40:
            printerr("Book 12 ", subject)

func _test() -> void:
    for id in range(1205, 1270):
        var model := kit.apparatus(id, true)
        _check(model != null, [id, "load"])
        if not model:
            continue
        root.add_child(model)
        var row := kit.record(model)
        _check(row.revision == 4 and row.book == "hazards", [id, "record"])
        var pieces: Array[Node] = model.find_children("*", "Node3D", true, false)
        var rest := {}
        for p: Node3D in pieces:
            rest[p] = p.transform
        _check(kit.bind(model, id, true) == model, [id, "rebind"])
        _check(pieces.size() == model.find_children("*", "Node3D", true, false).size(), [id, "duplicate fixtures"])
        _verify_controls(model, row)
        _verify_shapes(model, row)
        _verify_continuity(model, row)
        kit.reset(model)
        for part: Node3D in rest:
            _check(part.transform.is_equal_approx(rest[part]), [id, "drift", part.name])
        if row.has("courses"):
            await _road(model, row)
        if id in [1215, 1221, 1222, 1223, 1224, 1245, 1250]:
            await _gate(model, row)
        elif id in [1216, 1217, 1219]:
            var span := model.find_child("Span", true, false) as Node3D
            var home := span.transform
            _check(kit.passage(model, 0.0) and not span.transform.is_equal_approx(home), [id, "obstruct road"])
            _check(kit.passage(model, 1.0) and span.transform.is_equal_approx(home), [id, "clear road"])
        else:
            _check(not kit.passage(model, 0.5), [id, "unrelated mechanism"])
        if id in [1205, 1208, 1209, 1212, 1213]:
            cars.append(model)
            model.position.y = -22.0
        else:
            model.free()
    _rail()
    for car in cars:
        car.free()
    print("BOOK 12  ", poses, " phases  ", solids, " solids  ", surfaces, " deck shapes  ", rays, " rays  ", checks, " checks  ", failures, " errors")
    quit(0 if failures == 0 else 1)


func _verify_controls(model: Node3D, row: Dictionary) -> void:
    var controls: Dictionary = row.hazard.moves
    var starts := {}
    var moved := {}
    for k in controls:
        var p := model.find_child(k, true, false) as Node3D
        _check(p != null, [row.id, "missing drive", k])
        starts[k] = p.transform
        moved[k] = false
    _check(not kit.pose(model, "MissingDrive", 1.0), [row.id, "invalid drive"])
    for i in 29:
        var t := float(i) / 28.0
        _check(kit.cycle(model, t, t * 8.229), [row.id, "cycle", t])
        poses += 1
        for key in row.pivots:
            var part := model.find_child(key, true, false) as Node3D
            _check(part != null and part.transform.is_finite(), [row.id, key, "finite", t])
            if controls.has(key) and part and not part.transform.is_equal_approx(starts[key]):
                moved[key] = true
        if row.has("counterturn"):
            for k in row.counterturn:
                var rod := model.find_child(k, true, false) as Node3D
                var world := Motion.transform_in_asset(model, rod)
                _check(world.basis.is_equal_approx(Basis.IDENTITY), [row.id, k, "level", t])
        if row.id == 1205:
            for group in 2:
                for axle in 3:
                    var suffix := "_" + str(group) + "_" + str(axle)
                    var pin := model.find_child("Mount_Pin" + suffix, true, false)
                    var eye := model.find_child("Mount_Eye" + suffix, true, false)
                    var err := Motion.position_in_asset(model, pin).distance_to(Motion.position_in_asset(model, eye))
                    _check(err < 0.00001, [row.id, "pin", suffix, t, err])
        if row.id == 1249:
            var line := model.find_child("FloatLine", true, false)
            var a := model.find_child("Mount_Painter", true, false)
            var b := model.find_child("Mount_RingEye", true, false)
            var old := Library.vector(row.anchors.RingEye) - Library.vector(row.anchors.Painter)
            var world := Motion.transform_in_asset(model, line)
            _check(world.origin.distance_to(Motion.position_in_asset(model, a)) < 0.00001, [row.id, "bow knot"])
            _check((world * old).distance_to(Motion.position_in_asset(model, b)) < 0.00001, [row.id, "ring knot"])
        if row.hazard.has("blink"):
            var banks := 0
            for group in row.hazard.blink:
                var count := 0
                for lamp in group:
                    var socket := model.find_child("Mount_" + lamp, true, false)
                    var bulb := socket.get_node_or_null("Bulb") as OmniLight3D
                    _check(bulb != null, [row.id, lamp, "no bulb"])
                    if bulb and bulb.visible:
                        count += 1
                _check(count == 0 or count == group.size(), [row.id, group, "split circuit"])
                if count > 0:
                    banks += 1
            _check(banks == 1, [row.id, "active banks", banks])
    for key in moved:
        _check(moved[key], [row.id, "inert drive", key])
    kit.lights(model, false)
    _check(kit.cycle(model, 0.33), [row.id, "lights off"])
    for lamp in model.find_children("*", "OmniLight3D", true, false):
        _check(not lamp.visible, [row.id, "light came back on"])
    kit.lights(model)
    kit.reset(model)

func _verify_shapes(model: Node3D, row: Dictionary) -> void:
    var groups := {}
    var total := 0
    for part in model.find_children("*", "AnimatableBody3D", true, false):
        _check(part.get_meta("hazard_id") == row.id, [row.id, "owner"])
        var key: String = part.get_meta("part")
        _check(not groups.has(key), [row.id, key, "duplicate body"])
        groups[key] = []
        for shape in part.get_children():
            _check(shape.shape != null, [row.id, "missing resource"])
            if shape.name == "Deck":
                surfaces += 1
                _check(shape.shape is ConcavePolygonShape3D and shape.shape.get_faces().size() >= 3, [row.id, key, "empty deck"])
            else:
                groups[key].append(shape)
                solids += 1
                total += 1
    _check(total == row.hazard.bodies.size(), [row.id, total, "proxy count"])
    for q in row.hazard.bodies:
        var shape: CollisionShape3D = groups[q.part].pop_front()
        var p := Motion.position_in_asset(model, shape)
        _check(p.distance_to(Library.vector(q.p)) < 0.00001, [row.id, q.part, "proxy position"])

func _verify_continuity(model: Node3D, row: Dictionary) -> void:
    _check(kit.cycle(model, 0.421, 2.331), [row.id, "sample"])
    var transforms := {}
    for key in row.pivots:
        var node := model.find_child(key, true, false) as Node3D
        transforms[key] = node.transform
    _check(kit.cycle(model, 1.398, -2.13), [row.id, "seek"])
    _check(kit.cycle(model, 0.421, 2.331), [row.id, "return"])
    for key in row.pivots:
        var node := model.find_child(key, true, false) as Node3D
        _check(node.transform.is_equal_approx(transforms[key]), [row.id, key, "time-dependent drift"])
    if row.hazard.has("belt"):
        var belt: Dictionary = row.hazard.belt
        var length := float(belt.length) * 2.0 + TAU * float(belt.radius)
        var driver: String = belt.get("driver", "FeedRoller0")
        kit.reset(model)
        _check(kit.pose(model, driver, rad_to_deg(length / float(belt.radius))), [row.id, "belt travel"])
        for key in belt.names:
            var p := model.find_child(key, true, false) as Node3D
            var home: Transform3D = p.get_meta("library_rest")
            _check(p.position.distance_to(home.origin) < 0.00001, [row.id, "belt closure", key])
            _check(p.basis.is_equal_approx(home.basis), [row.id, "belt angle", key])


func _ray(a: Vector3, b: Vector3) -> Dictionary:
    rays += 1
    var query := PhysicsRayQueryParameters3D.create(a, b)
    return root.world_3d.direct_space_state.intersect_ray(query)

func _road(model: Node3D, row: Dictionary) -> void:
    var length := Routes.length(row.courses.Main)
    for t: float in [0.0, 0.41]:
        kit.reset(model)
        if t != 0.0:
            _check(kit.cycle(model, t), [row.id, "move road"])
        await physics_frame
        await physics_frame
        for u: float in [0.129, 0.246, 0.437, 0.571, 0.649, 0.874]:
            for x: float in [-1.177, -0.125, -0.113, 0.93, 1.651]:
                var frame := kit.sample(model, length * u, x)
                var p := frame.origin
                var up := frame.basis.y
                _check(frame.basis.is_orthonormal() and frame.basis.determinant() > 0.999, [row.id, "surface frame"])
                var hit := _ray(p + up * 0.058, p - up * 0.015)
                _check(not hit.is_empty(), [row.id, "missing surface", t, u, x])
                if hit:
                    _check(p.distance_to(hit.position) < 0.002, [row.id, "surface height", p, hit.position])
                    # At a shared grid edge either adjacent face can answer.
                    # Check the height at the seam and both height and normal inside a face.
                    if not (row.hazard.has("road") and x == -0.125):
                        _check(hit.normal.dot(up) > 0.998, [row.id, "surface normal", p, hit.normal])
    kit.reset(model)

func _gate(model: Node3D, row: Dictionary) -> void:
    var pos := Vector3(0, 1.29, 0)
    match int(row.id):
        1222:
            pos.y = 0.56
        1223:
            pos = Vector3(0.367, 0.707, 0)
        1224:
            pos.y = 0.402
        1245:
            pos.x = 0.712
    for opened in [false, true]:
        _check(kit.passage(model, 1.0 if opened else 0.0), [row.id, "gate movement"])
        await physics_frame
        await physics_frame
        var hit := _ray(pos + Vector3.BACK * 6.7, pos + Vector3.FORWARD * 6.7)
        _check(hit.is_empty() == opened, [row.id, "gate open", opened, pos])
    kit.reset(model)

func _rail() -> void:
    if cars.size() != 5:
        _check(false, "missing train cars")
        return
    cars[0].rotate_y(0.67)
    for i in range(1, cars.size()):
        var a := cars[i - 1]
        var b := cars[i]
        _check(kit.couple(a, b), ["couple", i])
        var front := b.find_child("Mount_FrontCoupler", true, false) as Node3D
        var rear := a.find_child("Mount_RearCoupler", true, false) as Node3D
        _check(rear.global_position.distance_to(front.global_position) < 0.00001, ["coupler drift", i])
