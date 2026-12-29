## Wildlife scene studies. F6 on the scene or pass a view and --pose to pin a frame.
extends "res://inspection/diorama.gd"

const Wildlife := preload("res://inspection/animals.gd")
@export_enum("SleepyPass","Cavern","Canopy","Quayside","Thermal","Ruff","Pigeon","Airmail","PostHound","Marmalade","Swamp","Shoal","IceShelf","Cove","Lobsters","Reef","Coral","Shallows","Comets","NewTank","Runners","Caravan","Barranca","Acacia","Outback","Panda","Sett","Riverbank","Foxglove","Antlers","Acorn","Timber","Pasture","RuralPost","Paddock","Coop","Millpond","Buttercup","GentleCargo")
var view := "SleepyPass"
@export var demonstrate := true

const SHOTS := {
    "Cavern":[Vector3(.624,1.597,2.261),Vector3(.039,1.267,.024),17.728,"4a425c","766986"],
    "Canopy":[Vector3(1.167,2.469,3.046),Vector3(.054,1.176,.044),24.105,"6b8637","c1b55d"],
    "Quayside":[Vector3(1.3,1.068,2.391),Vector3(.505,.638,1.106),28.253,"2c7e89","5eb0c4"],
    "Thermal":[Vector3(1.126,3.163,3.314),Vector3(.13,1.753,.006),23.134,"2c7e89","5eb0c4"],
    "Ruff":[Vector3(1.14,1.151,2.35),Vector3(.047,.843,.063),18.242,"869046","c1b55d"],
    "Pigeon":[Vector3(.84,.437,1.721),Vector3(.0,.066,.013),15.68,"897650","bbaa88"],
    "Airmail":[Vector3(.46,2.384,2.143),Vector3(.023,1.081,.009),14.263,"7b9649","d2bc76"],
    "PostHound":[Vector3(2.03,1.091,3.011),Vector3(-.166,.422,.066),21.107,"83913e","d8b160"],
    "Marmalade":[Vector3(1.02,.677,2.173),Vector3(.02,.229,.071),20.651,"7b9138","eacc80"],
    "Swamp":[Vector3(1.612,1.337,4.833),Vector3(-.16,.053,.141),21.443,"316973","5ba292"],
    "Shoal":[Vector3(.93,1.79,5.472),Vector3(-.125,1.691,-.092),27.159,"000000","ffffff"],
    "IceShelf":[Vector3(.924,1.453,4.016),Vector3(-.028,.703,-.067),22.571,"42769a","6ac7e2"],
    "Cove":[Vector3(.261,.813,2.453),Vector3(.004,.243,-.011),25.792,"d9ae65","fff3a6"],
    "Lobsters":[Vector3(1.277,1.344,3.023),Vector3(-.094,.191,.013),26.551,"000000","ffffff"],
    "Reef":[Vector3(2.688,1.147,4.083),Vector3(.142,1.175,-.037),32.521,"000000","ffffff"],
    "Coral":[Vector3(-.588,1.194,2.782),Vector3(-.026,.266,.028),26.112,"000000","ffffff"],
    "Shallows":[Vector3(.735,1.492,3.087),Vector3(-.107,.964,-.07),22.956,"000000","ffffff"],
    "Comets":[Vector3(-.325,1.268,2.71),Vector3(0,.666,.01),25.238,"84aa61","e8c372"],
    "NewTank":[Vector3(-.971,1.317,4.248),Vector3(.11,.383,.021),30.372,"84aa61","e8c372"],
    "Runners":[Vector3(3.084,1.542,6.247),Vector3(.021,1.14,-.166),28.298,"c4a341","e6c771"],
    "Caravan":[Vector3(-4.216,1.671,5.731),Vector3(-.113,1.098,.019),26.968,"d89643","ebc877"],
    "Barranca":[Vector3(.87,.964,3.897),Vector3(.041,.749,-.029),28.737,"919a39","d6c16b"],
    "Acacia":[Vector3(2.243,2.573,11.411),Vector3(-.191,1.91,-.538),26.653,"ce9541","edc36b"],
    "Outback":[Vector3(-.86,1.121,4.311),Vector3(-.09,.932,-.056),31.567,"cc8345","e7bc6a"],
    "Panda":[Vector3(1.297,1.221,3.674),Vector3(.0,.671,-.03),29.912,"687b38","b0a34b"],
    "Sett":[Vector3(1.093,.417,2.59),Vector3(.044,.107,.08),21.713,"839244","c6ac53"],
    "Riverbank":[Vector3(2.096,.847,2.616),Vector3(.022,.306,-.145),24.211,"7da349","c4af66"],
    "Foxglove":[Vector3(2.214,1.034,3.887),Vector3(.131,.367,-.071),22.196,"739135","c6a84c"],
    "Antlers":[Vector3(2.921,2.147,9.391),Vector3(-.219,1.469,-.233),25.59,"739135","bbc05a"],
    "Acorn":[Vector3(-.574,.656,2.13),Vector3(.004,.277,.015),26.71,"979846","cf9a4b"],
    "Timber":[Vector3(-1.215,.811,4.031),Vector3(-.067,.621,-.034),26.312,"737942","d7ac63"],
    "Pasture":[Vector3(3.72,1.735,5.738),Vector3(-.085,.784,.076),28.818,"7c943e","c9b352"],
    "RuralPost":[Vector3(2.924,1.617,3.671),Vector3(-.107,.94,.111),29.429,"94a04d","d6b667"],
    "Paddock":[Vector3(-3.757,2.119,6.729),Vector3(-.135,.953,.192),29.728,"879843","cab456"],
    "Coop":[Vector3(-.486,.803,2.991),Vector3(.012,.362,-.035),23.189,"7b893d","cfb55c"],
    "Millpond":[Vector3(1.742,.907,3.251),Vector3(.001,.26,.018),25.643,"337879","5bae9a"],
    "SleepyPass":[Vector3(-1.135,2.486,8.527),Vector3(.881,1.493,-.379),28.833,"7d993c","c6b55f"],
    "GentleCargo":[Vector3(1.027,2.472,5.224),Vector3(-.162,1.803,1.116),26.763,"81a643","d9bb61"],
    "Buttercup":[Vector3(2.683,1.117,3.563),Vector3(3.815,.511,-.192),26.697,"7a983c","c3ba62"],
}
var animals: Wildlife
var seabed: ShaderMaterial
var residents := []
var tempo := 0.0

