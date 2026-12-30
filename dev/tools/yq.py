import sys; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=0&pr=1',w=390,h=844) as b:
        await b.ev(AUTOJS)
        r=await b.ev("""async()=>{ E.nor=1; E.skill=1; let hit=0; const o=E.onSay; E.onSay=(n,t)=>{ if(t.includes('手紅了')) hit=1; }; for(let i=0;i<9000&&!hit;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } for(let i=0;i<20;i++) tick(1/30); const k=E.pw.kid; return [k.C.red&&[...k.C.red.value.toArray()],k.r.jp[k.r.ix.handR],k.r.h.R.f,k.r.h.R.n,k.s,Object.keys(k.C.u)]; }"""); print(r)
        await b.ev("()=>{E.nor=0;tick(1/60)}"); Image.open(io.BytesIO(await b.p.screenshot())).save('r/yq.png')
asyncio.run(main())
