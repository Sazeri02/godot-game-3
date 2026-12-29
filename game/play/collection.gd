## One model on the gallery floor, in metres, looking along +Z.
## The caller owns time, input, sound, camera and lighting. There are no timers.
## 'bounds' is the centred catalogue box. 'framing_bounds' also allows for the
## reach of moving assemblies. Both are in this node's local coordinates.
##
## Add a Collection instance to the studio and call exhibit(db, key). A true
## result replaces the old model immediately. Feed sample(seconds) the absolute
## gallery clock each frame. The scene pauses when the clock stops.
##
## Hide the demonstration button if action_label() is empty. perform() returns
## true only when it starts an action. False means no action, a take still in
## progress, or an unavailable model. The caller can play its cue on true.
## Repeat presses do not interrupt an ongoing gesture or equipment cycle.
##
## Start at recommended_view() in degrees, usually 28° from +Z and 18° up.
## For rear doors, tailgates and side ramps, recommended_view(true) faces the
## mechanism. Fit all eight corners of framing_bounds, aiming at its centre.
## At 34° vertical FOV allow about 76% of frame height and 59% of frame width.
## Set near and far planes relative to the exhibit size, from tiny accessories
## to whole bridges. Use bounds for the catalogue dimensions.
extends Node3D

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Nature := preload("res://inspection/nature.gd")
const Street := preload("res://inspection/street.gd")
const Animals := preload("res://inspection/animals.gd")
const People := preload("res://inspection/people.gd")
const Traffic := preload("res://inspection/traffic.gd")
const Hazards := preload("res://inspection/hazards.gd")
const Landmarks := preload("res://inspection/landmarks.gd")
const Keepsakes := preload("res://inspection/keepsakes.gd")
const Wreckage := preload("res://inspection/wreckage.gd")
const Logistics := preload("res://inspection/logistics.gd")

var bounds: AABB
var framing_bounds: AABB
var model: Node3D
var id := 0

var _db: Library
var _nature: Nature
var _street: Street
var _animals: Animals
var _people: People
var _traffic: Traffic
var _hazards: Hazards
var _landmarks: Landmarks
var _prizes: Keepsakes
var _debris: Wreckage
var _docks: Logistics

var _row: Dictionary
var _home: Transform3D
var _intact: Node3D
var _motion: Dictionary
var _free: Array[String] = []
var _stops: Array[String] = []
var _signal_lens: StandardMaterial3D
var _footprints: Array[Dictionary] = []
var _floor_shift := 0.0
var _prior_y := 0.0
var _follow_floor := false
var _label := ""
var _duration := 2.8
var _last := 0.0
var _start := INF
var _runs := 0
var _u := 0.0
var _cue := 0.0
var _turns := 0.0


func _use_library(db: Library) -> void:
    if db == _db:
        return
    _db = db
    _nature = Nature.new(db)
    _street = Street.new(db)
    _animals = Animals.new(db)
    _people = People.new(db)
    _traffic = Traffic.new(db)
    _hazards = Hazards.new(db)
    _landmarks = Landmarks.new(db)
    _prizes = Keepsakes.new(db)
    _debris = Wreckage.new(db)
    _docks = Logistics.new(db)


func _instance(entry: Dictionary, key: int) -> Node3D:
    match entry.book:
        "nature":
            if entry.has("foliage"):
                return _nature.batch(key, [Transform3D.IDENTITY], false, true, key)
            return _nature.plant(key)
        "street":
            return _street.prop(key)
        "animals":
            return _animals.animal(key)
        "people":
            if entry.has("avatar_scale"):
                return _people.person(key)
        "traffic":
            return _traffic.spawn(key)
        "landmarks":
            return _landmarks.site(key)
        "keepsakes":
            return _prizes.spawn(key)
        "wreckage":
            return _debris.spawn(int(entry.replaces))
        "logistics":
            return _docks.station(key)
    var node := _db.instance(key)
    if node and entry.book == "routes":
        node.set_meta("route_id", key)
    if node and entry.book == "hazards":
        # Bind the existing parts only. The studio owns all its lights.
        node.set_meta("hazard_id", key)
        node.set_meta("hazard_lit", false)
    return node


static func _floor(entry: Dictionary) -> Vector3:
    var low := Library.vector(entry.minimum)
    var high := Library.vector(entry.maximum)
    return Vector3(-(low.x + high.x) * .5, -low.y, -(low.z + high.z) * .5)


## A failed selection leaves the current exhibit intact.
func exhibit(db: Library, key: int) -> bool:
    if db == null or not db.assets.has(key):
        return false
    var next: Dictionary = db.assets[key]
    var previous := _db
    _use_library(db)
    var candidate := _instance(next, key)
    if not candidate:
        if previous:
            _use_library(previous)
        return false
    if is_instance_valid(_intact):
        _intact.free()
    _intact = null
    if is_instance_valid(model):
        model.free()
    model = candidate
    id = key
    _row = next
    _motion = _row.get("motion", {})
    _home = Transform3D(Basis.IDENTITY, _floor(_row))
    model.transform = _home
    add_child(model)
    if _row.book == "keepsakes":
        var socket := Library.vector(_row.anchors[_row.display_socket])
        model.set_meta("keepsake_surface", _home.translated_local(socket))
    bounds = AABB(_home.origin + Library.vector(_row.minimum),
        Library.vector(_row.maximum) - Library.vector(_row.minimum))
    _drivers()
    _label = _action()
    _duration = _length_seconds()
    _last = 0.0
    _start = INF
    _runs = 0
    _floor_shift = 0.0
    _supports()
    _frame()
    sample(0.0)
    return true


## A driver may move several other pivots. Directly driving those followers
## would break gear ratios, cables, opposing doors and scissor linkages.
func _drivers() -> void:
    _free.clear()
    _stops.clear()
    var linked := {}
    for group: Dictionary in _row.get("drive_ratios", {}).values():
        for key in group:
            linked[key] = true
    for link: Dictionary in _row.get("deploy", []):
        linked[link.part] = true
    for key in _row.get("linked_only", []):
        linked[key] = true
    for key: String in _motion:
        if linked.has(key):
            continue
        if _motion[key].range == null:
            _free.append(key)
        else:
            _stops.append(key)


## Suggested view only. +X yaw is measured from local +Z towards +X.
func recommended_view(demo := false) -> Vector2:
    var normal := Vector2(28, 18)
    if not is_instance_valid(model):
        return normal
    if demo:
        if id in [1,3,4,5,6,7,9,14,17,18,19,21,22,70,74,77,82,83,86,91,1160,1161,1162,1163,1176]:
            return Vector2(141, 24)
        if id in [10,11,23,71,84,92,1170,1175,1177,1182]:
            return Vector2(64, 21)
        if id in [1149, 1142]:
            return Vector2(156,16)
    if id in [1234,1255,1323]:
        return Vector2(62, 20)
    if id in [1364, 1366, 1386, 1387]:
        return Vector2(23, 34)
    if id == 1389:
        return Vector2(16, 11)
    if _row.get("display") == "wall" or _row.family in ["signs","dispatch"]:
        return Vector2(14, 10)
    if _row.family == "wheels":
        return Vector2(53, 16)
    if _row.book == "routes":
        return Vector2(31, 39)
    if _row.book == "wreckage" or bounds.size.y < maxf(bounds.size.x,bounds.size.z) * .24:
        return Vector2(28, 34)
    if _row.book == "people" and _row.has("avatar_scale"):
        return Vector2(18, 12)
    return normal


