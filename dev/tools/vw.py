"""黑風嶺各處的景：vw.py out 'x偏,高,z,看x,看高,看z,fov' ..."""
import asyncio,sys; from g import *
async def go():
    L=[]
    class Q_(GG):
        def __init__(s): super().__init__(1000,520); s.page='index.html?test=1&map=1&pr=1'
    async with Q_() as b:
        for v in sys.argv[2:]:
            a=[float(x) for x in v.split(',')]
            L.append(im(await b.ev("""(a)=>{const c=api.cam,y=(z)=>groundH_(PX(z),z); const p=[PX(a[2])+a[0],y(a[2])+a[1],a[2]],t=[PX(a[5])+a[3],y(a[5])+a[4],a[5]]; c.position.set(...p); c.up.set(0,1,0); c.fov=a[6]; c.aspect=innerWidth/innerHeight; c.lookAt(...t); c.updateProjectionMatrix(); c.updateMatrixWorld(); W_.view(p[0],p[2],p[0],p[2]); gfx.sunC=[ (p[0]+t[0])/2,y((a[2]+a[5])/2)+1,(a[2]+a[5])/2 ]; gfx.sunC=[p[0]+(t[0]-p[0])*Math.min(1,7/Math.hypot(t[0]-p[0],t[2]-p[2])),y(a[2])+1,p[2]+(t[2]-p[2])*Math.min(1,7/Math.hypot(t[0]-p[0],t[2]-p[2]))]; gfx.dof.value.y=0; W_.uFoc.value.w=0; return snapit(.92);}""",a)))
        print(await b.ev("()=>gfx.r.info.render.triangles+' 三角 '+gfx.r.info.render.calls+' 次'"))
    row(L,f'r/{sys.argv[1]}.jpg',2)
asyncio.run(go())
