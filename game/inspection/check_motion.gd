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
        if spec.has("axis_vector"):
            var axis := Motion.direction(spec)
            if not axis.is_normalized():
                failures.append(record.name + " invalid direction " + key)
            if spec.action == "rot":
                if not Motion.pose(model, record, key, 47.0) or (node.basis * axis).distance_to(rest.basis * axis) > 0.0001:
                    failures.append(record.name + " axis wobble " + key)
            elif spec.action == "slide":
                for distance in limits:
                    if not Motion.pose(model, record, key, distance) or node.position.distance_to(rest.origin + rest.basis * axis * float(distance)) > 0.0001:
                        failures.append(record.name + " off axis " + key)
            Motion.reset(model)
        for amount in limits:
            if not Motion.pose(model, record, key, amount) or not node.transform.is_finite():
                failures.append(record.name + " invalid motion " + key)
            var full_turn: bool = spec.action == "rot" and is_zero_approx(fmod(amount, 360.0))
            if not is_zero_approx(amount) and not full_turn and node.transform.is_equal_approx(rest):
                failures.append(record.name + " ineffective motion " + key)
            if spec.action == "slide" and not is_equal_approx(node.position.distance_to(rest.origin), absf(amount)):
                failures.append(record.name + " travel " + key)
            if spec.action == "rot" and not node.position.is_equal_approx(rest.origin):
                failures.append(record.name + " origin drift " + key)
            for tether in record.get("tethers", []):
                var link := model.find_child(tether.part, true, false) as Node3D
                var end := model.find_child("Mount_" + tether.end, true, false) as Node3D
                if not link or not end:
                    failures.append(record.name + " missing attachment " + tether.part)
                    continue
                var offset := float(record.anchors[tether.end][1]) - float(record.pivots[tether.part][1])
                var actual: Vector3 = Motion.transform_in_asset(model, link) * (Vector3.UP * offset)
                if actual.distance_to(Motion.position_in_asset(model, end)) > 0.0001:
                    failures.append(record.name + " loose connection " + tether.part)
            if int(record.id) == 1495:
                var marker := model.find_child("Mount_Vehicle", true, false) as Node3D
                var deck_y := Motion.position_in_asset(model, marker).y
                if (amount < -5 and deck_y < 1.0) or (amount == 0 and absf(deck_y - 0.63) > 0.0001):
                    failures.append("Tilt bed orientation")
                var meshes := node.find_children("*", "MeshInstance3D", true, false)
                if node is MeshInstance3D:
                    meshes.append(node)
                for mesh in meshes:
                    var xf := Motion.transform_in_asset(model, mesh)
                    for surface in mesh.mesh.get_surface_count():
                        for vtx in mesh.mesh.surface_get_arrays(surface)[Mesh.ARRAY_VERTEX]:
                            if (xf * Vector3(vtx)).y < -0.001:
                                failures.append("Tilt crossing floor")
                                break
        Motion.reset(model)
        if not node.transform.is_equal_approx(rest):
            failures.append(record.name + " reset " + key)
        tested += 1
    if record.has("drive_ratios"):
        for driver in record.drive_ratios:
            var limits: Variant = record.motion[driver].range
            for step in 41:
                var travel := lerpf(0.0 if limits == null else float(limits[0]), 362.0 if limits == null else float(limits[1]), float(step)/40.0)
                if not Motion.pose(model, record, driver, travel):
                    failures.append(record.name + " drive failure")
                for driven in record.drive_ratios[driver]:
                    var part := model.find_child(driven, true, false) as Node3D
                    var rest: Transform3D = part.get_meta("library_rest")
                    var axis := Motion.direction(record.motion[driven])
                    var expected := travel * float(record.drive_ratios[driver][driven])
                    if record.id == 269:
                        expected = travel * 360.0 / 0.037
                    if record.motion[driven].action == "slide":
                        var goal := rest.translated_local(axis * expected)
                        if not part.transform.is_equal_approx(goal):
                            failures.append(record.name + " driven slide out of phase " + driven)
                    else:
                        var actual := rest.basis.inverse() * part.basis
                        if not actual.is_equal_approx(Basis(axis, deg_to_rad(expected))):
                            failures.append(record.name + " driven part out of phase " + driven)
        Motion.reset(model)
    if record.has("scissor"):
        var spec: Dictionary = record.motion[record.scissor.driver]
        for step in 31:
            var shift: float = lerpf(spec.range[0],spec.range[1],float(step)/30.0)
            if not Motion.pose(model,record,record.scissor.driver,shift):
                failures.append("Table slide")
            for bar in record.scissor.bars:
                var lower := model.find_child("Mount_Foot_"+bar.key,true,false)
                var upper := model.find_child("Mount_Cap_"+bar.key,true,false)
                var a := Motion.position_in_asset(model,lower)
                var b := Motion.position_in_asset(model,upper)
                var foot_height := float(record.scissor.get("base",0.174))
                var cap_height := foot_height + float(record.scissor.gap)
                if absf(a.y-foot_height)>0.0001 or absf(b.y-cap_height-shift)>0.0001 or absf(a.distance_to(b)-float(record.scissor.length))>0.0001:
                    failures.append("Scissor bars left the track at lift "+str(shift))
        Motion.reset(model)
    if record.has("linkage"):
        for deg in range(0, 361, 5):
            if not Motion.pose(model, record, record.linkage.driver, deg):
                failures.append(record.name + " linkage failure")
            for link in record.linkage.links:
                var pin := model.find_child("Mount_" + link.pin, true, false)
                var rod := model.find_child(link.rod, true, false)
                var ram := model.find_child(link.ram, true, false)
                var foot := Motion.transform_in_asset(model, rod)
                var head := Motion.position_in_asset(model, ram)
                if foot.origin.distance_to(Motion.position_in_asset(model, pin)) > 0.0001 or (foot * (Vector3.UP * float(link.length))).distance_to(head) > 0.0001:
                    failures.append("Rod separated from crank or crosshead")
                if absf(head.x - float(record.pivots[link.ram][0])) > 0.0001:
                    failures.append("Piston left bore")
        Motion.reset(model)
    if record.has("counterturn") or record.has("shutter") or record.has("rams") or record.id in [20,22,23]:
        check_sequence(model,record)
    model.free()

