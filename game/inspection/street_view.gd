## Street and countryside dressing in situ. Pick a scene on the root then run F6.
extends Node3D

const Library := preload("res://inspection/library.gd")
const Street := preload("res://inspection/street.gd")
const Workshop := preload("res://inspection/workshop.gd")
const Motion := preload("res://inspection/motion.gd")
const Routes := preload("res://inspection/routes.gd")
const Architecture := preload("res://inspection/architecture.gd")
const Nature := preload("res://inspection/nature.gd")
const Meadow := preload("res://inspection/meadow.gdshader")
@export_enum("Riverton", "Approach", "Traffic", "Dusk", "Crossarm", "Coffee", "Quay", "Collection", "Bicycles", "Fountain", "Swings", "Market", "Flowers", "Ranch", "Roundtrip", "Allotment", "Straw", "Gull", "Minnow", "Landing", "Letter", "Patrol", "Summit", "Kindling", "Midsummer", "LoonLake", "RedRock", "Fairlead", "Assay", "Customs", "Cirrus", "Cleanroom", "RoseGarden", "BestSeat", "Snapshots", "LastDance", "Finish")
var view := "Riverton"
@export_range(0.0,1.0,.01) var pose := .57
@export var shadows := true
@export var at_night := false

const SHOTS := {
    "RoseGarden":[Vector3(-2.741,2.747,11.831),Vector3(.113,2.373,.231),33.398,"739744","bbbc62"],
    "BestSeat":[Vector3(-.661,3.749,11.842),Vector3(.044,2.029,.243),37.322,"6b903c","bdb960"],
    "Snapshots":[Vector3(4.312,2.438,7.395),Vector3(-.327,1.42,-.098),32.184,"7e993e","c3b561"],
    "LastDance":[Vector3(6.221,3.486,9.356),Vector3(.162,1.385,-.616),32.194,"7e993e","c3b561"],
    "Finish":[Vector3(4.813,3.105,12.138),Vector3(-.461,2.75,.792),38.624,"7e993e","c3b561"],
    "Customs":[Vector3(5.87,3.273,11.039),Vector3(.492,1.993,.614),35.182,"76914c","b4b360"],
    "Cirrus":[Vector3(4.492,4.16,12.133),Vector3(.661,1.876,-.444),31.681,"7a8948","c4ae5c"],
    "Cleanroom":[Vector3(3.604,2.37,6.013),Vector3(.081,1.051,-.412),29.897,"71818d","788c8d"],
    "RedRock":[Vector3(5.484,3.913,12.941),Vector3(0.44,1.991,-.52),31.2,"bd6537","f8bc6b"],
    "Fairlead":[Vector3(-4.832,3.183,9.31),Vector3(.72,1.202,-.612),27.935,"b26838","f2b967"],
    "Assay":[Vector3(-4.416,3.883,7.413),Vector3(.054,1.373,.077),31.452,"bd6537","efb866"],
    "Kindling":[Vector3(5.932,2.514,9.54),Vector3(-.118,1.186,-.524),28.603,"3f7142","958049"],
    "Midsummer":[Vector3(-6.424,3.327,9.917),Vector3(.177,1.416,-1.651),32.832,"558342","b6ab5a"],
    "LoonLake":[Vector3(6.241,3.144,7.191),Vector3(-1.183,1.117,-.418),27.532,"20586a","539d93"],
    "Letter":[Vector3(3.414,2.411,8.255),Vector3(.379,1.167,.429),32.936,"abc6dd","fffaf0"],
    "Patrol":[Vector3(3.619,2.393,8.487),Vector3(.134,1.309,-.461),30.937,"b6d1e5","fffaf0"],
    "Summit":[Vector3(8.221,5.321,11.51),Vector3(1.548,3.043,-.11),33.791,"abc7df","fffaf0"],
    "Gull":[Vector3(4.337,4.196,10.148),Vector3(-.058,.973,.884),33.13,"156074","54c4c2"],
    "Minnow":[Vector3(-9.994,3.855,7.315),Vector3(-3.937,.619,1.321),28.861,"15637b","64cec6"],
    "Landing":[Vector3(-2.014,3.764,3.409),Vector3(-3.728,1.652,-4.343),32.99,"206176","66c5b8"],
    "Allotment":[Vector3(7.431,4.217,9.624),Vector3(.164,1.031,.782),31.4,"728939","b9b552"],
    "Straw":[Vector3(9.994,4.336,7.133),Vector3(.013,1.18,-.107),31.634,"a17a34","d7bf60"],
    "Ranch":[Vector3(6.117,3.539,17.794),Vector3(.143,3.319,1.039),32.69,"739341","beaf55"],
    "Roundtrip":[Vector3(13.972,5.713,5.962),Vector3(.266,1.945,-1.598),33.249,"6a8d39","b9b053"],
    "Market":[Vector3(5.384,2.612,10.769),Vector3(1.749,1.36,-.383),32.41,"977c6d","a68a74"],
    "Flowers":[Vector3(-1.368,2.139,8.77),Vector3(.216,1.396,.59),32.162,"917563","b18975"],
    "Bicycles":[Vector3(-.561,1.96,5.949),Vector3(-4.876,1.324,1.18),33.85,"a28f76","b6a696"],
    "Fountain":[Vector3(4.681,3.432,9.331),Vector3(-.216,1.991,-1.189),34.296,"679443","a0ba63"],
    "Swings":[Vector3(-2.998,2.56,11.242),Vector3(.35,1.527,.426),36.53,"548a38","b2bc55"],
    "Coffee":[Vector3(.231,1.599,5.922),Vector3(-5.137,1.126,2.45),32.77,"ab8971","b59f7f"],
    "Quay":[Vector3(-3.763,2.329,5.392),Vector3(4.935,1.735,-.341),34.85,"ad9b87","b6a998"],
    "Collection":[Vector3(1.662,1.996,3.889),Vector3(-5.742,1.599,-.744),31.86,"af957b","c2a48a"],
    "Riverton":[Vector3(6.191,3.534,12.775),Vector3(3.181,1.785,.533),28.19,"639547","b2b953"],
    "Approach":[Vector3(1.322,1.72,14.418),Vector3(1.446,1.749,0),39.65,"829542","aabb54"],
    "Traffic":[Vector3(8.991,3.137,9.563),Vector3(1.981,2.285,-.254),33.45,"ae957c","b6a593"],
    "Dusk":[Vector3(1.912,2.171,11.797),Vector3(-2.376,1.825,.163),31.56,"9f8f7c","b59f7f"],
    "Crossarm":[Vector3(-11.451,8.359,13.883),Vector3(2.102,3.765,-3.473),34.391,"5c8242","bec169"]
}
var library: Library
var kit: Street
var routes: Routes
var forest: Nature
var frame: Array
var night := false
var ground := -.106
var rng := RandomNumberGenerator.new()
var planting := {}

