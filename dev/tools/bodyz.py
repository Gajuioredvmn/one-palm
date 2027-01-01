"""身形照：python3 body.py out 名字,名字 [NOW=1 走跑也拍] → 遠遠用長鏡頭拍正面、側面、背面，並量各段佔身高多少"""
import sys,os; from shot import *
from play import AUTOJS
import shot
async def main():
    out,ks=sys.argv[1],sys.argv[2].split(','); L=[]; st=os.environ.get('ST','1')
    async with B(f'game.html?test=1&st={st}&pr=1',w=360,h=640) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; G.dim=1; document.body.dataset.m='cine'; document.querySelector('#ui').style.display='none'; }")
        for k in ks:
            print(await b.ev("""(who)=>{ for(const p of E.L){p.on=false;p.C.group.visible=false;} const p=window.PP=E.pw[who]||E.L.find(q=>q.k===who||q.name===who||q.C.key===who); p.show(true); if(p.w) p.take(null); p.look=null; const X=ST_.cx(-24); p.put([X,0,-24],0); p.idle='b_idle'; p.rest(1); G.black=0;G.fade=G.fadeT=0; const r=p.r,j=n=>r.jp[r.ix[n]],H=[]; let top=0; for(const g of ['skin','wear']){ const G_=p.C.geos[g]; if(!G_) continue; const P=G_.attributes.position.array; for(let i=1;i<P.length;i+=3) top=Math.max(top,P[i]); } const d=(a,b)=>Math.hypot(...[0,1,2].map(i=>j(a)[i]-j(b)[i])); const F=p.C.u.uF.value,T=p.C.u.uFT.value; const chin=(F[5].z)*T.x+T.y; return who+' 身高'+top.toFixed(3)+' s'+p.s.toFixed(2)+' 頭高(下巴到頂)'+(top-chin).toFixed(3)+' 幾頭身'+(top/(top-chin)).toFixed(2)+' 肩寬(骨)'+(j('uarmL')[0]-j('uarmR')[0]).toFixed(3)+' 上臂'+d('uarmL','larmL').toFixed(3)+' 前臂'+d('larmL','handL').toFixed(3)+' 大腿'+d('thighL','shinL').toFixed(3)+' 小腿'+d('shinL','footL').toFixed(3)+' 髖高'+j('thighL')[1].toFixed(3)+' 頸'+j('neck')[1].toFixed(3)+' 骨盆'+j('pelvis')[1].toFixed(3)+' 布片 '+p.C.M.sheets.map(s=>s.name+(s.ex.r?'':'')).join(','); }""",k))
            for a in (20,90,200,270): 
                await b.ev("""(a)=>{ E.nor=1; for(let i=0;i<50;i++) tick(1/60); G.view=()=>{ const q=PP.pelvis(),g=QQ.surfH(q[0],q[2]),y=a*Math.PI/180; return {p:[q[0]+Math.sin(y)*9,g+1.0,q[2]+Math.cos(y)*9],t:[q[0],g+.98,q[2]],f:4.2,dof:0,see:null}; }; G.vo={k:0}; for(let i=0;i<3;i++) tick(1/60); E.nor=0; tick(1e-5); }""",a); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
        row(L,out,len(L) if len(L)<9 else 6); print(b.err[-2:])
asyncio.run(main())
