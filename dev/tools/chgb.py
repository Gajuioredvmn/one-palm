"""打竹子集氣：每次輪到你打，按住 2.4 秒，拍 6 格＋放開後 3 格"""
import sys; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B('game.html?test=1&st=0&pr=1.2',w=360,h=700) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ E.auto=E.auto||(()=>{}); E.chT=2.6; window.HU=0; Object.defineProperty(B,'hu',{get(){return window.HU},set(){}}); const t0=window.tick; window.tick=d=>{ HU=B.hold?Math.min(1,HU+d/.95):0; t0(d); }; }")
        for r in range(int(sys.argv[2]) if len(sys.argv)>2 else 5):
            ok=await b.ev("""async()=>{ E.nor=1; for(let i=0;i<60*400;i++){ tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); const p=E.pw.boy,k=E.pw.kid; if((p&&p.on&&p.m&&/_chg/.test(p.m.n)||k&&k.on&&k.m&&/_chg/.test(k.m.n))) return 1; } return 0; }""")
            if not ok: break
            if r<3:
                await b.ev("()=>{ E.nor=1; for(let i=0;i<60*20;i++){ tick(1/60); const p=E.pw.boy,k=E.pw.kid; if(!((p&&p.on&&p.m&&/_chg/.test(p.m.n)||k&&k.on&&k.m&&/_chg/.test(k.m.n)))) break; } }"); continue
            for i,n in enumerate((6,60,90) if r in(3,4) else (1,)):
                await b.ev("""(n)=>{ E.nor=1; for(let i=0;i<n;i++){ if(i===n-1) E.nor=0; tick(1/60); } }""",n); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
            if r>=3: print('量',await b.ev("()=>{ const p=E.pw.boy,r=p.r,c=r.P[r.ix.spine3],q=r.Q[r.ix.spine3]; const S=r.P[r.ix.uarmR],H=r.P[r.ix.handR],e=E.cam.position; const f=[2*(q[0]*q[2]+q[3]*q[1]),1-2*(q[0]*q[0]+q[1]*q[1])]; return JSON.stringify({n:p.m.n,t:p.m.t,dr:p.dr,dw:p.dw,O:p.O.yaw,胸朝:Math.atan2(f[0],f[1])*57.3|0,臂:[H[0]-S[0],H[1]-S[1],H[2]-S[2]].map(v=>+v.toFixed(2)),鏡:Math.atan2(e.x-c[0],e.z-c[2])*57.3|0}) }"))
            print(r,await b.ev("()=>{const p=E.pw.boy.on?E.pw.boy:E.pw.kid; return p.k+' '+(p.m?p.m.n:'')+' '+(p.dr||0).toFixed(2)}"))
        row(L[-6:],sys.argv[1],6); print(b.err[-2:])
asyncio.run(main())
