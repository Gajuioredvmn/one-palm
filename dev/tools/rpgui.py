"""戰鬥裡的介面：指著部位、看穿弱點、要害的數字、招式、包袱、底細頁、懸賞頁、設定頁"""
import sys,os,json; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B("game.html?test=1&st=7&nat=1&pr=1.6",w=360,h=650) as b:
        async def snap(n=1):
            await b.ev("(n)=>{ E.nor=1; for(let i=0;i<n;i++) tick(1/60); E.nor=0; tick(1/480); E.nor=1; }",n); await b.p.wait_for_timeout(120); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
        await b.ev(AUTOJS); await b.ev("()=>{ const S=S_(); S.known=[...new Set([...S.known,'low','turn','rise','inch'])]; S.items.wine=2; S.items.herb=1; S.fl.board=1; }")
        await b.ev("async()=>{ E.nor=1; for(let i=0;i<8000&&!(B.on&&B.cur&&B.cur.hero&&document.body.dataset.cmd==='boy');i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } E.auto=null; E.autoCounter=null; }")
        await snap(5); await snap(60); 
        P=await b.ev("()=>{ const r=document.querySelector('#palm').getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]; }")
        await b.p.mouse.move(*P); await b.p.mouse.down(); await snap(30); await b.p.mouse.move(P[0],P[1]-70,steps=4); await snap(20); await b.p.mouse.move(P[0],P[1]+70,steps=4); await snap(20)
        await b.p.mouse.move(P[0],P[1]-70,steps=4); await snap(14); await b.p.mouse.up()
        ok=await b.ev("async()=>{ let hit=0; E.mark=n=>{ if(n.startsWith('打到')) hit=1; }; for(let i=0;i<500&&!hit;i++){ tick(1/60); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } return hit; }"); print('打到',ok, await b.ev("()=>JSON.stringify([S_().wk,B.sel&&B.sel.n,B.sel.kind,B.sel.d&&B.sel.d.wk,B.zone])"))
        await b.ev("()=>{ document.getAnimations().forEach(a=>0); }"); await snap(34); await snap(10); await snap(30)
        await b.ev("async()=>{ for(let i=0;i<3000&&!(B.cur&&B.cur.hero&&document.body.dataset.cmd==='boy');i++){ tick(1/60); B.inp=null; if(i%8===0) await new Promise(r=>setTimeout(r,0)); } }"); await snap(100)
        await b.p.mouse.move(*P); await b.p.mouse.down(); await b.p.mouse.move(P[0],P[1]-70,steps=4); await snap(20); await b.p.mouse.move(P[0],P[1]+70,steps=4); await snap(10); await b.ev("()=>{ B.hold=0; }"); 
        for s in ('#b-sk','#b-item'):
            await b.ev("(s)=>{ document.querySelector(s).dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})); document.querySelector(s).dispatchEvent(new PointerEvent('pointerup',{bubbles:true})); document.querySelector(s).click(); }",s); await snap(6)
        print(b.err[-3:]); row(L,sys.argv[1],8)
asyncio.run(main())
