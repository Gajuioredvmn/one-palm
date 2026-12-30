"""誰被推多少：python3 pushlog.py st 秒"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st,sec=sys.argv[1],float(sys.argv[2])
    async with B(f'game.html?test=1&st={st}&pr=.3',w=160,h=260) as b:
        await b.ev("(s)=>{E.skill=s;}",.35 if st=='3' else .7); await b.ev(AUTOJS)
        print(await b.ev("""async(sec)=>{ E.nor=1; const cur=new Map(),done=[]; let fr=0; for(const p of E.L){ const o=p.shift.bind(p); p.shift=(x,z)=>{ const c=cur.get(p)||{x:0,z:0,n:0,t0:G.t,k:(p.m?p.m.n:'走'),w:B.U?.filter(u=>u.pw!==p&&u.pw.m).map(u=>[u.pw.name+':'+u.pw.m.n+'@'+u.pw.m.t.toFixed(2),Math.hypot(u.pw.pelvis()[0]-p.pelvis()[0],u.pw.pelvis()[2]-p.pelvis()[2])]).sort((a,b)=>a[1]-b[1])[0]}; c.x+=x; c.z+=z; c.n++; c.f=fr; c.kt=p.m?.t; cur.set(p,c); o(x,z); }; } for(let i=0;i<sec*60;i++){ fr=i; tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack); for(const [p,c] of cur) if(i-c.f>12){ done.push([Math.hypot(c.x,c.z),p.name,c.k,c.n,c.w&&c.w[0]+' 距'+c.w[1].toFixed(2),c.t0.toFixed(1)]); cur.delete(p); } } done.sort((a,b)=>b[0]-a[0]); return '次數 '+done.length+'\\n'+done.slice(0,40).map(q=>(q[0]*100).toFixed(1)+'cm '+q.slice(1).join(' ')).join('\\n'); }""",sec))
asyncio.run(main())
