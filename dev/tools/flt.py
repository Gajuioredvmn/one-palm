"""浮空查因：python3 flt.py st 秒"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st=sys.argv[1]; sec=float(sys.argv[2]); sk=.35 if st=='3' else .7
    async with B(f'game.html?test=1&st={st}&pr=.3',w=160,h=260) as b:
        await b.ev("(s)=>{E.skill=s;}",sk); await b.ev(AUTOJS)
        print(await b.ev("""async(sec)=>{ E.nor=1; const out={},K={}; for(let i=0;i<sec*60;i++){ tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack); if(!(E.d>.0015)) continue; for(const p of E.L){ if(!p.on||!p.C.group.visible||!p.bone('head')) continue; const P=p.pelvis(); if(!(p.m&&(p.m.idle||p.idling))||P[1]-QQ.surfH(P[0],P[2])<.6*p.s) continue; const H=['L','R'].map(s=>{ const t=p.bone('toe'+s); return t[1]-.02-QQ.surfH(t[0],t[2]); }), lo=Math.min(...H); if(lo<=.03) continue; const f=p.ft_||{}, r=p.r, k=p.name+'('+p.m.n+')'; K[k]=(K[k]||0)+1; if(lo>(out[k]?.lo||0)) out[k]={lo:+lo.toFixed(3),t:+(p.m.t||0).toFixed(2),H:H.map(x=>+x.toFixed(3)),dy:+(r.info.dy||0).toFixed(3),bl:p.bl?+(p.bl.t/p.bl.d||0).toFixed(2):null, blk:p.bl?Object.keys(p.bl).join():'', sL:+(r.info.sL||0).toFixed(3),sR:+(r.info.sR||0).toFixed(3),up:[f.L?.up,f.R?.up].map(x=>+(x||0).toFixed(3)),st:[!!f.L?.st,!!f.R?.st],on:[f.L?.on,f.R?.on],c:[f.L?.c,f.R?.c].map(c=>c&&c.map(x=>+x.toFixed(2))),air:p.air,py:+(P[1]-QQ.surfH(P[0],P[2])).toFixed(3),gt:G.t.toFixed(0),pelR:p.rest_&&1}; } } return Object.entries(out).map(([k,v])=>k+' '+K[k]+'格 '+JSON.stringify(v)).join('\\n'); }""",sec))
asyncio.run(main())
