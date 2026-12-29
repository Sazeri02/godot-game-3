## F6 inspection at a real loading bay. The vehicle, cargo and mechanics in
## this loop are the same assets and mounts used by gameplay.
extends "res://inspection/diorama.gd"

const Bays := preload("res://inspection/logistics.gd")
const Cab := preload("res://inspection/cab.gd")
const Residents := preload("res://inspection/people.gd")
const PERIOD := 13.0
const EXTRA := {1488:20,1490:11}
# Eye, target and shutter phase for each yard. Tab shows the wider approach.
const FRAMES := [
    [Vector3(8.52,4.22,7.06),Vector3(-.03,1.84,.91),.113],
    [Vector3(-6.17,3.51,9.13),Vector3(.03,2.02,1.13),.029],
    [Vector3(7.62,4.01,5.89),Vector3(.04,1.76,1.03),.087],
    [Vector3(-6.95,3.64,6.31),Vector3(.03,1.43,.84),.029],
    [Vector3(7.71,4.36,6.24),Vector3(.03,1.71,.57),.078],
    [Vector3(-8.18,4.17,4.74),Vector3(.0,1.33,1.57),.098],
    [Vector3(7.26,3.94,6.67),Vector3(.14,1.61,1.56),.045],
    [Vector3(12.53,5.57,9.32),Vector3(.04,3.28,1.25),.114],
    [Vector3(-9.44,4.71,5.19),Vector3(.03,1.47,.52),.5],
    [Vector3(-10.42,5.24,9.27),Vector3(-.79,3.17,1.13),.064],
    [Vector3(8.64,5.96,14.11),Vector3(.08,2.86,1.98),.06],
    [Vector3(-7.27,5.76,14.92),Vector3(.06,3.41,.86),.084],
    [Vector3(7.73,4.21,6.83),Vector3(.17,1.61,1.29),.048],
    [Vector3(-9.88,5.31,7.17),Vector3(.07,.97,-.21),.35],
    [Vector3(-9.32,3.97,5.67),Vector3(-.13,1.04,2.44),.469],
    [Vector3(8.71,4.63,6.74),Vector3(.0,1.35,-.16),.46],
    [Vector3(-9.67,4.41,7.61),Vector3(.25,1.83,.11),.236],
    [Vector3(-4.13,2.82,6.41),Vector3(.84,1.09,.51),.24],
    [Vector3(-4.87,3.54,9.31),Vector3(1.23,1.83,.07),.39],
    [Vector3(-4.42,3.74,10.48),Vector3(1.25,2.16,.23),.391],
    [Vector3(-6.41,3.91,10.92),Vector3(-.47,2.29,.42),.407],
]

@export_range(1480,1500) var station_id := 1480
@export var moving := true
@export var specialized := true
var bays: Bays
var residents: Residents
var camera: Camera3D
var label: Label
var model: Node3D
var item: Node3D
var vehicle: Node3D
var driver: Cab
var row: Dictionary
var vehicle_id: int
var elapsed: float
var home_phase: float
var wide := false
var detail := false
var cast: Array[Node3D] = []
var fish: Array[Node3D] = []
var jets: Array[MeshInstance3D] = []
var _args: PackedStringArray

func _ready() -> void:
    _args = OS.get_cmdline_user_args()
    if _args.size() and _args[0].is_valid_int():
        station_id = clampi(int(_args[0]),Bays.FIRST,Bays.LAST)
    library = Library.new("--raw" not in _args)
    kit = Street.new(library)
    routes = Routes.new(library)
    forest = Nature.new(library)
    bays = Bays.new(library)
    residents = Residents.new(library)
    at_night = at_night or "--night" in _args
    specialized = specialized and "--pickup" not in _args
    moving = moving and "--still" not in _args
    visit(station_id)

