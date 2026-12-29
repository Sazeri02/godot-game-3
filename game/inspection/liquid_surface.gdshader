// A bounded free-surface pose for a mesh authored in local metres.
// Only the top edge of the vertical tank wall follows the wave.
shader_type spatial;
render_mode cull_back, blend_mix;

uniform vec2 grade = vec2(0.0);
uniform vec3 local_offset = vec3(0.0);
uniform float opacity : hint_range(0, 1) = 0.6;
uniform float roughness : hint_range(0, 1) = 0.2;
uniform vec2 layer = vec2(-0.25, -0.16);

void vertex() {
    vec3 local = VERTEX + local_offset;
    float weight = smoothstep(layer.x, layer.y, local.y);
    VERTEX.y += dot(local.xz, grade) * weight;
    NORMAL.xz -= NORMAL.y * grade * weight;
    NORMAL = normalize(NORMAL);
}
void fragment() {
    ALBEDO = COLOR.rgb;
    ROUGHNESS = roughness;
    ALPHA = opacity;
}
