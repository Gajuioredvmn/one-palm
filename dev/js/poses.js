// 村民、老人、老賴的手：不用動作資料裡硬套過來的手，照真人站著、說話、做事的樣子擺。
// 身體和腿還是真人的動作（重心會換、會呼吸），手肘順著往下垂，手腕跟前臂同一條線
import { D, clamp, lerp, ss, add, sub, mul, dot, cross, len, norm, mix3, qr, qc } from './m.js'; import { groundH, W as WLD, E as ENG } from './core.js';
const S_ = Math.sin, sm = k => k * k * (3 - 2 * k);
/** 一隻手：q＝[往外, 往上, 往前（以肩膀為準、手臂長度為 1）, 手心朝哪 ×3, 手肘朝哪 ×3, 手腕往手心彎幾度, 往小指側偏幾度]；q.abs＝以胸口為準的公尺；q.w＝世界座標 */
export function arm(p, s, q) {
  const r = p.r, sc = p.s, ix = r.ix, jp = r.jp, sg = s === 'L' ? 1 : -1, a = r.h[s].a, b = r.h[s].b, L = a + b, S = sub(jp[ix['uarm' + s]], jp[ix.spine3]), i3 = ix.spine3, vw = v => q.w ? qr(qc(r.Q[i3]), v) : [sg * v[0], v[1], v[2]];
  let W = q.w ? qr(qc(r.Q[i3]), sub(q.w, r.P[i3])) : q.abs ? [sg * q[0] * sc, q[1] * sc, q[2] * sc] : [S[0] + sg * q[0] * L, S[1] + q[1] * L, S[2] + q[2] * L];
  let d = sub(W, S), l = len(d); if (l > L * .992) { d = mul(d, L * .992 / l); l = L * .992; W = add(S, d); } const u = mul(d, 1 / l), x = (a * a - b * b + l * l) / (2 * l), y = Math.sqrt(Math.max(0, a * a - x * x)), e = vw([q[6], q[7], q[8]]), ep = norm(sub(e, mul(u, dot(e, u)))), El = add(S, add(mul(u, x), mul(ep, y))), fo = norm(sub(W, El));
  let n = vw([q[3], q[4], q[5]]); n = norm(sub(n, mul(fo, dot(n, fo)))); const fl = (q[9] || 0) * D, dv = (q[10] || 0) * D * sg; let f = add(mul(fo, Math.cos(fl)), mul(n, S_(fl))); const n2 = sub(mul(n, Math.cos(fl)), mul(fo, S_(fl))); if (dv) { const c = cross(n2, f); f = add(mul(f, Math.cos(dv)), mul(c, S_(dv))); }
  return [...W, ...norm(f), ...norm(n2), ...ep, 0]; }
