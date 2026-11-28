// Sovereign CRT-333: Corrected & Initialized Production Raymarcher
// CRT Idempotents: e_9 = 37, e_37 = 297 | Phase Lock: Crystal 140 [S=5, R=29]
mat3 rotate3D(float angle, vec3 axis) {
    vec3 a = normalize(axis);
    float s = sin(angle), c = cos(angle), oc = 1.0 - c;
    return mat3(
        oc * a.x * a.x + c,        oc * a.x * a.y - a.z * s,  oc * a.z * a.x + a.y * s,
        oc * a.x * a.y + a.z * s,  oc * a.y * a.y + c,        oc * a.y * a.z - a.x * s,
        oc * a.z * a.x - a.y * s,  oc * a.y * a.z + a.x * s,  oc * a.z * a.z + c
    );
}

vec3 hsv(float h, float s, float v) {
    vec4 K = vec4(1.0, 2.0 / 3.0, 1.0 / 3.0, 3.0);
    vec3 p = abs(fract(vec3(h) + K.xyz) * 6.0 - K.www);
    return v * mix(K.xxx, clamp(p - K.xxx, 0.0, 1.0), s);
}

void mainImage(out vec4 o, vec2 FC) {
    vec2 r = iResolution.xy;
    float g = 0.0, e = 1.03, s = 2.0;
    o = vec4(0.0);
    
    // Outer Shell Horizon: 99 Steps (|182 - 281|)
    for(float i = 0.0; ++i < 99.0;) {
        vec3 p = vec3((FC.xy - 0.5 * r) / r.y * 3.5, g - 3.7);
        // Radial-Coupled Angular Vortex Twist along Axis (0, 33, 11)
        p = rotate3D(iTime + length(p.xy) * 0.4, vec3(0.0, 33.0, 11.0)) * p;
        
        s = 2.0;
        // Inner Gate-7 Kleinian Folds
        for(int j = 0; j++ < 7;) {
            p = vec3(0.42, 0.24, 0.33) - abs(abs(p) * e - vec3(1.40, 1.03, 0.99) / e);
            e = max(1.03, 6.0 / max(dot(p, p), 1e-6));
            s *= e;
        }
        
        // Braided Spheroid SDF & Color Field
        float d = (abs(length(p) - 1.4 + sin(p.y * 18.2) * 0.14)) / s;
        if(d < 0.001) {
            o.rgb += hsv(0.06 + sin(e + g * 3.7) * 0.09, 0.85, s / 3330.0);
            break;
        }
        g += d * 0.65;
        if(g > 20.0) break;
    }
}
