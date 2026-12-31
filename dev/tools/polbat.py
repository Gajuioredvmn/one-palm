"""實戰裡量老賴的扁擔（跟 poltest 同一把尺）；連續 ≥4 格才算看得到"""
import sys,os,json,shot; from shot import *
if os.environ.get('OLD'): _s=shot.serve; shot.serve=lambda port,d=None:_s(port,'/home/claude/one-palm')
from play import AUTOJS
src=open('poltest.py').read(); i=src.index("const a=p.tip(-1),z=p.tip(1);"); j=src.index("              const w=p.r; for(const s of 'LR')"); BODY=src[i:j].replace("const add=(nm,v)=>{ const o=K[nm]||=[0,0,'']; o[0]++; if(v>o[1]){o[1]=+v.toFixed(3);o[2]=from+'→'+p.m.n+' '+(i/60).toFixed(2)+'/'+k+' #'+q;} };","const add=(nm,v)=>{ if(p.m.n==='l_smash') return; now[nm]=v; };")
async def main():
    async with B(f"{'index' if os.environ.get('OLD') else 'game'}.html?test=1&st={os.environ.get('ST','8')}&pr=.3",w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev('()=>{E.skill=.7;}')
        r=await b.ev("""async(T)=>{ E.nor=1; const K={},RUN={},V=(a,b)=>[0,1,2].map(i=>a[i]-b[i]),D=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2]; let n=0; const seg=(a,b,c,d)=>{ let m=9,mk=0; for(let j=0;j<=10;j++){ const q=[0,1,2].map(k=>c[k]+(d[k]-c[k])*j/10),v=V(b,a),t=Math.max(0,Math.min(1,D(V(q,a),v)/D(v,v))),l=Math.hypot(...[0,1,2].map(k=>a[k]+v[k]*t-q[k])); if(l<m){m=l;mk=j/10;} } return [m,mk]; };
          for(let i=0;i<60*T;i++){ tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); const p=E.pw.lai; if(!p||!p.on||!p.m||!B.on||!p.w||p.w.mode!=='two'||!p.w.p||!p.r.pole) continue; n++; const now={};
"""+BODY+"""
              for(const k of new Set([...Object.keys(now),...Object.keys(RUN)])){ if(now[k]!==undefined){ const o=RUN[k]||=[0,0,p.m.n+'@'+p.m.t.toFixed(2)]; o[0]++; o[1]=Math.max(o[1],now[k]); } else { const o=RUN[k]; if(o&&o[0]>=4){ const q=K[k]||=[0,0,0,'']; q[0]++; q[1]+=o[0]; if(o[1]>q[2]){q[2]=+o[1].toFixed(3);q[3]=o[2]+' '+o[0]+'格';} } delete RUN[k]; } } } return [n,K]; }""",float(os.environ.get('T','300'))); print(os.environ.get('TAG',''),r[0],'（次數、格數、最深）'); [print('  ',k,v) for k,v in r[1].items()]; print(b.err[-2:])
asyncio.run(main())
