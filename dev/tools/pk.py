"""打中那一下的直立畫面：python3 pk.py kind cam,cam.. """
import asyncio,sys; from g import *; import ct_js
W_,H_=390,844
async def go():
    L=[]
    async with GG(W_,H_,1.3) as b:
        await b.ev(ct_js.JS2)
        for cv in [int(x) for x in sys.argv[2].split(',')]:
            k=sys.argv[1]
            await b.ev("([k,cv])=>{api.reset(false);G.fv={palm:k==='g'?0:3,sky:k,cam:cv,skc:cv%2};G.seen={walk:1,turn:1,foe:9,red:1,rip:9};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.qi=6;G.act='palm';G.want=2;until(()=>G.pr,3000);}",[k,cv])
            for q in (2,5,8,8,8,10): await b.ev("(q)=>T_(q)",q); L.append(await b.shot())
            print(cv,await b.ev("()=>G.cut+' '+G.hd"))
    row(L,'r/pk.jpg',6); q=Image.open('r/pk.jpg'); q.resize((1900,int(q.height*1900/q.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
