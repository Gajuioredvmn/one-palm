"""真的用手指按：python3 press.py out 按幾秒 （打竹子第一下）"""
import sys; from shot import *
from play import AUTOJS
async def main():
    outp=sys.argv[1]; hs=[float(x) for x in sys.argv[2].split(',')]; key=sys.argv[3] if len(sys.argv)>3 else '第一下'; L=[]
    async with B('game.html?test=1&st=0&pr=.6',w=390,h=844) as b:
        await b.ev(AUTOJS)
        await b.ev("""async(key)=>{ window.LG=[]; E.nor=1; E.skill=1; for(let i=0;i<12000;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); if(document.querySelector('#place b')?.textContent===key&&i>5) break; } E.auto=null; }""",key)
        await b.ev("()=>{ for(let i=0;i<60;i++) tick(1/60); }")
        async def snap(dt):
            await b.ev("(dt)=>{ E.nor=1; const n=Math.max(1,Math.round(dt*60)); for(let i=1;i<n;i++) tick(1/60); E.nor=0; tick(1/60); if(E.err) throw E.err; }",dt)
            L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=85))).convert('RGB').resize((195,422)))
        ev=lambda t: b.ev("""(t)=>{ const e=document.querySelector('#palm'),r=e.getBoundingClientRect(); e.dispatchEvent(new PointerEvent(t,{pointerId:5,bubbles:true,clientX:r.left+r.width/2,clientY:r.top+r.height/2})); }""",t)
        for h in hs:
            await snap(.1); await ev('pointerdown')
            for i in range(int(h/.3)): await snap(.3)
            await ev('pointerup')
            for i in range(7): await snap(.15)
            await b.ev("""async()=>{ E.nor=1; for(let i=0;i<900&&document.body.dataset.cmd!=='boy';i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } for(let i=0;i<20;i++) tick(1/60); }""")
        row(L,outp,12); print([e for e in b.err if '404' not in e][:3])
asyncio.run(main())
