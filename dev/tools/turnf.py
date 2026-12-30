"""轉彎、停下：python3 turnf.py st who out "角度:秒:力,角度:秒:力..." 每格秒 [世界鏡頭角] [距離] [x,z]"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    st,who,outp,prog,dt=sys.argv[1],sys.argv[2],sys.argv[3],[[float(v) for v in q.split(':')] for q in sys.argv[4].split(',')],float(sys.argv[5]); ang=float(sys.argv[6]) if len(sys.argv)>6 else 60; dist=float(sys.argv[7]) if len(sys.argv)>7 else 3.4; at=[float(v) for v in (sys.argv[8] if len(sys.argv)>8 else '0,-30').split(',')]; L=[]; W=int(os.environ.get('W','300')); H=int(os.environ.get('H','480'))
    async with B(f'game.html?test=1&st={st}&pr=1',w=W,h=H) as b:
        await b.ev(AUTOJS); await b.ev("""async([at,pg])=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; const p=E.pw.boy; p.put([ST_.cx(at[1])+at[0],0,at[1]],0); G.cy=0; window.pg=pg; window.pt=0; for(let i=0;i<60;i++) tick(1/60); document.querySelector('#ui').style.display='none'; }""",[at,prog])
        N=int(sum(q[1] for q in prog)/dt)
        for i in range(N):
            v=await b.ev("""([who,ang,dt,dist])=>{ const p=E.pw[who]; E.nor=1; const n=Math.max(1,Math.round(dt*120)); let a=0; for(let i=0;i<n;i++){ let t=window.pt; let q=pg[pg.length-1]; for(const s of pg){ if(t<s[1]){ q=s; break; } t-=s[1]; } a=q[0]*Math.PI/180; G.cy=0; G.joy=[Math.sin(a)*q[2],Math.cos(a)*q[2]]; window.pt+=1/120; if(i===n-1){ E.nor=0; const g0=G.view,v0=G.vo,c0=G.camS; G.view=()=>{ const q=p.pelvis(),y=ang*Math.PI/180,g=QQ.groundH(q[0],q[2]); return {p:[q[0]+Math.sin(y)*dist,g+1.15,q[2]+Math.cos(y)*dist],t:[q[0],g+.92,q[2]],f:38,foc:q,dof:.02,see:null}; }; G.vo={k:0}; G.camS=null; tick(1/120); G.view=g0; G.vo=v0; G.camS=c0; } else tick(1/120); } return window.pt.toFixed(2)+' '+p.v.toFixed(1)+' '+(p.bodyYaw()|0); }""",[who,ang,dt,dist])
            im_=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im_).text((5,5),v,fill=(255,255,0)); L.append(im_)
        row(L,outp,int(os.environ.get('COL','10'))); print(b.err[-1:])
asyncio.run(main())