func visitor(id: int, x: float, z: float, yaw:=0.0, y=null, pace:=0.0) -> Node3D:
    var model := animals.animal(id)
    add_child(model)
    model.position = Vector3(x,ground if y==null else float(y),z)
    model.rotation_degrees.y = yaw
    join(model,pace)
    return model

func join(model: Node3D, pace:=0.0) -> void:
    var row := animals.record(model)
    residents.append([model,row,pace,model.transform,rng.randf()])
    sample(residents[-1],0)

func sample(spec: Array, seconds: float) -> void:
    var model: Node3D = spec[0]
    var row: Dictionary = spec[1]
    var delay: float = spec[4]
    var cycle := seconds*.27+pose
    if model.has_meta("slot"):
        animals.tank_pose(model,1.5+14.5*sin(cycle*TAU),cycle*2)
        return
    if int(row.id)==1021:
        animals.sleep_cycle(model,cycle)
        return
    var t := cycle+delay
    if row.has("stride") and spec[2]!=0:
        var metres := float(spec[2])*sin(t*TAU)
        animals.walk(model,metres)
        model.transform = spec[3].translated_local(Wildlife.stride_axis(row)*metres)
    if row.has("blinks"):
        for key: String in row.blinks:
            var offset:=0.19 if key=="JoeyEyes" else 0.0
            animals.blink(model,maxf(0,1-absf(fposmod(t+offset,.739)-.39)*55.0),key)
    if row.get("swimmer",false) and spec[2]!=0:
        var stroke:=Vector3(0.0,float(spec[2])*.16*sin(t*TAU*2),float(spec[2])*sin(t*TAU))
        model.transform=spec[3].translated_local(stroke)
    animals.cycle(model,t)
    if row.has("flight") and model.has_meta("flight"):
        var wing_time:=seconds*2.35+pose+float(model.get_meta("flight"))
        var extension:=1.0
        var altitude:=.096*float(row.size[1])*sin(TAU*(wing_time-.5))
        if model.has_meta("launch"):
            var open:=.5-.5*cos(TAU*cycle)
            extension=smoothstep(.116,.694,open)
            var lift:=smoothstep(.34,.989,open)
            altitude=(altitude+.516)*lift
        animals.flight(model,extension,wing_time)
        model.transform=spec[3].translated_local(Vector3(0,altitude,0))
    if row.get("airborne",false):
        model.transform=spec[3].translated_local(Vector3(.074*cos(t*TAU),-.043*sin(t*TAU*3),.216*sin(t*TAU)))
    if row.has("hop"):
        animals.hop(model,clampf((fposmod(cycle,1.0)-.2)*4,0.0,1.0),spec[3],false)
    if row.motion.has("Head") and not row.get("rhythm",{}).has("Head"):
        Motion.pose(model,row,"Head",sin(t*TAU)*11)
    if row.motion.has("Ear_L") and not row.get("rhythm",{}).has("Ear_L"):
        Motion.pose(model,row,"Ear_L",sin(t*TAU*3)*12.0)

