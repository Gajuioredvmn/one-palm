"""各套動作：vr.py palm|dodge|parry|foe|rest"""
import asyncio,sys; from g import *; import ct_js
W=sys.argv[1]
START="""(fv)=>{api.reset(false);G.fv=fv;G.seen={walk:1,turn:1,foe:9,red:1,rip:9};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.qi=6;}"""
SH="([d,R,w])=>{const p=H.rig.get('spine2'),q=F.rig.get('spine2');api.A.yaw=w?h_.O.yaw+180:api.A.yaw;return shotAt(d,R,40,p.map((v,i)=>i==1?1.15+h_.O.p[1]:(v*.6+q[i]*.4)),420,300)}"
async def go():
    L=[]
    async with GG(420,300) as b:
        await b.ev(ct_js.JS2)
        if W=='palm':
            for v in [int(x) for x in sys.argv[2].split(',')]:
                await b.ev(START,dict(palm=v,cam=v%3)); await b.ev("()=>{G.act='palm';G.want=1;until(()=>G.mode==='strike',3000);}")
                for t in (.02,.12,.20,.28,.36,.415): await b.ev("(t)=>until(()=>h_.t>=t||G.pr,200)",t); L.append(im(await b.ev("()=>shotAt([1,.3,-.35],3.6,40,toW_([0,1.05,1.2]),420,300)")))
                await b.ev("()=>T_(6)"); L.append(await b.shot()); print(v,await b.ev("()=>{const s=G.hd;return s+' 腕'+(H.rig.info['pw'+s]||0).toFixed(0)+' 臂超'+(H.rig.info['a'+s]||0).toFixed(1)+' '+gap(H,s)}")); await b.ev("()=>T_(12)"); L.append(await b.shot())
            n=8
        if W=='dodge':
            for k in ('chop','sweep','rise','sweepB'):
                for v in (0,1):
                    fv={'d'+k:v,'w':0,'wr':0,'wt':0}; await b.ev(START,fv); await b.ev("(k)=>{G.force=[k];G.act='rest';until(()=>G.mode==='foe');until(()=>G.kind===k&&G.t0&&f_.t>0&&f_.t<G.t0-.3&&!h_.b,1500);until(()=>f_.t>=G.t0-.22,300);G.inp='shan';}",k)
                    m=9
                    for x in (-.10,-.02,.0,.04,.10,.16):
                        await b.ev("(x)=>until(()=>f_.t>=G.t0+x,60)",x); L.append(im(await b.ev(SH,[[.9,.25,.1],2.7,1]))); r=await b.ev("()=>{let m=9;for(const nm of ['solid','skin']){const p=sk(H,nm);for(let i=0;i<p.length;i+=6)for(let u=.1;u<=1;u+=.06){const q=api.blade(u),l=Math.hypot(p[i]-q[0],p[i+1]-q[1],p[i+2]-q[2]);if(l<m)m=l;}}return m*100}"); m=min(m,r)
                    await b.ev("()=>T_(14)"); L.append(im(await b.ev(SH,[[.9,.25,.1],2.7,1]))); await b.ev("()=>T_(14)"); L.append(im(await b.ev(SH,[[.9,.25,.1],2.7,1]))); print(k,v,'離刀最近 %.1f'%m, await b.ev("()=>G.hp"))
            n=8
        if W=='parry':
            for k,p in (('chop',1),('rise',1),('sweepB',0),('chop',0),('sweep',0)):
                await b.ev(START,{'p'+k:p,'w':0,'wr':0,'pc':1+len(L)//6%2}); await b.ev("(k)=>{G.force=[k];G.act='rest';until(()=>G.mode==='foe');until(()=>G.kind===k&&G.t0&&f_.t>0&&f_.t<G.t0-.3&&!h_.b,1500);until(()=>f_.t>=G.t0-.09,300);G.inp='tan';until(()=>G.stop>0,100);T_(3)}",k); print(k,p,await b.ev("()=>'刀劍 '+(G.clashD*100).toFixed(1)+' 臂'+(H.rig.info.aR||0).toFixed(1)+' 腕'+(H.rig.info.wR||0).toFixed(0)"))
                await b.ev("()=>{G.ink=null}"); L.append(im(await b.ev(SH,[[-.6,.3,-.8],2.2,1]))); L.append(await b.shot()); await b.ev("()=>T_(8)"); L.append(await b.shot())
                for q in (3,5): await b.ev("(q)=>T_(q)",q); L.append(im(await b.ev(SH,[[-.6,.3,-.8],2.4,1])))
                await b.ev("()=>T_(10)"); L.append(await b.shot())
            n=6
        if W=='foe':
            for k,fv in (('chop',{'w':1}),('sweep',{'w':1}),('sweepB',{}),('rise',{'wr':1}),('thrust',{'wt':1})):
                await b.ev(START,fv); await b.ev("(k)=>{G.force=[k];G.act='rest';until(()=>G.mode==='foe');until(()=>G.kind===k&&G.t0&&f_.t>0&&f_.t<.06,1500);}",k); T0=await b.ev("()=>G.t0")
                for i in range(8): 
                    t=[.10,.18,.26,.36,T0-.25,T0-.12,T0-.04,T0][i]; await b.ev("(t)=>until(()=>f_.t>=t,300)",t); L.append(im(await b.ev(SH,[[.9,.25,-.35],2.9,1])))
                await b.ev("()=>T_(1)"); print(k,'刀到身',await b.ev("()=>((G.hitD||9)*100).toFixed(1)+' 臂'+(F.rig.info.aR||0).toFixed(1)+' 腕'+(F.rig.info.wR||0).toFixed(0)"))
            n=8
        if W=='rest':
            for v in (1,2,3):
                await b.ev(START,{'rest':v}); await b.ev("()=>{G.act='rest';until(()=>G.mode==='rest');}")
                for t in (.3,.6,.9,1.25,1.5,1.74): await b.ev("(t)=>until(()=>h_.t>=t||G.mode!=='rest',200)",t); L.append(im(await b.ev("()=>{api.A.yaw=h_.O.yaw;return shotAt([.5,.15,1],2.6,40,H.rig.get('spine2'),420,300)}")))
                print(v,await b.ev("()=>'腕 '+(H.rig.info.wL||0).toFixed(0)+' '+(H.rig.info.wR||0).toFixed(0)"))
            n=6
    row(L,f'r/vr_{W}.jpg',n); from PIL import Image as I; q=I.open(f'r/vr_{W}.jpg'); q.resize((1900,int(q.height*1900/q.width))).save('r/a.jpg',quality=86)
asyncio.run(go())
