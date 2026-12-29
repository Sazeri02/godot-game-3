## F6 impact bench. The nine story scenes use the same matched swaps as
## every other item. Tab strips the set back for close inspection.
extends "res://inspection/diorama.gd"

const Wreckage := preload("res://inspection/wreckage.gd")
const People := preload("res://inspection/people.gd")
const FIRST := 1390
const COUNT := 90
const HIGHLIGHTS := [1390, 1406, 1416, 1431, 1436, 1443, 1450, 1459, 1476]
const VIEWS := {
    # Eye, look, vertical fov, meadow or ground colours.
    1390: [Vector3(2.17, 1.98, 5.32), Vector3(0.37, 0.71, 0), 29.1, "83a84d", "bbd464"],
    1406: [Vector3(-2.55, 2.32, 5.63), Vector3(0.09, 0.72, 0.04), 28.9, "916755", "d9976e"],
    1416: [Vector3(-2.25, 2.1, 5.26), Vector3(0.0, 0.91, 0.05), 27.9, "7d4339", "ad7654"],
    1431: [Vector3(1.79, 1.86, 3.94), Vector3(0.03, 0.755, 0.03), 29.4, "228da4", "63c5cc"],
    1436: [Vector3(2.28, 2.07, 4.32), Vector3(-0.03, 0.68, 0.0), 28.8, "a47341", "dcb063"],
    1443: [Vector3(1.65, 2.96, 5.12), Vector3(0.14, 0.632, 0.13), 28.4, "87878a", "bcaba1"],
    1450: [Vector3(-3.18, 2.26, 4.57), Vector3(0.01, 0.67, 0.03), 29.8, "716b6a", "91877a"],
    1459: [Vector3(-1.56, 1.56, 5.15), Vector3(0.02, 0.72, -0.05), 29.0, "596675", "808796"],
    1476: [Vector3(1.31, 1.46, 4.88), Vector3(0.072, 0.84, -0.07), 28.3, "354963", "7186a0"]
}

@export_range(1390,1479) var damage_id := 1390
@export var dressed := true
@export var moving := true
var wrecks: Wreckage
var residents: People
var scene_after: Node3D
var scene_before: Node3D
var row: Dictionary
var cast: Array[Node3D] = []
var camera: Camera3D
var label: Label
var elapsed := 0.0
var show_before := false
var _args: PackedStringArray
var _zoom := 1.0
var _yaw := 0.0
var _pitch := 0.0
var _target := Vector3.ZERO
var _starting := Vector3.ZERO

func _ready() -> void:
    _args = OS.get_cmdline_user_args()
    if _args.size() and _args[0].is_valid_int():
        damage_id = clampi(_args[0].to_int(), FIRST, FIRST + COUNT - 1)
    if "--bench" in _args:
        dressed = false
    if "--still" in _args:
        moving = false
    if "--pose" in _args:
        pose = clampf(_args[_args.find("--pose") + 1].to_float(), 0.0, 1.0)
    show_before = "--intact" in _args
    library = Library.new("--raw" not in _args)
    kit = Street.new(library)
    forest = Nature.new(library)
    wrecks = Wreckage.new(library)
    residents = People.new(library)
    visit(damage_id)

func visit(id: int) -> void:
    for child in get_children():
        child.free()
    cast.clear()
    planting.clear()
    label = null
    camera = null
    damage_id = wrapi(id, FIRST, FIRST + COUNT)
    row = library.assets[damage_id]
    var intact := int(row.replaces)
    var story := dressed and damage_id in HIGHLIGHTS
    night = at_night or "--night" in _args or (story and damage_id == 1476)
    ground = 0.0
    rng.seed = 1500 + damage_id
    scene_before = library.instance(intact)
    scene_after = wrecks.spawn(intact)
    add_child(scene_before)
    add_child(scene_after)
    elapsed = 2.7 * pose
    if story:
        frame = VIEWS[damage_id]
        _dress()
    else:
        _bench()
    _display()
    _pose()
    var floor_y := -0.46 if story and damage_id == 1431 else -0.002
    illuminate("Minnow" if story and damage_id == 1431 else "Impact", floor_y, _args)
    for child in get_children():
        if child is Camera3D:
            camera = child
    home()

## A common camera for both states. Fit the eight corners of the union in
## camera space, including a little spare room for the first rebound.
func _bench() -> void:
    var a: Dictionary = library.assets[int(row.replaces)]
    var low := Library.vector(row.minimum).min(Library.vector(a.minimum))
    var high := Library.vector(row.maximum).max(Library.vector(a.maximum))
    var focus := (low + high) * 0.5
    var back := Vector3(0.54, 0.52, 1.0).normalized()
    var right := Vector3.UP.cross(back).normalized()
    var up := back.cross(right)
    var dist := 0.1
    var bounds := AABB(low, high - low)
    for i in 8:
        var offset := bounds.get_endpoint(i) - focus
        var extent := maxf(absf(offset.dot(right)) / 1.54, absf(offset.dot(up)))
        dist = maxf(dist, offset.dot(back) + 1.17 * extent / tan(deg_to_rad(14.8)))
    frame = [focus + back * dist, focus, 29.6, "c8b49b", "efdbbe"]

