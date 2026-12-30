import sys; from shot import *
from play import AUTOJS
async def main():
    L=[]; st=sys.argv[1]
    async with B(f'game.html?test=1&st={st}&pr=1.4',w=390,h=844) as b:
        await b.ev("()=>{E.skill=1;}"); await b.ev(AUTOJS)
        await b.ev("async()=>{ E.nor=1; for(let i=0;i<60000&&!B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }")
        for dt in [float(v) for v in sys.argv[3].split(',')]:
            await b.ev("async(dt)=>{ E.nor=1; const n=Math.max(1,Math.round(dt*60)); for(let i=1;i<n;i++){ tick(1/60); if(i%60===0) await new Promise(r=>setTimeout(r,0)); } E.nor=0; tick(1/60); if(E.err) throw E.err; }",dt)
            L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=92))).convert('RGB'))
        row(L,sys.argv[2],cols=8); print([e for e in b.err if '404' not in e][:3])
asyncio.run(main())
