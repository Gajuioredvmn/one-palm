import { catchWrist, settleBack } from './hand-contact.js';
import { moveTitle } from './move-title.js';
// 打鬥：照出手快慢輪流。輪到自己可以先走位、選人、選打哪裡；對手出手時抓時機擋或閃；伙伴會自己補刀
import { charge } from './charge.js'; import * as QT from './qte.js';
import { D, clamp, lerp, ss, add, sub, mul, mad, dot, cross, len, norm, mix3, qa, qm, qr } from './m.js'; import { G, E, R, RF, run, stop, all, cut, clear, bodies, occl, puff, ringDust, dust, chips, spark, ring, ink, shake, buzz, slow, gust, push, solidAt, walk, turnTo, snd, pawn, groundH, surfH, MAP, ROCK, W } from './core.js'; import { angD, fwd, rgt, yawTo, dist, rotY } from './pawn.js'; import { drive } from './drive.js'; import * as ST from './strike.js'; import * as CL from './clip.js'; import * as H from './hud.js'; import { WKT, knows, note, effect, expOf, S, FOE, ITEM, PZ, gain, PNAME, eqv, zonesNow, heal, ZONES, SKILL, deft, foeFit, ripe, drill, rank, RKD, qcost } from './data.js'; import * as TH from './things.js'; import { bones, XR, CRACK } from './bones.js'; import { SK, skull, loadSkull } from './skull.js'; import { BASE } from './core.js'; import { prop, place } from './props.js';
export const B = window.B = { star: p => { const u = B.U.find(v => v.pw === p); return !u || u.busy || u === B.cur; }, on: 0, U: [], ring: null, inp: null, tel: null };
const pick = a => a[Math.floor(RF() * a.length)], chance = p => RF() < p, foes = () => B.U.filter(u => u.side === 'f' && u.hp > 0), ours = () => B.U.filter(u => u.side === 'h' && u.hp > 0), all_ = () => B.U.filter(u => u.hp > 0);
const Pp = u => u.pw.pelvis(), zz = (a, k) => { const L = B.last ||= {}; const q = a.filter(x => x !== L[k]); return L[k] = pick(q.length ? q : a); };
// ================= 他護著哪裡：打哪裡他就護哪裡；看你的手指著哪，手就挪過去 =================
const GZ = { face: 'up', chin: 'up', shol: 'up', chest: 'mid', rib: 'mid', belly: 'low' }, GA = ['up', 'mid', 'low'];
const ZN_ = z => (ZONES.find(k => k[0] === z) || [])[1] || ''; const twoH = u => u.pw.w?.k === 'pole', gdOff = T => T.hp <= 0 || T.down || T.st.open || T.st.dizzy || T.gb > 0 || T.d?.iron;
export const guarded = (T, z) => !!(T && T.g && T.g.k && T.g.k === GZ[z] && !gdOff(T));
function setG(T, k) { if (T.side !== 'f' || T.d.iron || !T.g) return; if (twoH(T) && k === 'low') k = 'mid'; if (T.g.k === k) return; T.g.k = k; T.rt = 0; if (twoH(T)) poleUp(T); }
// 兩手拿棍的：棍子舉高擋臉、橫著擋胸，下面顧不到
function poleUp(T) { const p = T.pw; if (T.busy && B.cur !== T || T.down || T.hp <= 0) return; if (T.g.k === 'up' && (p.idling)) p.play('l_blockh', { t: .16, k: .22, to: 9, loop: 0, warp: t => t > .60 ? 0 : 1 }); else if (T.g.k !== 'up' && p.m?.n === 'l_blockh') settle(T); }
// 手的位置（離那個部位：前、左、上），手心朝哪
const GP = { up: { z: 'face', L: [.19, .055, -.05], R: [.15, -.10, -.17], nL: [.86, -.42, .1], nR: [.9, .3, .1], fL: [.05, .12, 1], fR: [.35, .1, 1] }, mid: { z: 'chest', L: [.23, .035, .02], R: [.17, -.10, -.13], nL: [.9, -.3, 0], nR: [.8, .35, 0], fL: [.1, -.25, 1], fR: [.3, .35, .9] }, low: { z: 'belly', L: [.20, .05, .02], R: [.18, -.09, -.02], nL: [.86, -.1, -.4], nR: [.86, .1, -.4], fL: [.1, -1, .25], fR: [.1, 1, .25] } };
function gdPose(u) {
  const g = u.g, bf = (v, f, r) => [f[0] * v[0] + r[0] * v[1], v[2], f[2] * v[0] + r[2] * v[1]];
  return (pw, d) => {
    const dt = Math.max(0, Math.min(d, .05)), cover = u.cover>G.t && !u.busy && !twoH(u), on = B.on && (g.k || cover) && !twoH(u) && !gdOff(u) && pw.idling && !(u.st.bare > 0 && 0); g.w = clamp(g.w + clamp((on ? 1 : 0) - g.w, -dt * 8, dt * 5)); if (g.w < .01) { if (g.on) { pw.palm = null; g.on = 0; } g.c = null; return; }
    g.on = 1; const pose=cover?'up':g.k; const P = GP[on ? pose : g.lk || g.k || 'mid']; if (on) g.lk = pose; const y = pw.bodyYaw(), f = fwd(y), r = rgt(y), s = pw.s, S3 = pw.bone('spine3'), Z = sub(pw.zone(P.z), S3), c0 = g.c ||= {}, e = 1 - Math.exp(-dt * 10), o = {};
    for (const h of pw.w ? 'L' : 'LR') { const z = [Z[0] * f[0] + Z[2] * f[2], Z[0] * r[0] + Z[2] * r[2], Z[1]], a = P[h], t = [z[0] + a[0] * s, z[1] * .5 + a[1] * s, z[2] + a[2] * s], n = P['n' + h], k = P['f' + h], q = c0[h] ||= { c: [...t], n: [...n], f: [...k] }; q.c = mix3(q.c, t, e); q.n = mix3(q.n, n, e); q.f = mix3(q.f, k, e); const sg = h === 'R' ? -1 : 1; o[h] = { w: ss(0, 1, g.w), c: add(S3, bf(q.c, f, r)), n: norm(bf(q.n, f, r)), f: norm(bf(q.f, f, r)), e: [r[0] * sg * .55, -1, r[2] * sg * .55] }; }
    pw.palm = o; }; }
const eye = () => Math.max(0, S.eye + eqv('eye') - 5), agi = () => Math.max(0, S.spd + eqv('spd') - 100) * .0016;
// 第一次遇到的時候講一句，之後不再囉嗦
const tip = (k, t, end) => { S.fl ||= {}; if (S.fl['t_' + k] || E.auto || H.hinting()) return; S.fl['t_' + k] = 1; H.hint(t); run((function* () { let a = 0; yield () => (a += E.rd) > 7 || end && a > 1.2 && end(); if (H.hinting() === t) H.hint(''); })()); };
// 你的手指著同一個地方太久，他就看穿了
function readHand(T, z) { if (!T?.g || !T.d.rd || gdOff(T) || T.busy) return; if (T.rz !== z) { T.rz = z; T.rt = Math.min(T.rt || 0, T.rdt * .25); } T.rt = (T.rt || 0) + E.rd; if (T.rt > (T.rdt ||= T.d.rd) * (1 + .035 * eye()) && T.g.k !== GZ[z]) { setG(T, GZ[z]); T.rt = 0; T.rdt = T.d.rd * lerp(.9, 1.35, RF()); snd.play('cloth', .4); T.pw.C.face.set('glare', 1, 2); tip('read', '他看著你的手。先指一個地方，等他去護，再<em>滑</em>到別的地方放開', () => !B.hold); } }
/** 打在哪一點上：被擋住的時候，掌是打在他的手（或棍子）上 */
const gdPt = (T, zone, dir) => () => { const t = T.pw, d = fwd(dir); if (twoH(T)) return add(add(t.r.pole ? sub(t.r.pole.c, mul(t.r.pole.ax, (t.pd || .4) / 2)) : t.zone(zone), [0, 0, 0]), mul(d, -.03)); return add(t.palmAt('L'), mul(d, -.03)); };
// 被擋住：掌停在他手上，他馬上還一招
function* blocked(u, T, zone, dir, c, mv, slip) { const p = u.pw, t = T.pw, d = fwd(dir); if (!slip) { p.rate = t.rate = 0; snd.play(twoH(T) ? 'tock' : 'pak1', .85, { rate: .82 }); snd.play('thump', .35); shake(.009, .16); buzz(22); for (let i = 0; i < 6; i++) { const a = R() * 6.283; dust(c, [Math.cos(a) * 1.3, Math.sin(a) * 1.3, 0], .03 + R() * .03, .28, .28, { gr: 2, dr: 5 }); } H.word('擋住了', c, 'low'); t.C.face.set('sneer', 1, 8); hurt(T, 1 + RF() * 2, ''); yield { r: .11 }; p.rate = t.rate = 1; t.fxA = { bend: [-4, 0, 4], hd: [0, 0, 4] }; run((function* () { yield .16; t.fxA = null; })()); }
  B.sc.miss = (B.sc.miss || 0) + 1; p.C.face.set('surprise', 1, 8); p.pre = pw => { const m = pw.m; if (!m || m.n !== mv.n) { pw.pre = null; pw.palm = null; } else pw.palm = null; }; yield slip ? .34 : .20; if (T.hp <= 0 || done()) return; if (chance(T.d.tk ?? .8)) { H.word(pick(slip ? ['太慢了！', '這邊！', '打蚊子啊？'] : ['就這樣？', '看你打哪！', '輪到我了！']), t.head(), 'say'); } yield* ripo(T, u); }
function* ripo(T, u) { if (T.hp <= 0 || T.down || u.hp <= 0) return; T.busy = u.busy = 1; const id = pick(T.st.bare > 0 ? ['kick', 'bash'] : T.d.rip || ['kick', 'bash']); B.rp = 1; yield* slash(T, u, id, 1); B.rp = 0; if (T.hp > 0 && !T.down) settle(T); if (u.hp > 0 && !u.down) { yield () => !u.pw.m || u.pw.idling || u.pw.m.t >= Math.min(u.pw.m.T, u.pw.m.to) - .02 || !!u.st.x; } if (T.hp > 0) free(T); }
// 閃掉：掌太輕、太慢，他側個身就過去了
function slipOff(T, dir) { const t = T.pw, n = zz(['h_dleft', 'h_dright', 'h_dback'], 'sl' + T.id), q = DT[n]; t.play(n, { yaw: dir + 180, t: q[0], k: .08, to: q[1], rate: 1.55, end: () => { if (T.hp > 0 && !T.down) settle(T); } }); const P = Pp(T); puff(P[0], P[2], 4, .14); snd.play('cloth2', .6); }
// ================= 開打、收場 =================
export async function mkFoe(id, kind) { const d = FOE[kind], pw = await pawn(id, d.key, { set: d.set, idle: d.idle, name: d.n }); return { id, kind, pw, side: 'f', n: d.n, boss: d.boss, hp: d.hp, hpM: d.hp, atk: d.atk, def: d.def, spd: d.spd, exp: d.exp, book: d.book, d, st: {}, ps: 0 }; }
export const mkHero = pw => ({ id: 'boy', pw, side: 'h', n: '阿掌', get hp() { return S.hp; }, set hp(v) { S.hp = v; }, get hpM() { return S.hpM; }, get atk() { return S.atk + eqv('atk'); }, get def() { return S.def + eqv('def'); }, get spd() { return S.spd + eqv('spd'); }, st: {}, hero: 1 });
export const mkLai = pw => ({ id: 'lai', pw, side: 'h', n: '老賴', get hp() { return S.lai.hp; }, set hp(v) { S.lai.hp = v; }, get hpM() { return S.lai.hpM; }, get atk() { return S.lai.atk; }, get def() { return S.lai.def; }, get spd() { return S.lai.spd; }, st: {}, lai: 1 });
/** o：{U:[…], c:[x,z], r, seq:[誰先], tut, until(B) 提早結束, noWin } → 'win'｜'lose'｜其他字串 */
export function* battle(o) {
  Object.assign(B, { on: 1, U: o.U, c: o.c, r: o.r, o, tn: 0, end: null, last: {}, tel: null, act: null, sel: null, chg: null, hold: 0, xp: [], k0: [...S.known], sc: { hit: 0, def: 0, hurt: 0 } }); if (!o.tale) for (const u of B.U) if (u.side === 'f') foeFit(u, o.add || 0, o.U.some(v => v.d && v.d.boss) ? 1 : 0); for (const u of B.U) { u.av = 1000 / u.spd * (u.side === 'h' ? .9 : 1) * (.92 + RF() * .16); u.st = {}; u.busy = 0; u.ch = 0; u.wt = RF() * 2; u.pw.ghost = false; u.down = 0; u.gb = 0; u.rt = 0; u.rdt = 0; const p = u.pw; if (u.side === 'f') { u.g = { k: null, w: 0, c: null }; p.pre = gdPose(u); if (!o.noGd) u.g.k = u.d.iron || o.easy ? null : u.d.gd ? pick(u.d.gd) : 'mid'; } p.idle = u.hero ? (o.tale ? 'i_back' : 'h_guard') : u.lai ? 'l_guard' : u.d.idle; if (u.hero) { p.back=!!o.tale; p.lbT = 1; p.x = { fL: 'rel', fR: 'open' }; } else if (u.lai) p.take('pole', { mode: 'two' }); else if (u.d.w === 'pole') p.take('pole', { mode: 'two' }); else if (!u.d.w) { p.take(null); p.x = u.d.far ? { fL: 'rel', fR: 'rel' } : { fL: 'grip', fR: 'grip' }; } else if (!p.w) { p.take('dao', u.d.wo); } u.hitN = 0; if (u.d?.drunk) p.x = { fL: 'grip', fR: 'grip' }; if (u.d?.hx) p.x = { fL: u.d.hx, fR: u.d.hx }; if (p.m && p.m.idle) p.rest(0, { k: .4 }); p.C.face.set(u.side === 'h' ? 'stern' : 'glare', 1, 5); const T = u.side === 'h' ? foes()[0] : ours()[0]; if (T) p.look = T.pw; }
  { const F = B.U.filter(u => u.side === 'f'); if (F.length === 1 && !F[0].boss && !o.easy) F[0].spd = Math.round(F[0].d.spd * (ours().length > 1 ? 1.55 : 1.25)); } if (o.first) { const f = B.U.find(u => u.id === o.first); if (f) f.av = 0; } if (o.open) { o.open.st.open = 1; o.open.st.dizzy = 1; B.sel = o.open; } if (!o.tale && eye() >= 3) for (const u of B.U) if (u.side === 'f' && u.d?.wk && note(u.kind, u.d.wk)) H.toast('一眼看穿' + u.n, `怕打${ZN_(u.d.wk)}`); H.battle(B); E.upd = idleStep; E.draw = drawMarks; let res;
  B.gasp = 0; B.gone = 0; while (true) { res = done(); if (res) break; const u = next(); B.cur = u; H.order(order()); yield* turnG(u); if (o.mid) { const q = yield* o.mid(B, u); if (q) { res = q; break; } } if (B.quit) { res = B.quit; break; } }
  B.on = 0; document.body.classList.remove('spar'); H.hint(''); B.cur = null; E.draw = null; E.upd = null; H.battle(null); for (const u of B.U) { u.busy = 0; u.pw.others = null; u.pw.fxA = null; u.pw.palm = null; u.pw.pre = null; } B.quit = null; return res; }
const done = () => !foes().length ? 'win' : S.hp <= 0 ? 'lose' : null;
const next = () => { let b = null; for (const u of all_()) if (!b || u.av < b.av) b = u; const t = b.av; for (const u of all_()) u.av -= t; b.av = 1000 / b.spd; return b; };
export const order = () => { const L = all_().map(u => ({ u, a: u === B.cur ? 0 : u.av })), o = []; for (let i = 0; i < 6; i++) { L.sort((a, b) => a.a - b.a); const x = L[0]; if (!x) break; o.push(x.u); x.a += 1000 / x.u.spd; } return o; };
// 保險：一個回合演太久（卡住了）就收掉重來，不會整場不能動
function* turnG(u) { const t = run(turn(u)); let a = 0; B.pk = 0; while (!t.done) { a = B.pk ? 0 : a + E.rd; if (a > (B.tmx || 0)) B.tmx = a; if (a > 40) { document.body.classList.remove('spar'); QT.off(); (E.rec ||= []).push([u.n, G.t, B.U.map(v => [v.n, v.hp, v.busy, v.down, v.ch, v.pw.rate, v.pw.m && [v.pw.m.n, v.pw.m.t]])]); stop(t); slow(1); G.dim = 1; B.tel = null; B.free = B.pk = B.hold = 0; B.gk = B.sk = B.th = B.chg = null; H.cmd(null); H.skyRing?.(0); for (const x of TH.things) if (x.fly) { x.fly = 0; x.m.visible = false; } for (const v of B.U) { const p = v.pw; v.busy = v.ch = 0; p.rate = 1; p.palm = null; if (p.stepSky) { delete p.step; p.stepSky = p.sky = 0; } p.pre = v.side === 'f' ? gdPose(v) : null; if (v.hp <= 0) { if (!v.down) run(faint(v)); } else if (!v.down) settle(v); } yield .3; break; } yield; } B.pk = 0; }
function* turn(u) {
  // 老賴正在補刀：等他打完、鏡頭收回來，再輪下一個
  for (let a = 0; a < 3 && B.U.some(v => v.ch); a += E.d) yield; if (done()) return;
  if (u.st.slow) { u.st.slow = 0; } if (u.down) { yield* getUp(u); if (u.side === 'f' && chance(.35)) return; } if (u.st.dizzy) { u.st.dizzy--; H.word('暈', u.pw.head(), 'low'); u.pw.C.face.set('dizzy', 1, 6); yield .7; if (!u.st.dizzy) u.pw.C.face.set('glare', 1, 4); return; }
  if (u.hero) yield* heroTurn(u); else if (u.lai) yield* laiTurn(u); else yield* foeTurn(u); u.guard = 0; if (u.hero) u.guard = B.rested ? 1 : 0; B.rested = 0; }
// ================= 沒輪到的人：繞著、換位子、盯著看 =================
// 輪到自己的時候，站在鏡頭和對手中間的人自己讓開
function seeThru(d) { if (!B.free || !B.sel || !B.cur) { B.sv = 0; return; } B.sv = (B.sv || 0) - d; if (B.sv > 0) return; B.sv = .3; const c = E.cam.position, C = [c.x, 0, c.z], T = Pp(B.sel), P = Pp(B.cur), f = norm([T[0] - C[0], 0, T[2] - C[2]]), L = dist(C, T), r = [f[2], 0, -f[0]]; for (const v of all_()) { if (v === B.cur || v === B.sel || v.busy || v.down || v.see) continue; const q = Pp(v), s = (q[0] - C[0]) * f[0] + (q[2] - C[2]) * f[2], w = (q[0] - C[0]) * r[0] + (q[2] - C[2]) * r[2]; if (s < -.3 || s > L + .1) continue; const hw = .36 + .25 * s; if (Math.abs(w) > hw) continue; const g = [1, -1].map(k => { const a = inA([C[0] + f[0] * s + r[0] * k * (hw + .8), 0, C[2] + f[2] * s + r[2] * k * (hw + .8)]); return { a, b: (solidAt(a[0], a[2], .3) ? 9 : 0) + Math.abs((a[0] - q[0]) * r[0] + (a[2] - q[2]) * r[2]) + (dist(a, P) < .8 ? 3 : 0) }; }).sort((x, y) => x.b - y.b)[0].a; if (v.task) v.task.done = true; v.wt = 3; v.see = 1; v.task = run((function* () { yield* flank(v,B.cur,g,3); v.see = 0; if (!v.busy && !v.down && v.hp > 0) v.pw.rest(0, { yaw: yawTo(Pp(v), Pp(near(v) || B.sel)), k: .4 }); })()); } }
function idleStep(d, rd) { if (!B.on) return; H.bars(B.U); if (d <= 0) return; seeThru(d); apart(d); sepBody(d); sepWpn(d); for (const u of B.U) { const p = u.pw; if (!p.w) continue; const L = B.U.filter(v => v !== u && !(u.busy && u.at === v) && v.pw.on && dist(Pp(v), Pp(u)) < (p.w.k === 'pole' ? 2.2 : 1.6)).map(v => v.pw); p.others = L && L.length ? L : null; } B.tcW = (B.tcW ?? 2.5) - d; if (B.tcW < 0 && B.cur?.hero && B.free) { const c = B.U.filter(v => v.side === 'f' && !v.busy && v.hp > 0 && !v.down && !v.task && v.pw.idling && !(v.st.dizzy > 0) && G.t - (v.tcT ?? -99) > 9); B.tcW = c.length ? 5 + RF() * 4 : .6; if (c.length) { const v = pick(c); provoke(v, chance(.75) ? pick(v.d.taunt || []) : ''); } } for (const u of B.U) { if (u.busy || u.hp <= 0 || u.down) continue; const p = u.pw, T = near(u); if (T) p.look = T.pw; if (p.idling || !p.m) { u.wt -= d; const y = T ? yawTo(Pp(u), Pp(T)) : p.yaw, a = angD(p.yaw, y); if (!u.hero && Math.abs(a) > 75 && u.wt > 1.1) u.wt = 1.1; if (p.idling && Math.abs(a) > 100 && u.wt < 0 && !u.hero && !u.task) { u.wt = 1.6 + RF() * 2; p.rest(0, { yaw: p.yaw + a, k: .46, step: a > 0 ? 'L' : 'R' }); continue; } if (p.idling && u.wt < 0 && !(u.hero && B.cur === u)) { u.wt = 2.2 + RF() * 3.4; const P = Pp(u), c = crowd(u); if ((c || chance(u.lai && B.free ? 0 : .45) || u.d?.far && T && dist(P, Pp(T)) < 3.4) && !u.task) u.task = run(shift(u, T)); else if (Math.abs(a) > 26) p.rest(0, { yaw: p.yaw + a, k: .46, step: a > 0 ? 'L' : 'R' }); } else if (p.idling && Math.abs(a) > 62 && !u.task) p.rest(0, { yaw: p.yaw + a, k: .5, step: a > 0 ? 'L' : 'R' }); } if (u.task && u.task.done) u.task = null; } }
// 不准身體疊在一起：沒在出招的人讓開；躺平的人趁鏡頭沒看到時挪到場邊
function apart(d) { for (const u of B.U) { const p = u.pw; if (u.hp <= 0) { if (!u.st.x || u.st.side) continue; const q = proj2(Pp(u)), out = q[2] > 1 || q[0] < -.35 || q[0] > 1.35 || q[1] < -.2 || q[1] > 1.3; u.st.o = out ? (u.st.o || 0) + d : 0; if (u.st.o > .25) { u.st.side = 1; const P = Pp(u), a0 = yawTo([B.c[0], 0, B.c[1]], P); for (let i = 0; i < 24; i++) { const f = fwd(a0 + (i & 1 ? -1 : 1) * (i >> 1) * 15), x = B.c[0] + f[0] * (B.r + .7), z = B.c[1] + f[2] * (B.r + .7); if (solidAt(x, z, .7) || B.U.some(v => v !== u && dist(Pp(v), [x, 0, z]) < 1.5) || Math.abs(groundH(x, z) - groundH(P[0], P[2])) > .9) continue; const D_ = [x - P[0], z - P[2]]; p.O = { p: [p.O.p[0] + D_[0], surfH(x, z), p.O.p[2] + D_[1]], yaw: p.O.yaw }; p.solve(-1); p.C.cloth.reset(); break; } } continue; } const go_ = !p.m && !p.idling, hit_ = u.busy && p.m && /^(h_hurt|r_flinch|r_back|h_guard|h_d)/.test(p.m.n); if (u.down || u.busy && !go_ && !hit_) continue; const P = Pp(u); let mx = 0, mz = 0; for (const v of B.U) { if (v === u) continue; const Q = Pp(v), m = hit_ ? .48 : v.down || v.hp <= 0 ? .62 : u.busy ? .64 : (u.lai || v.lai) && u.side !== v.side && !v.busy ? 1.12 : .74, dx = P[0] - Q[0], dz = P[2] - Q[2], l = Math.hypot(dx, dz); if (l < m && l > 1e-3) { const k = Math.min(1, d * (l < .5 ? 12 : 7)) * (m - l) / l; mx += dx * k; mz += dz * k; } } if (mx || mz) { const O = p.O, n = [O.p[0] + mx, O.p[1], O.p[2] + mz]; if (!solidAt(P[0] + mx, P[2] + mz, .2)) { p.p = [p.p[0] + mx, p.p[1], p.p[2] + mz]; p.O = p.m ? { p: n, yaw: O.yaw } : { p: p.p, yaw: O.yaw }; } } } }
// 頭、胸、腰不能陷進別人身體裡：挨打彎下腰的往後滑、站著的讓開
const SG = ['pelvis', 'spine3', 'head']; function sepBody(d) {
  const U = B.U.filter(u => u.pw.on && u.pw.C.group.visible && !(u.hp <= 0 && !u.pw.m)), P3 = U.map(u => SG.map(k => u.pw.bone(k)));
  for (let i = 0; i < U.length; i++) for (let j = i + 1; j < U.length; j++) { const a = U[i], b = U[j]; if (dist(P3[i][0], P3[j][0]) > 1.5) continue; let l = 9; for (const x of P3[i]) for (const y of P3[j]) l = Math.min(l, Math.hypot(x[0] - y[0], x[1] - y[1], x[2] - y[2])); const na = a.pw.m?.n || '', nb = b.pw.m?.n || '', re = n => /^r_/.test(n), bash = /bash|elbow/.test(na + nb), th = bash ? .25 : re(na) || re(nb) ? .42 : .34; if (l >= th) continue;
    const pr = (u, n) => (re(n) ? 4 : 0) + (!u.busy ? 2 : 0) + (u.hero ? -1 : 0) + (/hurt|flinch|guard/.test(n) ? 1 : 0), w = pr(a, na) >= pr(b, nb) ? a : b, o = w === a ? b : a, W = Pp(w), O_ = Pp(o); let dx = W[0] - O_[0], dz = W[2] - O_[2], q = Math.hypot(dx, dz); if (q < .05) { const f = fwd(o.pw.bodyYaw()); dx = f[0]; dz = f[2]; q = 1; } const fly = /r_fly|r_flee|r_spin/.test(na + nb), k = Math.min((th - l) * Math.min(1, d * (fly ? 30 : 16)), d * (fly ? 8 : 3.4)) / q; dx *= k; dz *= k; if (solidAt(W[0] + dx, W[2] + dz, .15)) continue; const p = w.pw, O = p.O; p.p = [p.p[0] + dx, p.p[1], p.p[2] + dz]; p.O = p.m ? { p: [O.p[0] + dx, O.p[1], O.p[2] + dz], yaw: O.yaw } : { p: p.p, yaw: O.yaw }; }
}
// 兵器不准插進別人身體裡：快碰到旁邊的人就先讓開；正在打的那一個可以碰到，但不准陷進去
const WC = [['pelvis', 'spine2', .125], ['spine2', 'spine3', .135], ['spine3', 'head', .09], ['head', 'head', .10], ['uarmL', 'larmL', .05], ['uarmR', 'larmR', .05], ['larmL', 'handL', .042], ['larmR', 'handR', .042], ['thighL', 'shinL', .075], ['thighR', 'shinR', .075], ['shinL', 'footL', .055], ['shinR', 'footR', .055]];
const ss2 = (a, b, c, d) => { const u = sub(b, a), v = sub(d, c), w = sub(a, c), A = dot(u, u), B_ = dot(u, v), C_ = dot(v, v), D_ = dot(u, w), e = dot(v, w), den = A * C_ - B_ * B_; let s = den < 1e-6 ? 0 : clamp((B_ * e - C_ * D_) / den), q = C_ < 1e-6 ? 0 : clamp((B_ * s + e) / C_); s = A < 1e-6 ? 0 : clamp((B_ * q - D_) / A); const x = mad(a, u, s), y = mad(c, v, q); return [len(sub(x, y)), x, y]; };
const slide = (u, dx, dz) => { const P = Pp(u), p = u.pw, O = p.O; if (solidAt(P[0] + dx, P[2] + dz, .15)) return 0; p.p = [p.p[0] + dx, p.p[1], p.p[2] + dz]; p.O = p.m ? { p: [O.p[0] + dx, O.p[1], O.p[2] + dz], yaw: O.yaw } : { p: p.p, yaw: O.yaw }; /* 站著被擠開：腳要跟著踏，不要滑過去 */ if (p.idling && !u.down && u.hp > 0) { u.sl = (u.sl || 0) + Math.hypot(dx, dz); if (u.sl > .09 && G.t - (u.slt ?? -9) > .44) { u.sl = 0; u.slt = G.t; const s = rgt(p.bodyYaw()), e = s[0] * dx + s[2] * dz; p.rest(0, { yaw: p.yaw, k: .42, step: Math.abs(e) > .3 * Math.hypot(dx, dz) ? e > 0 ? 'R' : 'L' : (u.sls = u.sls === 'L' ? 'R' : 'L') }); } } return 1; };
// 每一格的最後：大家都擺好姿勢之後再量一次，兵器、身體還有疊到的，當格就推開（在算衣服之前）
const LB = [['uarmL', 'larmL', .045], ['uarmR', 'larmR', .045], ['larmL', 'handL', .036], ['larmR', 'handR', .036], ['handL', 'f31L', .030], ['handR', 'f31R', .030], ['thighL', 'shinL', .070], ['thighR', 'shinR', .070], ['shinL', 'footL', .050], ['shinR', 'footR', .050]], TB = [['pelvis', 'spine2', .125], ['spine2', 'spine3', .130], ['spine3', 'neck', .095], ['head', 'head', .100]];
const segs = u => { const p = u.pw, s = p.s, g = L => L.map(([x, y, R]) => [p.bone(x), p.bone(y), R * s]); return { T: g(TB), L: g(LB) }; };
const cross_ = (A, C, al) => { let m = al, r = null; for (const [a0, a1, ra] of A) for (const [c0, c1, rc] of C) { const [l, x, y] = ss2(a0, a1, c0, c1), e = ra + rc - l; if (e > m) { m = e; r = sub(y, x); } } return r ? { m: m - al, n: r } : null; };
// 兩個人重疊多深（沿著 f 方向退多少才會剛好貼著）
const deep = (a, c, f) => { const x = segs({ pw: a }), y = segs({ pw: c }); let m = 0; for (const h of [cross_(x.T, y.T, 0), cross_(x.L, y.T, .03), cross_(x.T, y.L, .03), cross_(x.L, y.L, .045)]) if (h) { const l = len(h.n) || 1, k = Math.abs(h.n[0] * f[0] + h.n[2] * f[2]) / l; m = Math.max(m, h.m / Math.max(.45, k)); } return m; };
const alignTo = (p, mv, t, z, dir) => mv.sh || mv.foot ? ST.alignBody(p, mv, t.zone(z), dir, 0, a => deep(a, t, fwd(dir))) : ST.align(p, mv, t.zone(z), dir, -.05);
E.sepAll = d => {
  if (d <= 0) return; const cine = !B.on; if (cine && !['cine', 'talk'].includes(document.body.dataset.m)) return; const U = (cine ? E.L.map(p => p.su_ ||= { pw: p, hp: 1, cn: 1 }) : [...B.U, ...E.L.filter(p => p.on && !B.U.some(u => u.pw === p)).map(p => p.su_ ||= { pw: p, hp: 1, cn: 1 })]).filter(u => u.pw.on && u.pw.C.group.visible && !u.pw.stepSky && !u.pw.C.hideSep && !u.pw.noSep), n = U.length; if (n < 2) return; { for (const u of U) { if (!u.cn) continue; const n_ = u.pw.m?.n || ''; u.down = /^r_/.test(n_) && !/_up/.test(n_) ? 1 : 0; u.busy = !u.down && !/^r_|guard|hurt|flinch|_d(uck|roll|odge)/.test(n_) && !u.pw.idling; } } const sum = U.map(() => 0);
  const S = U.map(segs);
  // 刀手弓背時，脊椎膠囊會凸出衣面。只把出掌側交由背部接觸面處理。
  const limbs=(i,j)=>{
    const m=U[i].pw.m;
    return m?.pressBack===U[j].pw && Math.abs(m.t-m.strike.tc)<.17
      ? S[i].L.filter((_,k)=>k!==3&&k!==5) : S[i].L;
  };
  const c0_ = (G.cutT ?? 1) < .05 ? .4 : .05; let cap = c0_; const mv = (i, dx, dz) => { const u = U[i], q = Math.hypot(dx, dz); if (q < 1e-4) return 1; if (sum[i] + q > cap) { const k = Math.max(0, cap - sum[i]) / q; if (k < .05) return 0; dx *= k; dz *= k; } const P = Pp(u); if (solidAt(P[0] + dx, P[2] + dz, .15)) return 0; sum[i] += Math.hypot(dx, dz); u.pw.shift(dx, dz); S[i] = segs(u); return 1; };
  const part = (i, j, h, tg) => { const a = U[i], c = U[j], A = Pp(a), C = Pp(c); let dx = h.n[0], dz = h.n[2], q = Math.hypot(dx, dz); if (q < .025) { dx = C[0] - A[0]; dz = C[2] - A[2]; q = Math.hypot(dx, dz) || 1; } else if (dx * (C[0] - A[0]) + dz * (C[2] - A[2]) < 0) { dx = -dx; dz = -dz; } dx *= (h.m + .002) / q; dz *= (h.m + .002) / q; const fr = u => (u.down || u.hp <= 0 ? 1 : !u.busy || /^r_|guard|hurt|flinch|_d(uck|roll|odge)/.test(u.pw.m?.n || '') ? 2 : 0) + (B.cur === u ? -1 : 0) + (u.cn && /^r_/.test(u.pw.m?.n || '') ? 1 : 0), fa = fr(a), fc = fr(c), w = tg || fc > fa ? 1 : fa > fc ? 0 : .5; const go = (u, v, x, z) => mv(u, x, z) || mv(v, -x, -z) || mv(u, -z, x) || mv(u, z, -x); if (w > 0) go(j, i, dx * w, dz * w); if (w < 1) go(i, j, -dx * (1 - w), -dz * (1 - w)); };
  for (let it = 0; it < 9; it++) { let hit = 0;
    for (let i = 0; i < n; i++) { const a = U[i], p = a.pw, w = p.w, wp = w && w.p && w.mode !== 'drop' && w.m.visible; for (let j = 0; j < n; j++) { if (i === j || dist(Pp(a), Pp(U[j])) > 2.8) continue; const c = U[j], tg = a.busy && a.at === c;
        if (wp) { const seg = [[w.k === 'pole' ? p.tip(-1) : p.tip(0), p.tipE(), .012]], h = cross_(seg, [...S[j].T, ...S[j].L], tg ? .012 : 0); if (h) { hit = 1; cap = Math.max(.08, c0_); part(i, j, h, tg); cap = c0_; } }
        if (j > i && dist(Pp(a), Pp(c)) < 1.7) { const at = tg || c.busy && c.at === a || a.busy && a.hero || c.busy && c.hero, al_ = a.stk || c.stk ? .080 : .035, x = cross_(S[i].T, S[j].T, 0); if (x) { hit = 1; part(i, j, x, 0); } const y = cross_(limbs(i,j), S[j].T, at ? al_ : 0); if (y) { hit = 1; part(i, j, y, 0); } const z = cross_(S[i].T, limbs(j,i), at ? al_ : 0); if (z) { hit = 1; part(i, j, z, 0); } } } }
    if (!hit) break; }
  // 打到旁邊去了：不准站進石頭、柱子裡
  for (let i = 0; i < n; i++) { const u = U[i], p = u.pw; let dx = 0, dz = 0, l = 0; const tr = (P, r) => { const q = push([P[0], 0, P[2]], r), x = q[0] - P[0], z = q[2] - P[2], m = Math.hypot(x, z); if (m > l && m < 1.2) { l = m; dx = x; dz = z; } }; if (u.down || u.hp <= 0) { if (p.sol_ > 40 && p.m && p.m.t >= p.m.to - .01) continue; for (const b of ['pelvis', 'spine3', 'head', 'shinL', 'shinR', 'footL', 'footR']) { const P = p.bone(b); if (P[1] - surfH(P[0], P[2]) < .7) tr(P, .15); } p.sol_ = l > .004 ? 0 : (p.sol_ || 0) + 1; } else if (!cine) { p.sol_ = 0; tr(Pp(u), .30); } if (l > .004) { const k = Math.min(1, .05 / l); p.shift(dx * k, dz * k); } }
  // 雙人站位與刀身避讓結算完才校正。只移肘腕，兩腳、臂長及刀柄握姿不變。
  if(!cine) for(const {pw:t} of U){
    if(t.m?.pressBack)settleBack(t,t.m.pressBack);
    const bind=t.m?.bind;
    if(!bind || bind.a.m!==bind.attack || !t.palm?.R)continue;
    const {a,mv,tc}=bind;
    if(a.w?.k==='dao' && !mv.thrust && !mv.sh && !mv.foot && !mv.el && !t.w){
      catchWrist(t,a,bind);
      continue;
    }
    const k=ss(-.056,-.003,a.m.t-tc)*(1-ss(.017,.12,t.m.t-bind.stop));
    if(k<=0)continue;
    const [point,radius]=interception(a,t,mv);
    const palm=t.palmAt(), v=sub(point,palm), l=len(v);
    if(l<.0001 || l>.30)continue;
    const n=norm(mix3(t.palm.R.n,norm(v),.54));
    const delta=sub(mad(point,n,-radius),palm);
    t.r.arm('R',mad(t.bone('handR'),delta,k*clamp(.137/Math.max(.001,len(delta)))));
    t.r.write();
  }
};
// 出手初段跟住對手，落腳後不再追。接觸時只量間隙，不把人拉到刀前。
const trail = (u, T, mv, z) => run((function* () { const p = u.pw; let a = T.pw.zone(z); u.nt = 0; while (p.m && p.m.n === mv.n && p.m.t < mv.tc - .08 && !u.nt) { yield; if (u.nt || !p.m || p.m.n !== mv.n || p.m.t >= mv.tc - .08) break; const b = T.pw.zone(z), x = b[0] - a[0], y = b[2] - a[2], l = Math.hypot(x, y); if (l > .001 && l < .35) { const k = Math.min(1, E.d * 1.6 / l); slide(u, x * k, y * k); } a = b; } })());
// 刀背的碰撞線比外衣窄，留衣料厚度。拳腳仍用原動捕容差。
const hitMargin=(p,mv)=>p.w?.k==='dao' && !mv.sh && !mv.foot ? .038 : .12;
const reach = (u, T, mv, contact) => { const p = u.pw, w = p.w, S_ = segs(T), L = [...S_.T, ...S_.L], P = mv.foot ? [[p.bone('shin' + mv.foot), p.bone('toe' + mv.foot), .03]] : mv.sh ? [[p.bone('uarmL'), p.bone('uarmL'), .07], [p.bone('uarmR'), p.bone('uarmR'), .07]] : w && w.p ? [[w.k === 'pole' ? p.tip(-1) : p.tip(.2), p.tipE ? p.tipE() : p.tip(1), .012]] : [[p.bone('hand' + (mv.hand || 'R')), p.palmAt(mv.hand || 'R'), .03]];
  let gap = Infinity;
  for (const [a, b, R] of P) for (const [c, d, Q] of L) {
    const [distance,edge]=ss2(a,b,c,d);
    if(distance-R-Q>=gap) continue;
    gap=distance-R-Q;
    if(contact) contact.point=edge;
  }
  return Math.max(0, gap);
};
// 動手前等旁邊的人讓開（最多等一下下）
const wide = (u, T) => { const t0 = G.rt; return () => G.rt - t0 > .45 || !all_().some(v => v !== u && v !== T && !v.down && (dist(Pp(v), Pp(T)) < 1.2 || dist(Pp(v), Pp(u)) < (u.pw.w?.k === 'pole' ? 1.25 : .95))); };
function sepWpn(d) {
  for (const a of B.U) { const p = a.pw, w = p.w; if (!p.on || !w || !w.p || w.mode === 'drop' || !w.m.visible || !p.C.group.visible) continue; const p0 = w.k === 'pole' ? p.tip(-1) : p.tip(0), p1 = p.tipE(), A = Pp(a);
    for (const c of B.U) { if (c === a || !c.pw.on || !c.pw.C.group.visible || dist(Pp(c), A) > 2.7) continue; const tg = a.at === c && a.busy, M = tg ? -.012 : .085, s = c.pw.s; let m = 0, n = null; for (const [x, y, R] of WC) { const [l, q0, q1] = ss2(p0, p1, c.pw.bone(x), c.pw.bone(y)), e = R * s + M - l; if (e > m) { m = e; n = sub(q1, q0); } } if (!n) continue;
      let dx = n[0], dz = n[2], q = Math.hypot(dx, dz); const C_ = Pp(c); if (q < .02 || m > .16) { dx = C_[0] - A[0]; dz = C_[2] - A[2]; q = Math.hypot(dx, dz) || 1; } const k = Math.min(m * Math.min(1, d * 26), d * (m > .10 ? 5.5 : 3)) / q; dx *= k; dz *= k;
      const fr = u => !u.busy && !u.down || /guard|hurt|flinch|_d(uck|roll|odge)/.test(u.pw.m?.n || ''), me = !a.busy ? 1 : fr(c) ? 0 : tg ? 0 : .5; if (me < 1) slide(c, dx * (1 - me), dz * (1 - me)); if (me > 0) slide(a, -dx * me, -dz * me); } }
}
// 要動手了：站在路線上、站在對手旁邊的人先跳開
function room(u, T, o = {}) { const A = Pp(u), Q = Pp(T), L = Math.max(.01, dist(A, Q)), f = [(Q[0] - A[0]) / L, 0, (Q[2] - A[2]) / L]; for (const v of all_()) { if (v === u || v === T || v.busy || v.down || o.not === v) continue; const P = Pp(v), s = (P[0] - A[0]) * f[0] + (P[2] - A[2]) * f[2], w = (P[0] - A[0]) * f[2] - (P[2] - A[2]) * f[0], n = dist(P, Q);
    // 前排已經隔開一個身位，後排可留在掌勁的延長線上。
    if(u.hero && v.side===T.side && s>L+1.06 && Math.abs(w)<.62){
      v.wt=Math.max(v.wt||0,1.8);
      continue;
    }
    if (!(n < 2.0 || s > -.4 && s < L + 2.2 && Math.abs(w) < 1.0)) continue; const sg = w >= 0 ? 1 : -1, tr = [1, -1].map(k => { const c = clamp(s, 0, L + .6), x = A[0] + f[0] * c + f[2] * sg * k * 2.3, z = A[2] + f[2] * c - f[0] * sg * k * 2.3; return { q: inA([x, 0, z]), k }; }).map(e => ({ ...e, bad: (solidAt(e.q[0], e.q[2], .3) ? 5 : 0) + (e.k < 0 ? 1.5 : 0) + (dist(e.q, Q) < 1.6 ? 3 : 0) })).sort((a, b) => a.bad - b.bad)[0]; if (v.task) { v.task.done = true; v.see=0; } v.wt = 2; v.task = run((function* () { yield* flank(v,v.side===u.side?T:u,tr.q,3); if (!v.busy && !v.down && v.hp > 0) v.pw.rest(0, { yaw: yawTo(Pp(v), Pp(T)), k: .4 }); })()); } }
