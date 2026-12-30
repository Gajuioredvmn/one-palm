from shot import *
async def main():
    async with B('t_char.html') as b:
        print('粒子',await b.ev("go('hero')")); await b.ev("pose({})"); await b.ev("reset()"); print('每步 ms',await b.ev("run(90)"))
        L=[im(await b.ev(f"view(560,860,{a},{y},{d},{f},{ty},0)")) for a,y,d,f,ty in ((20,1.2,3.6,32,.95),(-60,1.2,3.6,32,.95),(195,1.3,3.6,32,.95))]; row(L,'r/c1.jpg')
        L=[im(await b.ev(f"view(560,620,{a},{y},{d},{f},{ty},0)")) for a,y,d,f,ty in ((15,1.62,1.25,32,1.55),(70,1.62,1.25,32,1.55),(170,1.6,1.5,32,1.45))]; row(L,'r/c2.jpg')
asyncio.run(main())
