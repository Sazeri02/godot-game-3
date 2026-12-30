shader_type spatial;
render_mode unshaded,cull_disabled,depth_draw_never;
uniform float seconds;
varying float strength;
void vertex(){
    float t=fract(seconds*(.53+COLOR.r*.6)+COLOR.a);
    vec3 base=VERTEX;
    base.x+=(COLOR.r-.5)*t*2.85;
    base.z+=t*1.91;
    base.y+=t*(1.-t)*5.*COLOR.g+.24;
    vec4 point=MODELVIEW_MATRIX*vec4(base,1.);
    point.xy+=(UV-.5)*(.064+pow(COLOR.b,4.)*1.62)*(.4+t);
    POSITION=PROJECTION_MATRIX*point;
    strength=(1.-pow(COLOR.b,3.)*.83)*smoothstep(.0,.14,t)*(1.-smoothstep(.56,1.,t));
}
void fragment(){
    float d=length(UV-.5);
    ALBEDO=vec3(.89,1.,1.);
    ALPHA=(1.-smoothstep(.18,.5,d))*strength;
}
