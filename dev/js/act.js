// 一個角色現在在做什麼：一段動作、或是走跑；換動作時從現在的姿勢接過去
import { clamp, lerp, ss, D } from './m.js'; import { gait, cyc } from './move.js';
export class Act {
  constructor(C, foe) { this.C = C; this.r = C.rig; this.foe = foe; this.O = { p: [0, 0, 0], yaw: 0 }; this.T = null; this.t = 0; this.loop = 0; this.b = null; this.ph = 0; this.run = null; this.hold = 0; this.lift = 0; this.fol = 0; this.rate = 1; this.max = 1e9; }
  play(T, o = {}) { if (o.O) this.O = o.O; const k = o.k ?? .18; this.b = k > 0 ? { s: this.r.grab(this.O), t: 0, T: k, step: o.step } : null; this.T = T; this.t = o.t || 0; this.loop = o.loop || 0; this.run = null; this.two = o.two || 0; this.fol = o.fol || 0; this.rate = o.rate || 1; this.max = o.max ?? 1e9; return this; }
  move(k = .16) { if (this.run) return; this.b = { s: this.r.grab(this.O), t: 0, T: k }; this.run = { v: .4, turn: 0 }; this.T = null; this.fol = 0; this.two = 0; }
  // 原點換到腳下（姿勢不動）：長動作把人帶遠之後用
  rebase(O) { this.O = O; }
  step(d, fx = {}) {
    let T = this.T, t = 0; if (this.run) { const v = this.run.v; this.ph += d / cyc(Math.max(.4, v)).T; T = gait(this, { v, turn: this.run.turn, foe: this.foe, drag: this.dk = lerp(this.dk || 0, this.drag || 0, 1 - Math.exp(-d * 9)) }); } else { this.t = Math.min(this.max, this.t + d * this.rate); t = this.loop ? this.t % this.loop : this.t; }
    const q = this.run ? T.q : 0, rr = this.run ? ss(1.8, 4, this.run.v) : 0, a = 1 - Math.exp(-Math.max(d, 0) * 9); if (!this.foe) { this.lift += (Math.max(q, rr * .8) - this.lift) * a; this.r.lift = this.lift; this.r.push = (this.r.push || 0) + clamp((this.push || 0) - (this.r.push || 0), -Math.max(d, 0) * 3.2, Math.max(d, 0) * 4.5); this.hold += ((this.run ? 1 - ss(1.5, 2.5, this.run.v) : 0) - this.hold) * a; } { const r = this.r, h = this.foe ? (r.free ? 0 : 1) : r.B && r.B.m ? 1 : 0, u = Math.max(0, d) / .10, st = (a, b) => a + clamp(b - a, -u, u); r.hw = st(r.hw || 0, h); r.two = st(r.two || 0, this.two || 0); } let bl; if (this.b) { this.b.t += d; const k = this.b.t / this.b.T; if (k >= 1) this.b = null; else bl = { s: this.b.s, k: this.b.step ? k : ss(0, 1, k), step: this.b.step }; }
    this.r.solve(T, t, this.O, { dt: d, bl, hold: this.hold, fol: this.fol, ...fx }); }
}
export const angD = (a, b) => ((b - a + 180) % 360 + 360) % 360 - 180;
