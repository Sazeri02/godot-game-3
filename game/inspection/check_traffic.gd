## Exercise all 55 vehicles with Godot's raw loader or imported PackedScenes.
## godot --headless --path game -s inspection/check_traffic.gd
## Add -- --packed after the editor import.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Fleet := preload("res://inspection/traffic.gd")
const Motion := preload("res://inspection/motion.gd")
const Routes := preload("res://inspection/routes.gd")
var fleet: Fleet
var library: Library
var routes: Routes
var count := 0
var errors := 0
var motions := 0
var shapes := 0
var mounts := 0
var vehicles := 0
var route_tests := 0


func require(ok: bool, details: String) -> void:
    count += 1
    if not ok:
        errors += 1
        push_error(details)


func _initialize() -> void:
    library = Library.new(OS.get_cmdline_user_args().has("--packed"))
    fleet = Fleet.new(library)
    routes = Routes.new(library)
    call_deferred("_run")


func _run() -> void:
    require(fleet.spawn(930) == null, "Accepted a prop outside the fleet")
    var road := routes.segment(625)
    var bend := routes.segment(632)
    var track := routes.segment(690)
    var arc := routes.segment(691)
    for id in range(1150, 1205):
        var model := fleet.spawn(id, true)
        require(model != null, "Cannot spawn %d" % id)
        if not model:
            continue
        vehicles += 1
        var row := fleet.record(model)
        require(int(row.revision) == 4 and int(row.id) == id, "Record %d" % id)
        var label := str(id) + " "
        _inventory(model, row, label)
        _cycle(model, row, label)
        _equipment(model, row, label)
        if id < 1195:
            _route(model, road, false, label)
            _route(model, bend, true, label)
            track.add_child(model)
            require(not fleet.follow(model, routes, "Main", 6.0), label + "road vehicle accepted rail")
            track.remove_child(model)
        elif id == 1204:
            _route(model, track, false, label)
            _route(model, arc, false, label)
        model.free()
    for segment in [road, bend, track, arc]:
        segment.free()
    await _doorway(1160, Vector3(.21, 1.51, -4.2), Vector3(.21, 1.51, -2.1))
    await _doorway(1176, Vector3(.21, 2.01, -5.2), Vector3(.21, 2.01, -3.2))
    await _doorway(1203, Vector3(1.8, 1.41, .211), Vector3(-1.8, 1.41, .211))
    require(vehicles == 55, "Missing traffic records")
    require(route_tests == 92, "Missing road and rail samples")
    print("Traffic ", "packed" if library.packed else "raw", " / ", vehicles, " vehicles / ", motions, " joints / ", mounts, " mounts / ", shapes, " boxes / ", route_tests, " route passes / ", count, " checks / ", errors, " failures")
    quit(1 if errors else 0)


func _inventory(model: Node3D, row: Dictionary, label: String) -> void:
    Motion.reset(model)
    for key in row.anchors:
        var node := Fleet.socket(model, key)
        require(node != null, label + key)
        if node:
            var p := Motion.position_in_asset(model, node)
            require(p.distance_to(Library.vector(row.anchors[key])) < .00011, label + key + " mount")
            mounts += 1
    var boxes := model.find_children("*", "CollisionShape3D", true, false)
    require(boxes.size() == row.bodies.size(), label + "collision count")
    require(fleet.solid(model) == 0, label + "duplicate collision")
    for body: Dictionary in row.bodies:
        var found := false
        for box: CollisionShape3D in boxes:
            var host := box.get_parent().get_parent()
            if (body.part == "Hull" and host != model) or (body.part != "Hull" and str(host.name) != body.part):
                continue
            var p := Motion.position_in_asset(model, box)
            if p.distance_to(Library.vector(body.p)) < .00011 and (box.shape as BoxShape3D).size.is_equal_approx(Library.vector(body.size)):
                found = true
                break
        require(found, label + body.part + " collision placement")
        shapes += 1
    var lights := 2 if row.anchors.has("Headlight_L") else (1 if row.anchors.has("Beam") else 0)
    require(fleet.lights(model) == lights and fleet.lights(model, false) == lights, label + "headlight mounts")
    var lamps := model.find_children("*", "SpotLight3D", true, false)
    require(lamps.size() == lights, label + "duplicate beams")
    for lamp: SpotLight3D in lamps:
        require(not lamp.visible, label + "beam visibility")


