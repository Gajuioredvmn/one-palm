"""對打檢查：主角站原點面向 +z；對手在 d 公尺外出刀。python3 t_pair.py NAME kind clip d 'dt,..(相對砍到的瞬間)' cams"""
import sys; from shot import *
async def main():
    nm,kind,clip,d,ts,cams=sys.argv[1:7]
    async with B('t_mv.html') as b:
        await b.ev("go(1,1)")
        r=await b.ev("""([kind,clip,d,ts,cams])=>{const s=AN.swing(kind),o=[];window.sh=[];const FO={p:[0,0,d],yaw:180},HO={p:[0,0,0],yaw:0};H.rig.solve(AN.HG,0,HO,{dt:-1});F.rig.solve(AN.FOE.idle,0,FO,{dt:-1});H.cloth.reset();F.cloth.reset();
          const seg=()=>{const q=F.rig.Q[F.rig.ix.wpn],p=F.rig.P[F.rig.ix.wpn],R=(v)=>{const [x,y,z,w]=q,tx=2*(y*v[2]-z*v[1]),ty=2*(z*v[0]-x*v[2]),tz=2*(x*v[1]-y*v[0]);return [v[0]+w*tx+y*tz-z*ty+p[0],v[1]+w*ty+z*tx-x*tz+p[1],v[2]+w*tz+x*ty-y*tx+p[2]]};return [R([0,.12,0]),R([0,BL,0])]};
          let t=0,k=0,mn=9,mt=0;while(k<ts.length){const T=s.tI+ts[k];while(t<T-1e-4){t+=1/120;const u=t-s.tI;if(clip!=='PARRY'&&clip!=='BLOCK'||u<0)F.rig.solve(s.T,t,FO,{dt:1/120});else {const S=F.rig;S.solve(clip==='PARRY'?AN.recoil(kind):s.T,clip==='PARRY'?u:t,FO,{dt:1/120});}
            const c=AN[clip],hu=u+(clip==='PARRY'||clip==='BLOCK'?.08:clip==='HURT'?.02:.3),fx={dt:1/120};if(clip==='PARRY'&&u>-.08&&u<.1){const [a,e]=seg(),m=[0,1,2].map(i=>a[i]+(e[i]-a[i])*.42);fx.tR=[m[0]-.055,m[1]-.09,m[2]-.085,Math.min(1,(u+.08)/.07)*(1-Math.max(0,u)/.1)];}
            H.rig.solve(hu>0?c:AN.HG,Math.max(0,hu),HO,fx);if(t*60%1<.5){H.cloth.step(1/60,wf,0);F.cloth.step(1/60,wf,0);}
            const [a,e]=seg();for(const cp of H.cloth.caps||[]){} for(const [bn,r] of [['head',.10],['spine3',.13],['spine2',.13],['pelvis',.13],['neck',.06]]){const c0=H.rig.get(bn),p=[c0[0],c0[1]+(bn==='head'?.08:0),c0[2]];let bd=9;for(let i=0;i<=20;i++){const q=[0,1,2].map(j=>a[j]+(e[j]-a[j])*i/20);bd=Math.min(bd,Math.hypot(q[0]-p[0],q[1]-p[1],q[2]-p[2])-r);}if(bd<mn){mn=bd;mt=[bn,(t-s.tI).toFixed(2)];}}}
            const [a,e]=seg();o.push(ts[k]+': 刀根'+a.map(v=>v.toFixed(2))+' 刀尖'+e.map(v=>v.toFixed(2))+' 右手'+H.rig.P[H.rig.ix.handR].map(v=>v.toFixed(2))+' 腕'+H.rig.info.wR.toFixed(0)+' 臂超'+H.rig.info.aR.toFixed(1));g.sunC=[0,1,d/2];for(const v of cams)sh.push(view(480,520,v.slice(0,3),v.slice(3,6),v[6]));k++;}return o.join('\\n')+'\\n最近 '+mn.toFixed(3)+' '+mt;}""".replace('BL',BL),[kind,clip,float(d),[float(x) for x in ts.split(',')],[[float(v) for v in x.split(',')] for x in cams.split(';')]]); print(r)
        row([im(x) for x in await b.ev("sh")],f'r/{nm}.jpg',int(sys.argv[7]) if len(sys.argv)>7 else 6)
BL='.87'
asyncio.run(main())
