// 一個人：走跑、一段一段的動作、手上的東西、眼睛看哪裡、手掌要貼到哪一點
import * as POSE from './poses.js'; import { alive } from './alive.js'; import { D, clamp, lerp, ss, add, sub, mul, dot, cross, len, norm, mix3, qm, qc, qa, qr, qs, f2f, ypr, frame } from './m.js'; import * as CL from './clip.js'; import { prop, place } from './props.js'; import { guard, hands, oneArm } from './joints.js'; import { fit, apart, depth, legsApart, armsIn, headSeg, sides } from './touch.js'; import { surfH, groundH, ROCK } from './world.js';
export const angD = (a, b) => ((b - a + 180) % 360 + 360) % 360 - 180, fwd = y => [Math.sin(y * D), 0, Math.cos(y * D)], rgt = y => [Math.cos(y * D), 0, -Math.sin(y * D)], yawTo = (a, b) => Math.atan2(b[0] - a[0], b[2] - a[2]) / D, dist = (a, b) => Math.hypot(a[0] - b[0], a[2] - b[2]);
const add4 = (a, b) => a ? a.map((x, i) => x + b[i]) : b;
export const rotY = (y, v) => { const s = Math.sin(y * D), c = Math.cos(y * D); return [v[0] * c + v[2] * s, v[1], -v[0] * s + v[2] * c]; };
// 另一隻手：握拳收在腰邊，拳心朝上、手肘往後（馬步收拳）
const WAIST = window.WAIST_ = [.206, -.190, -.050, -.05, .06, 1, -.16, 1, -.04, .06, -.16, -1, 0], FISTL = [.80, .94, .97, .99, .98, 0];
const BACK = [.050, -.300, -.172, -.93, -.20, -.06, -.05, .1, -1, 1, -.1, -.55, 0];   // 左手背在後腰
const OWN = [['pelvis', 'spine2', .112], ['spine2', 'spine3', .116], ['spine3', 'neck', .085], ['head', 'head', .092], ['thighL', 'shinL', .064], ['thighR', 'shinR', .064], ['shinL', 'footL', .046], ['shinR', 'footR', .046]];
const BODY = [['pelvis', 'spine2', .135], ['spine2', 'spine3', .145], ['spine3', 'head', .10], ['head', 'head', .125], ['uarmL', 'larmL', .058], ['larmL', 'handL', .046], ['thighL', 'shinL', .085], ['thighR', 'shinR', .085], ['shinL', 'footL', .06], ['shinR', 'footR', .06], ['uarmR', 'uarmR', .07]], BODYP = BODY.filter(q => q[0] !== 'larmL' && q[0] !== 'uarmR' && q[0] !== 'uarmL');
const PLT = [...OWN, ['neck', 'top', .108], ['uarmL', 'uarmR', .085], ['spine3', 'neck', .12]];
const SHO = [-.23, .131, .338, .298, .913, .278, .929, -.212, -.3, -.602, -.784, .15];   // 刀背擱在右肩上
const RUNF = [.62, .66, .72, .76, .78, .02];   // 跑步時手半握
// 兩腳交叉的動作：哪一隻從前面過（事先每一段兩種都試過，挑不會互相穿的那一種）
const LXS = { h_drunk: -1, h_turn: -1, h_spin: -1, k_roll: 1, h_droll: 1 }; if (typeof window !== 'undefined') window.LXS = LXS;
// 兵器有沒有插進牆、柱子、石頭裡（場景的東西都是一根一根的圓柱）
const inRock = (c, ax, u0, u1) => { let m = .004, n = null; const x0 = c[0] + ax[0] * u0, z0 = c[2] + ax[2] * u0, x1 = c[0] + ax[0] * u1, z1 = c[2] + ax[2] * u1, lx = Math.min(x0, x1), hx = Math.max(x0, x1), lz = Math.min(z0, z1), hz = Math.max(z0, z1); for (const q of ROCK) { const R = q[2]; if (q[0] + R < lx || q[0] - R > hx || q[1] + R < lz || q[1] - R > hz) continue; const dx = x1 - x0, dz = z1 - z0, l = dx * dx + dz * dz, t = l < 1e-6 ? 0 : clamp(((q[0] - x0) * dx + (q[1] - z0) * dz) / l), px = x0 + dx * t, pz = z0 + dz * t, y = c[1] + ax[1] * lerp(u0, u1, t); if (y - groundH(q[0], q[1]) > q[3]) continue; const ex = px - q[0], ez = pz - q[1], d = Math.hypot(ex, ez), e = R + .015 - d; if (e > m) { m = e; let nx = c[0] - q[0], nz = c[2] - q[1]; const k = Math.hypot(nx, nz) || 1; n = d > .02 && (ex * nx + ez * nz) > 0 ? [ex / d, 0, ez / d] : [nx / k, 0, nz / k]; } } return n ? { m, n } : null; };
const PG_ = window.PG_ = { x: .205, y: -.275, z: .335, F: [.75, .12, .13, .14, .16, 0] };   // 拿紙的手
const BUNF = window.BUNF = [.42, .30, .27, .30, .38, .10], BUNP = window.BUNP = [.088, .034, .004], BOWF = window.BOWF = [.50, .16, .12, .15, .24, .16], BOWP = window.BOWP = [.092, .037, .002];   // 托著饅頭的手指、饅頭在掌心的位置（往指尖、離掌心、往旁邊）
// 大人蓄力：R 起、R1 拉滿、R2 最後那一下拉到底（從骨盆算：x 往右、y 往上、z 往前）；e 手肘朝哪；dy 坐低多少；ry sy 胯和腰擰多少
const DRQ = window.DRQ = { R: [.200, .245, .19], R1: [.250, .225, -.095], R2: [.268, .250, -.195], e: [.22, -.22, -1], e2: [.24, .02, -1], fl: 4, f: [.39, .095, .10, .14, .19, .018], L: [.70, .92, .985], Ld: [.10, -.02], Lfl: -48, fL: [.36, .10, .12, .15, .19, .025], dy: [.022, .060], ry: [8, 8], sy: [17, 15], sp: 2 };
const DRW = window.DRW = { c: [-.44, -.02, -.02], p: [-.500, .115, -.110], p2: [-.675, .130, -.120], d: [-.62, .76, -.12, .50, .40, .77, -.35, -.80, -.45], f: [.30, .08, .06, .08, .12, .08] };   // 拉滿的手：p 長大後第一次，p2 最後那一下（手臂幾乎拉直）
import { shapeStrike } from './body-mechanics.js';
// 以胸骨定持刀肘，以對敵方向定刀尖。握柄和四指仍由同一套手臂 IK 解算。
const guards = {
  // 外展、沉肘、前送、刃向外、刃仰角
  e_t1: [.30,-.20,.39,-.12,.88],
  e_t2: [.34,-.10,.38,.14,.76],
  e_t3: [.31,-.24,.42,-.32,.52],
  e_f3: [.36,-.19,.40,.09,.85]
};
function readyBlade(p,m,T,fx) {
  const pose=guards[m?.n];
  if(!pose || p.w?.k!=='dao' || p.w.mode==='drop' || p.w.sho || p.ovr || p.w.drag) return;
  const [out,down,forward,x,y]=pose, breath=Math.sin(m.t*2.4);
  const dir=p.O.yaw, w=1-ss(0,.8,p.w.lower||0);
  if(!w) return;
  const a=POSE.arm(p,'R',[.12,-.43,.60,-.96,.07,-.04,.27,-1,-.35,0,0]);
  T.hR=[{t:0,v:a.map((v,i)=>lerp(T.hR[0].v[i],v,w))}];
  // 使用本幀解算出的胸骨。不能讀上一幀的位置，否則換場和移步時刀會拖在後面。
  fx.guard={offset:rotY(dir,[-out*p.s,(down+.008*breath)*p.s,forward*p.s]),
    b:norm(rotY(dir,[x,y+.026*breath,1])),w};
}