func _cycle(model: Node3D, row: Dictionary, label: String) -> void:
    for key in row.motion:
        var joint := model.find_child(key, true, false) as Node3D
        require(joint != null, label + key)
        if not joint:
            continue
        var limits: Variant = row.motion[key].range
        var q := 75.0
        if limits != null:
            q = float(limits[0]) if absf(limits[0]) > absf(limits[1]) else float(limits[1])
        var start := joint.transform
        require(fleet.operate(model, key, q), label + key + " refused")
        require(joint.transform.is_finite() and not joint.transform.is_equal_approx(start), label + key + " did not move")
        Motion.reset(model)
        require(joint.transform.is_equal_approx(start), label + key + " reset")
        motions += 1
    require(not fleet.drive(model, INF) and not fleet.deploy(model, NAN), label + "invalid value accepted")
    require(not fleet.operate(model, "MissingJoint", 1.0), label + "accepted unknown joint")
    for distance in [4.381, -3.021, 1132.44]:
        require(fleet.drive(model, distance, .62, 1.356), label + "travel")
        for table in ["roll", "idlers", "carriers"]:
            for key in row.get(table, {}):
                var wheel := model.find_child(key, true, false) as Node3D
                var r := float(row[table][key])
                var expected := Basis(Vector3.RIGHT, fposmod(distance / r, TAU))
                require(wheel.basis.is_equal_approx(expected), label + key + " wrong travel")
        if row.has("crank"):
            for key in ["Pedal_L", "Pedal_R"]:
                var plate := model.find_child(key, true, false) as Node3D
                require(Motion.transform_in_asset(model, plate).basis.y.is_equal_approx(Vector3.UP), label + key + " pedal tilted")
        if row.has("treads"):
            var track := model.get_node_or_null("RunningTracks") as MultiMeshInstance3D
            require(track != null, label + "missing track")
            if track:
                var chain := track.multimesh
                require(chain.instance_count == 36, label + "missing links")
                var pitch := (4.0 * float(row.treads.half) + TAU * float(row.treads.radius)) / 36.0
                for i in 36:
                    var station := float(distance) + pitch * i
                    var xform := Fleet.shoe(row.treads, station)
                    # The headless dummy renderer returns identity on readback.
                    # OpenGL CI additionally verifies all 36 submitted transforms.
                    if DisplayServer.get_name() != "headless":
                        require(chain.get_instance_transform(i).is_equal_approx(xform), label + "track frame")
                    var next := Fleet.shoe(row.treads, station + pitch).origin
                    var spacing := xform.origin.distance_to(next)
                    require(spacing > pitch * .97 and spacing < pitch * 1.001, label + "track continuity")
                    require(is_equal_approx(xform.basis.determinant(), 1.0), label + "track deformation")
    Motion.reset(model)


func _equipment(model: Node3D, row: Dictionary, label: String) -> void:
    for j in 9:
        var t := float(j) / 8.0
        require(fleet.deploy(model, t), label + "service operation")
        for joint: String in row.motion:
            var node := model.find_child(joint, true, false) as Node3D
            require(node.transform.is_finite(), label + joint + " non-finite")
        for span in row.get("falls", []):
            var line := model.find_child(span.cable, true, false) as Node3D
            var hook := model.find_child(span.driver, true, false) as Node3D
            var path := Motion.transform_in_asset(model, line)
            var actual := Motion.position_in_asset(model, hook)
            var end := path * (Vector3.DOWN * float(span.length))
            require(path.basis.y.normalized().is_equal_approx(Vector3.UP), label + "cable tilted")
            require(end.distance_to(actual) < .0001, label + "broken cable")
        if row.anchors.has("Platform"):
            var platform := Fleet.socket(model, "Platform")
            require(Motion.transform_in_asset(model, platform).basis.y.is_equal_approx(Vector3.UP), label + "tilted platform")
        if row.anchors.has("RampFoot"):
            var foot := Motion.position_in_asset(model, Fleet.socket(model, "RampFoot"))
            require(foot.y > -.0001 and (j < 8 or foot.y < .002), label + "ramp ground contact")
    if int(row.id) == 1203:
        var cable := Vector3(1.5, 6.133, -12.3)
        model.rotation.y = .73
        require(Fleet.align_socket(model, "Wire", cable), label + "mount alignment")
        var pin := model.transform * Motion.position_in_asset(model, Fleet.socket(model, "Wire"))
        require(pin.is_equal_approx(cable), label + "wire missed")
        model.transform = Transform3D.IDENTITY
    require(fleet.deploy(model, 0.0), label + "stow")


func _route(model: Node3D, surface: Node3D, reverse: bool, label: String) -> void:
    surface.add_child(model)
    var path: Dictionary = routes.record(surface).courses.Main
    var center := .5 * Routes.length(path)
    var result := fleet.follow(model, routes, "Main", center, 0.0, reverse, 2.148)
    require(result and model.transform.is_finite(), label + "road or rail sample")
    var f := routes.sample(surface, "Main", center)
    var direction := -1.0 if reverse else 1.0
    require(model.basis.z.dot(f.basis.z * direction) > .9, label + "travel direction")
    require(absf(model.basis.determinant() - 1.0) < .00001, label + "skewed body")
    surface.remove_child(model)
    route_tests += 1


func _doorway(id: int, start: Vector3, end: Vector3) -> void:
    var model := fleet.spawn(id, true)
    root.add_child(model)
    var query := PhysicsRayQueryParameters3D.create(start, end)
    for open in [false, true, false]:
        if id == 1176:
            fleet.deploy(model, 1.0 if open else 0.0)
        else:
            require(fleet.doors(model, 1.0 if open else 0.0), "%d doors" % id)
        await physics_frame
        await physics_frame
        var blocked := not model.get_world_3d().direct_space_state.intersect_ray(query).is_empty()
        require(blocked != open, "%d doorway ray (open=%s)" % [id, open])
    model.free()
