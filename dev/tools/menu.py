import sys,json; from shot import *
from play import shot_
from hand import JS
async def main():
    L=[]
    async with B('game.html?test=1&st=5&pr=1',w=390,h=780) as b:
        async def S(t): await b.ev("()=>snap()"); await b.p.wait_for_timeout(120); L.append(await shot_(b)); print(len(L),t,flush=True)
        await b.ev("()=>{E.auto=null; const S=S_(); S.lv=3; S.exp=20; S.hits=9; S.items={bun:2,tea:1}; go(1);}"); await b.ev(JS); await b.ev("()=>adv(400,()=>document.body.dataset.m==='roam')")
        await b.ev("()=>adv(30)"); await S('走')
        for p in ('palm','man','bag'):
            await b.ev("(p)=>{ if(!document.querySelector('#menu').classList.contains('on')) document.querySelector('#book').click(); document.querySelector('#menu nav button[data-p='+p+']').click();}",p); await S('選單 '+p)
        await b.ev("()=>{document.querySelector('#mx').click();}"); z0=await b.ev("()=>E.pw.boy.pelvis()")
        await b.ev("()=>{pe('#c','pointerdown',-110,220,7);pe('#c','pointermove',-110,150,7);}"); await b.ev("()=>adv(45)"); await S('搖桿往前'); print(z0,await b.ev("()=>E.pw.boy.pelvis()"))
        await b.ev("()=>{pe('#c','pointerup',-110,150,7);pe('#c','pointerdown',100,-100,8);pe('#c','pointermove',20,-100,8);}"); await b.ev("()=>adv(10)"); await b.ev("()=>{pe('#c','pointerup',20,-100,8);}"); await S('轉鏡頭')
        row(L,'r/menu.png',7); print('錯誤',b.err[-5:])
asyncio.run(main())
