"""特寫：python3 cl.py out 骨頭:角度:距離:視角:高低[,…]  站著（V=速度）；CL=動作:秒"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B(f"game.html?test=1&st={os.environ.get('ST','1')}&pr=1.5",w=480,h=560) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; document.body.dataset.m='cine'; document.querySelector('#ui').style.display='none'; document.querySelector('#lb').style.display='none'; const p=window.PP=E.pw['%s']; p.show(true); if(p.w&&!%s) p.take(null); p.look=null; }"%(os.environ.get('WHO','boy'),os.environ.get('WP','0')))
        await b.ev("""([v,cl,t])=>{ E.nor=1; const p=PP,X=ST_.cx(-36); p.put([X,0,-36],0); p.rest(1); if(v>0) p.go(v,.2); for(let i=0;i<70;i++){ p.vel=[0,v]; p.v=v; if(v>0){ p.yaw=0; p.p=[p.p[0],QQ.surfH(p.p[0],p.p[2]+v/60),p.p[2]+v/60]; } tick(1/60); } if(cl){ p.play(cl,{k:.05,rate:1}); for(let i=0;i<1200&&p.m&&p.m.n===cl&&p.m.t<t;i++) tick(1/60); if(p.m) p.m.rate=0; for(let i=0;i<20;i++) tick(1/60); } }""",[float(os.environ.get('V','0')),(os.environ.get('CL','')+':').split(':')[0],float((os.environ.get('CL','')+':0').split(':')[1] or 0)])
        for q in sys.argv[2].split(','):
            bn,a,D,f,dy=q.split(':')
            u=await b.ev("""([bn,a,D,f,dy])=>{ const p=PP,q=p.bone(bn),y=(p.bodyYaw()+a)*Math.PI/180; const c=E.cam.clone(); c.position.set(q[0]+Math.sin(y)*D,q[1]+dy+.05*D,q[2]+Math.cos(y)*D); c.lookAt(q[0],q[1]+dy,q[2]); c.fov=f; c.updateProjectionMatrix(); c.updateMatrixWorld(true); c.matrixWorldInverse.copy(c.matrixWorld).invert(); for(const o of E.L) o.C.group.visible=o===p; E.gfx.dof.value.y=0; E.gfx.render(E.sc,c); return E.gfx.r.domElement.toDataURL('image/png'); }""",[bn,float(a),float(D),float(f),float(dy)]); L.append(im(u))
        row(L,sys.argv[1],int(os.environ.get('COL','4'))); print(b.err[-2:])
asyncio.run(main())
