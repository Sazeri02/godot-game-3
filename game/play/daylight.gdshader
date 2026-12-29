// Billows in angular space stay on the horizon as the truck turns. The
// apparent depth of each puff comes from the front half of its round cap.
shader_type sky;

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

float cap(vec2 p, float radius) {
    return radius*radius - dot(p,p);
}

float union_caps(float a, float b) {
    float pinch = max(.0015 - abs(a-b), 0.);
    return max(a,b) + 166.67*pinch*pinch;
}

float billow(vec2 p, float seed) {
    float body = cap((p-vec2(-.015,.013))*vec2(.76,1.19), .143);
    float top = cap(p-vec2(-.053,.102+seed*.042),.123);
    float left = cap(p-vec2(-.195,.007),.102);
    float right = cap(p-vec2(.156,.043+seed*.04),.115);
    float tip = cap(p-vec2(.279,-.017),.077);
    float crest = cap(p-vec2(.074,.126),.091+seed*.014);
    float edge = cap(p-vec2(-.302,-.036),.056+seed*.013);
    float front = cap(p-vec2(.091,-.009),.124);
    return union_caps(union_caps(union_caps(body,front),union_caps(top,crest)),
                      union_caps(union_caps(left,edge),union_caps(right,tip)));
}

vec3 clouds(vec3 bg, vec2 sky_uv, float count, float level, float lift, float shift, float diffuse) {
    float longitude = sky_uv.x*count + shift;
    vec2 seed = vec2(mod(floor(longitude),count),count);
    float a = hash(seed);
    float b = hash(seed+7.2);
    float storm = smoothstep(.49,.655,cloud_cover);
    float extent = (.58+.36*a) * (.93+.22*storm);
    vec2 p = vec2(fract(longitude)-.5+.112*(b-.5),
        (sky_uv.y - level - lift*(b-.5)) * count/TAU);
    p /= extent;
    if (abs(p.x) > .42 || p.y < -.18 || p.y > .35) {
        return bg;
    }
    p.x *= mix(-1.,1.,step(.49,a));
    p.y *= 1.0-.16*storm;
    // Small irregularities on the light edge keep the silhouette soft.
    float knoll = puff(p*32.+seed);
    p.y += (knoll-.5)*.022;
    p.x += (puff(p*22.-seed)-.5)*.016;
    float shell = billow(p, b);
    float depth = sqrt(max(0.,shell));
    float flank = p.x<-.275 || p.x>.277 ? .55 : 1.;
    float opacity = smoothstep(-.0023*flank,.0007*flank,shell);
    float lit = smoothstep(-.079,.161,p.y+.48*depth+.063*p.x + .021*(knoll-.5));
    float folds = smoothstep(.025,.136,depth);
    float edge = smoothstep(.03,.138,p.y)*(1.-folds);
    vec3 cool = mix(shade,vec3(.80,.74,.88),.32*(1.-crystal)*(1.-storm));
    vec3 warm = mix(silver,vec3(1.,.944,.972),.27*(1.-crystal)*(1.-storm));
    vec3 body = mix(cool,warm,.16+.75*lit+.073*folds);
    body += .083*edge*silver;
    body = mix(body,horizon,diffuse);
    float visible = smoothstep(.24,.47,cloud_cover);
    return mix(bg,body,opacity*visible);
}

void sky() {
    vec3 d = EYEDIR;
    float height = max(d.y,0.);
    float a = pow(min(1.,height*1.39),.71);
    vec3 base = mix(horizon,zenith,a);
    float arc = max(0.,dot(sun,d));
    base+=silver*(pow(arc,18.)*.36+pow(arc,188.)*.74+.6*smoothstep(.998,.9991,arc));
    vec2 sphere = vec2(atan(d.z,d.x)/TAU,asin(clamp(d.y,-1.,1.)));
    if (crystal>.1) {
        vec2 g = sphere*vec2(641.,102.);
        float pixel = 1.-smoothstep(.0,.164,length(fract(g)-.5));
        float star=step(.949,hash(floor(g)));
        base += crystal * pixel*star*(.91+.09*sin(hours*2.+g.x))*smoothstep(0.,.15,d.y);
    }
    if (height>.04 && height<.85) {
        float wind = hours*.0027;
        base = clouds(base,sphere,22.,.148,.098,.635+wind,.29);
        base = clouds(base,sphere,15.,.236,.123,.442+wind*1.5,.04);
        if (height>.26) {
            base = clouds(base,sphere,8.,.471,.196,.771+wind*.87,.02);
        }
    }
    COLOR = base;
}
