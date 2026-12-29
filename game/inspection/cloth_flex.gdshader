// Move the center and printed emblem together. Edge loops stay fixed at the hooks.
shader_type spatial;

uniform float drop = 0.0;
uniform vec2 falloff = vec2(0.436, 0.784);
uniform sampler2D weave : source_color, repeat_enable, filter_linear_mipmap_anisotropic;
uniform float roughness : hint_range(0, 1) = 0.91;

void vertex() {
    float r = length(VERTEX.xz);
    float span = falloff.y - falloff.x;
    float t = clamp((r - falloff.x) / span, 0.0, 1.0);
    float slope = 6.0 * t * (1.0 - t) * drop / span;
    VERTEX.y -= drop * (1.0 - t * t * (3.0 - 2.0 * t));
    NORMAL.xz -= NORMAL.y * slope * VERTEX.xz / max(r, 0.0001);
    NORMAL = normalize(NORMAL);
}

void fragment() {
    ALBEDO = COLOR.rgb * texture(weave, UV).rgb;
    ROUGHNESS = roughness;
}
