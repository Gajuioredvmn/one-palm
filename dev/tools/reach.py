import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=4&pr=1',w=200,h=300) as b:
        for n in sys.argv[1:]:
            r=await b.ev("""async (n)=>{ const C=await QQ.pawn('zz','g2',{}); const p=C; p.put([0,0,-30],0); const out=[]; const D=QQ.CLD(n); for(let t=0;t<D;t+=.08){ p.r.gnd=null; p.O={p:[0,0,0],yaw:0}; p.bl=null; p.look=null; p.lk=[0,0]; p.m={n,t,rate:1,mir:false,loop:0,T:9,to:9}; p.solve(-1); const P=p.pelvis(),f=k=>{const q=k==='F'?p.bone('toeR'):k==='G'?p.bone('toeL'):p.palmAt(k); return [(q[2]-P[2]).toFixed(2),(q[0]-P[0]).toFixed(2),q[1].toFixed(2)].join('/')}; out.push(t.toFixed(2)+' z'+P[2].toFixed(2)+' y'+P[1].toFixed(2)+' R'+f('R')+' L'+f('L')+' fR'+f('F')); } return out.join('\\n'); }""",n); print('==',n); print(r)
asyncio.run(main())
