"""手的近看：python3 wellnear.py out R|L t1 t2 …"""
import sys
from shot import *
from play import AUTOJS
async def main():
    out,s=sys.argv[1:3]; T=[float(x) for x in sys.argv[3:]]
    async with B("game.html?test=1&st=10&nat=1&pr=1.6",w=300,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; document.querySelector('#ui').style.display='none'; }"); S=[]
        for t in T:
            for v in ([1.5,.7,-.9],[-.7,.75,-1.6]) if s=='R' else ([-1.4,.7,-1.1],[1.2,.7,-1.4]):
                await b.ev("""([t,s,v])=>{ const p=E.pw.man; E.nor=1; p.ps.t=t-1.1; G.view=()=>{ const h=p.bone('hand'+s); return {p:h.map((x,i)=>x+v[i]),t:h,f:15}; }; G.vo={k:0}; G.camS=null; for(let i=0;i<66;i++) tick(1/60); E.nor=0; tick(1/480); E.nor=1; }""",[t,s,v]); S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
        row(S,out,8); print(b.err[:3])
asyncio.run(main())
