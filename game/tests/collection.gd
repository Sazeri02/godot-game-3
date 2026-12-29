## godot --headless --path game -s tests/collection.gd [-- --raw]
## Optional --ids 1,210,1270 limits the run to particular exhibits.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Collection := preload("res://play/collection.gd")
var db: Library
var stand: Collection
var checked := 0
var failures := 0
var models := 0
var labels := 0
var selected := 0
var worst := 0.0
var worst_id := 0
var counts := {}


func _initialize() -> void:
    _run.call_deferred()


func check(condition: bool, message: String) -> void:
    checked += 1
    if not condition:
        if failures < 30:
            push_error("Gallery %04d • %s" % [selected, message])
        failures += 1


func _run() -> void:
    var args := OS.get_cmdline_user_args()
    db = Library.new(not "--raw" in args)
    stand = Collection.new()
    root.add_child(stand)
    check(not stand.perform(), "action on empty stand")
    check(not stand.exhibit(db, -1), "bad id")
    stand.sample(.12)
    stand.transform = Transform3D(Basis(Vector3.UP, .47), Vector3(67,4,-53))
    var ids := PackedInt32Array()
    if "--ids" in args:
        for key in args[args.find("--ids") + 1].split(","):
            ids.append(int(key))
    else:
        for key in range(1,1501):
            ids.append(key)
    var start := Time.get_ticks_msec()
    for key in ids:
        selected = key
        _visit(key)
        if models % 25 == 0:
            await process_frame
    var previous := stand.model
    check(not stand.exhibit(db, 0) and stand.model == previous, "failed change cleared the display")
    stand.free()
    check(not is_instance_valid(previous), "model outlived gallery")
    print("Actions per book ", counts)
    print("Longest setup %.2f ms, %04d" % [worst,worst_id])
    print("%d exhibits, %d actions, %d checks, %d errors in %.2fs (%s)" % [
        models,labels,checked,failures,(Time.get_ticks_msec() - start)/1000.,
        "packed" if db.packed else "raw"])
    quit(1 if failures else 0)


func _visit(key: int) -> void:
    var before := stand.model
    var entry: Dictionary = db.assets[key]
    var stamp := Time.get_ticks_usec()
    var loaded := stand.exhibit(db,key)
    var ms := (Time.get_ticks_usec() - stamp) / 1000.
    if ms > worst:
        worst = ms
        worst_id = key
    check(loaded, "missing model")
    if not loaded:
        return
    models += 1
    check(not is_instance_valid(before), "previous model retained")
    check(stand.model.get_parent() == stand and stand.get_child_count() == 1, "bad hierarchy")
    check(stand.find_children("*","Light3D",true,false).is_empty(), "supplied its own lighting")
    var box := stand.bounds
    check(box.is_finite() and box.has_volume(), "invalid box")
    check(absf(box.get_center().x) < .0002 and absf(box.get_center().z) < .0002 and absf(box.position.y) < .0002, "not centred at floor level")
    check(box.size.distance_to(Library.vector(entry.size)) < .0002, "wrong scale")
    check(stand.framing_bounds.grow(.0003).encloses(box), "framing smaller than asset")
    check(stand.model.basis.z.dot(Vector3.BACK) > .999, "wrong forward direction")
    var has_demo := not stand.action_label().is_empty()
    var items := stand.model.find_children("*", "Node3D", true, false)
    items.append(stand.model)
    var meshes := stand.model.find_children("*", "MeshInstance3D", true, false)
    meshes.append_array(stand.model.find_children("*", "MultiMeshInstance3D", true, false))
    check(not meshes.is_empty(), "empty exhibit")
    var plain := {}
    if has_demo:
        labels += 1
        counts[entry.book] = counts.get(entry.book, 0) + 1
        for phase in [.12,.29,.49,.72]:
            stand.sample(1.0 + phase * stand._duration)
            plain[phase] = _visual_pose(meshes)
    stand.sample(1.0)
    check(stand.perform() == has_demo, "button availability")
    check(not stand.perform(), "double activation")
    var changed := false
    var snapshot := []
    for phase in [.0,.12,.29,.49,.72,.13,.49,1.0,1.36]:
        stand.sample(1.0 + phase * stand._duration)
        var valid := true
        for part: Node3D in items:
            if not part.transform.is_finite():
                valid = false
        check(valid, "non-finite pose")
        if plain.has(phase):
            var pose := _visual_pose(meshes)
            if pose != plain[phase]:
                changed = true
            if phase == .49:
                if snapshot.is_empty():
                    snapshot = pose
                else:
                    check(snapshot == pose, "pose changed after seeking")
    if has_demo:
        check(changed, "empty action " + stand.action_label())
        check(stand.perform(), "second take refused")
        stand.sample(24.3)
    check(stand.model.visible, "display did not settle")
    if models % 100 == 0:
        print("Visited ", models, " / ", selected, " • ", failures, " errors")


## Compare the shot at the same time with and without pressing the button.
## Visibility, materials, wind, animation and the root all count.
func _visual_pose(meshes: Array) -> Array:
    var pose := []
    for part: Node3D in meshes:
        pose.append(part.is_visible_in_tree())
        if not part.is_visible_in_tree():
            continue
        pose.append(Motion.transform_in_asset(stand, part))
        if part is MeshInstance3D:
            for slot in part.get_surface_override_material_count():
                pose.append(part.get_surface_override_material(slot))
            pose.append(part.material_override)
    var fields: Array = stand.model.get_meta("fields",[])
    if not fields.is_empty():
        pose.append(fields[0].get_shader_parameter("wind"))
    return pose