func _display() -> void:
    scene_before.visible = show_before
    scene_after.visible = not show_before
    if not label:
        var layer := CanvasLayer.new()
        add_child(layer)
        label = Label.new()
        layer.add_child(label)
        label.position = Vector2(22, 19)
        label.add_theme_font_size_override("font_size", 16)
        label.add_theme_color_override("font_color", Color("fff9ed"))
        label.add_theme_color_override("font_shadow_color", Color("332d31", 0.75))
        label.add_theme_constant_override("shadow_offset_y", 2)
        label.add_theme_constant_override("outline_size", 5)
        label.add_theme_color_override("font_outline_color", Color("29303e", 0.76))
        label.visible = "--still" not in _args and "--capture" not in _args
    var heading := "%04d   %s" % [int(row.replaces), String(row.intact).capitalize()]
    if not show_before:
        heading = "%04d   %s" % [damage_id, row.damage]
    label.text = heading + "\n← →  Pair     ↑ ↓  Story     Space  Swap     R  Replay     Tab  Set     H  Hide"

func _actor(id: int, x: float, z: float, heading: float, y := 0.0) -> void:
    var actor := residents.person(id)
    add_child(actor)
    actor.position = Vector3(x, y, z)
    actor.rotation_degrees.y = heading
    cast.append(actor)

func _slab(centre: Vector3, size: Vector3, hex: String) -> MeshInstance3D:
    return Architecture.slab(self, "Set", centre, size, Color(hex))

func _point(p: Vector3, hue: String, energy: float, reach: float) -> void:
    var light := OmniLight3D.new()
    light.position = p
    light.light_color = Color(hue)
    light.light_energy = energy
    light.omni_range = reach
    add_child(light)

func _boards(direction: int) -> void:
    var dock := damage_id == 1431
    var wood := ["ad7250", "b47a54", "9c6346", "bd845d"] if not dock else ["a67e5c", "ae8663", "b18f6e", "876852"]
    for j in range(-12, 13):
        var z := float(j) * 0.297
        var offset := Vector3(0, -0.044, z) if direction > 0 else Vector3(z, -0.044, 0)
        var part := _slab(offset, Vector3(8.2, 0.086, 0.291), wood[rng.randi_range(0, 3)])
        if direction < 0:
            part.rotation_degrees.y = 90.0

func _curb(z: float) -> void:
    _slab(Vector3(0, 0.059, z - 3), Vector3(28, 0.116, 5.99), "c7bcb2")
    for j in range(-11, 12):
        _slab(Vector3(j * 0.85, 0.071, z), Vector3(0.839, 0.145, 0.231), "ddd5c9")

