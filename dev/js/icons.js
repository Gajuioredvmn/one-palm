// 東西的圖：Blender 做成立體的，打光拍下來（icons3d.py）
const BASE = () => (window.__base || 'assets/') + 'ui/';
export const art = k => (window.__ui && window.__ui[k]) || BASE() + k + '.webp', img = (k, c = '') => `<img class="ic ${c}" src="${art(k)}" alt="" draggable="false">`, icon = img;
// 先抓好，翻開的時候才不會一張一張冒出來
export const preload = () => { for (const k of ['bun', 'wine', 'herb', 'rope', 'band', 'rag', 'coat', 'wrap', 'iron', 'straw', 'cloth', 'page', 'nut', 'charm', 'mirror', 'rice', 'sprig', 'money', '_bar', '_div', '_tray', '_ink', '_blot', '_gold', '_jade', '_cloth', 'b_boy', 'b_coat', 'b_lai']) { const i = new Image(); i.src = art(k); (preload.L ||= []).push(i); } };
