"""玩家真正看到的主角：python3 gcam.py out [誰]  → 走路鏡頭（跟手機同比例）正面、側面、背面、斜前；量剪影每個高度多寬"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    out=sys.argv[1]; L=[]
    async with B('game.html?test=1&st=1&pr=1.5',w=390,h=730) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; }")
        for a in (180,90,0,215):
            print(a,await b.ev("""(a)=>{ E.nor=1; const p=E.pw.boy; const X=ST_.cx(-24); p.put([X,0,-24],0); p.rest(1); G.cy=a; for(let i=0;i<150;i++){ tick(1/60); G.cy=a; } E.nor=0; tick(1/60); const c=E.cam; return JSON.stringify({p:c.position.toArray().map(v=>+v.toFixed(2)),f:+c.fov.toFixed(1),b:p.pelvis().map(v=>+v.toFixed(2)),yaw:+p.bodyYaw().toFixed(0)}); }""",a)); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
        row(L,out); print(b.err[-2:])
asyncio.run(main())