export class Pawn {
  constructor(C, o = {}) {
    this.C = C; this.r = C.rig; if (!window.NOSD) sides(C); this.own = { f2: .812, f3: .956 }[C.key] || 0; /* 這兩個人的刀本來就做在身上，不要再疊一把 */ this.k = o.k; this.name = o.name || ''; this.p = [0, 0, 0]; this.yaw = 0; this.O = { p: this.p, yaw: 0 }; this.set = { walk: 'w_plain', run: 'r_02', ...(o.set || {}) }; this.idle = o.idle || 'n_talk3'; this.x = { fL: 'rel', fR: 'rel' }; this.v = 0; this.vT = 0; this.ph = Math.random(); this.m = null; this.bl = null; this.lb = 0; this.lbT = 0; this.look = null; this.lk = [0, 0]; this.palm = null; this.fxA = null; this.on = true; this.ev = []; this.rate = 1; this.air = 0; this.clothT = 0; this.r.gnd = surfH; this.r.gnd2 = groundH; this.r.hw = 0; this.r.two = 0; this.r.free = true; this.arm = null; this.hold = 1; this.s = this.r.jp[0][1] / .9833; C.pawn = this;
    this.rest(1);
  }
  // ---- 手上的東西 ----
  take(k, o) { if (this.w) { this.w.m.visible = false; } if (!k) { this.w = null; this.r.hw = 0; this.r.two = 0; this.r.free = true; this.r.sbw = 0; return this; } const L = this.wm ||= {}; const m = L[k] ||= (() => { const m = prop(k, o); if (k === 'dao') { m.userData.L = .075 + (o?.L || .72); if (this.own) { m.userData.L = this.own; m.geometry?.setDrawRange(0, 0); m.traverse?.(q => q.geometry?.setDrawRange(0, 0)); } } this.C.group.add(m); return m; })(); m.visible = true; this.w = { k, m, L: m.userData.L, mode: o && o.mode || (k === 'pole' ? 'two' : 'one') }; return this; }
  // ---- 位置 ----
  put(p, yaw) { this.p = [p[0], surfH(p[0], p[2] ?? p[1]), p[2] ?? p[1]]; this.yaw = yaw; this.bl = null; this.rest(1); this.r.ph = 0; this.solve(-1); this.C.cloth.reset(); this.O = { p: this.p, yaw }; return this; }
  shY() { const C = this.C; if (C.shy !== undefined) return C.shy; const j = this.r.jp[this.r.ix.uarmR], s = this.s; let m = .05 * s; for (const g of ['solid', 'skin', 'wear']) { const G = C.geos && C.geos[g]; if (!G) continue; const P = G.attributes.position.array; for (let i = 0; i < P.length; i += 3) if (Math.abs(P[i] - (j[0] + .056 * s)) < .022 * s && Math.abs(P[i + 2] - j[2]) < .05 * s && P[i + 1] - j[1] < .16 * s && P[i + 1] - j[1] > m) m = P[i + 1] - j[1]; } return C.shy = m; }
  /** 挑擔：on 掛在扁擔兩頭；down 放在地上（at＝兩個籮筐的位置）；null 收掉 */
  load(on, at) { const w = this.wm && this.wm.pole ? this.w : null; const L = this.ld_ ||= (() => { const mk = o => { const m = prop('load', o); m.visible = false; this.C.group.add(m); return m; }; return { h: [mk({ v: 1 }), mk({ v: 2 })], g: [mk({ v: 1, g: 1 }), mk({ v: 2, g: 1 })], q: null }; })(); L.on = on === 1 || on === true; for (const m of L.h) m.visible = L.on; for (let i = 0; i < 2; i++) { L.g[i].visible = on === 'down'; if (on === 'down') { const p = at[i]; place(L.g[i], [p[0], surfH(p[0], p[2]) - .004, p[2]], qa([0, 1, 0], i * 1.3 + .4)); } } L.q = null; if (w) w.ld = L; return this; }
  hang_(c, ax, d) { const L = this.w.ld, s = this.s, g = 9.8, l = 1.0; const E = [1, -1].map(u => add(c, mul(ax, u * .835))); if (!L.q || d < 0) L.q = E.map(e => ({ p: [e[0], e[1] - l, e[2]], v: [0, 0, 0], e: [...e] })); for (let i = 0; i < 2; i++) { const e = E[i], q = L.q[i]; if (d > 0) { const n = Math.max(1, Math.ceil(d / .008)), h = d / n; if (len(sub(e, q.e)) > .5) { q.p = [e[0], e[1] - l, e[2]]; q.v = [0, 0, 0]; q.e = [...e]; } const ev = mul(sub(e, q.e), 1 / d); for (let j = 1; j <= n; j++) { const H = mix3(q.e, e, j / n); for (const a of [0, 2]) { q.v[a] += (-g / l * (q.p[a] - H[a]) * 1.25 - (q.v[a] - ev[a]) * 1.5) * h; q.p[a] += q.v[a] * h; } const om = 15.5; q.v[1] += (-om * om * (q.p[1] - (H[1] - l)) - 2 * .16 * om * q.v[1]) * h; q.p[1] += q.v[1] * h; } q.e = [...e]; } const dy = clamp(q.p[1] - (e[1] - l), -.016, .016), up = norm(sub(e, [q.p[0], e[1] - l, q.p[2]])); place(L.h[i], [e[0], e[1] + dy, e[2]], qm(f2f([0, 1, 0], [1, 0, 0], up, norm(cross(up, Math.abs(up[2]) > .9 ? [1, 0, 0] : [0, 0, -1]))), qa([0, 1, 0], this.O.yaw * D * 0 + i * .6))); } }
  pelvis() { return this.r.P[0]; }
  bone(k) { return this.r.get(k); }
  head() { return add(this.bone('head'), [0, .08 * this.s, 0]); }
  // 目前身體朝哪（從骨盆）
  bodyYaw() { const f = qr(this.r.Q[0], [0, 0, 1]); return Math.hypot(f[0], f[2]) < .3 ? this.O.yaw : Math.atan2(f[0], f[2]) / D; }
  // ---- 動作 ----
  play(n, o = {}) {
    if (!CL.CL[n]) { console.warn('沒有動作', n); return this; } const mir = !!o.mir, r0 = CL.rootAt(this.r, n, o.t || 0, mir); let O;
    if (o.O) O = { p: [...o.O.p], yaw: o.O.yaw }; else { const P = this.m || this.bl ? this.pelvis() : this.p, yaw = (o.yaw ?? this.bodyYaw()) - r0[3], q = rotY(yaw, [r0[0], 0, r0[2]]); O = { p: [P[0] - q[0], 0, P[2] - q[2]], yaw }; O.p[1] = surfH(P[0], P[2]); }
    const k = o.k ?? .16; if (!(k > 0)) { this.jt = null; this.ts = null; this.tl = null; } if (k > 0) { this.O = O; this.bl = { s: this.r.grab(O), t: 0, T: k, step: o.step }; this.ftR(); } else this.bl = null;
    this.O = O; this.m = { n, t: o.t || 0, rate: o.rate ?? 1, mir, loop: o.loop ?? CL.CL[n].loop, T: CL.dur(n), end: o.end, to: o.to ?? 1e9, warp: o.warp, air: o.air || 0, n0: o.t || 0, slide: o.slide, tag: o.tag }; this.ev = (o.ev || []).map(([t, f]) => ({ t, f })); this.v = this.vT = 0; if (o.x) this.x = { ...this.x, ...o.x }; return this;
  }
  // 站著：從現在的位置接到待機
  rest(now, o = {}) { const n = o.idle || this.idle; if (now === 1) { this.m = { n, t: Math.random() * CL.dur(n), rate: 1, loop: 1, T: CL.dur(n), to: 1e9, idle: 1 }; const r0 = CL.rootAt(this.r, n, 0); this.O = { p: this.p, yaw: this.yaw - r0[3] * 0 }; return this; } const P = this.pelvis(), y = o.yaw ?? this.bodyYaw(); this.p = [P[0], surfH(P[0], P[2]), P[2]]; this.yaw = y; this.O = { p: this.p, yaw: y }; this.bl = { s: this.r.grab(this.O), t: 0, T: o.k ?? .42, step: o.step ?? 'L' }; this.ftR(); this.m = { n, t: Math.random() * CL.dur(n), rate: 1, loop: 1, T: CL.dur(n), to: 1e9, idle: 1 }; this.ev = []; this.v = this.vT = 0; return this; }
  // 從躺著的樣子爬起來：在幾段起身動作裡，找一格跟現在的躺姿最像的接上去（腳和身體才不會瞬間甩過去）
  rise(L) { const r = this.r, P = r.P, ix = r.ix, p0 = P[0], q0 = r.Q[0], up0 = qr(q0, [0, 1, 0]), f0 = qr(q0, [0, 0, 1]); let bv = 1e9, b = null; for (const [n, t0, t1, te, w = 0] of L) for (const mir of [false, true]) for (let t = t0; t <= t1 + 1e-6; t += .1) { const T = CL.clipT(r, n, t, { ...this.x, mir }), R = T.root[0].v, A = T.ftL[0].v, C = T.ftR[0].v, pq = ypr(R[3], R[4], R[5]), u = qr(pq, [0, 1, 0]), g = qr(pq, [0, 0, 1]); for (let y = 0; y < 360; y += 12) { const U = rotY(y, u), G = rotY(y, g), e1 = len(sub(U, up0)), e2 = len(sub(G, f0)); if (e1 + e2 > bv) continue; let c = e1 * .55 + e2 * .30 + (t1 - t) * .10 + w; for (const [v, s] of [[A, 'footL'], [C, 'footR']]) { const q = rotY(y, [v[0] - R[0], 0, v[2] - R[2]]), a = P[ix[s]]; c += Math.hypot(p0[0] + q[0] - a[0], p0[2] + q[2] - a[2], (v[1] + .08 - (a[1] - surfH(a[0], a[2])))) * .6; } if (c < bv) { bv = c; const q = rotY(y, [R[0], 0, R[2]]); b = { n, t, te, mir, c, O: { p: [p0[0] - q[0], surfH(p0[0], p0[2]), p0[2] - q[2]], yaw: y } }; } } } return b; }
  // 走起來
  go(v, k = .2) { if (this.m) { this.ln = null; const P = this.pelvis(), y = this.bodyYaw(); this.p = [P[0], surfH(P[0], P[2]), P[2]]; this.yaw = y; this.O = { p: this.p, yaw: y }; this.bl = { s: this.r.grab(this.O), t: 0, T: k }; this.ftR(); this.m = null; this.ev = []; } this.vT = v; return this; }
  get idling() { return !!(this.m && this.m.idle); }
  // 這段動作播到 t 的時候骨盆在哪（世界）
  rootW(t) { const m = this.m, r = CL.rootAt(this.r, m.n, t, m.mir), q = rotY(this.O.yaw, r); return [this.O.p[0] + q[0], this.O.p[1] + r[1], this.O.p[2] + q[2]]; }
  step(d, wind) {
    const m = this.m; if (m) {
      const a = m.t; let rt = m.rate * this.rate; if (m.warp) rt *= m.warp(m.t); m.t += d * rt; if (!m.loop && m.t > m.T) m.t = m.T; if (m.t > m.to) m.t = m.to;
      if (m.slide) { const q = m.slide(m.t); this.O.p = [this.O.p[0] + (q[0] - (m.sx || 0)), this.O.p[1], this.O.p[2] + (q[1] - (m.sz || 0))]; m.sx = q[0]; m.sz = q[1]; }
      for (const e of this.ev) if (!e.done && a <= e.t && m.t >= e.t - 1e-6 && (m.t > a || e.t === 0)) { e.done = 1; e.f(this); if (this.m !== m) break; }
      if (this.m === m && !m.loop && m.t >= Math.min(m.T, m.to) - 1e-5 && m.end) { const f = m.end; m.end = null; f(this); }
    } else { this.v += clamp(this.vT - this.v, -d * 9, d * 6); if (this.v < .05 && this.vT <= 0) this.rest(0, { k: .3, step: 0 }); }
    { const w = this.w; if (w && w.k === 'pole' && d > 0) { const P = this.pelvis(), h = (P[1] - surfH(P[0], P[2])) / this.s, n = this.m ? this.m.n : ''; if (w.mode === 'two' && w.p && h < .56 && /^r_(fly|chin|head|spin|belly|pushb|sweep)/.test(n)) this.dropW(); else if (w.mode === 'drop' && h > .62 && !/^r_(?!up)/.test(n)) { w.mode = 'two'; w.pk = 0; w.p1 = w.p; w.a1 = w.ax; } if (w.mode === 'drop') this.fallW(d); if (w.pk !== undefined && (w.pk += d / .3) >= 1) w.pk = undefined; } }
    const follow = !this.w && this.m?.strike && d > 0 && !this.ovr && !this.tied;
    const prev = follow && this.r.Q[this.r.ix.handR];
    this.solve(d);
    if (prev) this.followPalm(prev,d);
    this.po = [d, wind];
  }
  // 全部人都擺好、互相讓開之後，才輪到衣服和表情
  /** 飛石手：一顆石頭往上拋、接住 */
  toss(d) { const m = this.m, on = this.C.key === 'g3' && !this.ovr && this.C.group.visible && m && (m.n === 'e_g3' || m.n === 'c_g3'), s = this.stn; if (!on) { if (s) s.visible = false; return; } const S = this.stn ||= (() => { const o = prop('stone', { r: .038 }); this.C.group.add(o); return o; })(); S.visible = true; const h = this.palmAt('R'), i = this.r.ix.handR, n = qr(this.r.Q[i], this.r.h.R.n), b = add(h, mul(n, .034)); this.sq_ = (this.sq_ || 0) + Math.max(0, d) * 7; let p = b; if (m.n === 'e_g3') { const u = (m.t % 1.5) / 1.5, a = .30, e = .86; if (u > a && u < e) { const k = (u - a) / (e - a), T = (e - a) * 1.5; this.s0_ ||= b; p = [lerp(this.s0_[0], b[0], k), lerp(this.s0_[1], b[1], k) + .5 * 9.8 * T * T * k * (1 - k) * .62, lerp(this.s0_[2], b[2], k)]; } else this.s0_ = b; } place(S, p, qa([.4, .8, .45], p === b ? .6 : this.sq_)); }
  post(realDt=0) { const q = this.po; if (!q) return; this.po = null; if (this.C.key === 'g3') this.toss(q[0]); if (this.on && this.C.group.visible) { alive(this, q[0]); this.C.drape?.(this,q[0]); // 命中停格只停動捕。閉眼、皺眉、嘴角收緊仍然要跟著受力在這幾幀內完成。
      const blink=this.rate===0 && (this.m?.bind || this.guardBeat || this.fxA && ['braceHit','expel','gasp','grit'].includes(this.C.face.to));
      this.C.face.step(blink?Math.min(.045,realDt):q[0]);
      if (q[1]) this.clothStep(q[0], q[1]); } }
  // 整個人平移（踩住的腳留在原地）
  shift(dx, dz) {
    const r = this.r, P = r.P, ix = r.ix, keep = {}; let need = 0; for (const s of 'LR') if (this.ft_?.[s].on) { const f = P[ix['foot' + s]], h = P[ix['thigh' + s]], mx = (r.h[s].la + r.h[s].lb) * .994, hz = Math.hypot(h[0] + dx - f[0], h[2] + dz - f[2]); if (hz > mx * .97) continue; const e = h[1] - f[1] - Math.sqrt(mx * mx - hz * hz); if (e > .14) continue; keep[s] = [...f]; need = Math.max(need, e); }
    for (let i = 0; i < r.n; i++) P[i] = [P[i][0] + dx, P[i][1] - need, P[i][2] + dz]; if (r.pole) r.pole.c = [r.pole.c[0] + dx, r.pole.c[1] - need, r.pole.c[2] + dz]; const O = this.O; this.p = [this.p[0] + dx, this.p[1], this.p[2] + dz]; this.O = this.m ? { p: [O.p[0] + dx, O.p[1], O.p[2] + dz], yaw: O.yaw } : { p: this.p, yaw: O.yaw }; const w = this.w; if (w && w.p && w.mode !== 'drop') { w.p = [w.p[0] + dx, w.p[1] - need, w.p[2] + dz]; place(w.m, w.p, w.q); }
    for (const s of 'LR') { const l = this.ft_?.[s]; if (keep[s]) r.leg(s, keep[s], r.Q[ix['foot' + s]]); else { if (need > .001) { const a = P[ix['foot' + s]]; r.leg(s, [a[0], a[1] + need, a[2]], r.Q[ix['foot' + s]]); } if (l && l.on) l.a = [l.a[0] + dx, l.a[1] + dz]; } } if (this.ft_) this.ftO(); r.write(); }
  clothStep(d, wind) { const g = this.pelvis(); this.C.cloth.step(d, wind, this.flr ?? surfH(g[0], g[2]), this.near === 0 ? 1 / 120 : 1 / 200); }
  solve(d) { this.dh_ = d;
    const r = this.r, m = this.m; let T, x = this.x; const pa = POSE.act(this), du = !pa && POSE.duo(this); if (m) { if (du) { const D_ = Math.max(0, d), f_ = this.C.face, tk = f_ && (f_.tk > 0 || f_.lv) ? 1 : 0; this.tg = clamp((this.tg || 0) + (tk ? D_ * 1.9 : -D_ * .9)); this.bt = (this.bt ?? Math.random() * 9) + D_; T = CL.clipT(r, du[0], this.bt % CL.dur(du[0]), { ...x, mir: false }); if (this.tg > .01) T = POSE.mixT(T, CL.clipT(r, du[1], this.bt % CL.dur(du[1]), { ...x, mir: false }), ss(0, 1, this.tg)); } else if (pa && pa[1]) { const n_ = pa[1]; this.bt = ((this.bt ?? Math.random() * 9) + Math.max(0, d)) % CL.dur(n_); T = CL.clipT(r, n_, this.bt, { ...x, mir: false }); } else T = CL.clipT(r, m.n, m.t, { ...x, mir: m.mir }); } else { this.ph += Math.max(0, d) * CL.cadence(r, this.set, Math.max(.35, this.v)); T = CL.loco(r, this.set, this.ph % 1, Math.max(.35, this.v), x); { const k = clamp((this.v - 1.7) / 1.2); if (k > 0) { const f = clamp((this.v - 4.2) / 1.2), LN = window.LN_ || [4.5, 3, 2, 7]; T.root[0].v[4] += k * (LN[0] + LN[1] * f); T.spine[0].v[1] += k * LN[2]; T.head[0].v[1] += k * (LN[3] + LN[1] * -.6 * f); }   /* 跑步：身體往前傾，眼睛看前面，下巴不要抬起來 */ if (k > 0) for (const h of ['fL', 'fR']) if (x[h] === 'rel') { const v = T[h][0].v; for (let i = 0; i < 6; i++) v[i] = lerp(v[i], RUNF[i], k); } } this.O = { p: this.p, yaw: this.yaw }; if (this.ln) {
        const [pitch, bank, look, pivot] = this.ln;
        const v = T.root[0].v, h = T.head[0].v, sp = T.spine[0].v;
        v[4] += pitch; v[5] += bank;
        v[1] -= .038 * this.s * pivot; // 煞步時屈膝，縮短換腳的半徑
        for (const s of ['ftL', 'ftR']) T[s][0].v[2] *= 1 - .54 * pivot;
        h[1] -= pitch * .68;
        h[2] -= bank * .72;
        const lead = this.look ? 0 : look;
        sp[0] += lead * .32;
        h[0] += lead * .68;
      }
    }
    // 石階上，腳踩每一級，腰沿連續坡度前進。只有步行與跑步套用。
    if (!m && this.set.walk === 'w_boy') {
      const [x, y, z] = this.p;
      T.root[0].v[1] += clamp(groundH(x, z) - y, -.17, 0);
    }
    /* 刀扛在肩上走 */ if (!m && this.w && this.w.sho && this.w.k === 'dao') { const k = clamp((2.6 - this.v) / .6); if (k > 0) T.hR = [{ t: 0, v: [...T.hR[0].v.slice(0, 12).map((q, i) => lerp(q, SHO[i], k)), 0] }]; }
    if (this.pre) this.pre(this, d); const fx = { dt: d, ...(this.fxA || {}) }; if (!m) fx.dyk = 0; if (m && m.air) fx.air = 1 - m.air;
    // 左手背到後腰
    this.lb += clamp(this.lbT - this.lb, -Math.max(0, d) * 6, Math.max(0, d) * 5); if (d < 0) this.lb = this.lbT; if (this.lb > .001) { const v = T.hL[0].v, k = ss(0, 1, this.lb), W_ = this.back ? BACK : WAIST; T.hL = [{ t: 0, v: v.map((q, i) => lerp(q, W_[i], k)) }]; if (!this.back && T.fL) T.fL = [{ t: 0, v: T.fL[0].v.map((q, i) => lerp(q, FISTL[i], k)) }]; for (const i of [3, 6, 9]) { const l = Math.hypot(T.hL[0].v[i], T.hL[0].v[i + 1], T.hL[0].v[i + 2]) || 1; for (let j = 0; j < 3; j++) T.hL[0].v[i + j] /= l; } }
    if (this.tied) { T.hL = [{ t: 0, v: [.045, -.275, -.165, -.93, -.20, -.06, -.05, .1, -1, 1, -.1, -.55, 0] }]; T.hR = [{ t: 0, v: [-.045, -.345, -.185, .93, -.20, -.06, .05, .1, -1, -1, -.1, -.55, 0] }]; }
    if (!pa) this.special(T, d); POSE.apply(this, T, d, pa);
    if (this.al?.pose) POSE.dialoguePose(this,T);
    this.draw(T, d);
    if (this.ovr) this.ovr(T, this);
    // 手上的東西
    const w = this.w; if (w && (w.k === 'bun' || w.k === 'bowl')) { r.free = true; r.hw = 0; r.two = 0; r.sbw = 0; T.fR = [{ t: 0, v: [...(w.k === 'bowl' ? BOWF : BUNF)] }]; } else if (w && w.mode !== 'drop') { r.free = false; r.hw = 1; r.two = 0; r.sbw = 0; { const hp = w.k === 'dao' && m && m.n === 'f_hip' ? 1 : 0; w.dk = d < 0 ? hp : (w.dk || 0) + clamp(hp - (w.dk || 0), -Math.max(0, d) * 4, Math.max(0, d) * 4); } const dg = Math.max(w.drag || 0, w.lower || 0, ss(0, 1, w.dk || 0)); if (dg > .001) { const P = this.pelvis(), q = rotY(this.O.yaw, [-.42, 0, -.62]); fx.cl = add4(fx.cl, [0, 0, -9 * dg, 2 * dg]); fx.wp = { w: dg, E: norm(rotY(this.O.yaw, w.dk > .5 ? [-.42, 0, 1] : [-.55, 0, -1])), D: norm(rotY(this.O.yaw, w.dk > .5 ? [-.20, -1, -.10] : [-.24, -1, -.17])), L: w.L || .93, gy: surfH(P[0] + q[0], P[2] + q[2]) + .012, b: [0, -1, 0], c: [0, 0, 0] }; } if (w.k === 'pole') { r.hR = .0185; if (w.mode === 'two') { if (!m) for (const k of ['hL', 'hR']) { const v = [...T[k][0].v]; v[1] = Math.max(v[1], -.30); v[2] = Math.max(v[2], .30); T[k] = [{ t: 0, v }]; } { // 旁邊有人：扁擔豎起來抱在身前，不要橫著掃過去
      let nr = 9; if (this.others) { const P = this.pelvis(); for (const o of this.others) { const Q_ = o.pelvis(); nr = Math.min(nr, Math.hypot(P[0] - Q_[0], P[2] - Q_[2])); } } const g = clamp((2.0 - nr) / .5) * (!m ? 1 : /guard/.test(m.n) ? .62 : 0); w.vt = d < 0 ? g : (w.vt || 0) + clamp(g - (w.vt || 0), -Math.max(0, d) * 3, Math.max(0, d) * 5.5); if (w.vt > .001) { const k = ss(0, 1, w.vt); for (const [h, U_] of [['hL', [.055, .05, .335]], ['hR', [-.045, -.37, .315]]]) { const v = [...T[h][0].v]; for (let i = 0; i < 3; i++) v[i] = lerp(v[i], U_[i], k); T[h] = [{ t: 0, v }]; } } }
      const a = T.hL[0].v, b = T.hR[0].v, q = sub(b, a); const l = len(q); if (l > .05) { // 兩隻手靠得很近的時候方向不可靠：慢慢轉過去，不要抖
        let u = norm(q); if (d > 0 && this.sbS && this.sbM === m) { const e = 1 - Math.exp(-d * lerp(3, 70, ss(.20, .48, l))), v = mix3(this.sbS, u, e); if (len(v) > .15) u = norm(v); } if (d !== 0 || !this.sbS) { this.sbS = u; this.sbM = m; } else u = this.sbS; r.sb = u; r.sbw = 1; r.two = 1; r.twd = clamp(l, .22, .95); this.pd = r.twd; } } else if (w.mode === 'shoulder' || w.mode === 'plant') { const g = w.mode === 'shoulder' ? 1 : 0; w.sm = d < 0 || w.sm === undefined ? g : w.sm + clamp(g - w.sm, -Math.max(0, d) * 3.2, Math.max(0, d) * 3.2); if (w.sm > 0) { T.hR = [{ t: 0, v: [-.130, .06, .26, .1, .85, .5, .85, .1, -.4, -.42, -1, .02, 0] }]; r.sb = norm([-.10, w.ld && w.ld.on ? .05 : .52, -1]); r.sbw = 1; } if (w.sm < 1 && T.hR) { const v = [...T.hR[0].v]; v[9] = -1.25; v[10] = -.75; v[11] = -.25; T.hR = [{ t: 0, v }]; /* 手肘往外撐開，不要縮進背心裡 */ } if (w.sm < 1) fx.wp = { w: 1, b: [0, 1, 0], c: w.c || (() => { const q = rotY(this.O.yaw, [-.34, 0, .10]), P = this.pelvis(); return [P[0] + q[0], surfH(P[0] + q[0], P[2] + q[2]) + 1.10 * this.s, P[2] + q[2]]; })() }; } if (w.sm < 1 && fx.wp && fx.wp.c && (w.mode === 'plant' || w.mode === 'shoulder')) { // 人蹲下來、彎下來的時候，扁擔要立在右肩的外側前方，手也跟著握低一點（不然手搆不到，扁擔會跑到身體中間）
      const S = this.bone('uarmR'), g = surfH(S[0], S[2]), k0 = clamp((1.20 * this.s - (S[1] - g)) / .22), k = w.bk = d > 0 ? (w.bk || 0) + (k0 - (w.bk || 0)) * (1 - Math.exp(-d * 9)) : d < 0 ? k0 : w.bk || 0; if (k > .001) { const q = rotY(this.bodyYaw(), [-.24, 0, .20]), c = [S[0] + q[0], 0, S[2] + q[2]]; c[1] = surfH(c[0], c[2]) + clamp(S[1] - g - .16, .45, 1.10 * this.s); fx.wp.c = mix3(fx.wp.c, c, ss(0, 1, k)); }
      const o = this.poleOff(fx.wp.c, d); fx.wp.c = [fx.wp.c[0] + o[0], fx.wp.c[1], fx.wp.c[2] + o[1]]; } if (w.mode !== 'shoulder' && w.mode !== 'plant') w.sm = undefined; } else r.hR = { dao: .0135, gourd: .034, broom: .015, stick: .016, teapot: .02, bun: .034, bowl: .034 }[w.k] || .0135; } else { r.free = true; r.hw = 0; r.two = 0; r.sbw = 0; }
    // 看哪裡：頭轉過去，超過就算了
    { let ty = 0, tp = 0; if (this.look) { const L = typeof this.look === 'function' ? this.look() : this.look.r ? this.look.head() : this.look, h = this.bone('head'), q = qc(r.Q[r.ix.spine3]), v = qr(q, sub(L, h)); let y = Math.atan2(v[0], v[2]) / D, p = -Math.atan2(v[1], Math.hypot(v[0], v[2])) / D; const w = Math.abs(y) > 115 ? 0 : 1; const hd = T.head[0].v; ty = (clamp(y, -62, 62) - hd[0]) * w * .85; tp = (clamp(p, -40, 34) - hd[1]) * w * .7; } const a = d < 0 ? 1 : 1 - Math.exp(-Math.max(0, d) * 6), lw = this.lookW ?? 1; this.lk[0] += (ty * lw - this.lk[0]) * a; this.lk[1] += (tp * lw - this.lk[1]) * a; { const w = this.look && m && (m.idle || /^(n_|b_|l_guard2|l_wave|l_point)/.test(m.n)) ? .85 * lw : 0; this.lv = lerp(this.lv || 0, w, a); fx.lv = this.lv; } fx.hd = add(fx.hd || [0, 0, 0], [clamp(this.lk[0], -90, 90), this.lk[1], 0]); if (this.hx) fx.hd = add(fx.hd, this.hx); }
    // 掌貼到對方身上
    if (this.palm) { for (const s of 'LR') { const q = this.palm[s]; if (q && q.w > 0) fx['pl' + s] = q; } if (this.palm.rp) fx.rp = add(fx.rp || [0, 0, 0], this.palm.rp); }
    if (this.bl) { this.bl.t += Math.max(0, d); const k = this.bl.t / this.bl.T; if (k >= 1) this.bl = null; else fx.bl = { s: this.bl.s, k: this.bl.step || /^(h_|f_|x_)/.test(m?.n) ? k : ss(0, 1, k), step: this.bl.step }; }
    readyBlade(this,m,T,fx);
    shapeStrike(this, T, fx);
    r.solve(T, 0, this.O, fx);
    // 扛在肩上：擺好身體之後，讓扁擔真的擱在右肩上，手在前面壓著
    if (w && w.k === 'pole' && w.sm > 0) { const s = this.s, L = w.ld && w.ld.on ? 1 : 0, f = norm(add(rotY(this.O.yaw, L ? [.10, 0, 1] : [.12, 0, 1]), [0, L ? -.05 : -.52, 0])), q = r.Q[r.ix.spine3], S = add(add(this.bone('uarmR'), qr(q, [(L ? .062 : .050) * s, 0, .002 * s])), [0, this.shY() + .012 * s, 0]), P = fx.wp, k = ss(0, 1, w.sm), hd = add(S, mul(f, (L ? .245 : .335) * s)), nf = mul(f, -1); w.sc = add(S, mul(f, (L ? .0 : -.26) * s)); w.sf = f;
      const v = [...T.hR[0].v]; for (const [i, x] of [[9, -.42], [10, -1], [11, .02]]) v[i] = lerp(v[i], x, k); T.hR = [{ t: 0, v }]; r.solve(T, 0, this.O, { ...fx, dt: 0, wp: { w: 1, b: P ? norm(mix3(P.b, nf, k)) : nf, c: P ? add(mix3(P.c, hd, k), [0, .16 * s * Math.sin(k * Math.PI), 0]) : hd } }); }
    if (w && !this.noClr) this.clearWpn(T, fx, d);
    // 動作資料裡兩條腿穿在一起的，先分開再踩地（這樣踩下去的位置就是對的，不用事後拖著腳走）
    this.air_ = !!fx.tum || (fx.air ?? 1) < .5; if (!this.noTc && !fx.kick) legsApart(r, this.fit, this.tl ||= {}, d, { x: this.lxs() });
    this.feet(d, fx);
    // 關節：超過人體極限的收回來、前後格不准忽然跳；收完再確認手臂沒有進到身體、腳沒有進到地裡
    if (!this.noJt) { const calm = !m || m.idle || /^(n_|b_|l_(guard|wave|point|brag|scared|eat)|h_guard|f_(guard|hip))/.test(m.n); const two = r.two > 0 && r.pole && !this.tied, o_ = { calm, tum: fx.tum, noLeg: !!fx.kick, skip: this.tied ? 'RL' : two ? 'L' : '', on: this.ftOn(), pl: { L: this.ft_?.L.on, R: this.ft_?.R.on } }; let ch = guard(r, this.jt ||= {}, d, o_); if (two) { r.poleR(d); this.pd = r.pd_; ch |= oneArm(r, this.jt, 'L', d, o_) | 1; } if (ch) { if (r.tc) r.armOut(); if (!fx.tum && (fx.air ?? 1) >= .5) this.ftC(); r.write(); } }
    if (m?.edgeDrop && w?.k==='dao' && w.mode!=='drop') {
      // 橫刀掠眉，刀尖隨握柄一同壓平。刀、掌、十五節指骨共用腕心。
      const x=m.t-m.edgeDrop.tc, wgt=ss(-.148,-.042,x)*(1-ss(.047,.19,x));
      if(wgt>0){
        const axis=qr(r.wpnAt().q,[0,1,0]), along=cross(axis,[0,-1,0]);
        const pitch=clamp(Math.asin(clamp(axis[1],-1,1))-.19,0,.19);
        if(pitch>0&&len(along)>.01)this.flexGrip(qa(norm(along),pitch*wgt));
      }
    }
    if (w && !this.noClr) this.wpnOut(d); if (!this.noJt && hands(r, this.tied ? 'RL' : '')) r.write(); this.self_(d); if (w && !this.noClr) this.wpnHd(); this.held();
    // 掌根特寫裡，前腳已經踩實。深屈膝時通用關節防穿插可能掀起鞋底。
    // 按原踏點重算雙段腿，膝仍可彎；起身前淡出約束。
    if(m?.n==='o_final' && m.t>1.38 && m.t<4.29){
      const w=ss(1.38,1.63,m.t)*(1-ss(3.81,4.29,m.t));
      const i=r.ix.footL, a=add(this.O.p,rotY(this.O.yaw,[.165,r.h.L.ah,.52]));
      const flat=qa([0,1,0],(this.O.yaw+4)*D-r.h.L.tw);
      r.leg('L',mix3(r.P[i],a,w),qs(r.Q[i],flat,w));
      r.write();
    }
  }
  // 扁擔立在旁邊、一隻手扶著：身體彎下來、靠過去，扁擔就往外讓，不准從脖子、大腿穿過去
  poleOff(c, d) { const w = this.w, s = this.s; let o = d < 0 || !w.po ? [0, 0] : w.po.map(x => x * Math.exp(-d * 1.2)); for (let it = 0; it < 6; it++) { const x = c[0] + o[0], z = c[2] + o[1]; let m = .001, nx = 0, nz = 0; for (const [a, b, R] of PLT) { const A = this.bone(a), B = b === 'top' ? add(this.bone('head'), qr(this.r.Q[this.r.ix.head], [0, .10 * s, .02 * s])) : this.bone(b), dx = B[0] - A[0], dz = B[2] - A[2], l = dx * dx + dz * dz, t = l < 1e-6 ? 0 : clamp(((x - A[0]) * dx + (z - A[2]) * dz) / l), ex = x - A[0] - dx * t, ez = z - A[2] - dz * t, q = Math.hypot(ex, ez), e = R * s + .034 - q; if (e > m) { m = e; if (q > .015) { nx = ex / q; nz = ez / q; } else { const r = rgt(this.O.yaw); nx = -r[0]; nz = -r[2]; } } } if (!nx && !nz) break; o = [o[0] + nx * m, o[1] + nz * m]; } const l = Math.hypot(...o); if (l > .42) o = o.map(x => x * .42 / l); if (d > 0 && w.po) { const e = [o[0] - w.po[0], o[1] - w.po[1]], q = Math.hypot(...e), mx = 1.6 * d + .001; if (q > mx) o = [w.po[0] + e[0] * mx / q, w.po[1] + e[1] * mx / q]; } if (d !== 0) w.po = o; return o; }
  // 按住集氣。照馬步衝拳、弓步推掌的示範：左掌往前指著要打的地方，右掌貼著腰往正後方抽、掌心朝上，腰跟著擰，身子越坐越低；兩隻手越拉越開。dr 0～1
  draw(T, d) { const n = this.m && this.m.n, kid = n === 'k_chg', on = n === 'h_chg' || kid; if (!on) { this.dw = 0; this.dL = 0; this.aimY = undefined; return; } const g = this.dr || 0; this.dw = d < 0 ? g : (this.dw || 0) + (g - (this.dw || 0)) * (1 - Math.exp(-Math.max(0, d) * 10)); const e = this.dw; if (kid) { this.drawK(T, e); return; } this.dL = d < 0 ? 1 : Math.min(1, (this.dL || 0) + Math.max(0, d) / .30);
    const s = this.s, k1 = ss(0, .74, e), k2 = ss(.74, 1.06, e), Q = DRQ, A = (this.aimY ?? this.O.yaw) * D, F = [Math.sin(A), 0, Math.cos(A)], X = [-F[2], 0, F[0]], mk = (o, x, y, z) => [o[0] + (X[0] * x + F[0] * z) * s, o[1] + y * s, o[2] + (X[2] * x + F[2] * z) * s], v3 = (x, y, z) => [X[0] * x + F[0] * z, y, X[2] * x + F[2] * z];
    { const r = [...T.root[0].v], sp = [...T.spine[0].v], hd = [...T.head[0].v]; r[1] -= (Q.dy[0] * k1 + Q.dy[1] * k2) * s; r[3] -= Q.ry[0] * k1 + Q.ry[1] * k2; sp[0] -= Q.sy[0] * k1 + Q.sy[1] * k2; sp[1] -= Q.sp * k1; const y = angD(A / D, this.O.yaw + r[3] + sp[0]); hd[0] = clamp(-y, -72, 72); hd[1] = lerp(hd[1], 2, k1); T.root = [{ t: 0, v: r }]; T.spine = [{ t: 0, v: sp }]; T.head = [{ t: 0, v: hd }]; }
    this.r.solve(T, 0, this.O, { dt: 0 }); const P = this.r.P, ix = this.r.ix, pv = P[ix.pelvis ?? 0] || this.pelvis(), W = Q.R.map((a, i) => lerp(lerp(a, Q.R1[i], k1), Q.R2[i], k2)); const qR = [0, 0, 0, ...v3(-.10, 1, -.08), ...v3(...mix3(Q.e, Q.e2, k2)), Q.fl, 0]; qR.w = mk(pv, W[0], W[1], W[2]); const a0 = T.hR[0].v, aR = POSE.arm(this, 'R', qR), kr = ss(0, .30, this.dL); T.hR = [{ t: 0, v: POSE.vmix(a0.length > 12 ? a0 : [...a0, 0], aR, kr) }]; T.fR = [{ t: 0, v: T.fR[0].v.map((x, i) => lerp(x, Q.f[i], kr)) }];
    const S = P[ix.uarmL], rc = (this.r.h.L.a + this.r.h.L.b) * lerp(lerp(Q.L[0], Q.L[1], k1), Q.L[2], k2), dl = norm(v3(Q.Ld[0], Q.Ld[1], 1)), qL = [0, 0, 0, ...v3(.05, .05, 1), ...v3(-.55, -1, -.10), Q.Lfl, 0]; qL.w = add(S, mul(dl, rc)); const kl = ss(0, 1, this.dL), l0 = T.hL[0].v; T.hL = [{ t: 0, v: POSE.vmix(l0.length > 12 ? l0 : [...l0, 0], POSE.arm(this, 'L', qL), kl) }]; T.fL = [{ t: 0, v: T.fL[0].v.map((x, i) => lerp(x, Q.fL[i], kl)) }]; }
  /** 小時候：舉到耳朵旁邊亂拉一點點 */
  drawK(T, e) { if (e < .001) return;
    const s = this.s, a = T.hR[0].v, o = a.map(x => x), k2 = ss(.74, 1.06, e), DP = mix3(DRW.p, DRW.p2, k2), q = 1 - Math.min(1, e), P0 = [a[0], a[1], a[2]]; for (let i = 0; i < 3; i++) o[i] = q * q * P0[i] + 2 * q * (1 - q) * DRW.c[i] * s + (1 - q) * (1 - q) * DP[i] * s; const k = ss(0, .75, e); { const Q = qs(frame([a[3], a[4], a[5]], [a[6], a[7], a[8]]), frame(DRW.d.slice(0, 3), DRW.d.slice(3, 6)), k), f = qr(Q, [0, 0, 1]), n_ = qr(Q, [0, 1, 0]); for (let i = 0; i < 3; i++) { o[3 + i] = f[i]; o[6 + i] = n_[i]; o[9 + i] = lerp(a[9 + i], DRW.d[6 + i], k); } } for (const i of [3, 6, 9]) { const l = Math.hypot(o[i], o[i + 1], o[i + 2]) || 1; o[i] /= l; o[i + 1] /= l; o[i + 2] /= l; } T.hR = [{ t: 0, v: o }]; T.fR = [{ t: 0, v: T.fR[0].v.map((x, i) => lerp(x, DRW.f[i], k)) }];
    const sp = [...T.spine[0].v], hd = [...T.head[0].v]; { const y = angD(this.aimY ?? this.O.yaw, this.O.yaw + T.root[0].v[3] + sp[0]); sp[0] += clamp(-62 - 14 * k2 - y, -45, 25) * Math.min(1, e / .74); } sp[1] -= 5 * e + 6 * k2; sp[2] -= 2 * e; hd[0] = lerp(hd[0], 58, Math.min(1, e / .74)); T.spine = [{ t: 0, v: sp }]; T.head = [{ t: 0, v: hd }]; }
  // 抱胸、摸鬍子：動作資料裡手是穿在一起的，改用照著真人擺的位置
  special(T, d) { const n = this.m && this.m.n, S = n === 'n_talk3' ? 1 : n === 'n_beard' && !this.w ? 2 : n === 'k_pick' && this.pg2 ? 3 : 0, z = this.sp ||= { k: 0, w: 0 }; if (S && S !== z.k && z.w < .02) { z.k = S; z.t = 0; } const g = S && S === z.k ? 1 : 0; z.w = d < 0 || g && this.m && !this.bl && z.w === 0 ? g : clamp(z.w + clamp(g - z.w, -Math.max(0, d) * 3.2, Math.max(0, d) * 3.2)); z.t = (z.t || 0) + Math.max(0, d); if (z.w < .001) return; const k = ss(0, 1, z.w), s = this.s, put = (h, v, f) => { const a = T['h' + h][0].v, u = v.map((x, i) => i < 3 ? x * s : x), w = a[12] ? 0 : k, o = a.map((x, i) => i < 12 ? lerp(x, u[i], w) : x); for (const i of [3, 6, 9]) { const l = Math.hypot(o[i], o[i + 1], o[i + 2]) || 1; o[i] /= l; o[i + 1] /= l; o[i + 2] /= l; } T['h' + h] = [{ t: 0, v: o }]; T['f' + h] = [{ t: 0, v: T['f' + h][0].v.map((x, i) => lerp(x, f[i], k)) }]; };
    if (z.k === 1) { const b = Math.sin(z.t * 1.5) * .003; put('R', [.050, -.104 + b, .262, .86, .10, -.50, -.48, -.15, -.86, -.45, -.80, .40], [.12, .22, .24, .27, .30, .02]); put('L', [-.045, -.226 + b, .194, -.90, .10, -.42, .40, .15, -.90, .35, -.90, .25], [.10, .10, .12, .14, .16, 0]); }
    else if (z.k === 3) {   // 兩手拿著紙：手指在紙背後，大拇指壓在紙面上
      const b = Math.sin(z.t * 1.3) * .002, F = PG_.F; put('R', [-PG_.x, PG_.y + b, PG_.z, .80, .43, .41, 0, .69, -.72, -.62, -.72, -.30], F); put('L', [PG_.x, PG_.y + b, PG_.z, -.80, .43, .41, 0, .69, -.72, .62, -.72, -.30], F); }
    else { const q = z.t % 4.6, u = q < 2.5 ? ss(0, 1, q / 2.5) : q < 3 ? 1 : 1 - ss(0, 1, (q - 3) / 1.3), o = q > 2.5 && q < 4.3 ? Math.sin((q - 2.5) / 1.8 * Math.PI) : 0; put('R', [-.078, lerp(.022, -.105, u), lerp(.212, .222, u) + o * .035, .80, .36, -.48, -.47, .16, -.87, -.62, -.77, .12], [.18, .42 - o * .15, .46 - o * .15, .50 - o * .15, .54 - o * .15, .05]); } }
  // 自己碰自己：手、手臂、頭、腿，碰得到、穿不過
  // 只限即時播放，試算打點不寫入上一幀。手腕轉動時五指跟掌骨一起走。
  followPalm(prev, d) {
    const r = this.r, i = r.ix.handR, goal = r.Q[i];
    const angle = 2*Math.acos(clamp(Math.abs(prev.reduce((a,x,j)=>a+x*goal[j],0))));
    const max = d*D*860;
    if (angle <= max) return;
    const q = qs(prev,goal,max/angle), delta = qm(q,qc(goal));
    this.flexGrip(delta);
    hands(r,'L');
    r.write();
  }
  flexGrip(delta){
    const r=this.r,i=r.ix.handR,origin=r.P[i];
    r.Q[i]=qm(delta,r.Q[i]);
    for (let a=1;a<=5;a++) for (let b=1;b<=3;b++) {
      const k = r.ix['f'+a+b+'R'];
      r.P[k] = add(origin,qr(delta,sub(r.P[k],origin)));
      r.Q[k] = qm(delta,r.Q[k]);
    }
    r.write();
  }
  self_(d) { if (this.noTc) return; const r = this.r, F = this.fit, M = this.ts ||= {}; { const g = this.ft_ && !this.air_ ? { L: this.ftL('L'), R: this.ftL('R') } : null; if (legsApart(r, F, M, d, { L: this.ft_?.L.on, R: this.ft_?.R.on, g, lock: !this.air_, x: this.lxs() })) { this.ftC(); r.write(); } if (this.ft_) this.ftO(1); } if (r.two > 0 && r.pole && !this.tied) { M.s = null; return; } let pin = ''; if (this.palm) for (const s of 'LR') if (this.palm[s] && this.palm[s].w > .25) pin += s; const m = this.m, calm = !m || m.idle || /^(n_|b_|l_(guard|wave|point|brag|scared|eat|hands)|h_guard|f_(guard|hip))/.test(m.n); if (apart(r, F, M, d, { pin, calm })) { if (r.tc) r.armOut(); if (!this.tied) hands(r, pin); apart(r, F, M, 0, { pin, calm, again: 1 }); r.write(); } }
  lxs() { const m = this.m; return m && LXS[m.n] ? LXS[m.n] * (m.mir ? -1 : 1) : 0; }
  // 這隻腳現在歸「踩地」管（踩著、或正在踩過去）：關節腳本只轉膝蓋，不准再挪腳的位置，不然踩下去那一刻會跳
  ftOn() { const F = this.ft_; return F ? { L: F.L.on || !!F.L.st || !!this.gr_ && !this.air_, R: F.R.on || !!F.R.st || !!this.gr_ && !this.air_ } : {}; }
  get fit() { return this.C.fit_ ||= fit(this.C); }
  selfDepth() { return depth(this.r, this.fit); }
  // 踩住的腳鎖在地上：身體轉、被推開，腳都不准在地上拖；差太多就抬起來踩過去
  feet(d, fx) {
    const r = this.r, P = r.P, Q = r.Q, ix = r.ix, F = this.ft_ ||= { L: { c: [0, 0], y: 0, up: 0 }, R: { c: [0, 0], y: 0, up: 0 } }; const g0 = surfH(P[0][0], P[0][2]), off = d < 0 || this.noFt || fx.tum || (fx.air ?? 1) < .5 || this.air > .02 || P[0][1] - g0 < .52 * this.s;
    if (off) { const sf = d > 0 && !this.noFt && !fx.tum && (fx.air ?? 1) >= .5 && !(this.air > .02), k_ = sf ? Math.exp(-d * 13) : 0; for (const s of 'LR') { const l = F[s]; if (d < 0) l.o = l.a = null; l.on = 0; l.c = [l.c[0] * k_, l.c[1] * k_]; l.y *= k_; l.up *= k_; l.raw = null; l.st = null; if (sf) this.ftSet(s, l); } if (d > 0 && !fx.tum && (fx.air ?? 1) > .5 && !this.noFt) { this.fu = undefined; if (this.m && /_up/.test(this.m.n)) for (const s of 'LR') { const l = F[s], i = ix['foot' + s], a = P[i], w = this.ftL(s), v = l.rw ? Math.hypot(a[0] - l.rw[0], a[2] - l.rw[2]) / d : 0; l.rw = [a[0], 0, a[2]]; const u = v < 9 && v > .35 && w < .05 ? clamp((v - .35) * .05, 0, .06) - Math.max(0, w) : 0; l.ur = (l.ur || 0) + (Math.max(0, u) - (l.ur || 0)) * (1 - Math.exp(-d * (u > (l.ur || 0) ? 60 : 14))); if (l.ur > .002) r.leg(s, [a[0], a[1] + l.ur, a[2]], Q[i]); } else for (const s of 'LR') F[s].rw = null; this.ftC(); r.write(); } return; } if (d === 0) { this.ft0(); r.write(); return; }
    this.ftG(d);
    if (this.gr_) { this.stand(d); return; }
    // 出招時整個人往前送的那一段位移不算腳自己的速度：踩著的腳就留在原地，離太遠再踩一步過去，不要整個人用滑的
    const O_ = this.O.p, sm_ = this.m && this.m === this.om_, ox = sm_ ? O_[0] - this.op_[0] : 0, oz = sm_ ? O_[2] - this.op_[2] : 0; this.om_ = this.m; this.op_ = [O_[0], 0, O_[2]];
    const supporting = this.m?.n === 'f_kick' && this.m.t >= .87 && this.m.t < 1.58;
    const loc = !this.m, vm = loc ? 1.5 : 1.1, lim = loc ? .24 : .15; for (const s of 'LR') {
      const l = F[s], a = P[ix['foot' + s]], t0 = P[ix['toe' + s]], h = r.h[s], gt = this.gfl === undefined ? surfH(t0[0], t0[2]) : this.gfl, hl = add(a, qr(Q[ix['foot' + s]], [0, -h.ah + .012, -.045])), hh = hl[1] - this.heelGround(hl, gt) - .012, ht = t0[1] - gt - .02;
      // 支點：腳跟先著地用腳跟，踩平以後用前腳掌
      const pv = hh < ht - .006 ? 0 : 1, t = pv ? t0 : hl, low = Math.min(ht, hh), y = Math.atan2(t0[0] - a[0], t0[2] - a[2]), same = l.pv === pv, raw = same ? l.raw : null, v = raw ? Math.hypot(t[0] - raw[0] - ox, t[2] - raw[1] - oz) / d : l.v || 0; l.v = v; l.raw = [t[0], t[2]]; if (!same) { l.pv = pv; if (l.on) l.a = l.o ? [...l.o[pv]] : [t[0] + l.c[0], t[2] + l.c[1]]; } if (v > 14) { l.on = 0; l.c = [0, 0]; l.y = 0; l.st = null; }
      let up = 0;
      // 小步時擺動腳的速度也會低於鎖腳門檻。踩穩前別把它當成支撐腳。
      const phase = (this.ph + (s === 'R' ? .5 : 0)) % 1;
      const swing = loc && this.set.walk === 'w_boy' && this.v < 2.5 && phase > .57 && phase < .983;
      const dn = (!swing || l.on) && (low < .030 || l.on && low < .042);
      // 右腳蹬出後仍靠左腳承重。保留足跟支點讓前掌轉向，不能在收膝時自動補步。
      if (supporting && s === 'L') {
        l.st = null;
        if (!l.on) {l.a = [t[0]+l.c[0],t[2]+l.c[1]]; l.on=1;}
        l.c = [l.a[0]-t[0],l.a[1]-t[2]];
        l.y *= Math.exp(-d*15);
        l.up = -low;
        this.ftSet(s,l);
        l.oy = y+l.y;
        continue;
      }
      if (l.st) { const q = l.st; q.t += d; const u = clamp(q.t / q.T), e = ss(.04, .84, u); l.c = [q.c[0] * (1 - e), q.c[1] * (1 - e)]; l.y = q.y * (1 - e); up = Math.sin(Math.PI * Math.pow(u, .62)) * q.h + Math.max(0, -low); if (u >= 1) l.st = null; }
      else if (dn && v < vm) { if (!l.on) { l.on = 1; l.a = [t[0] + l.c[0], t[2] + l.c[1]]; l.ya = y + l.y; } const cx = l.a[0] - t[0], cz = l.a[1] - t[2], n = Math.hypot(cx, cz); let dy = l.ya - y; dy = Math.atan2(Math.sin(dy), Math.cos(dy)); const H_ = P[ix['thigh' + s]], far = Math.hypot(a[0] + cx - H_[0], a[1] - H_[1], a[2] + cz - H_[2]) > (h.la + h.lb) * .997; const ot = F[s === 'L' ? 'R' : 'L'], bz = ot.st && ot.st.t < ot.st.T * .85; if ((n > lim || Math.abs(dy) > .75) && !bz || n > lim * 2 || far && n > .05) { l.on = 0; l.st = { t: 0, T: .20, c: [...l.c], y: l.y, h: Math.min(.07, .025 + n * .25) }; } else { l.c = [cx, cz]; l.y = dy; } }
      else if (l.on && dn && !loc && (() => { const o = F[s === 'L' ? 'R' : 'L']; if (!(o.st && o.st.t < o.st.T * .85)) return 0; const cx = l.a[0] - t[0], cz = l.a[1] - t[2]; if (Math.hypot(cx, cz) > lim * 2) return 0; l.c = [cx, cz]; return 1; })()) { /* 先等另一隻腳踩好 */ }
      else if (l.on && dn) { l.on = 0; l.c = [l.a[0] - t[0], l.a[1] - t[2]]; const n = Math.hypot(...l.c); if (n > .5) l.c = [0, 0]; else l.st = { t: 0, T: loc ? .15 : .20, c: [...l.c], y: l.y, h: loc ? Math.min(.055, .020 + n * .4) : Math.min(.07, .035 + v * .012) }; }
      else { l.on = 0; const k = Math.exp(-d * 13); l.c = [l.c[0] * k, l.c[1] * k]; l.y *= k; }
      if (!l.on) up = Math.max(up, clamp(.026 * ss(vm * .7, vm * 2.4, v) - low, 0, .09));   // 擺動的腳離地一點點，不要刮地
      l.up += (up - l.up) * (1 - Math.exp(-d * (up > l.up ? 110 : 30))); if (!l.on) l.up = Math.max(l.up, clamp(-low, 0, .10)); this.ftSet(s, l); l.oy = y + l.y;
    } if (this.gr_) { const lo = Math.min(this.ftL('L'), this.ftL('R')), e = lo - Math.max(0, this.fu); if (e > .002) this.ftD(Math.min(e, .10)); }
    if (supporting) {
      const lo=Math.min(this.ftL('L'),this.ftL('R'));
      if (lo>.002) this.ftD(Math.min(.10,lo-.002));
    }
    // 慢行不可有騰空段。以較低的鞋底為準，整副骨架一起下移，過渡到跑步才放開。
    if (loc && this.set.walk === 'w_boy' && this.v < 2.5) {
      const lo = Math.min(this.ftL('L'), this.ftL('R'));
      if (lo > .007) this.ftD(Math.min(lo - .007, .039) * (1 - ss(1.8, 2.5, this.v)));
    }
    this.ftC(); this.ftO(); r.write();
  }
  // 站著的時候不准兩隻腳一起浮著：整個人照重力落下來（在鎖腳之前做，鎖腳才知道哪隻踩著）
  ftG(d) {
    this.dr_ = 0; const r = this.r, P = r.P, lo = Math.min(this.ftL('L'), this.ftL('R')), gr = d > 0 && this.m && !this.m.air && !(this.air > .02) && (this.m.idle || /^(n_|b_|l_(guard|brag|scared|cheer|eat|wave|point)|h_guard|f_guard|f_hip)/.test(this.m.n)); this.gr_ = gr; if (!gr) { this.fu = lo; this.fv = 0; return; }
    const p0 = this.fu ?? lo; this.fv = (this.fv || 0) + 9.8 * d; const al = Math.max(0, p0 - this.fv * d); if (lo <= al + .001) { this.fu = lo; this.fv = 0; return; } this.fu = al; if (al <= 0) this.fv = 0;
    this.dr_ = lo - al; this.ftD(this.dr_);
  }
  ftD(dn) { const r = this.r, P = r.P; if (r.pole) r.pole.c = [r.pole.c[0], r.pole.c[1] - dn, r.pole.c[2]]; for (let i = 0; i < r.n; i++) P[i] = [P[i][0], P[i][1] - dn, P[i][2]]; const k = this.w; if (k && k.p && k.mode !== 'drop') k.p = [k.p[0], k.p[1] - dn, k.p[2]]; }
  // 換動作：新動作是從現在真正的腳位接過去的，之前累積的位移歸零
  ftR() { const F = this.ft_; if (!F) return; for (const s of 'LR') { const l = F[s]; l.raw = null; l.v = 0; l.st = null; l.c = [0, 0]; l.y = 0; l.up = 0; if (l.on && l.o) { l.a = [...(l.o2 || l.o)[l.pv ?? 1]]; l.ya = l.oy ?? l.ya; } } if (this.ts) { this.ts.l = null; this.ts.s = null; } if (this.tl) this.tl.l = null; }
  // 定格的時候（時間沒走）：踩著的腳照樣釘在原地，人被推也不跟著滑
  ft0() { const r = this.r, P = r.P, ix = r.ix, F = this.ft_; if (this.dr_ > 0) this.ftD(this.dr_); let need = 0; for (const s of 'LR') { const l = F[s]; if (!l.on || !l.a) continue; const a = P[ix['foot' + s]], h = r.h[s], t = l.pv ? P[ix['toe' + s]] : add(a, qr(r.Q[ix['foot' + s]], [0, -h.ah + .012, -.045])); l.c = [l.a[0] - t[0], l.a[1] - t[2]]; const H = P[ix['thigh' + s]], mx = (h.la + h.lb) * .994, hz = Math.hypot(a[0] + l.c[0] - H[0], a[2] + l.c[1] - H[2]); if (hz < mx * .98) need = Math.max(need, H[1] - a[1] - l.up - Math.sqrt(mx * mx - hz * hz)); } need = clamp(need, 0, .22); if (need > .0008) this.ftD(need); for (const s of 'LR') { const l = F[s]; if (l.A || l.on) { l.up += need; this.ftSet(s, l); l.up -= need; } } this.ftO(); }
  // 記住這一格前腳掌和腳跟真正的位置
  ftO(z) { const r = this.r, P = r.P, O = P[0], g = z ? {} : this.lg_ ||= {}; for (const s of 'LR') { g[s] = [sub(P[r.ix['shin' + s]], O), sub(P[r.ix['foot' + s]], O)]; const i = r.ix['foot' + s], t = P[r.ix['toe' + s]], h = add(P[i], qr(r.Q[i], [0, -r.h[s].ah + .012, -.045])); this.ft_[s][z ? 'o2' : 'o'] = [[h[0], h[2]], [t[0], t[2]]]; } }
  // 站著的時候：永遠有一隻腳踩死在地上；要換位置就一隻一隻抬起來踩過去
  stand(d) {
    const r = this.r, P = r.P, Q = r.Q, ix = r.ix, F = this.ft_, I = {}, lim = .11; for (const s of 'LR') {
      const l = F[s], i = ix['foot' + s], a = P[i], t0 = P[ix['toe' + s]], h = r.h[s], g = this.gfl === undefined ? surfH(t0[0], t0[2]) : this.gfl, hl = add(a, qr(Q[i], [0, -h.ah + .012, -.045])), hh = hl[1] - g - .012, ht = t0[1] - g - .02, pv = hh < ht - (l.pv === 0 ? -.004 : .010) ? 0 : 1, t = pv ? t0 : hl, low = Math.min(hh, ht), y = Math.atan2(t0[0] - a[0], t0[2] - a[2]);
      if (l.pv !== pv) { l.pv = pv; if (l.on && l.o) l.a = [...l.o[pv]]; } const v = l.raw ? Math.hypot(t[0] - l.raw[0], t[2] - l.raw[1]) / d : 0; l.raw = [t[0], t[2]]; l.v = v; I[s] = { t, low, y, v, a }; { const up_ = l.on && pv === 0 ? Math.asin(clamp((ht - hh) / Math.max(.08, Math.hypot(t0[0] - hl[0], t0[1] - hl[1], t0[2] - hl[2])), 0, .7)) : 0, w = up_ > 0 ? 1 : 0; l.fw = (l.fw || 0) + clamp(w - (l.fw || 0), -d * 7, d * 5); l.th = up_ * l.fw; if (!l.on) l.fw = Math.max(0, l.fw - d * 7); }
      if (l.on) { const cx = l.a[0] - t[0], cz = l.a[1] - t[2]; let dy = l.ya - y; dy = Math.atan2(Math.sin(dy), Math.cos(dy)); I[s].c = [cx, cz]; I[s].dy = dy; I[s].n = Math.hypot(cx, cz); }
    }
    // 誰可以抬：另一隻踩著才行；兩隻都想抬，差比較多的先
    const want = s => { const l = F[s], q = I[s]; return l.on && (q.low > .045 || q.n > lim || Math.abs(q.dy) > .60) ? q.n + Math.max(0, q.low - .03) * 2 + Math.abs(q.dy) * .1 : 0; }; const wl = want('L'), wr = want('R'); let go = null; if (F.L.on && F.R.on) { if (wl || wr) go = wl >= wr ? 'L' : 'R'; } if (!F.L.on && !F.R.on) { const s = I.L.low + (F.L.st ? .05 * (1 - F.L.st.t / F.L.st.T) : 0) <= I.R.low + (F.R.st ? .05 * (1 - F.R.st.t / F.R.st.T) : 0) ? 'L' : 'R', l = F[s], q = I[s]; if (l.up + q.low < .030 || true) { l.on = 1; l.st = null; { const u = l.o && l.o[l.pv]; l.a = u && Math.hypot(u[0] - q.t[0], u[1] - q.t[2]) < .45 ? [...u] : [q.t[0], q.t[2]]; if (!(u && l.a[0] === u[0])) l.oy = undefined; } l.ya = l.oy ?? q.y; q.c = [l.a[0] - q.t[0], l.a[1] - q.t[2]]; let dy = l.ya - q.y; q.dy = Math.atan2(Math.sin(dy), Math.cos(dy)); q.n = Math.hypot(...q.c); } }
    if (go) { const l = F[go], q = I[go]; l.on = 0; l.st = { t: 0, T: clamp(.17 + q.n * .5, .17, .30), c: [...q.c], y: q.dy, h: Math.min(.075, .030 + q.n * .22), u: l.up }; }
    let need = 0; for (const s of 'LR') { const l = F[s], q = I[s]; if (l.on) { l.c = q.c; l.y = q.dy; const e = -q.low; l.up += (e - l.up) * (1 - Math.exp(-d * 60)); if (l.up < e) l.up = e; }
      else { const w = l.st ||= { t: 1, T: 1, c: [0, 0], y: 0, h: 0, u: 0 }; w.t += d; const u = clamp(w.t / w.T), e = ss(.04, .84, u); l.c = [w.c[0] * (1 - e), w.c[1] * (1 - e)]; l.y = w.y * (1 - e); /* 繞著踩住的那隻腳踏過去，不要從它中間穿過去 */ if (u < 1) { const os = s === 'L' ? 'R' : 'L', oa = I[os].a, oc = I[os].c || [0, 0], sx = oa[0] + oc[0], sz = oa[2] + oc[1], b = [q.a[0] - sx, q.a[2] - sz]; if (!w.r) w.r = [b[0] + w.c[0], b[1] + w.c[1]]; const a0 = Math.atan2(w.r[0], w.r[1]), a1 = Math.atan2(b[0], b[1]), da = Math.atan2(Math.sin(a1 - a0), Math.cos(a1 - a0)), kp = ss(.45, 1.1, Math.abs(da)); if (kp > 0) { const ang = a0 + da * e, rr = Math.max(lerp(Math.hypot(...w.r), Math.hypot(...b), e), Math.sin(Math.PI * e) * .20 * this.s), x = Math.sin(ang) * rr - b[0], z = Math.cos(ang) * rr - b[1]; l.c = [lerp(l.c[0], x, kp), lerp(l.c[1], z, kp)]; } } const arc = Math.sin(Math.PI * Math.pow(u, .7)) * w.h, fl = u < 1 ? Math.max(arc - q.low, 0) : clamp((q.v - .25) * .04, 0, .03) * (q.low < .03 ? 1 : 0); l.up += (fl - l.up) * (1 - Math.exp(-d * 70)); if (q.low + l.up < 0) l.up = -q.low; const O_ = s === 'L' ? 'R' : 'L', ow = F[O_].on && I[O_].n > lim * 1.5; if (u >= 1 && (q.low < .022 && q.v < .9 || ow)) { l.on = 1; l.st = null; l.a = [q.t[0] + l.c[0], q.t[2] + l.c[1]]; l.ya = q.y + l.y; } } }
    // 踩著的腳搆不到地，就把腰沉一點
    for (const s of 'LR') { const l = F[s], q = I[s]; if (!l.on) continue; const h = r.h[s], H = P[ix['thigh' + s]], mx = (h.la + h.lb) * .994, hz = Math.hypot(q.a[0] + l.c[0] - H[0], q.a[2] + l.c[1] - H[2]), y = q.a[1] + l.up; if (hz < mx * .98) need = Math.max(need, H[1] - y - Math.sqrt(mx * mx - hz * hz)); } need = clamp(need, 0, .14); this.nd = (this.nd || 0) + (need - (this.nd || 0)) * (1 - Math.exp(-d * (need > (this.nd || 0) ? 40 : 10))); const dn = Math.max(need, this.nd); if (dn > .0008) { this.ftD(dn); for (const s of 'LR') F[s].up += dn; }
    for (const s of 'LR') { const l = F[s]; this.ftSet(s, l); if (dn > .0008) l.up -= dn; l.oy = I[s].y + l.y; } this.ftC(); this.ftO(); r.write();
  }
  // 下階時，前腳掌可能已經懸在下一階，腳跟仍踩著上一階。
  // 在階差處保留腳跟支點，免得以腳尖下方的地面為準把整隻腳往下拉。
  heelGround(hl, toe) {
    if (this.m || this.set.walk !== 'w_boy' || this.gfl !== undefined) return toe;
    const heel = surfH(hl[0], hl[2]);
    return heel - toe > .08 ? heel : toe;
  }
  ftL(s) { const r = this.r, P = r.P, i = r.ix['foot' + s], t = P[r.ix['toe' + s]], hl = add(P[i], qr(r.Q[i], [0, -r.h[s].ah + .012, -.045])), g = this.gfl === undefined ? surfH(t[0], t[2]) : this.gfl; return Math.min(t[1] - .02 - g, hl[1] - .012 - this.heelGround(hl, g)); }
  // 腳不准穿進地裡
  ftC() { const r = this.r; for (const s of 'LR') { const w = this.ftL(s); if (w < -.004) { const i = r.ix['foot' + s], a = r.P[i]; r.leg(s, [a[0], a[1] - w, a[2]], r.Q[i]); } } }
ftSet(s, l) { const r = this.r, P = r.P, Q = r.Q, a = P[r.ix['foot' + s]], q = Q[r.ix['foot' + s]], th = l.pv === 0 ? l.th || 0 : 0; l.A = 1; if (Math.abs(l.c[0]) + Math.abs(l.c[1]) + Math.abs(l.y) + Math.abs(l.up) + Math.abs(th) < 5e-4) return; const T_ = P[r.ix['toe' + s]], t = l.pv ? T_ : add(a, qr(q, [0, -r.h[s].ah + .012, -.045])); let rq = qa([0, 1, 0], l.y); if (th) { const y = Math.atan2(T_[0] - a[0], T_[2] - a[2]); rq = qm(rq, qa([Math.cos(y), 0, -Math.sin(y)], th)); } const v = qr(rq, sub(a, t)); r.leg(s, [t[0] + l.c[0] + v[0], t[1] + l.up + v[1], t[2] + l.c[1] + v[2]], qm(rq, q)); }
  // 兵器不准穿過自己的身體，也不准插進地裡：擺好之後量一次，太近就把兵器往外帶（手跟著走）
  clearWpn(T, fx, d) {
    const w = this.w, r = this.r, pole = w.k === 'pole'; if (w.k !== 'dao' && !(pole && w.mode === 'two')) { w.fx = null; return; } const s = this.s, a = r.wpnAt(), ax0 = qr(a.q, [0, 1, 0]), off = pole ? -(this.pd || .4) / 2 + (w.sl || 0) : 0, c0 = a.c, L = w.L || .80;
    const US = pole ? [-.93, -.80, -.67, -.54, -.41, -.28, -.14, 0, .14, .28, .41, .54, .67, .80, .93].map(q => q + off) : [.10, .2, .3, .4, .5, .6, .7, L * .99], B_ = pole ? BODYP : BODY, G_ = this.gr_ !== undefined && this.lg_ && (this.idling || !this.m || this.gr_) ? this.lg_ : null, P0 = r.P[0], at_ = n => { if (G_) { const h = n[n.length - 1], g = G_[h]; if (g) { if (n[0] === 's' && n[1] === 'h') return add(P0, g[0]); if (n[0] === 'f' && n[1] === 'o') return add(P0, g[1]); } } return this.bone(n); }, J = B_.map(([p, q, R]) => [at_(p), at_(q), R * s + .012]); if (this.others) for (const o of this.others) for (const [p, q, R] of BODY) J.push([o.bone(p), o.bone(q), R * o.s + .045]); let ax = ax0, c = c0, hit = 0;
    const clr = (N, mg) => { let ch = 0; for (let it = 0; it < N; it++) { let bd = .003 + mg, bn = null, bu = 0; for (const u of US) { const p = add(c, mul(ax, u)); for (const [A, E_, R] of J) { const v = sub(E_, A), vv = dot(v, v), t = vv < 1e-9 ? 0 : clamp(dot(sub(p, A), v) / vv), n = sub(p, add(A, mul(v, t))), l = len(n); if (R - l > bd && l > 1e-4) { bd = R - l; bn = mul(n, 1 / l); bu = u; } } } for (const u of pole ? [US[0], US[14]] : [US[7], US[4]]) { const p = add(c, mul(ax, u)), h = this.gfl === undefined ? surfH(p[0], p[2]) : this.gfl, e = h + .016 - p[1]; if (e > bd) { bd = e; bn = [0, 1, 0]; bu = u; } } { const q = r.tcPen(c, pole ? .03 : .055); if (q.m > .012 + mg * .5 && (q.m > bd || !bn)) { bd = q.m - .011; bn = q.n; bu = 0; } } if (pole && r.two) { const u = -(this.pd || .4), q = r.tcPen(add(c, mul(ax, u)), .045); if (q.m > .012 && (q.m > bd || !bn)) { bd = q.m - .008; bn = q.n; bu = u; } } if (!bn) break; hit = ch = 1; const k = clamp(Math.abs(bu) / .34), g = Math.sign(bu) || 1; if (k > .05) { const m = mul(bn, bd * k * 1.05 * g / Math.max(.12, Math.abs(bu))); ax = norm(add(ax, m)); } c = add(c, mul(bn, bd * (1 - k * .85))); } return ch; }; // 從上一格讓開的位置接著算（慢慢收回來），兵器貼著身體滑過去，不會在兩個答案之間跳
    const f = w.fx ||= { a: [0, 0, 0], c: [0, 0, 0] }; { const k = d < 0 ? 0 : Math.exp(-d * 7); ax = norm(add(ax0, mul(f.a, k))); c = add(c0, mul(f.c, k)); } if (d !== 0) clr(pole ? 14 : 10, 0); f.a = sub(ax, ax0); f.c = sub(c, c0); { const l = len(f.c), M_ = pole ? .32 : .20; if (l > M_) f.c = mul(f.c, M_ / l); } if (len(f.a) + len(f.c) > .004) r.solve(T, 0, this.O, { ...fx, dt: 0, wp: { w: 1, b: norm(add(ax0, f.a)), c: add(c0, f.c), abs: 1 } });
    // 拿兵器的手臂也不准陷進身體：兵器連手一起往外讓
    for (let it = 0; it < 4; it++) { let m = .016, n = null; for (const h of pole ? 'LR' : 'R') { const E_ = this.bone('larm' + h), H = this.bone('hand' + h), F = this.bone('f31' + h); for (const [q, R] of [[mix3(E_, H, .35), .034], [mix3(E_, H, .8), .028], [mix3(H, F, .5), .018]]) { const p = r.tcPen(q, R); if (p.m > m) { m = p.m; n = p.n; } } } if (!n) break; f.c = add(f.c, mul(n, Math.min(.05, (m - .0155) * 1.15))); { const l = len(f.c); if (l > .34) f.c = mul(f.c, .34 / l); } r.solve(T, 0, this.O, { ...fx, dt: 0, wp: { w: 1, b: norm(add(ax0, f.a)), c: add(c0, f.c), abs: 1 } }); }
  }
  // 最後一關：動作接動作的途中，兵器從自己身上抄近路——連手帶兵器往外推
  wpnOut(d = 0) { const w = this.w, r = this.r, pole = w.k === 'pole'; if (w.k !== 'dao' && !(pole && w.mode === 'two')) return; const s = this.s, L = w.L || .80, off = pole ? -(this.pd || .4) / 2 + (w.sl || 0) : 0; let ch = 0; const push = v => { for (const h of pole && r.two ? 'RL' : 'R') r.arm(h, add(this.bone('hand' + h), v)); if (r.pole) r.pole.c = add(r.pole.c, v); }, cq = r.Q[r.ix.spine3]; let tot = [0, 0, 0], F = null; if (d < 0) this.wo = null; if (pole && r.two) { const a = r.wpnAt(), ax = qr(a.q, [0, 1, 0]), pv = this.bone('pelvis'), f = qr(r.Q[r.ix.pelvis], [0, 0, 1]), q = norm([f[0], 0, f[2]]), z = sub(a.c, pv), u = clamp(-dot(z, ax), -.9, .9), g = add(z, mul(ax, u)); if (dot(g, q) > .02 && Math.abs(dot(ax, q)) < .55) F = q; }   /* 兩手橫拿的扁擔本來在身體前面，就只能往前讓，不可以被推到背後去 */  if (this.wo && len(this.wo) > .003) { tot = qr(cq, mul(this.wo, d > 0 ? Math.exp(-d * 9) : 1)); push(tot); ch = 1; } for (let it = 0; it < 9; it++) { const a = r.wpnAt(), ax = qr(a.q, [0, 1, 0]), p0 = add(a.c, mul(ax, pole ? off - .93 : .09)), v = mul(ax, pole ? 1.86 : L - .09), vv = dot(v, v); let m = .004, n = null; for (const [x, y, R] of OWN) { const A = this.bone(x), B = this.bone(y), q = sub(B, A), qq = dot(q, q), z = sub(p0, A), b = dot(v, q), c = dot(v, z), e = dot(q, z), dn = vv * qq - b * b; let u = dn < 1e-7 ? 0 : clamp((b * e - c * qq) / dn), k = qq < 1e-7 ? 0 : clamp((b * u + e) / qq); u = clamp((b * k - c) / vv); const g = sub(add(p0, mul(v, u)), add(A, mul(q, k))), l = len(g), Rx = pole && x[1] === 'h' && x[0] === 't' && this.fit ? Math.min(.098 * s, lerp(this.fit.T[0], this.fit.T[1], k) * .88 + .012) : R * s; /* 扁擔要讓開褲管真正的粗細，不是骨頭 */ const fr = F && !/^(shin|foot|head|neck)/.test(x) ? dot(g, F) : 9; if (fr < Rx * .45 && l < Rx) { const e = Rx - fr; if (e > m) { m = e; n = norm(add(F, mul(sub(g, mul(F, fr)), .35 / Math.max(l, .02)))); } } else if (Rx - l > m && l > 1e-4) { m = Rx - l; n = mul(g, 1 / l); } } { /* 頭照真正的大小量，連刀身的寬度一起算 */ const h = headSeg(r, this.fit, p0, v, pole ? .030 : .016 + (w.w || .06) * .5); if (h && h.m > Math.max(m, .002)) { m = h.m + .003; n = h.n; } } if (!n && it < 6 && pole && r.two) { const q = armsIn(r, this.fit); if (q) { m = q.m + .003; n = q.n; } } if (!n && it < 4 && this.m && !/^r_/.test(this.m.n)) { const q = inRock(a.c, ax, pole ? off - .93 : .2, pole ? off + .93 : L); if (q) { m = q.m + .003; n = q.n; } }
      if (!n) break; ch = 1; const dl = mul(n, Math.min(.09, m - .003)); push(dl); tot = add(tot, dl); } if (d !== 0) { const l = len(tot); this.wo = qr(qc(cq), l > .30 ? mul(tot, .30 / l) : tot); } if (ch) { if (r.tc) r.armOut(); r.write(); } }
  // 手剛剛又讓過一次身體，兵器可能又靠到頭上：最後再量一次頭
  wpnHd() { const w = this.w, r = this.r, pole = w.k === 'pole'; if (w.k !== 'dao' && !(pole && w.mode === 'two')) return; const L = w.L || .80, off = pole ? -(this.pd || .4) / 2 + (w.sl || 0) : 0; let ch = 0; for (let it = 0; it < 5; it++) { const a = r.wpnAt(), ax = qr(a.q, [0, 1, 0]), h = headSeg(r, this.fit, add(a.c, mul(ax, pole ? off - .93 : .09)), mul(ax, pole ? 1.86 : L - .09), pole ? .026 : .012 + (w.w || .06) * .5); if (!h || h.m < .004) break; const v = mul(h.n, Math.min(.10, h.m + .002)); for (const s of pole && r.two ? 'RL' : 'R') r.arm(s, add(this.bone('hand' + s), v)); if (r.pole) r.pole.c = add(r.pole.c, v); ch = 1; } if (ch) r.write(); }
  // 人倒了，扁擔就脫手：掉在旁邊，爬起來再撿
  dropW() { const w = this.w, f = fwd(this.O.yaw); w.mode = 'drop'; w.v = [f[0] * -.5 + .3 * f[2], .4, f[2] * -.5 - .3 * f[0]]; w.fx = null; }
  fallW(d) { const w = this.w; if (w.zz) return; w.v[1] -= 9.8 * d; w.p = add(w.p, mul(w.v, d)); const e = [-.93, .93].map(u => { const q = add(w.p, mul(w.ax, u)); return surfH(q[0], q[2]) + .022 - q[1]; }), k = Math.max(e[0], e[1]); if (k > 0) { w.p = add(w.p, [0, k * (e[0] > 0 && e[1] > 0 ? 1 : .55), 0]); const h = [w.ax[0], w.ax[1] + (e[1] - e[0]) * .5 / .93 * (1 - Math.exp(-d * 14)) , w.ax[2]]; w.ax = norm(h); w.v = [w.v[0] * .6, Math.max(0, -w.v[1] * .22), w.v[2] * .6]; if (Math.abs(e[0] - e[1]) < .01 && Math.hypot(...w.v) < .15) w.zz = 1; } }
  held() { this.held_(); if (this.own && this.w && this.w.k === 'dao' && this.w.p) { const r = this.r, i = r.ix.wpn, w = this.w, q = w.mode === 'drop' ? f2f([0, 1, 0], [1, 0, 0], w.ax, norm(cross(w.ax, Math.abs(w.ax[1]) > .9 ? [1, 0, 0] : [0, 1, 0]))) : w.q; r.Q[i] = q; r.P[i] = sub(w.p, mul(w.ax, r.gripY ?? .045)); r.write(); } }
  held_() { const w = this.w; if (w && w.mode === 'drop') { place(w.m, w.p, f2f([0, 1, 0], [1, 0, 0], w.ax, norm(cross(w.ax, Math.abs(w.ax[1]) > .9 ? [1, 0, 0] : [0, 1, 0])))); return; } if (w && (w.k === 'bun' || w.k === 'bowl')) { const c = this.bunAt(w.k === 'bowl'); w.p = c.p; w.ax = c.y; w.q = c.q; place(w.m, c.p, c.q); return; } if (!w || this.r.free) return; const a = this.r.wpnAt(); let ax = qr(a.q, [0, 1, 0]), c = a.c, q = a.q; if (w.k === 'pole') { if (w.mode === 'two') c = add(c, mul(ax, -(this.pd || .4) / 2 + (w.sl || 0))); else { const P = c, k = ss(0, 1, w.sm ?? 0), vc = [c[0], surfH(P[0], P[2]) + .93, c[2]]; if (k > 0 && w.sc) { if (k >= 1) { c = w.sc; ax = w.sf; } else { ax = norm(mix3([0, 1, 0], ax, k)); c = add(P, mul(ax, lerp(dot(sub(vc, P), [0, 1, 0]), -.54 * this.s, k))); } } else { c = vc; ax = [0, 1, 0]; } q = f2f([0, 1, 0], [1, 0, 0], ax, norm(cross(ax, Math.abs(ax[1]) > .9 ? [1, 0, 0] : [0, 1, 0]))); } } else c = add(c, mul(ax, { dao: .0, gourd: .0, bun: .02, bowl: .02 }[w.k] || 0)); if (w.pk !== undefined) { const k = ss(0, 1, w.pk); c = mix3(w.p1, c, k); ax = norm(mix3(w.a1, ax, k)); q = f2f([0, 1, 0], [1, 0, 0], ax, norm(cross(ax, Math.abs(ax[1]) > .9 ? [1, 0, 0] : [0, 1, 0]))); } w.zz = 0; w.p = c; w.ax = ax; w.q = q; place(w.m, c, q); if (w.k === 'pole' && w.ld && w.ld.on) { const dh = this.dh_ ?? 0; this.dh_ = 0; this.hang_(c, ax, dh); } }
  // 兵器上某一點：刀 u 0→1 從護手到刀尖；扁擔 -1→1
  /** 刀真正的尖端（每把刀長短不一樣） */
  tipE() { const w = this.w; return !w || !w.p ? this.bone('handR') : add(w.p, mul(w.ax, w.k === 'pole' ? .93 : w.L || .795)); }
  tip(u = .8) { const w = this.w; if (!w || !w.p) return this.bone('handR'); return w.k === 'pole' ? add(w.p, mul(w.ax, u * .93)) : add(w.p, mul(w.ax, .075 + .72 * u)); }
  /** 饅頭坐在掌心、手指托著：底貼著掌，咬的那一面朝向臉 */
  bunAt(bw) { const BUNP = bw ? BOWP : window.BUNP; const r = this.r, i = r.ix.handR, q = r.Q[i], h = r.h.R, f = qr(q, h.f), n = qr(q, h.n), s = this.s, sd = cross(f, n), p = add(add(add(r.P[i], mul(f, BUNP[0] * s)), mul(n, (BUNP[1] + (bw && this.w?.po || 0)) * s)), mul(sd, BUNP[2] * s)), H = sub(this.bone('head'), p); let z = sub(H, mul(n, dot(H, n))); z = len(z) < .02 ? f : norm(z); if (bw) { let y = norm(mix3(n, [0, 1, 0], .85)); const tl = this.w?.tl || 0; if (tl > .1) { const a = this.bodyYaw() * D, k = Math.tan(tl * D); y = norm(sub(y, [Math.sin(a) * k, 0, Math.cos(a) * k])); } z = norm(sub(f, mul(y, dot(f, y)))); return { p, y, q: f2f([0, 1, 0], [0, 0, 1], y, z) }; } return { p, y: n, q: f2f([0, 1, 0], [0, 0, 1], n, z) }; }
  palmAt(s = 'R') { const i = this.r.ix['hand' + s], q = this.r.Q[i], h = this.r.h[s]; return add(add(this.r.P[i], mul(qr(q, h.f), .068)), mul(qr(q, h.n), .022)); }
  // 身上的點：第一次找出打在哪個三角形，之後跟著骨頭走
  zone(z) { const Z = this.Z ||= {}; if (!Z[z]) { const j = k => this.r.jp[this.r.ix[k]], s = this.s, ch = j('spine3')[1] + (this.k === 'f3' ? -.02 : .075) * s, bl_ = lerp(j('spine1')[1], j('spine2')[1], .35), hd = j('head'); const Q = { chest: [[.02, ch, 1.2], [0, 0, -1]], belly: [[.01, bl_, 1.2], [0, 0, -1]], chin: [[0, hd[1] + .005 * s, 1.2], [0, .0, -1]], face: [[.045 * s, hd[1] + .055 * s, 1.2], [0, 0, -1]], head: [[0, hd[1] + 1, hd[2] + .010 * s], [0, -1, 0]], ribL: [[1.2, lerp(bl_, ch, .4), .02], [-1, 0, 0]], ribR: [[-1.2, lerp(bl_, ch, .4), .02], [1, 0, 0]], back: [[.02, ch, -1.2], [0, 0, 1]], sholL: [[j('uarmL')[0] * .92, j('uarmL')[1] + .02, 1.2], [0, 0, -1]], sholR: [[j('uarmR')[0] * .92, j('uarmR')[1] + .02, 1.2], [0, 0, -1]], leg: [[j('shinL')[0], j('shinL')[1], 1.2], [0, 0, -1]] }[z]; Z[z] = this.C.ray(Q[0], Q[1]) || { bone: 'spine3' }; Z[z].d = Q[1]; } const t = Z[z]; if (t.bone) return add(this.bone(t.bone), [0, .05, 0]); return this.C.at(t); }
  show(v) { this.on = v; this.C.group.visible = v; return this; }
  sync() { this.C.sync(); }
}
