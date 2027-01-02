// 按住掌：腰沉下去、手收到腰邊、塵土往腳下捲，按多久都行；放開才打出去
import { D, clamp, lerp, ss } from './m.js'; import { G, E, R, snd, surfH, W, run, gust, puff } from './core.js'; import { B } from './battle.js'; import { rootAt } from './clip.js'; import { rotY } from './pawn.js';
/** p 站著的人；o：{n 蓄勁的動作, O 站位, yaw, w 0~3 這個人現在有多少本事} */
export function* charge(p, o = {}) {
  if(p.k==='old' && B.on) {
    p.rest(0,{yaw:o.yaw,k:.24});
    p.C.face.set('focus',1,7);
    try {
      while(B.hold) {
        const w=ss(0,1,B.hu||0);
        p.fxA={sp:[-7*w,3*w,0],rp:[0,-.04*w,-.025*w]};
        yield {r:0};
      }
    } finally { p.fxA=null; p.dr=0; }
    return;
  }
  const n = o.n || 'h_chg', w = o.w ?? 2; let gs = null, gt = 0, ht = 0, dt_ = 0, t = 0; const O = o.O || (o.yaw !== undefined ? (() => { const r0 = rootAt(p.r, n, o.t || 0), q = rotY(o.yaw, [r0[0], 0, r0[2]]), P = p.pelvis(); return { p: [P[0] - q[0], surfH(P[0], P[2]), P[2] - q[2]], yaw: o.yaw }; })() : null); p.play(n, { ...(O ? { O } : {}), k: .16, t: o.t || 0, to: o.to ?? 1.1 }); p.C.face.set(w ? 'focus' : 'strain', 1, 9); snd.play('cloth2', .45);
  const amp = o.amp ?? [.14, .40, .74, 1.06][w] ?? 1; let ov = 0; p.dr = 0; p.aimY = o.aim ?? o.yaw ?? p.bodyYaw();
  while (B.hold) { const u = B.hu || 0, d = E.rd; t += d; if (u >= 1) ov += d; p.dr = amp * (.74 * ss(0, 1, u) + .26 * (1 - Math.exp(-ov / .8))); if (!p.m || p.m.n !== n) break; if ((gt -= d) <= 0) { gt = 1.55; gs?.stop(.5); gs = snd.play('gather', lerp(.30, .85, u) * (.55 + .2 * w), { rate: lerp(1.0, 1.35, u), wet: .3 }); } if ((ht -= d) <= 0) { ht = lerp(.85, .42, u); snd.play('heart', .35 + .5 * u); }
    const j = (o.quiet?.17:1) * u * u * (u >= 1 ? 1.4 : 1) * (w ? .0022 : .0045); p.fxA = { rp: [Math.sin(t * 67) * j, Math.cos(t * 59) * j * .6, Math.sin(t * 53) * j], bend: [Math.sin(t * 61) * j * 90, 0, 0] }; if (u >= 1 && !o.f) { o.f = 1; p.C.face.set(o.quiet?'focus':'strain', 1, 9); }
    if (w && (dt_ -= d) <= 0) { dt_ = lerp(.16, .05, u) / w; const q = p.pelvis(), a = R() * 6.283, r = lerp(.7, 1.15, R()), x = q[0] + Math.cos(a) * r, z = q[2] + Math.sin(a) * r, v = lerp(.5, 1.7, u); E.DU.add(x, surfH(x, z) + .05 + R() * .08, z, -Math.cos(a) * v - Math.sin(a) * v * .8, .12 + u * .25, -Math.sin(a) * v + Math.cos(a) * v * .8, .10 + R() * .12, .7, .10 + .16 * u, { gr: 1.0, dr: 1.2 }); if (w > 1 && u > .5 && R() < .3) gust({ p: [q[0], q[1] - .5, q[2]], d: [Math.cos(a) * .3, 1, Math.sin(a) * .3], v: 2 + 3 * u * w * .5, r: .5, w: .5, life: .4, rad: .7 }); }
    yield { r: 0 }; }
  gs?.stop(.12); p.fxA = null; }
/** 竹子挨了一下。a 力道 0~1.4；wide 牽動後面整叢多少 */
export const whip = (g, a, wide = 0, d = [0, 1]) => { W.uHk.value.set(g[0], g[1], surfH(g[0], g[1]), 0); W.uHd.value.set(d[0], d[1], a, wide); };