func put(id: int,x: float,z: float,yaw := 0.0,y = null) -> Node3D:
    var item: Node3D
    if id>=860 and id<1020:
        item=kit.prop(id)
    elif id>=730 and id<860:
        if planting.has(id):
            item=planting[id].duplicate() as Node3D
        else:
            item=library.instance(id)
            planting[id]=item
    else:
        item=library.instance(id)
    add_child(item)
    item.position = Vector3(x,ground if y==null else float(y),z)
    item.rotation_degrees.y=yaw
    var row := kit.record(item)
    if row.has("bulbs") and not row.has("states"):
        kit.lights(item,"On" if night else "Off",night)
    return item

func bank(ids: Array,x: float,z: float,w: float,d: float,n: int) -> void:
    for i in n:
        put(ids[rng.randi_range(0,ids.size()-1)],x+rng.randf_range(-w,w),z+rng.randf_range(-d,d),rng.randf_range(-180,180))

func street(id := 625, pickup := true, offset := 1.316, backward := true, cargo := 210) -> Node3D:
    var main := routes.segment(id)
    add_child(main)
    for side in ["In","Out"]:
        var last := main
        for i in 3:
            var piece := routes.segment(id)
            add_child(piece)
            routes.snap(last,piece,side,"Out" if side=="In" else "In")
            last=piece
        if side=="Out" and id in [625,626]:
            var slope := routes.segment(638)
            add_child(slope)
            routes.snap(last,slope)
    if pickup:
        var truck := routes.pickup(main,"Main",9.17-pose*6.35,cargo,offset,backward)
        if night and truck:
            Street.headlights(truck)
    return main

func verge() -> void:
    for s in [-1,1]:
        bank([746,751,731,735,745],s*17,-25,6,13,17)
        bank([766,763,776,791,765],s*6.68,-10,1.34,7.1,14)
        bank([790,791,792,775,777,782],s*4.15,-4,.37,11.89,52)
    put(485,-10.717,-13.219,57)
    put(487,11.591,-19.61,-53)
    put(497,6.429,-32.611,-12)
    bank([730,731,732,746,750],1.31,-57.451,26,8,38)
    put(826,-23.315,-61)
    put(820,9.315,-68)
    put(820,-6.43,-68)
    put(823,0,-34,0,-.21)

func boundary() -> void:
    street()
    put(878,5.678,1.416,18)
    put(746,8.12,-4.546)
    put(741,-13.49,-1.981)
    put(760,7.986,.356,0)
    put(761,-6.446,.623,90)
    put(883,-4.307,-6.547,3)
    bank([774,790,775,782,792],6.42,2.311,2.14,.36,24)
    bank([760,778,776],-6.434,-4.32,.4,2.1,5)
    verge()

func approach() -> void:
    street(625,false)
    verge()
    put(873,3.82,4.16,-6)
    put(867,-3.951,.423,7)
    put(864,3.834,-6.125,-6)
    put(879,-4.356,-16.584,7)
    var p := put(890,-6.117,-4.453)
    var q := put(890,-6.117,-22.453)
    add_child(kit.wires(p,q))

func terrace() -> void:
    for side: float in [-1.0,1.0]:
        Architecture.slab(self,"Paving",Vector3(side*5.219,.006,-2),Vector3(3.6,.206,53),Color("c6b097"))
    for i in range(6):
        var z := 7.389-9.86*i
        put([520,517,522,524,525,519][i],-11.664,z,90,0.084)
        if i>1:
            put([519,520,522,524,525,519][i],11.585,z,-90,.084)
    put(488,.461,-45.88,0,0)
    bank([750,752,741,751],17.83,-38.877,9,3,10)
    ground=.109

