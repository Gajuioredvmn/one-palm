"""抖不抖：python3 jit.py st 秒 [資料夾] → 相鄰兩格方向相反、都超過 1 公分的來回跳動（每千格幾次）"""
import sys,shot; from shot import *
from play import AUTOJS
import os
if len(sys.argv)>3: _s=shot.serve; shot.serve=lambda port,d=None:_s(port,sys.argv[3])
async def main():
    st,sec=sys.argv[1],float(sys.argv[2]); pg='index.html' if len(sys.argv)>3 else 'game.html'
    async with B(f'{pg}?test=1&st={st}&pr=.3',w=160,h=260) as b:
        await b.ev("(s)=>{E.skill=s;}",.35 if st=='3' else .7); await b.ev(AUTOJS)
        await b.ev(os.environ.get('PRE','()=>{}')); print(await b.ev("""async(sec)=>{ E.nor=1; const H=new Map(),K={},EX={}; let n=0; for(let i=0;i<sec*60;i++){ tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack); if(!(E.d>.012)){ H.clear(); continue; } if(G.cutT<.06){ H.clear(); continue; } for(const p of E.L){ if(!p.on||!p.C.group.visible||!p.bone('head')) continue; n++; const Q={}; for(const k of ['pelvis','head','handL','handR','larmL','larmR','shinL','shinR','toeL','toeR']) Q[k]=[...p.bone(k)]; if(p.w&&p.w.p&&p.w.mode!=='drop'&&/pole|dao/.test(p.w.k)) Q.tip=[...p.tip(1)]; for(const k in Q){ const id=p.k+k,h=H.get(id)||[]; h.push(Q[k]); if(h.length>4) h.shift(); H.set(id,h); if(h.length===4){ const v=[0,1,2].map(j=>h[j+1].map((x,c)=>x-h[j][c])), a=[0,1].map(j=>v[j+1].map((x,c)=>x-v[j][c])), l=a.map(x=>Math.hypot(...x)); if(l[0]>.012&&l[1]>.012&&(a[0][0]*a[1][0]+a[0][1]*a[1][1]+a[0][2]*a[1][2])<-.5*l[0]*l[1]){ K[k]=(K[k]||0)+1; const nm=p.name+' '+(p.m?p.m.n:'走')+' '+k; const e=EX[nm]||=[0,0]; e[0]++; e[1]=Math.max(e[1],l[1]); } } } } } return '格 '+n+' 每千格 '+Object.entries(K).map(([k,v])=>k+':'+(v/n*1000).toFixed(1)).join(' ')+'\\n'+Object.entries(EX).sort((a,b)=>b[1][0]-a[1][0]).slice(0,14).map(([k,v])=>k+' '+v[0]+'次 最大'+(v[1]*100).toFixed(1)+'cm').join('\\n'); }""",sec))
asyncio.run(main())
