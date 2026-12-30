"""劍勢連圖：拔劍、架式、收劍；每招彈刀在遊戲裡的接觸"""
import asyncio,sys; from g import *; import ct_js
async def go():
    async with GG(844,390) as b:
        await b.ev(ct_js.JS2); L=[]
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(60);G.seen.foe=9;G.seen.red=1;G.force=['chop'];G.act='rest';until(()=>G.mode==='foe');}")
        for t in (.06,.11,.16,.20,.26,.34,.45): await b.ev("(t)=>until(()=>h_.t>=t||h_.T!==h_.T,200)",t); L.append(im(await b.ev("()=>{const p=H.rig.get('spine2');return shotAt([.9,.25,1.0],2.0,40,p,560,420)}")))
        await b.ev("()=>T_(26)"); L.append(im(await b.ev("()=>{const p=H.rig.get('spine2');return shotAt([.9,.25,1.0],2.0,40,p,560,420)}")))
        print(await b.ev("()=>[G.swd,h_.t,JSON.stringify(H.rig.B)].join(' ')"))
        row(L,'r/sd1.jpg',4)
    L=[]
    for nm in ('chop','sweep','rise'):
        async with GG(844,390) as b:
            await b.ev(ct_js.JS2)
            await b.ev("(seq)=>{G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.seen.foe=9;G.seen.red=1;G.force=seq;G.act='rest';until(()=>G.mode==='foe');}",[nm])
            await b.ev("(nm)=>until(()=>G.kind===nm&&G.sw1&&f_.t>0&&f_.max<9&&!h_.b,1500)",nm); await b.ev("()=>{until(()=>f_.t>=G.sw1-.20,200);G.inp='tan';}")
            await b.ev("()=>until(()=>G.stop>0,60)"); print(nm,await b.ev("()=>{const o=[];for(let i=0;i<7;i++){T_(1);const S=(a,b)=>a.map((v,k)=>v-b[k]);const a=H.rig.tip(.0),e=H.rig.tip(.72);let m=9,uu,vv;for(let u=0;u<=1;u+=.02)for(let v=0;v<=1;v+=.02){const q=a.map((x,k)=>x+(e[k]-x)*v),l=Math.hypot(...S(api.blade(u),q));if(l<m){m=l;uu=u;vv=v;}}o.push((G.stop>0?'停':'')+(m*100).toFixed(1)+'@刀'+uu.toFixed(1)+'劍'+vv.toFixed(1));}return o.join(' ')+' w'+(h_.fx&&h_.fx.wp?h_.fx.wp.w:'-')}")); print(await b.ev("()=>'刀劍距離 '+(G.clashD*100).toFixed(1)+'cm 臂超 '+(H.rig.info.aR||0).toFixed(1)+' 腕 '+(H.rig.info.wR||0).toFixed(0)+' 扭 '+(H.rig.info.qR||0).toFixed(0)"))
            L.append(await b.shot()); await b.ev("()=>{G.ink=null;T_(1)}"); L.append(im(await b.ev("()=>shotAt([-.9,.35,-.7],1.7,40,F.rig.get('handR').map((v,i)=>(v+H.rig.get('handR')[i])/2),844,390)"))); await b.ev("()=>T_(12)"); L.append(await b.shot()); await b.ev("()=>T_(22)"); L.append(await b.shot())
            r=await b.ev("()=>{const n=until(()=>h_.T&&h_.T!==0&&H.rig.B.m&&H.rig.B.w>.3,900);return n}"); L.append(im(await b.ev("()=>{const p=H.rig.get('spine2');return shotAt([.9,.25,1.0],2.0,40,p,844,390)}")))
            print(await b.ev("()=>{const n=until(()=>G.mode==='turn',1500);return [n,G.swd,G.hp,JSON.stringify(H.rig.B)].join(' ')}"))
    row(L,'r/sd2.jpg',5)
asyncio.run(go())
