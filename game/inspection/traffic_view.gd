## F6 from this scene. Choose a location or inspect any vehicle in Fleet.
extends "res://inspection/diorama.gd"

const Animals := preload("res://inspection/animals.gd")
const Fleet := preload("res://inspection/traffic.gd")
const SHOTS := {
    "Wedding": [Vector3(11.48, 6.166, 11.79), Vector3(-.316, 1.674, -.197), 29.88, "739744", "c3c76b"],
    "Market": [Vector3(4.28, 2.21, 6.93), Vector3(-.16, 1.321, -.663), 28.72, "b78259", "edc78b"],
    "School": [Vector3(11.67, 4.24, 9.92), Vector3(-.311, 1.947, -.312), 29.73, "638139", "c7ba68"],
    "Stockyard": [Vector3(-11.336, 5.373, -13.61), Vector3(.274, 1.464, -2.55), 30.68, "99a948", "e0b964"],
    "Quarry": [Vector3(10.416, 5.196, 10.729), Vector3(.17, 1.622, -.324), 31.8, "b77946", "ffcf88"],
    "Ladder": [Vector3(13.408, 6.712, 12.075), Vector3(-.485, 3.513, .644), 32.7, "768d42", "adbc61"],
    "Lantern": [Vector3(10.758, 5.279, 12.629), Vector3(.269, 2.082, -.864), 33.21, "165a76", "56b3bf"],
    "Swan": [Vector3(4.27, 2.679, 6.83), Vector3(-.382, 1.017, .144), 29.56, "15657b", "6acad0"],
    "AirMail": [Vector3(10.374, 1.997, 12.661), Vector3(.793, 3.328, -.696), 35.217, "71973c", "bbcb64"],
    "Glacier": [Vector3(7.846, 6.22, 8.961), Vector3(.129, 5.836, .512), 35.189, "96b9d7", "f7f7ef"],
    "Tram": [Vector3(11.78, 5.053, 10.481), Vector3(-.264, 2.241, -.122), 27.99, "688447", "aeaf66"]
}
@export_enum("Wedding", "Market", "School", "Stockyard", "Quarry", "Ladder", "Lantern", "Swan", "AirMail", "Glacier", "Tram", "Fleet") var view := "Wedding"
@export_range(1150, 1204) var vehicle_id := 1176
@export var animate := true

var animals: Animals
var fleet: Fleet
var time := 0.0
var vehicles: Array[Node3D] = []
var passengers: Array[Node3D] = []
var hero: Node3D
var traveler: Node3D
var focus := Vector3.ZERO
var radius := 5.0
var azimuth := .83
var elevation := .32
var zoom := 1.0
var caption: Label
var still := false


func _ready() -> void:
    var args := OS.get_cmdline_user_args()
    if args.size() and (args[0] in SHOTS or args[0] == "Fleet"):
        view = args[0]
    if "--id" in args:
        vehicle_id = clampi(args[args.find("--id") + 1].to_int(), 1150, 1204)
        view = "Fleet"
    if "--pose" in args:
        pose = clampf(args[args.find("--pose") + 1].to_float(), 0.0, 1.0)
    still = "--still" in args
    rng.seed = 116683
    library = Library.new("--raw" not in args)
    kit = Street.new(library)
    fleet = Fleet.new(library)
    forest = Nature.new(library)
    routes = Routes.new(library)
    night = at_night or "--night" in args
    frame = SHOTS.get(view, [])
    time = pose * 2.78
    match view:
        "Wedding": _wedding()
        "Market": _market()
        "School": _school()
        "Stockyard": _stockyard()
        "Quarry": _quarry()
        "Ladder": _ladder()
        "Lantern": _harbor(false)
        "Swan": _harbor(true)
        "AirMail": _airfield()
        "Glacier": _cable()
        "Tram": _tram()
        "Fleet":
            ground = 0.0
            _display_model()
    _tick(time)
    illuminate(view, ground, args)
    if view == "Fleet" and not still:
        caption = Label.new()
        caption.position = Vector2(29, 22)
        caption.add_theme_color_override("font_color", Color("fff7d5"))
        caption.add_theme_color_override("font_outline_color", Color("203744"))
        caption.add_theme_constant_override("outline_size", 6)
        add_child(caption)
        _orbit()


