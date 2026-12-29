## Book 14 at the bench, in Bluebell and in the garage lounge.
## Select the initial asset on the root and press F6. Arrow keys cycle IDs.
extends Node3D

const Library := preload("res://inspection/library.gd")
const Keepsakes := preload("res://inspection/keepsakes.gd")
const Architecture := preload("res://inspection/architecture.gd")
const FIRST := 1325
const COUNT := 65
const WALL_Z := -.004
const TOP := .9633
const UPPER := 1.582
const FRAME := "1b4149"
const BRASS := "d68a43"

@export_range(1325, 1389) var selection := 1326
@export var moving := true
@export var close_up := false
@export_enum("Bluebell:1", "Orchard:4", "Long flatbed:6", "Bogger:7") var vehicle_id := 1

var db: Library
var prizes: Keepsakes
var room: Node3D
var camera: Camera3D
var sun: DirectionalLight3D
var label: Label
var model: Node3D
var vehicle: Node3D
var display: Array[Node3D] = []
var elapsed := .14
var _wide: Array
var _detail: Array
var _yaw := 0.0
var _pitch := 0.0
var _zoom := 1.0

func _ready() -> void:
    var args := OS.get_cmdline_user_args()
    if not args.is_empty() and args[0].is_valid_int():
        selection = clampi(int(args[0]), FIRST, FIRST + COUNT - 1)
    if "--still" in args:
        moving = false
    if "--detail" in args:
        close_up = true
    db = Library.new(not "--raw" in args)
    prizes = Keepsakes.new(db)
    camera = Camera3D.new()
    camera.near = .008
    camera.far = 39.0
    add_child(camera)
    camera.current = true
    if DisplayServer.get_name() != "headless":
        get_viewport().msaa_3d = Viewport.MSAA_4X
    var world := WorldEnvironment.new()
    var env := Environment.new()
    env.background_mode = Environment.BG_COLOR
    env.background_color = Color("cbe6ea")
    env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color = Color("fffbf6")
    env.ambient_light_energy = .69
    world.environment = env
    add_child(world)
    sun = DirectionalLight3D.new()
    sun.light_color = Color("ffe1bb")
    sun.light_energy = 1.13
    sun.shadow_enabled = true
    sun.directional_shadow_max_distance = 12
    sun.shadow_bias = .025
    add_child(sun)
    var fill := DirectionalLight3D.new()
    fill.light_color = Color("c3e1ff")
    fill.light_energy = .42
    add_child(fill)
    fill.position = Vector3(3.7, 1.33, 1.84)
    fill.look_at(Vector3.ZERO)
    var overlay := CanvasLayer.new()
    add_child(overlay)
    label = Label.new()
    label.position = Vector2(21, 16)
    label.add_theme_color_override("font_color", Color("fff4d5"))
    label.add_theme_color_override("font_outline_color", Color("183338"))
    label.add_theme_constant_override("outline_size", 7)
    overlay.add_child(label)
    visit(selection)


func _prop(id: int, pos: Vector3, turn := 0.0) -> Node3D:
    var prop := db.instance(id)
    if prop:
        room.add_child(prop)
        prop.position = pos
        prop.rotation.y = deg_to_rad(turn)
    return prop


func _slab(title: String, pos: Vector3, size: Vector3, color: String) -> void:
    Architecture.slab(room, title, pos, size, Color(color))


func _award(id: int, point: Vector3, turn := 0.0) -> Node3D:
    var at := Transform3D(Basis(Vector3.UP, deg_to_rad(turn)), point)
    var item := prizes.place(room, id, at)
    if item:
        display.append(item)
        if id == selection:
            model = item
    return item


func _hang(id: int, x: float, y: float) -> Node3D:
    var row: Dictionary = db.assets[id]
    var offset := float(row.anchors.Hook[1]) - (float(row.minimum[1]) + float(row.maximum[1])) * .5
    return _award(id, Vector3(x, y + offset, WALL_Z))


