"""走路鏡頭下跑步：背面、側面、正面各幾格"""
import sys; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B('game.html?test=1&st=1&pr=1.5',w=int(__import__('os').environ.get('W','300')),h=int(__import__('os').environ.get('H','560'))) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; window.OU=E.upd; }")
        for a,v in ((180,1.6),(180,4.)):
            for q in range(4):
                await b.ev("""([a,v,q])=>{ E.nor=1; const p=E.pw.boy; if(q===0){ const X=ST_.cx(-36); p.put([X,0,-36],0); p.rest(1); p.go(v,.2); for(let i=0;i<50;i++){ p.vel=[0,v]; p.v=v; p.yaw=0; G.cy=a; E.upd=null; p.p=[p.p[0],QQ.surfH(p.p[0],p.p[2]+v/60),p.p[2]+v/60]; tick(1/60);} } for(let i=0;i<8;i++){ p.vel=[0,v]; p.v=v; p.yaw=0; G.cy=a; p.p=[p.p[0],QQ.surfH(p.p[0],p.p[2]+v/60),p.p[2]+v/60]; if(i===7) E.nor=0; tick(1/60);} }""",[a,v,q]); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
        row([x.crop((int(x.width*.2),int(x.height*.22),int(x.width*.8),int(x.height*.95))) for x in L],sys.argv[1],8); print(b.err[-2:])
asyncio.run(main())
