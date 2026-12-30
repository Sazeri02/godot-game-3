shader_type spatial;
render_mode cull_disabled,specular_schlick_ggx,diffuse_burley;

uniform float seconds;
uniform vec3 pool:source_color=vec3(.04,.67,.75);
uniform vec3 froth:source_color=vec3(.97,1.,.99);

float random(vec2 p) {
    vec3 h=fract(vec3(p.xyx)*vec3(.1031,.11369,.11787));
    h+=dot(h,h.yzx+13.76);
    return fract((h.x+h.y)*h.z);
}
float wash(vec2 p) {
    vec2 a=floor(p), f=fract(p);
    f=f*f*(3.-2.*f);
    return mix(mix(random(a),random(a+vec2(1.,0.)),f.x),mix(random(a+vec2(0.,1.)),random(a+vec2(1.,1.)),f.x),f.y);
}

void vertex() {
    if (COLOR.r<.5) {
        VERTEX.z+=.034*sin(UV.y*8.-seconds*5.+UV.x*6.1);
    } else {
        VERTEX.y+=.041*sin(seconds*4.+UV.x*6.);
    }
}
void fragment() {
    float t=seconds;
    vec2 axis=vec2(UV.x,UV.y-t*3.36);
    float band=wash(axis*vec2(2.76,.88));
    float streak=wash((axis+vec2(.0,-t*.72))*vec2(7.61,1.34));
    float thread=wash((axis+vec2(.0,t*.23))*vec2(18.6,1.79));
    float texture_value=.48*band+.35*streak+.17*thread;
    float shade=wash(vec2(UV.x*1.21,t*.24));
    float base=mix(.19,.63,shade);
    float jet=.6*smoothstep(.44,.74,texture_value)+.18*smoothstep(.56,.82,thread);
    float foam=base+jet+.57*pow(1.-COLOR.g,6.)+.44*smoothstep(.68,1.,COLOR.g);
    if(COLOR.r>.5) {
        float weight=wash(vec2(UV.x*2.2,UV.y*2.2-t*1.26));
        foam=.18+.65*(1.-COLOR.g)+.42*weight+.42*smoothstep(.55,.77,texture_value);
        foam-=.56*smoothstep(.72,.97,COLOR.g);
    }
    ALBEDO=mix(pool,froth,clamp(foam,.0,1.));
    EMISSION=ALBEDO*.44;
    ROUGHNESS=.37;
    SPECULAR=.33;
}
