import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=7&pr=1',w=260,h=300) as b:
        L=[]
        await b.ev("async()=>{ E.auto=()=>{}; E.nor=1; const m=await QQ.mkFoe('g1','g1'); const p=E.pw.g1; for(const k in E.pw) E.pw[k].show(k==='g1'); if(!p.w) p.take('pole',{mode:'two'}); document.querySelector('#ui').style.display='none'; p.put([ST_.cx(108.5),0,108.5],180); G.vo={k:0}; document.querySelector('#load').className=''; H_.black(0,0); G.fade=0; G.fadeT=0; G.view=()=>{ const q=p.pelvis(),g=QQ.groundH(q[0],q[2]); return {p:[q[0]+3.1,g+1.3,q[2]-1.2],t:[q[0],g+.7,q[2]],f:46,foc:q,kl:.9}; }; for(let i=0;i<20;i++) tick(1/60); }")
        for n,t0,te,up in (('r_chin',.95,2.2,'r_up1'),('r_spin',.4,2.4,'r_up2')):
            await b.ev("([n,t])=>{ E.pw.g1.play(n,{t:t,k:.06}); }",[n,t0])
            for i in range(6): await b.ev("(d)=>{ E.nor=1; const k=Math.round(d*60); for(let i=0;i<k-1;i++) tick(1/60); E.nor=0; tick(1/60); }",(te-t0+.3)/6); await b.p.wait_for_timeout(50); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg'))).convert('RGB'))
            await b.ev("([n,t,e])=>{ E.pw.g1.play(n,{t:t,to:e,k:.34,rate:1.75,end:p=>p.rest(0,{k:.4})}); }",[up,.45 if up=='r_up1' else 1.2,2.85])
            for i in range(6): await b.ev("(d)=>{ E.nor=1; const k=Math.round(d*60); for(let i=0;i<k-1;i++) tick(1/60); E.nor=0; tick(1/60); }",.32); await b.p.wait_for_timeout(50); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg'))).convert('RGB'))
        row(L,sys.argv[1],12); print(b.err[-2:])
asyncio.run(main())
