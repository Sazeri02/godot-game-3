## Run this scene to inspect the 55 landmarks at world scale. Drop-off items
## sit in their actual mounts and the vehicle path uses the site's own lane.
extends "res://inspection/diorama.gd"

const Cab := preload("res://inspection/cab.gd")
const Sites := preload("res://inspection/landmarks.gd")
const Residents := preload("res://inspection/people.gd")
const Traffic := preload("res://inspection/traffic.gd")
const FIRST := 1270
const COUNT := 55
const PERIOD := 13.0
const DISTRICTS := {
    "buttercup": ["729542", "b9bb62"],
    "pinewood": ["376840", "84934e"],
    "clementine": ["d69964", "ffdd96"],
    "frostpeak": ["a8c6e0", "fffdf9"],
    "dustbowl": ["ad5831", "f7b760"],
    "riverton": ["716f77", "ac8f80"],
    "rocket_ridge": ["6c8e66", "b5aa64"]
}

# Camera, focal point and vertical field of view. Tab returns to a wide frame.
const CAMERAS := {
    1270: [Vector3(-14.9, 7.69, 32.16), Vector3(-.27, 6.86, .13), 38.9],
    1271: [Vector3(.18, 2.26, 5.94), Vector3(0, 2.01, -.96), 34.4],
    1272: [Vector3(6.31, 4.36, 18.62), Vector3(.61, 3.69, 1.14), 34.8],
    1273: [Vector3(-8.25, 5.36, 26.8), Vector3(.11, 7.04, .62), 35.44],
    1274: [Vector3(-12.21, 8.13, 28.63), Vector3(0, 7.84, 1), 38.68],
    1275: [Vector3(-3.1, 3.81, 17.76), Vector3(.1, 3.6, 1.6), 32.2],
    1276: [Vector3(8.2, 5.8, 26.8), Vector3(0, 7.1, .1), 38.4],
    1277: [Vector3(8.23, 4.21, 18.26), Vector3(.38, 5.31, .09), 41.3],
    1278: [Vector3(7.4, 5.89, 14.51), Vector3(.11, 2.53, 1.31), 34.6],
    1280: [Vector3(8.3, 5.58, 27.65), Vector3(.67, 7.95, .21), 40.3],
    1281: [Vector3(-7.3, 5.4, 30.11), Vector3(.23, 8.36, -.2), 40.4],
    1282: [Vector3(5.94, 4.62, 20.86), Vector3(.51, 4.19, .24), 33.73],
    1283: [Vector3(7.51, 8.65, 16.74), Vector3(0, 2.19, 0), 34.9],
    1284: [Vector3(-1.47, 3.71, 14.23), Vector3(.12, 2.812, 1.61), 32.3],
    1285: [Vector3(-16.62, 6.12, 16.73), Vector3(-.15, 3.74, 3.91), 30.28],
    1286: [Vector3(11.61, 6.31, 35.91), Vector3(.12, 8.26, .41), 37.29],
    1287: [Vector3(-13.3, 6.6, 34.97), Vector3(.13, 9.86, .09), 37.82],
    1288: [Vector3(-5.07, 3.62, 15.22), Vector3(-.31, 2.67, .56), 28.57],
    1289: [Vector3(10.3, 4.8, 22.43), Vector3(-.27, 5.1, .32), 35.9],
    1290: [Vector3(-10.25, 7.36, 21.59), Vector3(-.17, 5.02, .4), 37.1],
    1291: [Vector3(4.42, 3.44, 19.62), Vector3(.16, 3.84, 1.2), 35.94],
    1292: [Vector3(8.33, 5.68, 23.11), Vector3(.07, 6.02, .63), 36.67],
    1293: [Vector3(-9.14, 5.31, 23.44), Vector3(.22, 5.75, .56), 35.8],
    1294: [Vector3(9.31, 5.6, 31.84), Vector3(.1, 8.66, .48), 37.17],
    1295: [Vector3(-11.66, 5.24, 24.76), Vector3(-.34, 4.97, 3), 35.3],
    1296: [Vector3(-37.61, 16.36, 5.21), Vector3(0, 6.73, -.82), 33.6],
    1298: [Vector3(5.61, 3.21, 19.22), Vector3(.21, 4.96, .37), 40.9],
    1299: [Vector3(7.33, 3.61, 19.62), Vector3(.89, 2.54, .58), 30.31],
    1300: [Vector3(-11.37, 5.69, 15.7), Vector3(.08, 2.41, .22), 32.61],
    1301: [Vector3(9.6, 5.26, 20.71), Vector3(.13, 3.25, .48), 34],
    1302: [Vector3(11.1, 5.67, 18.21), Vector3(-.31, 4.65, 1.65), 35.4],
    1303: [Vector3(-9.11, 6.11, 30.41), Vector3(.19, 8.17, .66), 36.35],
    1304: [Vector3(-9.41, 7.21, 28.27), Vector3(.1, 7.16, .62), 35.24],
    1305: [Vector3(-6.41, 4.82, 16.33), Vector3(.18, 3.14, .41), 32.37],
    1306: [Vector3(3.14, 5.89, 24.75), Vector3(.14, 4.95, .41), 39.24],
    1307: [Vector3(-6.28, 3.83, 20.32), Vector3(.26, 4.47, .48), 35.91],
    1308: [Vector3(10.9, 8.11, 17.2), Vector3(-.03, 2.29, .19), 34.1],
    1309: [Vector3(14.36, 6.83, 36.89), Vector3(.27, 9.64, .18), 35.4],
    1310: [Vector3(6.82, 7.94, 34.46), Vector3(.22, 6.46, 3.43), 35.7],
    1311: [Vector3(-7.81, 4.96, 26.42), Vector3(.14, 5.01, 1.39), 35.73],
    1312: [Vector3(6.8, 6.76, 29.13), Vector3(.42, 4.51, 2.41), 35.6],
    1313: [Vector3(-11.47, 5.89, 28.62), Vector3(.06, 6.12, 3.42), 38.15],
    1314: [Vector3(9.84, 8.33, 30.73), Vector3(.06, 6.99, 2.61), 35.6],
    1315: [Vector3(7.61, 4.31, 24.91), Vector3(.66, 3.95, 1.62), 33.89],
    1316: [Vector3(23.41, 12.33, 58.47), Vector3(.28, 17.34, .24), 39.72],
    1317: [Vector3(-15.12, 12.16, 43.61), Vector3(.28, 12.1, .24), 42.19],
    1318: [Vector3(10.11, 5.12, 25.81), Vector3(-.11, 5.46, 1.87), 36.8],
    1319: [Vector3(11.41, 6.31, 21.81), Vector3(.12, 3.01, 1.12), 33.36],
    1320: [Vector3(8.26, 7.52, 22.17), Vector3(.12, 3.26, 1.12), 31.9],
    1321: [Vector3(-9.48, 7.46, 21.14), Vector3(.12, 3.14, 1.24), 34.71],
    1322: [Vector3(12.41, 4.35, 24.84), Vector3(.66, 4.92, .11), 34.9],
    1323: [Vector3(-29.74, 7.84, 21.76), Vector3(.66, 7.36, .11), 34.02],
    1324: [Vector3(-14.91, 9.12, 33.68), Vector3(.21, 8.11, 2.1), 36.58]
}

