shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;
uniform float time;
uniform float gale;
uniform vec3 focus;
uniform bool snow;
uniform float intensity=1.;
varying float fade;

void vertex() {
    vec3 move = vec3(-gale, snow ? -1.1 : -16., snow ? .6 : -1.);
    vec3 p = INSTANCE_CUSTOM.xyz * vec3(30.,13.,30.) + move * time;
    float seed = INSTANCE_CUSTOM.w;
    if (snow) {
        p.xz += vec2(cos(2.*time+seed),sin(1.6*time+seed))*.44;
    }
    vec3 pos=mod(p - focus + vec3(15.,4.,15.),vec3(30.,13.,30.))-vec3(15.,4.,15.);
    fade=smoothstep(1.35,3.2,length(pos))* (1.-smoothstep(10.,15.,length(pos.xz)));
    // Prevent rain from streaking through the driver's view.
    float r = (snow ? .045 : .018) * (.67+fract(seed));
    MODELVIEW_MATRIX = VIEW_MATRIX * mat4(INV_VIEW_MATRIX[0]*r,
        snow ? INV_VIEW_MATRIX[1]*r : vec4(move*.017,0.), INV_VIEW_MATRIX[2],vec4(focus+pos,1.));
}

void fragment() {
    float weight=1.-smoothstep(.17,1.,length(UV*2.-1.));
    ALBEDO=snow ? vec3(1.) : vec3(.69,.85,1.);
    ALPHA=(snow ? .91 : .55)*fade*weight*intensity;
}
