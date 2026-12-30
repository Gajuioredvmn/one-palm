"""握姿總表：一次拍很多動作的手部特寫"""
import sys; from shot import *
async def main():
    who=sys.argv[1]; L=eval(sys.argv[2]); C='H' if who=='hero' else 'F'
    async with B('t_mv.html') as b:
        await b.ev(f"go({int(who=='hero')},{int(who!='hero')})"); out=[]
        for ex,t,md in L:
            S=await b.ev("""([ex,C,T1,md])=>{const c=window[C],r=c.rig,O={p:[0,0,0],yaw:0};window.PH=T1;const T=(0,eval)('('+ex+')');U.uKey.value=[.1,.35,.9,1.1];r.sv={};r.two=md==='two'?1:0;const X=t=>{if(C==='H')r.push=md==='hilt'?Math.min(1,t/.3):1;if(md==='hilt'){r.B={m:0,w:1,s:0};r.hw=0;return{hold:Math.min(1,t/.35),hilt:{k:Math.min(1,t/.36),s:0}}}if(md==='cut'){r.B={m:1,w:Math.max(0,1-t/.05),s:.03};r.hw=1;return{}}if(md==='sheathe'){const S=(a,b,x)=>{const u=Math.max(0,Math.min(1,(x-a)/(b-a)));return u*u*(3-2*u)},a=S(.36,.54,t),s=.70*(1-S(.56,1.02,t));r.B={m:1,w:a,s};r.hw=1;return{hold:S(.1,.35,t),hilt:{k:a,s}}}return{}};
              const t0=Math.max(0,T1-.6);r.solve(T,md==='g'?0:t0,O,{dt:-1,...X(t0)});c.cloth.reset();for(let i=0;i<30;i++)c.cloth.step(1/60,wf,0);for(let t=t0;t<T1;t+=1/60){r.solve(T,md==='g'?0:t,O,{dt:1/60,...X(t)});c.cloth.step(1/60,wf,0);}r.two=0;
              const p=r.get('handR'),q=r.P[r.ix[C==='F'?'wpn':'blade']],m=C==='F'?[(p[0]+q[0])/2,(p[1]+q[1])/2,(p[2]+q[2])/2]:p,o=[];g.sunC=[0,1,p[2]/2];for(const d of [[-.9,.25,.6],[.5,.3,1],[-.3,1,.5]]){const l=Math.hypot(...d);o.push(view(300,300,m.map((v,i)=>v+d[i]/l*.75),m,33));}const pz=r.P[0][2],px=r.P[0][0];o.push(view(300,300,[px-1.9,1.3,pz+2.3],[px,.98,pz+.1],40));o.push(view(300,300,[px+1.6,1.3,pz+2.4],[px,.98,pz+.1],40));return o;}""",[ex,C,t,md]); out+= [im(x) for x in S]
        row(out,f'r/{sys.argv[3]}.jpg',10)
asyncio.run(main())
