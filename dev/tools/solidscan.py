"""整張地圖：人站得到的地方，身體有沒有泡在東西裡：python3 solidscan.py st x0 x1 z0 z1 [out]"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st=sys.argv[1]; bx=[float(v) for v in sys.argv[2:6]]
    async with B(f'game.html?test=1&st={st}&pr=.5',w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }")
        print(await b.ev("""async([x0,x1,z0,z1])=>{ const info=[]; const C=.06, W=Math.ceil((x1-x0)/C), H=Math.ceil((z1-z0)/C); const G_=new Uint8Array(W*H), T_=new Uint8Array(W*H); const cxz=z=>ST_.cx(z);
          E.sc.updateMatrixWorld(true); const v=new THREE.Vector3(); let nt=0; const names={};
          E.sc.traverse(o=>{ if(!o.isMesh||!o.visible) return; const g=o.geometry, P=g.attributes.position, A=g.attributes.a; if(!P||!A||g.isInstancedBufferGeometry||P.count<30) return; names[o.name||P.count]=1; const I=g.index?g.index.array:null, n=I?I.length:P.count; const id=i=>A.getX(i);
            for(let t=0;t<n;t+=3){ const a=I?I[t]:t,b=I?I[t+1]:t+1,c=I?I[t+2]:t+2, k=Math.round(id(a)); if([5,12,13,16,10,18].includes(k)) continue; const q=[a,b,c].map(i=>{ v.fromBufferAttribute(P,i).applyMatrix4(o.matrixWorld); return [v.x,v.y,v.z]; }); const L=Math.max(Math.hypot(q[0][0]-q[1][0],q[0][1]-q[1][1],q[0][2]-q[1][2]),Math.hypot(q[0][0]-q[2][0],q[0][1]-q[2][1],q[0][2]-q[2][2]),Math.hypot(q[1][0]-q[2][0],q[1][1]-q[2][1],q[1][2]-q[2][2])); if(L>14) continue; const m=Math.min(90,Math.max(1,Math.ceil(L/.05))); nt++;
              for(let i=0;i<=m;i++) for(let j=0;j<=m-i;j++){ const u=i/m,w=j/m,s=1-u-w, x=q[0][0]*s+q[1][0]*u+q[2][0]*w, y=q[0][1]*s+q[1][1]*u+q[2][1]*w, z=q[0][2]*s+q[1][2]*u+q[2][2]*w; if(z<z0||z>=z1) continue; const X=x-cxz(z); if(X<x0||X>=x1) continue; const h=y-QQ.surfH(x,z); if(h<.22||h>1.65) continue; const at=((z-z0)/C|0)*W+((X-x0)/C|0); G_[at]=1; T_[at]=k; } } });
          // 站得到：push 推不動的位置
          const hit={}; let ok=0,bad=0; for(let z=z0+.3;z<z1-.3;z+=.12) for(let X=x0+.3;X<x1-.3;X+=.12){ const x=X+cxz(z), p=E.pushT([x,0,z],.30); if(Math.hypot(p[0]-x,p[2]-z)>.01) continue; ok++; let n=0,id=0; const R=.17; for(let dz=-R;dz<=R;dz+=C) for(let dx=-R;dx<=R;dx+=C){ if(dx*dx+dz*dz>R*R) continue; const at=((z+dz-z0)/C|0)*W+((X+dx-x0)/C|0); if(G_[at]){ n++; id=T_[at]; } } if(n>1){ bad++; const key=Math.round(X)+','+Math.round(z); const q=hit[key]||=[0,{},0,0]; q[0]++; q[1][id]=1; q[2]+=X; q[3]+=z; } }
          return '面 '+nt+' 站得到 '+ok+' 泡在東西裡 '+bad+'\\n'+Object.entries(hit).sort((a,b)=>b[1][0]-a[1][0]).slice(0,60).map(([k,q])=>q[0]+'點 ('+(q[2]/q[0]).toFixed(2)+', '+(q[3]/q[0]).toFixed(2)+') 材質 '+Object.keys(q[1]).join('/')).join('\\n'); }""",bx))
asyncio.run(main())
