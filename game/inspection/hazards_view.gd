## Working installations for book 12. F6, arrow keys to switch, Space to pause.
## --raw uses GLTFDocument. --pose is a deterministic fraction of a cycle.
extends "res://inspection/diorama.gd"

const Hazards := preload("res://inspection/hazards.gd")
const DRAIN := Vector2(-4.489, -2.819)

@export_enum("CinderValley", "Riverton", "LiftingTime", "Harbour", "Tides", "Customs", "SortingYard", "MillRun", "Scree", "Windfall", "Floe", "Bonbon", "PhysicsFair", "RoadCrew")
var view := "CinderValley"
@export var demonstrate := true
@export var solid := false

# Eye, subject, vertical field, terrain colors, ground level, duration.
const SHOTS := {
    "CinderValley": [Vector3(10.5, 6.81, 17.5), Vector3(-0.21, 1.83, 2.36), 31.8, "799344", "b9c868", -0.353, 8.0],
    "Riverton": [Vector3(11.48, 8.267, 16.46), Vector3(1.1, 1.43, -1.19), 32.6, "8d9c59", "b9b758", -0.371, 12.0],
    "LiftingTime": [Vector3(17.94, 11.39, 19.12), Vector3(-0.17, 2.0, 1.26), 35.2, "0c5a78", "319eab", -2.3, 10.0],
    "Harbour": [Vector3(-21.56, 9.69, 14.88), Vector3(-1.07, 1.03, 1.61), 37.3, "0c5a78", "319eab", -2.67, 8.0],
    "Tides": [Vector3(14.73, 11.74, 19.951), Vector3(0.347, 1.42, 1.971), 39.2, "0d5b78", "2b98a7", -2.41, 10.0],
    "Customs": [Vector3(-9.1, 6.911, 16.75), Vector3(0.15, 1.307, 0.173), 31.069, "75914d", "c2c16c", -0.121, 7.0],
    "SortingYard": [Vector3(14.3, 9.45, 15.1), Vector3(0.37, 2.79, 0.13), 35.9, "806455", "bba07b", -0.04, 9.0],
    "MillRun": [Vector3(-16.7, 8.581, 15.33), Vector3(-0.11, 2.098, 0.343), 36.7, "7a763e", "c4b36a", -0.07, 9.0],
    "Scree": [Vector3(10.2, 6.4, 14.6), Vector3(0, 1.87, -0.29), 35.6, "bb7445", "e9b569", -0.192, 8.0],
    "Windfall": [Vector3(-10.7, 5.2, 14.9), Vector3(0.23, 1.22, 0), 33.3, "b4a13c", "f3d58e", -0.197, 7.0],
    "Floe": [Vector3(11.64, 6.7, 14.0), Vector3(0.3, 1.88, 0.12), 34.8, "216399", "6dcbd4", -0.208, 8.0],
    "Bonbon": [Vector3(10.7, 5.9, 14.6), Vector3(0, 1.61, -0.27), 33.7, "efbe8e", "f8dfb4", -0.061, 6.0],
    "PhysicsFair": [Vector3(-11.2, 6.6, 15.49), Vector3(0, 2.17, -0.4), 35.3, "a290aa", "e3bfac", -0.09, 6.0],
    "RoadCrew": [Vector3(8.6, 5.8, 11.65), Vector3(0.14, 1.16, 0), 35.4, "8b9b57", "d6c980", -0.107, 9.0]
}

var motion: Hazards
var actors: Array[Dictionary] = []
var elapsed := 0.0
var train: Array[Node3D] = []
var gate: Node3D
var vapor: Array[MeshInstance3D] = []
var aim := Vector3.ZERO
var delta_angle := Vector2.ZERO
var zoom := 1.0
var passed := PackedStringArray()
var context := {}

func _ready() -> void:
    passed = OS.get_cmdline_user_args()
    if passed.size() and passed[0] in SHOTS:
        view = passed[0]
    if "--pose" in passed:
        pose = clampf(passed[passed.find("--pose") + 1].to_float(), 0.0, 1.0)
    if "--pose" in passed or "--still" in passed:
        demonstrate = false
    library = Library.new("--raw" not in passed)
    kit = Street.new(library)
    routes = Routes.new(library)
    forest = Nature.new(library)
    motion = Hazards.new(library)
    night = at_night or "--night" in passed
    _open(view)

