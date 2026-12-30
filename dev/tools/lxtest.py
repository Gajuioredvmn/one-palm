"""兩腳交叉的動作，從前面過還是後面過比較不會穿：python3 lxtest.py"""
import sys,json; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=5&pr=1',w=300,h=360) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ for(let i=0;i<60;i++){ tick(1/30); await new Promise(r=>setTimeout(r,0)); } }")
        r=await b.ev("""async()=>{ const seen={},out=[]; for(const p of E.L){ if(!p.C||seen[p.C.key]) continue; seen[p.C.key]=1; const X=ST_.cx(-24); p.show(true); if(p.w)p.take(null); for(const n of QQ.CLN()){ if(/^(w_|c_sit)/.test(n)) continue; const T=QQ.CLD(n),S=[]; for(const sg of [0,1,-1]){ LXS[n]=sg; p.jt=p.ts=null; p.put([X,0,-24],0); p.look=null; p.play(n,{t:0,k:0,rate:1,yaw:0}); let sum=0,mx=0,mv=0; for(let t=0;t<Math.min(T,6);t+=1/30){ p.step(1/30,null); const D=p.selfDepth(); for(const k in D) if(/腿|腳/.test(k)&&!/手|臂/.test(k)&&D[k]>.008){ sum+=D[k]; mx=Math.max(mx,D[k]); } const l=p.ts&&p.ts.l; if(l) mv=Math.max(mv,Math.hypot(...l.L),Math.hypot(...l.R)); } S.push([+(sum*100).toFixed(0),+(mx*100).toFixed(1),+(mv*100).toFixed(0)]); } delete LXS[n]; if(S.some(q=>q[0]>3)) out.push([p.C.key,n,...S]); await new Promise(r=>setTimeout(r,0)); } } return JSON.stringify(out); }""")
        A={}
        for k,n,a,b_,c in json.loads(r): q=A.setdefault(n,[[0,0,0] for _ in range(3)]); [ (q[i].__setitem__(0,q[i][0]+v[0]),q[i].__setitem__(1,max(q[i][1],v[1])),q[i].__setitem__(2,max(q[i][2],v[2]))) for i,v in enumerate((a,b_,c))]
        for n,q in sorted(A.items(),key=lambda x:-x[1][0][0]): print(n,'自動',q[0],'＋',q[1],'－',q[2])
asyncio.run(main())
