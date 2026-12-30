import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=7&pr=1',w=200,h=300) as b:
        for n in sys.argv[1:]:
            r=await b.ev("""async (n)=>{ const p=E.pw.f3; p.take('dao',{L:.86,w:.092}); const out=[]; const D=QQ.CLD(n); for(let t=0;t<D;t+=.1){ p.r.gnd=null; p.O={p:[0,0,0],yaw:0}; p.bl=null; p.look=null; p.lk=[0,0]; p.m={n,t,rate:1,mir:false,loop:0,T:9,to:9}; p.solve(-1); const P=p.pelvis(),a=p.tip(1.1),c=p.tip(.3); out.push(t.toFixed(1)+' 骨盆'+P.map(v=>v.toFixed(2))+' 刀尖'+a.map(v=>v.toFixed(2))+' 刀根'+c.map(v=>v.toFixed(2))); } return out.join('\\n'); }""",n); print('==',n); print(r)
asyncio.run(main())
