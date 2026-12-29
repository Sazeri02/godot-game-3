// Infinite-looking studio plane for the ten still lifes. No time dependency.
shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
uniform vec3 lo : source_color;
uniform vec3 high : source_color;
uniform bool wet;
varying vec2 here;

float field(vec2 p) {
    vec3 s = fract(vec3(p.xyx) * vec3(.1031,.11369,.13787));
    s += dot(s,s.yzx+19.19);
    return fract((s.x+s.y)*s.z);
}

float wash(vec2 p) {
    vec2 a = floor(p);
    vec2 f = fract(p);
    f = f*f*(3.0-2.0*f);
    return mix(mix(field(a),field(a+vec2(1.,0.)),f.x),
               mix(field(a+vec2(0.,1.)),field(a+vec2(1.)),f.x),f.y);
}

void vertex() {
    here = (MODEL_MATRIX * vec4(VERTEX,1.)).xz;
}

void fragment() {
    vec2 p = here;
    if (wet) p.y *= 4.;
    float tooth = wash(p*5.71);
    float patch = .52*wash(p*.171) + .31*wash(p*.629) + .10*wash(p*1.42) + .07*tooth;
    vec3 col = mix(lo,high,smoothstep(.15,.83,patch));
    if (wet) {
        float ripple = wash(p*vec2(1.73,2.6)+.391*patch);
        float rim = 1.-max(dot(NORMAL,VIEW),0.);
        col = mix(col,vec3(.79,.951,.99),.54*rim*rim+.51*smoothstep(.835,.883,ripple));
        ROUGHNESS = .45;
        SPECULAR = .063;
    } else {
        col *= .976 + .045 * tooth;
        ROUGHNESS = 1.;
        SPECULAR = 0.;
    }
    ALBEDO = col;
}

