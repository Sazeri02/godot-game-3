## Godot --headless --path game -s tests/accident.gd [-- short|raw|trace]
extends SceneTree

const Accident := preload("res://play/accident.gd")
const Rig := preload("res://play/rig.gd")
const Depot := preload("res://play/depot.gd")
const Orders := preload("res://play/dispatch.gd")
const Library := preload("res://inspection/library.gd")
const Course := preload("res://play/course.gd")
const Drive := preload("res://play/drive.gd")
const Wreckage := preload("res://inspection/wreckage.gd")

var db: Library
var depot: Depot
var board: Orders
var wrecks: Wreckage
var errors := 0
var total := 0
var paired := {}
var animals := {}
var trace := false
var label := ""

func _init() -> void:
    call_deferred("_run")

func expect(valid: bool, note: String) -> void:
    if valid:
        return
    errors += 1
    if errors <= 25:
        push_error("%s   %s" % [label, note])

func _snapshot(item: Node3D) -> Dictionary:
    var snap := {}
    var nodes := item.find_children("*", "Node3D", true, false)
    nodes.append(item)
    for node: Node3D in nodes:
        var grades := []
        if node is MeshInstance3D and node.has_meta("liquid_materials"):
            for i in node.mesh.get_surface_count():
                var mat := (node as MeshInstance3D).get_surface_override_material(i) as ShaderMaterial
                grades.append(mat.get_shader_parameter("grade"))
        snap[node] = [node.transform, node.visible, node.get_parent(), node.has_meta("library_rest"), grades]
    return snap

func _same(a: Dictionary, b: Dictionary, at: String) -> void:
    expect(a.size() == b.size(), at + " changed tree size")
    for node: Node3D in a:
        if not b.has(node):
            expect(false, at + " missing node " + node.name)
            continue
        var before: Transform3D = a[node][0]
        expect(before.is_equal_approx(b[node][0]), at + " moved " + node.name)
        expect(a[node].slice(1) == b[node].slice(1), at + " altered state of " + node.name)

