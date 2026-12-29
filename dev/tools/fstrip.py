"""打鬥連續底片：python3 fstrip.py st out 跳過秒 格數 間隔(秒)"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st,outp,sk,N,dt=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); L=[]
    async with B(f'game.html?test=1&st={st}&pr=.5',w=390,h=780) as b:
        await b.ev("()=>{E.skill=1;}"); await b.ev(AUTOJS)
        await b.ev("async(sk)=>{ E.nor=1; for(let i=0;i<6000&&!B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } for(let i=0;i<sk*30;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }",sk)
        for i in range(N):
            r=await b.ev("(dt)=>{ E.nor=1; const n=Math.max(1,Math.round(dt*60)); for(let i=1;i<n;i++) tick(1/60); E.nor=0; tick(1/60); if(E.err) throw E.err; return (B.cur?B.cur.n:'')+' '+G.ts.toFixed(2); }",dt); await b.p.wait_for_timeout(35)
            im=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=85))).convert('RGB').resize((195,390)); from PIL import ImageDraw,ImageFont; ImageDraw.Draw(im).text((60,372),f'{i} {r}',fill=(255,255,0),font=ImageFont.truetype('/home/claude/wx/src/LXGWWenKaiTC-Regular.ttf',13)); L.append(im)
        row(L,outp,12); print(b.err[-2:])
asyncio.run(main())