func signals(evening: bool) -> void:
    street(627,true,-1.083,true)
    terrace()
    if evening:
        for i in range(5):
            var z := -.461-i*7.877
            var left := put(880,-4.156,z)
            var right := put(880,4.126,z)
            var string := kit.festoon(Street.marker(left,"EyeR").global_position,Street.marker(right,"EyeL").global_position)
            add_child(string)
            kit.lights(string,"On",false)
        var arrow := put(879,-4.746,-3.513,32)
        Motion.pose(arrow,kit.record(arrow),"Arrow",167)
        put(881,-4,-38.51)
        for x in [-6.534,-5.321]:
            var glow := OmniLight3D.new()
            glow.position=Vector3(x,2.61,-1.606)
            glow.omni_range=4.3
            glow.light_energy=.76
            glow.light_color=Color("ffbd6e")
            add_child(glow)
    else:
        var post := put(884,3.965,.115)
        var overhead := put(885,0,-10.691,0,.106)
        var state := "Go" if pose<.334 else ("Stop" if pose<.75 else "Wait")
        for signal_post in [post,overhead]:kit.lights(signal_post,state)
        put(876,5.503,-2.146,-4)
        put(881,-4.466,-5.367)
        put(883,-4.178,-.12)
        put(875,-4.359,-8.212,90)
        put(519,12.241,-8.443,-90,.09)

func power() -> void:
    street(626)
    verge()
    bank([730,731,736,741],30.749,-6.23,5.3,16,14)
    var p := put(891,4.48,1.664)
    var q := put(891,4.48,-16.336)
    var r := put(890,4.48,-34.344)
    add_child(kit.wires(p,q))
    add_child(kit.wires(p,q,1))
    add_child(kit.wires(q,r))
    var a := put(892,-19.287,-28.173,45)
    var b := put(892,-.364,-47.096,45)
    for k in 3:
        add_child(kit.wires(a,b,k))


func _ready() -> void:
    var args := OS.get_cmdline_user_args()
    if args.size() and args[0] in SHOTS:
        view = args[0]
    if "--pose" in args:
        pose = clampf(args[args.find("--pose")+1].to_float(),0,1)
    rng.seed=1398
    library=Library.new("--raw" not in args)
    kit=Street.new(library)
    routes=Routes.new(library)
    forest=Nature.new(library)
    frame=SHOTS[view]
    night=at_night or view in ["Dusk","Kindling"] or "--night" in args
    var floor_height := ground
    match view:
        "RoseGarden": jubilee(0)
        "BestSeat": jubilee(1)
        "Snapshots": jubilee(2)
        "LastDance": jubilee(3)
        "Finish": jubilee(4)
        "Customs": weather(0)
        "Cirrus": weather(1)
        "Cleanroom": weather(2)
        "RedRock": red_rock(0)
        "Fairlead": red_rock(1)
        "Assay": red_rock(2)
        "Kindling": pinecamp(true)
        "Midsummer": pinecamp(false)
        "LoonLake": loon_lake()
        "Letter": ski(0)
        "Patrol": ski(1)
        "Summit": ski(2)
        "Gull": marina(0)
        "Minnow": marina(1)
        "Landing": marina(2)
        "Allotment": harvest(false)
        "Straw": harvest(true)
        "Ranch": ranch(false)
        "Roundtrip": ranch(true)
        "Market": market(true)
        "Flowers": market(false)
        "Bicycles": bicycles()
        "Fountain": greens(false)
        "Swings": greens(true)
        "Coffee": shopping(true)
        "Quay": shopping(false)
        "Collection": collection()
        "Riverton": boundary()
        "Approach": approach()
        "Traffic": signals(false)
        "Dusk": signals(true)
        "Crossarm": power()

    var field := Architecture.slab(self, "Ground", Vector3(0,floor_height-.124,0), Vector3(251,.248,251), Color.WHITE)
    field.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    var mat := ShaderMaterial.new()
    mat.shader = Meadow
    mat.set_shader_parameter("lo",Color(frame[3]))
    mat.set_shader_parameter("high",Color(frame[4]))
    mat.set_shader_parameter("wet", view in ["Gull","Minnow","Landing","LoonLake"])
    field.material_override=mat
    var world := WorldEnvironment.new()
    var env := Environment.new()
    env.background_mode=Environment.BG_COLOR
    env.background_color=Color("b3dff7") if not night else Color("46558c")
    env.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color=Color("e6edff") if not night else Color("a4a7dd")
    env.ambient_light_energy=.573 if not night else (.39 if view=="Kindling" else .22)
    env.tonemap_exposure=.874
    env.tonemap_mode=Environment.TONE_MAPPER_LINEAR
    env.fog_enabled=true
    env.fog_light_color=Color("b5e4f6") if not night else Color("343157")
    env.fog_density=.0042 if not night else .014
    env.fog_sky_affect=0.58
    world.environment=env
    add_child(world)
    var camera := Camera3D.new()
    camera.fov=frame[2]
    camera.near=.075
    camera.far=145
    add_child(camera)
    camera.position=frame[0]
    camera.look_at(frame[1])
    camera.current=true
    var sun := DirectionalLight3D.new()
    sun.light_color=Color("ffe9c9") if not night else Color("7ea8ee")
    sun.light_energy=.245 if not night else .071
    sun.shadow_enabled=shadows
    sun.shadow_bias=.027
    sun.shadow_normal_bias=.518
    sun.directional_shadow_max_distance=41.0
    add_child(sun)
    sun.position=Vector3(5.582,8.313,4.627) if view in ["Coffee","Collection","Bicycles"] else Vector3(-5.582,8.313,4.627)
    sun.look_at(Vector3.ZERO)
    var bounce := DirectionalLight3D.new()
    bounce.light_energy=.093 if not night else .025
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