const near = u => { let b = null, bd = 1e9; for (const v of u.side === 'h' ? foes() : ours()) { const d = dist(Pp(u), Pp(v)); if (d < bd) { bd = d; b = v; } } return b; }, crowd = u => B.U.some(v => v !== u && dist(Pp(u), Pp(v)) < 1.35);
const inA = (p, r = .5) => { const dx = p[0] - B.c[0], dz = p[2] - B.c[1], l = Math.hypot(dx, dz), m = B.r - r; if (l > m) { p[0] = B.c[0] + dx / l * m; p[2] = B.c[1] + dz / l * m; } return push(p, .32); };
// 環伺時步幅小，面朝圈內。腳跟隨跨步落地，下一步再量一次刀距。
function* flank(v,target,dest,steps=2) {
  const p=v.pw;
  for(let i=0;i<steps && !v.busy && !v.down && target.hp>0;i++) {
    const P=Pp(v), y=yawTo(P,Pp(target)), n=dist(P,dest);
    if (n<.11) break;
    const d=mul(sub(dest,P),Math.min(.42,n)/n);
    const q=add(P,d);
    if (solidAt(q[0],q[2],.32) || all_().some(w=>w!==v && dist(q,Pp(w))<.94)) break;
    const side=dot(d,rgt(y))>0?'R':'L', T=.34;
    p.look=target.pw;
    p.rest(0,{yaw:y,k:T,step:side});
    const t0=p.m.t;
    p.m.slide=a=>{const k=ss(.025,T,a-t0);return [d[0]*k,d[2]*k];};
    yield T+.035;
  }
}
function ringside(u,T,force) {
  const q=Pp(T), h=Pp(u);
  for(const v of foes()) {
    if (v===T || v===u || v.busy || v.down || !v.pw.idling || v.task || gdOff(v)) continue;
    const P=Pp(v), near=dist(P,q)<2.7, away=norm(sub(P,q));
    v.pw.C.face.set(near?'shock':'glare',1,near?.6:1);
    v.wt=1.2;
    if(near) v.cover=G.t+.75;
    // 正在撞擊線上的人來不及讓開，但能先抬手護臉。
    if(force>=2 && dot(away,norm(sub(q,h)))>.91)continue;
    const next=near ? add(P,mul(away,force===3?.68:.37)) : add(P,mul(norm(sub(h,P)),.36));
    v.task=run(flank(v,u,inA(next),near?2:1));
  }
}
function* shift(u, T) {
  if(T && u.side==='f' && !u.d.far){
    const p=Pp(u),q=Pp(T), a=yawTo(q,p), r=dist(p,q);
    const turn=angD(yawTo(q,Pp(B.sel||u)),a);
    const arc=(turn<0?-1:1)*(r>3?10:16);
    const next=mad(q,fwd(a+arc),clamp(r-.35,2,3.35));
    yield* flank(u,T,inA(next)); return;
  }
   const p = u.pw, P = Pp(u), t = T ? Pp(T) : [B.c[0], 0, B.c[1]], a = yawTo(t, P) + (RF() < .5 ? -1 : 1) * (18 + RF() * 34), f = fwd(a), r = u.d?.far ? 4.3 + RF() * 1.2 : u.side === 'f' ? 2.7 + RF() * 1.5 : 2.4 + RF() * 1.2; let q = inA([t[0] + f[0] * r, 0, t[2] + f[2] * r]); if (dist(q, P) < .5 || solidAt(q[0], q[2], .3)) return; yield* walk(p, q[0], q[2], u.lai ? 1.25 : 1.05, { max: 2.6, until: () => u.busy }); if (!u.busy && T) { p.rest(0, { yaw: yawTo(Pp(u), Pp(T)), k: .5 }); } }
const hold = u => { u.busy = 1; u.see=0; if (u.task) { u.task.done = true; u.task = null; } }, free = u => { u.busy = 0; u.wt = .6 + RF() * 1.6; };
// 輪到他的時候，背對著對手就先轉過來
const faceT = (u, T) => { if (!T || u.down) return; const p = u.pw, y = yawTo(Pp(u), Pp(T)); if (Math.abs(angD(p.bodyYaw(), y)) > 40) p.rest(0, { yaw: y, k: .4, step: 'L' }); };
export const settle = u => { const p = u.pw; if (u.hp <= 0 || u.down) return; const T = near(u); p.rest(0, { yaw: T ? yawTo(Pp(u), Pp(T)) : undefined, k: .5, step: 'L' }); };
// ================= 主角的回合 =================
function* heroTurn(u) {
  const p = u.pw; hold(u); p.lbT = 1; if (!p.idling && p.m) settle(u); const home = [...Pp(u)]; B.home = home; B.sel = B.sel && B.sel.hp > 0 ? B.sel : near(u); B.zone = B.zone || 'chest'; B.act = null; B.hold = 0; B.sk = null; faceT(u, B.sel); p.C.face.set(condition(u)>.45?'grit':B.o.tale?'calm':'stern', 1, 5); slow(1); H.cmd(u, B); B.snap = 1; followShot(cmdCam, { k: 9, see: p }); B.free = 1; let mode = 0; E.mark?.('輪到主角', 14);
  if (B.o.tut) yield* B.o.tut('hero', B);
  while (true) { B.pk = B.free;
    if (E.auto) { E.auto(B, u); } if (done()) break;
    // 走位：圈圈裡面隨便走
    const T = B.sel; if (!B.hold) { const w = drive(p, E.d, { run: 3.6, lim: q => { const dx = q[0] - home[0], dz = q[2] - home[2], r = Math.hypot(dx, dz); return r > 3.2 ? [home[0] + dx / r * 3.2, 0, home[2] + dz / r * 3.2] : q; }, rest: () => ({ yaw: T ? yawTo(Pp(u), Pp(T)) : p.yaw }) }); mode = B.mv = w ? 1 : 0; } else if (!B.chg) { mode = B.mv = 0; B.chg = run((function* () { yield* charge(p, { yaw: T ? yawTo(Pp(u), Pp(T)) : p.bodyYaw(), w: 2, amp: B.o.tale?.45:1, quiet:B.o.tale && condition(u)<.4 }); B.chg = null; if (B.free && !B.act && p.m?.n === 'h_chg') settle(u); })()); }
    if (T) p.look = T.pw; if (B.hold && T) readHand(T, B.zone); B.gk = T && T.g && !gdOff(T) && !(B.sk && SKILL[B.sk].over) && !B.th ? T.g.k : null; if (!B.hold) { B.th = B.sk || B.o.flat ? null : TH.nearThing(Pp(u), 1.4); if (B.th) tip('th', `旁邊有${B.th.d.n}。站在這裡出<em>掌</em>，會把它打出去`, () => !B.free || !B.th); else if (B.gk && S.hits > 0) tip('gd', '他會<em>護</em>住一個地方，打在那裡會被擋。滑到別的地方打', () => !B.free); else if (skillsN() && S.qi >= 2) tip('sk', '學到身法了。先按<em>招</em>選一種，再出掌', () => !B.free); } const a = B.act; B.act = null; if (a) { if (a.k === 'sel') { B.sel = a.u; H.cmd(u, B); snd.play('tick', .4); if (!mode && p.idling) p.rest(0, { yaw: yawTo(p.p, Pp(a.u)), k: .4 }); } else if (a.k === 'palm') { if(B.o.tale) H.hint(''); H.cmd(null); B.free = 0; const sk = B.sk; B.sk = null; if (!sk && B.th) yield* fling(u, T, B.th, a.q); else if (sk) yield* skill(u, T, sk, a.q); else yield* palm(u, T, a.z || B.zone, a.q); B.th = null; break; } else if (a.k === 'item') { H.cmd(null); B.free = 0; yield* useItem(u, a.i); break; } else if (a.k === 'rest') { H.cmd(null); B.free = 0; yield* rest(u); break; } else if (a.k === 'sky') { H.cmd(null); B.free = 0; const L = B.U.find(v => v.lai && v.hp > 0); yield* borrow(u, L, T); break; } }
    yield; }
  B.free = 0; B.gk = B.sk = B.th = null; H.cmd(null); free(u); }
// 站在主角斜後方，看得到對手和會飛出去的方向
/** 高處看全場：每個人都要落在血條下面、按鈕上面的那一塊 */
const overFit = (L, yaw, pit, g, dt) => { const f = fwd(yaw), r = rgt(yaw), a = pit * D, fv = 50, ty = Math.tan(fv * D / 2), tx = ty * innerWidth / innerHeight, d = [f[0] * Math.cos(a), -Math.sin(a), f[2] * Math.cos(a)], up = [f[0] * Math.sin(a), Math.cos(a), f[2] * Math.sin(a)], c = L.reduce((q, b) => [q[0] + b[0] / L.length, g, q[2] + b[2] / L.length], [0, g, 0]), pts = []; for (const q of L) pts.push([q[0], g, q[2]], [q[0], g + 1.85, q[2]]); let D_ = 8, T = [...c];
  for (let i = 0; i < 14; i++) { const p = [T[0] - d[0] * D_, T[1] - d[1] * D_, T[2] - d[2] * D_]; let x0 = 9, x1 = -9, y0 = 9, y1 = -9; for (const q of pts) { const v = [q[0] - p[0], q[1] - p[1], q[2] - p[2]], z = Math.max(.3, v[0] * d[0] + v[1] * d[1] + v[2] * d[2]), x = (v[0] * r[0] + v[2] * r[2]) / z / tx, y = (v[0] * up[0] + v[1] * up[1] + v[2] * up[2]) / z / ty; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); } const k = Math.max((x1 - x0) / 1.50, (y1 - y0) / .98), sx = (x0 + x1) / 2 + .05, sy = (y0 + y1) / 2 - .20; D_ = clamp(D_ * Math.pow(k, .8), 5.2, 16); const mx = sx * D_ * tx * .9, my = sy * D_ * ty * .9 / Math.sin(a); T = [T[0] + r[0] * mx + f[0] * my, g, T[2] + r[2] * mx + f[2] * my]; }
  const p = [T[0] - d[0] * D_, T[1] - d[1] * D_, T[2] - d[2] * D_], w = B.ofw && B.ovt > .05 && dt ? B.ofw : (B.ofw = { p, t: T, D: D_, f: fv }), k = 1 - Math.exp(-(dt || 0) * 4); w.p = mix3(w.p, p, k); w.t = mix3(w.t, T, k); w.D = D_; return w; };
// 鏡頭會不會卡進山壁、石頭裡（從鏡頭往人的方向量一半的路）
const camHit = (p, c) => { for (let u = 0; u < .55; u += .11) { const x = lerp(p[0], c[0], u), z = lerp(p[2], c[2], u), y = lerp(p[1], c[1], u), h = solidAt(x, z, .15); if (h && y < groundH(x, z) + h[3] + .3) return 1; } return clear(p, c) > 1 ? 1 : 0; };
/** 輪到你的鏡頭：主角和對手一定同時在畫面裡，頭不躲到血條後面，腳不被按鈕蓋住 */
const fitTwo = (P, q, g, yaw, o) => { const f = fwd(yaw), r = rgt(yaw), ty = Math.tan(o.fv * D / 2), tx = ty * innerWidth / innerHeight, dx = q[0] - P[0], dz = q[2] - P[2], fx = dx * r[0] + dz * r[2], fz = Math.max(-.6, dx * f[0] + dz * f[2]), qh = groundH(q[0], q[2]) + 1.78; let bk = o.bk, h = o.h, a = .5, sx = 0, ok = 0;
  const at = (z, Y, a_) => { const ca = Math.cos(a_), sa = Math.sin(a_), dy = Y - (g + h), de = Math.max(.2, z * ca - dy * sa); return [(dy * ca + z * sa) / de / ty, de]; };
  for (let i = 0; i < 26; i++) { let lo = 0, hi = 1.25; for (let k = 0; k < 14; k++) { a = (lo + hi) / 2; if (at(bk, g, a)[0] < o.ft) lo = a; else hi = a; } const zh = at(bk, g + 1, a)[1], zf = at(bk + fz, g + 1, a)[1], m = .36 * tx * zh; sx = clamp(fx * .5, -m, m); const ex = Math.abs(fx - sx) / zf / tx, hy = at(bk + fz, qh, a)[0], w = ex > .60, v = hy > o.hd; if (!w && !v) { ok = 1; break; } if (w) bk *= 1.07; else if (bk < 4.7) { bk *= 1.06; h += .05; } else h += .16; if (bk > o.mx || h > 5.4) { ok = !w && h <= 5.4 ? 1 : 0; break; } }
  if (dx * f[0] + dz * f[2] < Math.hypot(dx, dz) * .34) ok = 0;
  // 退不夠遠的時候：寧可切到主角的腳，也要看得到對手的臉
  if (!ok && at(bk + fz, qh, a)[0] > o.hd) { let lo = 0, hi = a; for (let k = 0; k < 14; k++) { const m = (lo + hi) / 2; if (at(bk + fz, qh, m)[0] > o.hd) hi = m; else lo = m; } const need = lo; lo = 0; hi = a; for (let k = 0; k < 14; k++) { const m = (lo + hi) / 2; if (at(bk, g + 1.05, m)[0] < -.80) lo = m; else hi = m; } a = Math.max(need, hi); }
  return { bk, h, a, sx, ok, f, r }; };
// 越肩看敵。以兩人連線為軸，保留前景肩線；走位、拖鏡、捏合時讓回全景。
function shoulder(V,u,T,P,q,g,ty,dt,snap) {
  const asp=innerWidth/innerHeight;
  const free=G.drag || Math.abs(G.dy)>4 || G.zm>.04;
  const push=ss(0,1,B.hz);
  const f=fwd(ty), r=rgt(ty), side=B.cs||1;
  const back=lerp(B.mv?2.7:1.92,1.55,push), offset=lerp(.70,.68,push);
  const c=mad(mad(P,f,-back),r,-side*offset);
  c[1]=g+1.74+.50*clamp(G.cp,-.3,.7)-.04*push;
  const aim=mad(q,r,side*clamp(.32+.13*(dist(P,q)-2),.26,.72));
  aim[1]=lerp(q[1]+.34,T.pw.head()[1]-.17,.53);
  // 鏡位切換跨過人物時先稍稍退開。靠牆就沿用避障鏡頭。
  const ok=asp<.95 && !free && !T.down && !camHit(c,aim) && !camHit(c,P);
  const k=ok?1:0;
  B.shoulder=snap?k:lerp(B.shoulder||0,k,1-Math.exp(-dt*9));
  const a=B.shoulder;
  if (a<.001) return;
  V.p=mix3(V.p,c,a); V.t=mix3(V.t,aim,a);
  V.f=lerp(V.f,clamp(2*Math.atan(.219/asp)/D,40,57)-push*3,a);
  V.foc=aim; V.foc2=P; V.dof=.09; V.hand=.18;
}
export const cmdCam = (t, dt) => { const u = B.cur || B.U[0], P = u.pw.pelvis(), T = B.sel || near(u) || u, q = Pp(T), g = groundH(P[0], P[2]), dd = clamp(dist(P, q), 1.2, 7), ty = yawTo(P, q), sn = B.snap;
  if (B.snap) { B.snap = 0; B.ovt = 0; B.ovn = (B.ovn || 0) + 1; G.dy = 0; const sc_ = s => { const f = fwd(ty + s * 24), c = [P[0] - f[0] * 3.2, g + 2.2, P[2] - f[2] * 3.2], O_ = B.U.filter(v => v !== u && !v.dead).map(v => v.pw); let n = clear(c, [q[0], g + 1, q[2]]) + bodies(c, [P[0], g + 1.2, P[2]], O_, .1); for (const v of O_) { const b = v.pelvis(), e = Math.hypot(b[0] - c[0], b[2] - c[2]); if (e < 1.7) n += 2.4 - e; } return n; }; B.cs = sc_(1) <= sc_(-1) ? 1 : -1; B.co = 0; }
  const boss = B.U.some(v => v.boss && v.hp > 0), O = { fv: 54, bk: 3.0 + dd * .10, h: 2.35 + clamp(G.cp, -.3, .7) * 1.4, ft: -.56, hd: boss ? .30 : .40, mx: 5.6 }, c1 = [P[0], g + 1.4, P[2]];
  // 背後是山壁、石頭：換一個角度站；都不行就站近一點，切到大腿，兩個人的臉還是都看得到
  const OV = [O, { ...O, bk: 2.3, h: 1.95, ft: -1.2, mx: 3.4 }, { ...O, bk: 1.7, h: 1.85, ft: -1.7, mx: 2.4 }], pos = (z, k = 1) => [P[0] - z.f[0] * z.bk * k + z.r[0] * z.sx, g + z.h, P[2] - z.f[2] * z.bk * k + z.r[2] * z.sx], ck = (o_, v) => { const z = fitTwo(P, q, g, ty + o_, OV[v]); return z.ok && !camHit(pos(z), c1); };
  if (!B.co || (B.cot = (B.cot || 0) - dt) < 0 && !G.drag) { B.cot = .5; if (!B.co || !ck(B.co, B.cv || 0)) { const s_ = B.cs || 1, A_ = [24, -24, 12, -12, 42, -42, 60, -60]; let hit = 0; for (let v = 0; v < 3 && !hit; v++) for (const e of A_) if (ck(e * s_, v)) { B.co = e * s_; B.cv = v; hit = 1; break; } if (!hit) { B.co ||= 24 * s_; B.cv = 2; } } }
  if (sn) G.cy = ty + B.co;
  if (!G.drag) { const w = ty + B.co + G.dy; G.cy += angD(G.cy, w) * (1 - Math.exp(-dt * (B.mv ? .7 : 4))); if (B.zoomT) G.dy *= Math.exp(-dt * 2); } else { G.cy += angD(G.cy, ty + B.co + G.dy) * .5; }
  const h = B.hold ? 1 : 0; B.hz = lerp(B.hz || 0, h, 1 - Math.exp(-dt * 6));
  let z = fitTwo(P, q, g, G.cy, OV[B.cv || 0]); for (let i = 0; i < 40 && !z.ok && !G.drag; i++) { const e = angD(G.cy, ty + B.co); if (Math.abs(e) < 2) break; G.cy += clamp(e, -5, 5); z = fitTwo(P, q, g, G.cy, OV[B.cv || 0]); }
  let bk = z.bk, hh_ = z.h; if (camHit(pos(z), c1)) for (const k of [.8, .64, .5]) { bk = z.bk * k; if (!camHit(pos(z, k), c1)) break; }
  const sm = sn || B.fb == null || !dt ? 1 : 1 - Math.exp(-dt * 5); B.fb = lerp(B.fb ?? bk, bk, sm); B.fh = lerp(B.fh ?? hh_, hh_, sm); B.fa = lerp(B.fa ?? z.a, z.a, sm); B.fx = lerp(B.fx ?? z.sx, z.sx, sm);
  const f = z.f, r = z.r, ca = Math.cos(B.fa), sa = Math.sin(B.fa), p0 = [P[0] - f[0] * B.fb + r[0] * B.fx, g + B.fh, P[2] - f[2] * B.fb + r[2] * B.fx], t0 = [p0[0] + f[0] * ca * 4, p0[1] - sa * 4, p0[2] + f[2] * ca * 4]; const tf = fwd(ty), al = Math.min(clamp(dd * .62, .8, 3.6), 1.38) * .8, p1 = [P[0] - f[0] * 2.75, g + 1.55 + clamp(G.cp, -.3, .7) * 1.4, P[2] - f[2] * 2.75], t1 = [P[0] + tf[0] * al, g + .95, P[2] + tf[2] * al], e1 = ss(0, 1, B.hz);
  { const hd = T.pw.head(), dz = Math.max(.6, (hd[0] - p1[0]) * f[0] + (hd[2] - p1[2]) * f[2]), el = Math.atan2(hd[1] + .16 - p1[1], dz), lh = Math.max(.6, Math.hypot(t1[0] - p1[0], t1[2] - p1[2])), a0 = Math.atan2(p1[1] - t1[1], lh), a1 = Math.min(a0, Math.atan((boss ? .28 : .36) * Math.tan(24 * D)) - el); t1[1] = p1[1] - Math.tan(a1) * lh; }
  const V = { p: mix3(p0, p1, e1), t: mix3(t0, t1, e1), f: lerp(54, 48, B.hz), foc: Pp(u), foc2: q, dof: .12, d: 4, sr: 9, see: 1.9 };
  // 輪到你：先從高處往下看清楚誰站哪裡，再落到主角背後；兩指捏放也能自己拉上去
  B.ovt = (B.ovt ?? 9) + dt; if (sn) { const L = B.U.filter(v => !v.dead && v.hp > 0).map(Pp), w = overFit(L, G.cy, B.o.tale ? 36 : 47, g, 0); B.ovno = !B.o.tale && (camHit(w.p, [P[0], g + 1.2, P[2]]) || camHit(w.p, [q[0], g + 1.2, q[2]])) ? 1 : 0; } const ov = Math.max(B.ovno ? 0 : clamp(G.zm || 0), (1 - ss(.55, 1.55, B.ovt)) * (B.ovno ? 0 : B.ovn === 1 ? 1 : .6)) * (1 - B.hz); if (ov > .004) { const L = B.U.filter(v => !v.dead && v.hp > 0).map(Pp), e = ss(0, 1, ov), w = overFit(L, G.cy, B.o.tale ? 36 : 47, g, dt), hh = w.D; V.p = mix3(V.p, w.p, e); V.t = mix3(V.t, w.t, e); V.f = lerp(V.f, w.f, e); V.dof *= 1 - e; V.d = lerp(4, hh, e); V.sr = lerp(9, 12, e); V.see = 1.9 + 3.6 * e; }
  if (B.on && B.free && u.hero && T!==u) shoulder(V,u,T,P,q,g,ty,dt,sn);
  return V; };
