## Choose a still in the inspector, then F6. All subjects use the same GLBs as
## the catalogue. The flat ground, sky, water and lights are inspection aids.
extends Node3D

const Library := preload("res://inspection/library.gd")
const Nature := preload("res://inspection/nature.gd")
const Architecture := preload("res://inspection/architecture.gd")
const Meadow := preload("res://inspection/meadow.gdshader")

@export_enum("Orchard", "Garden", "Granite", "Canyon", "Shelf", "Cave", "Reeds", "Snow", "Basalt", "Underwater")
var view := "Orchard"
@export_range(0.0, 1.0, 0.01) var travel := .53
@export var wind := Vector2(.62,.17)
@export var shadows := true
# Camera position, subject, FOV, ground level, low and high ground colours.
const SHOTS := {
    "Orchard": [Vector3(6.47,3.79,9.34),Vector3(.41,1.59,0),31.2,-.079,"5c893a","b0bd54"],
    "Garden": [Vector3(4.812,3.189,12.631),Vector3(.161,1.729,.637),31.87,-.016,"589142","b9bf62"],
    "Granite": [Vector3(-7.931,4.237,16.514),Vector3(-.186,3.856,0),37.4,-.082,"73823b","a2b159"],
    "Canyon": [Vector3(7.173,3.478,13.921),Vector3(-.267,2.957,.637),35.4,-.09,"b86c3e","ffcc71"],
    "Shelf": [Vector3(14.339,7.089,16.922),Vector3(.356,4.452,1.18),29.51,-1.3,"37656c","659993"],
    "Cave": [Vector3(3.689,3.314,15.177),Vector3(-.115,1.815,.426),31.93,0.0,"7a7254","a2916a"],
    "Reeds": [Vector3(5.363,2.712,4.636),Vector3(.472,.286,.381),32.5,0.0,"246963","6cb5a6"],
    "Snow": [Vector3(10.814,4.78,12.879),Vector3(-.524,2.116,.079),28.64,-.057,"a6cce2","eef6fa"],
    "Basalt": [Vector3(-10.718,6.856,12.612),Vector3(-.145,2.138,.238),32.1,0.0,"487649","97ad4f"],
    "Underwater": [Vector3(3.627,1.194,4.767),Vector3(.162,1.123,.117),31.6,0.0,"306872","86b4a3"]
}

var library: Library
var kit: Nature
var chosen: Array
var random := RandomNumberGenerator.new()

func place(id: int, p: Vector3, yaw := 0.0) -> Node3D:
    var prop := kit.plant(id)
    add_child(prop)
    prop.transform = Transform3D(Basis(Vector3.UP,deg_to_rad(yaw)),p)
    return prop

func grow(id: int, x: float, z: float, yaw := 0.0) -> Node3D:
    return place(id,Vector3(x,chosen[3],z),yaw)

func along(id: int, x: float, z: float, yaw: float, count: int) -> Node3D:
    var first := grow(id,x,z,yaw)
    var prev := first
    for i in range(1,count):
        var prop := grow(id,0,0)
        if not kit.join(prev,prop):
            push_error("Unmatched edge %d" % id)
        prev = prop
    return first

func group(id: int, transforms: Array) -> void:
    var batch := kit.batch(id,transforms,false,true,id*777)
    if batch:
        add_child(batch)
        Nature.wind(batch,wind,id*.37)

func scatter(id: int, count: int, x: float, z: float, w: float, d: float, level = null, low := .75, high := 1.139) -> void:
    var plants := []
    var floor_y := float(chosen[3]) if level == null else float(level)
    for i in count:
        var a := random.randf()*TAU
        var r := sqrt(random.randf())
        var u := Vector3(x+r*w*cos(a),floor_y,z+r*d*sin(a))
        var basis := Basis(Vector3.UP,random.randf()*TAU).scaled(Vector3.ONE*random.randf_range(low,high))
        plants.append(Transform3D(basis,u))
    group(id,plants)

func span(road: Node3D, id: int, n := 1) -> void:
    for side in ["In","Out"]:
        var last := road
        for i in n:
            var next := kit.routes.segment(id)
            road.get_parent().add_child(next)
            if not kit.routes.snap(last,next,side,"Out" if side=="In" else "In"):
                push_error("Road approach %s" % road.name)
            last=next

