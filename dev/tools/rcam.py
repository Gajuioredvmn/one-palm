"""走路鏡頭：SG=階段 python3 rcam.py out "x,z,yaw;…" 每處：站、走、跑、轉彎跑"""
import sys,json,os; from shot import *
from play import AUTOJS
async def main():
    L=[]; W,H=390,844; SG=os.environ.get('SG','5')
    async with B(f"game.html?test=1&st={SG}&pr=1",w=W,h=H) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ window.JJ=[0,0]; E.autoRoam=p=>{ G.joy=[...JJ]; }; }")
        async def go(t): await b.ev("async(n)=>{ E.nor=1; const N=Math.round(n*30); for(let i=0;i<N;i++){ if(window.JJ) G.joy=[...JJ]; tick(1/30); if(i%4===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } }",t)
        async def shot(n=''):
            await b.ev("()=>{ E.nor=0; tick(1/240); E.nor=1; }"); await b.p.wait_for_timeout(300); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'))
        for i in range(160):
            await go(1)
            if await b.ev("()=>document.body.dataset.m==='roam'&&S_().st===5&&!S_().fl.lai"): await b.ev("()=>{ const q=E.pw.lai.pelvis(); E.pw.boy.put([q[0]-.6,0,q[2]-1.2],0); }")
            if await b.ev("()=>document.body.dataset.m==='roam'&&(S_().st!==5&&S_().st>=+'SGV'||S_().fl.lai&&S_().lai.in&&document.body.innerText.includes('往上走'))".replace("SGV",SG)): break
        print('走動',i); await b.ev("()=>{ "+os.environ.get('PRE','')+"; E.auto=null; if(E.enc){ E.enc.clearAll(); E.enc.Z=[]; } }")
        for a in sys.argv[2].split(';'):
            x,z,y=[float(v) for v in a.split(',')]; await b.ev("([x,z,y])=>{ const Z=ST_.cx(z); E.pw.boy.put([Z+x,0,z],y); if(S_().lai.in&&E.pw.lai.on) E.pw.lai.put([Z+x+.9,0,z-1.0],y); G.cy=y; JJ=[0,0]; }",[x,z,y]); await go(1.6); await shot()
            for j,t in (([0,.5],1.0),([0,1],1.2),([.75,.7],.6)):
                await b.ev("(j)=>{JJ=j}",j); await go(t); await shot()
            await b.ev("()=>{JJ=[0,0]}")
        row([m.resize((W*3//4,H*3//4),Image.LANCZOS) for m in L],sys.argv[1],8); print(b.err[-5:])
asyncio.run(main())
