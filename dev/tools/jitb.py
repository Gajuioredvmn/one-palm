"""固定動作的抖動測試：python3 jitb.py 誰,誰 [資料夾] → 站、出招接回站姿、走、停，量來回跳動"""
import sys,shot,os; from shot import *
from play import AUTOJS
if len(sys.argv)>2: _s=shot.serve; shot.serve=lambda port,d=None:_s(port,sys.argv[2])
async def main():
    pg='index.html' if len(sys.argv)>2 else 'game.html'
    async with B(f'{pg}?test=1&st=1&pr=.3',w=160,h=200) as b:
        await b.ev("()=>{ let s=12345; Math.random=()=>(s=s*16807%2147483647)/2147483647; }"); await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; }"); await b.ev(os.environ.get('PRE','()=>{}'))
        tot={}
        for who in sys.argv[1].split(','):
            r=await b.ev("""async(who)=>{ if(!E.pw[who]) await QQ.mkFoe(who,who); const p=E.pw[who]; for(const k in E.pw) if(E.pw[k]) E.pw[k].show(k===who); const F=QQ.FOE[who]; if(F&&F.w&&!p.w) p.take(F.w,{...(F.wo||{}),mode:F.mode}); if(who==='lai'){ if(!p.w) p.take('pole',{mode:'two'}); p.w.mode='two'; } p.idle=F?F.idle:who==='lai'?'l_guard':who==='boy'?'h_guard':p.idle; p.look=null; p.others=null; document.body.dataset.m='cine';
              const X=ST_.cx(-26)+1; p.put([X,0,-46],20); const L={pole:['l_smash','l_sweep','l_low','l_jab','l_butt','l_dodge','r_flinch','r_belly'],dao:['f_chop','f_diag','f_backhand','f_stag','r_flinch','r_belly','h_dback'],no:['h_push','h_twostep','h_belly','h_dback','r_flinch','r_belly']}[p.w?p.w.k:'no']||['r_flinch']; const seq=[['站',5,()=>{}],...L.flatMap(n=>[[n,1.5,()=>p.play(n,{k:.17})],[n+'→站',.8,()=>p.rest(0,{k:.42})]]),['走',2,()=>p.go(1.4)],['停',1,()=>{ p.vT=0; }],['跑',1.6,()=>p.go(3.4)],['停2',1,()=>{ p.vT=0; }]];
              const K={},EX={}; let N=0; for(const [nm,T,f] of seq){ f(); let H={}; for(let i=0;i<T*60;i++){ G.view=()=>{ const q=p.pelvis(); return {p:[q[0]+2.4,q[1]+.4,q[2]+2],t:q,f:50}; }; if(!p.m){ const y=p.yaw*Math.PI/180; p.p=[p.p[0]+Math.sin(y)*p.v/60,p.p[1],p.p[2]+Math.cos(y)*p.v/60]; p.p[1]=QQ.surfH(p.p[0],p.p[2]); } tick(1/60); N++; const Q={}; for(const k of ['pelvis','head','handL','handR','larmL','larmR','shinL','shinR','toeL','toeR']) Q[k]=[...p.bone(k)]; if(p.w&&p.w.p&&p.w.mode!=='drop'&&/pole|dao/.test(p.w.k)) Q.tip=[...p.tip(1)]; for(const k in Q){ const h=H[k]||=[]; h.push(Q[k]); if(h.length>4) h.shift(); if(h.length===4){ const v=[0,1,2].map(j=>h[j+1].map((x,c)=>x-h[j][c])),a=[0,1].map(j=>v[j+1].map((x,c)=>x-v[j][c])),l=a.map(x=>Math.hypot(...x)); if(l[0]>.012&&l[1]>.012&&(a[0][0]*a[1][0]+a[0][1]*a[1][1]+a[0][2]*a[1][2])<-.5*l[0]*l[1]){ K[k]=(K[k]||0)+1; const e=EX[nm+' '+k]||=[0,0]; e[0]++; e[1]=Math.max(e[1],l[1]); } } } } await new Promise(r=>setTimeout(r,0)); }
              return [N,K,Object.entries(EX).sort((a,b)=>b[1][0]*Math.sqrt(b[1][1])-a[1][0]*Math.sqrt(a[1][1])).slice(0,7).map(([k,v])=>k+' '+v[0]+'次'+(v[1]*100).toFixed(0)+'cm').join(' ｜ ')]; }""",who)
            print(who,r[0],'每千格',' '.join(f'{k}:{v/r[0]*1000:.0f}' for k,v in r[1].items()),'\n    ',r[2],flush=True)
asyncio.run(main())