func trek(id: int, cargo: int, lane := 0.0, yaw := 0.0) -> Node3D:
    var road := kit.routes.segment(id)
    add_child(road)
    road.rotation_degrees.y=yaw
    span(road,id,2)
    kit.routes.pickup(road,"Main",10.0-travel*7.91,cargo,lane,true)
    return road

func grove() -> void:
    trek(626,210,-.647)
    for side: float in [-1.0,1.0]:
        var x := side*5.796
        for j in 5:
            var z := (4.03 if side>0 else 1.82)-j*6.057
            if side>0 and j==0:
                continue
            grow([737,738,740,739,747][j],x,z,j*61.2+side*15)
            grow([740,737,739,738,747][j],x*2.169,z-1.84,-64.0+j*87)
        scatter(790,114,side*5.6,-2.713,2.293,12.1)
        scatter(775,15,side*4.478,-1.761,.913,8.1)
        scatter(788,11,side*5.472,-2.781,1.291,8.639)
        along(791,side*3.704,-10.0,-90,7)
        scatter(746,5,side*11.743,-21.671,6.736,6.542)
    grow(831,-4.97,-56.39,-17.0)
    grow(742,9.81,-9.91,94.0)
    scatter(777,8,4.873,5.136,.961,1.094)
    scatter(782,6,-4.129,3.326,.679,1.693)
    grow(776,4.816,3.61,-43.0)
    grow(776,4.219,4.112,-34.0)

func ceremony() -> void:
    grow(771,0,-.961)
    var truck := kit.routes.loads.loaded(1,210)
    add_child(truck)
    truck.rotation.y = PI
    truck.position = Vector3(0,float(chosen[3])+.0021,travel*5.0-.291)
    along(799,0,6.04,0.0,9)
    for side: float in [-1.0,1.0]:
        along(760,side*3.783,4.619,90,6)
        along(765,side*2.971,4.287,90,5)
        grow(770,side*4.983,-.821)
        grow(747,side*7.321,-3.451,side*29)
        grow(750,side*5.891,-9.326)
        scatter(775,8,side*2.311,1.147,.634,4.616)
        scatter(779,8,side*2.582,-.727,.481,5.416)
        scatter(790,64,side*2.467,2.31,1.016,8.016)
        scatter(747,3,side*12.9,-17.5,9,4)
    grow(776,-2.78,3.929)
    grow(776,-2.417,3.328,16.0)
    grow(742,5.316,-12.953,47)
    grow(753,-4.26,-16.46,-11)
    grow(831,-10.467,-52.149,34)


func stone_pass(id: int) -> void:
    var entrance := place(id,Vector3.ZERO)
    var road := kit.seat_road(entrance,true)
    span(road,int(kit.record(entrance).road_seat[0]),2)
    var at := 9.714-7.406*travel
    kit.routes.pickup(road,"Main",at,210,.0, true)
    if id==825:
        grow(826,-18.142,-22.164,23)
        grow(827,10.871,-21.32,-11.7)
        grow(812,-6.474,7.781,121)
        grow(840,-4.621,4.591,-26)
        grow(840,8.411,3.29,71.0)
        grow(841,-4.637,6.429,68)
        grow(843,6.426,4.653,-21.47)
        grow(847,13.7,7.517,19)
        grow(847,-12.367,13.174,183)
        grow(827,-17.545,3.117,157)
        grow(826,1.267,-47.6,125.0)
        grow(827,-12.428,-39.237,71)
        grow(826,-29.971,-45.774,-56)
        for side: float in [-1.0,1.0]:
            scatter(842,7,5.41*side,6.716,1.21,4.113)
            scatter(846,11,6.134*side,5.561,1.866,5.638)
            scatter(844,7,5.19*side,-9.671,1.273,3.64)
            scatter(774,9,5.646*side,-14.633,1.81,7.047)
        var rider := place(845, Vector3(-1.976,.029,5.113),84.0)
        kit.roll(rider,360.0*travel)
    elif id==822:
        for side: float in [-1.0,1.0]:
            for j in [1,2]:
                place(822,Vector3(side*12.0*j,0.0,0.0))
            place(820,Vector3(side*12.614,-.969,-5.591))
        grow(831,-13.406,-28.177,12.57)
        grow(828,-12.928,8.421,-37.0)
        place(735,Vector3(-13.31,3.626,-6.436))
        scatter(731,12,9.192,-11.431,12,5.4)
        scatter(797,9,1.114,5.144,6.27,.241,3.235,.433,.731)
    else:
        grow(831,3.618,-39.817,32.1)
        grow(831,-22.631,-27.792,-62)
        for side: float in [-1.0,1.0]:
            scatter(731,6,6.52*side,-15.69,2.076,9.374)
            scatter(730,5,13.126*side,-5.783,2.768,11.329)
            scatter(790,113,5.219*side,6.721,1.93,8.841)
            scatter(782,12,4.197*side,7.596,.838,4.23)
            scatter(786,8,4.617*side,5.781,1.161,3.347)
            grow(764,4.798*side,5.41)
        grow(732,5.918,5.139)
        grow(803,7.814,7.179)
        grow(815,3.948,3.218,41)
        grow(754,-9.101,4.671,-41)

