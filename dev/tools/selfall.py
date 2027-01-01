"""每個會打的人 × 每一段動作（拿著自己的兵器）：自己碰自己多深。python3 selfall.py [人,人] [動作正規式] → r/sa.txt"""
import sys,json; from shot import *; from play import AUTOJS
async def main():
    who=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else ['boy','lai','old','t1','t2','t3','g1','g2','g3','g4','f2','f3']
    rx=sys.argv[2] if len(sys.argv)>2 else '.'
    async with B("game.html?test=1&st=7&nat=1&pr=.4",w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.upd=null; if(E.enc) E.enc.clearAll(); E.enc=null; E.auto=null; E.tasks.length=0; }")
        out=[]
        for k in who:
            r=await b.ev("""async([ks,rx])=>{ const X=ST_.cx(74)-1, RX=new RegExp(rx); let p=E.pw[ks]; if(!p){ let u=null; QQ.mkFoe('c_'+ks,ks).then(x=>u=x).catch(e=>u={e}); while(!u) await new Promise(r=>setTimeout(r,5)); p=u.pw; } if(!p) return []; for(const q of E.L) q.show(q===p); p.look=null; const out=[]; for(const n of QQ.CLN()){ if(!RX.test(n)||/^(w_|c_sit)/.test(n)) continue; const T=QQ.CLD(n), R={}; p.palm=p.pre=null; p.jt=null; p.ts=null; p.tl=null; p.put([X,0,74],0); p.play(n,{t:0,k:0,rate:1,yaw:0}); for(let t=0;t<Math.min(T,8);t+=1/30){ p.step(1/30,null); const d=p.selfDepth(); for(const k in d) if(d[k]>.015){ const q=R[k]||=[0,0,0]; q[0]++; if(d[k]>q[1]){ q[1]=d[k]; q[2]=p.m?p.m.t:0; } } } for(const k in R) out.push([p.name,ks,n,k,...R[k]]); if(out.length%5===0) await new Promise(r=>setTimeout(r,0)); } p.show(false); return out; }""",[k,rx]); out+=r; print(k,len(r),'最深',max([x[5] for x in r] or [0])*100,flush=True)
        out.sort(key=lambda x:-x[4]*x[5]); open('r/sa.txt','w').write('\n'.join(f'{x[4]}格 {x[5]*100:.1f}公分 {x[1]} {x[2]} {x[3]} @{x[6]:.2f}' for x in out)); print('錯',b.err[-2:])
asyncio.run(main())
