## Residents in the same metre scale as the street and garage. All poses are
## driven by the caller. Use a separate resident for each active pose.
class_name DeliveryResidents
extends RefCounted
const Library := preload("res://inspection/library.gd")
const Wildlife := preload("res://inspection/animals.gd")
const Motion := preload("res://inspection/motion.gd")
const Wardrobe := preload("res://inspection/wardrobe.gd")
const Lamps := preload("res://inspection/lamps.gd")
var library: Library
var shapes := {}

func _init(source: Library) -> void:
    library = source

func record(actor: Node3D) -> Dictionary:
    return library.assets.get(int(actor.get_meta("resident_id",0)),{}) if actor else {}

func person(id: int) -> Node3D:
    if not library.assets.get(id,{}).has("avatar_scale"):
        return null
    var actor := library.instance(id)
    if actor:
        actor.set_meta("resident_id",id)
    return actor

func dress(actor: Node3D, id: int, slot := "") -> Node3D:
    var spec: Dictionary = library.assets.get(id,{})
    if not actor or not spec.has("mount"):
        return null
    var item := library.instance(id)
    if not item:
        return null
    if not Wardrobe.equip(actor,record(actor),item,spec,slot):
        item.free()
        return null
    item.set_meta("wearable_id",id)
    return item

static func worn(actor: Node3D, slot: String) -> Node3D:
    var socket := Wildlife.marker(actor,slot)
    if not socket or not socket.has_meta(Wardrobe.FITTED):
        return null
    return socket.get_meta(Wardrobe.FITTED) as Node3D

func blink(actor: Node3D, amount: float) -> bool:
    var row := record(actor)
    if not row.get("blinks",{}).has("Eyes"):
        return false
    var eyes := actor.find_child("Eyes",true,false) as Node3D
    if not eyes:
        return false
    if not eyes.has_meta("library_rest"):
        eyes.set_meta("library_rest",eyes.transform)
    var rest: Transform3D=eyes.get_meta("library_rest")
    var n := Library.vector(row.blinks.Eyes).normalized()
    var u := n * (.93*clampf(amount,0,1))
    var squash := Basis(Vector3.RIGHT-u*n.x,Vector3.UP-u*n.y,Vector3.BACK-u*n.z)
    eyes.transform=Transform3D(squash*rest.basis,rest.origin)
    return true

func gesture(actor: Node3D, phase: float) -> void:
    var r := record(actor)
    var beat := TAU*phase
    blink(actor,maxf(0.0,1.0-absf(fposmod(phase,.987)-.127)*58.0))
    Motion.pose(actor,r,"Head",sin(beat)*6.3)
    if r.has("cascade"):
        juggle(actor,phase)
    if r.motion.has("Clapper"):
        Motion.pose(actor,r,"Clapper",float(r.motion.Clapper.range[1])*sin(beat*4.0))
    if r.motion.has("Pennant") and not worn(actor,"Grip_R"):
        Motion.pose(actor,r,"Pennant",28.0*sin(beat))
    if r.motion.has("Gauge"):
        Motion.pose(actor,r,"Gauge",41.0*sin(beat)-8.0*cos(3*beat))
    if r.motion.has("Catch"):
        Motion.pose(actor,r,"Catch",16.0*cos(beat))
    for side in ["_L","_R"]:
        var slot: String = "Grip"+side
        if worn(actor,slot):
            continue
        var pos:String = r.grasp[slot].pose
        if pos=="drum":
            var u := sin(beat*2.0+(PI if side=="_L" else 0.0))
            var tap := float(r.drumstroke)
            Motion.pose(actor,r,"Hand"+side,lerpf(-28.0,tap,pow((1.0+u)*.5,2.1)))
        if pos=="wave":
            Motion.pose(actor,r,"Hand"+side,22.0*sin(beat*3.0))
            Motion.pose(actor,r,"Elbow"+side,6.0*cos(beat*3.0))
        if pos=="cheer":
            Motion.pose(actor,r,"Shoulder"+side,-8.0*cos(beat*2.0))


