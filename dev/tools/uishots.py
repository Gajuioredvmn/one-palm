"""各種畫面在不同手機大小長怎樣：python3 uishots.py → r/ui_{寬}x{高}.jpg（走路、裝備、設定、歇一下、按返回、斷線、直放提示）"""
import sys; from shot import *
from play import AUTOJS
async def main():
    for w,h in [tuple(map(int,a.split('x'))) for a in (sys.argv[1:] or ['390x844','360x640','844x390'])]:
        L=[]
        async with B(f'game.html?test=1&st=5&pr=1',w=w,h=h) as b:
            async def snap(): await b.ev("()=>{ E.nor=0; tick(1/60); }"); await b.p.wait_for_timeout(150); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
            await b.ev(AUTOJS); await b.ev("()=>{ E.autoRoam=()=>{G.joy=[0,0];}; }")
            await b.ev("async()=>{ E.nor=1; let k=0; for(let i=0;i<30000&&k<40;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }"); await snap()
            await b.ev("()=>{ E.nor=1; H_.menu(1); for(let i=0;i<20;i++) tick(1/30); }"); await snap()
            for pg in await b.ev("()=>[...document.querySelectorAll('#gnav [data-p]')].map(e=>e.dataset.p)"):
                await b.ev("(p)=>{ E.nor=1; document.querySelector('#gnav [data-p='+p+']').click(); for(let i=0;i<30;i++) tick(1/30); }",pg); await snap()
            await b.ev("()=>{ E.nor=1; H_.menu(0); for(let i=0;i<20;i++) tick(1/30); document.querySelector('#rest').classList.add('on'); }"); await snap()
            await b.ev("()=>{ document.querySelector('#rest').classList.remove('on'); const n=document.querySelector('#note'); n.textContent='再按一次返回，就離開遊戲'; n.classList.add('on'); }"); await snap()
            await b.ev("()=>{ document.querySelector('#note').classList.remove('on'); const n=document.querySelector('#net'); if(n){ n.classList.add('on'); } }"); await snap()
            print(w,h,len(L),b.err[-2:])
        row([i.resize((int(i.width*(.62 if w<h else .5)),int(i.height*(.62 if w<h else .5)))) for i in L],f'r/ui_{w}x{h}.jpg',8 if w<h else 4)
asyncio.run(main())
