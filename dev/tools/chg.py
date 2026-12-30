"""打竹子集氣：每次輪到你打，按住 2.4 秒，拍 6 格＋放開後 3 格"""
import sys; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B('game.html?test=1&st=0&pr=1.2',w=300,h=560) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ E.auto=E.auto||(()=>{}); E.chT=2.6; window.HU=0; Object.defineProperty(B,'hu',{get(){return window.HU},set(){}}); const t0=window.tick; window.tick=d=>{ HU=B.hold?Math.min(1,HU+d/.95):0; t0(d); }; }")
        for r in range(int(sys.argv[2]) if len(sys.argv)>2 else 5):
            ok=await b.ev("""async()=>{ E.nor=1; for(let i=0;i<60*400;i++){ tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); const p=E.pw.boy,k=E.pw.kid; if((p&&p.on&&p.m&&/_chg/.test(p.m.n)||k&&k.on&&k.m&&/_chg/.test(k.m.n))) return 1; } return 0; }""")
            if not ok: break
            for i,n in enumerate((6,30,30,45,45,2,2,2,2)):
                await b.ev("""(n)=>{ E.nor=1; for(let i=0;i<n;i++){ if(i===n-1) E.nor=0; tick(1/60); } }""",n); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
            print(r,await b.ev("()=>{const p=E.pw.boy.on?E.pw.boy:E.pw.kid; return p.k+' '+(p.m?p.m.n:'')+' '+(p.dr||0).toFixed(2)}"))
        row(L,sys.argv[1],9); print(b.err[-2:])
asyncio.run(main())
