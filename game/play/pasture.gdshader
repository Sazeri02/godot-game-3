// Low vegetation painted in world metres. COLOR.r measures bare dirt/rock.
shader_type spatial;
render_mode diffuse_burley, specular_disabled;
uniform vec3 low : source_color = vec3(.4,.56,.2);
uniform vec3 high : source_color = vec3(.8,.9,.3);
uniform vec3 stone : source_color = vec3(.44,.36,.28);
uniform vec3 verge : source_color = vec3(.83,.68,.37);
varying vec3 here;

float scatter(vec2 p) {
    vec3 h = fract(vec3(p.xyx) * vec3(.1031,.11369,.13787));
    h += dot(h,h.yzx+21.09);
    return fract((h.x+h.y)*h.z);
}
float wash(vec2 p) {
    vec2 a = floor(p), f = fract(p);
    f = f*f*(3.-2.*f);
    return mix(mix(scatter(a),scatter(a+vec2(1.,0.)),f.x),
        mix(scatter(a+vec2(0.,1.)),scatter(a+vec2(1.)),f.x),f.y);
}
void vertex() {
    here = (MODEL_MATRIX * vec4(VERTEX,1.)).xyz;
}
void fragment() {
    vec2 p = here.xz + vec2(here.y*.57,here.y*.23);
    float tooth = wash(p*7.5);
    float grain = wash(p*1.02);
    float dab = wash(p*.24);
    float mass = wash(p*.051);
    float patch = .48*mass + .34*dab+.13*grain + .05*tooth;
    vec3 col=mix(low,high,smoothstep(.165,.794,patch));
    col=mix(col,stone,smoothstep(.25,.86,COLOR.r+(grain-.5)*.35));
    col=mix(col,verge,smoothstep(.35,.97,COLOR.g+.19*(tooth-.5)+.17*(dab-.5))*.82);
    ALBEDO=col*(.97+.074*(tooth-.5)+.043*grain)*COLOR.b;
    ROUGHNESS = .95;
}
