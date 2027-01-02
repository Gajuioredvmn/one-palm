// 打擊感：出掌的快慢、打進去的那一下、餘震、時間的鬆緊。數值都集中在這裡，要調手感改這一支就好。
import { ss, lerp, mul } from './m.js';
import { G, E, run, slow, chips, kick } from './core.js';

// 真正全停多久（秒），依輕、中、重。再長就像按了暫停，不像打到東西。
const STOP = [0, .045, .070, .095];
// 打在哪裡，身體怎麼折（度）。bend＝三節脊椎前後彎，hd＝頭的轉、俯仰、側倒
const BEND = { belly: [16, 12, 9], chest: [-12, -5, 15], back: [13, -5, -10], face: [-7, -4, 0], chin: [-9, -6, -3] };
const HEAD = { face: [40, -6, 17], chin: [0, -42, 0], back: [0, -20, 0] };
export const flex = z => ({ bend: BEND[z] || [0, 0, 0], hd: HEAD[z] || (z.startsWith('shol') ? [0, 16, -19] : [0, 21, 0]) });

/** 掌還貼著的時候：打頭的話頭不能先甩掉，不然掌會懸空。甩頭留到離手那一下 */
export const held = (z, f) => z === 'face' ? { bend: [0, 0, 0], hd: [24, 0, 10] } : z === 'chin' ? { bend: [0, 0, 0], hd: [0, -28, 0] } : z === 'chest' ? { bend: [-7, -2, 12], hd: f.hd } : z === 'belly' ? { bend: [9, 7, 5], hd: [0, 4, 0] } : f;

/** 出掌的快慢：先沉住，再一口氣放出去；打完俐落收回。sw＝要不要多沉一下 */
export function swing(mv, sw) {
  const t0 = mv.t0 || 0, wu = mv.tc - t0;
  return s => {
    if (s > mv.tc) return lerp(1, 1.4, ss(.24, .50, s - mv.tc));
    const x = (s - t0) / wu;
    return x < .52 ? 1.08 : x < .70 ? (sw ? .40 : .85) : lerp(1.05, 1.95, ss(.70, .84, x));
  };
}
/** 被打飛、打退：頭一下最猛，後面才是慣性 */
export const burst = t0 => s => lerp(1.55, 1, ss(t0 + .08, t0 + .26, s));

/** 掌貼在身上那一段。el＝打到之後過了多久，T＝這一段多長
 *  k：陷進去多深；go：停格過了沒有；push：停格之後繼續往前送的進度 */
export function press(el, T, lv) {
  const stop = STOP[lv], hit = 1 - Math.exp(-el / .020), push = ss(stop, Math.max(T, stop + .05), el);
  return { k: hit * (1 + .20 * Math.exp(-el * 11) * Math.cos(el * 44)) + .30 * push, go: el >= stop, push };
}
/** 鬆開之後身體的餘震：甩過頭、彈回來、再停 */
export function* ring_(t, f, k0 = 1, T = .34) {
  let last; const A = t.fxA || {}, b0 = A.bend || [0, 0, 0], h0 = A.hd || [0, 0, 0];
  for (let a = 0; a < T; a += E.d) {
    if (last && t.fxA !== last) return;   // 別的動作接手了
    const q = k0 * Math.exp(-a * 9) * Math.cos(a * 24) * (1 - ss(T * .7, T, a));
    const u = ss(0, .05, a + E.d), mx = (x, y) => x.map((v, i) => lerp(v, y[i] * q, u));   // 從貼著的姿勢甩出去
    last = t.fxA = { bend: mx(b0, f.bend), hd: mx(h0, f.hd) };
    yield;
  }
  if (t.fxA === last) t.fxA = null;
}
/** 時間的鬆緊：先全速彈出去，在半空中慢下來看清楚，再放開。*/
export function ramp(lv, last) {
  const mid = last ? .26 : lv === 3 ? .36 : .62;
  slow(1, 90);
  if (lv > 1) run((function* () {
    yield { r: lv === 3 ? .13 : .10 }; if (G.tsT !== 1) return;     // 別人已經改了時間，就不要再插手
    slow(mid, 34);
    yield { r: last ? .75 : lv === 3 ? .34 : .16 };
    if (G.tsT === mid) slow(1, last ? 4 : 9);
  })());
}
/** 汗珠從頭臉甩出去 */
export const sweat = (t, d, n) => { const h = t.bone('head'); chips([h[0], h[1] + .06, h[2]], n, [d[0] * 2.2, .2, d[2] * 2.2], [[.62, .58, .52], [.44, .41, .37]], .30); };
/** 敵人、伙伴打中人：一樣短停、身體折一下、餘震。呼叫的人接著播受擊動作 */
export function* bite(p, t, zone, d, pow = 1) {
  const f = flex(zone), T = .065 + .025 * pow;
  kick(d, .035 + .020 * pow);
  p.rate = t.rate = 0;
  for (let el = 0; el < T; el += E.rd) { const k = press(el, T, 1).k * (.7 + .2 * pow); t.fxA = { bend: mul(f.bend, k), hd: mul(f.hd, k) }; yield { r: 0 }; }
  p.rate = t.rate = 1; if (pow > 1) sweat(t, d, 5);
  run(ring_(t, f, .8 + .15 * pow));
}
