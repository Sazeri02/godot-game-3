extends SceneTree
const Course := preload("res://play/course.gd")
const Depot := preload("res://play/depot.gd")
const Orders := preload("res://play/dispatch.gd")
const Library := preload("res://inspection/library.gd")
var errors := 0
var checks := 0
var length := 0.
var longest := 0.
var steepest := 0.
var max_curve := 0.
var seen := {}
var terrains := {}

func expect(ok: bool, label: String) -> void:
    checks += 1
    if not ok:
        push_error(label)
        errors += 1

func _init() -> void:
    var db := Library.new()
    var garage := Depot.new(db)
    var manifest := Orders.new(db,garage)
    for job in manifest.all.values():
        var tune := garage.resolve(job,Depot.Factory,true)
        var route := Course.new(db,job,tune)
        var nameplate: String = str(job.key)+" "+job.title
        var wh := garage.tune(job,tune)
        expect(route.joins<.001, "seam "+nameplate+" "+str(route.joins))
        expect(route.distance>139.,nameplate+" short "+str(route.distance))
        expect(route.stamps.size()>=3,nameplate+" stamp count")
        expect(route.points.size()==route.layer.size() and route.points.size()==route.chainage.size(),nameplate)
        var point := Vector3.ZERO
        var last := -1
        # Sample at metre intervals over the complete road and its approach.
        for k in floori(route.total):
            var t := route.frame(k,.0)
            var second := route.at(k,1.)
            var part := route.road(k)
            if k>0: expect(t.origin.distance_to(point)<1.04, "step "+nameplate+" "+str(k))
            point = t.origin
            expect(t.basis.determinant()>.99 and t.basis.y.y>.69, "orientation "+nameplate+" "+str(k))
            expect((second-point).dot(t.basis.x)<-.96, "frame "+nameplate+" "+str(k))
            expect(route.width(k)*2.>float(wh.width)+.13,"narrow "+nameplate+" "+str(part.id))
            expect(is_finite(route.height(k,.55)),nameplate+" sample "+str(k))
            max_curve = maxf(max_curve,absf(route.bend(k,3.5)))
            steepest = maxf(steepest,absf(route.grade(k)))
            if part.index != last:
                last = part.index
                terrains[int(part.id)] = true
        seen[str(route.ids)] = true
        length += route.distance
        longest = maxf(longest,route.distance)
        if OS.get_cmdline_user_args().has("trace"):
            print(job.key," ",job.title," ",roundi(route.distance),"m ",route.par,"s ",route.stamps.size()," stamps, gates ",route.stops.size()," ",route.ids)
    print(manifest.all.size()," orders, ", seen.size()," paths, ",terrains.size()," road models, ",length/1000., " km. Longest ",longest," m, grades to ",steepest,", curvature to ",max_curve,". ",checks," tests, ",errors," errors")
    quit(1 if errors else 0)
