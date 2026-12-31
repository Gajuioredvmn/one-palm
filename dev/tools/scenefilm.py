"""真正的遊戲畫面（含介面）每隔幾秒一張：WEB=… python3 scenefilm.py st 秒 間隔 out [T0]；對話每句停 HOLD 秒"""
import sys,os; os.environ.setdefault("WEB","/home/claude/wx/web3"); from shot import *
from play import AUTOJS
async def main():
    st,dur,gap,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; T0=float(sys.argv[5]) if len(sys.argv)>5 else 0; W,H=int(os.environ.get('W','300')),int(os.environ.get('H','600')); L=[]; hold=float(os.environ.get('HOLD','2.2'))
    async with B(f"game.html?test=1&st={st}&pr={os.environ.get('PR','1')}{os.environ.get('NAT','')}",w=W,h=H) as b:
        await b.ev(AUTOJS); await b.ev("(h)=>{ E.sqN=6; E.trainN=3; const r0=E.autoRoam; E.autoRoam=p=>{ const s=S_(), X=(x,z)=>[ST_.cx(z)+x,0,z]; E.goalTo=null; E.goalZ=null; if(s.st===1) E.goalTo='he'; if(s.st===7&&!s.fl.camp){ if(p.pelvis()[2]>66||0) E.goalZ=X(-2.2,70.4); } r0(p); if(s.st===7&&!s.fl.camp&&E.goalZ){ const P=p.pelvis(); if(Math.hypot(P[0]-E.goalZ[0],P[2]-E.goalZ[2])<1.9) E.wantAct=1; } }; E.stepSay=1; let t=0; E.onSay=()=>{ t=h; E.next=0; }; const T0=window.tick; window.TK2=d=>{ T0(d); if(t>0){ t-=d; if(t<=0) E.next=1; } }; }",hold)
        if os.environ.get('PRE'): await b.ev("async(js)=>{ E.nor=1; for(let i=0;i<150;i++){ TK2(1/30); if(i%9===0) await new Promise(r=>setTimeout(r,0)); } (new Function(js))(); }",os.environ['PRE'])
        t=0
        while t<T0+dur:
            r=await b.ev("async(g)=>{ E.nor=1; const N=Math.max(1,Math.round(g*30)); for(let i=0;i<N;i++){ TK2(1/30); if(i%5===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack).slice(0,600); } return ''+S_().st; }",gap); t+=gap
            if len(r)>4: print(r); break
            if t<T0: continue
            await b.ev("()=>{ E.nor=0; tick(1/240); E.nor=1; }"); await b.p.wait_for_timeout(40); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=86))).convert('RGB'))
            if r!=st and os.environ.get('STOP','1')=='1': print('到',r,'@',round(t,1)); break
        if L: row(L,out,int(os.environ.get('COLS','10'))); print(out,len(L)); 
        print(b.err[-3:])
asyncio.run(main())
