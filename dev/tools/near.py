"""大頭近照：python3 near.py out st 名字 "條件" → 正面、左、右、上衣領"""
import sys; from shot import *
from play import AUTOJS
import re,os,shot
if os.environ.get('DIST'): _s=shot.serve; shot.serve=lambda port,d=None:_s(port,os.environ['DIST'])
PG='index.html' if os.environ.get('DIST') else 'game.html'
async def main():
    out,st,nm,cond=sys.argv[1:5]; L=[]; u=re.search(r'await b\.ev\("\(\)=>\{ window\.unst=.*?\}; \}"\); ',open('at.py').read(),re.S).group(0)[len('await b.ev("'):-len('"); ')]
    async with B(f'{PG}?test=1&st={st}&pr=1',w=520,h=620) as b:
        await b.ev("(s)=>{E.skill=s;}",.7); await b.ev(AUTOJS); await b.ev(u)
        r=await b.ev("""async([nm,cond])=>{ const f=new Function('p','return ('+cond+')'); { const r0=E.autoRoam; E.autoRoam=p=>{ E.goalTo=null; if(S_().st===1) E.goalTo='he'; r0(p); }; } E.nor=1; for(let i=0;i<60*400;i++){ unst(); tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); const p=E.L.find(p=>p.on&&p.name===nm&&p.C.group.visible); if(p&&f(p)){ window.PP=p; document.body.dataset.m='cine'; document.querySelector('#ui').style.display='none'; return 'ok '+G.t.toFixed(1); } } return '沒等到'; }""",[nm,cond]); print(r)
        for a,dy,d,f in (eval(sys.argv[5]) if len(sys.argv)>5 else ((0,.02,.62,34),(40,0,.62,34),(-40,0,.62,34),(20,-.16,.62,40))):
            await b.ev("""([a,dy,d,f])=>{ const h=PP.head(),q=PP.r.Q[PP.r.ix.head],F=[2*(q[0]*q[2]+q[3]*q[1]),0,1-2*(q[0]*q[0]+q[1]*q[1])],y=Math.atan2(F[0],F[2])+a*Math.PI/180; G.view=()=>({p:[h[0]+Math.sin(y)*d,h[1]+dy+.02,h[2]+Math.cos(y)*d],t:[h[0],h[1]+dy-.02,h[2]],f:f,dof:0,see:null}); G.vo={k:0}; G.camS=null; E.nor=0; for(let i=0;i<2;i++) tick(1e-5); }""",[a,dy,d,f]); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=92))).convert('RGB'))
        row(L,out,4)
asyncio.run(main())
