## Scene smoke test. Add -- --raw to load the GLBs without an editor import.
extends SceneTree

const TrafficView := preload("res://inspection/traffic_view.gd")
var errors := 0


func require(ok: bool, reason: String) -> void:
    if not ok:
        push_error(reason)
        errors += 1


func _initialize() -> void:
    call_deferred("_run")


func _run() -> void:
    for shot in TrafficView.SHOTS:
        var scene := TrafficView.new()
        scene.view = shot
        scene.animate = false
        root.add_child(scene)
        require(scene.hero != null, shot + " missing vehicle")
        var camera := root.get_camera_3d()
        require(camera != null, shot + " missing camera")
        for t in [0.0, 1.67, 4.59, 7.84, 10.772]:
            scene._tick(t)
            if camera and scene.hero:
                require(camera.is_position_in_frustum(scene.hero.global_position), shot + " vehicle outside camera")
                require(scene.hero.global_transform.is_finite(), shot + " bad transform")
        if shot == "Stockyard":
            _livestock(scene)
        scene.free()
        await process_frame
    var display := TrafficView.new()
    display.view = "Fleet"
    display.vehicle_id = 1150
    display.animate = false
    root.add_child(display)
    _passengers(display.fleet)
    var key := InputEventKey.new()
    key.pressed = true
    for id in range(1150, 1205):
        require(display.vehicle_id == id and int(display.fleet.record(display.hero).id) == id, "Fleet ID %d" % id)
        display._tick(2.513)
        key.keycode = KEY_SPACE
        display._unhandled_input(key)
        require(display.hero.is_inside_tree(), "Equipment failed %d" % id)
        key.keycode = KEY_RIGHT
        display._unhandled_input(key)
    require(display.vehicle_id == 1150, "Browser did not wrap")
    key.keycode = KEY_LEFT
    display._unhandled_input(key)
    require(display.vehicle_id == 1204, "Browser reverse failed")
    display.free()
    print("Traffic views / ", TrafficView.SHOTS.size(), " locations / 55 vehicles / ", errors, " failures")
    quit(1 if errors else 0)


func _livestock(scene: TrafficView) -> void:
    var truck := scene.hero
    var cow := scene.traveler
    var fleet := scene.fleet
    var deck := TrafficView.Fleet.socket(truck, "Deck")
    require(cow.get_parent() == deck, "Cow missing from livestock deck")
    truck.rotation.y = -.561
    truck.position = Vector3(4.2, 2.1, -15.1)
    var stall := TrafficView.Fleet.socket(cow, "Stall")
    require(stall.global_position.distance_to(deck.to_global(Vector3(0, .001, -1.373))) < .0001, "Livestock pin")
    require(not fleet.board(truck, cow), "Already mounted animal accepted")
    var pig := scene.animals.animal(1023)
    require(not fleet.board(truck, pig, -.946), "Overlapping stock")
    require(not fleet.board(truck, pig, NAN), "Invalid position")
    require(not fleet.board(truck, pig, 2.6), "Off deck")
    require(fleet.board(truck, pig, 1.47, false), "Second stall not usable")
    require(pig.basis.is_equal_approx(Basis.IDENTITY), "Forward facing stock")
    pig.free()
    cow.free()
    for id in [1020, 1022, 1023, 1025, 1026, 1027, 1041]:
        var animal := scene.animals.animal(id)
        var accepted := fleet.board(truck, animal)
        require(accepted == (id != 1041), "Stall eligibility %d" % id)
        if accepted:
            require(animal.position.y < .002 and animal.basis.z.z < -.99, "Floor or heading %d" % id)
            deck.remove_child(animal)
        animal.free()


func _passengers(fleet: TrafficView.Fleet) -> void:
    var count := 0
    for id in TrafficView.Fleet.RIDERS:
        var model := fleet.spawn(id)
        root.add_child(model)
        var visitors: Array[Node3D] = []
        for station in TrafficView.Fleet.RIDERS[id]:
            var actor := fleet.ride(model, station)
            require(actor != null, "Missing rider %s %s" % [id, station])
            if actor:
                count += 1
                require(actor.get_parent() == TrafficView.Fleet.socket(model, station), "Passenger mount")
                require(fleet.ride(model, station) == null, "Occupied seat reused")
                visitors.append(actor)
        for step in 5:
            fleet.deploy(model, step * .25)
            for person in visitors:
                fleet.cast.gesture(person, step * .212)
                require(person.global_transform.is_finite(), "Rider transform")
                require(person.global_basis.y.normalized().dot(Vector3.UP) > .999, "Passenger tilt")
        model.free()
    require(count == 12, "Expected twelve passenger placements")
