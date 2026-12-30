"""腳滑：python3 slide.py 誰 → 直走各種速度、繞圈、停下時，踩著地的那隻腳每秒滑多少（公尺/秒）"""
import sys; from shot import *
from play import AUTOJS
async def main():
    who=sys.argv[1] if len(sys.argv)>1 else 'boy'
    async with B('game.html?test=1&st=1&pr=.4',w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }")
        print(await b.ev("""async()=>{ const p=E.pw.boy, out=[]; const meas=(name,n,joy)=>{ const S=[],pf={}; let H={L:0,R:0}; for(let i=0;i<n;i++){ E.autoRoam=()=>{ G.joy=joy(i/60); }; tick(1/60); for(const s of 'LR'){ const ix=p.r.ix, a=p.bone('foot'+s), t=p.bone('toe'+s), Q=p.r.Q[ix['foot'+s]]; const g=QQ.surfH?QQ.surfH(a[0],a[2]):QQ.groundH(a[0],a[2]); const f=[t[0]-a[0],0,t[2]-a[2]], fl=Math.hypot(f[0],f[2])||1; const dn=(v=>{ const [x,y,z,w]=Q, q=v, c1=[y*q[2]-z*q[1]+w*q[0], z*q[0]-x*q[2]+w*q[1], x*q[1]-y*q[0]+w*q[2]]; return [q[0]+2*(y*c1[2]-z*c1[1]), q[1]+2*(z*c1[0]-x*c1[2]), q[2]+2*(x*c1[1]-y*c1[0])]; }); const ah=p.r.h[s].ah; const heel=dn([0,-ah+.01,-.045]).map((v,i)=>v+a[i]), ball=[t[0],t[1]-.02,t[2]]; const pts=[heel,ball]; const o=pf[s]; if(o&&i>30) for(let k=0;k<2;k++){ const h1=pts[k][1]-g, h0=o[k][1]-g; if(h1<.014&&h0<.014) S.push(Math.hypot(pts[k][0]-o[k][0],pts[k][2]-o[k][2])*60); } pf[s]=pts; } } S.sort((a,b)=>a-b); out.push(name+' 中位 '+(S[S.length>>1]||0).toFixed(2)+' 90% '+(S[S.length*.9|0]||0).toFixed(2)+' 最大 '+(S[S.length-1]||0).toFixed(2)+' 超過.25的 '+S.filter(v=>v>.25).length+' 筆 '+S.length+' 速度 '+p.v.toFixed(2)); };
          const home=()=>{ p.put([ST_.cx(-26)+1,0,-46],0); G.cy=0; };
          home(); meas('慢走',150,()=>[0,.3]); home(); meas('快走',150,()=>[0,.58]); home(); meas('跑',150,()=>[0,1]); home(); meas('跑繞圈',300,t=>[Math.sin(t*1.6),Math.cos(t*1.6)]); home(); meas('走繞圈',300,t=>[Math.sin(t*1.2)*.5,Math.cos(t*1.2)*.5]); home(); meas('跑停跑停',300,t=>(t%1.6)<.9?[0,1]:[0,0]); return out.join('\\n'); }"""))
asyncio.run(main())
