import sys,os; os.environ.setdefault("WEB","/home/claude/wx/web3"); from shot import *
from play import AUTOJS
async def main():
    async with B(f"game.html?test=1&st={sys.argv[1]}&pr=1",w=300,h=600) as b:
        await b.ev(AUTOJS); r=await b.ev("""async()=>{ const LOG=[]; E.nor=1; let last='',same=0; for(let i=0;i<30*420;i++){ if(!E.ff&&document.body.dataset.skip==='1'){ const k=document.querySelector('#skip'); k.click(); k.click(); if(E.ff) LOG.push('ff@'+(i/30).toFixed(1)+' '+document.body.dataset.m+' st'+S_().st); } tick(1/30); if(E.err){ LOG.push(String(E.err.stack)); break; } const s=document.body.dataset.m+S_().st+(E.tasks[0]&&JSON.stringify(E.tasks[0].w)); if(s===last) same++; else same=0; last=s; if(same>30*22){ const T=[]; const v=E.rd; let n=0; Object.defineProperty(E,'rd',{configurable:true,get(){ if(n++<8) T.push(new Error().stack.split('\\n').slice(2,5).join(' | ')); return v; },set(){}}); tick(1/30); LOG.push('卡 '+s+' G.t'+i/30, ...T); break; } if(i%9===0) await new Promise(r=>setTimeout(r,E.tasks[0]&&E.tasks[0].w&&E.tasks[0].w.r===0?120:0)); } return LOG; }"""); print('\n'.join(r)[:4000])
asyncio.run(main())