func action_label() -> String:
    return _label


## Play a single take. A second click during the take cannot snap a moving
## crane or a character back to the beginning of the clip.
func perform() -> bool:
    if not is_instance_valid(model) or _label.is_empty() or (_runs > 0 and _last < _start + _duration):
        return false
    if _row.book == "wreckage" and not _intact:
        _intact = _db.instance(int(_row.replaces))
        if not _intact:
            return false
        add_child(_intact)
    _start = _last
    _runs += 1
    sample(_last)
    return true


## Absolute time since the studio clock started. Sampling the same time twice
## produces the same pose, including when the caller skips or reverses frames.
func sample(seconds: float) -> void:
    if not is_instance_valid(model) or not is_finite(seconds):
        return
    if _floor_shift != 0.0:
        model.position.y = _prior_y
        _floor_shift = 0.0
    _last = seconds
    _u = clampf((seconds - _start) / _duration, 0.0, 1.0)
    _cue = _window(_u)
    _turns = maxi(0, _runs - 1) + smoothstep(0.0, 1.0, _u)
    match _row.book:
        "vehicles": _vehicle(seconds)
        "parts": _part(seconds)
        "cargo": _cargo(seconds)
        "workshop": _shop(seconds)
        "buildings": _building(seconds)
        "routes": _road(seconds)
        "nature": _plant(seconds)
        "street": _prop(seconds)
        "animals": _animal(seconds)
        "people": _person(seconds)
        "traffic": _vehicle_traffic(seconds)
        "hazards": _obstacle(seconds)
        "landmarks": _site(seconds)
        "keepsakes": _prize(seconds)
        "wreckage": _impact(seconds)
        "logistics": _station()
    if not _footprints.is_empty():
        _ground()


static func _window(q: float, rise := .32, fall := .64) -> float:
    return smoothstep(0.0, rise, q) - smoothstep(fall, 1.0, q)


func _between(start: float, end: float) -> float:
    return clampf((_u - start) / (end - start), 0.0, 1.0)


func _pose(key: String, value: float) -> void:
    Motion.pose(model, _row, key, value)


func _limit(key: String, amount: float) -> void:
    var endpoints: Array = _motion[key].range
    var a := float(endpoints[0])
    var b := float(endpoints[1])
    _pose(key, (a if absf(a) > absf(b) else b) * amount)


func _extend(amount: float) -> void:
    for key in _stops:
        _limit(key, amount)


func _spin(degrees: float) -> void:
    for key in _free:
        _pose(key, degrees)


func _clock(t: float) -> void:
    for key in _free:
        if "Hour" in key:
            _pose(key, -t / 120.0)
        elif "Minute" in key:
            _pose(key, -t * .1)
        elif "Second" in key:
            _pose(key, -floorf(t) * 6.0)


## On a shelf, a detached suspension arm, awning or bat can swing below
## its rest plane. Cache just the contact meshes. A transformed box alone
## lifts round tires off the floor as its corners turn beneath the tread.
const CONTACTS := {
    8:["Wheel_L1","Steer_L"], 12:["Wheel_L2"], 13:["Wheel_L2"], 53:["Arm"], 54:["Sway"],
    105:["Claw_A","Claw_B"], 106:["Drum"], 138:["Leaf"], 139:["Swing"],
    161:["Roll","Pitch"], 420:["Lead"], 431:["Lever"], 445:["Bell"],
    478:["Pendulum"], 610:["Shade"], 719:["Float_0","Float_1","Float_2","Float_3"],
    1051:["Flipper_L","Flipper_R"], 1053:["Front_L","Front_R","Back_L","Back_R"],
    1056:["Flipper_L","Flipper_R"], 1064:["Wing_L","Wing_R","Heel_L","Heel_R","Tail"], 1122:["Goggles"],
    1146:["Bell_L","Bell_R"], 1149:["CaseLid","Guitar"], 1192:["FrontWheel0","RearWheel0"],
    1237:["Stop0","Stop1"], 1239:["Loose0","Loose1","Loose2","Loose3"],
    1241:["Bale1","Bale2"], 1247:["Net"], 1249:["Dinghy"], 1263:["Flux"],
    1374:["Hull"], 1375:["Hull"], 1376:["Hull"],
}


func _supports() -> void:
    _footprints.clear()
    var keys: Array = CONTACTS.get(id, []).duplicate()
    _follow_floor = id in [
        53,104,105,109,154,155,156,158,165,171,194,423,436,445,478,
        968,976,1149,1247,1249,1252,1259,
    ] or (_row.family == "wheels" and _motion.has("Spin"))
    if _row.has("avatar_scale"):
        keys = ["Foot_L","Foot_R"]
    if id == 1265:
        for i in 20:
            keys.append("Tread%02d" % i)
    if not _follow_floor and keys.is_empty():
        return
    for part: MeshInstance3D in model.find_children("*","MeshInstance3D",true,false):
        if not part.mesh or (not _follow_floor and str(part.name) not in keys):
            continue
        var points := PackedVector3Array()
        for slot in part.mesh.get_surface_count():
            points.append_array(part.mesh.surface_get_arrays(slot)[Mesh.ARRAY_VERTEX])
        if not points.is_empty():
            _footprints.append({"part":part,"points":points})


func _ground() -> void:
    var lift := -INF if _follow_floor else .0
    for support in _footprints:
        var part: MeshInstance3D = support.part
        var pose := Motion.transform_in_asset(self, part)
        if (pose * part.get_aabb()).position.y >= -lift:
            continue
        var down := -pose.basis.transposed().y
        var lowest := lift + pose.origin.y
        var points: PackedVector3Array = support.points
        for p in points:
            lowest = maxf(lowest, p.dot(down))
        lift = maxf(lift, lowest - pose.origin.y)
    if is_finite(lift) and absf(lift) > .00002:
        _prior_y = model.position.y
        _floor_shift = lift
        model.position.y += lift


