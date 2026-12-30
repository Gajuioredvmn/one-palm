"""打鬥時每一格的運算時間：python3 cpu.py st [資料夾]"""
import sys,shot; from shot import *
if len(sys.argv)>2: _s=shot.serve; shot.serve=lambda port,d=None: _s(port,sys.argv[2])
from play import AUTOJS
async def main():
    pg='index.html' if len(sys.argv)>2 else 'game.html'
    async with B(f'{pg}?test=1&st={sys.argv[1]}&pr=.5',w=260,h=520) as b:
        await b.ev(AUTOJS); print(await b.ev("""async()=>{ E.nor=1; for(let i=0;i<9000&&!B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } const a=[]; for(let i=0;i<700&&B.on;i++){ const t=performance.now(); tick(1/60); a.push(performance.now()-t); if(i%20===0) await new Promise(r=>setTimeout(r,0)); } a.sort((x,y)=>x-y); return ['中位',a[a.length>>1].toFixed(2),'95%',a[a.length*.95|0].toFixed(2),'最大',a[a.length-1].toFixed(1),B.U.length+'人'].join(' '); }"""))
asyncio.run(main())
