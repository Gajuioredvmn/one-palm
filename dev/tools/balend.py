"""最後那一場（大當家）：不同練功程度真的從劇情打一遍。python3 balend.py 程度,程度 手感"""
import sys; from shot import *; from play import AUTOJS; from bal import PF
async def main():
    for p in sys.argv[1].split(','):
        for s in [float(x) for x in sys.argv[2].split(',')]:
            async with B("game.html?test=1&st=9&nat=1&pr=.3",w=120,h=200) as b:
                await b.ev("(s)=>{E.skill=s;}",s); await b.ev(AUTOJS); await b.ev("([lv,mv,g])=>{ const S=S_(); while(S.lv<lv) ADDX(40+S.lv*22); if(g) S.atk+=S.pt||0; S.pt=0; S.mv={}; for(const k of S.known) S.mv[k]=mv; S.hp=S.hpM; S.qi=S.qiM; }",PF[p])
                r=await b.ev("""async()=>{ E.nor=1; let t=0,lo=1,w=0,dm=0,ph=null,rd=0; for(let i=0;i<30*900;i++){ tick(1/30); const S=S_(); if(B.on&&!B.o?.tale){ t+=1/30; w=1; const h=Math.max(0,S.hp); lo=Math.min(lo,h/S.hpM); if(ph!==null&&h<ph) dm+=ph-h; ph=h; rd=B.tn; } if(i%20===0) await new Promise(r=>setTimeout(r,0)); if(E.err){ const e=E.err; E.err=null; return ['錯',String(e)]; } if(S.st>9||document.body.dataset.m==='end') return ['完',Math.round(t),+lo.toFixed(2),+(dm/S.hpM).toFixed(2),rd,S.atk,S.hpM]; } return ['沒完',S_().st,Math.round(t),lo,B.on,B.U&&B.U.map(u=>u.n+Math.round(u.hp)).join(' ')]; }"""); print(p,s,r,b.err[-1:],flush=True)
if __name__=='__main__': asyncio.run(main())
