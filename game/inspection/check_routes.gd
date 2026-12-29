## Run with godot4.8 --headless --path game -s inspection/check_routes.gd [-- --packed]
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Routes := preload("res://inspection/routes.gd")
const Motion := preload("res://inspection/motion.gd")
const Workshop := preload("res://inspection/workshop.gd")

var library: Library
var kit: Routes
var joins := 0
var rays := 0
var rejected := 0
var courses := 0
var parked := 0
var errors := 0
var checks := 0
var probes := {}
var models := {}
var world: Node3D

func _init() -> void:
    call_deferred("run")

func expect(success: bool, message: String) -> void:
    checks += 1
    if not success:
        if errors < 20:
            push_error(message)
        errors += 1

func test_ports(model: Node3D, row: Dictionary) -> void:
    for key in row.get("links", {}):
        var link: Dictionary = row.links[key]
        var other: Node3D = probes[link.mode]
        var allowed: bool = not link.get("launch", false) and not link.get("internal", false)
        if int(row.id) == 695 and key == "Out":
            allowed = false
        var width: float = kit.record(other).links.In.width
        var context := "%d %s" % [row.id, key]
        var same := absf(width - float(link.width)) < 0.0005
        expect(kit.snap(model, other, key) == (allowed and same), "Width " + context)
        expect(kit.snap(model, other, key, "In", true) == allowed, "Join " + context)
        if not allowed:
            rejected += 1
            continue
        var p := (model.find_child("Mount_" + key, true, false) as Node3D).global_position
        var q := (other.find_child("Mount_In", true, false) as Node3D).global_position
        var ap := (model.find_child("Mount_" + key + "Axis", true, false) as Node3D).global_position
        var aq := (other.find_child("Mount_InAxis", true, false) as Node3D).global_position
        expect(p.distance_to(q) < 0.0002 and (ap + aq - p - q).length() < 0.0003, context)
        joins += 1

func ray(model: Node3D, a: Vector3, b: Vector3) -> Dictionary:
    rays += 1
    var query := PhysicsRayQueryParameters3D.create(model.to_global(a), model.to_global(b))
    return model.get_world_3d().direct_space_state.intersect_ray(query)

func test_road(model: Node3D, row: Dictionary) -> void:
    for key in row.get("courses", {}):
        var course: Dictionary = row.courses[key]
        var span := Routes.length(course)
        var width := INF
        for pair in course.strip:
            width = minf(width, Library.vector(pair[0]).distance_to(Library.vector(pair[1])))
        var context := "%d %s" % [row.id, key]
        courses += 1
        for k in 29:
            var s := lerpf(0.041, span - 0.041, k / 28.0)
            var pose := kit.sample(model, key, s)
            expect(pose.basis.y.y > 0.8 and absf(pose.basis.determinant() - 1) < 0.0001, context)
            if course.mode != "road":
                continue
            for x in [-0.385, 0.0, 0.385]:
                var p := kit.sample(model, key, s, width * x).origin
                var hit := ray(model, p + 0.19 * Vector3.UP, p - 0.19 * Vector3.UP)
                var pass_ray: bool = not hit.is_empty() and hit.collider == model.get_node("RouteSurface")
                if pass_ray:
                    var distance := model.to_local(hit.position).distance_to(p)
                    pass_ray = distance < 0.081 and hit.normal.y > 0.781
                expect(pass_ray, "%s at %.3f %s" % [context, s, p])
    if row.has("gap"):
        var gap := Library.vector(row.gap)
        expect(ray(model, gap + Vector3.UP, gap - 2 * Vector3.UP).is_empty(), "Gap %d" % row.id)
    for key in row.get("laybys", {}):
        var vehicle := kit.park(model, key, 210 if int(row.laybys[key].vehicle) == 1 else 0)
        var spot := Library.vector(row.anchors[key])
        var below := ray(model, spot + Vector3.UP, spot - Vector3.UP)
        expect(vehicle != null and not below.is_empty(), "Layby %d %s" % [row.id, key])
        parked += 1
    if row.get("fixtures", {}):
        expect(kit.lights(model, false) == row.fixtures.size(), "Lights %d" % row.id)
        expect(kit.lights(model) == row.fixtures.size(), "Relight %d" % row.id)

