"""貼近看中掌：python3 ct.py OUT strike|chain lv 't(相對中掌),...' [cam]"""
import asyncio,sys,json; from g import *
out,kind,lv=sys.argv[1],sys.argv[2],int(sys.argv[3]); ts=[float(x) for x in sys.argv[4].split(',')]; cams=sys.argv[5] if len(sys.argv)>5 else "1.0,.10,-.15,.62;-.55,.35,-.95,.75"
JS2="""()=>{ window.skin=(c,g)=>{const m=c.meshes.find(x=>x.geometry===c['g_'+g]||x.userData.nm===g);return m;};
 window.sk=(c,nm)=>{const G=c.geos[nm],n=G.attributes.position.count,P=G.attributes.position.array,bi=G.attributes.bi.array,bw=G.attributes.bw.array,r=c.rig,o=new Float32Array(n*3);const rot=(q,v)=>{const [x,y,z,w]=q,a=[y*v[2]-z*v[1]+w*v[0],z*v[0]-x*v[2]+w*v[1],x*v[1]-y*v[0]+w*v[2]];return [v[0]+2*(y*a[2]-z*a[1]),v[1]+2*(z*a[0]-x*a[2]),v[2]+2*(x*a[1]-y*a[0])];};
  for(let i=0;i<n;i++){for(let k=0;k<4;k++){const w=bw[i*4+k]/255;if(!w)continue;const b=bi[i*4+k],q=rot(r.Q[b],[P[i*3]-r.jp[b][0],P[i*3+1]-r.jp[b][1],P[i*3+2]-r.jp[b][2]]);o[i*3]+=w*(q[0]+r.P[b][0]);o[i*3+1]+=w*(q[1]+r.P[b][1]);o[i*3+2]+=w*(q[2]+r.P[b][2]);}}return o;};
 // 掌面到對方身體表面：沿打擊方向射線
 window.gap=(h,s,dir)=>{const hp=sk(H,'hand'),ix=H.geos.hand.index.array,hb=H.geos.hand.attributes.bi.array,hid=H.rig.ix['hand'+s];let best=[],W=H.rig.P[hid],f=H.rig.h[s],rot=(q,v)=>{const [x,y,z,w]=q,a=[y*v[2]-z*v[1]+w*v[0],z*v[0]-x*v[2]+w*v[1],x*v[1]-y*v[0]+w*v[2]];return [v[0]+2*(y*a[2]-z*a[1]),v[1]+2*(z*a[0]-x*a[2]),v[2]+2*(x*a[1]-y*a[0])];},F_=rot(H.rig.Q[hid],f.f),N_=rot(H.rig.Q[hid],f.n);const T=[...N_];
  const res={};for(const nm of ['solid','skin']){const p=sk(F,nm),I=F.geos[nm].index.array;for(const [lab,df,dn] of [['掌根',.045,0],['掌心',.075,0],['指根',.105,0]]){const o=[W[0]+F_[0]*df,W[1]+F_[1]*df,W[2]+F_[2]*df];let t0=9;for(let i=0;i<I.length;i+=3){const a=I[i]*3,b=I[i+1]*3,c=I[i+2]*3;const e1=[p[b]-p[a],p[b+1]-p[a+1],p[b+2]-p[a+2]],e2=[p[c]-p[a],p[c+1]-p[a+1],p[c+2]-p[a+2]],h_=[T[1]*e2[2]-T[2]*e2[1],T[2]*e2[0]-T[0]*e2[2],T[0]*e2[1]-T[1]*e2[0]],d=e1[0]*h_[0]+e1[1]*h_[1]+e1[2]*h_[2];if(Math.abs(d)<1e-12)continue;const s_=[o[0]-T[0]*.3-p[a],o[1]-T[1]*.3-p[a+1],o[2]-T[2]*.3-p[a+2]],u=(s_[0]*h_[0]+s_[1]*h_[1]+s_[2]*h_[2])/d;if(u<0||u>1)continue;const q=[s_[1]*e1[2]-s_[2]*e1[1],s_[2]*e1[0]-s_[0]*e1[2],s_[0]*e1[1]-s_[1]*e1[0]],v=(T[0]*q[0]+T[1]*q[1]+T[2]*q[2])/d;if(v<0||u+v>1)continue;const t=(e2[0]*q[0]+e2[1]*q[1]+e2[2]*q[2])/d-.3;if(t>-.2&&t<t0)t0=t;}
    let hs=0;for(let i=0;i<hp.length/3;i++){const v=[hp[i*3]-o[0],hp[i*3+1]-o[1],hp[i*3+2]-o[2]],dn2=v[0]*T[0]+v[1]*T[1]+v[2]*T[2],lat=Math.hypot(v[0]-T[0]*dn2,v[1]-T[1]*dn2,v[2]-T[2]*dn2);if(lat<.012&&dn2>hs)hs=dn2;}
    const g=t0-hs;res[lab]=Math.min(res[lab]??9,g);}}return Object.entries(res).map(([k,v])=>k+(v>5?'沒對到':(v*100).toFixed(1)+'cm')).join(' ');};
 window.shotAt=(d,R,fov,tg,W=560,H_=420)=>{const c=api.cam,sv=[c.position.clone(),c.quaternion.clone(),c.fov,c.aspect];const y=api.A.yaw*Math.PI/180,X=[Math.cos(y),0,-Math.sin(y)],Z=[Math.sin(y),0,Math.cos(y)],l=Math.hypot(...d),v=[0,1,2].map(i=>(X[i]*d[0]+[0,1,0][i]*d[1]+Z[i]*d[2])/l*R);c.position.set(tg[0]+v[0],tg[1]+v[1],tg[2]+v[2]);c.lookAt(tg[0],tg[1],tg[2]);c.fov=fov;c.updateProjectionMatrix();c.updateMatrixWorld();const s=snapit(.92);c.position.copy(sv[0]);c.quaternion.copy(sv[1]);c.fov=sv[2];c.updateProjectionMatrix();c.updateMatrixWorld();return s;}; }"""
async def go():
    async with GG(720,540) as b:
        await b.ev(JS2); L=[]
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;}")
        if kind=='strike':
            await b.ev("(lv)=>{G.act='palm';G.want=lv;until(()=>G.mode==='strike',3000);}",lv); base=.42; hand='R'
        else:
            await b.ev("()=>{G.act='chain';until(()=>G.mode==='chain'&&h_.max<3&&h_.t>.2&&h_.t<.4,3000)}"); base=[.42,.82,1.42][lv-1]; hand='RLR'[lv-1]
        for t in ts:
            await b.ev("(x)=>until(()=>{if(G.mode==='chain'&&h_.t>x-.08&&!window.tp){G.inp='tap';window.tp=1;}return h_.t>=x},900)",base+t)
            print(t, await b.ev("(s)=>h_.t.toFixed(3)+' '+f_.t.toFixed(3)+' '+gap(H,s)",hand))
            for c in cams.split(';'):
                x,y,z,R=[float(q) for q in c.split(',')]; L.append(im(await b.ev("([d,R,s])=>shotAt(d,R,34,H.rig.get('f31'+s))",[[x,y,z],R,hand])))
        n=len(cams.split(';')); G2=[L[i*n+k] for k in range(n) for i in range(len(ts))]; row(G2,f'r/{out}.jpg',len(ts))
asyncio.run(go())
