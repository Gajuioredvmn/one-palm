// 配樂：一首一首淡進淡出，循環點自己接
import { snd, BASE, TEST } from './core.js'; import { get } from './net.js'; import { OPT } from './opt.js';
export const TRK = { main: { f: 'm_main.mp3', g: .60 }, vil: { f: 'm_vil.mp3', g: .55 }, mount: { f: 'm_mount.mp3', g: .55 }, fight: { f: 'm_fight.mp3', g: .60 }, boss: { f: 'm_boss.mp3', g: .62 }, old: { f: 'm_old.mp3', g: .60 } };
export class Music {
  constructor(have) { this.have = have || {}; this.buf = {}; this.cur = null; this.vol = 1; this.on = !!(OPT.all && OPT.mu); }
  async raw(k) { this.r ||= {}; return this.r[k] ||= get(BASE + TRK[k].f, 'arrayBuffer', { soft: 5 }).catch(e => { this.r[k] = null; throw e; }); }
  /** 解開來的聲音很佔記憶體（一首四、五十 MB）：只留正在放的和上一首 */
  async load(k) { if (this.buf[k] || !this.have[k] || !snd.c) return this.buf[k]; const a = await this.raw(k); const b = this.buf[k] = await snd.c.decodeAudioData(a.slice(0)); this.ord = [k, ...(this.ord || []).filter(q => q !== k)]; for (const q of this.ord.splice(2)) if (this.cur?.k !== q) delete this.buf[q]; else this.ord.push(q); return b; }
  play(k, o = {}) { this.want = k; this.wo = o; if (!k) { this.fade(1.2); this.cur = null; return; } if (!this.have[k] || !snd.c) return; if (this.cur && this.cur.k === k) { this.cur.g.gain.setTargetAtTime(TRK[k].g * (o.v ?? 1), snd.c.currentTime, .5); return; } this.load(k).then(b => { if (!b || this.want !== k || this.cur && this.cur.k === k) return; const c = snd.c; this.fade(.9); const s = c.createBufferSource(), g = c.createGain(), L = this.have[k]; s.buffer = b; s.loop = true; if (L.a !== undefined) { s.loopStart = L.a; s.loopEnd = L.b; } g.gain.value = 0; g.gain.setTargetAtTime(TRK[k].g * (this.wo.v ?? 1), c.currentTime + .1, .7); s.connect(g); g.connect(this.bus ||= (() => { const m = c.createGain(); m.gain.value = this.on ? 1 : 0; m.connect(c.destination); return m; })()); s.start(0, 0); this.cur = { k, s, g }; }).catch(e => console.warn('配樂', k, e.message)); }
  fade(t) { const q = this.cur; if (!q) return; const c = snd.c; q.g.gain.cancelScheduledValues(c.currentTime); q.g.gain.setTargetAtTime(0, c.currentTime, t / 3); q.s.stop(c.currentTime + t * 2); this.cur = null; }
  stop() { const q = this.cur; if (q) { try { q.g.gain.value = 0; q.s.stop(); } catch (_) { } } this.cur = null; this.want = null; }
  mute(v) { this.on = !v; if (this.bus) this.bus.gain.setTargetAtTime(v ? 0 : 1, snd.c.currentTime, .05); }
  hush() { }
}
