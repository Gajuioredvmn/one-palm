import os,sys; os.environ.setdefault("WEB","/home/claude/wx/web3"); from shot import *
from play import AUTOJS
async def main():
    L=[]
    HID=os.environ.get('HID','')
    async with B("game.html?test=1&st=1&nat=1&pr=1.8",w=420,h=560) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ S_().fl.cutB=1; E.autoRoam=p=>{ G.joy=[0,0]; E.wantAct=0; }; }"); await b.ev("async()=>{ E.nor=1; for(let i=0;i<420;i++){ tick(1/30); if(i%9===0) await new Promise(r=>setTimeout(r,0)); } document.querySelector('#ui').style.display='none'; const o=E.pw.old,q=o.pelvis(); E.pw.boy.put([q[0]+1.5,0,q[2]+1.6],220); }")
        print(await b.ev("()=>{ const o=E.pw.old; return JSON.stringify([o.pelvis(),o.bone('handR'),o.bone('head'),o.near,o.on]); }"))
        print(await b.ev("(k)=>{ const g=E.pw.old.C.group.children; if(k!=='') g[+k].visible=false; return g.map((m,i)=>i+':'+(m.geometry.attributes.position?m.geometry.attributes.position.count:0)+(m.visible?'':'x')).join(' '); }",HID))
        for w,bn,a,d,h in [(x.split(':')[0],x.split(':')[1],*map(float,x.split(':')[2:])) for x in sys.argv[2:]]:
            await b.ev("async([w,bn,a,d,h])=>{ document.body.dataset.m='cine'; E.enc=null; G.view=()=>{ const p=E.pw[w],k=p.bone(bn),an=(p.bodyYaw()+a)*Math.PI/180; return {p:[k[0]+Math.sin(an)*d,k[1]+h,k[2]+Math.cos(an)*d],t:k,f:28*.6/d,foc:k,dof:0}; }; G.vo={k:0}; G.camS=null; const v=G.view; E.nor=1; for(let i=0;i<16;i++){ tick(1/30); G.view=v; G.vo={k:0}; } E.nor=0; G.camS=null; tick(1/60); E.nor=1; }",[w,bn,a,d,h]); await b.p.wait_for_timeout(60); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'))
        if os.environ.get('PICK'):
            for px in os.environ['PICK'].split():
                x,y=map(float,px.split(','))
                print(px, await b.ev("""([x,y])=>{ const C=E.pw.old.C,G=C.geos.wear,r=C.rig,P=G.attributes.position.array,I=G.index.array,bi=G.attributes.bi.array,bw=G.attributes.bw.array,n=P.length/3,S=new Float32Array(n*3); for(let i=0;i<n;i++) r.skin(S,i*3,P,i*3,bi,bw,i*4); const cam=E.cam; cam.updateMatrixWorld(); const m=cam.projectionMatrix.clone().multiply(cam.matrixWorldInverse).elements; const Q=new Float32Array(n*3); for(let i=0;i<n;i++){ const X=S[i*3],Y=S[i*3+1],Z=S[i*3+2],w=m[3]*X+m[7]*Y+m[11]*Z+m[15]; Q[i*3]=((m[0]*X+m[4]*Y+m[8]*Z+m[12])/w*.5+.5)*innerWidth; Q[i*3+1]=(.5-(m[1]*X+m[5]*Y+m[9]*Z+m[13])/w*.5)*innerHeight; Q[i*3+2]=w; } const H=[]; for(let i=0;i<I.length;i+=3){ const a=I[i]*3,b=I[i+1]*3,c=I[i+2]*3; const d=(Q[b]-Q[a])*(Q[c+1]-Q[a+1])-(Q[c]-Q[a])*(Q[b+1]-Q[a+1]); if(Math.abs(d)<1e-6) continue; const u=((x-Q[a])*(Q[c+1]-Q[a+1])-(Q[c]-Q[a])*(y-Q[a+1]))/d,v=((Q[b]-Q[a])*(y-Q[a+1])-(x-Q[a])*(Q[b+1]-Q[a+1]))/d; if(u<0||v<0||u+v>1) continue; H.push([+(Q[a+2]*(1-u-v)+Q[b+2]*u+Q[c+2]*v).toFixed(3),i/3,[a,b,c].map(k=>[P[k],P[k+1],P[k+2]].map(z=>+z.toFixed(3)).join(',')).join(' | '),d>0?'反':'正']); } H.sort((p,q)=>p[0]-q[0]); return JSON.stringify(H.slice(0,4)); }""",[x,y]))
        row(L,sys.argv[1],5); print(len(L),b.err[-2:])
asyncio.run(main())
