import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=%s&pr=1'%('9' if sys.argv[2]=='he' else '2'),w=360,h=480) as b:
        L=[]
        await b.ev("()=>{ E.auto=()=>{}; }")
        WHO=sys.argv[2]
        for idle in sys.argv[3:]:
            await b.ev("""(f)=>{ const WH='WHO'; const p=E.pw[WH]; for(const k in E.pw) E.pw[k].show(k===WH); p.put([ST_.cx(100),0,100],180); {const [i,fc]=f.split(':'); p.idle=i; p.tied=i==='b_idle'; if(p.tied&&!window.TI){ window.TI=QQ.prop('tie'); E.sc.add(TI); } if(p.tied){ QQ.place(TI,[ST_.cx(100),QQ.groundH(ST_.cx(100),100),100],[0,1,0,0]); } window.fc=fc||'worry'; } p.rest(1); p.look=null; p.C.face.set(window.fc,1,30); G.view=()=>{ const h=p.pelvis(); const q=p.bone('head'); return window.CLO!==0?{p:[q[0]+.22,q[1]+.08,q[2]-.85],t:[q[0],q[1]+.03,q[2]],f:30,foc:q,kl:.9}:{p:[h[0]+.7,h[1]+.45,h[2]-1.7],t:[h[0],h[1]+.30,h[2]],f:40,foc:h,kl:.9}; }; G.vo={k:0}; document.querySelector('#load').className=''; H_.black(0,0); G.fade=0; G.fadeT=0; E.nor=1; for(let i=0;i<50;i++) tick(1/30); E.nor=0; tick(1/60); }""".replace("WHO",WHO),idle); await b.p.wait_for_timeout(80); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg'))).convert('RGB'))
        row(L,sys.argv[1],5)
asyncio.run(main())
