## Run with godot --headless --path game -s inspection/check_rooms.gd [-- --packed]
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Lamps := preload("res://inspection/lamps.gd")
const Rooms := preload("res://inspection/rooms.gd")
const Motion := preload("res://inspection/motion.gd")

var loader := Library.new("--packed" in OS.get_cmdline_user_args())
var rooms := Rooms.new(loader)
var checks := 0
var failures := 0

func require(ok: bool, what: String) -> void:
    checks += 1
    if not ok:
        push_error(what)
        failures += 1

func _initialize() -> void:
    for key in rooms.layouts:
        var layout: Dictionary = rooms.layouts[key]
        var room := rooms.assemble(key)
        require(room != null, "Missing assembly " + key)
        if not room:
            continue
        for label in layout:
            var entry: Dictionary = layout[label]
            var piece := Rooms.item(room, label)
            require(piece != null, key + "/" + label)
            if not piece:
                continue
            var point := Motion.position_in_asset(room, piece)
            require(point.distance_to(Library.vector(entry.at)) < 0.00003, key + "/" + label + " moved")
            for hidden in entry.get("hide", []):
                require(not piece.find_child(hidden, true, false).visible, "Hidden part " + hidden)
            if entry.has("follow"):
                check_load(room, piece, entry)
        if key == "posts":
            var truck := Rooms.item(room, "Pickup")
            for step in range(181):
                var q := 1.0 - absf(step - 90.0) / 90.0
                require(rooms.park_arms(room, q), "Stow arms")
                var position := Motion.position_in_asset(room, truck)
                var height := maxf(0.0007, 0.692 - minf(1.0, q * 3) * 0.774)
                require(absf(position.y - height) < 0.00002, "Crossed floor")
        if key == "dispatch":
            var board := Rooms.item(room, "Board")
            for slot in loader.assets[459].illustrations:
                var card := rooms.card(board, slot)
                require(card != null, "Card " + slot)
                var back := card.find_child("Mount_Back", true, false)
                var point := Motion.position_in_asset(board, back)
                require(point.distance_to(Library.vector(loader.assets[459].anchors[slot])) < 0.00001, "Card moved")
                require(rooms.card(board, slot, false).visible, "Restore illustration")
        room.free()
    for i in range(445, 451):
        check_light(i)
    var calendar := loader.instance(483)
    var grid: Dictionary = loader.assets[483]
    for day in range(31):
        var valid := Rooms.mark_day(calendar, grid, day)
        require(valid == (day != 0), "Calendar date")
        if valid:
            var p := Motion.position_in_asset(calendar, calendar.find_child("Circle", true, false))
            var ref := Vector3(-0.219 + 0.073 * ((day - 1) % 7), 0.3175 - 0.062 * floori((day - 1) / 7.0), 0.06)
            require(p.distance_to(ref) < 0.00002, "June " + str(day))
    calendar.free()
    print("ROOMS ", rooms.layouts.size(), " | ", checks, " CHECKS | ", failures, " FAILURES")
    quit(1 if failures else 0)

func check_load(room: Node3D, piece: Node3D, entry: Dictionary) -> void:
    var link: Array = entry.follow
    var source := room.get_node(NodePath(link[0])) as Node3D
    var id := int(source.get_meta("model_id"))
    var socket := source.find_child("Mount_" + link[1], true, false) as Node3D
    var anchor := piece
    if link[2] != "":
        anchor = piece.find_child("Mount_" + link[2], true, false)
    var driver: String = {437:"Carriage",438:"Platform",439:"Boom",441:"Turntable"}[id]
    var record: Dictionary = loader.assets[id]
    var interval: Array = record.motion[driver].range if record.motion[driver].range != null else [0.0, 360.0]
    for step in range(13):
        var value := lerpf(interval[0], interval[1], step / 12.0)
        require(Motion.pose(source, record, driver, value), driver)
        var delta := Motion.position_in_asset(room, socket) - Motion.position_in_asset(room, anchor)
        require(delta.length() < 0.00004, driver + " detached " + str(delta))
        if id != 441:
            var up := Motion.transform_in_asset(room, piece).basis.y
            require(up.distance_to(Vector3.UP) < 0.00002, "Tilted " + piece.name)

func check_light(id: int) -> void:
    var rec: Dictionary = loader.assets[id]
    var model := loader.instance(id)
    var light := Lamps.install(model, rec)
    require(light != null, rec.name + " light")
    var bulb := model.find_child("Bulb", true, false) as MeshInstance3D
    require(bulb != null, rec.name + " bulb")
    var disabled := Lamps.install(model, rec, false)
    require(disabled == light and not light.visible, "Off")
    var changed := false
    if bulb:
        for surface in bulb.mesh.get_surface_count():
            var material := bulb.get_active_material(surface) as BaseMaterial3D
            require(not material.emission_enabled, "Bulb still lit")
            changed = changed or bulb.get_surface_override_material(surface) != null
    require(changed, rec.name + " local override")
    Lamps.install(model, rec)
    require(light.visible, rec.name + " on")
    if light is SpotLight3D:
        for k in rec.get("motion", {}):
            Motion.pose(model, rec, k, 16.0)
        var target := model.find_child("Mount_Aim", true, false) as Node3D
        var ray := Motion.position_in_asset(model, target) - Motion.position_in_asset(model, light)
        var aim := -Motion.transform_in_asset(model, light).basis.z
        require(ray.normalized().dot(aim) > 0.9999, rec.name + " aim")
    model.free()
