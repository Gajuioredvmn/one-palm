"""誰在滑：python3 ss2.py st 秒 名字 → 每次滑的細節"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st,sec,nm=sys.argv[1],float(sys.argv[2]),sys.argv[3]
    async with B(f'game.html?test=1&st={st}&pr=.3',w=160,h=260) as b:
        await b.ev("(s)=>{E.skill=s;}",.35 if st=='3' else .7); await b.ev(AUTOJS)
        print(await b.ev("""async([sec,nm])=>{ E.nor=1; const out=[],pf={}; for(let i=0;i<sec*60;i++){ tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack); if(!(E.d>.0015)) continue; for(const p of E.L){ if(!p.on||!p.C.group.visible||!p.bone('head')) continue; const n=p.name+'('+(p.m?p.m.n:'走')+')'; for(const s of 'LR'){ const t=p.bone('toe'+s),g=QQ.surfH(t[0],t[2]),h=t[1]-g-.02,o=pf[p.k+s]; if(o&&h<.012&&o[1]<.012&&n.includes(nm)&&p.bone('foot'+s)[1]-g<p.r.h[s].ah+.03){ const v=Math.hypot(t[0]-o[0][0],t[2]-o[0][2])/E.d; if(v>.5&&v*E.d>.004) { const P=p.pelvis(),pp=pf[p.k+'P']||P; const l=p.ft_?.[s]||{c:[0,0]}; out.push(G.t.toFixed(2)+' '+n+' '+(p.m?.t||0).toFixed(2)+' '+s+' v'+v.toFixed(2)+' bl'+(p.bl?(p.bl.t/p.bl.T).toFixed(2)+(p.bl.step||''):'-')+' on'+l.on+' pv'+l.pv+' c'+l.c.map(x=>x.toFixed(3))+' st'+(l.st?l.st.t.toFixed(2):'-')+' up'+(l.up||0).toFixed(3)+' h'+h.toFixed(3)+' lv'+(l.v||0).toFixed(1)+' fu'+(p.fu||0).toFixed(3)+' 位移'+(v*E.d*100).toFixed(1)+' 骨盆'+(Math.hypot(P[0]-pp[0],P[2]-pp[2])*100).toFixed(1)+' ot'+(p.ft_?.[s==='L'?'R':'L'].on)); } } pf[p.k+s]=[t,h]; } pf[p.k+'P']=[...p.pelvis()]; } } return out.slice(0,60).join('\\n'); }""",[sec,nm]))
asyncio.run(main())
