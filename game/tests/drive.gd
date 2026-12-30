extends SceneTree
const Board := preload("res://play/dispatch.gd")
const Library := preload("res://inspection/library.gd")
const Depot := preload("res://play/depot.gd")
const Course := preload("res://play/course.gd")
const Drive := preload("res://play/drive.gd")
const Pilot := preload("res://tests/pilot.gd")
const Rig:=preload("res://play/rig.gd")

var errors := 0
var runs := 0
var fast := 0
var flawless := 0
var distance := 0.
var all_stars := [0,0,0,0]

func _init() -> void:
    var db := Library.new()
    var depot := Depot.new(db)
    var board := Board.new(db,depot)
    var args := OS.get_cmdline_user_args()
    var mode := 1
    if args.has("manual"): mode=2
    if args.has("easy"): mode=0
    var skip := 0
    if not args.is_empty() and args[0].is_valid_int(): skip = int(args[0])
    var maximum := 56
    if args.size()>1 and args[1].is_valid_int(): maximum=int(args[1])
    for job in board.all.values():
        if job.key<skip or job.key>=skip+maximum: continue
        if args.has("ids") and str(job.key) not in args[args.find("ids")+1].split(","):continue
        var spec := depot.resolve(job,Depot.Factory,not args.has("own"))
        var road := Course.new(db,job,spec)
        var car:Rig
        if args.has("rig"):
            car=Rig.new()
            if not car.build(depot,spec,int(job.cargo)):
                push_error("Cannot fit "+job.title)
                car.free()
                errors+=1
                continue
        var d := Drive.new(road,depot.tune(job,spec),mode,car)
        if car:car.free()
        var pilot := Pilot.new()
        if args.has("profile"):
            print("Driver ",job.key," ",job.kind," ",d.setup.truck,"+",d.setup.trailer," width ",d.width," allowed ",road.width(road.start)," top ",d.speed_limit)
            for e in d.world.obstacles:
                if e.type!="break":print(e.type," ",e.id," s=",roundi(e.s)," x=",e.x," w=",e.w)
        var records := []
        var active := 0
        var over := float(road.par)*2.9+21.
        var trace := args.has("trace")
        pilot.careful = args.has("careful")
        pilot.precise=args.has("precise")
        if args.has("clearance"):pilot.clearance=float(args[args.find("clearance")+1])
        if args.has("pace"):pilot.pace=float(args[args.find("pace")+1])
        if args.has("gather"):pilot.gather=float(args[args.find("gather")+1])
        while d.state==Drive.RUNNING and d.time<over:
            if args.has("crash"): d.tick(1./60.,1.,0.,.92)
            else: pilot.step(d,1./60.)
            for req in d.requests:
                if req[0] in ["collision","spill","edge","gate","near","failure","noise","sway","magnet"]:
                    var id: String = str(req[1].get("id","")) if req[1] is Dictionary else ""
                    records.append(str(req[0])+str(id)+"@"+str(roundi(d.s)))
            d.requests.clear()
            if not d.frame.is_finite() or not is_finite(d.x):
                push_error("Nonfinite pose at "+job.title)
                errors+=1
                break
            if trace and active%20==0:
                print("  %.1f  s%3d %d v%.1f/%.1f lane%.1f/%.1f yaw%.2f str%.1f lat%.1f tilt%.2f noise%.2f heat%.2f hp%.2f" % [
                    d.time,d.s,d.route.road(d.s).id,d.v,pilot.speed,d.x,pilot.lane,d.yaw,pilot.steer,d.lateral,d.load_state.risk,d.load_state.noise,d.load_state.heat,d.load_state.health])
            active+=1
        var passed := d.state==Drive.ARRIVED
        var verdict := d.result()
        var stars := int(verdict.stars) if passed else 0
        var msg := "OK" if passed else ("FAIL " + d.load_state.broken)
        print("%04d %s %d*  %4dm/%4dm  %.1f/%ds hp%.2f stamp %d/%d %s %s" % [job.key,msg,stars,d.s-road.start,road.distance,d.time,road.par,d.load_state.health,d.picked,road.stamps.size(),job.title,", ".join(records.slice(0,12))])
        all_stars[stars]+=1
        if not passed: errors+=1
        if verdict.safe and passed: flawless+=1
        if verdict.fast and passed: fast+=1
        runs+=1
        distance+=d.distance_moved
    print("Drove %.1f km. %d/%d arrived, %d on time, %d safe. Stars %s" % [distance*.001,runs-errors,runs,fast,flawless,str(all_stars)])
    quit(1 if errors or not runs else 0)
