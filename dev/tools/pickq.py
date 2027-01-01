import sys,os; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=1&pr=1',w=360,h=640) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; }")
        print(await b.ev("""()=>{ const p=E.pw.boy; if(!p) return 'no kid '+Object.keys(E.pw); p.show(true); const X=ST_.cx(-24); p.put([X,0,-24],0); p.idle='b_idle'; p.rest(1); for(let i=0;i<30;i++) tick(1/60); p.play('k_pick',{k:.3,t:.2,to:4.4,yaw:20}); const o=[]; const g=QQ.surfH(X,-24); for(let i=0;i<270;i++){ tick(1/60); if(i%9===0){ const r=p.palmAt('R'),l=p.palmAt('L'),pe=p.pelvis(); o.push((i/60).toFixed(2)+' R '+[r[0]-X,r[1]-g,r[2]+24].map(v=>v.toFixed(2))+' L '+[l[0]-X,l[1]-g,l[2]+24].map(v=>v.toFixed(2))+' 骨盆 '+[pe[0]-X,pe[1]-g,pe[2]+24].map(v=>v.toFixed(2))+' '+(p.m?p.m.n+' '+p.m.t.toFixed(2):'-')); } } o.unshift("s="+p.s+" yaw "+p.yaw); return o.join('\\n'); }"""))
asyncio.run(main())