func _shop() -> void:
    for x in [-3, 0, 3]:
        _prop(392 if x == 0 else 393, Vector3(x, 0, -.185))
    _slab("Concrete", Vector3(0,-.11,0),Vector3(15,.22,18),"89796b")
    _slab("Backing", Vector3(0,1.892,-.042),Vector3(2.812,1.49,.075),FRAME)
    for x in [-1.408, 1.408]:
        _slab("BrassTrim",Vector3(x,1.892,-.02),Vector3(.018,1.524,.046),BRASS)
    _prop(405, Vector3(0, 0, .433))
    _prop(481, Vector3(-1.838,1.77,.016))
    _prop(407, Vector3(1.936,0,.48))
    _prop(477, Vector3(-1.41,2.196,.349))
    _prop(445, Vector3(1.352,2.695,.666))
    _prop(411, Vector3(-2.77,0,.713))
    _prop(415, Vector3(-.716,.176,.42))


func _shelf() -> void:
    _slab("UpperBoard", Vector3(0,UPPER-.017,.255), Vector3(2.42,.034,.512),"bb7146")
    _slab("Bullnose", Vector3(0,UPPER-.02,.509), Vector3(2.443,.04,.023),"f1b276")
    for x in [-1.135, -0.58, .58, 1.135]:
        _slab("Bracket",Vector3(x,UPPER-.109,.031),Vector3(.038,.17,.047),FRAME)
        _slab("Rail",Vector3(x,UPPER-.051,.21),Vector3(.036,.038,.383),FRAME)


func _prize_case() -> void:
    _shop()
    _shelf()
    if selection < 1335:
        for i in 10:
            _award(1325+i, Vector3((i%5-2)*.463, UPPER if i < 5 else TOP, .24 if i < 5 else .506))
        _hang(1352, 0, 2.232)
        _hang(1349, -.957, 2.231)
        _hang(1353, .932, 2.216)
        _wide = [Vector3(.866,1.756,3.296),Vector3(0,1.686,.355),35.83]
    elif selection < 1349:
        # Fit the long sailboat case and sextant by their individual widths.
        var centers := [-1.025, -.711, -.465, -.201, .204, .707, 1.073]
        for i in 7:
            _award(1335+i if i < 6 else 1342, Vector3(centers[i], UPPER, .247))
        for i in 6:
            _award(1343+i, Vector3((i-2.5)*.409, TOP, .447))
        _hang(1341, -.97, 2.243)
        _hang(1359, 0, 2.211)
        _hang(1353, .981, 2.246)
        _wide = [Vector3(-.685,1.883,3.445),Vector3(.023,1.693,.305),35.27]
    else:
        for i in 10:
            var upper := i in [0,1,2,7,8,9]
            var col := i if i<=2 else i-4 if i>=7 else i-3
            var x := (float(col)-2.5)*.375 if upper else (float(col)-1.5)*.556
            _award(1360+i, Vector3(x, UPPER if upper else TOP, .233 if upper else .49))
        _hang(1356, 0, 2.313)
        _wide = [Vector3(-.635,1.773,3.514),Vector3(0,1.689,.36),35.1]


func _dispatch() -> void:
    _shop()
    _hang(selection, 0, 1.884)
    var span := float(db.assets[selection].size[0])
    if span < 1.4:
        _hang(1355 if selection == 1357 else 1357, -1.036, 1.88)
        _hang(1353 if selection == 1354 else 1354, 1, 1.88)
    _award(1368, Vector3(.632, TOP, .476), -23)
    _award(1361, Vector3(-.883, TOP, .478), 19)
    _award(1338, Vector3(.108, TOP, .413))
    _prop(415, Vector3(1.01, TOP, .362))
    _wide = [Vector3(.26,1.945,3.372),Vector3(0,1.717,.12),31.7]