func backdrop(_view: String, env: Environment, mat: ShaderMaterial, sun: DirectionalLight3D, bounce: DirectionalLight3D) -> void:
    if view in ["Lantern", "Swan"]:
        mat.set_shader_parameter("wet", true)
    if view == "Fleet":
        env.fog_enabled = false
    if not night:
        sun.light_energy = .27
        bounce.light_energy = .113


func _display_model() -> void:
    if hero:
        hero.free()
    hero = fleet.spawn(vehicle_id)
    add_child(hero)
    var row := fleet.record(hero)
    var a := Library.vector(row.minimum)
    var b := Library.vector(row.maximum)
    focus = (b + a) * .5
    focus.y = maxf(focus.y, b.y * .44)
    radius = maxf((b - a).length() * 1.52, 2.98)
    var eye := Vector3(sin(azimuth) * cos(elevation), sin(elevation), cos(azimuth) * cos(elevation))
    frame = [focus + eye * radius * zoom, focus, 34.0, "93b3b2", "cfdbbb"]
    fleet.deploy(hero, pose)
    fleet.drive(hero, 1.83 * time, .5 * sin(time), time)
    if night:
        fleet.lights(hero)


func _orbit() -> void:
    var camera := get_viewport().get_camera_3d()
    var eye := Vector3(sin(azimuth) * cos(elevation), sin(elevation), cos(azimuth) * cos(elevation))
    camera.position = focus + eye * radius * zoom
    camera.look_at(focus)
    caption.text = "%04d    %s\n← / →   Vehicle     Drag   Orbit     Wheel   Zoom     Space   Equipment     P   Motion" % [vehicle_id, str(fleet.record(hero).name).capitalize()]


func _unhandled_input(event: InputEvent) -> void:
    if still:
        return
    if event is InputEventKey and event.pressed and not event.echo:
        if event.keycode == KEY_P:
            animate = not animate
        if view == "Fleet":
            if event.keycode in [KEY_RIGHT, KEY_LEFT]:
                vehicle_id = wrapi(vehicle_id + (1 if event.keycode == KEY_RIGHT else -1), 1150, 1205)
                _display_model()
            elif event.keycode == KEY_SPACE:
                pose = 0.0 if pose > .5 else 1.0
                fleet.deploy(hero, pose)
    if view != "Fleet":
        return
    if event is InputEventMouseMotion and event.button_mask & MOUSE_BUTTON_MASK_LEFT:
        azimuth -= event.relative.x * .007
        elevation = clampf(elevation + event.relative.y * .007, .018, 1.396)
    if event is InputEventMouseButton and event.pressed:
        if event.button_index == MOUSE_BUTTON_WHEEL_UP:
            zoom = maxf(.45, zoom * .9)
        elif event.button_index == MOUSE_BUTTON_WHEEL_DOWN:
            zoom = minf(1.97, zoom / .9)
    _orbit()


func _process(delta: float) -> void:
    if still or not animate:
        return
    time += delta
    _tick(time)


func _tick(t: float) -> void:
    if view == "Fleet":
        fleet.drive(hero, 1.83 * t, .5 * sin(t), t)
        return
    for i in passengers.size():
        fleet.cast.gesture(passengers[i], .276 * t + .184 * i)
    for model in vehicles:
        fleet.drive(model, 0.0, 0.0, t)
    match view:
        "Wedding":
            var s := .57 * sin(.543 * t)
            hero.position.z = -.863 + s
            fleet.drive(hero, s, 0, t)
        "Stockyard":
            var row := animals.record(traveler)
            Motion.pose(traveler, row, "Head", 15.0 * sin(1.033 * t))
            Motion.pose(traveler, row, "Ear_L", maxf(0.0, sin(3.178 * t)) * 17.0)
            Motion.pose(traveler, row, "Tail", -4.0 + 20.0 * sin(2.619 * t))
            animals.blink(traveler, pow(maxf(0.0, sin(1.75 * t)), 95.0))
        "Quarry":
            var s := .43 * sin(.731 * t)
            hero.position.z = .26 + s
            fleet.drive(hero, s, 0.0, t)
            fleet.operate(hero, "DiggerBoom", -12.0 + 7.7 * cos(t))
            fleet.operate(hero, "DiggerBucket", 21.0 * sin(t) + 16.0)
        "Ladder":
            fleet.operate(hero, "Extension", .69 + .49 * sin(.674 * t))
        "Lantern", "Swan":
            for i in vehicles.size():
                var vessel := vehicles[i]
                vessel.position.y = .025 * sin(t * 1.21 + i * 1.89)
                vessel.rotation.z = .013 * sin(t * .993 + i * .997)
            var s := .73 * sin(t * .437)
            hero.position.z = s
            fleet.drive(hero, s, 0, t)
        "AirMail":
            traveler.position.y = .849 + .447 * sin(.608 * t)
        "Glacier":
            var s := 2.66 * sin(.359 * t)
            Fleet.align_socket(hero, "Wire", Vector3(0, 8.16, s))
            fleet.drive(hero, s, 0, t)
        "Tram":
            fleet.follow(hero, routes, "Main", 6.0 + 2.72 * sin(.481 * t), 0.0, false, t)