## Measure a few poses when changing exhibits, never in the playback loop.
## Use the visual nodes so nested hinges and angled booms count at full reach.
func _frame() -> void:
    framing_bounds = bounds
    if _row.has("foliage"):
        var sway := float(_row.foliage.sway)
        framing_bounds.position -= Vector3(sway, 0, sway)
        framing_bounds.size += Vector3(2 * sway, 0, 2 * sway)
        return
    if _row.book == "wreckage":
        var item: Dictionary = _db.assets[int(_row.replaces)]
        var size := Library.vector(item.size)
        var lift := _drop(item)
        framing_bounds = bounds.merge(AABB(Vector3(-.5 * size.x, 0, -.5 * size.z),
            size + Vector3.UP * lift))
        return
    if _motion.is_empty() and not _row.has("confetti") and not _row.has("rock_radius") and _row.get("display") != "mirror":
        return
    var meshes := model.find_children("*", "MeshInstance3D", true, false)
    _start = 0.0
    _runs = 1
    var phases := [0.0, .168, .259, .332, .404, .5, .603, .733, .847]
    if id in [154,194,197,209,420,436,1000,1234,1237,1239,1255,1348,1323,1060,1061,1062,1063,1364]:
        for i in 19:
            phases.append((i + .5)/19.0)
        phases.append_array([1.5, 2.8, 4.0, 5.1, 6.72, 9.12, 14.8])
        if id == 1255:
            phases.append_array([.84, .856, .865, .871, .879, .888, .898, .912])
    for phase in phases:
        sample(phase * _duration)
        for part: MeshInstance3D in meshes:
            if part.visible and part.mesh:
                var local := Motion.transform_in_asset(self, part)
                framing_bounds = framing_bounds.merge(local * part.get_aabb())
    # Rotate the round wheel around its measured axle instead of a square
    # footprint. Its width stays fixed and the tread turns in the YZ plane.
    if id in [197,209,1000,1323]:
        # A wind direction or long mooring cycle may reverse outside this take.
        var other := framing_bounds
        other.position.x = -other.end.x
        framing_bounds = framing_bounds.merge(other)
        if id == 1323:
            framing_bounds = framing_bounds.grow(.275)
    if _row.family == "wheels" and id != 36:
        framing_bounds = bounds.grow(bounds.size.y * .021)
    if framing_bounds.position.y < .0:
        framing_bounds.size.y += framing_bounds.position.y
        framing_bounds.position.y = .0
    _start = INF
    _runs = 0
    _floor_shift = 0.0
    Motion.reset(model)
    model.transform = _home
    if id == 982:
        model.set_meta("fold_lift", 0.0)


