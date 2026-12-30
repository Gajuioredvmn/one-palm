"""裝備畫面：python3 gearf.py st out [全部東西]"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    st,outp=sys.argv[1:3]; full=len(sys.argv)>3; L=[]
    async with B(f'game.html?test=1&st={st}&pr=1',w=int(os.environ.get('W','390')),h=int(os.environ.get('H','844'))) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ E.autoRoam=()=>{G.joy=[0,0];}; }")
        print(await b.ev("""async()=>{ E.nor=1; let k=0; for(let i=0;i<30000&&k<40;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } return document.body.dataset.m; }"""))
        async def snap(n=1,dt=1/60):
            await b.ev("([n,dt])=>{ E.nor=1; for(let i=1;i<n;i++) tick(dt); E.nor=0; tick(1/60); if(E.err) throw E.err; }",[n,dt]); await b.p.wait_for_timeout(120); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=92))).convert('RGB'))
        await snap(3)
        if full: await b.ev("()=>{ const s=S_(); s.bag=['cloth','band','iron','coat','nut','charm']; s.fresh_=['charm','nut']; s.items={bun:3,wine:1,herb:2}; s.money=83; s.lv=3; s.exp=51; s.lai.in=1; }")
        await b.p.click('#me'); await snap(70)
        for sel in (['.gbg [data-i=cloth]','.gbg [data-i=iron]','.gbg [data-i=band]','.gbg [data-i=coat]','.gbg [data-i=bun]'] if full else ['.gbg [data-i=bun]']):
            await b.p.click(sel); await snap(20)
        await b.p.click('#gnav [data-p=palm]'); await snap(40)
        if full: await b.p.click('#gnav [data-p=man]'); await snap(40)
        await b.p.click('#mx'); await snap(40); row(L,outp,5); print(b.err[-2:])
asyncio.run(main())
