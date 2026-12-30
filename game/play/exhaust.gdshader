shader_type spatial;
render_mode unshaded, blend_add, cull_back, depth_draw_never, shadows_disabled;
uniform float seconds = 0.;
varying float travel;
varying float jitter;
void vertex() {
    travel = 0.5 - VERTEX.y;
    float a = 6.2831853*UV.x;
    jitter = cos(47.0*travel - 43.0*seconds+5.0*a)*sin(17.0*travel + 19.0*seconds - 3.0*a);
    VERTEX.xz *= 1.+sin(travel*3.14159)*.43+.28*jitter*travel;
}
void fragment() {
    vec3 c = mix(vec3(1.,.95,.58),vec3(1.,.39,.034),smoothstep(.03,.51,travel));
    c = mix(c,vec3(1.,.034,.008),smoothstep(.43,1.0,travel));
    ALBEDO = c*1.42 + max(0.,1.-travel*4.)*vec3(.42,.57,.91);
    ALPHA = clamp((1.0-travel)*1.5+.27*jitter,0.,1.);
}