func _vehicle(id: int, x: float, z: float, yaw := 0.0, y := 0.0) -> Node3D:
    var model := fleet.spawn(id)
    add_child(model)
    model.position = Vector3(x, y, z)
    model.rotation_degrees.y = yaw
    vehicles.append(model)
    for slot in Fleet.RIDERS.get(id, {}):
        var actor := fleet.ride(model, slot)
        if actor:
            passengers.append(actor)
    if night:
        fleet.lights(model)
    return model


func _line(a: Vector3, b: Vector3) -> void:
    var cable := Architecture.slab(self, "Cable", (a + b) * .5, Vector3(.067, .067, a.distance_to(b)), Color("293340"))
    cable.look_at(b)


func _wire(height: float, thickness: float, span: float) -> void:
    var line := MeshInstance3D.new()
    var mesh := CylinderMesh.new()
    mesh.radial_segments = 12
    mesh.top_radius = thickness
    mesh.bottom_radius = thickness
    mesh.height = span
    var mat := StandardMaterial3D.new()
    mat.albedo_color = Color("293340")
    mesh.material = mat
    line.mesh = mesh
    line.position.y = height
    line.rotation.x = PI * .5
    add_child(line)


func _avenue() -> void:
    for s in [-1, 1]:
        if s < 0 and view in ["Ladder", "School"]:
            put(746, -6.44, -19.26)
            put(753, -7.819, -28.34)
            continue
        for j in 4:
            put(746 if j % 2 else 753, s * 6.46, -10.1 - j * 6.681)
        put(741, s * 14.922, -9.713)
        bank([775, 788, 790], s * 4.069, -4.6, .491, 8.993, 13)


func _wedding() -> void:
    var main := street(625, false)
    hero = _vehicle(1159, 1.39, -.81, 0.0, .001)
    routes.pickup(main, "Main", 2.261, 210, -1.421, true)
    put(1008, -6.137, -1.38, 86)
    put(1075, -4.171, -2.095, 52)
    put(1076, -3.979, -1.146, 47)
    put(1014, -4.71, -3.963, 21)
    put(1014, -4.956, 1.921, -37)
    put(1011, .205, -7.846)
    put(929, -12.748, -1.167, 46)
    put(743, -17.604, 5.194)
    put(745, -15.146, -13.916)
    for s in [-1, 1]:
        put(1009, s * 4.392, 6.877)
        put(765, s * 5.51, 6.314, 92)
    _avenue()


func _market() -> void:
    Architecture.slab(self, "Square", Vector3(0, -.056, 0), Vector3(20.0, .111, 22.0), Color("e4bf93"))
    hero = _vehicle(1190, -.557, .271, -27)
    _vehicle(1194, 1.682, -.334, 38)
    var van := _vehicle(1164, -2.611, -3.827, -75)
    fleet.doors(van, .861, "awning")
    put(935, 2.181, -5.171, 24, .001)
    put(909, -3.28, .052, 0, .001)
    put(1065, -1.98, -.626, 36, .001)
    put(1059, .438, -1.133, 12, .001)
    put(1011, -.273, -7.067, 8, .001)
    put(521, -3.32, -12.79)
    put(741, 8.18, -8.241)
    put(745, -8.18, 1.49)
    put(743, -11.485, -5.354)
    put(760, -7.204, -2.936, 90, .002)
    put(777, -5.395, -1.283, 127, .002)


