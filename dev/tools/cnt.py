import sys; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=1&pr=.5',w=200,h=300) as b:
        await b.ev(AUTOJS); print(await b.ev("()=>{ let L=[]; E.sc.traverse(o=>{ const g=o.geometry; if(g&&g.attributes&&g.attributes.position){ const n=(g.index?g.index.count:g.attributes.position.count)/3*(g.instanceCount&&isFinite(g.instanceCount)?g.instanceCount:1); L.push([Math.round(n),g.attributes.position.count,o.castShadow?1:0,o.visible?1:0]); } }); L.sort((a,b)=>b[0]-a[0]); return [L.reduce((a,b)=>a+b[0],0),L.slice(0,16)]; }")); print(b.err[-1:])
asyncio.run(main())
