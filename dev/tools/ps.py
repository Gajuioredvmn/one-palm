import asyncio,sys; from g import *; import ct_js
lv=int(sys.argv[1]); ts=[float(x) for x in sys.argv[2].split(',')]; af=[int(x) for x in sys.argv[3].split(',')]
async def go():
    async with GG(844,390,1.4) as b:
        await b.ev(ct_js.JS2); L=[]
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;}")
        await b.ev("(lv)=>{G.act='palm';G.want=lv;until(()=>G.mode==='strike',3000);until(()=>G.pr,900);}",lv)
        for t in ts: await b.ev("(t)=>until(()=>!G.pr||!G.pr.on||G.pr.t>=t-1e-4,400)",t); L.append(await b.shot()); print(t,await b.ev("()=>'腿超'+((H.rig.info.sL||0)*100).toFixed(1)+','+((H.rig.info.sR||0)*100).toFixed(1)+' 臂超'+(H.rig.info.aR||0).toFixed(1)+' 腕'+(H.rig.info.pwR||0).toFixed(0)+' '+gap(H,'R')"))
        for n in af: await b.ev("(n)=>{until(()=>!G.pr||!G.pr.on,400);T_(n)}",n); L.append(await b.shot())
    row(L,'r/ps.jpg',2)
asyncio.run(go())
