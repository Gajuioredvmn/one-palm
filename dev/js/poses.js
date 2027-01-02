// 村民、老人、老賴的手：不用動作資料裡硬套過來的手，照真人站著、說話、做事的樣子擺。
// 身體和腿還是真人的動作（重心會換、會呼吸），手肘順著往下垂，手腕跟前臂同一條線
import { D, clamp, lerp, ss, add, sub, mul, dot, cross, len, norm, mix3, qr, qc } from './m.js'; import { groundH, W as WLD, E as ENG } from './core.js';
const a_ = (sd, q) => -.18 * sd + .06 * Math.sin(q * 5.6), S_ = Math.sin, sm = k => k * k * (3 - 2 * k);
/** 一隻手：q＝[往外, 往上, 往前（以肩膀為準、手臂長度為 1）, 手心朝哪 ×3, 手肘朝哪 ×3, 手腕往手心彎幾度, 往小指側偏幾度]；q.abs＝以胸口為準的公尺；q.w＝世界座標 */
export function arm(p, s, q) {
  const r = p.r, sc = p.s, ix = r.ix, jp = r.jp, sg = s === 'L' ? 1 : -1, a = r.h[s].a, b = r.h[s].b, L = a + b, S = sub(jp[ix['uarm' + s]], jp[ix.spine3]), i3 = ix.spine3, vw = v => q.w ? qr(qc(r.Q[i3]), v) : [sg * v[0], v[1], v[2]];
  let W = q.w ? qr(qc(r.Q[i3]), sub(q.w, r.P[i3])) : q.abs ? [sg * q[0] * sc, q[1] * sc, q[2] * sc] : [S[0] + sg * q[0] * L, S[1] + q[1] * L, S[2] + q[2] * L];
  let d = sub(W, S), l = len(d); if (l > L * .992) { d = mul(d, L * .992 / l); l = L * .992; W = add(S, d); } const u = mul(d, 1 / l), x = (a * a - b * b + l * l) / (2 * l), y = Math.sqrt(Math.max(0, a * a - x * x)), e = vw([q[6], q[7], q[8]]), ep = norm(sub(e, mul(u, dot(e, u)))), El = add(S, add(mul(u, x), mul(ep, y))), fo = norm(sub(W, El));
  let n = vw([q[3], q[4], q[5]]); n = norm(sub(n, mul(fo, dot(n, fo)))); const fl = (q[9] || 0) * D, dv = (q[10] || 0) * D * sg; let f = add(mul(fo, Math.cos(fl)), mul(n, S_(fl))); const n2 = sub(mul(n, Math.cos(fl)), mul(fo, S_(fl))); if (dv) { const c = cross(n2, f); f = add(mul(f, Math.cos(dv)), mul(c, S_(dv))); }
  return [...W, ...norm(f), ...norm(n2), ...ep, 0]; }
