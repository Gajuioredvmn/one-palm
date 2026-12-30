"""鏡頭有沒有貼到人身上：python3 camprox.py st 秒 [門檻]"""
import sys,base64; from shot import *
from play import AUTOJS
async def main():
    st,T,th=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]) if len(sys.argv)>3 else .34
    async with B(f'game.html?test=1&st={st}&pr=1',w=260,h=520) as b:
        await b.ev("()=>{E.skill=.8;}"); await b.ev(AUTOJS)
        r=await b.ev("""async([T,TH])=>{ window.shots=[]; let lastN=-99; E.nor=1; const o={}; let n=0,nb=0; let src=''; const oc=E.onCut; E.onCut=(f,q)=>{ oc?.(f,q); src=(new Error().stack.split('\\n').slice(3,6).map(x=>x.trim().split(' ')[1]).join('<')); };
          for(let i=0;i<6000&&!B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } for(let i=0;i<T*30;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); n++; const c=E.cam, p=[c.position.x,c.position.y,c.position.z]; const q=E.nearBody(p,1); if(q&&q.d<TH){ nb++; const k=src+' '+q.n+' '+document.body.dataset.m; const z=o[k]||=[0,9]; z[0]++; z[1]=Math.min(z[1],q.d); if(shots.length<27&&n-lastN>12){ lastN=n; E.nor=0; tick(1e-5); shots.push(document.querySelector('canvas').toDataURL('image/jpeg',.8)); E.nor=1; } } if(E.err) return String(E.err.stack); }
          return nb+'/'+n+' 格\\n'+Object.entries(o).sort((a,b)=>b[1][0]-a[1][0]).slice(0,30).map(([k,v])=>v[0]+'格 最近'+v[1].toFixed(2)+' '+k).join('\\n'); }""",[T,th])
        print('st',st,r); X=await b.ev('()=>window.shots'); L=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).convert('RGB').resize((260,520)) for x in X]
        if L: row(L,f'r/cp{st}.jpg',9)
asyncio.run(main())
