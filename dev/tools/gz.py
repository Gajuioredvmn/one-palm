"""握柄大特寫：從掌心那一側看。python3 gz.py who list name"""
import sys; from shot import *
async def main():
    who,L,nm=sys.argv[1:4]; L=eval(L); C='H' if who=='hero' else 'F'; o=[]
    async with B('t_mv.html') as b:
        await b.ev(f"go({int(who=='hero')},{int(who!='hero')})")
        for ex,t,md in L:
            o+=[im(x) for x in await b.ev("""([ex,C,T1,md])=>{const c=window[C],T=(0,eval)('('+ex+')'),O={p:[0,0,0],yaw:0},r=c.rig;U.uKey.value=[-.5,.4,.75,.9];r.two=md==='two'?1:0;r.sv={};const S=(a,b,x)=>{const u=Math.max(0,Math.min(1,(x-a)/(b-a)));return u*u*(3-2*u)};
             const fxo=t=>{const fx={dt:1/60};if(C==='H'){r.push=md==='hilt'?Math.min(1,t/.3):md==='cut'?Math.max(0,1-Math.max(0,t-.08)/.2):Math.min(1,t/.28);if(md==='hilt'){fx.hold=Math.min(1,t/.35);fx.hilt={k:Math.min(1,t/.36),s:0};r.B={m:0,w:1,s:0};r.hw=0;}if(md==='cut'){r.B={m:1,w:Math.max(0,1-t/.05),s:.03};r.hw=1;fx.hold=1-S(.02,.09,t);fx.hilt={k:r.B.w,s:.03};}if(md==='sheathe'){const a=S(.36,.54,t),s=.70*(1-S(.56,1.02,t));r.B={m:1,w:a,s};r.hw=1;fx.hold=S(.1,.35,t);fx.hilt={k:a,s};}}return fx;};
             r.solve(T,0,O,{...fxo(0),dt:-1});c.cloth.reset();let t=0;while(t<T1-1e-4){t+=1/60;r.solve(T,t,O,fxo(t));c.cloth.step(1/60,wf,0);}
             const h=r.h.R,i=r.ix.handR,q=r.Q[i],rot=v=>{const [x,y,z,w]=q,a=[y*v[2]-z*v[1]+w*v[0],z*v[0]-x*v[2]+w*v[1],x*v[1]-y*v[0]+w*v[2]];return [v[0]+2*(y*a[2]-z*a[1]),v[1]+2*(z*a[0]-x*a[2]),v[2]+2*(x*a[1]-y*a[0])];},f=rot(h.f),n=rot(h.n),tt=rot(h.t),p=r.P[i].map((v,k)=>v+f[k]*.08+n[k]*.02);g.sunC=[0,1,0];
             return [[1,0,.15],[.45,.75,.2],[-1,0,.1],[.2,.1,-1]].map(([a,b,c_])=>{const e=[0,1,2].map(k=>n[k]*a+tt[k]*b+f[k]*c_),l=Math.hypot(...e);return view(420,420,[0,1,2].map(k=>p[k]+e[k]/l*.42),p,32);});}""",[ex,C,t,md])]
    row(o,f'r/{nm}.jpg',4 if len(L)<2 else 8)
asyncio.run(main())
