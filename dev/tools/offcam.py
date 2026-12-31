"""被打飛的人在鏡頭後面，動作有沒有繼續走完"""
import sys,shot; from shot import *
_s=shot.serve; shot.serve=lambda port,d=None:_s(port,sys.argv[1])
from play import AUTOJS
async def main():
    async with B('index.html?test=1&st=6&pr=1',w=300,h=600) as b:
        await b.ev(AUTOJS); print(await b.ev("""async()=>{ for(let s=3;s<8;s++) await need(s); E.nor=1; E.auto=null; E.tasks.length=0; for(let i=0;i<10;i++) tick(1/30); E.tasks.length=0; E.upd=null; const f=(await QQ.mkFoe('t1','t1')).pw; f.show(true); const X=ST_.cx(20); f.put([X,0,20],0); f.busy=0; const g=QQ.groundH(X,20); G.view=()=>({p:[X,g+1.5,28],t:[X,g+1.2,40],f:50}); G.vo={k:0}; G.camS=null; tick(1/60); f.play('r_fly',{k:.1,t:0}); const a=f.m.t; for(let i=0;i<60;i++) tick(1/30); return [a,f.m&&f.m.n,f.m&&f.m.t,f.C.group.visible]; }"""))
asyncio.run(main())
