"""兵器每一招：打到那一刻，刀身／棍頭的高度對不對（該打肩就在肩、該打腿就在腿）"""
from shot import *
from play import AUTOJS
import json
async def main():
    async with B("game.html?test=1&st=7&nat=1&pr=.4",w=300,h=400) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ for(let i=0;i<30;i++) tick(1/30); }")
        r=await b.ev("""async()=>{ const O=[]; const get=async k=>{ let u=null; QQ.mkFoe('z_'+k,k).then(x=>u=x); while(!u) await new Promise(r=>setTimeout(r,5)); return u; }; const H={chest:1.27,belly:1.0,sholL:1.40,face:1.50,leg:.35,ribL:1.12,chin:1.42}; for(const [k,ids] of [['t1',['chop','diag','backhand','spin','drag','feint','stag','low']],['f2',['dslash1','dslash2','dthrust','dfall']],['g1',['p_smash','p_sweep','p_low','p_jab','p_butt','=up','=wild']]]){ const u=await get(k),p=u.pw; p.show(true); if(u.d.w) p.take(u.d.w,{...(u.d.wo||{}),mode:u.d.mode}); p.look=null; for(const id of ids){ const mv=id[0]==='='?QQ_ST.POLE[id.slice(1)]:QQ_ST.move(id); const L=[]; const c0=mv.tc; for(let s=c0-.30;s<=c0+.161;s+=1/60){ p.ck={}; const c=QQ_ST.contact(p,mv,s); L.push([+s.toFixed(3),+c.q[1].toFixed(2),+c.r.toFixed(2)]); } O.push([k,id,mv.n,mv.z,H[mv.z],c0,L]); } p.show(false); } return O; }""")
        for k,id,n,z,h,tc,L in r:
            at=min(L,key=lambda x:abs(x[0]-tc)); best=min(L,key=lambda x:abs(x[1]-h)*1.0+abs(x[0]-tc)*.35-min(x[2],1.1)*.35)
            print(f'{k} {id:8s} {z:6s} 目標高{h:.2f} 現在 t{tc} 高{at[1]} 遠{at[2]}  | 最好 t{best[0]} 高{best[1]} 遠{best[2]}   ',' '.join(f'{x[1]}/{x[2]}' for x in L[6::3]))
asyncio.run(main())