# Pressing the button should reveal something specific to the object. Pieces
# without an authored movement, signal, light or wind response remain still.
const DEMOS := {
    2:"Steer the trike", 5:"Open rear doors", 6:"Slide out skids",
    10:"Work the tow boom", 11:"Extend the crane", 14:"Open freezer",
    15:"Spin propellers", 16:"Lift the blade", 18:"Roll up shutter",
    20:"Raise forks", 22:"Lower ramps", 23:"Tip the bed", 24:"Fire up jets",
    53:"Flex wishbone", 54:"Twist torsion bar", 64:"Turn valves",
    69:"Drop the sides", 70:"Open rack", 71:"Tip the bed", 74:"Open gates",
    76:"Lift retaining bars", 77:"Extend tray", 80:"Deploy ramps", 81:"Spin bed",
    82:"Lower gate", 83:"Open doors", 84:"Tilt bed", 85:"Open door",
    86:"Lower ramp", 87:"Turn winch", 88:"Lower stand", 89:"Turn valve",
    90:"Lower jacks", 91:"Open doors", 92:"Dump load", 93:"Fold roof",
    94:"Turn reel", 96:"Swing the jib", 97:"Raise the boom", 98:"Spread forks",
    99:"Unfold lift", 100:"Swing davit", 102:"Raise table", 103:"Traverse hook",
    104:"Curl bucket", 105:"Open grapple", 113:"Pull chain", 114:"Pull latch",
    118:"Remove pin", 119:"Tilt eye", 120:"Throw lever", 122:"Open buckle",
    125:"Extend foot", 130:"Extend spar", 137:"Turn plate", 138:"Fold hinge",
    139:"Raise arm", 140:"Extend frame", 145:"Lift cover", 146:"Open drawers",
    147:"Check filler", 148:"Open gate", 151:"Unlock safe", 152:"Fold sides",
    153:"Tip hopper", 154:"Retract jack", 155:"Retract foot", 156:"Fold leg",
    158:"Extend foot", 160:"Lift ballast", 161:"Test balance", 165:"Lift blade",
    171:"Unfold step", 173:"Aim bar", 175:"Sweep beam", 176:"Lift handle",
    178:"Fold panels", 179:"Tilt camera", 180:"Catch a gust", 182:"Release spring",
    183:"Fold wings", 184:"Catch a gust", 185:"Flip switch", 187:"Spin gyro",
    188:"Pull lever", 189:"Reach and grip", 191:"Compress cushion",
    194:"Lower ramp", 197:"Turn vane", 198:"Tilt visor", 200:"Nudge duck",
    202:"Wiggle ears", 205:"Swing tassels", 206:"Ring bell", 209:"Catch a gust",

    210:"Wobble the cake", 211:"Cut a wedge", 214:"Jiggle", 215:"Tip kettle",
    216:"Bounce the pies", 219:"Flicker", 226:"Open box", 227:"Lift handle",
    230:"Close lid", 231:"Open wardrobe", 234:"Open drawers", 235:"Wind ahead",
    241:"Bounce stack", 242:"Tilt mirror", 245:"Roll back desk", 246:"Swing chandelier",
    249:"Tilt mirror", 251:"Pull cord", 252:"Lift the lid", 254:"Spin stars",
    258:"Swirl snow", 263:"Pop the lids", 264:"Lift top tray", 265:"Lift hive roof",
    269:"Work the press", 271:"Lower ramp", 280:"Lift barrow", 285:"Split blocks",
    287:"Turn reel", 290:"Cut a pass", 291:"Drill", 292:"Pour cement",
    293:"Turn valves", 294:"Open firedoor", 295:"Spin valve", 300:"Move fence",
    301:"Stamp", 303:"Startle fish", 304:"Turn tap", 307:"Turn tap",
    310:"Startle fish", 311:"Heat lamp", 312:"Rock the duck", 320:"Spin wheel",
    322:"Spin core", 323:"Turn valve", 326:"Open door", 329:"Catch a gust",
    330:"Sweep beacon", 333:"Aim telescope", 334:"Snap jaws", 335:"Gallop",
    336:"Open doors", 338:"Aim dish", 343:"Open chest", 347:"Swing gong",
    349:"Unroll silk", 350:"Aim telescope", 351:"Scan terrain", 352:"Wave",
    353:"Lift guard", 354:"Change lens", 358:"Shake sensors", 359:"Speed up orbit",
    360:"Open portals", 361:"Hatch egg", 362:"Swing lantern", 364:"Spin crystal",
    365:"Snap jaws", 367:"Tilt mirror", 368:"Bob cauldron", 369:"Jump ahead",
    373:"Pop the toast", 376:"Ride the bull", 379:"Aim cannon", 380:"Open door",
    381:"Ring bell", 382:"Reel in", 383:"Snap jaws", 388:"Loop the loop",

    390:"Open barn", 394:"Fold doors", 401:"Raise shutter", 405:"Open drawers",
    407:"Open drawers", 408:"Lift tire", 410:"Slide out bins", 411:"Open lockers",
    413:"Open drawers", 414:"Open cabinet", 415:"Open toolbox", 420:"Turn vise",
    421:"Adjust jaws", 422:"Flip ratchet", 423:"Squeeze handles", 424:"Adjust jaws",
    425:"Tighten blade", 427:"Eject battery", 428:"Press lock", 429:"Set torque",
    430:"Twist regulator", 431:"Squeeze trigger", 432:"Pump oil", 433:"Wind reel",
    434:"Flip filter", 435:"Tilt bubbles", 436:"Turn screw", 437:"Raise lift",
    438:"Lift platform", 439:"Raise boom", 440:"Pump jack", 441:"Change tire",
    442:"Turn tap", 443:"Lower drill", 444:"Lift guards", 445:"Swing lamp",
    446:"Aim lamp", 448:"Raise wick", 450:"Turn hook", 451:"Raise seat",
    453:"Open drawers", 455:"Turn taps", 456:"Pull filter", 460:"Nudge pin",
    461:"Nudge pin", 462:"Nudge pin", 469:"Remove cap", 471:"Lift handle",
    473:"Bounce springs", 476:"Tune radio", 478:"Wind ahead",

    509:"Release grain", 515:"Open feeders", 532:"Start brushes", 564:"Run lift",
    579:"Open first aid", 583:"Aim telescope", 584:"Tilt dishes", 587:"Cycle airlock",
    589:"Ring school bell", 590:"Open bays", 602:"Ring bell", 604:"Turn aerial",
    608:"Open shutters", 609:"Open porthole", 610:"Fold awning",
    679:"Run fans", 685:"Swing gate", 686:"Turn slats", 689:"Test cushion",
    693:"Switch track", 694:"Lower barriers", 696:"Switch signals", 699:"Weigh load",
    707:"Lift dock plate", 717:"Lower ramp", 718:"Lift aprons", 719:"Make waves",
    721:"Turn reel", 729:"Turn arrow", 845:"Roll",

    879:"Turn arrow", 884:"Switch signals", 885:"Switch signals", 886:"Tilt light",
    894:"Turn valve", 895:"Open cabinet", 896:"Open cabinet", 897:"Lift grate",
    898:"Turn tap", 899:"Wind meter", 904:"Print ticket", 905:"Wind ahead",
    906:"Open door", 912:"Check mail", 914:"Open lockers", 915:"Lift window",
    917:"Open lid", 919:"Open lid", 920:"Test fountain", 922:"Push swings",
    924:"Play seesaw", 928:"Raise bucket", 930:"Turn pedals", 933:"Slide out tray",
    934:"Turn wheels", 936:"Turn wheels", 939:"Tip scales", 942:"Pump handle",
    944:"Lower tailboard", 947:"Open chute", 948:"Catch a gust", 949:"Check hive",
    950:"Unroll bale", 964:"Open hatch", 966:"Change tide", 968:"Reel in",
    969:"Fill tank", 972:"Aim blower", 976:"Lift safety bar", 977:"Open cache",
    982:"Fold chair", 983:"Lift grill lid", 984:"Lift handle", 985:"Rock hammock",
    987:"Lower sack", 991:"Turn wheels", 992:"Run pump", 994:"Turn valve",
    995:"Catch a gust", 998:"Swing doors", 999:"Wash ore", 1000:"Track sun",
    1001:"Catch a gust", 1002:"Test console", 1003:"Sweep radar", 1004:"Pull handle",
    1006:"Turn valves", 1007:"Test scanner", 1008:"Ring bell", 1013:"Open curtain",
    1014:"Catch a gust", 1015:"Test speaker", 1016:"Beat drum", 1018:"Fire confetti",

    1021:"Stir in sleep", 1030:"Twitch ears", 1034:"Nibble", 1039:"Gnaw branch",
    1043:"Raise paws", 1044:"Hop", 1045:"Snap jaws", 1052:"Wave tentacles",
    1057:"Clap flippers", 1059:"Play with fish", 1064:"Flap wings",
    1094:"Skate", 1110:"Drumroll", 1111:"Juggle faster", 1122:"Lift goggles",
    1131:"Tune radio", 1133:"Turn sign", 1134:"Wave flag", 1135:"Focus lens",
    1140:"Lift lid", 1142:"Check mail", 1144:"Turn valves", 1145:"Lift strap",
    1146:"Tilt jets", 1147:"Pull ripcord", 1149:"Open guitar case",

    1150:"Open sunroof", 1159:"Rattle cans", 1164:"Open serving hatch",
    1166:"Make a stop", 1168:"Raise poles", 1169:"Unfold shade",
    1170:"Extend ladder", 1171:"Run brushes", 1172:"Compact refuse",
    1173:"Swing chute", 1175:"Raise tow boom", 1176:"Lower ramp", 1177:"Lift basket",
    1178:"Raise plow", 1181:"Unload grain", 1182:"Dig", 1183:"Lift blade",
    1185:"Raise bucket", 1187:"Lift pin", 1188:"Dig", 1189:"Move grapple",
    1190:"Open top box", 1195:"Reel in net", 1196:"Steer outboard",
    1197:"Pedal", 1198:"Turn capstan", 1199:"Tack", 1200:"Aim searchlight",
    1201:"Bank left", 1202:"Swing ballast", 1203:"Open doors", 1204:"Open doors",

    1215:"Lower barrier", 1216:"Raise span", 1217:"Swing bridge", 1218:"Tip bridge",
    1219:"Lift span", 1220:"Turn deck", 1221:"Raise shutter", 1222:"Retract posts",
    1223:"Open gate", 1224:"Lift chain", 1225:"Run belt", 1226:"Move magnet",
    1227:"Run shear", 1228:"Tip bucket", 1229:"Stamp", 1230:"Turn wheel",
    1231:"Move pipe", 1232:"Run lift", 1233:"Start wash", 1234:"Swing ball",
    1235:"Roll", 1236:"Tip tree", 1237:"Release logs", 1239:"Spill apples",
    1240:"Rockfall", 1241:"Roll", 1244:"Whirl", 1245:"Open lock",
    1246:"Burst pipe", 1247:"Move boom", 1248:"Rock buoy", 1249:"Make waves",
    1250:"Lift barrier", 1251:"Run cutter", 1252:"Roll", 1253:"Break ice",
    1254:"Rock ice", 1255:"Fire popcorn", 1256:"Spin arms", 1257:"Swing mallet",
    1258:"Bump", 1259:"Roll", 1260:"Launch", 1261:"Spin magnet",
    1262:"Run fan", 1263:"Spin rings", 1264:"Tilt mirror", 1265:"Mill road",
    1266:"Pop cover", 1267:"Raise flag", 1268:"Open kettle", 1269:"Tip plate",

    1270:"Ring bells", 1272:"Raise shutter", 1273:"Catch a gust", 1274:"Run wheel",
    1276:"Lift portcullis", 1278:"Send log", 1279:"Raise sluices", 1284:"Open curtains",
    1287:"Ring bells", 1289:"Spout water", 1290:"Run hoist", 1296:"Wave flag",
    1297:"Set sled moving", 1298:"Wake the yeti", 1303:"Run lift", 1307:"Snap jaws",
    1311:"Send monorail", 1312:"Flip lap board", 1316:"Raise lift",
    1317:"Launch rocket", 1319:"Aim dishes", 1322:"Open hatch", 1323:"Fly airship",
    1325:"Spin cake", 1326:"Nod off", 1329:"Turn wheel", 1330:"Tip scales",
    1331:"Wind ahead", 1332:"Lift parcel", 1335:"Wind music box", 1336:"Ring bell",
    1340:"Take bearing", 1341:"Call cuckoo", 1344:"Spin spur", 1345:"Raise pole",
    1347:"Wave", 1348:"Speed up orbit", 1349:"Wind ahead", 1357:"Swing keys",
    1360:"Look around", 1361:"Run engine", 1363:"Warm lamp", 1364:"Launch ball",
    1365:"Turn crank", 1366:"Next slide", 1368:"Wind mouse", 1369:"Wave paw",
    1370:"Nudge bear", 1371:"Wave flipper", 1372:"Turn compass", 1374:"Swing dice",
    1375:"Swing fox", 1376:"Swing peel", 1378:"Rock boat", 1379:"Sway blossom",
    1381:"Rock chair", 1382:"Pull lever", 1383:"Spin record", 1384:"Open flap",
    1385:"Move stick", 1387:"Cue record", 1388:"Roll film", 1389:"Startle fish",
}

