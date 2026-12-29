import sys,json,time; from shot import *
O={'hero':dict(blend=.25,age=-.2,shape=dict(length=1.05,girth=.95,palmWidth=.99,tendons=1.35,joints=.35,knuckles=1.0,veins=.30,foldDepth=1.1,tipTaper=.93,trim=-.6,film=0),color='#c99272',print='W-0032',size=2048,tris=6400),
'foe':dict(blend=.95,age=.35,shape=dict(tendons=1.7,joints=.6,veins=.9,foldDepth=1.35,girth=1.12,trim=-.9),color='#a8714f',print='W-7K3FQ2M9',size=2048,tris=6400)}
async def main():
    for who in sys.argv[1:]:
        async with B('mkhand.html') as b:
            b.p.set_default_timeout(0); t=asyncio.create_task(b.ev("o=>mk(o)",O[who])); n=0; t0=time.time()
            while not t.done():
                await asyncio.sleep(5)
            for l in await b.ev("LOG"): print(l[:400])
            [open(f'b/hand_{who}{k}.glb','wb').write(base64.b64decode(x)) for k,x in zip(('','_hi'),t.result())]; print(who,'ok',round(time.time()-t0))
asyncio.run(main())
