## Exercise both available travel limits and reset. No gameplay or simulation.
extends SceneTree

const Motion := preload("res://inspection/motion.gd")
var tested := 0
var failures: Array[String] = []
var packed := false
var records := {}

func load_model(entry: Dictionary) -> Node3D:
    var path: String = "res://" + entry.file.trim_prefix("game/")
    if packed:
        return load(path).instantiate()
    var doc := GLTFDocument.new()
    var state := GLTFState.new()
    if doc.append_from_file(path, state) != OK:
        return null
    return doc.generate_scene(state)

func check_motion(record: Dictionary) -> void:
    var model := load_model(record)
    if model == null:
        failures.append(record.name)
        return
    for key in record.motion:
        var node := model.find_child(key, true, false) as Node3D
        if not node or not record.pivots.has(key):
            failures.append(record.name + " missing pivot " + key)
            continue
        var rest := node.transform
        var spec: Dictionary = record.motion[key]
        var limits: Array = [-90, 90] if spec.range == null else spec.range
        for amount in limits:
            if not Motion.pose(model, record, key, amount) or not node.transform.is_finite():
                failures.append(record.name + " invalid motion " + key)
            if not is_zero_approx(amount) and node.transform.is_equal_approx(rest):
                failures.append(record.name + " ineffective motion " + key)
            if spec.action == "slide" and not is_equal_approx(node.position.distance_to(rest.origin), absf(amount)):
                failures.append(record.name + " travel " + key)
            if spec.action == "rot" and not node.position.is_equal_approx(rest.origin):
                failures.append(record.name + " origin drift " + key)
        Motion.reset(model)
        if not node.transform.is_equal_approx(rest):
            failures.append(record.name + " reset " + key)
        tested += 1
    model.free()

func _initialize() -> void:
    packed = "--packed" in OS.get_cmdline_user_args()
    for path in DirAccess.get_files_at("res://catalog"):
        if not path.ends_with(".json"):
            continue
        for record in JSON.parse_string(FileAccess.get_file_as_string("res://catalog/" + path)):
            records[int(record.id)] = record
            if record.has("motion"):
                check_motion(record)
    for id in range(1205, 1215):
        var record: Dictionary = records[id]
        if not is_equal_approx(record.rail_spacing, 1.447):
            failures.append("track spacing " + record.name)
        if id < 1214 and not is_equal_approx(record.anchors.FrontCoupler[1], 0.774):
            failures.append("coupler height " + record.name)
    for id in range(1216, 1221):
        var record: Dictionary = records[id]
        for end in ["In", "Out"]:
            if not is_zero_approx(record.anchors[end][1]):
                failures.append("road datum " + record.name)
    if not tested:
        failures.append("no motion records")
    for error in failures:
        printerr(error)
    print("POSED AND RESET ", tested, " JOINTS | ", failures.size(), " ERRORS")
    quit(0 if failures.is_empty() else 1)

