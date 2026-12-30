## Wheel-off preview. All temporary geometry belongs to the lift. It never
## changes the transform of a purchased part or travels into the race.
extends Node3D
const Rig:=preload("res://play/rig.gd")
const Motion:=preload("res://inspection/motion.gd")
const Assets:=preload("res://play/assets.gd")
var wheel:Node3D
var jack:Node3D
var pointer:Node3D
var part:Node3D
var car:Rig
var db:Assets
var id:=0
var kind:=""
var age:=.0
var radius:=.0
var up:=false
var attached:=false
var stage:=1.

func reset() -> void:
    if is_instance_valid(wheel):wheel.show()
    wheel=null
    if is_instance_valid(jack):jack.free()
    if is_instance_valid(pointer):pointer.free()
    jack=null
    pointer=null
    part=null
    age=.0
    attached=false
    up=false
    kind=""
    stage=1.

func _hub(where:Vector3,sign_side:float,r:float) -> void:
    jack=Node3D.new()
    car.vehicle.add_child(jack)
    jack.name="ServiceHub"
    jack.position=car.vehicle.to_local(car.to_global(where))
    var scale_factor:=clampf(r/.38,.63,2.2)
    jack.scale=Vector3.ONE*scale_factor
    if sign_side<0:jack.rotation.y=PI
    var arm:=Vector3.RIGHT
    # Stub axle, vented brake disc, dust guard, studs and caliper.
    Rig.cylinder(jack,-arm*.35,arm*.16,.058,Color("3c363b"))
    Rig.cylinder(jack,-arm*.028,arm*.028,.188,Color("4c4851"))
    Rig.cylinder(jack,arm*.027,arm*.049,.171,Color("bfa894"))
    Rig.cylinder(jack,arm*.048,arm*.106,.104,Color("625553"))
    Rig.cylinder(jack,arm*.099,arm*.148,.054,Color("dec193"))
    Rig.cylinder(jack,arm*.15,arm*.16,.042,Color("594348"))
    for i in 6:
        var a:=i*PI/3.
        var offset:=Vector3(0.,cos(a),sin(a))*.078
        Rig.cylinder(jack,arm*.1+offset,arm*.144+offset,.014,Color("ead2a7"))
    Rig.cylinder(jack,Vector3(-.012,.106,-.139),Vector3(.005,-.032,-.18),.057,Color("b84d2c"))

func watch(rig:Rig,key:String,selected:int) -> void:
    reset()
    car=rig
    db=rig.db as Assets
    kind=key
    id=selected
    if not id or key not in ["spring","assist","strap","engine"]:return
    if key=="spring":
        var index:=-1
        var best:=-INF
        for k in car.wheel_groups.size():
            var entry:Dictionary=car.wheel_groups[k]
            if entry.tow:continue
            var center:Vector3=entry.center
            var grade:=center.x*2.-center.z
            if grade>best:
                best=grade
                index=k
        if index>=0:
            var entry:Dictionary=car.wheel_groups[index]
            var where:Vector3=entry.center
            wheel=entry.node as Node3D
            if car.factory or car.vehicle_id==140:
                # The spin node only holds the tyre, its parent also owns the brake.
                wheel=wheel.get_parent_node_3d()
            wheel.hide()
            _hub(where,signf(where.x),float(entry.radius))
            up=true
    pointer=Node3D.new()
    add_child(pointer)
    part=db.instance(id)
    pointer.add_child(part)
    var row:Dictionary=db.assets[id]
    var mid:=(Assets.vector(row.maximum)+Assets.vector(row.minimum))*.5
    radius=maxf(.05,float(row.size.max()))
    part.position=-mid
    for mesh in part.find_children("*","MeshInstance3D",true,false):
        mesh.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func mount() -> Vector3:
    if up and jack:
        return jack.to_global(Vector3(.112,.22,.0))
    var mark:=Vector3(0.,car.height*.48,car.rear*.71)
    if kind=="engine":mark=Vector3(.27,car.height*.39,car.front*.59)
    if kind=="strap":mark=Vector3(car.width*.36,car.height*.56,car.rear*.67)
    if kind=="assist" and id in [106,108]:mark=Vector3(0.,.53,car.front*.927)
    return car.to_global(mark)

func bolt() -> void:
    if not pointer:return
    attached=true
    stage=.0

func tick(dt:float,camera:Camera3D,dragged:bool,comfort:float) -> void:
    if not is_instance_valid(pointer):return
    age+=dt
    if attached:stage=minf(1.,stage+dt*2.83)
    if attached and stage>=1.:
        reset()
        return
    pointer.visible=not dragged
    if not pointer.visible:return
    var ease:=smoothstep(.06,.91,stage)
    var rect:=get_viewport().get_visible_rect()
    var screen:=rect.size*Vector2(.822,.353)
    var look:=camera.project_position(screen,2.33)
    var source:=mount()
    var scale_factor:=(2.*tan(deg_to_rad(camera.fov)*.5)*2.33)*(.298 if kind=="spring" else .212)/radius
    var angle:=.72+sin(age*1.87)*.43*comfort
    if kind=="spring":angle=.575+sin(age*1.926)*.65*comfort
    var axes:=camera.global_basis*Basis(Vector3.UP,angle)*Basis(Vector3.RIGHT,.19)*Basis(Vector3.BACK,-.216)
    var life:=smoothstep(.0,.19,age)
    var pose:=Transform3D(axes.scaled(Vector3.ONE*scale_factor*(.57+.43*life)),look)
    if attached:
        var target:=Transform3D(car.global_basis,source)
        pose=pose.interpolate_with(target,ease)
    pointer.global_transform=pose
    var row:Dictionary=db.assets[id]
    if row.get("motion",{}):
        var motion:=str(row.motion.keys()[0])
        var entry:Dictionary=row.motion[motion]
        var phase:=.5+.5*sin(age*3.41)
        if entry.range:
            var min_pos:=float(entry.range[0])
            var max_pos:=float(entry.range[1])
            Motion.pose(part,row,motion,comfort*lerpf(min_pos,max_pos,phase))
        else:Motion.pose(part,row,motion,age*117.*comfort)
