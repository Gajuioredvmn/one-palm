// 臉部表情：沿用籃球專案的做法（特徵點推皮膚＋畫眼皮、口腔）
export const FACE_VERT = `
uniform vec4 uF[11]; uniform vec4 uE[6];
float fg(vec2 d, float r) { return exp(-dot(d, d) / (r * r)); }
vec3 faceMove(vec3 p) {
  if (uE[5].w < .5 || p.y < uF[0].x || p.z < -.02) return p;
  float s = uF[0].y, ff = smoothstep(-.01, .045, p.z), dx = p.x - uF[4].x, u = dx / uF[4].z, ym = uF[4].y + uF[4].w * u * u + uF[5].w * dx, S = clamp((ym - p.y) / (.0076 * s) + .5, 0., 1.), pr = sqrt(max(0., 1. - u * u)), ey = (p.y - ym) / s; vec3 o = vec3(0.);
  float neck = smoothstep(uF[5].z - .055 * s, uF[5].z - .010 * s, p.y), gp = uF[0].z, th = uE[2].x * .27, lw = S * mix(pr, 1., smoothstep(0., .030, -ey)) * neck;
  o.y -= th * max(0., p.z + .005) * lw; o.z -= th * max(0., uF[8].z - p.y) * lw * .55;                      // 下巴繞著耳朵前面張開
  if (gp > .0005) { float bd = gp * max(0., 1. - u * u), yU = uF[4].y + gp + (uF[4].w - gp) * u * u; o.y += uE[5].x * bd * clamp((yU - p.y) / (bd + 1e-5), 0., 1.) * mix(1., .30, smoothstep(0., .045, -ey)) * neck; }   // 本來露齒笑的臉：把嘴合起來
  o.y += (uE[4].x * .0062 * (1. - S) * exp(-ey * ey / .000132) - uE[4].y * .0070 * S * exp(-ey * ey / .000156)) * pr * s;   // 上唇抬、下唇拉
  o.x += uE[2].y * s * (.0100 * exp(-(u * u * .40 + ey * ey / .00060)) * ff + .0060 * lw * ff); o.y += abs(uE[2].y) * .0012 * s * exp(-(u * u * .5 + ey * ey / .0003)) * ff;   // 嘴歪一邊、下巴左右動
  { float tgx = dx / (uF[4].z * .56), tgy = (p.y - ym + .0090 * s) / (.0125 * s), tb = exp(-(tgx * tgx * tgx * tgx + tgy * tgy * 1.4)) * uE[5].y * ff; o.z += tb * .0120 * s; o.y -= tb * .0020 * s; }   // 吐舌頭
  { vec2 cd = vec2(dx / (.021 * s), (p.y - (uF[5].z + .020 * s)) / (.013 * s)); float cb = exp(-dot(cd, cd)) * uE[5].z * ff; o.y += cb * .0052 * s; o.z += cb * .0022 * s; o.y += uE[5].z * .0026 * s * S * exp(-(u * u + ey * ey / .00012)) * ff; }   // 下巴往上推（嘟嘴、不服氣）
  float out_ = max(0., uE[2].w), pk = max(0., -uE[2].w), gm = exp(-(u * u * .55 + ey * ey / .000225)); o.x -= dx * .50 * pk * gm; o.z += pk * .0100 * s * gm; o.y += (p.y - ym) * .22 * pk * gm;   // 嘟嘴
  for (int i = 0; i < 2; i++) { float g = i == 0 ? 1. : -1.; vec2 c = vec2(uF[4].x + g * uF[4].z, uF[4].y + uF[4].w + g * uF[5].w * uF[4].z); float w = fg(p.xy - c, .0175 * s) * ff, up = uE[2].z + g * uE[4].z; o.x += g * out_ * .0085 * s * w; o.y += up * .0105 * s * w; o.z -= (abs(up) + out_) * .0020 * s * w;
    float ck = uE[3].z + max(0., g * uE[4].z) * .5, wc = fg(p.xy - vec2(g * uF[9].x, uF[9].y), .024 * s) * ff; o += vec3(g * .0015, .0062, .0036) * ck * s * wc;
    float wp = fg(p.xy - vec2(uF[4].x + g * .040 * s, uF[4].y + .004 * s), .021 * s) * ff; o += vec3(g * .0125, 0., .0080) * uE[3].w * s * wp;
    vec4 b = i == 0 ? uF[6] : uF[7]; float t = (p.x - b.x) / (b.z - b.x), tc = clamp(t, 0., 1.), yb = mix(b.y, b.w, tc) + .003 * s * sin(3.14159 * tc), dy = (p.y - yb) / s, wy = exp(-dy * dy / (dy > 0. ? .00058 : .000132)), wx = smoothstep(-.40, .06, t) * (1. - smoothstep(1.02, 1.5, t)) * ff;
    o.y += (mix(uE[1].x, uE[1].y, tc) + g * uE[1].w * (.4 + .6 * tc)) * .0088 * s * wy * wx; float wi = wy * exp(-tc * tc * 5.) * smoothstep(-.55, -.05, t) * ff; o.x -= g * uE[1].z * .0046 * s * wi; o.y -= uE[1].z * .0022 * s * wi; o.z += uE[1].z * .0012 * s * wi;
    vec4 e = i == 0 ? uF[1] : uF[2]; vec2 hh = i == 0 ? uF[3].xy : uF[3].zw; float qx = (p.x - e.x) / e.z, qy = (p.y - e.y - e.w * (p.x - e.x)), wl = exp(-pow(abs(qx) * .8, 4.)), a = (qy - hh.x) / (.0045 * s), d = (qy + hh.y + .001) / (.0050 * s); o.y += (uE[0].w * .0027 * exp(-a * a) + (uE[0].z * .0024 - uE[0].w * .0013) * exp(-d * d)) * wl * s;
    // Widen each ala around its own attachment. Keep the bridge fixed.
    vec2 wing = vec2(uF[4].x + g*uF[8].x,uF[8].y);
    float flare = uE[4].w*fg(p.xy-wing,.009*s)*ff;
    o.x += g*.00165*s*flare;
    o.z += .00078*s*flare;
    float jawSet=uE[5].z*(1.-uE[2].x)*fg(p.xy-vec2(uF[4].x+g*.056*s,uF[4].y-.008*s),.019*s)*ff;
    o.x += .0019*s*g*jawSet;
    o.y += uE[4].w * .0042 * s * fg(p.xy - vec2(uF[4].x + g * uF[8].x, uF[8].y), .010 * s); }
  return p + o;
}`;
export const FACE_UV = `  vec2 fUv = vMapUv; float fLid = 0., fLash = 0., fEye = 0., fEsh = 0.; bool fOn = uE[5].w > .5 && vBP.y > uF[0].x && vBP.z > .02; float fs = uF[0].y;
  { vec2 jx = dFdx(vBP.xy), jy = dFdy(vBP.xy), ux = dFdx(vMapUv), uy = dFdy(vMapUv); float dt = jx.x * jy.y - jx.y * jy.x;
    if (fOn) for (int i = 0; i < 2; i++) { vec4 e = i == 0 ? uF[1] : uF[2]; vec2 hh = i == 0 ? uF[3].xy : uF[3].zw; float u = (vBP.x - e.x) / e.z, y = vBP.y - e.y - e.w * (vBP.x - e.x); if (abs(u) > 1.12 || abs(y) > .014 * fs) continue;
      float c = pow(max(0., 1. - u * u), .55), yu = hh.x * c, yl = -hh.y * c, bl = i == 0 ? uE[0].x : uE[0].y, hp = clamp(uE[3].z * bl, 0., 1.), L = mix(yu + .0007 * fs, mix(yl * .85, yu * .22, hp), bl), Lb = yl + uE[0].z * .42 * (yu - yl);
      float ins = 1. - smoothstep(.98, 1.06, abs(u)); fEye = max(fEye, ins * step(yl, y) * step(y, yu));
      fLid = max(fLid, ins * smoothstep(.02, .10, bl) * smoothstep(L - .0003 * fs, L + .0003 * fs, y) * (1. - smoothstep(yu + .0010 * fs, yu + .0028 * fs, y))); fLid = max(fLid, ins * smoothstep(.05, .2, uE[0].z) * (1. - smoothstep(Lb - .0004 * fs, Lb + .0004 * fs, y)) * smoothstep(yl - .0022 * fs, yl - .0008 * fs, y)); fLid = max(fLid, ins * smoothstep(.3, .8, bl) * (1. - smoothstep(L - .0002 * fs, L + .0002 * fs, y)) * smoothstep(yl - .0022 * fs, yl - .0008 * fs, y));
      // 閉緊時上下眼皮相接。睫線隨眼裂彎曲，掩住底圖殘留的眼白。
      float shut=smoothstep(.52,.85,bl);
      float mask=ins*(1.-smoothstep(yu+.0008*fs,yu+.0023*fs,y))*smoothstep(yl-.0018*fs,yl-.0004*fs,y);
      fLid=max(fLid,mask*shut);
      float crease=mix(L,yl*.36-.00045*fs*c,shut);
      float q = (y - crease) / ((.00085+.00084*shut)*fs*(.50+.50*c)); fLash = max(fLash, ins * mix(.42, 1., smoothstep(.02, .12, bl)) * exp(-q * q)); fEsh = max(fEsh, ins * step(yl, y) * (1. - smoothstep(0., .0034 * fs, L - y)) * step(y, L + .0004 * fs));}}`;
