"""打鬥中兩個人的身體有沒有疊在一起：python3 prox.py st 秒"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st,T=sys.argv[1],float(sys.argv[2])
    async with B(f'game.html?test=1&st={st}&pr=1',w=260,h=520) as b:
        await b.ev("()=>{E.skill=.8;}"); await b.ev(AUTOJS)
        r=await b.ev("""async(T)=>{ window.shots=[]; window.lastN=-99; E.nor=1; for(let i=0;i<6000&&!B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); }
          const o={}; let n=0; const seg=(p)=>['pelvis','spine3','head'].map(k=>p.bone(k)); 
          for(let i=0;i<T*30&&B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); n++; for(const u of B.U){ const p=u.pw; if(!p.on||!p.C.group.visible) continue; const P=p.pelvis(); for(const c of QQ.ROCK){ if(c[3]<.35||P[1]-QQ.groundH(P[0],P[2])>c[3]+.9) continue; const d=Math.hypot(P[0]-c[0],P[2]-c[1])-c[2]; if(d<.02){ const k=[u.n||u.d?.n,(p.m?.n||'go'),'障礙',c[0].toFixed(1),c[1].toFixed(1),'r'+c[2].toFixed(2),'h'+c[3]].join(' '); const q=o[k]||=[0,9]; q[0]++; q[1]=Math.min(q[1],d); } } } }
          return n+' 格\\n'+Object.entries(o).sort((a,b)=>b[1][0]-a[1][0]).slice(0,24).map(([k,v])=>v[0]+'格 最近'+v[1].toFixed(2)+' '+k).join('\\n'); }""",T)
        print('st',st,r); import base64; X=await b.ev('()=>window.shots'); L=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).convert('RGB').resize((260,520)) for x in X]
        if L: row(L,f'r/qx{st}.png',9)
asyncio.run(main())