func inspect(job: Dictionary, spec: Dictionary, pilot := true, collected := 0) -> void:
    label = "%s / %d on %d-%d" % [job.title, job.cargo, spec.truck, spec.carrier]
    var rig := Rig.new()
    root.add_child(rig)
    if not rig.build(depot, spec, int(job.cargo), pilot):
        expect(false, "failed to load")
        rig.free()
        return
    var road := Course.new(db, job, spec)
    var d := Drive.new(road, depot.tune(job, spec), 1, rig)
    d.s = road.start + (0.21 + 0.01 * (total % 59)) * road.distance
    d.x = 0.55 if total % 2 == 0 else -0.63
    d.yaw = 0.09 * signf(d.x)
    d.v = 11.0
    d.load_state.sway = Vector2(signf(d.x) * 0.91, -0.47)
    d.load_state.wave = Vector2(-0.57, 0.71)
    d._pose(1.0 / 60.0, true)
    rig.global_transform = d.frame
    rig.roll(1.4, -0.36, 2.43, 0.034, -0.02, 0.03, 0.12, d.trailer_pitch)
    rig.pose(d.load_state.sway, d.load_state.wave, 2.0, 0.81)
    if rig.id == 314: rig.metal(collected)
    d.fail(d.load_state.reason(), total % 5 == 1)
    var unchanged := [d.s, d.x, d.frame, d.v, d.state, d.load_state.health, d.requests.duplicate(true)]
    var original := _snapshot(rig)
    var loss := Accident.new()
    root.add_child(loss)
    loss.position = Vector3(1.03, 0.11, -5.18)
    loss.rotation.y = 0.214
    loss.begin(d, rig)
    var pair := wrecks.replacement(rig.id)
    if rig.id == 314:
        var reference := wrecks.spawn(314)
        var complete := reference.find_child("Magnet", true, false) as MeshInstance3D
        var expected := complete.mesh.get_faces().size()
        for plate: MeshInstance3D in rig.plates:
            if not plate.visible: expected -= plate.mesh.get_faces().size()
        var present := loss.wreck.find_child("Magnet", true, false) as MeshInstance3D
        expect(present.mesh.get_faces().size() == expected, "uncollected utensils in wreckage")
        reference.free()
    expect(loss.focus().distance_to(rig.cargo.global_transform * loss._middle) < 0.01, "first focus")
    expect(loss.landing.is_finite() and loss.landing.basis.y.y > 0.5, "bad road normal")
    expect(loss.impact_time > 0.0 and loss.impact_time < 1.0, "bad impact time")
    if loss.attached:
        animals[rig.id] = true
        expect(not loss.wreck and not loss.flight, "animal detached")
    elif pair:
        paired[pair] = true
        expect(loss.wreck != null and int(wrecks.record(loss.wreck).id) == pair, "incorrect break model")
    elif not loss.flight or loss.wreck:
        expect(false, "incorrect fallback")
    var midway := {}
    var rig_midway := {}
    var final := {}
    var mid_focus := Vector3.ZERO
    var hit := loss.impact_time
    for t: float in [0.0, 0.05, 0.11, 0.24, 0.53, hit - 0.001, hit, hit + 0.31, 1.45, 1.82, 2.0, 12.0, 0.53]:
        loss.sample(t)
        expect(loss.focus().is_finite(), "invalid camera target at %s" % t)
        expect(rig.global_transform == d.frame, "changed truck position")
        if loss.attached:
            expect(rig.cargo.visible and rig.cargo.transform == original[rig.cargo][0], "animal left platform")
        else:
            var visible := int(rig.cargo.visible) + int(loss.flight.visible) + int(loss.wreck != null and loss.wreck.visible)
            expect(visible == 1, "expected one payload at %s" % t)
            expect(loss.flight.global_transform.is_finite(), "invalid trajectory")
            if loss.wreck:
                expect(loss.wreck.visible == (t >= hit), "incorrect swap time")
            if t >= 2.0:
                var model := loss.wreck if pair else loss.flight
                expect(model.global_position.distance_to(loss.landing.origin) < 0.002, "missed landing")
            if rig.id == 303:
                expect(loss._companions.size() == 3, "missing fish")
                for fish in loss._companions:
                    expect(fish.visible and fish.position.y > 0.24, "stock escaped")
        if t == 0.53:
            if midway.is_empty():
                midway = _snapshot(loss)
                rig_midway = _snapshot(rig)
                mid_focus = loss.focus()
            else:
                _same(midway, _snapshot(loss), "reverse")
                _same(rig_midway, _snapshot(rig), "reverse truck")
                expect(loss.focus().is_equal_approx(mid_focus), "moving target while scrubbing")
        if t == 2.0:
            final = _snapshot(loss)
        elif t > 2.0:
            _same(final, _snapshot(loss), "past end")
    loss.sample(NAN)
    if total % 9 == 2:
        loss.begin(d, rig)
        loss.sample(1.21)
    loss.restore()
    loss.restore()
    expect(loss.get_child_count() == 0, "left loose parts")
    _same(original, _snapshot(rig), "rescue")
    expect(unchanged == [d.s, d.x, d.frame, d.v, d.state, d.load_state.health, d.requests], "gameplay changed")
    if trace: print(label, " impact %.3f pair " % hit, pair)
    loss.free()
    rig.free()
    total += 1

func _run() -> void:
    var params := OS.get_cmdline_user_args()
    trace = params.has("trace")
    db = Library.new(not params.has("raw"))
    depot = Depot.new(db)
    board = Orders.new(db, depot)
    wrecks = Wreckage.new(db)
    for job: Dictionary in board.all.values():
        if params.has("short") and job.key >= 1000: break
        inspect(job, depot.resolve(job, Depot.Factory, true))
        if total % 16 == 0: await process_frame
    # Include closed carriers, the modular truck and open cabs without a pilot.
    for truck in [5, 8, 9, 14, 17, 18, 20, 21, 140]:
        var proposal := Depot.Factory.duplicate()
        proposal.truck = truck
        for job in board.all.values():
            var spec := depot.resolve(job, proposal)
            if spec.truck != truck or spec.trailer: continue
            inspect(job, spec, truck in [8, 17, 20, 21])
            break
    for collected in [1, 2]:
        var magnet: Dictionary = board.all[1314]
        inspect(magnet, depot.resolve(magnet, Depot.Factory, true), true, collected)
    if not params.has("short"):
        expect(total >= board.all.size(), "incomplete sample")
        expect(animals.size() == Orders.LIVESTOCK.size() + 1, "missing animal poses")
        for id: int in wrecks.pairs:
            if id >= 210 and id < 390:
                expect(paired.has(wrecks.pairs[id]), "missing damage pair %d" % id)
    print(total, " deliveries, ", paired.size(), " matched wrecks, ", animals.size(), " secured animal types. Errors ", errors)
    quit(1 if errors else 0)
