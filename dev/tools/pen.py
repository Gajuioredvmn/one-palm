import asyncio,sys,json; from shot import *
lv=int(sys.argv[1]); t0,t1,st=map(float,sys.argv[2:5])
async def go():
    async with B('index.html?test=1',300,200) as b:
        r=await b.ev("""([lv,t0,t1,st])=>{api.begin(lv);let n=0;while(G.mode==='charge'&&n++<999)api.step(1/60);const J=F.M.jp||F.rig.J||null;const o=[Object.keys(H.rig.ix).filter(k=>/R/.test(k)).join()];
          const inv=(q,v)=>{const x=-q[0],y=-q[1],z=-q[2],w=q[3],tx=2*(y*v[2]-z*v[1]),ty=2*(z*v[0]-x*v[2]),tz=2*(x*v[1]-y*v[0]);return [v[0]+w*tx+y*tz-z*ty,v[1]+w*ty+z*tx-x*tz,v[2]+w*tz+x*ty-y*tx];};
          const fr=(x,y)=>{const Y=[1.2,1.36,1.44,1.48,1.52,1.56,1.62],Z=[.178,.170,.155,.134,.095,.084,.10];let i=0;while(i<5&&y>Y[i+1])i++;const u=Math.max(0,Math.min(1,(y-Y[i])/(Y[i+1]-Y[i])));return (Z[i]+(Z[i+1]-Z[i])*u)*Math.sqrt(Math.max(0,1-(x/.24)**2));};
          for(let T=t0;T<=t1;T+=st){H.rig.solve(G.HS,T,{p:[0,.03,0],yaw:0});F.rig.solve(G.FS,T,{p:[0,0,2.6],yaw:180});const q=F.rig.Q[F.rig.ix.spine3],p=F.rig.P[F.rig.ix.spine3];const L=[];for(const k of Object.keys(H.rig.ix)){if(!/^(handR|f\\d+R)$/.test(k))continue;const a=H.rig.P[H.rig.ix[k]],v=inv(q,[a[0]-p[0],a[1]-p[1],a[2]-p[2]]),x=v[0],y=v[1]+1.372,z=v[2]-.061;L.push([k,z-fr(x,y),x,y,z]);}L.sort((a,b)=>a[1]-b[1]);const hh=H.rig.P[H.rig.ix.head],fh=F.rig.P[F.rig.ix.head];o.push(T.toFixed(3)+' '+L.slice(0,4).map(l=>l[0]+':'+l.slice(1).map(v=>v.toFixed(3)).join('/')).join('  ')+' 頭距 '+Math.hypot(hh[0]-fh[0],hh[1]-fh[1],hh[2]-fh[2]).toFixed(2));}
          return o.join('\\n')}""",[lv,t0,t1,st]); print(r)
asyncio.run(go())
