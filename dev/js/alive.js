// 活人的樣子：眼睛會看人、會飄開、想事情；講話時眉毛頭跟著語氣走，一句話裡會變；聽的人會有反應；沒事的時候也不是同一張臉。每個人個性不同
import { D, clamp, lerp, ss, sub, qc, qr } from './m.js'; import { E, G, R } from './core.js';
const C_ = { amp: 1, nod: 1, away: .3, bl: 1, tilt: 1, q: 1, mood: ['n', 'n', 'bo', 'cu', 'sq'] };
/** amp 表情大小、nod 點頭晃頭、away 眼神會不會飄開、tilt 歪頭、q 動得快慢、mood 沒事時會有的臉 */
const TM = {
  boy: { amp: .85, nod: .7, away: .42, tilt: .9, q: .9, mood: ['n', 'n', 'press', 'bi', 'lick', 'far'] }, kid: { amp: 1.1, nod: 1, away: .45, tilt: 1.5, q: 1.2, mood: ['n', 'bo', 'bi', 'lick', 'far'] },
  lai: { amp: 1.55, nod: 1.5, away: .25, tilt: 1.6, q: 1.35, mood: ['cu', 'grin', 'as', 'sm', 'bo', 'pout'] }, master: { amp: .55, nod: .55, away: .16, tilt: .7, q: .55, mood: ['n', 'cu', 'sq', 'soft', 'n'] },
  he: { amp: 1.25, nod: 1.2, away: .25, tilt: 1.2, q: 1.1, mood: ['cu', 'bo', 'sq', 'bi', 'n'] }, man: { amp: 1.4, nod: 1.3, away: .22, tilt: 1.7, q: 1.25, mood: ['sm', 'as', 'cu', 'bo', 'sneer'] }, chief: { amp: .8, nod: .8, away: .3, tilt: .5, q: .7, mood: ['fu', 'press', 'n', 'sq'] },
  woman: { amp: .95, nod: 1, away: .4, tilt: 1.1, q: 1, mood: ['n', 'cu', 'bi', 'far'] }, f3: { amp: .9, nod: .6, away: .08, tilt: .8, q: .6, mood: ['fu', 'sneer', 'n', 'sm'] }, f2: { amp: 1.1, nod: .8, away: .12, tilt: 1, q: .9, mood: ['sneer', 'fu', 'sm'] } };
