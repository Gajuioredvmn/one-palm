import sys; from shot import *
from play import AUTOJS
async def main():
    st,nt=sys.argv[1],int(sys.argv[2])
    async with B(f'game.html?test=1&st={st}&pr=.7',w=390,h=844) as b:
        await b.ev("()=>{E.skill=1;}"); await b.ev(AUTOJS)
        print(await b.ev("""async(nt)=>{ E.nor=1; let c=0,pv=''; for(let i=0;i<30000;i++){ const m=document.body.dataset.cmd; if(m&&m!==pv&&B.on){ c++; if(c>=nt) break; } pv=m; tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; const o=[]; for(let i=0;i<120;i++){ tick(1/60); if(i%12===0){ const v=G.view?.(G.cutT,1/60)||{}; const f=a=>a&&[...a].map(x=>+x.toFixed(2)); o.push(JSON.stringify({cur:B.cur?.n,p:f(B.cur.pw.pelvis()),sel:B.sel?.n,sp:f(B.sel.pw.pelvis()),cam:f(E.cam.position.toArray()),vp:f(v.p),vt:f(v.t),gd:QQ.groundH(E.cam.position.x,E.cam.position.z).toFixed(2),cy:G.cy.toFixed(0),cs:B.cs,m:B.cur.pw.m?.n})); } } return o.join('\\n'); }""",nt))
asyncio.run(main())
