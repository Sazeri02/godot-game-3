// Compacted gravel, two faint tire tracks and a striped shoulder.
shader_type spatial;
render_mode diffuse_burley,specular_disabled;
uniform vec3 aggregate:source_color=vec3(.63,.49,.39);
uniform vec2 extent=vec2(3.8,6.7);
uniform vec3 stripe:source_color=vec3(.94,.84,.62);
varying vec3 p;
varying float face;
float grain(vec2 v) {
    vec3 i=fract(vec3(v.xyx)*vec3(.1031,.0987,.1095));
    i+=dot(i,i.yzx+19.5);
    return fract((i.x+i.y)*i.z);
}
void vertex(){
    p=VERTEX;
    face=NORMAL.y;
}
void fragment(){
    vec2 q=p.xz;
    float a=grain(floor(q*9.0));
    float b=grain(floor(q*3.0));
    float t=abs(q.x+.43)-1.;
    vec3 albedo=aggregate*(.88+.12*b+.1*a-.095*(1.-smoothstep(.12,.55,abs(t))));
    float edge=1.-smoothstep(.06,.095,abs(q.x-extent.x+.35));
    float dash=1.-step(1.6,mod(q.y+extent.y,2.38));
    float end=1.-smoothstep(.09,.12,abs(abs(q.y)-extent.y+.46));
    float worn=smoothstep(.08,.52,a+.28*b);
    float mask=max(edge*dash,end*step(q.x,extent.x-.35));
    ALBEDO=mix(albedo,stripe,mask*worn*.86)*(.73+.27*face);
    ROUGHNESS=.9;
}
