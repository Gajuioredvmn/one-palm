"""某人整段動作量自碰：ST=場 python3 sd.py 誰 動作 起 迄"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    async with B(f"game.html?test=1&st={os.environ.get('ST','3')}&pr=.5",w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; document.body.dataset.m='cine'; }")
        for cl in sys.argv[2].split(','):
            r=await b.ev("""async([wh,cl,a,z])=>{ for(const p of E.L){p.on=false;p.C.group.visible=false;} const p=E.pw[wh]; p.show(true); p.look=null; const X=ST_.cx(-24); p.put([X,0,-24],0); p.rest(1); for(let i=0;i<30;i++) tick(1/60); p.w.mode='two'; p.idle='l_guard'; p.rest(1); for(let i=0;i<40;i++) tick(1/60); p.play(cl,{k:.3,loop:0,to:z}); const K={}; let n=0; for(let i=0;i<60*40&&p.m&&p.m.n===cl&&n<150;i++){ tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); n++; const D=p.selfDepth(); for(const k in D) if(D[k]>.012){ const q=K[k]||=[0,0,0]; q[0]++; if(D[k]>q[1]){ q[1]=+D[k].toFixed(3); q[2]=+p.m.t.toFixed(2); } } } return [n,p.w&&p.w.k,K]; }""",[sys.argv[1],cl,float(sys.argv[3]),float(sys.argv[4])]); print(cl,r[:2]); [print('   ',k,v) for k,v in sorted(r[2].items(),key=lambda x:-x[1][1])]
        print(b.err[-2:])
asyncio.run(main())
