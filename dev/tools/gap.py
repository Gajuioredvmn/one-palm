"""每一掌打中時，手掌離要打的地方多遠：gap.py st 秒數"""
import sys,os,json,time; os.environ.setdefault("WEB","/home/claude/wx/web3"); from shot import *
from play import AUTOJS
async def main():
    st,dur=sys.argv[1],float(sys.argv[2])
    async with B(f"game.html?test=1&st={st}&pr=.4",w=300,h=540) as b:
        await b.ev("()=>{E.skill=.7;}"); await b.ev(AUTOJS); await b.ev("""()=>{ window.GP=[]; window.GQ=[]; const SGS=[['pelvis','spine2',.125],['spine2','spine3',.135],['spine3','neck',.09],['head','head',.105],['uarmL','larmL',.05],['uarmR','larmR',.05],['larmL','handL',.045],['larmR','handR',.045],['thighL','shinL',.075],['thighR','shinR',.075],['shinL','footL',.055],['shinR','footR',.055]]; const near=(pts,q)=>{ let m=9,w=''; for(const a of pts) for(const [x,y,R] of SGS){ const A=q.bone(x),C=q.bone(y),v=[0,1,2].map(k=>C[k]-A[k]),vv=v[0]*v[0]+v[1]*v[1]+v[2]*v[2]||1e-6; let t=((a[0]-A[0])*v[0]+(a[1]-A[1])*v[1]+(a[2]-A[2])*v[2])/vv; t=Math.max(0,Math.min(1,t)); const d=Math.hypot(a[0]-A[0]-v[0]*t,a[1]-A[1]-v[1]*t,a[2]-A[2]-v[2]*t)-R*q.s; if(d<m){m=d;w=x;} } return [m,w]; };
 E.mark=(n,d)=>{ if(n.startsWith('刀到')||n.startsWith('扁擔')){ const u=B.cur; const L=B.U.filter(v=>v.pw.on); const at=L.find(v=>v.at&&v.busy&&v.pw.m&&n.includes(v.pw.m.n)); if(at){ const p=at.pw,T=at.at.pw,pts=[]; if(p.w&&p.w.p&&!/kick|bash|grab|double|leap|elbow/.test(p.m.n)) for(let i=0;i<=16;i++) pts.push(p.tip(p.w.k==='pole'?-1+i/8:.15+i*.055)); else pts.push(p.bone('handR'),p.bone('handL'),p.bone('footR'),p.bone('footL'),p.bone('uarmL'),p.bone('uarmR'),p.palmAt('R'),p.palmAt('L')); const r=near(pts,T); GQ.push([at.n,n,+(r[0]*100).toFixed(1),r[1],at.at.n,T.m&&T.m.n,'倒'+at.at.down,'人距'+Math.hypot(p.pelvis()[0]-T.pelvis()[0],p.pelvis()[2]-T.pelvis()[2]).toFixed(2),'t'+p.m.t.toFixed(2),'Tt'+(T.m?T.m.t.toFixed(2):'')]); } return; } if(!n.startsWith('打到')) return; const z=n.split(' ')[1],mv=n.split(' ')[2]; window.PEND={z,mv,n:0}; }; }""")
        t0=time.time(); last=None
        while time.time()-t0<dur:
            r=await b.ev("""async()=>{ E.nor=1; for(let i=0;i<600;i++){ tick(1/60); const Q=window.PEND; if(Q){ Q.n++; if(Q.n===4){ const u=B.cur&&B.cur.hero?B.cur:B.U.find(v=>v.hero); let bt=null,bd=9; const c=u.pw.palmAt('R'); for(const v of B.U) if(v.side==='f'){ let zz; try{ zz=v.pw.zone(Q.z);}catch(e){continue;} const d=Math.hypot(c[0]-zz[0],c[1]-zz[1],c[2]-zz[2]); if(d<bd){bd=d;bt=v;} } if(bt){ const zz=bt.pw.zone(Q.z); GP.push([bt.n,Q.z,Q.mv,+(bd*100).toFixed(1),+((c[1]-zz[1])*100).toFixed(1),bt.pw.m&&bt.pw.m.n,S_().st]); } window.PEND=null; } } if(i%12===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack); if(document.querySelector('#endm.on')) return 'end'; } return null; }""")
            if r: print(r); break
        G=json.loads(await b.ev("()=>JSON.stringify(GP)")); print('掌數',len(G)); Q=json.loads(await b.ev("()=>JSON.stringify(GQ)")); print('刀棍',len(Q)); Q.sort(key=lambda q:-abs(q[2])); [print('  ',q) for q in Q[:26]]; 
        import collections; D=collections.defaultdict(list)
        for g in G: D[(g[0],g[1],g[2])].append((g[3],g[4],g[5]))
        for k,v in sorted(D.items(),key=lambda x:-max(a[0] for a in x[1]))[:40]: print(k,[a for a in v][:4])
asyncio.run(main())