func _dress() -> void:
    match damage_id:
        1390:
            _actor(1075, -1.31, -0.79, 54)
            _actor(1076, -0.44, -1.41, 30)
            put(1008, -1.57, -3.48, 24)
            put(1009, 1.93, -1.85, -15)
            put(1010, 3.24, -2.16, -62)
            put(747, 2.49, -6.22, 25)
            bank([747, 737], -7.12, -10.85, 2.45, 1.1, 3)
            for j in range(-3, 3):
                put(760, j * 3.98, -6.69, 3.6)
            put(750, -1.47, -11.74)
            put(737, -2.41, -16.71)
            bank([775, 778, 779], -3.0, 0.05, 0.51, 1.73, 8)
            bank([775, 788], 2.96, -0.28, 0.46, 0.68, 5)
            for j in 36:
                var a := j * 2.366
                var r := rng.randf_range(1.64, 2.64)
                var dot := _slab(Vector3(0.35 + r * cos(a), 0.001, 0.03 + 0.78 * r * sin(a)), Vector3(0.024, 0.006, 0.051), ["fff5d6", "ee6b7a", "fff4ed"][j % 3])
                dot.rotation.y = a
        1406:
            _curb(-1.57)
            _actor(1080, 1.53, -0.42, -47)
            put(1058, -1.6, 0.34, 69)
            put(1161, 1.8, -3.68, -79, 0.117)
            put(909, -1.97, -2.58, 27, 0.117)
            put(910, -0.849, -1.91, -15, 0.117)
            put(766, -3.29, -2.66, 8, 0.117)
            put(492, -1.4, -11.31, 0)
            put(504, 9.7, -11.09, -6)
            put(766, 5.61, -4.21, 31, 0.117)
        1416:
            _boards(-1)
            _slab(Vector3(0, 1.81, -2.4), Vector3(18.5, 3.65, 0.14), "658984")
            _slab(Vector3(0, 0.13, -2.31), Vector3(18.5, 0.262, 0.09), "efe3bc")
            _slab(Vector3(0, 1.02, -2.31), Vector3(18.5, 0.069, 0.078), "efe3bc")
            put(237, -1.95, -0.93, 31)
            put(235, 3.03, -1.73, -18)
            put(243, 4.13, -1.61, -18)
            for i in range(-9, 10):
                _slab(Vector3(i * 0.588, 0.617, -2.32), Vector3(0.041, 0.771, 0.053), "55847b")
            _point(Vector3(1.44, 2.08, 1.11), "ffdda0", 0.51, 3.41)
            put(1059, -1.23, 0.58, 65)
            _actor(1090, 1.33, -0.41, -52)
            put(456, -3.28, -1.76, 8)
            _point(Vector3(-1.68, 2.07, 0.44), "ffaf64", 0.44, 4.18)
        1431:
            _boards(1)
            put(967, 0.41, -2.54, 8)
            put(964, -2.62, -1.03, 7)
            put(963, -2.98, -2.93, 11)
            put(960, 2.63, -1.77, 4)
            put(475, 1.72, -0.86, 4)
            put(1059, -1.23, 0.19, 71)
            _actor(1095, -0.91, -1.43, 27)
            put(325, -5.65, -7.71, 82, -0.82)
        1436:
            _actor(1085, -1.48, -0.84, 52)
            put(1024, 1.32, 0.12, -53)
            put(1024, -1.35, 0.65, 48)
            put(951, -0.26, -2.13, -7)
            put(1180, -3.95, -2.31, 39)
            put(953, 3.02, -1.45, 43)
            for j in range(-2, 2):
                put(946, j * 3.67, -4.61)
            bank([776, 790, 793], 1.32, -3.19, 2.2, 0.5, 8)
            bank([737, 738], -1.21, -9.71, 6.2, 1.3, 5)
            bank([763, 760], -2.25, -7.28, 7.1, 0.41, 6)
        1443:
            _actor(1082, 1.37, -0.88, -29)
            put(407, -1.59, -1.15, 21)
            put(415, -1.55, -0.19, 8)
            put(411, -2.37, -2.47, 9)
            put(405, -0.45, -2.51, 0)
            put(451, 0.21, -1.55, 13)
            put(326, 0.18, -4.87)
            put(747, -5.58, -6.5)
            put(765, -3.41, -0.39, 76)
            for j in range(-3, 3):
                put(760, 4.03 * j, -5.09, 1.2)
            put(765, 3.22, -0.96, 84)
        1450:
            put(439, -2.15, -1.63, 39)
            put(408, 0.37, -2.35, -7)
            put(440, -1.40, 0.06, 41)
            put(465, 2.03, -1.85, 7)
            put(415, 1.83, 0.93, -24)
            put(417, 1.39, 1.41, 33, 0.012).rotation_degrees.x = -90.0
            _actor(1066, 1.79, -0.62, -55)
            _slab(Vector3(0, 1.83, -3.31), Vector3(23, 3.67, 0.13), "476675")
            _slab(Vector3(0, 0.81, -3.21), Vector3(23, 0.141, 0.062), "fcb54d")
            _slab(Vector3(0, 0.062, -3.22), Vector3(23, 0.132, 0.091), "243d52")
            _point(Vector3(1.05, 1.79, 1.22), "ffd596", 0.84, 4.5)
            put(407, 3.57, -1.54, -19)
            for x in [-1.971, 1.971]:
                _slab(Vector3(x, 0.0, 0.62), Vector3(0.067, 0.002, 7.55), "f0c666")
        1459:
            _curb(-1.42)
            _actor(1092, 1.74, -0.64, -53)
            put(1170, 0.77, -4.83, -99, 0.117)
            put(899, -2.01, -1.85, 32, 0.117)
            put(916, -2.77, -2.06, 1, 0.117)
            put(897, -1.13, -1.039, 0, 0.004)
            put(492, 5.21, -12.83)
            put(760, 5.92, -3.13, -74, 0.117)
            for j in range(-3, 4):
                _slab(Vector3(j * 2.26, 0.0, 1.25), Vector3(1.29, 0.005, 0.106), "f3d178")
        1476:
            _actor(1107, 1.48, -1.13, -36)
            put(321, -1.72, -0.84, 41)
            put(322, -0.31, -2.37, 27)
            put(311, 1.92, -2.36)
            put(317, -2.92, -2.94, 17)
            _slab(Vector3(0, 1.85, -3.97), Vector3(16, 3.74, 0.13), "303b68")
            for i in range(-6, 7):
                _slab(Vector3(i * 1.42, 1.85, -3.86), Vector3(0.147, 3.69, 0.17), "637899")
            _point(Vector3(-0.24, 2.65, 1.6), "fff2c5", 1.37, 6.7)
            _point(Vector3(-2.09, 1.57, -1.77), "9977ff", 1.32, 3.9)
            _point(Vector3(0.84, 1.38, -1.28), "78ffbd", 0.99, 4.1)

