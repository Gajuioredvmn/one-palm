"""說書那場水墨戰：python3 talefilm.py out 秒 間隔 [T0] [每列] ；W H PR 可改"""
import sys,os
from shot import *
from play import AUTOJS
async def main():
    out=sys.argv[1]; dur=float(sys.argv[2]); gap=float(sys.argv[3]); T0=float(sys.argv[4]) if len(sys.argv)>4 else 0; c=int(sys.argv[5]) if len(sys.argv)>5 else 8; W,H=int(os.environ.get('W','250')),int(os.environ.get('H','450'))
    async with B(f"game.html?test=1&st=1&nat=1&pr={os.environ.get('PR','1.4')}",w=W,h=H) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ S_().fl.cutB=1; }"); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); E.next=1; if(i%%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; %s E.autoRoam=p=>{ G.joy=[0,0]; }; for(const t of E.tasks) if(t.tag==='main') t.done=true; E.upd=null; window.TD=0; RUN_(function*(){ yield* KIT_.tale(); window.TD=1; }()); }"%os.environ.get('PRE','')); S=[]; t=0
        while t<T0+dur:
            r=await b.ev("async(g)=>{ E.nor=1; const N=Math.max(1,Math.round(g*30)); for(let i=0;i<N;i++){ tick(1/30); if(i%5===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack).slice(0,600); } return TD?'end':''; }",gap); t+=gap
            if r and r!='end': print(r); break
            if t>=T0: await b.ev("()=>{ E.nor=0; tick(1/480); E.nor=1; }"); S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
            if r=='end': print('完 @',round(t,1)); break
        row(S,out,c); print(len(S),b.err[:3])
asyncio.run(main())
