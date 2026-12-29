"""打鬥中兩個人的身體有沒有疊在一起：python3 prox.py st 秒"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st,T=sys.argv[1],float(sys.argv[2])
    async with B(f'game.html?test=1&st={st}&pr=1',w=260,h=520) as b:
        await b.ev("()=>{E.skill=.8;}"); await b.ev(AUTOJS)
        r=await b.ev("""async(T)=>{ window.shots=[]; window.lastN=-99; E.nor=1; for(let i=0;i<6000&&!B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); }
          const o={}; let n=0; const seg=(p)=>['pelvis','spine3','head'].map(k=>p.bone(k)); 
          for(let i=0;i<T*30&&B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); const U=B.U.filter(u=>u.pw.on&&u.pw.C.group.visible); n++;
            for(let a=0;a<U.length;a++) for(let c=a+1;c<U.length;c++){ const A=seg(U[a].pw),C=seg(U[c].pw); let m=9; for(const x of A) for(const y of C) m=Math.min(m,Math.hypot(x[0]-y[0],x[1]-y[1],x[2]-y[2])); if(m<.2&&window.shots.length<18&&(window.lastK!==U[a].pw.m?.n||n-window.lastN>6)){ window.lastK=U[a].pw.m?.n; window.lastN=n; const sv=E.cam.position.clone(); E.nor=0; tick(1e-5); window.shots.push(document.querySelector('canvas').toDataURL('image/jpeg',.8)); E.nor=1; } if(m<.27){ const k=[U[a].n||U[a].d?.n,U[a].pw.m?.n||(U[a].pw.idling?'idle':'go'),U[c].n||U[c].d?.n,U[c].pw.m?.n||(U[c].pw.idling?'idle':'go')].join(' '); const q=o[k]||=[0,9]; q[0]++; q[1]=Math.min(q[1],m); } } }
          return n+' 格\\n'+Object.entries(o).sort((a,b)=>b[1][0]-a[1][0]).slice(0,24).map(([k,v])=>v[0]+'格 最近'+v[1].toFixed(2)+' '+k).join('\\n'); }""",T)
        print('st',st,r); import base64; X=await b.ev('()=>window.shots'); L=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).convert('RGB').resize((260,520)) for x in X]
        if L: row(L,f'r/px{st}.png',9)
asyncio.run(main())