func _school() -> void:
    street(625, false)
    hero = _vehicle(1166, 1.284, .092, 0, .001)
    fleet.doors(hero, 1.0, "entry")
    fleet.operate(hero, "StopPaddle", 96.0)
    _vehicle(1154, -1.423, -5.926, 180, .001)
    put(589, -15.762, -.187, 87)
    put(860, 3.706, -3.507, 26)
    put(905, -3.826, 6.478, 99)
    for j in [0, 3]:
        put(760, -5.473, 3.681 - 4.187 * j, 90)
    Architecture.slab(self, "Approach", Vector3(-5.371, -.126, -.943), Vector3(4.133, .116, 4.463), Color("dbb98e"))
    _avenue()


func _stockyard() -> void:
    ground = 0.0
    hero = _vehicle(1176, 0.0, 0.0)
    fleet.deploy(hero, 1.0)
    animals = Animals.new(library)
    traveler = animals.animal(1022)
    fleet.board(hero, traveler, -1.373)
    put(1020, -1.007, -8.933, 37)
    put(1023, 1.397, -7.478, -43)
    _vehicle(1180, 4.59, -4.728, -133)
    put(505, 1.19, 13.84, 181)
    put(509, -6.235, 9.659)
    put(951, -3.873, 2.892, -11)
    put(945, 4.617, .674, -27)
    put(944, 8.112, -.884, -17)
    for j in range(4):
        put(946, 7.015, -8.706 + j * 3.617, 90)
        put(946, -5.719, -1.75 + j * 3.617, 90)
    bank([790, 777, 785], -3.78, -2.471, 1.144, 3.456, 12)
    bank([793, 776, 790], 10.98, -2.906, 3.41, 8.114, 27)
    put(743, 13.52, 6.447)
    put(745, 21.731, 3.41)
    put(741, 22.451, 14.91)
    put(746, 11.379, 11.419)
    put(737, -8.759, -.784)


func _quarry() -> void:
    ground = 0.0
    hero = _vehicle(1182, .819, .279)
    fleet.operate(hero, "Slew", -31)
    _vehicle(1183, -4.949, -.177, 14)
    _vehicle(1185, 2.611, -5.977, -21)
    put(542, -1.64, -16.24)
    put(813, -2.292, 4.082, -22, -1.832)
    put(801, -.671, 4.138, -26, -.111)
    put(808, -7.437, 4.542, 74, -1.08)
    put(803, 4.501, 1.263, 11, -2.707)
    put(823, -16.991, -7.672, 47)
    put(822, -24.373, -16.224, 64)
    put(822, 1.369, -34.751, 118)
    for j in range(6):
        put(807 if j % 2 else 804, 11.2 - 4.131 * j, -11.216, 71.36 * j, -.871)
    bank([791, 790, 801], -5.217, 4.27, 3.169, .946, 9)


func _ladder() -> void:
    street(625, false)
    hero = _vehicle(1170, .713, -.919, 0, .001)
    fleet.operate(hero, "Ladder", -26.0)
    fleet.operate(hero, "Turntable", -48.0)
    _vehicle(1160, -1.363, -8.451, 0.0, .001)
    var garage := put(590, -15.012, -1.446, 90)
    Motion.pose(garage, library.assets[590], "Roller_1", 6.661)
    put(894, -3.694, 4.267, 47)
    put(741, -10.338, -23.667)
    put(753, 7.153, -9.861)
    put(742, -10.221, 15.727)
    Architecture.slab(self, "Apron", Vector3(-4.833, -.119, .431), Vector3(3.318, .094, 13.681), Color("b7a299"))
    _avenue()


