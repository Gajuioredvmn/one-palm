"""扛著竹子從出門的地方，走得到村裡每一個可以說話、可以按的地方嗎（格子填色）＋俯視圖"""
import os,sys; os.environ.setdefault("WEB","/home/claude/wx/web3"); from shot import *
from play import AUTOJS
async def main():
    async with B("game.html?test=1&st=1&pr=1",w=360,h=650) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ S_().fl.cutB=1; E.autoRoam=p=>{ G.joy=[0,0]; E.wantAct=0; }; }")
        await b.ev("async()=>{ E.nor=1; for(let i=0;i<900&&!(document.body.dataset.m==='roam'&&document.querySelector('#goal').textContent);i++){ tick(1/30); if(i%9===0) await new Promise(r=>setTimeout(r,0)); } }")
        R=json.loads(await b.ev("""()=>{ const N=E.BND,c0=E.pw.boy.pelvis(),g=.15,x0=c0[0]-16,z0=-62,nx=240,nz=330,ok=new Uint8Array(nx*nz),D=new Float32Array(nx*nz).fill(1e9); for(let j=0;j<nz;j++) for(let i=0;i<nx;i++){ const x=x0+i*g,z=z0+j*g,s=N.sol(x,z,.30); ok[j*nx+i]=N.IN(x,z)?2:s?1:0; } const Q=[[Math.round((c0[0]-x0)/g),Math.round((c0[2]-z0)/g)]]; D[Q[0][1]*nx+Q[0][0]]=0; for(let h=0;h<Q.length;h++){ const [i,j]=Q[h]; for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){ const u=i+a,v=j+b,k=v*nx+u; if(u<0||v<0||u>=nx||v>=nz||ok[k]||D[k]<1e9) continue; D[k]=D[j*nx+i]+g; Q.push([u,v]); } } const P=E.pw,L={}; for(const k of ['he','chief','man','woman','old']) L[k]=P[k].pelvis(); for(const h of E.hotL()) if(h.t&&'拜看練'.includes(h.t)) L[h.t]=h.p(); const out={}; for(const k in L){ const q=L[k]; let m=9,dd=1e9,at=null; for(let j=0;j<nz;j++) for(let i=0;i<nx;i++) if(D[j*nx+i]<1e9){ const e=Math.hypot(x0+i*g-q[0],z0+j*g-q[2]); if(e<m) m=e; if(e<2.0&&D[j*nx+i]<dd){ dd=D[j*nx+i]; at=[+(x0+i*g).toFixed(1),+(z0+j*g).toFixed(1)]; } } out[k]=[q.map(v=>+v.toFixed(1)),'最近'+m.toFixed(2),'路'+dd.toFixed(1),'直線'+Math.hypot(q[0]-c0[0],q[2]-c0[2]).toFixed(1),at]; } return JSON.stringify({c0,out,ok:Array.from(ok).join(''),reach:Array.from(D,v=>v<1e9?1:0).join(''),nx,nz,L,x0,z0,g}); }"""))
        print('棚',await b.ev("""()=>{ const N=E.BND,q=E.pw.he.pelvis(),o=[]; for(let x=q[0]-5;x<q[0]+1;x+=.2) for(let z=q[2]-4;z<q[2]+5;z+=.2){ if(N.IN(x,z)||N.sol(x,z,.42)) continue; let c=0; for(let t=.25;t<1;t+=.05) if(N.sol(q[0]+(x-q[0])*t,q[2]+(z-q[2])*t,.12)) c++; const d=Math.hypot(x-q[0],z-q[2]); if(d<3.6) o.push([+(x-q[0]).toFixed(1),+(z-q[2]).toFixed(1),+d.toFixed(2),c]); } o.sort((a,b)=>a[3]-b[3]||a[2]-b[2]); return JSON.stringify([q,E.pw.he.bodyYaw(),o.slice(0,14)]); }"""))
        print(R['c0']); [print(k,v) for k,v in R['out'].items()]
        a=np.array(list(R['ok']),int).reshape(R['nz'],R['nx']); q=np.array(list(R['reach']),int).reshape(a.shape); I=np.zeros(a.shape+(3,),'u1'); I[q==1]=(90,160,90); I[a==1]=(120,120,120); I[a==2]=(190,90,60)
        for k,p in {**R['L'],'c':R['c0']}.items(): i,j=int((p[0]-R['x0'])/R['g']),int((p[2]-R['z0'])/R['g']); I[max(0,j-1):j+2,max(0,i-1):i+2]=(255,255,0) if k!='c' else (0,255,255)
        Image.fromarray(I[::-1,::-1]).resize((R['nx']*3,R['nz']*3),0).save(sys.argv[1]); print(b.err[-2:])
import json,numpy as np
asyncio.run(main())
