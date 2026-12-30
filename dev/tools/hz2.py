import asyncio,sys; from g import *; import ct_js
what=sys.argv[1]; names=sys.argv[2].split(','); fr=[int(x) for x in sys.argv[3].split(',')]; cam=sys.argv[4]; R=sys.argv[5]
async def go():
    L=[]
    for nm in names:
        async with GG(720,540) as b:
            await b.ev(ct_js.JS2)
            await b.ev("(seq)=>{G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.seen.foe=9;G.seen.red=1;G.force=seq;G.act='rest';until(()=>G.mode==='foe');}",[nm])
            await b.ev("(nm)=>until(()=>G.kind===nm&&G.t0&&f_.t>0&&f_.t<G.t0-.3&&!h_.b,1500)",nm)
            side="()=>{const p=H.rig.get('spine2'),q=F.rig.get('spine2');api.A.yaw=f_.O.yaw;return shotAt([%s],%s,38,p.map((v,i)=>i==1?v+.1:(v*.8+q[i]*.2)),720,540)}"%(cam,R)
            lead={'hit':0,'tan':-.08,'shan':-.16,'hold':-.5}[what]
            if what=='hit': await b.ev("()=>until(()=>f_.t>=G.t0-.002,300)"); await b.ev("()=>T_(1)")
            else:
                await b.ev("([l,w])=>{until(()=>f_.t>=G.t0+l-.01,300);G.inp=w;}",[lead,what])
                await b.ev("()=>until(()=>%s,300)"%('G.stop>0' if what=='tan' else 'f_.t>=G.t0+.005')); 
            for k in fr: await b.ev("(n)=>{T_(n);G.ink=null;}",k); L.append(im(await b.ev(side)))
    row(L,f'r/z.jpg',len(fr))
asyncio.run(go())
