"""懸賞、買賣的真正流程：用手指點，不是自動"""
import sys,json,os; from shot import *
from play import AUTOJS
ST_=os.environ.get('SG','5')
async def main():
    L=[]; W,H=390,844
    async with B(f"game.html?test=1&st={ST_}&pr=1",w=W,h=H) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ window.AU=E.auto; S_().fl.board=1; S_().q={}; S_().got={}; E.autoRoam=p=>{ G.joy=[0,0]; }; }")
        async def go(t):
            await b.ev("async(n)=>{ E.nor=1; const N=Math.round(n*30); for(let i=0;i<N;i++){ tick(1/30); if(i%4===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } }",t)
        async def shot(n=''):
            await b.ev("()=>{ E.nor=0; tick(1/240); E.nor=1; }"); await b.p.wait_for_timeout(350); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB')); print(len(L),n,flush=True)
        for i in range(160):
            await go(1)
            if await b.ev("()=>document.body.dataset.m==='roam'&&S_().st===5&&!S_().fl.lai"): await b.ev("()=>{ const q=E.pw.lai.pelvis(); E.pw.boy.put([q[0]-.6,0,q[2]-1.2],0); }")
            if await b.ev("()=>document.body.dataset.m==='roam'&&(S_().st===7||S_().fl.lai&&S_().lai.in&&document.body.innerText.includes('往上走'))"): break
        print('走動',i); await b.ev("()=>{ E.auto=null; S_().money=60; }")
        async def tap(sel): 
            r=await b.ev("(s)=>{ const e=document.querySelector(s); if(!e) return null; const r=e.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2,r.width,r.height]; }",sel); print('點',sel,r and [round(v) for v in r]); 
            if r: await b.p.mouse.click(r[0],r[1])
        async def put(x,z,y): await b.ev("([x,z,y])=>{ E.pw.boy.put([ST_.cx(z)+x,0,z],y); G.cy=y; }",[x,z,y]); await go(1.2)
        await b.ev("()=>{ E.enc.clearAll(); E.enc.Z=[]; }"); await go(.5)
        for a in sys.argv[2].split(';'):
            x,z,y=[float(v) for v in a.split(',')]; await put(x,z,y); await shot(a); await tap('#act')
            for t in (1.5,.6,.6,.5): await go(t); await shot('')
            await go(2.2)
        print(json.dumps(await b.ev("()=>({q:S_().q,got:S_().got,m:S_().money,it:S_().items,fl:S_().fl})"),ensure_ascii=False)); row([m.resize((W*2//3,H*2//3)) for m in L],sys.argv[1],8); print(b.err[-5:])
asyncio.run(main())
