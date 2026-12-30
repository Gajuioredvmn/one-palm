from shot import *
async def main():
    async with B('t_char.html') as b:
        print('粒子',await b.ev("go('foe',1.06,{hair:[.018,.0145,.0125]})")); await b.ev("pose({fR:[{t:0,v:[.7,.85,.88,.9,.9,0]}],hR:[{t:0,v:[-.30,-.36,.18,-.1,-.75,.65,.9,-.2,.1,-.5,0,-1,0]}]})"); await b.ev("reset()"); print('每步 ms',await b.ev("run(100)"))
        L=[im(await b.ev(f"view(560,860,{a},{y},{d},{f},{ty},0)")) for a,y,d,f,ty in ((20,1.2,3.6,33,.98),(-60,1.2,3.6,33,.98),(195,1.3,3.6,33,.98))]; row(L,'r/f1.jpg')
        L=[im(await b.ev(f"view(560,620,{a},{y},{d},{f},{ty},0)")) for a,y,d,f,ty in ((12,1.66,1.35,32,1.58),(65,1.66,1.35,32,1.58),(175,1.6,1.6,32,1.5))]; row(L,'r/f2.jpg')
asyncio.run(main())
