"""真的走過去碰到巡山的人：python3 encfilm.py out 誰[,誰] [格距] [張數]"""
import sys,os; from shot import *; from play import AUTOJS
async def main():
    out,k=sys.argv[1],sys.argv[2]; gap=float(sys.argv[3]) if len(sys.argv)>3 else .2; N=int(sys.argv[4]) if len(sys.argv)>4 else 44; S=[]
    async with B("game.html?test=1&st=7&nat=1&pr=1",w=250,h=450) as b:
        await b.ev(AUTOJS); print(await b.ev("""async(ks)=>{ E.nor=1; const r0=E.autoRoam; E.autoRoam=()=>{ G.joy=[0,0]; }; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } const e=E.enc,z=e.Z.find(q=>q.k==='mid')||e.Z[0]; window.Z_=z; for(const q of e.Z) e.drop(q); for(const q of e.Z) if(q!==z) q.cd=1e9; z.d={...z.d,first:[ks.split(',')],pool:[ks.split(',')]}; z.n=0; z.cd=0; S_().enc={}; S_().met={}; const b=E.pw.boy; b.put([ST_.cx(z.d.z-13)+z.d.x,0,z.d.z-13],0); G.cy=0; for(let i=0;i<900&&!(z.U&&z.st==='idle');i++){ tick(1/60); await new Promise(r=>setTimeout(r,2)); } E.autoRoam=p=>{ const c=z.U?.[0]?.pw.pelvis(); if(!c||z.st!=='idle'){ G.joy=[0,0]; return; } const q=p.pelvis(),dx=c[0]-q[0],dz=c[2]-q[2],l=Math.hypot(dx,dz)||1,a=Math.atan2(dx,dz)-(G.cy||0)*Math.PI/180; G.joy=[Math.sin(a)*.5,Math.cos(a)*.5]; }; for(let i=0;i<1200;i++){ tick(1/60); const c=z.U?.[0]?.pw.pelvis(),q=b.pelvis(); if(c&&Math.hypot(c[0]-q[0],c[2]-q[2])<8.5) break; if(i%9===0) await new Promise(r=>setTimeout(r,0)); } return z.st+' '+(z.U||[]).length+' '+E.enc.Z.map(q=>q.k+q.st); }""",k))
        for i in range(N):
            e=await b.ev("""async(g)=>{ for(let i=0;i<Math.round(g*60);i++){ tick(1/60); if(i%9===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return 'ERR '+String(E.err.stack).slice(0,600); } E.nor=0; tick(1/480); E.nor=1; const p=Z_.U?.[0]?.pw,m=p?.m; return Z_.st+' '+(m?m.n+' '+m.t.toFixed(2):'走 '+p?.v.toFixed(1)); }""",gap)
            if e.startswith('ERR'): print(e); break
            im=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im).text((4,im.height-14),e.replace('走','walk'),fill=(255,255,0)); S.append(im)
        row(S,out,15); print(len(S),b.err[:3])
asyncio.run(main())
