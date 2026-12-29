"""光影對照：直立六個角度 → r/lt_<名>.jpg"""
import asyncio,sys; from g import *; import ct_js
W_,H_=390,844
async def go():
    L=[]
    async with GG(W_,H_,1.2) as b:
        await b.ev(ct_js.JS2)
        await b.ev("()=>{api.reset(false);G.fv={palm:0,cam:0,w:0};G.seen={walk:1,turn:1,foe:9,red:1};G.co.next();T_(20)}"); L.append(await b.shot())
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.act='palm';G.want=1;until(()=>G.mode==='charge',3000);T_(20)}")
        for d,R,h in (((1,.02,.25),3.6,1.15),((-1,.02,.3),3.6,1.15),((.35,-.05,1),2.6,1.2),((.5,-.18,-1),3.4,1.5),((.7,.9,-.8),4.2,.9)):
            L.append(im(await b.ev("([d,R,h])=>{const p=H.rig.get('spine2'),q=F.rig.get('spine2');return shotAt(d,R,58,[p[0]*.6+q[0]*.4,h_.O.p[1]+h,p[2]*.6+q[2]*.4],468,1012)}",[d,R,h])))
    row(L,f'r/lt_{sys.argv[1]}.jpg',6); q=Image.open(f'r/lt_{sys.argv[1]}.jpg'); q.resize((2000,int(q.height*2000/q.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
