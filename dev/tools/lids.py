"""眼皮：python3 lids.py out 名字(k) → 眨眼 0/.25/.5/.75/1 各一張近照，正面＋側面"""
import sys; from shot import *
from play import AUTOJS
async def main():
    out,ks=sys.argv[1],sys.argv[2].split(','); L=[]
    async with B('game.html?test=1&st=1&pr=1',w=520,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; G.dim=1; document.body.dataset.m='cine'; document.querySelector('#ui').style.display='none'; }")
        for k in ks:
            print(await b.ev("""(who)=>{ for(const p of E.L){p.on=false;p.C.group.visible=false;} const p=window.PP=E.pw[who]||E.L.find(q=>q.k===who||q.name===who); if(!p) return Object.keys(E.pw)+''; p.show(true); p.look=null; const X=ST_.cx(-24); p.put([X,0,-24],0); G.black=0;G.fade=G.fadeT=0; return Object.keys(p.C.face).join(); }""",k))
            for bl in (0,.25,.5,.75,1):
                await b.ev("""(bl)=>{ G.view=()=>{const h=PP.head(),q=PP.r.Q[PP.r.ix.head],F=[2*(q[0]*q[2]+q[3]*q[1]),0,1-2*(q[0]*q[0]+q[1]*q[1])],y=Math.atan2(F[0],F[2])+.3; return {p:[h[0]+Math.sin(y)*.5,h[1]-.03,h[2]+Math.cos(y)*.5],t:[h[0],h[1]-.035,h[2]],f:17,dof:0,see:null}}; G.vo={k:0}; window.BL=bl; const f=PP.C.face; if(!f._s){ f._s=1; } E.nor=1; for(let i=0;i<4;i++) tick(1/60); f.noBlink=1; E.nor=0; f.v.lid=bl; tick(1e-5); }""",bl); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
        row(L,out,5); print(b.err[-2:])
asyncio.run(main())
