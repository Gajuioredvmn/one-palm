"""看場景某一點：python3 look.py out st "px,py,pz,tx,ty,tz,f" ..."""
import sys; from shot import *
from play import AUTOJS
async def main():
    out,st=sys.argv[1:3]; L=[]
    async with B(f'game.html?test=1&st={st}&pr=1',w=520,h=520) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; G.dim=1; document.querySelector('#ui').style.display='none'; }")
        for a in sys.argv[3:]:
            v=[float(x) for x in a.split(',')]
            await b.ev("""v=>{ const cx=ST_.cx(v[2]), g=QQ.groundH(v[3]+ST_.cx(v[5]),v[5]); G.view=()=>({p:[v[0]+cx,g+v[1],v[2]],t:[v[3]+ST_.cx(v[5]),g+v[4],v[5]],f:v[6],dof:0,see:null}); G.vo={k:0}; G.camS=null; E.nor=0; for(let i=0;i<4;i++) tick(1/60); }""",v)
            L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'))
    row(L,out,4)
asyncio.run(main())
