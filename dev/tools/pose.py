"""單獨看一個人做某個動作的某一刻：ST=場 python3 pose.py out 誰:動作:秒[,…] 角度,角度   OLD=1 → 看線上那一版"""
import sys,os,shot; from shot import *
if os.environ.get('OLD'): _s=shot.serve; shot.serve=lambda port,d=None:_s(port,'/home/claude/one-palm')
from play import AUTOJS
async def main():
    L=[]; PG='index.html' if os.environ.get('OLD') else 'game.html'
    async with B(f"{PG}?test=1&st={os.environ.get('ST','1')}&pr=1",w=420,h=560) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; document.body.dataset.m='cine'; document.querySelector('#ui').style.display='none'; }")
        for q in sys.argv[2].split(','):
            wh,cl,t=q.split(':')
            print(q,await b.ev("""([wh,cl,t,w])=>{ for(const p of E.L){p.on=false;p.C.group.visible=false;} const p=window.PP=(E.pw[wh]||E.L.find(q=>q.C.key===wh||q.k===wh)); p.show(true); if(!w&&p.w) p.take(null); p.look=null; const X=ST_.cx(-24); p.idle='b_idle'; p.put([X,0,-24],0); p.rest(1); E.nor=1; for(let i=0;i<30;i++) tick(1/60); p.play(cl,{k:.05,rate:1}); for(let i=0;i<1200&&p.m&&p.m.n===cl&&p.m.t<t;i++) tick(1/60); if(p.m) p.m.rate=0; for(let i=0;i<30;i++) tick(1/60); return [p.m&&p.m.n,p.m&&p.m.t]; }""",[wh,cl,float(t),int(os.environ.get('WP','0'))]))
            for a in [int(x) for x in sys.argv[3].split(',')]:
                L_=await b.ev("""([a,D,F])=>{ const p=PP; G.view=()=>{ const q=p.bone('spine3'),c=p.pelvis(),g=c[1]*.35+q[1]*.65,y=(p.bodyYaw()+a)*Math.PI/180; return {p:[c[0]+Math.sin(y)*D,g+.15,c[2]+Math.cos(y)*D],t:[(c[0]+q[0])/2,g,(c[2]+q[2])/2],f:F,dof:0,see:null,kl:1.15}; }; G.vo={k:0}; G.black=0; E.nor=1; for(let i=0;i<3;i++) tick(1/120); for(const c of E.sc.children) c.visible=1; for(const o of E.L) o.C.group.visible=o===p; E.gfx.dof.value.y=0; E.gfx.P.look.value.x=0; E.gfx.P.look.value.y=0; E.gfx.render(E.sc,E.cam); return E.gfx.r.domElement.toDataURL('image/png'); }""",[a,float(os.environ.get('D','3')),float(os.environ.get('F','30'))]); L.append(im(L_))
        row(L,sys.argv[1],int(os.environ.get('COL','4'))); print(b.err[-2:])
asyncio.run(main())
