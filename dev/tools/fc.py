import sys,os; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B(f"game.html?test=1&st={os.environ.get('ST','3')}&pr=1",w=300,h=360) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; document.body.dataset.m='cine'; }")
        for f in sys.argv[3].split(','):
            u=await b.ev("""([wh,f])=>{ for(const p of E.L){p.on=false;p.C.group.visible=false;} const p=E.pw[wh]; p.show(true); p.look=null; const X=ST_.cx(-24); p.put([X,0,-24],0); p.rest(1); if(f) p.C.face.set(f,1,30); E.nor=1; for(let i=0;i<60;i++) tick(1/60); const c=E.cam.clone(),q=p.head(),y=(p.bodyYaw()+15)*Math.PI/180; c.position.set(q[0]+Math.sin(y)*1.2,q[1]+.02,q[2]+Math.cos(y)*1.2); c.lookAt(q[0],q[1]+.02,q[2]); c.fov=20; c.updateProjectionMatrix(); c.updateMatrixWorld(true); c.matrixWorldInverse.copy(c.matrixWorld).invert(); E.gfx.dof.value.y=0; E.gfx.render(E.sc,c); return E.gfx.r.domElement.toDataURL('image/png'); }""",[sys.argv[2],f]); L.append(im(u))
        row(L,sys.argv[1],8); print(b.err[-2:])
asyncio.run(main())
