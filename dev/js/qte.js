// 緊要關頭：時間慢下來，照著畫面上的筆劃滑一下、按一下、連著按。不按就不會過，絕不替玩家按
import { E, snd, slow, buzz, $ } from './core.js'; import { clamp, lerp } from './m.js';
let el = null; const make = () => { el = document.createElement('div'); el.id = 'qt'; el.innerHTML = `<svg viewBox="-110 -190 220 380"><g class="ar"><path class="a1" d="M-7,-62 C-10,-92 -9,-124 -6,-150 C-3,-153 4,-153 7,-150 C9,-122 9,-92 6,-62 C2,-59 -4,-59 -7,-62Z"/><path class="a2" d="M-1,-182 C-12,-164 -26,-147 -43,-136 C-46,-133 -42,-127 -38,-128 C-24,-134 -10,-145 1,-160 C12,-146 24,-136 39,-129 C44,-128 46,-134 43,-137 C28,-147 14,-163 5,-181 C3,-184 1,-184 -1,-182Z"/><path class="a3" d="M-12,-70 C-13,-96 -13,-118 -11,-138 M12,-72 C13,-98 13,-120 11,-140"/></g><circle class="b" r="52"/><circle class="rp" r="50"/><circle class="rp p2" r="50"/><circle class="t0" r="58"/><circle class="t" r="58" pathLength="100"/><text y="3"></text></svg><p></p>`; $('#ui').append(el); return el; };
let got = null, n = 0, want = ''; const P = new Map();
const dn = e => { if (!want || e.target.closest?.('#snd')) return; P.set(e.pointerId, [e.clientX, e.clientY]); n++; if (want === 'tap' || want === 'mash') { got = 1; hit(); } }, mv = e => { const p = P.get(e.pointerId); if (!p || !want) return; const dy = e.clientY - p[1], dx = e.clientX - p[0]; if (Math.abs(dy) < 26 || Math.abs(dy) < Math.abs(dx) * .8) return; const k = dy < 0 ? 'up' : 'down'; if (want === k) got = 1; else if (want === 'up' || want === 'down') { no(); P.set(e.pointerId, [e.clientX, e.clientY]); } }, up = e => { P.delete(e.pointerId); };
const key = e => { if (e.repeat || !want) return; const k = { ArrowUp: 'up', KeyW: 'up', ArrowDown: 'down', KeyS: 'down' }[e.code]; if (k ? want === k : (want === 'tap' || want === 'mash') && /Space|Enter|KeyJ|KeyK/.test(e.code)) { got = 1; hit(); } };
const re = c => { el.classList.remove(c); void el.offsetWidth; el.classList.add(c); }, hit = () => { if (el) re('hit'); }, no = () => { if (el) { re('no'); snd.play('tick', .5, { rate: .6 }); } };
addEventListener('pointerdown', dn, true); addEventListener('pointermove', mv, true); addEventListener('pointerup', up, true); addEventListener('pointercancel', up, true); addEventListener('keydown', key, true);
const show = (k, o) => { el || make(); el.className = 'on k-' + k; el.querySelector('text').textContent = o.w; el.querySelector('p').textContent = o.t; got = null; n = 0; want = k; E.qn = (E.qn || 0) + 1; P.clear(); ring(1); }, ring = u => { el.querySelector('.t').style.strokeDashoffset = 100 * (1 - clamp(u)); };
const hide = ok => { want = ''; P.clear(); el.className = ok ? 'on ok' : ok === 0 ? 'on bad' : ''; const e = el; setTimeout(() => { if (!want) e.className = ''; }, 260); };
/** 一次：k＝up 往上滑、down 往下滑、tap 按。T 秒內沒做就回傳 0；時間慢到 o.slow */
export function* ask(k, o) {
  show(k, o); const T = o.T || 2.4, s0 = o.slow ?? .05; slow(s0, o.sk ?? 26); snd.play('gather', .35, { rate: 1.2 }); let h = 0, ok = 0; for (let a = 0; ; a += E.rd) { if (got) { ok = 1; break; } if (E.auto && a > .45 && !E.noQ) { ok = 1; break; } if (a >= T) break; ring(1 - a / T); if ((h -= E.rd) < 0) { h = lerp(.62, .34, a / T); snd.play('heart', .55 + a / T * .5); buzz(8); } o.each?.(a / T); yield { r: 0 }; }
  hide(ok); if (ok) { snd.play('whoosh', .7); buzz(20); } slow(o.out ?? 1, 30); return ok; }
/** 連著按：每按一下多一點，不按就慢慢滑回去。沒有時間限制，一直等 */
export function* mash(o) {
  show('mash', o); ring(0); let p = 0, h = 0, q = 0, wt = 0; const N = o.n || 6; while (p < 1) { if (E.auto && !E.noQ && (q += E.rd) > .16) { q = 0; got = 1; } if (got) { got = null; p = Math.min(1, p + 1 / N); wt = 0; o.hit?.(p); buzz(16); } else { wt += E.rd; if (wt > .55) p = Math.max(0, p - E.rd * (o.back ?? .10)); } if ((h -= E.rd) < 0) { h = lerp(1.0, .5, p); snd.play('heart', .6 + p * .5); } ring(p); o.each?.(p, wt); yield { r: 0 }; }
  hide(1); return 1; }
export const off = () => { if (el && want) hide(); };
E.qte = () => want; E.qteDo = () => { got = 1; };
