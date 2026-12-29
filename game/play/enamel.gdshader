shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
uniform vec4 paint : source_color = vec4(0.73, 0.2, 0.26, 1.0);
void fragment() {
    float value = max(max(COLOR.r,COLOR.g),COLOR.b);
    float range_rgb = value - min(min(COLOR.r,COLOR.g),COLOR.b);
    float area = smoothstep(.05, .24, range_rgb / max(value,.01));
    ALBEDO = mix(COLOR.rgb, paint.rgb * (.25 + .92 * value), area);
    ROUGHNESS = .34;
    METALLIC = .12;
    SPECULAR = .5;
}
