import asyncio,sys; from g import *
async def go():
    async with GG() as b:
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70)}"); L=[await b.shot()]
        await b.ev("()=>{G.joy=[1,.35];T_(75);G.joy=[0,0];T_(30)}"); L.append(await b.shot()); await b.full('r/pg1.png')
        for seq,inp in ((['chop'],'tan'),(['sweep'],'tan'),(['thrust'],'shan'),(['chop'],None)):
            await b.ev(f"()=>{{G.force={seq};G.seen.foe=9;G.act='rest';until(()=>G.mode==='foe');until(()=>f_.T&&f_.t>.3&&!f_.run&&G.kind==='{seq[0]}'&&f_.max<9);}}"); L.append(await b.shot())
            tI={'chop':.75,'sweep':.65,'thrust':.94}[seq[0]]
            if inp: await b.ev(f"()=>{{until(()=>f_.t>{tI}-{.09 if inp=='tan' else .16});G.inp='{inp}';}}")
            await b.ev(f"()=>until(()=>f_.t>={tI}-.02||G.stop>0,200)"); L.append(await b.shot()); await b.ev("()=>T_(7)"); L.append(await b.shot()); await b.ev("()=>T_(16)"); L.append(await b.shot()); await b.ev("()=>T_(22)"); L.append(await b.shot())
            print(seq,await b.ev("()=>{const n=until(()=>G.mode==='turn',900);T_(20);return [n,G.mode,G.hp,G.qi,G.behind]}"))
        L.append(await b.shot()); row(L,'r/m2.jpg',5)
asyncio.run(go())
