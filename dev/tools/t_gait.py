import sys; from shot import *
async def main():
    who=sys.argv[1]; vs=[float(x) for x in sys.argv[2].split(',')]; C='H' if who=='hero' else 'F'
    async with B('t_mv.html') as b:
        await b.ev(f"go({int(who=='hero')},{int(who!='hero')})"); L=[]
        for v in vs:
            r=await b.ev("""([v,C])=>{const c=window[C],st={ph:0},O={p:[0,0,0],yaw:0};let sl=0,mx=[0,0,0];const cy=MV.cyc(v);c.rig.solve(MV.gait(st,{v,foe:C==='F'}),0,O,{dt:-1});c.cloth.reset();window.sh=[];const N=90+Math.round(cy.T*60);let prev=null;for(let i=0;i<N;i++){const dt=1/60;st.ph+=dt/cy.T;O.p=[0,0,O.p[2]+v*dt];{const G=MV.gait(st,{v,foe:C==='F'});c.rig.lift=G.q;c.rig.solve(G,0,O,{dt,hold:C==='H'?1-G.q:0});}c.cloth.step(dt,wf,0);const q=c.rig.info;mx[0]=Math.max(mx[0],q.sL,q.sR);mx[1]=Math.max(mx[1],q.wL,q.wR);mx[2]=Math.max(mx[2],q.aL,q.aR);const ft=['L','R'].map(s=>[...c.rig.get('toe'+s)]);if(prev)for(let k=0;k<2;k++)if(ft[k][1]<.045&&prev[k][1]<.045)sl=Math.max(sl,Math.hypot(ft[k][0]-prev[k][0],ft[k][2]-prev[k][2])*60);prev=ft;if(i>=N-Math.round(cy.T*60)&&(i-(N-Math.round(cy.T*60)))%Math.max(1,Math.round(cy.T*60/6))===0&&sh.length<6){g.sunC=[0,1,O.p[2]];const z=O.p[2];sh.push(view(420,560,[3.0,1.15,z+.4],[0,.88,z],36));if(sh.length===2)sh.push(view(420,560,[.6,1.5,z-3.1],[0,.95,z],36));if(sh.length===5)sh.push(view(420,560,[-1.2,1.4,z+3],[0,.92,z],36));}}return ['滑動m/s '+sl.toFixed(2)+' 腿超伸 '+mx[0].toFixed(3)+' 腕 '+mx[1].toFixed(0)+' 臂超伸cm '+mx[2].toFixed(1)]}""",[v,C]); print(v,r); L+= [im(x) for x in await b.ev("sh")][:8]
            while len(L)%8: L.append(L[-1])
        row(L,f'r/g_{who}.jpg',8)
asyncio.run(main())
