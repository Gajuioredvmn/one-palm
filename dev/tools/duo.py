"""並排比：python3 duo.py out 誰[@鏡頭][,…]  速度  角度,…   鏡頭 g=遊戲走路鏡頭 t=長鏡頭（幾乎沒有透視）"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    from PIL import ImageDraw
    rows=[]; vs=[float(x) for x in sys.argv[3].split(',')]; an=[int(x) for x in sys.argv[4].split(',')]; fr=int(os.environ.get('N','2'))
    async with B(f"game.html?test=1&st={os.environ.get('ST','1')}&pr=1.5",w=360,h=667) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; document.body.dataset.m='cine'; document.querySelector('#ui').style.display='none'; document.querySelector('#lb').style.display='none'; }")
        for q in sys.argv[2].split(','):
            wh,cm=(q.split('@')+['g'])[:2]; L=[]; 
            await b.ev("async(w)=>{ if(!E.pw[w]) await QQ.pawn(w,w); for(const p of E.L){p.on=false;p.C.group.visible=false;} const p=window.PP=E.pw[w]; p.show(true); if(p.w) p.take(null); p.look=null; if(w!=='boy'){ p.k='boy'; p.idle=E.pw.boy.idle; p.gaitK&&(p.gaitK=E.pw.boy.gaitK); } }",wh)
            for v in vs:
                for a in an:
                    for n in range(fr):
                        u=await b.ev("""([a,v,n,cm])=>{ E.nor=1; const p=PP; const st=()=>{ p.vel=[0,v]; p.v=v; if(v>0) p.yaw=0; if(v>0) p.p=[p.p[0],QQ.surfH(p.p[0],p.p[2]+v/60),p.p[2]+v/60]; tick(1/60); }; if(n===0){ const X=ST_.cx(-36); p.put([X,0,-36],0); p.rest(1); if(v>0) p.go(v,.2); G.view=()=>{ const y=a*Math.PI/180,D=cm==='t'?22:3.9,q=p.p,s=Math.sin(y),c=Math.cos(y); return cm==='t'?{p:[q[0]-s*D,q[1]+1.0,q[2]-c*D],t:[q[0],q[1]+.93,q[2]],f:7.6,dof:0,see:null}:{p:[q[0]-s*D,q[1]+1.30,q[2]-c*D],t:[q[0],q[1]+1.08,q[2]],f:42,dof:0,see:null}; }; G.vo={k:0}; for(let i=0;i<70;i++) st(); } for(let i=0;i<(v>0?11:4);i++) st(); for(const c of E.sc.children) c.visible=1; for(const o of E.L) o.C.group.visible=o===p; E.gfx.dof.value.y=0; E.gfx.render(E.sc,E.cam); return E.gfx.r.domElement.toDataURL('image/png'); }""",[a,v,n,cm]); L.append(im(u))
            rows.append(L); print(q,len(L),b.err[-2:])
    # 每張裁人、同高度
    w,h=rows[0][0].size; cw=int(w*.62); W=len(rows[0])*cw; o=Image.new('RGB',(W,h*len(rows)))
    for r,L in enumerate(rows):
        for i,x in enumerate(L): o.paste(x.crop(((w-cw)//2,0,(w-cw)//2+cw,h)),(i*cw,r*h))
    o.crop((0,0,W,h*len(rows))).save(sys.argv[1],quality=92); print(o.size)
asyncio.run(main())
