"""有沒有哪一格人算壞了（NaN，人會整個消失）：python3 nan.py 起點 秒"""
import sys,os; from shot import *
from play import AUTOJS
import shot
if os.environ.get('DIST'): _s=shot.serve; shot.serve=lambda port,d=None:_s(port,'/home/claude/wx/dist')
PG='index.html' if os.environ.get('DIST') else 'game.html'
async def main():
    st,T=sys.argv[1],float(sys.argv[2])
    async with B(f'{PG}?test=1&st={st}&pr=.8',w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev('()=>{E.skill=.7;}')
        print(await b.ev("""async(T)=>{ const o=[]; E.nor=1; let n=0,bad=0; const isB=p=>p.r.P.some(v=>!(v[0]+v[1]+v[2]===v[0]+v[1]+v[2]))||p.r.Q.some(v=>!(v[0]+v[1]+v[2]+v[3]===v[0]+v[1]+v[2]+v[3])); const hook=p=>{ if(p.hk) return; p.hk=1; for(const k of ['feet','self_','wpnOut','clearWpn','held','shift','ftG','ftC']){ const f=p[k]; if(!f) continue; p[k]=function(...a){ const b0=isB(this); const r=f.apply(this,a); if(!b0&&isB(this)&&o.length<12) o.push(p.name+' '+(p.m?p.m.n+' '+p.m.t.toFixed(2):'走 v'+p.v.toFixed(2))+' 壞在 '+k+' d='+a[0]+' tl '+JSON.stringify(p.tl)+' ts '+JSON.stringify(p.ts?.l)); return r; }; } }; const t0=G.t; while(G.t<t0+T){ tick(n%6===5?1e-5:1/60); n++; for(const p of E.L) if(p.on&&p.C.group.visible){ hook(p); if(isB(p)){ bad++; if(o.length<12) o.push(p.name+' 這格整個壞掉 '+(p.m?p.m.n:'走')); } const c=p.C.cloth; if(c&&c.P&&c.P.some&&c.P.some(x=>x!==x)){ bad++; if(o.length<12) o.push(p.name+' 布壞掉'); } } if(n%30===0) await new Promise(r=>setTimeout(r,0)); } return '格數 '+n+' 壞 '+bad+'\\n'+o.join('\\n'); }""",T))
asyncio.run(main())
