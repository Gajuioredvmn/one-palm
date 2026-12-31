"""半身像去背：python3 bust.py out 誰[:coat] [角度] [表情] [片段:時間]"""
import sys; from shot import *; import numpy as np
from play import AUTOJS
async def main():
    outp,who=sys.argv[1],sys.argv[2]; coat=':coat' in who; who=who.split(':')[0]; ang=float(sys.argv[3]) if len(sys.argv)>3 else 24; ex=sys.argv[4] if len(sys.argv)>4 else 'calm'; cl=(sys.argv[5] if len(sys.argv)>5 else 'b_idle:.6').split(':')
    async with B(f'game.html?test=1&st=5&pr=1.6',w=460,h=520) as b:
        await b.ev(AUTOJS); r=await b.ev("""async([who,coat,ang,ex,cn,ct])=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; G.dim=1; document.querySelector('#ui').style.display='none'; document.querySelector('#lb').style.display='none'; document.querySelector('#black').style.display='none'; if(!E.pw[who]) await QQ.mkFoe(who,who); const p=E.pw[who]; p.take(null); p.look=null; if(who==='boy'){ S_().eq.body=coat?'coat':'rag'; ST_.dress(); } p.show(true); p.put([ST_.cx(-30),0,-30],-18); p.play(cn,{t:0,k:0,rate:.0001,yaw:-18}); p.m.t=+ct; p.C.face.set(ex,1,9);
          const g0=G.view; G.view=()=>{ const h=p.bone('head'), y=(-18+ang)*Math.PI/180; return {p:[h[0]+Math.sin(y)*2.3,h[1]-.02,h[2]+Math.cos(y)*2.3],t:[h[0],h[1]-.115,h[2]],f:19,foc:h,dof:0,see:null,kl:2.1,ks:.5}; }; G.vo={k:0}; G.camS=null; E.nor=0; for(let i=0;i<60;i++){ E.nor=i<58?1:0; if(p.m) p.m.t=+ct; tick(1/60); }
          window.gp=p; await new Promise(r=>setTimeout(r,2500)); return Object.keys(E.gfx.P).join(' ')+' | '+E.sc.children.length+' fog '+!!E.sc.fog; }""",[who,coat,ang,ex,cl[0],float(cl[1])]); print(r)
        ims=[]
        for bg in ((0,1),(1,1),(0,0),(1,0)):
            await b.ev("""([bg,vis])=>{ const p=window.gp, P=E.gfx.P; window.vs_||=E.sc.children.map(c=>c.visible); E.sc.children.forEach(c=>c.visible=c===p.C.group&&!!vis); E.sc.background=new THREE.Color(bg?.32:0,bg?.32:0,bg?.32:0); for(const k of ['bloom','fade','vig','grain','ca','haze']) if(P[k]&&typeof P[k].value==='number') P[k].value=0; E.gfx.dof.value.y=0; E.gfx.render(E.sc,E.cam); E.gfx.render(E.sc,E.cam); }""",list(bg))
            ims.append(np.asarray(Image.open(io.BytesIO(await b.p.screenshot(type='png'))).convert('RGB')).astype(float))
        K,Wt,B0,B1=ims; Image.fromarray(np.hstack(ims).astype('u1')).save(outp+'_2.png'); a=np.clip(1-(Wt-K).mean(2)/np.maximum((B1-B0).mean(2),1),0,1); a=np.clip((a-.05)/.90,0,1); C=np.where(a[...,None]>.02,(K-(1-a[...,None])*B0)/np.maximum(a[...,None],.02),0); Image.fromarray(np.dstack([np.clip(C,0,255),a*255]).astype('u1'),'RGBA').save(outp+'.png'); print('好')
asyncio.run(main())
