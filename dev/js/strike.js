// 招式表：每一種打法是一整套不同的身法。tc＝打到的時刻；d＝出手的手；z＝適合打哪裡
import { D, clamp, lerp, ss, add, sub, mul, norm, len } from './m.js'; import * as CL from './clip.js'; import { surfH } from './world.js'; import { rotY, yawTo, fwd, rgt } from './pawn.js';
export const PALM = {
  clumsy: { n: 'h_clumsy', t0: 0, tc: 0.64, te: 1.7, z: ['face', 'chest'], w: 1.1, nm: '亂拍' },
  step: { n: 'h_twostep', t0: 0, tc: 0.8, te: 1.5, z: ['chest', 'face'], nm: '進步推掌', w: 1.0 },
  push: { n: 'h_push', t0: 0, tc: 0.47, te: 1.35, z: ['belly', 'chest'], nm: '搶步送掌', w: 0.85 },
  sink: { n: 'h_belly', t0: 0, tc: 0.46, te: 1.2, z: ['belly'], nm: '沉馬撞腹', w: 0.8 },
  inch: { n: 'h_inch', t0: 0, tc: 0.76, te: 1.45, z: ['chest', 'belly'], nm: '寸勁', w: 0.9 },
  stomp: { n: 'h_stomp', t0: 0, tc: 0.99, te: 1.85, z: ['chest'], nm: '震腳', w: 1.35 },
  rise: { n: 'h_chin', t0: 0, tc: 0.68, te: 1.45, z: ['chin'], nm: '撩下巴', w: 0.95 },
  duck: { n: 'h_duck', t0: 0, tc: 0.53, te: 1.35, z: ['ribL', 'belly'], nm: '鑽腋', w: 0.9 },
  side: { n: 'h_side', t0: 0, tc: 0.6, te: 1.35, z: ['ribR', 'chest'], nm: '閃身橫打', w: 0.95 },
  chop: { n: 'h_chop', t0: 0, tc: 0.7, te: 1.5, z: ['sholL'], nm: '劈肩', w: 1.0 },
  spin: { n: 'h_spin', t0: 0, tc: 0.88, te: 1.75, z: ['chest', 'face'], nm: '轉身掌', w: 1.1 },
  turn: { n: 'h_turn', t0: 0, tc: 0.96, te: 1.85, z: ['chest', 'back'], nm: '回身掌', w: 1.2 },
  low: { n: 'h_low', t0: 0, tc: 0.94, te: 1.7, z: ['belly'], nm: '仆步穿掌', w: 1.05 },
  drunk: { n: 'h_drunk', t0: 0, tc: 1.28, te: 2.05, z: ['ribL', 'chest'], nm: '醉步掌', w: 1.2 }
};
// 被打的反應：t0＝動作裡「中」的那一刻；fall 0 站著 1 仰躺 2 趴 3 跪
export const REACT = {
  back: { n: 'r_back', t0: .10, te: 2.6, fall: 0, kb: 2.4 }, flinch: { n: 'r_flinch', t0: .06, te: 1.4, fall: 0, kb: .66 }, fly: { n: 'r_fly', t0: .06, te: 1.15, fall: 1, kb: 2.7, air: 1 }, belly: { n: 'r_belly', t0: .20, te: 2.5, fall: 2, kb: 0 }, belly0: { n: 'r_belly', t0: .20, te: 1.35, fall: 0, kb: 0 },
  head: { n: 'r_head', t0: .60, te: 2.85, fall: 2, kb: 0 }, head2: { n: 'r_head2', t0: .95, te: 1.9, fall: 2, kb: 0 }, chin: { n: 'r_chin', t0: .95, te: 2.2, fall: 1, kb: 1.7 }, spin: { n: 'r_spin', t0: .40, te: 2.4, fall: 2, kb: .5 }, face: { n: 'r_face', t0: .06, te: 1.9, fall: 0, kb: 1.8 }, pushb: { n: 'r_pushb', t0: .62, te: 2.65, fall: 2, kb: -3 }, sweep: { n: 'r_sweep', t0: .02, te: 1.1, fall: 1, kb: 0 }
};
// 起身：動作、可以從哪一段接（起、迄）、播到哪、偏好
export const RISE = [['r_up1', .2, 1.4, 2.85], ['r_up2', 0, 1.3, 2.87], ['r_up3', .4, 1.4, 2.6, .10]];
export const GETUP = { 1: ['r_up1', .45, 2.85], 2: ['r_up2', 1.2, 2.87], 3: ['r_up3', 1.0, 2.6] };
export const BYZONE = { chest: ['back', 'fly'], belly: ['belly0', 'belly'], chin: ['face', 'chin'], face: ['face', 'spin'], ribL: ['spin', 'spin'], ribR: ['spin', 'spin'], sholL: ['spin', 'head2'], sholR: ['spin', 'head2'], back: ['pushb', 'pushb'], head: ['head', 'head'], leg: ['sweep', 'sweep'] };
// 刀招：u＝刀身哪一段砍到；h＝招架要抬多高；low 掃腿要跳
export const SABER = {
  chop: { n: 'f_chop', t0: .15, tc: 1.43, te: 2.5, z: 'sholL', dmg: 1.1, nm: '劈' }, diag: { n: 'f_diag', t0: .10, tc: 1.12, te: 2.3, z: 'chest', dmg: 1, nm: '斜砍' }, backhand: { n: 'f_backhand', t0: .05, tc: .97, te: 2.2, z: 'chest', dmg: 1, nm: '反手刀' }, spin: { n: 'f_spin', t0: .55, tc: 1.915, te: 2.6, z: 'chest', dmg: 1.2, nm: '旋身刀' }, drag: { n: 'f_drag', t0: .35, tc: 1.20, te: 2.4, z: 'belly', dmg: 1.2, nm: '拖刀' }, feint: { n: 'f_feint', t0: .10, tc: 1.77, te: 2.5, z: 'belly', dmg: 1, thrust: 1, nm: '虛晃刺' }, stag: { n: 'f_stag', t0: .30, tc: .97, tc2: 1.40, te: 2.6, z: 'chest', dmg: .8, nm: '踉蹌刀' }, low: { n: 'f_low', t0: .35, tc: 1.27, te: 2.4, z: 'leg', dmg: .9, low: 1, nm: '掃腿刀' }, kick: { n: 'f_kick', t0: .0, tc: 1.06, te: 2.0, z: 'belly', dmg: .7, foot: 'R', nm: '踹' }, bash: { n: 'f_bash', t0: .0, tc: .80, te: 2.0, z: 'chest', dmg: .8, sh: 1, nm: '撞' },
  stab: { n: 'f_stab', t0: .02, tc: .64, te: 1.7, hw: .30, z: 'chest', dmg: 1.05, thrust: 1, nm: '弓步扎刀', dg: ['h_dleft', 'h_dright'] }, rise: { n: 'f_rise', t0: .02, tc: .77, te: 1.85, hw: .28, z: 'chest', dmg: 1.05, nm: '撩刀', dg: ['h_dback', 'h_dlean', 'h_dleft'] }, wrap: { n: 'f_wrap', t0: .02, tc: 1.00, te: 2.2, hw: .54, z: 'chest', dmg: 1.3, nm: '纏頭裹腦', dg: ['h_dduck', 'h_dback'] },
  dslash1: { n: 'd_slash1', t0: .30, tc: 1.30, te: 2.4, z: 'belly', dmg: 1.1, nm: '醉砍' }, dslash2: { n: 'd_slash2', t0: .20, tc: 2.17, te: 3.3, z: 'sholL', dmg: 1.4, nm: '三步倒' }, dthrust: { n: 'd_thrust', t0: .20, tc: 1.11, te: 2.5, z: 'chest', dmg: 1.2, thrust: 1, nm: '獨腳刺' }, dfall: { n: 'd_fall', t0: .10, tc: 3.43, te: 3.85, z: 'leg', dmg: 1.2, low: 1, nm: '倒地刀' }
};
// 扁擔：e＝哪一頭打到
export const POLE = { smash: { n: 'l_smash', t0: .30, tc: 1.465, te: 2.6, e: 1, z: 'sholL', dmg: 1.1, nm: '當頭砸' }, sweep: { n: 'l_sweep', t0: .10, tc: .83, te: 1.9, e: -1, z: 'ribL', dmg: .9, nm: '橫掃' }, low: { n: 'l_low2', t0: .0, tc: .77, te: 1.9, e: -1, z: 'leg', dmg: .8, nm: '掃腳' }, up: { n: 'l_up', t0: .9, tc: 1.97, te: 2.7, e: -1, z: 'chin', dmg: .9, nm: '挑' }, jab: { n: 'l_jab', t0: .05, tc: .515, te: .95, e: -1, z: 'belly', dmg: .7, nm: '搗' }, butt: { n: 'l_butt', t0: .75, tc: 1.362, te: 2.4, e: 1, z: 'ribL', dmg: .8, nm: '尾巴頂' }, wild: { n: 'l_wild', t0: .4, tc: .82, te: 2.4, e: 1, z: 'face', dmg: .7, nm: '閉眼亂揮' } };
// 空手、棍、飛石、摔跤。only：只能閃；hand 用哪隻手打到
const PO = (k, o) => ({ ...POLE[k], ...o });
export const FIST = {
  x_hook: { n: 'x_swing', t0: .20, tc: 1.10, te: 1.72, hand: 'R', z: 'face', dmg: .85, nm: '擺拳', dg: ['h_dduck', 'h_dlean', 'h_dback'] }, x_cross: { n: 'x_12', t0: .10, tc: .73, te: .90, hand: 'L', z: 'face', dmg: .6, nm: '刺拳', dg: ['h_dleft', 'h_dright', 'h_dback'] }, x_big: { n: 'x_big', t0: .16, tc: .92, te: 1.75, hand: 'R', z: 'face', dmg: 1.15, nm: '重拳', dg: ['h_dduck', 'h_dleft', 'h_dback'] }, x_cross2: { n: 'x_12', t0: .80, tc: 1.11, te: 1.9, hand: 'R', z: 'chest', dmg: .8, nm: '連拳', dg: ['h_dright', 'h_dlean'] }, x_kick: { n: 'f_kick', t0: 0, tc: 1.06, te: 2.0, z: 'belly', dmg: .95, foot: 'R', nm: '蹬腿', dg: ['h_dback', 'h_dright'] }, x_bash: { n: 'f_bash', t0: 0, tc: .80, te: 2.0, z: 'chest', dmg: 1, sh: 1, nm: '撞', dg: ['h_dleft', 'h_droll'] },
  x_lunge: { n: 'x_lunge', t0: .02, tc: .58, te: 1.5, hw: .16, hand: 'R', z: 'chest', dmg: 1.05, nm: '弓步衝拳', dg: ['h_dleft', 'h_dright'] }, x_round: { n: 'x_round', t0: .02, tc: .66, te: 1.6, hw: .20, foot: 'R', z: 'chest', dmg: 1.2, nm: '鞭腿', dg: ['h_dduck', 'h_dback'] }, x_snap: { n: 'x_snap', t0: .02, tc: .58, te: 1.4, hw: .16, foot: 'R', z: 'belly', dmg: .95, nm: '彈腿', dg: ['h_dback', 'h_dright'] }, x_tr1: { n: 'x_trip', t0: .02, tc: .30, te: .55, hw: .06, hand: 'R', z: 'face', dmg: .6, nm: '連環三拳', dg: ['h_dleft', 'h_dlean'] }, x_tr2: { n: 'x_trip', t0: .54, tc: .86, te: 1.12, hand: 'R', z: 'chest', dmg: .7, nm: '連環三拳', dg: ['h_dright', 'h_dback'] }, x_tr3: { n: 'x_trip', t0: 1.10, tc: 1.42, te: 1.95, hand: 'R', z: 'belly', dmg: .9, nm: '連環三拳', dg: ['h_dback'] }, x_elbow: { n: 'x_elbow', t0: .02, tc: .58, te: 1.5, hw: .24, el: 'R', z: 'chest', dmg: 1.3, nm: '頂心肘', dg: ['h_dleft', 'h_dright', 'h_droll'] },
  w_clap: { n: 'w_clap', t0: .02, tc: .64, te: 1.7, hw: .34, hand: 'R', z: 'face', dmg: 1.25, nm: '雙風貫耳', dg: ['h_dduck', 'h_dback'] },
  w_hug: { n: 'w_shoot', t0: .14, tc: .86, te: 2.1, hand: 'L', z: 'belly', dmg: 1.5, low: 1, only: 1, nm: '抱摔', dg: ['h_dleft', 'h_dright', 'h_dback'] }, w_slam: { n: 'f_leap', t0: .90, tc: 1.72, te: 2.5, hand: 'R', z: 'chest', dmg: 1.6, low: 1, only: 1, yk: .30, nm: '飛身壓', dg: ['h_droll', 'h_dback'] },
  p_up: PO('up', { dg: ['h_dback', 'h_dlean'] }), p_poke: { n: 'b_poke', t0: .02, tc: .62, te: 1.7, hw: .30, e: 1, z: 'chest', dmg: .95, nm: '弓步戳棍', dg: ['h_dleft', 'h_dright'] },
  p_smash: PO('smash', { dg: ['h_dleft', 'h_dright'] }), p_sweep: PO('sweep', { dg: ['h_dduck', 'h_dback'], wide: 1 }), p_low: PO('low', { low: 1, dg: ['h_djump'] }), p_jab: PO('jab', { dg: ['h_dleft', 'h_dlean'] }), p_butt: PO('butt', { dg: ['h_dright', 'h_dback'] })
};
export const THROW = { s_flick: { n: 'f_backhand', t0: .12, tr: .86, te: 1.7, v: 9.5, z: 'face', dmg: 1, nm: '飛石', dg: ['h_dduck', 'h_dleft', 'h_dlean'] }, s_lob: { n: 'n_chop', t0: .30, tr: .98, te: 1.8, v: 6.6, arc: 1.5, big: 1, z: 'chest', dmg: 1.5, low: 1, only: 1, nm: '大石', dg: ['h_droll', 'h_dback', 'h_dright'] } };
export const move = id => SABER[id] || FIST[id];
/** 接觸那一刻，打到的那一點在動作原點座標的哪裡（用真的骨架算一次，記起來） */
export function contact(pw, mv, tc = mv.tc) {
  const K = pw.ck ||= {}, key = mv.n + (mv.mir ? 'm' : '') + tc + (pw.w ? pw.w.k : ''); if (K[key]) return K[key];
  const sv = { O: pw.O, m: pw.m, bl: pw.bl, palm: pw.palm, look: pw.look, lk: pw.lk, lb: pw.lb, lbT: pw.lbT, fx: pw.fxA, ev: pw.ev, g: pw.r.gnd, sv_: pw.r.sv, v: pw.v, jt: pw.jt, wo: pw.wo, ts: pw.ts, tl: pw.tl, sp: pw.sp, rs: rsv(pw.r) }; pw.jt = pw.ts = pw.tl = pw.sp = null; pw.r.gnd = null; pw.O = { p: [0, 0, 0], yaw: 0 }; pw.bl = null; pw.palm = null; pw.look = null; pw.lk = [0, 0]; pw.fxA = null; pw.m = { n: mv.n, t: tc, rate: 1, mir: !!mv.mir, loop: 0, T: 9, to: 9 }; pw.solve(-1);
  const P = [...pw.pelvis()], q = mv.e !== undefined ? pw.tip(mv.e) : mv.foot ? pw.bone('toe' + mv.foot) : mv.sh ? pw.bone('uarmL') : mv.el ? pw.bone('larm' + mv.el) : pw.w && pw.w.k === 'dao' ? pw.tip(mv.thrust ? .92 : .60) : pw.palmAt(mv.hand || 'R'); const th = Math.atan2(q[0] - P[0], q[2] - P[2]) / D; const o = { q: [...q], P, th, r: Math.hypot(q[0] - P[0], q[2] - P[2]) };
  Object.assign(pw, { O: sv.O, m: sv.m, bl: sv.bl, palm: sv.palm, look: sv.look, lk: sv.lk, lb: sv.lb, lbT: sv.lbT, fxA: sv.fx, ev: sv.ev }); pw.r.gnd = sv.g; pw.r.sv = sv.sv_; pw.jt = sv.jt; pw.wo = sv.wo; pw.ts = sv.ts; pw.tl = sv.tl; pw.sp = sv.sp; Object.assign(pw.r, sv.rs); pw.solve(0); return K[key] = o;
}
// 伸腿之前才量腹部高度。目標一旦閃身，已踢出的腿不再追人。
export function aimKick(pw, mv, fit, point) {
  if (mv.n !== 'f_kick' || pw.m?.n !== mv.n) return;
  pw.m.kickLift = clamp(point[1] - fit.O.p[1] - fit.c.q[1], -.17, .14);
}
/** 要讓那一點打在世界座標 pt、從 dir（度）方向過去：動作原點該放哪、起手站哪 */
export function align(pw, mv, pt, dir, ex = 0) { const c = contact(pw, mv), yaw = dir - c.th, q = rotY(yaw, c.q), f = fwd(dir), O = { p: [pt[0] - q[0] + f[0] * ex, 0, pt[2] - q[2] + f[2] * ex], yaw }; const r0 = CL.rootAt(pw.r, mv.n, mv.t0 || 0, !!mv.mir), s = rotY(yaw, r0); O.p[1] = surfH(O.p[0] + s[0], O.p[2] + s[2]); return { O, s: [O.p[0] + s[0], O.p[1], O.p[2] + s[2]], yaw0: yaw + r0[3], c }; }
/** 掌：先估位置，再真的擺一次，搆不到就往前、太擠就往後 */
// 先「想像」打到的那一格，量完再把人原樣放回去（腳踩在哪、手肘朝哪都要還原）
// 試擺姿勢（算打不打得到）的時候，把「上一格」的紀錄先收起來，試完原封不動放回去
const RS_ = ['hm', 'pM', 'rl', 'tp', 'eP', 'hk', 'relW', 'fr0', 'dyS'], rsv = r => { const o = {}; for (const k of RS_) { o[k] = r[k]; r[k] = undefined; } return o; };
const hold_ = pw => { const o = { ft_: pw.ft_, fu: pw.fu, fv: pw.fv, gr_: pw.gr_, nd: pw.nd, lv: pw.lv }; o.sf_ = { ...(pw.r.sf || {}) }; o.sv_ = { ...(pw.r.sv || {}) }; o.jt = pw.jt; o.ts = pw.ts; o.tl = pw.tl; o.sp = pw.sp; pw.jt = pw.ts = pw.tl = pw.sp = null; o.wo = pw.wo; o.rs_ = rsv(pw.r); pw.ft_ = null; return o; }, back_ = (pw, o) => { const { sf_, sv_, rs_, ...q } = o; Object.assign(pw, q); pw.r.sf = sf_; pw.r.sv = sv_; Object.assign(pw.r, rs_); pw.solve(0); };
/** 對方打到的那一刻，那個地方會在哪（先算一次，再把人原樣放回去） */
export function peek(pw, mv, O, fn) { const sv = { O: pw.O, m: pw.m, bl: pw.bl, palm: pw.palm, look: pw.look, lk: pw.lk, lb: pw.lb, lbT: pw.lbT, fx: pw.fxA, ev: pw.ev, v: pw.v }, h = hold_(pw); pw.O = { p: [...O.p], yaw: O.yaw }; pw.bl = null; pw.palm = null; pw.look = null; pw.fxA = null; pw.m = { n: mv.n, t: mv.tc, rate: 1, mir: !!mv.mir, loop: 0, T: 9, to: 9 }; pw.solve(-1); const r = fn(pw); Object.assign(pw, { O: sv.O, m: sv.m, bl: sv.bl, palm: sv.palm, look: sv.look, lk: sv.lk, lb: sv.lb, lbT: sv.lbT, fxA: sv.fx, ev: sv.ev, v: sv.v }); back_(pw, h); return r; }
/** 用身體撞、用腳踹：照兩個人真正的身形，停在剛好貼到的距離，不要撞進去。gap(pw)＝兩人重疊多深 */
export function alignBody(pw, mv, pt, dir, ex, gap) { let A = align(pw, mv, pt, dir, ex); const sv = { O: pw.O, m: pw.m, bl: pw.bl, look: pw.look, lk: pw.lk, fxA: pw.fxA, ev: pw.ev, lb: pw.lb, ...hold_(pw) }; let tot = 0; for (let i = 0; i < 6; i++) { let g = 0; for (const u of [0, -.07, -.15]) { pw.ft_ = null; pw.O = A.O; pw.bl = null; pw.look = null; pw.lk = [0, 0]; pw.fxA = null; pw.m = { n: mv.n, t: mv.tc + u, rate: 1, mir: !!mv.mir, loop: 0, T: 9, to: 9 }; pw.solve(-1); g = Math.max(g, gap(pw)); } if (g < .012 || tot > .38) break; const s = Math.min(g, .12); tot += s; A = align(pw, mv, pt, dir, ex - tot); } A.back = tot; back_(pw, sv); return A; }
export function alignPalm(pw, mv, T, z, dir, gap) { const c0 = contact(pw, mv); let ex = -clamp(.66 - c0.r, 0, .24), A; const pt = T.zone(z), sv = { O: pw.O, m: pw.m, bl: pw.bl, palm: pw.palm, look: pw.look, lk: pw.lk, fxA: pw.fxA, ev: pw.ev, lb: pw.lb, ...hold_(pw) }; for (let i = 0; i < 4; i++) { A = align(pw, mv, pt, dir, ex); pw.O = A.O; pw.bl = null; pw.look = null; pw.lk = [0, 0]; pw.fxA = null; pw.m = { n: mv.n, strike: mv, t: mv.tc, rate: 1, mir: !!mv.mir, loop: 0, T: 9, to: 9 }; pw.palm = palmFx(pw, z, pt, dir, 1); pw.solve(-1); const d = pw.r.info.dR; if (d > .965) ex += (d - .955) * .54 + .01; else if (d < .72) ex -= (.76 - d) * .5; else break; }
  // 打到的那一刻身體、膝蓋、手肘不能陷進對方：太近就往後站，手伸長一點，手掌還是要貼到
  let dR = pw.r.info.dR, over = 0; if (gap) for (let i = 0; i < 6; i++) { over = 0; for (const u of [0, -.06, -.13]) { pw.m = { n: mv.n, strike: mv, t: mv.tc + u, rate: 1, mir: !!mv.mir, loop: 0, T: 9, to: 9 }; pw.palm = u === 0 ? palmFx(pw, z, pt, dir, 1) : null; pw.solve(-1); if (u === 0) dR = pw.r.info.dR; over = Math.max(over, gap(pw)); } if (over < .012) break; const bk = Math.min(over + .004, Math.max(0, (.962 - dR) * .60), .14); if (bk < .006) break; ex -= bk; A = align(pw, mv, pt, dir, ex); pw.O = A.O; }
  if (gap) { pw.m = { n: mv.n, strike: mv, t: mv.tc, rate: 1, mir: !!mv.mir, loop: 0, T: 9, to: 9 }; pw.palm = palmFx(pw, z, pt, dir, 1); pw.solve(-1); const h = pw.palmAt('R'); A.miss = Math.hypot(h[0] - pt[0], h[1] - pt[1], h[2] - pt[2]); }
  A.reach = dR; A.over = over; back_(pw, sv); return A; }
