"""一次看很多段：python3 sheet.py 角色 out 角度 格數 名稱... """
import sys,json; from shot import *
async def main():
    who,outp,ang,N=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); nm=sys.argv[5:]
    async with B('t_mv.html') as b:
        await b.ev("([k,c])=>load1(k,c)",[who,[1,[.12,.1,.1,.07]]]); L=[]
        for n in nm:
            dur=await b.ev("(n)=>CLP.CL[n].n/CLP.CL[n].fps",n)
            for i in range(N): L.append(im(await b.ev("([k,n,t,o])=>film(k,'act',n,t,o)",[who,n,dur*i/(N-1)*.99,dict(a=ang,first=1,n=6,ctr=1,W=150,H=200,d=4.6,y=.95,fov=30)])))
        row(L,outp,N)
asyncio.run(main())
