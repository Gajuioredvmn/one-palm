import sys; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=1&pr=.4',w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }")
        print(await b.ev("""()=>{ const p=E.pw.boy,o=[]; p.put([ST_.cx(-26)+1,0,-46],0); G.cy=0; let pf={}; for(let i=0;i<200;i++){ const T=i/60; E.autoRoam=()=>{ G.joy=(T%1.6)<.9?[0,1]:[0,0]; }; tick(1/60); let s_=''; for(const s of 'LR'){ const t=p.bone('toe'+s),g=QQ.groundH(t[0],t[2]),l=p.ft_[s]; const v=pf[s]?Math.hypot(t[0]-pf[s][0],t[2]-pf[s][2])*60:0; pf[s]=t; s_+=` ${s} 高${((t[1]-g-.02)*100).toFixed(1)} 速${v.toFixed(1)} 原速${(l.v||0).toFixed(1)} ${l.on?'鎖':l.st?'踏':'-'} 差${Math.hypot(...l.c).toFixed(2)}`; } if(i>85&&i<135||i>50&&i<66) o.push(i+' '+(p.m?p.m.n:'走'+(p.ph%1).toFixed(2))+' v'+p.v.toFixed(1)+' bl'+(p.bl?(p.bl.t/p.bl.T).toFixed(2):'-')+s_); } return o.join('\\n'); }"""))
asyncio.run(main())
