import sys; from shot import *
async def main():
    async with B('t_mv.html') as b:
        await b.ev("go(1,0)")
        await b.ev("""()=>{const c=H,r=c.rig,T=MS.DRAW0,O={p:[0,0,0],yaw:0};U.uKey.value=[-.5,.4,.75,.7];const w=c.meshes[0].userData.mat.uniforms.mA.value,ix=%s;if(ix>=0){w[2].set(1,0,1,.5);w[5].set(0,1,0,.5);w[7].set(0,0,1,.5);w[11].set(1,1,0,.5);}const S=(a,b,x)=>Math.max(0,Math.min(1,(x-a)/(b-a)));let t=0;r.sv={};const st=dt=>{r.push=Math.min(1,t/.3);r.B={m:0,w:1,s:0};r.hw=0;r.solve(T,t,O,{dt,hold:S(0,.35,t),hilt:{k:S(0,.36,t),s:0}});};st(-1);c.cloth.reset();while(t<TT-1e-4){t+=1/60;st(1/60);c.cloth.step(1/60,wf,0);}
          const p=r.get('larmR');window.sh=[[1.1,1.15,1.2,.12,1.02,.1,30],[-.6,1.3,1.5,.1,1.05,.1,30],[.3,2.3,.9,.1,1.05,.15,26],[.9,1.9,.3,.28,1.2,-.02,24],[.9,1.6,-.7,.28,1.2,-.02,24]].map(c=>view(560,560,c.slice(0,3),c.slice(3,6),c[6]));}""".replace('TT',sys.argv[2]) % sys.argv[1])
        row([im(x) for x in await b.ev("sh")],'r/el2.jpg',5)
asyncio.run(main())
