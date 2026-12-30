import asyncio; from g import *
from PIL import Image
async def go():
    async with GG(844,390) as b:
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[.6,.5];T_(40);G.joy=[0,0];T_(50);G.qi=5;api.step(.001)}"); await b.full('r/f1.png')
        await b.ev("()=>{G.act='palm';G.press=true;until(()=>G.held>2.5&&G.mode==='charge')}"); await b.full('r/f2.png'); await b.ev("()=>{G.press=false;until(()=>G.mode==='strike'&&h_.t>.56,3000);}"); await b.full('r/f3.png')
        await b.ev("()=>{until(()=>G.mode==='chase');until(()=>G.mode==='turn',4000);G.force=['chop','rise'];G.act='rest';until(()=>G.mode==='foe');until(()=>f_.max<9&&f_.t>G.sw1-.18);G.inp='tan';until(()=>G.stop>0);T_(9)}"); await b.full('r/f4.png')
    L=[Image.open(f'/home/claude/wx/r/f{i}.png').convert('RGB') for i in (1,2,3,4)]; row(L,'r/fin.jpg',2)
asyncio.run(go())