func grotto() -> void:
    var cave := grow(829,0,0)
    var truck := kit.routes.loads.loaded(1,210)
    cave.add_child(truck)
    truck.position = Nature.point(kit.record(cave),"Park")+Vector3(0,.0021,6.39*travel)
    truck.rotation.y=PI
    for side: float in [-1.0,1.0]:
        scatter(731,7,side*10.122,-2.193,4.993,12.216)
        scatter(790,69,side*3.513,6.012,1.631,5.108)
        scatter(768,7,side*3.977,6.161,1.316,2.177)
        scatter(783,8,side*2.813,7.039,.776,2.158)
    grow(838,-4.616,7.916,39)
    grow(832,-2.647,6.319)
    grow(836,-2.743,9.049,59)
    grow(835,4.933,5.833,-53)
    grow(833,5.092,7.392)
    grow(741,-7.466,5.472)
    grow(736,8.282,5.278)
    along(799,0,10.241,0,4)
    var warm := OmniLight3D.new()
    warm.light_color=Color("ffc36f")
    warm.omni_range=8.1
    warm.light_energy=1.76
    add_child(warm)
    warm.position=Vector3(-2,4.8,2.6)

func pond() -> void:
    var ford := grow(806,0,0)
    kit.waterline(ford,0)
    for p in [Vector3(-1.164,0,1.621),Vector3(1.926,0,-1.306),Vector3(1.33,0,1.416),Vector3(-2.191,0,-.476)]:
        place(855,p,p.z*63)
    grow(856,1.912,.084,-71)
    grow(856,-1.951,2.683,79)
    grow(856,-1.872,-2.211,21.4)
    scatter(858,4,3.171,-1.794,.691,2.91)
    for side: float in [-1.0,1.0]:
        for j in 6:
            var pos := Vector3(side * random.randf_range(3.47,5.7),0.0,random.randf_range(-5,4))
            var rush := place(794+j%2,pos,j*71.0)
            kit.waterline(rush,0)
    place(744,Vector3(-7.162,-.326,-2.461))
    place(803,Vector3(-4.716,-.441,-.848),76)
    scatter(855,6,-2.624,-1.362,1.542,2.916,.003)
    grow(820,-6.478,-10.216,5)
    scatter(745,4,-8.074,-7.931,8.891,1.628)
    scatter(802,4,-4.793,-6.46,5.531,2.091,-2.347)

func snow() -> void:
    trek(625,210,.091,90)
    grow(854,0,-8.411,-4)
    grow(830,-10.792,-12.568,13)
    grow(830,6.82,-15.269,-29)
    grow(831,3.581,-46.329,-15)
    along(849,-18.011,-4.847,0,5)
    grow(848,-6.134,4.921,-6.582)
    grow(853,.761,4.812,171.24)
    grow(773,4.861,5.947)
    grow(755,-12.358,6.992,63)
    scatter(733,9,-12.463,-6.214,5.35,2.912)
    scatter(734,5,10.152,-8.204,3.943,3.379)
    scatter(773,7,-6.643,-4.396,3.94,.517)
    scatter(789,29,-4.227,3.789,2.19,.638)

