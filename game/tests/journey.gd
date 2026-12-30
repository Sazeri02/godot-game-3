## Headless invocation uses the same inputs, sim and attached instances as the game.
## Pass -- 0,8,16,32,55 or -- all, optionally 'photo' followed by a path prefix.
extends SceneTree
const Journey:=preload("res://play/journey.gd")
const Library:=preload("res://play/assets.gd")
const Mixer:=preload("res://audio/mixer.gd")
const Profile:=preload("res://play/profile.gd")
const Board:=preload("res://play/dispatch.gd")
const Depot:=preload("res://play/depot.gd")
const Pilot:=preload("res://tests/pilot.gd")
# Log successful model instantiations in gameplay, independent of the
# collection viewer. Use -- all report /absolute/path.json.
class OnRoad extends Library:
    var loaded:Dictionary={}
    var key:=0
    func instance(id:int)->Node3D:
        var model:=super.instance(id)
        if model:
            if not loaded.has(id):loaded[id]={}
            loaded[id][key]=int(loaded[id].get(key,0))+1
        return model

var db:Library
var depot:Depot
var board:Board
var prefs:Profile
var mix:Mixer
var output:=""
var captures:=0
var shots:=[]
var current:=0
var error_count:=0
var checks:=0
var args:PackedStringArray
var working:=false
var dt:=1./60.
var observed:={}
var sim:Journey

func _initialize() -> void:
    call_deferred("run")

func expect(value:bool,text:String)->void:
    checks+=1
    if value:return
    error_count+=1
    if error_count<20: print("ISSUE ",current," ",text)

func run() -> void:
    args=OS.get_cmdline_user_args()
    db=OnRoad.new() if args.has("report") else Library.new()
    depot=Depot.new(db)
    board=Board.new(db,depot)
    prefs=Profile.new(depot,"")
    mix=Mixer.new()
    root.add_child(mix)
    if args.has("photo"): output=args[args.find("photo")+1]
    if args.has("high"): prefs.prefs.graphics=2
    if args.has("low"): prefs.prefs.graphics=0
    root.msaa_3d=Viewport.MSAA_2X
    root.mesh_lod_threshold=1.9
    var ids := "0,8,16,32,55" if args.is_empty() else args[0]
    var chosen := board.all.keys() if ids=="all" else []
    if ids=="career": chosen=range(56)
    elif ids!="all":
        for id in ids.split(","): chosen.append(int(id))
    for id in chosen:
        current=id
        if db is OnRoad:db.key=current
        await test_one(id)
        await process_frame
        db.trim(180)
    if db is OnRoad:
        var file:=FileAccess.open(args[args.find("report")+1],FileAccess.WRITE)
        if file:
            file.store_string(JSON.stringify(db.loaded,"  "))
            file.close()
        expect(file!=null,"write model usage report")
        print(db.loaded.size()," unique models loaded on routes")
    print("Drove ",chosen.size()," jobs | ",checks," checks | ",captures," plates | ",error_count," issues | ",mix.samples.size()," cues. ",observed)
    mix.stop_all()
    mix.free()
    quit(1 if error_count else 0)

func capture(label:String) -> void:
    if not output or DisplayServer.get_name()=="headless":return
    for f in 2 if captures<1 else 1: await RenderingServer.frame_post_draw
    var image:=root.get_texture().get_image()
    var path := "%s-%04d-%s.png"%[output,current,label]
    expect(image.save_png(path)==OK,"capture")
    captures+=1

func log_event(event:String,_details) -> void:
    observed[event]=int(observed.get(event,0))+1

func test_one(id:int) -> void:
    sim=Journey.new()
    root.add_child(sim)
    sim.event_sent.connect(log_event)
    var job:Dictionary=board.all[id]
    var parts:=depot.resolve(job,prefs.build,true)
    var now:=Time.get_ticks_msec()
    sim.ticket(prefs,job,parts,mix)
    for stage in 5:
        if not sim.prepare():
            expect(false,"Set-up "+str(stage))
            sim.free()
            return
    var d:=sim.d
    var pilot:=Pilot.new()
    var load_elapsed:=Time.get_ticks_msec()-now
    var full:=args.has("full")
    var crash:=args.has("crash")
    var item:=sim.start.item
    if full:
        for tick in 172:
            sim.advance(dt)
            if tick%3==0:sim.present(3.*dt)
            if tick==85:await capture("pickup")
    else:sim.skip()
    sim.present(dt)
    expect(sim.phase==Journey.DRIVING and sim.rig.cargo==item,"Single cargo aboard")
    expect(not sim.started and d.time==0.,"Clock idle")
    var marks:=[.15,.54,.84,.968] if not args.has("short") else [.275]
    var safe:=false
    var step:=0
    var resumed:=false
    for tick in 12400:
        if tick%5==0:pilot.read(d)
        sim.advance(dt,pilot.gas,pilot.brake,pilot.steer,pilot.grip,pilot.horn)
        step+=1
        if step%12==0 or full and step%3==0 or sim.phase!=Journey.DRIVING:
            mix._process(dt*3.)
            sim.present(dt*3.)
        if crash and not resumed and d.progress()>.55:
            d.fail("Unsecured load")
            resumed=true
            sim.advance(dt,1.)
            for t in 132:
                sim.advance(dt)
                sim.present(dt)
                if t==39:await capture("spill")
            expect(sim.phase==Journey.RECOVER,"Crash settles")
            sim.rescue()
            expect(is_instance_valid(item) and sim.rig.cargo==item and sim.d.state==0,"Rescue restores cargo")
            pilot=Pilot.new()
        if marks and d.progress()>marks[0]:
            sim.present(dt)
            var m:float=marks.pop_front()
            await capture("road%02d"%roundi(m*100.))
            if m>.41 and not safe:
                safe=true
                sim.toggle_photo()
                sim.camera.orbit(Vector2(-.52,-.04),-.16)
                sim.advance(dt,1.)
                var time:=d.time
                sim.advance(dt,1.)
                expect(d.time==time,"Frozen view")
                sim.toggle_photo()
        if sim.phase!=Journey.DRIVING:break
    if sim.phase!=Journey.PARK:
        expect(false,"Interrupted %.0f/%.0f %s"%[d.s,d.target,d.load_state.broken])
        sim.free()
        return
    for tick in 285:
        sim.advance(dt)
        if tick%4==0:sim.present(dt*4.)
        if full and tick==124: await capture("transfer")
    expect(sim.phase==Journey.PAID,"Payday")
    expect(sim.end.item==item and not sim.rig.cargo and sim.end.is_ancestor_of(item),"Delivered original item")
    expect(sim.camera.transform.is_finite(),"Camera transform")
    expect(prefs.scores.has(id) and prefs.scores[id].runs==1,"Payment once")
    if full:await capture("payday")
    print("Job ",id, " ",step," ticks ",load_elapsed,"ms prep. ",d.result().stars," stars. ",Time.get_ticks_msec()-now,"ms")
    sim.free()
