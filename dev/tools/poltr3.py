import sys,os,json,polbrk; from shot import *
from play import AUTOJS
JS=polbrk.JS
JS=JS.replace("n++; const a=p.tip(-1)","n++; if(SQ.includes(q)&&i<26){ const m=p.r.dbg,hh=h=>+Math.hypot(...[0,1,2].map(k=>p.bone('hand'+h)[k]-(h==='R'?p.r.pole.c[k]:p.r.pole.c[k]-p.r.pole.ax[k]*(p.pd||.4)))).toFixed(2); (K.tr||=[0,0,[]])[2].push([q,p.m.n,i,p.r.two,+(p.pd||0).toFixed(2),'H後',+PEN(p.r,m).toFixed(3),'Wi',+WI.toFixed(3),'Wo',+WO.toFixed(3),'終',+PENP(p).toFixed(3),'R',hh('R'),'L',hh('L'),'fx',p.w.fx?p.w.fx.a.concat(p.w.fx.c).map(x=>+x.toFixed(2)).join():'']); } const a=p.tip(-1)",1).replace("async(N)=>{","async([N,SQ])=>{",1)
async def main():
    async with B(f"game.html?test=1&st=1&pr=.3",w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; document.body.dataset.m='cine'; }")
        SQ=[int(x) for x in sys.argv[1].split(',')]; r=await b.ev(JS,[max(SQ)+1,SQ]); [print(json.dumps(x,ensure_ascii=False)) for x in r[1]['tr'][2]]; print(b.err[-2:])
if __name__=='__main__': asyncio.run(main())