func visit(id: int) -> void:
    for child in get_children():
        child.free()
    planting.clear()
    cast.clear()
    fish.clear()
    jets.clear()
    item = null
    camera = null
    label = null
    station_id = wrapi(id,Bays.FIRST,Bays.LAST+1)
    ground = -.007
    rng.seed = 99274 + station_id
    wide = "--wide" in _args
    detail = "--detail" in _args
    night = at_night
    model = bays.station(station_id)
    add_child(model)
    row = bays.record(model)
    vehicle_id = int(row.dock.vehicle)
    if specialized:
        vehicle_id = EXTRA.get(station_id,vehicle_id)
    if row.has("example_load"):
        item = bays.stock(model)
        if station_id == 1482:
            for slot in range(1,4):
                fish.append(bays.wildlife.stock(item,slot))
    vehicle = bays.stand(model,vehicle_id)
    driver = Cab.new(residents)
    driver.board(vehicle,vehicle_id)
    if night:
        Street.headlights(vehicle)
    if station_id == 1496:
        _wash()
    if station_id == 1493:
        var crate := library.instance(273)
        if not bays.loader.mount(vehicle,1,crate,library.assets[273]):
            crate.free()
    _yard()
    _crew()
    home_phase = FRAMES[station_id-Bays.FIRST][2]
    if "--pose" in _args:
        home_phase = clampf(_args[_args.find("--pose")+1].to_float(),0,1)
    elapsed = PERIOD * home_phase
    _advance()
    _frame()
    illuminate("Collection",ground,_args)
    camera = get_viewport().get_camera_3d()
    if "--still" not in _args:
        var ui := CanvasLayer.new()
        add_child(ui)
        label = Label.new()
        ui.add_child(label)
        label.position = Vector2(16,12)
        label.add_theme_color_override("font_outline_color",Color("211c2bcb"))
        label.add_theme_constant_override("outline_size",5)
        _caption()

func _frame() -> void:
    var shot: Array = FRAMES[station_id-Bays.FIRST]
    var eye: Vector3 = shot[0]
    var aim: Vector3 = shot[1]
    if wide:
        aim = (aim + vehicle.global_position + Vector3.UP) * .5
        eye = aim + (eye-shot[1]).normalized() * (17.4 if vehicle_id!=1 else 13.51)
    elif detail and item:
        aim = _target()
        var size := Library.vector(library.assets[int(row.example_load)].size).length()
        eye = aim + Vector3(.62,.346,.78) * maxf(2.61,1.52*size)
    var tint := ["6c964d","bfc869"]
    if station_id == 1491:
        tint = ["bdcbe6","eff7ff"]
    elif station_id in [1494,1495,1498]:
        tint = ["b36b45","f3b35e"]
    elif station_id in [1482,1486,1487,1488,1489,1490,1492,1496,1497,1499]:
        tint = ["797370","bbb19b"]
    frame = [eye,aim,36. if wide else 32.4] + tint

func _target() -> Vector3:
    var data: Dictionary = library.assets[int(row.example_load)]
    return item.to_global((Library.vector(data.minimum) + Library.vector(data.maximum))*.5)

func _caption() -> void:
    label.text = "%04d   %s   /   %s\n←   →   Browse      Space   %s      Tab   Reframe      Drag   Orbit      Wheel   Zoom      N   %s" % [
        station_id,str(row.name).capitalize(),row.station,"Pause" if moving else "Play","Day" if night else "Night"]
    if item:
        label.text += "      F   %s" % ("Return" if detail else "Follow cargo")
    if EXTRA.has(station_id):
        label.text += "      T   %s" % ("Pickup" if specialized else "Specialist truck")

func _input(event: InputEvent) -> void:
    if not label or not camera:
        return
    if event is InputEventKey and event.pressed and not event.echo:
        match event.keycode:
            KEY_LEFT,KEY_RIGHT:
                visit(station_id + (1 if event.keycode==KEY_RIGHT else -1))
            KEY_SPACE:
                moving = not moving
                _caption()
            KEY_N:
                at_night = not at_night
                visit(station_id)
            KEY_T:
                if EXTRA.has(station_id):
                    specialized = not specialized
                    visit(station_id)
            KEY_F,KEY_TAB:
                if event.keycode==KEY_F:
                    if not item:
                        return
                    detail = not detail
                    wide = false
                else:
                    wide = not wide
                    detail = false
                _frame()
                _caption()
                camera.position = frame[0]
                camera.look_at(frame[1])
                camera.fov = frame[2]
    if event is InputEventMouseMotion and event.button_mask & MOUSE_BUTTON_MASK_LEFT:
        var center: Vector3 = frame[1]
        var boom := (camera.position-center).rotated(Vector3.UP,-.006*event.relative.x)
        var angle := asin(clampf(boom.normalized().y,-1.,1.))
        var pitch := clampf(angle+.006*event.relative.y,-.127,1.483)
        camera.position = center + boom.rotated(boom.cross(Vector3.UP).normalized(),pitch-angle)
        camera.look_at(center)
    if event is InputEventMouseButton and event.pressed and event.button_index in [MOUSE_BUTTON_WHEEL_UP,MOUSE_BUTTON_WHEEL_DOWN]:
        var center: Vector3 = frame[1]
        var boom := camera.position-center
        var scale_by := .9 if event.button_index==MOUSE_BUTTON_WHEEL_UP else 1.111
        camera.position = center + boom.normalized() * clampf(boom.length()*scale_by,.84,52.)

