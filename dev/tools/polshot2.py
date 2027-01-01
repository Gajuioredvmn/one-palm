"""抓老賴扁擔/手在背後的那幾格，拍照（前/側/後）"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    st=os.environ.get('ST','8'); T=float(os.environ.get('T','120')); want=os.environ.get('W','l_guard'); MX=int(os.environ.get('MX','4'))
    async with B(f"game.html?test=1&st={st}&pr=1",w=360,h=420) as b:
        await b.ev(AUTOJS); await b.ev('()=>{E.skill=.7;}')
        n=0; L=[]; last=-9
        for k in range(int(T*60/4)):
            r=await b.ev("""(W)=>{ E.nor=1; for(let i=0;i<4;i++){ tick(1/60); const p=E.pw.lai; if(!p||!p.on||!p.m||!B.on||!p.w||p.w.mode!=='two'||!p.w.p||!p.r.pole||!(p.m.n==="l_low"||p.m.n==="l_up"||p.m.n==="l_butt")) continue; const pv=p.pelvis(),ch=p.bone('spine3'),y=p.bodyYaw()*Math.PI/180,f=[Math.sin(y),Math.cos(y)],fr=q=>(q[0]-pv[0])*f[0]+(q[2]-pv[2])*f[1],rt=q=>(q[0]-pv[0])*f[1]-(q[2]-pv[2])*f[0]; const a=p.tip(-1),c=p.tip(1); let bx=9,bf=0; for(let j=0;j<=40;j++){ const q=[0,1,2].map(k=>a[k]+(c[k]-a[k])*j/40); if(q[1]<pv[1]-.35||q[1]>ch[1]+.1) continue; const x=Math.abs(rt(q)); if(x<bx){bx=x;bf=fr(q);} } const L=p.bone('handL'),R=p.bone('handR'); const bad=(bx<.12&&bf<0)||(fr(L)<-.10&&Math.abs(rt(L))<.16)||(fr(R)<-.10&&Math.abs(rt(R))<.16); if(bad) return {n:p.m.n,t:+p.m.t.toFixed(2),pv,y:p.bodyYaw(),bf:+bf.toFixed(2),L:+fr(L).toFixed(2),R:+fr(R).toFixed(2),bl:!!p.bl,tot:p.wo&&p.wo.map(x=>+x.toFixed(2))}; } return null; }""",want)
            if not r: continue
            if k-last<6: continue
            last=k; print(n,r)
            for a in (0,90,180):
                u=await b.ev("""([p,y,a])=>{ const t=(y+a)*Math.PI/180,c=E.cam.clone(); c.position.set(p[0]+Math.sin(t)*2.8,p[1]+.35,p[2]+Math.cos(t)*2.8); c.lookAt(p[0],p[1]+.1,p[2]); c.fov=40; c.aspect=360/420; c.updateProjectionMatrix(); c.updateMatrixWorld(true); c.matrixWorldInverse.copy(c.matrixWorld).invert(); E.gfx.dof.value.y=0; E.gfx.render(E.sc,c); return E.gfx.r.domElement.toDataURL('image/png'); }""",[r['pv'],r['y'],a]); L.append(im(u))
            n+=1
            if n>=MX: break
        L and row(L,f'r/ps_{want}.jpg',6); print(b.err[-2:])
asyncio.run(main())
