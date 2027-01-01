"""敵人的動作：python3 foemv.py out 角度 格數 誰:動作[:t0:t1] …（D 距離、LOOK=1 頭看鏡頭）"""
import sys,os; from shot import *; from play import AUTOJS
CONTJS='''async([k,n,a,D,TY])=>{ const f=await KIT_.mkFoe(k,k),p=f.pw,d=f.d,Z=-46,X=ST_.cx(Z)-1; E.nor=1; for(const q of E.L) q.show(q===p); p.ghost=true; if(window.LK_!==k){ window.LK_=k; if(d.w) p.take(d.w==='pole'?'pole':'dao',d.w==='pole'?{mode:'two'}:d.wo); else p.take(null); p.x=d.hx?{fL:d.hx,fR:d.hx}:{fL:'rel',fR:'rel'}; p.C.face.set('glare',1,99); } p.look=null; p.put([X,0,Z],0); p.idle='e_'+k; p.rest(1); p.m.t=0; for(let i=0;i<40;i++) tick(1/60); p.play(n,{yaw:0,t:0,k:.15,O:{p:[X,0,Z],yaw:0}}); const g=QQ.surfH?QQ.surfH(X,Z):0,y=a*Math.PI/180; G.view=()=>({p:[X+Math.sin(y)*D,g+TY+.2,Z+Math.cos(y)*D],t:[X,g+TY,Z],f:44}); G.vo={k:0}; G.camS=null; window.CP_=p; }'''
async def main():
    out,ang,N=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); D=float(os.environ.get('D','3.0')); TY=float(os.environ.get('TY','.95'))
    async with B("game.html?test=1&st=1&nat=1&pr=1.3",w=int(os.environ.get('W','200')),h=int(os.environ.get('HH','270'))) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ S_().fl.cutB=1; }"); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); E.next=1; if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; E.autoRoam=p=>{ G.joy=[0,0]; }; for(const t of E.tasks) t.done=true; E.upd=null; for(const k in E.pw) E.pw[k].show(false); document.querySelector('#ui').style.display='none'; }"); S=[]
        for m in sys.argv[4:]:
            k,n,*tt=m.split(':'); dur=await b.ev("n=>QQ.CLD(n)",n); t0=float(tt[0]) if tt else 0; t1=float(tt[1]) if len(tt)>1 else dur
            if os.environ.get('CONT'):
                await b.ev(CONTJS,[k,n,ang,D,TY]); T=0
                for i in range(N):
                    t=t0+(min(t1,dur-.02)-t0)*i/(N-1); await b.ev('(t)=>{ E.nor=1; const p=CP_; let g=0; while(p.m&&p.m.t<t&&g++<900) tick(1/60); E.nor=0; tick(1/480); E.nor=1; }',t); im_=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im_).text((4,4),f'{k} {n} {t:.2f}',fill=(255,255,0)); S.append(im_)
                continue
            for i in range(N):
                t=t0+(min(t1,dur-.02)-t0)*i/(N-1)
                await b.ev("""async([k,n,t,a,D,TY,lk])=>{ const f=await KIT_.mkFoe(k,k),p=f.pw,d=f.d,Z=-46,X=ST_.cx(Z)-1; E.nor=1; for(const q of E.L) q.show(q===p); p.ghost=true; if(window.LK_!==k){ window.LK_=k; if(d.w) p.take(d.w==='pole'?'pole':'dao',d.w==='pole'?{mode:'two'}:d.wo); else p.take(null); p.x=d.hx?{fL:d.hx,fR:d.hx}:{fL:'rel',fR:'rel'}; p.C.face.set('glare',1,99); } p.look=null; p.put([X,0,Z],0); p.play(n,{yaw:0,t:Math.max(0,t-.35),k:.001,rate:1,O:{p:[X,0,Z],yaw:0}}); for(let i=0;i<Math.max(1,Math.round(Math.min(t,.35)*60));i++) tick(1/60); if(p.m){ p.m.rate=0; p.m.t=t; } if(lk) p.look=[X+Math.sin(a*Math.PI/180)*9,1.4,Z+Math.cos(a*Math.PI/180)*9]; for(let i=0;i<(lk?30:1);i++) tick(1/120); const g=QQ.surfH?QQ.surfH(X,Z):0, y=a*Math.PI/180; G.view=()=>({p:[X+Math.sin(y)*D,g+TY+.2,Z+Math.cos(y)*D],t:[X,g+TY,Z],f:44}); G.vo={k:0}; G.camS=null; tick(1/480); E.nor=0; tick(1/480); E.nor=1; }""",[k,n,t,ang,D,TY,int(os.environ.get('LOOK','0'))]); im_=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im_).text((4,4),f'{k} {n} {t:.2f}',fill=(255,255,0)); S.append(im_)
        row(S,out,N); print(b.err[:3])
if __name__=="__main__": asyncio.run(main())
