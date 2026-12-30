import asyncio,sys; from g import *; import ct_js
async def go():
    async with GG(600,420) as b:
        await b.ev(ct_js.JS2); L=[]
        await b.ev("()=>{G.joy=[0,1];G.seen={walk:1};f_.O.p=[40,0,40]}")
        for i in range(4): await b.ev("()=>{G.joy=[0,1];T_(%d)}"%(75 if i==0 else 9)); L.append(im(await b.ev("()=>{api.A.yaw=h_.O.yaw;return shotAt([%s],2.6,40,H.rig.get('spine2'),600,420)}"%('1,.2,.6' if i<2 else '-1,.2,.6')))); print(await b.ev("()=>h_.run&&h_.run.v"))
    row(L,'r/ro.jpg',4)
asyncio.run(go())
