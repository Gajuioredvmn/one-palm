// 真人動作：每段 54 個數字一格（骨盆 6、脊椎 3、頭 3、鎖骨 4、左右手各 12、左右腳各 7），線性取樣後當成「單一鍵」的軌道
import { get } from './net.js'; import { clamp, lerp, ss } from './m.js';
const KS = [['root', 6], ['spine', 3], ['head', 3], ['clav', 4], ['hL', 12], ['hR', 12], ['ftL', 7], ['ftR', 7]], NC = 54, LEG = .9037, ARM = .5290 + .0; export const CL = {};
export async function loadClips(base) { const j = await get(base + 'mo.json'); for (const k in j) { const c = j[k], b = atob(c.d), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); const q = new Uint16Array(u.buffer), a = new Float32Array(q.length); for (let i = 0; i < q.length; i++) a[i] = c.lo[i % NC] + q[i] * c.st[i % NC]; CL[k] = { ...c, k, a, n: q.length / NC, d: null }; } return CL; }
const F0 = { rel: [.26, .28, .32, .38, .42, .10], fist: [.90, .93, .97, .98, .98, 0], half: [.4, .55, .62, .66, .70, .05], open: [.2, .10, .10, .12, .16, .2], grip: [.62, .76, .86, .92, .95, 0] };
export function sample(c, t, o) { const T = c.n - (c.loop ? 0 : 1); let x = t * c.fps; if (c.loop) x = ((x % T) + T) % T; else x = clamp(x, 0, T - .0001); const i = Math.floor(x), u = x - i, j = c.loop ? (i + 1) % c.n : i + 1, a = c.a; for (let k = 0; k < NC; k++) o[k] = a[i * NC + k] + (a[j * NC + k] - a[i * NC + k]) * u; return o; }
const YB = new Float32Array(NC), YD = new Float32Array(NC), B1 = new Float32Array(NC), B2 = new Float32Array(NC);
/** 數字 → 軌道。kl 腿長比例、str 步幅、x：{wide 手往外多少, fL, fR 手指} */
export function tracks(b, kl = 1, str = 1, x = {}) {
  if (x.mir) b = mirr(b); if (x.dn > .001) { const o = YD; o.set(b); o[1] = Math.max(.42, o[1] - x.dn); b = o; } if (x.yk !== undefined && x.yk !== 1) { const o = YB; o.set(b); const y0 = .93, up = Math.max(0, o[1] - y0), c = up * (1 - x.yk); o[1] -= c; o[41] = Math.max(0, o[41] - c); o[48] = Math.max(0, o[48] - c); b = o; } 
  const T = {}; let o = 0; for (const [k, n] of KS) { const v = new Array(k[0] === 'h' && k.length === 2 ? 13 : n); for (let i = 0; i < n; i++) v[i] = b[o + i]; o += n; if (k === 'hL' || k === 'hR') { v[12] = 0; const s = k === 'hL' ? 1 : -1; if (x.wide) v[0] += s * x.wide * clamp((-v[1] - .15) / .2); if (kl !== 1) { v[0] *= kl; v[1] *= kl; v[2] *= kl; } } if (k === 'root') { v[0] *= kl; v[1] = v[1] * kl + (x.ry || 0); v[2] *= kl * str; } if (k[0] === 'f') { v[0] *= kl; v[1] *= kl * lerp(1, str, .7); v[2] *= kl * str; } T[k] = [{ t: 0, v }]; }
  T.fL = [{ t: 0, v: [...(Array.isArray(x.fL) ? x.fL : F0[x.fL || 'rel'])] }]; T.fR = [{ t: 0, v: [...(Array.isArray(x.fR) ? x.fR : F0[x.fR || 'rel'])] }]; return T; }
