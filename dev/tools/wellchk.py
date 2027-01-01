"""打水一整輪每 1/30 秒量一次：手臂、腿、身體跟把手、轆轤、桶、井圈、地上的桶有沒有碰進去；手掌有沒有貼在該貼的地方"""
from shot import *
from play import AUTOJS
async def main():
    async with B("game.html?test=1&st=10&nat=1&pr=1",w=170,h=230) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; }")
        r=await b.ev("""async()=>{ const p=E.pw.man,c=WELL_.c,sub=(a,b)=>a.map((v,i)=>v-b[i]),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],len=a=>Math.hypot(...a),B=n=>sub(p.bone(n),c);
          const seg=(a,b,q,d)=>{ let m=1e9; for(let i=0;i<=12;i++) for(let j=0;j<=12;j++){ const u=i/12,v=j/12,x=a.map((w,k)=>w+(b[k]-w)*u-q[k]-(d[k]-q[k])*v); m=Math.min(m,len(x)); } return m; };
          G.view=()=>({p:[c[0]+2.2,c[1]+1.5,c[2]+1.9],t:[c[0],c[1]+.7,c[2]+.4],f:46}); G.vo={k:0}; G.camS=null; p.ps.t=0; const T=26,ov={},H=[]; for(let i=0;i<60;i++) tick(1/60); p.ps.t=0; let la=null,lv=0; const jk=[];
          for(let i=0;i<T*30;i++){ tick(1/30); const o=WELL_.at, S={RU:[B('uarmR'),B('larmR'),.042],RF:[B('larmR'),B('handR'),.034],LU:[B('uarmL'),B('larmL'),.042],LF:[B('larmL'),B('handL'),.034],TO:[B('pelvis'.length?'spine1':''),B('spine3'),.115],TR:[B('thighR'),B('shinR'),.065],TL:[B('thighL'),B('shinL'),.065],SR:[B('shinR'),B('footR'),.045],SL:[B('shinL'),B('footL'),.045],HD:[B('head'),B('head').map((v,k)=>v+(k===1?.09:0)),.095]};
            const g0=[.27,o.grip[1],o.grip[2]],g1=[.47,o.grip[1],o.grip[2]],ax=[.252,1,.16],a1=[.252,o.grip[1],o.grip[2]]; const down=[Math.sin(o.tau*Math.PI/180),-Math.cos(o.tau*Math.PI/180),0], bk0=o.b.map((v,k)=>v+down[k]*.13), bk1=o.b.map((v,k)=>v+down[k]*.26);
            const O={把手:[g0,g1,.019],曲臂:[ax,a1,.011],轆轤:[[-.60,1,.16],[.17,1,.16],.104]}; const R_={}; if(o.b[1]>.0) O.桶=[bk0,bk1,.158]; O.地桶=[[-.585,0,.87],[-.585,.29,.87],.17];
            for(const n in S) for(const m in O){ if(m==='把手'&&(n==='RF')&&(o.k==='wind'||o.k==='rest'||(o.k==='take'&&o.u>.2)||o.k==='shake'||(o.k==='carry'&&o.u<.25)||(o.k==='low'&&o.u<.22))) continue; if((m==='桶')&&(n==='LF'||n==='RF')&&o.k==='pour') continue; const d=seg(S[n][0],S[n][1],O[m][0],O[m][1])-S[n][2]-O[m][2]; if(d<-.006){ const k=n+'×'+m; const e=ov[k]||={n:0,min:0}; e.n++; if(d<e.min){ e.min=+d.toFixed(3); e.at=o.k+o.u.toFixed(2); } (e.r||={})[o.k]=(e.r?.[o.k]||0)+1; } }
            for(const s of 'LR'){ const q=B('foot'+s),t=B('toe'+s); const r=Math.hypot(t[0],t[2]); if(r<.585){ const e=ov['腳'+s+'×井圈']||={n:0,min:9}; e.n++; e.min=Math.min(e.min,+r.toFixed(3)); } for(const m of ['shin']){ const z=B(m+s); const r2=Math.hypot(z[0],z[2]); if(z[1]<.4&&r2<.6){ const e=ov['小腿'+s+'×井圈']||={n:0,min:9}; e.n++; e.min=Math.min(e.min,+r2.toFixed(3)); } } }
            const v=['handR','handL','head','pelvis'].map(n=>{try{return B(n)}catch(e){return [0,0,0]}}); if(la){ const w=v.map((q,k)=>len(sub(q,la[k]))*30); if(lv) w.forEach((x,k)=>{ if(Math.abs(x-lv[k])>1.1) jk.push(['手右','手左','頭','腰'][k]+' '+o.k+o.u.toFixed(2)+' '+lv[k].toFixed(1)+'→'+x.toFixed(1)); }); lv=w; } la=v;
            if(i%30===0) await new Promise(r=>setTimeout(r,0)); }
          return {ov,jk}; }""")
        for k,v in r['ov'].items(): print(k,v)
        print('突然變速',len(r['jk']),r['jk'][:14]); print(b.err[:3])
asyncio.run(main())
