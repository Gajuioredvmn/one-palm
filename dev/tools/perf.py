import asyncio; from shot import *
async def go():
    async with B('index.html?test=1',844,390) as b:
        print(await b.ev("()=>JSON.stringify({leaf:W_.leafTri,tri:gfx.r.info.render.triangles,calls:gfx.r.info.render.calls,hero:H.meshes.map(m=>m.geometry.index.count/3),foe:F.meshes.map(m=>m.geometry.index.count/3)})"))
        print(await b.ev("""()=>{api.begin(3);const r=[];let n=0;const t0=performance.now();for(;n<300;n++){api.step(1/60);api.camera(1/60);} r.push('step ms '+((performance.now()-t0)/300).toFixed(2)); return r.join()}"""))
        print(await b.ev("""async()=>{api.reset();G.mode='idle';const T=(f)=>{const t=performance.now();for(let i=0;i<200;i++)f();return ((performance.now()-t)/200).toFixed(3)};return JSON.stringify({hero:T(()=>H.cloth.step(1/60,window.wind_,.035)),foe:T(()=>F.cloth.step(1/60,window.wind_,0)),leaves:T(()=>L.step(1/60,window.wind_)),dust:T(()=>DU.step(1/60,window.wind_))})}"""))
asyncio.run(go())
