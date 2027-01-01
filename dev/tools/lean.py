import sys,os; from shot import *
from play import AUTOJS
async def main():
    async with B("game.html?test=1&st=1&pr=.5",w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; document.body.dataset.m='cine'; for(const w of ['lai']) if(!E.pw[w]) await QQ.pawn(w,w); }")
        for w in ('boy','lai'):
            for v in (0,1.6,2.8,4,5.2):
                print(w,v,await b.ev("""([w,v])=>{ for(const p of E.L){p.on=false;} const p=E.pw[w]; p.show(true); if(p.w) p.take(null); p.look=null; const X=ST_.cx(-36); p.put([X,0,-36],0); p.rest(1); if(v>0) p.go(v,.2); let a=0,h=0,n=0,sl=0,lo=9,hi=-9; const D=180/Math.PI,ang=(q,r)=>Math.atan2(r[2]-q[2],r[1]-q[1])*D; let pf=null; for(let i=0;i<180;i++){ p.vel=[0,v]; p.v=v; if(v>0){ p.yaw=0; p.p=[p.p[0],QQ.surfH(p.p[0],p.p[2]+v/60),p.p[2]+v/60]; } tick(1/60); if(i>60){ n++; a+=ang(p.pelvis(),p.bone('neck')); const m=p.r.M?p.r.M:null; h+=ang(p.bone('neck'),p.bone('head')); const y=p.pelvis()[1]-p.p[1]; lo=Math.min(lo,y); hi=Math.max(hi,y);} } return ['軀幹前傾',+(a/n).toFixed(1),'頭頸',+(h/n).toFixed(1),'骨盆高',+lo.toFixed(3),+hi.toFixed(3),'腿長比',+(p.r.kl||0).toFixed(3)].join(' '); }""",[w,v]))
asyncio.run(main())
