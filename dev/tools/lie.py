import sys; from shot import *; from play import AUTOJS
async def main():
    S=[]
    async with B('game.html?test=1&st=7&nat=1&pr=1.5',w=460,h=420) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; document.querySelector('#ui').style.display='none'; }")
        await b.ev("()=>{ const p=E.pw.boy; for(const q of E.L) q.show(q===p); KIT_.prone(p,[ST_.cx(74)-1,0,74],0); const a=()=>{ const h=p.bone('head'),y=(p.bodyYaw()+%s)*Math.PI/180; return {p:[h[0]+Math.sin(y)*.9,h[1]+.35,h[2]+Math.cos(y)*.9],t:[h[0],h[1],h[2]],f:46,raw:1}; }; G.view=a; G.vo=null; G.camS=0; }"%(sys.argv[2] if len(sys.argv)>2 else '60'))
        for dt in (.05,.5,1,2,3):
            await b.ev("(n)=>{ E.nor=1; for(let i=0;i<n*60;i++) tick(1/60); E.nor=0; tick(1/480); }",dt); S.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
    row(S,sys.argv[1],5); print(b.err[:2])
asyncio.run(main())