const STATION_DEMOS := [
    "Turn cake stand", "Ring bell", "Fill tank", "Run belt", "Open dairy hatch",
    "Release timber", "Sort mail", "Run lift", "Slide pallet", "Swing sling",
    "Move cradle", "Ride gondola", "Turn lock", "Weigh load", "Pull winch",
    "Tilt recovery bed", "Run rinse", "Slide out tray", "Pump fuel", "Call for help",
    "Turn wedding dais",
]


func _action() -> String:
    if DEMOS.has(id):
        return DEMOS[id]
    match _row.book:
        "vehicles":
            return "Lower tailgate" if _motion.has("Tailgate") else "Turn wheels"
        "parts":
            if _motion.is_empty():
                return ""
            match _row.family:
                "wheels": return "Spin wheel"
                "suspension": return "Compress spring"
                "power": return "Rev engine"
                "rigging": return "Wind cable"
                _: return "Spin up"
        "cargo", "workshop":
            return "" if _motion.is_empty() else "Spin up"
        "buildings", "landmarks":
            for passage: Dictionary in _row.get("passages", {}).values():
                if passage.has("driver"):
                    return "Open bays" if passage.get("kind") == "vehicle" else "Open doors"
            return "Spin up" if _row.book == "buildings" and not _free.is_empty() else ""
        "nature": return "Catch a gust" if _row.has("foliage") else ""
        "street": return "Test lamps" if _row.has("bulbs") else ""
        "animals":
            if _row.has("flight"): return "Stretch wings"
            if _row.has("swimmer"): return "Swim"
            if _row.has("stride"): return "Walk"
        "people":
            if _row.has("avatar_scale"):
                for hand: Dictionary in _row.grasp.values():
                    if hand.pose == "wave": return "Wave"
                    if hand.pose == "cheer": return "Cheer"
                return "Walk"
        "traffic":
            if id in range(1160, 1170): return "Open doors"
            return "Turn wheels"
        "hazards":
            if id < 1215: return "Run train" if id < 1214 else "Pump handcar"
        "wreckage": return "Replay impact"
        "logistics": return STATION_DEMOS[id - 1480]
    return ""


func _length_seconds() -> float:
    if id in [1044, 365, 334, 383, 1045, 1307]:
        return 1.46
    if id in [11, 99, 151, 152, 587, 1170, 1177, 1317] or _row.book == "logistics":
        return 4.2
    if id == 1364:
        return 4.6
    if _row.book == "hazards":
        return 3.86
    if id == 1382:
        return 3.36
    if _row.book == "wreckage":
        return 1.89
    return 2.86


# Vehicles and equipment -----------------------------------------------------

func _vehicle(t: float) -> void:
    var drive := 1.54 * _turns if id in [8,12,13] else 0.0
    for key in _free:
        if key.begins_with("Wheel") or key.begins_with("Steer"):
            var r := float(_row.front_radius if key.begins_with("Steer") else _row.wheel_radius)
            _pose(key, rad_to_deg(drive / r))
        else:
            _pose(key, t * 66.0 + 720 * _turns)
    match id:
        2:
            _pose("Steerer", 27 * _cue * sin(_u * TAU))
            _pose("Pennant", -3 + 4.1 * sin(t * 2.05))
        10, 11:
            # Lower the feet first. Clear the stowed hook before slewing.
            for key in _stops:
                if key.begins_with("Outrigger"):
                    _limit(key, _window(_u, .13, .88))
            _limit("Crane_Boom", _window(_between(.08,.94), .31, .69) * .81)
            _pose("Crane_Slew", (8.0 if id == 10 else 32.0) * _window(_between(.2,.84)))
            _pose("Crane_Hook", -.36 * _window(_between(.34,.72)))
            if id == 11:
                _limit("Crane_Extension", .72 * _window(_between(.28,.8)))
        15, 24:
            pass
        16:
            _limit("Snowblade", _cue)
        _:
            _extend(_cue)


func _part(t: float) -> void:
    if _motion.is_empty():
        return
    match _row.family:
        "wheels":
            for key in _free:
                _pose(key, 24 * sin(t * .8) if key == "Caster" else 31 * t + 540 * _turns)
            return
        "suspension":
            _extend(.87 * _cue * sin(_u * 1.5 * TAU))
            return
        "power":
            _spin(114 * t + 720 * _turns)
            _extend(_cue)
            return
        "trailers":
            for key in _free:
                if not key.begins_with("Wheel"):
                    _pose(key, 65 * t if key.begins_with("Fan") else 540 * _turns)
            for key in _stops:
                if key == "Stand" and id != 88:
                    continue
                _limit(key, _window(_between(.19,.88)) if key == "Tilt" else _cue)
            return
    match id:
        71:
            _limit("Gate", _cue)
            _limit("Tilt", _window(_between(.18,.89)))
        96, 97:
            _pose("Turn", 54 * _cue)
            _limit("Crane_Boom", .76 * _window(_u, .25, .78))
            _pose("Crane_Hook", -.179 * _window(_between(.25,.75)))
        99:
            _limit("Platform", _window(_u, .2, .8))
            _limit("Lift", _window(_between(.2,.8)))
        100, 103:
            _limit("Swing" if id == 100 else "Trolley", _cue * .7)
            _pose("Hook", -.27 * _window(_between(.21,.83)))
        102:
            _pose("Table", .411 * _cue)
        151:
            _pose("Dial", 263 * _window(_u, .21, .88))
            _pose("Wheel", -58 * _window(_between(.19,.84), .17, .83))
            _limit("Door", _window(_between(.32,.73)))
        152, 178, 183:
            var order: Array = _row.fold_order
            for i in order.size():
                var offset := float(i) * .32 / order.size()
                _limit(order[i], _window(_between(offset, 1.0 - offset)))
        160:
            _limit("Block_3", _cue)
        161:
            _pose("Roll", 24 * _cue * cos(_u * TAU))
            _pose("Pitch", 22 * _cue * sin(_u * TAU))
        175:
            _pose("Pan", 31 * sin(t * .476) + 112 * _cue)
            _pose("Aim", -17 * _cue)
        187:
            _pose("Gimbal", 18 * t + 180 * _turns)
            _pose("Inner", -42 * t - 360 * _turns)
            _pose("Rotor", 110 * t + 720 * _turns)
        189:
            _pose("Yaw", -26 * _cue)
            _pose("Shoulder", -13 * _cue)
            _pose("Wrist", -23 * _cue)
            _pose("Elbow", 31 * _cue)
            for key in ["Jaw_L","Jaw_R"]:
                _limit(key, _window(_between(.28,.74)))
        197, 209:
            _spin(12 * sin(t * .511) + 94 * _cue)
            _extend(_cue)
        200, 202, 205, 206:
            for key in _stops:
                _limit(key, (.14 * sin(t * 1.4) + .8 * _cue * sin(_u * TAU * 2.8)) * (-1 if key == "Clapper" else 1))
        _:
            _extend(_cue)
            _spin(24 * t + _turns * 450)