func check_sequence(model: Node3D, record: Dictionary) -> void:
    var base := {}
    for node in model.find_children("*", "Node3D", true, false):
        base[node] = node.transform
    for step in 21:
        var u := float(step) / 20.0
        for key in record.motion:
            var span: Variant = record.motion[key].range
            if span == null:
                continue
            var travel := float(span[0]) if (key == "Crane_Hook" or key.begins_with("Outrigger") or is_zero_approx(span[1])) else float(span[1])
            if not Motion.pose(model,record,key,travel*u):
                failures.append(record.name + " combined pose " + key)
        for tether in record.get("tethers", []):
            var node := model.find_child(tether.part,true,false) as Node3D
            var end := model.find_child("Mount_" + tether.end,true,false) as Node3D
            var delta := float(record.anchors[tether.end][1]) - float(record.pivots[tether.part][1])
            var tip := Motion.transform_in_asset(model,node) * (Vector3.UP * delta)
            if tip.distance_to(Motion.position_in_asset(model,end)) > 0.00015:
                failures.append(record.name + " lost link in sequence " + tether.part)
        for ram in record.get("rams", []):
            var piston := model.find_child(ram.rod, true, false)
            var pin := model.find_child("Mount_" + ram.end, true, false)
            var end := Motion.position_in_asset(model,piston)
            if end.distance_to(Motion.position_in_asset(model,pin)) > 0.0001:
                failures.append(record.name + " lost ram attachment")
        for follower in record.get("counterturn", {}):
            var part := model.find_child(follower,true,false) as Node3D
            var up := Motion.transform_in_asset(model,part).basis.y
            if up.distance_to(Vector3.UP) > 0.0001:
                failures.append(record.name + " failed to level " + follower)
        if record.has("shutter"):
            var parent := model.find_child(record.shutter.driver,true,false)
            var last: Vector3
            for i in parent.get_child_count():
                var part := parent.get_child(i)
                var point := Motion.position_in_asset(model,part)
                var ceiling := float(record.pivots[record.shutter.driver][1]) + float(record.shutter.turn) + float(record.shutter.radius)
                var pitch := float(record.shutter.get("pitch", 0.118))
                var stop_height := float(record.shutter.get("stop_y", ceiling - 0.01))
                if (step == 20 and point.y < stop_height) or point.y > ceiling + 0.001:
                    failures.append(record.name + " panel left the track")
                if i > 0 and absf(point.distance_to(last) - pitch) > 0.0339 * pitch:
                    failures.append(record.name + " discontinuity at panel " + str(i))
                last = point
        if record.id == 20:
            var mount := model.find_child("Mount_Pallet",true,false)
            var actual := Motion.position_in_asset(model,mount).y
            if absf(actual - float(record.anchors.Pallet[1]) - 1.398*u) > 0.0001:
                failures.append("Pallet did not follow forks")
        if record.id == 22:
            for side in ["L","R"]:
                var toe := model.find_child("Mount_Toe_" + side,true,false)
                var height := Motion.position_in_asset(model,toe).y
                if height < -0.0001 or (step == 20 and height > 0.048):
                    failures.append("Ramp toe missed the road at " + str(height))
    Motion.reset(model)
    for part in base:
        if not part.transform.is_equal_approx(base[part]):
            failures.append(record.name + " sequence restore " + part.name)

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

