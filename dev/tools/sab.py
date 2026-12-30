import asyncio,sys; from shot import *
async def go():
    async with B('index.html?test=1',300,200) as b:
        for lv in (1,2,3):
            print(lv,await b.ev("""([lv])=>{api.reset();G.mode='idle';api.begin(lv);let n=0;while(G.mode==='charge'&&n++<999)api.step(1/60);const o=[];const rot=(q,v)=>{const [x,y,z,w]=q,tx=2*(y*v[2]-z*v[1]),ty=2*(z*v[0]-x*v[2]),tz=2*(x*v[1]-y*v[0]);return [v[0]+w*tx+y*tz-z*ty,v[1]+w*ty+z*tx-x*tz,v[2]+w*tz+x*ty-y*tx];};
            const seg=(p1,q1,p2,q2)=>{let b=9;for(let i=0;i<=40;i++)for(let j=0;j<=10;j++){const a=i/40,c=j/10,d=Math.hypot(...[0,1,2].map(k=>p1[k]+(q1[k]-p1[k])*a-p2[k]-(q2[k]-p2[k])*c));b=Math.min(b,d)}return b;};
            for(let T=0;T<=(lv===3?.52:lv===2?1.1:3);T+=.02){H.rig.solve(G.HS,T,{p:[0,.03,0],yaw:0});F.rig.solve(G.FS,T,{p:[0,0,2.6],yaw:180});const P=F.rig.P,X=F.rig.ix,q=F.rig.Q[X.wpn],c=P[X.wpn],a=rot(q,[0,.14,0]).map((v,i)=>v+c[i]),e=rot(q,[0,.87,0]).map((v,i)=>v+c[i]);const h=H.rig,hp=k=>h.P[h.ix[k]],fp=k=>P[X[k]];const up=v=>[v[0],v[1]+.13,v[2]];
              const L=[['H頭',seg(a,e,up(hp('head')),hp('neck'))-.11],['H胸',seg(a,e,hp('spine3'),hp('spine1'))-.17],['H右臂',seg(a,e,hp('uarmR'),hp('handR'))-.07],['H左臂',seg(a,e,hp('uarmL'),hp('handL'))-.07],['F頭',seg(a,e,up(fp('head')),fp('neck'))-.12],['F胸',seg(a,e,fp('spine3'),fp('spine1'))-.18],['F左臂',seg(a,e,fp('uarmL'),fp('handL'))-.07],['F腿R',seg(a,e,fp('thighR'),fp('shinR'))-.12],['F腿L',seg(a,e,fp('thighL'),fp('shinL'))-.12],['F小腿R',seg(a,e,fp('shinR'),fp('footR'))-.10],['地',Math.min(a[1],e[1])]].filter(l=>l[1]<.02);if(L.length)o.push(T.toFixed(2)+' '+L.map(l=>l[0]+l[1].toFixed(2)).join(' '));}return '\\n'+o.join('\\n')}""",[lv]))
asyncio.run(go())
