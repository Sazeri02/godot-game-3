## Append the workshop, podium and recoverable crashes to a recorded journey
## report. Gallery browsing and inspection scenes are deliberately excluded.
## Headless -- routes.json output.json
extends "res://tests/journey.gd"
const Garage:=preload("res://play/barn.gd")
const Accident:=preload("res://play/accident.gd")
const Drive:=preload("res://play/drive.gd")
const Rig:=preload("res://play/rig.gd")
const Course:=preload("res://play/course.gd")

var routes:Dictionary
var roles:Dictionary
var comes_out:={}

func run()->void:
    args=OS.get_cmdline_user_args()
    if args.size()<2 or not FileAccess.file_exists(args[0]):
        print("Use tests/journey.gd -- all report routes.json first")
        quit(2)
        return
    var data=JSON.parse_string(FileAccess.get_file_as_string(args[0]))
    if not data is Dictionary or not data.has("1") or not data.has("210"):
        quit(2)
        return
    for n in data:
        var id:=int(n)
        var jobs:=[]
        for trip in data[n]:jobs.append(int(trip))
        jobs.sort()
        routes[id]=jobs
    db=OnRoad.new()
    depot=Depot.new(db)
    board=Board.new(db,depot)
    prefs=Profile.new(depot,"")
    await visit_workshop()
    save_set("garage")
    await spills()
    save_set("crash")
    var placements:={}
    for id:int in range(1,1501):
        var model:=str(id)
        var info:Dictionary={}
        if routes.has(id):info["road"]=routes[id]
        for role in roles:
            if roles[role].has(id):info[role]=roles[role][id]
        if info:placements[model]=info
    var result:=FileAccess.open(args[1],FileAccess.WRITE)
    if not result:
        quit(2)
        return
    result.store_string(JSON.stringify(placements))
    result.close()
    var missing:=[]
    for part:int in comes_out:
        if not roles.garage.has(part):missing.append(part)
    print("Drive ",routes.size(),", garage ",roles.garage.size(),", crash ",roles.crash.size(),", union ",placements.size(),". No standalone mesh at bench ",missing,". Checks ",checks,", errors ",error_count)
    quit(int(error_count>0))

func save_set(key:String)->void:
    var records:Dictionary=db.loaded
    var group:Dictionary={}
    for n:int in records:
        var hooks:=records[n].keys() as Array
        hooks.sort()
        group[n]=hooks
    roles[key]=group
    db.loaded.clear()

func visit_workshop()->void:
    var house:=Garage.new()
    root.add_child(house)
    expect(house.install(prefs),"base garage")
    for n in range(1325,1390):
        db.key=n
        prefs.podium=n
        house.display_prize()
        expect(is_instance_valid(house.trinket),"podium "+str(n))
    for truck in Board.STOCK:
        current=truck
        var pack:=Depot.Factory.duplicate()
        pack.truck=truck
        db.key=truck
        expect(house.rebuild(pack),"truck")
        for slot:String in depot.categories(truck):
            for id:int in depot.choices(truck,slot):
                if not id:continue
                var next:=pack.duplicate()
                next[slot]=id
                db.key=id
                expect(house.rebuild(next),"preview "+slot+" "+str(id))
                house.service.watch(house.vehicle,slot,id)
                house.tick(.13)
                comes_out[id]=true
        db.trim()
        await process_frame
    house.free()

func spills()->void:
    for job:Dictionary in board.all.values():
        current=job.key
        db.key=job.key
        var pack:=depot.resolve(job,Depot.Factory,true)
        var rig:=Rig.new()
        root.add_child(rig)
        if not rig.build(depot,pack,job.cargo,true):
            expect(false,"cargo")
            rig.free()
            continue
        var course:=Course.new(db,job,pack)
        var d:=Drive.new(course,depot.tune(job,pack),1,rig)
        d.s=course.start+course.distance*.68
        d.v=11.
        d._pose(1./60.,true)
        rig.global_transform=d.frame
        d.fail(d.load_state.reason(),false)
        var damage:=Accident.new()
        root.add_child(damage)
        damage.begin(d,rig)
        damage.sample(1.31)
        expect(damage.focus().is_finite(),"impact")
        damage.restore()
        damage.free()
        rig.free()
        if current%13==0:
            db.trim()
            await process_frame
