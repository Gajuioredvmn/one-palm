"""村裡每個人手上在做的事：各拍八格，手機大小"""
from shot import *
from play import AUTOJS
async def main():
    async with B("game.html?test=1&st=10&nat=1&pr=1.3",w=170,h=230) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; document.querySelector('#ui').style.display='none'; }")
        S=[]
        for k in ('woman',):
            await b.ev("(k)=>{ const p=E.pw[k],c=p.pelvis(),y=(p.bodyYaw()+48)*Math.PI/180; let bs=null,bv=1e9; for(const a of [48,-48,20,-20,80,-80,120]){ const q=(p.bodyYaw()+a)*Math.PI/180,P=[c[0]+Math.sin(q)*2.7,c[1]+.35,c[2]+Math.cos(q)*2.7],v=QQ.clear(P,p.head())+Math.abs(a)*.004; if(v<bv){bv=v;bs=P;} } G.view=()=>({p:bs,t:[c[0],c[1]+.02,c[2]],f:46}); G.vo={k:0}; G.camS=null; window.VW=(s)=>{ const c=p.pelvis(); G.view=()=>({p:[c[0]+(s?1.7:-1.5),c[1]+.55,c[2]+(s?-.15:-1.9)],t:[c[0],c[1]+.3,c[2]-.3],f:44}); G.camS=null; }; }",k); L=[]
            for i in range(18):
                await b.ev(f"()=>VW({1 if i<9 else 0})"); await b.ev("()=>{ E.nor=1; for(let i=0;i<30;i++) tick(1/60); E.nor=0; tick(1/480); E.nor=1; }"); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
            S+=L
        row(S,'/home/claude/wx/r/vil.jpg',9); print(b.err[:2])
asyncio.run(main())