func _open(key: String) -> void:
    actors.clear()
    vapor.clear()
    train.clear()
    context.clear()
    gate = null
    planting.clear()
    for child in get_children():
        child.free()
    view = key
    rng.seed = 210
    frame = SHOTS[view]
    aim = frame[1]
    delta_angle = Vector2.ZERO
    zoom = 1.0
    ground = frame[5]
    match view:
        "CinderValley": crossing()
        "Riverton": platforms()
        "LiftingTime", "Harbour", "Tides": harbor()
        "Customs": customs()
        "SortingYard", "MillRun": works()
        "Scree", "Windfall": hills()
        "Floe": winter()
        "Bonbon", "PhysicsFair": circus()
        "RoadCrew": resurfacing()
    seek(float(frame[6]) * pose)
    get_window().title = "Don't Drop It!   •   " + view + "   •   ← / →   scene      Space   pause      Drag   orbit"
    await illuminate(view, ground, passed)

func _unhandled_input(event: InputEvent) -> void:
    if event is InputEventKey and event.pressed and not event.echo:
        match event.keycode:
            KEY_LEFT, KEY_RIGHT:
                var names := SHOTS.keys()
                var step := -1 if event.keycode == KEY_LEFT else 1
                _open.call_deferred(names[posmod(names.find(view) + step, names.size())])
            KEY_SPACE:
                demonstrate = not demonstrate
            KEY_COMMA, KEY_PERIOD:
                demonstrate = false
                seek(elapsed + (0.081 if event.keycode == KEY_PERIOD else -0.081))
            KEY_N:
                night = not night
                _open.call_deferred(view)
            KEY_R:
                delta_angle = Vector2.ZERO
                zoom = 1.0
                _camera()
    elif event is InputEventMouseMotion and event.button_mask & MOUSE_BUTTON_MASK_LEFT:
        delta_angle -= event.relative * 0.005
        _camera()
    elif event is InputEventMouseButton and event.pressed:
        if event.button_index == MOUSE_BUTTON_WHEEL_UP:
            zoom = maxf(0.37, zoom / 1.1)
        if event.button_index == MOUSE_BUTTON_WHEEL_DOWN:
            zoom = minf(1.93, zoom * 1.1)
        _camera()

func _camera() -> void:
    var cam := get_viewport().get_camera_3d()
    if not cam:
        return
    var offset: Vector3 = frame[0] - aim
    var base := asin(offset.normalized().y)
    delta_angle.y = clampf(delta_angle.y, 0.037 - base, 1.44 - base)
    var pan := atan2(offset.x, offset.z) + delta_angle.x
    var tilt := base + delta_angle.y
    cam.position = aim + Vector3(sin(pan) * cos(tilt), sin(tilt), cos(pan) * cos(tilt)) * zoom * offset.length()
    cam.look_at(aim)

func _physics_process(delta: float) -> void:
    if demonstrate and not actors.is_empty():
        seek(elapsed + delta)

func apparatus(id: int, x: float, z: float, yaw := 0.0, y := 0.0, cycles := 1.0, phase := 0.0) -> Node3D:
    var model := motion.apparatus(id, solid, night)
    add_child(model)
    model.position = Vector3(x, y, z)
    model.rotation_degrees.y = yaw
    actors.append({"model": model, "id": id, "cycles": cycles, "phase": phase})
    return model

func tile(id: int, x: float, z: float, yaw := 0.0, y := 0.0) -> Node3D:
    var road := routes.segment(id, false, night)
    road.position = Vector3(x, y, z)
    road.rotation_degrees.y = yaw
    add_child(road)
    return road

func approach(id: int, half: float, offset := 0.0, count := 3, y := 0.0) -> void:
    for signum: int in [-1, 1]:
        for i in count:
            tile(id, 0.0, offset + signum * (half + 6.0 + 12.0 * i), 0.0, y)

func delivery(cargo: int, x: float, z: float, yaw := 0.0, y := 0.0021) -> Node3D:
    var truck := routes.loads.loaded(1, cargo)
    add_child(truck)
    truck.rotation_degrees.y = yaw
    truck.position = Vector3(x, y, z)
    if night:
        Street.headlights(truck)
    return truck

func seek(seconds: float) -> void:
    elapsed = seconds
    var t := seconds / float(frame[6])
    for item in actors:
        if float(item.cycles) == 0.0:
            continue
        motion.cycle(item.model, t * float(item.cycles) + float(item.phase), 0.0)
    if view == "CinderValley":
        pass_train(seconds)
    elif view == "Riverton":
        commute(seconds)
    else:
        special(t)


