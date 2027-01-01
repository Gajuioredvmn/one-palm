import asyncio; from shot import *; from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=2&nat=1&pr=1',w=300,h=600) as b:
        await b.ev(AUTOJS); r=await b.ev("""async()=>{ E.nor=1; let k=0; for(let i=0;i<30*400&&k<40;i++){ tick(1/30); k=document.body.dataset.m==='roam'&&E.hotL().length>3?k+1:0; if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; E.autoRoam=()=>{}; const p=E.pw.boy,out=[]; G.joy=[0,1]; G.cy=90; for(let i=0;i<60*14;i++){ tick(1/60); if(i%60===59) out.push([p.v.toFixed(2),p.m?p.m.n:'走',p.pelvis().map(x=>x.toFixed(1)).join(',')].join(' ')); if(i%9===0) await new Promise(r=>setTimeout(r,0)); } G.joy=[1,0]; for(let i=0;i<60;i++) tick(1/60); out.push('轉向 '+p.v.toFixed(2)+(p.m?p.m.n:'走')); return out; }"""); print('\n'.join(r)); print(b.err[:2])
asyncio.run(main())
