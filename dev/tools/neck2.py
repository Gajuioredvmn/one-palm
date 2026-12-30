import sys; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B('game.html?test=1&st=1&pr=1',w=1100,h=1100) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{G.joy=[0,0];}; E.nor=1; let k=0; for(let i=0;i<30000&&k<60;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } document.querySelector('#ui').style.display='none'; }")
        for a in [0,35]:
            await b.ev("(a)=>{ const p=E.pw.boy,h=p.bone('head'),c=p.pelvis(),y=(p.yaw+a)*Math.PI/180; G.view=()=>({p:[h[0]+Math.sin(y)*.45,h[1]+.0,h[2]+Math.cos(y)*.45],t:[h[0],h[1]-.17,h[2]],f:34,d:.45,dof:0}); G.cutT=0; G.camS=null; E.upd=null; E.nor=0; for(let i=0;i<3;i++) tick(1/60); }",a)
            L.append(Image.open(io.BytesIO(await b.p.screenshot(type='png'))).convert('RGB'))
    row(L,'r/nk2.jpg',5)
asyncio.run(main())
