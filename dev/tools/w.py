import asyncio; from g import *
async def go():
    async with GG(844,390) as b:
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(60)}"); await b.ev("()=>{api.render();const st=document.createElement('style');st.textContent='*{animation-delay:-.35s!important;animation-play-state:paused!important}';document.head.append(st);api.ui.word('彈',[0,2.1,.6],'big');api.ui.num(54,[0,2.3,2.6],'恰好');api.ui.num(13,[-.4,1.9,-2.5],'中刀','me');api.camera(.001);}"); await b.p.screenshot(path='r/w.png')
asyncio.run(go())