func _process(delta: float) -> void:
    if not demonstrate:
        return
    tempo += delta
    if seabed:
        seabed.set_shader_parameter("beat",tempo)
    for spec in residents:
        sample(spec,tempo)

func _ready() -> void:
    var args := OS.get_cmdline_user_args()
    if args.size() and args[0] in SHOTS:
        view = args[0]
    if "--pose" in args:
        pose = clampf(args[args.find("--pose")+1].to_float(),0.0,1.0)
    if "--pose" in args or "--still" in args:
        demonstrate = false
    rng.seed = 381
    library = Library.new("--raw" not in args)
    kit = Street.new(library)
    animals = Wildlife.new(library)
    routes = Routes.new(library)
    forest = Nature.new(library)
    frame = SHOTS[view]
    night = at_night or "--night" in args
    match view:
        "Cavern": cavern()
        "Canopy": parrot()
        "Quayside": gulls()
        "Thermal": gulls(true)
        "Ruff": perch(1062)
        "Pigeon": depot()
        "Airmail": airmail()
        "PostHound": pets(0)
        "Marmalade": pets(1)
        "Swamp": marsh()
        "Shoal": reef(5)
        "IceShelf": ice()
        "Cove": reef(3)
        "Lobsters": reef(4)
        "Reef": reef(0)
        "Coral": reef(1)
        "Shallows": reef(2)
        "Comets": aquarium()
        "NewTank": aquarium()
        "Runners": safari(3)
        "Caravan": safari(4)
        "Barranca": safari(5)
        "Acacia": safari(0)
        "Outback": safari(1)
        "Panda": safari(2)
        "Sett": grove(4)
        "Riverbank": grove(5)
        "Foxglove": grove(0)
        "Antlers": grove(1)
        "Acorn": grove(2)
        "Timber": grove(3)
        "Pasture": farm(0)
        "RuralPost": farm(1)
        "Paddock": farm(2)
        "Coop": farm(3)
        "Millpond": pond()
        "SleepyPass","GentleCargo","Buttercup": delivery()
    await illuminate(view,ground,args)

func delivery() -> void:
    var lane := routes.segment(626)
    add_child(lane)
    for side in ["In","Out"]:
        var last:=lane
        for j in (1 if side=="In" else 4):
            var extension:=routes.segment(654 if j==2 else 626)
            add_child(extension)
            if not routes.snap(last,extension,side,"Out" if side=="In" else "In",true):
                push_error("Could not connect the approach to the covered bridge")
                extension.queue_free()
                return
            last=extension
    var truck := routes.pickup(lane,"Main",6.083,1021,.263)
    var slot := Wildlife.marker(truck,"Deck")
    join(animals.bind(slot.get_child(0),1021))
    visitor(1020,3.962,-.313,-54,ground,.182)
    put(575,7.995,-19.802,-28)
    put(831,-5.943,-76.915,-11,-12.391)
    put(831,-26.896,-69.521,53,-9.114)
    put(831,30.712,-64.879,-65,-13.045)
    for s in [-1,1]:
        for i in 6:
            put(680,-3.713 if s<0 else 5.451,5.723-i*6.0)
        for k in 14:
            var x: float = s*rng.randf_range(5.945,8.738)
            var z := 3.42-k*3.344
            if s<0 or z > -12.6 or z < -26.7:
                put([730,731,732,745,733][k%5],x,z,k*88.4)
            if k<9:
                var rock:=put(803 if k%2==0 else 802,s*rng.randf_range(6.31,8.77),z-1.741,k*71.16)
                rock.scale=Vector3.ONE*rng.randf_range(.199,.388)
                if k!=1:
                    bank([775,782,790,791,797,788],s*4.31,z, .693,1.944,7)
        bank([730,731,732,733,745],s*13.835,-36.22,6.113,9.32,19)
    put(831,1.745,-88.27,45,-9.874)
    bank([731,730,745],1.951,-65.6,11.82,1.472,14)
    put(745,-6.366,-9.275,234)
    put(764,6.433,2.852,39)
    put(802,4.983,-2.942,14).scale=Vector3.ONE*.316
    put(775,4.739,1.942,-39)
    put(782,4.918,.619,64)
    put(783,4.129,-1.539,31)
    put(790,3.628,-.797,6)



