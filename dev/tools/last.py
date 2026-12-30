import asyncio,sys; from g import *
async def go():
    L=[]
    async with GG(844,390) as b:
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;G.act='palm';G.want=3;until(()=>G.mode==='strike',3000);}")
        await b.ev("()=>until(()=>h_.t>=.30,600)"); L.append(await b.shot()); await b.ev("()=>until(()=>h_.t>=.385,600)"); L.append(await b.shot())
        await b.ev("()=>until(()=>G.pr,600)")
        for t in (.05,.25,.7,1.2): await b.ev("(t)=>until(()=>G.pr.t>=t||!G.pr.on,600)",t); L.append(await b.shot())
        await b.ev("()=>until(()=>!G.pr||!G.pr.on,600)")
        for n in (4,6,6,8,10,14): await b.ev("(n)=>T_(n)",n); L.append(await b.shot())
        row(L,'r/last.jpg',4)
    P=[]
    async with GG(390,844) as b:
        for kind in ('palm','chain'):
            await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(70);G.qi=6;}")
            await b.ev("(k)=>{G.act=k;G.want=2;until(()=>G.pr,3000);until(()=>G.pr.t>.35,300);}",kind); P.append(await b.shot())
        row(P,'r/port2.jpg',2)
asyncio.run(go())
