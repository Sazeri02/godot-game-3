## The couple wait on either side of the cake aisle at Orchard Reception.
## Positions are local to the dance floor. The pair and the 3D toppers
## keep the same left/right order. Times are relative to the handoff.
extends RefCounted
const People:=preload("res://inspection/people.gd")
const Motion:=preload("res://inspection/motion.gd")
const Library:=preload("res://inspection/library.gd")
var couple:Array[Node3D]=[]
var site:Node3D
var cast:People
var floor_y:=.0

var parked_angle:=.0

func install(model:Node3D,db:Library,side:float) ->void:
    site=model
    parked_angle=24.*side
    cast=People.new(db)
    floor_y=float(db.assets[1271].anchors.Dance[1])
    for id in [1076,1075]:
        var guest:=cast.person(id)
        site.add_child(guest)
        couple.append(guest)
    pose(.0,.0,.0)

func pose(t:float,elapsed:float,comfort:float)->void:
    var done:=t>=1.
    var till:=elapsed if done else .0
    for index in 2:
        var guest:=couple[index]
        var row:=cast.record(guest)
        var side:=1. if index else -1.
        var phase:=t*.44+float(index)*.31+till*.36
        var beat:=TAU*phase
        var nod:=smoothstep(.32,.69,till)*(1.-smoothstep(.67,.98,till))
        var look:=smoothstep(1.87,2.86,till)*(1.-smoothstep(4.64,5.92,till))
        var cheer:=comfort*smoothstep(.87,1.,t)*(1.-smoothstep(1.68,2.19,till))
        var sway:=comfort*(1.-smoothstep(4.32,6.,till))
        guest.position=Vector3(side*1.57,floor_y,-1.74)
        var yaw:=-side*(.45+.13*look+.21*(1.-smoothstep(.52,.83,t)))
        guest.basis=Basis(Vector3.UP,yaw)
        cast.gesture(guest,phase)
        Motion.pose(guest,row,"Head",side*(-6.-28.*look+4.*sin(beat)))
        guest.basis=guest.basis*Basis(Vector3.BACK,deg_to_rad(sway*.76*sin(beat*.72)))
        var hand:="_L" if index else "_R"
        Motion.pose(guest,row,"Shoulder"+hand,(-24.+5.8*sin(beat*2.))*cheer-3.*nod)
        Motion.pose(guest,row,"Elbow"+hand,(9.+18.*sin(beat*3.4))*cheer)
        Motion.pose(guest,row,"Hand"+hand,24.*sin(beat*2.37)*cheer)
        if done:
            cast.blink(guest,maxf(nod*.81,maxf(.0,1.-absf(fposmod(till+.74*index,3.77)-2.35)*12.)))
    if done:Motion.pose(site,cast.library.assets[1271],"Platter",parked_angle+15.*sin(till*.48)*comfort)

func portrait(fraction:float) ->Vector3:
    return site.global_transform*Vector3(0,2.055-.21*fraction,-1.79)
