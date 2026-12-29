## Measure grip tracking on all 24 steering wheels, bars and yokes.
extends SceneTree
const Library:=preload("res://inspection/library.gd")
const Cast:=preload("res://inspection/people.gd")
const Cab:=preload("res://inspection/cab.gd")
const Motion:=preload("res://inspection/motion.gd")

func _init() -> void:
    call_deferred("test")

func test() -> void:
    var args:=OS.get_cmdline_user_args()
    var library:=Library.new("--packed" in args)
    var people:=Cast.new(library)
    var ride:=Cab.new(people)
    var errors:=0
    var samples:=0
    var checks:=0
    var dump:={}
    for id in range(1,25):
        var vehicle:=library.instance(id)
        root.add_child(vehicle)
        var occupant:=ride.board(vehicle,id)
        if not occupant or ride.board(vehicle,id):
            push_error("Boarding "+str(id))
            errors+=1
            vehicle.free()
            continue
        var peak := 0.0
        var frames:=[]
        for k in range(-20,21):
            ride.steer(k*.05)
            for arm in ride.arms:
                var spot:Vector3=ride.seat.to_local(arm.socket.global_position)
                var delta:=spot.distance_to(arm.target)
                peak=maxf(peak,delta)
                checks+=1
            if "--dump" in args and k in [-20,0,20]:
                var pose:={}
                for key:String in ride.row.pivots:
                    var node:=occupant.find_child(key,true,false) as Node3D
                    if node and node.is_visible_in_tree():
                        var transform0:=Motion.transform_in_asset(vehicle,node)
                        var x:=transform0.basis.x
                        var y:=transform0.basis.y
                        var z:=transform0.basis.z
                        var p:=transform0.origin-transform0.basis*Library.vector(ride.row.pivots[key])
                        pose[key]=[[x.x,y.x,z.x,p.x],[x.y,y.y,z.y,p.y],[x.z,y.z,z.z,p.z]]
                frames.append(pose)
            samples+=1
        if not frames.is_empty(): dump[id]=frames
        if peak>.0001:
            push_error("%d hand drift %.4f m" % [id,peak])
            errors+=1
        ride.disembark()
        vehicle.free()
    if "--dump" in args:
        var data:=FileAccess.open(args[args.find("--dump")+1],FileAccess.WRITE)
        data.store_string(JSON.stringify(dump))
    print("Cab fits ",samples," steering poses | ",checks," hand positions | ",errors," errors")
    quit(1 if errors else 0)
