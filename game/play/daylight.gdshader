// Scattered cumulus. Ray/plane intersection keeps the same canopy when turning.
shader_type sky;
render_mode use_half_res_pass;
uniform vec3 zenith : source_color = vec3(.11,.42,.99);
uniform vec3 horizon : source_color = vec3(.85,.95,1.);
uniform vec3 silver : source_color = vec3(1.);
uniform vec3 shade : source_color = vec3(.65,.79,.98);
uniform vec3 sun = vec3(-.52,.49,.7);
uniform float cloud_cover = .5;
uniform float crystal = 0.;
uniform float hours = 0.;
float hash(vec2 p) {
    vec3 q = fract(vec3(p.xyx) * vec3(.1031,.1030,.0973));
    q += dot(q, q.yzx+33.33);
    return fract((q.x+q.y)*q.z);
}
float puff(vec2 p) {
    vec2 a = floor(p), v = fract(p);
    v = v*v*(3.0-2.0*v);
    return mix(mix(hash(a),hash(a+vec2(1.,0.)),v.x),mix(hash(a+vec2(0.,1.)),hash(a+1.),v.x),v.y);
}
float weather(vec2 p){
    mat2 turn = mat2(vec2(1.6,1.21),vec2(-1.21,1.6));
    float n=puff(p)*.55; p=turn*p+1.;
    n+=.23*puff(p); p=turn*p;
    n+=.135*puff(p); p=turn*p;
    return n+.085*puff(p);
}
void sky() {
    vec3 d = EYEDIR;
    float height = max(d.y,0.);
    float a = pow(min(1.,height*1.41),.59);
    vec3 base = mix(horizon,zenith,a);
    float arc = max(0.,dot(sun,d));
    base+=silver*(pow(arc,18.)*.36+pow(arc,188.)*.74+.6*smoothstep(.998,.9991,arc));
    if (crystal>.1) {
        vec2 g = vec2(atan(d.z,d.x),asin(d.y))*102.;
        float pixel = 1.-smoothstep(.0,.164,length(fract(g)-.5));
        float star=step(.949,hash(floor(g)));
        base += crystal * pixel*star*(.91+.09*sin(hours*2.+g.x))*smoothstep(0.,.15,d.y);
    }
    vec2 p = 1.55*d.xz/(.17+height) + vec2(hours*.006,0.);
    float field = weather(p)+cloud_cover-.5;
    float edge = weather(p+vec2(.02,.15)) + cloud_cover-.5;
    float cover = smoothstep(.534,.619,field)*smoothstep(.008,.132,height);
    vec3 clouds = mix(shade,silver,smoothstep(-.06,.218,field-edge+.053));
    clouds=mix(clouds,silver,.42*smoothstep(.49,.73,field));
    COLOR = mix(base,clouds,cover*.944);
}
