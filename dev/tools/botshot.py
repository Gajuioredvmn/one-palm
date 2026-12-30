"""對打中抽拍：python3 botshot.py 種子 間隔秒 張數"""
import sys; sys.argv=[sys.argv[0],'0','0.6']+sys.argv[1:]
from bot import BOT; import asyncio; from g import *
seed,iv,n=int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5])
B2=BOT.replace("while(D.n++<60*300){","const SH=[];while(D.n++<60*300){ if(D.n%IV===0&&SH.length<NN){api.camera(1/60);SH.push(snapit(.85));if(SH.length>=NN)break;} ").replace("api.step(1/60); const tag","api.step(1/60);api.camera(1/60); const tag").replace("return JSON.stringify(D); }","window.SH=SH; return JSON.stringify([D.end,D.sec,D.stuck]); }").replace("IV",str(int(iv*60))).replace("NN",str(n))
async def go():
    async with GG(720,340) as b:
        print(await b.ev(B2,[seed,.75])); L=[im(x) for x in await b.ev("SH")]; row(L,f'r/bs{seed}.jpg',5)
asyncio.run(go())
