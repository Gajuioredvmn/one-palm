import sys; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=1&pr=.3',w=160,h=260) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }")
        print(await b.ev("""async()=>{ const p=E.pw.boy,out=[]; p.put([ST_.cx(-26)+1,0,-46],0); G.cy=0; let pf={}; for(let i=0;i<300;i++){ const tt=i/60; E.autoRoam=()=>{ G.joy=(tt%1.6)<.9?[0,1]:[0,0]; }; tick(1/60); for(const s of 'LR'){ const t=p.bone('toe'+s),g=QQ.surfH(t[0],t[2]),h=t[1]-g-.02,o=pf[s]; if(o&&h<.012&&o[1]<.012){ const v=Math.hypot(t[0]-o[0][0],t[2]-o[0][2])*60; if(v>.25) { const l=p.ft_[s]; out.push(tt.toFixed(2)+' '+s+' v'+v.toFixed(2)+' '+(p.m?p.m.n:'走'+p.v.toFixed(1))+' bl'+(p.bl?(p.bl.t/p.bl.T).toFixed(2):'-')+' on'+l.on+' pv'+l.pv+' c'+l.c.map(x=>x.toFixed(3))+' st'+(l.st?l.st.t.toFixed(2):'-')+' up'+l.up.toFixed(3)+' h'+h.toFixed(3)+' lv'+(l.v||0).toFixed(1)); } } pf[s]=[t,h]; } } return out.join('\\n'); }"""))
asyncio.run(main())