function* rest(u) { const p = u.pw; u.busy = 1; B.rested = 1; snd.play('breath', .5); H.word('調息', p.head(), ''); const c = [...Pp(u)], sd = B.cs || 1; p.lbT = 0; p.play('h_rest', { k: .3, rate: 1.7, loop: 0 }); cut(t => { const f = fwd(p.O.yaw + 24 * sd); return { p: [c[0] + f[0] * 2.2, groundH(c[0], c[2]) + 1.1, c[2] + f[2] * 2.2], t: [c[0], groundH(c[0], c[2]) + 1.12, c[2]], f: 44, foc: c }; }); yield 1.5; S.qi = Math.min(S.qiM, S.qi + 2 + eqv('br')); heal(S, 8); S.bond = Math.min(100, S.bond + 6); H.bars(B.U); H.num(8, p.head(), '調息', 'heal'); yield .3; p.lbT = 1; settle(u); yield .25; }
function* useItem(u, i) { const it = ITEM[i], p = u.pw, o = u.lai ? S.lai : S; S.items[i]--; hold(u); const w0 = p.w && p.w.k, m0 = p.w && p.w.mode; const c = [...Pp(u)]; if (w0 !== 'pole') p.take(i === 'bun' ? 'bun' : 'gourd'); p.lbT = 0; p.play(u.lai ? 'l_eat' : 'l_eat', { k: .3, rate: 1.5, loop: 0 }); cut(t => { const f = fwd(p.O.yaw + 22); return { p: [c[0] + f[0] * 1.9, groundH(c[0], c[2]) + 1.35, c[2] + f[2] * 1.9], t: [c[0], groundH(c[0], c[2]) + 1.25, c[2]], f: 42, foc: c }; }); yield .9; if (it.hp) { heal(o, it.hp); H.num(it.hp, p.head(), it.n, 'heal'); } if (it.qi) { S.qi = Math.min(S.qiM, S.qi + it.qi); H.word('內力 +' + it.qi, p.head(), ''); } snd.play('cue', .4); H.bars(B.U); yield .7; if (u.hero) { p.take(null); p.lbT = 1; } settle(u); yield .2; }
// ================= 一掌 =================
const ZDIR = { rib: 48, back: 180 };
// 墊步進到起手位置，留最後一小段讓原動作發力。
// 貼太近了：面對著人往後跳開一步，不轉身背對他
function* hop(p, to, q) { const P = p.pelvis(), y = yawTo(P, q), n = 'h_dback', t0 = .05, t1 = 1.12; p.play(n, { yaw: y, t: t0, k: .12, to: t1, rate: 1.25 }); const a = p.rootW(t0), b = p.rootW(t1), W = [to[0] - P[0] - (b[0] - a[0]), to[2] - P[2] - (b[2] - a[2])]; p.m.slide = t => { const k = ss(.10, .62, t); return [W[0] * k, W[1] * k]; }; snd.play('cloth2', .5); puff(P[0], P[2], 4, .14); yield () => !p.m || p.m.n !== n || p.m.t >= t1 - .06; }
// 站起來、站穩之後離人太近：往後跳開，別擋在中間
function* giveRoom(T) { const E0 = near(T); if (!E0 || T.hp <= 0 || T.down || B.cur === T || !B.on) return; const P = Pp(T), Q = Pp(E0); if (dist(P, Q) > 1.7) return; const y = yawTo(Q, P), to = [0, 35, -35].map(a => { const f = fwd(y + a); return inA([P[0] + f[0] * 1.2, 0, P[2] + f[2] * 1.2]); }).find(q => dist(q, P) > .6 && !solidAt(q[0], q[2], .3) && !B.U.some(v => v !== T && v.hp > 0 && dist(Pp(v), q) < .85)); if (!to) return; yield* hop(T.pw, to, Q); if (T.hp > 0 && !T.down) settle(T); yield .12; }
function* approach(p, to, yaw, o = {}) { const P = p.pelvis(), d0 = dist(P, to), kp = o.keep ?? 1.3;
  if (d0 < kp + .21) return;
  // 近身後退、橫移不用轉身跑步。抬靠位那隻腳，軀幹跟著移。
  if (d0 < 1.35 && Math.abs(angD(yaw, yawTo(P, to))) > 65) {
    const w = Math.min(.52, d0 - kp), t = .19 + .22 * w, d = mul(sub(to, P), w / d0);
    if (!solidAt(P[0] + d[0], P[2] + d[2], .28)) {
      p.rest(0, { yaw, k: t, step: dot(d, rgt(yaw)) > 0 ? 'R' : 'L' });
      p.m.t = 0;
      p.m.slide = a => { const k = ss(0, t, a); return [d[0] * k, d[2] * k]; };
      yield t;
    }
    return;
  }
  const v = Math.min(o.v || lerp(4.2, 5.6, RF()), d0 < 1.4 ? 2.1 : 6), y0 = yawTo(to, P), f = fwd(y0), g = [to[0] + f[0] * kp, 0, to[2] + f[2] * kp]; if (d0 > 3.4 && chance(.4)) { const r = rgt(y0), sd = chance(.5) ? 1 : -1, m = [lerp(P[0], g[0], .5) + r[0] * sd * d0 * .13, 0, lerp(P[2], g[2], .5) + r[2] * sd * d0 * .13]; if (!solidAt(m[0], m[2], .4)) yield* walk(p, m[0], m[2], v, { near: .6, end: 0, run: 1, max: 1.4, ghost: 1 }); } yield* walk(p, g[0], g[2], v, { near: Math.max(.11, v * .042), end: 0, run: 1, max: 2.0, ghost: 1 }); }
/** 從現在站的地方開始出招，邊出邊滑到對的位置：打到的那一刻剛好到位 */
export function warp(p, mv, al, lead = .07) { const P = p.pelvis(), dx = P[0] - al.s[0], dz = P[2] - al.s[2], l = Math.hypot(dx, dz); if (l < .05) return { O: al.O }; const t0 = mv.t0 || 0, t1 = Math.max(t0 + .2, mv.tc - lead); return { O: { p: [al.O.p[0] + dx, al.O.p[1], al.O.p[2] + dz], yaw: al.O.yaw }, slide: t => { const k = ss(t0, t1, t); return [-dx * k, -dz * k]; } }; }
// 看當下的站距、喘息及重心。只在原本學會、且能打到指定部位的招式中選擇。
function condition(u) {
  const pain=1-ss(.18,.54,u.hp/u.hpM);
  const brace=u.st.open || u.st.daze || u.st.dizzy || u.down ? 1 :
    1-ss(.2,2.6,G.t-(u.st.hurtAt??-99));
  return Math.max(pain,brace*.85,(u.hero && !S.qi) ? .55 : 0);
}
function palmChoice(u,T,L,behind,o) {
  if (o.id) return o.id;
  const tired=condition(u)>.45, close=dist(Pp(u),Pp(T))<1.55;
  let keys;
  if (u.pw.k==='old') keys=close?['inch','sink','push','side']:['step','push','sink','side'];
  else if (!B.o.tale && S.hits < 8 && !behind && !o.counter)
    keys=close?['sink','push']:['step','sink'];
  else if (tired || o.counter) keys=close?['inch','sink','side','push']:['step','push','side'];
  else if (B.o.tale && !behind) keys=close?['inch','sink','side']:['step','push','turn','spin'];
  const list=keys && L.filter(k=>keys.includes(k));
  return zz(list?.length ? list : L.length?L:['step'],'pm');
}
export function* palm(u, T, z, q, o = {}) {
  const p = u.pw, t = T.pw; hold(u); hold(T); if (!t.idling && !T.down && !o.ch && !(twoH(T) && T.g?.k === 'up')) t.rest(0, { k: .2 }); p.lbT = 1; let zone = z === 'rib' ? (chance(.5) ? 'ribL' : 'ribR') : z === 'shol' ? 'sholL' : z;
  const behind = Math.abs(angD(t.bodyYaw(), yawTo(Pp(T), Pp(u)))) > 115 && !T.down; const L = S.known.filter(k => behind ? ['step', 'push', 'inch', 'stomp', 'turn'].includes(k) : PZ[k].includes(z)); let id = palmChoice(u,T,L,behind,o), mv = ST.PALM[id]; u.mvk = id; if (z === 'rib') zone = id === 'side' ? 'ribR' : 'ribL';
  // 他轉過來面對；背對著的就打背
  let face = yawTo(Pp(T), Pp(u)); if (behind) { zone = 'back'; } else if (Math.abs(angD(t.bodyYaw(), face)) > 22) t.rest(0, { yaw: face, k: .32, step: 'L' }); t.look = p; const dir0 = o.wheel?.y ?? yawTo(Pp(u), Pp(T)), da = (o.wheel || id==="inch") ? 0 : zone === 'ribL' ? -50 : zone === 'ribR' ? 50 : (RF() - .5) * 16; room(u, T); const dir = () => dir0 + (zone === 'ribL' || zone === 'ribR' ? 0 : da);
  // 他護著、閃得掉、還是打得進去：放手的那一刻就決定了
  let oc = 'hit'; if (u.hero && T.side === 'f' && !o.sky && !B.o.flat) { if (q >= 1.3 && !o.ch && !o.free && !o.sk) { if (S.qi > 0) { S.qi--; H.bars(B.U); if (S.qi <= 1) tip('qi', '最準的那一掌要用一口<em>內力</em>。擋得準、按<em>息</em>都會回來'); } else { q = 1.02; H.word('氣不夠', p.head(), 'low'); } } if (!o.free && !behind && !T.d.iron && !T.down) oc = o.sk ? (guarded(T, z) && !SKILL[o.sk].over ? 'break' : 'hit') : guarded(T, z) ? (q >= 1.3 ? 'break' : 'block') : q < .98 && !gdOff(T) && chance((T.d.nim || 0) * (1.2 - q) * 1.6) ? 'slip' : 'hit'; }
  if (oc !== 'block' && (zone === 'ribL' || zone === 'ribR')) { t.rest(0, { yaw: dir0 + 180 + da, k: .34, step: da > 0 ? 'L' : 'R' }); }
  if(o.counter && t.bl) {
    // 讓對方把被架開的兵刃收回去，再量還手的一步。避免拿踢腿中的腰高當作落點。
    for(let a=0;a<.21 && t.bl;a+=E.d) yield;
  }
  const tz = oc === 'block' ? { zone: gdPt(T, zone, dir()) } : t, gapF = a => deep(a, t, fwd(dir())); let A = ST.alignPalm(p, mv, tz, zone, dir(), gapF);
  // 這一招站進去會跟他擠在一起：或是搆不到：換一種搆得到又不會陷進去的身法
  // 對手轉過身後還要再量一次。高掌打大個子時，要用站得高的步法。
  const bad = a => a.over + Math.max(0,(a.miss || 0)-.025);
  const fitPalm = () => {
    // 拍開後的還手可以改用進步掌，指定的絕招仍照原招演出。
    if ((o.id && !o.counter) || bad(A) <= .02) return;
    for (const other of L) {
      if (other === id || p.k==='old' && ['spin','turn','drunk'].includes(other)) continue;
      const next = ST.PALM[other], plan = ST.alignPalm(p,next,tz,zone,dir(),gapF);
      if (bad(plan) < bad(A)-.008) { A=plan; mv=next; id=other; }
      if (bad(A)<.012) break;
    }
  };
  fitPalm();
  snd.play('cloth',.5);
  const track=u.hero && innerWidth<innerHeight && !o.sky;
  if (o.wheel) t.look=null;
  else if (track) palmTrack(p,t,dir0,mv,zone);
  else if (dist(Pp(u),A.s)>1.7) runCam(p,t,dir0);
  if(!o.wheel) yield* approach(p,A.s,A.yaw0,{v:o.v,keep:o.ch?.47:.28});
  if (o.ch) for (let a=0;a<.28&&t.m&&/flinch|hurt/.test(t.m.n)&&t.m.t<.42;a+=E.d) yield;
  A=ST.alignPalm(p,mv,tz,zone,dir(),gapF);
  fitPalm();
  if(dist(Pp(u),A.s)>.64) {
    yield* approach(p,A.s,A.yaw0,{v:2.8,keep:.18});
    A=ST.alignPalm(p,mv,tz,zone,dir(),gapF);
  }
  // 十年練掌不等於有對敵經驗。看過的刀越多，起步越果斷；新學的招仍要找勁。
  const fatigue=condition(u), elder=u.hero && B.o.tale;
  const novice=!elder && u.hero ? .6*(1-ss(0,18,S.hits))+.4*(1-rank(id)/4) : 0;
  p.C.face.set(fatigue>.55?'grit':elder?'focus':novice>.65?'stern':'fierce',1,12);
  t.C.face.set(T.st.open?'shock':'grit',1,12);
  // 節奏：有的快打快收，有的中間沉一下再發
  const wu = mv.tc - mv.t0, sw = pick([0, .10, .18]), rt = (elder ? 1.08 : lerp(1,1.25,RF())) * (wu > 1.2 ? 1.25 : 1); p.play(mv.n, { ...warp(p, mv, A), t: mv.t0, k: o.wheel ? .125 : o.ch ? .19 : .27, mir: mv.mir, rate: rt, warp: s => { const x = (s - mv.t0) / wu;
    if(o.wheel)return 1.28+.45*ss(.24,.7,x)-.7*ss(.82,1,x);
    // 搶步送掌原片在最後一成急轉肩，留出前臂旋轉、掌根抵實的時間。
    const gather=ss(.06,.38,x)*(1-ss(.52,.75,x));
    const release=ss(.55,.82,x)*(1-ss(1,1.2,x));
    const tempo=1-gather*(elder ? .13 : .18*novice+(sw && !o.ch ? .17 : 0))
      +release*(elder ? .24 : .18)-novice*.13*(1-ss(.08,.3,x))
      - fatigue*(.17*gather+.22*ss(1,1.25,x));
    return mv.n==='h_push'?lerp(tempo,.78/rt,ss(.56,.68,x)*(1-ss(1.04,1.2,x))):tempo;
  } }); p.m.pressBack=o.wheel&&zone==='back'?t:null; p.m.effort=fatigue; p.m.novice=novice; p.m.strike = mv; p.m.to = mv.tc; u.mvk = id; moveTitle(mv, p); if (!track && o.ch) chainCam(p, t, dir0, o.ch); else if (!track) strikeCam(p, t, dir0, mv, zone); snd.play('fw' + pick([1, 2, 3]), .8, { at: .02 }); let whoo = 0;
  // 刀手中門已空，讓出這次送掌的路徑。格擋成功則保留架勢。
  if (t.w?.k==='dao' && !behind && oc==='hit' && (zone==='belly'||zone==='chest')) {
    const w=t.w, attack=p.m;
    run((function*(){
      let k=0;
      try {
        while (p.m===attack && t.w===w && t.idling && B.on) {
          k=ss(mv.tc-.35,mv.tc-.045,p.m.t);
          w.lower=k;
          yield;
        }
        for (let a=0;a<.24 && t.w===w && B.on;a+=E.d) {
          w.lower=k*(1-ss(0,.24,a));
          yield;
        }
      } finally {w.lower=0;}
    })());
  }
  let zl = null; p.pre = (pw, d) => { const m = pw.m; if (!m || m.n !== mv.n) { pw.pre = null; pw.palm = null; return; } const x = m.t - mv.tc, w = x < 0 ? ss(-.28, -.033, x) : 1; if (d > 0 && x < -.08) { /* 只在進步時跟住，最後落腳到擊中由肩、肘、腕完成。 */ const zc = tz.zone(zone); if (zl) { const ax = zc[0] - zl[0], az = zc[2] - zl[2], q_ = Math.hypot(ax, az); if (q_ > .0008 && q_ < .30) {const k=Math.min(1,d*1.35/q_);slide(u,ax*k,az*k);} } zl = [...zc]; } pw.palm = w > 0 ? ST.palmFx(pw, zone, tz.zone(zone), dir(), w) : null;
    if(m.pressBack&&pw.palm)pw.palm.R.bend=69;
     if (!whoo && x > -.22) { whoo = 1; if (u.hero && !B.o.tale) kiai(q); snd.play('whoosh2', .55, { rate: 1.1 }); } };
  if(track && !o.ch && !o.sky && oc==='hit' && (o.wheel || wu>.74 && (zone==='face'||zone==='chest'))){
    yield ()=>p.m?.n!==mv.n||p.m.t>=mv.tc-(o.wheel?.62:.42);
    if(p.m?.n===mv.n){
      const side=o.wheel?.side || screenSide(p,t,dir0), f=fwd(dir0),r=mul(rgt(dir0),side);
      E.mark?.('送掌',1);
      cut(time=>{
        const k=ss(0,.34,time),h=p.palmAt(),face=p.zone('face');
        const q=mix3(face,h,.09+.20*k), eye=mad(mad(q,r,1.14+.43*k),f,.57-.44*k);
        eye[1]-=.17;
        return {p:eye,t:q,f:43,foc:face,foc2:h,hand:.04};
      },{k:0});
    }
  }
  if (oc === 'break' || oc === 'slip') { const lead = oc === 'slip' ? .20 : .13; yield () => !p.m || p.m.n !== mv.n || p.m.t >= mv.tc - lead; if (oc === 'break') { T.gb = 1; if (twoH(T)) settle(T); H.word('破！', t.zone(zone), 'big'); snd.play(twoH(T) ? 'tock' : 'pak1', .8, { rate: 1.1 }); shake(.008, .1); } else slipOff(T, dir()); }
  yield () => !p.m || p.m.n !== mv.n || p.m.t >= mv.tc - 1e-3; if (!p.m || p.m.n !== mv.n) { free(u); free(T); return; }
  p.m.to = mv.te;
  if (oc !== 'slip') {
    // 只算碰到的掌。保留兩格讓手肘跟上，腳不在定格中平移。
    const gap = () => len(sub(p.palmAt('R'),tz.zone(zone)));
    for (let a=0;a<.055 && gap()>.048;a+=E.rd) {
      p.m.to=mv.tc;
      yield {r:0};
      if (!p.m || p.m.n!==mv.n) { free(u); free(T); return; }
    }
    p.m.to=mv.te;
    if (gap()>(oc==='block'?.105:.078)) {
      E.mark?.('落空 '+mv.n,1); B.sc.miss=(B.sc.miss||0)+1;
      p.pre=null; p.palm=null;
      H.word('落空',p.head(),'low');
      yield .28;
      if(!u.down) settle(u);
      if(T.hp>0&&!T.down) settle(T);
      free(u); free(T); return;
    }
  }
  if (oc === 'block' || oc === 'slip') { if (oc === 'slip') H.word('打空', p.head(), 'low'); yield* blocked(u, T, zone, dir(), tz.zone(zone), mv, oc === 'slip'); p.pre = null; p.palm = null; p.C.face.set('stern', 1, 4); if (S.hp > 0 && !u.down && !p.idling) settle(u); free(u); if (T.hp > 0 && !T.down) free(T); return; }
  const r_ = yield* impact(u, T, zone, z, dir(), q, mv, { id, brk: oc === 'break', ...o });
  if (r_ === 'chain') { yield () => !p.m || p.m.n !== mv.n || p.m.t >= mv.tc + .20; p.pre = null; p.palm = null; const Z = zonesNow().map(x => x[0]).filter(x => x !== z && x !== 'rib'), nz = pick(Z.length ? Z : [z]), n = (o.ch || 0) + 1; H.word(['', '再一掌', '第三掌'][n], p.head(), 'big'); yield* palm(u, T, nz, 1.35, { ch: n, k: n > 1 ? .95 : .62, v: 5.4 }); return; }
  // 收勢：看清楚他飛出去，再退回來
  yield () => !p.m || p.m.n !== mv.n || p.m.t >= mv.te; p.pre = null; p.palm = null; p.C.face.set(B.o.tale?'calm':'stern', 1, 4); if(!o.keep && !(p.k==='old' && p.m?.idle)) yield* backOff(u, T); free(u); }
// ================= 學來的招：自己選，用內力 =================
// 斗笠客的回身掌。先探過腰位，再繞支撐腳折入背門，終點接原片第一格。
function* wheelStep(u,T){
  const p=u.pw,t=T.pw,c=Pp(T),start=Pp(u),y=t.bodyYaw(),a=yawTo(c,start);
  const end=ST.alignPalm(p,ST.PALM.turn,t,'back',y,h=>deep(h,t,fwd(y)));
  const R=dist(c,start),r=dist(c,end.s),to=yawTo(c,end.s);
  if(Math.abs(angD(y,a))>136 || solidAt(end.s[0],end.s[2],.28))return null;
  const paths=[1,-1].map(side=>{
    let sweep=angD(a,to);
    if(sweep*side<0)sweep+=360*side;
    const v=[start],len=[0]; let cost=0;
    for(let i=1;i<=40;i++){
      const x=i/40, radius=lerp(lerp(R,.95,ss(0,.53,x)),r,ss(.57,1,x));
      const b=mad(c,fwd(a+sweep*(.14*x+.86*ss(.13,1,x))),radius);
      if(solidAt(b[0],b[2],.29))cost+=6;
      for(const h of all_())if(h!==u&&h!==T&&!h.down&&dist(b,Pp(h))<.69)cost+=.57;
      len.push(len[i-1]+dist(v[i-1],b)); v.push(b);
    }
    return {side,v,len,cost:cost+len[40]};
  }).sort((a,b)=>a.cost-b.cost);
  const {side,v,len}=paths[0],L=len[40],duration=Math.max(.54,L/5.35);
  if(paths[0].cost-L>=6)return null;
  T.st.lost=1; t.look=p; p.look=null;
  const f=fwd(y),b=mul(rgt(y),side);
  E.mark?.('切步',1); p.go(5,.09);
  // 由刀手肩側看人逼近，他轉頭慢了一步，鏡頭留在他面前。
  cut(()=>{
    const h=p.pelvis(),aim=mix3(h,p.head(),.25);
    const eye=mad(mad(c,f,-1.43),b,1.06);eye[1]=c[1]+.34;
    return {p:eye,t:aim,f:49,foc:h,foc2:t.head(),hand:.06};
  },{k:0});
  let i=1,l=0,passed=false;
  for(let time=0;time<duration;){
    const dt=Math.min(E.d,duration-time);
    if(dt<=0){yield;continue;}
    time+=dt;
    const x=time/duration,d=L*(x-.052*Math.sin(2*Math.PI*x));
    while(i<40&&len[i]<d)i++;
    const h=mix3(v[i-1],v[i],clamp((d-len[i-1])/Math.max(.001,len[i]-len[i-1])));
    p.v=p.vT=(d-l)/dt; l=d;
    const heading=yawTo(p.p,h);
    p.yaw+=angD(p.yaw,heading+angD(heading,end.yaw0)*ss(.73,1,x))*Math.min(1,dt*23);
    p.p=push(h,.265,p);
    if(!passed && dot(sub(h,c),f)<.32){
      passed=true;t.look=null;t.C.face.set('surprise',1,15);snd.play('whoosh',.63);
      cut(time=>{
        const face=t.zone('face'),q=mix3(face,p.head(),.29);
        const eye=mad(mad(face,f,1.71),b,1.15-.78*ss(0,.64,time));
        eye[1]-=.16;
        return {p:eye,t:q,f:41,foc:face,foc2:p.head(),hand:.04};
      },{k:0});
    }
    yield;
  }
  E.mark?.('回身',1);
  return dist(Pp(u),end.s)<.39 ? {y,side} : null;
}

function* skill(u, T, k, q) {
  const K = SKILL[k], p = u.pw, t = T.pw; const qc = qcost(k); if (S.qi < qc) { H.word('內力不夠', p.head(), 'low'); yield .4; return; } S.qi -= qc; H.bars(B.U); q = Math.max(1.12, q); H.big(PNAME[k]); snd.play('fw3', .7); snd.play('cue', .5, { rate: .8 }); hold(u); hold(T); if (T.down) yield* getUp(T); hold(T);
  const wheel=k==='turn' && B.o.tale && u.hero ? yield* wheelStep(u,T) : null;
  if (k === 'turn' && !wheel) { // 繞到背後
    const c = Pp(T), y = t.bodyYaw(), b = fwd(y), a0 = yawTo(c, Pp(u)), sd = [1, -1].map(s => { const f = fwd(y + 90 * s), x = c[0] + f[0] * 1.25, z = c[2] + f[2] * 1.25; return { s, b: (solidAt(x, z, .3) ? 9 : 0) + Math.abs(angD(a0, y + 90 * s)) * .01 }; }).sort((x, z) => x.b - z.b)[0].s, f1 = fwd(y + 90 * sd), P1 = [c[0] + f1[0] * 1.25, c[2] + f1[2] * 1.25], P2 = [c[0] - b[0] * 1.35, c[2] - b[2] * 1.35]; t.look = null; T.st.lost = 1; room(u, T); if (!solidAt(P2[0], P2[1], .3)) { const gy = groundH(c[0], c[2]); cut(() => { const a = Pp(u), n = norm([a[0] - c[0], 0, a[2] - c[2]]), r = [n[2] * -sd, 0, n[0] * sd]; return { p: [a[0] + n[0] * 1.75 + r[0] * .75, gy + 1.62, a[2] + n[2] * 1.75 + r[2] * .75], t: [c[0], gy + 1.08, c[2]], f: 56, foc: c, dof: .1 }; }, { k: 11 }); yield* walk(p, P1[0], P1[1], 6.4, { near: .6, end: 0, run: 1, max: .9, ghost: 1 }); snd.play('whoosh', .6); yield* walk(p, P2[0], P2[1], 6.0, { near: .3, end: 0, run: 1, max: .8, ghost: 1 }); H.word('後面！', p.head(), 'big'); t.C.face.set('surprise', 1, 14); } }
  yield* palm(u, T, K.z, q, { wheel, id: k, sk: k, k: K.k || 1, re: k === 'low' ? 'sweep' : k === 'rise' ? 'chin' : undefined, v: 5.2 });
  if (k === 'stomp' && u.hp > 0) for (const v of foes()) if (v !== T && !v.down && dist(Pp(v), Pp(u)) < 3.2) { v.st.open = 1; v.av += 260 / v.spd; if (v.g) v.g.k = null; if (!v.busy) v.pw.play('r_flinch', { t: .06, to: 1.2, k: .08, yaw: v.pw.bodyYaw(), end: () => settle(v) }); H.word('站不穩', v.pw.head(), 'low'); }
  if (k === 'spin' && u.hp > 0) { const V = foes().filter(v => v !== T && !v.down && dist(Pp(v), Pp(u)) < 4.2).sort((x, z) => dist(Pp(x), Pp(u)) - dist(Pp(z), Pp(u)))[0]; if (V && !done()) { H.word('還有你！', p.head(), 'big'); hold(V); yield* palm(u, V, 'chest', q, { id: 'spin', sk: k, free: 1, k: .85, v: 6 }); } }
  if (k === 'drunk') { u.st.sway = 1; H.word('飄起來了', p.head(), ''); } }
// ================= 借旁邊的東西：腳一震，東西跳起來，一掌打出去 =================
function* fling(u, T, th, q) {
  const p = u.pw, t = T.pw, mv = ST.PALM.stomp, c = [...th.p]; hold(u); if (T.down) yield* getUp(T); hold(T); if (!t.idling) settle(T); const dir = yawTo(c, Pp(T)), f = fwd(dir), r = rgt(dir), hp = [c[0], surfH(c[0], c[2]) + 1.16 * p.s, c[2]], al = ST.align(p, mv, hp, dir, -.04), ts = .40; t.look = p; p.C.face.set('fierce', 1, 10); room(u, T); yield* approach(p, al.s, al.yaw0, { v: 4.4, keep: .1 }); TH.take(th);
  p.play(mv.n, { ...warp(p, mv, al), t: mv.t0, k: .17, rate: 1.1 }); const g = groundH(c[0], c[2]), S0 = [1, -1].map(s => [c[0] - f[0] * 1.5 + r[0] * 2.0 * s, g + 1.0, c[2] - f[2] * 1.5 + r[2] * 2.0 * s]).sort((a, b) => clear(a, hp) - clear(b, hp))[0]; cut(k => ({ p: mix3(S0, hp, k * .06), t: [c[0] + f[0] * .35, g + .95, c[2] + f[2] * .35], f: 54, foc: hp, dof: .1 }), { k: 0 }); let up = 0;
  p.pre = pw => { const m = pw.m; if (!m || m.n !== mv.n) { pw.pre = null; pw.palm = null; return; } const x = m.t - mv.tc, w = x < 0 ? ss(-.13, 0, x) : 1 - ss(.10, .3, x); pw.palm = w > 0 ? ST.palmFx(pw, 'chest', hp, dir, w) : null; };
  while (p.m && p.m.n === mv.n && p.m.t < mv.tc - 1e-3) { const s = p.m.t; if (s > ts) { if (!up) { up = 1; snd.play('thump', .9, { rate: .8 }); snd.play('boom', .3); shake(.014, .2); buzz(26); ringDust(c, .25, 14, 2.0, .35); } const k = clamp((s - ts) / (mv.tc - ts)), y = lerp(c[1], hp[1] - th.d.c, 1 - (1 - k) * (1 - k)) + .10 * Math.sin(k * Math.PI); TH.pose(th, [c[0] + f[0] * .13 * k, y, c[2] + f[2] * .13 * k], qa([r[0], 0, r[2]], k * k * .7)); } yield; }
  // 打出去
  const good = q >= 1.3, a0 = [c[0] + f[0] * .13, hp[1] - th.d.c, c[2] + f[2] * .13]; p.rate = 0; snd.play('pak3', .9); snd.play(th.d.snd, .6); shake(.012, .16); buzz(24); kiai(1.45); ring(0, hp, .014, .9, .4, 1.1); yield { r: .10 }; p.rate = 1; let k = 0; const D_ = dist(c, Pp(T)), fly = clamp(D_ / 11, .16, .5), z = pick(['chest', 'face']); if (D_ > 2.4) cut(() => { const b = Pp(T), y = yawTo(b, c), v = fwd(y), rr = rgt(y), gg = groundH(b[0], b[2]); return { p: [b[0] - v[0] * 1.7 + rr[0] * .95, gg + 1.45, b[2] - v[2] * 1.7 + rr[2] * .95], t: [b[0] + v[0] * .4, gg + 1.15, b[2] + v[2] * .4], f: 54, foc: b }; }, { k: 0 }); snd.play('whoosh2', .8, { rate: .8 });
  while (k < 1) { k = Math.min(1, k + E.d / fly); const e = sub(t.zone(z), [0, th.d.c, 0]), q_ = mix3(a0, e, k); q_[1] += .25 * Math.sin(k * Math.PI) * Math.min(1, D_ / 4); TH.pose(th, q_, qa([r[0], 0, r[2]], .7 + k * 5)); yield; }
  const hit = t.zone(z); TH.smash(th, hit, f); shake(.020, .28); buzz(38); const n = Math.max(6, Math.round((u.atk * 1.5 + 8) * th.d.dmg * (good ? 1.3 : 1) - T.def * .6)), iron = T.d?.iron && !T.st.open; B.sc.hit += good ? 1 : 0; hurt(T, iron ? 2 : n, iron ? '鐵布衫' : th.d.n); S.bond = clamp(S.bond + 10, 0, 100); if (T.g) T.g.k = null; const kill = T.hp <= 0; if (!iron) { if (!kill) T.st.open = 1; yield* react(T, z, dir, good ? 3 : 2, kill, { from: u }); } else { posture(T, 14); t.play('r_flinch', { yaw: dir + 180, t: .06, to: .6, k: .06, end: () => settle(T) }); yield .5; free(T); }
  yield () => !p.m || p.m.n !== mv.n || p.m.t >= mv.te; p.pre = null; p.palm = null; p.C.face.set('stern', 1, 4); settle(u); yield .2; free(u); }
