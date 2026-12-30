import asyncio; from g import *
async def go():
    async with GG() as b:
        L=[]; L.append(await b.shot()); print(await b.ev("()=>[G.mode,gfx.r.info.render.triangles,gfx.r.info.render.calls]"))
        await b.ev("()=>{G.joy=[0,1];T_(40)}"); L.append(await b.shot()); await b.ev("()=>{until(()=>G.mode==='turn');G.joy=[0,0];T_(50)}"); L.append(await b.shot()); print(await b.ev("()=>[G.mode,JSON.stringify(G.plan&&{yaw:G.plan.yaw,br:G.plan.br,z3:G.plan.z3,zh:G.plan.zh,sc:G.plan.sc}),h_.O.p.map(v=>+v.toFixed(2)),f_.O.p.map(v=>+v.toFixed(2)),gfx.r.info.render.triangles]"))
        await b.ev("()=>{G.qi=6;G.act='palm';G.press=true;until(()=>G.mode==='charge');T_(30)}"); L.append(await b.shot()); await b.ev("()=>{until(()=>G.held>2.53);}"); L.append(await b.shot()); await b.ev("()=>{G.press=false;until(()=>G.mode==='strike');}")
        for t in ('.40','.46','.56','.8','1.0','1.3','1.9'): await b.ev(f"()=>until(()=>h_.t>{t},3000)"); L.append(await b.shot())
        print(await b.ev("()=>[G.mode,G.fp,G.hp,G.qi,h_.t]")); row(L,'r/m1.jpg',3)
asyncio.run(go())