@export_range(1270, 1324) var landmark := 1298
@export var moving := true

var places: Sites
var residents: Residents
var traffic: Traffic
var model: Node3D
var item: Node3D
var vehicle: Node3D
var driver: Cab
var detail := false
var row: Dictionary
var cast: Array[Node3D] = []
var camera: Camera3D
var label: Label
var wide := false
var elapsed := 0.0
var _args: PackedStringArray

func _ready() -> void:
    _args = OS.get_cmdline_user_args()
    if _args.size() and _args[0].is_valid_int():
        landmark = clampi(_args[0].to_int(), FIRST, FIRST + COUNT - 1)
    if "--pose" in _args:
        pose = clampf(_args[_args.find("--pose") + 1].to_float(), 0, 1)
    if "--still" in _args:
        moving = false
    library = Library.new("--raw" not in _args)
    places = Sites.new(library)
    residents = Residents.new(library)
    traffic = Traffic.new(library)
    kit = Street.new(library)
    routes = places.routes
    forest = Nature.new(library)
    visit(landmark)

func visit(id: int) -> void:
    for child in get_children():
        child.free()
    planting.clear()
    cast.clear()
    model = null
    item = null
    vehicle = null
    driver = null
    detail = false
    camera = null
    label = null
    landmark = wrapi(id, FIRST, FIRST + COUNT)
    rng.seed = 151720 + landmark
    night = at_night or "--night" in _args or landmark in [1284, 1306, 1313, 1320]
    wide = "--wide" in _args
    elapsed = PERIOD * pose
    ground = -.004
    model = places.site(landmark)
    add_child(model)
    row = places.record(model)
    if row.has("receive"):
        var cargo := int(row.receive.default)
        if cargo >= 1200:
            item = places.receive(model, cargo, traffic.spawn(cargo))
        else:
            item = places.receive(model)
    if row.has("rail_stop") and landmark != 1308:
        for side in ["In", "Out"]:
            var last := model
            for i in 4:
                var track := routes.segment(690)
                add_child(track)
                routes.snap(last, track, side, "Out" if side == "In" else "In")
                last = track
    if row.has("landmark_lane"):
        _lane()
    elif row.has("jump_course"):
        vehicle = places.arrival(model, 210, true)
    if vehicle and landmark != 1291:
        driver = Cab.new(residents)
        driver.board(vehicle, 1)
    _district()
    _populate()
    _advance()
    detail = item != null and "--detail" in _args
    _frame()
    illuminate("Gull" if landmark in [1286, 1291] else "Landmark", ground, _args)
    camera = get_viewport().get_camera_3d()
    if "--still" not in _args:
        var ui := CanvasLayer.new()
        add_child(ui)
        label = Label.new()
        ui.add_child(label)
        label.position = Vector2(16, 12)
        label.add_theme_color_override("font_outline_color", Color("251d33cd"))
        label.add_theme_constant_override("outline_size", 5)
        _caption()

func _frame() -> void:
    var low := Library.vector(row.minimum)
    var high := Library.vector(row.maximum)
    if item and landmark in [1277, 1308]:
        high.y = maxf(high.y, float(library.assets[int(row.receive.default)].maximum[1]) + 1)
    var centre := (low + high) * .5
    var span := maxf(5.0, (high - low).length())
    var margin := 1.34 if wide else maxf(1.0, 1.397 * (high.y - low.y) / span)
    var lens: Array = [centre + Vector3(.574, .386, 1.18) * span * margin, centre, 34.4]
    if not wide:
        lens = CAMERAS.get(landmark, lens)
    if detail:
        var payload: Dictionary = library.assets[int(row.receive.default)]
        var target := _target()
        var range_m := maxf(2.66, Library.vector(payload.size).length() * 1.24)
        var direction := Vector3(.51, .264, .91)
        if landmark in [1272, 1273, 1286, 1289, 1310]:
            direction = Vector3(-.49, .34, -.89)
        elif landmark in [1280, 1295, 1304, 1311, 1314, 1317]:
            direction = Vector3(.33, .296, 1)
        elif landmark in [1294, 1301, 1303]:
            direction = Vector3(-.19, .16, .91)
        elif landmark == 1315:
            direction = Vector3(-1, .34, .1)
        elif landmark == 1321:
            direction = Vector3(.61, 1.79, 1.14)
        lens = [target + direction * range_m, target, 39.2]
    var colors: Array = DISTRICTS[row.family]
    if landmark in [1286, 1291]:
        colors = ["1a6980", "47c5c0"]
    if landmark == 1320:
        colors = ["6c7185", "999ba1"]
    frame = lens + colors

