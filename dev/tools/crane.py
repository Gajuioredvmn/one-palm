"""開場大鏡頭底片：python3 crane.py st out [cam秒] ；camp=1 走 s7 的早上"""
import sys; from shot import *
async def main():
    L=[]
    for a in sys.argv[2:]:
        st,*o=a.split(':')
        async with B(f'game.html?test=1&st={st}&pr=.62',w=390,h=844) as b:
            await b.ev("""async(o)=>{ E.auto=()=>{}; if(o.includes('camp')){ S_().fl.camp=1; } go(1); if(o.includes('camp')) S_().fl.camp=1; E.nor=1; for(let i=0;i<900;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); if(document.body.dataset.m==='cine'&&G.cutT>.2&&G.cutT<1&&i>8) break; } }""",o)
            for i in range(9):
                r=await b.ev("()=>{ E.nor=1; for(let i=0;i<18;i++) tick(1/30); E.nor=0; tick(1/60); return document.body.dataset.m+' '+G.cutT.toFixed(1); }"); await b.p.wait_for_timeout(50); im=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=85))).convert('RGB').resize((234,506)); L.append(im); print(r,end=' ')
            print(b.err[-2:])
    row(L,sys.argv[1],9)
asyncio.run(main())