const M_ = { n: {}, bo: { bo: .42, bi: .15 }, bi: { bi: .40 }, cu: { cu: .32, ck: .18 }, sq: { sq: .32, ck: .12 }, press: { ll: -.45, ur: -.35, cr: .25 }, lick: { ll: -.55, jw: .05, cu: .08 }, far: { bo: .12, lid: .06 }, grin: { cu: .55, co: .35, ck: .4 }, as: { as: .65, sm: .15 }, sm: { sm: .55, cu: .18 }, pout: { cr: .6, co: -.3 }, soft: { cu: .24, ck: .16, sq: .1 }, fu: { fu: .38, bi: -.2 }, sneer: { nw: .3, sm: .4, ur: .18 } };
const GR = {}; for (const [g, L] of Object.entries({ joy: 'joy laugh grin smile soft smirk proud wink tease beam giggle cackle smug content relief moved', fear: 'dread panic worry beg weep scream shock gasp cry plead quiver', mad: 'fierce angry glare rage snarl sneer yell roar evil stern disgust stare', sad: 'sad regret sigh tired frust bored humble', pain: 'pain ouch wince grit strain grimace' })) for (const k of L.split(' ')) GR[k] = g;
const V_ = {   // 一句話裡，換到下一小段時的小變化：[臉, 頭(左右,上下,歪), 眼神]
  joy: [[{ bo: .40, ck: .15 }, [0, -4, 3]], [{ as: .55, sm: .25 }, [5, 0, -5]], [{ sq: .35, cu: .15 }, [-3, 3, 4]], [{ sm: .5, bo: .15 }, [0, -3, -4]], [{ co: .2, ur: .2, bi: .2 }, [4, 2, 0]]],
  fear: [[{ bi: .3, wd: .25 }, [6, 0, 2], [.7, 0]], [{ cr: .4, fu: .2 }, [-6, 3, -2], [-.7, -.1]], [{ wd: .35, jw: .06 }, [0, -3, 0]], [{ co: .3, ll: .3 }, [4, 4, 0], [.3, -.6]]],
  mad: [[{ bi: -.25, nw: .3 }, [0, 5, 0]], [{ fu: .25, ur: .2 }, [-5, 2, 2]], [{ bo: .4, wd: .2 }, [4, -4, -2]], [{ sq: .35, ll: -.2 }, [0, 3, 3]]],
  sad: [[{ bi: .25, lid: .15 }, [-4, 5, 0], [-.2, -.6]], [{ cr: .35 }, [3, 3, 3], [.5, -.4]], [{ bi: .15, bo: .1 }, [0, -2, 0]], [{ lid: .25, ll: -.25 }, [0, 6, -3], [0, -.7]]],
  pain: [[{ sq: .3, nw: .3 }, [4, 3, 3]], [{ co: .3, ur: .2 }, [-5, 0, -4]], [{ bi: .3 }, [0, -4, 0]]],
  n: [[{ bo: .34, bi: .14 }, [0, -3, 0]], [{ as: .55 }, [4, 0, -4]], [{ fu: .22, sq: .15 }, [-3, 3, 2]], [{ cu: .26, ck: .12 }, [3, 1, 3]], [{ bi: .32 }, [0, 2, -2]], [{ ll: -.25, bo: .15 }, [-4, -2, 0]]] };
