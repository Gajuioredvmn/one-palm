"""整章用手機大小看：python3 eye.py 起點 終點 間隔秒 → r/eye{起點}_{n}.jpg"""
import sys,time; from shot import *; from play import AUTOJS
async def main():
    st,end,gap=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); S=[]; t0=time.time()
    async with B(f'game.html?test=1&st={st}&nat=1&pr=1.3',w=360,h=700) as b:
        await b.ev("()=>{E.skill=.6;}"); await b.ev(AUTOJS); await b.ev("()=>{ const r0=E.autoRoam; E.autoRoam=p=>{ const s=S_(), X=(x,z)=>[ST_.cx(z)+x,0,z]; E.goalTo=null; E.goalZ=null; if(s.st===1) E.goalTo='he'; if(s.st===7&&!s.fl.camp){ if(p.pelvis()[2]>66||0) E.goalZ=X(-2.2,70.4); } r0(p); if(s.st===7&&!s.fl.camp&&E.goalZ){ const P=p.pelvis(); if(Math.hypot(P[0]-E.goalZ[0],P[2]-E.goalZ[2])<1.9) E.wantAct=1; } }; }")
        while time.time()-t0<540 and len(S)<96:
            r=await b.ev("""async([g,end])=>{ E.nor=1; for(let i=0;i<g*30;i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return '錯 '+String(E.err.stack).slice(0,500); } E.nor=0; tick(1/480); E.nor=1; return S_().st>=end?'到':''; }""",[gap,end]); await b.p.wait_for_timeout(40)
            S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB').resize((270,525)))
            if r: print(r); break
        for k in range(0,len(S),21): row(S[k:k+21],f'r/eye{st}_{k//21}.jpg',7)
        print(st,len(S),[e for e in b.err if 'Audio' not in e][:2])
asyncio.run(main())
