"""每個人、每一段會用到的動作，自己碰自己有多深（舊＝沒有這支腳本、新＝有）：python3 clipself.py [起點] → r/csv.txt"""
import sys,json; from shot import *
from play import AUTOJS
async def main():
    st=sys.argv[1] if len(sys.argv)>1 else '5'
    async with B(f'game.html?test=1&st={st}&pr=1',w=300,h=360) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; }")
        r=await b.ev("""async()=>{ const L=[...new Set([...E.L,...Object.values(E.pw||{})])].filter(p=>p.C), seen={}, out=[]; const names=QQ.CLN(); for(const p of L.filter(p=>['阿掌','老賴'].includes(p.name))){ const key=p.C.key||p.name; if(seen[key]) continue; seen[key]=1; const X=ST_.cx(-24); p.show(true); p.w&&p.take(null); for(const n0 of names.filter(n=>/^(r_up|r_|h_|f_|l_|d_|k_)/.test(n))) for(const mir of [true]){ const n=n0; if(/^(w_|c_sit)/.test(n)) continue; const T=QQ.CLD(n); const R=[{},{}], VM=[[0,'',0],[0,'',0]]; for(const mode of [0,1]){ const PV={}; p.noTc=mode?0:1; p.jt=null; p.ts=null; p.put([X,0,-24],0); p.look=null; p.play(n,{t:0,k:0,rate:1,yaw:0,mir}); p.noFt=0; for(let t=0;t<Math.min(T,9);t+=1/30){ p.step(1/30,null); if(t>.1){ const O=p.pelvis(); for(const b of ['handL','handR','larmL','larmR','footL','footR','shinL','shinR']){ const q=p.bone(b),v=[q[0]-O[0],q[1]-O[1],q[2]-O[2]]; const o=PV[b]; if(o){ const sp=Math.hypot(v[0]-o[0],v[1]-o[1],v[2]-o[2])*30; if(sp>VM[mode][0]) VM[mode]=[sp,b,p.m?p.m.t:0]; } PV[b]=v; } } const d=p.selfDepth(); for(const k in d) if(d[k]>.006){ const q=R[mode][k]||=[0,0,0]; q[0]++; if(d[k]>q[1]){ q[1]=d[k]; q[2]=p.m?p.m.t:0; } } } } out.push([p.name,key,n,R[0],R[1],VM[0],VM[1]]); } await new Promise(r=>setTimeout(r,0)); } return JSON.stringify(out); }""")
        D=json.loads(r); f=open(f'r/csv.txt','w'); tot=[{},{}]
        J=[(v[0]-u[0],nm,n,[round(u[0],1)]+u[1:],[round(v[0],1),v[1],round(v[2],2)]) for nm,key,n,a,c,u,v in D if v[0]>u[0]+1.5]; J.sort(reverse=True); print('變快',len(J)); [print(' ',*j[1:]) for j in J[:30]]
        for nm,key,n,a,c,_,_ in D:
            if not a and not c: continue
            sh=lambda q:' '.join(f'{k}{v[0]}格{v[1]*100:.1f}cm@{v[2]:.1f}' for k,v in sorted(q.items(),key=lambda x:-x[1][1]))
            f.write(f'{nm} {n} 舊[{sh(a)}] 新[{sh(c)}]\n')
            for i,q in enumerate((a,c)):
                for k,v in q.items(): t=tot[i].setdefault(k,[0,0,0]); t[0]+=v[0]; t[1]=max(t[1],v[1]); t[2]+=1
        for i in (0,1): print('舊新'[i],{k:(v[0],round(v[1]*100,1),v[2]) for k,v in tot[i].items()})
        print(b.err[-3:])
asyncio.run(main())
