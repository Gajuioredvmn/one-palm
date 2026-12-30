import sys; from shot import *
async def main():
    async with B('t_mv.html') as b:
        await b.ev("go(0,1)")
        print(await b.ev("""()=>{const r=F.rig,h=r.h.R,o=[];const W=r.jp[r.ix.handR],loc=p=>{const d=p.map((v,i)=>v-W[i]);return [h.f,h.n,h.t].map(a=>(a[0]*d[0]+a[1]*d[1]+a[2]*d[2]).toFixed(3)).join()};for(const a of [2,3,4,5])o.push(a+': '+[1,2,3].map(k=>loc(r.jp[r.ix['f'+a+k+'R']])).join(' | ')+' 靜 '+h.fg[a].r.map(x=>x.toFixed(0)).join()+' sp '+h.fg[a].sp.toFixed(0));
          for(const g of [0,.3,.7])o.push('g'+g+' '+JSON.stringify(r.wrap('R',g,.0135).map(x=>x&&x.map(v=>+v.toFixed(0)))));
          const T=AN.swing('chop').T;r.solve(T,.4,{p:[0,0,0],yaw:0},{dt:-1});const w=r.wpnAt(),q=w.q,Y=(()=>{const v=[0,1,0],[x,y,z,s]=q,a=[y*v[2]-z*v[1]+s*v[0],z*v[0]-x*v[2]+s*v[1],x*v[1]-y*v[0]+s*v[2]];return [v[0]+2*(y*a[2]-z*a[1]),v[1]+2*(z*a[0]-x*a[2]),v[2]+2*(x*a[1]-y*a[0])];})();
          o.push('gA '+r.gA+' hw '+r.hw);for(const a of [2,3,4,5])o.push('離柄 '+a+' '+[1,2,3].map(k=>{const p=r.get('f'+a+k+'R'),d=p.map((v,i)=>v-w.c[i]),u=d[0]*Y[0]+d[1]*Y[1]+d[2]*Y[2];return (Math.hypot(...d.map((v,i)=>v-Y[i]*u))*100).toFixed(1)}).join());return o.join('\\n')}"""))
asyncio.run(main())
