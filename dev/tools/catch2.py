"""等到某人某動作某項自碰超過多少 → 印狀態＋連拍：python3 catch.py out st 誰 動作 項目 深度"""
import sys,os,json; from shot import *
from play import AUTOJS
async def main():
    out,st,wh,cl,it,dp=sys.argv[1:7]; L=[]
    async with B(f'game.html?test=1&st={st}&pr=1',w=390,h=644) as b:
        await b.ev(AUTOJS); await b.ev('()=>{E.skill=%s;}'%os.environ.get('SK','.7'))
        r=await b.ev("""async([wh,cl,it,dp])=>{ E.nor=1; const H=[]; for(let i=0;i<60*600;i++){ tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); const p=E.pw[wh]; if(!p||!p.on||!p.m) continue; const D=p.selfDepth?p.selfDepth():{}; H.push([p.m.n,+p.m.t.toFixed(2),p.w&&p.w.mode,p.two??p.r.two,+(D[it]||0).toFixed(3),B.on?1:0,p.idle]); if(H.length>12) H.shift(); if(p.m.n===cl&&p.idle!==cl||p.idle!=='l_scared'&&B.on) return H; } return ['沒遇到',H]; }""",[wh,cl,it,float(dp)]); [print(json.dumps(x,ensure_ascii=False)) for x in r]
        for n in range(14):
            u=await b.ev("""([wh,n])=>{ const p=E.pw[wh]; if(n){ E.nor=1; for(let i=0;i<5;i++) tick(1/60); } const c=E.cam.clone(); const q=p.head(),y=(p.bodyYaw()+(n%2?30:-30))*Math.PI/180; c.position.set(q[0]+Math.sin(y)*2.2,q[1]-.1,q[2]+Math.cos(y)*2.2); c.lookAt(q[0],q[1]-.35,q[2]); c.fov=34; c.updateProjectionMatrix(); c.updateMatrixWorld(true); c.matrixWorldInverse.copy(c.matrixWorld).invert(); E.gfx.dof.value.y=0; E.gfx.render(E.sc,c); return E.gfx.r.domElement.toDataURL('image/png'); }""",[wh,n]); L.append(im(u))
        row(L,out,7); print(b.err[-2:])
asyncio.run(main())
