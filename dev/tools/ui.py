import asyncio,sys; from shot import *
async def go():
    w,h=map(int,(sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'))
    async with B(f'index.html?test=1&pr=1.6',w,h) as b:
        async def snap(n): await b.p.wait_for_timeout(700); await b.p.screenshot(path=f'r/ui_{n}.jpg',type='jpeg',quality=92)
        run="([t,m])=>{let n=0;while(n++<9000){if(m==='charge'?(G.hold>=t||G.mode!=='charge'):m==='after'?G.mode==='after':(G.mode==='strike'&&G.T>=t))break;api.step(1/60);api.camera(1/60);}api.render();document.getElementById('arc').style.strokeDashoffset;return G.mode+G.T}"
        await b.ev("()=>{document.body.classList.add('ok');tick(.016)}"); await snap('idle')
        await b.ev("()=>{G.press=true;api.begin(0)}"); await b.ev(run,[1.2,'charge']); await b.ev("()=>tick(.001)"); await snap('c2'); await b.ev(run,[2.4,'charge']); await b.ev("()=>tick(.001)"); await snap('c3')
        await b.ev("()=>{G.press=false;api.release()}"); print(await b.ev(run,[0,'after'])); await b.ev("()=>{for(let i=0;i<90;i++)tick0(1/30);api.render()}"); await snap('after')
asyncio.run(go())
