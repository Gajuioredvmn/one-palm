from shot import *
async def main():
    for nm,o in (('hero','{}'),('foe','{hair:[.018,.0145,.0125]}')):
        async with B('t_char.html') as b:
            await b.ev(f"go('{nm}',1.,{o})"); await b.ev("pose({})"); await b.ev("reset()"); await b.ev("run(60)"); L=[]
            for e in ('calm','fierce','pain','roar','gasp','tired'): await b.ev(f"C.face.set('{e}',1,99);C.face.noBlink=1;for(let i=0;i<20;i++)C.face.step(.05)"); L.append(im(await b.ev("view(380,420,150,1.72,.95,28,1.68,0)" if 0 else "view(380,420,-25,1.70,.95,28,1.67,0)")))
            row(L,f'r/face_{nm}.jpg',3)
asyncio.run(main())
