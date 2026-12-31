"""手機實際解析度看鋸齒：python3 aa.py out [x z yaw]…（有、沒有收鋸齒並排，放大中間一塊）"""
import os; os.environ.setdefault("WEB","/home/claude/wx/web3"); from shot import *
from play import AUTOJS
async def main():
    out=sys.argv[1]; V=[a.split(',') for a in sys.argv[2:]]; L=[]
    async with B("game.html?test=1&st=1&nat=1&pr="+os.environ.get('PR','2.0'),w=390,h=844) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ E.stepSay=1; const s=S_(); s.fl.cutB=1; E.autoRoam=p=>{ G.joy=[0,0]; E.wantAct=0; }; }")
        await b.ev("async()=>{ E.nor=1; for(let i=0;i<270;i++){ tick(1/30); if(i%9===0) await new Promise(r=>setTimeout(r,0)); } }")
        for x,z,y in V:
            await b.ev("async([x,z,y])=>{ const p=E.pw.boy; E.nor=1; p.put([ST_.cx(z)+x,0,z],y); G.cy=y; for(let i=0;i<60;i++){ G.cy=y; tick(1/30); if(i%9===0) await new Promise(r=>setTimeout(r,0)); } }",[float(x),float(z),float(y)])
            for n in ([1,0] if os.environ.get('CMP','1')=='1' else [0]):
                await b.ev("(n)=>{ E.gfx.noX=n; E.nor=0; tick(1/600); E.nor=1; }",n); u=await b.ev("()=>document.querySelector('canvas').toDataURL('image/png')"); L.append(im(u))
        print(L[0].size,b.err[-2:]); Z=int(os.environ.get('Z','0')); 
        if Z: w,h=L[0].size; cx,cy=[float(v) for v in os.environ.get('C','.5,.5').split(',')]; L=[i.crop((int(cx*w-Z/2),int(cy*h-Z/2),int(cx*w+Z/2),int(cy*h+Z/2))) for i in L]
        row(L,out,int(os.environ.get('COLS','4')))
asyncio.run(main())