// 眼睛重畫：眼白有上眼皮的影子、虹膜一圈深一點、瞳孔、一點光。uIr = 虹膜半徑、眼白亮度、虹膜深淺、開關
export const EYE_ = `  if (fOn && uIr.w > .5) { vec3 P = vBP; float px = length(dFdx(P.xy)) + length(dFdy(P.xy)); for (int i = 0; i < 2; i++) { vec4 e = i == 0 ? uF[1] : uF[2]; vec2 hh = i == 0 ? uF[3].xy : uF[3].zw; float u = (P.x - e.x) / e.z, y = P.y - e.y - e.w * (P.x - e.x); if (abs(u) > 1. || abs(y) > .012 * fs) continue;
      float c = pow(max(0., 1. - u * u), .55), yu = hh.x * c, yl = -hh.y * c, up = (yu - y) / fs, k = smoothstep(0., .0007, min(up, (y - yl) / fs)) * (1. - smoothstep(.86, .98, abs(u))); if (k <= 0.) continue; float R = uIr.x * fs, w = clamp(px * .75 / R, .03, .5), sd = i == 0 ? 1. : -1.; vec2 q = (P.xy - e.xy - vec2(clamp(uE[3].x, -1., 1.) * .0030, .0003 + clamp(uE[3].y, -1., 1.) * .0016) * fs) / R; float r = length(q), lid = smoothstep(-.0004, .0034, up);
      vec3 wh = vec3(.50, .465, .435) * uIr.y * mix(.42, 1., lid) * (1. - .42 * smoothstep(.50, 1., abs(u))); wh = mix(wh, vec3(.33, .15, .115), smoothstep(.74, .96, -u * sd) * .75);
      vec3 ir = vec3(.092, .047, .024) * uIr.z * (.50 + 1.7 * smoothstep(.25, -.85, q.y) * smoothstep(1., .45, r)) * (.80 + .4 * vn(vec2(atan(q.y, q.x) * 7., r * 2.5))) * (1. - .70 * smoothstep(.70, .98, r)) * mix(.45, 1., lid); ir = mix(ir, vec3(.004), 1. - smoothstep(.42 - w, .42 + w, r));
      vec3 cc = mix(wh, ir, 1. - smoothstep(1. - w * .8, 1. + w * .9, r)); cc += vec3(1.5, 1.45, 1.35) * (1. - smoothstep(.10, .16 + w * .8, length(q - vec2(.30, .34)))) * pow(.17 / (.13 + w * .8), 1.3) * smoothstep(.0002, .0012, up); cc += vec3(.05, .045, .04) * smoothstep(.55, .0, length(q - vec2(-.35, -.42)));
      diffuseColor.rgb = mix(diffuseColor.rgb, cc, k * (1. - fLid)); } }
`;
export const FACE_PAINT = EYE_ + `  if (fOn) { vec3 P = vBP; diffuseColor.rgb *= 1. - .42 * fEsh * fEye * (1. - fLid); diffuseColor.rgb = mix(diffuseColor.rgb, uLid, fLid * .97); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.018, .011, .010), clamp(fLash, 0., 1.) * .88);
    // 痛時鼻翼與顴下泛紅，唇縫周圍保留血色。
    float strain=clamp(uE[1].z*(uE[0].x+.40*uE[2].x),0.,1.);
    vec2 cheek=(vec2(abs(P.x),P.y)-uF[9].xy)/(vec2(.028,.019)*fs);
    diffuseColor.rgb*=mix(vec3(1.),vec3(1.06,.76,.79),strain*exp(-dot(cheek,cheek)));
    float dx = P.x - uF[4].x, u = dx / uF[4].z, ym = uF[4].y + uF[4].w * u * u + uF[5].w * dx, sh = 1.;
    if (uBd > 0.) { vec2 q = vec2(dx, P.y - ym) / fs; float ax = abs(q.x), wob = vn(P.xy * 130.) * .010, lp = smoothstep(.0085, .0125, abs(q.y + .0015)); // 鬍渣：下巴一撮、上唇兩撇、腮邊淡淡的
      float ch = smoothstep(.030, .012, length(vec2(q.x * 1.05, (q.y + .034) * .95)) - .006 + wob), mu = smoothstep(.0085, .0035, abs(q.y - .0165 + ax * .22 + wob * .2)) * smoothstep(.036, .028, ax) * smoothstep(.002, .006, ax), jw = smoothstep(-.012, -.030, q.y) * smoothstep(.014, .034, ax) * smoothstep(-.085, -.055, q.y) * .55 * smoothstep(.02, .05, P.z);
      float hr = smoothstep(.40, .74, vn(vec2(P.x * 1500. + 2.4 * vn(P.yx * 90.), P.y * 230.))) * .7 + smoothstep(.45, .8, vn(vec2(P.x * 900. - P.y * 160., P.y * 300. + 7.))) * .5, k = clamp(max(max(ch, mu), jw), 0., 1.) * lp; diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * vec3(.62, .60, .62), k * .55 * uBd); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.022, .015, .013), clamp(hr, 0., 1.) * k * .80 * uBd); }
    float lip=(1.-smoothstep(.64,1.04,abs(u)))*(1.-smoothstep(.003,.010,abs(P.y-ym)/fs));
    diffuseColor.rgb*=mix(vec3(1.),vec3(.96,.59,.63),lip*strain);
    if (abs(u) < 1.03 && abs(P.y - ym) < .02 * fs) { float pr = sqrt(max(0., 1. - u * u)), H = (uE[2].x * .27 * .098 + (uE[4].x * .0062 + uE[4].y * .0070) * fs) * pr, S = (ym - P.y) / (.0076 * fs) + .5, m = (S - .5) * (.0076 * fs + H) / max(H, 1e-5);
      if (H > .0005 && abs(m) < .5 && abs(u) < 1.) { float dT = (m + .5) * H, dB = (.5 - m) * H, tw = 1. - smoothstep(.60, .84, abs(u)); vec3 c = vec3(.050, .010, .010) * (1. - .5 * smoothstep(.0, .02, H));
        float tg = smoothstep(.010 * fs, .018 * fs, H) * (1. - smoothstep(.22, .40, dB / H + u * u * .35)); c = mix(c, vec3(.40, .105, .095), tg);
        // 牙齒長在頭骨和下巴上，不會跟著嘴唇跑：上排只露出「上唇抬起來的量＋一點點」，下排只露出「下唇拉下去的量」，中間張開的地方是暗的
        float hU = (max(uE[4].x, 0.) * .0062 + .0013 - .0009 * u * u) * fs * pr, hL = (max(uE[4].y, 0.) * .0070 + .0002) * fs * pr, ea = .00045 * fs, gap_ = smoothstep(.36, .50, abs(fract(dx / (.0083 * fs)) - .5)); vec3 tc = vec3(.60, .555, .49) * (1. - .62 * u * u) * (1. - .30 * gap_);
        c = mix(c, tc * mix(.70, .42, smoothstep(.006, .018, H / fs)) * (.55 + .45 * smoothstep(0., .0016 * fs, dB)), (1. - smoothstep(hL - ea, hL + ea, dB + .0004 * fs * gap_)) * tw * smoothstep(.10, .28, uE[4].y));
        if (uF[0].z < .0005) c = mix(c, tc * (.34 + .66 * smoothstep(0., .0034 * fs, dT)) * (1. - .35 * smoothstep(hU - .0011 * fs, hU, dT)), (1. - smoothstep(hU - ea, hU + ea, dT + .0004 * fs * gap_)) * tw * smoothstep(.0006 * fs, .0018 * fs, H));
        diffuseColor.rgb = mix(diffuseColor.rgb, c, smoothstep(.5, .45, abs(m)) * smoothstep(.0005, .0020, H) * smoothstep(1., .90, abs(u))); } }
  }`;
