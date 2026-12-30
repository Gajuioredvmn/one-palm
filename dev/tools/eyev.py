import sys; from shot import *
from play import AUTOJS
async def main():
    k=sys.argv[1]; L=[]
    async with B('game.html?test=1&st=1&pr=1',w=520,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; G.dim=1; document.body.dataset.m='cine'; document.querySelector('#ui').style.display='none'; }")
        await b.ev("""(who)=>{ for(const p of E.L){p.on=false;p.C.group.visible=false;} const p=window.PP=E.pw[who]; p.show(true); p.look=null; const X=ST_.cx(-24); p.put([X,0,-24],0); G.black=0;G.fade=G.fadeT=0; for(let i=0;i<4;i++) tick(1/60); }""",k)
        for js in ["","f.v.lid=1;","for(const q in f.v) f.v[q]=0;","const u=PP.C.skin.userData?PP.C.skin.userData.mat.uniforms:PP.C.skin.material.uniforms; window.oN=u.uNm.value; const t=u.uB.value.clone(); const c=document.createElement('canvas'); c.width=c.height=4; const x=c.getContext('2d'); x.fillStyle='rgb(128,128,255)'; x.fillRect(0,0,4,4); const n=u.uNm.value.clone(); n.image=c; n.needsUpdate=true; u.uNm.value=n;"]:
            await b.ev("""(js)=>{ G.view=()=>{const h=PP.head(),q=PP.r.Q[PP.r.ix.head],F=[2*(q[0]*q[2]+q[3]*q[1]),0,1-2*(q[0]*q[0]+q[1]*q[1])],y=Math.atan2(F[0],F[2])+.3; return {p:[h[0]+Math.sin(y)*.5,h[1]-.022,h[2]+Math.cos(y)*.5],t:[h[0],h[1]-.022,h[2]],f:7.5,dof:0,see:null}}; G.vo={k:0}; const f=PP.C.face; f.noBlink=1; for(const q in f.v) f.v[q]=0; new Function('f','PP',js)(f,PP); f.to='x'; E.nor=0; tick(1e-5); }""",js); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB').resize((1040,600)))
        row(L,f'r/eyev.jpg',2); print(b.err[-2:])
asyncio.run(main())