## Move the root by the same total distance along its own +Z. All
## rotations are evaluated against the GLB bind pose, including in reverse.
func walk(actor: Node3D, metres: float) -> bool:
    var row := record(actor)
    if not row.has("stride"):
        return false
    var stride: Dictionary = row.stride
    var travel := float(stride.travel)
    var phase := metres/travel
    var dip := float(stride.dip)*(.832+.168*cos(TAU*(phase-.03)*2.0))
    var poses := {}
    for chain: Dictionary in stride.chains:
        var p := Wildlife.foot_path(phase + float(chain.phase),travel)
        var angles := Wildlife.solve(row,chain,p.x+dip,p.y)
        if angles.is_empty():
            return false
        poses[chain.hip]=angles[0]
        poses[chain.knee]=angles[1]
        poses[chain.ankle]=angles[2]
    var hips := actor.find_child("Hips",true,false) as Node3D
    if not hips.has_meta("library_rest"):
        hips.set_meta("library_rest",hips.transform)
    var rest: Transform3D = hips.get_meta("library_rest")
    hips.position=rest.origin-Vector3.UP*dip
    for joint in poses:
        if not Motion.pose(actor,row,joint,poses[joint]):
            return false
    for side in ["_L","_R"]:
        var slot: String = "Grip"+side
        var style: String = row.grasp[slot].pose
        if style in ["rest","down","stride"] and not worn(actor,slot):
            var sign0:=1.0 if side=="_R" else -1.0
            Motion.pose(actor,row,"Shoulder"+side,sign0*12.0*cos(TAU*phase))
    if row.has("roller_radius"):
        for side in ["_L","_R"]:
            for axle in ["1","2"]:
                Motion.pose(actor,row,"Roll"+side+axle,rad_to_deg(metres / float(row.roller_radius)))
    return true

## These simple joint proxies are optional. Use them for a queryable or
## animated figure. A controller that already owns its collider can omit them.
func solid(actor: Node3D) -> int:
    if not actor or actor.has_meta(&"ddi_body_count"):
        return 0
    var row := record(actor)
    var count := 0
    for spec: Dictionary in row.get("bodies",[]):
        var host := actor.find_child(spec.part,true,false) as Node3D
        if not host:
            return -1
        var id := Vector2i(int(row.id),count)
        if not shapes.has(id):
            var box := BoxShape3D.new()
            box.size = Library.vector(spec.size)
            box.margin=.001
            shapes[id]=box
        var body := AnimatableBody3D.new()
        body.name="Contact"
        body.sync_to_physics=false
        host.add_child(body)
        var target := CollisionShape3D.new()
        target.shape=shapes[id]
        target.position=Library.vector(spec.p)-Library.vector(row.pivots[spec.part])
        body.add_child(target)
        count+=1
    actor.set_meta(&"ddi_body_count",count)
    return count



## A full three-ball cycle takes about 2.2 seconds. Each hand carries
## its catch inward before releasing it on a constant-gravity arc.
func juggle(actor: Node3D, phase: float) -> bool:
    var row:=record(actor)
    if not row.has("cascade"):
        return false
    var group:=actor.find_child("Cascade",true,false) as Node3D
    if not group or not group.visible:
        return false
    var act:Dictionary=row.cascade
    var palms: Array[Vector3]=[Library.vector(act.palms[0]),Library.vector(act.palms[1])]
    var shoulders: Array[Vector3]=[Library.vector(row.pivots.Shoulder_L),Library.vector(row.pivots.Shoulder_R)]
    var dwell:=float(act.dwell)
    var lift:=Library.vector(act.lift)
    for hand in 2:
        var u:=fposmod(phase*2.0-hand,2.0/3.0)
        var turn:=rad_to_deg(float(act.turns[hand]))
        var ease:=smoothstep(0.0,dwell,u)*(1.0-smoothstep(dwell,2.0/3.0,u))
        Motion.pose(actor,row,"Shoulder_L" if hand==0 else "Shoulder_R",turn*ease)
    for i in 3:
        var t:=fposmod(phase*2.0+i*2.0/3.0,2.0)
        var side:=floori(t)
        var u:=fposmod(t,1.0)
        var angle:=float(act.turns[side])*smoothstep(0.0,dwell,u)
        var carry:=shoulders[side]+(palms[side]-shoulders[side]).rotated(Vector3.UP,angle)
        var v:=maxf(0.0,(u-dwell)/(1.0-dwell))
        var target:=carry.lerp(palms[1-side],v)+lift*(4.0*v*(1.0-v))
        var key:="Ball"+str(i)
        var ball:=group.find_child(key,true,false) as Node3D
        if not ball.has_meta("library_rest"):
            ball.set_meta("library_rest",ball.transform)
        var home:Transform3D=ball.get_meta("library_rest")
        ball.position=home.origin+target-Library.vector(row.pivots[key])
        ball.basis=Basis(Vector3(1,.57,.166).normalized(),TAU*2*v)*home.basis
    return true


## Coasting uses all four axles with both feet planted, distinct from
## walking a skater to a halt. Supply distance from rest in metres.
func glide(actor: Node3D, metres:float) -> bool:
    var row:=record(actor)
    if not row.has("roller_radius"):
        return false
    var hips:=actor.find_child("Hips",true,false) as Node3D
    if hips.has_meta("library_rest"):
        hips.position=(hips.get_meta("library_rest") as Transform3D).origin
    var angle:=rad_to_deg(metres/float(row.roller_radius))
    for side in ["_L","_R"]:
        for name0 in ["Thigh","Shin","Foot"]:
            Motion.pose(actor,row,name0+side,0)
        for axle in ["1","2"]:
            if not Motion.pose(actor,row,"Roll"+side+axle,angle):
                return false
    return true