func _process(delta: float) -> void:
    if moving:
        elapsed += delta
        _advance()

func _advance() -> void:
    var t := fposmod(elapsed/PERIOD,1.)
    var phase := .5-.5*cos(TAU*t)
    if item:
        # Present the load on its moving machinery, then cycle the truck.
        # On the last dais the newlyweds see the cake arrive first.
        var sample := fposmod(t+.68,1.) if station_id==1500 else t
        var slide := clampf(inverse_lerp(.385,.642,sample),0,1)-clampf(inverse_lerp(.728,1.,sample),0,1)
        bays.handoff(model,vehicle,slide)
        if sample<.385:
            bays.operate(model,.5-.5*cos(TAU*sample/.385))
        if station_id==1481:
            bays.wildlife.sleep_cycle(item,elapsed*.311)
        for i in fish.size():
            bays.wildlife.tank_pose(fish[i],sin(elapsed*1.4+i)*6.,elapsed*1.38+i*.17)
    elif station_id in [1493,1494,1495]:
        bays.recover(model,vehicle,phase)
    else:
        bays.operate(model,phase)
    driver.steer(.041*sin(.763*elapsed))
    for i in cast.size():
        residents.gesture(cast[i],elapsed*.276+i*.173)
    for i in jets.size():
        var body := jets[i]
        body.scale.y = .841+.136*sin(elapsed*14.1+float(i))
        body.position = body.basis.y*.5*(body.mesh as CylinderMesh).height
    if detail and item and camera:
        var aim := _target()
        camera.position += aim-frame[1]
        frame[1] = aim

# Each nozzle belongs to the moving wash bar. Stream geometry is disposable
# and confined to this visual inspector. Physics and particles are optional.
func _wash() -> void:
    var film := StandardMaterial3D.new()
    film.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
    film.cull_mode = BaseMaterial3D.CULL_DISABLED
    film.albedo_color = Color("bfeeff74")
    film.emission_enabled = true
    film.emission = Color("31526c")
    for jet: Dictionary in row.dock.jets:
        var mount := Bays.marker(model,jet.slot)
        var axis := Library.vector(jet.axis).normalized()
        var cone := CylinderMesh.new()
        cone.top_radius = .116
        cone.bottom_radius = .009
        cone.height = 1.26 if absf(axis.x)>.75 else 1.64
        cone.radial_segments = 7
        var body := MeshInstance3D.new()
        body.mesh = cone
        body.material_override = film
        body.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
        mount.add_child(body)
        body.basis = Basis(Quaternion(Vector3.UP,axis))
        body.position = axis*.5*cone.height
        jets.append(body)

func _actor(id: int,x: float,z: float,yaw: float,gear := 0) -> void:
    var actor := residents.person(id)
    add_child(actor)
    actor.position = Vector3(x,.0,z)
    actor.rotation_degrees.y = yaw
    if gear:
        residents.dress(actor,gear)
    cast.append(actor)

