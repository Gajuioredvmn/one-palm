"""結算畫面大圖：python3 resx.py st out "秒,秒,..." [lv,exp] [items]"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    st,outp,T=sys.argv[1],sys.argv[2],[float(v) for v in sys.argv[3].split(',')]; lx=sys.argv[4] if len(sys.argv)>4 else ''; L=[]
    async with B(f'game.html?test=1&st={st}&pr=1.5',w=int(os.environ.get('W','390')),h=int(os.environ.get('H','844'))) as b:
        await b.ev("()=>{E.skill=1;}"); await b.ev(AUTOJS)
        r=await b.ev("""async(lx)=>{ E.nor=1; for(let i=0;i<60000&&!B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } if(lx){ const [l,x]=lx.split(',').map(Number); S_().lv=l; S_().exp=x; S_().lai.exp=x>30?x-14:x; } for(let i=0;i<90000&&!document.querySelector('#res').dataset.on;i++){ if(B.U) for(const u of B.U) if(u.side==='f'&&u.hp>9&&i>500) u.hp=9; tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; return [S_().lv,S_().exp,B.xp,B.sc]; }""",lx); print(r); t0=0
        for t in T:
            await b.ev("(dt)=>{ E.nor=1; const n=Math.max(1,Math.round(dt*60)); for(let i=1;i<n;i++) tick(1/60); E.nor=0; tick(1/60); if(E.err) throw E.err; }",t-t0); t0=t
            L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=92))).convert('RGB'))
        o=Image.new('RGB',(sum(i.width for i in L),L[0].height)); x=0
        for i in L: o.paste(i,(x,0)); x+=i.width
        o.save(outp); print([e for e in b.err if '404' not in e][:3])
asyncio.run(main())
