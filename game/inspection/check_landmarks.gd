## Exercise the same Godot API as the campaign and the landmark view.
## Run headless with --script inspection/check_landmarks.gd, add -- --packed
## to check the editor-imported resources after a complete project import.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Landmarks := preload("res://inspection/landmarks.gd")
const Routes := preload("res://inspection/routes.gd")

var library: Library
var places: Landmarks
var errors := 0
var checks := 0
var casts := 0
var stops := 0
var motions := 0
var lanes := 0
var surfaces := 0

func _init() -> void:
    call_deferred("run")

func expect(ok: bool, reason: String) -> void:
    checks += 1
    if not ok:
        if errors < 24:
            push_error(reason)
        errors += 1

func ray(site: Node3D, start: Vector3, end: Vector3) -> Dictionary:
    casts += 1
    var query := PhysicsRayQueryParameters3D.create(site.to_global(start), site.to_global(end))
    query.hit_from_inside = true
    return site.get_world_3d().direct_space_state.intersect_ray(query)

func marker(site: Node3D, key: String) -> Node3D:
    return site.find_child("Mount_" + key, true, false) as Node3D

func test_receipt(site: Node3D, row: Dictionary) -> void:
    var label := str(row.id) + " receipt"
    var wrong := library.instance(211)
    site.add_child(wrong)
    expect(places.receive(site, 211, wrong) == null and wrong.get_parent() == site, label + " rejected item")
    wrong.free()
    if not row.has("receive"):
        expect(places.receive(site) == null, label + " absent")
        return
    var fit: Dictionary = row.receive
    var which := int(fit.default)
    var key: String = fit.slot
    var slot := marker(site, key)
    var item := places.receive(site)
    expect(item != null and item.get_parent() == slot, label + " at " + key)
    if not item:
        return
    stops += 1
    expect(places.receive(site) == null, label + " duplicate")
    var data: Dictionary = library.assets[which]
    if data.get("travel_part") == "Harness":
        var harness := item.find_child("Harness", true, false) as Node3D
        expect(harness != null and not harness.visible, label + " straps removed")
    var center := (Library.vector(data.minimum) + Library.vector(data.maximum)) * 0.5
    center.y = float(data.minimum[1])
    if fit.get("origin", false) or row.has("rail_stop"):
        center = Vector3.ZERO
    var expected := Vector3.UP * Landmarks.SHELF_GAP
    if fit.has("attach"):
        center = Library.vector(data.anchors[fit.attach])
        expected = Vector3.ZERO
    expect((item.transform * center).distance_to(expected) < 0.00005, label + " fit")
    expect(item.basis.is_equal_approx(Basis(Vector3.UP, deg_to_rad(float(fit.yaw)))), label + " orientation")
    var turn := item.transform
    for sample in [0.0, 4.013, 11.53, 21.733]:
        expect(places.animate(site, sample), label + " timed motion")
        var expected_pose := Motion.transform_in_asset(site, slot) * turn
        expect(Motion.transform_in_asset(site, item).is_equal_approx(expected_pose), label + " linkage")
    if which == 210:
        item.free()
        var truck := places.arrival(site, 210)
        var deck := marker(truck, "Deck")
        var cake := deck.get_child(0) as Node3D
        var straps := cake.find_child("Harness", true, false) as Node3D
        expect(straps != null and straps.visible, "Cake secured on truck")
        expect(places.receive(site, 210, cake) == cake, "Wedding delivery preserves cake instance")
        expect(straps != null and not straps.visible, "Cake plated without restraints")
        expect(cake.get_parent() == slot and not deck.get_child_count(), "Wedding unload")
        truck.free()
    elif row.has("rail_stop"):
        item.free()
        var other := 336 if which == 1204 else 1204
        expect(places.receive(site, other) != null, label + " other rail vehicle")

func test_lane(site: Node3D, row: Dictionary) -> void:
    var label := str(row.id) + " through road"
    var slot: String = row.landmark_lane
    var props: Dictionary = row.passages[slot]
    expect(places.gate(site, 1.0), label + " open")
    lanes += 1
    for backwards in [false, true]:
        var start := places.lane_pose(site, 0.0, backwards)
        var end := places.lane_pose(site, 1.0, backwards)
        var fwd := (end.origin - start.origin).normalized()
        expect(fwd.is_equal_approx(start.basis.z), label + " orientation")
        expect(absf(start.origin.y - Landmarks.FLOOR_GAP) < 0.0001, label + " height")
        for height in [0.17, 1.2, 2.871]:
            for x in [-1.151, 0.0, 1.151]:
                var offset := Vector3(x, height, 0)
                expect(ray(site, start.origin + offset, end.origin + offset).is_empty(), label + " clear")
    if props.has("driver"):
        expect(places.gate(site, 0), label + " close")
        await physics_frame
        await physics_frame
        expect(not ray(site, Vector3(0, 1, 4), Vector3(0, 1, -4)).is_empty(), label + " barrier")
        expect(places.gate(site, 1.0), label + " reopen")
        await physics_frame
        await physics_frame
        expect(ray(site, Vector3(0, 1, 4), Vector3(0, 1, -4)).is_empty(), label + " clear again")


func test_jump(site: Node3D, row: Dictionary) -> void:
    var key: String = row.jump_course
    var span := Routes.length(row.courses[key])
    var launch := places.arrival(site, 210, true)
    expect(launch != null, "Ski jump start")
    if launch:
        expect(launch.position.distance_to(Library.vector(row.anchors.Lip)) < 0.003, "Lip height")
        launch.free()
    for i in range(1, 28):
        var distance := span * i / 28.0
        var at := places.routes.sample(site, key, distance)
        var start := at.origin + Vector3.UP * 1.1
        var hit := ray(site, start, start - Vector3.UP * 2.2)
        expect(not hit.is_empty(), "Jump strip %d" % i)
        if not hit.is_empty():
            var error := site.to_local(hit.position).distance_to(at.origin)
            expect(error < 0.006, "Jump collision profile %d, error %.5f m" % [i, error])
    var truck := places.routes.pickup(site, key, span * 0.37)
    expect(truck != null and truck.transform.is_finite(), "Jump axle interpolation")
    if truck:
        truck.free()