func horizon(ids: Array, distance := 29.0, count := 33) -> void:
    bank(ids, -4.7, -distance, 36.7, 6.7, count)
    bank(ids, -distance, -5.0, 4.8, 19.7, count / 2)

func crossing() -> void:
    # Six cars, one consist. The flagger closes before the locomotive reaches
    # the road and waits for the tail lamp to clear the far edge.
    for i in range(-6, 7):
        tile(690, i * 12, 0, 90)
    tile(625, 0, 0, 0, -0.031)
    approach(625, 6.0, 0.0, 4, -0.031)
    for id in [1205, 1208, 1209, 1210, 1211, 1213]:
        var car := apparatus(id, 0, 0, 90, 0, 0)
        if not train.is_empty():
            motion.couple(train.back(), car)
        train.append(car)
    gate = apparatus(1215, 0, 2.86, 0, -0.031, 0)
    delivery(210, -1.314, 7.042, 180, -0.029)
    put(490, -11, -10.9, 26)
    put(486, 13.97, -14.9, -33)
    put(946, -6.3, 3.59)
    put(946, -10.74, 3.59)
    for u in [-1, 1]:
        bank([730, 731, 732, 742, 746], u * 10.9, -17.0, 5.8, 9.27, 15)
        bank([768, 766, 762, 764], u * 7.44, 5.779, 2.8, 2.361, 6)
        bank([782, 775, 780, 790, 792], u * 4.24, 7.4, 0.83, 4.617, 32)
    put(890, 8.57, -4.211)
    put(742, -12.97, 5.503, 44)
    horizon([730, 736, 744, 751, 746])
    put(820, -7, -54.2)
    put(823, -29.4, -47.72)
    # Small clusters of warm steam keep the moving stack readable at a distance.
    var cloud := SphereMesh.new()
    cloud.radial_segments = 10
    cloud.rings = 5
    var white := StandardMaterial3D.new()
    white.albedo_color = Color("fff6e9")
    white.roughness = 1.0
    cloud.material = white
    for i in 16:
        var puff := MeshInstance3D.new()
        puff.mesh = cloud
        puff.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
        train[0].add_child(puff)
        vapor.append(puff)

func pass_train(seconds: float) -> void:
    var s := fposmod(4.75 * seconds + 5.04, 107.0) - 26.0
    var head := train[0]
    head.position.x = s
    for i in train.size():
        var car := train[i]
        if i:
            motion.couple(train[i - 1], car)
        motion.cycle(car, seconds / 5.0, s)
        # Close both side doors for travel.
        if i == 1:
            motion.pose(car, "Slider0", 0)
            motion.pose(car, "Slider1", 0)
    var tail := float(train.back().position.x)
    var shut := smoothstep(-19.0, -9.2, s) - smoothstep(8.2, 16.2, tail)
    var warning := shut > 0.12
    if warning != bool(gate.get_meta("hazard_lit", false)):
        motion.lights(gate, warning)
    if warning:
        motion.cycle(gate, seconds / 4.0)
    motion.passage(gate, 1.0 - shut)
    for i in vapor.size():
        var t := fposmod(seconds * 0.62 + float(i) / vapor.size(), 1.0)
        var puff := vapor[i]
        puff.position = Vector3((0.14 + 0.31 * t) * sin(2.871 * i), 4.27 + 3.446 * t + 0.6 * t * sin(1.742 * i), 2.645 - 6.983 * pow(t, 1.31))
        var radius := 0.018 + (0.431 + 1.072 * t + 0.169 * sin(i * 1.706)) * (1.0 - smoothstep(0.59, 1.0, t))
        puff.scale = Vector3(radius, radius, radius * 1.15)

func platforms() -> void:
    for j: int in [-1, 0, 1]:
        var z := 4.117 * j
        for i in range(-5, 6):
            tile(690, 12 * i, z, 90)
    for id in [1207, 1212, 1212]:
        var coach := apparatus(id, 0, 0, 90, 0, 0)
        train.append(coach)
    context.hand = apparatus(1214, 2.1, 4.117, 90, 0, 0)
    context.diesel = apparatus(1206, 10.977, -4.117, -90)
    put(550, -12.1, -14.27)
    put(558, 3.45, -13.11, -17)
    put(558, 16.4, -11.9, 0)
    put(890, 8.1, -6.8)
    put(890, -6.2, -6.8)
    for i in range(-4, 5):
        put(946, i * 4.59, 6.574)
    bank([764, 768, 778, 791], -1.8, 7.333, 12.7, 0.634, 24)
    horizon([736, 730, 746])

