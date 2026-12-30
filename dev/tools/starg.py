"""遊戲裡的主角擺大字型（真的骨架、真的布）：python3 starg.py out 角度,角度 → 灰底、長鏡頭"""
import sys; from shot import *
from play import AUTOJS
async def main():
    import os; L=[]; WH=os.environ.get('WH','boy').split(',')
    async with B('game.html?test=1&st={}&pr=1.2'.format(__import__('os').environ.get('ST','1'))+'',w=640,h=640) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; G.dim=1; document.body.dataset.m='cine'; document.querySelector('#ui').style.display='none'; }")
        for wh in WH:
            await b.ev("""(wh)=>{ for(const p of E.L){p.on=false;p.C.group.visible=false;} const p=window.PP=(E.pw[wh]||E.L.find(q=>q.C.key===wh||q.k===wh)); p.show(true); if(p.w) p.take(null); p.look=null; p.lbT=0; p.lb=0; p.idle='b_idle'; const X=ST_.cx(-24); p.noFt=1; p.noTc=1; p.noJt=1;
              p.ovr=T=>{ const h=(s,g)=>{ T['h'+s]=[{t:0,v:[g*.76,.125,.045, g,.0,.0, 0,-1,.0, 0,-.35,-1, 0]}]; T['f'+s]=[{t:0,v:[.12,.05,.05,.06,.08,.25]}]; T['ft'+s]=[{t:0,v:[g*.40,0,0,g*14,0,0,0]}]; }; h('L',1); h('R',-1); const r=T.root[0].v; T.root=[{t:0,v:[0,r[1]-.035,0,0,0,0]}]; T.spine=[{t:0,v:[0,0,0]}]; T.head=[{t:0,v:[0,0,0]}]; T.clav=[{t:0,v:[0,0,0,0]}]; };
              p.put([X,0,-24],0); p.rest(1); E.nor=1; for(let i=0;i<160;i++) tick(1/60); }""",wh)
            import numpy as np; from scipy import ndimage as nd
            for a in [int(x) for x in sys.argv[2].split(',')]:
                await b.ev("""(a)=>{ E.nor=1; const p=PP; G.view=()=>{ const q=p.pelvis(),g=QQ.surfH(q[0],q[2]),y=0; return {p:[q[0]+Math.sin(y)*10,g+.95,q[2]+Math.cos(y)*10],t:[q[0],g+.875,q[2]],f:15.6,dof:0,see:null,kl:1.15}; }; G.vo={k:0}; p.O={p:p.O.p,yaw:a}; p.yaw=a; for(let i=0;i<120;i++){ p.O={p:p.O.p,yaw:a}; tick(1/60);} }""",a)
                Q=[]
                for v in (1,0):
                    u=await b.ev("""(v)=>{ const p=PP; for(const c of E.sc.children) c.visible=v&&c===p.C.group; E.gfx.dof.value.y=0; E.gfx.P.look.value.x=0; E.gfx.P.look.value.y=0; E.gfx.render(E.sc,E.cam); return E.gfx.r.domElement.toDataURL('image/png'); }""",v); Q.append(im(u))
                A,B0=[np.asarray(q,float) for q in Q]; m=A.max(2)>7; m=nd.binary_closing(m,iterations=2); m=nd.binary_fill_holes(m)&~nd.binary_opening((A.max(2)<4),iterations=6); lb,n=nd.label(m); sz=nd.sum(m,lb,range(1,n+1)); m=np.isin(lb,[k+1 for k,z in enumerate(sz) if z>300]); al=nd.gaussian_filter(m.astype(float),.8)[...,None]; h,w=m.shape; bg=np.ones((h,w,1))*np.linspace(158,128,h)[:,None,None]*np.array([.96,1.,1.05]); L.append(Image.fromarray(np.clip(A*al+bg*(1-al),0,255).astype('u1')))
        row(L,sys.argv[1],int(os.environ.get('COL','3'))); print(b.err[-2:])
asyncio.run(main())
