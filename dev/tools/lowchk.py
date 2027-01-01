"""老賴兩手拿扁擔掃下盤：原本的動作跟修過的，哪個比較不會壓到腿"""
import sys,json,base64; from shot import *; from play import AUTOJS
async def main():
    O=json.load(open('r/mo_before.json')); ks=sys.argv[1].split(',')
    async with B("game.html?test=1&st=7&nat=1&pr=.4",w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.upd=null; if(E.enc) E.enc.clearAll(); E.enc=null; E.auto=null; E.tasks.length=0; }")
        for k in ks:
            r=await b.ev("""async([cl,c])=>{ const C=QQ.CLM.CL,q=new Uint16Array(Uint8Array.from(atob(c.d),x=>x.charCodeAt(0)).buffer),a=new Float32Array(q.length); for(let i=0;i<q.length;i++) a[i]=c.lo[i%54]+q[i]*c.st[i%54]; const old={...c,k:cl,a,n:q.length/54,d:null}, nw=C[cl], p=E.pw.lai, X=ST_.cx(74)-1, out={}; for(const z of E.L) z.show(z===p); p.take('pole',{mode:'two'}); p.look=null; for(const [nm,o] of [['原本',old],['修過',nw]]){ C[cl]=o; const R={}; p.jt=p.ts=p.tl=null; p.put([X,0,74],0); p.rest(1); for(let i=0;i<20;i++) tick(1/60); p.play(cl,{k:.17,yaw:0}); const T=QQ.CLD(cl); for(let t=0;t<T;t+=1/60){ tick(1/60); const d=p.selfDepth(); for(const k in d) if(d[k]>.015){ const q=R[k]||=[0,0,0]; q[0]++; if(d[k]>q[1]){ q[1]=d[k]; q[2]=t; } } } out[nm]=Object.entries(R).map(([k,v])=>k+v[0]+'格'+(v[1]*100).toFixed(1)+'@'+v[2].toFixed(2)).join(' '); } C[cl]=nw; return out; }""",[k,O[k]]); print(k,r,flush=True)
if __name__=='__main__': asyncio.run(main())
