## Headless validation of the generated silhouettes, channel layout,
## coverage and near/far hysteresis with a moving placement.
extends SceneTree
const Scenery:=preload("res://play/scenery.gd")
const Library:=preload("res://play/assets.gd")
var db:=Library.new()
var errors:=0
var examined:=0
var vertices:=0
var worst:=.0

func _initialize()->void:
    call_deferred("run")

func expect(value:bool,label:String)->void:
    if value:return
    errors+=1
    if errors<12:print("ISSUE ",label)

func inspect_all(s:Scenery)->void:
    for id:int in db.assets:
        if not ((id>=485 and id<=594) or (id>=932 and id<=937) or (id>=1020 and id<=1111) or (id>=1270 and id<=1324)):continue
        var shape:=s.get_shape(id)
        expect(shape!=null,"missing %d"%id)
        if not shape:continue
        examined+=1
        expect(shape.get_surface_count()==1,"surfaces %d"%id)
        var fmt:=shape.surface_get_format(0)
        expect((fmt & Mesh.ARRAY_FORMAT_COLOR)!=0 and (fmt & Mesh.ARRAY_FORMAT_NORMAL)!=0,"normals & colours %d"%id)
        var paint:=shape.surface_get_material(0) as BaseMaterial3D
        expect(paint!=null and paint.vertex_color_use_as_albedo,"paint %d"%id)
        vertices+=shape.surface_get_array_len(0)
        var box:=shape.get_aabb()
        var orig:=db.assets[id] as Dictionary
        var low:=Library.vector(orig.minimum)
        var high:=Library.vector(orig.maximum)
        if orig.has("flight"):
            # Compare with the same spread-wing pose as the moving model.
            var birds:=preload("res://inspection/animals.gd").new(db)
            var bird:=birds.animal(id)
            birds.flight(bird,.92,.0)
            var pose:=AABB()
            var first:=true
            for m:MeshInstance3D in bird.find_children("*","MeshInstance3D",true,false):
                var t:=preload("res://inspection/motion.gd").transform_in_asset(bird,m)
                for v:Vector3 in m.mesh.get_faces():
                    pose=AABB(t*v,Vector3.ZERO) if first else pose.expand(t*v)
                    first=false
            low=pose.position
            high=pose.end
            bird.free()
            expect(box.size.x>float(orig.size[0])*1.7,"wing span %d"%id)
        var distance:=maxf(box.position.distance_to(low),box.end.distance_to(high))
        var ratio:=distance/(high-low).length()
        worst=maxf(worst,ratio)
        expect(ratio<.09,"silhouette %d changed %.3f of diagonal"%[id,ratio])

func run()->void:
    for quality in 3:
        var s:=Scenery.new(db,quality)
        if quality==1:inspect_all(s)
        var resident:=db.instance(1066)
        resident.position=Vector3(8.,3.,-1.)
        root.add_child(resident)
        s.watch(1066,resident,25.,90.,true)
        expect(s.pairs.size()==1,"attached")
        if s.pairs:
            var p:=s.pairs.front() as Scenery.Pair
            var boundary:=(sqrt(p.inner)+sqrt(p.outer))*.5
            for x in [boundary-3.,boundary,boundary+3.,boundary,boundary-3.]:
                resident.position.z+=1.
                var near_view:bool=(x<boundary if absf(x-boundary)>.1 else resident.visible)
                s.focus(resident.position+Vector3.RIGHT*x)
                expect(near_view==resident.visible,"switch distance or hysteresis")
                expect(near_view!=p.far_node.visible,"exactly one visible")
                if not near_view:expect(resident.transform==p.far_node.transform,"moving root")
            p.far_node.free()
        resident.free()
    expect(examined==263,"all variants")
    print("Scenery ",examined," meshes / ",vertices," vertices / widest relative deviation ",snappedf(worst,.0001)," / ",errors," issues")
    quit(1 if errors else 0)
