"""兩指夾刀：真正的手指表面離刀面多遠。python3 pinchk.py out"""
import sys; from shot import *; from play import AUTOJS
JS=r"""()=>{ const rot=(q,v)=>{const [x,y,z,w]=q,a=[y*v[2]-z*v[1]+w*v[0],z*v[0]-x*v[2]+w*v[1],x*v[1]-y*v[0]+w*v[2]];return [v[0]+2*(y*a[2]-z*a[1]),v[1]+2*(z*a[0]-x*a[2]),v[2]+2*(x*a[1]-y*a[0])];}, con=q=>[-q[0],-q[1],-q[2],q[3]];
 window.skB=(c,nm,bs)=>{const G=c.geos[nm]; if(!G) return []; const n=G.attributes.position.count,P=G.attributes.position.array,bi=G.attributes.bi.array,bw=G.attributes.bw.array,r=c.rig,o=[]; for(let i=0;i<n;i++){ let v=[0,0,0],hit=0,tw=0; for(let k=0;k<4;k++){const w=bw[i*4+k]/255; if(!w) continue; const b=bi[i*4+k]; if(bs.includes(b)) hit+=w; tw+=w; const q=rot(r.Q[b],[P[i*3]-r.jp[b][0],P[i*3+1]-r.jp[b][1],P[i*3+2]-r.jp[b][2]]); for(let j=0;j<3;j++) v[j]+=w*(q[j]+r.P[b][j]); } if(hit>.5) o.push(v.map(x=>x/tw)); } return o;};
 window.pchk=()=>{ const {o,f}=PIN,r=o.r,w=f.w,iq=con(w.q),L=v=>rot(iq,[v[0]-w.p[0],v[1]-w.p[1],v[2]-w.p[2]]); let st=[]; for(const nm in f.C.geos) { const a=skB(f.C,nm,[f.r.ix.wpn]); if(a.length) st=st.concat(a.map(L)); } const out={刀頂點:st.length};
  const th=(y)=>{ let m=0,x0=9,x1=-9; for(const v of st) if(Math.abs(v[1]-y)<.03&&v[0]>-.035){ m=Math.max(m,Math.abs(v[2])<.006?Math.abs(v[2]):0); x0=Math.min(x0,v[0]); x1=Math.max(x1,v[0]); } return [m,x0,x1]; };
  for(const [k,lab] of [[1,'拇'],[2,'食'],[3,'中'],[4,'無名'],[5,'小']]){ const V=[]; for(const nm in o.C.geos) V.push(...skB(o.C,nm,[1,2,3].map(b=>r.ix[`f${k}${b}R`]))); let mn=9,mx=-9,c=0; for(const v of V.map(L)){ const t=th(v[1]); if(v[0]<t[1]||v[0]>t[2]-.001) continue; c++; mn=Math.min(mn,v[2]); mx=Math.max(mx,v[2]); } out[lab]=[V.length,c,(mn*1e3).toFixed(1),(mx*1e3).toFixed(1)].join('/'); }
  { const V=[]; for(const nm in o.C.geos) V.push(...skB(o.C,nm,[r.ix.handR])); let lo=9; for(const v of V.map(L)) { const t=th(v[1]); if(Math.abs(v[2])<.006) lo=Math.min(lo,v[0]-t[2]); } out['掌離刀刃']=(lo*1e3).toFixed(0); }
  const P=PIN.S.P,l=L(P),t=th(l[1]); out['夾點']=l.map(x=>x.toFixed(3)).join(','); out['刀厚半']=(t[0]*1e3).toFixed(1); out['刀寬']=t.slice(1).map(x=>x.toFixed(3)).join('~'); out.P=PIN.S.P.map(x=>x.toFixed(2)).join(',')+' W '+PIN.S.W.map(x=>x.toFixed(2)).join(',')+' 食指 '+o.bone('f23R').map(x=>x.toFixed(2)).join(',')+' 肩 '+o.bone('uarmR').map(x=>x.toFixed(2)).join(',')+' 老O '+o.O.p.map(x=>x.toFixed(2)).join(',')+' 賊手 '+f.bone('handR').map(x=>x.toFixed(2)).join(',')+' 賊O '+f.O.p.map(x=>x.toFixed(2)).join(',')+' 頭 '+o.bone('head').map(x=>x.toFixed(2)).join(','); out.g=PIN.S.g?.toFixed(4); out.sp=PIN.S.sp.toFixed(2); out.軸=[PIN.S.x,PIN.S.e,PIN.S.m].map(a=>a.map(q=>q.toFixed(2)).join(',')).join(' | '); return out; }; }"""
async def main():
    async with B("game.html?test=1&st=1&nat=1&pr=1.3",w=320,h=640) as b:
        await b.ev(AUTOJS); await b.ev(JS); await b.ev("()=>{ S_().fl.cutB=1; }"); await b.ev("async(tp)=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); E.next=1; if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; E.autoRoam=p=>{ G.joy=[0,0]; }; for(const t of E.tasks) if(t.tag==='main') t.done=true; E.upd=null; window.TD=0; window.TP=tp; RUN_(function*(){ yield* KIT_.tale(); window.TD=1; }()); let k=0; while(!(document.body.classList.contains('tale')&&(E.qn0=E.pw.old.on&&KIT_.IS.on()))&&k++<900){ tick(1/30); await new Promise(r=>setTimeout(r,0)); } }",6); S=[]; W0=''
        T0=float(sys.argv[2]) if len(sys.argv)>2 else 0; gap=float(sys.argv[3]) if len(sys.argv)>3 else .1; n=int(sys.argv[4]) if len(sys.argv)>4 else 40; t=0
        while len(S)<n:
            r=await b.ev("async(g)=>{ E.nor=1; for(let i=0;i<Math.max(1,Math.round(g*60));i++){ tick(1/60); if(i%9===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack).slice(0,600); } return TD?'end':''; }",gap); t+=gap
            if r and r!='end': print(r); break
            if r=='end': break
            if t<T0: continue
            k=await b.ev("()=>{ const d=window.PIN&&PIN.o.ovr?pchk():null; E.nor=0; tick(1/480); E.nor=1; return d; }"); S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'))
            if k and len(S)%3==0: print(f'{t:.2f}',k)
        row(S,sys.argv[1],int(sys.argv[5]) if len(sys.argv)>5 else 10); print(len(S),b.err[:3])
asyncio.run(main())
