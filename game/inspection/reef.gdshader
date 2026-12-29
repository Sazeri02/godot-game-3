// Quiet sand ripples lit by caustics. Playhead comes from the scene for stills.
shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
uniform float beat = 0.0;
varying vec2 place;

void vertex() {
    place=(MODEL_MATRIX * vec4(VERTEX,1.0)).xz;
}
vec2 point(vec2 p) {
    vec2 h=vec2(dot(p,vec2(144.5,51.7)), dot(p,vec2(71.1,133.5)));
    return fract(sin(h)*15372.782);
}
float glaze(vec2 p) {
    vec2 q=floor(p);
    vec2 f=fract(p);
    vec2 m=vec2(6.0);
    for (int x=-1; x<2; x++){
        for (int y=-1; y<2; y++){
            vec2 u=vec2(float(x),float(y));
            vec2 o=u-f+.5+.379*sin(beat*.758+6.283*point(q+u));
            float d=dot(o,o);
            m=vec2(min(d,m.x),min(max(d,m.x),m.y));
        }
    }
    return 1.0-smoothstep(0.0,0.118,m.y-m.x);
}
void fragment() {
    vec2 p=place+vec2(cos(place.y*5.93-beat*.582),sin(place.x*4.57))*.041;
    float dune=sin(17.0*p.y-6.5*p.x+sin(p.x*1.7));
    float grain=point(floor(place*83.2)).x;
    float fleck=glaze(p*2.2);
    ALBEDO = mix(vec3(.274,.396,.284),vec3(.613,.591,.421),.47+dune*.17+grain*.12);
    ALBEDO *= vec3(.76, .93, 1.0)+fleck*.36;
    ROUGHNESS=.91;
    SPECULAR=.1;
}