func farm(which: int) -> void:
    put(505,-7.18,-14.13,31)
    put(508,8.819,-10.511,-21)
    put(509,-12.35,-11.031,23)
    put(948,-.695,-7.725,13)
    put(746,-3.711,-9.79,62)
    put(737,5.587,-3.742,38)
    put(743,-6.438,-4.018,21)
    put(820,-32.411,-18.725)
    put(730,-15.198,-6.991,17)
    put(741,-22.79,-7.381)
    bank([730,731,745,746],1.831,-27.45,23.0,2.833,21)
    put(831,-1.238,-56.488,2,-9.49)
    for j in range(7):
        put(946,3.63*(j-3),-3.251)
    for s in [-1,1]:
        bank([775,777,790,791,788],s*3.33,-2.274,1.651,.346,17)
        bank([776,781,790,797,798],s*4.372,-1.715,1.106,1.877,12)
    put(951,-3.117,-1.367,41)
    match which:
        0:
            visitor(1022,-.827,-.221,51,ground,.262)
            visitor(1023,1.156,1.123,-37,ground,.163)
            visitor(1024,1.447,-.274,-31,ground,.149)
            put(940,.597,-1.863,-13)
        1:
            visitor(1027,.052,.0,-21,ground,.188)
            put(912,1.121,-1.569,11)
            put(738,2.789,-2.039)
            bank([775,779,790,791],.953,-1.663,.642,.316,8)
        2:
            visitor(1026,1.623,.397,-6,ground,.121)
            visitor(1025,-1.259,1.163,7,ground,.242)
            put(945,-.991,-1.078,39)
            put(943,-.621,-2.792,33)
            put(798,2.721,1.733,17)
        3:
            visitor(1024,.447,-.122,-33,ground,.098)
            visitor(1030,-.425,.122,22)
            put(950,-.276,-2.216,-24)
            put(775,-.727,-.473,-24)
            put(778,.926,-.481,44)
            bank([791,790,788],.193,-1.377,1.147,.217,9)

func pond() -> void:
    for i in range(3):
        var bird := visitor(1029 if i==0 else 1028,[-.645,.06,.651][i],[-.393,.565,-.253][i],[61,-44,-73][i])
        animals.waterline(bird,ground)
    for p in [Vector2(-1.024,.679),Vector2(.171,-1.292),Vector2(1.427,.415)]:
        put(855,p.x,p.y,p.y*37)
    put(856,-1.761,-.042, -57)
    put(856,1.056,-1.511,30)
    for i in range(5):
        put(858,-1.061+.668*i,-1.926,33*i)
    for s in [-1,1]:
        for j in 5:
            var reeds := put(794+j%2,s*rng.randf_range(2.536,3.729),-4.63+j*1.289,j*32)
            forest.waterline(reeds,ground)
    put(744,-4.681,-5.083)
    bank([794,795,787],0,-5.934,4.972,1.614,18)
    bank([802,803],1.951,-10.375,8.59,2.441,7)
    put(745,2.513,-7.185)


