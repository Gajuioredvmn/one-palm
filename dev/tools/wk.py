"""走路底片：python3 wk.py out st 每段格數 "jx,jy,秒" ...（z,x 起點用 at=x,z）"""
import sys; from shot import *
async def main():
    outp,st,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); at=None; L=[]; cy=None; segs=[]
    for a in sys.argv[4:]:
        if a.startswith('at='): at=[float(x) for x in a[3:].split(',')]
        elif a.startswith('cy='): cy=float(a[3:])
        else: segs.append([float(x) for x in a.split(',')])
    async with B(f'game.html?test=1&st={st}&pr=.55',w=390,h=844) as b:
        await b.ev("""async([at,cy])=>{ E.auto=()=>{}; go(1); E.nor=1; for(let i=0;i<(+new URLSearchParams(location.search).get('st')===1?260:900);i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); if(document.body.dataset.m==='roam'&&i>60) break; } for(let i=0;i<60;i++) tick(1/30); const p=E.pw.boy; if(at){ p.put([ST_.cx(at[1])+at[0],0,at[1]],cy??0); } if(cy!==null) G.cy=cy; for(let i=0;i<40;i++) tick(1/60); document.querySelector('#say')&&0; }""",[at,cy])
        for jx,jy,T in segs:
            for i in range(n):
                r=await b.ev("""([j,dt])=>{ G.joy=j; E.nor=1; let k=Math.round(dt*60); for(;k>1;k--) tick(1/60); E.nor=0; tick(1/60); const p=E.pw.boy; return document.body.dataset.m+' '+(p.vel?Math.hypot(...p.vel):0).toFixed(1); }""",[[jx,jy],T/n]); await b.p.wait_for_timeout(60)
                im_=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg'))).convert('RGB').resize((195,422)); from PIL import ImageDraw; ImageDraw.Draw(im_).text((90,70),f'{jx:.0f},{jy:.0f} {r}',fill=(255,255,0)); L.append(im_)
        row(L,outp,int(__import__('os').environ.get('COL','12'))); print(b.err[-3:])
asyncio.run(main())
