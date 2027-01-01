import sys,json; from shot import *
from play import AUTOJS
async def main():
    async with B("game.html?test=1&st=5&pr=.4",w=300,h=540) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; for(let i=0;i<4000&&!(S_().lai.in&&document.body.dataset.m==='roam');i++){ tick(1/30); if(i%9===0) await new Promise(r=>setTimeout(r,0)); } }")
        print(await b.ev("()=>{ const l=E.pw.lai; l.take('pole',{mode:'two'}); const o={}; let print_; print_=1; for(const k in (QQ.SK.POLE||{})){ const m=QQ.SK.POLE[k]; const L=[]; for(let t=m.tc-.3;t<Math.min(m.te,m.tc+1.0);t+=.06){ const c=QQ.SK.contact(l,m,+t.toFixed(3)); L.push((t-m.tc).toFixed(2)+':'+c.q[1].toFixed(2)+'/'+c.r.toFixed(2)); } o[k]=[m.n,m.tc,m.te,L.join(' ')]; } return JSON.stringify(o,null,0); }"))
asyncio.run(main())
