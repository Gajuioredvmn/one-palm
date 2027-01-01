"""村民手上的事，照時間拍：python3 jobfilm.py 誰 out n t0 t1 dx,dy,dz fov [ty]（鏡頭以他的骨盆為準，x＝他的左邊、z＝前面）"""
import sys
from shot import *
from play import AUTOJS
async def main():
    k,out,n,t0,t1,V,f=sys.argv[1:8]; n=int(n); t0=float(t0); t1=float(t1); V=[float(x) for x in V.split(',')]; ty=float(sys.argv[8]) if len(sys.argv)>8 else .1
    async with B("game.html?test=1&st=10&nat=1&pr=1.4",w=230,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; document.querySelector('#ui').style.display='none'; }")
        await b.ev("([k,v,f,ty])=>{ const p=E.pw[k],c=p.pelvis(),y=p.yaw*Math.PI/180,L=[Math.cos(y),0,-Math.sin(y)],F=[Math.sin(y),0,Math.cos(y)]; const P=c.map((x,i)=>x+L[i]*v[0]+F[i]*v[2]+(i===1?v[1]:0)),T=[c[0]+F[0]*.2,c[1]+ty,c[2]+F[2]*.2]; G.view=()=>({p:P,t:T,f:+f}); G.vo={k:0}; G.camS=null; }",[k,V,float(f),ty]); S=[]
        for i in range(n):
            t=t0+(t1-t0)*i/max(1,n-1)
            await b.ev("([k,t])=>{ const p=E.pw[k]; E.nor=1; p.ps.t=t-70/60; for(let i=0;i<70;i++) tick(1/60); E.nor=0; tick(1/480); E.nor=1; }",[k,t]); S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
        row(S,out,8 if n>=8 else n); print(b.err[:3])
asyncio.run(main())
