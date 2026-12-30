import asyncio,sys; from g import *; import ct_js
async def go():
    L=[]
    for a in ('chop','sweep','rise'):
      for how in ('shan','tan'):
        async with GG(480,300) as b:
            await b.ev(ct_js.JS2)
            r=await b.ev("""([a,how])=>{G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.seen.foe=9;G.seen.red=1;G.force=[a,'sweep'];G.act='rest';until(()=>G.mode==='foe');until(()=>G.kind===a&&G.t0&&f_.t>0&&f_.t<G.t0-.3&&!h_.b,1500);until(()=>f_.t>=G.t0-(how==='tan'?.08:.17),300);G.inp=how;
             const seg=(p,a,b)=>{const d=b.map((v,i)=>v-a[i]),l=d[0]**2+d[1]**2+d[2]**2,t=Math.max(0,Math.min(1,((p[0]-a[0])*d[0]+(p[1]-a[1])*d[1]+(p[2]-a[2])*d[2])/l));return Math.hypot(...p.map((v,i)=>v-a[i]-d[i]*t));}; let m=9,at='',n=0,sh=null; const o=[]; const T0=f_.T; while(n++<140){T_(1); if(f_.T!==T0&&G.kind==='sweep'&&f_.t>G.t0-.3)break; for(const [bn,r] of [['head',.095],['spine3',.12],['spine2',.12]]){const p=H.rig.get(bn),q=[p[0],p[1]+.05,p[2]],d=seg(q,api.blade(0),api.blade(1))-r; if(d<m){m=d;at=bn+' '+(f_.T===T0?'前刀':'後刀')+f_.t.toFixed(2)+' h'+h_.t.toFixed(2);const p2=H.rig.get('spine2');api.A.yaw=f_.O.yaw;sh=shotAt([1,.3,.1],2.6,40,p2,480,300);}} } return [a,how,(m*100).toFixed(1)+'cm',at,sh]; }""",[a,how]); print(*r[:4]); L.append(im(r[4]))
    row(L,'r/hd.jpg',6)
asyncio.run(go())