func _target() -> Vector3:
    var payload: Dictionary = library.assets[int(row.receive.default)]
    return item.to_global((Library.vector(payload.minimum) + Library.vector(payload.maximum)) * .5)

func _caption() -> void:
    label.text = "%04d   %s   /   %s\n←   →    Browse       Space   %s       Tab   Reframe       Drag   Orbit       Wheel   Zoom" % [
        landmark, str(row.family).capitalize(), str(row.name).capitalize(), "Pause" if moving else "Play"]
    if item:
        label.text += "       F   %s" % ("Return" if detail else "Delivery")

func _input(event: InputEvent) -> void:
    if not camera or not label:
        return
    if event is InputEventKey and event.pressed and not event.echo:
        match event.keycode:
            KEY_LEFT, KEY_RIGHT:
                visit(landmark + (1 if event.keycode == KEY_RIGHT else -1))
            KEY_SPACE:
                moving = not moving
                _caption()
            KEY_TAB, KEY_F:
                if event.keycode == KEY_F:
                    if not item:
                        return
                    detail = not detail
                else:
                    wide = not wide
                    detail = false
                _frame()
                _caption()
                camera.position = frame[0]
                camera.look_at(frame[1])
                camera.fov = frame[2]
    if event is InputEventMouseMotion and event.button_mask & MOUSE_BUTTON_MASK_LEFT:
        var home: Vector3 = frame[1]
        var swing := camera.position - home
        swing = swing.rotated(Vector3.UP, -.006 * event.relative.x)
        var elevation := asin(clampf(swing.normalized().y, -1, 1))
        var pitch := clampf(elevation + .006 * event.relative.y, -.32, 1.46)
        var axis := swing.cross(Vector3.UP).normalized()
        camera.position = home + swing.rotated(axis, pitch - elevation)
        camera.look_at(home)
    if event is InputEventMouseButton and event.pressed:
        if event.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN]:
            var home: Vector3 = frame[1]
            var direction := camera.position - home
            var rate := .9 if event.button_index == MOUSE_BUTTON_WHEEL_UP else 1.111
            camera.position = home + direction.normalized() * clampf(direction.length() * rate, 1, 92)

func _process(delta: float) -> void:
    if moving:
        elapsed += delta
        _advance()

func _advance() -> void:
    # Face the cake topper towards the guests at the default shutter time.
    places.animate(model, elapsed - PERIOD * .57 if landmark == 1271 else elapsed)
    if detail and camera:
        var target := _target()
        camera.position += target - frame[1]
        frame[1] = target
    if driver:
        driver.steer(.033 * sin(.73 * elapsed))
    for i in cast.size():
        residents.gesture(cast[i], elapsed * .291 + i * .173)
    var t := fposmod(elapsed, PERIOD)
    if row.has("landmark_lane"):
        _cross(t)
    if row.has("jump_course"):
        _jump(t)
    if row.has("launch_stack"):
        places.liftoff(model, maxf(0.0, t - 7.9))
    if item and item.has_meta("fleet_id"):
        traffic.drive(item, 0.0, 0.0, elapsed)
        if landmark in [1285, 1295]:
            traffic.doors(item, smoothstep(-.3, .2, cos(.631 * elapsed)))

func _lane() -> void:
    if landmark == 1291:
        vehicle = traffic.spawn(1196)
        model.add_child(vehicle)
        _rider(vehicle, "Ride")
        _wake()
        return
    vehicle = places.arrival(model)
    var width: float = row.passages.Entry.width - .21
    var tint := Color("786f6e")
    if landmark == 1298:
        tint = Color("b2c3d4")
    elif landmark == 1307:
        tint = Color("ae6740")
    elif landmark < 1283:
        tint = Color("c59660")
    Architecture.slab(self, "Lane", Vector3(0, -.084, 0), Vector3(width, .168, 117), tint)
    for side in [-1.0, 1.0]:
        var pos := Vector3(side * (.5 * width - .23), .001, 0)
        Architecture.slab(self, "Edge", pos, Vector3(.097, .002, 117), Color("ffe1a5"))

func _roll(travel: float) -> void:
    var pickup: Dictionary = library.assets[1]
    var degrees := rad_to_deg(travel / float(pickup.wheel_radius))
    for key in pickup.motion:
        if key.begins_with("Wheel"):
            Motion.pose(vehicle, pickup, key, degrees)

func _cross(t: float) -> void:
    var z := (t - PERIOD * .57) * 7.3 + (6.42 if landmark == 1311 else 2.87)
    var from := places.lane_pose(model, 0, true)
    var to := places.lane_pose(model, 1, true)
    var phase := inverse_lerp(from.origin.z, to.origin.z, z)
    vehicle.transform = places.lane_pose(model, phase, true)
    vehicle.position.z = z
    if landmark == 1291:
        vehicle.position.y = ground
        traffic.drive(vehicle, z, 0, elapsed)
    else:
        _roll(z)
        places.gate(model, 1.0 - smoothstep(8, 17, absf(z)))

