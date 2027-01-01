import sys
from shot import *
from play import AUTOJS
async def main():
    out=sys.argv[1]; T=[float(x) for x in sys.argv[2:]]
    async with B("game.html?test=1&st=10&nat=1&pr=1.4",w=300,h=340) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; document.querySelector('#ui').style.display='none'; }"); S=[]
        for v in ([-1.1,1.25,2.6],[-1.9,1.1,-.55]):
            for t in T:
                await b.ev("""([t,v])=>{ const p=E.pw.man,c=WELL_.c; E.nor=1; p.ps.t=t-1.1; G.view=()=>({p:v.map((x,i)=>c[i]+x),t:[c[0]-.2,c[1]+.72,c[2]+.75],f:38}); G.vo={k:0}; G.camS=null; for(let i=0;i<66;i++) tick(1/60); E.nor=0; tick(1/480); E.nor=1; }""",[t,v]); S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
        row(S,out,len(T)); print(b.err[:3])
asyncio.run(main())
