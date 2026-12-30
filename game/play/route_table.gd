## A working scale model on the route maker's table. Use the very same
## parade stands, assembled truck and snapped road transforms as the drive.
extends Node3D
const Book:=preload("res://play/route_book.gd")
const Rig:=preload("res://play/rig.gd")
const Parade:=preload("res://play/parade.gd")
const Weather:=preload("res://play/weather.gd")
const Roads:=preload("res://inspection/routes.gd")
const Machinery:=preload("res://inspection/hazards.gd")
const Displays:=preload("res://play/collection.gd")
var camera:=Camera3D.new()
var stage:Node3D
var preview:Array[Dictionary]=[]
var clock:=.0
var yaw:=.0
var tilt:=.0
var zoom:=1.
var offset:=Vector3.ZERO
var radius:=14.
var focus:=Vector3.ZERO
var terrain:Color
var selection:Dictionary
var base_pose:Transform3D
var truck:Rig
var book:Book
var factor:=1.
var aim:=Vector3.ZERO
var smooth:=false
var pan:=Vector2.ZERO
var light:=DirectionalLight3D.new()
var fill:=DirectionalLight3D.new()
var stage_floor:MeshInstance3D
var hold:=-1.

func install(plan:Book,graphics:int)->void:
    name="RouteTable"
    book=plan
    var env:=Environment.new()
    env.background_mode=Environment.BG_COLOR
    env.background_color=Color("679a9e")
    env.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color=Color("e2f2ff")
    env.ambient_light_energy=.55
    env.tonemap_exposure=.89
    camera.environment=env
    camera.projection=Camera3D.PROJECTION_ORTHOGONAL
    camera.near=.05
    camera.far=370.
    add_child(camera)
    camera.current=true
    add_child(light)
    light.shadow_enabled=graphics>0
    light.shadow_bias=.035
    light.shadow_normal_bias=.495
    light.directional_shadow_mode=DirectionalLight3D.SHADOW_ORTHOGONAL
    light.directional_shadow_max_distance=137.
    light.basis=Basis.looking_at(Vector3(.52,-.83,-.49).normalized())
    light.light_color=Color("ffe7c3")
    light.light_energy=.47
    add_child(fill)
    fill.light_color=Color("ffede5")
    fill.basis=Basis.looking_at(Vector3(-.7,-.62,.55).normalized())
    fill.light_energy=.117
    stage_floor=MeshInstance3D.new()
    var floor_mat:=ShaderMaterial.new()
    floor_mat.shader=preload("res://play/baize.gdshader")
    var desk:=PlaneMesh.new()
    desk.size=Vector2.ONE*880.
    desk.material=floor_mat
    stage_floor.mesh=desk
    stage_floor.position.y=-3.2
    stage_floor.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    add_child(stage_floor)

func _disc(parent_node:Node3D,place:Vector3,r:float,h:float,base:float,color:Color,bevel:=1.)->MeshInstance3D:
    var item:=Parade.disc(parent_node,r,h,base,color,bevel)
    item.position+=place
    return item

func _verge(center:Vector3,r:float,watery:bool)->void:
    var tint:=Color("5ec6cb") if watery else terrain
    var top:=center-Vector3.UP*(.164 if not watery else 1.21)
    _disc(stage,top,r,.41,-.62,Color("b27946"),.991)
    _disc(stage,top,r*.991,.215,-.215,tint,.934)
    if watery:return

func _picket(s:float,x:float)->void:
    var p:=book.road.at(s,x)
    p=base_pose*p
    Rig.cylinder(stage,p,p+Vector3.UP*1.52,.043,Color("854a2e"))
    var a:=p+Vector3.UP*1.46
    var b:=p+Vector3(.0,1.4,-.7)
    var c:=p+Vector3.UP*1.12
    var corners:=PackedVector3Array([a,b,c])
    var head:=ImmediateMesh.new()
    var tri:=Parade.paint(Color("ffce28"))
    tri.cull_mode=BaseMaterial3D.CULL_DISABLED
    tri.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED
    head.surface_begin(Mesh.PRIMITIVE_TRIANGLES,tri)
    for v in corners:head.surface_add_vertex(v)
    head.surface_end()
    var flag:=MeshInstance3D.new()
    flag.mesh=head
    stage.add_child(flag)

