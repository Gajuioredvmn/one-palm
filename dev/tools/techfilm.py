"""一招一招看：python3 techfilm.py out 第幾招(1-7) 格距 張數 [每列] [T0]"""
import sys,os; from shot import *; from play import AUTOJS
async def main():
    out,tp,gap,n=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); c=int(sys.argv[5]) if len(sys.argv)>5 else 10; T0=float(sys.argv[6]) if len(sys.argv)>6 else 0
    async with B(f"game.html?test=1&st=1&nat=1&pr={os.environ.get('PR','1.2')}",w=int(os.environ.get('W','250')),h=int(os.environ.get('H','450'))) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ S_().fl.cutB=1; }"); await b.ev("async(tp)=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); E.next=1; if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; E.autoRoam=p=>{ G.joy=[0,0]; }; for(const t of E.tasks) if(t.tag==='main') t.done=true; E.upd=null; window.TD=0; window.TP=tp; RUN_(function*(){ yield* KIT_.tale(); window.TD=1; }()); let k=0; while(!(document.body.classList.contains('tale')&&(E.qn0=E.pw.old.on&&KIT_.IS.on()))&&k++<900){ tick(1/30); await new Promise(r=>setTimeout(r,0)); } }",tp); S=[]; t=0
        for i in range(n+int(T0/gap)):
            r=await b.ev("async(g)=>{ E.nor=1; const N=Math.max(1,Math.round(g*60)); for(let i=0;i<N;i++){ tick(1/60); if(i%9===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack).slice(0,600); } return TD?'end':''; }",gap); t+=gap
            if r and r!='end': print(r); break
            if t>=T0: await b.ev("()=>{ E.nor=0; tick(1/480); E.nor=1; }"); S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
            if r=='end': break
        row(S,out,c); print(len(S),b.err[:3])
asyncio.run(main())
