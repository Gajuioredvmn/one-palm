import sys; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=1&pr=1',w=360,h=640) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; }")
        for w in ('boy','lai','t1'): print(w,await b.ev("""(w)=>{ const p=E.pw[w]; p.show(true); const X=ST_.cx(-24); p.put([X,0,-24],0); p.idle=w==='boy'?'b_idle':p.idle; p.rest(1); for(let i=0;i<60;i++) tick(1/60); const y=-p.bodyYaw()*Math.PI/180,P=p.pelvis(); const f=n=>{const q=p.bone(n),x=q[0]-P[0],z=q[2]-P[2];return [x*Math.cos(y)+z*Math.sin(y),q[1],-x*Math.sin(y)+z*Math.cos(y)].map(v=>+v.toFixed(3))}; return JSON.stringify(['thighL','shinL','footL','toeL','thighR','shinR','footR','toeR'].map(n=>[n,...f(n)])); }""",w))
asyncio.run(main())
