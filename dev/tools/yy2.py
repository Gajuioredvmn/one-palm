import asyncio,sys
sys.path.insert(0,'/home/claude/wx')

from shot import *
async def main():
    async with B('game.html?test=1&st=7&pr=.3',w=200,h=400) as b:
        r=await b.ev("""async(at)=>{ E.auto=()=>{}; go(1); E.nor=1; for(let i=0;i<900;i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r)); }
         const p=E.pw.boy; p.p=[at[0],0,at[1]]; G.cy=0; const o=[]; const W=p.constructor; G.joy=[0,1]; const c=p.C.cloth, s=c.S.find(s=>s.name==='hairB'), f=c.S.find(s=>s.kind==='skirt'&&s.name[0]!=='f'||s.kind==='skirt');
         for(let i=0;i<300;i++){ tick(1/60); if(i%6===0){ const g=p.pelvis(), hd=p.C.rig.P[p.C.rig.ix.head]; const t=(s.o+(s.nv-1)*s.nu+5)*3, q=(f.o+(f.nv-1)*f.nu+5)*3; o.push([+(g[1]).toFixed(3),+(c.x[t+1]-hd[1]).toFixed(2),+(c.x[q+1]-g[1]).toFixed(2),+(c.b[q+1]-g[1]).toFixed(2)].join(' ')); } } return o.join('\\n'); }""",[0,80])
        print(r)
asyncio.run(main())
