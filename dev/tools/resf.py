"""結算畫面：python3 resf.py st out 格數 間隔 [lv,exp] [寬]"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st,outp,N,dt=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); lx=sys.argv[5] if len(sys.argv)>5 else ''; w=int(sys.argv[6]) if len(sys.argv)>6 else 216; L=[]
    async with B(f'game.html?test=1&st={st}&pr=.7',w=390,h=844) as b:
        await b.ev("()=>{E.skill=1;}"); await b.ev(AUTOJS)
        r=await b.ev("""async(lx)=>{ E.nor=1; for(let i=0;i<60000&&!B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } if(lx){ const [l,x]=lx.split(',').map(Number); S_().lv=l; S_().exp=x; S_().lai.exp=x>30?x-14:x; } for(let i=0;i<90000&&document.querySelector('#res').className!=='on';i++){ if(B.U) for(const u of B.U) if(u.side==='f'&&u.hp>9&&i>500) u.hp=9; tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } const a=E.auto; E.auto=null; return [S_().lv,S_().exp,B.xp,B.sc]; }""",lx); print(r)
        for i in range(N):
            await b.ev("(dt)=>{ E.nor=1; const n=Math.max(1,Math.round(dt*60)); for(let i=1;i<n;i++) tick(1/60); E.nor=0; tick(1/60); if(E.err) throw E.err; }",dt)
            L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB').resize((w,int(w*2.164))))
        row(L,outp,10); print([e for e in b.err if '404' not in e][:3])
asyncio.run(main())
