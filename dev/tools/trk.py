import sys; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=1&pr=.3',w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ window.unst=()=>{ const P=E.pw.boy.pelvis(); if(document.body.dataset.m!=='roam') return; window.sk_=(window.sk_||0)+1; if(sk_%90===0){ if(window.skp&&Math.hypot(P[0]-skp[0],P[2]-skp[2])<.35) window.dt_=70; skp=[...P]; } if(window.dt_>0){ dt_--; if(dt_===69){ window.da_=Math.random()*6.28; const o=E.autoRoam; window.oR||=o; E.autoRoam=()=>{ G.joy=[Math.sin(da_),Math.cos(da_)]; }; } if(dt_===0) E.autoRoam=oR; } }; }"); await b.ev("()=>{ const r0=E.autoRoam; E.autoRoam=p=>{ const s=S_(); E.goalTo=null; if(s.st===1) E.goalTo='he'; r0(p); }; }"); 
        print(await b.ev("""async()=>{ E.nor=1; const out=[]; let last=''; for(let i=0;i<60*200;i++){ unst(); tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); const p=E.L.find(p=>p.on&&p.name==='瘦猴'); if(!p||!p.m) { if(out.length>3&&!p) break; continue; } const P=p.pelvis(),k=p.m.n; if(k!==last||i%20===0){ out.push(k+' '+p.m.t.toFixed(2)+' ('+(P[0]-ST_.cx(P[2])).toFixed(2)+','+P[2].toFixed(2)+') O'+p.O.yaw.toFixed(0)); last=k; } if(out.length>60) break; } return out.join('\\n'); }"""))
asyncio.run(main())
