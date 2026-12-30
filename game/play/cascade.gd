## A folded rock shelf built around a falling stream. Local +Z points
## downstream, Y=0 is the surface of the actual body of water here.
extends Node3D
const CLIFF:=preload("res://play/escarpment.gdshader")
const WATER:=preload("res://play/cataract.gdshader")
const SPRAY:=preload("res://play/spray.gdshader")
const GRAY:=["746f78","7e7d84","77717b","928783","b4a597","999690"]
const WARM:=["92786d","ab8d75","938680","beaa90","e5c396","c2a488"]
var water:=ShaderMaterial.new()
var veil:=ShaderMaterial.new()
var crag:=ShaderMaterial.new()
var rng:=RandomNumberGenerator.new()
var rock:=SurfaceTool.new()
var stream:=SurfaceTool.new()
var mist:=SurfaceTool.new()
var zone:int
var quality:int
var sprouts:Array[Transform3D]=[]
var ledge:=.0
var width:=.0
var warm:=false
var station:=.0

func build(w:Dictionary,level:float,region:int,detail:int,route_seed:int,span:float) -> void:
    name="HighFalls"
    zone=region
    quality=detail
    warm=zone==2
    station=w.at
    rng.seed=route_seed*57+int(w.at)
    var forward:Vector3=w.direction
    forward.y=.0
    forward=forward.normalized()
    var right:=forward.cross(Vector3.UP)
    var plume:Vector3=w.center+right*(17.1+3.5*(span-1.))+forward*(8.4 if zone==1 else 9.8)
    plume.y=level
    var facing:=(-right-forward*1.18).normalized()
    transform=Transform3D(Basis.looking_at(-facing),plume)
    var small:=zone==1
    ledge=8.06 if small else 12.36 if warm else 14.21
    width=3.57 if small else 5.84
    water.shader=WATER
    veil.shader=SPRAY
    crag.shader=CLIFF
    if small:water.set_shader_parameter("pool",Color("5caaa5"))
    rock.begin(Mesh.PRIMITIVE_TRIANGLES)
    stream.begin(Mesh.PRIMITIVE_TRIANGLES)
    mist.begin(Mesh.PRIMITIVE_TRIANGLES)
    _shelf()
    _curtain(-width*.343,width*.48,1.16,ledge)
    _curtain(-width*.742,width*.242,1.22,ledge-.134)
    _curtain(-.015*width,width*.122,1.268,ledge-.07)
    _curtain(.285*width,width*.46,1.036,ledge)
    _curtain(.69*width,width*.246,1.459,ledge-.19)
    _curtain(.897*width,width*.044,1.53,ledge-.38)
    _patch()
    _make(rock,crag,"Gorge")
    _make(stream,water,"River")
    if quality:
        _spray(255 if quality>1 else 139)
        _make(mist,veil,"Spindrift")
    tick(.0)

func _make(st:SurfaceTool,paint:ShaderMaterial,label:String) -> void:
    var piece:=MeshInstance3D.new()
    piece.mesh=st.commit()
    piece.material_override=paint
    piece.name=label
    piece.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    piece.visibility_range_end=174.
    piece.visibility_range_end_margin=3.
    piece.extra_cull_margin=3.
    add_child(piece)

func _triangle(a:Vector3,b:Vector3,c:Vector3,color:Color) -> void:
    var normal:=(c-a).cross(b-a).normalized()
    if normal.length_squared()<.9:return
    rock.set_normal(normal)
    rock.set_color(color)
    rock.add_vertex(a)
    rock.add_vertex(b)
    rock.add_vertex(c)

func _column(x:float,z:float,height:float,rx:float,rz:float,grass:=false) -> void:
    var cuts:=8
    var tint:=Color((WARM if warm else GRAY)[rng.randi_range(0,5)])
    var topper:=Color("95a84e" if warm else "8c9d43") if grass else tint.lightened(.09)
    var levels:=[-3.98,height*.29,height*.69,height-.62,height-.09,height]
    var scale_at:=[1.12,1.154,1.06,.971,1.011,.87]
    var rings:Array[PackedVector3Array]=[]
    var phase:=rng.randf_range(.0,.42)
    var tilt:=rng.randf_range(-.19,.18)
    var shift:=rng.randf_range(-.19,.1)
    for j in levels.size():
        var ring:=PackedVector3Array()
        for i in cuts:
            var t:=phase+i*TAU/cuts
            var radius:=float(scale_at[j])*rng.randf_range(.93,1.08)
            var y:float=levels[j]+rng.randf_range(-.24,.24)
            var v:=Vector3(x+radius*cos(t)*rx+y*tilt,y,z+radius*sin(t)*rz+y*shift)
            ring.append(v)
        rings.append(ring)
    for j in range(1,rings.size()):
        for i in cuts:
            var next:=(i+1)%cuts
            var a:=rings[j-1][i]
            var b:=rings[j-1][next]
            var c:=rings[j][next]
            var d:=rings[j][i]
            var hue:=topper.darkened(.12) if j==5 and grass else tint.darkened(rng.randf_range(.0,.16))
            _triangle(a,b,c,hue)
            _triangle(a,c,d,hue)
            if j==5:_triangle(Vector3(x+height*tilt,height,z+height*shift),d,c,topper)
    if grass and rng.randf()<.53:
        var pt:=Vector3(x+height*tilt,height-.27,z+height*shift)
        var scale0:=rng.randf_range(.52,.91)
        sprouts.append(Transform3D(Basis(Vector3.UP,rng.randf()*TAU).scaled(Vector3.ONE*scale0),pt))

