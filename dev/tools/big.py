"""大圖：python3 big.py NAME hero|foe clip t md 'cam;cam'  cam=x,y,z,tx,ty,tz,fov（相對骨盆）"""
import sys; from shot import *
async def main():
    nm,who,ex,ts,md,cams=sys.argv[1:7]; C='H' if who=='hero' else 'F'; bare=len(sys.argv)>7
    async with B('t_mv.html') as b:
        await b.ev(f"go({int(who=='hero')},{int(who!='hero')})"); out=[]
        for t in ts.split(','):
            r=await b.ev("""([ex,C,T1,md,cams,bare])=>{const c=window[C],r=c.rig,O={p:[0,0,0],yaw:0};window.PH=T1;const T=(0,eval)('('+ex+')');U.uKey.value=[.1,.35,.9,.7];r.sv={};r.two=md==='two'?1:0;const X=t=>{if(md!=='two'&&md!=='g'&&C==='H')r.push=md==='hilt'?Math.min(1,t/.3):md==='cut'?Math.max(0,1-Math.max(0,t-.08)/.2):Math.min(1,t/.28);if(md==='hilt'){r.B={m:0,w:1,s:0};r.hw=0;return{hold:Math.min(1,t/.35),hilt:{k:Math.min(1,t/.36),s:0}}}if(md==='cut'){r.B={m:1,w:Math.max(0,1-t/.05),s:.03};r.hw=1;return{}}if(md==='sheathe'){const S=(a,b,x)=>{const u=Math.max(0,Math.min(1,(x-a)/(b-a)));return u*u*(3-2*u)},a=S(.36,.54,t),s=.70*(1-S(.56,1.02,t));r.B={m:1,w:a,s};r.hw=1;return{hold:S(.1,.35,t),hilt:{k:a,s}}}return{}};
              const t0=0;r.solve(T,0,O,{dt:-1,...X(t0)});c.cloth.reset();for(let i=0;i<30;i++)c.cloth.step(1/60,wf,0);for(let t=t0;t<T1;t+=1/60){r.solve(T,md==='g'?0:t,O,{dt:1/60,...X(t)});c.cloth.step(1/60,wf,0);}
              const vis=[];if(bare)c.meshes.forEach(m=>{if(m.geometry.isInstancedBufferGeometry||!m.geometry.attributes.bi){vis.push(m);m.visible=false;}});const p=r.P[0],o=[];g.sunC=[0,1,p[2]/2];for(const v of cams)o.push(view(480,480,[p[0]+v[0],v[1],p[2]+v[2]],[p[0]+v[3],v[4],p[2]+v[5]],v[6]));vis.forEach(m=>m.visible=true);const i=r.info;return [o,'扭'+(i.qR||0).toFixed(0)+' 腕'+i.wR.toFixed(0)+' 偏'+(i.er||0).toFixed(0)+' 肘轉'+(i.vR||0).toFixed(0)];}""",[ex,C,float(t),md,[[float(x) for x in c.split(',')] for c in cams.split(';')],bare]); print(t,r[1]); out+=[im(x) for x in r[0]]
        row(out,f'r/{nm}.jpg',len(cams.split(';')))
asyncio.run(main())
