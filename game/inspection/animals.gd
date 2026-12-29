## Wildlife inspection and posing. Coordinates are metres along local +Z.
## The owner supplies phase or distance. No timers, movement or game logic.
class_name DeliveryAnimals
extends RefCounted
const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Transfer := preload("res://inspection/transfer.gd")

var library: Library
var shapes := {}
var loadout := preload("res://inspection/loadout.gd").new()

func _init(source: Library) -> void:
    library = source

func record(model: Node3D) -> Dictionary:
    if not model:
        return {}
    return library.assets.get(int(model.get_meta("animal_id",0)), {})

## Also accepts an existing animal already attached to a load marker.
func bind(model: Node3D, id: int, contact := false) -> Node3D:
    var row: Dictionary = library.assets.get(id,{})
    if not model or row.get("book") != "animals":
        return null
    model.set_meta("animal_id", id)
    if contact:
        solid(model)
    return model

func animal(id: int, contact := false) -> Node3D:
    if library.assets.get(id,{}).get("book") != "animals":
        return null
    return bind(library.instance(id), id, contact)

static func marker(model: Node3D, key: String) -> Node3D:
    return model.find_child("Mount_"+key, true, false) as Node3D

## Optional, inexpensive contact proxies on named joints. They follow the
## model in physics time. The visual meshes are never used for collision.
func solid(model: Node3D) -> int:
    if not model or model.has_meta("animal_bounds"):
        return 0
    var row := record(model)
    var count := 0
    for spec: Dictionary in row.get("bodies",[]):
        var host := model if spec.part=="Hull" else model.find_child(spec.part,true,false) as Node3D
        if not host:
            push_error("Missing wildlife joint "+spec.part)
            continue
        var body := host.get_node_or_null("WildlifeBody") as AnimatableBody3D
        if not body:
            body = AnimatableBody3D.new()
            body.name = "WildlifeBody"
            body.sync_to_physics = false
            host.add_child(body)
        var shape := CollisionShape3D.new()
        var key := Vector2i(int(row.id),count)
        if not shapes.has(key):
            var box := BoxShape3D.new()
            box.size = Library.vector(spec.size)
            box.margin = .001
            shapes[key] = box
        shape.shape = shapes[key]
        shape.position = Library.vector(spec.p)
        if host!=model:
            shape.position -= Library.vector(row.pivots[spec.part])
        body.add_child(shape)
        count += 1
    model.set_meta("animal_bounds",count)
    return count

## Compress about the painted sight line, in the head's own frame. Works
## for tilted heads, mirrored gaze and nested joeys without editing a mesh.
func blink(model: Node3D, closed: float, key := "Eyes") -> bool:
    var row := record(model)
    if not row.get("blinks",{}).has(key):
        return false
    var eyes := model.find_child(key,true,false) as Node3D
    if not eyes:
        return false
    if not eyes.has_meta("library_rest"):
        eyes.set_meta("library_rest",eyes.transform)
    var rest: Transform3D = eyes.get_meta("library_rest")
    var n := Library.vector(row.blinks[key]).normalized()
    var u := n * (.924*clampf(closed,0,1))
    var squash := Basis(Vector3.RIGHT-u*n.x,Vector3.UP-u*n.y,Vector3.BACK-u*n.z)
    eyes.transform = Transform3D(squash*rest.basis,rest.origin)
    return true

static func stride_axis(row: Dictionary) -> Vector3:
    return Vector3.LEFT if row.stride.get("sideways",false) else Vector3.BACK

static func _plane(values: Array, axis: Vector3) -> Vector2:
    return Vector2(values[1],Library.vector(values).dot(axis))

## A two-link planar solve with a knee pole inferred from the actual bind
## pose. The ankle cancels shin pitch so the foot stays level in stance.
static func solve(row: Dictionary, chain: Dictionary, rise: float, forward: float) -> PackedFloat32Array:
    var axis := stride_axis(row)
    var hip := _plane(row.pivots[chain.hip],axis)
    var knee := _plane(row.pivots[chain.knee],axis)
    var ankle := _plane(row.pivots[chain.ankle],axis)
    var target := ankle + Vector2(rise,forward) - hip
    var a := knee - hip
    var b := ankle - knee
    var reach := target.length()
    if reach > a.length()+b.length()+.00001 or reach < absf(a.length()-b.length()) or reach<.00001:
        return []
    var d := (a.length_squared()-b.length_squared()+reach*reach)/(2*reach)
    var normal := Vector2(-target.y,target.x)/reach
    var pole := signf((ankle-hip).cross(a))
    var joint := target*(d/reach)+normal*(pole*sqrt(maxf(0,a.length_squared()-d*d)))
    var upper := a.angle_to(joint)
    var lower := b.angle_to(target-joint)
    var result := PackedFloat32Array([rad_to_deg(upper),rad_to_deg(lower-upper),-rad_to_deg(lower)])
    var keys := [chain.hip,chain.knee,chain.ankle]
    for i in 3:
        var limits: Array = row.motion[keys[i]].range
        if result[i] < float(limits[0])-.0001 or result[i] > float(limits[1])+.0001:
            return []
    return result

