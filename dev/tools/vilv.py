"""村子近看：python3 vilv.py out x,z,h:tx,tz,th:f …（x 是相對路中心）"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B(f"game.html?test=1&st={os.environ.get('ST','1')}&pr=1.4",w=int(os.environ.get('W','560')),h=int(os.environ.get('H','420'))) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; document.body.dataset.m='cine'; document.querySelector('#ui').style.display='none'; document.querySelector('#lb').style.display='none'; for(const p of E.L) p.show(false); }")
        for q in sys.argv[2:]:
            a,t,f=q.split(':'); a=[float(v) for v in a.split(',')]; t=[float(v) for v in t.split(',')]
            u=await b.ev("""([a,t,f])=>{ E.nor=1; const p=[ST_.cx(a[1])+a[0],0,a[1]],q=[ST_.cx(t[1])+t[0],0,t[1]]; p[1]=QQ.groundH(p[0],p[2])+a[2]; q[1]=QQ.groundH(q[0],q[2])+t[2]; G.view=()=>({p,t:q,f,dof:0,see:null}); G.vo={k:0}; G.black=0; for(let i=0;i<4;i++) tick(1/60); for(const c of E.sc.children) c.visible=1; for(const o of E.L) o.C.group.visible=false; E.gfx.dof.value.y=0; E.gfx.render(E.sc,E.cam); return E.gfx.r.domElement.toDataURL('image/png'); }""",[a,t,float(f)]); L.append(im(u))
        row(L,sys.argv[1],int(os.environ.get('COL','3'))); print(b.err[-2:])
asyncio.run(main())