# Sample both axles on the actual jump surface. Continue along the lip
# tangent and switch to a ballistic arc as the truck leaves the track.
func _jump(t: float) -> void:
    var course: String = row.jump_course
    var length := Routes.length(row.courses[course])
    var start := 3.31153
    var run := length - start
    var time := clampf(t - 4.52, 0.0, 4.18)
    var s := start + run * pow(time / 4.18, 2)
    var rear := routes.sample(model, course, s - 1.256)
    var front := routes.sample(model, course, s + 1.304)
    var lip := routes.sample(model, course, length)
    front.origin += maxf(0.0, s + 1.304 - length) * lip.basis.z
    var up := (rear.basis.y + front.basis.y).normalized()
    var nose := front.origin - rear.origin
    vehicle.transform = Transform3D(Basis.looking_at(-nose.normalized(), up),
        rear.origin.lerp(front.origin, 1.256 / 2.56) + up * Sites.FLOOR_GAP)
    var air := maxf(0.0, t - 8.7)
    var speed := 2.0 * run / 4.18
    if air > 0:
        vehicle.position += lip.basis.z * speed * air
        vehicle.position.y = maxf(.003, vehicle.position.y - 4.905 * air * air)
        vehicle.basis = lip.basis.slerp(Basis(Vector3.UP, PI), smoothstep(0, 1.08, air))
    _roll(s + speed * air)
    Motion.pose(model, row, "Signal", 91.0 * smoothstep(3.4, 4.49, t))

func _actor(id: int, x: float, z: float, face: float, y := -.004, gear := []) -> void:
    var actor := residents.person(id)
    add_child(actor)
    actor.position = Vector3(x, y, z)
    actor.rotation_degrees.y = face
    for gear_id in gear:
        residents.dress(actor, gear_id)
    cast.append(actor)

func _light(x: float, y: float, z: float, hex: String, radius: float, power: float, cast_shadow := false) -> void:
    var point := OmniLight3D.new()
    point.position = Vector3(x, y, z)
    point.omni_range = radius
    point.light_color = Color(hex)
    point.light_energy = power
    point.shadow_enabled = shadows and cast_shadow
    add_child(point)

func _district() -> void:
    # Set back scenery and keep the centre of the approach clear. The
    # engine uses the same metre scale for passengers, plants and buildings.
    var district: String = row.family
    for side in [-1.0, 1.0]:
        match district:
            "buttercup":
                bank([746, 750, 731], side * 20, -34, 15.77, 8, 13)
                bank([741, 747, 737], side * 17, -11, 6, 6, 6)
                bank([766, 765, 776, 777, 779], side * 10.31, 3, 1.94, 7, 12)
                put(820, side * 16, -37.26)
            "pinewood":
                bank([730, 731, 732, 736, 742, 745], side * 19, -24, 15, 9, 16)
                bank([731, 736, 742, 745], side * 14.6, -8, 3.21, 5.8, 8)
                if landmark != 1285:
                    bank([768, 762, 763, 782, 803, 835], side * 10.7, 1.64, 1.8, 7, 8)
                put(822, side * 19, -42)
            "clementine":
                if landmark in [1286, 1291]:
                    put(828, side * 24, -25)
                    put(961, side * 11.27, -9.46)
                else:
                    bank([748, 750, 749, 751], side * 15.2, -7, 5.62, 9.3, 7)
                    bank([769, 767, 796, 844], side * 10.81, 1.9, 1.24, 5.34, 6)
                    put(568 if side < 0 else 572, side * 18.12, -26.7, -side * 21)
            "frostpeak":
                bank([733, 734, 755], side * 18, -26, 12, 6, 12)
                if landmark != 1296 or side > 0:
                    bank([733, 734], side * 14.1, -5.1, 2.83, 7.2, 6)
                if landmark != 1296:
                    bank([773, 853, 848], side * 11.17, 2.41, 1.36, 5.31, 6)
                put(831, side * 27.3, -40.2, side * 18, -5.79)
                put(734, side * 6.83, -33.28, side * 31)
                put(733, side * 11.91, -31.81, -side * 12)
            "dustbowl":
                put(826, side * 18.6, -29.43, 24 + side * 15)
                put(827, side * 11.6, -12.16, side * 56)
                bank([840, 843, 844, 846], side * 11.57, -1.03, 1.71, 7.76, 12)
                bank([842, 844, 846], side * 9.5, 6, 1.0, 3.4, 7)
            "riverton":
                if landmark != 1313 or side < 0:
                    put(559 if side > 0 else 564, side * 18.94, -31.61, -side * 5)
                put(562 if side < 0 else 558, side * 25.73, -10.27, -side * 39)
                put(881, side * 12.16, 5.94, -side * 26)
                put(926, side * 12.19, 4.18)
                put(753, side * 14.22, -.161)
            "rocket_ridge":
                if landmark == 1320:
                    bank([802, 804, 810, 817], side * 23, -25, 18, 7.6, 13)
                else:
                    bank([731, 735, 750, 746], side * 23.24, -35.41, 12, 6.32, 16)
                    if landmark != 1323 or side < 0:
                        put(585 if side < 0 else 551, side * 25, -17.61, -side * 16)
                    put(1001, side * 14.45, 2.45, side * 46.3)
                    put(1000, side * 14.45, -5.13, -11)
    if district == "riverton":
        put(561, 2.84 if landmark != 1311 else -12.89, -53.1, 4.4)

