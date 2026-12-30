import asyncio; from g import *
from PIL import Image
async def go():
    async with GG(390,780) as b:
        await b.ev("()=>{G.joy=[.7,.7];T_(30)}"); await b.full('r/pt1.png'); await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(60);G.qi=6;UI_&&0}") if False else await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(60)}"); await b.full('r/pt2.png'); await b.ev("()=>{G.act='palm';G.press=true;until(()=>G.held>1.5&&G.mode==='charge')}"); await b.full('r/pt3.png'); await b.ev("()=>{G.press=false;until(()=>G.mode==='foe',2000);until(()=>f_.max<9&&f_.t>.5)}"); await b.full('r/pt4.png')
    L=[Image.open(f'/home/claude/wx/r/pt{i}.png').convert('RGB') for i in (1,2,3,4)]; row(L,'r/port.jpg',4)
asyncio.run(go())
