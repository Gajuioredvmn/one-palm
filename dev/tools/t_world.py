from shot import *
import time
async def main():
    async with B('t_world.html') as b:
        t=time.time(); await b.ev("go(1)"); print('載入',round(time.time()-t,2)); await b.ev("run(100)")
        V=[('[.86,1.62,-3.05]','[-.10,1.17,1.75]',45,'[0,1,1.6]'),('[12,2.4,14]','[16,1.6,20]',50,'[13,1,16]'),('[-15,2.2,6]','[-17,1.6,12]',50,'[-15,1,8]'),('[0,3,-24]','[0,1.6,-18]',50,'[0,1,-21]')]
        L=[]
        for p,t,f,s in V:
            await b.ev(f"g.sunC={s};L.c=[{p}[0],{p}[2]];run(4)"); L.append(im(await b.ev(f"view(1000,470,{p},{t},{f},[3,.2,.004,0])"))); print(await b.ev("info"))
        row(L,'r/w1.jpg',2)
asyncio.run(main())