function* backOff(u, T) { const p = u.pw, P = Pp(u); if (p.k==='old') { settle(u); yield .2; return; } if (done()) { settle(u); return; } const E0 = near(u); if (!E0) return; const y = yawTo(Pp(E0), P), f = fwd(y + (RF() - .5) * 60), d = dist(P, Pp(E0)); p.rest(0, { yaw: yawTo(P, Pp(E0)), k: .42, step: 'L' }); if (d < 1.9) { yield .18; let q = inA([P[0] + f[0] * 1.4, 0, P[2] + f[2] * 1.4]); if (dist(q, P) > .6) { p.play('h_dback', { yaw: yawTo(P, Pp(E0)), k: .12, rate: 1.25, to: 1.25, end: () => settle(u) }); yield .5; return; } } yield .2; }
/** 打實的那一刻：停住、陷進去、再放出去 */
function* impact(u, T, zone, z, dir, q, mv, o = {}) {
  const p = u.pw, t = T.pw, d = fwd(dir), good = q >= 1.3 && !!++B.sc.hit, C = t.C, s = ST.POSE[zone] ? norm(ST.POSE[zone](d).n) : d; let dmg = (u.atk * 1.55 + 5) * q * (T.st.open ? 1.45 : 1) * (zone === 'back' ? 1.35 : 1) * (T.st.back ? 1.25 : 1) * (u.hero && u.st.fire ? 1.7 : 1) - T.def * .9; if (u.hero) u.st.fire = 0; const ef = u.hero && !B.o.tale && !o.sky ? effect(T.d, zone === 'ribL' || zone === 'ribR' ? 'rib' : zone.startsWith('shol') ? 'shol' : zone === 'back' ? '' : zone) : 0; dmg *= ef > 0 ? 1.42 : ef < 0 ? .66 : 1; dmg *= (.94 + RF() * .12) * edge() * (o.k || 1) * (o.brk ? .85 : 1) * (u.hero ? deft(z) * (B.o.tale ? 1 : ripe(u.mvk)) : 1); T.st.back = 0; const iron = T.d?.iron && !T.st.open && !o.sky; if (iron) dmg *= .14; dmg = Math.max(iron ? 1 : 4, Math.round(dmg)); const kill = T.hp - dmg <= 0 && !(T.d?.iron); const lv = kill || good ? 3 : q >= .9 ? 2 : 1;
  if (u.hero && T.side==='f') ringside(u,T,lv);
  E.mark?.('打到 ' + zone + ' ' + mv.n, 2); const TP = [0, .062, .088, .119][lv], DP = [0, .016, .026, .038][lv] * (iron ? .25 : 1), c0 = t.zone(zone); G.hitP = c0; p.rate = 0; t.rate = 0; slow(.18, 60); const pre = p.pre; let k = 0, el = 0; const bone = p.k!=='old' && kill && good && zone === 'chest' && !T.boss; if (u.hero && !o.sky && !iron) impactShot(p,t,dir,zone,lv); else pressCam(p,t,c0,dir,lv,zone);
  snd.contact(zone,lv,iron); if (iron) { snd.play('tok3', .9, { rate: .8 }); snd.play('steel', .3, { rate: .55 }); spark(c0, mul(d, -1), 14); } shake([0, .005, .009, .016][lv], .13); buzz(10 + lv * 9); if (kill && good && !bone) ink(.032, c0); for (let i = 0; i < 6 + lv * 3; i++) { const a = R() * 6.283; dust(c0, [Math.cos(a) * 1.7 - d[0] * .6, Math.sin(a) * 1.7, -d[2] * .6], .035 + R() * .05, .3, .32, { gr: 2.2, dr: 5 }); }
  t.C.face.set(iron ? 'grit' : 'braceHit', 1, 48); const bend = zone === 'belly' ? [4, 8, 9] : zone === 'chest' ? [-2,-5,-6] : zone === 'back' ? [10, -4, -8] : zone.startsWith('rib') ? [9,zone==='ribR'?12:-12,6] : [-5,4,-5], hd = zone === 'face' ? [34, 0, 14] : zone === 'chin' ? [0, -38, 0] : zone.startsWith('shol') ? [0, 14, -16] : [0, 18, 0];
  p.pre = pw => { const cc = add(t.zone(zone), mul(s, DP * k * (pw.m?.pressBack ? .15 : .9))); pw.palm = ST.palmFx(pw, zone, cc, dir, 1); if(pw.m?.pressBack)pw.palm.R.bend=69; pw.palm.rp = [0, -.02 * k, 0]; }; if (bone) { C.bn ||= bones(C); }
  const can = u.hero && good && !kill && !iron && !T.down && !o.sky && !o.free && !B.o.flat && (o.ch || 0) < 2 && S.qi > 0 && !(B.o.easy && S.hits < 4); let ch = 0; const TC = can ? Math.max(TP, .46) : TP; if (can) { B.inp = null; H.counter(1, '追'); }
  u.stk=1;
  while (el<TC) { el+=E.rd; k = 1 - Math.exp(-el / .024); const u_ = Math.min(1, el / TP); if (can && !ch && (B.inp === 'c' || E.auto && E.autoCounter && el > .14)) { ch = 1; H.counter(0); if (el > .16) break; } const neck=ss(.015,TP,el), weight=ss(.019,TP+.014,el), breath=ss(.15,.44,el);
    if (el-E.rd<TP*.74 && el>=TP*.74 && !iron) t.C.face.set(zone==='belly'?'gasp':'expel',1,17);
    const load=(.55+.15*lv)*(iron?.14:1);
    // 肩先吃力，胸背與下盤稍後才跟上。肋掌帶轉身，腹掌收腹，胸掌仰身。
    const side=zone.endsWith('L')?1:zone.endsWith('R')?-1:0;
    const snap=load*k*(1-.55*breath);
    t.fxA = { bend:mul(bend,load*(k-.3*breath)), hd:mul(hd,load*neck),
      sp:[side*11*snap,0,-side*7*snap],
      cl:(zone==='belly'?[4,9,4,9]:side?[6,side*7,6,-side*7]:[5,-6,5,-6]).map(v=>v*snap),
      rp:[0,-.052*weight*load,-.036*weight*load] }; dent(C, t.zone(zone), s, DP * k); if (bone) xray(C, el / TP, c0); if (lv === 3 && u_ > .55 && !o.th) { o.th = 1; snd.play('pierce', .5); } yield { r: 0 }; }
  u.stk = 0; if (can) { H.counter(0); B.inp = null; } if (bone) xray(C, -1); p.rate = t.rate = 1; slow(1,30); p.pre = (pw) => { const m = pw.m; if (!m || m.n !== mv.n) { pw.pre = null; pw.palm = null; return; } const w = 1 - ss(.025, .235, m.t - mv.tc); pw.palm = w > .01 ? ST.palmFx(pw, zone, add(c0, mul(d, m.pressBack ? .006 : .05 + (m.t - mv.tc) * .4)), dir, w) : null; };
  releaseLoad(t,.16,w=>dent(C,w?t.zone(zone):null,s,DP*w));
  if (lv===3 && !iron) {
    // 掌風由接觸點透到背後，腳下的土沿受力方向掠走。
    const q=t.pelvis();
    puff(q[0],q[2],11,.28,[d[0]*2.3,d[2]*2.3],.39,.32);
    chips([q[0],surfH(q[0],q[2])+.05,q[2]],6,mul(d,2),[[.21,.17,.11],[.11,.09,.065]],.62);
    gust({ p: sub(c0, mul(d, .1)), d, v: 22, r: .45, w: .35, life: .3, rad: .6 }); snd.play('boom', .5, { rate: 1.2 }); G.blur = { t: 0, T: .095, a: .012, p: c0 }; } if (u.hero && !B.o.tale && !o.sky) proof(u, T, d, c0, rank(u.mvk));
  // 傷害、狀態、熟練
  if (u.hero && T.d?.awe && !T.hitN && !kill && !B.o.tale) run((function* () { yield .9; if (T.hp > 0) H.word(pick(T.d.awe), t.head(), 'say'); })()); T.hitN = (T.hitN || 0) + 1; hurt(T, dmg, iron ? '鐵布衫' : ef > 0 ? '要害' : ef < 0 ? '皮厚' : good ? '透勁' : zone === 'back' ? '背後' : '', ef > 0 ? 'wk ' : ef < 0 ? 'hd ' : ''); if (ef && note(T.kind, z)) { if (ef > 0) H.toast('看穿' + T.n, `怕打${ZN_(z)}：${WKT[T.kind] || ''}`); else tip('hd', `${T.n}的${ZN_(z)}<em>皮厚</em>，打了不痛。每個人怕的地方不一樣，換個地方試`, () => 0); H.know?.(T); } if (ef > 0 && !kill) { T.av += 1000 / T.spd * .30; posture(T, 14); } S.bond = clamp(S.bond + (good ? 14 : 8), 0, 100); if (T.st.open) T.st.open = 0; if (u.hero && !B.o.tale) { ripen(u.mvk, good ? 2 : 1); const g = gain(z); for (const k_ of g) H.toast('那一掌又順了一點', PNAME[k_]); }
  if (iron) { t.play('r_flinch', { yaw: dir + 180, t: .06, to: .5, k: .06, end: () => settle(T) }); p.C.face.set('surprise', 1, 10); p.play('h_hurt2', { k: .1, t: .05, to: 1.5 }); posture(T, 9 + q * 8); yield { r: .30 }; slow(1, 8); wallCam(p, t, dir); yield .75; if (!T.down) free(T); return; }
  if (ch) { S.qi--; H.bars(B.U); if (T.g) T.g.k = null; const kb = .5, f_ = d, e0 = p => ss(.06, .5, p) * kb; t.play(zone === 'belly' ? 'h_hurt2' : 'r_flinch', { yaw: dir + 180, t: .06, to: 1.2, k: .07, slide: solidAt(Pp(T)[0] + d[0] * .7, Pp(T)[2] + d[2] * .7, .3) ? null : tt => [f_[0] * e0(tt), f_[2] * e0(tt)], end: () => { if (T.hp > 0 && !T.down && !T.busy) settle(T); } }); t.C.face.set('ouch', 1, 14); slow(1, 9); return 'chain'; }
  setG(T, GZ[z]); if (!kill) { if (z === 'belly') { T.av += 1000 / T.spd * .45; T.st.slow = 1; H.word('岔氣', t.head(), 'low'); } if (z === 'face') { T.st.daze = 2; } if (z === 'shol' && t.w && !T.st.bare) { T.st.bare = 3; dropW(T); H.word('鬆手', t.head(), 'low'); } if (z === 'rib') { T.st.back = 1; } }
  // 收掌和對手倒地同時演。追掌已在上方分流，不奪取下一招的控制。
  if(p.k==='old' && B.o.tale && !o.keep && p.m?.n===mv.n) {
    const strike=p.m, scene=B.o;
    run((function*(){
      yield ()=>!B.on || B.o!==scene || p.m!==strike || strike.t>=Math.min(mv.te,mv.tc+.43);
      if(B.on && B.o===scene && p.m===strike && !u.down) {
        p.pre=p.palm=null;
        p.C.face.set('calm',1,4);
        p.rest(0,{yaw:p.bodyYaw(),k:.46,step:'L'});
      }
    })());
  }
  yield* react(T, zone, dir, lv, kill, { from: u, re: kill ? undefined : o.re });
  if(kill && !foes().length) yield {r:.48};
  slow(1,4);
}
const dent = (C, c, d, k) => { const v = C.dn.value; if (!c || k <= .0005) { v[0].w = 0; C.dd.value.w = 0; return; } v[0].set(c[0], c[1], c[2], k); v[1].w = 0; C.dd.value.set(d[0], d[1], d[2], 0); };
function xray(C, k, c) { const P = E.gfx.P.xr.value; if (k < 0) { XR.bk.value = 1; let a = 1; run((function* () { while (a > 0) { a -= E.rd * 9; P.x = Math.max(0, a); yield { r: 0 }; } C.bn.visible = false; P.x = 0; })()); return; } C.bn.visible = true; XR.bk.value = k * .86; P.x = Math.min(1, k * 9); P.w = Math.max(0, .5 - k); while ((C.ci ??= 0) < CRACK.length && CRACK[C.ci] <= k * .86) { snd.play('bone' + (1 + C.ci % 3), .8); C.ci++; } if (k > .95) C.ci = 0; }
// 血、字
// 出掌時的一喝、挨打的悶哼（聲音是配好的，換一點高低就是別人）
const kiai = q => { if (chance(q >= 1.3 ? .95 : .6)) E.voice?.bark('阿掌', pick(['喝！', '哈！', '嘿！']), { v: q >= 1.3 ? 1 : .8, rate: .97 + RF() * .07, low: 1 }); }, PIT = { t2: .80, g4: .76, f3: .78, f2: .86, t1: 1.10, g3: 1.06, t3: .96, g2: .93, g1: .90 };
const groan = (T, n) => { if (T.hero && B.o?.tale) return; if (T.lai) { if (chance(.45)) E.voice?.bark('老賴', pick(['哎喲喂！', '媽呀！']), { v: .9, low: 1 }); return; } if (chance(T.hero ? .7 : .55)) E.voice?.bark('阿掌', n > T.hpM * .16 ? '啊！' : '呃！', { v: T.hero ? .95 : .7, rate: (T.hero ? 1 : PIT[T.kind] || .92) * (.97 + RF() * .06), low: 1 }); };
function hurt(T, n, tag, c = '') { if(n>0 && T.st) T.st.hurtAt=G.t; if (T.side === 'h') B.sc.hurt++; groan(T, n); n = Math.round(n); T.hp = Math.max(T.d?.iron && !B.noFloor ? 1 : 0, T.hp - n); H.num(n, add(T.pw.head(), [0, .25, 0]), tag, c + (T.side === 'h' ? ' me' : '')); H.bars(B.U); T.flash = 1; }
const posture = (T, n) => { T.ps = Math.min(100, (T.ps || 0) + n); };
function dropW(T) { const p = T.pw, w = p.w; if (!w) return; const P = [...w.p], y = surfH(P[0], P[2]) + .03; snd.play('steel', .5, { rate: .8 }); const m = w.m; p.w = null; p.r.free = true; p.r.hw = 0; T.dw = m; let q = w.q, v = [(RF() - .5) * 1.4, 1.6, (RF() - .5) * 1.4], pos = P; const tq = qm(qa([0, 1, 0], RF() * 6), qa([1, 0, 0], Math.PI / 2)); run((function* () { for (let a = 0; a < 1; a += E.d) { v[1] -= 9.8 * E.d; pos = add(pos, mul(v, E.d)); if (pos[1] < y) { pos[1] = y; v = [0, 0, 0]; } q = CL_slerp(q, tq, Math.min(1, E.d * 9)); m.matrix.compose({ x: pos[0], y: pos[1], z: pos[2] }, { x: q[0], y: q[1], z: q[2], w: q[3], _x: q[0], _y: q[1], _z: q[2], _w: q[3] }, { x: 1, y: 1, z: 1 }); m.matrixWorldNeedsUpdate = true; yield; } })()); T.wk = w.k; }
import { qs as CL_slerp } from './m.js';
const pickUp = T => { if (T.dw) { T.dw = null; T.pw.take(T.wk, T.d.wo); T.st.bare = 0; } };
// 剛剛好強那麼一點：他佔上風，對手就更拼；他快不行了，對手手軟一點。不會說出來
const tide = () => { const f = B.U.filter(v => v.side === 'f'), a = S.hp / S.hpM, b = f.reduce((s, v) => s + Math.max(0, v.hp), 0) / f.reduce((s, v) => s + v.hpM, 1); return B.o.flat ? 1 : clamp(1 + (a - b) * .9, .80, 1.7) * (B.o.ease || 1); };
// 贏太多的時候，對手也會咬牙撐住；快輸的時候，那一掌會更沉
const edge = () => { if (B.o.flat) return 1; const f = B.U.filter(v => v.side === 'f'), a = S.hp / S.hpM, b = f.reduce((s, v) => s + Math.max(0, v.hp), 0) / f.reduce((s, v) => s + v.hpM, 1); return clamp(1 - (a - b) * .30, .80, 1.12); };
// 臉上的傷，一場一場累積
export function wound(n, k = 1) { const C = B.U.find(v => v.hero)?.pw.C || E.pw.boy?.C; if (!C?.hurt) return; S.hurt ||= [0, 0, 0, 0]; const v = n / S.hpM * k; S.hurt[0] = Math.min(B.o?.hurtMax ?? .55, S.hurt[0] + v * .8); S.hurt[1] = Math.min(B.o?.hurtMax ?? .45, S.hurt[1] + v * .6); S.hurt[3] = Math.min(.8, S.hurt[3] + v * .7); C.hurt.value = [...S.hurt]; }
// 那一口氣：快倒的瞬間，抓準了就站住；每場一次
function* gasp(T, u, dir) { const p = T.pw; B.gone = 1; S.hp = 0; H.bars(B.U); p.C.face.set('pain', 1, 30); p.play('h_hurt2', { yaw: dir + 180, t: .04, to: 1.1, k: .08, rate: .55 }); slow(.12, 60); G.dim = .55; snd.play('heart', 1); const c = p.zone('head'), f = fwd(dir), r = rgt(dir), g = [c[0] - f[0] * .75 + r[0] * .55, c[1] - .02, c[2] - f[2] * .75 + r[2] * .55]; cut(k => ({ p: mix3(g, p.zone('head'), k * .04), t: p.zone('head'), f: 38, foc: p.zone('head'), kl: 1.1, dof: .3 }), { k: 0 }); E.mark?.('那一口氣', 8); H.gasp(1); B.inp = null; let ok = 0, tm = 0; const N = 1.35; while (tm < N + .25) { tm += E.rd; H.gaspAt(clamp(tm / N)); if (E.auto && E.autoGasp !== 0 && tm > N - .04) B.inp = 'c'; if (B.inp === 'c') { ok = Math.abs(tm - N) < .17 ? 1 : 0; if (ok || tm > .35) break; } B.inp = null; yield { r: 0 }; } H.gasp(0); B.inp = null; G.dim = 1; slow(1, 8); if (ok) { S.hp = Math.max(1, Math.round(S.hpM * .16)); T.st.fire = 1; T.av = 0; H.bars(B.U); H.big('還沒完'); snd.play('boom', .7); snd.play('breath', .8); buzz([30, 30, 60]); p.C.face.set('fierce', 1, 14); ringDust(Pp(T), .3, 16, 2.2, .4); p.lbT = 1; settle(T); yield .7; } else { p.lbT = 0; yield* react(T, 'chest', dir, 3, true); } }
// 丟石頭：拍得準，石頭會打回去
function* throwAt(u, T, id, follow = false) {
  const p = u.pw, t = T.pw, mv = ST.THROW[id]; if (T.down) yield* getUp(T); hold(T); if (!t.idling) settle(T); const d0 = dist(Pp(u), Pp(T)); if (d0 < 3.0) { const y = yawTo(Pp(T), Pp(u)), f = fwd(y), q = inA([Pp(T)[0] + f[0] * 4.2, 0, Pp(T)[2] + f[2] * 4.2]); yield* walk(p, q[0], q[2], 3.4, { max: 1.3, run: 1, ghost: 1 }); } const y0 = yawTo(Pp(u), Pp(T)); if (Math.abs(angD(p.bodyYaw(), y0)) > 14) { p.rest(0, { yaw: y0, k: .32, step: 'L' }); yield .3; } const face = y0 + 180; if (Math.abs(angD(t.bodyYaw(), face)) > 20) t.rest(0, { yaw: face, k: .3, step: 'L' }); t.look = p; p.look = t; if (T.hero) t.lbT = 1; room(u, T); foeCam(p, t, y0, T); H.foeAct(u, mv.nm);
  if (!follow) moveTitle(mv, p);
  const m = prop('stone', { r: mv.big ? .085 : .042 }); E.sc.add(m); let hq = [0, 0, 0, 1]; const inH = () => { const h = p.palmAt('R'); place(m, h, hq); }; const D_ = Math.max(1.6, dist(Pp(u), Pp(T))), fly = D_ / mv.v, rt = clamp((mv.tr - mv.t0) / lerp(.62, .9, RF()), .7, 1.5); p.play(mv.n, { yaw: y0, t: mv.t0, k: .16, rate: rt, to: mv.te }); const TL = (mv.tr - mv.t0) / rt + fly; let tm = 0; const at = () => TL - tm; B.tel = { T, low: mv.low, t: at, TL: Math.min(TL, 1.1), k: mv.low ? 'low' : 'mid' }; B.inp = null; H.defend(1, mv.low); if (B.o.tut) run(B.o.tut('foe', B, mv, at) || (function* () { })()); let a = null, press = null, pt = 0, c = null, lock = 0; const tgt = () => t.zone(mv.z === 'face' ? 'chin' : 'chest');
  while (tm < TL) { tm += E.d; if (E.auto) E.autoDef?.(B, mv, at()); if (lock > 0 || mv.low && B.inp === 'g') B.inp = null; if (B.inp && !press) { const w = at(), k = B.inp; B.inp = null; if (k === 'g' && w < .34) { press = 'g'; pt = w; if (T.hero && !mv.low) stopPalm(T, () => c || tgt()); if (T.lai) t.play('l_blockh', { t: .38, k: .1, to: 1.6, rate: 1.2 }); } else if (k === 'd' && w < .46) { press = 'd'; pt = w; dodge(T, mv, y0, Math.max(.16,w), B.tel.side); } else { lock = .42; H.word('早了', t.head(), 'low'); } } if (lock > 0) lock -= E.d; if (p.m && p.m.n === mv.n && p.m.t < mv.tr) inH(); else { if (!a) { a = p.palmAt('R'); snd.play('whoosh2', .6, { rate: mv.big ? .8 : 1.4 }); a.t0 = tm; a.to = add(tgt(), [0, 0, 0]); } const k = clamp((tm - a.t0) / Math.max(.05, TL - a.t0)), q = mix3(a, a.to, k); q[1] += Math.sin(k * Math.PI) * (mv.arc || .16); c = q; hq = qa(norm([1, .4, .2]), tm * 14); place(m, q, hq); } yield; }
  B.tel = null; H.defend(0); E.mark?.('石頭到 ' + (press || '沒按'), 1); const good = press === 'g' && !mv.low, perf = good && pt < .15, dodged = press === 'd' && pt > .02; const back = yawTo(Pp(T), Pp(u));
  if (perf) { B.sc.def++; if (T.hero && S.qi < S.qiM) { S.qi++; H.bars(B.U); } snd.play('pak2', 1); ring(0, c, .014, .9, .35, 1.1); shake(.012, .18); buzz(28); H.word('還你', t.head(), 'big'); S.bond = Math.min(100, S.bond + 10); slow(.45, 40); const b0 = [...c], hz = u.pw.zone(pick(['face', 'chest'])); cut(k => { const q = u.pw.pelvis(), f = fwd(back), r = rgt(back), g = groundH(q[0], q[2]); return { p: [q[0] - f[0] * 1.9 + r[0] * .9, g + 1.45, q[2] - f[2] * 1.9 + r[2] * .9], t: [q[0], g + 1.15, q[2]], f: 48, foc: q }; }, { k: 0 }); for (let k = 0; k < 1; k += E.d / Math.max(.12, fly * .8)) { place(m, mix3(b0, hz, k), qa([1, 0, 0], k * 20)); yield; } slow(1, 10); E.sc.remove(m); snd.play('tok2', 1); snd.play('pak1', .9); const n = Math.round(S.atk * 1.7); hurt(u, n, '還他'); u.st.open = 1; chips(hz, 6, [0, .6, 0]); u.busy = 1; if (T.hero) { t.pre = null; t.palm = null; settle(T); } yield* react(u, 'face', back, u.hp <= 0 ? 3 : 2, u.hp <= 0); return; }
  if (good || dodged) { if (good) { snd.play('tok1', .9); hurt(T, 2, '擋'); } else { const pf = pt < .22; H.word(pf ? '閃得漂亮' : '閃過', t.head(), pf ? 'big' : ''); if (pf) { S.bond = Math.min(100, S.bond + 6); u.st.open = 1; } } const f = fwd(y0), v = good ? [f[0] * -1.5 + RF() - .5, 2.4, f[2] * -1.5 + RF() - .5] : [f[0] * mv.v * .8, .4, f[2] * mv.v * .8]; run(drop(m, [...(c || tgt())], v)); yield .35; if (good) { t.pre = null; t.palm = null; settle(T); } yield .4; return; }
  const n = Math.max(3, Math.round((u.atk * 1.2 * mv.dmg - T.def) * tide())); hurt(T, n, ''); if (T.hero) { H.flash(); wound(n); } snd.play('tok2', .9); snd.play('thump', .7); shake(.018, .25); buzz(35); run(drop(m, [...c], [(RF() - .5) * 2, 1.8, (RF() - .5) * 2])); t.C.face.set('wince', 1, 30); if (S.hp <= 0 && T.hero && !B.gone && !B.o.noGasp) { yield* gasp(T, u, y0); return; } t.lbT = 0; if (T.hp <= 0) yield* react(T, 'chest', y0, 3, true); else if (mv.big) yield* react(T, 'chest', y0, 2, false, { re: 'back' }); else { t.lbT = T.hero ? 1 : 0; t.play('h_hurt1', { yaw: y0 + 180, t: .02, to: 1.52, k: .06, rate: 1.2, end: () => { if (T.hero) t.lbT = 1; settle(T); } }); yield .7; } }
function* drop(m, p, v) { let a = 0, s = 0; while (a < 5) { a += E.d; v[1] -= 9.8 * E.d; for (let i = 0; i < 3; i++) p[i] += v[i] * E.d; const g = surfH(p[0], p[2]) + .03; if (p[1] < g) { p[1] = g; if (v[1] < -1) snd.play('tock2', .3); v[1] *= -.35; v[0] *= .5; v[2] *= .5; if (++s > 5) break; } place(m, p, qa([1, .3, 0], a * (s > 3 ? 0 : 9))); yield; } yield 4; E.sc.remove(m); }
function stopPalm(T, at) { const t = T.pw; let k = 0; t.pre = (pw, d) => { k = Math.min(1, k + d / .07); const h = pw.bone('spine3'), f = fwd(pw.bodyYaw()), r = rgt(pw.bodyYaw()), dd = sub(at(), h), l = len(dd), q = l > .56 ? add(h, mul(dd, .56 / l)) : at(); pw.palm = { R: { w: ss(0, 1, k), c: q, n: norm([f[0], .05, f[2]]), f: norm([r[0] * .15, 1, r[2] * .15]), e: [-r[0] * .7, -.7, -r[2] * .7] } }; }; }
// ================= 被打的反應：往哪飛、撞到什麼 =================
// 離最近的牆、柱子、石頭還有多遠
const clr = (x, z) => { let m = 9; for (const c of ROCK) if (c[3] >= .35) m = Math.min(m, Math.hypot(x - c[0], z - c[1]) - c[2]); return MAP.bound ? Math.min(m, MAP.bound(x, z)) : m; };
// 往哪邊倒：手上有刀的人倒下去連刀有一個半人長，旁邊有牆、或快要打出場外，就往空的地方偏一點
function open_(T, dir, re) { const P = Pp(T), w = T.pw.w, nd = w && w.k === 'dao' ? 1.65 : 1.05, L0 = Math.abs(re.kb) || .3; let bc = 1e9, b = dir; for (const a of [0, 15, -15, 30, -30, 45, -45, 60, -60]) { const f = fwd(dir + a); let c = Math.abs(a) * .012; for (const L of re.fall ? [L0 + .55, L0 * .55 + .55] : [L0]) { const x = P[0] + f[0] * L, z = P[2] + f[2] * L; c += Math.max(0, nd - clr(x, z)) * 1.1 + Math.max(0, Math.hypot(x - B.c[0], z - B.c[1]) - (B.r - .7)) * .6; } if (c < bc - 1e-6) { bc = c; b = dir + a; } } return b; }
// 只在兩具軀幹確實接近時傳力。取上一格到這一格的掃掠，避免掉幀漏撞。
function* collideFoes(T,dir,lv,fall,flight){
  const owner=B.o, t=T.pw, f=fwd(dir), start=Pp(T);
  const body=p=>[p.pelvis(),p.bone('spine3'),p.head()];
  let before=body(t);
  while(B.on&&owner===B.o&&t.m===flight&&flight.t<Math.min(flight.to,flight.n0+1.19)){
    yield;
    if(!B.on||owner!==B.o||t.m!==flight)return;
    const now=body(t);
    if(dot(sub(now[0],start),f)>.10){
      for(const v of B.U){
        if(v===T||v.side!==T.side||v.busy||v.down||v.hp<=0||!v.pw.on)continue;
        const q=v.pw,other=body(q);
        if(dot(sub(other[0],before[0]),f)<-.09 || dist(now[0],other[0])>1.61)continue;
        const hit=now.some((a,i)=>ss2(before[i],a,other[0],other[1])[0]<(i===2?.37:.47));
        if(!hit)continue;
        hold(v);
        const hard=fall||lv===3;
        hurt(v,6+lv*4,'撞上');
        q.C.face.set('gasp',1,26);
        E.mark?.('撞倒 '+v.id,1);
        snd.play('thump',.93);snd.play('hit',.54,{lp:900});shake(.013,.16);
        if(G.vo?.impact===t){
          const side=screenSide(t,q,dir),r=mul(rgt(dir),side),g=groundH(start[0],start[2]);
          cut(time=>{
            const k=ss(0,.58,time),a=t.pelvis(),b=q.pelvis(),aim=mix3(a,b,.62);
            aim[1]=Math.max(g+.36,aim[1]+.14*(1-k));
            const eye=mad(mad(aim,r,3.48+.56*k),f,2.08-.29*k);
            eye[1]=g+.43-.18*k;
            return {p:eye,t:aim,f:48,foc:a,foc2:b,hand:.09};
          },{k:0,impact:t});
        }
        yield* react(v,'chest',dir,1,v.hp<=0,{re:hard||!v.hp?'sweep':'back',secondary:true,async:true});
        return;
      }
    }
    before=now;
  }
}

