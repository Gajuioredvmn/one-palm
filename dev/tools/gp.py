import asyncio,sys; from g import *; import ct_js
async def go():
    L=[]
    async with GG(520,440,1.3) as b:
        await b.ev(ct_js.JS2); 
        await b.ev("()=>{api.reset(false);G.fv={w:0};G.seen={walk:1,turn:1,foe:9,red:1};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.qi=6;}")
        sh=lambda C,s,d,R=.42: b.ev("([c,s,d,R])=>{const C=c==='F'?F:H,a=C.rig.get('f31'+s),o=c==='F'?f_:h_;api.A.yaw=o.O.yaw;return shotAt(d,R,42,a,520,440)}",[C,s,d,R])
        for C,s,d in (('F','R',[-1,.2,.3]),('F','R',[.2,.3,1]),('F','L',[.6,.2,1]),('F','L',[-.8,.3,.5])): L.append(im(await sh(C,s,d)))
        await b.ev("()=>{G.act='rest';until(()=>G.mode==='foe',4000);until(()=>h_.T===api.SG,400);T_(10)}")
        for C,s,d in (('H','R',[-1,.2,.3]),('H','R',[.3,.3,1])): L.append(im(await sh(C,s,d)))
        await b.ev("()=>{until(()=>G.t0&&f_.max<9&&f_.t>G.t0-.2,900)}")
        for C,s,d in (('F','R',[-1,.2,.3]),('F','L',[1,.2,.5])): L.append(im(await sh(C,s,d)))
    row(L,'r/gp.jpg',4); from PIL import Image as I; q=I.open('r/gp.jpg'); q.resize((1900,int(q.height*1900/q.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
