import sys; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B('game.html?test=1&st=5&pr=1',w=300,h=620) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }")
        for spot,mode in (('grove',0),('post',0),('grove',1),('grove',2)):
            r=await b.ev("""async([spot,mode])=>{ const W_=ST_.W||window.W_; const g=spot==='grove'?[...QQ.grove]:null; const p=E.pw.boy; const T=g?[g[0],g[1]-.9]:[-4.0+ST_.cx(-20.4),-20.4]; let n=0; p.put([T[0]+1.6,0,T[1]-2.4],0); const O=[]; let got=0; for(;n<900;n++){ const P=p.pelvis(), a=Math.atan2(T[0]-P[0],T[1]-P[2]); const l=Math.hypot(T[0]-P[0],T[1]-P[2]); E.autoRoam=()=>{ const c=G.cy*Math.PI/180; const d=c-a; G.joy=l>1.2?[Math.sin(d)*.5,Math.cos(d)*.5]:[0,0]; }; tick(1/30); if(n%6===0) await new Promise(r=>setTimeout(r,0)); const t=document.querySelector('#act')?.textContent; if(t&&/練/.test(t)&&l<1.9){ got=1; break; } } return ['到',n,got,document.querySelector('#act')?.textContent]; }""",[spot,mode]); print(spot,r); break
asyncio.run(main())