func test_rail(site: Node3D, row: Dictionary) -> void:
    var path: Dictionary = row.courses.Main
    var label := str(row.id) + " rail"
    var straight := places.routes.segment(690)
    expect(straight != null, "Reference track")
    if not straight:
        return
    site.get_parent().add_child(straight)
    if path.has("deck"):
        expect(Motion.pose(site, row, path.deck, 0), label + " reset")
    expect(places.routes.snap(site, straight, path.end), label + " track connection")
    var outlet := Motion.transform_in_asset(site, marker(site, path.end))
    var next := Motion.transform_in_asset(straight, marker(straight, "In"))
    expect((site.transform * outlet.origin).distance_to(straight.transform * next.origin) < 0.0001, label + " rail crown")
    if int(row.id) == 1308:
        expect(path.get("deck") == "Table", "Turntable course owner")
        Motion.pose(site, row, "Table", 53.0)
        var start := places.routes.sample(site, "Main", 0.0)
        var bearing := Motion.transform_in_asset(site, marker(site, path.start))
        expect(start.origin.distance_to(bearing.origin) < 0.0001, "Turntable sampling follows rotation")
        expect(not places.routes.snap(site, straight, path.end), "Prevent snapping to an unaligned rail bridge")
    straight.free()

func test_site(id: int) -> void:
    var site := places.site(id, true)
    expect(site != null, "Missing landmark %d" % id)
    if not site:
        return
    root.add_child(site)
    var row := places.record(site)
    var label := str(id)
    site.position = Vector3(2.379, -0.493, -1.58)
    site.rotation_degrees.y = 19.0
    expect(int(row.revision) == 4, label + " revision")
    expect(places.solid(site) == 0, label + " duplicate collision")
    var body_count: int = site.find_children("*", "CollisionShape3D", true, false).size()
    expect(body_count == row.site_boxes.size() + int(row.has("jump_course")), label + " shape count")
    surfaces += body_count
    for key in row.anchors:
        var slot := marker(site, key)
        expect(slot != null, label + " missing marker " + key)
        if slot:
            var pos := Motion.transform_in_asset(site, slot).origin
            expect(pos.distance_to(Library.vector(row.anchors[key])) < 0.00012, label + " location " + key)
    for key in row.motion:
        var data: Dictionary = row.motion[key]
        if row.get("counterturn", {}).has(key):
            var parent: String = row.counterturn[key]
            var seat := site.find_child(key, true, false) as Node3D
            var before := Motion.transform_in_asset(site, seat)
            Motion.pose(site, row, parent, 121.0)
            var after := Motion.transform_in_asset(site, seat)
            expect(before.origin.distance_to(after.origin) > 1.0 and before.basis.is_equal_approx(after.basis), label + " level " + key)
            Motion.pose(site, row, parent, 0)
            motions += 1
            continue
        var high := 72.0
        if data.range != null:
            high = float(data.range[0] if absf(data.range[0]) > absf(data.range[1]) else data.range[1])
        expect(Motion.pose(site, row, key, high), label + " pose " + key)
        var node := site.find_child(key, true, false) as Node3D
        if node:
            expect(node.transform.is_finite() and not node.transform.is_equal_approx(node.get_meta("library_rest")), label + " changed " + key)
        expect(Motion.pose(site, row, key, 0.0), label + " rest " + key)
        motions += 1
    var arriving := places.arrival(site)
    expect(arriving != null, label + " loaded truck")
    if arriving:
        var parked := Library.vector(row.anchors.Arrival)
        expect(arriving.position.distance_to(parked) < 0.003, label + " arrival marker")
        arriving.free()
    if row.has("launch_stack"):
        var stack := site.find_child(row.launch_stack, true, false) as Node3D
        var base := stack.position.y
        expect(places.liftoff(site, 5) and absf(stack.position.y - base - 42.0) < 0.001, "Launch travel")
        expect(places.liftoff(site, 0) and absf(stack.position.y - base) < 0.001, "Launch reset")
    expect(places.animate(site, 4.3), label + " cycle")
    var snapshot := {}
    for key in row.motion:
        snapshot[key] = site.find_child(key, true, false).transform
    places.animate(site, 21.1)
    places.animate(site, 4.3)
    for key in row.motion:
        var node := site.find_child(key, true, false) as Node3D
        if node:
            expect(node.transform.is_equal_approx(snapshot[key]), label + " deterministic " + key)
    await physics_frame
    await physics_frame
    if row.has("landmark_lane"):
        await test_lane(site, row)
    if row.has("jump_course"):
        test_jump(site, row)
    if row.has("rail_stop"):
        test_rail(site, row)
    test_receipt(site, row)
    site.free()

func run() -> void:
    var args := OS.get_cmdline_user_args()
    library = Library.new("--packed" in args)
    places = Landmarks.new(library)
    expect(places.site(1) == null and places.site(-1) == null, "Reject unrelated records")
    for id in range(1270, 1325):
        await test_site(id)
    expect(stops == 39, "39 receivers")
    expect(lanes == 10, "10 through lanes")
    print("55 landmark sites, %d berths, %d motions, %d shapes, %d through lanes, %d rays, %d checks, %d errors" % [stops, motions, surfaces, lanes, casts, checks, errors])
    quit(int(errors != 0))
