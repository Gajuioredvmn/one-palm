// 設定：配樂、配音、音效、震動、整個靜音。跟進度分開記，從頭開始也不會跑掉
const KEY = 'onepalm-opt'; export const OPT = { all: 1, mu: 1, vo: 1, fx: 1, vb: 1 }; try { Object.assign(OPT, JSON.parse(localStorage.getItem(KEY)) || {}); } catch (_) { }
export const setOpt = (k, v) => { OPT[k] = v; try { localStorage.setItem(KEY, JSON.stringify(OPT)); } catch (_) { } };
