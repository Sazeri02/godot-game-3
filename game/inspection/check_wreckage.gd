## Verify dynamic replacements from either GLBs or imported PackedScenes.
## godot --headless --path game -s inspection/check_wreckage.gd [-- --packed]
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Wreckage := preload("res://inspection/wreckage.gd")

var kit: Wreckage
var library: Library
var checks := 0
var failures := 0
var pieces := 0
var frames := 0
var roles := {}
var lowest := 0.0

func _initialize() -> void:
    library = Library.new(OS.get_cmdline_user_args().has("--packed"))
    kit = Wreckage.new(library)
    _test.call_deferred()

func _check(ok: bool, what) -> void:
    checks += 1
    if not ok:
        failures += 1
        if failures < 35:
            printerr("Book 15 ", what)

func _test() -> void:
    _check(kit.pairs.size() == 90, "impact pairs")
    _check(kit.replacement(-1) == 0 and not kit.spawn(-1), "absent intact id")
    _check(not kit.record(null) and not kit.reset(null), "null root")
    _check(not kit.pose(null, INF), "invalid time")
    for id in range(1390, 1480):
        var row: Dictionary = library.assets[id]
        var intact := int(row.replaces)
        var original: Dictionary = library.assets[intact]
        _check(row.revision == 4 and original.revision == 4, [id, "source revision"])
        _check(row.intact == original.name and kit.replacement(intact) == id, [id, "pair"])
        _check(kit.replacement(id) == 0 and not kit.spawn(id), [id, "recursive break"])
        var model := kit.spawn(intact)
        _check(model != null, [id, "spawn"])
        if not model:
            continue
        _check(not model.get_parent() and kit.record(model) == row, [id, "ownership"])
        _check(kit.bind(model, id) == model and not kit.bind(model, intact), [id, "rebind"])
        _check(not kit.pose(model, NAN), [id, "reject NaN"])
        root.add_child(model)
        model.position = Vector3(2.5, 1.7, -8.3)
        model.rotation = Vector3(-0.18, -0.751, 0.115)
        _verify(model, row)
        model.free()
    _check(roles.size() == 12, ["motion roles", roles])
    print("BOOK 15  ", kit.pairs.size(), " pairs  ", pieces, " pivots  ", frames, " phases  ", checks, " checks  ", failures, " errors")
    quit(0 if failures == 0 else 1)

func _verify(model: Node3D, row: Dictionary) -> void:
    var id := int(row.id)
    var home := model.transform
    var rest := {}
    var sample := {}
    var clouds := {}
    var moved := {}
    _check(row.pivots.size() == row.debris.size(), [id, "channel count"])
    for key: String in row.pivots:
        var node := model.find_child(key, true, false) as Node3D
        _check(node and row.debris.has(key), [id, key, "missing pivot"])
        if not node:
            continue
        var point := Motion.position_in_asset(model, node)
        _check(point.distance_to(Library.vector(row.pivots[key])) < 0.000015, [id, key, "wrong pivot"])
        rest[node] = node.transform
        pieces += 1
        roles[row.debris[key]] = true
        if key.begins_with("Tail_"):
            _check(node.get_parent().name == StringName(key.replace("Tail_", "Goldfish_")), [id, key, "tail parent"])
    for key: String in row.anchors:
        var anchor := model.find_child("Mount_" + key, true, false) as Node3D
        _check(anchor and Motion.position_in_asset(model, anchor).distance_to(Library.vector(row.anchors[key])) < 0.000015, [id, key, "mount"])
    for node: MeshInstance3D in model.find_children("*", "MeshInstance3D", true, false):
        var verts := PackedVector3Array()
        for i in node.mesh.get_surface_count():
            verts.append_array(node.mesh.surface_get_arrays(i)[Mesh.ARRAY_VERTEX])
        clouds[node] = verts
    for i in range(25):
        var t := i / 20.0
        _check(kit.pose(model, t) and model.transform == home, [id, t, "root placement"])
        frames += 1
        for part: Node3D in rest:
            var k := String(part.name)
            _check(part.transform.is_finite() and part.basis.determinant() > 0.0001, [id, k, t, "degenerate"])
            if not part.transform.is_equal_approx(rest[part]):
                moved[part] = true
                if t >= Wreckage.DURATION:
                    _check(row.debris[k] in Wreckage.IDLE, [id, t, k, "still moving"])
            if i == 7:
                sample[part] = part.transform
            if k == "Hatchling":
                _check(part.rotation_degrees.y >= -18.0 and part.rotation_degrees.y <= 19.0, [id, k, "turn limit"])
        for mesh: MeshInstance3D in clouds:
            var xf := Motion.transform_in_asset(model, mesh)
            if (xf * mesh.get_aabb()).position.y > -0.001:
                continue
            var points: PackedVector3Array = xf * clouds[mesh]
            var bottom := INF
            for p in points:
                bottom = minf(bottom, p.y)
            lowest = minf(lowest, bottom)
            _check(bottom > -0.001, [id, mesh.name, t, "below surface", bottom])
    var copy := model.duplicate() as Node3D
    _check(kit.bind(copy, id) == copy and kit.pose(copy, 0.35), [id, "pooled copy"])
    for part: Node3D in rest:
        var peer := copy.get_node(model.get_path_to(part)) as Node3D
        _check(peer.transform.is_equal_approx(sample[part]), [id, peer.name, "independent duplicate"])
        _check(moved.has(part) == (row.debris[String(part.name)] != "stay"), [id, part.name, "travel"])
    copy.free()
    for t in [0.35, -1.0, 1.0, 0.35]:
        _check(kit.pose(model, t, t != 1.0), [id, t, "seek"])
        for part: Node3D in rest:
            if t == 0.35:
                _check(part.transform.is_equal_approx(sample[part]), [id, part.name, "seek drift"])
            elif t == 1.0:
                _check(part.transform.is_equal_approx(rest[part]), [id, part.name, "idle disabled"])
    _check(kit.reset(model), [id, "reset"])
    for part: Node3D in rest:
        _check(part.transform.is_equal_approx(rest[part]), [id, part.name, "reset drift"])
