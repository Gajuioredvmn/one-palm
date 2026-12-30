import sys; from shot import *
async def main():
    L=[]
    async with B('game.html?test=1&st=6&pr=1',w=170,h=260) as b:
        await b.ev("()=>{ E.auto=()=>{}; document.querySelector('#ui').style.display='none'; }")
        for a in sys.argv[2:]:
            who,run,v=a.split(':')
            for i in range(10):
                await b.ev("([w,run,v,i])=>{ const p=E.pw[w]; for(const k in E.pw) E.pw[k].show(k===w); const Z=36; if(i===0){ p.put([ST_.cx(Z),0,Z],90); p.set={...p.set,run,walk:run.startsWith('w_')?run:p.set.walk}; if(p.w&&p.w.k==='pole') p.w.mode='shoulder'; } G.vo={k:0}; document.querySelector('#load').className=''; H_.black(0,0); G.fade=0; G.fadeT=0; p.go(v,0); p.v=v; p.ph=i/10; G.view=()=>{ const q=p.pelvis(),g=QQ.groundH(q[0],q[2]); return {p:[q[0]+.6,g+1.05,q[2]-3.2],t:[q[0],g+.88,q[2]],f:42,foc:q,kl:.9}; }; E.nor=1; for(let k=0;k<4;k++){ p.ph=i/10; tick(1/60);} E.nor=0; p.ph=i/10; tick(1/240); }",[who,run,float(v),i]); await b.p.wait_for_timeout(40); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg'))).convert('RGB'))
    row(L,sys.argv[1],10)
asyncio.run(main())
