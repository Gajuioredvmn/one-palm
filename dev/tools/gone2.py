import sys,os; from shot import *
from play import AUTOJS
import numpy as np
async def main():
    st,n=sys.argv[1],int(sys.argv[2]); hits=0
    async with B(f'game.html?test=1&st={st}&pr=1',w=300,h=520) as b:
        await b.ev(AUTOJS); await b.ev('()=>{E.skill=.7;}')
        await b.ev("async()=>{ const f=()=>document.body.dataset.m==='roam'&&E.pw.boy.v>2; E.nor=1; for(let i=0;i<60*500;i++){ tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); if(f()) break; } }"); pv=None
        for i in range(n):
            await b.ev("()=>{ E.nor=0; tick(1e-5); }"); await b.p.wait_for_timeout(40); im=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'); a=np.asarray(im.convert('L')).astype(float)[218:312,108:180]
            info=await b.ev("""()=>{ const p=E.pw.boy,C=p.C,k=[]; const q=p.pelvis(),P=QQ.proj?QQ.proj(q):null; let nb=0,nc=0,mx=0; for(const v of p.r.tex) if(v!==v) nb++; for(const v of C.cloth.tex) if(v!==v) nc++; else mx=Math.max(mx,Math.abs(v)); const un={}; for(const m of C.meshes) k.push(m.visible?1:0); return JSON.stringify({m:document.body.dataset.m,vis:C.group.visible,on:p.on,q:q.map(v=>+v.toFixed(2)),cam:[E.cam.position.x,E.cam.position.y,E.cam.position.z].map(v=>+v.toFixed(2)),P,nb,nc,mx,k:k.join(''),dn:C.dn.value.map(v=>[v.x,v.y,v.z,v.w]),bg:[C.bg.value.x,C.bg.value.w],fill:C.fill.value,ga:C.ga.value.map(v=>v.w),hide:p.hid,al:C.al&&C.al.value,ub:C.tBone.version,par:!!C.group.parent,kids:E.sc.children.length}); }""")
            if a.std()<22: hits+=1; print(i,'不見',round(a.std(),1),info); 
            elif i<1: print(i,'正常',round(a.std(),1),info)
            pi=info; await b.ev("()=>{ E.nor=1; const e=G.rt+.1; while(G.rt<e-1e-4) tick(1/60); }")
        print('不見',hits)
asyncio.run(main())
