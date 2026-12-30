"""每個人跑步四面看：python3 crowd.py st out 速度 "t1 t2 ..." [武器]"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    st,outp,jv,ws=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4].split(); L=[]; W=int(os.environ.get('W','300')); H=int(os.environ.get('H','440')); angs=[0,60,120,180,240,300]
    async with B(f'game.html?test=1&st={st}&pr=1',w=W,h=H) as b:
        await b.ev(AUTOJS); print(await b.ev("""async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; G.dim=1; document.querySelector('#ui').style.display='none'; return Object.keys(E.pw).join(' '); }"""))
        for wh in ws:
            who,tk=(wh.split(':')+[''])[:2]
            await b.ev("""async([who,tk,jv])=>{ if(!E.pw[who]) await QQ.mkFoe(who,who); const p=E.pw[who]; for(const q of E.L) if(q!==p) q.show(false); p.show(true); if(tk) p.take(tk); p.look=null; p.put([ST_.cx(-30),0,-30],0); p.go(jv,.2); p.v=jv; }""",[who,tk,jv])
            for i,a in enumerate(angs):
                v=await b.ev("""([who,jv,ang,dt,dist])=>{ const p=E.pw[who]; const n=Math.round(dt*90); for(let i=0;i<n;i++){ let z=p.p[2]+jv/90; if(z>-22) z=-30; const x=ST_.cx(-30); if(z===-30){ const dz=-30-p.p[2]; p.C.cloth.shift(0,0,dz); } p.yaw=0; p.vT=jv; p.p=[x,QQ.groundH(x,z),z]; E.nor=i===n-1?0:1; const g0=G.view,v0=G.vo,c0=G.camS; G.view=()=>{ const q=p.pelvis(),y=ang*Math.PI/180,g=QQ.groundH(q[0],q[2]); return {p:[q[0]+Math.sin(y)*dist,g+1.2,q[2]+Math.cos(y)*dist],t:[q[0],g+.95,q[2]],f:38,foc:q,dof:.02,see:null}; }; G.vo={k:0}; G.camS=null; tick(1/90); G.view=g0; G.vo=v0; G.camS=c0; } return who+' '+(p.ph%1).toFixed(2); }""",[who,jv,a,.6 if i==0 else .37,2.75])
                im_=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im_).text((5,5),v,fill=(255,255,0)); L.append(im_)
        row(L,outp,int(os.environ.get('COL','6'))); print(b.err[-1:])
asyncio.run(main())
