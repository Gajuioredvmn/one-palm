"""從某一句台詞開始連續拍：python3 linef.py st out 台詞片段 秒 間隔 [欄]"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st,outp,key,T,dt=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]); L=[]
    async with B(f'game.html?test=1&st={st}&pr=.55',w=390,h=844) as b:
        await b.ev("()=>{E.skill=1;}"); await b.ev(AUTOJS)
        r=await b.ev("""async(k)=>{ E.nor=1; let hit=0; const o=E.onSay; E.onSay=(n,t)=>{ if(t.includes(k)) hit=1; }; for(let i=0;i<9000&&!hit;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } return hit; }""",key); print('找到',r)
        for i in range(int(T/dt)):
            await b.ev("(dt)=>{ E.nor=1; const n=Math.max(1,Math.round(dt*60)); for(let i=1;i<n;i++) tick(1/60); E.nor=0; tick(1/60); if(E.err) throw E.err; }",dt)
            L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=85))).convert('RGB').resize((195,422)))
        row(L,outp,int(sys.argv[6]) if len(sys.argv)>6 else 12); print([e for e in b.err if '404' not in e][:3])
asyncio.run(main())
