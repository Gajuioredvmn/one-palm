import asyncio,sys; from g import *; import ct_js
kind,lv,t=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); C=[[-.62,.22,-.80,1.25],[-.88,.16,-.46,1.2],[.72,.30,-.72,1.25],[-.40,.42,-.95,1.25],[-.70,-.18,-.60,1.15],[.55,.05,-.9,1.2]]
async def go():
    async with GG(844,390) as b:
        await b.ev(ct_js.JS2); await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;}")
        if kind=='strike': await b.ev("(lv)=>{G.act='palm';G.want=lv;until(()=>G.mode==='strike',3000);until(()=>G.pr,900);}",lv)
        else: await b.ev("()=>{G.act='chain';until(()=>G.mode==='chain'&&h_.max<3&&h_.t>.2&&h_.t<.4,3000);for(const x of [.42,.82,1.42]){until(()=>h_.t>=x-.03||G.pr,900);G.inp='tap';T_(1);}until(()=>G.pr,900);}")
        await b.ev("(t)=>until(()=>!G.pr||G.pr.t>=t-1e-4,400)",t); L=[]
        for x,y,z,R in C: L.append(im(await b.ev("([d,R])=>{const c=G.pr.L.length>1?G.pr.c[0][1].map((v,i)=>(v+G.pr.c[1][1][i])/2):G.pr.c[0][1];return shotAt(d,R,37,[c[0],c[1]+.08,c[2]],844,390)}",[[x,y,z],R])))
        row(L,'r/ang.jpg',3)
asyncio.run(go())