func _populate() -> void:
    match landmark:
        1270:
            put(1159, -7.68, 10.57, -124)
            put(1009, -2.53, 8.71, 21)
            put(1009, 2.53, 8.71, -21)
            _actor(1075, -.68, 7.68, 23, .579, [1132])
            _actor(1076, .69, 7.65, -21, .579)
            _actor(1078, 3.81, 12.17, -149, ground, [1135])
        1271:
            _actor(1075, -1.37, -.41, 22, .427, [1132])
            _actor(1076, 1.33, -.37, -27, .427)
            put(1270, -25.95, -26.5, 14)
            put(747, 3.81, -16.42, 29)
            put(765, -.86, -6.57)
            put(765, 1.34, -6.73)
            put(747, -7.64, -7.85, 34)
            put(747, 7.13, -8.6, -29)
            _light(0, 3.81, .69, "ffe0b3", 8.61, .749)
            _light(.4, 2.61, 3.01, "fff2eb", 6.83, .872, true)
        1272:
            put(1161, 6.35, 4.07, -31)
            put(1022, -6.61, 1.59, 36)
            _actor(1085, -1.61, 6.14, 24)
        1273:
            put(944, -6.77, 1.69, 37)
            put(959, 4.72, 3.28)
            bank([793], -7.96, -13.24, 4, 5, 15)
            _actor(1085, 1.27, 4.16, -34)
        1274:
            put(937, 8.16, 3.81, -17)
            put(1014, -6.21, 4.45, 36)
            put(936, -9.18, 3.56, 24)
            put(1271, 9.3, -14.16, -13)
            _actor(1110, -3.67, 5.38, 19)
            _actor(1111, .71, 5.76, -4)
            _actor(1113, 3.42, 5.37, -22, ground, [1126])
        1275:
            for side in [-1.0, 1.0]:
                bank([776, 777, 775, 782], side * 5.3, 5.75, 1.91, .83, 19)
                bank([760], side * 7.6, -10.7, 3, 2, 9)
            put(1273, 9, -28, -24)
        1276:
            put(1270, -11, -24)
            _actor(1084, 4.1, 4.63, -19)
            _actor(1089, -4.9, 4.07, 39, ground, [1133])
        1277:
            _rider(item, "Ride")
            _actor(1071, -2.12, 2.59, 41, .498)
            _actor(1069, .83, 4.19, -19, .498)
            put(1273, -13.82, -17.84, 28)
        1278:
            _actor(1101, 3.82, 1.22, -36)
            put(538, -1.34, -18, 9)
            bank([768, 763, 782], -3.64, 1.24, .81, 5.71, 11)
        1279:
            var water := Architecture.slab(self, "Basin", Vector3(0, .329, 22),
                Vector3(14.1, .681, 48), Color("46948d"))
            var glints := ShaderMaterial.new()
            glints.shader = Meadow
            glints.set_shader_parameter("lo", Color("26868d"))
            glints.set_shader_parameter("high", Color("6bb2ad"))
            glints.set_shader_parameter("wet", true)
            water.material_override = glints
            for side in [-1, 1]:
                Architecture.slab(self, "Bank", Vector3(7.26 * side, .427, 24.01),
                    Vector3(.58, .854, 44.03), Color("a29982"))
                bank([794, 795], 7.82 * side, 8.51, .22, 5, 5)
            _actor(1093, 7.26, 4.08, -36, .854, [1117])
            put(540, -1.49, -13.27)
        1280:
            _actor(1101, -.65, 2.45, 19, 5.667)
            _actor(1065, 1.34, 5.72, 32, ground, [1115])
            bank([768, 762, 795, 835], -5.73, .28, 1.61, 3.1, 9)
        1281:
            put(988, -6.83, 6.22, 37)
            put(1032, -4.61, 4.13, 21)
            bank([783, 768, 782, 775], 6.7, 6.54, 2.75, 2.81, 17)
        1282:
            put(988, 6.44, 4.61, -23)
            put(1021, -6.57, 5.13, 37)
            put(575, 13.16, -20.57, -9)
        1283:
            _actor(1096, 3.41, 6.17, -28)
            put(938, -5.83, 5.68)
        1284:
            _actor(1112, -2.03, .53, 16, .588, [1124])
            _actor(1111, 2.01, .63, -24, .588)
            _light(-2, 3.11, 2.69, "ffaf85", 6.8, 2.12)
            _light(2, 3.11, 2.43, "ffe2a7", 7.5, 2.09)
            _light(.16, 4.97, -.1, "ffc888", 8.12, 1.41)
        1285:
            _actor(1089, -5.62, 2.92, 22, 1.048, [1141])
            _actor(1088, 1.81, 2.94, 18, 1.048, [1142])
            _actor(1072, -4.25, 3.22, -27, 1.048)
            put(575, 1.31, -25.65, 7)
            _overhead()
            _rider(item, "Aisle")
            bank([732, 746, 742], 23.25, .14, 11.1, 2.34, 13)
            bank([768, 762, 782], 19.11, 9.37, 9.72, 1.34, 12)
        1286:
            _islet(0, 0, 12.37, ground)
            put(1061, 4.65, 4.09, 32)
            put(768, -6.17, -.31)
            put(748, -8.71, 1.86)
            put(740, 6.39, -4.67)
            put(1195, 17.38, -5.7, -37, -.87)
            put(1199, -16.23, -20.34, 19, -.87)
            put(961, 15.24, 9.92, 0, -.87)
            _actor(1095, 2.35, 5.82, -39)
            put(967, 6, 1, -43)
            ground = -.87
        1287:
            _actor(1087, -4.31, 2.67, 36)
            put(926, 4.95, 2.08)
            put(739, -8.36, -.28)
        1288:
            _actor(1082, -4.43, 2.32, 43, ground, [1121])
            put(909, 5.92, .17, -18)
            put(1287, 16.02, -15.4, -16)
            put(750, 3.67, -6.65)
            put(1060, .55, 4.74, -36)
        1289:
            _actor(1095, -2.52, 6.12, 31, ground, [1120])
            _actor(1096, 2.09, 6.54, -33)
            put(967, 6.77, 4.89, -14)
            put(1286, 7.47, -22.63)
        1290:
            _actor(1095, 3.23, 4.28, -27, ground, [1120])
            put(964, -4.27, 5.13, 32)
            put(548, 4.97, -23.45)
            put(886, -7.18, -3.41, 58)
        1291:
            put(1199, -12.95, -18.23, 24)
            put(1195, 4.55, -14.66, -31)
            _islet(-20.17, -38.43, 8.89, .81)
            put(1286, -20.17, -38.43, 9, .81)
        1292:
            put(1293, 9.37, -18.75, -39)
            put(1054, -4.26, 3.93, 34)
            bank([796, 767, 844], 7.27, 4, 1.61, .75, 5)
        1293:
            _actor(1081, 2.23, 5.53, -22)
            _actor(1065, -2.17, 6.14, 54, ground, [1115])
            put(909, -6.19, 1.93, 28)
            put(1164, 7.62, 3.54, -24)
        1294:
            _actor(1114, -1.12, 3.53, 27, .396, [1125])
            put(974, 6.65, 4.28, -19)
        1295:
            for position in ["Uphill_R", "Valley_L", "Valley_R"]:
                _rider(item, position)
            _actor(1099, -4.62, 5.75, 68, 1.084, [1143])
            _actor(1100, 4.74, 4.11, -40, 1.084)
            _light(-3.23, 4.7, 8.18, "fff0ce", 7.72, .78)
            for side in [-1.0, 1.0]:
                var cable := Vector3(side * 2.783, 6.133, 39.944)
                Architecture.slab(self, "Wire", cable, Vector3(.065, .065, 64.94), Color("352c38"))
            put(970, 7.57, 6.93, -25)
            put(576, -11.47, -16.73)
        1296:
            put(971, -5.81, -13.64, 180)
            put(831, 42.31, -3.43, 78, -8.36)
            put(581, 15.8, 12.74, -41)
        1297:
            put(575, 4.57, -17.16, 19)
            _actor(1099, -3.74, 3.55, 31)
        1298:
            put(866, -5.71, 5.23, 14)
            put(974, 6.17, 5.77, -39)
            put(581, 11.22, -14.9, -18)
            bank([849, 848], -10.29, 5.21, 1.1, 3.14, 4)
            put(1042, 3.83, 6.11, -22)
            put(1042, 4.53, 6.44, -17)
        1299:
            _actor(1096, -2.33, 1.22, 41, ground, [1129])
            put(974, 3.45, .67, -24)
            put(975, 1.46, 3.45, -22)
            put(1042, -5.75, 3.76, 38)
        1300:
            _actor(1100, -2.81, 3.6, 21, .712, [1145])
            _actor(1091, .18, 4.71, -41, .712)
            put(1160, 11.7, 5.73, -52)
            put(581, 4.76, -18.19, 29)
        1301:
            put(1042, 1.57, 8.14, 15)
            put(974, -4.28, 6.32, 42)
            put(975, 4.73, 6.51, -28)
        1302:
            _actor(1102, -2.83, 5.61, -21, ground, [1123])
            put(1191, -7.77, 1.35, 141)
            put(990, 6.55, .91, -78)
        1303:
            _actor(1103, -3.41, 4.29, 36, ground, [1117])
            put(991, 2.84, 5.62, -39)
            put(999, 6.55, -2.26, -33)
        1304:
            put(1191, -5, 7.14, 78)
            put(845, 3.53, 6.91)
        1305:
            _actor(1102, 2.49, 6.79, -39)
            put(1027, -4.37, 4.27, 35)
        1306:
            for parked in [[1152,-5.27,9.37,162],[1157,5.47,9.54,-161],[1150,-9.19,12.54,153],[1151,9.26,12.91,-153]]:
                var car := traffic.spawn(parked[0])
                add_child(car)
                car.position = Vector3(parked[1], ground, parked[2])
                car.rotation_degrees.y = parked[3]
                traffic.lights(car)
            _actor(1072, -2.43, 3.53, 39)
            _actor(1073, 1.63, 4.18, -27)
            _light(0, 9.12, 4.58, "ffc378", 13.2, 2.21)
            _light(-1.27, 3.11, 2.58, "ff9966", 8.77, 1.29)
        1307:
            put(996, 3.16, 6.71, -23)
            put(865, -4.33, 6.52, 12)
            put(825, 1.23, -30, 2)
        1308:
            traffic.operate(item, "TrolleyPole", -16)
            _actor(1103, 6.28, 5.34, -31)
            put(991, -5.83, 6.29, 33)
            put(1303, -6.22, -17.51, 9)
        1309:
            _actor(1088, 1.28, 4.1, -11, ground, [1142])
            put(905, -6.81, .84, 43)
            put(903, 7.42, 2.33, -62)
        1310:
            _actor(1089, -2.78, 9.63, 42)
            _actor(1088, 3.1, 9.65, -51, ground, [1142])
            put(1154, 7.22, 11.17, -104)
            put(913, -6.39, 8.92, 27)
        1311:
            put(904, -6.37, 6.83, 29)
            _actor(1067, -3.27, 3.22, 32, 6.832)
            _actor(1072, -5.56, 4.11, 23)
            put(882, 6.67, 8.17, -91)
        1312:
            var spectators := [1065, 1079, 1091, 1069, 1081, 1083, 1088, 1113]
            for j in spectators.size():
                var key := ("StandL" if j < 4 else "StandR") + str(j % 4)
                var feet := Library.vector(row.anchors[key])
                _actor(spectators[j], feet.x, feet.z, -feet.x * 2.9, feet.y)
            _actor(1109, 1.35, 6.64, -41, ground, [1136])
            _actor(1089, -1.46, 6.34, 23, ground, [1134])
            put(1153, 4.42, 9.53, -76)
            put(1014, -9.79, 5.69, 32)
        1313:
            _actor(1078, -.61, 8.05, 26, ground, [1135])
            _actor(1082, .97, 8.23, -29, ground, [1121])
            put(1152, -7.02, 10.78, -112)
            put(906, 7.04, 6.38, -29)
            put(910, -4.39, 6.62, 21)
            for side in [-1.0, 1.0]:
                _light(side * 3.91, 3.51, 6.27, "ffa05c", 6.48, 1.31)
                _light(side * 8.41, 4.19, .08, "ffaa84", 7.63, 1.14)
            _light(0, 8.1, 10.57, "ffe68a", 10.32, 1.61)
            _light(-2.41, 3.81, 10.18, "ffda83", 8.63, 1.01)
        1314:
            _actor(1107, 3.28, 8.24, 36)
            put(901, -8.27, 7.24, 17)
        1315:
            put(934, 8.56, 8.04, -16)
            put(770, -5.97, 7.75)
            _actor(1077, 5.96, 7.52, -41, ground, [1132])
        1316:
            put(1154, -4.97, 8.34, 103)
            put(902, 9.4, 7.67)
        1317:
            put(1002, -5.18, 11.69, 0)
            put(1187, 7.73, 7.61, -31)
            _actor(1105, -3.54, 11.01, 32, ground, [1131])
            _actor(1106, -1.27, 11.19, -23)
        1318:
            _actor(1106, 2.31, 7.45, -32)
            _actor(1105, -3.24, 8.63, 26)
            put(1005, 8.29, 4.35, -51)
            put(1317, 7.27, -31.88, 19)
        1319:
            put(1006, 7.98, 5.9, -23)
            _actor(1105, 3.21, 8.05, -16, ground, [1131])
        1320:
            _actor(1106, -.48, 4.98, 25, .198)
            _stars()
            _light(4.1, 3.2, 4.8, "9fc9ff", 8.8, .96)
            _light(-2.6, 4.34, 2.38, "ffc66f", 9.84, .68)
        1321:
            _actor(1107, .19, 9.38, 32)
            put(1004, -7.91, 6.89)
            _light(0, 6.9, .35, "7dfcff", 9.41, 1.68)
        1322:
            put(1007, -6.18, 6.22)
            _actor(1106, 1.87, 7.91, -37)
            put(1324, 4.88, -26.63, 18)
        1323:
            _actor(1104, 1.89, 8.43, -32)
            put(1187, -4.13, 5.82, 27)
            put(995, -8.91, .72, 76)
        1324:
            _actor(1107, -3.67, 8.98, 26)
            put(1006, 7.64, 8.68, -37)