# Cargo and workspace -------------------------------------------------------

func _cargo(t: float) -> void:
    if _motion.is_empty():
        return
    var swing := sin(_u * TAU * 2.3) * _cue
    match id:
        210, 214:
            # The icing and topper settle a little later after the jolt.
            for i in _stops.size():
                var delay := .024 * (_stops.size() - i - 1)
                var phase := _between(delay, 1)
                _limit(_stops[i], sin(phase * 17) * _window(phase, .112, .28))
        215:
            _pose("Crank", 24 * t + 360 * _turns)
            _limit("Kettle", _cue)
        216, 241:
            # Open gaps starting at the top and close in the opposite order.
            for i in _stops.size():
                var delay := .059 * (_stops.size() - i - 1)
                _limit(_stops[i], (i + 1.0) / _stops.size() * _window(_between(delay, 1 - delay)))
        219, 246, 249, 251, 312, 335, 347, 362, 367, 368:
            _extend(.16 * sin(t * 1.72) + .81 * swing)
        234:
            _limit("Drawer_0A", _window(_between(0,.68)))
            _limit("Drawer_2B", _window(_between(.28,1)))
        235:
            _pose("Pendulum", 5 * sin(t * PI))
            _clock(t + 1800 * _turns)
        245:
            _limit("Tambour", _cue)
        252:
            _limit("Lid", _cue)
        263:
            for i in _stops.size():
                _limit(_stops[i], _window(_between(i * .11, i * .11 + .423)))
        303, 310:
            for i in range(1, 4 if id == 303 else 2):
                var phase := i * 1.983 + t * 1.7 + _turns * TAU * 2
                _pose("Goldfish_" + str(i), (9 + 3 * _cue) * sin(phase))
                _pose("Tail_" + str(i), 16 * sin(phase * 2))
        311:
            for i in _stops.size():
                _limit(_stops[i], sin(t * (.632 + .061 * i) + i + TAU * _turns) * .89)
        333, 338:
            _spin(38 * _cue + 14 * sin(t * .327))
            _limit("Elevation", _cue * .84)
        336:
            _limit("End_1", _cue)
            _limit("End_2", _cue)
        351:
            _limit("Survey", _cue)
        352:
            _pose("Head", 18 * sin(t) + 25 * _cue)
            _pose("Arm_R", -41 * _cue + 17 * swing)
        353:
            # Keep the rotor stopped while the guard is lifted.
            _limit("Guard", _cue)
        354:
            _pose("Objectives", 120 * _turns)
            _pose("Stage", -.072 * _cue)
        358:
            _extend(swing)
            _pose("Chart", t * 5 + _turns * 18)
        369:
            _clock(t + 3600 * _turns)
        373:
            var down := smoothstep(.02,.18,_u) - smoothstep(.57,.663,_u)
            var pop := smoothstep(.64,.69,_u) - smoothstep(.69,.825,_u)
            _pose("Lever", -.396 * down + .185 * pop)
            _pose("Browning", -99 * _cue)
        376:
            _pose("Turntable", 360 * _turns)
            _pose("Bull", 18 * swing)
        379:
            _limit("Tube", _cue)
        381:
            _pose("Bell", 20 * swing)
            _pose("Clapper", -17 * _cue * sin(_u * TAU * 2.3 - .49))
        388:
            _limit("Travel", _cue)
        _:
            _spin(36 * t + 360 * _turns)
            _extend(_cue)


func _shop(t: float) -> void:
    if _motion.is_empty():
        return
    match id:
        405, 407, 410, 413, 453:
            # Two offset drawers per unit, never the whole stack at once.
            var i := floori(_stops.size() * .5)
            _limit(_stops[0], _window(_between(0, .628)))
            _limit(_stops[i], _window(_between(.37, 1)))
        408:
            _limit("Tire_5", _cue)
        415:
            _limit("Lid", _window(_u, .17, .82))
            _limit("Tray", _window(_between(.2,.81)))
        437:
            _limit("Carriage", _cue)
        440:
            _pose("Handle", _cue * -39 * (.5 + .5 * sin(_u * TAU * 4)))
            _pose("Arm", -29 * _window(_u, .57, .79))
        441:
            _limit("Head", _cue)
            _limit("Pedal_0", _cue)
            _pose("Turntable", 360 * _turns)
        445:
            _pose("Bell", 18 * _cue * sin(_u * TAU * 1.42))
        446:
            _pose("Swivel", 56 * _cue)
            _pose("Shade", 28 * _cue)
            _pose("Elbow", -26 * _cue)
        448:
            _limit("Wick", _cue)
        451:
            _limit("Rise", _cue)
            _limit("Lever", _window(_u, .18,.78))
        476:
            _pose("Tune", -116 * sin(_u * TAU) * _cue)
            _pose("Aerial", 37 * _cue)
        478:
            _pose("Pendulum", 12 * sin(t * PI))
            _clock(t + 1620 * _turns)
        _:
            _spin(t * 41 + 540 * _turns)
            _extend(_cue)


func _open_paths(amount: float) -> void:
    var entrances: Dictionary = _row.get("passages", {})
    for info: Dictionary in entrances.values():
        if info.has("driver"):
            _pose(info.driver, lerpf(float(info.get("closed", 0)), float(info.open), amount))


