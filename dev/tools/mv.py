"""對手各招在遊戲裡的連圖：以碰到的時刻為 0，取前後幾格。python3 mv.py out resp name,name.."""
import asyncio,sys,json; from g import *
out,resp,names=sys.argv[1:4]; names=names.split(',')
async def go():
    L=[]
    for nm in names:
          async with GG(700,394) as b:
            seq=0
            pass
            await b.ev("(seq)=>{api.reset&&api.reset();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.seen.foe=9;G.seen.red=1;G.force=seq;G.act='rest';until(()=>G.mode==='foe');}",[nm])
            await b.ev("""(resp)=>{window.lk=null;if(!window.auto){const s0=api.step;api.step=d=>{window.auto&&window.auto();s0(d)};} window.auto=()=>{ if(resp==='none')return; const k=f_.max<9&&G.sw1?G.sw1-(G.kind==='smash'?.08:.11):0; if(!k||G.mode!=='foe')return; const x=f_.t-k; if(x>-.10&&x<0&&f_.t>0&&window.lk!==f_.T){window.lk=f_.T;const red=G.kind==='thrust'||G.kind==='smash';G.inp=red?'shan':resp;} }}""",resp)
            print(nm, await b.ev("(nm)=>{const n=until(()=>G.kind===nm&&G.sw1&&f_.t>0&&f_.max<9,1500);return [n,G.sw1,f_.t]}",nm))
            for dt in (-.26,-.13,-.06,0,.07,.22):
                await b.ev("(dt)=>until(()=>f_.t>=G.sw1+dt||f_.T!==f_.T,200)",dt); L.append(await b.shot())
            print(await b.ev("()=>{const n=until(()=>G.mode==='turn',1500);return [n,G.hp,G.fp]}"))
    row(L,f'r/{out}.jpg',6)
asyncio.run(go())
