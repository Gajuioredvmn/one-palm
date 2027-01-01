"""扁擔穿身體：發生在哪一步、哪個動作"""
import sys,os,json; from shot import *
from play import AUTOJS
src=open('poltest.py').read(); i=src.index('r=await b.ev("""')+len('r=await b.ev("""'); j=src.index('""",int(os.environ',i); JS=src[i:j]
JS=JS.replace("if(m>.02) add('穿身體',m); }","if(m>.02){ add('穿身體',m); add('  在 '+p.m.n+(p.bl?' 接中':' 接完'),m); add('  poleH後 '+(PEN(p.r,p.r.dbg)>.02?'已穿':'沒穿'),m); add('  wpnOut後 '+((window.WO||0)>.02?'已穿':'沒穿'),m); } }")
JS=JS.replace("async(N)=>{","async(N)=>{ window.PEN=(r,d)=>{ if(!d) return -1; let m=0; for(let j=0;j<=60;j++){ const s=[0,1,2].map(k=>d.m[k]+d.ax[k]*(-.93+1.86*j/60)),t=r.tcPen(s,.008).m; if(t>m) m=t; } return m; }; { const p=E.pw.lai,o=p.wpnOut; p.wpnOut=function(d){ window.WI=PENP(this); o.call(this,d); window.WO=PENP(this); }; window.PENP=p=>{ const a=p.r.wpnAt(),off=-(p.pd||.4)/2+(p.w.sl||0),ax=[2*(a.q[0]*a.q[1]-a.q[3]*a.q[2]),1-2*(a.q[0]*a.q[0]+a.q[2]*a.q[2]),2*(a.q[1]*a.q[2]+a.q[3]*a.q[0])]; let m=0; for(let j=0;j<=60;j++){ const s=[0,1,2].map(k=>a.c[k]+ax[k]*(off-.93+1.86*j/60)),t=p.r.tcPen(s,.008).m; if(t>m) m=t; } return m; }; }",1)
async def main():
    async with B(f"game.html?test=1&st=1&pr=.3",w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; document.body.dataset.m='cine'; }")
        r=await b.ev(JS,int(os.environ.get('N','400'))); print(r[0]); [print('  ',k,v) for k,v in sorted(r[1].items(),key=lambda x:-x[1][0])]; print(b.err[-2:])
if __name__=="__main__": asyncio.run(main())