export function* react(T, zone, dir, lv, kill, o = {}) {
  const t = T.pw, key = ST.BYZONE[zone] || ST.BYZONE.chest; let id = o.re || (kill || lv === 3 ? key[1] : lv === 2 && chance(.35) ? key[1] : key[0]); if (T.down) { t.C.face.set('pain', 1, 20); return; } if (!o.re && zone === 'chest' && lv === 1 && chance(.5)) id = 'flinch'; if (!kill&&!o.re&&zone==='chest'&&o.from?.hero &&
      (lv===2||lv===3&&['inch','sink'].includes(o.from.mvk)))id='back';
  if (kill && !ST.REACT[id].fall) id = zone === 'face' ? 'spin' : 'fly'; const re = ST.REACT[id], back = id === 'pushb'; dir = back || re.kb ? open_(T, dir, re) : dir; const y = back ? dir : dir + 180, f = fwd(dir); T.busy = 1;
  // 往後能退多遠：撞到人、撞到牆
  const base=Math.abs(re.kb), P=Pp(T);
  const want=o.secondary && !base ? 1.18 : base ? base*lerp(.8,1.35,RF())*(lv===3?1.25:1) : id==='belly'?.42+lv*.06:0;
  let lim=want,hit=null;
  for(let d=.3;d<=want;d+=.12){
    const x=P[0]+f[0]*d,z=P[2]+f[2]*d;
    if(solidAt(x,z,.30)){lim=Math.max(.1,d-.1);hit={s:lim};break;}
  }
  { const len_ = T.pw.w && T.pw.w.k === 'dao' ? 1.45 : .95; if (re.fall) for (let s = lim; s <= lim + len_; s += .12) if (solidAt(P[0] + f[0] * s, P[2] + f[2] * s, .16)) { lim = Math.max(.1, Math.min(lim, s - len_ - .05)); break; } }   // 躺下來還有半個身子長，也不准躺進東西裡
  const ex = lim - base, t0 = re.t0, e0 = back ? 1.1 : .75; const slide = Math.abs(ex) > .05 ? tt => { const k = ss(t0, t0 + e0, tt) * ex; return [f[0] * k, f[2] * k]; } : null; snd.play(re.air ? 'cloth2' : 'cloth', .7); if (re.air || lv === 3) puff(P[0], P[2], 5, .18, [f[0] * 1.4, f[2] * 1.4], .4, .3);
  const ev=[];
  if(id==='back'){
    for(const [at,foot] of [[.4,'footL'],[.68,'footR'],[1.05,'footR'],[1.43,'footL'],[1.76,'footR']]){
      ev.push([at,p=>{
        const heel=p.bone(foot);
        snd.play('step',.55,{rate:.86+.16*at});
        if(heel[1]-groundH(heel[0],heel[2])<.19)puff(heel[0],heel[2],4,.11,[f[0]*.54,f[2]*.54],.26,.18);
      }]);
    }
  }
  if(hit){
    const th=t0+(re.air?.30:.55)*clamp(hit.s/Math.max(want,.5))+.06;
    ev.push([th,()=>{
      const dm = Math.round(7 + lv * 4); if (T.hp > 0 || !kill) hurt(T, dm, '撞牆'); snd.play('stone', .8, { rate: .9 }); snd.play('thump', .9, { rate: .8 }); shake(.018, .25); const q = Pp(T); puff(q[0] + f[0] * .3, q[2] + f[2] * .3, 9, .22, [-f[0] * .8, -f[2] * .8], .6, .4, .9); chips([q[0] + f[0] * .3, q[1] + .2, q[2] + f[2] * .3], 12, [-f[0] * 1.5, .5, -f[2] * 1.5]);
    }]);
  }
  const land = { fly: .765, chin: 1.55, spin: 1.45, belly: 1.75, head: 2.55, head2: 1.35, sweep: .32, pushb: 1.75 }[id]; if (land) ev.push([land, pw => { const q = pw.pelvis(); puff(q[0], q[2], 10, .26, [f[0] * .6, f[2] * .6], .5, .42); snd.play('thump', 1, { rate: .75 }); snd.play('scrape', .35); snd.play('cloth', .4); shake(.010, .18); pw.C.face.set('pain', 1, 20); }]);
  t.play(re.n, { yaw: y, t: t0, to: re.te, k: .07, slide, ev, air: 0, rate: id==='back'?1.3:lv === 3 ? 1.05 : 1.12 });
  if(o.from?.hero && T.side==='f' && base>1 && lv>=2 && !o.secondary)
    run(collideFoes(T,dir,lv,re.fall,t.m));
  if(id==='fly' && o.from) t.m.grounded=true; E.mark?.('反應 ' + id, 11); if (G.vo?.impact!==t) { if (re.air || id === 'chin') flyCam(t, dir, lv, kill); else if (o.from && G.camS) { const c0 = [...G.camS.p], q0 = Pp(T), a0 = yawTo(q0, c0), g0 = groundH(q0[0], q0[2]), oth = B.U.filter(v => v !== T && v.pw.on).map(v => v.pw), L = [0, 28, -28, 56, -56, 88, -88, 125, -125].map(a => { const v = fwd(a0 + a); return [q0[0] + v[0] * 2.6, g0 + 1.15, q0[2] + v[2] * 2.6]; }); let bi = 0, bv = 1e9; L.forEach((c, i) => { const v = clear(c, [q0[0], q0[1] + .2, q0[2]]) + bodies(c, [q0[0], q0[1] + .3, q0[2]], oth, .1) + Math.floor((i + 1) / 2) * .22; if (v < bv - 1e-6) { bv = v; bi = i; } }); const P0 = L[bi]; cut(() => { const q = Pp(T), h_ = t.bone('head'); return { p: P0, t: [lerp(q[0], h_[0], .5), lerp(groundH(q[0], q[2]) + .85, (q[1] + h_[1]) / 2, .5), lerp(q[2], h_[2], .5)], f: 52, foc: q, dof: .15 }; }, bi < 3 ? { k: 8, soft: 1 } : { k: 0 }); } }
  // 說書下一場沿用武師，上一場落地的回呼不能再改同一具骨架。
  const raidOwner=B.o?.tale ? B.o : null, expired=()=>raidOwner && (!B.on || raidOwner!==B.o);
  const wait = re.fall || kill ? Math.min(1.5, re.te - re.t0) : Math.min(.9, re.te - re.t0); if (o.async) { run(after()); return; } yield wait; run(after());
  function* after() { if (expired()) return; if (T.side === 'f' && T.hp > 0 && !re.fall && Math.abs(re.kb) > 1.5 && B.on && o.from && (yield* relay(T))) return; yield () => expired() || t.m && (t.m.n !== re.n || t.m.t >= re.te - 1e-3); if (expired()) return; if (T.hp <= 0) { yield* faint(T); return; } if (re.fall) { T.down = re.fall; T.busy = 0; if (B.on) yield* chase(T); } else { t.C.face.set('glare', 1, 3); settle(T); yield .3; if (T.side === 'f') yield* giveRoom(T); free(T); } } }
// 打到老賴身邊：他順手一棍掃倒
function* relay(T) { const L = mate(); if (!L || B.cur === L || T.down || dist(Pp(L), Pp(T)) > 2.5) return 0; hold(L); hold(T); T.ch = 1; const p = L.pw; H.word('接得好', add(Pp(T), [0, .9, 0]), 'big'); H.word(pick(['來得好！', '看棍！', '交給我！']), p.head(), 'say'); S.bond = Math.min(100, S.bond + 8); const mv = ST.POLE[pick(['low', 'sweep'])], dir = yawTo(Pp(L), Pp(T)); let al = ST.align(p, mv, mv.z === 'leg' ? T.pw.zone('leg') : T.pw.zone('chest'), dir, 0); if (!E.camLock) cut(duo(p, T.pw, dir), { k: 6 }); yield* approach(p, al.s, al.yaw0, { v: 4.6 }); al = ST.align(p, mv, mv.z === 'leg' ? T.pw.zone('leg') : T.pw.zone('chest'), dir, 0); p.play(mv.n, { ...warp(p, mv, al), t: mv.t0, k: .14, rate: 1.2 }); yield () => !p.m || p.m.n !== mv.n || p.m.t >= mv.tc; const n = Math.round(L.atk * 1.1 + RF() * 3); hurt(T, n, '接力'); snd.play('tock', .9, { rate: .75 }); snd.play('thump', .7); shake(.014, .2); chips(p.tip(mv.e), 5, [0, .5, 0]); T.ch = 0; const kill = T.hp <= 0; run((function* () { yield () => !p.m || p.m.n !== mv.n || p.m.t >= mv.tc + .7; settle(L); yield .2; free(L); })()); yield* react(T, 'leg', dir, 1, kill, { from: null }); return 1; }
function* faint(T) { T.down = 9; T.busy = 1; T.pw.look = null; T.pw.ghost = true; T.pw.C.face.set('doze', 1, 6); if (T.st.x) return; T.st.x = 1; T.pw.lookW = 0; if (T.side === 'f' && T.d?.exp && !B.o.tale) { const x = expOf(T.d); B.xp.push({ k: T.d.key, n: T.d.n, x }); H.word('經驗 +' + x, add(Pp(T), [0, .55, 0]), 'xp'); snd.play('cue', .35, { rate: 1.3 }); } }
export function* getUp(T) { const p = T.pw; if (T.hp <= 0) return; const kp = T.busy; yield () => !T.ch && (!p.m || p.idling || p.m.t >= Math.min(p.m.T, p.m.to) - .02); hold(T); const g = ST.GETUP[T.down] || ST.GETUP[1]; const c = [...Pp(T)]; followShot(sideOf(p, yawTo(c, Pp(near(T) || T))), { k: 14 },.48); if (T.st.bare > 0) pickUp(T); p.C.face.set('snarl', 1, 6); const b = p.rise(ST.RISE); p.play(b.n, { t: b.t, to: b.te, mir: b.mir, O: b.O, k: .34, rate: 1.6 }); yield (b.te - b.t) / 1.6 - .1; T.down = 0; settle(T); yield .25; if (!kp) { if (T.side === 'f') yield* giveRoom(T); free(T); } }
const sideOf = (p, y) => { const s = RF() < .5 ? 1 : -1, r = rgt(y); return () => { const c = p.pelvis(), g = groundH(c[0], c[2]), f = fwd(y); return { p: [c[0] + r[0] * 2.0 * s + f[0] * 1.6, g + .85, c[2] + r[2] * 2.0 * s + f[2] * 1.6], t: [c[0], lerp(g + .7, c[1] + .2, .6), c[2]], f: 48, foc: c }; }; };
// ================= 伙伴自己補上去 =================
const skillsN = () => Object.keys(SKILL).some(k => S.known.includes(k));
const mate = () => B.U.find(v => v.lai && v.hp > 0 && !v.busy && !v.down);
function* chase(T, st) { const L = mate(); if (!L || T.hp <= 0 || !T.down && !st || B.cur === L) return; const nr = dist(Pp(L), Pp(T)); if (nr > 5 || !(nr < 2.6 || chance(.22 + S.bond * .003))) return; if (nr < 2.6) { H.word('接得好', add(Pp(T), [0, .9, 0]), 'big'); S.bond = Math.min(100, S.bond + 6); } hold(L); T.busy = 1; T.ch = 1; const p = L.pw; yield .25; if (T.hp <= 0) { T.ch = 0; free(L); return; } H.word(pick(['補一下！', '我也來！', '別起來啊你！']), p.head(), 'say'); const mv = { ...LOW }, pt = Pp(T), dir = yawTo(Pp(L), pt), al = ST.align(p, mv, [pt[0], 0, pt[2]], dir, 0); if (!E.camLock) cut(duo(p, T.pw, dir), { k: 6 }); yield* approach(p, al.s, al.yaw0, { v: 4.4 }); yield wide(L, T); if (!lying(T)) { /* 他已經爬起來了：收棍，不補 */ T.ch = 0; if (!T.down) T.busy = 0; settle(L); free(L); return; } { const m2 = { ...mv, t0: Math.max(mv.t0, mv.tc - .8) }; p.play(mv.n, { ...warp(p, m2, al), t: m2.t0, k: .16, rate: 1.2 }); squat(p, mv); } yield () => !p.m || p.m.n !== mv.n || p.m.t >= mv.tc; if (reach(L, T, mv) > .25) { T.ch = 0; T.busy = 0; H.word('差一點！', p.head(), 'low'); yield .4; settle(L); free(L); return; } E.mark?.('扁擔 ' + mv.n, 1); const n = Math.round(L.atk * .8 + RF() * 3); hurt(T, n, '補刀'); snd.play('tock2', .8, { rate: .8 }); snd.play('thump', .7); shake(.012, .2); puff(pt[0], pt[2], 5, .18); T.pw.C.face.set('ouch', 1, 30); S.bond = Math.min(100, S.bond + 6); yield .45; T.ch = 0; if (T.hp <= 0) run(faint(T)); else T.busy = 0; settle(L); yield .3; free(L); }
// ================= 格擋：真人的格擋動作當身體，掌心落在對方的手腕、棍身、小腿上 =================
// n 動作、tc 掌到位的那一刻、N 掌心朝哪（前、上、右）、F 手指朝哪
const PB = { pup: { n: 'h_pup', tc: .50, te: 1.1, N: [.62, .74, .05], F: [.10, .42, -.90] }, pin: { n: 'h_pin', tc: .34, te: .95, N: [.72, .02, .42], F: [.22, .96, 0] }, pdn: { n: 'h_pdn', tc: .47, te: 1.1, N: [.42, -.88, .05], F: [.66, .10, -.62] } };
/** 碰得到的是哪裡：刀看手腕、扎過來的看刀面、棍看棍身、拳看前臂、腿看小腿 */
export const LD_ = (a, mv) => LD(a, mv); export const limb_ = (a, mv) => limb(a, mv); const limb = (a, mv) => { const w = a.w, mx = (x, y, k) => mix3(a.bone(x), a.bone(y), k); if (mv.foot) return [mx('foot' + mv.foot, 'shin' + mv.foot, .24), .050]; if (mv.el) return [a.bone('larm' + mv.el), .052]; if (mv.sh) return [a.bone('uarmL'), .08]; if (w && w.k === 'pole') return [a.tip((mv.e || 1) * .62), .020]; if (w && w.k === 'dao') return mv.thrust ? [a.tip(.40), .008] : [mx('handR', 'larmR', .20), .036]; const h = mv.hand || 'R'; return [mx('hand' + h, 'larm' + h, .26), .038]; };
const PBk = (a, mv, c, t) => { if (mv.z === 'belly' || mv.foot) return 'pdn'; const y = c[1] - t.bone('spine3')[1]; return y > .20 * t.s ? 'pup' : y < -.22 * t.s ? 'pdn' : 'pin'; };
// 刀要在劈到之前先托住手腕：早一點點接
// 掌拍腕、撥刀背、扁擔架刀，各自落在實際接觸的一側。
function interception(p,t,mv) {
  if(p.w?.k==='pole' && !mv.foot && !mv.sh){
    // 棍身是連續的，取掌根下最近的那一點。
    const a=p.tip(-1),line=sub(p.tip(1),a);
    return [mad(a,line,clamp(dot(sub(t.palmAt(),a),line)/dot(line,line),.09,.91)),.021];
  }
  return limb(p,mv);
}
function guardPoint(p, t, mv) {
  const [center, radius] = interception(p,t,mv);
  if (t.w?.k === 'pole' && t.w.p) {
    const edged = p.w?.p && !mv.foot && !mv.sh;
    const a = edged ? p.tip(p.w.k === 'pole' ? -1 : 0) : center;
    const b = edged ? p.tipE() : center;
    const [, c, d] = ss2(a, b, t.tip(-1), t.tipE());
    return mix3(c, d, .5);
  }
  return mad(center, norm(sub(t.palmAt('R'), center)), radius);
}
function guardSound(p, t, mv, volume) {
  const staff = (p.w?.k === 'pole' && !mv.foot && !mv.sh) || t.w?.k === 'pole';
  snd.play(staff ? 'tok1' : 'pak1', volume, { rate: .95 + RF() * .1 });
}
const LD = (a, mv) => a.w?.k === 'dao' && !mv.thrust && !mv.foot && !mv.sh ? (mv.n === 'f_backhand' ? .048 : mv.n === 'f_diag' ? .061 : mv.n==='f_chop' ? .052 : .057) : a.w?.k === 'pole' ? .03 : .01;
/** k＝哪一種格法；left＝還有幾秒打到；O＝對方那一招的原點 */
export function parry(T, a, mv0, left, O, k, ld = 0) { const mv = ld ? { ...mv0, tc: mv0.tc - ld } : mv0, t = T.pw, [c0, r0] = ST.peek(a, mv, O || (a.m?.slide ? { p: [a.O.p[0] + a.m.slide(mv.tc)[0] - (a.m.sx || 0), a.O.p[1], a.O.p[2] + a.m.slide(mv.tc)[1] - (a.m.sz || 0)], yaw: a.O.yaw } : a.O), q => [limb(q, mv)[0], [...q.pelvis()]]); k ||= PBk(a, mv, c0, t); const b = PB[k], y = yawTo(Pp(T), Pp({ pw: a })), f = fwd(y), r = rgt(y), h0 = t.bone('spine3'), hz = Math.hypot(c0[0] - h0[0], c0[2] - h0[2]), dy = c0[1] - h0[1], rc = .575 * t.s, st = clamp(Math.min(hz - Math.sqrt(Math.max(.03, rc * rc - dy * dy)), dist(Pp(T), r0) - .60), mv.foot ? -.21 : -.10, clamp(left * 1.34, .15, .37)), rt = clamp(.34 / Math.max(.12, left), .7, 1.9), t0 = Math.max(.02, b.tc - left * rt), v = norm([c0[0] - h0[0], 0, c0[2] - h0[2]]); t.lbT = 1;
  t.play(b.n, { yaw: y, t: t0, k: clamp(left * .72, .10, .19), to: b.te, rate: rt, slide: Math.abs(st) > .03 ? s => { const e = ss(t0, b.tc, s) * st; return [v[0] * e, v[2] * e]; } : undefined }); // 先佔住攔截點，最後幾格才貼腕。對手撤刀時不再一路追著刀跑。
  const attacker = a.m, defender = t.m;
  defender.bind={a,attack:attacker,mv,tc:mv.tc,stop:b.tc};
  t.C.face.set(t.k==='old'?'focus':'grit',.96,16);
  a.C.face.set('snarl',.88,12);
  let w = 0, off_ = 0, target = c0;
  t.pre = (pw, d) => { const m = pw.m; if (!attacker || m !== defender || a.m !== attacker || m.t > b.tc + .085) off_ = 1;
    w = clamp(w + (off_ ? -d / .135 : d / Math.max(.055, left * .82))); if (w <= .001 && off_) { pw.palm = null; pw.pre = null; return; } const [live, rd] = interception(a,pw,mv);
    if (!off_) target = mix3(c0, live, ss(-.025, 0, attacker.t - mv.tc));
    const c = target; let N = norm([f[0] * b.N[0] + r[0] * b.N[2], b.N[1], f[2] * b.N[0] + r[2] * b.N[2]]), F = norm([f[0] * b.F[0] + r[0] * b.F[2], b.F[1], f[2] * b.F[0] + r[2] * b.F[2]]), h = pw.bone('spine3'); let q = sub(c, mul(N, rd)); if(a.w?.k==='dao' && !mv.thrust && !mv.sh && !mv.foot && !mv.el && !t.w){
      const axis=norm(sub(a.bone('larmR'),a.bone('handR')));
      const guardN=k==='pin'?add(mul(r,.85),[0,-.52,0]):N;
      const transverse=sub(guardN,mul(axis,dot(axis,guardN)));
      if(len(transverse)>.25){
        const load=ss(-.16,-.048,attacker.t-mv.tc);
        N=norm(mix3(N,norm(transverse),load));
        q=mad(mix3(c,mix3(a.bone('handR'),a.bone('larmR'),.30),load),N,-.033);
      }
    }
    const dd = sub(q, h), l = len(dd); if (l > .72 * pw.s) q = add(h, mul(dd, .72 * pw.s / l)); pw.palm = { R: { w: ss(0, 1, w), c: q, n: N, f: F, e: [-r[0] * .8, -.6, -r[2] * .8] } }; }; return k; }
// ================= 套招：一招接一招，看清楚就擋、就閃，最後一掌收掉 =================
// 每一招可以怎麼接：pup 往上托、pin 往旁邊撥、pdn 往下按、duck 低頭、jump 跳、side 側身、back 仰身
const RS = { chop: ['pup', 'side'], diag: ['pup', 'side'], backhand: ['pin', 'duck'], spin: ['duck'], drag: ['back'], feint: ['side', 'pin'], low: ['jump'], kick: ['pdn', 'side'], bash: ['side'], stag: ['back', 'pup'], stab: ['pin', 'side'], rise: ['back', 'pin'], wrap: ['duck'], dslash1: ['pin', 'back'], dslash2: ['side'], dthrust: ['side'],
  p_smash: ['pup', 'side'], p_sweep: ['duck'], p_low: ['jump'], p_jab: ['side'], p_butt: ['back'], p_up: ['back', 'pin'], p_poke: ['pin', 'side'], x_hook: ['duck', 'pin'], x_cross: ['side'], x_cross2: ['side'], x_big: ['duck', 'pup'], x_kick: ['pdn', 'side'], x_bash: ['side'], x_lunge: ['pin', 'side'], x_round: ['duck', 'pup'], x_snap: ['back', 'side'], x_tr1: ['pup', 'pin'], x_tr2: ['pin'], x_tr3: ['pdn'], x_elbow: ['pin', 'side'], w_clap: ['duck'] };
const SDR = { p_poke: 1, dthrust: 1 }; const SQ = { t1: ['diag', 'stab', 'chop', 'kick'], t2: ['chop', 'wrap', 'kick', 'spin'], t3: ['backhand', 'stab', 'low', 'rise', 'diag', 'wrap', 'spin'], f2: ['dslash1', 'dthrust', 'kick', 'spin', 'dslash2'], f3: ['chop', 'wrap', 'diag', 'kick', 'spin'], g1: ['p_smash', 'p_sweep', 'p_low', 'p_jab', 'p_up', 'p_poke', 'p_butt'], g2: ['x_lunge', 'x_hook', 'x_snap', 'x_round', 'x_elbow', 'x_cross', 'TR'], g4: ['w_clap', 'x_bash', 'x_hook', 'x_snap'] };
const QK = { pup: ['tap', '托', '往上托'], pin: ['tap', '撥', '撥開'], pdn: ['tap', '按', '往下按'], duck: ['down', '低', '低頭'], jump: ['up', '跳', '跳起來'], side: ['left', '側', '側身'], back: ['down', '仰', '往後仰'] }, EV = { duck: 'h_dduck', jump: 'h_djump', back: 'h_dlean' };
/** 排一套：一高一低、一擋一閃，同樣的接法不連著來 */
function form(kind, n) { const L = SQ[kind], o = []; let lr = '', bag = []; while (o.length < n) { if (!bag.length) bag = [...L].sort(() => RF() - .5); const i = Math.max(0, bag.findIndex(x => x === 'TR' || RS[x].some(q => q !== lr))), x = bag.splice(i, 1)[0]; if (x === 'TR') { o.push(['x_tr1', 'pup'], ['x_tr2', 'pin'], ['x_tr3', 'pdn']); lr = 'pdn'; continue; } const R_ = RS[x].filter(q => q !== lr), r = pick(R_.length ? R_ : RS[x]); o.push([x, r]); lr = r; } return o; }
// 直的畫面放不下兩個人並排：斜斜地站，一前一後都看得到；兩個人離多遠，鏡頭就退多遠。[離側面幾度、多高]
function sparCam(p, t, dir, mv, rs, sd) {
  const evade = rs === 'side' || rs === 'jump' || rs === 'duck' || rs === 'back';
  const low = mv.low && mv.z === 'leg';
  const height = low ? .54 : mv.thrust ? 1.4 : rs === 'pup' ? .78 : rs === 'pdn' ? 1.32 : 1.1;
  // 掃腿與跳躍留出上下空間。刺刀拍側身，接掌時從斜後方看清手腕。
  return pairShot(p, t, dir, {
    height, aim: low ? .98 : rs === 'pdn' ? 1 : 1.14, fov: evade ? 57 : 53,
    angle: mv.thrust ? 32 : low ? 39 : evade ? 42 : 48, room: evade ? .35 : .30,
    side: sd || screenSide(p,t,dir), paired: true, mv
  });
}
// 主線各編一套。快刀從反手變低掃，醉刀先晃開重心、再扎刀、最後轉身。
const STORY_FORMS = {
  6: { kind: 't3', seq: [['backhand', 'pin'], ['low', 'jump'], ['diag', 'pup']] },
  8: { kind: 'f2', seq: [['dslash1', 'back'], ['dthrust', 'side'], ['kick', 'pdn'], ['spin', 'duck']] }
};
// h_djump 第 .42 秒雙膝收至最高。按鍵早晚不同，都在刀過小腿時收膝。
function jumpTiming(left) {
  const rate = clamp(.32 / Math.max(.05, left), .82, 1.7);
  return { t: clamp(.425 - left * rate, .045, .32), rate,
    warp: s => s > .53 ? 1.45 / rate : 1 };
}
function storyForm(u) {
  if (B.o.tale) {
    if (B.o.clashed || !u.pw.w || u.st.daze > 0 || u.st.bare > 0) return null;
    const lead=['t3','g1','f3'][B.o.gate];
    if (u.kind!==lead && foes().some(v=>v.kind===lead)) return null;
    B.o.clashed=true;
    if (u.kind==='g1') return [['p_jab','side'],['p_smash','pup']];
    if (u.kind==='f3') return [['chop','pup'],['spin','duck'],['diag','pin']];
    return u.kind==='t3'?[['backhand','pin'],['low','jump'],['wrap','back']]:[['stab','side'],['diag','pup']];
  }
  const spec = STORY_FORMS[S.st];
  if (!B.o.tut || !spec || spec.kind !== u.kind || u.st.didSpar || H.hinting()) return null;
  // 寨門第一刀保留原本的看圈教學。
  if (u.d.drunk && !u.st.shown) return null;
  return spec.seq;
}
// 同一側的插鏡。第一拍看刀與身體最近的位置，第二拍沿原動勢離開。
// 時間用實秒。新指令、失手和下一刀會接管鏡頭，不另排延時回呼。
function detailLens(p,t,dir,kind,sd,mv) {
  if(!B.o.tale || !p.on || !t.on)return;
  const f=fwd(dir), side=mul(rgt(dir),sd || screenSide(p,t,dir));
  const others=B.U.filter(v=>v.pw.on && v.pw!==p && v.pw!==t).map(v=>v.pw);
  const base=t.pelvis(), floor=groundH(base[0],base[2]);
  const low=kind==='sweep', look=kind==='look', catchHand=kind==='catch';
  const width=clamp(.48/(innerWidth/innerHeight),.92,1.32);
  const shot=u=>{
    const k=ss(0,look?.91:.62,u), head=t.zone('face');
    const steel=p.w?.k==='pole'?p.tip(mv?.e||1):p.tipE();
    let q,eye,focus,fov;
    if(look) {
      // 反掌指令前，看攻方發現空門。由眼神往胸口帶，不反打換邊。
      focus=p.zone('face');
      q=mix3(focus,p.zone('chest'),.26+.22*k);
      eye=mad(mad(q,side,(.94-.20*k)*width),f,.85*width);
      eye[1]-=.10+.14*k;
      fov=42;
    } else if(low) {
      const feet=mix3(t.bone('footL'),t.bone('footR'),.5);
      q=mix3(feet,steel,.18*(1-k));q[1]=floor+.48+.32*k;
      eye=mad(mad(q,side,(1.91+.54*k)*width),f,-.54+.52*k);
      eye[1]=floor+.135+.16*k;
      focus=feet; fov=49+5*k;
    } else if(catchHand) {
      focus=guardPoint(p,t,mv);
      q=mix3(focus,head,.24+.31*k);
      eye=mad(mad(q,side,1.38*width),f,-.51+.37*k);
      eye[1]-=.22; fov=45;
    } else {
      // 直刺順刀望去。肩和臉越過中線，刀尖繼續走原來的方向。
      const chest=t.zone('chest');
      focus=mix3(head,chest,.38);
      const handle=p.w?.k==='pole'?p.tip(-(mv.e||1)):p.bone('handR');
      const line=sub(steel,handle);
      const pass=mad(handle,line,clamp(dot(sub(focus,handle),line)/Math.max(.001,dot(line,line))));
      const reach=len(sub(pass,focus));
      q=mix3(focus,pass,Math.min(.38,.135/Math.max(.001,reach))*(1-.42*k));
      const room=width*(1.68+.64*k+.53*clamp(reach-.16,0,.65));
      eye=mad(mad(q,side,room),f,-.81+.32*k);
      eye[1]-=.14; fov=48+3*k;
    }
    return {p:eye,t:q,f:fov,foc:focus,foc2:look?t.head():steel,dof:.095,hand:.04};
  };
  const a=shot(0);
  if(clear(a.p,a.t) || bodies(a.p,a.t,others,.12) || occl(a.p,a.t,[look?t:p]))return;
  cut(shot,{k:0});
}

// 成功接招後才切鏡。先從橈側看接點，轉到攻方發覺刀走不下去的臉。
function* bindBeat(p,t,mv,dir,side,perfect,read){
  const f=fwd(dir), r=mul(rgt(dir),side), held=t.m, attack=p.m;
  const old=t.k==='old', low=!!mv.foot, source=guardPoint(p,t,mv);
  const others=B.U.filter(v=>v.pw.on&&v.pw!==t&&v.pw!==p).map(v=>v.pw);
  const distPalm=len(sub(source,t.palmAt()));
  const room=clamp(.48*innerHeight/innerWidth,1,1.32);
  const wide=distPalm>.108;
  const anchor=()=>mix3(guardPoint(p,t,mv),t.palmAt(),.5);
  const candidates=[-.54,.39,-.17,.74].map(a=>{
    const v=norm(mad(r,f,a));
    const eye=mad(source,v,1.10*room);
    const penalty=clear(eye,source)+bodies(eye,source,others,.13)+
      occl(eye,source,[p,t])*.12+Math.abs(dot(v,norm(sub(t.bone('larmR'),source))))*.4;
    return {v,penalty};
  }).sort((a,b)=>a.penalty-b.penalty);
  const wrist=mv.n==='f_backhand'&&held?.bind&&p.w?.k==='dao'&&!t.w;
  // 從手背斜上方看向腕骨，兩邊都要看見，前臂不能遮掉拇指。
  const axis=wrist ? norm(add(add(mul(rgt(dir),.51),mul(f,-.45)),[0,.77,0])) : candidates[0].v;
  if(held?.bind)held.t=clamp(held.t,held.bind.stop-.028,held.bind.stop+.024);
  const pp=p.rate,tt=t.rate;
  try{
    p.rate=t.rate=0; p.guardBeat=true;
    p.C.face.set(perfect?'shock':'strain',1,19);
    t.C.face.set(old?'focus':'grit',1,18);
    guardSound(p,t,mv,perfect?.86:.71); shake(.006,.095);buzz(19);
    E.mark?.('截腕 '+mv.n,1);
    cut(u=>{
      const k=ss(.04,.44,u), hand=anchor(), eyes=t.zone('face');
      const q=mix3(hand,eyes,low?.045:.092+.24*k);
      const eye=mad(q,axis,(wide?1.58:1.01+.32*k)*room);
      eye[1]+=(wrist?.02:low?.16:-.082)+k*.045;
      return {p:eye,t:q,f:42,foc:hand,foc2:eyes,dof:.072,raw:1};
    },{k:0,pair:[p,t]});
    const duration=read?.42:.27;
    for(let s=0;s<duration && B.on && p.m===attack && t.m===held;s+=E.rd){
      // 撞上停腕後手肘仍吃力，眼神從腕移到對手。
      const press=ss(0,.12,s)*(1-ss(.14,duration,s));
      if(held.bind)held.bind.load=press;
      yield {r:0};
    }
    if(read&&B.on&&p.m===attack&&t.m===held){
      const actor=perfect?p:t;
      E.mark?.(perfect?'刀手失色':'沉肩卸力',1);
      actor.C.face.set(perfect?'surprise':old?'focus':'strain',.94,14);
      cut(u=>{
        const q=actor.zone('face'),k=ss(0,.38,u);
        const eye=mad(mad(q,r,.59+.06*k),f,(perfect?1:-1)*(.99-.12*k));
        eye[1]-=.116;
        return {p:eye,t:mad(q,[0,1,0],-.039),f:37,foc:q,raw:1};
      },{k:0});
      yield {r:.318};
    }
  }finally{
    p.rate=pp;t.rate=tt;p.guardBeat=false;
    if(held?.bind)held.bind.load=0;
  }
}
function edgeShot(p,t,dir,sd){
  const side=mul(rgt(dir),sd),f=fwd(dir);
  cut(u=>{
    const head=t.zone('face'), k=ss(.02,.71,u);
    const point=mad(head,f,-.033);
    point[1]+=.066;
    const eye=mad(mad(point,side,1.08-.09*k),f,-.28+.21*k);
    eye[1]-=.096;
    return {p:eye,t:point,f:41,foc:head,foc2:p.tipE(),dof:.064,raw:1};
  },{k:0});
  slow(.235,72);
}

