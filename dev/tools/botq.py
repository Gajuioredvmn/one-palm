"""自動對打：python3 bot.py 場數 技術(0~1)。檢查卡住、壞數字、穿模、手腕、站進竹子"""
import asyncio,sys; from g import *
N=int(sys.argv[1]); SK=float(sys.argv[2]); S0=int(sys.argv[3]) if len(sys.argv)>3 else 1
BOT="""([seed,sk])=>{ let a=seed*7919+13; const R=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
 const D={modes:{},worst:{},n:0,acts:{},nan:0,stuck:''}; let last='',lt=0,plan=null,tm=0,lkT=null,maxT=0; const up=(k,v,i)=>{ if(!(k in D.worst)||v>D.worst[k][0]) D.worst[k]=[+v.toFixed(3),i]; };
 const segd=(p,a,b)=>{const d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],l=d[0]*d[0]+d[1]*d[1]+d[2]*d[2],t=Math.max(0,Math.min(1,((p[0]-a[0])*d[0]+(p[1]-a[1])*d[1]+(p[2]-a[2])*d[2])/l));return Math.hypot(p[0]-a[0]-d[0]*t,p[1]-a[1]-d[1]*t,p[2]-a[2]-d[2]*t);};
 G.joy=[0,1]; const t0=performance.now();
 while(D.n++<60*600){ const m=G.mode; if(m!==last){ D.modes[m]=(D.modes[m]||0)+1; maxT=Math.max(maxT,lt); if(lt>60*14&&last!=='roam'&&last!=='won'&&last!=='turn') D.stuck+=last+':'+(lt/60).toFixed(1)+' '; last=m; lt=0; plan=null; } lt++; if(lt>60*30){D.stuck+='卡在'+m+' '+G.kind+' f'+f_.t.toFixed(2)+' h'+h_.t.toFixed(2);break;}
  if(m==='win'||m==='lose'){ if(lt>200) break; }
  if(m==='roam'){ const z=h_.O.p[2]; let dx=PX(z+2.5)-h_.O.p[0],dz=2.5; const w=Math.atan2(dx,dz)-G.cy/57.29578; G.joy=[-Math.sin(w),Math.cos(w)]; if(document.body.classList.contains('usable')) G.inp='use'; } if(m==='note'&&lt%70===69) G.inp='use';
  if(m==='turn'){ if(!plan){plan={t:20+R()*90,a:R()*6.28,w:null};const o=['palm1'];if(G.qi>=1)o.push('chain');if(G.qi>=2)o.push('palm2');if(G.qi>=3)o.push('sword');if(G.qi>=4)o.push('palm3','palm3');if(G.qi<2)o.push('rest');plan.w=o[Math.floor(R()*o.length)];} G.joy=lt<plan.t?[Math.cos(plan.a),Math.sin(plan.a)]:[0,0]; if(lt>plan.t+8){ G.act=plan.w.startsWith('palm')?'palm':plan.w; D.acts[plan.w]=(D.acts[plan.w]||0)+1; G.press=plan.w!=='palm1'||R()<.5; plan.lv=plan.w.startsWith('palm')?+plan.w[4]:0; G.botLv=plan.lv; } }
  else if(m!=='roam') G.joy=[0,0];
  if(m==='charge'&&G.press){ const g=[0,.55,1.55,2.55][G.botLv||1]+(R()<sk?0:.2*(R()-.5)); if(G.held>=g) G.press=false; }
  if(m==='chase'&&lt===20&&R()<.8) G.inp='chase';
  if(m==='chain'&&h_.max===2.5){ for(const tb of [.42,.82,1.42]) if(Math.abs(h_.t-tb+.04)<.009&&R()<sk) G.inp='tap'; }
  if(m==='draw'&&lt>60&&R()<.03) G.inp='tap';
  if(m==='foe'){ if(G.aim&&G.aim.k==='rip'){ if(R()<sk*.15) G.inp='tan'; } else if(G.t0&&f_.max<9){ const sm=G.kind==='smash',x=f_.t-G.t0-(sm?-.055:0); if(sm){ if(lkT!==f_.T&&x>-.5&&x<-.3){ lkT=f_.T; D._w=R()<sk?(R()<.5?'hold':'shan'):(R()<.5?'tap':'none'); if(D._w==='hold'){G.inp='tan';G.dnT=1;} if(D._w==='tap'){G.inp='tan';G.dnT=1;setTimeout(()=>0);} } if(D._w==='hold'&&G.dnT&&x>-.08+(R()-.5)*.1*(1-sk)){G.dnT=0;G.upT=1;D._w='';} if(D._w==='tap'&&x>-.25){G.dnT=0;G.upT=1;D._w='';} if(D._w==='shan'&&x>-.2){G.inp='shan';D._w='';} } else { if(lkT!==f_.T&&x>-.2&&x<0){ lkT=f_.T; D._w=R()<sk?(G.kind==='thrust'?'shan':R()<.7?'tan':'shan'):(R()<.35?'tan':R()<.5?'shan':'none'); D._x=(D._w==='tan'?-.07:-.17)+(R()-.5)*.22*(1-sk); } if((D._w==='tan'||D._w==='shan')&&x>=D._x){ if(D._w==='shan'&&R()<.4){G.dnS=1;} G.inp=D._w; D._w=''; } } } if(G.dnS&&R()<.03) G.dnS=0; } else { G.dnS=G.dnT=0; }
  api.step(1/60); const tag=m+'/'+(m==='foe'?G.kind+'@'+f_.t.toFixed(2):'')+' '+(D.n/60).toFixed(1)+'s h'+h_.t.toFixed(2);
  if(D.n%2===0){ const hp=H.rig.get('pelvis'),fp=F.rig.get('pelvis'); if([...hp,...fp,...H.rig.get('handR'),...F.rig.get('handL')].some(v=>!(Math.abs(v)<200))){D.nan++;D.stuck+='壞數字@'+tag;break;}
   for(const [n,c] of [['主',H],['敵',F]]) for(const s of ['L','R']) { const i=c.rig.info; if(!(h_.b||f_.b)) up(n+'腿超伸'+s,i['s'+s],tag); }
   // 刀刃穿過主角
   if(!G.saber&&!G.lay){ const a=api.blade(0),b=api.blade(1); for(const [bn,r] of [['head',.095],['spine3',.12],['spine2',.12],['pelvis',.12]]){ const p=H.rig.get(bn),q=[p[0],p[1]+(bn==='head'?.08:.02),p[2]]; const d=r-segd(q,a,b); up('刀進主角'+(G.stop>0||/chop|sweep|thrust|rise|smash/.test(G.kind)&&m==='foe'?'(交手)':'(平時)'),d,tag+bn); } }
   // 兩人身體重疊
   { let d=9; for(const a of ['pelvis','spine2','head']) for(const b of ['pelvis','spine2','head']) { const p=H.rig.get(a),q=F.rig.get(b); d=Math.min(d,Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2])); } up('兩人太近',.30-d,tag); }
   // 站進竹子
   for(const [n,c,o] of [['主',H,h_],['敵',F,f_]]) for(const k of ['pelvis','spine2']) { const p=c.rig.get(k); for(const u of api.near(p[0],p[2],.4)) if(!u[9]&&!(G.broken.has(u[7])&&p[1]>1.45+groundH_(u[0],u[1]))) up(n+'進竹子',.12+u[8]-Math.hypot(u[0]-p[0],u[1]-p[2]),tag+k); }
   // 腳滑：著地的腳在動
   for(const [n,c] of [['主',H],['敵',F]]) for(const s of ['L','R']) { const p=c.rig.get('foot'+s),k=n+s,o=(D['_'+k]||0); const g=groundH_(p[0],p[2]); if(o&&p[1]-g<.125&&o[1]-o[3]<.125&&G.ts>.9){ const v=Math.hypot(p[0]-o[0],p[2]-o[2])/(o[4]||1); const t=(D['s'+n]||(D['s'+n]=[0,0])); if(v<8){t[0]+=v;t[1]++;} if(v>2.4&&!/strike|hit|cut|leap/.test(m)) up(n+'腳滑m/s',v,tag+s); } D['_'+k]=[...p,g,0]; D['_'+k][4]=G.d*2; } }
 }
 for(const k in D) if(k[0]==='_') delete D[k]; D.ps=G.ps; D.sec=+(D.n/60).toFixed(0); D.ms=+((performance.now()-t0)/D.n).toFixed(2); D.end=G.mode; D.hp=G.hp; D.fp=G.fp; D.poles=G.br.length; D.maxT=+(maxT/60).toFixed(1); return JSON.stringify(D); }"""
async def go():
    async with B('index.html?test=1&map=1&pr=1',200,430) as b:
        await b.ev(JS)
        await b.ev("async()=>{await CF_('f2');await CF_('f3');QS_.got=1;QS_.i=%d;api.reset(false);G.co.next();}"%(int(sys.argv[4]) if len(sys.argv)>4 else 0))
        for i in range(N):
            r=await b.ev(BOT,[i+S0,SK]); print(i,r); print('關',await b.ev("()=>JSON.stringify(QS_)")); await b.ev("()=>{api.reset(false);G.seen={walk:1,turn:1,foe:%d,red:1};G.co.next();}"%(5 if i%2 else 0))
if __name__=="__main__": asyncio.run(go())
