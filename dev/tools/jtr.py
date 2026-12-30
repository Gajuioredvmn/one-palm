"""某個人每格的關節角度：python3 jtr.py st t0 t1 名字 頸|左臂|右臂|左腿|右腿"""
import sys; from shot import *
from play import AUTOJS
import rom
async def main():
    st,t0,t1,nm,wh=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4],sys.argv[5]
    async with B(f'game.html?test=1&st={st}&pr=.3',w=160,h=300) as b:
        await b.ev("(s)=>{E.skill=s;}",.7); await b.ev(AUTOJS); await b.ev(rom.ROAM); await b.ev("async()=>{ E.nor=1; for(let i=0;i<20;i++) tick(1/30); }"); await b.ev(rom.JS)
        r=await b.ev("async([t0,t1,nm,wh])=>{ const o=[]; E.nor=1; for(let i=0;i<60*400&&G.t<t1;i++){ "+rom.UNST+""" tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return [String(E.err.stack)]; if(G.t<t0) continue; const p=E.L.find(p=>p.on&&p.name===nm); if(!p) continue; const f=x=>typeof x==='number'?x.toFixed(0):x.map(v=>v.toFixed(2)).join(','); let s=G.t.toFixed(3)+' d'+E.d.toFixed(4)+' cut'+G.cutT.toFixed(2)+' '+(p.m?p.m.n+p.m.t.toFixed(3):'走')+' r'+p.rate+' bl'+(p.bl?(p.bl.t/p.bl.T).toFixed(2):'-')+' '; if(wh==='頸'){ const T=JT.trunkOf(p.r); s+=[T.neck.yaw,T.neck.pitch,T.neck.roll,T.spine.yaw,T.spine.pitch,T.spine.roll].map(f).join(' '); } else if(wh[1]==='臂'){ const A=JT.armOf(p.r,wh[0]==='左'?'L':'R'); s+=f(A.v)+' 旋'+f(A.rot)+' 肘'+f(A.el)+' 前'+f(A.tw)+' 腕'+f(A.fl)+'/'+f(A.dv); } else { const A=JT.legOf(p.r,wh[0]==='左'?'L':'R'); { const l=p.ft_?.[wh[0]==='左'?'L':'R']; s+='on'+(l?.on)+' c'+(l?.c||[]).map(x=>x.toFixed(2))+' y'+((l?.y||0)*57).toFixed(0)+' 朝'+p.bodyYaw().toFixed(0)+' '; } s+=f(A.v)+' 旋'+f(A.rot)+' 膝'+f(A.knee)+' 踝'+f(A.df)+'/'+f(A.yaw)+'/'+f(A.roll); } o.push(s); } return o; }""",[t0,t1,nm,wh]); print('\n'.join(r))
if __name__=='__main__': asyncio.run(main())