function* spar(u, T, sequence) {
  const p = u.pw, t = T.pw, n = u.boss || u.d.lv >= 3 ? 4 : 3, L = window.SEQ_ || sequence || form(u.kind, n); hold(u); hold(T); u.at = T; if (T.down) yield* getUp(T); hold(T); if (!t.idling) settle(T); t.look = p; p.look = t; t.lbT = 1; room(u, T); let dir = yawTo(Pp(u), Pp(T)), sd = 1, ok = 0; if (Math.abs(angD(t.bodyYaw(), dir + 180)) > 20) { t.rest(0, { yaw: dir + 180, k: .35, step: 'L' }); } H.foeAct(u, '連招'); if (!B.o.tale) H.word(pick(['看你接得住幾招！', '接招！', '別眨眼！']), p.head(), 'say'); p.C.face.set(u.d.drunk ? 'cackle' : 'snarl', 1, 20); foeCam(p, t, dir, T, ST.move(L[0][0])); E.mark?.('套招 ' + L.map(x => x[0]).join(' '), 1);
  for (let i = 0; i < L.length; i++) { const [id, rs] = L[i], mv0 = ST.move(id); if (u.hp <= 0 || T.hp <= 0) return; const cont = i && L[i - 1][0].slice(0, 4) === 'x_tr' && id.slice(0, 4) === 'x_tr', z = mv0.z === 'sholL' || mv0.z === 'ribL' ? 'chest' : mv0.z, ev = EV[rs] || rs === 'side', recover = i && L[i-1][1] === 'jump', lead = i ? Math.min(mv0.tc - mv0.t0, recover ? .94 : .77) : Math.min(mv0.tc - mv0.t0, 1.0), mv = { ...mv0, t0: mv0.tc - lead }; dir = yawTo(Pp(u), Pp(T)); let al = alignTo(p, mv, t, z, dir); if (!i) { yield* approach(p, al.s, al.yaw0, { v: 3.6, keep: .31 }); yield wide(u, T); dir = yawTo(Pp(u), Pp(T)); al = alignTo(p, mv, t, z, dir); } // 翻身落地時刀手跟進半步，距離在起刀前決定，揮出後不追人。
    const bridge=id==='wrap' && rs==='back';
    if(bridge) al=ST.align(p,mv,t.zone('chest'),dir,.181);
    if (recover && rs === 'pup' && mv.n === 'f_diag') {
      al = ST.align(p, mv, t.zone(z), dir, .104);
    }
    if (!cont) sd = sparCam(p, t, dir, mv, rs, i ? sd : screenSide(p,t,dir));
    const tempo=u.kind==='t3'?-.075:u.kind==='f3'?.13:u.kind==='g1'?.05:0;
    const TL = (recover ? .89 : i ? .71 : .83) + (B.o.tale ? tempo+.13*condition(u) : 0), rt = clamp(lead / TL, .62, 1.7); if (cont) { p.m.to = 9; p.m.rate = rt; } else p.play(mv.n, { ...warp(p, mv, al, .14), t: mv.t0, k: recover ? .43 : i ? .29 : .30, rate: rt }); if (B.o.tale && u.kind==='f3') p.m.loadStep={tc:mv.tc,start:mv.t0,heavy:true,tired:condition(u)};
    if(bridge)p.m.edgeDrop={tc:mv.tc,depth:.116};
    if (!i) moveTitle(mv, p); trail(u, T, mv, z); snd.play('fw' + pick([1, 2]), .6, { at: Math.max(0, TL - .30) }); E.mark?.('套招出手 ' + mv.n, 10);
    // 還有一點點就打到：時間慢下來，等你接
    const ld = ev ? 0 : LD(p, mv), tc = mv.tc - ld, left = () => p.m && p.m.n === mv.n ? (tc - p.m.t) / rt : 0, need = rs === 'jump' ? .34 : ev ? .30 : .26; yield () => !p.m || p.m.n !== mv.n || left() <= need; if (!p.m || p.m.n !== mv.n) return; const Q = QK[rs]; let kd = Q[0], dn = null; if (rs === 'side') { const c = E.cam, e = c.matrixWorld.elements, rr = rgt(dir + 180), s_ = (rr[0] * e[0] + rr[2] * e[2]) > 0 ? 1 : -1, go = window.SIDE_ || SDR[id] || -1; dn = go > 0 ? 'h_dleft' : 'h_dright'; kd = go * s_ > 0 ? 'right' : 'left'; }
    // 同一鏡位移焦，保留玩家看到的左右方向與刀路。
    B.detail = {p,t,low:mv.low};
    let hit;
    try {
      hit = yield* QT.ask(kd, { w: Q[1], t: Q[2], T: lerp(1.5, 1.15, i / 3) + eye() * .03, slow: .045, sk: 40 });
    } finally { B.detail=null; }
    if (B.end) return;
    if (!hit) { yield () => !p.m || p.m.n !== mv.n || p.m.t >= mv.tc; if (!p.m || p.m.n !== mv.n) return; if (reach(u,T,mv)>hitMargin(p,mv)) { yield* miss(T,p,mv,dir); return; } yield* sparHit(u, T, mv, z, dir); return; }
    const a = Math.max(.10, left()); if (!ev && p.m?.n === mv.n) p.m.to = tc; if (ev) { u.nt=1;
      slip(t,dn || EV[rs],dir,a);
      if(B.o.tale && (rs==='jump'||rs==='side')){
        const defending=t.m, striking=p.m;
        yield ()=>p.m!==striking || t.m!==defending || left()<=.19;
        if(p.m===striking && t.m===defending)detailLens(p,t,dir,rs==='jump'?'sweep':'slip',sd,mv);
      }
      if(bridge){
        const m=t.m, attack=p.m;
        m.bridge=true; m.evade.plant=.81;
        yield ()=>t.m!==m || p.m!==attack || left()<=.063;
        if(t.m===m && p.m===attack) edgeShot(p,t,dir,sd);
      }
    } else { u.nt = 1; parry(T, p, mv, a, null, rs, ld); }
    yield () => !p.m || p.m.n !== mv.n || p.m.t >= tc; const c = ev ? limb(p, mv)[0] : guardPoint(p, t, mv); ok++; B.sc.def++; posture(u, 10); S.bond = Math.min(100, S.bond + 2);
    if (ev) { yield* passBlade(t,p,c,dir,true); }
    else {
      yield* bindBeat(p,t,mv,dir,sd,true,i===0||i===L.length-1);
      if(p.m?.n===mv.n && !L[i+1]?.[0].startsWith('x_tr')){
        p.m.rate=-.26;
        yield .105;
        if(p.m?.n===mv.n)p.m.rate=0;
      }
    }
  }
  // 一套接完：他收不住，胸口整個空出來
  if (ok < L.length || done()) return; t.pre = null; t.palm = null; u.st.open = 1; if (S.qi < S.qiM) S.qi++; H.bars(B.U); S.bond = Math.min(100, S.bond + 10); p.C.face.set('shock', 1, 12); H.word('全接下來了', t.head(), 'big'); p.play('r_flinch', { yaw: dir, t: .06, to: 1.1, k: .10, rate: .8 }); slow(.35, 40);
  detailLens(p,t,dir,'look',sd);
  const hitR = yield* QT.ask('tap', { w: '掌', t: '還他一掌', T: 1.5, slow: .12, out: 1 }); slow(1, 20); if (!hitR) { settle(T); yield .3; return; } const id=returnPalm(T,u); yield* palm(T, u, id==='sink'?'belly':'chest', 1.5, { id, v: 5, keep: 1, free: 1, counter: 1 }); settle(T); yield .25; return 'counter'; }
/** 套招沒接到：老老實實挨這一下 */
function* sparHit(u, T, mv, z, dir) { const t = T.pw; t.pre = null; t.palm = null; const n = Math.max(3, Math.round((u.atk * 1.15 * mv.dmg - T.def) * tide())); hurt(T, n, ''); wound(n); snd.play(u.pw.w?.k === 'dao' && !mv.foot && !mv.sh ? 'flesh' : u.pw.w ? 'tock' : 'pak1', .9); shake(.02, .28); buzz(40); H.flash(); yield* takeCut(u,T,mv,z,dir); if (T.hp <= 0 && !B.gone && !B.o.noGasp) { yield* gasp(T, u, dir); return; } if (T.hp <= 0) { t.lbT = 0; yield* react(T, 'chest', dir, 3, true); return; } if (mv.low) { t.lbT = 0; yield* react(T, 'leg', dir, 1, false); } else if (mv.dmg >= 1.1) { t.lbT = 0; yield* react(T, z, dir, 2, false, { re: 'back' }); } else { t.play(z === 'belly' ? 'h_hurt2' : 'h_hurt1', { yaw: dir + 180, t: .02, to: 1.52, k: .06, rate: 1.2, end: () => { t.lbT = 1; settle(T); } }); yield .7; } }
// ================= 挑釁：輪到你想的時候，旁邊的人不會乾站著 =================
export function provoke(u, say) { const p = u.pw, n = u.d?.tc; if (!n || !CL.CL[n]) return 0; p.play(n, { yaw: p.bodyYaw(), t: 0, k: .28, end: () => settle(u) }); if (say) H.word(say, p.head(), 'say'); p.C.face.set(u.d.drunk ? 'cackle' : pick(['sneer', 'smirk', 'smug']), 1, 3); u.tcT = G.t; return CL.dur(n); }
// ================= 對手出手 =================
const NAMES = { chop: '劈', low: '掃腿' };
export function* foeTurn(u) {
  const p = u.pw; hold(u);
  const sequence = storyForm(u);
  let T = B.taunt > 0 ? ours().find(v => v.lai) : null; if (B.taunt > 0) B.taunt--; T ||= (sequence || chance(.66)) ? ours().find(v => v.hero) : pick(ours()); T ||= ours()[0]; if (!T) { free(u); return; } if (B.o.aim) T = B.o.aim(u, T) || T; if (u.st.bare > 0 && --u.st.bare === 0 && !u.down) { pickUp(u); H.word('取刀', p.head(), 'low'); p.play('r_up3', { k: .3, t: 1.2, rate: 2, to: 2.4 }); yield .6; settle(u); yield .3; free(u); return; }
  hold(T); const bare = !p.w && u.d.w, L = bare ? ['kick', 'bash'] : u.book; let id = B.o.book?.(u) || zz(L, 'b' + u.id), n = u.boss && chance(.4) && u.hp < u.hpM * .7 ? 2 : u.d.combo ? u.d.combo[0] + (chance(.5) ? u.d.combo[1] - u.d.combo[0] : 0) : 1; if (u.gb > 0) u.gb--; if (u.g && !u.d.iron && (!u.g.k || chance(.35))) setG(u, pick(u.d.gd || GA)); if (ST.THROW[id]) { yield* throwAt(u, T, id); if (!B.o.easy && chance(u.d.twice || 0) && u.hp > 0 && !u.down && T.hp > 0 && !T.down && !done()) yield* throwAt(u, T, 's_flick', true); if (u.hp > 0 && !u.down) settle(u); yield .3; free(u); if (T.hp > 0 && !T.down) free(T); return; }
  if (T.hero && !T.down && SQ[u.kind] && !!p.w === !!u.d.w && !B.o.easy && !B.o.flat &&
      !B.o.book && !B.o.aim && !(u.st.daze > 0) && (!B.o.tut || sequence)) {
    u.sq = (u.sq || 0) + 1;
    if (window.SPAR ?? (sequence || chance(u.sq >= 2 ? .62 : u.boss ? .30 : .22))) {
      u.sq = -1; u.st.didSpar = true;
      document.body.classList.add('spar');
      let r;
      try { r = yield* spar(u, T, sequence); }
      finally { document.body.classList.remove('spar'); QT.off(); slow(1, 20); }
      if (u.hp > 0 && !u.down) settle(u);
      yield .3; free(u);
      if (T.hp > 0 && !T.down) { if (r !== 'counter') T.pw.pre = T.pw.palm = null; free(T); }
      return;
    }
  }
  u.st.shown = true;
  for (let i = 0; i < n; i++) { if (u.hp <= 0 || T.hp <= 0) break; if (i) id = id === 'x_cross' ? 'x_cross2' : zz(L, 'b' + u.id); const r = yield* slash(u, T, id, i); if (r === 'counter' || done()) break; }
  // 夾擊：旁邊那個看準了跟著上，擋完一個還有一個
  if (!B.o.easy && !B.pin && u.hp > 0 && T.hp > 0 && !T.down && !done() && !u.down) { const v = foes().find(v => v !== u && !v.busy && !v.down && !v.d.far && !v.boss && !v.st.dizzy && !(v.st.bare > 0) && !v.st.open); if (v && chance(u.boss ? .5 : .42)) { B.pin = 2; hold(v); if (!u.down) settle(u); H.word(pick(['一起上！', '我來！', '別讓他喘！']), v.pw.head(), 'say'); yield* slash(v, T, zz(v.book.filter(k => !ST.THROW[k]), 'b' + v.id), 1); v.av += 1000 / v.spd * .55; if (v.hp > 0 && !v.down) { settle(v); free(v); } } } else if (B.pin) B.pin--;
  if (u.hp > 0 && !u.down) { settle(u); } yield .35; free(u); if (T.hp > 0 && !T.down) free(T); }
function* slash(u, T, id, nth) {
  u.at = T;
  const p = u.pw, t = T.pw, mv = ST.move(id), z = mv.z === 'sholL' || mv.z === 'ribL' ? 'chest' : mv.z; if (T.down) yield* getUp(T); if (!t.idling) settle(T); const face = yawTo(Pp(T), Pp(u)); if (Math.abs(angD(t.bodyYaw(), face)) > 20) t.rest(0, { yaw: face, k: .4, step: 'L' }); t.look = p; p.look = t; if (T.hero) t.lbT = 1; p.C.face.set(u.d.drunk ? 'cackle' : 'snarl', 1, 8);
  const dir0 = yawTo(Pp(u), Pp(T)), dir = dir0 + (RF() - .5) * 14; let al = alignTo(p, mv, t, z, dir); const d0 = dist(Pp(u), al.s); room(u, T); foeCam(p, t, dir0, T, mv); H.foeAct(u, mv.nm); if (nth === 0 && chance(.4)) snd.play('steel', .15, { rate: 1.2 }); if (dist(al.s, Pp(T)) - dist(Pp(u), Pp(T)) > .38 && !solidAt(al.s[0], al.s[2], .3)) yield* hop(p, al.s, Pp(T)); yield* approach(p, al.s, al.yaw0, { v: u.d.drunk ? 2.6 : d0 > 3 ? lerp(3.2, 4.6, RF()) : 2.4, keep: .31 }); yield wide(u, T); al = alignTo(p, mv, t, z, dir);
  const tired=condition(u), heavy=u.kind==='f3'||u.kind==='t2';
  const pace=tired>.45?1+.21*tired:heavy?1.12:u.kind==='t3'?.91:1;
  if(tired>.45) p.C.face.set('grit',1,3);
  const lead = Math.max(nth ? .30 : .36, mv.tc - mv.t0), TL0 = lerp(.95, 1.35, RF()) * (B.o.slow || 1), rt = mv.hw && !nth ? .96 * (u.st.daze > 0 ? .8 : 1) : clamp(lead / (B.rp ? lerp(.72, .92, RF()) : nth ? lerp(.52, .72, RF()) : lerp(.95, 1.35, RF()) * (B.o.slow || 1)), nth ? .5 : .42, 1.9) / pace * (T.st.daze_ ? .9 : 1) * (u.st.daze > 0 ? .72 : 1); if (u.st.daze > 0) u.st.daze--; const TL = lead / rt; if (mv.yk) p.x = { ...p.x, yk: mv.yk };
  // 節奏：有的人舉起來會故意頓一下，等你先動；有的收在後面、最後忽然快起來
  const hw = mv.hw && !nth ? clamp(.10 / (.10 + Math.max(.12, TL0 - lead / rt) * rt), .06, 1) : 0, lt = hw ? 1 : !B.o.easy && lead > .5 && chance(nth ? (u.d.rh || 0) * .4 : u.d.rh || 0) ? 1 : 0, rh = lt ? pick([.24, .32, .42]) : 1, wf = s => { if (hw) return Math.abs(s - mv.hw) < .05 ? hw : 1; if (!lt) return 1; const x = (s - mv.t0) / lead; return x > .56 && x < .70 ? rh : x >= .70 ? 1.5 : 1; }, rem = s => { if (!lt) return (mv.tc - s) / rt; let a = 0; const n = 24, h = (mv.tc - s) / n; for (let i = 0; i < n; i++) a += h / wf(s + h * (i + .5)); return a / rt; };
  if (!nth) moveTitle(mv, p);
  p.play(mv.n, { ...warp(p, mv, al, .12), t: mv.t0, k: nth ? .24 : .27, rate: rt, warp: lt ? wf : undefined });
  if(mv.n==='f_wrap' && T.hero)p.m.edgeDrop={tc:mv.tc,depth:.078};
  if (heavy || tired) p.m.loadStep={tc:mv.tc,start:mv.t0,heavy,tired};
  ST.aimKick(p,mv,al,t.zone(z));
  trail(u, T, mv, z); const at = () => rem(p.m.t); snd.play('fw' + pick([1, 2]), .5, { at: Math.max(0, TL - .35) }); B.tel = { T, low: mv.low, t: at, v: lt ? () => (mv.tc - p.m.t) / rt : null, TL: Math.min(TL, 1.1), k: mv.low ? 'low' : 'mid' }; B.inp = null; H.defend(1, mv.low); E.mark?.('出刀 ' + mv.n, 16); let contact = mv.tc, press = null, pt = 0, used = 0; if (B.o.tut) run(B.o.tut('foe', B, mv, at) || (function* () { })());
  if (T.st.sway) { T.st.sway = 0; run((function* () { yield () => at() < .12 || !B.tel; if (B.tel && !press) { B.inp = 'd'; used = 0; } })()); }
  // 等他打到：期間看玩家什麼時候按
  const speed=p.rate;
  try { while (p.m && p.m.n === mv.n && p.m.t < contact) { if (E.auto) E.autoDef?.(B, mv, at()); if (used > 0 || mv.low && B.inp === 'g') B.inp = null; if (B.inp && !press) { const a = at(), k = B.inp; B.inp = null; if (k === 'g') { if (a < .34 + (T.hero ? eye() * .008 : 0)) { press = 'g'; pt = a; if (T.hero) {
          u.nt = 1;
          const ld = Math.min(LD(p, mv), Math.max(0, mv.tc - p.m.t - .075 * rt));
          contact -= ld; if (p.w?.k === 'dao' && !mv.foot && !mv.sh) p.m.to = contact;
          parry(T, p, mv, Math.max(.025, a - ld / rt), null, null, ld);
        } if (T.lai) t.play(chance(.5) ? 'l_blockh' : 'l_blockm', { t: .38, k: .1, to: 1.6, rate: 1.2 }); } else { used = .42; snd.play('cloth', .3); H.word('早了', t.head(), 'low'); } } else if (k === 'd') { if (a>.02 && a < .46 + (T.hero ? agi() : 0)) {
          press='d'; pt=a; u.nt=1;
          // 晚閃留足移重時間，刀仍走完整條原軌跡。
          const lead=Math.max(.235,a);
          if(T.hero) p.rate=speed*a/lead;
          dodge(T,mv,dir,lead,B.tel.side); } else { used = .42; H.word('早了', t.head(), 'low'); } } } if (used > 0) used -= E.d; yield; } } finally { p.rate=speed; }
  const ms = !press ? reach(u, T, mv) : 0; B.tel = null; H.defend(0); E.mark?.('刀到 ' + mv.n + ' ' + (press || '沒按'), 1); if (!p.m || p.m.n !== mv.n) return; const perf = (press === 'g' && !mv.low && pt < .135 + (T.hero ? eye() * .004 : 0)) || (press === 'd' && pt < .22 + (T.hero ? agi() * .5 : 0) && pt > .02); if (perf) { B.sc.def++; if (T.hero && S.qi < S.qiM) { S.qi++; H.bars(B.U); } } const c = press === 'g' ? guardPoint(p, t, mv) : null; if (mv.yk) run((function* () { yield () => !p.m || p.m.n !== mv.n || p.m.t > mv.tc + .3; p.x = { ...p.x, yk: 1 }; })());
  if (press==='d') {
    if (perf) { S.bond=Math.min(100,S.bond+8); u.st.open=1; }
    if (T.hero) {
      if(t.m?.bridge)edgeShot(p,t,dir,screenSide(p,t,dir));
      yield* passBlade(t,p,limb(p,mv)[0],dir,perf);
      if(perf && (yield* counter(T,u,dir))) return 'counter';
    } else snd.play('whoosh',.5);
    yield () => !p.m || p.m.n !== mv.n || p.m.t >= Math.min(mv.te,mv.tc+.85);
    return;
  }
  if (press === 'g' && !mv.low) {
    if(T.hero)yield* bindBeat(p,t,mv,dir,screenSide(p,t,dir),perf,true);
    else guardSound(p,t,mv,perf?.9:.5);
    if (perf) { ring(0, c, .014, .9, .4, 1.1); ink(.05, c, 1); buzz(30); H.word(T.lai ? '好！' : '拍開', c, 'big'); posture(u, 34); S.bond = Math.min(100, S.bond + 10); u.st.open = 1; p.play('r_flinch', { yaw: dir, t: .06, to: 1.1, k: .08 }); p.C.face.set('shock', 1, 20); slow(.4, 40); if (T.hero) { const r = yield* counter(T, u, dir); t.pre = null; t.palm = null; if (r) return 'counter'; } else yield { r: .25 }; slow(1, 6); t.pre = null; t.palm = null; settle(T); yield .5; return; }
    const n = Math.max(1, Math.round((u.atk * mv.dmg - T.def) * .42 * tide())); hurt(T, n, '擋'); t.pre = null; t.palm = null;
    if (T.hero) {
      t.play('r_flinch', { yaw: dir + 180, t: .06, to: .9, k: .08, end: () => settle(T) });
      if (p.w?.k === 'dao' && !mv.foot && !mv.sh) {
        p.m.rate = -.32; yield .105;
        p.play('r_flinch', { yaw: dir, t: .08, to: .54, k: .14, rate: 1.25 });
        yield .32; return;
      }
    } yield () => !p.m || p.m.n !== mv.n || p.m.t >= Math.min(mv.te, mv.tc + .85); return; }
  if (ms > hitMargin(p,mv)) { yield* miss(T,p,mv,dir); yield () => !p.m || p.m.n !== mv.n || p.m.t >= Math.min(mv.te, mv.tc + .85); return; }
  // 沒擋到
  t.pre = null; t.palm = null; const n = Math.max(3, Math.round((u.atk * 1.25 * mv.dmg - T.def) * (.92 + RF() * .16) * (T.guard ? .7 : 1) * tide())); hurt(T, n, ''); if (T.hero) wound(n); if(mv.foot)snd.play('kick',.94);
  else if(!p.w || mv.sh)snd.contact(z,mv.only?3:2);
  else {
    snd.play(p.w.k==='dao'?'flesh':'tock',.83);
    snd.play('weight',mv.only?.81:.52,{at:.021,wet:.18});
    snd.play('cloth',.34,{at:.042});
  }
  shake(.02, .28); buzz(40); if (T.hero) H.flash(); yield* takeCut(u,T,mv,z,dir); if (T.hp <= 0 && T.hero && !B.gone && !B.o.noGasp) { yield* gasp(T, u, dir); yield () => !p.m || p.m.n !== mv.n || p.m.t >= Math.min(mv.te, mv.tc + .85); return; } const dead = T.hp <= 0, hv = n > T.hpM * .2 || mv.sh || mv.only; if (dead) { t.lbT = 0; yield* react(T, 'chest', dir, 3, true); } else if (mv.low) { t.lbT = 0; yield* react(T, 'leg', dir, 1, false); } else if (hv) { t.lbT = 0; yield* react(T, z, dir, 2, false, { re: mv.sh || mv.only ? 'fly' : 'back' }); } else { t.play(z === 'belly' || z === 'leg' || z.startsWith('rib') && chance(.5) ? 'h_hurt2' : 'h_hurt1', { yaw: dir + 180, t: .02, to: 1.52, k: .06, rate: 1.2, end: () => { if (T.hero) t.lbT = 1; settle(T); } }); } yield () => !p.m || p.m.n !== mv.n || p.m.t >= Math.min(mv.te, mv.tc + .85); yield .2; }
// 掌心拍在刀面上，把刀帶開
export function guardPose(T, a, mv) { const t = T.pw; let k = 0; t.pre = (pw, d) => { k = Math.min(1, k + d / .085); const c = a.w && a.w.k === 'pole' ? a.tip((mv.e || 1) * .78) : a.w && !mv.foot && !mv.sh ? a.tip(.55) : add(pw.zone('chest'), mul(fwd(pw.bodyYaw()), .30)); const h = pw.bone('spine3'), dd = sub(c, h), l = len(dd), q = l > .62 ? add(h, mul(dd, .62 / l)) : c, f = fwd(pw.bodyYaw()), r = rgt(pw.bodyYaw()); pw.palm = { R: { w: ss(0, 1, k), c: q, n: norm([f[0] * .7 + r[0] * .5, .1, f[2] * .7 + r[2] * .5]), f: norm([f[0] * .2, 1, f[2] * .2]), e: [-r[0] * .8, -.6, -r[2] * .8] } }; }; }
const DODGE = { chop: ['h_dleft', 'h_dright'], diag: ['h_dback', 'h_dleft'], backhand: ['h_dduck', 'h_dlean'], spin: ['h_dduck', 'h_dback', 'h_dlean'], drag: ['h_dback', 'h_dright'], feint: ['h_dleft', 'h_dright'], stag: ['h_dback', 'h_dlean'], low: ['h_djump'], kick: ['h_dback', 'h_dright'], bash: ['h_dleft', 'h_droll'], dslash1: ['h_dback', 'h_dlean'], dslash2: ['h_dleft', 'h_dright'], dthrust: ['h_dright', 'h_dleft'], dfall: ['h_djump'] }, DT = { h_dleft: [.05, 1.3], h_dright: [.05, 1.3], h_dback: [.05, 1.25], h_dduck: [.05, 1.3], h_dlean: [.06, 1.35], h_droll: [.42, 2.2], h_djump: [.05, 1.28] };
// 命中和掠過共用同一把刀的時間線。命中先斷勢，再交回原受擊動作。
function releaseLoad(t,duration,relax) {
  const load=t.fxA;
  if(!load) return;
  run((function*(){
    let last=load;
    for(let a=0;a<duration && t.fxA===last;a+=E.d) {
      const k=1-ss(0,duration,a);
      const next={};
      for(const key in load) next[key]=load[key].map(v=>v*k);
      t.fxA=last=next;
      relax?.(k);
      yield;
    }
    if(t.fxA===last) t.fxA=null;
    if(!t.fxA) relax?.(0);
  })());
}
function* takeCut(u,T,mv,z,dir) {
  const p=u.pw,t=T.pw, high=z==='face'||z==='chin', low=mv.low||z==='belly'||z==='leg';
  const contact={};
  reach(u,T,mv,contact);
  const at=contact.point || t.zone(z);
  const sign=dot(sub(at,t.pelvis()),rgt(dir))>0?1:-1;
  const oldRate=p.rate,oldT=t.rate;
  t.lbT=0;
  t.C.face.set('braceHit',1,64);
  if(T.hero) impactShot(p,t,dir,z,mv.only||mv.dmg>=1.1?3:2,at);
  p.rate=t.rate=0;
  try {
    for(let a=0;a<(mv.only||mv.dmg>=1.1?.13:.098);a+=E.rd) {
      const shoulder=ss(0,.055,a+E.rd),neck=ss(.018,.095,a+E.rd),hip=ss(.045,.115,a+E.rd);
      t.fxA={sp:mul([sign*13,low?19:high?-8:7,sign*9],shoulder),
        cl:(sign>0?[2,3,9,-8]:[9,-8,2,3]).map(v=>v*shoulder),
        hd:mul([sign*8,high?-11:10,-sign*5],neck),rp:[0,-.048*hip,-.035*hip]};
      yield {r:0};
    }
  } finally {
    p.rate=oldRate; t.rate=oldT;
    // 避免受擊片段首幀抹去上一幀的收肩與屈膝。
    releaseLoad(t,.14);
  }
  t.C.face.set(low?'gasp':'expel',1,16);
  // 挨刀後先在傷處收緊，再張眼重拾對手。只跟隨這一次受擊片段。
  const owner=B.o;
  run((function*(){
    yield;
    const m=t.m;
    if(B.o!==owner || !m || !/^h_hurt/.test(m.n)) return;
    const start=m.t;
    while(B.on && B.o===owner && t.m===m && m.t-start<.72) {
      const k=1-ss(.20,.70,m.t-start);
      m.cutHurt={side:sign,low,k};
      yield;
    }
    delete m.cutHurt;
    if(B.o===owner && t.m===m && T.hp>0) t.C.face.set(t.k==='old'?'focus':'grit',1,6);
  })());
}

function slip(t,n,dir,left,end) {
  const jump=n==='h_djump', side=n==='h_dleft'||n==='h_dright', roll=n==='h_droll';
  const [start,to]=DT[n], peak=n==='h_dduck'?.36:side?.35:.37;
  const rate=clamp((peak-start)/left,.68,1.65);
  t.lbT=roll?0:1; t.pre=null; t.palm=null;
  // 左右都讓開中線並向後卸半步，避免另一條向前跨進刀口的動作。
  t.play(n==='h_dright'?'h_dleft':n,{yaw:dir+180,mir:n==='h_dright',k:.10,to,end,
    ...(jump?jumpTiming(left):roll?{t:start,rate:1.45}:
      {t:start,rate,warp:s=>s>peak+.075?1.24/rate:1})});
  t.m.evade={jump,side,plant:jump?.77:roll?1.5:side?.53:.49};
  t.C.face.set(t.k==='old'?'focus':'grit',1,14);
  snd.play('cloth2',.58);
}

function* passBlade(t,p,c,dir,close) {
  const m=t.m;
  snd.play('whoosh2',.72,{rate:close?.91:1.12});
  gust({p:[...c],d:fwd(dir),v:6,r:.5,w:.3,life:.25,rad:.8});
  if(!m?.evade) return;
  p.C.face.set('surprise',.83,10);
  if(m.bridge) {
    E.mark?.('刀過眉',1);
    slow(.092,73); yield {r:.44};
    slow(.68,36);
    pairShot(p,t,dir,{height:.73,aim:.99,fov:51,angle:23,room:.41,side:B.sd,paired:true,mv:ST.move('wrap')});
  } else if(close) { slow(.48,36); yield {r:.16}; slow(1,12); }
  yield () => t.m!==m || m.t>=m.evade.plant;
  if(m.bridge) slow(1,14);
  if(t.m!==m) return;
  if(m.evade.side||m.evade.jump) {
    const q=t.pelvis();
    puff(q[0],q[2],4,.12); snd.play('cloth',.32);
  }
  t.look=p;
}

function* miss(T,p,mv,dir) {
  if(T.hero && T.pw.k==='old') {
    // 刀本已短一截，收頷讓肩，不能再做一次大幅閃步。
    slip(T.pw,'h_dlean',dir,.22,()=>settle(T));
    yield* passBlade(T.pw,p,limb(p,mv)[0],dir,false);
  } else snd.play('whoosh',.5);
}

