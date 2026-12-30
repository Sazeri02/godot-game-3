## A test driver limited to the same throttle, brake, steering and brace as a player.
## It cannot advance the car directly, clear gates, transport cargo or change timers.
extends RefCounted
const Drive := preload("res://play/drive.gd")
var counter := 0
var speed := 9.
var lane := 0.
var brake := 0.
var gas := 0.
var steer := 0.
var grip := false
var horn := false
var careful := false
var precise := false
var pace := 1.
var gather := .74
var clearance := .34

func read(d: Drive) -> void:
    var v := maxf(d.v,0.)
    var ahead := clampf(v*.92,4.3,15.)
    var curve := d.route.bend(d.s+ahead*.38,4.)
    var look := d.route.at(d.s+ahead)-d.route.at(d.s)
    var dir := d.route.tangent(d.s,1.42)
    var next_bend := Vector2(dir.x,dir.z).angle_to(Vector2(look.x,look.z))
    var speed_goal := minf(d.speed_limit*.88,14.)
    var cautious = d.job.kind in ["bear","live","quiet"]
    if d.job.kind == "tow": speed_goal=11.
    if cautious: speed_goal=9.
    if d.job.kind in ["fish","liquid","stack","glass","cake"]: speed_goal=11.65
    var aim := .0
    for i in range(d.last_stamp+1, d.route.stamps.size()):
        var stamp := d.route.stamps[i]
        if stamp.s < d.s-.8 or stamp.picked: continue
        if d.route.wide:
            if stamp.s-d.s<maxf(35.,v*3.65):aim=stamp.x*.93
        elif stamp.s - d.s < maxf(18.,v*1.72): aim=stamp.x*.58
        break
    if precise and not d.route.wide:
        aim*=gather/.58
        speed_goal*=pace*(1.075 if cautious else 1.)
        if d.setup.truck==22:speed_goal*=1.09
    var blocker := false
    var traffic := false
    var braking_dist := 100.
    for g in d.world.gates:
        if g.value > .998: continue
        var dx := float(g.s) - d.s - d.nose
        if dx>-.05 and dx<40.:
            braking_dist=minf(braking_dist,dx-.71)
    for obstacle in d.world.obstacles:
        if obstacle.hit or obstacle.done or obstacle.type=="break": continue
        var gap: float = obstacle.s-d.s-d.nose
        if gap < d.tail-5. or gap>(39. if precise else 35.): continue
        var from_side := signf(obstacle.x)
        match obstacle.type:
            "traffic","park":
                if precise and not d.route.wide and gap>minf(-7.,d.tail-d.nose-1.):
                    var evade:=float(obstacle.w)+d.width*.43+clearance
                    var edge:=absf(float(obstacle.x))-evade
                    var lane_limit:=minf(1.24,d.right_bound*.8)
                    aim=-from_side*clampf(-edge,.48,lane_limit)
                    if gap<24.:speed_goal=minf(speed_goal,10.75)
                    traffic=true
                    blocker=true
                elif gap>minf(-8.,d.tail-d.nose-2.):
                    aim=-from_side*minf(1.37*d.route.span,d.right_bound*.83)
                    if gap<16.: speed_goal=minf(speed_goal,8.4)
                    blocker = true
            "animal","rolling":
                var future := float(obstacle.x)+float(obstacle.speed)*maxf(.0,gap/maxf(1.,v))*(1. if obstacle.type=="animal" else -1.)
                if gap>0 and (absf(future)<4. or absf(float(obstacle.x))<3.):
                    braking_dist=minf(braking_dist,gap-float(obstacle.l)-1.1)
                    blocker=true
            "tool","iron":
                if gap<14. and gap>-6.:
                    aim = from_side*(.57 if obstacle.type=="tool" else -.89)
                    blocker = true
    if not blocker and d.route.is_bridge(d.s+3.): aim*=.42
    var action := .0
    for sample in [0.,5.,11.,19.]:
        var turn := absf(d.route.bend(d.s+sample,3.))
        var possible := sqrt((4.5 if cautious else 5.9)/maxf(turn,.009))
        var limit = possible+.14*sample
        if turn>.036: action=1.
        if sample<10.:
            var track := d.route.road(d.s+sample)
            if int(track.id) in [1238,1242,1254,641,642,639,643]:
                var crossing:=7.65 if precise and not cautious else 6.9
                limit=minf(limit,crossing+.24*sample)
                action=1.2
            if int(track.id) in [651,653,654,657,660] and cautious:
                limit=minf(limit,6.+.15*sample)
        speed_goal=minf(speed_goal,limit)
    var braking_force := clampf(d.tire_slip*4.8,2.7,6.)
    if braking_dist < 50.:
        speed_goal = minf(speed_goal,sqrt(2.*braking_force*maxf(0.,braking_dist)))
    if precise and d.setup.truck==22 and not cautious and braking_dist>21.:speed_goal=maxf(speed_goal,minf(d.speed_limit,8.24))
    if careful: speed_goal *= .82
    if d.route.finish-d.s<10.: speed_goal=minf(speed_goal,8.2)
    if d.load_state.risk>.74: speed_goal=minf(speed_goal,6.5)
    var offset := aim-d.x
    var dir_wanted := clampf(offset*.13,-.29,.29)
    var aim_angle := next_bend*.57 + dir_wanted - d.yaw
    var assist := float([.995,.76,0.][d.steering_assist])
    var wb := maxf(d.axles.x-d.axles.y,1.25)
    var curvature := (1.-assist)*atan(curve*wb)
    var movement := clampf(1.24*aim_angle + curvature - d.side_speed*.083 + assist*d.x*.085,-1.,1.)
    steer = clampf(movement*1.48,-1.,1.)
    # Compensate for the centring assist and steer early with a long wheelbase.
    if d.route.wide or (precise and d.steering_assist!=2):
        var steering_gain:=maxf(.31,5.4/(v+1.))
        var angle:=clampf((aim-d.x)*(.097 if d.route.wide else (.153 if traffic else .124)),-.27,.27)
        var requested:=atan(wb*curve)*(1.-assist)+1.13*(angle-d.yaw)
        if not d.route.wide:requested-=d.side_speed*.082
        requested+=assist*steering_gain*(.18*d.x+.97*d.yaw)
        var scale:=float([.53*.86,.75,1.][d.steering_assist])*minf(.46,clampf(.52-v*.019,.225,.52)*2.66/wb)
        steer=clampf(requested/maxf(scale,.04),-1.,1.)
    elif d.steering_assist == 2: steer = clampf((aim_angle*1.5+curvature)*2.63,-1.,1.)
    lane=aim
    speed=speed_goal
    gas=clampf((speed_goal-v)*.61+(.29 if precise else .18),0.,1.)
    brake=clampf((v-speed_goal-.2)*.63,0.,1.)
    if v<.28 and speed_goal<.14:
        gas=0.
        brake=0.
    grip=(action>1.01 or d.load_state.risk>.55 or (v>7. and absf(steer)>.54)) and d.load_state.brace>.18
    horn=d.job.kind=="haunt" and d.load_state.shiver>.62

func step(d:Drive,dt:float) -> void:
    counter+=1
    if counter%5==1: read(d)
    d.tick(dt,gas,brake,steer,grip,horn)
