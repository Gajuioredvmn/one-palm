"""打鬥裡按住不放：python3 holdf.py st out 第幾回合 秒"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st,outp,nt,T=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); L=[]
    async with B(f'game.html?test=1&st={st}&pr=.7',w=390,h=844) as b:
        await b.ev("()=>{E.skill=1;}"); await b.ev(AUTOJS)
        print(await b.ev("""async(nt)=>{ E.nor=1; let c=0,pv=''; for(let i=0;i<30000;i++){ const m=document.body.dataset.cmd; if(m&&m!==pv&&B.on){ c++; if(c>=nt) break; } pv=m; tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; for(let i=0;i<50;i++) tick(1/60); return document.body.dataset.cmd; }""",nt))
        ev=lambda t: b.ev("""(t)=>{ const e=document.querySelector('#palm'),r=e.getBoundingClientRect(); e.dispatchEvent(new PointerEvent(t,{pointerId:5,bubbles:true,clientX:r.left+r.width/2,clientY:r.top+r.height/2})); }""",t)
        async def snap(dt):
            await b.ev("(dt)=>{ E.nor=1; const n=Math.max(1,Math.round(dt*60)); for(let i=1;i<n;i++) tick(1/60); E.nor=0; tick(1/60); if(E.err) throw E.err; }",dt)
            L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=85))).convert('RGB').resize((234,506)))
        await snap(.1); await ev('pointerdown')
        for i in range(int(T/.35)): await snap(.35)
        await ev('pointerup')
        for i in range(8): await snap(.2)
        row(L,outp,10); print([e for e in b.err if '404' not in e][:3])
asyncio.run(main())