// 被打出來的傷：h.x 瘀青、h.y 血、h.w 土。傷口是一張一張畫好的（tools/wound.py），越傷越多處；血有厚度、會反光
export const FACE_HURT = `
#ifdef HURT
  if (uHu.x + uHu.y + uHu.w > .001 && vBP.z > -.03) { vec2 wu = vec2(vBP.x - uWd.x, uWd.y - vBP.y) * uWd.z; if (wu.x > .004 && wu.x < .996 && wu.y > .004 && wu.y < .996) { vec3 w1 = texture(uW1, wu).rgb, w2 = texture(uW2, wu).rgb; float od = w2.g, zf = smoothstep(-.03, .02, vBP.z), kx = smoothstep(od * .8, od * .8 + .28, uHu.x) * zf, ky = smoothstep(od * .8, od * .8 + .28, uHu.y) * zf;
    vec3 sk = diffuseColor.rgb, c = sk; float b = w1.r * kx, r_ = w1.g * max(kx, ky); c = mix(c, c * vec3(.98, .60, .58), smoothstep(.02, .9, r_)); c = mix(c, c * vec3(.90, .80, .50), smoothstep(.04, .22, b) * (1. - smoothstep(.22, .5, b)) * .50); c = mix(c, sk * vec3(.43, .275, .46), smoothstep(.14, .70, b) * .90); c = mix(c, sk * vec3(.185, .125, .255), smoothstep(.62, 1., b) * .72);
    float dt = w2.r * uHu.w; c = mix(c, vec3(.075, .056, .038), min(1., dt * 1.25) * .72); float q = w1.b * ky; c = mix(c, c * vec3(.62, .135, .105), smoothstep(0., .52, q)); c = mix(c, vec3(.042, .0024, .0024), smoothstep(.36, .92, q)); diffuseColor.rgb = c; hWet = clamp(w2.b * ky * 1.3 + smoothstep(.5, .9, q) * .5, 0., 1.);
    { vec2 e = vec2(1.6 / 512., 0.); hG = vec2(texture(uW2, wu + e.xy).b - texture(uW2, wu - e.xy).b, texture(uW2, wu - e.yx).b - texture(uW2, wu + e.yx).b) * ky; hG -= vec2(texture(uW1, wu + e.xy).g - texture(uW1, wu - e.xy).g, texture(uW1, wu - e.yx).g - texture(uW1, wu + e.yx).g) * kx * .35; } } }
#endif
`;
export const EX = {
  calm: {}, focus: { bi: -.35, bo: -.10, fu: .35, sq: .35 }, aim: { bi: .12, bo: .18, wd: .30, ur: .10, ll: .12, jw: .05 }, aim2: { bi: -.25, fu: .30, sq: .45, ll: -.35, cu: -.10 }, tongue: { bi: -.2, fu: .25, sq: .3, jw: .16, co: .15, sm: .35 },
  fierce: { bi: -.70, bo: .18, fu: .80, sq: .45, nw: .40, cu: -.28, ur: .15 }, grit: { bi: -.65, fu: .80, sq: .55, nw: .60, ur: .75, ll: .85, co: .45, cu: .10, ck: .40 }, strain: { bi: -.60, bo: -.1, fu: .85, sq: .50, lid: .35, nw: .65, ur: .80, ll: .75, co: .50, jw: .18, ck: .50 },
  roar: { bi: -.60, bo: .12, fu: .75, sq: .45, nw: .85, jw: 1, ur: .75, ll: .55, co: .25, ck: .50 }, scream: { bi: .30, bo: .60, wd: .5, jw: 1, ur: .6, ll: .5, co: .15, ck: .3 }, shout: { bi: -.25, bo: .15, fu: .35, jw: .70, ur: .35, ll: .30, co: .10, tk: .5 }, call: { bi: .40, bo: .50, jw: .55, co: -.25, wd: .25, tk: .6 },
  joy: { bi: .25, bo: .38, cu: 1, co: .70, ck: .90, sq: .40, jw: .38, ur: .55, ll: .20 }, laugh: { bo: .30, bi: .15, cu: .95, co: .65, ck: 1, lid: .85, jw: .62, ur: .60, ll: .1, br: .5 }, grin: { bo: .15, cu: .90, co: .70, ck: .80, sq: .40, ur: .60, ll: .35 }, smile: { cu: .70, co: .40, ck: .50, sq: .22, bo: .1 }, soft: { cu: .38, co: .15, ck: .25 },
  smirk: { sm: .80, cu: .22, as: .35, sq: .20, ck: .20 }, proud: { cu: .35, lid: .28, bo: .35, bi: .2, co: .10 }, cool: { lid: .36, sm: .35, bo: .12 }, wink: { wk: 1, cu: .65, sm: .40, ck: .45, co: .3 }, tease: { as: .8, sm: .6, cu: .4, jw: .1, ur: .3, ck: .4 },
  surprise: { bi: .90, bo: 1, wd: 1, jw: .42, co: -.40 }, shock: { bi: 1, bo: .9, wd: 1, jw: .85, co: -.10 }, wow: { bi: .8, bo: 1, wd: .9, jw: .6, co: -.55 }, huh: { as: .9, bi: .3, bo: .2, jw: .12, cu: -.2, sq: .15 },
  disbelief: { bi: .85, bo: .45, wd: .60, jw: .38, cu: -.35, fu: .2 }, protest: { bi: .65, bo: .35, fu: .30, wd: .35, jw: .32, ur: .25, ll: .2, co: .15, tk: .8 }, angry: { bi: -.95, bo: .35, fu: 1, sq: .35, nw: .55, cu: -.55, co: -.10, ll: .25, ur: .2 }, yell: { bi: -.8, bo: .3, fu: .95, sq: .3, nw: .7, jw: .75, ur: .6, ll: .6, co: .2, tk: .7 }, glare: { bi: -.85, bo: .1, fu: .85, sq: .50, cu: -.2 },
  frust: { lid: .95, bi: -.45, fu: .85, ur: .55, ll: .55, co: .45, nw: .45, ck: .35 }, sigh: { lid: .55, bi: .45, bo: -.1, co: -.55, pf: .55, jw: .08 }, sad: { bi: .85, bo: -.40, fu: .40, cu: -.75, lid: .30, gy: -.5 }, worry: { bi: .75, bo: -.12, fu: .45, cu: -.38, ll: .12 }, regret: { lid: .9, bi: .7, bo: -.2, fu: .3, cu: -.5, ur: .1 }, oops: { bi: .5, bo: .1, sq: .4, ur: .5, ll: .7, co: .8, cu: -.15 },
  // 受力時先閉眼止息，之後鬆開下顎吐氣。嘴與肩膀不同時到極限。
  braceHit: { lid:1, sq:.72, bi:-.69, bo:.12, fu:1, nw:.82, ur:.32, ll:.18, cu:-.34, co:.58, jw:.12, ck:.66, as:.21 },
  expel: { lid:.68, sq:.42, bi:.26, bo:-.28, fu:.84, nw:.60, ur:.26, ll:.27, cu:-.54, co:.23, jw:.61, ck:.38, as:-.22 },
  pain: { lid: .92, bi: -.35, fu: 1, nw: .80, ur: .75, ll: .55, co: .55, jw: .22, ck: .55 }, ouch: { bi: .6, fu: .7, lid: .5, jw: .5, co: .2, ur: .4 }, tired: { lid: .42, bi: .18, bo: -.18, jw: .22, cu: -.18, br: .5 }, pant: { jw: .34, bi: .16, ur: .16, lid: .14, ll: .12, br: 1 }, run: { jw: .12, sq: .12, br: .4 },
  blow: { co: -.95, pf: .40, jw: .10, bi: .2 }, puff: { pf: 1, co: -.45, bi: .25 }, bite: { ur: .35, ll: -.8, bi: .22, cu: -.1 }, press: { ll: -.6, ur: -.6, co: .25, cu: -.12, bi: -.1 }, think: { as: .45, co: -.35, sm: .30, sq: .22, gy: .7, gx: .5 }, whistle: { co: -1, pf: .75, bi: -.3, fu: .35 }, kiss: { co: -1, lid: .6, cu: .1, ck: .2 }, stern: { bi: -.45, fu: .45, cu: -.22, sq: .18 }, nod: { cu: .25, bo: .2, lid: .15, ll: -.3 }, bored: { lid: .5, cu: -.15, bo: .1, sm: .2 }, awe: { bi: .6, bo: .7, wd: .6, jw: .25 }, cry: { lid: .8, bi: 1, bo: -.3, fu: .6, cu: -.4, co: .5, ur: .5, ll: .6, jw: .25 },
  // ---- 第二批：左右不對稱、吐舌、下巴、眼神 ----
  resolve: { bi: -.45, bo: -.1, fu: .4, sq: .3, ll: -.5, ur: -.45, cr: .8 }, pout: { cr: 1, co: -.40, cu: -.45, bi: .35 }, meh: { cu: -.55, cr: .85, lid: .35, bo: .5, bi: .15 }, doubt: { as: 1, mx: .7, co: -.2, sq: .3, cu: -.1 }, sideL: { mx: 1, co: -.2, sq: .15, sm: .2 }, sideR: { mx: -1, co: -.2, as: -.5, sm: -.2 },
  sneer: { nw: .75, sm: .55, ur: .35, bi: -.45, fu: .5, sq: .35, as: .35 }, disgust: { nw: 1.1, ur: .5, cu: -.5, sq: .6, fu: .35, bi: -.3, cr: .35 }, snarl: { nw: 1, ur: .95, ll: .2, bi: -.85, fu: .95, sq: .5, co: .2 }, rage: { bi: -1, bo: .5, fu: 1.1, nw: 1, jw: .60, ur: .9, ll: .9, co: .55, wd: .35, ck: .5 }, stare: { wd: .32, bi: -.35, bo: -.2, fu: .3, ll: -.25, ur: -.2 },
  tongueOut: { tg: 1, jw: .34, sq: .25, cu: .35, bo: .3 }, tongueBite: { tg: .55, jw: .14, mx: .45, fu: .4, sq: .45, bi: -.25 }, tongueWink: { tg: .9, jw: .30, wk: 1, cu: .5, ck: .4 }, winkL: { wl: 1, cu: .65, sm: -.45, ck: .45, co: .3 }, squint: { sq: 1, fu: .4, bi: -.3, ur: .25, cu: .1 }, beam: { lid: 1, cu: 1, co: .8, ck: 1, ur: .5, bo: .3 }, halfL: { sm: -.9, cu: .2, as: -.3, ck: .2 }, shy: { gy: -.6, gx: .55, cu: .6, co: .1, lid: .25, bi: .3 },
  smug: { lid: .48, cu: .45, sm: .4, bo: .4, cr: .3 }, evil: { bi: -.65, bo: .35, fu: .55, cu: .85, co: .5, sq: .4, ur: .3 }, gasp: { jw: .72, co: -.25, bi: .6, bo: .85, wd: .9 }, panic: { bi: 1, bo: .6, wd: 1, co: .6, jw: .3, ll: .55, fu: .3 }, awkward: { bi: .55, bo: .25, co: .95, cu: .22, ll: .45, ur: .35, sq: .3 }, relief: { lid: .65, cu: .45, co: -.35, jw: .15, pf: .3, bi: .35 }, moved: { bi: .8, cu: .6, lid: .35, cr: .5, ck: .4 }, content: { cu: .62, ck: .35, lid: .22, ll: -.3 }, cackle: { jw: .85, cu: .9, co: .4, ck: 1, lid: .55, bi: .45, ur: .5, br: .6 },
  grimace: { co: 1, ur: .6, ll: .95, sq: .5, bi: .35, fu: .4, ck: .3 }, wince: { wk: .95, sq: .5, fu: .6, co: .5, ur: .4, nw: .5, bi: -.1, sm: .4 }, winceL: { wl: .95, sq: .5, fu: .6, co: .5, ur: .4, nw: .5, bi: -.1, sm: -.4 }, holdIn: { lid: .8, ll: -.9, ur: .35, fu: .7, bi: .45 }, plead: { bi: 1, bo: -.2, wd: .4, cr: .5, cu: -.3, jw: .1 }, chinUp: { bo: .5, lid: .35, jw: .10, sm: .35, cr: .6 }, hush: { co: -.55, jw: .1, bi: -.1, gx: .6 }, heaven: { gy: 1, bi: .75, bo: .6, jw: .24 }, humble: { gy: -.95, lid: .32, cu: .25 }, sideEye: { gx: 1, lid: .22, as: .4, mx: .3, cu: -.1 }, suspect: { gx: -1, sq: .55, bi: -.4, fu: .35, mx: -.3 }, holler: { jw: .9, mx: .45, sm: .35, bi: .25, bo: .35, ur: .45, ll: .3, tk: .4 },
  ooh: { co: -.9, jw: .30, bo: .95, bi: .6, wd: .5 }, hmm: { co: -.55, cr: .5, bi: -.25, fu: .3, gy: .35 }, seal: { ll: -.85, ur: -.85, co: .35, wd: .2, bo: .45 }, doze: { lid: 1, jw: .08, br: .12, cu: .05 },
  // 天生嘴角上揚的臉（何嫂）要壓得更重才看得出在怕
  heMad: { bi: -.85, bo: .1, fu: 1, cu: -.8, ck: -.4, sq: .3, nw: .4, ur: .1 }, dread: { bi: 1.25, bo: -.25, fu: .7, cu: -.9, ck: -.6, wd: .8, sq: -.3, jw: .10, co: -.15, cr: .5 }, beg: { bi: 1.35, bo: -.35, fu: .9, cu: -.8, ck: -.4, wd: .5, jw: .42, ur: .15, co: .1, cr: .3 }, weep: { bi: 1.4, bo: -.5, fu: 1, cu: -1, ck: -.3, lid: .6, jw: .26, ur: .2, ll: .3, cr: .8 },
  // ---- 會動的（DYN 再加上時間變化） ----
  chew: { jw: .08, lid: .1 }, lick: { jw: .08, cu: .1 }, exhale: { bi: .15 }, inhale: { bo: .25, bi: .1 }, yawn: { bi: .3 }, sniff: { bi: -.1 }, mutter: { bi: -.2, fu: .25, gy: -.35, lid: .15 }, eyeRoll: { cu: -.2, lid: .1, bo: .4 }, quiver: { bi: 1, bo: -.3, fu: .4, cr: .9, cu: -.5, lid: .3 }, giggle: { cu: .85, ck: .8, lid: .45, co: .35 }, blink2: { bo: .55, bi: .4, wd: .3, jw: .08 }, browUp: { cu: .45, sm: .3 }, gulp: { bi: .4, wd: .2, ll: -.25 }, chant: { bi: -.1, bo: .3, ur: .35, ll: .3 }, dizzy: { lid: .5, jw: .2, bi: .4 }, cold: { co: .5, ll: .4, ur: .35, bi: .55, fu: .3, sq: .2 }, tsk: { sm: .45, bi: -.2, lid: .3 },
};
const K = ['bi', 'bo', 'fu', 'as', 'lid', 'sq', 'wd', 'jw', 'ur', 'll', 'cu', 'co', 'sm', 'ck', 'pf', 'nw', 'gx', 'gy', 'cr'];
const clamp01 = x => x < 0 ? 0 : x > 1.1 ? 1.1 : x;
const GRIM = new Set(['panic', 'dread', 'worry', 'scream', 'braceHit', 'expel', 'pain', 'sad', 'regret', 'beg', 'weep', 'gasp', 'shock', 'oops']);
export class Face {
  constructor(U) { this.U = U; this.v = Object.fromEntries(K.map(k => [k, 0])); this.to = 'calm'; this.a = 1; this.sp = 9; this.bl = 2; this.t = 0; this.noBlink = 0; this.tk = 0; this.ph = 0; }
  /** 講話：嘴巴跟著一個字一個字動 */
  talk(n, lv) { this.lv = lv || null; this.tk = lv ? 0 : Math.min(4.5, n * .135); this.ph = Math.random() * 9; }
  set(n, a = 1, sp = 9) { this.to = n; this.a = a; this.sp = sp; }
  step(dt) { this.t += dt; const e = EX[this.to] || {}, v = this.v, k = 1 - Math.exp(-dt * this.sp), g = this.grin && GRIM.has(this.to) ? this.grin : null; for (const q of K) v[q] += (((e[q] || 0) + (g && g[q] || 0)) * this.a + (this.ad && this.ad[q] || 0) - v[q]) * k;   /* grin：頭模本來就在笑的人，害怕、難過的時候要多拉下來多少 */ this.bl -= dt; if (this.bl < -.16) this.bl = 1.8 + Math.random() * 3.2; let jt = 0; if (this.lv) { const l = this.lv(); if (l < 0) this.lv = null; else { this.jl = (this.jl || 0) + (l - (this.jl || 0)) * (1 - Math.exp(-dt * 26)); this.ph += dt * 6; jt = (.02 + .34 * Math.pow(this.jl, .8)) * (.82 + .18 * Math.sin(this.ph * 2.1)); } } else if (this.tk > 0) { this.tk -= dt; this.ph += dt * 7.4; const q = this.ph; jt = Math.min(1, this.tk * 6) * (.05 + .17 * Math.pow(.5 + .5 * Math.sin(q * 2.35 + 1.7 * Math.sin(q * .73)), 1.5)) * (.65 + .35 * Math.sin(q * .41)); } const b = this.noBlink ? 0 : this.bl < 0 ? Math.sin(Math.min(1, -this.bl / .16) * Math.PI) : 0, E = this.U.uE.value, cl = Math.max(Math.min(1, v.lid), b); E[0].set(cl, cl, Math.min(1, v.sq), clamp01(v.wd - b)); E[1].set(v.bi, v.bo, v.fu, v.as); E[2].set(Math.min(1.05, v.jw + jt * (1 - v.jw * .5)), 0, v.cu, v.co); E[3].set(v.gx + (this.g ? this.g[0] : 0), v.gy + (this.g ? this.g[1] : 0), v.ck, v.pf); E[4].set(v.ur + jt * .6, v.ll + jt * .5, v.sm, v.nw); E[5].set(Math.min(1, Math.max(0, -v.cu * 4)), 0, v.cr, 1); }
}
