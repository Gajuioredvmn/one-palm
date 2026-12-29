// 騰空：起跳、蹬竹、翻身轉體、最高點停一拍、從上往下壓。全部用自由落體的時間，不趕
import { D, clamp, lerp, ss, add, sub, mul, norm, cross, dot, mix3, qm, qa, qc, f2f, len } from './m.js'; import { Rig } from './rig.js'; import { K, H, fk } from './anim.js';
const g = 9.8, BK = [[.045, -.285, -.172], [-.93, -.20, -.06], [-.05, .1, -1], [1, -.1, -.55]], TK = [[-.262, -.325, -.015], [.25, .05, 1], [.15, 1, 0], [-.35, 0, -1]], UP = [[-.075, -.085, .265], [.10, .97, .16], [.96, -.10, .10], [-.75, -.75, -.1]];
// 姿勢：root/spine/head/clav、右手、左手（負手）、腳（相對骨盆，y＝離地）
const P = {
  crouch: { root: [0, .665, -.05, 0, 20, 0], spine: [0, 16, 0], head: [0, -22, 0], clav: [0, 0, 0, -6], hR: TK, ftL: [.14, 0, .13, 10, 2, 0, 6], ftR: [-.15, 0, -.17, -22, 16, 0, -4] },
  rise: { root: [0, .965, 0, 0, 3, 0], spine: [0, -8, 0], head: [0, -16, 0], clav: [0, 0, 0, -6], hR: TK, ftL: [.10, .44, .17, 4, 24, 0, 0], ftR: [-.10, -.07, -.11, -8, 50, 0, 0] },
  float: { root: [0, .95, 0, -6, 6, 0], spine: [-6, 0, 0], head: [6, -4, 0], clav: [0, 0, 0, -6], hR: TK, ftL: [.11, .40, .16, 4, 30, 0, 0], ftR: [-.11, .20, -.30, -8, 60, 0, 0] },
  tuck: { root: [0, .94, 0, 0, 14, 0], spine: [0, 30, 0], head: [0, 26, 0], clav: [4, 12, 4, 12], hR: [[-.20, -.30, .30], [.35, -.35, .85], [.55, .1, -.5], [-.9, -.1, -.4]], ftL: [.12, .55, .20, 4, 34, 0, 4], ftR: [-.12, .48, .12, -4, 34, 0, -4] },
  pencil: { root: [0, .955, 0, 0, 0, 0], spine: [0, -2, 0], head: [0, -2, 0], clav: [0, 0, 2, 6], hR: UP, ftL: [.055, -.03, .03, 4, 46, 0, 0], ftR: [-.055, .12, -.08, -4, 54, 0, 0] },
  kick: { root: [0, .94, 0, 0, -2, 0], spine: [0, 10, 0], head: [0, -6, 0], clav: [2, 4, 2, 0], hR: TK, ftL: [.11, .16, -.26, 4, 54, 0, 0], ftR: [-.11, .16, -.26, -4, 54, 0, 0] },
  cock: { root: [0, .94, 0, -12, -6, 0], spine: [-20, -13, 0], head: [26, 20, 0], clav: [0, -4, 26, -12], hR: [[-.330, .300, -.030], [-.02, .80, -.40], [.12, .38, .92], [-.85, .05, -.55]], ftL: [.11, .50, .12, 4, 34, 0, 4], ftR: [-.12, .30, -.36, -10, 64, 0, 0] },
  dive: { root: [0, .94, 0, 2, 32, 0], spine: [8, 10, 0], head: [-8, -18, 0], clav: [0, -4, 6, 18], hR: [[-.090, .130, .555], [.05, .62, .76], [.06, -.74, .66], [-.8, -.55, -.1]], ftL: [.11, .42, -.36, 4, 62, 0, 0], ftR: [-.12, .60, -.58, -8, 74, 0, 0] },
};
const NEW = () => ({ root: [], spine: [], head: [], clav: [], hL: [], hR: [], fL: [], fR: [], ftL: [], ftR: [] });
const put = (T, t, p, fr = 'tuck') => { for (const k of ['root', 'spine', 'head', 'clav', 'ftL', 'ftR']) T[k].push(K(t, ...p[k])); T.hR.push(H(t, ...p.hR)); T.hL.push(H(t, ...(p.hL || BK))); T.fR.push(fk(t, fr)); T.fL.push(fk(t, 'rel')); };
const yawTo = v => Math.atan2(v[0], v[2]) / D, near360 = (a, r) => a + 360 * Math.round((r - a) / 360);
/** kind：up 直上、twist 轉體三周半、double 前空翻兩周、flip 蹬竹翻身、tri 三角跳。s 起手姿勢、hs 出掌動作在打到那一刻的姿勢、poles 竹子 [{x,z,r,at(y)}]（以主角站的位置為原點） */
export function skyPlan(kind, s, hs, poles, L0 = .42) {
  const T = NEW(), seg = [], tum = [K(0, 0, 0, 0, 0)], kicks = []; for (const k in T) if (k[0] !== 'f' || k[1] === 't') T[k].push({ t: 0, v: [...s[k]] }); T.fL.push({ t: 0, v: [...s.fL] }); T.fR.push({ t: 0, v: [...s.fR] });
  let t = .20, p = [0, 0, 0]; put(T, t, P.crouch); seg.push({ a: 0, b: t + .09, f: () => [0, 0, 0] }); const t0 = t + .09; t = t0; const end = [hs.root[0], L0, hs.root[2]];
  const hop = (q, T_) => { const a = t, o = p, v = (q[1] - o[1]) / T_ + g / 2 * T_; seg.push({ a, b: a + T_, f: x => [lerp(o[0], q[0], x / T_), o[1] + v * x - g / 2 * x * x, lerp(o[2], q[2], x / T_)] }); t += T_; p = q; };
  const rise = (q, T_) => { const a = t, o = p, G = 2 * (q[1] - o[1]) / (T_ * T_); seg.push({ a, b: a + T_, f: x => { const u = x / T_; return [lerp(o[0], q[0], u * (1.25 - .25 * u)), o[1] + G * T_ * x - G / 2 * x * x, lerp(o[2], q[2], u * (1.25 - .25 * u))]; } }); t += T_; p = q; };
  put(T, t0 + .03, { ...P.rise, ftL: [.12, .10, .10, 6, 20, 0, 0], ftR: [-.12, 0, -.12, -14, 44, 0, 0] });
  let yaw = 0, pit = 0; const Y = { up: 2.0, twist: 2.55, double: 2.75, flip: 2.95, tri: 3.35 }[kind];
  if (kind === 'up') { rise([0, Y, -.10], Math.sqrt(2 * Y / g)); put(T, t0 + .20, P.rise); put(T, t - .22, P.float); }
  if (kind === 'twist') { tum.push(K(.10, 0, 0, 0, 0), K(t0 + .02, 178, 0, 0, 0)); rise([0, Y, -.12], Math.sqrt(2 * Y / g)); put(T, t0 + .13, P.rise, 'palmT'); put(T, t0 + .26, P.pencil, 'palmT'); put(T, t - .02, P.pencil, 'palmT'); tum.push(K(t + .05, 1440, 0, 0, 0)); yaw = 1440; }
  if (kind === 'double') { rise([0, Y, -.12], Math.sqrt(2 * Y / g)); put(T, t0 + .14, P.rise); put(T, t0 + .28, P.tuck, 'fist'); put(T, t - .08, P.tuck, 'fist'); tum.push(K(t0 + .10, 0, 0, 0, 0), K(t + .06, 0, 720, 0, 0)); pit = 720; }
  if (kind === 'flip' || kind === 'tri') {
    poles.forEach((q, i) => {
      const y = i ? 2.05 : 1.30, C0 = q.at(y), nx = i + 1 < poles.length ? [poles[i + 1].x, 0, poles[i + 1].z] : [0, 0, -.5], a = norm([p[0] - C0[0], 0, p[2] - C0[2]]), b = norm([nx[0] - C0[0], 0, nx[2] - C0[2]]), out = norm(add(mul(a, 1.15), b)), C = add(C0, mul(out, q.r)), kin = add(C, add(mul(out, .50), [0, .20, 0])), kout = add(C, add(mul(out, .66), [0, .34, 0])), dh = Math.hypot(kin[0] - p[0], kin[2] - p[2]);
      const t1 = t; hop(kin, clamp(.34 + dh * .085, .44, .70)); const sd = i ? 'L' : 'R', ot = sd === 'R' ? 'ftL' : 'ftR', yk = near360(yawTo(mul(out, -1)), yaw); put(T, lerp(t1, t, .45), { ...P.rise }); put(T, t, P.kick); const tk = t, Tc = .15; seg.push({ a: tk, b: tk + Tc, f: x => { const u = x / Tc; return mix3(kin, kout, u * u * (3 - 2 * u)); } }); t += Tc; p = kout; put(T, t, { ...P.kick, spine: [0, -4, 0] });
      tum.push(K(lerp(t1, tk, .15), yaw + (yk - yaw) * .15, pit, 0, 0), K(tk, yk, pit, out[0] * 14, out[2] * 14), K(tk + Tc, yk, pit, out[0] * 20, out[2] * 20)); yaw = yk; kicks.push({ t: tk, b: tk + Tc, s: sd, C, out, q, y });
    });
    const t1 = t; rise([0, Y, -.42], Math.max(.52, Math.sqrt(2 * (Y - p[1]) / g))); const y1 = near360(0, yaw), dir = kind === 'flip' ? -360 : 360; put(T, t1 + .10, { ...P.tuck, spine: [0, kind === 'flip' ? 8 : 24, 0] }, 'fist'); put(T, t - .10, P.tuck, 'fist'); tum.push(K(t1 + .05, lerp(yaw, y1, .1), dir * .04, 0, 0), K(t + .06, y1, dir, 0, 0)); yaw = y1; pit = dir;
  }
  const ta = t, tc = ta + .13; put(T, tc, P.cock, 'palm'); tum.push(K(tc + .02, yaw, pit, 0, 0));   // 最高點：掌舉起來，停一拍
  const Td = Math.sqrt(2 * (p[1] - L0) / g), o = p; seg.push({ a: ta, b: ta + Td, f: x => { const u = x / Td, e = lerp(u, u * u, .55); return [lerp(o[0], end[0], e), o[1] - g / 2 * x * x, lerp(o[2], end[2], e)]; } }); t += Td; const te = t;
  put(T, tc + .13, { ...P.cock, spine: [-24, -9, 0], root: [0, .94, 0, -15, 4, 0] }, 'palm'); put(T, te - .20, P.dive, 'palm'); for (const k in T) T[k].push({ t: te, v: [...hs[k]] }); for (const k of ['root']) { const v = T[k][T[k].length - 1].v; v[0] = 0; v[2] = 0; } for (const k of ['ftL', 'ftR']) { const v = T[k][T[k].length - 1].v; v[0] -= end[0]; v[2] -= end[2]; }
  { const v = T.hR[T.hR.length - 1].v; if (v[12] === 1) { v[1] += .0; } }
  tum.push(K(te, yaw, pit, 0, 0));
  const pos = x => { for (const q of seg) if (x < q.b) return q.f(clamp(x - q.a, 0, q.b - q.a)); return [end[0], L0, end[2]]; };
  const spin = x => { const v = Rig.ev(tum, x), a = Math.hypot(v[2], v[3]), q = qm(qa([0, 1, 0], v[0] * D), qa([1, 0, 0], v[1] * D)); return a > .01 ? qm(qa(norm(cross([0, 1, 0], [v[2], 0, v[3]])), a * D), q) : q; };
  return { kind, T, pos, spin, kicks, t0, ta, tc, te, L0, hang: [ta - .02, tc + .15] };
}
// 挑竹子：起跳點走得到、踩完彈得回來、路上沒有別的竹子
export function pickPoles(L, n) {   // L：[{x,z,r,thin,...}]，回傳 1 或 2 根，找不到回 null
  const ok = L.filter(q => { const d = Math.hypot(q.x, q.z); return !q.thin && d > 1.15 && d < 3.7 && !(q.z > .9 && Math.abs(q.x) < 1.0) && q.z < 2.4; }), clr = (a, b, skip) => { let v = 0; for (const c of L) { if (skip.includes(c)) continue; const dx = b[0] - a[0], dz = b[1] - a[1], l = dx * dx + dz * dz, u = clamp(((c.x - a[0]) * dx + (c.z - a[1]) * dz) / l), d = Math.hypot(a[0] + dx * u - c.x, a[1] + dz * u - c.z); if (d < (c.thin ? .22 : .40)) v += c.thin ? .5 : 3; } return v; };
  const turn = (a, q, b) => { const u = norm([a[0] - q.x, 0, a[1] - q.z]), v = norm([b[0] - q.x, 0, b[1] - q.z]); return dot(u, v); }; const A = [0, 0], Z = [0, -.42]; let best = null, bs = n === 1 ? 3.2 : 4.6;
  if (n === 1) for (const q of ok) { const v = clr(A, [q.x, q.z], [q]) + clr([q.x, q.z], Z, [q]) + Math.abs(Math.hypot(q.x, q.z) - 1.9) * .6 + (q.z > .6 ? .6 : 0); if (v < bs) { bs = v; best = [q]; } }
  else for (const q of ok) for (const w of ok) { if (q === w) continue; const d = Math.hypot(q.x - w.x, q.z - w.z); if (d < 1.2 || d > 4.6) continue; const a = turn(A, q, [w.x, w.z]), b = turn([q.x, q.z], w, Z); if (a < -.35 || b < -.35) continue; const v = clr(A, [q.x, q.z], [q]) + clr([q.x, q.z], [w.x, w.z], [q, w]) + clr([w.x, w.z], Z, [w]) + Math.abs(Math.hypot(q.x, q.z) - 1.9) * .4 + Math.abs(d - 2.4) * .3 - .4 * Math.max(0, -Math.sign(q.x * w.x)); if (v < bs) { bs = v; best = [q, w]; } }
  return best;
}
export const mirSky = q => ({ ...q, pos: x => { const v = q.pos(x); return [-v[0], v[1], v[2]]; }, spin: x => { const v = q.spin(x); return [v[0], -v[1], -v[2], v[3]]; }, kicks: q.kicks.map(k => ({ ...k, s: k.s === 'R' ? 'L' : 'R', C: [-k.C[0], k.C[1], k.C[2]], out: [-k.out[0], 0, k.out[2]] })) });
