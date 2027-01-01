"""合招（借擔飛掌）從頭到尾拍一遍：python3 teamfilm.py st out [第幾次輪到]"""
import sys,os,json; from shot import *
from play import AUTOJS
async def main():
    st,out=sys.argv[1],sys.argv[2]; nth=int(sys.argv[3]) if len(sys.argv)>3 else 1; L=[]
    async with B(f"game.html?test=1&st={st}&nat=1&pr=1.4",w=360,h=650) as b:
        await b.ev(AUTOJS)
        await b.ev("async(n)=>{ E.nor=1; const r0=E.autoRoam; E.autoRoam=p=>{ const s=S_(); if(s.st===1) E.goalTo='he'; r0(p); }; const a0=E.auto; let c=0,w=0; E.go_=0; E.auto=(B,u)=>{ w+=E.d; if(E.go_){ if(E.go_===1&&!u.lai&&B.U.some(v=>v.lai&&v.hp>0)){ E.go_=2; S_().bond=100; B.act={k:'sky'}; } else if(E.go_>2) a0(B,u); return; } if(!u.lai&&B.ovn!==c&&B.free){ c=B.ovn; if(--n<=0){ E.go_=1; return; } } a0(B,u); }; for(let i=0;i<9000&&E.go_<2;i++){ tick(1/30); if(i%5===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } }",nth)
        for i in range(60):
            r=await b.ev("async()=>{ for(let i=0;i<13;i++) tick(1/60); E.nor=0; tick(1/480); E.nor=1; if(E.err) throw E.err; return [B.cur&&B.cur.n,document.body.dataset.cmd?1:0,0]; }"); await b.p.wait_for_timeout(40); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=86))).convert('RGB'))
            if i>20 and (r[1] or r[2]): break
        row(L,out,14); print(len(L),b.err[-2:])
asyncio.run(main())