func shopping(coffee: bool) -> void:
    street(627,false)
    terrace()
    if coffee:
        put(909,-5.237,3.366,-85)
        put(910,-4.092,1.751,63)
        put(900,-6.217,-.799,90)
        put(913,-4.683,-3.06)
        put(907,-5.703,-6.192,90)
        put(906,-5.206,-9.831,75)
        put(880,-3.971,-.376)
        put(880,-3.971,-12.175)
    else:
        put(902,5.242,-1.229,-90)
        put(904,5.731,3.439,-70)
        put(903,4.002,2.284,-67)
        put(905,4.114,-5.333,-22)
        put(915,5.914,-4.479,-75)
        put(911,5.856,-8.287,-90)
        put(906,5.351,-11.271,-102)
        put(900,5.102,-14.895,-90)
        put(880,-3.941,-4.912)
        put(880,-3.941,6.242)
        put(900,-4.882,-2.382,90)
        put(519,12.241,-8.443,-90,.09)
        put(522,12.714,2.398,-90,.083)
        put(525,12.42,12.49,-90,.083)
        bank([747,736,732,751],19.2,2.22,3.2,13.081,11)

func collection() -> void:
    street(627,false)
    Architecture.slab(self,"Paving",Vector3(-5.82,.006,-2),Vector3(4.791,.206,53),Color("c6b097"))
    put(593,-14.168,3.947,90,.084)
    put(520,-12.261,-10.417,90,.084)
    put(517,-12.261,-20.014,90,.084)
    ground=.109
    var locks := put(914,-6.06,-.661,90)
    for key in ["Door02","Door06","Door10","Door16"]:
        Motion.pose(locks,kit.record(locks),key,-90*clampf(pose*1.42,0,1))
    put(915,-5.893,1.88,76)
    put(913,-4.564,-2.985,66)
    put(907,-5.689,-5.48,90)
    put(880,-3.846,-8.629)
    put(902,-5.317,-12.487,90)
    put(906,-4.858,-16.182,90)




func bicycles() -> void:
    street(627,false)
    terrace()
    var rack := put(908,-5.163,1.116,-90)
    for i in range(1,5):
        var bike := kit.park(rack,i,i==3)
        var info := kit.record(bike)
        Motion.pose(bike,info,"PedalL",71*i)
        for label in ["FrontWheel","RearWheel"]:
            Motion.pose(bike, info,label,43*i)
    put(907,-5.682,-3.146,90)
    put(880,-3.884,-1.568)
    put(926,-5.818,4.779,90)
    put(906,-5.65,-6.474,78)
    put(904,-5.029,-8.287,90)
    put(902,-5.332,-11.711,90)
    put(905,-4.062,-15.285,42)

func greens(play: bool) -> void:
    var trees := [730,746,735,744,751,750]
    bank(trees,-1,-22,28,3.5,15)
    for s in [-1,1]:
        bank(trees,17.5*s,-4.3,3.4,14,9)
        bank([753,747,746,752],12.48*s,0,1.3,11,8)
    put(485,-7.731,-16.462,13)
    put(503,4.773,-17.871,-9)
    put(745,-2.114,-13.267)
    put(747,-.272,-23.914)
    bank([746,750],12.004,-30.527,14.228,4.121,9)
    put(929,-5.015,-7.874,19)
    put(880,-8.58,-3.972,18)
    if play:
        var swings := put(922,-1.267,.137)
        Motion.pose(swings,kit.record(swings),"Swing_0",pose*81-63)
        Motion.pose(swings,kit.record(swings),"Swing_1",pose*79-16)
        var seesaw := put(924,2.225,2.797,-36)
        Motion.pose(seesaw,kit.record(seesaw),"Balance",pose*19+2)
        put(923,3.889,-1.932,17)
        put(925,-6.541,1.812,-27)
        put(921,-5.894,-2.43,-14)
        put(740,3.348,-7.991)
        put(900,1.488,-4.457)
        bank([775,780,779],-5.121,6.116,1.187,.406,5)
    else:
        var paving := CSGCylinder3D.new()
        paving.radius=5.242
        paving.height=.154
        paving.sides=48
        var stone := StandardMaterial3D.new()
        stone.albedo_color=Color("d2bb95")
        paving.material=stone
        add_child(paving)
        paving.position.y=ground-.057
        ground+=.02
        put(920,0,0)
        put(901,-4.124,.291,97)
        put(901,3.883,-.938,-64)
        put(880,2.743,-3.673)
        for phi in range(6):
            var a:=PI/3*phi
            put(888,5.142*sin(a),5.142*cos(a))
        put(926,-3.81,2.67,-61)
        put(926,4.47,1.638,70)
        ground-=.02
        var well := put(928,4.836,-7.863,-18)
        Motion.pose(well,kit.record(well),"Bucket",pose*1.186)
        put(740,9.728,-6.758)
        put(931,-6.47,-1.538)
        put(927,5.793,1.371)
        put(737,-9.137,-.46)
        for phi in range(12):
            if phi%3!=0:
                var a:=PI/6*phi
                bank([777,779,780,775],6.537*sin(a),6.537*cos(a),.499,.494,4)




