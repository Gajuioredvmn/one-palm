"""繞著頭看：python3 head.py 誰 out"""
import sys; from shot import *
async def main():
    who=sys.argv[1]; st='3' if who in('t1','t2') else '8' if who in('f2','t3','g2') else '9' if who in('f3','he') else '7'
    async with B(f'game.html?test=1&st={st}&pr=1',w=380,h=420) as b:
        await b.ev("()=>{ E.auto=()=>{}; document.querySelector('#ui').style.display='none'; }"); L=[]
        for a,up in ((0,.0),(40,.03),(75,.03),(100,.02),(-60,.02),(-105,.03)):
            await b.ev("""([w,a,up])=>{ const p=E.pw[w]; for(const k in E.pw) E.pw[k].show(k===w); p.put([ST_.cx(100),0,100],180); p.idle='b_idle'; p.rest(1); p.look=null; p.C.face.set('calm',1,30); const y=(180+a)*Math.PI/180; G.view=()=>{ const h=p.bone('head'); return {p:[h[0]+Math.sin(y)*.78,h[1]+.10+up,h[2]+Math.cos(y)*.78],t:[h[0],h[1]+.09,h[2]],f:30,foc:h,kl:1.1}; }; G.vo={k:0}; document.querySelector('#load').className=''; H_.black(0,0); G.fade=0; G.fadeT=0; E.nor=1; for(let i=0;i<40;i++) tick(1/30); E.nor=0; tick(1/60); }""",[who,a,up]); await b.p.wait_for_timeout(80); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg'))).convert('RGB'))
        row(L,sys.argv[2],3)
asyncio.run(main())
