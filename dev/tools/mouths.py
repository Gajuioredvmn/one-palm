"""每張臉的嘴巴對不對位：python3 mouths.py out → 上排關掉五官動畫（原本的貼圖）、中排平靜、下排張嘴"""
import sys; from shot import *
from PIL import ImageDraw
async def main():
    seen={}; only=sys.argv[2].split(',') if len(sys.argv)>2 else None
    for st in (1,0,3,5,6,7,8,9):
        async with B(f'game.html?test=1&st={st}&pr=1.6',w=230,h=230) as b:
            await b.ev("()=>{ E.auto=()=>{}; }"); await b.ev("async()=>{ E.nor=1; for(let i=0;i<90;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }")
            for k in await b.ev("()=>Object.keys(E.pw).filter(k=>E.pw[k])"):
                if k in seen or only and k not in only: continue
                R=[]
                for m,e in (('on','calm'),('on','blink'),('on','shock'),('on','laugh')):
                    u=await b.ev("""([w,m,e])=>{ const p=E.pw[w]; E.tasks.length=0; E.upd=null; G.dim=1; for(const q of ['#ui','#load','#fade','#start','#title']) { const e=document.querySelector(q); if(e) e.style.display='none'; } for(const k in E.pw) if(E.pw[k]) E.pw[k].show(k===w); const cx=ST_.cx(-20); p.pre=null; p.put([cx-1,0,-20],160); p.idle=p.idle; p.look=null; p.C.face.set(e==='blink'?'calm':e,1,30); if(p.w){p.w.m.visible=false;} document.body.dataset.m='cine'; if(p.C.hurt) p.C.hurt.value=[0,0,0,0]; G.view=()=>{ const h=p.bone('head'),q=p.r.Q[p.r.ix.head],F=[2*(q[0]*q[2]+q[3]*q[1]),2*(q[1]*q[2]-q[3]*q[0]),1-2*(q[0]*q[0]+q[1]*q[1])],l=Math.hypot(...F),U=p.C.face.U; return {p:[h[0]+F[0]/l*1.3,h[1]+F[1]/l*1.3+.005,h[2]+F[2]/l*1.3],t:[h[0],h[1]+.005,h[2]],f:10.5,dof:0}; }; G.vo={k:0}; G.camS=null; E.nor=1; for(let i=0;i<20;i++){ p.C.face.bl=2; tick(1/60); } window.EV_=p.C.face; E.nor=0; tick(1e-5); if(e==='blink'){ p.C.face.U.uE.value[0].x=1; p.C.face.U.uE.value[0].y=1; } if(m==='off') p.C.face.U.uE.value[5].w=0; E.gfx.render(E.sc,E.cam); return document.querySelector('canvas').toDataURL('image/jpeg',.92); }""",[k,m,e]); R.append(im(u).resize((230,230)))
                seen[k]=R
    L=[]; ks=list(seen)
    for r in range(4):
        for k in ks: q=seen[k][r]; ImageDraw.Draw(q).text((4,4),k,fill=(255,255,0)); L.append(q)
    n=9; Z=[]; M=len(ks)
    for a in range(0,M,n):
        for r in range(4): Z+=[L[r*M+i] if i<M else Image.new('RGB',(230,230)) for i in range(a,a+n)]
    s=row(Z,None,n); s.save(sys.argv[1],quality=92); print(ks)
asyncio.run(main())
