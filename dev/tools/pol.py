"""兩手拿扁擔：扁擔軸線離大腿骨多遠（公分，太近＝插進去）"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    async with B(f"game.html?test=1&st={os.environ.get('ST','8')}&pr=.5",w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev('()=>{E.skill=.7;}')
        r=await b.ev("""async()=>{ E.nor=1; const O=[],sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2]; const D=(a,b,c,d)=>{ let m=9; for(let i=0;i<=40;i++) for(let j=0;j<=12;j++){ const p=[0,1,2].map(k=>a[k]+(b[k]-a[k])*i/40-(c[k]+(d[k]-c[k])*j/12)); m=Math.min(m,Math.hypot(...p)); } return m; }; let n=0,bad=0; const K={}; let H=[];
          for(let i=0;i<60*200;i++){ tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); const p=E.pw.lai; if(!p||!p.on||!p.m||!B.on||!p.w||p.w.mode!=='two'||!p.w.p||!p.r.pole) continue; n++; const a=p.tip(-1),c=p.tip(1); let m=9,w=''; for(const s of 'LR'){ const d=D(a,c,p.bone('thigh'+s),p.bone('shin'+s)); if(d<m){m=d;w=s;} } if(m<.075){ bad++; const k=p.m.n+' '+w; const q=K[k]||=[0,9,0]; q[0]++; if(m<q[1]){q[1]=+m.toFixed(3);q[2]=+p.m.t.toFixed(2);} if(H.length<14) H.push([p.m.n,+p.m.t.toFixed(2),+m.toFixed(3),p.wo&&p.wo.map(x=>+x.toFixed(3)),p.busy?1:0]); } if(!B.on&&n>200) break; } return [n,bad,K,H]; }"""); print(r[0],r[1]); [print(k,v) for k,v in r[2].items()]; [print(x) for x in r[3]]; print(b.err[-2:])
asyncio.run(main())
