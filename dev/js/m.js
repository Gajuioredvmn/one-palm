// 向量、四元數小工具（四元數順序 x,y,z,w）
export const D = Math.PI / 180, clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x, lerp = (a, b, t) => a + (b - a) * t, ss = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], mul = (a, s) => [a[0] * s, a[1] * s, a[2] * s], mad = (a, b, s) => [a[0] + b[0] * s, a[1] + b[1] * s, a[2] + b[2] * s];
export const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], len = a => Math.hypot(a[0], a[1], a[2]), norm = a => { const l = len(a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }, mix3 = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
export const qm = (a, b) => [a[3] * b[0] + a[0] * b[3] + a[1] * b[2] - a[2] * b[1], a[3] * b[1] - a[0] * b[2] + a[1] * b[3] + a[2] * b[0], a[3] * b[2] + a[0] * b[1] - a[1] * b[0] + a[2] * b[3], a[3] * b[3] - a[0] * b[0] - a[1] * b[1] - a[2] * b[2]];
export const qc = a => [-a[0], -a[1], -a[2], a[3]], qa = (x, r) => { const s = Math.sin(r / 2); return [x[0] * s, x[1] * s, x[2] * s, Math.cos(r / 2)]; }, qn = a => { const l = Math.hypot(a[0], a[1], a[2], a[3]) || 1; return [a[0] / l, a[1] / l, a[2] / l, a[3] / l]; };
export const qr = (q, v) => { const [x, y, z, w] = q, tx = 2 * (y * v[2] - z * v[1]), ty = 2 * (z * v[0] - x * v[2]), tz = 2 * (x * v[1] - y * v[0]); return [v[0] + w * tx + y * tz - z * ty, v[1] + w * ty + z * tx - x * tz, v[2] + w * tz + x * ty - y * tx]; };
export const qs = (a, b, t) => { let d = a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3], s = 1; if (d < 0) { d = -d; s = -1; } if (d > .9995) return qn([0, 1, 2, 3].map(i => a[i] + (b[i] * s - a[i]) * t)); const o = Math.acos(d), k = Math.sin(o), u = Math.sin((1 - t) * o) / k, v = Math.sin(t * o) / k * s; return [0, 1, 2, 3].map(i => a[i] * u + b[i] * v); };
export const ypr = (y, p, r) => qm(qa([0, 1, 0], y * D), qm(qa([1, 0, 0], p * D), qa([0, 0, 1], r * D)));   // 偏航、前傾、側傾（度）
export function qmat(x, y, z) {   // 三個軸（欄）→ 四元數
  const m00 = x[0], m11 = y[1], m22 = z[2], t = m00 + m11 + m22; let q;
  if (t > 0) { const s = Math.sqrt(t + 1) * 2; q = [(y[2] - z[1]) / s, (z[0] - x[2]) / s, (x[1] - y[0]) / s, s / 4]; }
  else if (m00 > m11 && m00 > m22) { const s = Math.sqrt(1 + m00 - m11 - m22) * 2; q = [s / 4, (y[0] + x[1]) / s, (z[0] + x[2]) / s, (y[2] - z[1]) / s]; }
  else if (m11 > m22) { const s = Math.sqrt(1 + m11 - m00 - m22) * 2; q = [(y[0] + x[1]) / s, s / 4, (z[1] + y[2]) / s, (z[0] - x[2]) / s]; }
  else { const s = Math.sqrt(1 + m22 - m00 - m11) * 2; q = [(z[0] + x[2]) / s, (z[1] + y[2]) / s, s / 4, (x[1] - y[0]) / s]; }
  return qn(q);
}
// 兩個方向（主軸、輔助方向）決定的座標系
export const frame = (d, p) => { const z = norm(d), x = norm(cross(p, z)), y = cross(z, x); return qmat(x, y, z); };
export const f2f = (d0, p0, d1, p1) => qm(frame(d1, p1), qc(frame(d0, p0)));   // 把 (d0,p0) 轉到 (d1,p1)
export const twistOf = (q, ax) => { const d = q[0] * ax[0] + q[1] * ax[1] + q[2] * ax[2]; let a = 2 * Math.atan2(d, q[3]); if (a > Math.PI) a -= 2 * Math.PI; if (a < -Math.PI) a += 2 * Math.PI; return a; };
export const rnd = s => { let a = s >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
// 不會過衝的平滑曲線：四個鍵值、時間
export function pch(t0, a, t1, b, t2, c, t3, d, t) {
  const h = t2 - t1; if (h < 1e-6) return c; const s = (c - b) / h, s0 = t1 > t0 ? (b - a) / (t1 - t0) : 0, s2 = t3 > t2 ? (d - c) / (t3 - t2) : 0, tan = (p, q, hp, hq) => p * q <= 0 ? 0 : (hp + hq) * 3 / ((2 * hq + hp) / p + (hq + 2 * hp) / q);
  const m1 = t1 > t0 ? tan(s0, s, t1 - t0, h) : 0, m2 = t3 > t2 ? tan(s, s2, h, t3 - t2) : 0, u = (t - t1) / h, u2 = u * u, u3 = u2 * u; return (2 * u3 - 3 * u2 + 1) * b + (u3 - 2 * u2 + u) * h * m1 + (-2 * u3 + 3 * u2) * c + (u3 - u2) * h * m2;
}
