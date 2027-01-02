import { splitDao } from './broken-blade.js';
// 說書：三十年前，黑風嶺。一張宣紙、三十六把刀、一個人。六招六個樣，最後一掌，山崩地裂
import { D, clamp, lerp, ss, add, sub, mul, norm, len, dot, cross, qr } from './m.js'; import { G, E, R, run, stop, cut as cut0, ring, shake, buzz, slow, walk, snd, $, MAP } from './core.js'; import { fwd, rgt, yawTo, rotY } from './pawn.js'; import * as IS from './inkset.js'; import * as ST from './strike.js'; import * as QT from './qte.js'; import * as H from './hud.js'; import * as CL from './clip.js'; import { battle, B, mkHero } from './battle.js'; import { S, setS, fresh } from './data.js'; import { U } from './glsl.js'; import { KIT as K } from './story.js';
/** 螢幕愈窄，鏡頭愈廣：左右看到的範圍一樣多 */
export const fitF = f => 2 * Math.atan(Math.tan(f * D / 2) * clamp(.5556 / (innerWidth / innerHeight), 1, 1.28)) / D; const cut = (f, o) => cut0((u, d) => { const s = f(u, d); return { ...s, f: fitF(s.f) }; }, o);
// 舞台座標 A(x, 前後深度, 高度)，shotOf 的陣列則為 [x, 高度, 深度]。
const A = IS.at, P = E.pw, pel = p => p.pelvis(), out = () => S.fl.skip || E.ff, V = (p, t, f = 50, o = {}) => u_ => { const u = Math.min(u_, o.u ?? 5); /* 鏡頭慢慢繞著看的那一點走：前景、人、遠山錯開，才有前後 */ const w = (o.orb ?? (p[0] - t[0] < 0 ? -1.9 : 1.9)) * u * D, c_ = Math.cos(w), s_ = Math.sin(w), dx = p[0] - t[0], dz = p[2] - t[2]; return { p: A(t[0] + dx * c_ + dz * s_ + (o.m?.[0] || 0) * u, t[2] - dx * s_ + dz * c_ + (o.m?.[2] || 0) * u, p[1] + (o.m?.[1] || 0) * u), t: A(t[0] + (o.n?.[0] || 0) * u, t[2] + (o.n?.[2] || 0) * u, t[1] + (o.n?.[1] || 0) * u), f: f + (o.z || 0) * u, foc: o.foc || A(0, 0, 1), hand: o.hand ?? .5, raw: 1, roll: (o.roll || 0), sr: 14 }; };
const shotOf = (p, t, f, o) => cut(V(p, t, f, o), { k: 0 });
/** 說書人的聲音，字寫在紙的上方 */
const tell = t => { const e = $('#cap'); if (!t) { e.className = ''; return 0; } const k = $('#inkT'); if (k && k.className === 'on') k.className = 'off'; e.textContent = t; e.className = 'on'; const v = E.auto ? null : E.voice?.say('說書的', t); return v ? v.dur : Math.max(1.6, t.length * .16); };
/** 招式的名字：一個大草字、一方朱印 */
function name(c, s) { tell(''); let e = $('#inkT'); if (!e) { e = document.createElement('div'); e.id = 'inkT'; $('#ui').append(e); } e.innerHTML = `<b>${c}</b><i>${s}</i>`; e.className = ''; void e.offsetWidth; e.className = 'on'; snd.play('cue', .5, { rate: .7 }); snd.play('whoosh2', .6, { rate: .6 }); clearTimeout(e.t_); e.t_ = setTimeout(() => { e.className = 'off'; }, 1500); }
const neg = (T = .10) => run((function* () { const v = E.gfx.P.inkS.value; v.y = 1; yield { r: T }; for (let a = 0; a < .16; a += E.rd) { v.y = 1 - a / .16; yield { r: 0 }; } v.y = 0; })());
/** 宣紙一翻：抹白再畫出來 */
function* wipe(f, t0 = .30, t1 = .55) { snd.play('cloth2', .5, { rate: .7 }); for (let t = 0; t < t0; t += E.rd) { G.inkP = ss(0, 1, t / t0); yield { r: 0 }; } G.inkP = 1; f?.(); yield { r: .05 }; run((function* () { for (let t = 0; t < t1; t += E.rd) { G.inkP = 1 - ss(0, 1, t / t1); yield { r: 0 }; } G.inkP = 0; })(), 'inkp'); }
const until = (p, n, t) => () => out() || !p.m || p.m.n !== n || p.m.t >= t, MV = id => ST.SABER[id] || ST.POLE[id];
/** 讓刀（棍）在 lead 秒之後打到 pt */
function atk(q, id, pt, dir, lead, k = .12, tc) { q.show(true); q.ghost = true; const mv = MV(id), al = ST.align(q, mv, pt, dir, 0); q.play(mv.n, { O: al.O, t: Math.max(0, (tc || mv.tc) - lead), k, rate: 1 }); return mv; }
const spotOf = (q, id, pt, dir) => ST.align(q, MV(id), pt, dir, 0);
/** 刀光：一筆乾墨跟著刀尖 */
const blade = (q, mv, w = .34, o = {}) => run((function* () { yield until(q, mv.n, mv.tc - (o.a ?? .20)); if (out()) return; const s = IS.trace(() => q.tip(o.u ?? .78), w, { row: o.row ?? 1, life: o.life ?? .6, red: o.red }); snd.play('whoosh', .8, { rate: 1.1 }); yield until(q, mv.n, mv.tc + (o.b ?? .14)); IS.lift(s); })());
const inkHit = (p, s = 1, o = {}) => { IS.splat(p, .9 * s, { T: .8, k: .04 }); IS.burst(p, 7, .30 * s, 4.2 * s, { T: .8, d: o.d }); IS.splat([p[0], .012, p[2]], 1.5 * s, { g: 1, T: 90, a: .9 }); for (let i = 0; i < 4; i++) { const a = R() * 6.28, r = (.5 + R() * 1.1) * s; IS.splat([p[0] + Math.sin(a) * r, .012, p[2] + Math.cos(a) * r], (.3 + R() * .5) * s, { g: 1, T: 90, a: .8 }); } };
/** 把人打飛：沿著 dir 飛 dist 公尺、拋多高 */
function hurl(q, n, yaw, dir, dst, hi, T = .95, o = {}) { q.look = null; q.ghost = true; q.play(n, { yaw, t: o.t ?? .06, k: .05, to: o.to ?? 1.9, rate: o.rate ?? 1 }); q.C.face.set('shock', 1, 9); const O0 = [...q.O.p], f = fwd(dir); return run((function* () { for (let t = 0; t < T; t += E.d) { const u = t / T; if (out()) return; q.O.p[0] = O0[0] + f[0] * dst * u; q.O.p[2] = O0[2] + f[2] * dst * u; q.O.p[1] = Math.max(0, hi * 4 * u * (1 - u)); yield; } q.O.p[1] = 0; snd.play('thump', .9, { rate: .8 }); shake(.012, .2); const c = pel(q); IS.splat([c[0], .012, c[2]], 2.2, { g: 1, T: 90 }); IS.burst([c[0], .2, c[2]], 6, .5, 2.6, { T: .9, sm: 1 }); })()); }
const lay = L => { for (const q of L) { q.show(false); q.ghost = true; q.look = null; q.pre = q.palm = null; } };
const guard = (q, x, z, yaw, idle) => { q.show(true); q.ghost = true; q.put(A(x, z), yaw); q.idle = idle || q.gd; q.rest(1); q.C.face.set('glare', 1, 20); return q; };
/** 兩指夾刀：先算出刀停下來那一刻刀面在哪裡，手照著刀擺——食指、中指各貼一面刀面，刀刃離虎口還有一段。刀抖，手跟著一起抖，不會互相穿過去 */
function pinch(o, f, a, P) {
  const s0 = f.m.t; f.m.t = a.tc; f.solve(-1); const w = f.w, x = [...w.ax], e = qr(w.q, [1, 0, 0]), m = qr(w.q, [0, 0, 1]), BX = f.own ? .088 : .05, BY = f.own ? .80 : .62, q0 = add(add(w.p, mul(x, BY - .045)), mul(e, BX - .034)); f.m.t = s0; P = [P[0], q0[1], P[2]]; f.O.p = [f.O.p[0] + P[0] - q0[0], f.O.p[1], f.O.p[2] + P[2] - q0[2]]; f.solve(-1);
  const B0 = [...f.O.p], tl = 14 * D, up = norm(add(mul(e, -Math.cos(tl)), mul(x, -Math.sin(tl)))), n = norm(add(mul(x, -Math.cos(tl)), mul(e, Math.sin(tl)))), md = cross(up, n), r = o.r, S = { W: add(P, mul(up, -.165)), up, n, sp: 0, c: 0, dg: 7, h: 0, hT: 0, kk: 0, fh: 0, tw: 0, tk: null, P, x, e, m: md };
  const loc = v => rotY(-o.O.yaw, sub(v, o.O.p)), dir = v => rotY(-o.O.yaw, v), off = () => { const k = S.h + S.kk; return mul(add(mul(e, Math.sin(S.t * 83)), mul(x, .5 * Math.sin(S.t * 61 + 1))), k); }; S.t = 0;
  const ov = T => { const th = S.tw * D, f_ = norm(add(mul(S.up, Math.cos(th)), mul(S.n, -Math.sin(th)))), n_ = norm(add(mul(S.n, Math.cos(th)), mul(S.up, Math.sin(th)))), piv = sub(S.W, S.P), a_ = dot(piv, S.up), b_ = dot(piv, S.n), c_ = dot(piv, md), pw = add(add(add(add(S.P, mul(f_, a_)), mul(n_, b_)), mul(md, c_)), off()); // 真正的刀面受握把與關節限位影響，刀落定後再校正橫向的毫米差。
    if (S.tk && w.p && S.fh < .06) {
      const normal = qr(w.q,[0,0,1]);
      const adjust = clamp(.0017-dot(sub(S.P,w.p),normal),-.009,.009);
      const gain = 1-ss(.005,.06,S.fh);
      for (let j=0;j<3;j++) pw[j]+=normal[j]*adjust*gain;
    }
    T.hR = [{ t: 0, v: [...loc(pw), ...dir(f_), ...dir(n_), -.55, -.80, -.25, 1] }]; r.spx = { R: { 2: S.sp + S.c, 3: -S.sp - S.c } }; };
  const pad = k => { const a = o.bone(`f${k}3R`), b = o.bone(`f${k}2R`); return add(a, mul(sub(a, b), .42)); };
  /** 手腕往回推算：兩指的指腹正好一邊一個 */
  const fit = () => { S.c = 0; for (let i = 0; i < 9; i++) { o.solve(-1); const A_ = pad(2), B_ = pad(3), c = mul(add(A_, B_), .5), g = Math.abs(dot(sub(A_, B_), md)) - GAP; for (let j = 0; j < 3; j++) S.W[j] += P[j] - m[j] * .0007 - c[j]; S.sp -= g / .075 / 2 / D * .8 * SGN; S.sp = clamp(S.sp, -9, 9); S.g = g; } };
  const o_ = { S, open(d) { S.dg = d; S.c = d; }, on() { o.ovr = ov; o.look = null; fit(); S.c = S.dg; o.solve(-1); S.tk = run((function* () { for (;;) { S.t += E.rd; S.h += (S.hT - S.h) * Math.min(1, E.rd * 9); S.kk *= Math.exp(-E.rd * 12); const d = off(); for (let i = 0; i < 3; i++) f.O.p[i] = B0[i] + d[i] - e[i] * S.fh - x[i] * (S.recoil||0); yield { r: 0 }; } })()); }, /** 刀沿刀面加速落下，指縫合攏時急停 */ *fall(T) { S.fh = .22; for (let t = 0; t < T && !out(); t += E.rd) { S.fh = .22 * (1 - (t / T) ** 1.55); S.c = S.dg * (1 - ss(.78,1,t / T)); yield { r: 0 }; } S.fh = S.c = 0; yield { r: 0 }; }, hum(a, T) { S.h = a; S.hT = a * (T > 9 ? 1 : .25); }, kick(a) { S.kk = a; }, twist(T) { run((function* () { for (let t = 0; t < T; t += E.rd) { S.tw = 11 * ss(0, 1, t / T); yield { r: 0 }; } S.tw = 11; })()); }, off() { f.look = null; o.ovr = null; r.spx = null; if (S.tk) stop(S.tk); S.tk = null; }, p: () => P,
    // 從刀尖斜望刀根，銀線兩側同時看見兩指。停刀後只推近，不跳軸。
    edge(u) {
      const k = ss(.0, .42, u);
      const eye = add(mul(x,.363-.055*k), add(mul(md,.028-.019*k),mul(e,.14+.012*k)));
      return {p:add(P,eye), t:add(P,mul(up,-.018)), f:37, foc:P, raw:1};
    },
    /** 鏡頭：以夾住的那一點為中心（側邊、上下、往賊頭那邊） */
    cam(p, t, fv, c = {}) { const X = md[0] < 0 ? mul(md, -1) : md, L = v => add(add(add(P, mul(X, v[0])), [0, v[1], 0]), [0, 0, v[2]]); return u => { const k = Math.min(u, 4); return { p: L([p[0] + (c.m?.[0] || 0) * k, p[1] + (c.m?.[1] || 0) * k, p[2] + (c.m?.[2] || 0) * k]), t: L(t), f: fv, foc: c.foc ? o.bone('head') : P, hand: .12, raw: 1 }; }; } };
  window.PIN = { S, o, f, a, api: o_ }; return o_; }
