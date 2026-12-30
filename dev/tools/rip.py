import asyncio,sys; from g import *; import ct_js
async def go():
    L=[]
    async with GG(640,360) as b:
        await b.ev(ct_js.JS2)
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.seen.foe=9;G.seen.red=1;G.force=['chop'];G.act='rest';until(()=>G.mode==='foe');}")
        await b.ev("()=>until(()=>G.kind==='chop'&&G.t0&&f_.t>0&&f_.t<G.t0-.3&&!h_.b,1500)")
        side="()=>{const p=H.rig.get('spine2'),q=F.rig.get('spine2');api.A.yaw=h_.O.yaw+180;return shotAt([%s],%s,38,p.map((v,i)=>i==1?v+.05:(v*.5+q[i]*.5)),640,360)}"
        L.append(await b.shot())
        await b.ev("()=>until(()=>f_.t>=G.t0-.2,300)"); await b.p.screenshot(path='r/ui1.png'); 
        await b.ev("()=>{until(()=>f_.t>=G.t0-.08,300);G.inp='tan';until(()=>G.stop>0,300);until(()=>G.aim&&G.aim.k==='rip',200);T_(10);}")
        L.append(await b.shot()); await b.ev("()=>api.render()"); await b.p.screenshot(path='r/ui2.png'); await b.ev("()=>{G.inp='tan'}")
        for T in (.05,.10,.14,.17,.175,.25,.4,.75): 
            await b.ev("(t)=>until(()=>h_.T&&h_.T===RIP_()&&h_.t>=t,200)",T); await b.ev("()=>{G.ink=null}"); L.append(im(await b.ev(side%('.9,.25,-.35',2.6))))
        print(await b.ev("()=>'劍到身 '+(G.hitD*100).toFixed(1)+' 臂超'+(H.rig.info.aR||0).toFixed(1)"))
        await b.ev("()=>T_(20)"); L.append(await b.shot()); await b.ev("()=>until(()=>G.mode==='turn',900)"); L.append(await b.shot())
        print(await b.ev("()=>[G.fp,G.hp,G.ps,G.hs,G.mode].join(' ')"))
    row(L,'r/rip.jpg',4)
asyncio.run(go())