func _yard() -> void:
    var pine := station_id in [1481,1485,1493]
    var snow := station_id==1491
    var red := station_id in [1494,1495,1498]
    var town := station_id in [1486,1487,1488,1489,1490,1492,1496,1497,1499]
    var palms := station_id in [1482,1489,1490]
    for side in [-1.,1.]:
        if town:
            put(564 if side<0 else 561,side*29.11,1.09,-side*81)
            put(553 if side>0 else 554,side*34.49,-17.07,-side*46)
            put(562,side*42.19,16.93,-side*56)
            put(753,side*15.79,1.44,-side*44)
            put(753,side*17.86,7.24,-side*11)
        elif not red:
            put(822 if pine else 820,side*22.45,-1.2,90)
            put(831,side*42.42,-10.37,83,-8.82)
        if red:
            put(826,side*20.51,-20.88,side*42)
            put(827,side*11.51,-6.18,side*73)
            bank([840,843,844,846],side*9.27,-2.18,1.78,6.22,17)
        elif snow:
            put(831,side*24.6,-34.51,side*24,-5.11)
            bank([733,734,755],side*10.31,-9.91,4.1,11.3,14)
            bank([848,849,853],side*9.34,-5.18,1.09,3.91,12)
        elif town:
            put(559 if side<0 else 561,side*28.61,-32.41,side*8)
            put(890,side*9.11,-4.31,side*8)
            if palms:
                put(748,side*7.89,-7.53,side*6)
            else:
                bank([750,751,745],side*11.21,-8.92,2.71,6.38,4)
        else:
            var trees := [731,736,742] if pine else ([748,749,751] if palms else [741,746,747,750])
            bank(trees,side*11.16,-9.62,4.72,7.04,12)
            bank([766,765,777,763,779],side*6.59,-1.67,1.13,2.23,11)
            put(822 if pine else 820,side*16.31,-30.17)
    if town or red:
        # Flush collection markings stop before the parked wheels.
        var width := 2.59 if vehicle_id==1 else 3.16
        var x := vehicle.global_position.x
        var z := float(row.anchors.Approach[2])
        for side in [-1.,1.]:
            for i in range(3):
                var mark := Vector3(x+side*width*.5,-.002,z+2.48+.84*i)
                Architecture.slab(self,"Guide",mark,Vector3(.076,.008,.57),Color("ffe8b8"))
    match station_id:
        1480:
            put(517,-6.92,-9.48,33)
            put(934,-3.84,-.73,33)
            put(926,2.85,-1.04,-17)
            put(880,-3.36,-2.06)
            put(926,-2.84,1.07,31)
        1481:
            put(575,6.37,-12.49,-21)
            put(988,3.26,-1.37,-27)
            put(989,5.44,-1.6,-34)
            put(980,-3.41,-6.31,39)
            put(987,-3.84,-2.67,28)
        1482:
            put(523,-6.89,-10.63,31)
            put(967,-3.22,-1.66,30)
            put(938,-2.64,-.42,-34)
            put(963,4.33,-2.84,-17)
            put(1060,2.91,-.37,-56)
        1483:
            put(536,6.49,-14.24,-16)
            put(932,4.81,-2.52,-29)
            put(956,-2.74,-2.71,34)
            put(946,2.97,-.86,11)
        1484:
            put(546,-7.83,-15.03,27)
            put(946,-3.73,-1.1,28)
            put(1022,-4.35,-3.1,47)
            put(951,3.84,-4.51,-32)
            put(912,2.76,-2.96,13)
        1485:
            put(538,8.37,-19.14,-21)
            put(277,4.32,-2.46,-17)
            put(277,6.07,-2.91,-17)
            put(864,6.31,3.96,-32)
        1486:
            put(547,-10.24,-17.66,31)
            put(913,-2.81,.72,33)
            put(914,-4.06,-1.67,32)
            put(881,3.24,-1.42,-22)
        1487:
            put(562,-9.39,-12.58,18)
            put(553,9.44,-16.64,-17)
            put(881,-3.66,-.31,31)
            put(926,-4.72,.08,3)
        1488:
            put(545,10.88,-19.34,-26)
            put(273,4.08,-6.23,-13)
            put(273,5.51,-5.92,-13)
            put(891,3.08,-6.36,20)
            put(873,3.41,-4.55,-32)
        1489:
            put(548,9.79,-19.23,-24)
            put(567,-8.52,-15.67,26)
            put(967,4.31,-.69,-18)
            put(938,3.83,1.07,21)
            put(886,-5.88,-2.37)
        1490:
            put(552,-10.84,-19.57,11)
            put(548,10.33,-22.11,-21)
            put(886,6.71,-2.61,7)
            put(960,-6.13,1.43,-27)
            put(967,-7.32,-2.27,27)
        1491:
            put(576,6.03,-18.04,-15)
            put(970,5.52,1.47,-49)
            put(975,3.91,2.21,-16)
            put(974,-5.48,.8,32)
        1492:
            put(587,-7.93,-16.81,23)
            put(1000,5.36,-3.94,-21)
            put(1005,-4.88,-3.12,32)
            put(1002,-3.27,1.25,13)
        1493:
            put(543,-7.55,-19.22,28)
            put(871,-5.23,-5.44,17)
            put(946,-4.51,-.29,87)
            put(951,-6.08,-2.74,12)
        1494:
            put(994,5.59,-10.66,39)
            put(991,4.56,-1.41,-25)
            put(865,3.81,2.68,-31)
        1495:
            put(534,-7.84,-10.65,28)
            put(994,-12.79,-1.57,37)
            put(990,-3.87,-2.64,38)
            put(996,-3.47,.41,37)
        1496:
            put(532,7.56,-15.69,-23)
            put(874,5.37,3.74,-26)
            put(894,3.86,2.76,-71)
            put(881,-3.88,-3.71)
        1497:
            put(531,3.83,-10.41,-5)
            put(917,-2.81,-3.94,26)
            put(918,6.73,-2.81,-45)
            put(875,4.98,-3.14,-22)
        1498:
            put(521,5.31,-14.72,-21)
            put(874,-3.16,-2.79,31)
            put(990,4.82,-5.96,-18)
            put(880,-5.18,-3.21)
        1499:
            put(534,4.51,-13.84,-26)
            put(881,-3.06,-1.45,9)
            put(913,-3.37,.05,15)
            put(875,5.37,-2.04,-9)
        1500:
            put(1270,9.48,-21.18,-17)
            put(747,3.82,-4.41,54)
            put(747,-4.03,-5.63,-36)
            put(1009,-3.32,-.66,19)
            put(1009,3.32,-.66,-19)
            put(934,5.61,-1.64,-31)

