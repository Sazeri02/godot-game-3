shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never;
uniform float clock;
uniform float speed;
uniform vec4 tint : source_color = vec4(.9,.985,1.,1.);
varying vec2 trail;

void vertex(){
    trail=vec2(VERTEX.x,7.-VERTEX.z);
    VERTEX.y+=.022*sin(VERTEX.z*2.6+clock*2.05);
}

void fragment(){
    float x=abs(trail.x);
    float y=trail.y;
    float t=clock*5.7;
    float pulse=.46+.35*sin(5.*y-t*2.+sin(x*6.1))+.19*cos(12.*x+t-y);
    float age=1.-smoothstep(3.4,13.74,y);
    float ridge=x-.43-y*.28+.16*sin(y*1.52-t);
    float lace=1.-smoothstep(.04,.31+.21*pulse,abs(ridge));
    float crest=1.-smoothstep(.09,.45,abs(ridge+.56+.22*sin(t*.47+y)));
    float wave=(.68*lace+.46*crest)*(.53+.56*pulse);
    wave+=.44*smoothstep(.18,.77,pulse)*(1.-smoothstep(.23,.99,x));
    ALBEDO=tint.rgb;
    ALPHA=min(1.,wave)*age*speed*smoothstep(.04,1.16,y);
}
