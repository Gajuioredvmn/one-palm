import sys; from shot import *
async def main():
    who=sys.argv[1]; F=sys.argv[3:]
    async with B('game.html?test=1&st=%s&pr=1'%('7' if who in('f3','lai','boy') else '0' if who=='kid' else '4'),w=260,h=340) as b:
        L=[]
        await b.ev("()=>{ E.auto=()=>{}; }")
        for f in F:
            await b.ev("""([w,f])=>{ const p=E.pw[w]; for(const k in E.pw) E.pw[k].show(k===w); p.put([ST_.cx(100),0,100],180); p.idle='b_idle'; p.rest(1); p.look=null; const [fn,hu]=f.split(':'); p.C.face.set(fn,1,30); if(hu) p.C.hurt.value=hu.split(',').map(Number); G.view=()=>{ const h=p.bone('head'); return {p:[h[0]+.18,h[1]+.10,h[2]-.95],t:[h[0],h[1]+.04,h[2]],f:28,foc:h,kl:.9}; }; G.vo={k:0}; document.querySelector('#load').className=''; document.body.dataset.m='cine'; p.show(true); H_.black(0,0); G.fade=0; G.fadeT=0; E.nor=1; for(let i=0;i<20;i++) tick(1/30); E.nor=0; tick(1/60); }""",[who,f]); await b.p.wait_for_timeout(80); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg'))).convert('RGB'))
        row(L,sys.argv[2],7)
asyncio.run(main())
