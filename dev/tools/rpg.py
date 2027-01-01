"""戰鬥密拍＋每一個選單：rpg.py out st 秒 間隔 → out_a.jpg（打）、out_m.jpg（選單）"""
import os,sys,json; os.environ.setdefault("WEB","/home/claude/wx/web3"); from shot import *
from play import AUTOJS
async def main():
    out,st,dur,gap=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); L=[]; M=[]
    async with B(f"game.html?test=1&st={st}&nat=1&pr=1.5",w=360,h=650) as b:
        async def shot(T): await b.p.wait_for_timeout(50); T.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
        await b.ev("(s)=>{E.skill=s;}",float(os.environ.get('SK','.7'))); await b.ev(AUTOJS); await b.ev("()=>{ window.AR=E.autoRoam; E.autoRoam=p=>{ const s=S_(); E.goalTo=null; E.goalZ=null; if(s.st===1) E.goalTo='he'; AR(p); }; }")
        await b.ev("async()=>{ E.nor=1; for(let i=0;i<6000&&!(B.on&&B.cur&&B.cur.hero&&document.body.dataset.cmd==='boy');i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } }")
        N=int(dur/gap)
        for i in range(N):
            r=await b.ev("async(g)=>{ E.nor=1; const n=Math.round(g*60); for(let i=0;i<n;i++){ tick(1/60); if(i%10===0) await new Promise(r=>setTimeout(r,0)); } E.nor=0; tick(1/480); E.nor=1; return B.on; }",gap); await shot(L)
            if not r and i>20: break
        for k in range(0,len(L),30): row(L[k:k+30],f'{out}_a{k//30}.jpg',10)
        print(len(L),b.err[-2:])
asyncio.run(main())
