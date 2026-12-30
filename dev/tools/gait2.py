"""走跑放大：python3 gait2.py st who out 速度(0~1搖桿) 角度 格數 每格秒 [距離] [起點x,z] [cy]"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    st,who,outp,jv,ang,N,dt=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]),float(sys.argv[7]); dist=float(sys.argv[8]) if len(sys.argv)>8 else 3.1; at=[float(v) for v in sys.argv[9].split(',')] if len(sys.argv)>9 else None; cy=float(sys.argv[10]) if len(sys.argv)>10 else 0; L=[]; W=int(os.environ.get('W','300')); H=int(os.environ.get('H','480'))
    async with B(f'game.html?test=1&st={st}&pr=1',w=W,h=H) as b:
        await b.ev(AUTOJS); await b.ev('(a)=>{window.ty_=a[0];window.py_=a[1]}',[float(os.environ.get('TY','.92')),float(os.environ.get('PY','1.05'))]); r=await b.ev("""async([at,cy,jv])=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; const p=E.pw.boy; if(at){ p.put([ST_.cx(at[1])+at[0],0,at[1]],cy); G.cy=cy; } for(let i=0;i<150;i++){ G.joy=[0,jv]; G.cy=cy; tick(1/60); } document.querySelector('#ui').style.display='none'; return document.body.dataset.m; }""",[at,cy,jv])
        for i in range(N):
            v=await b.ev("""([who,jv,ang,dt,dist,cy])=>{ const p=E.pw[who]; E.nor=1; const n=Math.max(1,Math.round(dt*120)); for(let i=0;i<n;i++){ G.joy=[0,jv]; G.cy=cy; if(i===n-1){ E.nor=0; const g0=G.view,v0=G.vo,c0=G.camS; G.view=()=>{ const q=p.pelvis(),y=(p.bodyYaw()+ang)*Math.PI/180,g=QQ.groundH(q[0],q[2]); return {p:[q[0]+Math.sin(y)*dist,g+(window.py_||1.05),q[2]+Math.cos(y)*dist],t:[q[0],g+(window.ty_||.92),q[2]],f:38,foc:q,dof:.02,see:null}; }; G.vo={k:0}; G.camS=null; tick(1/120); G.view=g0; G.vo=v0; G.camS=c0; } else tick(1/120); } return p.v.toFixed(2)+' '+(p.ph%1).toFixed(2); }""",[who,jv,ang,dt,dist,cy])
            im_=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=92))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im_).text((5,5),v,fill=(255,255,0)); L.append(im_)
        row(L,outp,int(os.environ.get('COL','8'))); print(r,b.err[-1:])
asyncio.run(main())
