"""畫面上主角有沒有哪一格忽然不見：python3 gone.py 起點 格數"""
import sys,os; from shot import *
from play import AUTOJS
import shot, numpy as np
if os.environ.get('DIST'): _s=shot.serve; shot.serve=lambda port,d=None:_s(port,'/home/claude/wx/dist')
PG='index.html' if os.environ.get('DIST') else 'game.html'
async def main():
    st,n=sys.argv[1],int(sys.argv[2]); L=[]; bad=0
    async with B(f'{PG}?test=1&st={st}&pr=.8',w=300,h=520) as b:
        await b.ev(AUTOJS); await b.ev('()=>{E.skill=.7;}')
        await b.ev("async()=>{ E.nor=1; for(let i=0;i<60*300;i++){ tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); if(document.body.dataset.m==='roam'&&E.pw.boy.v>2) break; } document.querySelector('#ui').style.display='none'; }"); prev=None
        for i in range(n):
            info=await b.ev("()=>{ const p=E.pw.boy,c=E.cam.position,q=p.pelvis(),t=p.C.cloth.tex; let nn=0; for(let i=0;i<t.length;i++) if(t[i]!==t[i]) nn++; const e=[]; for(let i=0;i<p.r.tex.length;i++) if(p.r.tex[i]!==p.r.tex[i]) nn++; return [document.body.dataset.m,p.C.group.visible,p.on,+p.v.toFixed(2),[c.x,c.y,c.z].map(v=>+v.toFixed(2)),q.map(v=>+v.toFixed(2)),nn,G.fov]; }")
            await b.ev("()=>{ E.nor=0; tick(1e-5); }"); await b.p.wait_for_timeout(int(os.environ.get('WT','30'))); im=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=80))).convert('RGB'); a=np.asarray(im.resize((60,104))).astype(float)
            if prev is not None:
                d=np.abs(a[35:75,18:42]-prev[35:75,18:42]).mean()
                if d>22: bad+=1; print(i,'差',round(d,1),info); L.append(im)
            prev=a; await b.ev("()=>{ E.nor=1; tick(1/30); }")
        print('大變動',bad); 
        if L: row(L[:8],'r/gone.jpg',8)
asyncio.run(main())