func basalt() -> void:
    grow(824,0,0)
    grow(810,6.167,-2.781)
    grow(811,6.921,2.039,-31)
    grow(803,-6.741,.011)
    grow(742,6.591,-5.796,163)
    grow(754,1.912,-5.84)
    grow(751,-6.398,-7.473,-17)
    grow(831,-3.646,-36.551)
    grow(820,9.591,-13.827)
    scatter(732,13,-2.963,-11.879,8.866,2.416)
    scatter(790,214,1.095,3.541,9.416,2.49)
    scatter(796,12,3.647,3.724,3.954,1.847)
    scatter(782,16,-2.313,3.421,3.279,.837)
    scatter(783,20,-3.384,1.874,2.842,.922)
    grow(815,-3.21,1.01)

func reef() -> void:
    grow(859,0,0)
    grow(857,-1.625,-.894,32)
    grow(857,1.864,-1.773,-24)
    scatter(857,6,-.875,-4.912,5.639,1.331)
    scatter(859,4,-4.258,-1.375,1.323,3.239)
    grow(803,3.662,-3.197,67)
    grow(808,3.375,-6.141,-31)
    scatter(801,18,1.229,.976,3.133,2.415,-.239,.329,.691)
    scatter(797,39,-.918,1.106,2.168,1.849,-.037,.23,.61)


func _ready() -> void:
    var args := OS.get_cmdline_user_args()
    if args.size() and args[0] in SHOTS:
        view = args[0]
    if "--travel" in args:
        travel = clampf(args[args.find("--travel")+1].to_float(),0,1)
    random.seed=57856
    library=Library.new("--raw" not in args)
    kit=Nature.new(library)
    chosen=SHOTS[view]
    match view:
        "Orchard": grove()
        "Garden": ceremony()
        "Granite": stone_pass(823)
        "Canyon": stone_pass(825)
        "Shelf": stone_pass(822)
        "Cave": grotto()
        "Reeds": pond()
        "Snow": snow()
        "Basalt": basalt()
        "Underwater": reef()
    var ground := Architecture.slab(self, "Ground", Vector3(0,float(chosen[3])-.124,0), Vector3(251,.248,251), Color.WHITE)
    ground.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    var mat := ShaderMaterial.new()
    mat.shader = Meadow
    mat.set_shader_parameter("lo",Color(chosen[4]))
    mat.set_shader_parameter("high",Color(chosen[5]))
    mat.set_shader_parameter("wet", view in ["Reeds","Shelf"])
    ground.material_override=mat
    var deep := view == "Underwater"
    var world := WorldEnvironment.new()
    var env := Environment.new()
    env.background_mode=Environment.BG_COLOR
    env.background_color=Color("b3dff7") if not deep else Color("3fa3b2")
    env.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color=Color("e6edff") if not deep else Color("aaeae8")
    env.ambient_light_energy=.573
    env.tonemap_exposure=.874
    env.tonemap_mode=Environment.TONE_MAPPER_LINEAR
    env.fog_enabled=true
    env.fog_light_color=Color("b5e4f6") if not deep else Color("28909a")
    env.fog_density=.0042 if not deep else .059
    env.fog_sky_affect=0.58
    world.environment=env
    add_child(world)
    var camera := Camera3D.new()
    camera.fov=chosen[2]
    camera.near=.075
    camera.far=145
    add_child(camera)
    camera.position=chosen[0]
    camera.look_at(chosen[1])
    camera.current=true
    var sun := DirectionalLight3D.new()
    sun.light_color=Color("ffe9c9") if not deep else Color("c0e7f7")
    sun.light_energy=.245
    sun.shadow_enabled=shadows
    sun.shadow_bias=.027
    sun.shadow_normal_bias=.518
    sun.directional_shadow_max_distance=41.0
    add_child(sun)
    sun.position=Vector3(-5.582,8.313,4.627)
    sun.look_at(Vector3.ZERO)
    var bounce := DirectionalLight3D.new()
    bounce.light_energy=.093
    bounce.light_color=Color("fff5e4")
    add_child(bounce)
    bounce.position=Vector3(4.2,2.61,-2.419)
    bounce.look_at(Vector3.ZERO)
    get_viewport().msaa_3d=Viewport.MSAA_4X
    if "--still" in args:
        var path := args[args.find("--still")+1]
        for i in 4:
            await RenderingServer.frame_post_draw
        get_tree().quit(get_viewport().get_texture().get_image().save_png(path))