/** 掌心貼上去時手該怎麼擺 */
export const POSE = {
  chest: d => ({ n: [d[0], -.10, d[2]], f: [d[2] * -.12, 1, d[0] * .12], e: 'low' }), belly: d => ({ n: [d[0], .05, d[2]], f: [d[0] * .2, .9, d[2] * .2], e: 'low' }), chin: d => ({ n: [d[0] * .45, .85, d[2] * .45], f: [d[0], -.15, d[2]], e: 'low' }), face: d => ({ n: [d[0], .0, d[2]], f: [-d[2] * .25, 1, d[0] * .25], e: 'side' }), ribL: d => ({ n: [d[0], 0, d[2]], f: [d[2] * .3, .95, -d[0] * .3], e: 'low' }), ribR: d => ({ n: [d[0], 0, d[2]], f: [-d[2] * .3, .95, d[0] * .3], e: 'low' }), sholL: d => ({ n: [d[0] * .35, -1, d[2] * .35], f: [d[0], .1, d[2]], e: 'side' }), back: d => ({ n: [d[0], -.1, d[2]], f: [0, 1, 0], e: 'low' }), head: d => ({ n: [d[0] * .2, -1, d[2] * .2], f: [d[0], 0, d[2]], e: 'side' }) };
export function palmFx(pw, z, c, dir, w, hand = 'R') { const d = fwd(dir), P = (POSE[z] || POSE.chest)(d), r = rgt(pw.bodyYaw()), s = hand === 'R' ? -1 : 1; return { [hand]: { w, c, n: norm(P.n), f: norm(P.f), e: P.e === 'low' ? [r[0] * s * .42, -1, r[2] * s * .42] : [r[0] * s * .9, -.35, r[2] * s * .9] } }; }