export const legK = r => r.kl ??= (r.jp[r.ix.thighL][1] - r.jp[r.ix.footL][1]) / LEG;
/** 播一段：t 秒 */
// 骨盆高度的差：每個人髖部的長相不一樣
const REF = .9833; export const ryOf = r => r.ry_ ??= r.jp[0][1] - legK(r) * (r.ref ?? REF);
// 站著的時候兩腳打開到跟胯一樣寬（原本動作捕捉的人兩腳併著，看起來像兩根竹竿）
const SW = { b_idle: [.026, .062] };
export const clipT = (r, name, t, x) => { const T = tracks(sample(CL[name], t, B1), legK(r), 1, { ry: ryOf(r), ...x }), w = SW[name]; if (w) { const m = x && x.mir; T.ftL[0].v[0] += w[m ? 1 : 0]; T.ftR[0].v[0] -= w[m ? 0 : 1]; } return T; };
export const dur = n => (CL[n].n - (CL[n].loop ? 0 : 1)) / CL[n].fps;
// 左右對調
const MB = new Float32Array(NC); export function mirr(b) { const o = MB, N = (d, s, l) => { for (const i of l) o[d + i] = -b[s + i]; }; o.set(b); N(0, 0, [0, 3, 5]); N(6, 6, [0, 2]); N(9, 9, [0, 2]); o[12] = b[14]; o[13] = b[15]; o[14] = b[12]; o[15] = b[13]; for (const [d, s] of [[16, 28], [28, 16]]) for (let i = 0; i < 12; i++) o[d + i] = i % 3 ? b[s + i] : -b[s + i]; for (const [d, s] of [[40, 47], [47, 40]]) for (let i = 0; i < 7; i++) o[d + i] = (i === 0 || i === 3 || i === 6) ? -b[s + i] : b[s + i]; return o; }
const RB = new Float32Array(NC); export const rootAt = (r, name, t, mir) => { const b = sample(CL[name], t, RB), k = legK(r), s = mir ? -1 : 1; return [s * b[0] * k, b[1] * k + ryOf(r), b[2] * k, s * b[3]]; };
// 走跑：依速度挑步態、對齊步伐混合；ph 0＝左腳著地
// 三檔：走 → 跑 → 衝（set.fast，平常跑步步子收著，衝出去才拉大步）。回傳 [前一檔, 後一檔, 比例]
const gear = (set, v) => { const a = set.a ?? 1.9, b = set.b ?? 2.5, m = clamp((v - a) / (b - a)); if (m < 1 || !set.fast) return [set.walk, set.run, m]; const u = clamp((v - 4.3) / .9); return [set.run, set.fast, u]; }, isR = n => n[0] === 'r', strd = (n, q) => clamp(Math.pow(q, isR(n) ? .60 : .45), .62, 1.32);
export function loco(r, set, ph, v, x = {}) {
  const kl = legK(r), [A, Z, m] = gear(set, v), one = (n, o) => { const c = CL[n]; sample(c, ph * c.n / c.fps, o); return strd(n, v / (c.v * kl)); };
  let s = 1; if (m <= 0) s = one(A, B1); else if (m >= 1) s = one(Z, B1); else { const s1 = one(A, B1), s2 = one(Z, B2), e = m * m * (3 - 2 * m); for (let i = 0; i < NC; i++) B1[i] = lerp(B1[i], B2[i], e); s = lerp(s1, s2, e); }
  const T = tracks(B1, kl, s, { ry: ryOf(r), ...x });
  // 第二段混合的起點仍是跑步，不能突然套用走路步寬。
  const w = A === set.walk ? lerp(.034, .020, m) : .020;
  if (set.walk === 'w_boy') {
    // 阿掌的原步態會抬下巴，跑步又偏向一邊看。保留步伐裡的轉肩，目光收回前方。
    const walk = 1 - ss(set.a ?? 1.9, set.b ?? 2.7, v), run = (1 - walk) * (1 - ss(4.3, 5.2, v));
    // 後腳跟先提，前腳掌繼續承重。騰出的腳再越過支撐腳。
    for (const side of ['ftL', 'ftR']) {
      const foot = T[side][0].v, u = side === 'ftL' ? ph : (ph + .5) % 1;
      foot[4] += 19 * walk * ss(.2, .47, u) * (1 - ss(.47, .6, u));
      foot[1] += .029 * kl * walk * ss(.61, .78, u) * (1 - ss(.82, .98, u));
    }
    const h = T.head[0].v, sp = T.spine[0].v;
    sp[1] += 1.6 * walk;
    h[0] += walk - 5 * run;
    h[1] += 5.8 * walk;
    h[2] -= 1.2 * walk;
    // 慢走的手肘收在身側，不隨胸口抬高。保留原本手指及手腕的旋轉。
    for (const side of ['hL', 'hR']) {
      const hand = T[side][0].v, a = side === 'hL' ? .04 : .02;
      hand[1] -= (hand[1] + .45 * kl) * .34 * walk;
      hand[2] -= (hand[2] - a * kl) * .29 * walk;
    }
  }
  T.ftL[0].v[0] += w; T.ftR[0].v[0] -= w;
  return T;
}
/** 每秒走幾個週期：踩地的腳跟地面同速 */
export function cadence(r, set, v) { const kl = legK(r), [A, Z, m] = gear(set, v), one = n => { const c = CL[n], q = v / (c.v * kl); return q / strd(n, q) * c.fps / c.n; }, e = m * m * (3 - 2 * m); return m <= 0 ? one(A) : m >= 1 ? one(Z) : lerp(one(A), one(Z), e); }