func _cab() -> void:
    _slab("Meadow",Vector3(0,-.184,8),Vector3(67,.36,39),"789d58")
    _prop(627,Vector3(0,0,0))
    _prop(627,Vector3(0,0,12))
    _prop(627,Vector3(0,0,24))
    _prop(485,Vector3(9.41,0,13.4), -146)
    _prop(486,Vector3(-9.81,0,18.01), 151)
    _prop(485,Vector3(-1.44,0,30.1), 181)
    for side in [-1,1]:
        _prop(880, Vector3(side*3.574,0,7.913))
        for j in 5:
            _prop(760, Vector3(side*4.39,0,j*4.0+4),90)
        for j in 4:
            _prop(775, Vector3(side*3.676,0,j*1.494+2))
    _prop(737,Vector3(7.684,0,5.34))
    _prop(732,Vector3(5.58,0,18.67))
    _prop(742,Vector3(-8.91,0,6.95))
    _prop(730,Vector3(5.852,0,23.07))
    _prop(731,Vector3(-7.74,0,26.02))
    _prop(822,Vector3(11,0,31.0),217)
    _prop(731,Vector3(4.45,0,26.02))
    _prop(731,Vector3(7.43,0,28.813))
    _prop(741,Vector3(12,0,-.216))
    vehicle = _prop(vehicle_id, Vector3.ZERO)
    for id in [
        selection if selection in [1370,1371,1372,1377,1378,1379] else 1370,
        selection if selection in [1374,1375,1376] else 1374,
        1373,
    ]:
        var item := prizes.fit_cab(vehicle, vehicle_id, id)
        if item:
            display.append(item)
            if id == selection:
                model = item
    var rise := Vector3.UP * (float(db.assets[vehicle_id].anchors.Passenger[1]) - 1.098)
    _wide = [rise + Vector3(-.127,1.521,.252),rise + Vector3(.171,1.493,.896),67.5]
    sun.shadow_enabled = false
    sun.position = Vector3(-3.71, 3.21, -2.3)
    sun.look_at(Vector3.ZERO)


func _lounge() -> void:
    _slab("Wall",Vector3(0,1.996,-.306),Vector3(31,4,.603),"2b5260")
    _slab("Skirting",Vector3(0,.232,.017),Vector3(31,.464,.041),"7c4934")
    _slab("Wainscot",Vector3(0,.47,.017),Vector3(31,.038,.063),"daa167")
    for x in [-6.2,-3.32, 3.432, 6.2]:
        _slab("Post",Vector3(x,1.992,.083),Vector3(.205,4,.196),"895441")
        _slab("PostSkirt",Vector3(x,.285,.078),Vector3(.274,.57,.236),"553b31")
        _slab("PostCap",Vector3(x,.573,.078),Vector3(.298,.066,.287),"daa167")
    for y in [.09,.386,3.02,3.19]:
        _slab("Molding",Vector3(0,y,.031),Vector3(31,.034,.048),"ba7242")
    for i in range(35):
        _slab("Floorboard",Vector3(0,-.11,-.13 + i*.271),Vector3(19,.22,.27),["9f6445","945d40","ac6d4e"][i%3])
    var row := 0 if selection in [1380,1381,1387,1388,1389] else 1
    if row == 0:
        _prop(477, Vector3(-3.024,1.753,.442))
        _prop(477, Vector3(3.162,1.872,.459))
        _prop(454, Vector3(-.123,0,.659))
        _prop(457, Vector3(.251,0,1.813))
        _award(1380, Vector3(-3.94,0,2.79) if selection == 1387 else Vector3(-1.807,0,1.373), 37)
        _award(1381, Vector3(1.501,0,.823), -28)
        _award(1389, Vector3(.241,.023,1.794))
        _award(1387, Vector3(-2.303,0,.43))
        var table := _prop(405,Vector3(3.386,0,.643))
        _award(1388, table.position + Vector3(-.12, TOP, 0))
        _hang(1359,.04,1.818)
        _hang(1349,-1.319,1.944)
        _hang(1358,1.395,1.994)
        _hang(1354,2.451,1.861)
        _wide = [Vector3(2.491,2.264,5.22), Vector3(.031,.92,1.12), 38.82]
        if selection == 1388:
            _wide = [Vector3(4.714,1.965,2.815),Vector3(3.299,1.401,.723),31.2]
        if selection == 1387:
            _wide = [Vector3(-1.346,1.534,2.62),Vector3(-2.247,.699,.521),35]
    else:
        _prop(477,Vector3(-3.288,1.603,.42))
        _prop(445,Vector3(-2.103,3.097,1.337))
        _prop(445,Vector3(2.113,3.097,1.337))
        _award(1382,Vector3(-2.567,0,.636))
        _award(1383,Vector3(-1.196,0,.582))
        _award(1385,Vector3(.041,0,.592))
        _award(1384,Vector3(1.258,0,.613))
        _award(1386,Vector3(2.604,0,1.476))
        _hang(1355,-2.402,2.116)
        _hang(1356,0,2.581)
        _hang(1349, 1.493, 2.322)
        _wide = [Vector3(2.403,2.109,5.901),Vector3(.411,1.209,.686),41.35]


