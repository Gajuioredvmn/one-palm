import sys; from shot import *
from play import AUTOJS
async def main():
    async with B("game.html?test=1&st=0&pr=1",w=300,h=620) as b:
        await b.ev(AUTOJS); r=await b.ev("""async()=>{ E.stepSay=0; E.nor=1; E.chT=2.6; const o=[]; let n=0; for(let i=0;i<4500;i++){ tick(1/30); const p=E.pw.boy; if(p&&p.on&&p.m&&p.m.n==='h_chg'&&(n++%8===0)) o.push([+(i/30).toFixed(1),B.hold,+(B.hu||0).toFixed(2),+(p.dr||0).toFixed(2),+(p.dw||0).toFixed(2),+p.m.t.toFixed(2),p.busy,p.C.group.visible]); if(i%30===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack); if(o.length>40||S_().st>0) break; } return JSON.stringify(o); }"""); print(r)
asyncio.run(main())