## 56 percent ground contact. The recovery curve meets both stance phases
## with matching position and velocity. Phase wraps in either direction.
static func foot_path(phase: float, travel: float) -> Vector2:
    var u := fposmod(phase,1.0)
    if u<=.56:
        return Vector2(0.0,(.28-u)*travel)
    var t := (u-.56)/.44
    return Vector2(.186*pow(sin(t*PI),2.0),.28-u+smoothstep(0.0,1.0,t))*travel

## Distance is total displacement from the start, not a frame delta.
func walk(model: Node3D, metres: float) -> bool:
    var row := record(model)
    if not row.has("stride"):
        return false
    var travel := float(row.stride.travel)
    var poses := {}
    for chain: Dictionary in row.stride.chains:
        var v := foot_path(metres/travel+float(chain.phase),travel)
        var angles := solve(row,chain,v.x,v.y)
        if angles.is_empty():
            return false
        poses[chain.hip] = angles[0]
        poses[chain.knee] = angles[1]
        poses[chain.ankle] = angles[2]
    for key in poses:
        if not Motion.pose(model,row,key,poses[key]):
            return false
    return true

## The bear is an asymmetric load. Its right and left paws stay on the
## cushion while the chest carries the head and tail.
func sleep_cycle(model: Node3D, phase: float) -> bool:
    var row := record(model)
    if int(row.get("id",0))!=1021:
        return false
    var u := TAU*phase
    var values := {"Breathing":.012*(1-cos(u)), "Head":2.0*sin(u),
        "Paw_L":-.45*sin(u), "Paw_R":.65*sin(u), "Tail":15*sin(u)}
    for key in values:
        if not Motion.pose(model,row,key,values[key]):
            return false
    return true


## Use the animal's own seat on the floor or trailer. The catalogue lists
## the tested carrier and anchor pairs.
func carry(vehicle: Node3D, carrier_id: int, id: int) -> Node3D:
    var row: Dictionary = library.assets.get(id,{})
    if not row.get("transport",{}).has(str(carrier_id)):
        return null
    var passenger := animal(id)
    if not passenger:
        return null
    if not loadout.mount(vehicle,carrier_id,passenger,row):
        passenger.free()
        return null
    return passenger

func pick(model: Node3D, label: String, crate: Node3D) -> Node3D:
    var row := record(model)
    if label not in row.get("removable",[]):
        return null
    if not model.is_inside_tree() or not crate or not crate.is_inside_tree() or model.has_meta("taken"):
        return null
    var spec: Dictionary = row.motion[label]
    if not Motion.pose(model,row,label,float(spec.range[1])):
        return null
    var result := Transfer.take(model,label,crate)
    if not result:
        Motion.pose(model,row,label,0)
    return result

func restore(model: Node3D) -> bool:
    if not model or not model.has_meta("taken"):
        return false
    var label := str(model.get_meta("taken")[3])
    return Transfer.restore(model) and Motion.pose(model,record(model),label,0.0)

## Put the painted waterline on the parent-space surface. Lift it onto a
## bank with water=false to restore the leg chains for walking.
func waterline(model: Node3D, level: float, water := true) -> bool:
    var row := record(model)
    if not row.has("waterline"):
        return false
    model.position.y = level-float(row.waterline) if water else level
    for key in row.get("paddle",[]):
        var leg := model.find_child(key,true,false) as Node3D
        leg.visible = not water
    return true


## Use periodic joint tracks in addition to a stride or a resting pose.
## A phase increment of 1.0 is one complete motion, including secondaries.
func cycle(model: Node3D, phase: float) -> bool:
    var row := record(model)
    if int(row.get("id",0))==1021:
        return sleep_cycle(model,phase)
    var tracks: Dictionary = row.get("rhythm",{})
    for key: String in tracks:
        var channel: Array = tracks[key]
        var value := float(channel[3])+float(channel[0])*sin(TAU*(phase*float(channel[1])+float(channel[2])))
        if not Motion.pose(model,row,key,value):
            return false
    return not tracks.is_empty()


