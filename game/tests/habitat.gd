## Sweep the pond circuits over real terrain. Pass "all" or comma-separated
## job keys, then optionally "render" and an absolute path prefix.
extends "res://tests/landscape.gd"
const Habitat:=preload("res://play/habitat.gd")
var prefix:=""
var count:Dictionary={}
var sampled:=0
var checks:=0
var first:={}
var photos:=0
var planted:=0
var swimmers:=0

func expect(ok:bool,id:int,issue:String)->void:
    checks+=1
    if ok:return
    errors+=1
    var key:=str(id)+" "+issue
    if key in first:return
    first[key]=true
    if first.size()<40:print("ISSUE ",key)

func run()->void:
    db=Library.new()
    garage=Depot.new(db)
    board=Board.new(db,garage)
    args=OS.get_cmdline_user_args()
    var all:=args.is_empty() or args[0]=="all"
    if "render" in args:
        prefix=args[args.find("render")+1]
        root.msaa_3d=Viewport.MSAA_2X
    for id:int in board.all:
        if not (Habitat.VISITORS.has(id) or Habitat.POOLS.has(id)):continue
        if not all and str(id) not in args[0].split(","):continue
        await check_habitat(board.all[id])
        await process_frame
        db.trim()
        checked+=1
    if all:
        for id:int in [1028,1035,1040,1041,1043,1045,1046,1051,1052,1053,1055,1056,1057,1114,1197]:
            expect(id in count,id,"No exhibit")
    print("Wildlife ",count,". Routes ",checked,", bank ",planted,", water ",swimmers,", poses ",sampled,", checks ",checks,", photos ",photos,", errors ",errors)
    quit(int(errors>0 or not checked))

func check_habitat(job:Dictionary)->void:
    var stage:=Node3D.new()
    root.add_child(stage)
    var spec:=garage.resolve(job,Depot.Factory,true)
    var r:=Course.new(db,job,spec)
    var sky:=Weather.new()
    stage.add_child(sky)
    sky.install(job.zone,job.night,job.rain,0 if "low" in args else 2)
    var terrain:=Valley.new()
    stage.add_child(terrain)
    terrain.prepare(r,sky)
    terrain.paint()
    var houses:=Houses.new()
    stage.add_child(houses)
    houses.install(terrain)
    var shore:=houses.shore
    var cast:=[]
    for entry in shore.exhibits:
        var id:=int(entry.id)
        var p:Vector3=entry.point
        cast.append("%d@%d"%[id,entry.s])
        count[id]=int(count.get(id,0))+1
        expect(is_instance_valid(entry.node),job.key,"missing "+str(id))
        expect(terrain.from_path(p)>3.15*r.span+float(entry.radius),job.key,"road "+str(id))
        if id==Habitat.SWAN:
            for rider:Node3D in entry.riders:
                expect(rider and entry.node.is_ancestor_of(rider),job.key,"rider")
        if id==Habitat.WIZARD:
            expect(has_hat(entry.node),job.key,"hat")
        if not entry.water:
            expect(absf(p.y-terrain.elevation(p))<.04,job.key,"ground")
            planted+=1
        else:
            swimmers+=1
            for e in shore.pool:
                if e.id==id and e.node==entry.node:continue
                expect(p.distance_to(e.point)>entry.radius+e.radius,job.key,"pool overlap")
    print("Job ",job.key," ",", ".join(cast))
    var poses:=180 if shore.pool else 28
    for i in poses:
        var time:=float(i)*.172
        shore.update(time,Vector3.ZERO,true)
        for entry in shore.exhibits:
            var actor:Node3D=entry.node
            sampled+=1
            expect(actor.transform.is_finite(),job.key,"bad transform")
            if not entry.water:continue
            var radius:=entry.size as Vector3
            for u:float in [-.39,.0,.39]:
                for v:float in [-.4,.0,.4]:
                    var water:Vector3=actor.transform*Vector3(u*radius.x,.0,v*radius.z)
                    var y:=terrain.elevation(water)
                    expect(y> -80. and y+entry.draft-.15<entry.point.y,job.key,"bottom "+str(entry.id))
                    expect(terrain.from_path(water)>3.21*r.span,job.key,"span "+str(entry.id))
    if prefix and shore.exhibits:
        var camera:=Camera.new()
        stage.add_child(camera)
        camera.current=true
        var rig:=Rig.new()
        stage.add_child(rig)
        rig.build(garage,spec,int(job.cargo))
        var d:=Drive.new(r,garage.tune(job,spec),1,rig)
        var roadway:=Road.new()
        stage.add_child(roadway)
        roadway.install(d,rig,terrain)
        var seen:=[]
        for entry in shore.exhibits:
            if entry.id in seen:continue
            seen.append(entry.id)
            var sec:=1.924 if entry.id==1056 else 7.38
            var home:Vector3=entry.point
            houses.tick(sec,home)
            var p:Vector3=entry.node.position
            var scale0:=maxf(.91,entry.size.length())
            var face:=r.at(entry.s-9.)-p
            face.y=.0
            face=face.normalized()
            var aim:Vector3=p+Vector3.UP*(entry.size.y*.44)
            var near:=aim+face*scale0*1.85+Vector3.UP*.52*scale0
            camera.set_shot(near,aim,36.)
            houses.scenery.focus(near)
            await capture("%s-%04d-%04d-near"%[prefix,job.key,entry.id])
            var eye:=r.at(entry.s-16.)+Vector3.UP*3.89
            camera.set_shot(eye,r.at(entry.s+2.)+Vector3.UP*.28,52.)
            houses.scenery.focus(eye)
            await capture("%s-%04d-%04d-road"%[prefix,job.key,entry.id])
    stage.free()

func has_hat(n:Node)->bool:
    if n.get_meta("wearable_id",0)==Habitat.HAT:return true
    for child in n.get_children():
        if has_hat(child):return true
    return false

func capture(path:String)->void:
    await RenderingServer.frame_post_draw
    var result:=root.get_texture().get_image().save_png(path+".png")
    expect(result==OK,-1,path)
    photos+=1