func grove(which: int) -> void:
    put(741,-11.231,-7.147,73)
    put(745,2.784,-4.951,-23)
    put(743,-2.456,-11.239,51)
    put(745,-9.82,-5.927,62)
    put(742,7.414,-7.109,-26)
    put(803,-4.261,-2.997,33)
    put(802,2.201,-6.113,19)
    bank([730,732,731,742,745],-3.76,-15.68,16.718,4.173,19)
    bank([762,764,768,797],-1.311,-6.023,7.01,2.202,24)
    bank([790,792,797,783],0,-2.372,5.705,.872,23)
    put(831,-12.302,-46.749,52,-4.345)
    for s in [-1,1]:
        bank([768,762,783,784,792],s*3.7,-1.792,.744,.964,9)
    match which:
        0:
            visitor(1032,-.624,-.067,4,ground,.142)
            visitor(1033,.76,.385,-22,ground,.124)
            put(832,1.038,-1.427,32)
            put(768,1.161,-1.181,56)
            put(784,-1.461,-.548)
            put(768,-1.613,-.435,25)
            put(783,-1.172,-.32,-28)
            put(790,-.813,1.267)
            bank([790,781,783],1.747,.252,.215,.479,7)
        1:
            visitor(1036,-1.453,-.536,39,ground,.223)
            visitor(1031,1.871,1.286,-26,ground,.209)
            put(762,3.428,1.365,56)
            put(783,2.625,1.566,-13)
            put(833,-4.693,1.071,14)
            put(768,-3.143,.459,33)
            put(784,1.105,-1.786,-19)
        2:
            visitor(1034,.081,.104,23)
            put(833,-1.318,-.956,17)
            put(768,-1.082,-.855,-29)
            put(762,1.812,-1.671,-31)
            bank([781,788,790],1.062,-.548,.096,.129,6)
            put(790,-.624,.071)
        3:
            visitor(1035,-.165,.026,31,ground,.21)
            put(839,-1.371,-1.682,38)
            put(763,1.623,-1.109)
            put(768,-1.651,.004,38)
            bank([783,782,790,792],1.192,-.473,.286,.818,13)
            put(784,-1.852,.341,26)


        4:
            visitor(1037,-.352,-.19,19,ground,.086)
            visitor(1038,.478,.486,-24,ground,.061)
            put(832,.853,-1.153,47)
            put(768,-1.649,-1.359,36)
            put(783,-.803,-.357,17)
            put(790,.937,.287)
            bank([785,788,790],1.264,.029,.091,.138,6)
        5:
            visitor(1039,-.041,-.068,11)
            put(745,-1.981,-2.762)
            put(795,.732,-1.728)
            put(795,1.721,-.927,43)
            put(787,-.926,-.917)
            put(835,-2.454,-2.172,-12)
            put(790,1.234,.18,21)
            put(801,-.923,.619,-21)
            bank([788,790,792],-.214,-1.923,1.783,.478,9)


func safari(which: int) -> void:
    if which==2:
        put(749,-2.824,-3.761)
        put(744,3.774,-6.29,14)
        put(736,1.724,-9.245)
        put(802,-1.215,-4.149,33)
        bank([748,745,746],-1.095,-17.029,15.164,3.478,14)
        bank([769,768,763],.041,-2.741,4.44,.424,8)
        for s in [-1,1]:
            put(768,s*1.514,-.976,49*s)
            bank([790,788,783],s*1.594,-.145,.249,.639,5)
        visitor(1043,.02,.006,-12)
        return
    put(756,-7.42,-6.691,-23)
    put(757,8.452,-9.172,53)
    put(756,1.746,-17.874,23)
    put(753,-12.353,-11.278,-1)
    put(756,13.532,-14.046,18)
    bank([756,758,748],-4.78,-31.124,36.941,3.654,12)
    put(826,-21.298,-55.47,29,-5.671)
    put(826,5.129,-42.017,-14,-9.728)
    put(802,-3.143,-7.185,46)
    put(804,2.12,-6.271,7)
    bank([797,846,792,792,774],.94,-6.528,8.91,2.037,24)
    for s in [-1,1]:
        bank([792,797,846],s*4.797,.722,1.051,2.348,12)
    if which==0:
        visitor(1040,1.934,.245,-31,ground,.155)
        visitor(1041,-1.565,-1.128,36,ground,.259)
    elif which==1:
        put(758,-1.837,-3.272,21)
        put(816,4.231,-3.947,57)
        visitor(1044,-.141,.048,5)
        bank([846,797,792],-.791,-2.829,1.785,.604,15)
        put(797,-1.258,.571,45)
        put(792,1.096,.087,-18)
        put(792,1.346,.374,9)


    elif which==3:
        visitor(1046,-1.528,.162,-7,ground,.316)
        visitor(1049,1.473,.324,-9,ground,.143)
        put(792,3.369,.813)
        put(797,-2.182,-1.969)
        put(792,-1.236,-1.555)
    elif which==4:
        visitor(1048,.126,-.068,9,ground,.121)
        put(826,32.196,-33.578,56,-7.136)
        put(847,6.527,-6.126,-8)
        put(758,-3.217,-7.619,22)
        put(846,2.426,-1.189)
        put(792,-2.335,-.561)
    elif which==5:
        visitor(1047,.036,-.124,-6,ground,.12)
        bank([788,792,790],.371,-1.796,2.146,.176,8)
        put(784,.916,-.791)
        put(792,-1.593,.323,27)
        put(946,-.52,-2.294,-18)
        put(945,-1.612,-1.971,-24)


