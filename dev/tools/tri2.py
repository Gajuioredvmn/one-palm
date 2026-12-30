import asyncio,sys; from g import *
async def go():
    for m in (0,1):
        class Q_(GG):
            def __init__(s): super().__init__(844,390); s.page=f'index.html?test=1&map={m}&pr=1'
        async with Q_() as b:
            await b.ev("()=>{T_(5)}"); print(m,await b.ev("()=>{const r=gfx.r,o=r.info; o.autoReset=false; o.reset(); api.render(); const a=o.render.triangles,c=o.render.calls; const L=[]; sc_.traverse(x=>{if(x.isMesh&&x.visible){const g=x.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3*(g.instanceCount&&isFinite(g.instanceCount)?g.instanceCount:1);L.push([Math.round(n),x.userData.cast?1:0]);}}); L.sort((a,b)=>b[0]-a[0]); return JSON.stringify({a,c,top:L.slice(0,14),sum:L.reduce((s,q)=>s+q[0],0)})}"))
asyncio.run(go())