func commute(seconds: float) -> void:
    var distance := fposmod(3.69 * seconds + 5.3, 78.0) - 28.44
    train[0].position.x = distance
    for i in train.size():
        if i:
            motion.couple(train[i - 1], train[i])
        motion.cycle(train[i], seconds / 2.0, distance)
    context.hand.position.x = 3.374 + sin(0.5 * seconds) * 2.7
    motion.cycle(context.hand, seconds * 0.34, context.hand.position.x)

func backdrop(which: String, env: Environment, mat: ShaderMaterial, sun: DirectionalLight3D, bounce: DirectionalLight3D) -> void:
    if which == "RoadCrew":
        service_verge(mat)
    mat.set_shader_parameter("wet", which in ["LiftingTime", "Harbour", "Tides", "Floe"])
    if night:
        env.ambient_light_energy = 0.33
        return
    sun.shadow_normal_bias = 0.72
    env.fog_density = 0.0027
    if which in ["CinderValley", "Windfall", "Customs"]:
        sun.position = Vector3(6.9, 9.35, 4.27)
        bounce.position = Vector3(-4.57, 3.69, -2.569)
        env.fog_light_color = Color("f7e0c8")
        env.fog_density = 0.00215
        env.background_color = Color("b3d9eb")
    if which == "Floe":
        sun.light_color = Color("ffeed8")
        env.background_color = Color("afd8f3")
        env.fog_light_color = Color("9ecbe2")
        env.fog_density = 0.012
    sun.look_at(Vector3.ZERO)
    bounce.look_at(Vector3.ZERO)


func harbor() -> void:
    var half := 7.0 if view == "Tides" else 6.0
    # Two quays are flush to the route links. Leave room under the deck
    # for the swinging counterweight and the boat to cross the canal.
    approach(625, half)
    for side: int in [-1, 1]:
        var center := side * (half + 24.01)
        Architecture.slab(self, "Embankment", Vector3(0, -2.14, center), Vector3(115.0, 3.93, 48), Color("876452"))
        for j in range(-10, 11):
            var x := j * 4.1
            var y := -0.46 if j == 0 else -0.19
            Architecture.slab(self, "Coping", Vector3(x, y, side * (half + 0.455)), Vector3(4.065, 0.326, 0.95), Color("bf9272"))
            if absi(j) > 1:
                put(962, x, side * (half - 0.061), 0 if side < 0 else 180, -1.811)
                if j % 2:
                    put(960, x, side * (half + 0.44), 0, -0.027)
            elif absi(j) == 1 and side < 0:
                put(886, x * 1.57, side * (half + 2.46), 0, -0.176)
        for j in 4:
            put(938, -8.61 - j * 0.813, side * (half + 2.06 + sin(1.2 * j)), 17, -0.173)
    for i in 3:
        put(964, 8.82 + i * 1.44, -half - 1.804, -6.7 * i, -0.173)
    put(566, -11.37, -half - 7.71, -8, -0.167)
    put(572, -23.49, -half - 10.63, 24, -0.169)
    put(570, 16.8, -half - 12.83, -8, -0.161)
    bank([746, 748, 749, 750], -8.21, -32.0, 28, 4.8, 21)
    for s: int in [-1, 1]:
        put(828, s * 43, -0.68, 33)
        put(828, s * 52, -10.3, 73)
        put(828, s * 65, 1.701, -19)
        put(565, s * 36.18, -half - 6.26, 4, -0.167)
        put(967, s * 5.007, -half - 1.018, 0, -0.172)
        for i in 4:
            put(748, s * (24.18 + 1.744 * i), -half - 4.314 - 0.471 * sin(i * 2.431), i * 74, -0.172)
    put(523, 28.04, -half - 11.58, -11, -0.173)
    put(938, 5.416, -half - 1.54, 25, -0.173)
    put(938, 4.485, -half - 2.73, 2, -0.173)
    put(968, -9.536, -half - 3.826, 9, -0.173)
    if view == "LiftingTime":
        context.lift = apparatus(1219, 0, 0)
        apparatus(1249, 6.41, 1.021, -25, ground)
        apparatus(1248, 8.361, -2.46, 0, ground, 2.04)
        apparatus(1247, -7.99, -0.947, 57, ground, 1.39)
    elif view == "Harbour":
        apparatus(1216, 0, 0, 0, 0, 1, -0.345)
        apparatus(1245, -8.661, 0, 90, ground, 0.85, -0.376)
        apparatus(1246, -6.721, 9.107, 19, -0.169, 3)
        apparatus(1248, -12.197, 2.664, 0, ground, 3.1)
    else:
        apparatus(1217, 0, 0, 0, 0, 1, -0.326)
        apparatus(1221, 0, -11.184, 0, 0, 0.85)
        apparatus(1222, 0, half + 0.91, 0, 0, 1, 0.307)
        apparatus(1249, 8.093, 2.871, 26, ground)
        apparatus(1248, 7.491, -1.624, 0, ground)
    delivery(210, -1.219, half + 4.1, 180)

