import sys; from shot import *
async def main():
    async with B('t_vil.html') as b:
        print(await b.ev("()=>go()")); V=eval(open('r/vil_v.txt').read()); L=[im(await b.ev("([a,b,f])=>view(430,760,a,b,f)",[a,c,f])) for a,c,f in V]; row(L,sys.argv[1],4)
asyncio.run(main())
