// Retaining stones. Both wall axes share the same scale at the corner.
shader_type spatial;
render_mode diffuse_burley,specular_disabled;
uniform vec3 face:source_color=vec3(.63,.49,.39);
uniform vec3 trim:source_color=vec3(.9,.79,.61);
uniform vec3 vine:source_color=vec3(.32,.47,.18);
uniform float cover=.25;
varying vec3 p;
varying float depth;

float noise(vec2 v) {
    vec3 i=fract(vec3(v.xyx)*vec3(.1031,.0987,.1095));
    i+=dot(i,i.yzx+19.5);
    return fract((i.x+i.y)*i.z);
}
float wash(vec2 x) {
    vec2 i=floor(x);
    vec2 u=smoothstep(vec2(.0),vec2(1.),fract(x));
    return mix(mix(noise(i),noise(i+vec2(1,0)),u.x),mix(noise(i+vec2(0,1)),noise(i+vec2(1,1)),u.x),u.y);
}
void vertex() {
    p=VERTEX;
    // V on a box wall runs from the top to the bottom. UV.y at the
    // upper edge is zero, and both upper vertices have positive Y.
    depth=(abs(NORMAL.y)>.5) ? step(VERTEX.y,0.)*2.*abs(VERTEX.y) : UV.y*2.*abs(VERTEX.y);
}
void fragment() {
    float length_m=p.x+p.z;
    float grain=wash(vec2(length_m,p.y)*12.5);
    float patches=wash(vec2(length_m,p.y)*1.7);
    float v=depth*2.5+(grain-.5)*.044+patches*.088;
    float row=floor(v);
    float u=length_m*(1.06+.26*noise(vec2(row,row)))+row*.494+.188*noise(vec2(10.,row))+(grain-.5)*.031;
    float id=noise(vec2(floor(u),row));
    vec2 edge=fract(vec2(u,v));
    vec2 bevel=abs(edge-.5)-vec2(.424,.353);
    float stone=length(max(bevel*vec2(1.,.52),vec2(0.)))+min(max(bevel.x,bevel.y),0.);
    float shadow=1.-smoothstep(.044,.066,stone);
    float light=(.85+.29*id+.073*(grain-.5)+.13*(patches-.5));
    vec3 pigment=face*light;
    pigment=mix(pigment,trim*light,1.-smoothstep(.11,.13,depth));
    pigment+=.12*(1.-smoothstep(.014,.129,edge.y))-.105*smoothstep(.81,.97,edge.y);
    vec3 brick=mix(face*.56,pigment,shadow);
    float fringe=smoothstep(.36,.7,patches+.22*grain-depth*.092);
    float trail=wash(vec2(length_m*3.4,depth*1.57))*.76+fringe*.34+.1*grain;
    float moss=smoothstep(.627,.70,trail+cover*.28-.19*depth);
    ALBEDO=mix(brick,vine*(.7+.5*grain+.16*patches),moss);
    ROUGHNESS=.95;
}