func backdrop(_view: String, env: Environment, _mat: ShaderMaterial,
        sun: DirectionalLight3D, bounce: DirectionalLight3D) -> void:
    _skyline(env)
    if landmark == 1320:
        env.background_color = Color("121532")
        env.fog_density = .004
        env.fog_light_color = Color("35385b")
        env.ambient_light_color = Color("b7b8eb")
        env.ambient_light_energy = .36
        sun.light_color = Color("ffe1c7")
        sun.light_energy = .36
        bounce.light_energy = .131
    elif night:
        env.background_color = Color("795583" if landmark == 1306 else "384871")
        env.fog_light_color = Color("945f73" if landmark == 1306 else "414277")
        env.fog_density = .0065
        env.ambient_light_color = Color("d6c1ef")
        env.ambient_light_energy = .316
        sun.light_energy = .109
        bounce.light_energy = .05
    else:
        env.background_color = Color("8ac7e9")
        env.fog_density = .0039
        if row.family == "dustbowl":
            env.background_color = Color("f2baa1")
            env.fog_light_color = Color("faca9f")
            sun.light_color = Color("ffce89")
        elif row.family == "frostpeak":
            env.fog_light_color = Color("c1e4fe")
            bounce.light_color = Color("c6daff")
        if landmark in [1271, 1295, 1300, 1302, 1312, 1318]:
            sun.position = Vector3(6.81, 8.68, 5.38)
            sun.look_at(Vector3.ZERO)