func backdrop(_view: String, env: Environment, _mat: ShaderMaterial,
        sun: DirectionalLight3D, bounce: DirectionalLight3D) -> void:
    env.fog_density = 0.009 if night else 0.011
    env.ambient_light_energy = 0.423 if night else 0.546
    sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
    sun.directional_shadow_max_distance = clampf((frame[0] - frame[1]).length() * 1.9, 5.0, 90.0)
    sun.shadow_bias = 0.016
    sun.shadow_normal_bias = 0.415
    sun.light_energy = 0.255 if not night else 0.157
    bounce.light_energy = 0.084 if not night else 0.063
    if damage_id in [1416, 1450]:
        sun.position = Vector3(4.1, 8.64, 3.82)
        sun.look_at(Vector3.ZERO)

func _pose() -> void:
    wrecks.pose(scene_after, elapsed)
    for actor in cast:
        var spec := residents.record(actor)
        var t := elapsed + float(int(spec.id) % 4) * 0.357
        residents.gesture(actor, t * 0.28)
        if not show_before:
            var shock := clampf(1.0 - elapsed / 1.35, 0.0, 1.0)
            Motion.pose(actor, spec, "Chest", 6.0 + 6.0 * shock)
            Motion.pose(actor, spec, "Shoulder_L", -17.0 - 45.0 * shock)
            Motion.pose(actor, spec, "Elbow_L", -38.0 - 18.0 * shock)
        else:
            Motion.pose(actor, spec, "Chest", 0.0)
            Motion.pose(actor, spec, "Shoulder_L", -6.0)
            Motion.pose(actor, spec, "Elbow_L", -12.0)

func _process(delta: float) -> void:
    if moving:
        elapsed += delta
        _pose()

func swap(intact: bool) -> void:
    show_before = intact
    elapsed = 0.0
    moving = true
    _display()
    _pose()
    _orbit()

func home() -> void:
    _zoom = 1.0
    _pitch = 0.0
    _yaw = 0.0
    _starting = frame[0]
    _target = frame[1]
    _orbit()

func _orbit() -> void:
    var offset := _starting - _target
    var heading := atan2(offset.x, offset.z) + _yaw
    var angle := clampf(asin(offset.normalized().y) + _pitch, 0.055, 1.548)
    camera.position = _target + Vector3(sin(heading) * cos(angle), sin(angle), cos(heading) * cos(angle)) * offset.length() * _zoom
    camera.look_at(_target)
    # The stack of pizza boxes reaches over twice the height of the spill.
    # Allow room for tall intact items when switching the story shot.
    camera.fov = frame[2]
    if dressed and show_before and damage_id in HIGHLIGHTS:
        var intact: Dictionary = library.assets[int(row.replaces)]
        var minimum := Library.vector(intact.minimum)
        var box := AABB(minimum, Library.vector(intact.size))
        var fov := camera.fov
        var view := camera.transform.affine_inverse()
        for j in 8:
            var q := view * box.get_endpoint(j)
            fov = maxf(fov, rad_to_deg(2.0 * atan2(absf(q.y) * 1.07, -q.z)))
        camera.fov = minf(fov, 59.0)

func _unhandled_input(event: InputEvent) -> void:
    if event is InputEventKey and event.pressed and not event.echo:
        match event.keycode:
            KEY_LEFT, KEY_RIGHT:
                visit(damage_id + (1 if event.keycode == KEY_RIGHT else -1))
            KEY_UP, KEY_DOWN:
                var step := 1 if event.keycode == KEY_DOWN else -1
                var index := damage_id
                for i in COUNT:
                    index = wrapi(index + step, FIRST, FIRST + COUNT)
                    if index in HIGHLIGHTS:
                        break
                dressed = true
                visit(index)
            KEY_SPACE:
                swap(not show_before)
            KEY_R:
                swap(false)
            KEY_TAB:
                dressed = not dressed
                visit(damage_id)
            KEY_H:
                label.visible = not label.visible
            KEY_HOME:
                home()
            KEY_P:
                moving = not moving
    elif event is InputEventMouseButton and event.pressed:
        if event.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN]:
            _zoom = clampf(_zoom * (0.9 if event.button_index == MOUSE_BUTTON_WHEEL_UP else 1.1111), 0.31, 1.65)
            _orbit()
    elif event is InputEventMouseMotion and event.button_mask & MOUSE_BUTTON_MASK_LEFT:
        _yaw -= event.relative.x * 0.008
        _pitch += event.relative.y * 0.008
        _orbit()
