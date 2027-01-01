import { Rig } from './js/rig.js'; import * as A from './js/anim.js'; import * as MS from './js/moves.js'; import fs from 'fs';
const M=JSON.parse(fs.readFileSync('web/assets/foe.json')); const r=new Rig(M); const s=A.swing('chop');
const old=r.fist.bind(r); let log=[]; r.fist=(a,b,ld,po)=>{const g=old(a,b,ld,po);log.push([ld.map(v=>+v.toFixed(2)).join(),po.map(v=>+v.toFixed(2)).join(),b.map(v=>+v.toFixed(2)).join(),'tw',g.tw.toFixed(0),'er',g.er.toFixed(0),'dv',g.dv.toFixed(0)].join(' | '));return g;};
r.solve(s.T,.5,{p:[0,0,0],yaw:0},{dt:-1}); console.log(log.slice(0,16).join('\n')); console.log('sv',r.sv,r.info); for(const k of ['uarmR','larmR','handR','spine3','head']) console.log(k,r.get(k).map(v=>v.toFixed(2)).join());
