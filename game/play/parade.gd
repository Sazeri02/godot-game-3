## The route workshop's verge displays use the same models and actions as
## the studio. Each display can respond only once, even after a recovery.
extends Node3D
const Collection:=preload("res://play/collection.gd")
const Library:=preload("res://inspection/library.gd")
const Course:=preload("res://play/course.gd")
const START:=26.
const END:=-1.9
const BADGES:=[Color("ed8727"),Color("218b86")]
var stands:Array[Dictionary]=[]
var hits:=0
var quiet:=false
var level:=1

static func paint(color:Color)->StandardMaterial3D:
    var material:=StandardMaterial3D.new()
    material.albedo_color=color
    material.roughness=.85
    return material

static func disc(owner_node:Node3D,radius:float,height:float,base:float,tint:Color,ratio:=1.)->MeshInstance3D:
    var cylinder:=CylinderMesh.new()
    cylinder.height=height
    cylinder.radial_segments=32
    cylinder.rings=1
    cylinder.top_radius=radius*ratio
    cylinder.bottom_radius=radius
    cylinder.material=paint(tint)
    var ring:=MeshInstance3D.new()
    ring.mesh=cylinder
    owner_node.add_child(ring)
    ring.position.y=base+height*.5
    return ring

static func build(db:Library,item:Dictionary,base:Node3D,miniature:=false)->Dictionary:
    var display:=Collection.new()
    base.add_child(display)
    if not display.exhibit(db,item.id):
        display.free()
        return {}
    var pad:=Node3D.new()
    base.add_child(pad)
    var point:Vector3=item.pivot.origin
    pad.position=point
    var radius:float=item.radius
    var hue:Color=BADGES[int(item.side>0)]
    var h:=.32 if float(item.height)>1.91 else .61
    var edge:=disc(pad,radius,.21,h-.24,hue,.96)
    if not miniature:
        disc(pad,radius*.92,h+.11,-.26,Color("935a3b"),1.02)
        disc(pad,radius*.984,.067,h-.071,Color("ffe4a6"))
    # Account for sweeping arms and extending loads measured by Collection.
    var reach:=.01
    for i in 8:
        var corner:=display.framing_bounds.get_endpoint(i)
        reach=maxf(reach,Vector2(corner.x,corner.z).length())
    var scale_factor:=minf(1.,(radius+.59)/(reach*item.pivot.basis.x.length()))
    display.transform=Transform3D(item.pivot.basis.scaled(Vector3.ONE*scale_factor),point+Vector3.UP*h)
    var head:=minf(5.,display.framing_bounds.size.y*display.scale.y+h)
    var center:Vector3=point+Vector3.UP*(head+.27)
    return {"id":item.id,"index":item.index,"side":item.side,"s":item.s,"center":center,"origin":point,
        "node":display,"edge":edge,"pad":pad,"lit":false,"last":-1.,"reach":reach*display.scale.x,"radius":radius}

func install(r:Course,detail:int)->bool:
    level=detail
    quiet=r.job.kind in ["bear","live","quiet"]
    for item:Dictionary in r.job.custom.places:
        var stand:=build(r.db,item,self)
        if not stand:
            push_error("Could not place roadside model %d"%item.id)
            return false
        stands.append(stand)
    return true

func tick(s:float,t:float,portrait:=false)->void:
    for stand in stands:
        var model:Collection=stand.node
        var far:=absf(s-stand.s)
        var shown:bool=portrait or far<[102.,139.,179.][level]
        model.visible=shown
        stand.pad.visible=shown
        if not shown or (far>61. and t-stand.last<.131):continue
        stand.last=t
        model.sample(t)

func next(s:float)->Dictionary:
    var result:Dictionary={}
    var nearest:=START
    for stand in stands:
        var gap:=float(stand.s)-s
        if stand.lit or gap<END or gap>nearest:continue
        result=stand
        nearest=gap
    return result

func salute(s:float,t:float)->Array[Vector3]:
    var targets:Array[Vector3]=[]
    var first:=next(s)
    if not first:return targets
    for stand in stands:
        if stand.lit or stand.index!=first.index:continue
        var model:Collection=stand.node
        model.sample(t)
        model.perform()
        stand.lit=true
        stand.edge.material_override=paint(Color("fff166"))
        targets.append(stand.center)
        hits+=1
    return targets
