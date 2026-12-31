"""打鬥裡實際打出來的身體：手肘有沒有伸開、步子多大。python3 gposeb.py st 秒"""
import sys,json,math
from shot import *
from play import AUTOJS
async def main():
    st,sec=int(sys.argv[1]),float(sys.argv[2])
    async with B(f"game.html?test=1&st={st}&nat=1&pr=1",w=300,h=500) as b:
        await b.ev(AUTOJS); r=await b.ev("""async([sec])=>{ E.nor=1; S_().known=[...new Set([...S_().known,'side','duck','chop','inch','low','turn','rise','spin','stomp','drunk'])]; const K={}; for(const k in QQ_ST.PALM) K[QQ_ST.PALM[k].n]=k; const o=[]; const p=E.pw.boy;
          const M={11:'uarmL',12:'uarmR',13:'larmL',14:'larmR',15:'handL',16:'handR',23:'thighL',24:'thighR',25:'shinL',26:'shinR',27:'footL',28:'footR',31:'toeL',32:'toeR'}; const sn=()=>{ const w=Array(33).fill([0,0,0,1]); for(const k in M){ const q=p.bone(M[k]); w[k]=[+q[0].toFixed(3),-(+q[1].toFixed(3)),+q[2].toFixed(3),1]; } return w; };
          let cur=null; for(let i=0;i<sec*60;i++){ tick(1/60); if(i%10===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; const m=p.m; if(B.on&&m&&K[m.n]){ const d=QQ_ST.PALM[K[m.n]]; const x=m.t-d.tc; if(x>-.35&&x<.45){ if(!cur||cur.m!==m){ cur={m,k:K[m.n],R:[]}; o.push(cur); } cur.R.push([+x.toFixed(3),sn()]); } } } return o.map(c=>({k:c.k,R:c.R})); }""",[sec])
        src=open('/home/claude/ref/pose.py').read(); ns={}; exec("import math\n"+src[src.index('def ang'):src.index('BONE=')],ns); me=ns['meas']; from collections import defaultdict; G=defaultdict(list)
        for c in r:
            M=[(t,me(dict(w=w))) for t,w in c['R']]
            if M[-1][0]<.1: continue
            at=lambda x:min(M,key=lambda q:abs(q[0]-x))[1]; G[c['k']].append((at(-.3)['肘R'],at(0)['肘R'],max(m['肘R'] for t,m in M if t>=0),at(0)['步'],at(0)['腰高'],at(0)['膝L'],at(0)['膝R'],at(0)['肘L'],at(0)['手高L']))
        print('招　次　肘(蓄/中/送到底)　步　腰高　膝L 膝R　左肘 左手高')
        for k,L in G.items(): print(k,len(L),*[round(sum(x[i] for x in L)/len(L),2 if i in(3,4,8) else 0) for i in range(9)])
        print(b.err[:2])
asyncio.run(main())