func _crew() -> void:
    match station_id:
        1480: _actor(1079,2.13,1.01,-27)
        1481: _actor(1099,-2.02,.96,19)
        1482: _actor(1107,2.21,.49,-11)
        1483: _actor(1087,-2.04,.31,-8)
        1484: _actor(1085,1.92,.75,-8)
        1485: _actor(1101,-2.31,-.84,27)
        1486: _actor(1088,2.23,1.41,-31)
        1487: _actor(1083,2.06,1.65,-22)
        1488: _actor(1093,-2.16,-1.37,38,1117)
        1489: _actor(1095,-2.99,2.11,-12)
        1490: _actor(1093,3.24,2.18,-29,1117)
        1491: _actor(1100,-3.29,2.22,17)
        1492: _actor(1105,2.79,.95,-26)
        1493: _actor(1089,2.44,2.37,-32,1141)
        1494: _actor(1103,-2.07,1.21,42,1117)
        1495: _actor(1068,2.28,-2.32,-39)
        1496: _actor(1072,-2.92,-1.96,36)
        1497: _actor(1066,-1.77,.43,25)
        1498: _actor(1073,1.52,2.04,-21)
        1499: _actor(1068,-1.32,1.81,28)
        1500:
            _actor(1075,-2.87,.48,21,1132)
            _actor(1076,-2.09,1.07,-3)
            _actor(1078,3.53,1.73,-102,1135)

func backdrop(_view: String,env: Environment,_mat: ShaderMaterial,
        sun: DirectionalLight3D,bounce: DirectionalLight3D) -> void:
    var left := (frame[0] as Vector3).x < 0
    sun.position = Vector3(-4.62 if left else 5.27,7.34,5.14)
    sun.look_at(Vector3.ZERO)
    if night:
        env.background_color = Color("324363")
        env.ambient_light_color = Color("bbc5fe")
        env.ambient_light_energy = .319
        for side in [-1.,1.]:
            var spot := OmniLight3D.new()
            spot.position = Vector3(2.91*side,3.64,2.6 if side<0 else 1.81)
            spot.light_color = Color("ffc988" if side<0 else "fff1b6")
            spot.light_energy = 1.74
            spot.omni_range = 10.7
            spot.shadow_enabled = shadows
            add_child(spot)
    elif station_id==1491:
        bounce.light_color = Color("c5dcff")
        env.fog_light_color = Color("cbeaff")
    elif station_id in [1494,1495,1498]:
        sun.light_color = Color("ffdfa7")
        env.background_color = Color("8dd0df")
        env.fog_light_color = Color("ffcfaa")
