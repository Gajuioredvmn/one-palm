"""每種倒地接起身：python3 rise.py out [誰] → 連續圖＋量腳、骨盆轉動速度"""
import sys; from shot import *
from play import AUTOJS
from PIL import ImageDraw
import re as R
RE=[(m[0],float(m[1]),float(m[2])) for m in R.findall(r"n: '(\w+)', t0: ([.\d]+), te: ([.\d]+), fall: [1-9]",open('js/strike.js').read())]
async def main():
    out=sys.argv[1]; who=sys.argv[2] if len(sys.argv)>2 else 'boy'
    async with B('game.html?test=1&st=1&pr=1',w=260,h=230) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }")
        L=[]
        for n,t0,te in dict.fromkeys(RE):
            r=await b.ev("""async([who,n,t0,te])=>{ const p=E.pw[who]; const X=ST_.cx(-26)+1; if(who!=='boy') p.show(true); window.RS=null; E.camFn=null; document.body.dataset.m='cine'; p.put([X,0,-46],40); p.play(n,{t:t0,to:te,k:.07}); let im=[],mx=0,mw=0,mh=0,at=''; const shoot=async()=>{ E.nor=0; const q=p.pelvis(); E.shotCam&&0; G.camS&&0; const c=E.cam; const r0=E.rend; tick(1e-5); }; let rs=0,pf=null; for(let i=0;i<600;i++){ if(!rs&&p.m.t>=te-1e-3){ rs=1; const b=p.rise([['r_up1',.2,1.4,2.85],['r_up2',0,1.3,2.87],['r_up3',.4,1.4,2.6,.10]]); at=JSON.stringify({n:b.n,t:+b.t.toFixed(1),mir:b.mir,c:+b.c.toFixed(2)}); p.play(b.n,{t:b.t,to:b.te,mir:b.mir,O:b.O,k:.30,rate:1.75}); pf=null; } const cut_=()=>{ const q=p.pelvis(); return {p:[q[0]+1.9,QQ.surfH(q[0],q[2])+1.0,q[2]+1.7],t:[q[0],QQ.surfH(q[0],q[2])+.45,q[2]],f:50}; }; E.force=cut_; tick(1/60); if(rs){ const Q=p.r.Q[0],F=['footL','footR','head'].map(k=>[...p.bone(k)]); if(pf){ const d=Math.abs(Q[0]*pf.Q[0]+Q[1]*pf.Q[1]+Q[2]*pf.Q[2]+Q[3]*pf.Q[3]),w=2*Math.acos(Math.min(1,d))*60*57.3; mw=Math.max(mw,w); for(let k=0;k<2;k++){ const v=Math.hypot(...F[k].map((x,j)=>x-pf.F[k][j]))*60; mx=Math.max(mx,v); } mh=Math.max(mh,Math.hypot(...F[2].map((x,j)=>x-pf.F[2][j]))*60); } pf={Q:[...Q],F}; if(rs%9===1||rs===1){ im.push(1); return_=1; } rs++; if(rs>110) break; } } return [n,at,'腳'+mx.toFixed(1),'頭'+mh.toFixed(1),'骨盆轉'+mw.toFixed(0)+'度/秒']; }""",[who,n,t0,te]); print(*r)
asyncio.run(main())