func visit(id: int) -> void:
    if room:
        room.free()
    display.clear()
    _reset_look()
    room = Node3D.new()
    add_child(room)
    selection = clampi(id, FIRST, FIRST + COUNT - 1)
    sun.shadow_enabled = true
    sun.position = Vector3(-3.13, 4.5, 3.84)
    sun.look_at(Vector3.ZERO)
    var row: Dictionary = db.assets[selection]
    match str(row.family):
        "wall": _dispatch()
        "dashboard": _cab()
        "lounge": _lounge()
        _: _prize_case()
    if not model:
        push_error("Unable to place prize %04d" % selection)
        return
    var target := model.global_transform * ((Library.vector(row.minimum) + Library.vector(row.maximum)) * .5)
    var size := Library.vector(row.size)
    var dir := Vector3(.35, .26, 1).normalized()
    if row.family == "dashboard":
        dir = Vector3(-.135,.269,-1).normalized()
        if row.display == "mirror":
            dir.y = -.28
    elif row.display == "wall":
        dir = Vector3(.09, .071, 1).normalized()
    elif id == 1387:
        dir = Vector3(-.359, .441,1).normalized()
    elif id in [1364,1386]:
        dir = Vector3(.501, .726,1).normalized()
    elif id == 1389:
        dir = Vector3(.21, .18,1).normalized()
    _detail = [target + dir * (maxf(size.y, size.x * .668) + .37 * size.z) * 1.96, target, 35]
    _set_view()
    show_time(elapsed)


func _reset_look() -> void:
    _zoom = 1.0
    _yaw = 0.0
    _pitch = 0.0


func _set_view() -> void:
    var shot := _detail if close_up else _wide
    var sight: Vector3 = shot[0] - shot[1]
    sight = sight.rotated(Vector3.UP, _yaw)
    sight = sight.rotated(sight.cross(Vector3.UP).normalized(), _pitch)
    camera.position = shot[1] + sight
    camera.look_at(shot[1])
    camera.fov = shot[2] * _zoom
    label.text = "%04d   %s      /      ← →  Select       Tab  %s       Space  %s" % [
        selection, str(db.assets[selection].name).capitalize(),
        "Room" if close_up else "Detail", "Pause" if moving else "Play"
    ]


func show_time(t: float) -> void:
    elapsed = t
    for item in display:
        prizes.animate(item, elapsed, .39 * sin(elapsed * 2.2))


func _process(delta: float) -> void:
    if moving:
        show_time(elapsed + delta)


func _unhandled_key_input(event: InputEvent) -> void:
    if not event is InputEventKey or not event.pressed or event.echo:
        return
    match event.keycode:
        KEY_LEFT: visit(FIRST + posmod(selection - FIRST - 1, COUNT))
        KEY_RIGHT: visit(FIRST + posmod(selection - FIRST + 1, COUNT))
        KEY_TAB:
            close_up = not close_up
            _reset_look()
        KEY_R: _reset_look()
        KEY_SPACE: moving = not moving
        _: return
    _set_view()


func _unhandled_input(event: InputEvent) -> void:
    if event is InputEventMouseMotion and event.button_mask & MOUSE_BUTTON_MASK_LEFT:
        # Keep the eye inside the cab, or in front of the backing wall.
        if selection in range(1370, 1380):
            return
        var limit := .536 if close_up else .238
        _yaw = clampf(_yaw - event.relative.x * .0042, -limit, limit)
        _pitch = clampf(_pitch + event.relative.y * .0037, -.111, .516 if close_up else .225)
    elif event is InputEventMouseButton and event.pressed:
        match event.button_index:
            MOUSE_BUTTON_WHEEL_UP: _zoom = maxf(_zoom * .88, .33)
            MOUSE_BUTTON_WHEEL_DOWN: _zoom = minf(_zoom / .88, 1.3)
            MOUSE_BUTTON_RIGHT: _reset_look()
            _: return
    else:
        return
    _set_view()