func aquarium() -> void:
    var lane := street(626,false)
    var truck := routes.pickup(lane,"Main",6.038,303,.127)
    var tank := Wildlife.marker(truck,"Deck").get_child(0) as Node3D
    for slot in [1,2,3]:
        join(animals.stock(tank,slot))
    preload("res://inspection/liquid.gd").tilt(tank,library.assets[303],Vector2(.43,-.28))
    var origin := Motion.transform_in_asset(self,tank)
    frame = frame.duplicate()
    frame[0] = origin*frame[0]
    frame[1] = origin*frame[1]
    put(748,-6.433,-6.929,-56)
    put(748,6.182,-4.326,15)
    put(748,5.197,-13.122,31)
    put(746,5.053,-15.38,-32)
    put(828,13.846,-24.521,38)
    for s in [-1,1]:
        bank([769,790,794,775],s*4.169,-4.901,.491,7.35,17)
        put(748,s*5.011,5.147,-65)
        put(749,s*7.092,9.737,17)
        put(828,s*7.784,25.641)


func backdrop(which: String, env: Environment, mat: ShaderMaterial, sun: DirectionalLight3D, bounce: DirectionalLight3D) -> void:
    if which in ["Thermal","Swamp","Quayside"]:
        mat.set_shader_parameter("wet",true)
    if which=="Cavern":
        env.background_color=Color("3b396e")
        env.fog_light_color=Color("7568ad")
        env.fog_density=.037
        env.ambient_light_color=Color("b3abd9")
        env.ambient_light_energy=.588
        sun.light_color=Color("ffbf97")
        sun.light_energy=.317
        sun.position=Vector3(-1.924,1.83,2.541)
        sun.look_at(Vector3.ZERO)
        sun.directional_shadow_max_distance=7.0
        bounce.light_color=Color("9cd3ff")
        bounce.light_energy=.182
    if which not in ["Reef","Coral","Shallows","Cove","Lobsters","Shoal"]:
        return
    seabed=mat
    mat.shader=preload("res://inspection/reef.gdshader")
    mat.set_shader_parameter("beat",pose*2)
    env.background_color=Color("329baa")
    env.fog_light_color=Color("329baa")
    env.fog_density=.039 if which=="Reef" else .051
    env.fog_sky_affect=1.0
    env.ambient_light_color=Color("c1e1ef")
    env.ambient_light_energy=.692
    sun.light_color=Color("f8ffec")
    sun.light_energy=.312
    sun.position=Vector3(-2.147,5.318,4.549)
    sun.look_at(Vector3.ZERO)
    sun.directional_shadow_max_distance=13.0
    bounce.light_color=Color("65cde2")
    bounce.light_energy=.128