const GAP = .032, SGN = 1;
/** 一招：沒接到，說書人就說「不對，重來」，紙一翻，從頭再講一次 */
const WO = { f: { L: .8, w: .084 } }, OOPS = ['……不對不對，我講錯了。重來。', '哎，他沒那麼慢。再講一次。'];
let pc = 0; function* piece(f, o, F) { if (++pc && window.TP && window.TP !== pc) return; for (let n = 0; ; n++) { const ok = yield* f(n); QT.off(); slow(1, 8); if (ok || out()) return; snd.play('tick', .5, { rate: .6 }); const d = tell(OOPS[n % 2]); yield* wipe(() => lay(F), .45, .4); slow(1, 99); yield { r: Math.max(.9, d - .7) }; tell(''); } }
/** 三道關共用老人的氣血與內力。寨中小卒用原班武師分飾，人物狀態每關重建。 */
const gates = [
  { title:'寨門', line:[['t1','守門刀',0,1,47],['t3','快刀',2.3,3.4,102],['t2','巡山客',-2.5,3,64]] },
  { title:'演武坪', line:[['g1','長棍',-1.6,1.8,131],['t2','重刀',1.8,2.1,85],['t1','伏刀手',.2,4,50]] },
  { title:'聚義堂', line:[['f3','寨主',0,2.2,205],['t3','左護衛',-2.4,1,69],['t1','右護衛',2.4,1,62]] }
];
function* raid(i, units, old, F, elder) {
  if (out() || window.TP > 0 || window.TP<0 && i) return;
  const story = S, before = {...B}, {title,line} = gates[i];
  const entry = {...elder, items:{...elder.items}, fl:{...elder.fl}};
  const o = P.old, priorSet = o.set, priorBack=o.back;
  const clearStage = () => {
    for (const f of B.U) stop(f.task);
    for (const p of [o,...F]) {
      stop(p.go_); p.go_=null; p.rate=1; p.ghost=true; p.lookW=1;
      p.pre=p.palm=p.look=p.fxA=p.others=null; p.lbT=0;
    }
    lay(F);
    for (const {pw,d} of Object.values(units)) pw.take(d.w==='pole'?'pole':'dao',d.w==='pole'?{mode:'two'}:d.wo);
  };
  try {
    setS(elder);
    o.set={...priorSet,run:'r_02'};
    for (let retry=0; !out(); retry++) {
      if (retry) {
        Object.assign(elder,entry,{items:{...entry.items},fl:{...entry.fl}});
        yield* wipe(null);
      }
      lay(F); old(0,-1.2);
      const hero=mkHero(o); hero.n='斗笠客';
      const foes=line.map(([k,n,x,z,hp])=>{
        // 「一掌破陣」只有開場站位不同，擊飛、撞倒仍由實戰判定。
        if(window.TP===-3&&k==='t2'){x=.04;z=2.83;}
        const f=units[k];
        guard(f.pw,x,z,yawTo(A(x,z),A(0,-1.2)));
        return {...f,n,hp,hpM:hp,spd:k==='g1'||k==='f3'||k==='t3'?182:f.spd,
          d:{...f.d,n,lv:i+2,exp:0,iron:0,combo:null,taunt:null,rd:.36,nim:.14}};
      });
      shotOf([-.62,1.71,-3.5],[.21,1.38,1.2],51,{m:[.02,.02,.38],foc:pel(o)});
      snd.entry(i);
      yield {r:1.12};
      if (out()) break;
      let first=true;
      const result=yield* battle({
        U:[hero,...foes],c:[IS.O[0],IS.O[2]],r:6.4,first:window.TP===-2?'t3':'boy',
        tale:1,gate:i,title,noGasp:1,noGd:i===0,
        *tut(k,b,mv){
          if (k==='hero' && first) {
            H.hint(['按住<em>掌</em>，滑選部位再放開','左手走位，繞開他護住的地方','先拆護衛，或直取<em>寨主</em>'][i]);
            if(window.TP===-1||window.TP===-3){
              b.sk=window.TP===-1?'turn':'inch';
              H.hint(window.TP===-1?'按<em>掌</em>，切到背門':'對準守門刀，按<em>掌</em>把他打向後排');
            }
            first=false;
          } else if (k==='foe' && (mv.low || !i)) H.hint(mv.low?'紅圈只可<em>閃</em>':'收圈時<em>擋</em>、點<em>閃</em>或左右滑步');
        },
        *mid(){ H.hint(''); if(out()) return 'skip'; }
      });
      clearStage(); H.mode('cine'); slow(1,99);
      if (result!=='lose') break;
      yield {r:.45};
    }
  } finally {
    setS(story); o.set=priorSet; o.back=priorBack;
    for (const k of Object.keys(B)) if (!(k in before)) delete B[k];
    Object.assign(B,before);
  }
}
export function* tale() {
  let broken=null;
  const b = P.boy, o = P.old, on = E.L.map(p => [p, p.on]), md = [[...G.sunC], G.fog, G.dim, G.look, G.kl], BN = K.BND.on, ns = o.r.hat, sun0 = [...U.uSun.value]; /* 圖沒抓到（網路斷了一下）：再試一次，還是不行就先不演，遊戲不准停住 */ let got = yield IS.load().then(() => 1, () => 0); if (!got) { yield { r: 1.2 }; got = yield IS.load().then(() => 1, () => 0); } if (!got) { S.fl.tale = 1; return; } H.black(1, .5); yield { r: .55 }; H.sayEnd(); H.hint(''); H.mode('cine'); if (BN) K.bundleOff();
  pc = 0;
  const elder=Object.assign(fresh(),{exhibition:1,lv:8,atk:42,def:10,spd:152,hp:240,hpM:240,qi:5,hits:6,
    known:['step','push','sink','side','rise','chop','inch','turn','spin']});
  const q = {}, units = {}; for (const k of ['t1', 't3', 'g1', 't2', 'f3']) { const f = yield K.mkFoe(k, k); units[k] = f; q[k] = f.pw; f.pw.gd = f.d.idle; if (k === 'f3') WO.f = f.d.wo; f.pw.fxA = null; f.pw.take(f.d.w === 'pole' ? 'pole' : 'dao', f.d.w === 'pole' ? { mode: 'two' } : f.d.wo); } const F = Object.values(q);
  for (const [p] of on) p.show(false); lay(F); IS.enter(); K.mood([3.4, 3.2, 3.0], .0001, .92, .8, .7); U.uSunC.value = [3.4, 3.2, 3.0]; for (let i = 0; i < 3; i++) U.uSun.value[i] = [-.42, .74, -.52][i]; G.inkH = 1; K.U_ink(1); G.inkP = 1; document.body.classList.add('tale'); K.bgm('fight', { v: .5 }); const C = IS.set();
  const old = (x, z, y = 0) => { o.show(true); o.r.hat = 1; o.take(null); o.ghost = true; o.look = null; o.x = { fL: 'rel', fR: 'rel' }; o.lbT = 0; o.pre = o.palm = null; o.put(A(x, z), y); o.idle = 'i_back'; o.rest(1); o.C.face.set('calm', 1, 99); return o; }, go = (n, x, z, y = 0, r = {}) => o.play(n, { O: { p: A(x, z), yaw: y }, yaw: y, t: 0, k: .16, rate: 1, ...r });
  try {
    // ---------- 開場：一張白紙，一筆一筆長出山、寨子、三十六個人 ----------
    if (window.TP !== undefined) { G.inkP = 0; H.black(0, .1); old(0, 0); C.cu.uK.value.x=.25; } else { old(0, -9.5); for (const [k, x, z] of [['t1', -2.5, 3.0], ['t3', 2.3, 3.4], ['g1', -1.2, 5.2], ['t2', 1.5, 5.6]]) guard(q[k], x, z, 180 + (x > 0 ? 12 : -12)); guard(q.f3, 0, 7.4, 180, 'f_hip'); C.cu.uK.value.x = .25;
    shotOf([.0, 2.2, -14.2], [0, 6.2, 8], 62, { m: [0, .10, .22], n: [0, -.12, 0], foc: A(0, -9), hand: .2 }); H.black(0, .5); H.place('說書', '說書人的故事'); run((function* () { yield { r: .9 }; snd.play('gust', .5, { rate: .5 }); for (let t = 0; t < 3.0; t += E.rd) { G.inkP = 1 - t / 3.0; yield { r: 0 }; } G.inkP = 0; })()); yield { r: 2.4 };
    const wk = run(walk(o, A(0, 0)[0], A(0, -1.2)[2], 1.0, { yaw: 0, max: 14, ghost: 1, idle: 'i_back', r: .01 })); let d = tell('話說三十年前，黑風嶺上，三十六把刀。'); yield { r: d + .5 };
    shotOf([-.9, .42, 2.0], [.12, 1.35, -6.0], 40, { m: [.05, 0, -.05], foc: pel(o), hand: .5 }); d = tell('上山的，就一個人。一頂斗笠，兩隻空手。'); yield { r: d + .4 };
    if (!out()) { shotOf([.55, 1.25, 5.3], [0, 1.62, 7.4], 34, { m: [0, .01, .04], foc: pel(q.f3) }); q.f3.C.face.set('sneer', 1, 9); d = tell('賊頭問他：「你的刀呢？」'); yield { r: d + .35 }; }
    stop(wk); if (!out()) { old(0, -1.2); cut(u => { const h = o.bone('head'); return { p: [h[0] - .50, h[1] - .16, h[2] + 1.02 - u * .03], t: [h[0], h[1] - .01, h[2]], f: 34, foc: h, hand: .3, raw: 1 }; }, { k: 0 }); d = tell('他說：「不用。」'); yield { r: d + .5 }; } tell(''); }
    yield* raid(0,units,old,F,elder);
    // ---------- 一、讓 ----------
    yield* piece(function* (n) {
      if (out()) return 1;
      const f = q.t3, priorLook = o.lookW, priorF=f.lookW;
      lay(F); old(0, 0);
      const a = atk(f, 'diag', A(.105, .355, 1.28), 180, 1.05, 0);
      blade(f, a, .5);
      guardRest(['t1', 't2'], [[-2.9, 3.6], [2.8, 4.0]]);
      // 第一刀讓觀眾先看見背在身後的手。始終看肩，眼睛不追刀尖。
      shotOf([-1.02, 1.28, -1.67], [.07, 1.17, .54], 50, {m:[.045,0,.06]});
      if (!n) tell('頭一個人，連砍三刀。他兩隻手，還背在後面。');
      o.look = () => f.bone('uarmR');
      o.lookW = .40;
      try {
        yield until(f, a.n, a.tc - .46); go('o_slip',0,0);
        yield until(o,'o_slip',.12);
        if (!(yield* QT.ask('left', { w:'讓', t:'往左一讓', T:n ? 4 : 3.2, slow:.035 }))) return 0;
        slow(1,40); f.C.face.set('glare',1,13);
        yield until(o,'o_slip',.44);
        snd.play('blade',.7); slow(.38,40); yield {r:.23}; slow(1,10);
        yield until(o,'o_slip',.80);
        if (out()) return 1;
        // 第二刀從眼前掠過。固定在原側，讓刀穿越畫面而非鏡頭追刀。
        const c = atk(f,'backhand',A(.14,.42,1.26),180,.54,.215);
        blade(f,c,.13,{life:.095});
        shotOf([-1.65,1.21,.90],[-.04,1.24,.35],42,{foc:o.head(),orb:0});
        yield until(o,'o_slip',1.10);
        if (!(yield* QT.ask('right',{w:'讓',t:'往右一讓',T:3.2,slow:.035}))) return 0;
        tell(''); f.C.face.set('strain',.83,12); slow(1,40);
        // 先落在眼神，刀尖才入鏡。用刀的相位控制放慢與放行，低幀率仍能看見擦過。
        yield until(f,c.n,c.tc-.092);
        if(out()) return 1;
        o.C.face.set('focus',.83,12);
        cut(()=>{
          const h=o.zone('face'), w=ss(c.tc-.08,c.tc+.036,f.m.t);
          const point=add(h,[0,-.006,.04]);
          return {p:add(point,[-.69+.052*w,-.062,.27-.048*w]),t:point,
            f:38,foc:h,foc2:f.tipE(),dof:.08,hand:.025,raw:1};
        },{k:0});
        slow(.24,90);
        yield until(f,c.n,c.tc-.013);
        snd.play('blade',.59,{rate:.81}); slow(.050,95);
        yield until(f,c.n,c.tc+.031);
        slow(1,20); yield until(o,'o_slip',1.52);
        if (out()) return 1;
        // 末刀回到側面全身，露出雙腳和兩個人相反的重心。
        const e = atk(f,'wrap',A(-.35,-.132,1.22),180,.66,.26);
        f.m.edgeDrop={tc:e.tc,depth:.066}; blade(f,e,.08,{row:0,life:.09});
        shotOf([-4.73,.73,-.56],[-.10,.93,.19],50,{m:[.11,.036,.11],orb:0});
        yield until(o,'o_slip',1.98);
        if (!(yield* QT.ask('down',{w:'讓',t:'往後仰',T:3.2,slow:.03}))) return 0;
        slow(.8,40); yield until(f,e.n,e.tc-.09);
        f.C.face.set('surprise',.86,13);
        snd.play('blade',.84,{rate:.9}); slow(.20,60);
        yield until(f,e.n,e.tc-.049);
        if(out()) return 1;
        cut(()=>{
          const h=o.zone('face'), w=ss(e.tc-.05,e.tc+.046,f.m.t);
          const point=add(h,[0,.048,.037]);
          return {p:add(point,[-1.08+.08*w,-.145,.22-.10*w]),t:point,
            f:39,foc:h,foc2:f.tipE(),dof:.065,hand:.03,raw:1};
        },{k:0});
        slow(.105,80);
        yield until(f,e.n,e.tc+.055);
        if (out()) return 1;
        // 刀出畫，反打刀手。留在同一側，視線先落空再往下找人。
        f.look=()=>o.head(); f.lookW=.79;
        f.C.face.set('shock',.94,10);
        cut(u=>{
          const h=f.zone('face'), w=ss(0,.48,u);
          return {p:add(h,[-.42+.07*w,-.16,-.69+.09*w]),t:add(h,[0,-.028,-.032]),
            f:39,foc:h,dof:.11,hand:.035,raw:1};
        },{k:0});
        slow(.34,35);
        yield until(f,e.n,e.tc+.225);
        if(out()) return 1;
        // 不曾中掌就不飛出去。刀手扭腰收刀，老人從畫面下方起身，最後才回看他。
        slow(.75,18); snd.play('cloth2',.47);
        o.lookW=.6; o.look=()=>f.head();
        cut(u=>{
          const h=o.head(), w=ss(0,.84,u);
          const point=add(h,[0,-.19+.105*w,.071]);
          return {p:add(point,[-1.66+.78*w,-.25+.14*w,.62+.14*w]),
            t:point,f:42-4*w,foc:h,dof:.085,hand:.03,raw:1};
        },{k:0});
        yield until(o,'o_slip',2.74);
        o.C.face.set('content',.28,5); f.C.face.set('strain',.58,5);
        slow(1,14);
        yield {r:.48};
        return 1;
      } finally { o.look=null; o.lookW=priorLook; f.look=null; f.lookW=priorF; }
    },o,F); tell('');
    yield* raid(1,units,old,F,elder);
    // ---------- 二、借 ----------
    yield* piece(function* (n) {
      if (out()) return 1; const g = q.g1, t = q.t1; lay(F); old(0, 0); const pt = A(-.05, .55, 1.25), al = spotOf(g, 'jab', pt, 180), s = A(.0, 0); guard(t, -.95, -3.0, 14, 'f_guard'); t.show(false); /* 第一個鏡頭就站在他旁邊，先別入鏡 */ g.show(true); g.ghost = true; g.put([al.s[0], 0, al.s[2] + 2.9], 180); g.C.face.set('yell', 1, 9); g.go(4.2, .05); g.v = 4.2; run(walk(g, al.s[0], al.s[2], 4.4, { run: 1, ghost: 1, max: 1.2, near: .22, end: 0, r: .01 }));
      shotOf([-1.75, 1.55, -2.7], [.08, 1.14, .8], 50, { m: [.05, 0, .04], foc: A(0, 0, 1) }); if (!n) tell('一根長棍捅過來。他搭了一下，送去給旁邊的人。'); yield () => out() || Math.hypot(g.p[0] - al.s[0], g.p[2] - al.s[2]) < .30; const a = atk(g, 'jab', pt, 180, .42, .16); g.m.to = a.tc; go('o_lead', 0, 0, 0, { t: 0, k: .10 });
      // 棍尖抵近時，掌根從上往下搭棍。借勢改向才放手。
      o.pre = pw => {
        if (pw.m?.n !== 'o_lead' || g.m?.n !== 'l_jab') { pw.pre = pw.palm = null; return; }
        const w=ss(.27,.405,pw.m.t);
        pw.palm={R:{w,c:add(g.tip(-.95),[0,.022,0]),n:[0,-1,0],f:[0,0,1],e:[-.86,-.4,-.2]}};
      }; yield until(o, 'o_lead', .24);
      if (!(yield* QT.ask('right', { w: '借', t: '搭上去，往右一帶', T: n ? 4 : 3.2, slow: .035 }))) { o.pre=o.palm=null; return 0; } slow(1, 40); g.C.face.set('surprise',.78,12); yield until(g, a.n, a.tc); snd.play('cloth', .9); snd.play('tock', .7); tell(''); const rest=o.palmAt('R');
      E.mark?.('搭棍',1);
      slow(.16,65);
      cut(u=>({p:add(rest,[-.91,.36,.38-.19*u]),t:add(rest,[0,.065,.04]),f:41,foc:rest,raw:1}),{k:0});
      yield {r:.62};
      if(out()){o.pre=o.palm=null;return 1;}
      slow(.55,30);
      const hd=IS.trace(()=>o.palmAt('R'),.22,{row:0,life:.6});
      IS.splat(o.palmAt('R'), .5, { T: .6 }); t.show(true); shotOf([.95, 2.0, -6.5], [-.42, .92, -1.2], 44, { m: [-.05, .02, -.12], n: [-.16, 0, -.1], u: 3 });
      o.pre=o.palm=null; const G0 = pel(g), y = yawTo(G0, A(-.88, 0, -.4)); g.play('r_pushb', { yaw: y, t: .42, k: .14, to: 2.55, rate: 1.05 }); g.C.face.set('shock', 1, 9); const O0 = [...g.O.p]; run((function* () { for (let u = 0; u < .8; u += E.d) { if (out()) return; const e = ss(0, .8, u), fv = fwd(y); g.O.p[0] = O0[0] + fv[0] * .55 * e; g.O.p[2] = O0[2] + fv[2] * .55 * e; yield; } })()); yield until(o, 'o_lead', .98); IS.lift(hd); name('借', '借力打力'); yield () => out() || Math.hypot(g.tip(-1)[0] - pel(t)[0], g.tip(-1)[2] - pel(t)[2]) < .42 || Math.hypot(pel(g)[0] - pel(t)[0], pel(g)[2] - pel(t)[2]) < 1.15 || o.m?.t > 1.35; snd.play('pak2', 1); snd.play('tock2', 1); shake(.03, .3); buzz(50); neg(.07); { const c = pel(t); inkHit([c[0], 1.1, c[2] + .1], 1); hurl(t, 'r_fly', 14, 186, 1.9, .5, .8); } slow(.22, 50); yield { r: .5 }; slow(1, 8); yield 1.15; return 1; }, o, F); tell('');
    // ---------- 三、拂 ----------
    yield* piece(function* (n) {
      if (out()) return 1; const t = q.t1, L = { n: 'f_leap', tc: 1.72 }; lay(F); old(0, 0); const pt = A(-.645, .63, 1.72), al = ST.align(t, L, pt, 180, 0); t.show(true); t.ghost = true; t.C.face.set('yell', 1, 9); t.play('f_leap', { O: al.O, t: .62, k: 0, rate: 1, to:1.747 }); blade(t, L, .5, { a: .35, b: .02 }); guardRest(['t2', 'g1'], [[3.0, 4.6], [-3.2, 4.2]]);
      const Y0 = 1.25, lift = run((function* () { while (!out() && t.m?.n === 'f_leap' && t.m.t < 1.75) { const u = clamp((t.m.t - .95) / .80); t.O.p[1] = Y0 * ss(0, .45, u) * (1 - .62 * ss(.55, 1, u)); yield; } })()); shotOf([.62, .30, -2.05], [-.16, 1.75, 1.3], 62, { m: [0, 0, .10], foc: A(0, 0, 1.2) }); if (!n) tell('上面跳下來一個。他袖子一拂，人就回去了。'); yield until(t, 'f_leap', 1.18); go('o_sleeve', 0, 0); yield until(o, 'o_sleeve', .34);
      if (!(yield* QT.ask('up', { w: '拂', t: '往上一拂', T: n ? 4 : 3.2, slow: .035 }))) { stop(lift); return 0; } slow(1, 50); t.C.face.set('panic',.84,10); yield until(o, 'o_sleeve', .44); const s = null; IS.stroke(u => A(1.55 * Math.cos(3.1416 * u) - .1, 1.15 - .25 * Math.sin(3.1416 * u), .45 + 2.35 * Math.pow(u, 1.4) + .25 * Math.sin(3.1416 * u)), .85, { T: .15, life: 1.5, row: 0 }); yield until(t, 'f_leap', 1.747); stop(lift); snd.play('gust', 1.1, { rate: 1.3 }); snd.play('cloth2', 1, { rate: .8 }); snd.play('thump', 1); shake(.035, .35); buzz(60); neg(.08); const hp = o.palmAt('R'); IS.splat(hp, 1.5, { T: .9 }); IS.burst(hp, 10, .4, 5.5, { T: .9, d: [0, 3, 3.5] }); hurl(t, 'r_fly', 180, -4, 9.5, 4.4, 1.35, { t: .10, to: 1.6 }); slow(.16, 60); yield { r: .15 }; name('拂', '一袖清風'); yield { r: .55 }; slow(.8, 8); yield .85; slow(1, 9); yield .6; return 1; }, o, F); tell('');
    // ---------- 四、踏 ----------
    yield* piece(function* (n) {
      if (out()) return 1; const a = q.t3, c = q.t1; lay(F); old(0, 0); const go2 = (f, x, dr) => { f.show(true); f.ghost = true; const mv = MV('low'), al = ST.align(f, mv, A(x * .12, .18, .35), dr, 0); f.C.face.set('yell', 1, 9); f.play(mv.n, { O: al.O, t: mv.tc - .98, k: 0, rate: 1 }); blade(f, mv, .42, { row: 1 }); return mv; }; const m1 = go2(a, 1, 180 + 34); go2(c, -1, 180 - 34); guardRest(['g1'], [[.2, 6.4]]);
      IS.sun(-4, 26, .165); shotOf([.42, .30, -3.55], [.06, 1.85, 1.0], 61, { m: [0, 0, .05], foc: A(0, 0, 1.2) }); if (!n) tell('兩把刀，掃他的腳。他從人家頭上走過去了。'); yield until(a, m1.n, m1.tc - .42); go('o_leap', 0, 0); yield until(o, 'o_leap', .22);
      if (!(yield* QT.ask('tap', { w: '踏', t: '刀到腳邊，按', T: n ? 4 : 3.0, slow: .03 }))) return 0; slow(1, 50); a.C.face.set('huh',.9,10); c.C.face.set('surprise',.86,13);
      shotOf([1.65,.15,-1.2], [0,.42,.30], 48, { n:[0,.50,0] });
      snd.play('whoosh2', 1); IS.splat(A(0, .05, .012), 1.3, { g: 1, T: 90 }); IS.burst(A(0, .05, .1), 8, .35, 3, { T: .8 }); const s = IS.trace(() => { const h = pel(o); return [h[0], h[1] - .75, h[2]]; }, .13, { row: 1, life: .8 }); yield until(o, 'o_leap', .60); shotOf([.48,.34,-3.4], [.06,1.9,1], 61, {m:[0,.04,.09]}); snd.play('clang', .6); slow(.10, 50); name('踏', '踏雪無痕'); yield { r: .85 }; slow(1, 7); yield until(o, 'o_leap', 1.02); IS.lift(s); IS.sun();
      // 落在他們背後，一人一指
      shotOf([-1.9, .85, 4.4], [.05, .95, 1.9], 52, { m: [.06, 0, -.04], foc: A(0, 3, 1) }); yield until(o, 'o_leap', 1.40); snd.play('step', .9); IS.splat(A(0, 3.1, .012), 1.6, { g: 1, T: 90 }); IS.burst(A(0, 3.1, .1), 8, .4, 2.6, { T: .9, sm: 1 }); yield until(o, 'o_leap', 1.62); for (const [f, sx] of [[a, 1], [c, -1]]) { const p = pel(f), h = [p[0], 1.2, p[2]]; IS.stroke(u => [lerp(o.palmAt('R')[0], h[0], u), lerp(1.05, h[1], u) + Math.sin(u * 3.14) * .1, lerp(o.palmAt('R')[2], h[2], u)], .30, { T: .10, life: .6, row: 2 }); hurl(f, 'r_pushb', 180 + sx * 10, 180, .6, .04, .6, { t: .62, to: 2.5 }); } snd.play('pak1', .9); snd.play('pak3', .7); shake(.02, .25); buzz(40); slow(.3, 50); yield { r: .35 }; slow(1, 8); yield 1.1; return 1; }, o, F); tell('');
    // ---------- 五、靠 ----------
    yield* piece(function* (n) {
      if (out()) return 1; const t = q.t2; lay(F); old(0, 0); t.take(null); const mv = MV('bash'), al = ST.align(t, mv, A(.18, .884, 1.02), 250, 0); t.show(true); t.ghost = true; t.C.face.set('yell', 1, 12); t.put([al.s[0], 0, al.s[2] + 4.2], 180); t.go(5, .05); t.v = 4.6; run(walk(t, al.s[0], al.s[2], 5.0, { run: 1, ghost: 1, max: 1.5, near: .25, end: 0, r: .01 })); const st = run((function* () { while (!out() && !t.m) { snd.play('thump', .5, { rate: .7 }); shake(.008, .12); yield .27; } })());
      shotOf([-1.25, 1.35, -2.5], [.02, 1.05, 1.6], 50, { m: [0, 0, .05], foc: A(0, 0, 1) }); if (!n) tell('最壯的那個撞上來。撞到一座山。'); yield () => out() || Math.hypot(t.p[0] - al.s[0], t.p[2] - al.s[2]) < .34; const a = atk(t, 'bash', A(.18, .884, 1.02), 250, .52, .14); stop(st); go('o_lean', 0, 0, 0, { k: .08 }); shotOf([-2.7, .82, .75], [.05, .92, .75], 50, { m: [.12, 0, 0], foc: A(0, .5, 1) }); yield until(o, 'o_lean', .19);
      if (!(yield* QT.ask('ring', { w: '靠', t: '圈收到底，按', T: n ? 2.6 : 2.1, slow: .03 }))) return 0;
      tell('');
      // 進步抬膝，鏡頭在落腳前抵達。震腳與撞肩只差一個短拍。
      slow(.39,90);
      E.mark?.('進步',1);
      const sole=A(-.044,.74,.068);
      cut(u=>({p:add(sole,[-.91,.088,-.33+.17*u]),t:add(sole,[0,.106-.072*ss(0,.33,u),-.035]),
        f:43,foc:sole,raw:1}),{k:0});
      yield until(o,'o_lean',.414);
      if(out())return 1;
      E.mark?.('震腳',1);
      snd.play('step',.92,{rate:.8}); snd.play('weight',.63,{wet:.16});
      snd.play('grit',.62,{at:.018}); shake(.006,.085);
      IS.burst(sole,9,.045,1.45,{T:.31,sm:1});
      yield until(o,'o_lean',.449);
      if(out())return 1;
      const shoulder=()=>mul(add(o.bone('uarmR'),t.bone('uarmL')),.5);
      cut(u=>{
        const h=shoulder(), k=ss(.045,.38,u), focus=add(h,mul(sub(t.zone('face'),h),.14+.36*k));
        return {p:add(focus,[-1.49+.16*k,-.105,1.12+.06*k]),t:focus,f:42,foc:h,foc2:t.head(),raw:1};
      },{k:0});
      o.m.to=.508; t.m.to=a.tc-.018;
      slow(.85,62); yield until(o,'o_lean',.49);
      if(out())return 1;
      const h=shoulder();
      E.mark?.('貼靠',1);
      t.C.face.set('gasp',1,42);o.C.face.set('focus',.85,22);
      snd.contact('chest',3); shake(.017,.11); buzz(70);
      const victim=t.m;
      slow(.25,90);
      // 肩背壓住胸，胸椎和頭先後卸力，最後拔腳。
      try {
        for(let a=0;a<.32&&!out();a+=E.rd){
          const k=ss(0,.14,a), neck=ss(.054,.28,a);
          t.fxA={sp:[-7*k,-12*k,5*k],hd:[8*neck,13*neck,-3*neck],rp:[0,-.032*k,-.036*k]};
          yield {r:0};
        }
      } finally {t.fxA=null;}
      if(out()||t.m!==victim)return 1;
      o.m.to=1.56;
      IS.burst(h,9,.23,4.5,{T:.62,d:[0,1.3,4]});
      inkHit([h[0],0,h[2]-.5],1.32);
      hurl(t,'r_fly',180,2,12.7,1.47,.91,{t:.10,to:1.5,rate:1.26});
      snd.play('fw3',.57);
      E.mark?.('離地',1);
      slow(.34,60);yield {r:.075};
      // 先讓人飛出貼身鏡，再沿發力方向看清腳離地和撞寨門的落點。
      const flight=t.m;
      cut(u=>{
        const k=ss(0,.48,u),h=pel(t),aim=add(h,[0,.21,0]);
        return {p:add(h,[-2.59-.55*k,-.72,-1.66-.79*k]),t:aim,f:51,foc:h,raw:1};
      },{k:0});
      slow(.58,40);
      yield until(t,'r_fly',.41);
      if(out()||t.m!==flight)return 1;
      name('靠','鐵山靠');
      slow(.96,14);
      shotOf([1.38,1.24,-1.84],[.1,1.57,9],47,{m:[0,-.19,.77],foc:A(0,12,1)});
      yield until(t,'r_fly',1.16);
      if(out())return 1;
      snd.play('crack2', 1); snd.play('boom', .7); shake(.05, .5); C.fort.forEach((m, i) => run((function* () { const d = Math.abs(i - 4); yield d * .04; for (let t_ = 0; t_ < 1.1; t_ += E.d) { m.u.uR.value = Math.sin(t_ * 24) * .05 * Math.exp(-t_ * 4) / (1 + d * .6); yield; } m.u.uR.value = 0; })())); IS.burst(A(.3, 16.5, 2), 12, 1.4, 5, { T: 1.2, sm: 1 }); IS.splat(A(.3, 16.2, 2.2), 4.5, { T: 1.1 }); slow(1, 9); yield .75; t.take('dao',units.t2.d.wo); return 1; }, o, F); tell('');
    yield* raid(2,units,old,F,elder);
    // ---------- 六、夾：刀落下來 → 兩指一合 → 刀停住發抖 → 斷鋼、落地、退步 ----------
    yield* piece(function* (n) {
      if (out()) return 1; const f = q.f3; lay(F); old(0, 0); const a = { n: 'c_pin', tc: .80 }; f.show(true); f.play('c_pin', { O: { p: A(0, 1.3), yaw: 180 }, t: 0, k: 0 }); f.m.rate = .8; f.C.face.set('rage', 1, 12);
      const P0 = pinch(o, f, a, A(-.085, .50, 1.56)); blade(f, a, .7, { row: 0, a: .30, b: -.16, red: 1 }); shotOf([.85, 1.05, -1.7], [-.08, 1.62, .9], 54, { m: [0, 0, .06], foc: A(0, 0, 1.4) }); if (!n) tell('賊頭的大刀劈下來。停在兩根手指中間。'); yield until(f, a.n, a.tc - .30); go('o_pinch', 0, 0); o.x = { fL: 'rel', fR: [.56, .025, .035, .69, .73, .02] }; P0.open(9); yield until(o, 'o_pinch', .10);
      if (!(yield* QT.ask('tap', { w: '夾', t: '刀到眼前，按', T: n ? 4 : 2.8, slow: .025 }))) { P0.off(); return 0; }
      // 特寫一：刀刃掉進張開的兩指中間
      f.m.t = a.tc; f.m.rate = 0; o.m.t = .6; o.m.rate = 0; P0.on(); cut(P0.edge, { k: 0 }); slow(.42, 99); snd.play('whoosh2', .64, { rate: .64 }); yield* P0.fall(.42); if (out()) { P0.off(); return 1; }
      // 一合：刀停了
      slow(1, 99); snd.play('tick', 1, { rate: .55 }); snd.play('steel', 1, { rate: 1.5 }); snd.play('thump', .5, { rate: 1.3 }); buzz(45); shake(.003, .09); P0.hum(.0019, 1);
      f.look = P0.p; f.C.face.set('surprise', .96, 18);
      // 鏡頭跟著情緒換，不讓連按速度決定剪接點。
      tell('');
      E.mark?.('停刃',1);
      yield {r:1.08};
      if(out()){P0.off();return 1;}
      cut(near2(f,P0.p()),{k:0});
      yield {r:.64};
      f.look=o; f.C.face.set('worry',.94,8);
      yield {r:.65};
      if(out()){P0.off();return 1;}
      cut(P0.cam([.34,-.04,.66],[.02,-.02,-.15],42,{foc:1,m:[0,0,-.012]}),{k:0});
      o.C.face.set('calm',1,9); f.C.face.set('grit',.86,9);
      P0.hum(.0013,99);
      yield {r:.68};
      if(out()){P0.off();return 1;}
      yield* QT.mash({n:9,w:'夾',t:'連著按，別鬆手',
        each:p=>{f.C.face.set(p>.72?'panic':p>.34?'strain':'grit',.92,12);},
        hit:()=>{P0.kick(.0027);snd.play('tick',.25,{rate:.94+R()*.21});}});
      if(out()){P0.off();return 1;}
      P0.hum(0,0);
      const pivot=P0.p(), S0=P0.S;
      // 側看刀面、兩指、刀環。擰腕後仍留在同一鏡位看斷口張開。
      const view=add(pivot,add(mul(S0.m,.56),add(mul(S0.x,.34),mul(S0.e,.22))));
      cut(u=>({p:view,t:add(pivot,mul(S0.x,-.058)),f:39-1.7*ss(0,1.2,u),foc:pivot,raw:1}),{k:0});
      E.mark?.('擰腕',1);
      yield {r:.42};
      if(out()){P0.off();return 1;}
      P0.twist(.31); snd.play('steel',.36,{rate:.61,wet:.16});
      yield {r:.34};
      if(out()){P0.off();return 1;}
      broken=splitDao(f);
      E.mark?.('斷刃',1);
      snd.play('snapSteel',.9,{wet:.25}); buzz(40);
      f.C.face.set('shock',1,8); f.look=P0.p;
      for(let a=0;a<.86&&!out();a+=E.rd){
        const k=ss(0,.21,a);
        S0.fh=.068*k+.016*ss(.24,.83,a);
        S0.recoil=.067*k;
        broken.hold(k);
        yield {r:0};
      }
      if(out()){P0.off();return 1;}
      cut(near2(f,pivot),{k:0});
      f.C.face.set('panic',1,10);
      yield {r:.81};
      if(out()){P0.off();return 1;}
      P0.off();
      o.m.rate=1; o.m.t=.6; o.x={fR:[.24,.11,.14,.38,.45,.12]};
      f.m.rate=1; f.look=()=>broken.tip();
      E.mark?.('鬆指',1);
      // 用固定地平線接住斷刃。末段停在落點，讓餘音說完。
      cut(u=>{
        const k=ss(.045,.85,u), q=broken.tip();
        const aim=[q[0]-.022,Math.max(.115,q[1]-.06*(1-k)),q[2]];
        return {p:add(aim,[.95-.43*k,-.04+.17*k,-.11-.56*k]),t:aim,f:44-6*k,foc:q,raw:1};
      },{k:0});
      snd.play('whoosh',.33,{rate:1.32,pan:-.21});
      let bounce=0;
      for(let a=0;a<1.58&&!out();a+=E.rd){
        const b=broken.fall(a*.72);
        if(b>0&&!bounce){
          bounce=1; E.mark?.('斷刃落地',1);
          snd.play('shard',.76,{pan:-.19});
          const h=broken.tip(); IS.burst([h[0],.022,h[2]],4,.035,.72,{T:.29,sm:1});
        }
        if(b>.187&&bounce===1){bounce=2;snd.play('shard',.28,{rate:1.28,pan:-.25});}
        yield {r:0};
      }
      if(out())return 1;
      // 壯漢蹌踉，半截刀仍在手裡。老人收指，地上留著斷刃。
      shotOf([2.69,.69,-.39],[-.04,1.04,.92],56,{m:[.11,.08,.07],foc:pel(f),hand:.08});
      f.look=o; f.C.face.set('worry',.94,10);
      f.play('r_back',{yaw:180,t:.12,to:1.35,k:.23,rate:.93});
      snd.play('step',.68,{at:.19});snd.play('cloth2',.52);
      name('夾','二指禪');
      yield {r:1.37};
      return 1; }, o, F); tell('');
    // ---------- 最後：三十六個人一起上。一掌 ----------
    if (!out() && (!window.TP || window.TP > 6)) { yield* palm(o, q, F, C); yield* epi(o, C); }
  } finally {
    broken?.restore();
    QT.off(); tell(''); H.sayEnd(); slow(1, 99); G.inkH = 0; G.inkP = 0; K.U_ink(0); IS.leave(); lay(F); for (const f of F) { stop(f.go_); f.go_=null; f.ghost = false; f.fxA = null; f.O.p[1] = 0; } o.pre = o.palm = null; o.lbT = 0; o.ghost = false; document.body.classList.remove('tale'); for (let i = 0; i < 3; i++) U.uSun.value[i] = sun0[i]; for (const [p, v] of on) p.show(v); [G.sunC, G.fog, G.dim, G.look, G.kl] = md; U.uSunC.value = [...md[0]]; o.look = null; }
  S.fl.tale = 1; K.folk(); if (BN) K.bundleOn('plant');
  function guardRest(L, at) { L.forEach((k, i) => guard(q[k], at[i][0], at[i][1], yawTo(A(...at[i]), A(0, 0)))); }
}
const near2 = (f, point) => u => {
  const h = f.bone('head'), k = ss(0,.65,u);
  const v = norm(add(norm(sub(point,h)), [.45,0,0]));
  const p = add(h,mul(v,.74-.105*k));
  p[1] = h[1]-.036;
  return { p, t:add(h,[0,.035,0]), f:39, foc:h, raw:1 };
};
/** 一掌：負手 → 跨步 → 按實 → 靜 → 發勁 → 地裂到山、山崩 → 掌印 */
// 先讓左右兩把刀包抄，持棍的和寨主落在後排。保留手臂和刀尖的餘量。
function closeIn(o, F) {
  const center=A(0,0);
  const lanes=[[0,1.84,1.56],[.23,1.94,1.35],[.39,2.58,1.08],[.17,2.09,1.37],[.56,3.06,1.10]];
  F.forEach((p,i)=>{
    const [wait,stopAt,pace]=lanes[i], v=norm(sub(p.p,center));
    p.look=o;
    p.go_=run((function* () {
      if(wait) yield wait;
      if(out())return;
      const q=add(center,mul(v,stopAt));
      yield* walk(p,q[0],q[2],pace,{near:.085,ghost:1,max:2.6,idle:p.gd});
    })());
  });
}

