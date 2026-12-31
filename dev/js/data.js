// 數值、招式熟練、物品、裝備、存檔
import { clamp } from './m.js';
export const KEY = 'one-palm-prologue-2';
export const fresh = () => ({ v: 2, st: 0, lv: 1, exp: 0, hp: 100, hpM: 100, qi: 3, qiM: 5, atk: 10, def: 4, spd: 100, eye: 5, pt: 0, money: 12, hits: 0, prof: { chest: 0, belly: 0, face: 0, chin: 0, rib: 0, shol: 0 }, known: ['clumsy', 'step', 'push', 'sink'], items: { bun: 2, wine: 0, herb: 0 }, eq: { head: 'rope', body: 'rag', hand: 'wrap', foot: 'straw', chest: 'page' }, bag: [], lai: { in: 0, lv: 1, exp: 0, hp: 90, hpM: 90, atk: 8, def: 5, spd: 88 }, bond: 0, fl: {}, sky: 0, met: {}, why: 0 });
export let S = fresh(); export const setS = s => { S = s; };
export const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (_) { } }, load = () => { try { const s = JSON.parse(localStorage.getItem(KEY)); return s && s.v === 2 ? fix(s) : null; } catch (_) { return null; } }, wipe = () => { try { localStorage.removeItem(KEY); } catch (_) { } };
// 舊的存檔少了幾格：補上
const fix = s => { const f = fresh(); s.eq = { ...f.eq, ...s.eq }; s.items = { ...f.items, ...s.items }; s.lai = { ...f.lai, ...s.lai }; for (const k in f) if (s[k] === undefined) s[k] = f[k]; return s; };
/** 從這一重到下一重要多少經驗 */
export const need = lv => 26 + lv * 22;
export const ITEM = { bun: { n: '饅頭', d: '何嫂蒸的，回一點血', hp: 38 }, wine: { n: '燒酒', d: '老賴的命，喝了回內力', qi: 3 }, herb: { n: '金創藥', d: '回很多血', hp: 80 } };
export const SLOTS = [['head', '頭'], ['chest', '懷裡'], ['body', '身'], ['hand', '手'], ['foot', '腳']];
export const EQ = {
  rope: { s: 'head', n: '麻繩', d: '搓來綁頭髮的' }, band: { s: 'head', n: '青布條', d: '頭髮不遮眼，看得清楚', eye: 3 },
  rag: { s: 'body', n: '補丁短褐', d: '穿了六年' }, coat: { s: 'body', n: '厚布襖', d: '何嫂死去的丈夫留下的', def: 3 },
  wrap: { s: 'hand', n: '纏手布', d: '練掌磨破了好幾條' }, iron: { s: 'hand', n: '鐵砂護腕', d: '沉，但是打得重', atk: 3 },
  straw: { s: 'foot', n: '草鞋', d: '自己編的' }, cloth: { s: 'foot', n: '千層底布鞋', d: '踩得穩，出手快', spd: 10 },
  page: { s: 'chest', n: '半張紙', d: '十年前風吹來的，不知道真的假的', atk: 1 }, nut: { s: 'chest', n: '老人的花生', d: '壓在碗底下，留了一顆', br: 1 }, charm: { s: 'chest', n: '平安符', d: '村裡人去廟裡求的，被搶走過', def: 2 }, mirror: { s: 'chest', n: '護心鏡', d: '老銅鏡磨的，貼著胸口藏', def: 4 }
};
/** 村口榜上的事 */
export const QUEST = { thug: { n: '打退山賊', d: '山路上攔人的，打退三夥', t: 3, ic: 'iron', r: { money: 30 } }, rice: { n: '找回村裡的米', d: '被搶走三袋，丟在山路邊。綁上紅布，村裡人會去扛', t: 3, ic: 'rice', r: { money: 24 } }, sprig: { n: '採止血草', d: '山路邊開小紅花的那種，要三株', t: 3, ic: 'sprig', r: { herb: 2 } } };
const SL = SLOTS.map(x => x[0]);
export const eqv = (k, eq = S.eq) => SL.reduce((a, s) => a + ((EQ[eq[s]] || {})[k] || 0), 0);
/** 拿到一件東西：有了就不重複 */
export const own = k => S.bag.includes(k) || SL.some(s => S.eq[s] === k), give = k => { if (own(k)) return 0; S.bag.push(k); S.fresh_ = [...(S.fresh_ || []), k]; return 1; };
export const wear = k => { const s = EQ[k].s, o = S.eq[s]; if (o === k) return null; S.eq[s] = k; S.bag = S.bag.filter(x => x !== k); if (o) S.bag.push(o); S.fresh_ = (S.fresh_ || []).filter(x => x !== k); return o; };
/** 現在身上的數字（連同穿的） */
export const stats = (eq = S.eq) => ({ hp: S.hpM, qi: S.qiM, atk: S.atk + eqv('atk', eq), def: S.def + eqv('def', eq), spd: S.spd + eqv('spd', eq), eye: S.eye + eqv('eye', eq) });
/** 自己加的點：加在哪、一點加多少、有什麼用 */
export const GROW = [['atk', '掌力', 2, '打人更痛'], ['def', '護體', 1, '挨打少扣血'], ['spd', '身法', 4, '出手更快，更好閃'], ['eye', '眼力', 1, '更好擋，不容易被看穿']];
export const grow = k => { const g = GROW.find(x => x[0] === k); if (!g || S.pt <= 0) return 0; S.pt--; S[k] += g[2]; return g[2]; };
// 學來的招：自己選，用內力。over＝護著也打得進去
export const SKILL = {
  low: { n: '仆步穿掌', q: 2, z: 'belly', d: '貼地鑽進去，刀棍擋不到，打中就倒', over: 1 }, turn: { n: '回身掌', q: 2, z: 'chest', d: '繞到背後，打他的背', over: 1 }, rise: { n: '撩天掌', q: 2, z: 'chin', d: '從下巴往上掀，人飛起來' }, inch: { n: '寸勁', q: 2, z: 'chest', d: '貼著打，護住了也沒用', over: 1, k: 1.25 }, stomp: { n: '震腳掌', q: 3, z: 'chest', d: '腳一跺，旁邊的人全站不穩' }, spin: { n: '轉身掌', q: 3, z: 'chest', d: '一個轉身，連打兩個人' }, drunk: { n: '醉步掌', q: 3, z: 'chest', d: '東倒西歪，下一刀砍不到你' } };