func reef(which: int) -> void:
    for s in [-1,1]:
        bank([802,803,804,810],s*6.913,-15.328,6.723,5.774,11)
        for i in range(11):
            var coral:=put(859 if i%3 else 857,s*rng.randf_range(2.629,8.421),-11.231+i*1.17,i*37)
            coral.scale=Vector3.ONE*rng.randf_range(.418,1.246)
    bank([857,859],.124,-7.661,4.924,.611,8)
    if which==0:
        visitor(1051,-.839,-.286,61,1.258,.591)
        visitor(1053,1.399,.834,-39,.429,.287)
        put(857,-.751,-4.169,41)
        put(859,-2.974,-.243,44)
        put(810,-4.291,-7.539,-15)
    elif which==1:
        visitor(1052,0,0,-4)
        put(859,-1.463,-1.99,23).scale=Vector3.ONE*.73
        put(857,1.837,-.866,28).scale=Vector3.ONE*.619
        put(802,-1.372,-3.476,-36)
        put(804,1.256,-2.884,23).scale=Vector3.ONE*.62
        put(859,.958,-1.079,-27).scale=Vector3.ONE*.186
    elif which==2:
        visitor(1053,.062,.079,-29,.781,.291)
        put(859,1.772,-1.601,71).scale=Vector3.ONE*.766
        put(857,-2.616,-.722,38)
        put(804,-4.941,-8.818,52).scale=Vector3.ONE*.629


    elif which==3:
        visitor(1054,.042,.0,-17,ground,.234)
        put(859,-1.639,-1.266,2).scale=Vector3.ONE*.571
        put(857,.817,-2.078,27).scale=Vector3.ONE*.381
        put(804,2.619,-3.281,63).scale=Vector3.ONE*.634
    elif which==4:
        visitor(1055,-.171,.003,6,ground,.075)
        put(802,-1.832,-2.497,24)
        put(859,1.272,-2.315,33).scale=Vector3.ONE*.764
        put(859,-1.311,-.323,36).scale=Vector3.ONE*.319
        put(857,1.807,-.283,54).scale=Vector3.ONE*.479


    elif which==5:
        visitor(1056,-.148,.003,-55,1.408,.281)
        visitor(1056,1.272,-2.061,-67,2.392,.361)
        put(859,-2.137,-1.742,53).scale=Vector3.ONE*.611
        put(857,2.524,-1.936,49).scale=Vector3.ONE*.647
        put(804,2.669,-6.283)

func ice() -> void:
    var main := put(850,.071,.0)
    forest.waterline(main,ground)
    var perch: Vector3=main.transform*Nature.point(forest.record(main),"Step_01")
    visitor(1057,-.328,.142,-18,perch.y)
    visitor(1042,.742,-.042,-26,perch.y,.117)
    for s in [-1,1]:
        for j in range(4):
            var ice_pack:=put(850,s*(j-1.38)*8.628,-10.849-8.109*(s+1),j*94*s)
            forest.waterline(ice_pack,ground)
            put(848,s*(j-1.494)*7.697,-11.714-8.442*(s+1),j*95*s,ground+.143)
    put(830,7.488,-28.729,8,ground)
    put(854,-6.711,-19.71,14,ground)
    put(831,-23.061,-41.127,61,-5.187)
    put(853,-1.633,-2.178,59,perch.y-.077).scale=Vector3.ONE*.715



func marsh() -> void:
    var croc:=visitor(1045,0,0,-36)
    animals.waterline(croc,ground)
    put(855,-1.58,.592,12)
    put(856,2.877,-1.223,68)
    put(858,-.346,-1.371,26)
    for s in [-1,1]:
        for i in 5:
            var reeds := put(794+i%2,s*rng.randf_range(2.175,3.729),-5.249+i*1.334,i*31)
            forest.waterline(reeds,ground)
    bank([794,795,787],0,-4.934,4.972,1.614,18)
    bank([802,803],1.951,-8.375,8.59,2.441,7)
    bank([754,755,756],.141,-12.03,10.57,1.364,11)
    put(744,-4.681,-6.083)

func pets(which: int) -> void:
    for s in [-1,1]:
        bank([776,781,790,798],s*3.372,-2.715,1.106,1.877,10)
        put(738,s*4.682,-4.147,57)
        put(746,s*3.888,-9.14,-64)
        put(509 if which==0 else 504,s*5.37,-12.88,25*s)
    put(743,.929,-17.872,22)
    if which==0:
        visitor(1058,.009,.018,-8,ground,.186)
        put(912,-1.109,-.27,11)
        put(946,-1.925,-2.111)
        put(946,1.705,-2.111)
        bank([775,779,790,791],-.461,-1.996,3.413,.373,11)
        put(775,1.334,.215)
        put(790,.984,.433)
    else:
        visitor(1059,.007,.016,-3)
        put(954,-1.708,-1.635,24)
        put(955,.714,-1.957,12)
        put(957,-.46,-.981,-9)
        put(791,.575,-.392)
        put(790,-.512,-.433,61)
        put(792,.927,.333,8).scale=Vector3.ONE*.32
        put(792,-.551,.11,11).scale=Vector3.ONE*.36



