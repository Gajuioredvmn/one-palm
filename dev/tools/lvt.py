"""結算＋升級一路拍：python3 lvt.py out"""
import sys,os,json; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B(f"game.html?test=1&st=5&pr=1",w=390,h=int(os.environ.get('H','780'))) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.upd=null; if(E.enc) E.enc.clearAll(); E.enc=null; E.tasks.length=0; E.auto=null; H_.sayEnd(); }")
        await b.ev("()=>{ const S=S_(); S.lai.in=0; E.pw.lai&&E.pw.lai.show(false); S.lv=1; S.exp=44; S.pt=0; const b=E.pw.boy; H_.mode('fight'); B.xp=[{k:'g1',n:'棍手',x:17}]; B.sc={hit:2,def:1,hurt:1}; B.U=[]; run(RESV({money:8,items:[['bun','饅頭']],quick:1})); }")
        for s in sys.argv[2].split():
            if s=='s': await b.ev("()=>{E.nor=0; tick(1/60); E.nor=1;}"); await b.p.wait_for_timeout(140); png=await b.p.screenshot(type='jpeg',quality=88); L.append(Image.open(io.BytesIO(png)).convert('RGB'))
            elif s.startswith('c:'): await b.p.locator(s[2:].replace('~',' ')).first.click(force=True)
            else: await b.ev("async(n)=>{ E.nor=1; const N=Math.round(n*60); for(let i=0;i<N;i++){ tick(1/60); if(i%8===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } }",float(s))
        row(L,sys.argv[1],int(os.environ.get('COL','6'))); print('錯誤',b.err[-4:])
asyncio.run(main())
