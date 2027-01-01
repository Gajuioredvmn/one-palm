"""阿土打水一整輪：python3 wellfilm.py out [n] [t0 t1] [side]"""
import sys
from shot import *
from play import AUTOJS
async def main():
    out=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 16; t0=float(sys.argv[3]) if len(sys.argv)>3 else 0; t1=float(sys.argv[4]) if len(sys.argv)>4 else 26.5; V=sys.argv[5] if len(sys.argv)>5 else '2.2,1.5,1.9'
    async with B("game.html?test=1&st=10&nat=1&pr=1.4",w=int(sys.argv[6]) if len(sys.argv)>6 else 230,h=int(sys.argv[7]) if len(sys.argv)>7 else 300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; document.querySelector('#ui').style.display='none'; }")
        await b.ev("(v)=>{ const c=WELL_.c; G.view=()=>({p:[c[0]+v[0],c[1]+v[1],c[2]+v[2]],t:[c[0]-.05,c[1]+.72,c[2]+.45],f:46}); G.vo={k:0}; G.camS=null; }",[float(x) for x in V.split(',')]); S=[]
        for i in range(n):
            t=t0+(t1-t0)*i/max(1,n-1)
            r=await b.ev("""(t)=>{ const p=E.pw.man; E.nor=1; p.ps.t=t-70/60; const N=70; for(let i=0;i<N;i++) tick(1/60); E.nor=0; tick(1/480); E.nor=1; const o=WELL_.at, c=WELL_.c, h=s=>{ const q=p.bone('hand'+s); return q.map((v,i)=>v-c[i]); }; const D=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]).toFixed(3); const L=p.pelvis(), sh=p.bone('uarmR'); return o.k+' '+o.u.toFixed(2)+' q'+o.q.toFixed(2)+' R-grip'+D(h('R'),o.grip)+' L-bail'+D(h('L'),o.bail)+' tau'+o.tau.toFixed(0)+' hip'+(L[1]-c[1]).toFixed(2); }""",t); print(round(t,2),r)
            S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
        row(S,out,8 if n>=8 else n); print(b.err[:3])
asyncio.run(main())
