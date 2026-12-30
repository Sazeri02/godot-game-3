## Draw the fixed faces at triple resolution with Godot fonts and vector paths.
## The driving HUD supplies the animated needles, values and hot button states.
extends "res://ui/paper.gd"

func _draw() -> void:
    draw_set_transform(Vector2.ZERO,.0,Vector2.ONE*3.)
    for i in 4:_arc_face(Vector2(150.,275.+80.*i),bool(i%2),i>=2)
    for i in 2:
        _face(Vector2(381.,78.+i*160.),bool(i))
        symbol("shield",Vector2(561.,24.+48.*i),18.,SKY if i else FOAM,INK)
    for i in 3:
        var icon:=str(["pause","eye","photo"][i])
        round_button(icon,Vector2(499.,36.+80.*i),icon,"",30. if i==0 else 26.)

func _arc_face(center:Vector2,alarm:bool,contrast:bool) -> void:
    var radius:=246.
    var arc_span:=.541
    var from:=-TURN-arc_span
    var to:=-TURN+arc_span
    arc(center+Vector2(1.,3.),radius,from,to,SHADE,33.,true)
    arc(center,radius,from,to,COCOA,29.,true)
    arc(center,radius,from,to,IVORY,25.,true)
    arc(center,radius,from,to,Color("762f28"),21.,true)
    var colors:=[Color("f4554d"),Color("ffb932"),Color("7ac64b"),Color("ffb932"),Color("f4554d")]
    var zones:=[-1.,-.69,-.324,.324,.69,1.]
    if contrast:
        colors=[Color("e63b27"),SUN,Color("40cadd"),SUN,Color("e63b27")]
    if alarm:
        colors=[colors[2],colors[2],colors[2],colors[3],colors[4]]
    for n in 5:
        var a:float=-TURN+float(zones[n])*arc_span
        var b:float=-TURN+float(zones[n+1])*arc_span
        var color:Color=colors[n]
        if n==0 or n==4:
            var angle:=a if n==0 else b
            dot(center+Vector2.from_angle(angle)*radius,9.4,color)
        arc(center,radius,a+.001,b-.001,color,18.25)
        arc(center,radius+6.,a+.003,b-.003,color.lightened(.27),2.13)
        if n:
            var vec:=Vector2.from_angle(a)
            line(center+vec*(radius-9.3),center+vec*(radius+9.3),COCOA,1.29)
    for k in 17:
        var axis:=Vector2.from_angle(lerpf(from,to,k/16.))
        line(center+axis*(radius+10.),center+axis*(radius+6.1),IVORY,1.8)

func _face(anchor:Vector2,mph:bool) -> void:
    var radius:=69.
    var start:=PI*.753
    var sweep:=PI*1.494
    dot(anchor+Vector2(.0,4.),radius+5.,SHADE)
    dot(anchor,radius+3.5,COCOA)
    dot(anchor,radius+1.6,IVORY)
    dot(anchor,radius-3.,STEEL)
    dot(anchor,radius-5.9,Color("242b36"))
    arc(anchor,radius-5.,-PI+.2,-.2,Color("4b5f6e"),2.5,true)
    var steps:=5 if mph else 8
    for i in steps*4+1:
        var dir:=Vector2.from_angle(start+sweep*i/(steps*4.))
        var large:=i%4==0
        var risk:=i>=steps*3.38
        var color:=FLAME if risk else IVORY
        line(anchor+dir*60.,anchor+dir*(53. if large else 57.),color,2.3 if large else 1.4)
        if large:
            text_at(str(roundi(i*2.5)),anchor+dir*44.,13,IVORY)
    text_at("mph" if mph else "km/h",anchor+Vector2(0,46.),14,IVORY,.5,55.,true)
