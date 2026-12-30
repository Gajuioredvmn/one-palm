import asyncio; from shot import *
async def go():
    async with B('index.html?test=1',844,390) as b:
        r=await b.ev("""()=>{const o={};let s=0;const fr=gfx.fr,b3=gfx.bx;H.group.parent.traverse(m=>{if(!m.isMesh)return;const n=(m.geometry.index?m.geometry.index.count:m.geometry.attributes.position.count)/3*(m.geometry.instanceCount&&m.geometry.isInstancedBufferGeometry?m.geometry.instanceCount:1);let v=1;if(m.userData.box){const b=m.userData.box;b3.min.set(b[0],-1,b[1]);b3.max.set(b[2],b[4],b[3]);v=fr.intersectsBox(b3)}if(m.userData.only)v=0;const k=(m.geometry.index?m.geometry.index.count:m.geometry.attributes.position.count)/3+'x '+(m.userData.box?'chunk':'')+(m.userData.only?'only':'')+(m.userData.cast!==false?' cast':'');o[k]=o[k]||[0,0,0];o[k][0]++;o[k][1]+=n;o[k][2]+=v?n:0;});return JSON.stringify(o,null,0)}"""); import json; [print(k,v) for k,v in json.loads(r).items()]
asyncio.run(go())
