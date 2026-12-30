## Survey every turnout before using the crew in the full driving test.
## Isolated geometry checks do not need to mesh a district or load the HUD.
extends SceneTree

const Library:=preload("res://play/assets.gd")
const Course:=preload("res://play/course.gd")
const Valley:=preload("res://play/valley.gd")
const Depot:=preload("res://play/depot.gd")
const Orders:=preload("res://play/dispatch.gd")
const Encounters:=preload("res://play/encounters.gd")
const Fleet:=preload("res://inspection/traffic.gd")
const Cast:=preload("res://inspection/people.gd")
const Wildlife:=preload("res://inspection/animals.gd")
const Crew:=preload("res://play/turnout.gd")
const Motion:=preload("res://inspection/motion.gd")
var db:=Library.new()
var depot:=Depot.new(db)
var dispatch:=Orders.new(db,depot)
var citizens:=Cast.new(db)
var wildlife:=Wildlife.new(db)
var fleet:=Fleet.new(db)
var missing:=[]
var passing:=0
var issues:=0
var kit:={}
var variants:=0
var tests:=0
var seen:={}
var r:Course
var holder:Node3D

func expect(test:bool,note:String)->void:
    tests+=1
    if test:return
    issues+=1
    if issues<45:print("ISSUE ",r.job.key," ",note)

func _initialize()->void:
    call_deferred("run")

func _cull(_node,_reach)->void:
    pass

func _single(id:int,pos:Vector3,basis:Basis,_distance:float)->Node3D:
    var actor:=db.instance(id)
    holder.add_child(actor)
    actor.transform=Transform3D(basis,pos)
    return actor

func add_child(node:Node)->void:
    holder.add_child(node)

func run()->void:
    holder=Node3D.new()
    root.add_child(holder)
    var roster:={}
    var deploy:={}
    var crew_count:=0
    var args:=OS.get_cmdline_user_args()
    for job:Dictionary in dispatch.all.values():
        var spec:=depot.resolve(job,Depot.Factory,true)
        var key:=int(job.key)
        r=Course.new(db,job,spec)
        var waters:Array[Dictionary]=[]
        for w in r.stretches:
            if w.id in Valley.WATER_LEVEL:waters.append({"at":w.x,"length":w.b-w.a})
        var crew:=Crew.new()
        crew.plan(r,waters)
        var lanes:=Encounters.new(r)
        for e in lanes.obstacles:
            if e.type!="traffic":continue
            passing+=1
            var row:Dictionary=db.assets[e.id]
            expect(is_equal_approx(e.w,.441*float(row.size[0])),"traffic body")
            expect(maxf(-float(row.minimum[2]),float(row.maximum[2]))-float(e.l)<.09,"traffic bumper")
            seen[e.id]=int(seen.get(e.id,0))+1
        if not crew.id:
            missing.append(key)
            continue
        crew_count+=1
        expect(not crew.credit(crew.station,.0),"crew must arrive first")
        expect(crew.station>r.start+46. and crew.station<r.finish-47.,"no spawn conflict")
        var left:=INF
        for u in range(floori(crew.station-22.),ceili(crew.station+22.)):
            var point:=r.at(u,r.width(u)*crew.side)
            var p:=crew.frame.transposed()*(point-crew.center)
            left=minf(left,Vector2(maxf(.0,absf(p.x)-crew.half),maxf(.0,absf(p.z)-crew.length)).length())
        expect(left>.16,"verge "+str(left))
        if not roster.has(crew.id):roster[crew.id]=[]
        roster[crew.id].append(key)
        if "plan" in args:continue
        if deploy.has(crew.id) and "all" not in args:continue
        deploy[crew.id]=true
        crew.install(self)
        expect(crew.ready and crew.host and crew.model and crew.crew,"installation")
        if crew.id==1176:expect(is_instance_valid(crew.passenger),"livestock")
        if crew.id in [1170,1177]:expect(is_instance_valid(crew.rider),"rider")
        for item in Crew.ROSTER[crew.id].slice(1,4):
            if not item:continue
            kit[item]=true
            var slot:String=db.assets[item].mount
            var fitted:=Cast.worn(crew.crew,slot)
            expect(fitted and fitted.get_meta("wearable_id",0)==item,"gear "+str(item))
        expect(crew.credit(crew.station-12.,.0)==crew.allowed,"greeting")
        expect(not crew.credit(crew.station,1.),"once")
        expect(crew.score==(crew.TIP if crew.allowed else 0),"tip")
        var closest:=INF
        var data:={}
        for i in 22:
            crew.animate(self,i*.37,crew.center)
            for piece:MeshInstance3D in crew.host.find_children("*","MeshInstance3D",true,false):
                if not piece.mesh or not piece.is_visible_in_tree():continue
                var frame:=Motion.transform_in_asset(crew.host,piece)
                var local:=frame*piece.mesh.get_aabb()
                if local.position.y>6.25:continue
                var gap:=crew.half-local.end.x
                if gap<closest:
                    closest=gap
                    data={"part":piece.name,"seconds":i*.37,"gap":gap}
            variants+=1
        if closest<-.12:
            expect(false,"vehicle %d crosses the edge of the pad %s"%[crew.id,data])
        for node in holder.get_children():node.free()
        await process_frame
        db.trim()
    for i in Crew.ROSTER:
        expect(i in roster,"no route for %04d"%i)
    var subjects:=roster.keys()
    subjects.sort()
    for i in subjects:
        if "verbose" in args:print("Vehicle ",i," jobs ",roster[i])
    print("No pull-off ",missing.size()," ",missing)
    print("Oncoming ",passing," members ",seen)
    print("Jobs ",crew_count," crews ",roster.size()," kit ",kit.size()," poses ",variants," checks ",tests," issues ",issues)
    holder.free()
    quit(int(issues>0))