export const MOVE_D = { side: '閃到旁邊，橫著打他的肋骨', duck: '矮身鑽進去，打肋、打腹', chop: '劈肩膀，刀就握不住了', step: '踏兩步，把人推出去', push: '搶一步，掌送進去', sink: '馬步一沉，打肚子' };
export const skills = () => Object.keys(SKILL).filter(k => S.known.includes(k));
/** 打得多的地方，那一掌就沉：最多多三成 */
export const deft = z => 1 + Math.min(.30, (S.prof[z] || 0) * .012);
export const PNAME = { clumsy: '亂拍', step: '進步推掌', push: '撲步送掌', sink: '沉馬撞腹', inch: '寸勁', stomp: '震腳掌', rise: '撩下巴', duck: '鑽腋掌', side: '閃身橫打', chop: '劈肩', spin: '轉身掌', turn: '回身掌', low: '仆步掌', drunk: '醉步掌' };
// 打得越多，身法越多：還是那一掌，走法不一樣
export const UNLOCK = [[3, 'side'], [8, 'duck'], [14, 'chop'], [18, 'inch']];
// 打贏誰，就從誰身上學到一種身法
export const LEARN = { g1: ['low', '棍手掃腳的時候，整個人是貼著地的'], g2: ['turn', '拳師轉身，力氣是從腰出來的'], g3: ['rise', '石頭是從下面往上飛的'], g4: ['stomp', '胖子跺一腳，地都在震'], t3: ['spin', '刀快，是因為他一直在轉'] };
export function learn(kinds) { const o = []; for (const k of kinds) { S.met[k] = (S.met[k] || 0) + 1; const L = LEARN[k]; if (L && !S.known.includes(L[0])) { S.known.push(L[0]); o.push(L); } } return o; }
export const ZONES = [['chest', '胸', '震退，撞到人或牆再痛一次'], ['belly', '腹', '岔氣，下一次出手變慢'], ['face', '臉', '打懵，招式變慢好接'], ['chin', '下巴', '掀翻在地'], ['rib', '肋', '打轉身，露出背後'], ['shol', '肩', '手麻，刀握不住']];
export function gain(z) { const o = []; S.hits++; if (S.prof[z] !== undefined) S.prof[z]++; for (const [n, k] of UNLOCK) if (S.hits >= n && !S.known.includes(k)) { S.known.push(k); o.push(k); } return o; }
export const PZ = { step: ['chest', 'face'], clumsy: ['face', 'chest'], push: ['belly', 'chest'], sink: ['belly'], inch: ['chest', 'belly'], stomp: ['chest'], rise: ['chin'], duck: ['rib', 'belly'], side: ['rib', 'chest'], chop: ['shol'], spin: ['chest', 'face'], turn: ['chest'], low: ['belly'], drunk: ['chest', 'rib'] };
export const zonesNow = () => ZONES.filter(z => S.known.some(k => PZ[k].includes(z[0])));
const UPL = { hpM: 12, atk: 2, def: 1 };
/** 加經驗。回傳升到哪幾重；老賴在的話跟著長，他有他自己的一條 */
export function addExp(n) { S.exp += n; const up = []; while (S.exp >= need(S.lv)) { S.exp -= need(S.lv); S.lv++; S.hpM += 14; S.atk += 1; S.pt = (S.pt || 0) + 2; if (S.lv % 2 === 0) S.qiM = Math.min(8, S.qiM + 1); S.hp = S.hpM; S.qi = S.qiM; up.push(S.lv); } up.lai = []; const L = S.lai; if (L.in) { L.exp = (L.exp || 0) + n; while (L.exp >= need(L.lv)) { L.exp -= need(L.lv); L.lv++; for (const k in UPL) L[k] += UPL[k]; L.hp = L.hpM; up.lai.push(L.lv); } } return up; }
/** 老賴入夥：他挑了二十年扁擔，不會比主角差 */
export const joinLai = () => { const L = S.lai; L.in = 1; while (L.lv < S.lv) { L.lv++; for (const k in UPL) L[k] += UPL[k]; L.hp = L.hpM; } };
export const shot_ = () => ({ lv: S.lv, exp: S.exp, hpM: S.hpM, qiM: S.qiM, atk: S.atk, def: S.def, spd: S.spd, eye: S.eye, lai: { ...S.lai } });
/** 打倒一個人拿多少經驗：比自己弱太多的，學不到什麼 */
export const expOf = d => Math.max(1, Math.round((d.exp || 0) * clamp(1 - .28 * (S.lv - d.lv - 1), .12, 1.15)));
export const heal = (o, v) => { o.hp = clamp(o.hp + v, 0, o.hpM); };
// 對手。lv 決定經驗；taunt 開打前笑他的話；awe 中掌之後的話
export const FOE = {
  g1: { key: 'g1', gd: ['mid', 'up'], rd: 1.15, nim: .1, rh: .35, rip: ['p_butt', 'p_jab'], n: '棍手', lv: 2, hp: 132, atk: 13, def: 3, spd: 112, exp: 17, set: { walk: 'w_strong', run: 'r_02' }, idle: 'l_guard', w: 'pole', mode: 'two', book: ['p_smash', 'p_sweep', 'p_low', 'p_jab', 'p_butt'], taunt: ['空手？我這根棍子你摸得到？', '小子，站遠一點，免得說我欺負你。'], awe: ['棍子……彎了？', '他怎麼進來的？'] },
  g2: { key: 'g2', gd: ['up', 'mid', 'low'], rd: .62, nim: .75, rh: .3, rip: ['x_hook', 'x_cross', 'x_kick'], n: '拳師', lv: 2, hp: 126, atk: 11, def: 3, spd: 134, exp: 18, set: { walk: 'w_cool', run: 'r_02' }, idle: 'h_guard2', w: null, book: ['x_hook', 'x_cross', 'x_kick', 'x_bash'], combo: [2, 3], taunt: ['就會一掌？我打到你忘記是哪一掌！', '來，讓你先打。'], awe: ['一掌……就一掌？', '我的手……在抖？'] },
  g3: { key: 'g3', gd: ['mid', 'up'], rd: .95, nim: .6, twice: .5, rip: ['kick', 'x_bash'], n: '飛石手', lv: 3, hp: 98, atk: 14, def: 2, spd: 122, exp: 20, set: { walk: 'w_ease', run: 'r_02' }, idle: 'b_idle', w: null, book: ['s_flick', 's_flick', 's_lob'], far: 1, taunt: ['你碰不到我的，傻子。', '打竹子的？竹子會丟石頭嗎？'], awe: ['石頭……回來了？', '他用手接的？'] },
  g4: { key: 'g4', gd: ['mid', 'low'], rd: 1.0, nim: 0, rh: .3, rip: ['x_bash', 'w_hug'], n: '摔跤的', lv: 3, hp: 200, atk: 17, def: 5, spd: 92, exp: 24, set: { walk: 'w_macho', run: 'r_02' }, idle: 'f_guard3', w: null, book: ['w_hug', 'w_slam', 'x_bash'], taunt: ['這麼瘦，一抱就斷了。', '我壓過牛，沒壓過竹竿。'], awe: ['我……退了一步？', '沒人推得動我的……'] },
  t1: { key: 't1', gd: ['up', 'mid'], rd: .95, nim: .7, rh: .25, rip: ['kick', 'backhand'], n: '瘦猴', lv: 1, taunt: ['喲，這不是打竹子的？', '你那個掌，拍蚊子還差不多。'], awe: ['痛……怎麼這麼痛？'], hp: 88, atk: 12, def: 2, spd: 118, exp: 14, set: { walk: 'w_cool', run: 'r_02' }, idle: 'f_guard3', w: 'dao', book: ['diag', 'chop', 'kick', 'stag'], say: '縮頭縮腦' },
  t2: { key: 't2', gd: ['mid', 'low'], rd: 1.3, nim: .1, rh: .5, rip: ['bash', 'kick'], n: '壯漢', lv: 2, taunt: ['小不點，回去砍竹子！'], awe: ['這小子……不對勁！'], hp: 146, atk: 16, def: 4, spd: 98, exp: 20, set: { walk: 'w_macho', run: 'r_02' }, idle: 'f_guard2', w: 'dao', wo: { L: .80, w: .084 }, book: ['chop', 'bash', 'spin', 'drag'], say: '力氣大' },
  t3: { key: 't3', gd: ['up', 'mid', 'low'], rd: .58, nim: .8, rh: .45, combo: [1, 2], rip: ['backhand', 'low', 'kick'], n: '快刀', lv: 3, taunt: ['我三刀，你一掌都出不來。'], awe: ['比我快？不可能！'], hp: 118, atk: 14, def: 3, spd: 136, exp: 20, set: { walk: 'w_strong', run: 'r_02' }, idle: 'f_guard', w: 'dao', wo: { L: .68, w: .052 }, book: ['backhand', 'feint', 'low', 'diag', 'spin'], say: '刀快' },
  f2: { key: 'f2', gd: ['mid', 'low', 'up'], rd: .8, nim: .55, rh: .5, rip: ['kick', 'dslash1', 'bash'], lv: 4, n: '醉刀', hp: 330, atk: 17, def: 5, spd: 118, exp: 70, boss: '二當家', set: { walk: 'w_macho', run: 'r_02' }, idle: 'd_idle', w: 'dao', wo: { L: .78, w: .070 }, book: ['dslash1', 'dslash2', 'dthrust', 'dfall', 'spin'], drunk: 1 },
  f3: { key: 'f3', lv: 6, n: '鐵布衫', hp: 400, atk: 19, def: 9, spd: 96, exp: 0, boss: '大當家', set: { walk: 'w_macho', run: 'r_02' }, idle: 'f_guard2', w: 'dao', wo: { L: .86, w: .092 }, book: ['chop', 'spin', 'drag', 'bash', 'diag'], iron: 1 }
};

/** 這幾個人加起來有多難打，跟現在的自己比：0 好打 1 差不多 2 要小心 3 很凶 */
export const MW = ['好打', '差不多', '要小心', '很凶'], might = L => { const me = stats(), r = L.reduce((a, d) => a + d.hp * (1 + .07 * Math.max(0, S.lv - d.lv)) * d.atk, 0) / (me.hp * me.atk * (S.lai.in ? 1.7 : 1)); return r < .62 ? 0 : r < 1.05 ? 1 : r < 1.6 ? 2 : 3; };
