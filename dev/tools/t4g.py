"""對手招式連圖：python3 t4g.py NAME seq resp 't,..'  resp: tan|shan|none"""
import asyncio,sys,json; from g import *
nm,seq,resp,ts=sys.argv[1:5]; seq=json.dumps(seq.split(',')); ts=[float(x) for x in ts.split(',')]; rage=len(sys.argv)>5
async def go():
    async with GG() as b:
        L=[]
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(60);G.seen.foe=9;G.seen.red=1;%s G.force=%s;G.act='rest';until(()=>G.mode==='foe'||G.mode==='rage');}"%('G.fp=70;' if rage else '',seq))
        # 自動反應：監看刀到身前的時間
        await b.ev("""(resp)=>{window.auto=()=>{ if(resp==='none')return; const k=f_.max<9&&G.sw1?G.sw1-(G.kind==='smash'?.08:.11):0; if(!k||G.mode!=='foe')return; const x=f_.t-k; if(x>-.10&&x<0&&f_.t>0&&window.lk!==f_.T){window.lk=f_.T;const red=G.kind==='thrust'||G.kind==='smash';G.inp=red?'shan':resp;} }; const s0=api.step; api.step=(d)=>{auto();s0(d)}; }""",resp)
        t=0; log=[]
        for x in ts:
            n=round((x-t)*60); t=x; await b.ev(f"()=>T_({n})"); L.append(await b.shot()); log.append(await b.ev("()=>G.mode+':'+G.kind+' '+f_.t.toFixed(2)+' hp'+G.hp+' qi'+G.qi"))
        print(log); print(await b.ev("()=>{const n=until(()=>G.mode==='turn',1200);T_(20);return [n,G.mode,G.hp,G.fp,G.qi,G.behind,G.stuck]}")); L.append(await b.shot()); row(L,f'r/{nm}.jpg',4)
asyncio.run(go())
