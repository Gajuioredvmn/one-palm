"""整場打鬥裡每個人的腳滑：python3 slideall.py st 秒"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st,T=sys.argv[1],float(sys.argv[2])
    async with B(f'game.html?test=1&st={st}&pr=.4',w=200,h=300) as b:
        await b.ev("()=>{E.skill=.8;}"); await b.ev(AUTOJS)
        print(await b.ev("""async(T)=>{ E.nor=1; for(let i=0;i<9000&&!B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } const K={}, pf=new Map(); let n=0,bad=0; for(let i=0;i<T*60;i++){ tick(1/60); if(i%10===0) await new Promise(r=>setTimeout(r,0)); const dt=E.d; if(!(dt>.004)) continue; for(const p of E.L){ if(!p.on||!p.C.group.visible) continue; for(const s of 'LR'){ const t=p.bone('toe'+s), a=p.bone('foot'+s), g=QQ.surfH(t[0],t[2]), key=p.k+s, o=pf.get(key), h=t[1]-g-.02; if(o&&h<.012&&o[3]<.012&&a[1]-g<p.r.h[s].ah+.03){ const v=Math.hypot(t[0]-o[0],t[2]-o[2])/dt; n++; if(v>.35&&v<20){ bad++; const k=(p.name||p.k)+' '+(p.m?p.m.n:'走'); const q=K[k]||=[0,0,'']; q[0]++; if(v>q[1]){ q[1]=v; q[2]=(p.m?.t||0).toFixed(2); } } } pf.set(key,[t[0],t[1],t[2],h]); } } } return '踩地 '+n+' 滑 '+bad+' ('+(bad/n*100).toFixed(2)+'%)\\n'+Object.entries(K).sort((a,b)=>b[1][0]-a[1][0]).slice(0,22).map(([k,q])=>q[0]+'次 最快'+q[1].toFixed(1)+' '+k+' @'+q[2]).join('\\n'); }""",T))
asyncio.run(main())
