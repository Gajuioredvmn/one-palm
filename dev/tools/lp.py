import asyncio,sys; from g import *; import ct_js
async def go():
    async with GG(844,390) as b:
        await b.ev(ct_js.JS2); L=[]; M=[]
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(60);G.qi=6;G.act='palm';G.want=3;until(()=>G.mode==='chase'&&h_.t>G.t3+.8,4000);G.inp='chase';until(()=>G.mode==='leap'&&h_.max>2&&!h_.run&&h_.t>.2,2000);}")
        for t in (.44,.495,.52,.58,.70,.84):
            await b.ev("(t)=>until(()=>h_.t>=t,400)",t); L.append(await b.shot())
            M.append(im(await b.ev("()=>shotAt([-1,.5,-.2],.9,40,F.at(F.pts.R),844,390)")))
            print(t,await b.ev("()=>(H.rig.info.dR||0).toFixed(2)+' 臂超'+(H.rig.info.aR||0).toFixed(1)+' 腕'+(H.rig.info.pwR||0).toFixed(0)+' 腿'+((H.rig.info.sR||0)*100).toFixed(0)+' '+gap(H,'R')"))
        row(L+M,'r/lp.jpg',6)
asyncio.run(go())
