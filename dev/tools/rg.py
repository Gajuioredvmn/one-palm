import asyncio,sys; from g import *; import ct_js
async def go():
    async with GG(560,560) as b:
        await b.ev(ct_js.JS2); L=[]
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(40);G.fp=70;G.act='rest';until(()=>G.mode==='rage',2000);}")
        for t in (.12,.3,.45,.6,.75,1.0,1.4,1.7):
            await b.ev("(t)=>until(()=>f_.t>=t||G.mode!=='rage',300)",t); await b.ev("()=>{G.ink=null}"); L.append(im(await b.ev("()=>{api.A.yaw=f_.O.yaw;return shotAt([.35,.05,1],2.6,40,F.rig.get('spine2'),560,560)}"))); print(t,await b.ev("()=>'腕 '+(F.rig.info.wL||0).toFixed(0)+' '+(F.rig.info.wR||0).toFixed(0)"))
    row(L,'r/rg.jpg',4)
asyncio.run(go())
