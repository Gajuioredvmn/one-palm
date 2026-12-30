"""手、前臂插進自己身體多深：python3 armclip.py [誰...]（公分）；先看數字，最嚴重的截圖"""
import sys,json; from shot import *
WHO=[a for a in sys.argv[1:] if not a.startswith('@')] or ['boy','lai','t1','t2','t3','g1','g2','g3','g4','f2','f3']
JS="""async([who])=>{ E.auto=()=>{}; E.nor=1; for(const s of [3,5,6,7,8,9]) await need(s); if(!E.pw[who]) await QQ.mkFoe(who,who); const p=E.pw[who]; for(const k in E.pw) E.pw[k].show(k===who); const F=QQ.FOE[who]; if(F&&F.w&&!p.w) p.take(F.w,{...(F.wo||{}),mode:F.mode}); if(who==='lai'&&!p.w) p.take('pole',{mode:'two'}); if(who==='lai') p.w.mode='two';
 const caps=p.C.cloth.caps.filter(c=>c.g.includes('arm')&&/^(pelvis|spine\\d)$/.test(c.a)&&/^(pelvis|spine\\d)$/.test(c.b)); const s=p.C.s||1;
 const dp=(q,c)=>{ const a=c.a1,b=c.b1,v=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],l=v[0]*v[0]+v[1]*v[1]+v[2]*v[2]; const t=l<1e-9?0:Math.max(0,Math.min(1,((q[0]-a[0])*v[0]+(q[1]-a[1])*v[1]+(q[2]-a[2])*v[2])/l)); return (c.ra+(c.rb-c.ra)*t)-Math.hypot(q[0]-a[0]-v[0]*t,q[1]-a[1]-v[1]*t,q[2]-a[2]-v[2]*t); };
 const pts=()=>{ const o=[]; for(const q of 'LR'){ const e=p.bone('larm'+q),h=p.bone('hand'+q),f=p.bone('f31'+q),f2=p.bone('f32'+q),k=p.bone('f51'+q); const mid=(a,b,u)=>a.map((x,i)=>x+(b[i]-x)*u); o.push(['前臂'+q,mid(e,h,.5),.036],['前臂末'+q,mid(e,h,.85),.03],['掌'+q,mid(h,f,.6),.020],['指'+q,f2,.012],['小指'+q,k,.012]); } return o; };
 const out=[]; const test=(name,go)=>{ const w={}; let fi=1; go(t=>{ if(fi){ p.solve(-1); p.solve(-1); fi=0; } p.solve(.05); p.C.cloth.capsNow(1); for(const [n,q,r] of pts()){ let m=0; for(const c of caps) m=Math.max(m,dp(q,c)+r); if(m>(w[n]?.[0]||.02)) w[n]=[m,t]; } }); if(Object.keys(w).length) out.push([name,Object.fromEntries(Object.entries(w).map(([k,v])=>[k,[+(v[0]*100).toFixed(1),+v[1].toFixed(2)]]))]); };
 const F_=QQ.FOE[who], names=F_?[...new Set([F_.idle,...F_.book.map(k=>QQ.move(k)?.n),...Object.values(QQ.REACT).map(q=>q.n),...Object.values(QQ.GETUP).map(q=>q[0])])].filter(n=>n&&!(F_.w==='pole'&&/^r_(up|fly|chin|head|spin|belly|pushb|sweep)/.test(n))):QQ.CLN().filter(n=>who==='boy'?/^(h_|b_)/.test(n):/^(l_)/.test(n)&&!/brag|eat|wave|point/.test(n)); const O=[ST_.cx(20),0,20];
 for(const n of names){ test(n,cb=>{ p.put(O,0); p.play(n,{t:0,k:0,rate:.0001,yaw:0}); const T=QQ.CLD(n); for(let t=0;t<T;t+=.05){ p.m.t=t; cb(t); } }); }
 for(const v of [.9,1.4,2.0,3,4.1]) test('走'+v,cb=>{ p.put(O,0); p.go(v,0); p.bl=null; p.v=v; for(let i=0;i<24;i++){ p.ph=i/24; cb(i/24); } p.rest(1); });
 return JSON.stringify([names.length,out]); }"""
async def main():
    async with B('game.html?test=1&st=9&pr=1',w=200,h=300) as b:
        for w in WHO:
            r=json.loads(await b.ev(JS,[w])); print('==',w,r[0])
            for x in sorted(r[1],key=lambda x:-max(v[0] for v in x[1].values()))[:26]: print('  ',x[0],' '.join(f'{k}:{v[0]}@{v[1]}' for k,v in x[1].items()))
        print(b.err[-2:])
asyncio.run(main())