const pickn = (L, o) => { let i = Math.floor(R() * L.length); if (L.length > 1 && i === o) i = (i + 1) % L.length; return i; };
// 句子轉折。台詞走到哪一個字才改變態度，聽者遲半拍反應。
const accents = [
  ['看手，就晚了', '晚了', 'teach'], ['肩膀先動', '肩膀', 'teach'],
  ['這四文，你要記一輩子', '但是', 'kind'], ['你練這個，是要報仇', '報仇', 'probe'],
  ['茶涼了', '沒事', 'hide'], ['別學你爹', '你爹', 'alarm'],
  ['襖子都破了', '我補', 'kind'], ['不知道你還去', '還去', 'probe'],
  ['擦破皮', '擦破皮', 'hide'], ['四文錢，你來', '四文錢', 'alarm'],
  ['他幫的是我', '是我', 'resolve'], ['大家一起去', '一起', 'resolve'],
  ['手給我看', '又破了', 'kind'], ['沒有。打死我也沒有', '打死', 'resolve'],
  ['你打得過嗎', '過嗎', 'probe'], ['謝了', '謝了', 'hide']
];
export function accent(text) {
  const cue = accents.find(([key]) => text.includes(key));
  if (!cue) return null;
  return { time:clamp(text.indexOf(cue[1])/text.length,.18,.69), kind:cue[2] };
}
export const AV = { l: null };
/** 有人開口：w 誰、t 台詞、T 這句大概講多久 */
export function speak(w, t, T) {
  if (!w) { AV.l = null; return; } const S = []; let n = 0, buf = ''; for (const c of t) { buf += c; if (/[，。！？…—、\n]/.test(c)) { if (buf.replace(/[，。！？…—、\n]/g, '').length || /…/.test(buf)) { S.push(buf); buf = ''; } else if (S.length) { S[S.length - 1] += buf; buf = ''; } } } if (buf) S.push(buf); const W = S.map(s => Math.max(1.5, s.replace(/[，。！？…—、\n]/g, '').length + (/…/.test(s) ? 3 : 0) + (/[。！？]/.test(s) ? 1.5 : .6))), tot = W.reduce((a, b) => a + b, 0); let a = 0; const L = S.map((s, i) => { const r = { s, a: a / tot * T, q: /？/.test(s), x: /！/.test(s), d: /…|—/.test(s) && s.replace(/[，。！？…—、\n]/g, '').length < 4 }; a += W[i]; return r; }); let to = null, bd = 6; const h = w.head?.(); if (h) for (const p of E.L) if (p !== w && p.on && p.C.group.visible) { const q = p.head(), dd = Math.hypot(q[0] - h[0], q[1] - h[1], q[2] - h[2]) - (p.k === 'boy' || p.C.key === 'boy' || p.C.key === 'kid' ? 1.5 : 0); if (dd < bd) { bd = dd; to = p; } } if (w.look?.r && w.look.on && w.look !== w) to = w.look;
  AV.l = { w, to, L, i: -1, t: 0, T, cue:accent(t) };
}
export const hush = () => { if (AV.l) AV.l.t = Math.max(AV.l.t, AV.l.T); };
const st = p => p.al || (p.al = { g: [0, 0], ns: 0, sc: [0, 0], hx: [0, 0, 0], ht: [0, 0, 0], ad: {}, md: 0, mt: 1 + R() * 4, lv: -1, nod: 0, na: 0, li: -1, sh: 0 });
export function tickLine(d) { const l = AV.l; if (!l) return; l.t += d; while (l.i + 1 < l.L.length && l.t >= l.L[l.i + 1].a) l.i++; if (l.t > l.T + 14) AV.l = null; }
export function alive(p, d) {
  const F = p.C.face; if (!F || d < 0) return; const s = st(p), tm = { ...C_, ...(TM[p.C.key] || {}) }, l = AV.l, mode = document.body.dataset.m, talk = !!l && (mode === 'talk' || mode === 'cine'), me = talk && l.w === p, near_ = talk && !me && p.on && dist2(p, l.w) < 36, gr = GR[F.to] || 'n', am = tm.amp; s.ns -= d; let ad = {}, gz = null, hd = [0, 0, 0];
  if (F.to === 'doze' || p.ko) { s.pose = null; F.ad = null; F.g = [0, 0]; p.hx = null; return; }
  if (me) {   // 講話的人：一小段一小段換
    const live = l.t < l.T + .1, k = l.i; if (k !== s.li || s.lw !== l) { s.li = k; s.lw = l; const V = V_[gr], i = s.vi = pickn(V, s.vi), sg = l.L[Math.max(0, k)] || {}; s.cur = V[i]; s.side = R() < .5 ? -1 : 1; s.gz = sg.d ? [.55 * s.side, gr === 'sad' ? -.6 : R() < .5 ? .45 : -.5] : k === 0 && l.L.length > 1 && R() < tm.away * 1.6 ? [.6 * s.side, R() < .4 ? .35 : -.35] : R() < tm.away ? [.5 * s.side, -.25] : null; s.gt = sg.d ? 1.1 : .55 + R() * .5; s.pk = 1; if (sg.x) s.na = -1.3; else if (!sg.d && R() < .55) s.na = 1; s.nt = 0; }
    s.gt -= d; const e = live ? 1 : .35, sg = l.L[Math.max(0, k)] || {}, c = s.cur || V_.n[0]; for (const q in c[0]) ad[q] = c[0][q] * am * e; if (sg.q) { ad.bo = (ad.bo || 0) + .30 * am * e; ad.as = (ad.as || 0) + .25 * am * e; hd[2] += 3.5 * s.side * tm.tilt; } if (sg.x) { ad.wd = (ad.wd || 0) + .18 * am * e; ad.bo = (ad.bo || 0) + .15 * am * e; } if (sg.d) { ad.lid = (ad.lid || 0) + .10; ad.ll = (ad.ll || 0) - .2; }
    hd = [hd[0] + c[1][0] * s.side * tm.nod * e, hd[1] + c[1][1] * tm.nod * e, hd[2] + c[1][2] * s.side * tm.tilt * e]; gz = s.gt > 0 ? s.gz || c[2] && [c[2][0] * s.side, c[2][1]] : null; const jl = F.jl || 0; if (live && F.lv) { ad.bo = (ad.bo || 0) + jl * .30 * am; hd[1] += -jl * 3.2 * tm.nod; }
  } else if (near_) {   // 聽的人：看著他，偶爾點頭、挑眉、往下看；被影響一點
    const o = GR[l.w.C.face.to] || 'n', k = l.i; if (k !== s.li || s.lw !== l) { s.li = k; s.lw = l; s.side = R() < .5 ? -1 : 1; const r = R(), last = k > 0 ? l.L[k - 1] : {}, you = l.to === p; s.re = you && last.q ? { bo: .45, bi: .15 } : r < .20 ? { bo: .35 } : r < .36 ? { as: .5 } : r < .50 ? { sq: .25, fu: .15 } : r < .64 ? { cu: .25 } : r < .74 ? { ll: -.35, ur: -.2 } : {}; if (you && R() < .45 && o !== 'fear') s.na = .8; s.gz = R() < tm.away * .6 ? [.45 * s.side, -.45] : null; s.gt = .5 + R() * .8; s.ti = R() < .4 ? 4 * s.side : 0; }
    s.gt -= d; for (const q in s.re) ad[q] = s.re[q] * am * .8; const mi = { joy: { cu: .22, ck: .12 }, fear: { bi: .28, wd: .10 }, mad: { fu: .16, sq: .1 }, sad: { bi: .2, cu: -.12 }, pain: { bi: .25, sq: .2 }, n: {} }[o]; if (gr === 'n') for (const q in mi) ad[q] = (ad[q] || 0) + mi[q] * am; gz = s.gt > 0 ? s.gz : null; hd[2] += (s.ti || 0) * tm.tilt;
  } else if (mode !== 'fight' && mode !== 'battle') {   // 沒事：臉也會慢慢變
    s.mt -= d; if (s.mt < 0) { s.mt = (2.6 + R() * 4.5) / tm.q; s.md = pickn(tm.mood, s.md); s.side = R() < .5 ? -1 : 1; s.gz = R() < .5 ? [(.35 + R() * .5) * s.side, (R() - .55) * .6] : null; s.gt = .6 + R() * 1.4; s.ti = R() < .35 ? (3 + R() * 3) * s.side : 0; } s.gt -= d; const m = M_[tm.mood[s.md] || 'n']; if (gr === 'n') { for (const q in m) ad[q] = m[q] * am * .9; hd[2] += (s.ti || 0) * tm.tilt * .6; } gz = s.gt > 0 ? s.gz : null; if (gz) hd[0] += gz[0] * 7;
  } else s.gz = null;
  // 先換眼神，才輪到下巴、肩與胸口。只對真正的聽者做反應。
  let lean=0, shrug=0, turn=0, curl=0;
  if (talk && (me || p === l.to) && l.t < l.T+.28) {
    const i = Math.max(0,l.i), phrase = l.L[i], cue = l.cue;
    const x = l.t - (cue ? cue.time*l.T : phrase?.a || 0) - (me ? 0 : .18);
    const k = ss(-.08,.19,x)*(1-ss(.28,.84,x))*(1-ss(l.T-.04,l.T+.28,l.t));
    const sign = p.k === 'boy' ? -1 : 1;
    const mood = cue?.kind || (phrase?.x ? 'alarm' : phrase?.q ? 'probe' : phrase?.d ? 'hide' : '');
    if (k && mood) {
      const down = mood === 'hide' || (!me && ['alarm','kind','probe'].includes(mood));
      const force = mood === 'alarm' || mood === 'resolve';
      if (down) {
        gz = [sign*.21*k, .54*k]; hd[1] += 6*k; hd[0] += sign*4*k;
        ad.lid = (ad.lid || 0)+.21*k; ad.bi = (ad.bi || 0)+.19*k;
      } else {
        gz = [0,0]; hd[1] -= (me && force ? 3 : 1.6)*k;
        ad[me && force ? 'fu':'bo'] = (me && force ? .38 : .26)*k;
        if (!me) ad.wd = .22*k;
      }
      lean = k * (me ? force ? 4.2 : mood === 'probe' ? 3 : 1.8 : force ? -2.8 : 1.3);
      shrug = k * (force ? 3.6 : down ? -2.4 : 1.35);
      turn = k * sign * (down ? 3.4 : -1.6);
      curl = k * (force || down ? .17 : -.07);
    }
  }
  const pose = s.pose ||= [0,0,0,0];
  const lag = 1-Math.exp(-d*10);
  for (const [i,v] of [lean,shrug,turn,curl].entries()) pose[i] += (v-pose[i])*lag;
  if (p.m?.n === 'o_slip') {
    // 讓刀時不隨環境四處張望。刀落後才鬆眉、垂目。
    const release = ss(2.42,2.94,p.m.t);
    gz = [0,.24*release]; hd = [0,-2+5*release,0];
    ad = {lid:.18+.12*release, sq:.12*(1-release), cu:.10*release};
    if (!release) F.bl = Math.max(F.bl,.23);
  }
  // 眼睛往哪裡看
  let tx = 0, ty = 0; const T = me ? l.to : near_ ? l.w : p.look, L_ = T ? typeof T === 'function' ? T() : T.r ? T.head() : T : null; if (L_) { const h = p.bone('head'), v = qr(qc(p.r.Q[p.r.ix.head]), sub(L_, [h[0], h[1] + .06, h[2]])), y = Math.atan2(v[0], v[2]) / D, q = Math.atan2(v[1], Math.hypot(v[0], v[2])) / D; if (Math.abs(y) < 75) { tx = clamp(y / 24, -.95, .95); ty = clamp(q / 20, -.7, .7); } }
  if (gz) { tx = clamp(tx * .3 + gz[0], -1, 1); ty = clamp(ty * .3 + gz[1], -.8, .7); } if (s.ns < 0) { s.ns = (.45 + R() * 1.6) / tm.q; s.sc = [(R() - .5) * .20, (R() - .5) * .10]; } tx += s.sc[0]; ty += s.sc[1]; if (Math.hypot(tx - s.g[0], ty - s.g[1]) > .55 && !s.jp) { s.jp = 1; if (R() < .6) F.bl = Math.min(F.bl, 0); } else if (Math.hypot(tx - s.g[0], ty - s.g[1]) < .2) s.jp = 0; const kg = 1 - Math.exp(-d * 30); s.g[0] += (tx - s.g[0]) * kg; s.g[1] += (ty - s.g[1]) * kg; if (ty < -.3) ad.lid = (ad.lid || 0) + .16; F.g = s.g;
  // 點頭、頭的小動作
  if (s.na) { s.nt = (s.nt || 0) + d * tm.q; const u = s.nt / .62; if (u >= 1) { s.na = 0; s.nt = 0; } else hd[1] += Math.sin(u * Math.PI) * 6.5 * s.na * tm.nod; } const kh = 1 - Math.exp(-d * 5.5 * tm.q); for (let i = 0; i < 3; i++) s.hx[i] += (clamp(hd[i], -12, 12) - s.hx[i]) * kh; const gate = (p.m && !p.idling && !/^(n_|b_|l_|k_|h_idle)/.test(p.m.n || '')) ? .25 : 1; s.gt_ = lerp(s.gt_ ?? 1, gate, kh); p.hx = s.hx.map(v => v * s.gt_); F.ad = ad; F.bq = tm.bl;
}
const dist2 = (a, b) => { const x = a.p0 || a.bone('pelvis'), y = b.p0 || b.bone('pelvis'); return (x[0] - y[0]) ** 2 + (x[2] - y[2]) ** 2; };
