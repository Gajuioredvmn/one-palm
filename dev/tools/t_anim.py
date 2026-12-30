from shot import *
import sys
# t_anim.py 名稱 種類 等級 起 迄 張數 [相機]
async def main():
    nm,kind,lv,a,b_,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); cam=sys.argv[7] if len(sys.argv)>7 else '[-3.6,1.25,1.2],[0,.95,1.2],40'; W,Hh=(int(x) for x in (sys.argv[8].split('x') if len(sys.argv)>8 else ('520','420')))
    async with B('t_anim.html') as b:
        await b.ev("go(1)"); await b.ev(f"setup({lv},{[.35,.35,1.2,2.6][lv]})"); await b.ev("poseAt('idle',0)"); await b.ev("settle(40)"); L=[]; t0=0 if kind!='charge' else 0
        await b.ev(f"poseAt('{kind}',{a})"); await b.ev("settle(25)"); dt=(b_-a)/max(1,n-1); info=[]
        for i in range(n):
            t=a+dt*i; k=max(1,round(dt*60)); await b.ev(f"for(let q=1;q<={k};q++){{poseAt('{kind}',{t-dt}+{dt}*q/{k});run(1)}}") if i else None
            info.append(await b.ev("[H,F].map(c=>Object.entries(c.rig.info).map(([k,v])=>k+':'+v.toFixed(k[0]=='s'?3:0)).join(' '))")); im_=im(await b.ev(f"view({W},{Hh},{cam})")); from PIL import ImageDraw; ImageDraw.Draw(im_).text((6,4),f'{kind}{lv} t={t:.2f}',fill=(255,255,0)); L.append(im_)
        row(L,f'r/{nm}.jpg',min(4,n)); 
        for i,x in enumerate(info): print(round(a+dt*i,2),x)
asyncio.run(main())
