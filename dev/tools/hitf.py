"""挨刀、彈刀、閃躲的關鍵格。用法：hitf.py hit|tan|shan"""
import asyncio,sys; from g import *; import ct_js
what=sys.argv[1]; names=sys.argv[2:] or ['chop','sweep','rise','thrust']
async def go():
    L=[]
    for nm in names:
        async with GG(640,360) as b:
            await b.ev(ct_js.JS2)
            await b.ev("(seq)=>{G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.seen.foe=9;G.seen.red=1;G.force=seq;G.act='rest';until(()=>G.mode==='foe');}",[nm])
            await b.ev("(nm)=>until(()=>G.kind===nm&&G.t0&&f_.t>0&&f_.t<G.t0-.3&&!h_.b,1500)",nm)
            if nm=='smash':
                R=[]; await b.ev("()=>until(()=>f_.t>=G.t0-.5,300)")
                if what=='tan': await b.ev("()=>{G.inp='tan';G.dnT=1;}")
                sd="()=>{const p=H.rig.get('spine2'),q=F.rig.get('spine2');api.A.yaw=f_.O.yaw;return shotAt([1,.25,.15],2.7,40,p.map((v,i)=>i==1?1.15+h_.O.p[1]:(v*.6+q[i]*.4)),640,360)}"
                if what=='shan': await b.ev("()=>{until(()=>f_.t>=G.t0-.2,300);G.inp='shan'}")
                for t in (-.12,-.07,-.05,.0,.06):
                    if t==-.05 and what=='tan': await b.ev("()=>{G.dnT=0;G.upT=1;until(()=>G.stop>0,100);T_(2)}")
                    elif not(what=='tan' and t>-.05): await b.ev("(t)=>until(()=>f_.t>=G.t0+t,60)",t)
                    else: await b.ev("()=>T_(9)")
                    await b.ev("()=>{G.ink=null}"); R.append(im(await b.ev(sd)))
                print('smash',await b.ev("()=>[G.hp,G.fp,G.ps,G.hs,(G.clashD*100).toFixed(1),G.mode].join(' ')")); await b.ev("()=>{G.inp=null;until(()=>G.mode==='turn',1500)}"); print(await b.ev("()=>[G.hp,G.fp,G.ps,G.hs,G.mode].join(' ')")); L+=R; continue
            side="()=>{const p=H.rig.get('spine2'),q=F.rig.get('spine2');const y=f_.O.yaw*Math.PI/180;api.A.yaw=f_.O.yaw;return shotAt([%s],%s,38,p.map((v,i)=>i==1?v+.05:(v*.62+q[i]*.38)),640,360)}"
            lead={'hit':0,'tan':-.08,'shan':-.16}[what]
            if what!='hit': await b.ev("([l,w])=>{until(()=>f_.t>=G.t0+l-.01,300);G.inp=w;}",[lead,what])
            if what=='hit': await b.ev("()=>until(()=>f_.t>=G.t0-.06,300)"); L.append(im(await b.ev(side%('1,.25,.15',2.5))))
            if what=='tan': await b.ev("()=>until(()=>G.stop>0,300)"); await b.ev("()=>T_(2)"); print(nm,'刀劍',await b.ev("()=>(G.clashD*100).toFixed(1)+'cm 臂'+(H.rig.info.aR||0).toFixed(1)+' 腕'+(H.rig.info.wR||0).toFixed(0)"))
            elif what=='hit': await b.ev("()=>until(()=>f_.t>=G.t0-.002,300)"); await b.ev("()=>{T_(1)}"); print(nm,'刀到身',await b.ev("()=>((G.hitD||9)*100).toFixed(1)+'cm 臂'+(F.rig.info.aR||0).toFixed(1)+' 腕'+(F.rig.info.wR||0).toFixed(0)"))
            else: await b.ev("()=>until(()=>f_.t>=G.t0+.005,300)"); print(nm,'離刀',await b.ev("()=>{let m=9;for(const nm of ['solid','skin']){const p=sk(H,nm);for(let i=0;i<p.length;i+=6)for(let u=.1;u<=1;u+=.06){const q=api.blade(u),l=Math.hypot(p[i]-q[0],p[i+1]-q[1],p[i+2]-q[2]);if(l<m)m=l;}}return (m*100).toFixed(1)+'cm'}"))
            for k in ((0,3,6,14) if what!='shan' else (0,5,9,22)):
                await b.ev("(n)=>{G.ink=null;T_(n)}",k); L.append(im(await b.ev(side%('1,.25,.15',2.5))) )
            L.append(await b.shot())
    row(L,f'r/h_{what}.jpg',5 if what!='hit' else 6)
asyncio.run(go())