func _building(t: float) -> void:
    for key in _free:
        if "Hour" in key or "Minute" in key or "Second" in key:
            continue
        if key in ["Dome", "PanEast", "PanWest", "Scope", "Aerial", "Windsock", "Vane"]:
            _pose(key, 21 * sin(t * .275) + 93 * _cue)
        else:
            _pose(key, 33 * t + 360 * _turns)
    _clock(t)
    match id:
        509, 515, 579, 608, 609, 610:
            _extend(_cue)
        564:
            _limit("Cab", _cue)
        583:
            _limit("Refractor", _cue)
        584:
            _limit("DishEast", _cue)
            _limit("DishWest", _cue)
        587:
            _limit("Latch", _window(_u,.134,.874))
            _limit("Airlock", _window(_between(.134,.874), .25,.75))
            _limit("Platform", _window(_between(.33,.687)))
        589, 602:
            _limit("Bell", .91 * _cue * sin(_u * TAU * 2.5))
        _:
            _open_paths(_cue)


# Roadside exhibits ---------------------------------------------------------

func _road(t: float) -> void:
    if id == 696:
        var state := "Halt" if _cue > .7 else "Caution" if _cue > .03 else "Go"
        if model.get_meta("studio_signal", "") != state:
            # Reuse the dark lens across repeated takes. Only override
            # the local instances and leave imported meshes untouched.
            if not _signal_lens:
                _signal_lens = StandardMaterial3D.new()
                _signal_lens.albedo_color = Color("382e30")
                _signal_lens.roughness = .21
            for head in ["Up","Down"]:
                var active := state if head == "Up" else "Go" if state == "Halt" else "Halt"
                for key in ["Go","Caution","Halt"]:
                    var lens := model.find_child(head + "_" + key, true, false) as MeshInstance3D
                    if lens:
                        lens.material_override = null if key == active else _signal_lens
            model.set_meta("studio_signal", state)
    elif id == 729:
        _pose("Arrow", 180 * _turns)
    elif id == 719:
        for i in _stops.size():
            _pose(_stops[i], (1.1 + 1.88 * _cue) * sin(t * 2 - i * 1.41))
    else:
        _extend(_cue)
        _spin(76 * t + 540 * _turns)


func _plant(t: float) -> void:
    if _row.has("foliage"):
        var wind := Vector2(.2 + .741 * _cue, .081 * sin(t * .871))
        Nature.wind(model, wind, t * 1.73 + _turns * TAU)
    elif _row.has("tread"):
        _nature.roll(model, 360 * _turns)


func _lens(state: String) -> void:
    if model.get_meta("light_state", "") != state:
        _street.lights(model, state, false)


func _prop(t: float) -> void:
    match id:
        884, 885:
            _lens("Go" if _cue > .71 else "Wait" if _cue > .12 else "Stop")
        905:
            _clock(t + _turns * 2100)
        920:
            _street.water(model, true, _cue > .21)
        922, 924:
            for i in _stops.size():
                _limit(_stops[i], sin(_u * 13.26 - .47 * i) * _cue)
        950:
            _street.unroll(model, float(_row.unwind.travel) * _cue)
        966:
            _pose("Float", .75 * sin(t * .5) + 1.21 * _cue)
        982:
            _street.fold(model, _cue)
        985:
            _limit("Cradle", sin(t * 2.58) * (.18 + .76 * _cue))
        992:
            _pose("Crank", t * 26 + _turns * 360)
        999:
            _limit("Gate", _cue)
            _street.water(model, true, _cue > .12)
        1000:
            _pose("Heading", 27 * sin(t * .417) + 87 * _cue)
            _pose("Collector", 13 * _cue)
        1002:
            var stage := "Test" if _cue > .79 else "Key" if _cue > .61 else "Safe"
            _lens(stage)
            _pose("Cover", -112 * _window(_u, .21,.75))
            _pose("Key", 87 * _window(_between(.24,.77)))
            _pose("Button", -.031 * _window(_between(.411,.58)))
        1004:
            _limit("Pull", _cue)
            _street.water(model, _cue > .62, _cue > .62)
        1007:
            _extend(_cue)
            _lens("Go" if _cue > .95 else "Wait" if _cue > 0 else "Stop")
        1008, 1014:
            _extend(sin(t * 3.81) * (.096 + _cue * .9))
        1015:
            _pose("Bass", .012 * sin(_u * 52) * _cue)
        1016:
            for i in 2:
                _pose("MalletL" if i == 0 else "MalletR", (15 * sin(_u * 46 + PI * i) - 4) * _cue)
        1018:
            _street.burst(model, _window(_u,.172,.36))
        _:
            if _row.has("display_pose"):
                for key in _row.display_pose:
                    _pose(key, float(_row.display_pose[key]) * _cue)
            elif _row.has("bulbs") and _motion.is_empty():
                _lens("Off" if _cue > .29 else "On")
            else:
                _extend(_cue)
            for key in _free:
                if key.begins_with("Wheel") or key.ends_with("Wheel") or key.begins_with("Axle"):
                    _pose(key, 360 * _turns if _stops.is_empty() else 0.0)
                elif key in ["Vane", "Arrow"]:
                    _pose(key, sin(t * .74) * 12 + _cue * 128)
                else:
                    _pose(key, t * 46 + 360 * _turns)


# Cast and traffic -----------------------------------------------------------

static func _blink(t: float) -> float:
    var phase := fposmod(t, 3.66)
    return maxf(0.0, 1.0 - absf(phase - 1.625) * 13)


func _animal(t: float) -> void:
    var beat := t * .281 + 1.53 * _turns
    if _row.has("swimmer") or id in [1052, 1057, 1064]:
        beat = t * .461 + 1.42 * _turns
    _animals.cycle(model, beat)
    var rhythm: Dictionary = _row.get("rhythm", {})
    if _motion.has("Head") and not rhythm.has("Head") and id != 1021:
        _pose("Head", 6.5 * sin(beat * TAU))
    if _motion.has("Tail") and not rhythm.has("Tail") and id != 1021:
        _pose("Tail", 6.4 * sin(beat * 11))
    for key in _row.get("blinks", {}):
        _animals.blink(model, _blink(t + id * .14 + (.94 if key != "Eyes" else 0)), key)
    if _row.has("flight"):
        var lift := bounds.size.y * .251 * _cue
        model.position = _home.origin + Vector3.UP * lift
        _animals.flight(model, _cue, t * 1.49)
    elif _row.has("hop"):
        _animals.hop(model, _between(.17,.74), _home, false)
    elif _row.has("stride"):
        var stride := float(_row.stride.travel)
        _animals.walk(model, 3 * _turns * stride)
        _ease_steps()
    elif id == 1030:
        _pose("Ear_L", -16 * _cue * sin(_u * 22))
        _pose("Ear_R", 19 * _cue * sin(_u * 22 - .9))
        _pose("Paw_L", -23 * _cue)
    elif id == 1045:
        _pose("Jaw", 18.9 * _window(_u,.38,.419))


