"""握姿特寫：python3 gq.py → r/a.jpg；每人四個角度（拇指側、手背、指節、掌側）"""
import asyncio,sys; from g import *; import ct_js
async def go():
    L=[]
    async with GG(520,440,1.3) as b:
        await b.ev(ct_js.JS2)
        await b.ev("()=>{api.reset(false);G.fv={w:0};G.seen={walk:1,turn:1,foe:9,red:1};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.qi=6;}")
        await b.ev("()=>{G.act='rest';until(()=>G.mode==='foe',4000);until(()=>h_.T===api.SG,400);T_(16)}")
        print(await b.ev("()=>['F','H'].map(c=>{const r=(c==='F'?F:H).rig;const w=r.wrap('R',r.gA??.3,r.hR||.0135);return [c,r.hR,r.gA,r.hs,JSON.stringify(w.slice(2).map(a=>a.map(x=>Math.round(x))))]})"))
        for c in 'FH':
            for v in ('t','n','b','d'):
                L.append(im(await b.ev("([c,v])=>{const qr=(q,v)=>{const x=q[0],y=q[1],z=q[2],w=q[3],tx=2*(y*v[2]-z*v[1]),ty=2*(z*v[0]-x*v[2]),tz=2*(x*v[1]-y*v[0]);return [v[0]+w*tx+y*tz-z*ty,v[1]+w*ty+z*tx-x*tz,v[2]+w*tz+x*ty-y*tx]};const C=c==='F'?F:H,R=C.rig,o=c==='F'?f_:h_,i=R.ix.handR,q=R.Q[i],h=R.h.R,f=qr(q,h.f),n=qr(q,h.n),t=[f[1]*n[2]-f[2]*n[1],f[2]*n[0]-f[0]*n[2],f[0]*n[1]-f[1]*n[0]],P=R.P[i],a=[0,1,2].map(k=>P[k]+f[k]*.085+n[k]*.02);const D={t:[t,.9,f,.35,n,-.1],n:[n,-1,t,.35,f,.1],b:[f,1,t,.35,n,-.3],d:[n,1,t,.5,f,.35]}[v];const w=[0,1,2].map(k=>D[0][k]*D[1]+D[2][k]*D[3]+D[4][k]*D[5]);const y=o.O.yaw/57.29578;api.A.yaw=o.O.yaw;const loc=[w[0]*Math.cos(y)-w[2]*Math.sin(y),w[1],w[0]*Math.sin(y)+w[2]*Math.cos(y)];return shotAt(loc,.36,40,a,520,440)}",[c,v])))
    row(L,'r/gq.jpg',4); from PIL import Image as I; q=I.open('r/gq.jpg'); q.resize((1900,int(q.height*1900/q.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
