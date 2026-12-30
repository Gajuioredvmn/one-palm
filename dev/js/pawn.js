// 一個人：走跑、一段一段的動作、手上的東西、眼睛看哪裡、手掌要貼到哪一點
import { D, clamp, lerp, ss, add, sub, mul, dot, cross, len, norm, mix3, qm, qc, qa, qr, qs, f2f } from './m.js'; import * as CL from './clip.js'; import { prop, place } from './props.js'; import { surfH, groundH } from './world.js';
export const angD = (a, b) => ((b - a + 180) % 360 + 360) % 360 - 180, fwd = y => [Math.sin(y * D), 0, Math.cos(y * D)], rgt = y => [Math.cos(y * D), 0, -Math.sin(y * D)], yawTo = (a, b) => Math.atan2(b[0] - a[0], b[2] - a[2]) / D, dist = (a, b) => Math.hypot(a[0] - b[0], a[2] - b[2]);
export const rotY = (y, v) => { const s = Math.sin(y * D), c = Math.cos(y * D); return [v[0] * c + v[2] * s, v[1], -v[0] * s + v[2] * c]; };
// 另一隻手：握拳收在腰邊，拳心朝上、手肘往後（馬步收拳）
const WAIST = [.202, -.185, .058, -.06, .04, 1, -.16, 1, -.04, .06, -.16, -1, 0], FISTL = [.7, .95, 1, 1, 1, .8];
const BACK = [.050, -.300, -.172, -.93, -.20, -.06, -.05, .1, -1, 1, -.1, -.55, 0];   // 左手背在後腰
const BODY = [['pelvis', 'spine2', .135], ['spine2', 'spine3', .145], ['spine3', 'head', .10], ['head', 'head', .125], ['uarmL', 'larmL', .058], ['larmL', 'handL', .046], ['thighL', 'shinL', .085], ['thighR', 'shinR', .085], ['shinL', 'footL', .06], ['shinR', 'footR', .06], ['uarmR', 'uarmR', .07]], BODYP = BODY.filter(q => q[0] !== 'larmL' && q[0] !== 'uarmR' && q[0] !== 'uarmL');
export class Pawn {
  constructor(C, o = {}) {
    this.C = C; this.r = C.rig; this.k = o.k; this.name = o.name || ''; this.p = [0, 0, 0]; this.yaw = 0; this.O = { p: this.p, yaw: 0 }; this.set = { walk: 'w_plain', run: 'r_run', ...(o.set || {}) }; this.idle = o.idle || 'n_talk3'; this.x = { fL: 'rel', fR: 'rel' }; this.v = 0; this.vT = 0; this.ph = Math.random(); this.m = null; this.bl = null; this.lb = 0; this.lbT = 0; this.look = null; this.lk = [0, 0]; this.palm = null; this.fxA = null; this.on = true; this.ev = []; this.rate = 1; this.air = 0; this.clothT = 0; this.r.gnd = surfH; this.r.gnd2 = groundH; this.r.hw = 0; this.r.two = 0; this.r.free = true; this.arm = null; this.hold = 1; this.s = this.r.jp[0][1] / .9833; C.pawn = this;
    this.rest(1);
  }
  // ---- 手上的東西 ----
  take(k, o) { if (this.w) { this.w.m.visible = false; } if (!k) { this.w = null; this.r.hw = 0; this.r.two = 0; this.r.free = true; this.r.sbw = 0; return this; } const L = this.wm ||= {}; const m = L[k] ||= (() => { const m = prop(k, o); this.C.group.add(m); return m; })(); m.visible = true; this.w = { k, m, mode: o && o.mode || (k === 'pole' ? 'two' : 'one') }; return this; }
  // ---- 位置 ----
  put(p, yaw) { this.p = [p[0], surfH(p[0], p[2] ?? p[1]), p[2] ?? p[1]]; this.yaw = yaw; this.bl = null; this.rest(1); this.r.ph = 0; this.solve(-1); this.C.cloth.reset(); this.O = { p: this.p, yaw }; return this; }
  pelvis() { return this.r.P[0]; }
  bone(k) { return this.r.get(k); }
  head() { return add(this.bone('head'), [0, .08 * this.s, 0]); }
  // 目前身體朝哪（從骨盆）
  bodyYaw() { const f = qr(this.r.Q[0], [0, 0, 1]); return Math.hypot(f[0], f[2]) < .3 ? this.O.yaw : Math.atan2(f[0], f[2]) / D; }
  // ---- 動作 ----
  play(n, o = {}) {
    if (!CL.CL[n]) { console.warn('沒有動作', n); return this; } const mir = !!o.mir, r0 = CL.rootAt(this.r, n, o.t || 0, mir); let O;
    if (o.O) O = { p: [...o.O.p], yaw: o.O.yaw }; else { const P = this.m || this.bl ? this.pelvis() : this.p, yaw = (o.yaw ?? this.bodyYaw()) - r0[3], q = rotY(yaw, [r0[0], 0, r0[2]]); O = { p: [P[0] - q[0], 0, P[2] - q[2]], yaw }; O.p[1] = surfH(P[0], P[2]); }
    const k = o.k ?? .16; if (k > 0) { this.O = O; this.bl = { s: this.r.grab(O), t: 0, T: k, step: o.step }; } else this.bl = null;
    this.O = O; this.m = { n, t: o.t || 0, rate: o.rate ?? 1, mir, loop: o.loop ?? CL.CL[n].loop, T: CL.dur(n), end: o.end, to: o.to ?? 1e9, warp: o.warp, air: o.air || 0, n0: o.t || 0, slide: o.slide, tag: o.tag }; this.ev = (o.ev || []).map(([t, f]) => ({ t, f })); this.v = this.vT = 0; if (o.x) this.x = { ...this.x, ...o.x }; return this;
  }
  // 站著：從現在的位置接到待機
  rest(now, o = {}) { const n = o.idle || this.idle; if (now === 1) { this.m = { n, t: Math.random() * CL.dur(n), rate: 1, loop: 1, T: CL.dur(n), to: 1e9, idle: 1 }; const r0 = CL.rootAt(this.r, n, 0); this.O = { p: this.p, yaw: this.yaw - r0[3] * 0 }; return this; } const P = this.pelvis(), y = o.yaw ?? this.bodyYaw(); this.p = [P[0], surfH(P[0], P[2]), P[2]]; this.yaw = y; this.O = { p: this.p, yaw: y }; this.bl = { s: this.r.grab(this.O), t: 0, T: o.k ?? .42, step: o.step ?? 'L' }; this.m = { n, t: Math.random() * CL.dur(n), rate: 1, loop: 1, T: CL.dur(n), to: 1e9, idle: 1 }; this.ev = []; this.v = this.vT = 0; return this; }
  // 走起來
  go(v, k = .2) { if (this.m) { const P = this.pelvis(), y = this.bodyYaw(); this.p = [P[0], surfH(P[0], P[2]), P[2]]; this.yaw = y; this.O = { p: this.p, yaw: y }; this.bl = { s: this.r.grab(this.O), t: 0, T: k }; this.m = null; this.ev = []; } this.vT = v; return this; }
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
    this.solve(d); if (this.on && this.C.group.visible) { this.C.face.step(d); if (wind) this.clothStep(d, wind); }
  }
  clothStep(d, wind) { const g = this.pelvis(); this.C.cloth.step(d, wind, surfH(g[0], g[2]), this.near === 0 ? 1 / 120 : 1 / 200); }
  solve(d) {
    const r = this.r, m = this.m; let T, x = this.x; if (m) { T = CL.clipT(r, m.n, m.t, { ...x, mir: m.mir }); } else { this.ph += Math.max(0, d) * CL.cadence(r, this.set, Math.max(.35, this.v)); T = CL.loco(r, this.set, this.ph % 1, Math.max(.35, this.v), x); this.O = { p: this.p, yaw: this.yaw }; if (this.ln) { const v = T.root[0].v; v[4] += this.ln[0]; v[5] += this.ln[1]; } }
    if (this.pre) this.pre(this, d); const fx = { dt: d, ...(this.fxA || {}) }; if (m && m.air) fx.air = 1 - m.air;
    // 左手背到後腰
    this.lb += clamp(this.lbT - this.lb, -Math.max(0, d) * 6, Math.max(0, d) * 5); if (d < 0) this.lb = this.lbT; if (this.lb > .001) { const v = T.hL[0].v, k = ss(0, 1, this.lb), W_ = this.back ? BACK : WAIST; T.hL = [{ t: 0, v: v.map((q, i) => lerp(q, W_[i], k)) }]; if (!this.back && T.fL) T.fL = [{ t: 0, v: T.fL[0].v.map((q, i) => lerp(q, FISTL[i], k)) }]; for (const i of [3, 6, 9]) { const l = Math.hypot(T.hL[0].v[i], T.hL[0].v[i + 1], T.hL[0].v[i + 2]) || 1; for (let j = 0; j < 3; j++) T.hL[0].v[i + j] /= l; } }
    if (this.tied) { T.hL = [{ t: 0, v: [.045, -.275, -.165, -.93, -.20, -.06, -.05, .1, -1, 1, -.1, -.55, 0] }]; T.hR = [{ t: 0, v: [-.045, -.345, -.185, .93, -.20, -.06, .05, .1, -1, -1, -.1, -.55, 0] }]; }
    if (this.ovr) this.ovr(T, this);
    // 手上的東西
    const w = this.w; if (w && w.mode !== 'drop') { r.free = false; r.hw = 1; r.two = 0; r.sbw = 0; { const hp = w.k === 'dao' && m && m.n === 'f_hip' ? 1 : 0; w.dk = d < 0 ? hp : (w.dk || 0) + clamp(hp - (w.dk || 0), -Math.max(0, d) * 4, Math.max(0, d) * 4); } const dg = Math.max(w.drag || 0, ss(0, 1, w.dk || 0)); if (dg > .001) { const P = this.pelvis(), q = rotY(this.O.yaw, [-.33, 0, -.03]), g = surfH(P[0] + q[0], P[2] + q[2]), c = [P[0] + q[0], g + .835 * this.s, P[2] + q[2]], L = w.L || .93, dy = Math.min(L * .97, c[1] - g - .012), h = Math.sqrt(Math.max(.01, L * L - dy * dy)), f = rotY(this.O.yaw, [-.22, 0, -1]); const l = Math.hypot(f[0], f[2]); fx.wp = { w: dg, b: [f[0] / l * h / L, -dy / L, f[2] / l * h / L], c }; } if (w.k === 'pole') { r.hR = .0185; if (w.mode === 'two') { if (!m) for (const k of ['hL', 'hR']) { const v = [...T[k][0].v]; v[1] = Math.max(v[1], -.30); v[2] = Math.max(v[2], .30); T[k] = [{ t: 0, v }]; } const a = T.hL[0].v, b = T.hR[0].v, q = sub(b, a); const l = len(q); if (l > .05) { r.sb = norm(q); r.sbw = 1; r.two = 1; r.twd = clamp(l, .22, .95); this.pd = r.twd; } } else if (w.mode === 'shoulder' || w.mode === 'plant') { const g = w.mode === 'shoulder' ? 1 : 0; w.sm = d < 0 || w.sm === undefined ? g : w.sm + clamp(g - w.sm, -Math.max(0, d) * 3.2, Math.max(0, d) * 3.2); if (w.sm > 0) { T.hR = [{ t: 0, v: [-.120, .06, .25, .1, .55, .8, .85, .1, -.4, -.5, -1, .1, 0] }]; r.sb = norm([.06, -.40, 1]); r.sbw = 1; } if (w.sm < 1) fx.wp = { w: 1, b: [0, 1, 0], c: w.c || (() => { const q = rotY(this.O.yaw, [-.34, 0, .10]), P = this.pelvis(); return [P[0] + q[0], surfH(P[0] + q[0], P[2] + q[2]) + 1.10 * this.s, P[2] + q[2]]; })() }; } if (w.mode !== 'shoulder' && w.mode !== 'plant') w.sm = undefined; } else r.hR = { dao: .0135, gourd: .034, broom: .015, stick: .016, teapot: .02, bun: .034, bowl: .034 }[w.k] || .0135; } else { r.free = true; r.hw = 0; r.two = 0; r.sbw = 0; }
    // 看哪裡：頭轉過去，超過就算了
    { let ty = 0, tp = 0; if (this.look) { const L = typeof this.look === 'function' ? this.look() : this.look.r ? this.look.head() : this.look, h = this.bone('head'), q = qc(r.Q[r.ix.spine3]), v = qr(q, sub(L, h)); let y = Math.atan2(v[0], v[2]) / D, p = -Math.atan2(v[1], Math.hypot(v[0], v[2])) / D; const w = Math.abs(y) > 115 ? 0 : 1; const hd = T.head[0].v; ty = (clamp(y, -62, 62) - hd[0]) * w * .85; tp = (clamp(p, -40, 34) - hd[1]) * w * .7; } const a = d < 0 ? 1 : 1 - Math.exp(-Math.max(0, d) * 6), lw = this.lookW ?? 1; this.lk[0] += (ty * lw - this.lk[0]) * a; this.lk[1] += (tp * lw - this.lk[1]) * a; { const w = this.look && m && (m.idle || /^(n_|b_|l_guard2|l_wave|l_point)/.test(m.n)) ? .85 * lw : 0; this.lv = lerp(this.lv || 0, w, a); fx.lv = this.lv; } fx.hd = add(fx.hd || [0, 0, 0], [clamp(this.lk[0], -90, 90), this.lk[1], 0]); }
    // 掌貼到對方身上
    if (this.palm) { for (const s of 'LR') { const q = this.palm[s]; if (q && q.w > 0) fx['pl' + s] = q; } if (this.palm.rp) fx.rp = add(fx.rp || [0, 0, 0], this.palm.rp); }
    if (this.bl) { this.bl.t += Math.max(0, d); const k = this.bl.t / this.bl.T; if (k >= 1) this.bl = null; else fx.bl = { s: this.bl.s, k: this.bl.step ? k : ss(0, 1, k), step: this.bl.step }; }
    r.solve(T, 0, this.O, fx);
    // 扛在肩上：擺好身體之後，讓扁擔真的擱在右肩上，手在前面壓著
    if (w && w.k === 'pole' && w.sm > 0) { const s = this.s, f = norm(add(rotY(this.O.yaw, [.05, 0, 1]), [0, -.40, 0])), q = r.Q[r.ix.spine3], S = add(add(this.bone('uarmR'), qr(q, [.018 * s, 0, .005 * s])), [0, .098 * s, 0]), P = fx.wp, k = ss(0, 1, w.sm), h = add(S, mul(f, .34 * s)); w.sc = add(S, mul(f, -.20 * s)); w.sf = f; r.solve(T, 0, this.O, { ...fx, dt: 0, wp: { w: 1, b: P ? norm(mix3(P.b, f, k)) : f, c: P ? add(mix3(P.c, h, k), [0, .16 * s * Math.sin(k * Math.PI), 0]) : h } }); }
    if (w && !this.noClr) this.clearWpn(T, fx, d); this.held();
  }
  // 兵器不准穿過自己的身體，也不准插進地裡：擺好之後量一次，太近就把兵器往外帶（手跟著走）
  clearWpn(T, fx, d) {
    const w = this.w, r = this.r, pole = w.k === 'pole'; if (w.k !== 'dao' && !(pole && w.mode === 'two')) { w.fx = null; return; } const s = this.s, a = r.wpnAt(), ax0 = qr(a.q, [0, 1, 0]), off = pole ? -(this.pd || .4) / 2 + (w.sl || 0) : 0, c0 = a.c, L = w.L || .80;
    const US = pole ? [-.93, -.80, -.67, -.54, -.41, -.28, -.14, 0, .14, .28, .41, .54, .67, .80, .93].map(q => q + off) : [.10, .2, .3, .4, .5, .6, .7, L * .99], B_ = pole ? BODYP : BODY, J = B_.map(([p, q, R]) => [this.bone(p), this.bone(q), R * s + .012]); if (this.others) for (const o of this.others) for (const [p, q, R] of BODY) J.push([o.bone(p), o.bone(q), R * o.s + .02]); let ax = ax0, c = c0, hit = 0;
    for (let it = 0; it < (pole ? 12 : 8); it++) { let bd = .003, bn = null, bu = 0; for (const u of US) { const p = add(c, mul(ax, u)); for (const [A, E_, R] of J) { const v = sub(E_, A), vv = dot(v, v), t = vv < 1e-9 ? 0 : clamp(dot(sub(p, A), v) / vv), n = sub(p, add(A, mul(v, t))), l = len(n); if (R - l > bd && l > 1e-4) { bd = R - l; bn = mul(n, 1 / l); bu = u; } } } for (const u of pole ? [US[0], US[14]] : [US[7], US[4]]) { const p = add(c, mul(ax, u)), h = this.gfl === undefined ? surfH(p[0], p[2]) : this.gfl, e = h + .016 - p[1]; if (e > bd) { bd = e; bn = [0, 1, 0]; bu = u; } } { const q = r.tcPen(c, pole ? .03 : .055); if (q.m > .012 && (q.m > bd || !bn)) { bd = q.m - .008; bn = q.n; bu = 0; } } if (pole && r.two) { const u = -(this.pd || .4), q = r.tcPen(add(c, mul(ax, u)), .045); if (q.m > .012 && (q.m > bd || !bn)) { bd = q.m - .008; bn = q.n; bu = u; } } if (!bn) break; hit = 1; const k = clamp(Math.abs(bu) / .34), g = Math.sign(bu) || 1; if (k > .05) { const m = mul(bn, bd * k * 1.05 * g / Math.max(.12, Math.abs(bu))); ax = norm(add(ax, m)); } c = add(c, mul(bn, bd * (1 - k * .85))); }
    { const q = r.tcPen(c, pole ? .03 : .055); if (q.m > .012) { c = add(c, mul(q.n, q.m - .008)); hit = 1; } }
    // 一格一格順過去，不要突然跳
    const f = w.fx ||= { a: [0, 0, 0], c: [0, 0, 0] }, ta = sub(ax, ax0); let tc = sub(c, c0); { const l = len(tc); const M_ = pole ? .32 : .18; if (l > M_) tc = mul(tc, M_ / l); } const e = d < 0 ? 1 : 1 - Math.exp(-Math.max(0, d) * (hit ? 26 : 9)); for (let i = 0; i < 3; i++) { f.a[i] += (ta[i] - f.a[i]) * e; f.c[i] += (tc[i] - f.c[i]) * e; } if (len(f.a) + len(f.c) < .004) return;
    r.solve(T, 0, this.O, { ...fx, dt: 0, wp: { w: 1, b: norm(add(ax0, f.a)), c: add(c0, f.c) } });
  }
  // 人倒了，扁擔就脫手：掉在旁邊，爬起來再撿
  dropW() { const w = this.w, f = fwd(this.O.yaw); w.mode = 'drop'; w.v = [f[0] * -.5 + .3 * f[2], .4, f[2] * -.5 - .3 * f[0]]; w.fx = null; }
  fallW(d) { const w = this.w; if (w.zz) return; w.v[1] -= 9.8 * d; w.p = add(w.p, mul(w.v, d)); const e = [-.93, .93].map(u => { const q = add(w.p, mul(w.ax, u)); return surfH(q[0], q[2]) + .022 - q[1]; }), k = Math.max(e[0], e[1]); if (k > 0) { w.p = add(w.p, [0, k * (e[0] > 0 && e[1] > 0 ? 1 : .55), 0]); const h = [w.ax[0], w.ax[1] + (e[1] - e[0]) * .5 / .93 * (1 - Math.exp(-d * 14)) , w.ax[2]]; w.ax = norm(h); w.v = [w.v[0] * .6, Math.max(0, -w.v[1] * .22), w.v[2] * .6]; if (Math.abs(e[0] - e[1]) < .01 && Math.hypot(...w.v) < .15) w.zz = 1; } }
  held() { const w = this.w; if (w && w.mode === 'drop') { place(w.m, w.p, f2f([0, 1, 0], [1, 0, 0], w.ax, norm(cross(w.ax, Math.abs(w.ax[1]) > .9 ? [1, 0, 0] : [0, 1, 0])))); return; } if (!w || this.r.free) return; const a = this.r.wpnAt(); let ax = qr(a.q, [0, 1, 0]), c = a.c, q = a.q; if (w.k === 'pole') { if (w.mode === 'two') c = add(c, mul(ax, -(this.pd || .4) / 2 + (w.sl || 0))); else { const P = c, k = ss(0, 1, w.sm ?? 0), vc = [c[0], surfH(P[0], P[2]) + .93, c[2]]; if (k > 0 && w.sc) { if (k >= 1) { c = w.sc; ax = w.sf; } else { ax = norm(mix3([0, 1, 0], ax, k)); c = add(P, mul(ax, lerp(dot(sub(vc, P), [0, 1, 0]), -.54 * this.s, k))); } } else { c = vc; ax = [0, 1, 0]; } q = f2f([0, 1, 0], [1, 0, 0], ax, norm(cross(ax, Math.abs(ax[1]) > .9 ? [1, 0, 0] : [0, 1, 0]))); } } else c = add(c, mul(ax, { dao: .0, gourd: .0, bun: .02, bowl: .02 }[w.k] || 0)); if (w.pk !== undefined) { const k = ss(0, 1, w.pk); c = mix3(w.p1, c, k); ax = norm(mix3(w.a1, ax, k)); q = f2f([0, 1, 0], [1, 0, 0], ax, norm(cross(ax, Math.abs(ax[1]) > .9 ? [1, 0, 0] : [0, 1, 0]))); } w.zz = 0; w.p = c; w.ax = ax; w.q = q; place(w.m, c, q); }
  // 兵器上某一點：刀 u 0→1 從護手到刀尖；扁擔 -1→1
  tip(u = .8) { const w = this.w; if (!w || !w.p) return this.bone('handR'); return w.k === 'pole' ? add(w.p, mul(w.ax, u * .93)) : add(w.p, mul(w.ax, .075 + .72 * u)); }
  palmAt(s = 'R') { const i = this.r.ix['hand' + s], q = this.r.Q[i], h = this.r.h[s]; return add(add(this.r.P[i], mul(qr(q, h.f), .068)), mul(qr(q, h.n), .022)); }
  // 身上的點：第一次找出打在哪個三角形，之後跟著骨頭走
  zone(z) { const Z = this.Z ||= {}; if (!Z[z]) { const j = k => this.r.jp[this.r.ix[k]], s = this.s, ch = j('spine3')[1] + .075 * s, bl_ = lerp(j('spine1')[1], j('spine2')[1], .35), hd = j('head'); const Q = { chest: [[.02, ch, 1.2], [0, 0, -1]], belly: [[.01, bl_, 1.2], [0, 0, -1]], chin: [[0, hd[1] + .005 * s, 1.2], [0, .0, -1]], face: [[.045 * s, hd[1] + .055 * s, 1.2], [0, 0, -1]], head: [[0, hd[1] + 1, hd[2] + .010 * s], [0, -1, 0]], ribL: [[1.2, lerp(bl_, ch, .4), .02], [-1, 0, 0]], ribR: [[-1.2, lerp(bl_, ch, .4), .02], [1, 0, 0]], back: [[.02, ch, -1.2], [0, 0, 1]], sholL: [[j('uarmL')[0] * .92, j('uarmL')[1] + .02, 1.2], [0, 0, -1]], sholR: [[j('uarmR')[0] * .92, j('uarmR')[1] + .02, 1.2], [0, 0, -1]], leg: [[j('shinL')[0], j('shinL')[1], 1.2], [0, 0, -1]] }[z]; Z[z] = this.C.ray(Q[0], Q[1]) || { bone: 'spine3' }; Z[z].d = Q[1]; } const t = Z[z]; if (t.bone) return add(this.bone(t.bone), [0, .05, 0]); return this.C.at(t); }
  show(v) { this.on = v; this.C.group.visible = v; return this; }
  sync() { this.C.sync(); }
}
