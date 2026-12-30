import asyncio,sys; from g import *; import ct_js
async def go():
    L=[]
    async with GG(620,520) as b:
        await b.ev(ct_js.JS2); 
        await b.ev("()=>{api.reset(false);G.fv={palm:0,cam:0,w:0};G.seen={walk:1,turn:1,foe:9,red:1};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.qi=6;}")
        sh=lambda C,s,d,R=.75: b.ev("([c,s,d,R])=>{const C=c==='F'?F:H,a=C.rig.get('uarm'+s),e=C.rig.get('larm'+s),o=c==='F'?f_:h_;api.A.yaw=o.O.yaw;return shotAt(d,R,42,e,520,520)}",[C,s,d,R])
        for C,S,d in (('F','L',[1,.2,.4]),('F','L',[.3,.3,1]),('F','R',[-1,.2,.5]),('H','R',[-1,.2,.4])): L.append(im(await sh(C,S,d)))
        await b.ev("()=>{G.act='palm';G.want=2;until(()=>G.pr,3000);T_(4)}")
        for C,S,d in (('F','L',[1,.2,.5]),('H','R',[-1,.2,.2]),('H','L',[1,.3,.1]),('F','R',[-1,.1,.3])): L.append(im(await sh(C,S,d,.85)))
        await b.ev("()=>{until(()=>G.mode==='foe',4000);until(()=>G.t0&&f_.max<9&&f_.t>G.t0-.2,900)}")
    row(L,'r/am.jpg',4); from PIL import Image as I; q=I.open('r/am.jpg'); q.resize((2000,int(q.height*2000/q.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
