"""茶棚山賊那段：python3 bullyfilm.py out 間隔 張數 [每列] [T0]；NOQ=1 表示玩家沒按"""
import sys,os; from shot import *; from play import AUTOJS
async def main():
    out,gap,n=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); c=int(sys.argv[4]) if len(sys.argv)>4 else 12; T0=float(sys.argv[5]) if len(sys.argv)>5 else 0
    async with B(f"game.html?test=1&st=1&nat=1&pr={os.environ.get('PR','1.2')}",w=int(os.environ.get('W','250')),h=int(os.environ.get('H','450'))) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ S_().fl.cutB=1; S_().fl.tale=1; }"); await b.ev("""async(nq)=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); E.next=1; if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; if(nq) E.noQ=1; E.autoRoam=p=>{ G.joy=[0,0]; }; for(const t of E.tasks) if(t.tag==='main') t.done=true; E.upd=null; window.TD=0; const P=E.pw,X=(x,z)=>[ST_.cx(z)+x,0,z],st=X(5.6,-29),q=P.he.pelvis(); KIT_.BND.on&&KIT_.bundleOff([st[0]-6.6,0,st[2]+3,20]); P.boy.put([q[0]-2.35,0,q[2]+.75],90); P.boy.rest(1); P.lai.show(true).put(X(1.2,-26.2),160); P.lai.take('pole',{mode:'plant'}); P.lai.w.mode='plant'; P.lai.idle='l_guard2'; P.lai.rest(1); P.lai.look=P.boy; RUN_(function*(){ yield* KIT_.bully(); window.TD=1; }()); }""",os.environ.get('NOQ','')); S=[]; t=0
        for i in range(n+int(T0/gap)):
            r=await b.ev("async(g)=>{ E.nor=1; const N=Math.max(1,Math.round(g*60)); for(let i=0;i<N;i++){ tick(1/60); if(i%9===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack).slice(0,600); } return TD?'end':''; }",gap); t+=gap
            if r and r!='end': print(r); break
            if t>=T0: await b.ev("()=>{ E.nor=0; tick(1/480); E.nor=1; }"); S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
            if r=='end': print('完',t); break
        row(S,out,c); print(len(S),b.err[:3])
asyncio.run(main())
