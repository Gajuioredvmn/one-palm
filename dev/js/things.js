// 打鬥時旁邊的東西：站在它旁邊出手，腳一震把它震起來，再一掌打出去
import * as THREE from 'three'; import { E, R, RF, snd, chips, dust, puff, surfH, cx, ROCK, solidAt, groundH } from './core.js'; import { prop, place } from './props.js'; import { qa, qm, add, mul, mix3 } from './m.js';
export const TH = { stool: { n: '板凳', r: .20, h: .46, c: .23, dmg: 1.0, snd: 'tock2' }, jar: { n: '酒罈', r: .20, h: .48, c: .24, dmg: 1.05, snd: 'stone', wet: 1 }, bucket: { n: '水桶', r: .18, h: .36, c: .18, dmg: .95, snd: 'tock2', wet: 1 }, rock: { n: '石塊', r: .20, h: .24, c: .09, dmg: 1.25, snd: 'stone' }, log: { n: '木頭', r: .19, h: .34, c: .17, dmg: 1.1, snd: 'tock2' } };
// [種類, 相對路中心 x, z, 轉幾度]
const LIST = [
  ['jar', -4.2, -26.2, 0], ['bucket', -5.0, -29.4, 40], ['stool', -3.4, -32.4, 70], ['stool', -.4, -32.9, 10],
  ['rock', 1.9, -5.6, 0], ['log', -2.4, -1.4, 30], ['rock', -2.6, -6.6, 120],
  ['log', -3.4, 30.6, 0], ['rock', 3.2, 35.8, 60], ['jar', 2.6, 29.8, 0], ['bucket', -3.0, 36.4, 0],
  ['rock', 3.0, 67.6, 0], ['log', -3.4, 69.2, 80], ['rock', -2.4, 74.0, 200], ['bucket', 3.6, 73.2, 0],
  ['jar', -4.2, 106.6, 0], ['stool', 4.0, 107.8, 40], ['jar', 4.6, 113.6, 0], ['stool', -4.0, 113.0, 10], ['log', 1.2, 117.4, 90] ];
export const things = [];
const lay = t => { t.p = [t.x, surfH(t.x, t.z), t.z]; t.q = qa([0, 1, 0], t.ry); place(t.m, t.p, t.q); t.m.visible = true; t.on = 1; if (!t.rk) { t.rk = [t.x, t.z, t.d.r + .02, .5]; ROCK.push(t.rk); } };
export function init() { for (const [k, x, z, a] of LIST) { const X = cx(z) + x; if (solidAt(X, z, .22)) continue; const m = prop(k, { s: things.length }); E.sc.add(m); const t = { k, d: TH[k], x: X, z, ry: a * Math.PI / 180, m, on: 0 }; things.push(t); lay(t); } }
/** 打掉的東西，人走遠了會有新的擺回來 */
export function refill(p) { for (const t of things) if (!t.on && !t.fly && Math.hypot(t.x - p[0], t.z - p[2]) > 16) lay(t); }
export const nearThing = (p, r = 1.05) => { let b = null, bd = r; for (const t of things) { if (!t.on) continue; const d = Math.hypot(t.x - p[0], t.z - p[2]); if (d < bd) { bd = d; b = t; } } return b; };
export const take = t => { t.on = 0; t.fly = 1; if (t.rk) { const i = ROCK.indexOf(t.rk); if (i >= 0) ROCK.splice(i, 1); t.rk = null; } };
/** 碎掉 */
export function smash(t, c, d) { t.fly = 0; t.m.visible = false; snd.play(t.d.snd, 1, { rate: .85 + R() * .2 }); snd.play('thump', .8); chips(c, 16, [d[0] * 1.6, 1.3, d[2] * 1.6]); chips(c, 10, [d[0] * .4, 2.0, d[2] * .4]); for (let i = 0; i < 9; i++) { const a = R() * 6.283; dust(c, [Math.cos(a) * 1.8 + d[0], Math.sin(a) * 1.5 + .4, Math.sin(a * 1.7) * 1.2 + d[2]], .05 + R() * .06, .45, .34, { gr: 2.4, dr: 4 }); } }
export const pose = (t, p, q) => place(t.m, p, qm(q, t.q));