func test_mechanisms() -> void:
    expect(not kit.snap(models[625], models[690]), "Wrong mode")
    expect(not kit.snap(models[625], models[625]), "Self join")
    expect(kit.pickup(models[700], "Main", 2.2, 0, 0, true) == null, "Reverse launch")
    expect(kit.pickup(models[640], "Main", 10.0) != null, "Loaded pickup")
    for state in ["Halt", "Go", "Caution"]:
        for side in ["Up", "Down"]:
            var signals: Node3D = models[696]
            expect(kit.aspect(signals, side, state), "Signal " + state)
            for key in ["Halt", "Go", "Caution"]:
                var lens := signals.find_child(side + "_" + key, true, false) as MeshInstance3D
                expect((lens.material_override == null) == (key == state), side + state)
    var truck := library.instance(1)
    var sign_model := Workshop.new(library).couple(truck, 1, 729, 41)
    expect(sign_model != null and Motion.pose(sign_model, library.assets[729], "Arrow", 180), "Tow sign")
    truck.free()
    var middle := Vector3.UP * 0.73
    var through := Vector3.RIGHT * 1.2
    expect(not ray(models[685], middle + through, middle - through).is_empty(), "Closed gate")
    expect(not ray(models[712], middle + Vector3.BACK, middle - Vector3.BACK).is_empty(), "Pier")
    var arch := middle + Vector3.RIGHT * 1.53
    expect(ray(models[712], arch + Vector3.BACK, arch - Vector3.BACK).is_empty(), "Open arch")
    var track := Vector3(3.864, 1.226, -1.92)
    expect(ray(models[694], track + through, track - through).is_empty(), "Raised boom")
    for move in [[685, "LatchGate", 97], [689, "Cartridge_1", -1.196], [694, "Boom_E", 83],
            [707, "Lip", -87], [717, "Ramp", 22], [718, "Apron_0", -84], [718, "Apron_1", 84],
            [719, "Float_0", 3], [719, "Float_1", -3], [719, "Float_2", 1], [719, "Float_3", -2]]:
        expect(kit.pose(models[move[0]], move[1], move[2]), str(move))
    expect(not kit.snap(models[718], models[717], "Handoff_1", "Out"), "Raised embarkation")
    await physics_frame
    await physics_frame
    expect(ray(models[685], middle + through, middle - through).is_empty(), "Open gate")
    expect(not ray(models[694], track + through, track - through).is_empty(), "Lowered boom")
    for id in [707, 717, 718, 719]:
        var model: Node3D = models[id]
        var span := Routes.length(library.assets[id].courses.Main)
        for i in 37:
            var frame := kit.sample(model, "Main", span * (i + 0.38) / 37, 1.71)
            var delta := frame.basis.y * 0.145
            var result := ray(model, frame.origin + delta, frame.origin - delta)
            expect(not result.is_empty() and frame.origin.distance_to(model.to_local(result.position)) < 0.019, "Moving surface %d %d" % [id, i])

func run() -> void:
    library = Library.new("--packed" in OS.get_cmdline_user_args())
    kit = Routes.new(library)
    world = Node3D.new()
    root.add_child(world)
    probes = {"road": kit.segment(625), "barrier": kit.segment(680), "rail": kit.segment(690)}
    for node in probes.values():
        world.add_child(node)
    for id in range(625, 730):
        var model := kit.segment(id, true)
        expect(model != null, "Load %d" % id)
        if model:
            world.add_child(model)
            models[id] = model
            model.position = Vector3((id % 11 - 5) * 63.0, 3.478, (floori((id - 625) / 11.0) - 5) * 63.0)
            model.rotation.y = id * 0.7
            test_ports(model, library.assets[id])
    await physics_frame
    await physics_frame
    for id in models:
        test_road(models[id], library.assets[id])
    await test_mechanisms()
    world.free()
    print("Routes %d models, %d joins, %d exclusions, %d courses, %d bays, %d physics rays, %d checks, %d errors" %
        [models.size(), joins, rejected, courses, parked, rays, checks, errors])
    quit(int(errors != 0))

