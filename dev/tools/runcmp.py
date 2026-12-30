"""一圈跑步 10 格側面：python3 runcmp.py out 誰 "跑法:速度" ..."""
import sys; from shot import *
from play import AUTOJS
async def main():
    out,who=sys.argv[1:3]; L=[]
    async with B('game.html?test=1&st=1&pr=1',w=240,h=330) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; G.dim=1; document.querySelector('#ui').style.display='none'; document.querySelector('#lb')&&(document.querySelector('#lb').style.display='none'); }")
        for a in sys.argv[3:]:
            n,v=a.split(':'); v=float(v)
            await b.ev("async([who,n])=>{ if(!E.pw[who]) await QQ.mkFoe(who,who); const p=E.pw[who]; for(const q of E.L) if(q!==p) q.show(false); p.show(true); document.body.dataset.m='cine'; p.look=null; p.put([ST_.cx(-28),0,-28],0); if(n!=='-') p.set={...p.set,run:n}; p.go(4,.05); p.ph=0; }",[who,n])
            for i in range(10):
                r=await b.ev("""([who,v,i])=>{ const p=E.pw[who]; let done=0,k=0; const tgt=2+i/10; if(i===0) p.ph=0; while(!done&&k++<400){ const x=ST_.cx(-28); let z=p.p[2]+v/120; if(z>-20){ z-=8; p.C.cloth.shift(0,0,-8); } p.v=p.vT=v; p.p=[x,QQ.groundH(x,z),z]; p.yaw=0; done=p.ph+.012>=tgt; E.nor=done?0:1; G.view=()=>{ const g=QQ.groundH(p.p[0],p.p[2]); return {p:[p.p[0]+4.2,g+1.0,p.p[2]],t:[p.p[0],g+.93,p.p[2]],f:30,d:4.2,dof:0,see:null}; }; G.vo={k:0}; G.camS=null; tick(1/120); } return p.ph; }""",[who,v,i])
                im_=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im_).text((4,4),f'{n} {v} {r%1:.2f}',fill=(255,255,0)); L.append(im_)
    row(L,out,10)
asyncio.run(main())
