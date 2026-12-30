"""直立畫面連圖：python3 po.py → r/a.jpg"""
import asyncio,sys; from g import *; import ct_js
W_,H_=390,844
async def go():
    L=[]
    async with GG(W_,H_,1.5) as b:
        async def s(n): await b.full('r/_p.png'); L.append(Image.open('r/_p.png').convert('RGB')); print(n)
        await b.ev("()=>{api.reset(false);G.fv={palm:0,cam:0,w:0};G.co.next();T_(30)}"); await s('roam')
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(70);G.qi=6}"); await s('turn')
        await b.ev("()=>{G.act='palm';G.want=2;until(()=>G.mode==='charge',3000);T_(70)}"); await s('charge')
        await b.ev("()=>{until(()=>G.pr,3000);T_(10)}"); await s('press')
        await b.ev("()=>{until(()=>!G.pr||!G.pr.on,3000);T_(30)}"); await s('fly')
        await b.ev("()=>{until(()=>G.mode==='foe',4000);until(()=>G.t0&&f_.max<9&&f_.t>G.t0-.2,900)}"); await s('foe')
    row(L,'r/po.jpg',6); L=Image.open('r/po.jpg'); L.resize((1980,int(L.height*1980/L.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
