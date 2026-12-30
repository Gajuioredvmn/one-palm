import sys; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=0&pr=.3',w=390,h=844) as b:
        await b.ev(AUTOJS)
        r=await b.ev("""async()=>{ E.nor=1; E.skill=1; for(let i=0;i<9000;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); if(document.querySelector('#place b')?.textContent==='第一萬兩千下') break; } const L=[]; let last=''; for(let i=0;i<360;i++){ tick(1/60); const p=E.pw.boy,m=p.m,s=[i,B.hold,B.hu?.toFixed(2),B.act?1:0,m?.n,m?.t.toFixed(2),p.rate,G.ts.toFixed(2),!!p.bl].join(' '); if(i%4===0) L.push(s); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } return L; }"""); print('\n'.join(r))
asyncio.run(main())