func market(pies: bool) -> void:
    street(627,false)
    for side in [-1,1]:
        for i in range(4):
            var z := i*-10.436+4.66
            put([517,524,525,522][i],-14.096,z,90,0)
            put([520,519,522,517][i],15.194,z,-90,0)
    put(503,-2.316,-36.118)
    bank([750,752,746],12.124,-31.839,8.68,4.59,8)
    for side in [-1,1]:
        Architecture.slab(self,"Paving",Vector3(side*6.541,-.083,-4),Vector3(6.241,.166,48),Color("c9ad96"))
        for j in range(4):
            put(880,side*6.573,4.321-j*10.572,0,0)
    ground=0
    put(932,-2.519,-.944,14)
    put(933,1.211,-1,-8)
    put(937,4.943,-1.381,-11)
    put(935,-4.667,-6.761,13)
    put(926,-2.566,-3.944,16)
    put(921,-4.647,-3.831,12)
    var scale:=put(939,-4.647,-3.831,-28,.866)
    Motion.pose(scale,kit.record(scale),"Yoke",pose*28-14)
    put(938,-3.009,-3.441)
    put(907,-3.745,-9.722,21)
    put(909,4.327,-6.661,-83)
    put(910,2.787,-7.775,-13)
    put(906,4.034,-10.731,-22)
    put(925,5.828,-17.358,42)
    if pies:
        put(934,-4.17,2.66,32)
        put(936,7.136,-7.731,-54)
    else:
        put(934,-1.22,1.828,15)
        put(936,1.646,1.661,-18)




func ranch(returning: bool) -> void:
    var road:=street(626,false)
    var gateway:=put(941,0,-8.511 if returning else 0.0)
    for s in [-1,1]:
        var fence:=gateway
        for j in 5:
            fence=kit.fence(fence,s,s*3.7 if j>1 else 0.0)
    var truck:=routes.pickup(road,"Main",4.217-2.871*pose,263,.121,true)
    var workshop:=Workshop.new(library)
    var wagon:=workshop.couple(truck,1,944,-3.791 if returning else 2.415)
    if returning:
        kit.stock(wagon,261,267)
    put(505,-12.024,-14.293,25)
    put(509,-17.033,-7.837,19)
    put(948,-8.918,-3.201,-11)
    put(947,-5.421,-21.316,-13)
    put(487,11.277,-17.573,-21)
    put(506,15.218,-27.417,-21)
    put(944,-8.219,-24.661,111)
    bank([746,730,731,732],1.87,-55.521,21.221,4.54,23)
    put(820,4.413,-68.337)
    put(945,-5.141,-1.898,49)
    put(940,-5.357,3.873,-59)
    var hand:=put(942,-5.871,2.56,-9)
    Motion.pose(hand,kit.record(hand),"Lever",17)
    put(943,-9.364,3.804,-13)
    put(949,-9.417,1.539,60)
    put(912,4.477,-7.816 if returning else 1.401,-47)
    put(737,-13.166,2.385,13)
    put(738,9.394,-5.66)
    put(745,5.675,-13.738)
    for s in [-1,1]:
        bank([741,730,732,750,746,747],22.691*s,-14.404,6.331,20.812,12)
        bank([741,744,731,730],11.617*s,-35.827,7.119,4.294,10)
        for j in range(8):
            bank([775,777,790],s*4.304,8.881-j*3.641,.436,.714,4)
    bank([776,777,791],-7.433,4.837,2.497,1.178,16)
    if not returning:
        bank([775,776,777,790],7.604,2.68,1.919,.997,13)
        put(740,11.01,3.47,-32)



func harvest(threshing: bool) -> void:
    put(505,1.749,-16.684,11.6)
    put(948,-4.407,-9.571,20)
    put(947,11.874,-14.811,-10)
    put(487,-14.076,-12.671,13)
    var fence:=put(946,-13.656,-5.39)
    for i in 8:
        fence=kit.fence(fence)
    bank([730,731,741,746,751],-15.137,-4.981,4.961,16.321,16)
    bank([730,731,742,745,746],.014,-23,18.118,4.032,15)
    bank([775,776,777,790,791],0,-5.09,12.338,.441,28)
    if threshing:
        bank([730,731,746],-26.51,6.11,6.034,12.91,17)
        for x in range(-12,9,3):
            for z in [-4.089, .432, 5.041]:
                if x>=-3 and absf(z)<1.0:
                    continue
                put(959,x,z,rng.randf_range(-58,71))
        var b:=put(950,1.699,1.777,-46)
        kit.unroll(b,2.847*pose)
        put(951,-1.271,1.214,17)
        put(944,-2.914,-2.371,79)
        put(943,3.072,-2.912,32)
    else:
        for i in 3:
            put(952,-4.531+i*4.026,-4.077)
        put(737,-5.136,-.397,94)
        put(956,-3.991,.123,41)
        put(740,5.527,-1.965,27)
        put(943,.614,-2.776,12)
        for x in [-1.507,2.522]:
            put(955 if x<0 else 958,x,-1.543)
            put(953 if x<0 else 954,x,.402)
            put(954 if x<0 else 957,x,2.451)
        put(959,-4.561,2.525,43)
        bank([776,791,790],-5.636,2.213,1.137,.478,6)


