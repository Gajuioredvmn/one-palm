"""導演檢查：python3 dir.py NAME LEVEL "t0,t1,..." WxH [rep|cam=x,y,z,tx,ty,tz,fov[;...]] [eval=js]   負數＝蓄力秒數"""
import sys,asyncio; from shot import *
name,lv,ts,wh=sys.argv[1:5]; X=sys.argv[5:]; rep='rep' in X; cams=[[float(v) for v in c.split(',')] for x in X if x.startswith('cam=') for c in x[4:].split(';')]; ex=[x[5:] for x in X if x.startswith('eval=')]; cols=[int(x[5:]) for x in X if x.startswith('cols=')]; ts=[float(x) for x in ts.split(',')]; w,h=map(int,wh.split('x'))
async def go():
    async with B('index.html?test=1',w,h) as b:
        f=await b.ev('window.fail')
        if f: print('FAIL',f); return
        for e in ex: print(await b.ev(e))
        R='true' if rep else 'false'; out=[]; await b.ev(f"()=>{{G.replay={R}; api.begin({lv}); G.replay={R};}}")
        for t in ts:
            for c in (cams or [None]):
                u=await b.ev("""([t,c])=>{let n=0; const dt=1/60; while(n++<6000){ if(t<0 ? (G.mode==='charge'&&G.hold>=-t)||G.mode!=='charge' : (G.mode!=='charge'&&G.T>=t)) break; api.step(dt); api.camera(dt);} if(c){cam.position.set(c[0],c[1],c[2]);cam.lookAt(c[3],c[4],c[5]);cam.fov=c[6];cam.updateProjectionMatrix();gfx.dof.value.y=0; U_px(c[6]);} api.render(); return [G.mode,G.T.toFixed(4),n,document.getElementById('c').toDataURL('image/jpeg',.92)]}""",[t,c]); print(t,u[0],u[1],u[2],flush=True); out.append(im(u[3]))
        row(out,f'r/{name}.jpg',min(len(out),cols[0] if cols else (2 if w>=800 else 3)))
asyncio.run(go())
