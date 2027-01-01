import sys; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B('game.html?test=1&st=5&pr=1.2',w=300,h=600) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ E.chT=1.8; window.HU=0; Object.defineProperty(B,'hu',{get(){return window.HU},set(){}}); const t0=window.tick; window.tick=d=>{ HU=B.hold?Math.min(1,HU+d/.95):0; t0(d); }; }")
        for r in range(2):
            ok=await b.ev("""async()=>{ E.nor=1; for(let i=0;i<60*500;i++){ tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); const p=E.pw.boy; if(p&&p.on&&p.m&&/_chg/.test(p.m.n)&&B.on) return 1; } return 0; }""")
            print('ok',ok)
            for n in (8,30,50,16,4,4,6): 
                await b.ev("(n)=>{ E.nor=1; for(let i=0;i<n;i++){ if(i===n-1) E.nor=0; tick(1/60); } }",n); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
            await b.ev("()=>{E.nor=1; for(let i=0;i<200;i++) tick(1/60);}")
        row(L,sys.argv[1],7); print(b.err[-2:])
asyncio.run(main())
