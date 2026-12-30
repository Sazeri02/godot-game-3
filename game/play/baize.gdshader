// Cutting mat under the live miniature.
shader_type spatial;
render_mode diffuse_burley,specular_disabled;
varying vec2 at;

void vertex() {
    at = (MODEL_MATRIX * vec4(VERTEX,1.)).xz;
}
float grid(vec2 p,float thickness) {
    vec2 dist = abs(fract(p-.5)-.5) / max(fwidth(p),vec2(.001));
    return 1.-smoothstep(thickness,thickness+1.,min(dist.x,dist.y));
}
void fragment() {
    float grain=fract(52.982*fract(dot(FRAGCOORD.xy,vec2(.06711,.005837))));
    float lines=.022*grid(at,.19)+.064*grid(at*.2,.54);
    vec3 green=vec3(.204,.487,.466)+lines+(grain-.5)*.022;
    if (!OUTPUT_IS_SRGB)green=pow(green,vec3(2.2));
    ALBEDO=green;
    ROUGHNESS=1.;
}