func fly(id: int,x: float,y: float,z: float,yaw: float=0,phase: float=0) -> Node3D:
    var body:=visitor(id,x,z,yaw,y)
    body.set_meta("flight",phase)
    sample(residents[-1],0)
    return body

func depot() -> void:
    visitor(1060,-.183,.043,12,ground,.054)
    visitor(1060,.201,-.023,-31,ground,.062)
    put(900,-.63,-.68,5)
    put(913,1.342,-1.311,-11)
    put(914,-2.498,-3.917,17)
    bank([775,791,777],1.61,-1.134,.307,.394,6)
    put(740,-2.33,-1.794,17)
    put(746,.324,-5.247,22)
    bank([790,798,775],1.04,-3.742,2.175,1.13,11)
    put(909,5.25,-6.715,54)

func airmail() -> void:
    fly(1060,.03,.877,-.031,-13,.422)
    put(914,-2.611,-4.321)
    put(913,1.435,-1.644)
    put(746,-3.412,-5.681,78)
    put(748,.696,-12.367,49)
    put(745,5.894,-6.487,53)
    bank([775,790,798],-.441,-1.882,2.074,.617,8)
    put(505,-5.376,-16.371,8)



func gulls(flying := false) -> void:
    if not flying:
        var pier:=put(969,0,0)
        pier.position.y=ground-.241
        var p:Vector3=pier.transform*Street.marker(pier,"Deck").position
        visitor(1061,.52,1.116,-21,p.y,.055)
        put(960,-1.373,1.083,0,p.y)
        put(967,-1.586,-1.119,0,p.y)
        put(964,-.111,-.654,12,p.y)
    else:
        fly(1061,.286,1.492,.531,-14,.513)
        fly(1061,-1.294,1.284,-1.093,21,.298)
        var pier:=put(969,-7.926,-4.191,57)
        pier.position.y=ground-.241
        put(961,2.892,-3.239,34)
        put(961,-1.779,-6.236,18)
    for x in range(5):
        put(802,-11.45+x*4.264,-12.578,x*44,ground-.777)
        put(803,-12.11+x*5.041,-15.777,x*48,ground-1.084)
    put(847,8.921,-15.738,47,-.557)
    put(748,5.743,-15.957,69)

func perch(id: int) -> void:
    var stump:=put(832,.013,-.041,47)
    stump.scale=Vector3.ONE*.837
    var p:Vector3=stump.transform*Nature.point(forest.record(stump),"Step_01")
    visitor(id,p.x,p.z,16,p.y)
    put(743,-4.218,-7.173)
    put(740,3.429,-4.075)
    put(745,-1.974,-5.371)
    put(733,1.392,-7.024)
    bank([732,737,745],0,-14.874,10.461,3.031,16)
    bank([763,765,787,775],-.921,-2.207,3.915,.683,14)
    for s in [-1,1]:
        put(768,s*1.253,.14,s*47)
        put(782,s*1.162,-.777)
        put(783,s*.967,-.443,s*39)



func cavern() -> void:
    visitor(1064,.009,.017,-2,1.243)
    visitor(1064,-1.136,-2.021,38,1.491)
    visitor(1064,.078,-2.272,-12,.616)
    put(829,.0,-6.478)
    for s in [-1,1]:
        bank([802,804,810],s*5.647,-5.89,1.181,4.649,9)
        put(808,s*1.313,-.857,s*43).scale=Vector3.ONE*.402
        put(809,s*1.985,-2.469,s*53).scale=Vector3.ONE*.547
        put(811,s*2.562,-3.79).scale=Vector3.ONE*.483
    var purple:=OmniLight3D.new()
    purple.light_color=Color("a767fc")
    purple.light_energy=.563
    purple.position=Vector3(-.139,.461,-1.324)
    purple.omni_range=2.42
    add_child(purple)

func parrot() -> void:
    perch(1063)
    var macaw: Node3D=residents[-1][0]
    macaw.set_meta("launch",true)
    macaw.set_meta("flight",.536)
    sample(residents[-1],0)