export const ab = q => { q.abs = 1; return q; }, at = (w, q) => { const o = [0, 0, 0, ...q]; o.w = w; return o; }, br = (q, t, a = 1) => { const o = q.slice(); o.abs = q.abs; const k = q.abs ? .45 : 1; o[1] += S_(t * 1.35) * .006 * a * k; o[2] += S_(t * .77 + 1) * .008 * a * k; return o; }, mx = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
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
export const fing = (a, b, k) => a.map((v, i) => lerp(v, b[i], k)), wob = (t, a) => [S_(t * 2.1) * a, S_(t * 1.3 + 2) * a];
/** 每一種：(t 秒, w 正在說話 0~1, p 人) → { R, L：一種擺法，或一串 [擺法…] 加 k 走到第幾個, fR, fL, lean 往前傾幾度, hy hp 頭 } */
export const ARM = window.ARM_ = {
  hang: t => ({ R: [br(P_.HANG, t)], L: [br(P_.HANG, t + 2)], fR: REL, fL: REL }),
  talk1: (t, w) => ({ R: [br(P_.HANG, t), hand(t, 0)], kR: w, L: [br(P_.HANG, t + 2)], fR: fing(REL, OPN, w), fL: REL }),
  talk2: (t, w) => ({ R: [br(P_.HANG, t), hand(t, 0)], kR: w, L: [br(P_.HANG, t + 2), hand(t, .42)], kL: w * .9, fR: fing(REL, OPN, w), fL: fing(REL, OPN, w) }),
  back: (t, w, p) => ({ R: [bk(P_.BACKR, t, p), P_.SIDE, hand(t, 0)], kR: w * 2, L: [bk(P_.BACKL, t, p)], fR: fing([.5, .55, .6, .62, .64, 0], OPN, w), fL: REL, lean: 3 }),
  front: (t, w) => ({ R: [br(P_.FR, t), hand(t, 0)], kR: w, L: [br(P_.FL, t)], fR: fing(REL, OPN, w), fL: REL, lean: 2 }),
plead: t => { const b = Math.max(0, S_(t * 5.2)) * .014 * (.5 + .5 * S_(t * .8)), f = q => { const o = br(q, t); o[1] -= b; return [o]; }; return { R: f(P_.PRR), L: f(P_.PRL), fR: [.5, .55, .6, .65, .7, 0], fL: [.35, .42, .5, .55, .6, 0], lean: 9 }; },
  beard: (t, w, p) => { const q = t % 5.2, u = q < 2.6 ? sm(q / 2.6) : q < 3.2 ? 1 : 1 - sm((q - 3.2) / 2.0), o = P_.BD.slice(); o.abs = 1; o[1] -= u * .115; o[2] += u * .012 + (q > 2.6 ? S_((q - 2.6) / 2.6 * Math.PI) * .03 : 0); return { R: [o], fR: [.30, .42, .46, .50, .56, 0], lean: 2 }; },
};
// 坐在地上：屁股著地、膝蓋立起來、背弓著一點
const SITH = window.SITH_ = { kid: .13, master: .13, boy: .106, lai: .102 };
const sitB = (h, z, x, lean, t) => (T, k, p) => { const s = p.s; h = SITH[p.C.key] ?? h; const L = (a, b) => a.map((v, i) => lerp(v, b[i] ?? v, k)); T.root = [{ t: 0, v: L(T.root[0].v, [0, h * s, 0, 0, -16, 0]) }]; T.ftL = [{ t: 0, v: L(T.ftL[0].v, [x * s, 0, z * s, 7, 0, 0, 5]) }]; T.ftR = [{ t: 0, v: L(T.ftR[0].v, [-x * s, 0, (z + .015) * s, -7, 0, 0, -5]) }]; T.spine = [{ t: 0, v: L(T.spine[0].v, [0, lean + S_(t * 1.35) * .8, 0]) }]; const h_ = T.head[0].v; T.head = [{ t: 0, v: L(h_, [h_[0], h_[1] * .5 - 6, h_[2]]) }]; };
/** 手掌要貼到 g 這一點：手腕退回去多少，跟前臂的方向有關，算三次就準了 */
const Q_ = (p, v) => qr(p.r.Q[p.r.ix.spine3], v);
export function grab(p, s, g, n, e, fl = 0, dv = 0, b = .078, h = .030) { let w = g, q; for (let i = 0; i < 4; i++) { q = at(w, [...n, ...e, fl, dv]); const v = arm(p, s, q), f = Q_(p, v.slice(3, 6)), m = Q_(p, v.slice(6, 9)); w = sub(g, add(mul(f, b), mul(m, h))); } return at(w, [...n, ...e, fl, dv]); }
// ---- 手要真的碰到東西的：o 是世界座標（story.js 的 SPOT 填） ----
Object.assign(ARM, {
  /** 擦桌子（家政阿姨教的 S 擦法）：左手撐著檯邊，右手整個手掌壓著折好的抹布，從最遠的地方一長條一長條擦回來，
   *  每一條壓著上一條的一點邊；最後沿著檯邊把碎屑收掉，抬起來翻個面再擦一遍。人跟著手走：伸得遠就彎下去，擦到面前就直起來 */
  wipe: (t, w, p) => { const o = p.spot; if (!o) return ARM.hang(t); const NR = 4, TR = 1.12, T1 = NR * TR, T2 = 1.0, T3 = 1.5, T4 = .9, q = t % (T1 + T2 + T3 + T4), x0 = o.far, dx = o.far - o.near, lf = s => lerp(-.25, -.03, clamp(s / NR)), rr = s => lerp(.27, .36, clamp(s / NR)), rt = .36; let x, z, h = 0, tilt = 0, fl_ = 0;
    if (q < T1) { const s = q / TR, z_ = .5 + .5 * Math.cos(Math.PI * s); x = x0 - dx * clamp((s + .92 * S_(2 * Math.PI * s) / (2 * Math.PI)) / NR); z = lerp(lf(s), rr(s), z_); } else if (q < T1 + T2) { const u = sm((q - T1) / T2); x = o.near; z = lerp(rt, .04, 0) - (rt - .02) * S_(u * Math.PI) * .9 + .05 * u; } else if (q < T1 + T2 + T3) { const u = (q - T1 - T2) / T3, l = S_(clamp(u) * Math.PI); x = lerp(o.near, o.near + .10, sm(u)); z = lerp(rt + .05, .16, sm(u * 1.3)); h = .105 * l * l; fl_ = sm(clamp((u - .15) / .35)) * (1 - sm(clamp((u - .62) / .30))); tilt = fl_; } else { const u = sm((q - T1 - T2 - T3) / T4); x = lerp(o.near + .10, x0, u); z = lerp(.16, rr(0), u); h = .045 * S_(u * Math.PI); }
    const c = [o.c[0] + x, o.c[1] + h, o.c[2] + z], re = clamp((x - o.near) / dx), sd = clamp((z - .06) / .30, -1, 1), pr = 1 - ss(0, .026, h); const R = grab(p, 'R', [c[0] - .004, c[1] + .013, c[2]], [.10 * tilt, -1, -.45 * tilt], [-.45, -.62, .75], -10 + 26 * tilt, lerp(8, -6, .5 + .5 * sd), .066, .027), L = at([o.l[0], o.l[1] + .045, o.l[2]], [0, -1, 0, -.8, -.7, -.5, -14, 0]); if (p.ps) p.ps.ragUp = h > .002; o.rag?.(c, a_(sd, t), tilt, p); const le = lerp(17, 43, re) + 2 * pr;
    return { R: [R], L: [L], fR: tilt > .02 ? [.10 + .5 * tilt, .10 + .6 * tilt, .12 + .6 * tilt, .14 + .6 * tilt, .16 + .6 * tilt, .03] : [.10, .10, .12, .14, .16, .03], fL: [.14, .16, .18, .22, .26, .04], lean: 0, rt: 90, body: (T, k) => { const M = (n, f) => { const v = [...T[n][0].v], u = f(v); T[n] = [{ t: 0, v: v.map((e, i) => lerp(e, u[i] ?? e, k)) }]; }; M('root', v => [v[0] - .035 * sd, v[1] - .012 * re, v[2] + .010 + .030 * re, v[3], v[4] + le * .28, v[5]]); M('spine', v => [v[0] - 7 * sd - 4 * re, 6 + le * .74 + S_(t * 1.35) * .5, v[2] + 3 * sd]); M('head', v => [v[0] - 9 * sd, -2 - le * .10, v[2]]); } }; },
  /** 晾衣服：左手捏著布邊，右手整個手掌貼著布由上往下抹平，換個地方再抹一次；然後捏住另一邊往外拉兩下，放下手看一看 */
  line: (t, w, p) => { const o = p.spot; if (!o) return ARM.hang(t); const q = t % 12.4, n = [0, -.06, -1], sz = (x, h) => .05 * S_(((x - o.c[0]) / .85 + .5) * 6 + (1.89 - h) / 1.05 * 3);
    // 回手時已經往下一條布移，手掌離開布面再貼上，腰和頭跟著起伏。
    const st = (a, x0, x1, next) => {
      const u = (q - a) / 3.2, back = ss(.58, 1, u), d = ss(0, .58, u) - back;
      const x = o.c[0] + lerp(x0, x1, d) + (next - x0) * back, h = lerp(1.44, 1.08, d);
      return { g: [x, o.c[1] + h, o.c[2] + Math.max(0, sz(x, h)) + .036 + .022 * d + .09 * S_(back * Math.PI)], d };
    };
    const pal = s => grab(p, 'R', s.g, n, [.5, -1, .35], -30, 0, .066, .030), top = (x, e) => pal({ g: [o.c[0] + x, o.c[1] + 1.44, o.c[2] + Math.max(0, sz(o.c[0] + x, 1.44)) + .036 + e] }), pin = k => at([o.c[0] + .300 + .018 * k, o.c[1] + 1.27 - .012 * k, o.c[2] + .186], [...n, .5, -1, .35, -20, 0]), A = q < 3.2 ? st(0, 0, .05, .13) : st(3.2, .13, .20, .13), PI_ = [.6, .62, .5, .5, .55, 0]; let R, kR = 0, fR = OPN, d = A.d, L_ = 0;
    if (q < 6.4) { R = [pal(A)]; } else if (q < 10) { const u = q - 6.4, tug = Math.sin(Math.PI * clamp((u - .9) / 2.2) * 2) ** 2, k = ss(0, .8, u); R = [top(.13, .05 * k), pin(tug)]; kR = k; fR = fing(OPN, PI_, k); d = .35 * k; L_ = 4 * tug; } else { const u = q - 10, drop = ss(0, .8, u), reach = ss(1.5, 2.4, u), k = drop - reach; const md = [.34, -.30, .62, -.3, -.6, -.5, .6, -1, .1, 0, 0]; R = u < 1.5 ? [pin(0), md, P_.SIDE] : [top(0, .03 * k), md, P_.SIDE]; kR = k * 2; fR = fing(u < 1.5 ? PI_ : OPN, REL, sm(k)); d = .35 - .25 * drop - .1 * reach; L_ = -3 * k; }
    const L = at([o.c[0] - .30 + .006 * S_(t * 1.7), o.c[1] + 1.27, o.c[2] + .186], [...n, -.5, -1, .35, -20, 0]); return { R, kR, L: [L], fR, fL: PI_, lean: 0, rt: 24, body: (T, k) => { const M = (n, f) => { const v = [...T[n][0].v], u = f(v); T[n] = [{ t: 0, v: v.map((e, i) => lerp(e, u[i] ?? e, k)) }]; }; M('root', v => [v[0] - .012 - .004 * L_, v[1] - .016 * d, v[2], v[3], v[4], v[5]]); M('spine', v => [v[0] - 3 * d, v[1] + 1 + 9 * d, v[2] + L_ * .5]); M('head', v => [v[0] - 6, v[1] + lerp(-6, 9, d), v[2]]); } }; },
  /** 村長在自家門口：背著手慢慢看來看去，重心換一換腳；隔一陣子抽一隻手出來捋鬍子 */
  elder: (t, w, p) => { const q = t % 14, k = clamp((q - 6.2) / .8) + clamp((q - 7.0) / .8) - clamp((q - 11.6) / .8) - clamp((q - 12.4) / .9), b = P_.BD.slice(); b.abs = 1; { const c = (q - 7.8) % 1.9, u = c < 1.15 ? sm(c / 1.15) : 1 - sm((c - 1.15) / .75), m = q > 7.8 && q < 11.6 ? 1 : 0; b[1] -= u * .100 * m; b[2] += (u * .012 + (c > 1.15 ? S_((c - 1.15) / .75 * Math.PI) * .028 : 0)) * m; } const B_ = [.5, .55, .6, .62, .64, 0], BD_ = [.30, .42, .46, .50, .56, 0], i = Math.min(1, Math.floor(k)), sh = S_(t * .45), lk = (1 - (p.ps?.notice || 0)) * (S_(t * .33) + .5 * S_(t * .71 + 1));
    return { R: [bk(P_.BACKR, t, p), P_.SIDE, b], kR: k, L: [bk(P_.BACKL, t, p)], fR: i ? fing(REL, BD_, sm(k - 1)) : fing(B_, REL, sm(k)), fL: REL, lean: 2, rt: 14, body: (T, K) => { const M = (n, f) => { const v = [...T[n][0].v], u = f(v); T[n] = [{ t: 0, v: v.map((e, i) => lerp(e, u[i] ?? e, K)) }]; }; M('root', v => [v[0] + .022 * sh, v[1] - .004 * sh * sh, v[2], v[3] + 2 * sh, v[4], v[5] - 1.2 * sh]); M('spine', v => [v[0] + 5 * lk, v[1], v[2] + 1.5 * sh]); M('head', v => [v[0] + 15 * lk, v[1] + 1.5 * S_(t * .5), v[2]]); } }; },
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
  /** 捧著一碗茶：掌心朝上托在碗底，手肘垂在旁邊；另一隻手看是坐著、蹲著還是站著 */
  tea: (t, w, p) => { const s = p.s, r_ = p.r, c = p.bone('spine3'), y = p.bodyYaw() * D, f = [S_(y), 0, Math.cos(y)], r = [-f[2], 0, f[0]], sq = p.m && p.m.n === 'n_squat', st = p.m && (p.m.n === 'n_sit' || p.m.n === 'o_hook'), up = .010 * S_(t * .9), B0 = [0, 1, 2].map(j => c[j] + f[j] * (.300 + (st ? .02 : 0)) * s + r[j] * .055 * s + [0, (-.075 + up) * s, 0][j]), q_ = (t + 3) % 11.5, sip = (w > .05 || sq || p.look && p.C.key !== 'old' && p.C.key !== 'master') ? 0 : q_ < 1.5 ? sm(q_ / 1.5) : q_ < 3.3 ? 1 : q_ < 4.7 ? 1 - sm((q_ - 3.3) / 1.4) : 0, hi = r_.ix.head, hF = qr(r_.Q[hi], [0, 0, 1]), hU = qr(r_.Q[hi], [0, 1, 0]), M_ = [0, 1, 2].map(j => r_.P[hi][j] + (hF[j] * TEA.f + hU[j] * TEA.u) * s), B = [0, 1, 2].map(j => lerp(B0[j], M_[j], sip) + f[j] * .05 * s * S_(sip * Math.PI)), hq = r_.Q[r_.ix.handR], hf = qr(hq, r_.h.R.f), hn = qr(hq, r_.h.R.n), W = [0, 1, 2].map(j => B[j] - hf[j] * .092 * s - hn[j] * (.030 + .020 * sip) * s); let L = [br(P_.HANG, t + 2)], fL = REL, body = null; if (sq) { const o = ARM.sitk(t, 0, p); L = o.L; body = o.body; } else if (st) { const a = p.bone('thighL'), b = p.bone('shinL'), k = mix3(a, b, .74); L = [at([k[0], k[1] + .088 * s, k[2]], [0, -1, .05, -r[0] * .8 - f[0] * .3, -.25, -r[2] * .8 - f[2] * .3, 12, 0])]; fL = [.22, .24, .27, .32, .38, .05]; } if (p.w) p.w.tl = 34 * sm(clamp((sip - .72) / .28)) * (q_ > 1.1 && q_ < 3.9 ? 1 : 0); const so = p.p_sip || 0; if (sip > 0 || so > 0) { p.lookW = 1 - .92 * Math.min(1, sip * 1.6); if (sip <= 0) p.lookW = undefined; } p.p_sip = sip; if (p.w) p.w.po = .020 * sip; const nS = [0, 1, 2].map(j => -f[j] * .55 - r[j] * .50 + (j === 1 ? .55 : 0)), nN = [-f[0] * .10, 1, -f[2] * .10], n_ = mix3(nN, nS, sip); return { R: [at(W, [...n_, r[0] * .85 - f[0] * 0, -1, r[2] * .85, lerp(-10, 6, sip), 0])], L, fR: [.50, .16, .12, .15, .24, .16], fL, lean: (st ? 4 : 1) - 1.5 * sip, body, hp: 6 }; },
  /** 笑彎了腰：右手抱著肚子，左手指過去；肩膀一抖一抖 */
  laugh: (t, w, p) => { const h = Math.abs(S_(t * 8.5)), b = .5 + .5 * S_(t * .8), pt = sm(clamp(S_(t * .55) * 2.2)); const R = ab([-.015, -.265 + h * .012, .200, 0, -.05, -1, 1, -.75, -.1, 10, 0]), Lh = ab([.150, -.330 - h * .010, .140, -.35, -.05, -1, 1, -.5, -.3, 8, 0]), Lp = [.26, -.05 + h * .02, .74, -.55, -.55, .15, .55, -1, -.1, -6, 0]; return { R: [br(R, t)], L: [br(P_.HIP, t), Lp], kL: pt, fR: [.30, .34, .38, .44, .50, .04], fL: fing([.32, .36, .40, .46, .52, .05], [.62, .06, 1.15, 1.25, 1.30, 0], pt), lean: 9 + b * 7, body: (T, k) => { const v = [...T.root[0].v]; v[1] -= (.012 + h * .010) * k; T.root = [{ t: 0, v }]; const q = [...T.spine[0].v]; q[1] += h * 2.6 * k; T.spine = [{ t: 0, v: q }]; const o = [...T.head[0].v]; o[1] += (-8 + h * 4) * k; o[2] += 4 * S_(t * 1.3) * k; T.head = [{ t: 0, v: o }]; } }; },
  /** 老賴：右手扶扁擔，左手垂著；講話就比劃 */
  laiL: (t, w) => ({ L: [br(P_.HANG, t), hand(t, .3)], kL: w, fL: fing(REL, OPN, w) }),
  /** 怕：右手抓著扁擔，左手擋在前面，縮著脖子發抖 */
  fear: (t, w, p) => { const sh = S_(t * 47) * .010, b = Math.max(0, S_(t * 1.9)) * .05, L = [.33, -.06 + b * .6 + sh, .50 - b, -.10, -.35, 1, .85, -1, -.05, -14, 0]; return { L: [L], fL: [.20, .26, .24, .28, .34, .22], lean: 13, body: (T, k) => { const v = [...T.root[0].v]; v[1] -= .055 * k; v[0] += S_(t * 51) * .0035 * k; v[5] += S_(t * 43) * .5 * k; T.root = [{ t: 0, v }]; const h = [...T.head[0].v]; h[1] += 7 * k; h[0] += S_(t * 39) * 1.1 * k; T.head = [{ t: 0, v: h }]; } }; },
});
/** 誰:動作 → [擺法, 身體用哪一段]。* 是沒有特別寫的村民 */
/** 站著的人：沒說話用左邊那段（真人站著的樣子），開口才慢慢換成右邊那段（真人說話的手勢） */
export const DUO = window.DUO_ = { b_idle: ['i_plain', 'n_talk2'], n_talk1: ['i_side', 'n_talk1'], n_talk2: ['i_plain', 'n_talk2'], n_talk3: ['i_akimbo', 'n_talk3'], n_talk4: ['i_back', 'n_talk4'], n_beard: ['i_back', 'n_talk4'], n_look: ['c_listen', 'n_talk1'], i_heavy: ['i_heavy', 'n_talk3'], i_strut: ['i_strut', 'c_lai'], i_proud: ['i_proud', 'n_talk2'], i_chief: ['i_chief', 'n_talk4'] };
export const duo = p => { const m = p.m; return m && m.idle && !p.tied && !p.w && (p.lol ? ['c_lol', 'c_lol'] : DUO[m.n]) || (p.C.key === 'lai' && m && m.idle && !p.w && m.n === 'l_guard2' ? ['i_strut', 'c_lai'] : null); };
export const mixT = (A, B, k) => { if (k <= .002) return A; const o = { ...A }; for (const q of ['spine', 'head', 'clav', 'hL', 'hR', 'fL', 'fR']) { const a = A[q], b = B[q]; if (!a || !b || !a[0].v || !b[0].v) continue; o[q] = [{ t: 0, v: q === 'hL' || q === 'hR' ? vmix(a[0].v, b[0].v.length >= a[0].v.length ? b[0].v : b[0].v.concat(Array(a[0].v.length - b[0].v.length).fill(0)), k) : a[0].v.map((x, i) => lerp(x, b[0].v[i] ?? x, k)) }]; } return o; };
export const ACT = window.ACT_ = { 'chief:n_talk4': ['elder', 'i_back'], '*:n_beard': ['beard', 'i_back'], '*:n_plead': ['plead', 'b_idle'], '*:n_wipe': ['wipe', 'b_idle'], '*:n_look': ['line', 'b_idle'], '*:n_draw': ['well', 'b_idle'], '*:n_squat': ['sitk', 'b_idle'], 'kid:n_squat': ['hug', 'b_idle'], 'boy:n_squat': ['sitk', 'b_idle'], 'lai:n_squat': ['sitk', 'l_guard2'], 'lai:l_guard2': ['laiL', 'l_guard2'], 'lai:l_scared': ['fear', 'l_guard2'] };
const FOLK = new Set(['he', 'chief', 'man', 'woman', 'master', 'kid']);
const TEA = window.TEA_ = { f: .175, u: .005 }, EAT = ['eat', 'b_idle'];
export const act = p => { const m = p.m; if (p.rc && m && m.n === 'j_heave' && m.t > .42) return p.rc.a ||= [p.rc.k, 0]; if (m && m.n === 'l_eat' && p.w && p.w.k === 'bun' && !p.tied) return EAT; if (!m || !m.idle && m.n !== 'o_hook' || p.ovr || p.tied) return null; if (p.lol) return null; if (p.w && p.w.k === 'bowl') return ['tea', m.n === 'n_sit' || m.n === 'o_hook' ? 0 : 'b_idle']; const k = p.C.key; if (k === 'lai' && m.n === 'l_guard2' && !p.w) return null; if (k === 'chief' && m.n === 'n_talk4') { const f = p.C.face; return f && (f.tk > 0 || f.lv) ? null : ACT['chief:n_talk4']; } return ACT[k + ':' + m.n] || (FOLK.has(k) ? ACT['*:' + m.n] : null); };
export const vmix = (A, B, k) => { const o = A.map((v, i) => lerp(v, B[i], k)); for (const i of [3, 6, 9]) { const l = Math.hypot(o[i], o[i + 1], o[i + 2]) || 1; o[i] /= l; o[i + 1] /= l; o[i + 2] /= l; } return o; };
// 路過短暫抬頭，在身邊停留也會回去忙。各人察覺的距離、反應時間和手勢停頓不同。
const chores = {
  elder: [4.6, .20, 1.78, .20], wipe: [4.2, .12, 1.14, .58],
  line: [3.6, .16, 1.32, .50], well: [3.0, .24, .92, .22]
};
function glance(p, z, job, d) {
  const boy = ENG.pw.boy, config = chores[job];
  if (!config || !boy?.on || d < 0 || p.look || document.body.dataset.m !== 'roam') {
    z.visit = z.away = 0; const k = d < 0 ? 0 : Math.exp(-d * 7); z.notice = (z.notice || 0) * k; z.turn = (z.turn || 0) * k;
    return 1;
  }
  const [range, wait, hold, slow] = config, a = p.p, b = boy.pelvis();
  const x = b[0] - a[0], y = b[2] - a[2], dist = Math.hypot(x, y);
  const yaw = ((Math.atan2(x, y) / D - p.yaw + 540) % 360) - 180;
  const see = dist < range + (z.visit ? .4 : 0) && Math.abs(yaw) < 95;
  z.away = see ? 0 : (z.away || 0) + d;
  z.visit = see ? (z.visit || 0) + d : z.away > .7 ? 0 : z.visit;
  const watch = see && z.visit > wait && z.visit < wait + hold;
  const a1 = 1 - Math.exp(-d * (watch ? 8 : 5));
  z.notice = lerp(z.notice || 0, +watch, a1);
  z.turn = lerp(z.turn || 0, watch ? clamp(yaw * .68, -36, 36) : 0, a1);
  return 1 - slow * z.notice;
}
/** 套到這一格的動作上 */
export function apply(p, T, d, a) {
  const z = p.ps ||= { w: 0, t: Math.random() * 20, k: 0 }, f = p.C.face, tk = f && (f.tk > 0 || f.lv) ? 1 : 0, D_ = Math.max(0, d); const job = a && a[0];
  if (chores[job]) {
    const pace = glance(p, z, job, d);
    // 原地說話時工作鐘暫停，轉回來要等手重新碰到物件。
    if (!p.breakWork) z.t += D_ * pace * (p.bl ? ss(.65, 1, p.bl.t / p.bl.T) : 1);
  } else if (!p.breakWork) z.t += D_;
  if (!a && z.w < .001) { z.V = null; return; }
  z.k += clamp(tk - z.k, -D_ * 1.8, D_ * 2.6); if (a) { const o = ARM[a[0]](z.t, sm(clamp(z.k)), p), V = z.V || {}, N = {}, rt = z.a === a[0] ? lerp(7, o.rt || 7, sm(clamp(((z.at || 0) - .25) / .55))) : 7; for (const s of 'RL') { const L = o[s]; if (!L) { N[s] = null; continue; } const V_ = L.map(q => arm(p, s, q)), k = clamp(o['k' + s] || 0, 0, L.length - 1), i = Math.min(L.length - 2, Math.floor(k)); let v = L.length < 2 ? V_[0] : vmix(V_[i], V_[i + 1], k - i); if (V[s] && d >= 0 && z.a !== undefined) v = vmix(V[s], v, 1 - Math.exp(-D_ * rt)); N[s] = v; N['f' + s] = V['f' + s] ? fing(V['f' + s], o['f' + s] || REL, 1 - Math.exp(-D_ * 9)) : o['f' + s] || REL; } N.lean = lerp(V.lean ?? (o.lean || 0), o.lean || 0, 1 - Math.exp(-D_ * 4)); N.x = o; if (z.a !== a[0]) { z.at = 0; z.a = a[0]; } z.at = (z.at || 0) + D_; z.V = N; }
  z.w = d < 0 ? (a ? 1 : 0) : clamp(z.w + (a ? D_ * 3 : -D_ * 3.5)); const k = sm(z.w), V = z.V; if (!V || k <= 0) return;
  for (const s of 'RL') { if (!V[s]) continue; T['h' + s] = [{ t: 0, v: vmix(T['h' + s][0].v.slice(0, 13).concat(T['h' + s][0].v.length < 13 ? [0] : []), V[s], k) }]; T['f' + s] = [{ t: 0, v: T['f' + s][0].v.map((x, i) => lerp(x, V['f' + s][i], k)) }]; }
  const le = (V.lean || 0) * k; if (le) { const v = [...T.spine[0].v], h = [...T.head[0].v]; v[1] += le; h[1] -= le * .8; T.spine = [{ t: 0, v }]; T.head = [{ t: 0, v: h }]; } if (V.x.body) V.x.body(T, k, p);
  if (chores[job] && z.notice > .001) {
    const h = T.head[0].v.slice(), sp = T.spine[0].v;
    h[0] += k * z.turn;
    h[1] += k * z.notice * (clamp(-sp[1] * .75, -30, 5) - h[1]);
    T.head = [{ t: 0, v: h }];
  }
}

// 只疊在文戲的原有站、坐姿上。端碗、綁手、運動或導演已排好的手勢保留原樣。
export function dialoguePose(p, T) {
  const v = p.al?.pose;
  if (!v || Math.abs(v[0]) + Math.abs(v[1]) < .005 || !p.m || p.tied || p.w || p.ovr ||
      p.palm || p.ko || !(p.m.idle || /^(n_|b_idle|l_talk|k_idle)/.test(p.m.n))) return;
  const [lean, shrug, turn, curl] = v;
  T.spine[0].v[1] += lean;
  T.spine[0].v[0] += turn;
  T.clav[0].v[0] += shrug*.54;
  T.clav[0].v[2] += shrug;
  const hand = T.fR?.[0]?.v;
  if (hand && hand[2] < .64 && hand[2] > .1) {
    for (let i=1; i<=4; i++) hand[i] = clamp(hand[i]+curl*(.4+.15*i));
  }
}
