"""照玩家的玩法推搖桿繞圈：python3 circ.py out ；同時量踩地時腳滑多快"""
import sys; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B('game.html?test=1&st=1&pr=1.2',w=360,h=740) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<60;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } window.SL=[]; window.pf={}; window.stepJ=(a,m)=>{ E.autoRoam=()=>{ G.joy=[Math.sin(a)*m,Math.cos(a)*m]; }; tick(1/60); const p=E.pw.boy; for(const s of 'LR'){ const q=p.bone('toe'+s), g=QQ.groundH(q[0],q[2]), o=pf[s]; if(o&&q[1]-g<.045&&o[1]-o[3]<.045) SL.push(Math.hypot(q[0]-o[0],q[2]-o[2])*60); pf[s]=[q[0],q[1],q[2],g]; } }; }")
        for i in range(16):
            await b.ev("([i])=>{ const a0=i*.55; for(let k=0;k<26;k++){ E.nor=k===25?0:1; stepJ(a0+k/26*.55,i<13?1:0); } }",[i])
            L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'))
        print(await b.ev("()=>{ const s=SL.sort((a,b)=>a-b); return '踩地時腳的速度（公尺/秒）中位 '+s[s.length>>1].toFixed(2)+' 90% '+s[s.length*.9|0].toFixed(2)+' 筆數 '+s.length; }"))
    row(L,sys.argv[1],8)
asyncio.run(main())