## Phase runs from launch (0) to touchdown (1). Supply an unscaled start
## transform in parent space. Disable advance to preview only the vertical arc.
func hop(model: Node3D, phase: float, start: Transform3D, advance := true) -> bool:
    var row := record(model)
    if not row.has("hop"):
        return false
    var t := clampf(phase,0,1)
    var lift := 4*t*(1-t)
    var pitch := float(row.hop.pitch)*lift*lift
    for side in ["_L","_R"]:
        if not Motion.pose(model,row,"Haunch"+side,pitch):
            return false
        if not Motion.pose(model,row,"Heel"+side,-.63*pitch):
            return false
    if not Motion.pose(model,row,"Tail",pitch*.62):
        return false
    model.transform=start.translated_local(Vector3(0,float(row.hop.height)*lift,float(row.hop.travel)*t if advance else 0.0))
    return true


## Optional resident for the large goldfish aquarium. Leave the original
## swimmer in the tree so restoring its pose and tail costs no reload.
func stock(tank: Node3D, slot: int) -> Node3D:
    if not tank or slot<1 or slot>3 or not library.assets.has(1050):
        return null
    var host := tank.find_child("Goldfish_%d" % slot,true,false) as Node3D
    var spec: Dictionary = library.assets[1050].tank
    if not host or not host.visible or host.has_meta("comet"):
        return null
    var local := Motion.position_in_asset(tank,host)
    if local.distance_to(Library.vector(library.assets[int(spec.id)].pivots[host.name]))>.0001:
        return null
    var fish := animal(1050)
    if not fish:
        return null
    tank.add_child(fish)
    host.set_meta("comet",fish)
    host.visible=false
    fish.set_meta("slot",slot)
    fish.set_meta("original",host)
    tank_pose(fish,0.0,0.0)
    return fish

func tank_pose(fish: Node3D, yaw_deg: float, phase: float) -> bool:
    if not fish or not fish.has_meta("slot"):
        return false
    var at := int(fish.get_meta("slot"))-1
    var host := fish.get_meta("original") as Node3D
    var spec: Dictionary = record(fish).tank
    var yaw := deg_to_rad(float(spec.angles[at])+clampf(yaw_deg,-13,16))
    var size := float(spec.scales[at])
    var origin := Motion.position_in_asset(fish.get_parent(),host)
    fish.transform=Transform3D(Basis(Vector3.UP,yaw).scaled(Vector3.ONE*size),origin)
    return cycle(fish,phase)

func unstock(fish: Node3D) -> bool:
    if not fish or not fish.has_meta("original"):
        return false
    var host := fish.get_meta("original") as Node3D
    if not is_instance_valid(host) or host.get_meta("comet",null)!=fish:
        return false
    host.visible=true
    host.remove_meta("comet")
    fish.free()
    return true


## Settle the bird's feet into a trailing position, turn the wrists and open
## both fans. Extension 0 restores a neutral perch. Phase is measured in turns.
## This function changes only the rig. The caller controls the root path.
func flight(model: Node3D, extension: float, phase: float) -> bool:
    var row := record(model)
    if not row.has("flight"):
        return false
    var spec: Dictionary = row.flight
    var u:=clampf(extension,0.0,1.0)
    var reach:=smoothstep(.045,1.0,u)
    var roll:=smoothstep(.0,.87,u)
    var beat:=sin(TAU*phase)*float(spec.beat)
    for s in [-1,1]:
        var key: String = "_L" if s<0 else "_R"
        if not Motion.pose(model,row,"Wing"+key,s*(8.0+beat)*reach):
            return false
        if not Motion.pose(model,row,"Sweep"+key,-s*float(spec.sweep)*reach):
            return false
        if not Motion.pose(model,row,"Roll"+key,s*90.0*roll):
            return false
        if not Motion.pose(model,row,"Wrist"+key,(13.0+5.7*cos(TAU*phase))*reach):
            return false
        var tuck := float(spec.tuck)*u
        if not Motion.pose(model,row,"Leg"+key,tuck):
            return false
        if not Motion.pose(model,row,"Hock"+key,-.273*tuck):
            return false
        if not Motion.pose(model,row,"Ankle"+key,-.517*tuck):
            return false
    return true

