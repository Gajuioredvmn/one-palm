"""在某個條件成立的那一刻停住，從四面看這個人：python3 at.py out st 名字 "js條件(p=這個人)" [距離 高 看的高度]"""
import sys; from shot import *
from play import AUTOJS
async def main():
    out,st,nm,cond=sys.argv[1:5]; PUT=None; D=float(sys.argv[5]) if len(sys.argv)>5 else 2.6; H=float(sys.argv[6]) if len(sys.argv)>6 else 1.3; T=float(sys.argv[7]) if len(sys.argv)>7 else .85; L=[]
    async with B(f'game.html?test=1&st={st}&pr=1',w=460,h=560) as b:
        await b.ev("(s)=>{E.skill=s;}",float(__import__('os').environ.get('SK','.35' if st=='3' else '.7'))); await b.ev(AUTOJS); await b.ev("()=>{ window.unst=()=>{ const P=E.pw.boy.pelvis(); if(document.body.dataset.m!=='roam') return; window.sk_=(window.sk_||0)+1; if(sk_%90===0){ if(window.skp&&Math.hypot(P[0]-skp[0],P[2]-skp[2])<.35) window.dt_=70; skp=[...P]; } if(window.dt_>0){ dt_--; if(dt_===69){ window.da_=Math.random()*6.28; const o=E.autoRoam; window.oR||=o; E.autoRoam=()=>{ G.joy=[Math.sin(da_),Math.cos(da_)]; }; } if(dt_===0) E.autoRoam=oR; } }; }"); await b.ev("()=>{ const r0=E.autoRoam; E.autoRoam=p=>{ const s=S_(); E.goalTo=null; if(s.st===1) E.goalTo='he'; r0(p); }; }"); 
        r=await b.ev("""async([nm,cond])=>{ const f=new Function('p','return ('+cond+')'); E.nor=1; for(let i=0;i<60*400;i++){ unst(); tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack); const p=E.L.find(p=>p.on&&p.name===nm&&p.C.group.visible); if(p&&f(p)){ window.PP=p; const q=p.pelvis(); document.body.dataset.m='cine'; document.querySelector('#ui').style.display='none'; return "ok mode "+JSON.stringify([p.w&&p.w.mode,p.w&&p.w.sm,p.w&&p.w.vt,p.r.two,p.w&&p.w.po,p.wo,p.w.c])+" "+G.t.toFixed(1)+' '+(p.m?.n)+' '+(p.m?.t||0).toFixed(2)+' ('+(q[0]-ST_.cx(q[2])).toFixed(1)+','+q[2].toFixed(1)+')'; } } return '沒等到'; }""",[nm,cond]); print(r)
        if r.startswith('ok'):
            for a in (0,90,180,270):
                await b.ev("""([a,D,H,T])=>{ const q=PP.pelvis(),g=QQ.surfH(q[0],q[2]),y=(PP.bodyYaw()+a)*Math.PI/180; G.view=()=>({p:[q[0]+Math.sin(y)*D,g+H,q[2]+Math.cos(y)*D],t:[q[0],g+T,q[2]],f:46,dof:0,see:null}); G.vo={k:0}; G.camS=null; E.nor=0; for(let i=0;i<2;i++) tick(1e-5); }""",[a,D,H,T]); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'))
            row(L,out,4)
asyncio.run(main())
