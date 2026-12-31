"""遊戲裡每一招的身體量法，跟 ref/pose.py 量真人的一樣：python3 gpose.py 誰 [招…]"""
import sys,json,math
from shot import *
from play import AUTOJS
sys.path.insert(0,'/home/claude/ref')
async def main():
    async with B("game.html?test=1&st=5&nat=1&pr=1",w=300,h=500) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; for(let i=0;i<60;i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } }")
        who=sys.argv[1]; r=await b.ev("""async([who,names])=>{ const p=who==='boy'||who==='lai'?E.pw[who]:(await QQ.mkFoe(who,who)).pw; const T=who==='boy'?QQ_ST.PALM:who==='lai'?QQ_ST.POLE:null, o={}; const L=names.length?names:Object.keys(T);
          const sn=()=>{ const g=n=>{const q=p.bone(n);return [q[0],-q[1],q[2],1];}; const w=Array(33).fill([0,0,0,1]); const M={11:'uarmL',12:'uarmR',13:'larmL',14:'larmR',15:'handL',16:'handR',23:'thighL',24:'thighR',25:'shinL',26:'shinR',27:'footL',28:'footR',31:'toeL',32:'toeR'}; for(const k in M) w[k]=g(M[k]); return w; };
          for(const k of L){ const m=T&&T[k]||QQ_ST.move(k); if(!m||!m.n) continue; const R=[]; p.look=null; p.pre=p.palm=null; p.put([QQ.cx?0:p.p[0],0,p.p[2]],0); p.play(m.n,{k:0,t:m.t0,rate:1,to:m.te,yaw:0}); let t=m.t0; const T1=Math.min(m.te||m.tc+.8,m.tc+.6); while(t<T1){ tick(1/60); t=p.m&&p.m.n===m.n?p.m.t:t+1/60; R.push([+(t-m.tc).toFixed(3),sn()]); if(R.length%20===0) await new Promise(r=>setTimeout(r,0)); } o[k]=R; }
          return o; }""",[who,sys.argv[2:]])
        import importlib.util,re
        src=open('/home/claude/ref/pose.py').read(); ns={}; exec("import math\n"+src[src.index('def ang'):src.index('BONE=')],ns); me=ns['meas']
        for k,R in r.items():
            M=[(t,me(dict(w=w))) for t,w in R]; at=lambda x:min(M,key=lambda q:abs(q[0]-x))[1]
            low=min(M,key=lambda q:q[1]['腰高']); print('==',k)
            for n,x in (('蓄',-.30),('中',0),('後',.25)): m=at(x); print('  ',n,' '.join(f'{a}{m[a]}' for a in ('膝L','膝R','步','腰高','傾','轉','肘L','肘R','手高L','手高R','伸L','伸R')))
            ln=[(q[1]['傾'],round(q[0],2)) for q in M]; print('   最彎',max(ln),'最彎>40度的時間',round(sum(1 for a,_ in ln if a>40)/60,2),'秒')
            tw=[q[1]['轉'] for q in M]; print('   腰最低',low[1]['腰高'],'@',round(low[0],2),' 轉腰範圍',min(tw),max(tw),' 起手到打中',round(-R[0][0],2),'秒')
        print(b.err[:2])
asyncio.run(main())
