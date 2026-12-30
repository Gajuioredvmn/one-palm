import asyncio; from g import *
async def go():
    async with GG(1280,600) as b:
        L=[]
        for x,z,y in ((0,-4,0),(8,10,120),(-12,-6,250),(3,18,190)):
            await b.ev(f"()=>{{h_.O.p=[{x},0,{z}];G.cy={y};h_.O.yaw={y};G.co=null;G.mode='roam';G.camS=null;T_(12);}}"); L.append(await b.shot())
        row(L,'r/world2.jpg',2)
asyncio.run(go())