func customs() -> void:
    tile(625, 0, 2.94)
    for i in 3:
        tile(625, 0, 14.94 + i * 12.0)
    apparatus(1223, 0, 0, 0, 0, 1, 0.221)
    apparatus(1220, 0, -8.42, 0, 0, 0.5)
    apparatus(1218, 0, -18.277, 0, 0, 1.5)
    apparatus(1224, -8.583, -1.17, -8, ground, 0.63)
    tile(626, 0, -28.777)
    delivery(210, 1.143, 5.841, 180)
    put(530, 11, -11.7, -18)
    put(504, -14.73, -12.693, 31)
    put(884, 3.968, 0.533, 5)
    put(878, -6.21, -4.687, 19)
    put(906, 6.64, -1.63, -20)
    put(880, -4.37, -0.813, 0)
    put(742, 8.926, 2.5, 18)
    bank([766, 764, 768], -7.5, -5.7, 1.4, 1.12, 7)
    bank([776, 789, 788, 792], 4.46, 5.625, 0.91, 2.051, 18)
    horizon([732, 730, 740, 746], 27, 30)

func works() -> void:
    if view == "SortingYard":
        apparatus(1225, 6.53, -0.28, -9, ground, 0.82)
        apparatus(1226, -1.76, 1.163, 0, ground, 1.0, -0.127)
        apparatus(1227, 1.713, -4.279, 18, ground, 1.0)
        apparatus(1228, -9.62, 0.107, 58, ground, 1.0, -0.311)
        apparatus(1229, -4.695, -4.42, -1, ground, 1.32)
        delivery(0, -4.214, 5.843, 89, ground + 0.003)
        put(542, -4.401, -15.1, 8)
        put(552, 10.2, -11.43, -16)
        for j in range(6):
            put(800, 6.114 + 1.597 * cos(j * 0.988), 5.27 + 1.341 * sin(j * 0.888), j * 63.4)
        put(892, -13.274, -5.83)
        put(892, 12.404, -9.88)
        horizon([804, 810, 754, 826], 38, 20)
    else:
        tile(626, 0, 0)
        approach(626, 6.0)
        apparatus(1230, 6.77, 2.953, 15)
        apparatus(1231, -6.121, 4.049, 4.2, ground, 1.63)
        apparatus(1232, 6.866, -4.172, -23, ground, 0.723)
        apparatus(1233, 0, -1.804, 0, 0, 1.2)
        context.crane = apparatus(1234, -8.41, -6.951, -21, ground, 0)
        delivery(0, 0.13, 1.277)
        put(538, 11.561, -16.53, -23)
        put(534, -11.342, -17.141, 15)
        for i in 3:
            put(946, 5.311 + i * 3.941, 6.463)
        bank([782, 763, 792, 768], 8.5, 6.917, 4.5, 0.54, 19)
        bank([731, 736, 751, 746], 26.49, -5.3, 5.24, 14.72, 20)
        put(822, 43.2, -10.526)
        put(820, 33.38, -11.477, 90)
        horizon([730, 731, 736, 751])

