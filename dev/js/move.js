// 走、跑、輕功疾行：腳步用算的，踩地那隻腳跟地面同速，不會滑
import { D, clamp, lerp, ss, norm, cross, sub, mul, dot } from './m.js';
const TAU = Math.PI * 2, one = v => [{ t: 0, v }], mixA = (a, b, k) => a.map((x, i) => lerp(x, b[i], k));
const herm = (a, b, ma, mb, u) => { const u2 = u * u, u3 = u2 * u; return (2 * u3 - 3 * u2 + 1) * a + (u3 - 2 * u2 + u) * ma + (-2 * u3 + 3 * u2) * b + (u3 - u2) * mb; };
// 依速度決定步頻、著地比例
export const cyc = v => v < 2.6 ? { T: lerp(1.16, .80, clamp((v - .6) / 2)), b: .60 } : v < 5.5 ? { T: lerp(.72, .62, clamp((v - 2.6) / 2.9)), b: lerp(.44, .29, clamp((v - 2.6) / 2.9)) } : { T: lerp(.62, .60, clamp((v - 5.5) / 3)), b: lerp(.27, .175, clamp((v - 5.5) / 3)) };
const foot = (ph, V, c, k, kind) => {   // 回傳 [前後, 抬高, 蹠屈]
  const L = V * c.T * c.b, z0 = L * .5, u = ph / c.b; if (u < 1) return [z0 - L * u, 0, u < .16 ? lerp(-14 * (1 - k.r) - 3, 0, u / .16) : u > .55 ? lerp(0, lerp(30, 46, k.r), ss(.55, 1, u)) : 0];
  const s = (ph - c.b) / (1 - c.b), m = -V * c.T * (1 - c.b), z = herm(-z0, z0, m * .55, m * .55, s) + .0, hh = lerp(.075, .26, k.r) + .08 * k.q; return [z, hh * Math.pow(Math.sin(Math.PI * Math.pow(s, .78)), 1.15) + .02 * Math.sin(Math.PI * s), s < .35 ? lerp(lerp(30, 46, k.r), lerp(38, 66, k.r), ss(0, .35, s)) : lerp(lerp(38, 66, k.r), -14 * (1 - k.r) - 3, ss(.35, .92, s))];
};
export function gait(st, o) {   // st：{ph}；o：{v 速度, turn 轉彎(度/秒), foe}
  const V = Math.max(.01, o.v), c = cyc(V), r = ss(2.0, 3.4, V), q = ss(5.4, 7.4, V), k = { r, q }, ph = ((st.ph % 1) + 1) % 1, a = ph * TAU, F = o.foe, wd = F ? .125 : lerp(.085, .062, r), bias = lerp(.02, -.02, r) + .05 * q;
  const L = foot(ph, V, c, k), R = foot((ph + .5) % 1, V, c, k), mid = c.b * .5, s1 = Math.cos((ph - mid) * TAU), sw = Math.cos((ph - .02) * TAU) , tn = clamp((o.turn || 0) / 200, -1, 1);
  // 走：中間最高；跑：中間最低、騰空最高
  const y0 = F ? .955 : .925, bob = Math.cos((ph - mid) * TAU * 2), y = y0 - lerp(.030, .062, r) - .02 * q + bob * lerp(.016, -.034, r) - .012 * q * bob, am = lerp(5, 9, r) + 2 * q, lean = lerp(3, 10, r) + 15 * q, fz = lerp(.0, .03, r);
  const P = { root: one([s1 * lerp(.018, .010, r), y, fz, -sw * am, lean * .55, -tn * lerp(3, 9, r) + s1 * 1.2]), spine: one([sw * am * 1.9, lean * .5 - 1, -tn * 3]), head: one([-sw * am * .9 + tn * 14, -lean * .75 - 2, tn * 4]), clav: one([2, sw * -6 * (1 - q) - 8 * q, 2, sw * 6 * (1 - q) - 8 * q]) };
  P.ftL = one([wd, L[1], L[0] + bias, 6, L[2], 0, 0]); P.ftR = one([-wd, R[1], R[0] + bias, -6, R[2], 0, 0]);
  const arm = sg => { // sg 1 左、-1 右；左手在右腳往前時往前
    const w = sg * -sw, wk = [sg * .285, -.455 + .05 * Math.max(0, w), .045 + w * .20, .0, -1, .22 + w * .5, -sg, 0, .1, sg * .4, 0, -1, 0], rn = [sg * (.235 - .05 * w), -.285 + .13 * Math.max(0, w) - .04 * Math.max(0, -w), .10 + w * .27, -sg * .18, -.42 + w * .60, .9, -sg, -.15, -.1, sg * .7, -.35, -1, 0], sp = [sg * (.33 - .04 * w), -.27 + .12 * Math.max(0, w) + .03 * Math.max(0, -w), .02 + w * .25, -sg * .10, -.38 + w * .62, .92, -sg, -.18, -.05, sg * .85, -.25, -1, 0]; let v = mixA(wk, rn, r); v = mixA(v, sp, q); return one(v); };
  P.hL = arm(1); P.hR = arm(-1); P.fL = one(mixA([.25, .28, .32, .38, .42, .1], [.2, .12, .12, .16, .22, .15], q)); P.fR = P.fL;
  if (F) { // 對手右手提刀：刀尖朝後下，跑起來拖在身側
    const w = -sw, gp = (p, f, b, e) => { b = norm(b); f = norm(sub(f, mul(b, dot(f, b)))); const n = cross(b, f); return [...p, ...f, ...n, ...e, 0]; }; P.hR = one(gp([-.40, lerp(-.43, -.30, r), .06 + w * .10], [-.05, -.75, .65], [-.28, -.30, -1], [-.8, .1, -.7])); P.fR = one([.62, .80, .86, .90, .92, 0]); if (o.drag) { P.hR = one(mixA(P.hR[0].v, gp([-.46, -.50, -.10 + w * .04], [-.1, -.95, .2], [-.24, -.50, -.83], [-.7, .2, -.6]), o.drag)); P.root[0].v[1] -= .05 * o.drag; P.root[0].v[4] += 7 * o.drag; } P.hL[0].v[0] = .33; P.fL = one([.35, .5, .55, .6, .62, .3]); }
  P.q = q; return P;
}
// 兩組姿勢（都是單一鍵）混合：手都在胸口座標才能直接混
export const mixP = (A, B, k) => { const o = {}; for (const n in A) o[n] = [{ t: 0, v: mixA(A[n][0].v, B[n][0].v, k) }]; return o; };
