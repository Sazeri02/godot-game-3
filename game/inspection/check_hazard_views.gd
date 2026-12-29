## Exercise every installation, including nested actuation after time seeks.
## godot --headless --path game -s inspection/check_hazard_views.gd -- --raw
extends SceneTree

const Shots := preload("res://inspection/hazards_view.gd")
const Stage := preload("res://inspection/hazards_view.tscn")

var sweeps := 0

func _initialize() -> void:
    _verify.call_deferred()

func _verify() -> void:
    var subjects := {}
    var failures := []
    var frames := 0
    for name: String in Shots.SHOTS:
        var stage := Stage.instantiate() as Shots
        stage.view = name
        stage.demonstrate = false
        stage.solid = true
        root.add_child(stage)
        if not stage.get_viewport().get_camera_3d() or stage.actors.is_empty():
            failures.append([name, "empty view"])
        for t in range(24):
            stage.seek(0.731 * t)
            await physics_frame
            await physics_frame
            for actor: Dictionary in stage.actors:
                var node: Node3D = actor.model
                subjects[int(actor.id)] = true
                if not node.global_transform.is_finite() or not node.is_visible_in_tree():
                    failures.append([name, actor.id, t])
                var count := 0
                for item in node.find_children("*", "MeshInstance3D", true, false):
                    count += 1
                    if not item.global_transform.is_finite():
                        failures.append([name, actor.id, t, item.name])
                if not count:
                    failures.append([name, actor.id, "missing geometry"])
                _clearance(stage.view, node, int(actor.id), t, failures)
                frames += 1
        if name == "RoadCrew":
            await _switch(stage, failures)
        stage.free()
        await process_frame
    for id in range(1205, 1270):
        if not subjects.has(id):
            failures.append(["missing asset", id])
    print("Installed ", subjects.size(), " models in ", Shots.SHOTS.size(), " scenes at ", frames, " poses. ", sweeps, " solid queries. Failures ", failures)
    quit(0 if failures.is_empty() else 1)



static func _press(stage: Shots, key: Key) -> void:
    var event := InputEventKey.new()
    event.keycode = key
    event.pressed = true
    stage._unhandled_input(event)

func _switch(stage: Shots, failures: Array) -> void:
    _press(stage, KEY_RIGHT)
    await process_frame
    if stage.view != "CinderValley" or stage.train.size() != 6 or not stage.gate:
        failures.append(["scene change", stage.view])
        return
    var old_train: WeakRef = weakref(stage.train[0])
    var before: float = stage.elapsed
    _press(stage, KEY_PERIOD)
    if stage.demonstrate or stage.elapsed <= before:
        failures.append(["step forward"])
    _press(stage, KEY_COMMA)
    if not is_equal_approx(stage.elapsed, before):
        failures.append(["step backward"])
    var previous := stage.night
    _press(stage, KEY_N)
    await process_frame
    if previous == stage.night or stage.view != "CinderValley" or old_train.get_ref():
        failures.append(["night change", stage.view])
    var cam := stage.get_viewport().get_camera_3d()
    var start := cam.transform
    var event := InputEventMouseMotion.new()
    event.button_mask = MOUSE_BUTTON_MASK_LEFT
    event.relative = Vector2(56, 29)
    stage._unhandled_input(event)
    if cam.transform.is_equal_approx(start):
        failures.append(["orbit"])
    _press(stage, KEY_R)
    if not cam.transform.is_equal_approx(start):
        failures.append(["reset camera"])
    _press(stage, KEY_LEFT)
    await process_frame
    if stage.view != "RoadCrew" or stage.train.size() or stage.gate:
        failures.append(["scene reset", stage.view])
    _press(stage, KEY_SPACE)
    if not stage.demonstrate:
        failures.append(["resume"])



func _clearance(view: String, model: Node3D, id: int, sample: int, failures: Array) -> void:
    for shape: CollisionShape3D in model.find_children("Solid*", "CollisionShape3D", true, false):
        var parent := shape.get_parent() as AnimatableBody3D
        var query := PhysicsShapeQueryParameters3D.new()
        query.shape = shape.shape
        query.transform = shape.global_transform
        query.exclude = [parent.get_rid()]
        sweeps += 1
        for hit: Dictionary in root.world_3d.direct_space_state.intersect_shape(query):
            var other := hit.collider as AnimatableBody3D
            if not other or not other.has_meta("hazard_id"):
                continue
            var oid := int(other.get_meta("hazard_id"))
            if id == oid:
                continue
            # Logs, loose fruit, snow and boulders should meet the surface.
            if oid in [1238, 1242, 1254]:
                var owner := other.shape_find_owner(hit.shape)
                if other.shape_owner_get_owner(owner).name == "Deck":
                    continue
            failures.append([view, id, parent.get_meta("part"), oid, other.get_meta("part"), sample])
