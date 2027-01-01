import sys; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=0&pr=1',w=200,h=360) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ E.chT=2.6; }")
        print(await b.ev("""async()=>{ E.nor=1; const o=[]; let n=0; for(let i=0;i<60*400;i++){ tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); const k=E.pw.kid; if(k&&k.on&&k.m&&/_chg/.test(k.m.n)){ if(n++%15===0) o.push([k.m.n,k.m.t.toFixed(2),B.hold,(B.hu||0).toFixed(2),k.dr,k.dw,k.r.jp?1:0].join(',')); if(n>150) break; } } return o.join(' | '); }"""))
asyncio.run(main())
