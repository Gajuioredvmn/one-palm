import asyncio,sys; from g import *; import ct_js
async def go():
    L=[]
    for kind,lv,t in (('strike',1,.2),('strike',2,.40),('strike',3,1.0),('chain',2,.40)):
        async with GG(844,390,1.5) as b:
            await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;}")
            if kind=='strike': await b.ev("(lv)=>{G.act='palm';G.want=lv;until(()=>G.mode==='strike',3000);until(()=>G.pr,900);}",lv)
            else: await b.ev("()=>{G.act='chain';until(()=>G.mode==='chain'&&h_.max<3&&h_.t>.2&&h_.t<.4,3000);for(const x of [.42,.82,1.42]){until(()=>h_.t>=x-.03||G.pr,900);G.inp='tap';T_(1);}until(()=>G.pr,900);}")
            await b.ev("(t)=>until(()=>!G.pr||G.pr.t>=t-1e-4,400)",t); L.append(await b.shot())
    row(L,'r/big1.jpg',2)
asyncio.run(go())
