## One vessel per opening bridge. The gate clock controls passage until
## the stern clears the road. Continue downstream after the player crosses.
extends Node3D
const Traffic:=preload("res://inspection/traffic.gd")
const Valley:=preload("res://play/valley.gd")
const WAKE:=preload("res://play/wake.gdshader")
const MID:=1.52
const SPEED:=6.55
var fleet:Traffic
var boat:Node3D
var hull_id:int
var gate:Dictionary
var center:Vector3
var forward:Vector3
var wake:MeshInstance3D
var foam:=ShaderMaterial.new()
var span:=1.
var when:=-1.
var travel:=.0

func install(boats:Traffic,terrain:Valley,stop:Dictionary) -> void:
    name="Channel"
    fleet=boats
    gate=stop
    var crossing:Dictionary=terrain.r.stretches[gate.index]
    var pose:Transform3D=crossing.pose
    var stream:Dictionary=terrain.river[gate.index]
    span=terrain.r.span
    forward=pose.basis.x.normalized()
    var key:=int(terrain.r.job.key)
    match int(gate.id):
        1217:hull_id=1196
        1216:hull_id=1199 if key%2 else 1198
        1219:hull_id=1195
    center=stream.center-pose.basis.z.normalized()*float(stream.lane)
    center.y=maxf(terrain.lake_height,stream.level)
    if key%2:forward=-forward
    boat=fleet.spawn(hull_id)
    add_child(boat)
    if hull_id==1196:fleet.ride(boat,"Ride")
    if terrain.r.job.night:fleet.lights(boat)
    wake=MeshInstance3D.new()
    wake.name="Wake"
    var patch:=PlaneMesh.new()
    patch.size=Vector2(9.6,14.)
    patch.subdivide_width=9
    patch.subdivide_depth=18
    wake.mesh=patch
    wake.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    foam.shader=WAKE
    wake.material_override=foam
    add_child(wake)
    update_crossing(.0)

func update_crossing(seconds:float) -> void:
    var time:=maxf(.0,float(gate.meter))
    if gate.passed:
        if when<0.:when=seconds
        time+=maxf(0.,seconds-when)
    else:
        when=-1.
    var speed:=SPEED*lerpf(1.,span,.52)
    travel=(time-MID)*speed
    if travel>36.5:
        hide()
        return
    show()
    var ride:=smoothstep(.0,.54,time)
    var phase:=seconds*2.6+float(gate.index)
    var bob:=.039*sin(phase)
    var roll:=.023*cos(phase*.6)-.011*ride
    var axes:=Basis.looking_at(forward,Vector3.UP,true)
    var anchor:=center+forward*travel
    var heel:=axes*Basis(Vector3.RIGHT,.013*sin(phase)-.023*ride)*Basis(Vector3.BACK,roll)
    boat.transform=Transform3D(heel,anchor+Vector3.UP*bob)
    if time>0. or hull_id==1199:fleet.drive(boat,time*speed,.1*sin(phase),seconds)
    wake.visible=ride>.0
    if wake.visible:
        wake.transform=Transform3D(axes,anchor-forward*(7.6 if hull_id==1198 else 6.8)+Vector3.UP*.038)
        foam.set_shader_parameter("clock",seconds)
        foam.set_shader_parameter("speed",ride)