func hills() -> void:
    if view == "Scree":
        apparatus(1238, 0, 0)
        approach(625, 4.5)
        context.boulder = apparatus(1235, 1.02, 3.07, -90, 0)
        apparatus(1237, 4.616, -1.697, -90, 0)
        apparatus(1240, -0.18, -6.745, 2, 0, 1.0, 0.072)
        apparatus(1236, -7.844, -1.876, 74, ground, 1.672)
        put(864, -4.431, 4.683, 16)
        put(826, -12.722, -12.39, 31)
        put(826, 13.55, -14.91, -27)
        put(825, -0.27, -25.84, 0)
        put(827, -23.92, -8.33, -14)
        bank([844, 842, 846], 7.811, 1.154, 1.916, 4.322, 14)
        bank([840, 842, 846], -10.58, 0, 2.65, 4.72, 9)
        horizon([810, 826, 812, 826], 44, 14)
    else:
        apparatus(1242, 0, 0)
        approach(626, 4.0)
        apparatus(1239, 1.364, 2.84, -19, 0, 1.0, -0.037)
        context.bales = apparatus(1241, -5.931, 1.1, 37, ground)
        apparatus(1243, 4.442, -4.47, -39, ground)
        apparatus(1244, -1.941, -3.497, -3, 0, 2.0)
        put(508, -14.25, -12, 44)
        put(506, 12.419, -14.74, -23)
        put(948, -7.48, -5.36, 51)
        put(944, 7.364, 2.011, -19)
        for i in 4:
            put(946, 4.483, 12.382 - i * 3.57, 90)
        for i in 11:
            put(776, 4.628 + 0.464 * cos(1.987 * i), 9.116 - i * 0.815, 132 * i)
        bank([737, 738, 740, 750], 23.13, -1.34, 5.24, 10.57, 20)
        put(820, 33.84, -3.827, 90)
        horizon([730, 738, 739, 744, 746])

func winter() -> void:
    approach(629, 4.705)
    context.ice = apparatus(1254, 0, 0, 0, 0, 1.0)
    context.snow = apparatus(1252, 1, 1, 0, 0)
    apparatus(1250, 0, -7.861, 0, 0, 1, 0.309)
    apparatus(1251, -5.172, -5.384, 18)
    # Back the projecting lip with the top strata of an ice wall.
    put(830, 8.693, -7.781, -90, -10.47)
    apparatus(1253, 6.532, -5.247, -90, 2.193, 1.0, -0.46)
    for signum: int in [-1, 1]:
        for j in 5:
            put(849, signum * (6.717 + 0.537 * sin(2.7 * j)), -11.496 + 4.794 * j, 90, -0.527)
        if signum > 0:
            bank([733, 734], 16.4, -13.880, 3.6, 5.1, 10)
        else:
            bank([733, 734], -12.2, -6.1, 3.6, 6.7, 10)
    put(830, 8.436, -21.649, -19)
    put(830, -8.154, -24.8, 14)
    put(576, -10.695, -15.434, 5)
    put(978, 4.447, -11.704, -90)
    put(866, -3.949, 4.169, 16)
    horizon([733, 734, 830], 47, 23)

func circus() -> void:
    if view == "Bonbon":
        apparatus(1255, -2.411, 4.051, 27, ground)
        apparatus(1256, -8.571, 0.136, 0, ground, 1.02)
        apparatus(1257, 0.042, -3.682, 0, ground, 1.56)
        apparatus(1258, 5.144, -0.462, -16, ground, 1.23)
        context.doughnut = apparatus(1259, 1.907, 2.771, 79, ground, 0)
        put(518, 7.523, -9.281, -27)
        put(526, -5.414, -13.322, 36)
        put(936, 7.864, 3.797, -33)
        for p in [Vector2(4.72, -4.212), Vector2(-5.38, -4.751), Vector2(-4.291, 4.137)]:
            put(1014, p.x, p.y, rng.randf_range(-57, 67))
        for i in range(-8, 9):
            put(926, i * 2.85, -7.257, 0)
        put(517, -17.362, -8.456, 61)
        bank([740, 742, 748, 750], 21.54, -3.333, 5.23, 7.84, 18)
        horizon([740, 742, 748, 750])
    else:
        apparatus(1263, 0, -4.461, 0, ground, 0.75)
        apparatus(1260, 0, 2.9, 0, ground, 1.314)
        apparatus(1261, 0, -0.754, 0, ground, 1.55)
        apparatus(1262, -6.673, -0.412, 65, ground, 2)
        apparatus(1264, 6.837, -6.461, 0, ground, 0.57, -0.326)
        put(584, -11.929, -12.959, 18)
        put(586, 14.567, -14.632, -23)
        put(1000, 10.372, -2.41, -47)
        put(1006, -7.341, 3.228, -64)
        put(1002, -5.601, 4.951, -18)
        for i in 6:
            put(1000, 21.732, -19.18 + i * 4.7, -47)
        bank([826, 812, 810, 827], 34.28, 0.52, 8.949, 19.32, 11)
        put(828, 21.957, 7.039)
        horizon([826, 812, 810], 40, 16)

