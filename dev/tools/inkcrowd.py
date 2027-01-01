"""把真的山賊擺好姿勢，用水墨畫出來，剪成人群圖（6×2）：python3 inkcrowd.py [只拍]"""
import sys,os; from shot import *; from play import AUTOJS; import numpy as np; from scipy import ndimage as nd
LIST=[('t1','f_guard',.5,18),('t2','f_threat',1.3,-14),('t3','f_guard2',.6,30),('g1','l_brag',1.6,-10),('t2','f_hip',1.2,-24),('t1','f_diag',.8,16),('t3','f_chop',.95,-20),('g1','l_guard',.5,24),('t2','f_guard3',.7,10),('t3','f_stag',.9,-16),('t1','f_threat',1.9,26),('g1','l_smash',1.05,-22)]
ENTER="""async()=>{ const I=KIT_.IS; await I.load(); E.nor=1; E.auto=()=>{}; E.autoRoam=()=>{ G.joy=[0,0]; }; for(const t of E.tasks) t.done=true; E.upd=null; for(const k in E.pw) E.pw[k].show(false); document.querySelector('#ui').style.display='none'; window.F_={}; for(const k of ['t1','t2','t3','g1']){ const f=await KIT_.mkFoe(k,k); F_[k]=f.pw; f.pw.show(false); f.pw.take(k==='g1'?'pole':'dao',k==='g1'?{mode:'two'}:f.d.wo); } G.inkH=1; const v=E.gfx.P.ink.value; v.x=1; v.w=2; I.enter(); window.I_=I; }"""
async def boot(b):
    await b.ev(AUTOJS); await b.ev("()=>{ S_().fl.cutB=1; }"); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); E.next=1; if(i%8===0) await new Promise(r=>setTimeout(r,0)); } }"); await b.ev(ENTER)
async def main():
    async with B("game.html?test=1&st=1&nat=1&pr=1",w=400,h=560) as b:
        await boot(b); await b.ev("()=>{ const L=I_.set(); L.sun.value.w=-1; L.g.children.forEach((c,i)=>{ if(i) c.visible=false; }); }"); S=[]
        for (k,n,t,a) in LIST:
            await b.ev("""([k,n,t,a])=>{ const p=F_[k]; for(const q in F_) F_[q].show(q===k); const O=I_.O; E.nor=1; p.put([...O],a); p.look=null; p.play(n,{yaw:a,t:Math.max(0,t-.3),k:.001}); for(let i=0;i<18;i++) tick(1/60); if(p.m){ p.m.rate=0; p.m.t=t; } p.C.face.set('yell',1,9); G.view=()=>{ const q=p.pelvis(); return {p:[q[0],1.1,q[2]+6.0],t:[q[0],1.13,q[2]],f:24.6}; }; G.vo={k:0}; G.camS=null; I_.set().g.children.forEach((c,i)=>{ if(i) c.visible=false; }); tick(1/240); E.nor=0; tick(1/480); E.nor=1; }""",[k,n,t,a]); S.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
        print(b.err[:4]); row([x.resize((200,280)) for x in S],'r/ck.jpg',6)
    if len(sys.argv)>1: return
    T=(340,476); out=Image.new('RGBA',(T[0]*6,T[1]*2)); 
    for i,x in enumerate(S):
        g=np.asarray(x,np.float32)/255; pap=np.median(g[:30].reshape(-1,3),0); k=np.clip(g/np.maximum(pap,1e-3),0,1); lum=k@np.array([.3,.55,.15]); ink=lum<.88; m=nd.binary_closing(ink,iterations=2); m=nd.binary_fill_holes(m); lb,n=nd.label(m); sz=nd.sum(m,lb,range(1,n+1)); m=np.isin(lb,1+np.where(np.array(sz)>260)[0]); a=nd.gaussian_filter(m.astype(np.float32),.8); k=np.clip(k*1.06-.03,0,1); im=Image.fromarray((np.dstack([k,np.clip(a*1.15,0,1)])*255).astype('u1'),'RGBA').resize(T,Image.LANCZOS); out.paste(im,((i%6)*T[0],(i//6)*T[1]))
    out=out.resize((2040,952)); out.save('web/assets/ink/crowd.webp',quality=80,method=6,alpha_quality=80); print(out.size,os.path.getsize('web/assets/ink/crowd.webp')//1024,'KB')
if __name__=='__main__': asyncio.run(main())