func marina(angle: int) -> void:
    var sea:=ground
    var deck:=sea+.517
    put(716,0,-4.554,90,deck)
    var pier:=put(969,0,0)
    kit.tide(pier,sea)
    if angle!=2:
        kit.moor(pier)
    else:
        pier.visible=false
    kit.litres(pier,pose*80)
    var tide:=put(966,3.462,-1.44,-18)
    kit.tide(tide,sea)
    var stand:=put(965,-3.931,-4.184,101,deck)
    if angle!=2:
        kit.launch(stand,self,Vector3(-4.192,sea,1.48),2.468)
    put(963,-3.617,-5.983,8,deck)
    var pot:=put(964,-1.299,-3.608,29,deck)
    Motion.pose(pot,kit.record(pot),"Hatch",83.6*pose)
    put(964,-5.937,-3.672,56,deck)
    put(883,-6.317,-5.664,21,deck)
    put(883,6.138,-5.044,-37,deck)
    put(268,3.057,-4.434,48,deck)
    put(267,4.497,-4.606,12,deck)
    for p in [Vector2(-7.428,-.223),Vector2(6.467,-.649),Vector2(13.176,-3.917)]:
        var marker:=put(961,p.x,p.y,35)
        marker.rotation.z=.068*sin(p.x)
        kit.tide(marker,sea)
    for i in range(-3,4):
        put(631,12*i,-10.381,90,deck)
        put(631,12*i,-16.762,90,deck)
    put(565,-7.436,-12.374,7,deck)
    put(566,2.693,-12.262,-8,deck)
    put(573,-21.312,-14.783,16,deck)
    put(574,14.776,-13.774,-25,deck)
    put(828,-30.438,-1.914,92,sea-.681)
    put(828,34.438,.199,9,sea-.628)
    bank([743,730,731,741],7.9,-21.718,32.461,1.897,17)
    put(831,14.88,-36.623,-21,sea-5.476)
    put(829,-18.46,-34.997,57,sea-2.311)


func ski(kind: int) -> void:
    put(576,.321,-17.964 if kind==2 else -10.886,-6)
    put(575,-19.816,-8.049,11)
    put(854,4.17,-37.574)
    put(830,4.377,-19.629,9)
    put(830,-10.934,-18.921,26)
    put(848,-8.761,4.061,81)
    put(849,11.781,3.903,87)
    put(853,-9.88 if kind==2 else -3.722,-3.824,-51)
    for side in [-1,1]:
        bank([733,734],side*12.991,-10.374,4.927,10.628,8)
        put(773,side*(10.441 if kind==2 else 6.359),-2.31,90)
    put(733,-11.27 if kind==2 else -6.261,-4.128,13)
    put(734,15.644 if kind==2 else 7.134,-4.98,-71)
    if kind==0:
        put(974,-.373,.013,13)
        put(975,.991,1.313,74)
        put(979,2.917,-.536,93)
        put(970,-2.384,-1.613,47)
        put(973,1.594,-2.027,-9)
        put(971,-5.147,1.059)
        put(977,4.751,-3.861,12)
        put(853,-2.647,.273,12)
    elif kind==1:
        var cabinet:=put(977,.446,-.077,29)
        Motion.pose(cabinet,kit.record(cabinet),"Door",-106)
        var fan:=put(972,-1.899,.463,54)
        Motion.pose(fan,kit.record(fan),"Nozzle",-24.604)
        put(970,3.068,-1.921,-29)
        put(979,2.492,.51)
        put(973,-3.309,-3.113,32)
        put(971,6.712,2.614,-41)
    else:
        var a:=Vector3(-17,1.216,6.412)
        var b:=Vector3(34,14.181,-12.824)
        var line:=MeshInstance3D.new()
        var cable:=CylinderMesh.new()
        cable.top_radius=.048
        cable.bottom_radius=.048
        cable.radial_segments=12
        cable.height=a.distance_to(b)
        var dark:=StandardMaterial3D.new()
        dark.albedo_color=Color("263745")
        line.material_override=dark
        line.mesh=cable
        add_child(line)
        line.position=(a+b)*.5
        line.basis=Basis(Quaternion(Vector3.UP,(b-a).normalized()))
        for i in [-1,0,1,2]:
            var u:=.341+float(i)*.156+(pose-.57)*.044
            if u<.266:
                continue
            var chair:=put(976,0,0)
            kit.hang(chair,a,b,u)
            if i==1:Motion.pose(chair,kit.record(chair),"SafetyBar",-71)
        for x in [-6.648,-1.064,4.52]:
            put(978,x,-4.506)
        put(973,-7.461,-.213,37)
        put(971,3.511,.451,29)
        put(972,4.426,-2.801,73)
        put(975,-1.071,2.115,88)
        put(974,-1.702,1.277,34)


