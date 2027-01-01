"""修過的動作跟原本的並排（上排原本、下排現在）：python3 clipcmp.py out 誰 片段 t0 t1 格數 [角度] [距離]"""
import sys; from shot import *; from play import AUTOJS; from PIL import Image; import io,base64
async def main():
    o,who,cl,t0,t1,n=sys.argv[1:7]; t0,t1,n=float(t0),float(t1),int(n); ang=float(sys.argv[7]) if len(sys.argv)>7 else 90; D=float(sys.argv[8]) if len(sys.argv)>8 else 3.0
    async with B("game.html?test=1&st=7&nat=1&pr=1",w=230,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.upd=null; if(E.enc) E.enc.clearAll(); E.enc=null; E.auto=null; E.tasks.length=0; G.dim=1; const s=document.createElement('style'); s.textContent='body>*:not(canvas){opacity:0!important}'; document.head.append(s); }")
        await b.ev("""async([w,cl])=>{ const C=QQ.CLM.CL, K=Object.keys(C), sv={}; for(const k of K) sv[k]=C[k]; const j=await (await fetch('assets/mo_old.json')).json(); const c=j[cl],q=new Uint16Array(Uint8Array.from(atob(c.d),x=>x.charCodeAt(0)).buffer),a=new Float32Array(q.length); for(let i=0;i<q.length;i++) a[i]=c.lo[i%54]+q[i]*c.st[i%54]; C['old_']={...c,k:cl,a,n:q.length/54,d:null}; let p=E.pw[w]; if(!p){ let u=null; QQ.mkFoe('c_'+w,w).then(x=>u=x); while(!u) await new Promise(r=>setTimeout(r,5)); p=u.pw; } for(const q of E.L) q.show(q===p); p.look=null; window.PP=p; }""",[who,cl])
        rows=[]
        for nm in ('old_',cl):
            im=[]
            await b.ev("""([n,t0,a,D])=>{ const p=PP,X=ST_.cx(20); p.jt=p.ts=p.tl=null; p.put([X,0,20],0); const a0=Math.max(0,t0-.3); p.play(n,{t:a0,k:0,rate:1,yaw:0,to:99}); E.nor=1; for(let t=a0;t<t0;t+=1/60) tick(1/60); const y=a*Math.PI/180; G.view=()=>{ const q=p.pelvis(); return {p:[q[0]+Math.sin(y)*D,Math.max(QQ.groundH(q[0],q[2])+.35,q[1]+.45),q[2]+Math.cos(y)*D],t:[q[0],Math.max(QQ.groundH(q[0],q[2])+.5,q[1]),q[2]],f:42}; }; G.vo=null; G.camS=0; }""",[nm,t0,ang,D])
            for i in range(n):
                await b.ev("""([dt])=>{ const K=Math.round(dt*60); E.nor=1; for(let k=0;k<K-1;k++) tick(1/60); E.nor=0; tick(K?1/60:1/2000); }""",[(t1-t0)/max(1,n-1) if i else 0])
                im.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
            r=Image.new('RGB',(230*n,300)); [r.paste(x,(230*k,0)) for k,x in enumerate(im)]; rows.append(r)
        R=Image.new('RGB',(230*n,600)); R.paste(rows[0],(0,0)); R.paste(rows[1],(0,300)); R.save(o); print(o,b.err[-2:])
asyncio.run(main())
