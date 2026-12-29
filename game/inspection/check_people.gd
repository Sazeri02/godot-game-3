## Raw and packed inspection tests for the 50 articulated residents.
extends SceneTree
const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Cast := preload("res://inspection/people.gd")
const Wardrobe := preload("res://inspection/wardrobe.gd")

var library: Library
var cast: Cast
var checks := 0
var failures := 0
var steps := 0
var swings := 0
var posed := 0
var shapes := 0
var rays := 0
var town := []
var blinks := 0

func _init() -> void:
    call_deferred("review")

func ensure(ok: bool, what: String) -> void:
    checks+=1
    if not ok:
        if failures < 12:
            push_error(what)
        failures+=1

func stride(actor: Node3D,row: Dictionary) -> void:
    var travel := float(row.stride.travel)
    var marks := {}
    for side in ["_L","_R"]:
        for end in ["Toe","Sole","Heel"]:
            var key: String = end+side
            marks[key]=actor.find_child("Mount_"+key,true,false)
            ensure(marks[key]!=null,row.name+" "+key)
    var last := {}
    var path := range(-21,122)
    path.append_array(range(120,-22,-1))
    for j: int in path:
        var distance:=float(j)*travel/96.0
        if not cast.walk(actor,distance):
            ensure(false,"%s stride %.6f" % [row.name,distance])
            break
        for key: String in marks:
            var ground := Motion.transform_in_asset(actor,marks[key])
            var planted := fposmod(distance/travel+(0 if key.ends_with("_L") else .5),1.0)
            var moved := ground.origin-Library.vector(row.anchors[key])
            var err := "%s %s at %.5f" % [row.name,key,distance]
            ensure(absf(moved.x)<.00003 and ground.basis.y.distance_to(Vector3.UP)<.00003,"ankle "+err)
            ensure(ground.origin.y>=-.00003,"ground "+err)
            if planted<=.56:
                ensure(absf(ground.origin.y)<.00003,"heel lift "+err)
                var p := ground.origin+Vector3.BACK*distance
                if last.has(key):
                    ensure(p.distance_to(last[key])<.00003,"slide "+err)
                last[key]=p
                steps+=1
            else:
                if planted>.728 and planted<.832:
                    ensure(moved.y>.133*travel,"low swing "+err)
                last.erase(key)
                swings+=1
    Motion.reset(actor)
    for key: String in marks:
        ensure(Motion.position_in_asset(actor,marks[key]).distance_to(Library.vector(row.anchors[key]))<.00002,"gait reset "+row.name)

func poses(actor: Node3D,row: Dictionary) -> void:
    var eyes := actor.find_child("Eyes",true,false) as Node3D
    if eyes:
        var home := eyes.transform
        ensure(cast.blink(actor,1),row.name+" blinking")
        ensure(eyes.basis.determinant()>0 and eyes.basis.determinant()<.126,row.name+" closed")
        Motion.reset(actor)
        ensure(eyes.transform.is_equal_approx(home),row.name+" eye reset")
        blinks+=1
    for i in 41:
        cast.gesture(actor,i/40.0)
        for key: String in ["Head","Hand_L","Hand_R","Shoulder_L","Shoulder_R"]:
            var joint:=actor.find_child(key,true,false) as Node3D
            ensure(joint!=null and joint.transform.is_finite() and absf(joint.basis.determinant()-1.0)<.00002,"gesture on "+row.name+" "+key)
        posed+=1
    Motion.reset(actor)
    var hands := []
    for slot: String in ["Grip_L","Grip_R"]:
        var item:=cast.dress(actor,1139 if slot=="Grip_L" else 1131,slot)
        ensure(item!=null,row.name+" both hands")
        hands.append([slot,item])
        if row.has('paired_item'):
            ensure(not actor.find_child(row.paired_item,true,false).visible,'paired grip release')
    for i in 11:
        var u:=float(i)/10.0
        cast.gesture(actor,u)
        ensure(cast.walk(actor,u*.61),"hand carry "+row.name)
        Motion.pose(actor,row,"Chest",14*sin(u*TAU))
        for pair in hands:
            var marker:=actor.find_child("Mount_"+pair[0],true,false) as Node3D
            ensure(marker.global_position.distance_to(pair[1].global_position)<.00005,"hand mount "+row.name)
    for slot in ["Grip_L","Grip_R"]:
        Wardrobe.clear_slot(actor,slot)
        if row.has("paired_item"):
            ensure(actor.find_child(row.paired_item,true,false).visible == (slot=="Grip_R"),"paired grip restore")
    Motion.reset(actor)