func pinecamp(evening: bool) -> void:
    var tent:=put(980,-1.741,-2.413,26)
    kit.furnish(tent,evening)
    var fire:=put(981,0,1.296)
    kit.lights(fire,"On",evening)
    put(982,-1.938,1.197,76)
    put(982,.528,-.743,-18)
    var bbq:=put(983,2.116,.268,-19)
    Motion.pose(bbq,kit.record(bbq),"Lid",-104)
    kit.lights(bbq,"On",evening)
    var hammock:=put(985,3.424,-3.855,-44)
    Motion.pose(hammock,kit.record(hammock),"Cradle",-8.4)
    var food:=put(987,-2.444,-6.837,31)
    Motion.pose(food,kit.record(food),"Sack1",-1.322)
    put(988,6.042,.127,-28)
    put(837,-3.519,1.511,-26)
    put(984,-2.451,2.164,31)
    put(805,6.414,-8.611)
    put(768,-6.597,-3.431)
    put(831,16.111,-37.324)
    for s in [-1,1]:
        bank([730,731,732,743,737,746],s*9.59,-3.973,2.951,11.279,12)
        bank([775,776,779],s*6.334,3.672,1.102,2.414,9)
    bank([730,731,743,746,760,732],1.851,-14.462,10.386,5.341,17)
    bank([775,777,781,783],0,-7.131,8.321,.781,16)
    bank([775,779,783],-3.774,4.268,1.843,1.146,10)

func loon_lake() -> void:
    var deck:=ground+.671
    put(716,-3.939,-2.814,0,deck)
    var stand:=put(989,-3.547,-.621,-11,deck)
    kit.launch(stand,self,Vector3(.306,ground,1.978),-59.8*PI/180)
    put(988,-3.875,-4.329,18,deck)
    put(967,-4.153,3.522,17,deck)
    put(984,-2.078,2.735,38,deck)
    put(808,6.624,-6.616,30)
    put(831,11.8,-38.831)
    for j in range(-14,13):
        put(808,j*2.333,-10.624,rng.randf_range(-57,62),ground-.391)
    bank([730,731,732,743],0,-15.833,33.458,3.441,26)
    bank([855,855,856],3.175,-3.531,2.459,2.336,10)


func red_rock(which: int) -> void:
    for j in 8:
        put([826,827,812][j%3],(j-3.6)*12.7,-26+7.3*sin(j*.881),j*113.3)
    for s in [-1,1]:
        put(826,19*s,-9.6,18*s)
        put(827,25*s,7.2,18*s)
        put(847,9*s,-8,77*s)
        bank([840,840,845,846,843],10.3*s,-2.657,4.397,7.2,11)
    bank([774,840,841,847,846,843],.431,-10.646,14.34,3.1,17)
    if which==0:
        var jack:=put(992,.44,-.763,-11)
        Motion.pose(jack,kit.record(jack),"Crank",pose*360)
        put(994,-4.144,-.611,31)
        put(995,3.76,-4.251,54)
        put(840,-5.745,-6.44)
        put(846,-2.476,1.473,53)
        put(844,4.456,1.561)
        put(841,4.881,1.218,-129)
        put(996,.681,2.639,64).scale=Vector3.ONE*.733
        put(842,-3.44,1.487,84)
        put(799,.154,1.79,-35).scale=Vector3.ONE*.51
    if which==1:
        put(994,4.839,-5.803,-32)
        put(995,-3.217,-6.35,71)
        var track:=routes.segment(690)
        add_child(track)
        track.position=Vector3(0,.07,0)
        track.rotation_degrees.y=90
        for s in [-1,1]:
            var next:=routes.segment(690)
            add_child(next)
            next.position=Vector3(s*12,.07,0)
            next.rotation_degrees.y=90
        for j in 3:
            var cart:=kit.prop(991)
            track.add_child(cart)
            kit.roll_cart(cart,routes,"Main",5.276+(j-1)*2.878+2.56*(pose-.5))
        put(840,-3.389,-3.163,32)
        put(840,2.434,-4.746,63)
        put(841,-5.424,1.979)
        put(846,2.671,2.169)
        put(812,1.195,-8.146,47)
    if which==2:
        put(993,1.864,.069,-12)
        put(994,3.014,-4.018,-44)
        put(995,-3.071,-5.358,23)
        var pan:=put(999,-.488,-.233,3)
        kit.wash(pan,true)
        put(840,-3.46,-2.444,51)
        put(843,-3.289,.424)
        put(842,-2.787,-.381)
        put(813,3.018,1.373,28).scale=Vector3.ONE*.313
        put(846,3.162,2.26)
        put(815,-3.815,-.372)
        put(844,-3.019,-4.272)
        put(845,4.074,-.661)