func resurfacing() -> void:
    apparatus(1269, 0, 0)
    approach(625, 3.0595)
    context.mill = apparatus(1265, 1.35, -5.962)
    apparatus(1266, DRAIN.x, DRAIN.y, 0, ground)
    apparatus(1267, -1.28, 4.855, 4, 0, 1.0, -0.35)
    apparatus(1268, 4.19, 0.479, -28, ground)
    put(534, -9.183, -9.682, 31)
    put(530, 11.715, -11.454, -22)
    put(894, -4.527, 0.433, -10)
    put(896, -6.573, -0.914, 23)
    put(912, 5.204, 5.72, -17)
    for j in 5:
        put(946, -4.875, 2.347 + 3.55 * j, 90)
    bank([742, 746, 740], -12.59, -8.82, 6.2, 9.2, 8)
    bank([766, 767, 782, 790], -5.11, 2.23, 1.48, 5.6, 18)
    horizon([730, 742, 744, 746])

func special(t: float) -> void:
    match view:
        "Scree":
            var d := 5.231 * cos(t * TAU)
            context.boulder.position.x = -d
            motion.cycle(context.boulder, t, d)
        "Windfall":
            var d := 1.07 * sin(t * TAU)
            context.bales.position = Vector3(-6.37, ground, 1.1) + context.bales.basis.z * d
            motion.cycle(context.bales, t, d)
        "MillRun":
            motion.pose(context.crane, "Slew", 3.0 + 21.0 * cos(t * TAU))
            motion.pose(context.crane, "Pendulum", 7.8 + 21.2 * sin(t * TAU * 2.0))
        "Floe":
            var d := 3.293 * sin((t - 0.57) * TAU)
            var z := 0.827 + d
            context.snow.position.y = motion.sample(context.ice, 4.705 - z, 1.0).origin.y
            context.snow.position.z = z
            motion.cycle(context.snow, t, d)
        "Bonbon":
            var d := 1.273 * sin((t - 0.57) * TAU)
            context.doughnut.position = Vector3(1.91, ground, 3.019) + context.doughnut.basis.z * d
            motion.cycle(context.doughnut, t, d)
        "RoadCrew":
            var d := 1.167 * sin(t * TAU)
            context.mill.position.z = -6.91 + d
            motion.cycle(context.mill, t, d)



# The pipe trench and the sprung cover both reach below grade. Split
# the lawn around the road and leave a real opening for the brick well.
func service_verge(mat: ShaderMaterial) -> void:
    get_node("Ground").free()
    var radius := 1.269
    var left := DRAIN.x - radius
    var right := DRAIN.x + radius
    var back := DRAIN.y - radius
    var front := DRAIN.y + radius
    for rect: Rect2 in [
        Rect2(-125, -125, 125 + left, 250),
        Rect2(left, -125, radius * 2, back + 125),
        Rect2(left, front, radius * 2, 125 - front),
        Rect2(-right, -125, 125 + right, 250)
    ]:
        var point := rect.get_center()
        var pos := Vector3(point.x, ground - 0.124, point.y)
        var size := Vector3(rect.size.x, 0.248, rect.size.y)
        var strip := Architecture.slab(self, "Verge", pos, size, Color.WHITE)
        strip.material_override = mat
        strip.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    var surface := SurfaceTool.new()
    var concrete := StandardMaterial3D.new()
    concrete.albedo_color = Color("989085")
    concrete.roughness = 0.97
    surface.begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
    surface.set_material(concrete)
    for i in 33:
        var axis := Vector3(cos(i * TAU / 32.0), 0.0, sin(i * TAU / 32.0))
        var edge := radius / maxf(absf(axis.x), absf(axis.z))
        surface.set_normal(Vector3.UP)
        surface.add_vertex(axis * 0.787)
        surface.add_vertex(axis * edge)
    var rim := MeshInstance3D.new()
    rim.mesh = surface.commit()
    rim.position = Vector3(DRAIN.x, ground, DRAIN.y)
    add_child(rim)