export function dodge(T, mv, dir, left = .26, swipe=0) { const t = T.pw; if (T.lai) { t.play('l_dodge', { yaw: dir + 180, t: .22, k: .07, to: 1.9, rate: 1.5, end: () => settle(T) }); H.word(pick(['媽呀！', '哎喲喂！', '差點！']), t.head(), 'say'); return; }
  const choices=DODGE[Object.keys(ST.SABER).find(k=>ST.SABER[k]===mv)]||mv.dg||['h_dback'];
  const e=E.cam.matrixWorld.elements, r=rgt(dir+180);
  const leftward=(r[0]*e[0]+r[2]*e[2])*swipe>0;
  const n=mv.low?'h_djump':!swipe&&mv.n==='f_wrap'?'h_dlean':swipe?(leftward?'h_dleft':'h_dright'):
    t.k==='old'?(choices.includes('h_dduck')?'h_dduck':choices.includes('h_dlean')?'h_dlean':
      choices.includes('h_dleft')?'h_dleft':'h_dback'):zz(choices,'dg');
  slip(t,n,dir,left,()=>{t.x={...t.x,yk:1};t.lbT=1;settle(T);});
  if(n==='h_dlean'&&mv.n==='f_wrap'){t.m.bridge=true;t.m.evade.plant=.81;}
}
// 拍開／閃開的那一瞬間按掌：順勢還一掌，不用等輪到
function returnPalm(T,u) {
  const moves=['inch','push','sink'].filter(k=>S.known.includes(k));
  if(T.pw.k==='old') {
    const gap=dist(Pp(T),Pp(u));
    if(gap>1.65 && S.known.includes('step')) return 'step';
    if(gap<1.12 && moves.includes('inch')) return 'inch';
  }
  return moves.length ? zz(moves,'ct') : 'step';
}
function* counter(T, u, dir) { const p = T.pw; H.counter(1); B.inp = null; let ok = 0; for (let a = 0; a < .62; a += E.rd) { if (B.inp === 'c' || E.auto && E.autoCounter && a > .12) { ok = 1; break; } yield { r: 0 }; } H.counter(0); if (!ok || u.hp <= 0) return false; p.pre = null; p.palm = null; H.word('還手', p.head(), 'big'); slow(1, 20); const id=returnPalm(T,u); yield* palm(T, u, id === 'sink' ? 'belly' : 'chest', 1.35, { id, v: 5, keep: 1, free: 1, counter: 1 }); settle(T); yield .3; return true; }
// ================= 老賴的回合 =================
function* laiTurn(u) {
  const p = u.pw; hold(u); if (!p.idling && p.m) settle(u); B.sel = B.sel && B.sel.hp > 0 ? B.sel : near(u); B.act = null; faceT(u, B.sel); B.home = [...Pp(u)]; H.cmd(u, B); B.snap = 1; cut(cmdCam, { k: 7, see: p }); if (B.o.tut) yield* B.o.tut('lai', B); let a; while (true) { B.pk = 1; if (E.auto) E.auto(B, u); a = B.act; B.act = null; if (a) { if (a.k === 'sel') { B.sel = a.u; H.cmd(u, B); } else break; } if (B.hold && !B.chg) B.chg = run((function* () { const m = ST.POLE.smash; yield* charge(p, { n: m.n, t: m.t0, to: lerp(m.t0, m.tc, .52), yaw: yawTo(Pp(u), Pp(B.sel)), w: 1 }); B.chg = null; })()); yield; } B.pk = 0; H.cmd(null); const T = B.sel;
  if (a.k === 'item') yield* useItem(u, a.i); else if (a.k === 'rest') { hold(u); H.word('有種來打我啊！', p.head(), 'say'); p.play('l_scratch', { k: .3, rate: 1.3, to: 2.2 }); const c = [...Pp(u)]; cut(() => { const f = fwd(p.O.yaw + 18); return { p: [c[0] + f[0] * 2.1, groundH(c[0], c[2]) + 1.25, c[2] + f[2] * 2.1], t: [c[0], groundH(c[0], c[2]) + 1.15, c[2]], f: 46, foc: c }; }); yield 1.3; B.taunt = 3; H.word('都看他', p.head(), ''); p.play('l_scared', { k: .3, loop: 0, to: 1.2 }); yield .8; settle(u); }
  else if (a.k === 'sky') yield* borrow(B.U.find(v => v.hero), u, T); else yield* poleHit(u, T, a.m || 'smash', a.q || 1); free(u); }
// 人已經躺在地上：蹲下去砸到地上那個人，不是在他上面的空氣裡揮
const lying = T => { const c = Pp(T); return c[1] - groundH(c[0], c[2]) < .58; };
const LOW = { ...ST.POLE.smash, tc: 1.73, te: 2.75 };
const squat = (p, mv, dn = .36) => run((function* () { try { while (p.m && p.m.n === mv.n) { const x = p.m.t - mv.tc; p.x = { ...p.x, dn: dn * (x < 0 ? ss(-.42, -.02, x) : 1 - ss(.22, .85, x)) }; if (x > .9) break; yield; } } finally { p.x = { ...p.x, dn: 0 }; } })());
export function* poleHit(u, T, id, q) {
  u.at = T;
  const p = u.pw, t = T.pw; hold(u); hold(T); const dwn = lying(T), mv = dwn ? LOW : ST.POLE[id === 'sweep' ? pick(['sweep', 'butt']) : id === 'jab' ? pick(['jab', 'smash', 'butt']) : id]; const z = mv.z === 'sholL' ? 'chest' : mv.z === 'leg' ? 'leg' : mv.z === 'ribL' ? 'chest' : mv.z; const dir = yawTo(Pp(u), Pp(T)); if (!T.down && t.idling) t.rest(0, { yaw: dir + 180, k: .35 }); if (id !== 'sweep') room(u, T); let al = ST.align(p, mv, dwn ? Pp(T) : t.zone(z), dir, 0); cut(duo(p, t, dir), { k: 7 }); H.word(pick(['看我的！', '讓開讓開！', '呀——！', '我扁你！']), p.head(), 'say'); p.C.face.set('yell', 1, 10); yield* approach(p, al.s, al.yaw0, { v: 3.6 }); yield wide(u, T); al = ST.align(p, mv, dwn ? Pp(T) : t.zone(z), dir, 0); const rt = clamp((mv.tc - mv.t0) / .85, .8, 1.5); moveTitle(mv, p); p.play(mv.n, { ...warp(p, mv, al), t: mv.t0, k: .17, rate: rt }); if (dwn) squat(p, mv); else trail(u, T, mv, z === 'leg' ? 'belly' : z); snd.play('fw2', .7, { at: Math.max(0, (mv.tc - mv.t0) / rt - .28) }); yield () => !p.m || p.m.n !== mv.n || p.m.t >= mv.tc; if (reach(u, T, mv) > (dwn ? .35 : .12)) { snd.play('whoosh', .5); H.word('差一點！', p.head(), 'low'); yield () => !p.m || p.m.n !== mv.n || p.m.t >= Math.min(mv.te, mv.tc + .6); settle(u); free(u); if (T.hp > 0 && !T.down) free(T); return; } E.mark?.('扁擔 ' + mv.n, 1); const c = p.tip(mv.e), n = Math.max(3, Math.round((u.atk * 1.35 * mv.dmg + 3) * q * (T.st.open ? 1.4 : 1) * edge() - T.def * .8)); const iron = T.d?.iron && !T.st.open, gd = id === 'jab' && guarded(T, 'chest'); p.rate = t.rate = 0; snd.play('tock', .9, { rate: .75 }); snd.play('tok2', .8); shake(.014, .2); chips(c, 5, [0, .5, 0]); hurt(T, iron ? 1 : gd ? Math.round(n * .35) : n, iron ? '鐵布衫' : gd ? '擋' : q >= 1.3 ? '正中' : ''); if (id === 'up' && !iron) { if (T.g) T.g.k = null; H.word('挑開了！', t.head(), 'big'); } yield { r: .10 }; p.rate = t.rate = 1; S.bond = Math.min(100, S.bond + 9);
  if (iron) { H.word('手好痛！', p.head(), 'say'); posture(T, 12); t.play('r_flinch', { yaw: dir + 180, t: .06, to: .5, k: .06, end: () => settle(T) }); } else { const kill = T.hp <= 0, lv = q >= 1.3 ? 2 : 1; if (id === 'up' && !kill) { T.st.open = 1; } const L = id === 'sweep' ? foes().filter(v => v !== T && !v.down && dist(Pp(v), Pp(u)) < 2.4) : []; for (const v of L) { hold(v); hurt(v, Math.round(n * .7), '掃到'); run(react(v, 'chest', yawTo(Pp(u), Pp(v)), 1, v.hp <= 0)); } if (!T.down) yield* react(T, mv.z === 'leg' ? 'leg' : mv.z === 'chin' ? 'chin' : mv.z === 'sholL' ? pick(['face', 'chest']) : 'chest', dir, lv, kill, { from: u }); else { if (kill) run(faint(T)); else T.busy = 0; } }
  yield () => !p.m || p.m.n !== mv.n || p.m.t >= Math.min(mv.te, mv.tc + .75); settle(u); p.C.face.set('grin', 1, 5); yield .3; }
// ================= 借擔飛掌：老賴把人挑上天，頭下腳上一掌落在天靈蓋 =================
// 切鏡頭的那一瞬間把人擺到位（畫面上看不到他移動）
const placeAt = (u, q, yaw) => { const p = u.pw; if (u.task) u.task.done = true; p.m = null; p.put(q, yaw); };
export function* borrow(h, L, T, o = {}) {
  const p = h.pw, l = L.pw, t = T.pw; for (const u of [h, L, T]) hold(u); if (T.down) yield* getUp(T); hold(T); H.big('借擔飛掌'); S.bond = 0; room(h, T, { not: L }); const dir = yawTo(Pp(h), Pp(T)), f = fwd(dir), Q = Pp(T); t.rest(0, { yaw: dir + 180, k: .3 }); t.look = p;
  // 老賴站在中間，蹲低托著扁擔
  const lp = push([Q[0] - f[0] * 3.1, 0, Q[2] - f[2] * 3.1], .3), hp = push([Q[0] - f[0] * 5.4, 0, Q[2] - f[2] * 5.4], .3); { const yl = yawTo(hp, lp), fl_ = fwd(yl), r = rgt(yl), g = groundH(lp[0], lp[2]), a = [lp[0], g + .9, lp[2]], b = [hp[0], g + 1.1, hp[2]], C_ = [[1, .95, 2.05, .85], [-1, .95, 2.05, .85], [1, 1.45, 1.75, .8], [-1, 1.45, 1.75, .8], [1, 2.9, -1.2, .82], [-1, 2.9, -1.2, .82], [1, 2.5, -2.2, 1.25], [-1, 2.5, -2.2, 1.25], [1, 2.3, .8, 1.1], [-1, 2.3, .8, 1.1], [1, 2.0, -1.0, 1.9], [-1, 2.0, -1.0, 1.9]].map(([k, w, z, y]) => [lp[0] + r[0] * w * k + fl_[0] * z, g + y, lp[2] + r[2] * w * k + fl_[2] * z]); let bi = 0, bs = 1e9; C_.forEach((c, i) => { const v = clear(c, a) * 2 + clear(c, b) + clear(c, [a[0], g + .4, a[2]]) + bodies(c, a, all_().filter(u => u !== h && u !== L).map(u => u.pw), .1) + (i >> 1) * .3; if (v < bs) { bs = v; bi = i; } }); const o_ = sub(C_[bi], [lp[0], g, lp[2]]); placeAt(L, lp, dir + 180); placeAt(h, hp, dir); for (const v of all_()) { if (v === h || v === L || v === T || v.hp <= 0 || v.dead) continue; const e = Pp(v), s_ = (e[0] - hp[0]) * f[0] + (e[2] - hp[2]) * f[2], w_ = (e[0] - hp[0]) * f[2] - (e[2] - hp[2]) * f[0]; if (s_ > -1 && s_ < 6.6 && Math.abs(w_) < 1.5) { const go = [1, -1].map(k => { const n = (w_ >= 0 ? 1 : -1) * k * 2.4; return inA([hp[0] + f[0] * s_ + f[2] * n, 0, hp[2] + f[2] * s_ - f[0] * n]); }).sort((x, y) => (solidAt(x[0], x[2], .3) ? 1 : 0) - (solidAt(y[0], y[2], .3) ? 1 : 0))[0]; if (!v.down) placeAt(v, go, yawTo(go, Pp(T))); } } cut(() => { const c = l.pelvis(), y = groundH(c[0], c[2]); return { p: [c[0] + o_[0], y + o_[1], c[2] + o_[2]], t: [c[0] - fl_[0] * .75, y + 1.12, c[2] - fl_[2] * .75], f: 58, foc: c, foc2: p.pelvis(), see: 1.8 }; }, { k: 0, hide: t }); } l.rest(0, { yaw: dir + 180, k: .3 }); H.word('來！踩上來！', l.head(), 'say'); yield .35;
  l.look = p; l.play('l_boost', { yaw: dir + 180, k: .2, t: .35, to: 3, rate: 1.1, warp: s => s > 1.02 && s < 1.06 && !B.up ? 0 : 1 }); B.up = 0; yield .45; p.lbT = 0; snd.play('step', .6); const st = l.pelvis(); yield* walk(p, st[0] - f[0] * .62, st[2] - f[2] * .62, 6.2, { near: .3, end: 0, run: 1, max: 1.2, ghost: 1 }); B.up = 1; snd.play('fw3', .9); snd.play('whoosh2', .8); l.C.face.set('strain', 1, 20); H.word('起——！', l.head(), 'say'); yield* sky(h, T, { dir, y0: .85, lai: l, ...o }); settle(L); free(L); }
/** 騰空倒掛的一掌。o：{dir, y0 起跳高度, q 已知力道, black 打到就全黑} */
export function* sky(h, T, o = {}) {
  const p = h.pw, t = T.pw, dir = o.dir ?? yawTo(Pp(h), Pp(T)), f = fwd(dir), r = rgt(dir), P0 = [...Pp(h)]; hold(h); hold(T); if (o.y0) P0[1] += o.y0 * .5; t.look = () => p.head(); t.lookW = 1; const top = () => { const c = t.zone('head'); return [c[0], c[1] + .012, c[2]]; }, c1 = top(), ARM = 1.10, apex = Math.max(c1[1] + 2.35, P0[1] + 2.2), P1 = [c1[0] - f[0] * .02, c1[1] + ARM, c1[2] - f[2] * .02]; const T1 = .62, T2 = .52, T3 = .40; p.lb = 1; p.lbT = 1;
  let tm = o.from || 0, ph = 0, press = 0, kk = 0; const pose = { pit: 0, tuck: 0, arm: 0, w: 0, back: o.black }; p.m = null; p.bl = null; const grab = null; p.busy = 1; p.sky = 1; const gy = groundH(P0[0], P0[2]);
  const at = x => { // 骨盆軌跡：斜斜上去 → 頂點停一拍、翻過來 → 直直往下
    if (x < T1) { const u = x / T1, e = 1 - Math.pow(1 - u, 2); const A = [c1[0] - f[0] * .55, apex, c1[2] - f[2] * .55]; return [lerp(P0[0], A[0], u * (1.25 - .25 * u)), lerp(P0[1], A[1], e), lerp(P0[2], A[2], u * (1.25 - .25 * u))]; } if (x < T1 + T2) { const u = (x - T1) / T2, e = ss(0, 1, u); return [lerp(c1[0] - f[0] * .55, P1[0], e), apex + .10 * Math.sin(u * Math.PI) - .12 * u * u, lerp(c1[2] - f[2] * .55, P1[2], e)]; } const u = clamp((x - T1 - T2) / T3), e = u * u; return [P1[0], lerp(apex - .12, P1[1], e), P1[2]]; };
  solveSky(p, P0, dir, pose, null); const S0 = p.r.grab({ p: [P0[0], 0, P0[2]], yaw: dir }); p.stepSky = 1; const old = p.step; p.step = function (d, w) { p.C.face.step(d); if (w && p.C.group.visible) p.C.cloth.step(Math.max(d, 1e-4), w, -9, 1 / 150); };
  p.C.face.set('fierce', 1, 12); snd.play('cloth2', .9); puff(P0[0], P0[2], 9, .24); for (const k of [6, 14, 24, 34, 44]) E.mark?.('騰空' + k, k); moveTitle({nm:'借擔飛掌'},p); const camS = skyCam(p, t, dir, () => tm); cut(camS.up, { k: 0 }); let sp = 1, q = o.q || 0, whoo = 0, wt = 0, wn = 0; G.fall = null; if (!o.film) H.skyRing(1);
  while (tm < T1 + T2 + T3) { const d = E.rd * sp; tm += d; const x = tm; pose.tuck = ss(.02, .22, x) * (1 - ss(T1 + T2 * .45, T1 + T2 * .95, x)); pose.pit = 180 * ss(T1 * .78, T1 + T2 * .86, x); pose.arm = ss(T1 + T2 * .30, T1 + T2 * .95, x); if (x > T1 - .06 && ph === 0) { ph = 1; cut(camS.top, { k: 0 }); slow(.30, 30); sp = .62; snd.play('gather', .5, { rate: 1.4 }); G.dim = .78; } if (x > T1 + T2 && ph === 1) { ph = 2; if (o.flash) { H.skyRing(0); yield* o.flash(); H.skyRing(1); } if (o.black) { p.C.face.set('roar', 1, 40); E.voice?.bark('阿掌', '啊——！', { v: 1.35, rate: .94 }); cut(camS.face, { k: 0 }); sp = .30; } else { cut(camS.down, { k: 0 }); sp = .92; } snd.play('fw3', 1, { rate: .85 }); snd.play('whoosh2', .9, { rate: .8 }); G.fall = { p: c1, v: 9 }; }
    // 往下掉的時候收圈：圈收到底按掌，力道足
    if (o.black && ph === 2 && x > T1 + T2 + T3 * (o.film ? .50 : .58)) { ph = 3; cut(camS.pov, { k: 0, hide: t }); sp = .24; snd.play('gather', .7, { rate: 2 }); } const left = (T1 + T2 + T3 - x) / Math.max(o.black ? .24 : .4, sp); B.sk = { u: clamp(1 - left / .95), left }; if (!q && !press && !o.film) { if (B.inp === 'c' || E.auto && (left < .06 || sp < .01 && wt > .4)) { press = 1; const e = Math.abs(left - .03); q = left > .30 ? .75 : e < .10 ? 1.45 : 1.05; H.word(q > 1.3 ? '透勁' : '出掌', p.head(), q > 1.3 ? 'big' : ''); } else if (o.black && left < .16) { sp = .0001; wt += E.rd; if (wt > (wn || 0)) { wn = wt + Math.max(.6, 1.1 - wt * .05); snd.play('heart', 1.1); buzz(18); } } if (press && o.black && sp < .01) sp = .24; B.inp = null; }
    const w = ss(T1 + T2 + T3 - .20, T1 + T2 + T3 - .01, x); solveSky(p, at(x), dir, pose, w > 0 ? { w, c: top() } : null); G.fxBlur = ph === 2; yield { r: 0 }; }
  H.skyRing(0); B.sk = null; if (!q && !o.film) { q = .5; H.word('慢了', p.head(), 'low'); } q = q || .85; G.fall = null;
  if (o.black) {
    // 主觀鏡看到掌逼近，再轉至側面，交代掌根壓頂。留住敘章的黑場收尾。
    cut(camS.hit,{k:0});
    const top0=top();
    E.mark?.('壓頂',1);
    snd.play('pak3',1.18,{rate:.84}); snd.play('thump',.94,{rate:.77});
    shake(.014,.14); buzz(52);
    gust({p:top0,d:[0,-1,0],v:18,r:.7,w:.52,life:.25,rad:1.05});
    for (let a=0;a<.18;a+=E.rd) {
      const k=ss(0,.15,a);
      t.fxA={bend:[2*k,2*k,1*k],hd:[0,6*k,0],rp:[0,-.068*k,0]};
      t.solve(0);
      const c=top();
      solveSky(p,[c[0]-f[0]*.02,c[1]+ARM-.035*k,c[2]-f[2]*.02],dir,pose,{w:1,c});
      yield {r:0};
    }
    t.fxA=null;
    p.step = old; p.stepSky = 0; p.sky = 0; p.busy = 0; slow(1, 60); G.dim = 1; return q; }
  // ---- 掌落在天靈蓋：頭骨裂、頸椎一節節壓短、兩膝跪進土裡 ----
  G.dim = 1; slow(.12, 60); t.rate = 0; const C = t.C, D3 = [0, -1, 0]; C.sk ||= skull(C, E.skull ||= yield loadSkull(BASE), t.s * 1.0); C.bn ||= bones(C); { const h_ = t.r.jp[t.r.ix.head], z = t.zone('head'); } const hz = t.Z.head, hp = hz.G ? [0, 1, 2].map(k => hz.id.reduce((a, id, j) => a + hz.G.attributes.position.array[id * 3 + k] * hz.w[j], 0)) : [0, 1.86, .04], hj = t.r.jp[t.r.ix.head]; SK.c.value.set((hp[0] - hj[0]) / t.s, (hp[1] - hj[1]) / t.s - .012, (hp[2] - hj[2]) / t.s); SK.k.value = 0; SK.sq.value = 0; const c0 = top(); G.hitP = c0; snd.play('pak3', 1.3); snd.play('boom', .6, { rate: 1.3 }); shake(.03, .35); buzz([40, 30, 70]); ink(.07, c0); cut(camS.hit, { k: 0 }); for (const k of [1, 6, 12, 18, 22]) E.mark?.('天靈蓋' + k, k); t.C.face.set('shock', 1, 60); const X = E.gfx.P.xr.value; ring(0, c0, .02, 1, .5, 1.3); let el = 0, ci = 0, qn = 0; const TP = o.black ? 1.15 : .78, TE = o.black ? .93 : 1, sag = { v: 0 }; const CR = [.05, .16, .27, .36, .47, .58, .70, .82, .92];
  while (el < TP * TE) { el += E.rd; const u = el / TP, k = 1 - Math.exp(-el / .05), xr = ss(.06, .12, u) * (o.black ? 1 : 1 - ss(.90, .98, u)); X.x = xr; C.sk.visible = C.bn.visible = xr > .3; SK.k.value = ss(.10, .92, u); SK.sq.value = ss(.05, .7, u); XR.bk.value = 0; while (ci < CR.length && CR[ci] < u) { snd.play('bone' + (1 + ci % 3), .6 + ci * .06, { rate: 1.15 - ci * .05 }); shake(.006 + ci * .0016, .1); X.w = .3; ci++; } X.w *= Math.exp(-E.rd * 12); const q_ = proj2(c0); X.y = q_[0]; X.z = 1 - q_[1]; const dn = .035 * k + .045 * u; t.fxA = { hd: [0, 16 * k + 8 * u, 0], bend: [6 * k, 5 * k, 4 * k], rp: [0, -.05 * k - .10 * ss(.3, 1, u), -.01], cl: [6 * k + 6 * u, 0, 6 * k + 6 * u, 0] }; t.solve(0); const c = top(); dent(C, c, D3, .012 * k); solveSky(p, [c[0] - f[0] * .02, c[1] + ARM - .10 * k + .012 * Math.sin(el * 70) * u, c[2] - f[2] * .02], dir, pose, { w: 1, c: [c[0], c[1] - .004, c[2]] }); yield { r: 0 }; }
  if (o.black) { X.x = 0; C.sk.visible = C.bn.visible = false; p.step = old; p.stepSky = 0; p.sky = 0; p.busy = 0; t.rate = 1; t.fxA = null; dent(C, null); slow(1, 60); return q; }
  for (const k of [3, 12, 20, 34, 50]) E.mark?.('跪' + k, k); X.x = 0; C.sk.visible = C.bn.visible = false; snd.play('pak3', 1.1); snd.play('stone', 1, { rate: .7 }); snd.play('boom', .9); cut(camS.wide, { k: 0 }); t.rate = 1; t.fxA = null; const Qp = Pp(T); ringDust(Qp, .35, 26, 3.4, .5); W.uClear.value.set(Qp[0], Qp[2], 1, 1); shake(.045, .6); buzz(90); gust({ p: [Qp[0], Qp[1] + .8, Qp[2]], d: [0, -1, 0], v: 14, r: 1.2, w: .8, life: .4, rad: 1.6 }); chips([Qp[0], surfH(Qp[0], Qp[2]) + .05, Qp[2]], 22, [0, 2.4, 0], [[.20, .16, .11], [.14, .12, .09]], 1.4); slow(.45, 40);
  // 跪下去，掌一路壓著
  const dm = Math.round((h.atk * 3.1 + 12) * q - T.def * .5), iron = T.d?.iron; t.play('r_head', { yaw: dir + 180, t: .84, to: 2.85, k: .06, rate: 1.7, warp: s => s > 1.22 && s < 2.05 ? (p.sky ? .25 : 2.4) : 1 }); hurt(T, iron ? dm * .5 : dm, q > 1.3 ? '透頂' : '蓋頂'); let y0 = 0; for (let a = 0; a < .34; a += E.rd) { const c = top(); dent(C, c, D3, .010); solveSky(p, [c[0] - f[0] * .02, c[1] + ARM - .12, c[2] - f[2] * .02], dir, pose, { w: 1, c }); yield { r: 0 }; } dent(C, null);
  // 一推、翻回來、落地
  const A = [c1[0], top()[1] + ARM - .12, c1[2]], land = push([Qp[0] - f[0] * 1.75 + r[0] * .3, 0, Qp[2] - f[2] * 1.75 + r[2] * .3], .3); snd.play('cloth2', .8); slow(.8, 12); for (let a = 0; a < .58; a += E.rd) { const u = a / .58, e = u; pose.pit = 180 + 180 * ss(.05, .82, u); pose.tuck = ss(.05, .35, u) * (1 - ss(.62, .95, u)); pose.arm = 1 - ss(0, .3, u); const y = lerp(A[1], land[1] + .86 * p.s, u) + .75 * Math.sin(u * Math.PI) * .8; solveSky(p, [lerp(A[0], land[0], e), y, lerp(A[2], land[2], e)], dir, pose, null); yield { r: 0 }; }
  p.step = old; p.stepSky = 0; p.sky = 0; p.busy = 0; const LP = [...p.pelvis()]; p.p = [LP[0], surfH(LP[0], LP[2]), LP[2]]; p.yaw = dir; p.O = { p: p.p, yaw: dir }; { const n = 'h_droll', t0 = 2.05, r0 = CL.rootAt(p.r, n, t0), O = { yaw: dir - r0[3] }, qv = rotY(O.yaw, [r0[0], 0, r0[2]]); O.p = [LP[0] - qv[0], p.p[1], LP[2] - qv[2]]; p.play(n, { O, t: t0, k: .10, to: 2.75, end: () => settle(h) }); } puff(LP[0], LP[2], 9, .22, [0, 0], .5, .42); snd.play('thump', .6); slow(1, 4); p.C.face.set('stern', 1, 4); if (T.hp <= 0) T.st.x = 0; yield .55; W.uClear.value.w = 1; run((function* () { yield 9; for (let a = 1; a > 0; a -= E.d * .5) { W.uClear.value.w = a; yield; } W.uClear.value.w = 0; })()); T.down = 2; T.busy = 0; t.lookW = 1; if (T.hp <= 0) run((function* () { yield () => t.m && t.m.t >= 2.84; yield* faint(T); })()); free(h); return q; }
import { proj as proj2 } from './core.js'; import { guard, hands } from './joints.js'; import { apart as apartSelf, legsApart } from './touch.js';
// 在空中的身體：pit 0 直立 → 180 倒掛 → 360 轉回來；tuck 抱膝；arm 右臂往頭頂方向伸直
export function solveSky(p, P, dir, o, palm) {
  const r = p.r, s = p.s, pit = o.pit, O = { p: [P[0], 0, P[2]], yaw: dir }, q = qm([0, 0, 0, 1], qa([1, 0, 0], pit * D)), T = {}, K = v => [{ t: 0, v }], tk = o.tuck, up = 1 - Math.abs(((pit % 360) / 180) - 1); // up：倒過來的程度
  T.root = K([0, P[1], 0, 0, pit, 0]); T.spine = K([0, lerp(4, 26, tk) - 10 * up * (1 - tk), 0]); T.head = K([0, lerp(6, 18, tk) - 34 * up * (1 - tk * .6), 0]); T.clav = K([0, 0, lerp(2, 16, o.arm), 4]);
  const h = r.h; for (const sd of 'LR') { const g = sd === 'L' ? 1 : -1, hip = r.jp[r.ix['thigh' + sd]], v0 = [hip[0] + g * .015, hip[1] - r.jp[0][1], hip[2] - r.jp[0][2]], leg = h[sd].la + h[sd].lb; // 伸直：兩腿併攏，一腿微彎往後；抱膝：腳跟收到臀下
    const ext = add(v0, [g * .01, -leg * (sd === 'L' ? .975 : .80), sd === 'L' ? -.05 : -.17]), tuk = add(v0, [g * .02, -leg * (sd === 'L' ? .52 : .60), sd === 'L' ? .12 : .02]), a = mix3(ext, tuk, tk), A = add([0, P[1], 0], qr(q, a)), pf = pit + lerp(38, 22, tk) * 1; const F3 = g * 7, f0 = F3 * D, sdv = [Math.cos(f0), 0, -Math.sin(f0)], fq0 = qa([0, 1, 0], f0 - h[sd].tw), pR = pf * D, ball = qr(fq0, [h[sd].ball[0], -h[sd].ah + .02, h[sd].ball[2]]), pv = pR > 0 ? ball : [0, -h[sd].ah + .02, 0], dv = sub(pv, qr(qa(sdv, pR), pv)); const kz = Math.cos(pit * D) >= 0 ? 0 : 180; T['ft' + sd] = K([A[0] - dv[0], A[1] - dv[1] - h[sd].ah, A[2] - dv[2], F3, pf, 6, kz]); }
  // 右臂：往頭頂外伸直，掌心朝外；左手背在後腰
  const ar = [-.10 * s, lerp(-.18, .60, o.arm) * s, lerp(.30, .10, o.arm) * s]; T.hR = K([...ar, ...norm([lerp(0, .85, o.arm), lerp(1, .10, o.arm), lerp(.2, -.35, o.arm)]), ...norm([0, lerp(.1, 1, o.arm), lerp(1, -.1, o.arm)]), -.7, -.2, .5, 0]); T.hL = K(o.back ? [.050, -.300, -.172, -.93, -.20, -.06, -.05, .1, -1, 1, -.1, -.55, 0] : [.202, -.185, .058, -.06, .04, 1, -.16, 1, -.04, .06, -.16, -1, 0]); T.fL = K(o.back ? [.4, .55, .62, .66, .70, .05] : [.7, .95, 1, 1, 1, .8]); T.fR = K([.1, .04, .04, .06, .10, .3]);
  const fx = { dt: 0, air: 0 }; if (palm && palm.w > 0) { const f = fwd(dir), rr = rgt(dir); fx.plR = { w: palm.w, c: palm.c, n: [0, -1, 0], f: norm([rr[0] * .85 + f[0] * .35, 0, rr[2] * .85 + f[2] * .35]), e: norm([-rr[0] * .9 - f[0] * .3, .25, -rr[2] * .9 - f[2] * .3]) }; } const g = r.gnd; r.gnd = null; r.solve(T, 0, O, fx); r.gnd = g; { const M = p.jsk ||= {}, now = G.rt, d = now - (M.t ?? -9); if (d > .12) p.jsk = { t: now }; p.jsk.t = now; const dt = d > .12 ? -1 : d > 1e-4 ? Math.max(1 / 240, E.d || d) : 0; guard(r, p.jsk, dt, { on: { L: 0, R: 0 } }); if (r.tc) r.armOut(); hands(r); legsApart(r, p.fit, p.tsk ||= {}, dt); apartSelf(r, p.fit, p.tsk, dt, { pin: palm && palm.w > .25 ? 'R' : '' }); r.write(); } }
