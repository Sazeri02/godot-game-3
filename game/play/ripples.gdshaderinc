uniform vec3 deep : source_color = vec3(.094,.58,.63);
uniform vec3 shallows : source_color = vec3(.27,.83,.76);
uniform vec3 foam : source_color = vec3(.93,.98,.94);
uniform float seconds;
uniform float speed = 1.;
varying vec3 here;
#ifdef PORTRAIT
uniform vec3 swimmer;
varying vec3 position_in_world;
#endif
float noise(vec2 p){
    vec3 h=fract(vec3(p.xyx)*vec3(.1031,.11369,.11787));
    h+=dot(h,h.yzx+13.76);
    return fract((h.x+h.y)*h.z);
}
float current(vec2 p){
    vec2 a=floor(p), f=fract(p);
    f=f*f*(3.-2.*f);
    return mix(mix(noise(a),noise(a+vec2(1.,0.)),f.x),mix(noise(a+vec2(0.,1.)),noise(a+vec2(1.)),f.x),f.y);
}
void vertex() {
    here=VERTEX;
#ifdef PORTRAIT
    position_in_world=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
#endif
    VERTEX.y+=.026*sin(VERTEX.z*2.6+seconds*2.05)+.019*sin(VERTEX.x*1.91-seconds*1.91);
}
void fragment(){
    vec2 uv=here.xz;
    float t=seconds*speed;
    float w=current((uv-vec2(t,.61))*vec2(.47,1.12));
    float rip=current((uv+vec2(-t*1.68,w*.48))*vec2(1.13,5.3));
    float wave = abs(w - .52+.18*(rip-.5));
    float crest=1.-smoothstep(.006,.04,wave);
    float white=smoothstep(.6,.79,.67*w+.33*rip)+crest*.36*smoothstep(.6,.8,rip);
    float rim=1.-clamp(dot(NORMAL,VIEW),0.,1.);
    vec3 tone=mix(deep,shallows,.25+w*.47+.22*rip);
    ALBEDO=mix(tone,foam,clamp(.55*rim*rim+.93*white,0.,1.));
    ROUGHNESS=.34;
    SPECULAR=.19;
#ifdef PORTRAIT
    // A clear patch follows only the suspended photo subject. The rest
    // of the water stays dense, even when the camera is pulled back.
    float pool = 1.0-smoothstep(2.2,5.81,distance(position_in_world,swimmer));
    ALBEDO=mix(ALBEDO,mix(deep,shallows,.84),.42*pool);
    ALPHA=mix(1.0,.345+.24*white,pool);
    SPECULAR=.15-.104*pool;
#endif
}