func show_slice()->bool:
    if is_instance_valid(stage):stage.free()
    preview.clear()
    selection={}
    stage=Node3D.new()
    add_child(stage)
    var r:=book.road
    var s:=book.site(book.cursor)
    var index:int=book.job.custom.sites[book.cursor]
    base_pose=r.frame(s,0.).affine_inverse()
    # Show road flowing towards -Z on the table. Driver right is +X.
    base_pose=Transform3D(Basis(Vector3.UP,PI),Vector3.ZERO)*base_pose
    factor=r.span
    var colors:Array=Weather.FIELDS[book.job.zone]
    terrain=Color(colors[0]).lerp(Color(colors[1]),.59)
    var roads:=Roads.new(r.db)
    var machines:=Machinery.new(r.db)
    var lo:=Vector3(-9.,0.,-7.)
    var hi:=Vector3(9.,2.,7.)
    for i in range(index,index+2):
        var segment:Dictionary=r.stretches[i]
        var id:=int(segment.id)
        var model:=machines.apparatus(id,false,false) if id>=1205 else roads.segment(id,false,false)
        if not model:return false
        stage.add_child(model)
        model.transform=base_pose*segment.pose
        var middle:=base_pose*r.at(segment.x)
        var v:Vector3=base_pose*r.at(segment.b)
        lo=lo.min(middle).min(v)
        hi=hi.max(middle).max(v)
        var bridge:bool=id in Book.Course.BRIDGES
        var distance:float=segment.b-segment.a
        var count:=maxi(1,ceili(distance/(7.4*factor)))
        for k in count:
            var at:float=lerpf(segment.a,segment.b,(k+.5)/count)
            var where:=base_pose*r.at(at)
            _verge(where,5.55*factor if i==index else 4.84*factor,bridge)
    for item:Dictionary in book.job.custom.places:
        if item.index!=book.cursor:continue
        var spec:=item.duplicate()
        spec.pivot=base_pose*item.pivot
        var stand:=Parade.build(r.db,spec,stage)
        if not stand:return false
        var p:Vector3=stand.origin
        var high:Vector3=stand.center
        var rad:=float(stand.radius)
        lo=lo.min(p-Vector3.ONE*rad)
        hi=hi.max(high+Vector3(rad,0.,rad))
        var base:=_disc(stage,p,maxf(rad+.46,1.37),.46,-.612,Color("9b603b"),.98)
        base.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON
        _disc(stage,p,maxf(rad+.43,1.34),.184,-.188,terrain,.91)
        preview.append(stand)
        if stand.side==book.side:selection=stand
    _picket(s+4.53,-3.6*factor)
    _picket(s+4.53,3.6*factor)
    truck=Rig.new()
    stage.add_child(truck)
    if not truck.build(book.depot,book.pack,book.job.cargo,true):return false
    var shift:=clampf(-truck.body_center*.46,-.9,2.9)
    truck.transform=base_pose*r.frame(s+shift,.0)
    truck.night(book.job.night)
    truck.roll(.0,.0,.0)
    truck.pose(Vector2.ZERO,Vector2.ZERO,.0,.0)
    var reach:=maxf(absf(lo.x),absf(hi.x))
    radius=maxf(15.*factor,reach*1.46)
    aim=Vector3(0.,maxf(.79,hi.y*.30),-.92)
    if book.tab==0:
        aim.z=clampf((lo.z+hi.z)*.5,-10.*factor,-2.)
        aim.x=clampf((lo.x+hi.x)*.5,-5.,5.)
        radius=maxf(radius,(hi.z-lo.z)*.85)
    if book.tab==1 and selection:
        aim=selection.origin.lerp(selection.center,.41)
        radius=maxf(5.7,maxf(selection.radius*3.64,(selection.center.y-selection.origin.y)*1.69))
    if book.tab==2:
        aim=Vector3(0.,truck.height*.56,0.)
        radius=maxf(7.5,(truck.front-truck.rear)*1.29)
    reset()
    return true

func reset()->void:
    var on_left:=book.tab==1 and book.side<0
    yaw=-.78 if book.tab!=1 or not selection else (.99 if on_left else -.99)
    tilt=.57 if book.tab==0 else (.33 if book.tab==1 else .27)
    zoom=1.
    hold=-1.
    tick(.0)

func orbit(delta:Vector2,step:float)->void:
    yaw-=delta.x
    tilt=clampf(tilt+delta.y,.138,1.42)
    zoom=clampf(zoom*exp(step),.48,2.12)
    tick(.0)

func demo()->void:
    for stand:Dictionary in preview:
        stand.node.perform()
    hold=clock

func tick(dt:float)->void:
    if not stage:return
    clock+=dt
    for stand:Dictionary in preview:
        var display:Displays=stand.node
        display.sample(clock)
    if truck:
        var test:=clock-hold
        var wave:=sin(test*4.86)*exp(-test*1.67) if hold>=0. else .0
        truck.pose(Vector2(wave*.34,.0),Vector2(wave*.2,.0),clock,.0)
    var area:=get_viewport().get_visible_rect().size
    var scale_ui:=minf(area.x/1340.,area.y/820.)
    var w:=area.x/scale_ui
    var h:=area.y/scale_ui
    var dir:=Basis(Vector3.UP,yaw)*Basis(Vector3.RIGHT,-tilt)
    camera.size=radius*zoom*h/maxf(370.,h-398.)
    camera.basis=dir
    offset=dir.x*(-187.)+dir.y*(-83.)
    camera.position=aim+dir.z*86.+offset*camera.size/h
    stage_floor.position.y=minf(-5.,aim.y-5.1)
    stage_floor.position.x=aim.x
    stage_floor.position.z=aim.z
    light.directional_shadow_max_distance=86.+camera.size*1.1
