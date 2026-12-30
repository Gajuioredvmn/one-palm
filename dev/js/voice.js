// 配音：一段一段的錄音接成幾個檔，背景先載好；要講哪一句就切那一段出來。嘴巴跟著音量動，配樂自動讓開
import { E, BASE, snd } from './core.js'; import { get } from './net.js'; import { OPT } from './opt.js';
export class Voice {
  constructor(ix) { this.ix = ix.L || {}; this.parts = ix.parts || []; this.raw = []; this.dec = new Map(); this.by = {}; for (const k in this.ix) { const [w, t] = k.split('|'); (this.by[t] ||= []).push(k); } this.cur = null; this.bk = null; }
  async load() { for (let i = 0; i < this.parts.length; i++) if (!this.raw[i]) try { this.raw[i] = await get(BASE + this.parts[i], 'arrayBuffer', { soft: 40 }); } catch (e) { console.warn(e.message); } }
  key(w, t) { const k = w + '|' + t; if (this.ix[k]) return k; const L = this.by[t]; return L ? L[Math.floor(Math.random() * L.length)] : null; }
  has(w, t) { const k = this.key(w, t); return k && this.raw[this.ix[k][0]] ? this.ix[k] : null; }
  async buf(k) { let b = this.dec.get(k); if (b) return b; const [p, o, n] = this.ix[k]; b = await snd.c.decodeAudioData(this.raw[p].slice(o, o + n)); this.dec.set(k, b); if (this.dec.size > 40) this.dec.delete(this.dec.keys().next().value); return b; }
  out() { if (this.g) return this.g; const c = snd.c; this.g = c.createGain(); this.g.gain.value = 1.25; this.g.connect(snd.m); const w = c.createGain(); w.gain.value = .16; this.g.connect(w); if (snd.rv) w.connect(snd.rv); return this.g; }
  go(k, o = {}) { const e = this.ix[k], v = { k, dur: e[3] / (o.rate || 1), env: e[4], t0: 0, on: 1, bark: o.bark }; this.buf(k).then(b => { if (!v.on) return; const c = snd.c, s = c.createBufferSource(), g = c.createGain(); s.buffer = b; s.playbackRate.value = o.rate || 1; g.gain.value = o.v ?? 1; s.connect(g); g.connect(this.out()); s.start(); v.s = s; v.g = g; v.t0 = c.currentTime; v.rate = o.rate || 1; s.onended = () => { v.end = 1; }; }).catch(() => { v.end = 1; }); return v; }
  /** 對話、旁白：前一句還在講就先收掉。回傳 {dur}；沒有錄音或靜音就回傳 null */
  say(w, t) { this.stop(); if (snd.dead || !OPT.vo || !snd.c || !snd.on || snd.c.state !== 'running') return null; const k = this.key(w, t); if (!k || !this.raw[this.ix[k][0]]) return null; if (this.bk) this.kill(this.bk, .05); const v = this.cur = this.go(k); this.duck(1); return v; }
  /** 路上、打鬥裡的喊話：不搶正在講的對話 */
  bark(w, t, o = {}) { if (snd.dead || !OPT.vo || !snd.c || !snd.on || snd.c.state !== 'running' || this.cur && !this.done(this.cur)) return null; const k = this.key(w, t); if (!k || !this.raw[this.ix[k][0]]) return null; if (this.bk && !this.done(this.bk)) { if (o.low) return null; this.kill(this.bk, .04); } return this.bk = this.go(k, { ...o, bark: 1 }); }
  done(v) { return !v || v.end || v.t0 && snd.c.currentTime - v.t0 > v.dur + .05; }
  kill(v, t) { v.on = 0; if (v.s) { const c = snd.c; v.g.gain.setTargetAtTime(0, c.currentTime, t / 3); try { v.s.stop(c.currentTime + t * 2); } catch (_) { } } v.end = 1; }
  stop(t = .07) { if (this.cur) { if (!this.done(this.cur)) this.kill(this.cur, t); this.cur = null; } this.duck(0); }
  hush() { for (const v of [this.cur, this.bk]) if (v && !this.done(v)) this.kill(v, .02); this.cur = this.bk = null; }
  /** 現在這一刻講得多大聲（0～1），給嘴巴用；講完回傳 -1 */
  level(v) { if (!v || v.end) return -1; if (!v.t0) return 0; const x = (snd.c.currentTime - v.t0) * (v.rate || 1) * 20; if (x >= v.env.length) return -1; const i = Math.floor(x), a = v.env.charCodeAt(i) - 48, b = (v.env.charCodeAt(i + 1) || 48) - 48; return (a + (b - a) * (x - i)) / 40; }
  duck(v) { const b = E.music?.bus; if (!b || !E.music.on) return; b.gain.cancelScheduledValues(snd.c.currentTime); b.gain.setTargetAtTime(v ? .42 : 1, snd.c.currentTime, v ? .12 : .5); }
}