func weather(which: int) -> void:
    for i in 9:
        put([831,804,810,822][i%4],(i-4.1)*10.19,-26.189+4.9*sin(i*.812),81*i)
    for s in [-1,1]:
        bank([730,733,750,742],14*s,-6.1,3.4,7.413,13)
        bank([764,774,792,846],9.2*s,-2.7,2.611,4.146,12)
    if which==0:
        var main:=street(626,false)
        routes.pickup(main,"Main",6.0-pose*2.747,321,.028,true)
        var gate:=put(1007,0,0,0,.007)
        kit.lights(gate,"Go")
        Motion.pose(gate,kit.record(gate),"ReaderWest",pose*3.036)
        put(1003,5.61,-.342,-32)
        put(586,-10.843,-8.754,41)
        put(584,13.055,-18.759,-22)
        for i in range(6):
            for s in [-1,1]:
                put(887,s*3.254,-6.72+i*1.948)
        bank([790,774,792,764],-4.83,2.33,1.41,1.51,6)
    if which==1:
        put(1003,-2.546,-.181,34)
        put(1001,.387,.553,23)
        put(584,12.112,-20.84,-18)
        for i in range(4):
            var solar:=put(1000,3.892,-.194-3.437*i)
            kit.aim_sun(solar,Vector3(.376,1.154,.863))
        put(890,-5.785,-6.184)
        bank([790,764,792],-4.037,2.513,1.713,1.113,7)
        bank([774,790,792,784],3.72,2.326,.958,.719,4)
    if which==2:
        var stand:=put(1002,-.468,1.154,25)
        kit.console(stand,"Key")
        var meter:=put(1005,-2.208,-.261,34)
        kit.lights(meter)
        put(1006,.149,-2.612,0)
        var washer:=put(1004,1.444,.337,-27)
        kit.rinse(washer,true)
        put(586,-2.147,-11.988)
        put(1000,5.231,-2.166)
        put(1005,-3.912,.883,34)
        put(1001,3.651,-3.661)



func jubilee(which: int) -> void:
    for i in range(6):
        put(831,(i-2.6)*15.94,-32.023+6.223*cos(i),i*113.14)
    for s in [-1,1]:
        bank([741,747,736,747,746,737],s*13,-4.003,4.881,9.15,12)
        put(747,s*7.981,-9.157,31*s)
        put(750,s*5.314,-13.72)
        bank([747,746,741],s*7.351,-18.34,3.034,2.115,4)
        for j in range(6):
            put(760,s*6.739,7.813-j*3.18,90)
        bank([775,779,790,785,790],s*5.681,-.614,.933,6.185,19)
    if which<2:
        var arch:=put(1008,0,-.381)
        Motion.pose(arch,kit.record(arch),"Bell",(pose-.5)*52)
        put(929,0,-10.4)
        for s in [-1,1]:
            for j in range(4):
                var z:=1.786*j+1.107
                if which==1:
                    put(1010,s*3.721,z,180)
                if which==1 or j<=1:
                    put(1009,s*2.057,z)
                if which==0:
                    put(765,s*3.444,z,90)
            put(770,3.437*s,-.413)
            bank([775,775,779,790],3.1*s,-2.337,1.482,1.851,11)
            put(747,s*5.246,-4.219)
        if which==0:
            var truck:=routes.loads.loaded(1,210)
            add_child(truck)
            truck.position=Vector3(0,ground+.0021,4.103-pose*4.234)
            truck.rotation.y=PI
            put(799,0,5.581,0,ground-.035)
        else:
            Architecture.slab(self,"Aisle",Vector3(0,ground+.007,.561),Vector3(2.203,.014,16.3),Color("e49885"))
    if which>=2:
        var poles:=put(1011,0,-4.311)
        var start:=Street.marker(poles,"Left").global_position
        var end:=Street.marker(poles,"Right").global_position
        var cord:=kit.festoon(start,end)
        add_child(cord)
        kit.lights(cord,"On" if night else "Off",night)
        for side in [-1,1]:
            put(1014,3.79*side,-3.676)
        if which==2:
            var booth:=put(1013,-.467,.117,17)
            kit.curtain(booth,pose)
            kit.lights(booth,"Off")
            put(1014,1.871,.17,13)
            var rack:=put(1018,-2.926,.299,-18)
            kit.burst(rack,pose)
            put(1012,4.775,-.855)
            bank([779,776,774],-5.51,-2.632,2.73,1.632,14)
            put(929,-.338,-12.329)
        if which==3:
            put(1012,0,.73)
            put(1016,0,-2.229,13)
            for s in [-1,1]:
                put(1015,s*2.443,-2.18,-25*s)
                var pop:=put(1018,s*3.195,.479,-90*s)
                kit.burst(pop,pose)
            put(1013,-4.479,-1.215,53)
            put(929,0,-12.14)
        if which==4:
            var main:=street(626,false)
            routes.pickup(main,"Main",6.0-pose*2.946,210,.043,true)
            put(1019,0,0,0,.006)
            var kite:=put(1017,0,-2)
            kit.place_kite(kite,Vector3(-6.863,5.677,-.927),Basis(Vector3.UP,.585)*Basis(Vector3.BACK,.483))
            for side in [-1,1]:
                var pop:=put(1018,side*3.142,1.361,-84*side,.007)
                kit.burst(pop,clampf(pose*1.82,0,1))
                put(1014,side*4.538,2.642)
                put(1015,side*3.91,-.83,-24*side)
                bank([775,790,774],side*4.191,1.141,.85,3.191,9)