// 前排兩刀在掌落前剛好出手。人越遠，越晚被掌風捲到。
function closeBlades(q) {
  for(const [p,id,delay] of [[q.t1,'chop',0],[q.t3,'diag',.14]]) {
    const mv=MV(id), yaw=yawTo(pel(p),A(0,0));
    stop(p.go_);
    p.go_=run((function* () {
      if(delay)yield delay;
      if(out())return;
      const t=Math.max(mv.t0,mv.tc-.88+delay);
      p.play(mv.n,{yaw,t,k:.16,to:mv.tc-.08,rate:.72});
      yield until(p,mv.n,mv.tc-.37);
      if(out()||p.m?.n!==mv.n)return;
      snd.play('fw1',.68);
      const trail=IS.trace(()=>p.tip(.79),.23,{life:.26,row:1});
      try {yield until(p,mv.n,mv.tc-.14);} finally {IS.lift(trail);}
    })());
  }
}

function* ripple(f,i) {
  const pos=pel(f),range=Math.hypot(pos[0]-IS.O[0],pos[2]-IS.O[2]);
  yield .026+Math.max(0,range-.43)/11.5;
  if(out())return;
  const y=yawTo(A(0,0),pos),dir=fwd(y),side=i%2?1:-1;
  const foot=f.bone('foot'+(side>0?'L':'R'));
  IS.splat([foot[0],.012,foot[2]],.92,{g:1,T:8});
  IS.burst([foot[0],.075,foot[2]],5,.20,2.8,{T:.55,sm:1,d:dir});
  f.C.face.set('shock',1,20);
  snd.play(i<2?'pak2':'cloth2',i<2?.72:.5,{rate:.93+.055*i});
  try {
    for(let t=0;t<.105;t+=E.d) {
      if(out())return;
      const k=ss(0,.10,t);
      f.fxA={bend:[-3*k,-5*k,-4*k],sp:[side*k*9,0,side*k*5],rp:[0,-.05*k,0]};
      yield;
    }
  } finally {f.fxA=null;}
  const time=[.75,.85,.69,.81,.76][i];
  yield hurl(f,i===2||i===3?'r_spin':'r_fly',y+180,y+side*6,
    [2.4,2.75,2.1,2.3,1.7][i],1.226*time*time,time,
    {t:i===2||i===3?.4:.08,to:1.8,rate:1.1});
}

