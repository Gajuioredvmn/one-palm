import asyncio,sys; from g import *; import ct_js
async def go():
    async with GG(720,400) as b:
        await b.ev(ct_js.JS2); L=[]
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;G.act='sword';until(()=>G.shot==='draw'&&h_.t>1.0,3000);until(()=>{G.inp='tap';return G.mode==='cut'},300)}")
        for t in (.05,.09,.115,.121,.15,.20,.33):
            await b.ev("(t)=>until(()=>h_.t>=t,300)",t); 
            if t==.121: await b.ev("()=>T_(1)"); print(await b.ev("()=>'劍到身'+(G.hitD*100).toFixed(1)+' 臂超'+(H.rig.info.aR||0).toFixed(1)+' 腕'+(H.rig.info.wR||0).toFixed(0)"))
            await b.ev("()=>{G.ink=null}"); L.append(im(await b.ev("()=>shotAt([-1,.45,-.25],2.6,40,F.rig.get('spine2'),720,400)")))
        await b.ev("()=>T_(30)"); L.append(await b.shot())
    row(L,'r/sw.jpg',4)
asyncio.run(go())