func _shelf()->void:
    for i in range(-4,5):
        var x:=i*3.62
        var rise:=1.-smoothstep(5.,18.,absf(x))
        var top:=.6+rise*(ledge-1.45+rng.randf_range(-1.8,.97))
        _column(x,-5.1,top,3.98,4.26,true)
        _column(x,-8.95,top+rng.randf_range(1.2,4.8),4.12,3.85,true)
    for side in [-1.,1.]:
        for i in 5:
            var x:float=side*(width*.83+3.11+i*1.64)
            var z:=rng.randf_range(-2.2,.329)+i*.42
            var top:=maxf(3.48,ledge+rng.randf_range(-1.76,2.3)-i*1.8)
            _column(x,z,top,rng.randf_range(1.85,3.4),2.16,true)
            if i>0:_column(x-side*.47,z+2.14,top*rng.randf_range(.28,.56),2.21,2.36,true)
    # A dark unbroken backing and irregular undercut lip behind the streams.
    var deep:=Color("665652" if warm else "5d5660")
    var a:=Vector3(-width-1.,-4.,-.46)
    var b:=Vector3(width+1.,-4.,-.46)
    var c:=Vector3(width+1.,ledge-.17,-.46)
    var d:=Vector3(-width-1.,ledge-.17,-.46)
    _triangle(a,d,c,deep)
    _triangle(a,c,b,deep)
    for i in range(-3,4):
        _column(width*i*.26,-1.71,ledge-.34-rng.randf_range(.0,.57),1.76,1.72)
    for i in 27:
        var x:=rng.randf_range(-width-2.7,width+2.7)
        var radius:=rng.randf_range(.37,1.6)
        var z:=rng.randf_range(.0,3.6)
        if absf(x)<width*.74:z*=.62
        _column(x,z,radius*.91,radius*1.21,radius)

func _ribbon(st:SurfaceTool,row:PackedVector3Array,prev:PackedVector3Array,v:float,step:float,foam:bool)->void:
    var up:=Vector3.UP if foam else Vector3.BACK
    for j in range(row.size()-1):
        var at:=j+1
        for item in [prev[j],row[j],prev[at],prev[at],row[j],row[at]]:
            var uv:=Vector2(item.x,0.)
            var u:=v if item==row[j] or item==row[at] else v-step
            uv.y=item.z if foam else u*6.5
            st.set_normal(up)
            st.set_uv(uv)
            st.set_color(Color(1. if foam else .0,clampf(u,.0,1.),.0,1.))
            st.add_vertex(item)

func _curtain(x:float,b:float,start:float,h:float)->void:
    var last:=PackedVector3Array()
    var slices:=24
    var sections:=maxi(3,ceili(b*2.2))
    var ripple:=rng.randf_range(.07,.33)
    for k in range(-1,slices+1):
        var t:=float(k)/slices
        var layer:=PackedVector3Array()
        for j in range(sections+1):
            var u:=float(j)/sections
            var bx:=x+(u-.5)*b
            var side:=sin(bx*5.91+t*2.7)+.41*sin(bx*11.+t*7.9)
            var xx:=bx+(u-.5)*b*t*.093+side*t*.077
            var y:=h-maxf(.0,t*t)*(h+.56)+.036*side
            var z:=start+t*(1.89+ripple)+.19*side
            if k==-1:z=-4.62
            layer.append(Vector3(xx,y,z))
        if k>=0:
            _ribbon(stream,layer,last,t,1./slices,false)
        last=layer

func _patch()->void:
    var prev:=PackedVector3Array()
    for k in 8:
        var t:=float(k)/7.
        var row:=PackedVector3Array()
        for j in 36:
            var x:=(2.*j/35.-1.)*(width+1.19)
            var z:=1.27+t*(3.6+.51*sin(x*2.61)+.56*sin(x*4.97)+1.67*(1.-absf(x/width)))
            var y:=.03+.49*(1.-t)+.18*sin(x*9.14+t*2.14)*(1.-t)-.136*t*t
            row.append(Vector3(x,y,z))
        if k>0:_ribbon(stream,row,prev,t,1./7.,true)
        prev=row

func _spray(count:int)->void:
    for i in count:
        var pt:=Vector3(rng.randf_range(-width*.86,width*.86),.13,rng.randf_range(2.7,3.51))
        var shade:=Color(rng.randf(),rng.randf(),rng.randf(),rng.randf())
        for uv in [Vector2.ZERO,Vector2.RIGHT,Vector2.ONE,Vector2.ZERO,Vector2.ONE,Vector2.DOWN]:
            mist.set_normal(Vector3.UP)
            mist.set_uv(uv)
            mist.set_color(shade)
            mist.add_vertex(pt)

func tick(seconds:float)->void:
    water.set_shader_parameter("seconds",seconds)
    if quality:veil.set_shader_parameter("seconds",seconds)