# The orbit camera can turn all the way around. These two inexpensive
# silhouettes meet the ground beyond the props and wrap without a seam.
func _skyline(env: Environment) -> void:
    var horizon := "ffebcc"
    var top := "548ad5"
    var ridge := "779856"
    var height := 13.8
    var roughness := .07
    match str(row.family):
        "pinewood":
            ridge = "386c54"
            height = 26.3
            roughness = .167
        "clementine":
            ridge = "42899a"
            height = 6.3 if landmark in [1286, 1291] else 11.7
            horizon = "fcf8dc"
            top = "408cc8"
        "frostpeak":
            ridge = "9fb5d0"
            height = 27.4
            roughness = .219
            top = "3369ae"
            horizon = "f0fdff"
        "dustbowl":
            ridge = "a4523a"
            roughness = .127
            top = "889bc2"
            horizon = "ffd099"
        "riverton":
            ridge = "5d747b"
            height = 14.4
        "rocket_ridge":
            ridge = "72826b"
            height = 15.24
    if night:
        top = "161633"
        horizon = "835b93"
        ridge = "261d43"
        if landmark == 1306:
            top = "452757"
            horizon = "ffae73"
            ridge = "592943"
        elif landmark == 1320:
            top = "05061b"
            horizon = "26213f"
            ridge = "646176"
            height = 13.5
            roughness = .199
    var atmosphere := ProceduralSkyMaterial.new()
    atmosphere.sky_top_color = Color(top)
    atmosphere.sky_horizon_color = Color(horizon)
    atmosphere.sky_curve = .271
    atmosphere.ground_horizon_color = Color(horizon)
    atmosphere.ground_bottom_color = Color(ridge)
    atmosphere.sun_angle_max = .65
    var sky := Sky.new()
    sky.sky_material = atmosphere
    sky.radiance_size = Sky.RADIANCE_SIZE_32
    env.background_mode = Environment.BG_SKY
    env.sky = sky
    env.fog_sky_affect = .14
    var mesh := SurfaceTool.new()
    mesh.begin(Mesh.PRIMITIVE_TRIANGLES)
    for k in 2:
        var line := PackedVector3Array()
        var radius := 93.5 - 34.1 * k
        if row.family == "frostpeak":
            radius = 111.0 - 22.7 * k
        var base := Color(ridge).lerp(Color(top), .27 if k == 0 else .04)
        for i in 120:
            var a := TAU * i / 120.0
            var d := 4.13 * k + float(landmark) * .157
            var w := .67 + .21 * sin(5.0 * a + d) + .11 * sin(13.0 * a + d * .8)
            var peak := height * (w + roughness * sin(37.0 * a - d)) * (1.33 - .69 * k)
            var r := radius + 3.1 * sin(6.0 * a - d)
            line.append(Vector3(r * sin(a), peak, r * cos(a)))
        for i in line.size():
            var a := line[i]
            var b := line[(i + 1) % line.size()]
            var c := Vector3(a.x * .738, -1, a.z * .738)
            var d := Vector3(b.x * .738, -1, b.z * .738)
            var highlight := .13 + .061 * sin(.47 * i)
            var color := base.lightened(highlight)
            for point in [a, b, c, b, d, c]:
                mesh.set_color(color if point.y > 0 else base.darkened(.196))
                mesh.add_vertex(point)
    var tint := StandardMaterial3D.new()
    tint.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
    tint.vertex_color_use_as_albedo = true
    tint.vertex_color_is_srgb = true
    tint.cull_mode = BaseMaterial3D.CULL_DISABLED
    var hills := MeshInstance3D.new()
    hills.mesh = mesh.commit()
    hills.material_override = tint
    hills.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    add_child(hills)

