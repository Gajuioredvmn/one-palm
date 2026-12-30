"""近看上半身、同一版本有沒有自己碰自己的腳本：
同一段動作，舊版/新版逐格對照：python3 posecmp.py out who clip t0 t1 n [角度] → 上排舊、下排新"""
import sys; from shot import *
import shot
from play import AUTOJS
_s=shot.serve
import os
PASS=0
async def one(page,d,who,clip,ts,ang):
    shot.serve=lambda port,dd=None:_s(port,d)
    L=[]
    async with B(f'{page}?test=1&st={os.environ.get("ST","5")}&pr=1',w=300,h=360,port=8310 if 'dist' in d else 8320) as b:
        await b.ev('()=>{window.NOJT=%d;window.NOTC_=%d}'%(0,int(PASS==0))); await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; G.dim=1; document.body.dataset.m='cine'; }")
        await b.ev("()=>{ for(const p of E.L){p.on=false;p.C.group.visible=false;} document.querySelector('#load').className=''; document.querySelector('#ui').style.display='none'; }")
        await b.ev("(who)=>{ window.DZ=%(DZ)s; window.HZ=%(HZ)s; const p=window.PP=E.pw[who]||E.L.find(q=>q.k===who); p.show(true); if(%(NW)s) p.take(null); p.look=null; if(NOJT) p.noJt=1; p.noTc=window.NOTC_?1:0; if(p.w) p.w.mode=p.w.k==='pole'?'two':p.w.mode; const X=ST_.cx(-24); p.put([X,0,-24],0); G.black=0;G.fade=G.fadeT=0; const c=p.pelvis(),g=QQ.surfH(c[0],c[2]); window.VC=[c,g]; }"%dict(DZ=os.environ.get("DZ","1.5"),HZ=os.environ.get("HZ","1.15"),NW=os.environ.get("NW","0")),who)
        await b.ev("([clip,t0,ang])=>{ const p=PP; p.play(clip,{t:t0,k:0,rate:1,yaw:0}); const [c,g]=VC,y=ang*Math.PI/180; G.view=()=>{const q=p.pelvis(); return {p:[q[0]+Math.sin(y)*DZ,g+HZ+.08,q[2]+Math.cos(y)*DZ],t:[q[0],g+HZ,q[2]],f:40,dof:0,see:null}; }; G.vo={k:0}; E.nor=1; }",[clip,max(0,ts[0]-.35),ang])
        for t in ts:
            r=await b.ev("""(t)=>{ const p=PP; let n=0; while(p.m&&p.m.n&&p.m.t<t-1e-4&&n++<600){ const d=Math.min(1/60,t-p.m.t); p.step(d,null); } G.pause=1; E.nor=0; const u=E.upd; E.upd=null; const T=E.tasks; E.tasks=[]; tick(1e-5); E.tasks=T; E.upd=u; E.nor=1; G.pause=0; const r=p.r; return [p.m?p.m.n:'-',p.m?+p.m.t.toFixed(2):0,r.hk?'成本R'+r.hk.R.toFixed(0)+' L'+r.hk.L.toFixed(0)+' 放'+(r.relW??1).toFixed(2)+' 握偏'+(r.info.pd||0).toFixed(0)+(window.JT?['R','L'].map(s=>{const A=JT.armOf(r,s);return ' '+s+' v'+A.v.map(x=>x.toFixed(2))+' 旋'+A.rot.toFixed(0)+' 肘'+A.el.toFixed(0)+' 前'+A.tw.toFixed(0)+' 腕'+A.fl.toFixed(0)+'/'+A.dv.toFixed(0)}).join(''):''):'']; }""",t); print(r); await b.p.wait_for_timeout(30); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB').crop((30,0,270,360)))
        print(d[-5:],r,b.err[-2:],await b.ev("()=>[G.black,G.fade,G.fadeT,document.querySelector('#black')?.className]"))
    return L
async def main():
    out,who,clip=sys.argv[1:4]; t0,t1,n=float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); ang=float(sys.argv[7]) if len(sys.argv)>7 else 25; ts=[t0+(t1-t0)*i/(n-1) for i in range(n)]
    global PASS; A=await one('game.html','/home/claude/wx/web',who,clip,ts,ang); PASS=1; C=await one('game.html','/home/claude/wx/web',who,clip,ts,ang); row(A+C,out,n)
asyncio.run(main())
