"""演到某句字幕出現，再拍幾格：python3 capfilm.py st 字幕的一段 張數 間隔 out [寬 高 每列]　EXTRA=先執行的 js"""
import sys,os
from shot import *
from play import AUTOJS
async def main():
    st,tx,n,gap,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; w=int(sys.argv[6]) if len(sys.argv)>6 else 300; h=int(sys.argv[7]) if len(sys.argv)>7 else 540; c=int(sys.argv[8]) if len(sys.argv)>8 else 6
    async with B(f"game.html?test=1&st={st}&nat=1&pr={os.environ.get('PR','1.5')}",w=w,h=h) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ E.nor=1; E.chT=3.2; %s }"%os.environ.get('EXTRA',''))
        r=await b.ev("""async(tx)=>{ for(let i=0;i<24000;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); if(document.querySelector('#cap').textContent.includes(tx)) return i/30; } return -1; }""",tx); print('出現在',r); S=[]; await b.ev('()=>{ %s }'%os.environ.get('AFTER',''))
        for i in range(n):
            await b.ev("(g)=>{ E.nor=1; const k=Math.max(1,Math.round(g*60)); for(let i=0;i<k-1;i++) tick(1/60); E.nor=0; tick(1/60); E.nor=1; }",gap); S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'))
        row(S,out,c); print(b.err[:3])
asyncio.run(main())