func _islet(x: float, z: float, radius: float, level: float) -> void:
    var isle := MeshInstance3D.new()
    var shelf := CylinderMesh.new()
    shelf.radial_segments = 15
    shelf.top_radius = radius
    shelf.bottom_radius = radius + 2.27
    shelf.height = 2.73
    var sand := ShaderMaterial.new()
    sand.shader = Meadow
    sand.set_shader_parameter("lo", Color("ad8051"))
    sand.set_shader_parameter("high", Color("f9d490"))
    isle.mesh = shelf
    isle.material_override = sand
    isle.position = Vector3(x, level - shelf.height * .5, z)
    add_child(isle)
    for j in 13:
        var angle := TAU * j / 13
        put(803 if j % 3 == 0 else 804,
            x + radius * cos(angle), z + radius * sin(angle), j * 37.4, level - 1.31)

func _overhead() -> void:
    var contact := (item.find_child("Mount_Wire", true, false) as Node3D).global_position
    var conductor := Vector3(0, contact.y + .014, contact.z)
    var iron := Color("424142")
    Architecture.slab(self, "TrolleyWire", conductor, Vector3(105, .028, .028), iron)
    for x in [-44, -22, -10, 12, 34]:
        var root := Vector3(x, 0, conductor.z - 2.52)
        Architecture.slab(self, "Pole", root + Vector3.UP * 3.4, Vector3(.195, 6.8, .195), Color("605146"))
        Architecture.slab(self, "Stay", root + Vector3(0, conductor.y + .42, 1.38), Vector3(.117, .13, 3.24), iron)
        Architecture.slab(self, "Insulator", Vector3(x, conductor.y + .21, conductor.z), Vector3(.087, .42, .087), iron)
        Architecture.slab(self, "Footing", root + Vector3.UP * .371, Vector3(.383, .742, .383), Color("77716d"))

func _rider(carrier: Node3D, station: String) -> void:
    var passenger := traffic.ride(carrier, station)
    if passenger:
        cast.append(passenger)

func _stars() -> void:
    var stars := SurfaceTool.new()
    stars.begin(Mesh.PRIMITIVE_TRIANGLES)
    for j in 954:
        var yaw := rng.randf_range(0, TAU)
        var pitch := rng.randf_range(.03, 1.36)
        var axis := Vector3(cos(yaw), 0, -sin(yaw))
        var normal := Vector3(sin(yaw) * cos(pitch), sin(pitch), cos(yaw) * cos(pitch))
        var center := normal * 97
        var radius := .051 + .196 * pow(rng.randf(), 7)
        var vertical := normal.cross(axis) * radius
        var horizontal := axis * radius
        var color := Color("ffd4a1") if j % 6 == 0 else Color("c6dbff")
        for v in [vertical, horizontal, -vertical, -horizontal, vertical, -vertical]:
            stars.set_color(color)
            stars.add_vertex(center + v)
    var material := StandardMaterial3D.new()
    material.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
    material.vertex_color_use_as_albedo = true
    material.vertex_color_is_srgb = true
    material.cull_mode = BaseMaterial3D.CULL_DISABLED
    var field := MeshInstance3D.new()
    field.mesh = stars.commit()
    field.material_override = material
    field.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    add_child(field)

func _wake() -> void:
    var foam := Traffic.socket(vehicle, "Wake")
    for side in [-1.0, 1.0]:
        for i in 12:
            var t := float(i) / 11
            var x: float = side * (1.036 + pow(t, 1.32) * 1.11)
            var p := Vector3(x, .012, 2.37 - t * 4.69)
            var strip := Architecture.slab(foam, "Foam", p, Vector3(.126 - t * .095, .018, .461), Color("d4ffff"))
            strip.rotation.y = -side * (.105 + .214 * t)