func _person(t: float) -> void:
    if not _row.has("avatar_scale"):
        if id == 1149:
            _limit("CaseLid", _window(_u,.21,.81))
            _limit("Guitar", _window(_between(.26,.76)))
        elif id == 1134:
            _limit("Pennant", .89 * _cue * sin(_u * 13))
        else:
            _extend(_cue)
        return
    if _row.has("cascade"):
        _people.gesture(model, t / 2.2 + _turns * .37)
        return
    _people.blink(model, _blink(t + .172 * id))
    _pose("Head", 5 * sin(t * 1.037) + 6 * _cue)
    _pose("Chest", 1.7 * sin(t * 1.037 - .45))
    if _label == "Walk":
        _people.walk(model, float(_row.stride.travel) * 2 * _turns)
        _ease_steps()
    elif _label == "Skate":
        _people.glide(model, 1.16 * _turns)
        _pose("Chest", 12 * _cue * sin(_u * 12))
    for side in ["_L","_R"]:
        var style: String = _row.grasp["Grip" + side].pose
        match style:
            "wave":
                _pose("Hand" + side, 24 * _cue * sin(18 * _u))
                _pose("Elbow" + side, 7.4 * _cue * cos(18 * _u))
            "cheer":
                _pose("Shoulder" + side, -11 * _cue * cos(14 * _u))
            "drum":
                var phase := _u * 35 + (PI if side == "_L" else 0.0)
                var angle := lerpf(-28, float(_row.drumstroke), pow(.5 + .5 * sin(phase), 2.1))
                _pose("Hand" + side, _cue * angle)
    for key in ["Clapper","Gauge","Pennant","Catch"]:
        if _motion.has(key):
            _limit(key, sin(t * 1.91) * (.263 + .6 * _cue))


## Blend into a treadmill gait with both feet anchored at the beginning
## and end. The stride solvers already provide their own foot trajectories.
func _ease_steps() -> void:
    var weight := _window(_u,.13,.864)
    if weight == 1.0:
        return
    for chain: Dictionary in _row.stride.chains:
        for name0 in [chain.hip,chain.knee,chain.ankle]:
            _rest_weight(str(name0), weight)
    if _row.book == "people":
        _rest_weight("Hips", weight)
        for side in ["_L","_R"]:
            if _row.grasp["Grip"+side].pose in ["rest","down","stride"]:
                _rest_weight("Shoulder" + side, weight)


func _rest_weight(key: String, weight: float) -> void:
    var part := model.find_child(key, true, false) as Node3D
    if part and part.has_meta("library_rest"):
        var rest: Transform3D = part.get_meta("library_rest")
        part.transform = rest.interpolate_with(part.transform, weight)


func _vehicle_traffic(t: float) -> void:
    var distance := 0.0
    var steer := 0.0
    if _label == "Turn wheels" or id in [1159, 1196, 1197]:
        distance = 2.62 * _turns
        steer = .48 * sin(_u * 5.76) * _cue
    if id in [1201,1199]:
        steer = -.88 * _cue
    var clock := t * .373
    if id in [1171,1195,1198,1202]:
        clock += 2.4 * _turns
    _traffic.drive(model, distance, steer, clock)
    _traffic.deploy(model, _cue)


func _obstacle(t: float) -> void:
    if _motion.is_empty():
        return
    var laps := _turns
    if id in [1206, 1225, 1230, 1244, 1248, 1249, 1251, 1256, 1261, 1262, 1263]:
        laps += t * .074
    if id in [1237,1239,1240,1253,1255,1260]:
        # Preserve the launch and gravity timing in the supplied sampler.
        laps = _u
    if id == 1234:
        # Park the swivel for this single pendulum stroke. A full revolution
        # around the pedestal would need the whole worksite in frame.
        _hazards.pose(model, "Slew", 11 * _cue)
        _hazards.pose(model, "Pendulum", -21 * sin(_u * TAU * 1.5) * _cue)
        return
    _hazards.cycle(model, laps)


func _site(t: float) -> void:
    if id == 1317:
        # Keep the stack within the studio. A short vertical climb followed
        # by a gentle descent makes the launch repeatable without a cut.
        _landmarks.liftoff(model, 2.52 * _window(_u, .54,.62))
        return
    _landmarks.animate(model, t * .694 + (6.2 * _turns if id in DEMOS else 0.0))
    _open_paths(_cue)
    match id:
        1270, 1287:
            _limit("Bell", .87 * _cue * sin(_u * 17))
        1272, 1284, 1296, 1307, 1322:
            _extend(_cue)
        1279:
            for i in _stops.size():
                _limit(_stops[i], _window(_between(i * .077, .691 + i * .077)))
        1298:
            _limit("Gaze", sin(_u * TAU) * _cue)
        1312:
            _pose("Score", 180 * _cue)


# Prizes, impacts and depots -------------------------------------------------

func _prize(t: float) -> void:
    var bump := sin(_u * TAU * 2.1) * _cue
    match id:
        1326:
            _pose("Head", 1.1 * sin(t * 1.53) + 2.82 * _cue)
        1330:
            _pose("Beam", 11 * bump)
        1331, 1349:
            _prizes.animate(model, t + _turns * 1800)
        1332:
            _pose("Carriage", -.078 + .131 * _cue)
        1336:
            _pose("Clapper", 27 * bump)
        1340:
            _pose("Index", 53 * _cue)
        1341:
            _prizes.animate(model, t)
            _pose("Cuckoo", -.014 + .03 * _cue)
        1345, 1347, 1357, 1360, 1369, 1385:
            _extend(bump)
        1364:
            _prizes.animate(model, _u * 4.6)
        1365:
            _pose("Crank", -360 * _turns)
        1366:
            _pose("Reel", -22.5 * (maxi(0,_runs - 1) + smoothstep(.18,.43,_u)))
            _pose("Advance", -17 * _window(_between(.12,.573)))
        1370, 1371, 1372, 1374, 1375, 1376, 1378, 1379:
            _prizes.animate(model, t * .673, bump)
        1381:
            _prizes.rock(model, 11 * bump)
        1382:
            # Finish on the same illustrated faces as the start. The second
            # and third reels have two and four panels of offset respectively.
            _prizes.jackpot(model, _u * _duration, Vector3i(0,2,4))
        1384:
            _pose("Door", 37 * _cue)
        1387:
            _pose("Cover", -21 * _window(_u,.17,.78))
            _pose("Arm", 33 * _cue)
            _pose("Deck", -200 * _duration * _turns)
        _:
            _prizes.animate(model, t * .61 + 4.72 * _turns)


static func _drop(entry: Dictionary) -> float:
    return clampf(Library.vector(entry.size).length() * .317, .32, 1.36)


func _impact(t: float) -> void:
    if not _intact:
        _debris.pose(model, t + Wreckage.DURATION)
        return
    var source: Dictionary = _db.assets[int(_row.replaces)]
    var lift := _drop(source)
    var hit := sqrt(2.0 * lift / 9.81)
    var age := t - _start
    var falling := age >= 0 and age < hit
    model.visible = not falling
    _intact.visible = falling
    if falling:
        _intact.position = _floor(source) + Vector3.UP * (lift - 4.905 * age * age)
    else:
        _debris.pose(model, t + Wreckage.DURATION if age < 0 else age - hit)


func _station() -> void:
    # The one-way lift and transfer tracks can retrace their paths empty.
    var once := id in [1480,1481,1482,1496,1497,1499,1500]
    _docks.operate(model, _u if once else _window(_u,.472,.571))
