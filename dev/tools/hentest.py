"""追雞：直接跳進村子，跑 hens()，機器人推搖桿追"""
import sys; import os; os.environ.setdefault("WEB","/home/claude/wx/web3"); from shot import *
from play import AUTOJS
async def main():
    gap=float(sys.argv[1]); n=int(sys.argv[2]); out=sys.argv[3]; L=[]
    async with B("game.html?test=1&st=1&pr=1",w=300,h=600) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ const s=S_(); s.fl.cutB=1; E.hens=1; E.stepSay=1; let t=0; E.onSay=()=>{ t=1.2; E.next=0; }; const T0=window.tick; window.TK2=d=>{ T0(d); if(t>0){ t-=d; if(t<=0) E.next=1; } }; E.autoRoam=p=>{ if(!E.hb){ E.goalTo='woman'; } }; }")
        await b.ev("()=>{ const r0=E.autoRoam; E.autoRoam=p=>{ const W_=E.pw.woman; const c=p.pelvis(); if(document.querySelector('#goal')?.textContent.includes('三隻雞')){ let bst=null,bd=1e9,h_=null; for(const h of E.hotL?.()||[]){ if(h.on&&!h.on())continue; const q=h.p(),d=Math.hypot(q[0]-c[0],q[2]-c[2]); if(d<bd){bd=d;bst=q;h_=h;} } if(bst){ const a=Math.atan2(bst[0]-c[0],bst[2]-c[2])*57.3; const r=(G.cy-a)/57.3; G.joy=[Math.sin(r),Math.cos(r)]; E.wantAct=(bd<1.2&&(h_.id.tired))?1:0; } } else { const q=W_.pelvis(),d=Math.hypot(q[0]-c[0],q[2]-c[2]); const a=Math.atan2(q[0]-c[0],q[2]-c[2])*57.3,r=(G.cy-a)/57.3; if(d>1.5){ G.joy=[Math.sin(r)*.8,Math.cos(r)*.8]; } else { G.joy=[0,0]; E.wantAct=1; } } }; }")
        for i in range(n):
            r=await b.ev("async(g)=>{ E.nor=1; const N=Math.max(1,Math.round(g*30)); for(let i=0;i<N;i++){ TK2(1/30); if(i%5===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack).slice(0,600); } return ''; }",gap)
            if r: print(r); break
            await b.ev("()=>{ E.nor=0; tick(1/240); E.nor=1; }"); await b.p.wait_for_timeout(40); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=86))).convert('RGB'))
        row(L,out,13); print(out,len(L),await b.ev("()=>JSON.stringify([S_().fl,S_().spd,S_().items])")); print(b.err[-3:])
asyncio.run(main())
