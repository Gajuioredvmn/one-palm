"""黑風嶺流程截圖：python3 qt.py 從第幾關"""
import asyncio,sys; sys.path.insert(0,'/home/claude/wx'); from g import *; import ct_js
async def go():
    L=[]; st=int(sys.argv[1])
    async with B('index.html?test=1&map=1&pr=1',390,844) as b:
        await b.ev(JS); await b.ev(ct_js.JS2); f=await b.ev("()=>window.fail||''"); f and print(f)
        async def s(n):
            await b.ev("()=>api.render()"); await b.p.wait_for_timeout(500); await b.p.screenshot(path='r/_q.png'); L.append(Image.open('r/_q.png').convert('RGB')); print(n,await b.ev("()=>[G.mode,G.fk,Math.round(G.fp),G.hp,h_.O.p.map(v=>+v.toFixed(1)),f_.O.p.map(v=>+v.toFixed(1)),G.kind]"))
        if st==0:
            await b.ev("()=>{const b_=W_.board;G.joy=[0,0];T_(40);h_.O.p=[b_[0]-.9,h_.O.p[1],b_[1]-1.0];T_(30)}"); await s('榜前'); await b.ev("()=>{G.inp='use';T_(56)}"); await b.p.wait_for_timeout(400); await s('榜文'); await b.ev("()=>{G.inp='use';T_(20);h_.O.p=[PX(24),h_.O.p[1],24];T_(60)}"); await s('山路')
        else: await b.ev("(i)=>{QS_.got=1;QS_.i=i;}",st)
        if st>0:
            await b.ev("async i=>{await CF_(['f1','f2','f3'][i]);}",st); await b.p.wait_for_timeout(300); await b.ev("(i)=>{api.reset(false);G.co.next();T_(20)}",st); await b.p.wait_for_timeout(1500); await b.ev("()=>T_(20)"); await s('起點')
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='meet',3000);G.joy=[0,0];T_(50)}"); await s('登場'); await b.ev("()=>{until(()=>G.mode==='turn',900);T_(50)}"); await s('出手')
        await b.ev("()=>{G.act='rest';until(()=>G.mode==='foe',900);T_(20)}"); 
        for i in range(9): await b.ev("()=>T_(13)"); await s('他')
    row(L,'r/qt.jpg',7); q=Image.open('r/qt.jpg'); q.resize((2000,int(q.height*2000/q.width))).save('r/a.jpg',quality=86)
asyncio.run(go())
