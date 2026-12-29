## Exercise every keepsake socket, moving joint and vehicle fit.
## godot4.8 --headless --path game -s inspection/check_keepsakes.gd [-- --packed]
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Keepsakes := preload("res://inspection/keepsakes.gd")

var db: Library
var prizes: Keepsakes
var checks := 0
var failures := 0
var joints := 0
var vehicles := 0
var sockets := {}
var staging: Node3D


func _initialize() -> void:
    _run.call_deferred()


func check(valid: bool, message: String) -> void:
    checks += 1
    if not valid:
        if failures < 25:
            push_error(message)
        failures += 1


func test_prize(id: int) -> void:
    var k := "Prize " + str(id)
    var row: Dictionary = db.assets[id]
    var at := Transform3D(Basis(Vector3.UP, .92), Vector3(-4.5, 2.34, 1.1))
    var model := prizes.place(staging, id, at)
    check(model != null, k + " placement")
    if not model:
        return
    var mount: String = row.display_socket
    sockets[mount] = sockets.get(mount, 0) + 1
    var socket := model.find_child("Mount_" + mount, true, false) as Node3D
    check(socket != null, k + " socket")
    if socket:
        check(socket.global_position.distance_to(staging.to_global(at.origin)) < .00002, k + " surface")
    var home := model.transform
    var rest := {}
    var parts := {}
    for name in row.pivots:
        var node := model.find_child(name, true, false) as Node3D
        check(node != null, k + " missing " + name)
        if node:
            joints += 1
            rest[name] = node.transform
            parts[name] = node
    for name in parts:
        var data: Dictionary = row.motion[name]
        var value: float = 31.0 if data.range == null else float(data.range[0]) if data.range[0] != 0 else float(data.range[1])
        check(prizes.pose(model, name, value), k + " driver " + name)
        var part: Node3D = parts[name]
        check(not part.transform.is_equal_approx(rest[name]), k + " stationary " + name)
        prizes.reset(model)
    var changes := {}
    var last := {}
    for t in [0.0, .361, .69, 1.19, 2.09, 2.4, 3.41, 7.53, 10.21, 0.0]:
        check(prizes.animate(model, t, sin(t * 2.4)), k + " sampler")
        if row.display == "mirror":
            check(socket.global_position.distance_to(staging.to_global(at.origin)) < .00002, k + " cord shift")
        for name in parts:
            var part: Node3D = parts[name]
            check(part.global_transform.is_finite(), k + " nonfinite " + name)
            if not part.transform.is_equal_approx(rest[name]):
                changes[name] = true
            if t == 0.0:
                if last.has(name):
                    check(part.transform.is_equal_approx(last[name]), k + " resample " + name)
                last[name] = part.transform
    for name in parts:
        check(changes.has(name), k + " no animation " + name)
    prizes.reset(model)
    for name in parts:
        var part: Node3D = parts[name]
        check(part.transform.is_equal_approx(rest[name]), k + " reset " + name)
    check(model.transform.is_equal_approx(home), k + " root reset")
    if id == 1388:
        var beam := model.find_child("Mount_Beam", true, false) as Node3D
        check(beam != null and Motion.position_in_asset(model, beam).x > .53, "Projection origin")
    if id == 1381:
        check(prizes.rock(model, 0.0) and model.transform.is_equal_approx(home), "Runner midpoint")
    model.free()


func cab_test(vehicle_id: int) -> void:
    var vehicle := db.instance(vehicle_id)
    staging.add_child(vehicle)
    vehicle.transform = Transform3D(Basis(Vector3.RIGHT, -.14), Vector3(2.1, .73, -8.3))
    for id in range(1370, 1380):
        var item := prizes.fit_cab(vehicle, vehicle_id, id)
        var label := "%04d on %04d" % [id, vehicle_id]
        check(item != null, label)
        if not item:
            continue
        vehicles += 1
        var row := prizes.record(item)
        var key: String = row.display_socket
        var socket := item.find_child("Mount_" + key, true, false) as Node3D
        var at := prizes.cab_surface(vehicle_id, id)
        check(item.basis.z.is_equal_approx(Vector3.FORWARD), label + " orientation")
        check(item.get_parent() == vehicle, label + " parent")
        for amp in [-1.0, -.37, .0, .53, 1.0]:
            prizes.animate(item, .61, amp)
            check(socket.global_position.distance_to(vehicle.to_global(at.origin)) < .00002, label + " attachment")
        item.free()
    check(prizes.fit_cab(vehicle, vehicle_id, 1327) == null, "Refuse trophy")
    vehicle.free()


func _run() -> void:
    var packed := "--packed" in OS.get_cmdline_user_args()
    db = Library.new(packed)
    prizes = Keepsakes.new(db)
    staging = Node3D.new()
    root.add_child(staging)
    staging.transform = Transform3D(Basis(Vector3.LEFT, .13), Vector3(3, .34, -8.776))
    check(prizes.spawn(1298) == null, "Refuse landmark")
    check(prizes.fit_cab(staging, 2, 1375) == null, "Refuse unsupported cab")
    for id in range(1325, 1390):
        test_prize(id)
    check(sockets == {"Base":43, "Hook":12, "Pad":6, "Cord":3, "Clip":1}, "Every display " + str(sockets))
    for id in Keepsakes.CABS:
        cab_test(id)
    staging.free()
    print("65 keepsakes, %d joints, %d vehicle fits | %d checks, %d errors (%s)" % [joints, vehicles, checks, failures, "packed" if packed else "GLB"])
    quit(1 if failures else 0)
