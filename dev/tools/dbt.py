import asyncio,sys; from g import *; import ct_js
async def go():
    async with GG(844,390,1.5) as b:
        await b.ev(ct_js.JS2); await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;G.act='chain';until(()=>G.mode==='chain'&&h_.max<3&&h_.t>.2&&h_.t<.4,3000);for(const x of [.42,.82,1.42]){until(()=>h_.t>=x-.03||G.pr,900);G.inp='tap';T_(1);}until(()=>G.pr,900);until(()=>G.pr.t>.4,300);H.group.visible=false;}")
        print(await b.ev("()=>F.meshes.map((m,i)=>i+':'+m.geometry.attributes.position?.count+' '+Object.keys(F.geos).find(k=>F.geos[k]===m.geometry)).join(' ')"))
        L=[]
        V="()=>{const c=G.pr.c[0][1].map((v,i)=>(v+G.pr.c[1][1][i])/2);return shotAt([-.62,.2,-.8],.62,40,[c[0],c[1]+.06,c[2]],700,520)}"
        L.append(im(await b.ev(V)))
        await b.ev("()=>{const v=F.dn.value;window.sv=v.map(x=>x.w);v.forEach(x=>x.w=0)}"); L.append(im(await b.ev(V)))
        n=await b.ev("()=>F.meshes.length")
        for i in range(min(n,10)):
            await b.ev("(i)=>{F.meshes.forEach((m,k)=>m.visible=k!==i)}",i); L.append(im(await b.ev(V)))
        row(L,'r/dbt.jpg',4)
asyncio.run(go())