// ================= 鏡頭 =================
const best = (L, look, bias, pw) => { let b = L[0], bs = 1e9; L.forEach((c, i) => { const s = clear(c, look) + (pw ? bodies(c, look, pw) : 0) + (bias ? bias[i] || 0 : 0) + RF() * .35; if (s < bs) { bs = s; b = c; } }); return b; };
function runCam(p, t, dir) { const v = zz([0, 1, 2], 'rc'), s = screenSide(p, t, dir), r = rgt(dir), f = fwd(dir); if (v === 0) cut(() => { const c = p.pelvis(), g = groundH(c[0], c[2]); return { p: [c[0] - f[0] * 1.7 + r[0] * .75 * s, g + 1.15, c[2] - f[2] * 1.7 + r[2] * .75 * s], t: [c[0] + f[0] * 1.8, g + 1.1, c[2] + f[2] * 1.8], f: 60, foc: c, foc2: t.pelvis() }; }, { k: 10 }); else if (v === 1) cut(() => { const c = p.pelvis(), q = t.pelvis(), g = groundH(c[0], c[2]); return { p: [q[0] + f[0] * .9 + r[0] * .62 * s, g + 1.25, q[2] + f[2] * .9 + r[2] * .62 * s], t: [c[0], g + 1.12, c[2]], f: 50, foc: c, foc2: q }; }, { k: 10 }); else { const a = p.pelvis(), b = t.pelvis(), m = mix3(a, b, .5), dd = dist(a, b), c = best([1, -1].map(q => [m[0] + r[0] * (2.6 + dd * .55) * q, groundH(m[0], m[2]) + .75, m[2] + r[2] * (2.6 + dd * .55) * q]), [m[0], m[1] + .2, m[2]], s === 1 ? [0, 1] : [1, 0]); cut(() => { const x = p.pelvis(); const e = Math.min(dist(x, b) * .5, .75); return { p: c, t: [x[0] + f[0] * e, x[1] + .15, x[2] + f[2] * e], f: 54, foc: x, foc2: b }; }, { k: 0 }); } }
// 連掌：每追一掌換一個鏡頭。第二掌貼地從旁邊往上看，第三掌躲在他肩膀後面看你衝過來
function chainCam(p, t, dir, n) { const f = fwd(dir), r = rgt(dir), mid = () => { const a = p.pelvis(), b = t.pelvis(); return [(a[0] + b[0]) / 2, groundH(b[0], b[2]), (a[2] + b[2]) / 2]; }, m0 = mid(), at = n === 1 ? s => [m0[0] + r[0] * 2.75 * s - f[0] * .5, m0[1] + .42, m0[2] + r[2] * 2.75 * s - f[2] * .5] : s => { const b = t.pelvis(); return [b[0] + f[0] * 1.05 + r[0] * .62 * s, m0[1] + 1.62, b[2] + f[2] * 1.05 + r[2] * .62 * s]; }, oth = B.U.filter(x => x.pw !== p && x.pw !== t && x.pw.on).map(x => x.pw), L = [at(1), at(-1)], tt = [m0[0], m0[1] + 1.1, m0[2]], side = screenSide(p, t, dir), sc = L.map((c, i) => clear(c, tt) + bodies(c, tt, oth, .1) + ((i ? -1 : 1) === side ? 0 : 1.4)), sd = sc[0] <= sc[1] ? 1 : -1, c0 = at(sd); B.sd = sd;
  cut(n === 1 ? u => { const m = mid(); return { p: [c0[0] + (m[0] - m0[0]) * .8 + f[0] * .25 * u, c0[1], c0[2] + (m[2] - m0[2]) * .8 + f[2] * .25 * u], t: [m[0], m[1] + 1.14, m[2]], f: 58, foc: p.pelvis(), foc2: t.pelvis(), dof: .15 }; } : u => { const b = t.pelvis(), a = p.pelvis(); return { p: [b[0] + f[0] * 1.05 + r[0] * .62 * sd, m0[1] + 1.62, b[2] + f[2] * 1.05 + r[2] * .62 * sd], t: [lerp(b[0], a[0], .75), m0[1] + 1.22, lerp(b[2], a[2], .75)], f: 56, foc: a, foc2: b, dof: .1 }; }, { k: 0 }); }
// 以剛才鏡位相對於兩人的實際方位定軸。攻守對調時也維持左右關係。
// 用同一條弧線接肩後、雙人與近景，保留鏡頭至人物的距離。
function followShot(view,opts={},duration=.34) {
  const c=G.camS;
  if(!c) return cut(view,opts);
  const from={p:[...c.p],t:[...c.t],f:c.f}, y0=yawTo(c.t,c.p);
  let turn;
  cut((time,dt)=>{
    const v=view(time,dt);
    const delta=angD(y0,yawTo(v.t,v.p));
    if(turn==null) { turn=delta; duration+=.23*ss(48,150,Math.abs(delta)); }
    if(time>=duration) return v;
    turn+=angD(turn,delta);
    const k=ss(0,duration,time), t=mix3(from.t,v.t,k);
    const arm=lerp(dist(from.p,from.t),dist(v.p,v.t),k);
    const p=mad(t,fwd(y0+turn*k),arm);
    p[1]=lerp(from.p[1],v.p[1],k);
    return {...v,p,t,f:lerp(from.f,v.f,k)};
  },{k:20,...opts,soft:1});
}

// 先看接觸與表情，等膝腰開始卸力才退至雙人景。
function impactShot(p,t,dir,z,lv,edge) {
  const side=screenSide(p,t,dir), r=rgt(dir), f=fwd(dir), leg=z==='leg';
  const asp=Math.min(1,innerWidth/innerHeight), old=t.k==='old';
  const high=z==='face'||z==='chin'||z==='head', gut=z==='belly'||z.startsWith('rib');
  const pitch=leg?.19:high?.56:gut?.36:.45;
  const fall=B.o.tale && !edge && !high && lv===3;
  const lifting=z==='chin', winding=/turn|spin/.test(p.m?.n||'');
  const others=fall?B.U.filter(u=>u.pw!==p&&u.pw!==t&&u.pw.on).map(u=>u.pw):[];
  let followFeet;
  const origin=t.pelvis(), g=groundH(origin[0],origin[2]);
  let aim, eye;
  const shot=(time,dt)=>{
    const a=p.pelvis(), b=t.pelvis(), face=t.head(), hit=t.zone(z);
    // 先看真正的刀口或掌根，再順著受力方向抬到臉，最後才退到看清跌步的位置。
    const wide=ss(edge?.43:.46,lv===3?1.14:1.03,time), shock=ss(0,.078,time)*(1-ss(.078,.28,time));
    const wince=ss(.088,.29,time)*(1-ss(.39,.62,time));
    // 保留正面受掌。截肋往下壓，托下巴從低處抬，回身掌順肩線轉。
    const axis=((edge?29:gut?33:49)+wince*(winding?-14:9))*D*(1-wide*.63);
    const v=add(mul(r,side*Math.cos(axis)),mul(f,-Math.sin(axis)));
    const contact=edge?mix3(edge,hit,ss(.02,.23,time)):hit;
    const near=mix3(contact,face,lerp(leg?pitch:pitch*.47,leg?.29:.78,wince));
    if(z==='back' && time>.235 && time<.55){
      const k=ss(.235,.55,time),q=mix3(face,b,.12+.16*k);
      const eye=mad(mad(q,r,side*(.68+k*.68)),f,1.29+.6*k);
      eye[1]-=.13;
      return {p:eye,t:q,f:41,foc:face,foc2:b,hand:.06};
    }
    const duo=mix3(a,b,.57);
    duo[1]=Math.max(g+.68,(face[1]+g)*.5+.16);
    const q=mix3(near,duo,wide);
    // 給被打偏的頭留空間，讓敵人的眼睛、嘴角與掌根在直幅裡同時可見。
    if(!edge) {
      const lead=(1-wide)*(.022+.048*wince);
      q[0]+=f[0]*lead; q[2]+=f[2]*lead;
    }
    // 大幅擊飛後只跟受擊者，避免為容納兩人一路倒車到寨外。
    const span=dist(a,b), together=1-ss(2.25,4.2,span);
    const back=Math.max(2.7,(lerp(1.5,span,together)*.56+.42)/(.47*asp));
    q[0]=lerp(q[0],b[0],wide*(1-together));
    q[2]=lerp(q[2],b[2],wide*(1-together));
    const range=lerp(Math.max(1.06,(leg?1.03:gut?.70:high?.53:.61)/asp)-shock*.065,back,wide);
    const c=mad(q,v,range);
    c[1]=lerp(Math.max(g+.36,near[1]-(old?.21:high?.035:.09)+.07*wince),g+.86,wide);
    if(lifting)c[1]-=.30*(1-wide)*(1-wince*.83);
    if(gut)c[1]+=.19*(1-wide)*(1-1.65*wince);
    if(fall && time>.46 && t.m?.n==='r_fly'){
      // 由肩背失衡直接切向落地。低機位停在落點，讓人摔入畫內。
      const progress=ss(.46,1.05,time);
      const point=mix3(b,face,.22);
      point[1]=Math.max(g+.37,point[1]-.095);
      const lens=mad(mad(point,r,side*(2.52+.25*progress)),f,1.08);
      lens[1]=g+.20+.15*progress;
      if(followFeet===undefined)followFeet=!clear(lens,point)&&!bodies(lens,point,others,.1);
      if(followFeet){
        return {p:lens,t:point,f:49,foc:b,foc2:face,dof:.075,hand:.04};
      }
    }
    const k=1-Math.exp(-dt*19);
    aim=aim?mix3(aim,q,k):q; eye=eye?mix3(eye,c,k):c;
    return {p:eye,t:aim,f:lerp(43,53,wide),foc:face,foc2:hit,dof:.1,hand:.06};
  };
  if(edge || lv===3 || B.o.tale) cut(shot,{k:0,impact:t});
  else followShot(shot,{k:26,impact:t},.14);
}
function screenSide(p, t, dir) {
  const m = mix3(p.pelvis(), t.pelvis(), .5), r = rgt(dir), c = E.cam.position;
  const d = (c.x - m[0]) * r[0] + (c.z - m[2]) * r[2];
  return Math.abs(d) > .15 ? Math.sign(d) : B.sd || 1;
}
// 直式雙人構圖：由兩人距離、斜角與水平視野算鏡距。只在鏡頭受阻時換邊。
// 在同一側接近交鋒線。低掃留住腳、直刺留住刀尖，接掌看肩和腕。
function passage(p, t, mv, pos, aim, fov, floor) {
  const m = p.m;
  if (!m || m.n !== mv?.n || mv.tc == null) return {p:pos,t:aim,f:fov};
  const x = m.t - mv.tc, guard = p.w ? t.palm?.R?.w || 0 : 0;
  const low = mv.z === 'leg', palm = !!m.strike;
  const k = ss(-.43,lerp(-.025,-.13,guard),x) * (1 - ss(.055,.34,x));
  if (!k) return {p:pos,t:aim,f:fov};
  const hand = palm ? p.palmAt() : mix3(t.bone('spine3'),t.palmAt(),guard);
  const focus = mix3(aim, hand, k * (palm ? .47 : .23 + .24*guard));
  focus[1] = low ? lerp(aim[1],floor+.50,k) : clamp(focus[1],floor+.76,floor+1.55);
  const eye = mix3(pos,focus, k * (low ? .19 : palm ? .23 : .13 + .14*guard));
  if (low) eye[1] = lerp(pos[1],floor+.23,k);
  return {p:eye,t:focus,f:fov-(low ? 2 : 4)*k};
}
function pairShot(p, t, dir, { height, aim, fov, angle, room, side, lift = 0, paired = false, mv }) {
  const asp = innerWidth / innerHeight, mid = () => mix3(p.pelvis(), t.pelvis(), .5);
  const m = mid(), g = groundH(m[0], m[2]), lk = [m[0], g + aim, m[2]];
  const tan = Math.tan(fov * D / 2) * (asp < 1 ? asp : Math.min(1.3, asp) * .78);
  const tilt = (asp < 1 ? angle : angle * .68) * D;
  const fit = span => clamp((span * .5 * Math.cos(tilt) + room) / (tan * .94) + span * .22,
    asp < 1 ? 2.17 : 2.55, 5.6);
  const span = () => dist(p.pelvis(), t.pelvis()), radius = fit(span());
  const f = fwd(dir), r = rgt(dir);
  const vector = sd => add(mul(r, sd * Math.cos(tilt)), mul(f, Math.sin(tilt)));
  const others = B.U.filter(u => u.pw !== p && u.pw !== t && u.pw.on).map(u => u.pw);
  const score = sd => {
    const c = mad([m[0], g + height, m[2]], vector(sd), radius);
    return clear(c, lk) * 1.3 + bodies(c, lk, others, .1)
      + .8 * (occl(c, p.head(), [t]) + occl(c, t.head(), [p]))
      + (sd === side ? 0 : paired ? 2.25 : 1.4);
  };
  const sd = paired || score(side) <= score(-side) ? side : -side, v = vector(sd);
  B.sd = sd;
  let A = lk, L = radius, detail=0, evade=0;
  followShot((u, dt) => {
    const k = 1 - Math.exp(-(dt || .016) * 10), q = mid(), beat = ss(.03, .65, u);
    A = mix3(A, [q[0], g + aim + lift * beat, q[2]], k);
    const goal = fit(span());
    L += (goal - L) * (goal > L ? k : k * .48);
    const c = mad(A, v, L);
    c[1] = g + height + lift * beat * .45;
    if(paired) {
      detail=lerp(detail,B.detail?.p===p?1:0,k*.79);
      evade=lerp(evade,t.m?.evade?1:0,k*.72);
      const hand=p.bone('handR'), low=mv.low||mv.z==='leg';
      const focus=mix3(hand,t.zone(low?'leg':'chest'),.5);
      if(low) focus[1]=g+.56;
      const target=mix3(A,focus,detail*.66);
      const eye=mix3(c,target,.29*detail);
      eye[1]=lerp(c[1],low?g+.29:g+1.26,detail);
      if(low) eye[1]-=.18*evade;
      return {p:eye,t:target,f:fov-5*detail+2*evade,foc:hand,foc2:t.head(),dof:.07};
    }
    return { ...passage(p,t,mv,c,A,fov,g), foc: p.pelvis(), foc2: t.pelvis(), dof: paired ? .08 : .15 };
  }, { k: 22 });
  return sd;
}
// 出掌前就從肩側跟出，鏡頭沿同一條弧線繞到交手的側面。依兩人的深度分別留腳位。
function palmTrack(p,t,dir,mv,zone) {
  const side=screenSide(p,t,dir), f=fwd(dir), r=rgt(dir);
  const high=zone==='chin'||zone==='face', spin=/spin|turn/.test(mv.n);
  const low=zone==='belly'||zone.startsWith('rib');
  const angle=(spin?48:high?31:low?23:35)*D;
  const inch=mv.n==='h_inch', rising=zone==='chin';

  B.sd=side;
  const fov=51, tan=Math.tan(fov*D/2), tx=tan*Math.min(1,innerWidth/innerHeight);
  let aim,radius;
  followShot((time,dt)=>{
    const a=p.pelvis(),b=t.pelvis(), g=groundH(a[0],a[2]), h=groundH(b[0],b[2]);
    const progress=p.m?.n===mv.n?ss(mv.t0,mv.tc,p.m.t):0;
    const arc=angle+D*((spin?16:8)-(spin?39:16)*progress);
    const v=add(mul(r,side*Math.cos(arc)),mul(f,-Math.sin(arc)));
    const center=mix3(a,b,.47+.06*progress);
    center[1]=(g+h)*.5+.94+(high?.08:low?-.04:0)*progress;
    const k=1-Math.exp(-dt*13);
    aim=aim?mix3(aim,center,k):center;
    let size=2.65;
    for(const point of [a,b]) {
      const d=sub(point,aim), depth=dot(d,v);
      size=Math.max(size,depth+(Math.abs(d[0]*v[2]-d[2]*v[0])+(spin?.45:.34))/(tx*.93),
        depth+(1.19+Math.abs(h-g)*.5)/tan);
    }
    radius=radius==null?size:lerp(radius,size,size>radius?k:k*.57);
    const eye=mad(aim,v,radius);
    eye[1]=g+(rising?.29:high?.62:spin?1.42:low?.58:.77)+progress*(spin?-.73:rising?.54:.25);
    if(inch){
      const beat=ss(.22,.89,progress);
      const q=mix3(aim,p.palmAt(),.32*beat);
      return {p:mix3(eye,q,beat*.27),t:q,f:51-4*beat,foc:p.palmAt(),foc2:t.head(),dof:.08,hand:.06};
    }
    return {p:eye,t:aim,f:fov,foc:a,foc2:b,dof:.08,hand:.12};
  },{k:12,soft:1,see:p});
}
function strikeCam(p, t, dir, mv, zone) {
  const side = screenSide(p, t, dir), spin = ['h_spin', 'h_turn', 'h_drunk'].includes(mv.n);
  const high = zone === 'face' || zone === 'chin', low = zone === 'belly' || zone.startsWith('rib');
  // 撩掌由下向上跟；沉馬看腰胯；回身掌留出旋轉的餘地。
  const shot = spin ? { height: 1.65, aim: 1.05, angle: -40, fov: 55, room: .31 }
    : high ? { height: zone === 'chin' ? .58 : .98, aim: 1.12, lift: .22, angle: -44, fov: 50, room: .21 }
    : low ? { height: mv.n === 'h_low' ? .49 : 1.3, aim: 1.04, lift: -.10, angle: -29, fov: 54, room: .22 }
    : { height: mv.n === 'h_stomp' ? .56 : .91, aim: 1.09, angle: -38, fov: 52, room: .24 };
  shot.angle += zz([-7, 0, 7], 'sc');
  pairShot(p, t, dir, { ...shot, side, mv });
}
/** 打中的那一下：手掌和他的臉要同時在畫面裡，看得到他痛 */
function pressCam(p, t, c, dir, lv, zone) { if (lv < 2 || (lv === 2 && zone !== 'chin' && zone !== 'face')) return; const f = fwd(dir), r = rgt(dir), s0 = B.sd || 1, hz = zone === 'face' || zone === 'chin', bk = zone === 'back', z0 = Math.min(c[1], t.bone('head')[1]) - (hz ? .42 : .26);
  const aim = () => { const h = t.bone('head'), q = t.zone(zone); return [lerp(q[0], h[0], .4) - f[0] * .06, (Math.min(z0, h[1] - .5) + h[1] + .20) / 2 + .04, lerp(q[2], h[2], .4) - f[2] * .06]; };
  const h = t.bone('head'), A0 = aim(), R_ = Math.max(1.42, (h[1] + .20 - z0) / 2 / Math.tan(23 * D) / .80), hf = qr(t.r.Q[t.r.ix.head], [0, 0, 1]), L = [[1, .02, -.22], [1, -.36, -.42], [1, .30, -.10], [.78, .10, -.72]].flatMap(([a, y, b]) => [s0, -s0].map(k => { const v = norm([r[0] * a * k + f[0] * (bk ? -b : b), y * .62, r[2] * a * k + f[2] * (bk ? -b : b)]); return add(A0, mul(v, R_)); })), oth = B.U.filter(x => x.pw !== p && x.pw !== t && x.pw.on).map(x => x.pw), v = zone === 'chin' ? 1 : zone === 'belly' ? 2 : zone.startsWith('rib') ? 3 : 0;
  // 手掌不能躲在右下角的按鈕後面，也不能貼到畫面邊
  const under = p_ => { const d = norm(sub(A0, p_)), rr = norm(cross(d, [0, 1, 0])), up = cross(rr, d), w = sub(c, p_), z = Math.max(.2, dot(w, d)), tn = Math.tan(23 * D), x = dot(w, rr) / z / tn / (innerWidth / innerHeight), y = dot(w, up) / z / tn; return (x > (innerWidth < innerHeight ? -.05 : .45) && y < -.30 ? 2.4 : 0) + (Math.abs(x) > .82 ? 2 : 0); };
  const q = best(L, c, L.map((_, i) => ((i >> 1) === v ? 0 : .6) + (i & 1 ? 1.85 : 0) + (bk ? .9 : 3.2) * Math.max(0, .30 - dot(norm(sub(L[i], h)), hf)) + bodies(L[i], c, oth, .05) + bodies(L[i], h, oth, .05) + clear(L[i], h) * .6 + occl(L[i], add(c, mul(f, bk ? -.05 : 0)), [p, t]) * (bk ? 3 : 1.2) + occl(L[i], [h[0], h[1] + .05, h[2]], [p]) * 1.8 + under(L[i]))), o = sub(q, A0); B.sd=Math.sign(dot(o,r))||s0; let A = A0;
  cut((u, dt) => { A = mix3(A, aim(), 1 - Math.exp(-(dt || .016) * 14)); return { p: add(A, mul(o, 1 - .047*ss(.012,.19,u))), t: A, f: 46, foc: c, foc2: p.pelvis(), dof: .22 }; }, { k: 0 }); }
function flyCam(t, dir, lv, kill) { const f = fwd(dir), r = rgt(dir), P = [...t.pelvis()], v = kill ? 0 : lv===3 ? 1 : 2, g = groundH(P[0], P[2]); const L = [[1, 2.9, .85, 1.4], [-1, 2.9, .85, 1.4], [.35, 1, 1.5, -2.2], [-.35, 1, 1.5, -2.2], [.7, 1, .55, 5.0], [-.7, 1, .55, 5.0]].map(a => [P[0] + r[0] * a[0] * a[1] + f[0] * a[3], g + a[2], P[2] + r[2] * a[0] * a[1] + f[2] * a[3]]), c = best(L, [P[0] + f[0], g + .9, P[2] + f[2]], L.map((_, i) => ((i >> 1) === v ? 0 : .65) + ((i%2?-1:1)===B.sd?0:1.75))); cut(() => { const q = t.pelvis(), h = t.bone('head'); return { p: c, t: [lerp(q[0], h[0], .4), lerp(g + .7, q[1], .5), lerp(q[2], h[2], .4)], f: 54, foc: q }; }, { k: 0 }); }
const HF = () => Math.atan(Math.tan(27 * D) * Math.min(1.1, innerWidth / innerHeight)) / D, angAt = (P, A, C) => angD(yawTo(P, A), yawTo(P, C));
// 站在 A 後面拍 C：橫移剛好讓兩個人在畫面上錯開，瞄準兩人中間
export function duoAt(A, C, f, r, sd, bk, S0) { const S = Math.min(S0, HF() * 1.12); let la = 1.5, P; for (let i = 0; i < 14; i++) { P = [A[0] + f[0] * bk + r[0] * la * sd, 0, A[2] + f[2] * bk + r[2] * la * sd]; if (Math.abs(angAt(P, A, C)) <= S || la <= .42) break; la -= .08; } const y = yawTo(P, A) + angAt(P, A, C) * .5, L = Math.max(1, dist(P, A)), v = fwd(y); return { P, T: [P[0] + v[0] * L, 0, P[2] + v[2] * L] }; }
export function foeCam(p, t, dir, T, mv = {}) {
  const low = mv.z === 'leg', chop = mv.z === 'sholL', thrust = mv.thrust || mv.n === 'l_jab';
  return pairShot(p,t,dir,{
    height:low?.52:chop?.82:thrust?1.19:.96,
    aim:low?.91:chop?1.14:1.05,fov:low?56:53,
    angle:low?35:thrust?31:chop?44:40,room:.36,
    side:screenSide(p,t,dir),paired:true,mv
  });
}
// 打在鐵布衫上：他一動也不動，低一點從主角背後看上去
function wallCam(p, t, dir) { const f = fwd(dir), r = rgt(dir), q0 = p.pelvis(), g = groundH(q0[0], q0[2]), L = [1, -1].map(s => [q0[0] - f[0] * 1.9 + r[0] * .9 * s, g + 1.0, q0[2] - f[2] * 1.9 + r[2] * .9 * s]), c = best(L, q0), sd = Math.sign((c[0] - q0[0]) * r[0] + (c[2] - q0[2]) * r[2]) || 1; cut(() => { const a = t.pelvis(), b = p.pelvis(), q = duoAt(b, a, mul(f, -1), r, sd, 1.95, 15); return { p: [q.P[0], g + .92, q.P[2]], t: [q.T[0], g + 1.22, q.T[2]], f: 54, foc: a, foc2: b, dof: .16 }; }, { k: 0 }); }
// 伙伴出手：跟在他斜後方衝過去，到了再繞到旁邊
const duo = (p, t, dir) => { const f = fwd(dir), r = rgt(dir), q0 = t.pelvis(), g = groundH(q0[0], q0[2]), a0 = p.pelvis(), sc = s => { const c = [a0[0] - f[0] * 1.2 + r[0] * 1.5 * s, g + 1.2, a0[2] - f[2] * 1.2 + r[2] * 1.5 * s], e = [q0[0] - f[0] * .5 + r[0] * 2.4 * s, g + 1.05, q0[2] - f[2] * .5 + r[2] * 2.4 * s]; return clear(c, [a0[0], g + 1.1, a0[2]]) + clear(e, [q0[0], g + 1, q0[2]]); }, s = sc(1) <= sc(-1) ? 1 : -1; let k = 0; return (u, dt) => { const a = p.pelvis(), b = t.pelvis(), dd = dist(a, b), w = 1 - ss(1.6, 3.0, dd); k += (w - k) * (1 - Math.exp(-(dt || .016) * 5)); const la = lerp(.78, 2.35, k) * s, bk = lerp(2.05, .25, k), e = lerp(Math.min(dd * .35, .7), Math.min(dd * .5, .6), k); return { p: [a[0] - f[0] * bk + r[0] * la, g + lerp(1.35, 1.05, k), a[2] - f[2] * bk + r[2] * la], t: [a[0] + f[0] * e, g + 1.0, a[2] + f[2] * e], f: 54, foc: a, foc2: b }; }; };
// 騰空的鏡頭：貼地仰拍 → 頂點倒掛停一拍 → 從上往下跟著掌 → 打到頭頂的特寫 → 拉遠看他跪下去
function skyCam(p, t, dir, tm) { let W_ = null; const pickW = () => { const O_ = all_().map(u => u.pw).filter(v => v !== p && v !== t && v.C.group.visible), c_ = [q[0], g + 1.1, q[2]]; let b = null, bs = 1e9; [[1, 3.5, .62, -1.1], [-1, 3.5, .62, -1.1], [1, 3.4, .62, .9], [-1, 3.4, .62, .9], [1, 2.4, .7, 2.6], [-1, 2.4, .7, 2.6], [1, 2.4, .8, -2.7], [-1, 2.4, .8, -2.7], [1, 3.0, 1.9, 0], [-1, 3.0, 1.9, 0]].forEach(([k, a, h, z], i) => { const w = [r[0] * a * k * sd + f[0] * z, h, r[2] * a * k * sd + f[2] * z], c = [q[0] + w[0], g + h, q[2] + w[2]]; let n = clear(c, c_) * 2 + clear(c, [q[0], g + 2.4, q[2]]) + occl(c, c_, O_) * 1.5 + occl(c, [q[0], g + 2.2, q[2]], O_) + (camHit(c, c_) ? 4 : 0) + (i >> 1) * .12; for (const v of O_) { const e = v.pelvis(), l = Math.hypot(e[0] - c[0], e[2] - c[2]); if (l < 1.5) n += 2.2 - l; } if (n < bs) { bs = n; b = w; } }); return b; };
  const f = fwd(dir), r = rgt(dir), q = t.pelvis(), g = groundH(q[0], q[2]), hd = t.zone('head'), s = best([1, -1].map(s => [q[0] + r[0] * 2 * s, g + 1.2, q[2] + r[2] * 2 * s]), hd), sd = Math.sign((s[0] - q[0]) * r[0] + (s[2] - q[2]) * r[2]) || 1, A = (a, h, b) => [q[0] + r[0] * a * sd + f[0] * b, g + h, q[2] + r[2] * a * sd + f[2] * b]; return {
    up: () => { const c = p.pelvis(); return { p: A(2.2, .35, -3.0), t: [c[0], c[1] + .1, c[2]], f: 58, foc: c, sr: 11 }; }, top: u => { const c = p.pelvis(), k = p.bone('handR'); return { p: [c[0] + r[0] * (2.15 - u * .3) * sd - f[0] * .9, c[1] - .55 - u * .1, c[2] + r[2] * (2.15 - u * .3) * sd - f[2] * .9], t: [c[0], c[1] - .05, c[2]], f: 56, foc: c, kl: .9, hand: .5 }; }, face: u => { const h = p.bone('head'); return { p: [h[0] - f[0] * (.92 - u * .22) + r[0] * .30 * sd, h[1] - .16, h[2] - f[2] * (.92 - u * .22) + r[2] * .30 * sd], t: [h[0], h[1] - .02, h[2]], f: 44, foc: h, dof: .25, kl: 1.55, roll: 9 * sd }; }, pov: () => { const h = t.zone('head'), k = p.palmAt('R'); return { p: [h[0] - f[0] * .03, h[1] - .055, h[2] - f[2] * .03], t: [k[0], k[1] + .04, k[2]], raw: 1, f: 66, foc: k, kl: 1.0, dof: .1, d: .5, roll: 14 * sd }; }, down: () => { const c = p.pelvis(), h = t.zone('head'); return { p: A(1.75, 1.15, 1.15), t: mix3(h, c, .42), f: 60, foc: h, foc2: c }; }, hit: u => { const h = t.zone('head'), k = .96 - u * .14; return { p: [h[0] + r[0] * k * .62 * sd - f[0] * k * .86, h[1] + .10, h[2] + r[2] * k * .62 * sd - f[2] * k * .86], t: [h[0], h[1] - .055, h[2]], f: 48, foc: h, dof: .3, d: 1.0 }; }, wide: u => { const c = t.pelvis(); W_ ||= pickW(); return { p: [q[0] + W_[0], g + W_[1] + u * .25, q[2] + W_[2]], t: [q[0], g + 1.42 - ss(.2, 1.4, u) * .5, q[2]], f: 60, foc: c }; } }; }
// ================= 地上的墨線：腳下的圈、會往哪飛、會撞到誰 =================
function drawMarks(M) { if (!B.on || !B.free || !B.cur) return; const u = B.cur, P = Pp(u), T = B.sel; if (B.home) M.ring(B.home[0], B.home[2], 3.2, .018, .22, 0); if (!T || T.hp <= 0) return; const q = Pp(T), a = (G.rt * 40) % 360 * D; M.ring(q[0], q[2], .52, .040, .85, 1, .82, a); if (u.hero && !T.down) { const y = yawTo(P, q), f = fwd(y), z = B.zone, n = z === 'chest' ? 3.2 : z === 'face' ? 1.9 : z === 'chin' ? 1.9 : 0; if (n) { const L = []; let hit = null; for (let s = .7; s < n; s += .2) { const x = q[0] + f[0] * s, zz_ = q[2] + f[2] * s, so = solidAt(x, zz_, .3), v = B.U.find(v => v !== T && v !== u && v.hp > 0 && dist(Pp(v), [x, 0, zz_]) < .55); L.push([x, zz_]); if (so || v) { hit = [x, zz_]; break; } } if (L.length > 2) M.strip(L, k => .05 * (1 - k * .5), k => .75 * (1 - k * .4), hit ? 2 : 0); if (hit) M.ring(hit[0], hit[1], .34, .035, .9, 2); B.willHit = !!hit; const e_ = L[L.length - 1], ma = mate(); if (e_ && ma && dist(Pp(ma), [e_[0], 0, e_[1]]) < 2.0) { const m = Pp(ma); M.ring(m[0], m[2], .55, .05, .95, 1, .7, -a); } } } if (u.hero && B.th) { const h = B.th; M.ring(h.x, h.z, .36, .045, 1, 1, .8, a * 1.6); } }
/** 用一次就熟一點；升了火候講一聲 */
export function ripen(k, n = 1) { const r = drill(k, n); if (r) H.toast(PNAME[k] + '・' + r, RKD[rank(k)]); return r; }
/** 火候看得見：精＝勁從背後透出去；純＝腳邊的土、旁邊的葉子跟著走；化＝自己不動，他整個人動 */
function proof(u, T, d, c, r) { if (r < 2) return; const bk = add(c, mul(d, .30)); for (let i = 0; i < 6 + r * 4; i++) { const a = R() * 6.283, s = .5 + R(); dust(bk, [d[0] * (2.6 + r) * s + Math.cos(a) * .7, Math.sin(a) * .7, d[2] * (2.6 + r) * s + Math.sin(a * 1.7) * .5], .05 + R() * .06, .35, .45, { gr: 2.4, dr: 4 }); } snd.play('thump', .35 + r * .12, { rate: .95 - r * .08 }); if (r >= 3) { const q = Pp(T); ringDust([q[0], groundH(q[0], q[2]) + .02, q[2]], .4, 10 + r * 7, 3 + r, .4); gust({ p: bk, d, v: 16 + r * 4, r: .5, w: .4, life: .4, rad: .8 }); W.uWind.value = Math.max(W.uWind.value, 5 + r); run((function* () { for (let a = 0; a < .9; a += E.rd) { W.uWind.value = lerp(W.uWind.value, 1, .06); yield { r: 0 }; } W.uWind.value = 1; })()); } }