function* palm(o, q, F, C) {
  const Sx = E.gfx.P.inkS.value; for (const c of F) c.O.p[1] = 0; lay(F); o.take(null); o.put(A(0, 0), 0); o.idle = 'i_back'; o.rest(1); C.cu.uK.value.set(1, 0, 0, 1); [['t1', -2.7, 2.2], ['t3', 2.6, 2.5], ['g1', -3.4, -1.0], ['t2', 3.2, -1.2], ['f3', .3, 4.4]].forEach(([k, x, z]) => { const p = q[k]; if (k === 'f3') p.take('dao', WO.f); guard(p, x, z, yawTo(A(x, z), A(0, 0))); p.C.face.set('yell', 1, 30); });
  yield* wipe(() => shotOf([.3, 9.5, -8.5], [0, .6, 2.4], 54, { m: [0, -.25, .12], foc: A(0, 0, 1), hand: .2 })); let d = tell('剩下的，一起上。'); snd.play('gust', .7, { rate: .7 }); run((function* () { for (let t = 0; t < 6; t += E.d) { C.cu.uK.value.z = ss(0, 4, t) * 1.3; yield; } })()); closeIn(o,F); yield { r: d + .5 }; if (out()) return;
  // 刀逼近，他才從背後抽手。無集氣指令，地面在短勁發出前保持平靜。
  o.play('o_final',{O:{p:A(0,0),yaw:0},yaw:0,k:.32});
  o.C.face.set('calm',1,60);
  K.bgm(null);
  tell('他嘆了一口氣，出了一掌。');
  cut(u=>({p:A(-.87,2.15-.18*u,1.42),t:A(-.04,0,1.40-.19*ss(.75,1.23,u)),
    f:37,foc:o.head(),hand:.05,raw:1}),{k:0});
  yield until(o,'o_final',.87);
  if(out())return;
  snd.play('cloth',.6);
  cut(u=>({p:A(-1.28,2.32,.36),t:A(-.11,.24,.83-.23*ss(.25,.78,u)),
    f:48,foc:o.pelvis(),hand:.04,raw:1}),{k:0});
  yield until(o,'o_final',1.35);
  if(out())return;
  // 寨主先察覺異樣，兩側刀手還在逼近。
  q.f3.C.face.set('surprise',.86,4);
  q.f3.look=()=>o.palmAt();
  q.g1.look=q.f3;
  closeBlades(q);
  snd.play('step',.63,{rate:.86});
  yield until(o,'o_final',1.77);
  if(out())return;
  tell('');
  cut(u=>({p:A(-.71+.09*ss(0,.8,u),1.49,.175),t:A(-.115,.60,.245-.10*ss(.05,.43,u)),
    f:35,foc:o.palmAt(),hand:0,raw:1}),{k:0});
  while(!out() && o.m?.n==='o_final' && o.m.t<2.19 && o.palmAt()[1]>.032)yield;
  if(out())return;
  const hand=o.palmAt();
  E.mark?.('掌貼地',1);
  snd.play('grit',.31,{rate:.88,wet:.04});
  q.g1.look=o;
  q.t2.look=()=>o.palmAt();
  q.t2.C.face.set('shock',.78,3);
  snd.play('cloth2',.32,{rate:.76});
  // 只讓老人留掌，風、衣、呼吸與旁人繼續。觸地後不搶先啟動震波。
  const ambient=snd.av??1;
  const action=o.m;
  if(action?.n!=='o_final')return;
  action.rate=.19;
  snd.ambient(.07,.15);
  try {
    for(let t=0;t<1.22&&!out();t+=E.rd){
      action.exhale=Math.sin(Math.PI*t/1.22);
      yield {r:0};
    }
  } finally {
    action.exhale=0; action.rate=1; snd.ambient(ambient,.3);
  }
  if(out())return;
  yield until(o,'o_final',2.505);
  if(out())return;
  E.mark?.('掌落',1);
  IS.splat([hand[0],.014,hand[2]],.62,{g:1,T:12});
  IS.burst([hand[0],.05,hand[2]],7,.10,1.73,{T:.40,sm:1});
  // 到地
  snd.play('weight', .83, { wet:.09 }); buzz(65); IS.U_.uPr.value = 0; slow(.035, 90); yield {r:.115};
  Sx.y=0; Sx.z = .35; IS.U_.uWv.value.w = 0; IS.U_.uDk.value = .30; snd.play('boom', .91, { rate: .69 });
  snd.play('crack2', .91, { rate: .74, at:.046, pan:-.22 });
  snd.play('gust', .72, { rate: .64, at:.12 });
  snd.play('stone',.65,{at:.29,pan:.42}); G.inkW = 1; IS.sun(); IS.quake();
  F.forEach((f,i)=>{stop(f.go_); f.go_=run(ripple(f,i));});
  slow(.69,60);
  shake(.018,.14);
  yield {r:.45}; if(out())return;
  cut(u=>({p:A(.67,-4.92-u*1.8,1.57+u*2.21),t:A(0,1.22,.88+u*.26),f:60,foc:A(0,0,1),hand:0,raw:1}),{k:0});
  slow(.87,15); shake(.034,.26); buzz(67);
  yield {r:.87}; if(out())return;
  // 從低處抬到山脊，讓第一排先翻、後排才拔地。空出中間給裂縫。
  slow(1,12);
  cut(u=>({p:A(.76,-6.8-u*1.15,4.8+u*1.70),t:A(0,2.8+u*3.6,.60+u*.24),f:58,foc:A(0,2,1),hand:0,raw:1}),{k:0});
  name('震','一掌定山');
  yield {r:1.66};
  if (out()) return; // 跟著裂縫衝向主峰
  slow(1, 30); snd.play('crack', 1.2, { rate: .5 }); snd.play('scrape', 1, { rate: .5 }); const t0 = IS.U_.uQ.value, v0 = Math.max(0, IS.MT + .02 - t0); cut(u => { const k = ss(0, 1, clamp(u / Math.max(.7, v0 + .15))), z = lerp(14.5, 52, k); return { p: A(Math.sin(u * 3) * .5, z, 3.6 + k * 2.0), t: A(0, z + 22, lerp(3.5, 30, k * k)), f: 66, foc: A(0, z + 9, 1), hand: 1, raw: 1, roll: Math.sin(u * 5) * 2.5 }; }, { k: 0 }); shake(.10, 1.2); yield () => out() || IS.U_.uQ.value > IS.MT + .06;
  // 主峰從中間裂開，垮下來
  snd.play('crack2', 1.5, { rate: .45 }); snd.play('boom', 1.4, { rate: .45 }); shake(.22, 3.2); buzz(400); cut(u => ({ p: A(-1 + u * .6, 46 - u * 1.4, 5.2), t: A(0, 108, 41 - u * 5.0), f: 60, foc: A(0, 60, 5), hand: 1.2, raw: 1 }), { k: 0 }); slow(.75, 20); yield 1.0; snd.play('boom', 1.5, { rate: .5 }); snd.play('scrape', 1.1, { rate: .4 }); yield 1.1; snd.play('boom', 1.2, { rate: .4 }); snd.play('thump', 1.4, { rate: .4 }); yield 1.1; G.shk = null; }