func _harbor(on_lake: bool) -> void:
    ground = 0.0
    if on_lake:
        hero = _vehicle(1197, -.353, .6, -28)
        put(1061, -.271, -6.689, -55, .321)
        put(803, -5.547, -1.358, 16, -2.371)
        put(989, -3.123, -8.43, 72, .322)
        bank([855], -2.536, 1.02, .421, .458, 4)
        for i in range(6):
            var x := 13.445 - i * 5.678
            put(804, x, -14.432, i * 56.1, -2.248)
            put(730 if i % 2 else 745, x, -14.41, i * 60.3, .736)
        Architecture.slab(self, "Landing", Vector3(-5.32, -.377, -9.036), Vector3(11.664, 1.261, 5.192), Color("815630"))
        for i in 38:
            Architecture.slab(self, "Plank", Vector3(.341 - .308 * i, .281, -9.036), Vector3(.298, .079, 5.211), Color("a9703a") if i % 3 else Color("ab7543"))
        for x in [-9.417, -5.711, -2.108, .417]:
            Architecture.slab(self, "Post", Vector3(x, .247, -6.412), Vector3(.237, 1.12, .237), Color("74412a"))
    else:
        hero = _vehicle(1195, -.116, 0.0, -9)
        _vehicle(1198, -9.41, -4.812, 135)
        _vehicle(1199, 3.007, -6.539, -29)
        put(961, 7.566, 1.271)
        put(822, -34.214, -22.363, 173, -8.219)
        Architecture.slab(self, "Quay", Vector3(-6.97, -.42, -18.283), Vector3(37.381, 2.022, 12.71), Color("ac764f"))
        put(565, 3.154, -18.163, 7, .591)
        put(565, -7.134, -17.468, -13, .591)
        put(963, -.123, -12.856, 7, .592)
        put(967, -4.113, -12.759, 12, .592)
        put(964, -7.911, -12.964, -11, .592)
        put(730, -14.566, -17.727, 13, .592)


func _airfield() -> void:
    ground = 0.0
    hero = _vehicle(1201, -.623, .98, -13)
    _vehicle(1187, 4.817, -1.302, -42)
    traveler = _vehicle(1202, -13.467, -23.689, 19, 1.137)
    for j in range(4):
        put(946, 3.132 + 3.597 * j, -6.945)
    put(745, 11.743, -11.726)
    put(742, -17.611, -2.771)
    put(745, -13.981, -8.013)
    put(741, -19.512, -11.411)
    put(737, -2.717, -12.316)
    put(746, -27.65, -21.187)
    put(485, 1.971, -19.123, -12)
    bank([790, 777, 785], -4.616, 5.236, 1.75, 1.234, 9)
    bank([790, 776], 8.631, -4.477, 1.31, 1.147, 11)


func _cable() -> void:
    ground = 0.0
    _wire(8.16, .044, 74.0)
    hero = _vehicle(1203, 0.0, .0)
    _vehicle(1200, -5.941, -15.307, 72.1, 4.584)
    for i in 6:
        put(734, (8.839 if i % 2 else -14.529), -4.44 - i * 4.191, 57.0 * i, -2.326)
    put(822, -19.671, -4.313, 89)
    put(821, -7.473, -28.044, 43)
    put(734, -10.725, -4.432, 173, -5.121)
    put(848, -2.125, 1.42, -45)
    put(734, -8.11, 3.324, 90, -2.47)
    put(734, 3.696, -6.631, 18, -3.872)


func _tram() -> void:
    ground = -.301
    var main := street(690, false)
    hero = fleet.spawn(1204)
    main.add_child(hero)
    passengers.append(fleet.ride(hero, "Aisle"))
    _wire(5.3952, .014, 78.0)
    for z in [-34.38, -20.87, -7.36, 6.15, 19.66, 33.17]:
        Architecture.slab(self, "Mast", Vector3(-2.422, 2.711, z), Vector3(.146, 6.048, .146), Color("395147"))
        _line(Vector3(-2.414, 5.438, z), Vector3(.144, 5.438, z))
        _line(Vector3(-2.414, 4.532, z), Vector3(-1.094, 5.435, z))
    put(503, -9.813, -1.913, 89)
    put(485, -9.921, -12.527, 82)
    put(905, -3.284, 2.761, 42)
    put(882, 4.604, -6.88, -13)
    put(742, 7.65, -13.842)
    put(746, -3.116, -19.417)
    put(743, -7.861, -24.272)
    put(745, 4.123, -19.273)
    put(753, -4.998, -7.581)
    for i in range(4):
        put(765, -2.674, -5.01 - i * 3.649, 91)
    bank([790, 788], 3.45, -2.404, .838, 6.542, 18)
