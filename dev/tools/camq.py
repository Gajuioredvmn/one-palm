"""某一句話的時候鏡頭在哪：python3 camq.py st 台詞"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st,key,outp=sys.argv[1:4]; dl=int(sys.argv[4]) if len(sys.argv)>4 else 20
    async with B(f'game.html?test=1&st={st}&pr=.8',w=390,h=844) as b:
        await b.ev("()=>{E.skill=1;}"); await b.ev(AUTOJS); L=[]
        for k in key.split('|'):
            r=await b.ev("""async([k,dl])=>{ E.nor=1; E.stepSay=1; let hit=0; E.onSay=(n,t)=>{ if(t.includes(k)) hit=1; else E.nx=1; }; for(let i=0;i<40000&&!hit;i++){ if(B.U&&B.on) for(const u of B.U) if(u.side==='f'&&u.hp>9) u.hp=9; if(E.nx){E.next=1;E.nx=0;} tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); } for(let i=0;i<dl;i++) tick(1/30); E.nor=0; tick(1/60); const f=a=>[...a].map(x=>+x.toFixed(2)); const c=E.cam.position; E.next=1; return JSON.stringify([hit,f(c.toArray()),QQ.groundH(c.x,c.z).toFixed(2),f(E.pw.lai?.pelvis()||[]),f(E.pw.boy.pelvis())]); }""",[k,dl]); print(r)
            L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB').resize((260,563)))
        row(L,outp,8)
asyncio.run(main())