/** 尾聲：從天上看，一個掌印，中間站著一個人 */
function* epi(o, C) {
  const Sx = E.gfx.P.inkS.value; if (!out()) { yield* wipe(() => { IS.U_.uDk.value = .12; Sx.z = 0; Sx.y = 0; slow(1, 99); G.shk = null; if (o.m?.n === 'o_final') { o.rest(0,{yaw:0,k:.5,step:'L'}); } cut(u => ({ p: A(.01, 2.15, 17 + Math.min(11, u * 3.4)), t: A(0, 2.4, 0), f: 54, foc: A(0, 0, 1), hand: .1, raw: 1 }), { k: 0 }); }, .5, .7); snd.play('wind', .5, { rate: .5 }); yield { r: 2.85 }; }
  if (!out()) { o.put(A(0, 0), 0); o.idle = 'i_back'; o.rest(1); o.C.face.set('sigh', 1, 20); cut(u => ({ p: A(-.95, 3.1 - u * .05, 1.02), t: A(.06, 0, 1.42), f: 38, foc: A(0, 0, 1.4), hand: .3, raw: 1 }), { k: 0 }); const d = tell('……那大俠一掌拍下去，整座山，都靜了！'); yield { r: d + .8 }; tell(''); }
  H.black(1, .6); yield { r: .7 }; }
