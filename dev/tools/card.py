import asyncio; from shot import *; from play import AUTOJS
async def main():
    S=[]
    async with B('game.html?test=1&st=7&nat=1&pr=1',w=360,h=700) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; RUN_(MC_('side')); }")
        for i in range(8):
            await b.ev("()=>{ for(let i=0;i<20;i++){ E.nor=i<19?1:0; tick(1/60);} }"); await b.p.wait_for_timeout(330); S.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB').resize((240,467)))
    row(S,'r/card.jpg',8); print(b.err[:2])
asyncio.run(main())
