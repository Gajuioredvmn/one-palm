// 走路：搖桿推哪就往哪走，人馬上轉過去；鏡頭不跟著人甩。起步、急轉、煞住時身體會帶一點傾
import { G, E, push } from './core.js'; import { D, clamp, lerp } from './m.js'; import { angD, fwd } from './pawn.js';
/** 回傳現在有沒有在走。o：on 可不可以推、run 跑速、w 走速 [慢,快]、lim(q) 限制範圍、rest 停下來時的參數 */
export function drive(p, d, o = {}) {
  if (d <= 0) return !p.m; const j = G.joy, l = o.on === false ? 0 : Math.hypot(j[0], j[1]), V = p.vel ||= [0, 0], ln = p.ln ||= [0, 0], go = l > .12;
  // 前面走不過去：停下來站著，不要對著空氣踏步；換個方向推就繼續走
  if (p.bk) { const c = G.cy - Math.atan2(j[0], j[1]) / D; if (go && Math.abs(angD(p.bk.y, c)) < 24 && p.m) { V[0] = V[1] = 0; return false; } p.bk = null; }
  if (p.m) { if (!go) { V[0] = V[1] = 0; ln[0] = ln[1] = 0; return false; } const idle = p.idling; p.go(.4, idle ? .2 : .16); V[0] = V[1] = 0; p.ph = .5 + (p.ph % 1) * .02; }
  let y = p.yaw, tx = 0, tz = 0; if (go) { y = G.cy - Math.atan2(j[0], j[1]) / D; const s = l > .6 ? (o.run || 3.8) : lerp(...(o.w || [.9, 1.55]), (l - .12) / .48), f = fwd(y); tx = f[0] * s; tz = f[2] * s; }
  const dx = tx - V[0], dz = tz - V[1], m = Math.hypot(dx, dz), a = (go ? 19 : 15) * d, k = m > a ? a / m : 1; V[0] += dx * k; V[1] += dz * k; const v = Math.hypot(V[0], V[1]);
  if (go) p.yaw += angD(p.yaw, y) * (1 - Math.exp(-d * 15));
  // 傾：往加速的方向帶（身體座標）
  { const f = fwd(p.yaw), ax = clamp(m * k / d / 19) * (m > 1e-4 ? 1 / m : 0), fx = (dx * f[0] + dz * f[2]) * ax, sx = (dx * f[2] - dz * f[0]) * ax, w = 1 - Math.exp(-d * 9); ln[0] += (fx * 7 - ln[0]) * w; ln[1] += (sx * 9 - ln[1]) * w; }
  const q0 = p.p; let q = [q0[0] + V[0] * d, 0, q0[2] + V[1] * d]; if (o.lim) q = o.lim(q); p.p = push(q, .35, p); const r = Math.hypot(p.p[0] - q0[0], p.p[2] - q0[2]) / d; if (r < v * .8 && v > .1) { const s = Math.max(r, .25) / v; V[0] *= lerp(1, s, .3); V[1] *= lerp(1, s, .3); }
  /* 劇情把人擋住是在這之後才做的，所以也看上一格到現在真的走了多少 */ const pq = p.pq0, r2 = pq ? Math.hypot(q0[0] - pq[0], q0[2] - pq[2]) / d : 9; p.pq0 = [q0[0], 0, q0[2]];
  p.bt = go && v > .25 && Math.min(r, r2) < .16 ? (p.bt || 0) + d : 0; if (p.bt > .45) { p.bt = 0; V[0] = V[1] = 0; ln[0] = ln[1] = 0; p.bk = { y }; p.rest(0, { k: .36, step: p.ph % 1 < .5 ? 'R' : 'L', ...(o.rest ? o.rest() : {}) }); return false; }
  p.v = p.vT = Math.max(.35, Math.min(v, r + .6)); if (!go && v < 1.0) { V[0] = V[1] = 0; p.rest(0, { k: .36, step: p.ph % 1 < .5 ? 'R' : 'L', ...(o.rest ? o.rest() : {}) }); return false; } return true; }
