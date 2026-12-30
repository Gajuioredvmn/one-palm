import asyncio,sys; from g import *; import ct_js
async def go():
    L=[]
    async with GG(420,460,1.2) as b:
        await b.ev(ct_js.JS2); await b.ev("()=>{api.reset(false);G.fv={palm:0,cam:0};G.seen={walk:1,turn:1,foe:9,red:1,rip:9};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.qi=6;G.act='palm';G.want=2;until(()=>G.mode==='charge',3000);}")
        sh=lambda d,R=1.25: b.ev("([d,R])=>shotAt(d,R,40,H.rig.get('spine1'),420,460)",[d,R])
        for t in (.12,.25,.45): await b.ev("(t)=>until(()=>G.held>=t,200)",t); L.append(im(await sh([.5,.15,-1])))
        await b.ev("()=>until(()=>G.held>=1.3,200)"); L.append(im(await sh([.5,.15,-1]))); L.append(im(await sh([1,.1,-.2])))
        await b.ev("()=>until(()=>G.pr,300)"); L.append(im(await sh([.3,.1,-1]))); L.append(im(await sh([1,.1,-.3])))
        await b.ev("()=>until(()=>h_.t>.42+2.8,600)"); L.append(im(await sh([.4,.15,-1])))
    row(L,'r/bk.jpg',8); q=Image.open('r/bk.jpg'); q.resize((2000,int(q.height*2000/q.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