func physics() -> void:
    await physics_frame
    await physics_frame
    for actor: Node3D in town:
        var row:=cast.record(actor)
        for spec:Dictionary in row.bodies:
            var host:=actor.find_child(spec.part,true,false) as Node3D
            var expected:=actor.to_global(Library.vector(spec.p))
            var body:=host.get_node("Contact") as PhysicsBody3D
            var node:=body.get_child(0) as CollisionShape3D
            ensure(node.global_position.distance_to(expected)<.00005,"contact origin "+row.name)
            var up:=Vector3.UP*(float(spec.size[1])*.5+.027)
            var q:=PhysicsRayQueryParameters3D.create(expected+up,expected-up)
            q.hit_from_inside=true
            var result:=actor.get_world_3d().direct_space_state.intersect_ray(q)
            ensure(not result.is_empty() and actor.is_ancestor_of(result.collider),"missed "+row.name+" "+spec.part)
            rays+=1

func review() -> void:
    var args:=OS.get_cmdline_user_args()
    library=Library.new("--packed" in args)
    cast=Cast.new(library)
    for id in range(1065,1115):
        var row:Dictionary=library.assets.get(id,{})
        if "--draft" in args and not row.has("grasp"):
            continue
        var actor:=cast.person(id)
        ensure(actor!=null,row.name+" load")
        if not actor:
            continue
        root.add_child(actor)
        actor.position=Vector3((id%10)*2.31,1.725,floori((id-1065)/10.0)*2.72)
        actor.rotation.y=sin(float(id))
        town.append(actor)
        var n:=cast.solid(actor)
        ensure(n==9 and cast.solid(actor)==0,row.name+" physics")
        shapes+=n
        stride(actor,row)
        poses(actor,row)
        performance(actor,row)
    await physics()
    ensure(town.size()==50 or (town.size()>0 and "--draft" in args),"Incomplete resident book")
    for a: Node3D in town:
        a.free()
    print("Residents ",town.size()," models | ",steps," planted marks | ",swings," lift marks | ",blinks," blinks | ",posed," gestures | ",shapes," shapes | ",rays," rays | ",checks," checks | ",failures," errors")
    quit(1 if failures else 0)


func performance(actor:Node3D,row:Dictionary) -> void:
    var size:=float(row.avatar_scale)
    if row.has("roller_radius"):
        var r:=float(row.roller_radius)
        for t in [-4.5,-1.0,0.0,.5,2.0,7.75]:
            ensure(cast.glide(actor,t*r),"rolling "+row.name)
            for axle in ["Roll_L1","Roll_L2","Roll_R1","Roll_R2"]:
                var part:=actor.find_child(axle,true,false) as Node3D
                var normal:=part.basis.y
                ensure(absf(normal.y-cos(t))<.000025,"skate angle "+axle)
                ensure(absf(normal.z-sin(t)*Motion.direction(row.motion[axle]).x)<.00002,"skate direction "+axle)
                var expected:=Library.vector(row.pivots[axle])
                ensure(Motion.transform_in_asset(actor,part).origin.distance_to(expected)<.00003,"axle "+axle)
    if row.has("cascade"):
        var previous: Array = []
        var balls: Array = []
        for i in 3: balls.append(actor.find_child("Ball"+str(i),true,false))
        for k in 481:
            var t:=float(k)/480.0
            cast.gesture(actor,t)
            var tri: Array[Vector3]=[]
            for i in 3:
                var p:=Motion.transform_in_asset(actor,balls[i]).origin
                if previous.size()>0:
                    ensure(p.distance_to(previous[i])<size*.029,"trajectory continuity")
                if k in [0,480]:
                    ensure(p.distance_to(Library.vector(row.pivots["Ball"+str(i)]))<.00004,"seamless cascade")
                for q in tri:
                    ensure(q.distance_to(p)>size*.16,"balls hit each other")
                tri.append(p)
            previous=tri
        for side in ["Grip_R","Grip_L"]:
            ensure(cast.dress(actor,1135,side)!=null,"interrupt cascade")
            ensure(not cast.juggle(actor,0.0),"pause cascade")
            Wardrobe.clear_slot(actor,side)
            ensure(cast.juggle(actor,0.0),"resume cascade")
    if row.has("drumstroke"):
        for side in ["_L","_R"]:
            var slot: String = "Grip"+side
            var item:=cast.dress(actor,1132,slot)
            var wrist:=actor.find_child("Hand"+side,true,false) as Node3D
            var home:=wrist.transform
            for j in 15:
                cast.gesture(actor,j/15.0)
                ensure(item and wrist.transform.is_equal_approx(home),"pause drummer "+slot)
            Wardrobe.clear_slot(actor,slot)
    Motion.reset(actor)
