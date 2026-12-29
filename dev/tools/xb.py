import asyncio,sys; from g import *; import ct_js
async def go():
    L=[]
    async with GG(390,844,1.2) as b:
        await b.ev(ct_js.JS2)
        for v in [int(x) for x in sys.argv[1].split(',')]:
            await b.ev("(v)=>{api.reset(false);G.fv={palm:v,cam:0,sky:'up'};G.seen={walk:1,turn:1,foe:9,red:1,rip:9};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.qi=6;G.act='palm';G.want=3;until(()=>G.pr,4000);}",v)
            for t in (.05,.20,.36,.55,.80,1.05,1.28,1.40,1.55): await b.ev("(t)=>until(()=>!G.pr||!G.pr.on||G.pr.t>=t,300)",t); L.append(await b.shot())
    row(L,'r/xb.jpg',9); q=Image.open('r/xb.jpg'); q.resize((2000,int(q.height*2000/q.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
