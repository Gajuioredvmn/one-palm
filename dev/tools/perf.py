"""畫一格要多久（軟體畫，只拿來比前後）、畫多少三角形"""
import sys,os,shot; from shot import *
if os.environ.get('OLD'): _s=shot.serve; shot.serve=lambda port,d=None:_s(port,'/home/claude/one-palm')
from play import AUTOJS
async def main():
    async with B(f"{'index' if os.environ.get('OLD') else 'game'}.html?test=1&st=6&pr=1",w=390,h=780) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; }")
        for z0,z1 in ((-14,-30),(-40,-54),(24,33),(62,71),(100,111)):
            r=await b.ev("""([a,b])=>{ E.nor=1; const p=[ST_.cx(a),0,a],q=[ST_.cx(b),0,b]; p[1]=QQ.groundH(p[0],p[2])+2; q[1]=QQ.groundH(q[0],q[2])+1; const by=E.pw.boy; by.put([ST_.cx((a+b)/2),0,(a+b)/2],0); G.view=()=>({p,t:q,f:55,dof:0,see:null}); G.vo={k:0}; for(let i=0;i<4;i++) tick(1/60); const R=E.gfx.r,gl=R.getContext(),px=new Uint8Array(4); R.info.autoReset=false; let t=[]; for(let i=0;i<7;i++){ R.info.reset(); const t0=performance.now(); E.nor=0; tick(1/60); E.nor=1; gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px); t.push(performance.now()-t0); } t.sort((x,y)=>x-y); return [Math.round(t[3]),R.info.render.triangles,R.info.render.calls]; }""",[z0,z1]); print(z0,z1,r)
asyncio.run(main())
