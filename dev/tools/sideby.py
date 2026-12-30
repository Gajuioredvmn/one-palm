"""新舊並排：站、走、跑（同一個鏡頭）python3 sideby.py out 誰 [資料夾]"""
import sys,shot; from shot import *
out,who=sys.argv[1:3]
if len(sys.argv)>3: _s=shot.serve; shot.serve=lambda port,d=None: _s(port,sys.argv[3])
from play import AUTOJS
async def main():
    pg='index.html' if len(sys.argv)>3 else 'game.html'; L=[]
    async with B(f'{pg}?test=1&st=1&pr=1',w=300,h=560) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; G.dim=1; document.querySelector('#ui').style.display='none'; }")
        await b.ev("async(who)=>{ if(!E.pw[who]) await QQ.mkFoe(who,who); const p=E.pw[who]; for(const q of E.L) if(q!==p) q.show(false); p.show(true); document.body.dataset.m='cine'; p.look=null; p.put([ST_.cx(-30),0,-30],0); }",who)
        for v,a,phs in ((0,0,(0,)),(0,90,(0,)),(1.45,90,(.0,.25)),(4.1,90,(.0,.17,.33,.5)),(4.1,150,(.1,))):
            for ph in phs:
                await b.ev("""([who,v,a,ph])=>{ const p=E.pw[who]; for(let i=0;i<70;i++){ const x=ST_.cx(-30); let z=p.p[2]+v/60; if(z>-20){ z-=10; p.C.cloth.shift(0,0,-10); } if(v>0){ if(p.m) p.go(v,.1); p.v=p.vT=v; if(i>45) p.ph=ph+(i-69)/60*1.4+1; } p.p=[x,QQ.groundH(x,z),z]; p.yaw=0; E.nor=i===69?0:1; const y=a*Math.PI/180; G.view=()=>{ const g=QQ.groundH(p.p[0],p.p[2]); return {p:[p.p[0]+Math.sin(y)*4.4,g+1.0,p.p[2]+Math.cos(y)*4.4],t:[p.p[0],g+.92,p.p[2]],f:30,d:4.4,dof:0,see:null}; }; G.vo={k:0}; G.camS=null; tick(1/60); } }""",[who,v,a,ph])
                L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'))
    row(L,out,9)
asyncio.run(main())
