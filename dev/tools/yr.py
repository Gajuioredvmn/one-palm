"""拍十年那一段：python3 yr.py out 秒 間隔 [從第幾秒] [寬]"""
import sys; from shot import *
from play import AUTOJS
async def main():
    outp,T,dt=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); t0=float(sys.argv[4]) if len(sys.argv)>4 else 0; w=int(sys.argv[5]) if len(sys.argv)>5 else 180; L=[]
    async with B('game.html?test=1&st=0&pr=.6',w=390,h=844) as b:
        await b.ev(AUTOJS)
        r=await b.ev("""async()=>{ E.nor=1; E.skill=1; let hit=0; const o=E.onSay; E.onSay=(n,t)=>{ if(t.includes('他就練了')) hit=1; }; for(let i=0;i<9000&&!hit;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } for(let i=0;i<200&&document.querySelector('#place b')?.textContent!=='第一下';i++) tick(1/30); return hit; }"""); print('找到',r)
        if t0: await b.ev("async(t)=>{ E.nor=1; for(let i=0;i<t*30;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }",t0)
        for i in range(int(T/dt)):
            await b.ev("(dt)=>{ E.nor=1; const n=Math.max(1,Math.round(dt*60)); for(let i=1;i<n;i++) tick(1/60); E.nor=0; tick(1/60); if(E.err) throw E.err; }",dt)
            L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=85))).convert('RGB').resize((w,int(w*2.164))))
        row(L,outp,12); print([e for e in b.err if '404' not in e][:3])
asyncio.run(main())
