"""武器穿模總檢查：python3 clipw.py [誰...]；每個拿武器的人，每一段動作，量刀／扁擔插進自己身體多深（公分）、插進地面多深"""
import sys,json; from shot import *
WHO=sys.argv[1:] or ['t1','t2','t3','f2','f3','g1','lai']
JSW="""async(who)=>{ E.auto=()=>{}; E.nor=1; for(const s of [3,5,6,7,8,9]) await need(s); if(!E.pw[who]){ const m=await QQ.mkFoe(who,who); } const p=E.pw[who]; if(!p) return 'no '+who; for(const k in E.pw) E.pw[k].show(k===who); const CP=[['pelvis','spine2',.125],['spine2','spine3',.135],['spine3','head',.09],['head','head',.105],['uarmL','larmL',.055],['larmL','handL',.042],['thighL','shinL',.075],['thighR','shinR',.075],['shinL','footL',.055],['shinR','footR',.055],['uarmR','larmR',.05]]; const F0=QQ.FOE[who]; if(!p.w) p.take(F0?F0.w:'pole',F0?{...(F0.wo||{}),mode:F0.mode}:{mode:'two'}); if(who==='lai'){ p.w.mode='two'; } const pole=p.w&&p.w.k==='pole'; const L=pole?CP.filter(c=>c[0]!=='larmL'&&c[0]!=='uarmR'):CP;
 const segd=(a,b,c,d)=>{ let m=9; for(let i=0;i<=16;i++){ const u=i/16,q=[a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u]; const v=[d[0]-c[0],d[1]-c[1],d[2]-c[2]],l=v[0]*v[0]+v[1]*v[1]+v[2]*v[2]; const t=l<1e-9?0:Math.max(0,Math.min(1,((q[0]-c[0])*v[0]+(q[1]-c[1])*v[1]+(q[2]-c[2])*v[2])/l)); m=Math.min(m,Math.hypot(q[0]-c[0]-v[0]*t,q[1]-c[1]-v[1]*t,q[2]-c[2]-v[2]*t)); } return m; };
 const F=QQ.FOE[who], mv=[]; for(const b of (F?F.book:['smash','sweep','low','up','jab','butt','wild'].map(x=>x))){ const m=who==='lai'?QQ.POLE[b]:QQ.move(b); if(m) mv.push([m.n,m.t0||0,m.te]); } for(const r in QQ.REACT){ const m=QQ.REACT[r]; mv.push([m.n,m.t0,m.te]); } for(const g in QQ.GETUP){ const m=QQ.GETUP[g]; mv.push(m); } for(const n of [...new Set([p.idle,...(window.XT||(pole?[]:['f_hip','f_guard','f_guard2','f_guard3']))])]) mv.push([n,0,QQ.CLD(n)]);
 const X=100.5+0, out=[]; const O={p:[ST_.cx(108.5),0,108.5],yaw:0}; const test=(n,f)=>{ const w={}; let tot=0,bad=0; f((t)=>{ p.solve(-1); const a=pole?p.tip(-1):p.tip(.06), b=p.tip(1); tot++; let any=0; { const i=p.r.ix, H=p.r.P[i.handR], E_=p.r.P[i.larmR], f=QQ.qr(p.r.Q[i.handR],p.r.h.R.f), v=[H[0]-E_[0],H[1]-E_[1],H[2]-E_[2]], l=Math.hypot(...v), g=Math.acos(Math.max(-1,Math.min(1,(v[0]*f[0]+v[1]*f[1]+v[2]*f[2])/l)))*57.3; if(g>62&&(!w.腕||g>w.腕[0])) w.腕=[Math.round(g),+t.toFixed(2)]; if(g>62) any=1; } for(const [x,y,r] of L){ const s=p.s, d=(r*s-segd(a,b,p.bone(x),p.bone(y)))*100; if(d>1.5){ any=1; const k=x+'-'+y; if(!w[k]||d>w[k][0]) w[k]=[+d.toFixed(1),+t.toFixed(2)]; } } for(const u of pole?[-1,1]:[1,.5]){ const q=p.tip(u), g=QQ.surfH(q[0],q[2]), d=(g-q[1])*100; if(d>2){ any=1; if(!w.地||d>w.地[0]) w.地=[+d.toFixed(1),+t.toFixed(2)]; } } bad+=any; }); if(bad) out.push([n,Math.round(bad/tot*100)+'%',w]); };
 for(const [n,a,b] of mv) test(n,cb=>{ p.put([O.p[0],0,O.p[2]],0); p.play(n,{t:a,k:0,rate:.0001,yaw:0}); for(let t=a;t<b;t+=.05){ p.m.t=t; cb(t); } });
 for(const v of [.8,1.3,2.0,3.4]) test('走'+v,cb=>{ p.put([O.p[0],0,O.p[2]],0); p.go(v,0); p.bl=null; p.v=v; for(let i=0;i<24;i++){ p.ph=i/24; cb(i/24); } p.rest(1); });
 return JSON.stringify(out); }"""
async def main():
    async with B('game.html?test=1&st=9&pr=1',w=200,h=300) as b:
        for w in WHO:
            r=await b.ev(JSW,w); print('==',w); 
            try:
                for x in sorted(json.loads(r),key=lambda x:-max(v[0] for v in x[2].values())): print('  ',x[0],x[1],' '.join(f'{k}:{v[0]}cm@{v[1]}' for k,v in x[2].items()))
            except Exception as e: print(r,e)
        print(b.err[-2:])
asyncio.run(main())
