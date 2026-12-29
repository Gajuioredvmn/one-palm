import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=3&pr=1',w=300,h=400) as b:
        L=[]
        await b.ev("()=>{ E.auto=()=>{}; const p=E.pw.boy; for(const k in E.pw) E.pw[k].show(k==='boy'); p.put([ST_.cx(-37),0,-37],180); G.vo={k:0}; document.querySelector('#load').className=''; H_.black(0,0); G.fade=0; G.fadeT=0; document.querySelector('#ui').style.display='none'; }")
        for spec in sys.argv[2:]:
            n,t,a,d=(spec.split(':')+['1.6'])[:4]
            await b.ev("""([n,t,a,d])=>{ const p=E.pw.boy; p.put([ST_.cx(-37),0,-37],180); p.lb=p.lbT=1; p.x={fL:'rel',fR:'open'}; if(n==='idle'){ p.idle='h_guard'; p.rest(1);} else { p.rest(1); p.play(n,{t:+t,k:0,rate:0.0001,yaw:180}); } G.view=()=>{ const q=p.pelvis(), y=(p.yaw+ +a)*Math.PI/180; return {p:[q[0]+Math.sin(y)*d,q[1]+.35,q[2]+Math.cos(y)*d],t:[q[0],q[1]+.22,q[2]],f:42,foc:q,kl:.9}; }; E.nor=1; for(let i=0;i<30;i++) tick(1/60); E.nor=0; tick(1/60); }""",[n,t,a,float(d)]); await b.p.wait_for_timeout(80); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg'))).convert('RGB'))
        row(L,sys.argv[1],6); print(b.err[-2:])
asyncio.run(main())