const ab = q => { q.abs = 1; return q; }, at = (w, q) => { const o = [0, 0, 0, ...q]; o.w = w; return o; }, br = (q, t, a = 1) => { const o = q.slice(); o.abs = q.abs; const k = q.abs ? .45 : 1; o[1] += S_(t * 1.35) * .006 * a * k; o[2] += S_(t * .77 + 1) * .008 * a * k; return o; }, mx = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
export const REL = [.22, .26, .32, .38, .44, .02], OPN = [.12, .10, .12, .16, .22, .06], HLD = [.55, .72, .80, .86, .90, 0];
export const P_ = window.POSE_ = {
  HANG: [.17, -.95, .10, -1, 0, .10, .35, 0, -1, 7, 0],                     // 自然垂著，手心朝大腿
BACKR: ab([.085, -.290, -.135, 0, 0, 1, 1, -.3, -.45, 8, 0]), BACKL: ab([.075, -.335, -.115, 0, 0, 1, 1, -.3, -.45, 8, 0]),   // 負手
  SIDE: [.36, -.84, -.06, -1, 0, .1, .5, 0, -1, 0, 0],                      // 從背後繞到前面，中間經過身體旁邊
  FR: ab([.030, -.315, .205, 0, -.1, -1, .75, -.7, -.15, 4, 0]), FL: ab([.022, -.335, .175, 0, -.1, -1, .75, -.7, -.15, 4, 0]),   // 兩手交疊在肚子前面
  UP: [.10, -.42, .60, -.25, .85, -.45, .35, -1, -.2, -8, 0], UPO: [.34, -.46, .52, -.35, .85, .1, .35, -1, -.2, -8, 0],   // 說話時抬起來的手：手心朝上，手肘往下垂
PRR: ab([.088, -.150, .235, -.6, .25, -1, .7, -1, -.2, 10, 0]), PRL: ab([.080, -.165, .262, -.8, .1, -1, .7, -1, -.2, 14, 0]),   // 兩手握在胸前求人
  BD: ab([.060, -.030, .215, -.2, 0, -1, .55, -1, .1, 18, 0]),              // 摸鬍子
  HIP: [.30, -.60, -.02, -.3, 0, -1, 1, -.05, -.55, 30, 0],                 // 叉腰
};
const bk = (q, t, p) => { const o = br(q, t); o.abs = 1; o[2] -= p.C.key === 'master' ? .055 : 0; return o; };
const beat = (t, ph, f = 1.15) => { const a = (t * f + ph) % 1; return a < .35 ? S_(a / .35 * Math.PI) : 0; };
const hand = (t, ph) => { const q = mx(P_.UP, P_.UPO, .5 + .5 * S_(t * .9 + ph * 7)), b = beat(t, ph) * .09; q[1] -= b; q[2] += b * .5; return q; };
const fing = (a, b, k) => a.map((v, i) => lerp(v, b[i], k)), wob = (t, a) => [S_(t * 2.1) * a, S_(t * 1.3 + 2) * a];
/** 每一種：(t 秒, w 正在說話 0~1, p 人) → { R, L：一種擺法，或一串 [擺法…] 加 k 走到第幾個, fR, fL, lean 往前傾幾度, hy hp 頭 } */
export const ARM = window.ARM_ = {
  hang: t => ({ R: [br(P_.HANG, t)], L: [br(P_.HANG, t + 2)], fR: REL, fL: REL }),
  talk1: (t, w) => ({ R: [br(P_.HANG, t), hand(t, 0)], kR: w, L: [br(P_.HANG, t + 2)], fR: fing(REL, OPN, w), fL: REL }),
  talk2: (t, w) => ({ R: [br(P_.HANG, t), hand(t, 0)], kR: w, L: [br(P_.HANG, t + 2), hand(t, .42)], kL: w * .9, fR: fing(REL, OPN, w), fL: fing(REL, OPN, w) }),
  back: (t, w, p) => ({ R: [bk(P_.BACKR, t, p), P_.SIDE, hand(t, 0)], kR: w * 2, L: [bk(P_.BACKL, t, p)], fR: fing([.5, .55, .6, .62, .64, 0], OPN, w), fL: REL, lean: 3 }),
  front: (t, w) => ({ R: [br(P_.FR, t), hand(t, 0)], kR: w, L: [br(P_.FL, t)], fR: fing(REL, OPN, w), fL: REL, lean: 2 }),
plead: t => { const b = Math.max(0, S_(t * 5.2)) * .014 * (.5 + .5 * S_(t * .8)), f = q => { const o = br(q, t); o[1] -= b; return [o]; }; return { R: f(P_.PRR), L: f(P_.PRL), fR: [.5, .55, .6, .65, .7, 0], fL: [.35, .42, .5, .55, .6, 0], lean: 9 }; },
  beard: (t, w, p) => { const q = t % 5.2, u = q < 2.6 ? sm(q / 2.6) : q < 3.2 ? 1 : 1 - sm((q - 3.2) / 2.0), o = P_.BD.slice(); o.abs = 1; o[1] -= u * .115; o[2] += u * .012 + (q > 2.6 ? S_((q - 2.6) / 2.6 * Math.PI) * .03 : 0); return { R: [o], L: [bk(P_.BACKL, t, p)], fR: [.30, .42, .46, .50, .56, 0], fL: REL, lean: 2 }; },
};
// 坐在地上：屁股著地、膝蓋立起來、背弓著一點
const SITH = window.SITH_ = { kid: .13, master: .13, boy: .106, lai: .102 };
const sitB = (h, z, x, lean, t) => (T, k, p) => { const s = p.s; h = SITH[p.C.key] ?? h; const L = (a, b) => a.map((v, i) => lerp(v, b[i] ?? v, k)); T.root = [{ t: 0, v: L(T.root[0].v, [0, h * s, 0, 0, -16, 0]) }]; T.ftL = [{ t: 0, v: L(T.ftL[0].v, [x * s, 0, z * s, 7, 0, 0, 5]) }]; T.ftR = [{ t: 0, v: L(T.ftR[0].v, [-x * s, 0, (z + .015) * s, -7, 0, 0, -5]) }]; T.spine = [{ t: 0, v: L(T.spine[0].v, [0, lean + S_(t * 1.35) * .8, 0]) }]; const h_ = T.head[0].v; T.head = [{ t: 0, v: L(h_, [h_[0], h_[1] * .5 - 6, h_[2]]) }]; };
// ---- 手要真的碰到東西的：o 是世界座標（story.js 的 SPOT 填） ----
Object.assign(ARM, {
  /** 擦櫃台：右手壓著抹布畫圈，左手扶著檯邊 */
  wipe: (t, w, p) => { const o = p.spot; if (!o) return ARM.hang(t); const a = t * 2.3, sh = Math.floor(t / 7) % 2 ? .07 : 0, c = [o.c[0] + S_(a) * .085, o.c[1], o.c[2] + Math.cos(a) * .12 - sh], up = [0, -1, 0]; const R = at([c[0] - .075, c[1] + .052, c[2]], [...up, -.8, -.7, .45, -12, 0]), L = at([o.l[0], o.l[1] + .045, o.l[2]], [...up, -.8, -.7, -.5, -14, 0]); o.rag?.(c, a); return { R: [R], L: [L], fR: [.10, .10, .12, .14, .16, .03], fL: [.14, .16, .18, .22, .26, .04], lean: 15, hx: 1 }; },
  /** 理衣服：左手捏著布邊，右手順著布往下抹平 */
  line: (t, w, p) => { const o = p.spot; if (!o) return ARM.hang(t); const q = t % 3.4, u = q < 1.7 ? sm(q / 1.7) : 1 - sm((q - 1.7) / 1.7), off = q < 1.7 ? 0 : S_((q - 1.7) / 1.7 * Math.PI) * .10, n = [0, -.1, -1]; const R = at([o.c[0] + lerp(.10, .02, u), o.c[1] + lerp(1.36, 1.06, u), o.c[2] + .075 + off], [...n, .5, -1, .35, -34, 0]), L = at([o.c[0] - .30 + .006 * S_(t * 1.7), o.c[1] + 1.27, o.c[2] + .05], [...n, -.5, -1, .35, -20, 0]); return { R: [R], L: [L], fR: OPN, fL: [.6, .62, .5, .5, .55, 0], lean: 2 }; },
  /** 拉井繩：兩隻手輪流往下拉 */
  rope: (t, w, p) => { const o = p.spot; if (!o) return ARM.hang(t); const P = 1.5, hd = ph => { const q = ((t / P + ph) % 1), dn = q < .56 ? q / .56 : 1 - (q - .56) / .44, k = lerp(.70, .96, sm(dn)), lift = q < .56 ? 0 : S_((q - .56) / .44 * Math.PI) * .045, c = mix3(o.a, o.b, k); return { c: [c[0], c[1] + lift, c[2] + lift * .5], q }; }, A = hd(0), B = hd(.5), mk = (c, s) => at([c[0] + s * .015, c[1] + .015, c[2] + .085], [s * -1, -.2, 0, s * .45, -1, .45, 0, 0]); p.pull = S_((t / P) * 4 * Math.PI) * .5 + .5; const op = q => fing(HLD, [.35, .40, .42, .44, .48, .1], q > .58 && q < .92 ? 1 : 0); return { R: [mk(A.c, 1)], L: [mk(B.c, -1)], fR: op(A.q), fL: op(B.q), lean: 7 + 5 * p.pull }; },
  /** 坐在地上，膝蓋立著，兩隻前臂搭在膝蓋上 */
  sitk: (t, w, p) => { const y = p.bodyYaw() * D, f = [S_(y), 0, Math.cos(y)], r = [-f[2], 0, f[0]], s = p.s, H = (S, g) => { const k = p.bone('shin' + S); return at([k[0] + f[0] * .13 * s + r[0] * g * .015 * s, k[1] + (p.C.key === 'master' ? .10 : .070) * s + S_(t * 1.35) * .003, k[2] + f[2] * .13 * s + r[2] * g * .015 * s], [-r[0] * g * .3, -1, -r[2] * g * .3, r[0] * g * .8, -.6, r[2] * g * .8, 34, 0]); }; const V = P_.UP; return { R: [H('R', 1), hand(t, 0)], kR: w * .8, L: [H('L', -1)], fR: fing(REL, OPN, w), fL: REL, body: sitB(.13, .47, .115, 26, t) }; },
  /** 抱著膝蓋坐 */
  hug: (t, w, p) => { const y = p.bodyYaw() * D, f = [S_(y), 0, Math.cos(y)], r = [-f[2], 0, f[0]], s = p.s, m = S => { const a = p.bone('shin' + S), b = p.bone('foot' + S); return mix3(a, b, .14); }, a = m('R'), b = m('L'), c = mix3(a, b, .5), at_ = (g, u, dy) => at([c[0] + f[0] * u * s + r[0] * g * s, c[1] + dy * s, c[2] + f[2] * u * s + r[2] * g * s], [-f[0], -.15, -f[2], r[0] * Math.sign(g) * 1, -.35, r[2] * Math.sign(g) * 1, 20, 0]); return { R: [at_(.070, .060, .030)], L: [at_(-.066, .085, -.010)], fR: [.3, .45, .5, .55, .6, 0], fL: [.3, .45, .5, .55, .6, 0], body: sitB(.13, .345, .070, 40, t) }; },
  /** 蹲著把布條綁在袋子上：p.rc＝{c 結的位置, y 人朝哪, u 0 還沒碰到…1 拉緊} */
  tie: (t, w, p) => { const o = p.rc; if (!o) return ARM.hang(t); const y = o.y * D, f = [S_(y), 0, Math.cos(y)], r = [-f[2], 0, f[0]], u = o.u, wr = S_(t * 9) * .012 * (1 - sm(clamp(u * 2 - 1))), pl = .030 + .085 * sm(clamp(u * 2 - 1)); const H = (g, q) => at([o.c[0] + r[0] * g * (pl + .030) - f[0] * .060 , o.c[1] + .055 + (g > 0 ? wr : -wr) + .03 * sm(clamp(u * 2 - 1)), o.c[2] + r[2] * g * (pl + .030) - f[2] * .060], [-r[0] * g * .8, -.55, -r[2] * g * .8, r[0] * g * .9 - f[0] * .2, -.35, r[2] * g * .9 - f[2] * .2, 26, 0]); return { R: [H(1)], L: [H(-1)], fR: [.62, .80, .92, .98, 1.0, .25], fL: [.62, .80, .92, .98, 1.0, .25], lean: 0 }; },
  /** 蹲著拔草：右手握住草根，左手按在膝蓋上 */
  pluck: (t, w, p) => { const o = p.rc; if (!o) return ARM.hang(t); const y = o.y * D, f = [S_(y), 0, Math.cos(y)], r = [-f[2], 0, f[0]], s = p.s, u = sm(clamp(o.u)), k = p.bone('shinL'), c = o.c; return { R: [at([c[0] - f[0] * .018 + r[0] * .030 - f[0] * u * .12, c[1] + .080 + u * .22, c[2] - f[2] * .018 + r[2] * .030 - f[2] * u * .12], [-r[0] * .9 + f[0] * .2, -.25, -r[2] * .9 + f[2] * .2, r[0] * .8 - f[0] * .3, -.3, r[2] * .8 - f[2] * .3, 8, 0])], L: [at([k[0] + f[0] * .085, k[1] + .062, k[2] + f[2] * .085], [0, -1, 0, -r[0] * .8 - f[0] * .3, -.2, -r[2] * .8 - f[2] * .3, 26, 0])], fR: [.95, 1.05, 1.1, 1.15, 1.2, .3], fL: [.30, .34, .38, .42, .48, .06], lean: 15 }; },
  /** 吃饅頭：掌心朝上托著，手肘垂在旁邊，送到嘴邊咬一口，放低到胸口慢慢嚼。咬一口就少一塊 */
  eat: (t, w, p) => { const s = p.s, r_ = p.r, i = r_.ix.head, h = r_.P[i], f = qr(r_.Q[i], [0, 0, 1]), u = qr(r_.Q[i], [0, 1, 0]), r = norm([-f[2], 0, f[0]]), T_ = 3.4, q = (t + .1) % T_, c = Math.floor((t + .1) / T_), k = q < .7 ? sm(q / .7) : q < 1.05 ? 1 : q < 1.75 ? 1 - sm((q - 1.05) / .7) : 0; const W_ = p.w; if (W_ && W_.m.userData.bite) { const n = q > .88 ? c + 1 : c, mo = q > .42 && q < .86 ? 'gasp' : q < 2.7 && q >= .86 ? 'chew' : 0; if (mo !== W_.mo) { W_.mo = mo; if (mo && !(p.C.face.tk > 0)) p.C.face.set(mo, mo === 'gasp' ? .55 : 1, 12); } if (W_.bt !== n) { W_.bt = n; W_.m.userData.bite(Math.min(2, n)); if (n > 0 && p.onBite) p.onBite(n); } } if (W_ && W_.p && ENG.d > 0 && (p.stm = (p.stm || 0) - ENG.d) < 0) { p.stm = .13; const R_ = Math.random; ENG.DU.add(W_.p[0] + (R_() - .5) * .03, W_.p[1] + .035, W_.p[2] + (R_() - .5) * .03, (R_() - .5) * .04, .16 + R_() * .08, (R_() - .5) * .04, .020 + R_() * .012, .8 + R_() * .4, .20, { gr: 2.6, dr: .8, w: 2.4, up: .20 }); }
    const m = [0, 1, 2].map(j => h[j] + u[j] * -.018 * s + f[j] * .100 * s), Bn = [0, 1, 2].map(j => lerp(m[j] + f[j] * .125 * s + r[j] * .060 * s - [0, .205, 0][j] * s, m[j] + f[j] * .046 * s, k) + [0, S_(t * 9) * .0015, 0][j]), hq = r_.Q[r_.ix.handR], hf = qr(hq, r_.h.R.f), hn = qr(hq, r_.h.R.n), W = [0, 1, 2].map(j => Bn[j] - hf[j] * .088 * s - hn[j] * .030 * s); return { R: [at(W, [-f[0] * .42 - r[0] * .10, .92, -f[2] * .42 - r[2] * .10, r[0] * lerp(.85, 1.1, k) + f[0] * .22 * k, lerp(-1, -.62, k), r[2] * lerp(.85, 1.1, k) + f[2] * .22 * k, lerp(-14, -34, k), 0])], L: [br(P_.HANG, t + 2)], fR: [.42, .30, .27, .30, .38, .10], fL: REL, lean: 2 + k * 5 }; },
  /** 老賴：右手扶扁擔，左手垂著；講話就比劃 */
  laiL: (t, w) => ({ L: [br(P_.HANG, t), hand(t, .3)], kL: w, fL: fing(REL, OPN, w) }),
  /** 怕：右手抓著扁擔，左手擋在前面，縮著脖子發抖 */
  fear: (t, w, p) => { const sh = S_(t * 47) * .010, b = Math.max(0, S_(t * 1.9)) * .05, L = [.33, -.06 + b * .6 + sh, .50 - b, -.10, -.35, 1, .85, -1, -.05, -14, 0]; return { L: [L], fL: [.20, .26, .24, .28, .34, .22], lean: 13, body: (T, k) => { const v = [...T.root[0].v]; v[1] -= .055 * k; v[0] += S_(t * 51) * .0035 * k; v[5] += S_(t * 43) * .5 * k; T.root = [{ t: 0, v }]; const h = [...T.head[0].v]; h[1] += 7 * k; h[0] += S_(t * 39) * 1.1 * k; T.head = [{ t: 0, v: h }]; } }; },
});
/** 誰:動作 → [擺法, 身體用哪一段]。* 是沒有特別寫的村民 */
export const ACT = window.ACT_ = { '*:b_idle': ['hang', 'b_idle'], '*:n_talk1': ['talk1', 'b_idle'], '*:n_talk2': ['talk2', 'b_idle'], '*:n_talk4': ['back', 'b_idle'], '*:n_beard': ['beard', 'b_idle'], '*:n_plead': ['plead', 'b_idle'], '*:n_wipe': ['wipe', 'b_idle'], '*:n_look': ['line', 'b_idle'], '*:n_draw': ['rope', 'b_idle'], '*:n_squat': ['sitk', 'b_idle'], 'kid:n_squat': ['hug', 'b_idle'], 'boy:n_squat': ['sitk', 'b_idle'], 'lai:n_squat': ['sitk', 'l_guard2'], 'lai:l_guard2': ['laiL', 'l_guard2'], 'lai:l_scared': ['fear', 'l_guard2'] };
const FOLK = new Set(['he', 'chief', 'man', 'woman', 'master', 'kid']);
const EAT = ['eat', 'b_idle'];
export const act = p => { const m = p.m; if (p.rc && m && m.n === 'j_heave' && m.t > .42) return p.rc.a ||= [p.rc.k, 0]; if (m && m.n === 'l_eat' && p.w && p.w.k === 'bun' && !p.tied) return EAT; if (!m || !m.idle || p.ovr || p.tied) return null; const k = p.C.key; return ACT[k + ':' + m.n] || (FOLK.has(k) ? ACT['*:' + m.n] : null); };
export const vmix = (A, B, k) => { const o = A.map((v, i) => lerp(v, B[i], k)); for (const i of [3, 6, 9]) { const l = Math.hypot(o[i], o[i + 1], o[i + 2]) || 1; o[i] /= l; o[i + 1] /= l; o[i + 2] /= l; } return o; };
/** 套到這一格的動作上 */
export function apply(p, T, d, a) {
  const z = p.ps ||= { w: 0, t: Math.random() * 20, k: 0 }, f = p.C.face, tk = f && (f.tk > 0 || f.lv) ? 1 : 0, D_ = Math.max(0, d); z.t += D_; if (!a && z.w < .001) { z.V = null; return; }
  z.k += clamp(tk - z.k, -D_ * 1.8, D_ * 2.6); if (a) { const o = ARM[a[0]](z.t, sm(clamp(z.k)), p), V = z.V || {}, N = {}; for (const s of 'RL') { const L = o[s]; if (!L) { N[s] = null; continue; } const V_ = L.map(q => arm(p, s, q)), k = clamp(o['k' + s] || 0, 0, L.length - 1), i = Math.min(L.length - 2, Math.floor(k)); let v = L.length < 2 ? V_[0] : vmix(V_[i], V_[i + 1], k - i); if (V[s] && d >= 0 && z.a !== undefined) v = vmix(V[s], v, 1 - Math.exp(-D_ * (z.a === a[0] ? 30 : 7))); N[s] = v; N['f' + s] = V['f' + s] ? fing(V['f' + s], o['f' + s] || REL, 1 - Math.exp(-D_ * 9)) : o['f' + s] || REL; } N.lean = lerp(V.lean ?? (o.lean || 0), o.lean || 0, 1 - Math.exp(-D_ * 4)); N.x = o; if (z.a !== a[0]) { z.at = 0; z.b = z.a; } z.at = (z.at || 0) + D_; if (z.at > .8) z.a = a[0]; else z.a = z.a ?? null; z.V = N; }
  z.w = d < 0 ? (a ? 1 : 0) : clamp(z.w + (a ? D_ * 3 : -D_ * 3.5)); const k = sm(z.w), V = z.V; if (!V || k <= 0) return;
  for (const s of 'RL') { if (!V[s]) continue; T['h' + s] = [{ t: 0, v: vmix(T['h' + s][0].v.slice(0, 13).concat(T['h' + s][0].v.length < 13 ? [0] : []), V[s], k) }]; T['f' + s] = [{ t: 0, v: T['f' + s][0].v.map((x, i) => lerp(x, V['f' + s][i], k)) }]; }
  const le = (V.lean || 0) * k; if (le) { const v = [...T.spine[0].v], h = [...T.head[0].v]; v[1] += le; h[1] -= le * .8; T.spine = [{ t: 0, v }]; T.head = [{ t: 0, v: h }]; } if (V.x.body) V.x.body(T, k, p); }
