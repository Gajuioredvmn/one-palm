"""老人的招：python3 oldmv.py out 角度 格數 名稱[:t0:t1]… ［H 鏡頭距離 D］"""
import sys,os
from shot import *
from play import AUTOJS
async def main():
    out,ang,N=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); D=float(os.environ.get('D','3.2')); CZ=float(os.environ.get('CZ','0')); TY=float(os.environ.get('TY','.9'))
    async with B("game.html?test=1&st=1&nat=1&pr=1.3",w=int(os.environ.get('W','200')),h=int(os.environ.get('HH','260'))) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ S_().fl.cutB=1; }"); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); E.next=1; if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; E.autoRoam=p=>{ G.joy=[0,0]; }; for(const t of E.tasks) t.done=true; E.upd=null; for(const k in E.pw) E.pw[k].show(k==='old'); document.querySelector('#ui').style.display='none'; const o=E.pw.old; o.take(null); o.r.hat=1; o.look=null; o.x=null; o.lbT=0; o.lb=0; }"); S=[]
        for m in sys.argv[4:]:
            n,*tt=m.split(':'); dur=await b.ev("n=>QQ.CLD(n)",n); t0=float(tt[0]) if tt else 0; t1=float(tt[1]) if len(tt)>1 else dur
            for i in range(N):
                t=t0+(min(t1,dur-.02)-t0)*i/(N-1)
                await b.ev("""([n,t,a,D,CZ,TY])=>{ const o=E.pw.old, Z=-46, X=ST_.cx(Z)-1; E.nor=1; o.put([X,0,Z],0); o.play(n,{yaw:0,t:Math.max(0,t-.35),k:.001,rate:1}); o.slide=null; const n_=Math.max(1,Math.round(Math.min(t,.35)*60)); for(let i=0;i<n_;i++) tick(1/60); if(o.m) { o.m.rate=0; o.m.t=t; } tick(1/240); const g=QQ.surfH?QQ.surfH(X,Z):0, y=a*Math.PI/180; G.view=()=>({p:[X+Math.sin(y)*D,g+TY+.25,Z+CZ+Math.cos(y)*D],t:[X,g+TY,Z+CZ],f:42}); G.vo={k:0}; G.camS=null; tick(1/480); E.nor=0; tick(1/480); E.nor=1; }""",[n,t,ang,D,CZ,TY]); im_=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im_).text((4,4),f'{n} {t:.2f}',fill=(255,255,0)); S.append(im_)
        row(S,out,N); print(b.err[:3])
asyncio.run(main())
