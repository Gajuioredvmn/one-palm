import sys; from shot import *; from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=2&nat=1&pr=1.3',w=360,h=700) as b:
        await b.ev("()=>{E.skill=.6;}"); await b.ev(AUTOJS)
        r=await b.ev("""async()=>{ E.nor=1; let c=0,p0=null; for(let i=0;i<30*500;i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); const m=document.body.dataset.m; if(m!=='roam'){ c=0; continue; } const p=E.pw.boy.pelvis(); if(p0&&Math.hypot(p[0]-p0[0],p[2]-p0[2])<.004&&E.pw.boy.v>.3) c++; else c=0; p0=[...p]; if(c>45){ const y=E.pw.boy.bodyYaw()*Math.PI/180; return {t:i/30,p:p.map(x=>+x.toFixed(2)),cx:+ST_.cx(p[2]).toFixed(2),v:E.pw.boy.v,joy:[...G.joy],goalTo:E.goalTo,goalZ:E.goalZ,hit:[.2,.35,.5,.8].map(d=>{ const h=QQ.solidAt(p[0]+Math.sin(y)*d,p[2]+Math.cos(y)*d,.25); return h?JSON.stringify(h).slice(0,120):0; }),fl:S_().fl}; } } return '沒卡'; }"""); print(r)
asyncio.run(main())
