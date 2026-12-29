"""用真的按鈕玩一段：python3 hand.py"""
import sys,json,time; from shot import *
from play import shot_
JS="""()=>{ window.pe=(sel,ty,dx=0,dy=0,id=5)=>{ const e=typeof sel==='string'?document.querySelector(sel):sel, r=e.getBoundingClientRect(); e.dispatchEvent(new PointerEvent(ty,{bubbles:true,cancelable:true,pointerId:id,clientX:r.left+r.width/2+dx,clientY:r.top+r.height/2+dy})); };
 window.adv=async (n,stop)=>{ E.nor=1; for(let i=0;i<n;i++){ if(stop&&stop()) return i; if(document.body.dataset.m==='talk'&&i%10===5) pe('#talkhit','pointerdown'); const op=document.querySelector('#opt button'); if(op&&i%30===29) op.click(); tick(1/30); if(i%4===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } return -1; }; window.snap=()=>{ E.nor=0; tick(1/120); E.nor=1; }; }"""
async def main():
    L=[]
    async with B('game.html?test=1&st=3&pr=1',w=390,h=780) as b:
        async def S(t): await b.ev("()=>snap()"); await b.p.wait_for_timeout(120); L.append(await shot_(b)); print(len(L),t,flush=True)
        await b.ev("()=>{E.auto=null; go(1);}"); await b.ev(JS)
        print('到戰鬥',await b.ev("()=>adv(6000,()=>B.on&&document.body.dataset.cmd)")); await adv(b,.4); await S('輪到我：指令')
        for k,(dx,dy) in enumerate([(0,0),(0,-55),(0,55),(60,-5)]):
            n=await b.ev("()=>adv(3000,()=>!B.on||document.body.dataset.cmd||B.tel&&B.tel.t()<.12)"); st=await b.ev("()=>[B.on,document.body.dataset.cmd||'',!!B.tel]")
            g=0
            while st[0] and not st[1] and g<12:
                g+=1; btn='#dodge' if g%2 else '#guard'; 
                if g==1: await S('圈快收到底')
                await b.ev("(s)=>{pe(s,'pointerdown');}",btn); await b.ev("(s)=>adv(4).then(()=>pe(s,'pointerup'))",btn); print('按',btn,await b.ev("()=>[...document.querySelectorAll('#fw *')].map(e=>e.textContent).join('|')"))
                await b.ev("()=>adv(12)"); await b.ev("()=>adv(3000,()=>!B.on||document.body.dataset.cmd||document.body.dataset.cnt==='1'||B.tel&&B.tel.t()<.12)"); st=await b.ev("()=>[B.on,document.body.dataset.cmd||'',!!B.tel,document.body.dataset.cnt||'']")
                if st[3]=='1': await S('可以還手'); await b.ev("()=>{pe('#cnt','pointerdown');pe('#cnt','pointerup');}"); await b.ev("()=>adv(20)"); await b.ev("()=>adv(3000,()=>!B.on||document.body.dataset.cmd||B.tel&&B.tel.t()<.12)"); st=await b.ev("()=>[B.on,document.body.dataset.cmd||'',!!B.tel]")
            if not st[0]: print('打完了'); break
            await b.ev("()=>{pe('#palm','pointerdown');}"); await b.ev("()=>adv(14)"); await b.ev("([x,y])=>{pe('#palm','pointermove',x,y);}",[dx,dy]); await b.ev("()=>adv(8)")
            if k<3: await S('按住滑 %s,%s %s'%(dx,dy,await b.ev("()=>document.querySelector('#zone').textContent")))
            await b.ev("()=>adv(7)"); await b.ev("()=>{pe('#palm','pointerup');}"); print('出',await b.ev("()=>JSON.stringify(B.act&&{k:B.act.k,z:B.act.z,m:B.act.m,q:B.act.q})"), await b.ev("()=>B.U.map(u=>u.n+Math.round(u.hp)).join(' ')")); await b.ev("()=>adv(24)")
        await b.ev("()=>{B.U.forEach(u=>{if(u.side==='f')u.hp=1;});E.auto=null;}")
        # 物、調息
        await b.ev("()=>adv(3000,()=>!B.on||document.body.dataset.cmd)"); await b.ev("()=>{pe('#b-item','pointerdown');pe('#b-item','pointerup');}"); await b.ev("()=>adv(10)"); await S('包袱')
        await b.ev("()=>{document.querySelector('#bagm button')?.click();}"); await b.ev("()=>adv(60)"); await S('吃東西')
        for p in ('palm','man','bag'):
            await b.ev("(p)=>{document.querySelector('#book').click(); document.querySelector('#menu nav button[data-p='+p+']').click();}",p); await b.ev("()=>adv(20)"); await S('選單 '+p); await b.ev("()=>{document.querySelector('#mx').click();}")
        row(L,'r/hand.png',7); print('錯誤',b.err[-5:])
async def adv(b,s): await b.ev("(n)=>adv(n)",int(s*30))
if __name__=="__main__": asyncio.run(main())
