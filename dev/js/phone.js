// 手機上的大小事：螢幕不要自己暗掉、切出去再回來先停住、返回鍵不要一按就離開、畫面被系統收走就從存檔接回來
import { G, E, TEST, $, snd } from './core.js'; import { S, save } from './data.js';
const body = document.body, IOS = /iP(hone|ad|od)/.test(navigator.userAgent) || navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1, TOP = (() => { try { return window.top === window; } catch (_) { return false; } })();
let lock = null; const wake = async () => { try { if (!document.hidden && navigator.wakeLock && (!lock || lock.released)) lock = await navigator.wakeLock.request('screen'); } catch (_) { } };
// ---- 切出去再回來：整個停住，點一下才繼續（剛好也讓 iPhone 的聲音醒過來）----
let out = 0, held = 0; const hold = () => { if (held || G.pause || G.end || !body.dataset.go) return; held = 1; G.pause = 1; $('#rest').className = 'on'; }, back = () => { if (!held) return; held = 0; G.pause = 0; $('#rest').className = ''; snd.start(); wake(); };
// 直著玩的遊戲：手機橫過來就先停住，轉回來自己接著走
const LAND = matchMedia('(orientation:landscape) and (max-height:500px) and (pointer:coarse)'); let tn = 0; const turn = () => { const on = LAND.matches; $('#turn').className = on ? 'on' : ''; if (on) { if (!held && !G.pause && body.dataset.go) { hold(); tn = held; } } else if (tn) { tn = 0; back(); } };
export const resting = () => held;
function vis() { if (document.hidden) { out = performance.now(); if (body.dataset.go && body.dataset.m === 'roam' && S.st > 0) save(); hold(); snd.c?.suspend().catch(() => { }); } else { if (held && performance.now() - out < 350) back(); if (!held) { snd.c?.resume().catch(() => { }); wake(); } } }
// ---- 返回鍵：第一下只提醒 ----
let arm = 0, tip = 0; const trap = () => { try { history.pushState({ g: 1 }, ''); } catch (_) { } }; function pop() { if (E.gearClose?.()) { trap(); return; } if (performance.now() - arm < 2200) { history.back(); return; } arm = performance.now(); trap(); const n = $('#note'); n.textContent = '再按一次返回就離開（進度有存）'; n.className = 'on'; clearTimeout(tip); tip = setTimeout(() => { n.className = ''; }, 2000); }
/** 出事了（畫面被收走、程式出錯）：從存檔接回來。連續三次還是不行才停下來講 */
export function again(why) { if (TEST) return; let n = 0; try { n = +(sessionStorage.again || 0) + 1; sessionStorage.again = n; } catch (_) { n = 9; } const L = $('#load'), go = () => location.reload(); L.className = 'on'; L.innerHTML = `<p>${why}</p><div class="go" style="display:flex"><button>接著玩</button></div>`; L.querySelector('button').addEventListener('click', go); if (n <= 3 && !document.hidden) setTimeout(go, 900); }
/** 剛剛是自己重新開的？是的話直接接著玩 */
export const resumed = () => { try { return +(sessionStorage.again || 0) > 0 && +(sessionStorage.again || 0) <= 3; } catch (_) { return false; } };
export function calm() { setTimeout(() => { try { sessionStorage.removeItem('again'); } catch (_) { } }, 60000); }
export function begin() { body.dataset.go = 1; wake(); if (TOP && !TEST) { trap(); addEventListener('popstate', pop); } calm(); }
export function init() {
  document.addEventListener('visibilitychange', vis); addEventListener('pagehide', () => { if (body.dataset.go && body.dataset.m === 'roam' && S.st > 0) save(); }); $('#rest').addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); back(); });
  if (snd.c) snd.c.onstatechange = () => { if (snd.c.state === 'interrupted' && !document.hidden) hold(); };   // iPhone 來電、鬧鐘
  if (IOS) { body.classList.add('ios'); document.addEventListener('touchstart', e => { const x = e.touches[0].clientX; if ((x < 24 || x > innerWidth - 24) && !e.target.closest('button,#res,#menu,#opt')) e.preventDefault(); }, { passive: false }); }   // 推搖桿推到邊邊，不要變成「上一頁」
  addEventListener('pointerdown', () => { if (snd.c && snd.c.state !== 'running' && !held) snd.start(); }, true);
  document.addEventListener('contextmenu', e => e.preventDefault()); LAND.addEventListener?.('change', turn); turn();
}
