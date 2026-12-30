"""看某一格：python3 clipsh.py out "誰:片段:時間[:角度]" ..."""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    outp=sys.argv[1]; L=[]; W,H=int(os.environ.get('W','300')),int(os.environ.get('H','400')); D=float(os.environ.get('D','2.1'))
    async with B('game.html?test=1&st=1&pr=1',w=W,h=H) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; for(const s of [3,5,6,7,8,9]) await need(s); E.tasks.length=0; G.dim=1; document.querySelector('#ui').style.display='none'; }")
        for a in sys.argv[2:]:
            who,n,t,*an=a.split(':'); angs=[float(x) for x in an[0].split(',')] if an else [30,-60,180]
            for g in angs:
                await b.ev("""async([who,n,t,g,D])=>{ if(!E.pw[who]) await QQ.mkFoe(who,who); const p=E.pw[who]; for(const k in E.pw) E.pw[k].show(k===who); const F=QQ.FOE[who]; if(F&&F.w&&!p.w) p.take(F.w,{...(F.wo||{}),mode:F.mode}); if(who==='lai'){ if(!p.w) p.take('pole',{mode:'two'}); p.w.mode='two'; } document.body.dataset.m='cine'; p.look=null; if(who==="boy"){ p.lbT=1; p.lb=1; if(n==="h_vic") p.x={fL:"fist",fR:t>2.4?"fist":"open"}; } const O=[ST_.cx(20),0,20]; p.put(O,0); const v=parseFloat(n); if(v>0){ p.go(v,0); p.bl=null; p.v=v; p.ph=t; } else p.play(n,{t:0,k:0,rate:.0001,yaw:0}); if(p.m) p.m.t=Math.max(0,t-.3); for(let i=0;i<20;i++){ if(p.m) p.m.t=Math.max(0,t-.3+.3*(i+1)/20); if(v>0) p.ph=(t-.2+.2*(i+1)/20+1)%1; E.nor=i<19?1:0; const g0=G.view,v0=G.vo,c0=G.camS; const y=(g+0)*Math.PI/180; G.view=()=>{ const q=p.pelvis(),gg=QQ.groundH(q[0],q[2]); return {p:[q[0]+Math.sin(y)*D,q[1]+.45,q[2]+Math.cos(y)*D],t:[q[0],q[1]+.26,q[2]],f:38,foc:q,dof:.02,see:null}; }; G.vo={k:0}; G.camS=null; if(p.m) p.m.rate=0; if(v>0) p.vT=p.v=v; const pp=[...p.p]; tick(1/60); p.p=pp; G.view=g0; G.vo=v0; G.camS=c0; } }""",[who,n,float(t),g,D])
                im_=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im_).text((5,5),f'{who} {n} {t} {g:.0f}',fill=(255,255,0)); L.append(im_)
        row(L,outp,int(os.environ.get('COL','9'))); print(b.err[-1:])
asyncio.run(main())
