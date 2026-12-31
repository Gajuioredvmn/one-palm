"""對手每一招打到主角的樣子：foehit.py out "g4:w_hug" "g2:x_hook"…（一列一招：側面固定機位 9 格，主角不擋）；ACT=d 用閃、ACT=g 用拍"""
import sys,os,json; from shot import *
from play import AUTOJS
async def main():
    out=sys.argv[1]; L=[]; DT=[-.55,-.35,-.18,-.06,0,.10,.30,.60,1.05]
    for sp in sys.argv[2:]:
        async with B("game.html?test=1&st=7&nat=1&pr="+os.environ.get('PR','1.2'),w=300,h=400) as b:
            await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.upd=null; if(E.enc) E.enc.clearAll(); E.enc=null; E.tasks.length=0; E.auto=null; }")
            k,z=sp.split(':'); r=await b.ev("""async([ks,id])=>{ E.tasks.length=0; E.auto=null; const S=S_(),BT=BATTLE; B.on=0; H_.battle(null); H_.counter&&H_.counter(0); G.view=null; for(const p of E.L) if(p!==E.pw.boy) p.show(false); E.pw.boy.show(true); S.hp=S.hpM=400; S.qi=S.qiM=5; const boy=E.pw.boy,c=[ST_.cx(74)-1,0,74]; let u=null; QQ.mkFoe('c_'+ks,ks).then(x=>u=x); while(!u) await new Promise(r=>setTimeout(r,5)); u.hp=u.hpM=900; if(u.g) u.g.k=null; u.book=[id]; if(u.d) u.d={...u.d,combo:null,twice:0}; boy.idle='h_guard'; boy.put([c[0],0,c[2]],0); boy.rest(1); u.pw.show(true); u.pw.put([c[0],0,c[2]+2.6],180); H_.mode('fight'); document.querySelector('#ui').style.display='none'; E.mk2=0; E.hitAt=null; E.mark=()=>{}; const UN=u; window.FH={u,id,buf:[]}; run((function*(){ yield* BT.battle({U:[BT.mkHero(boy),u],c:[c[0],c[2]+1],r:5.4,first:u.id,noGd:1}); })()); return 'ok'; }""",[k,z])
            act=os.environ.get('ACT','')
            # 先找出打到的時刻，再重跑一次拍照
            for i in range(900):
                q=await b.ev("(act)=>{ E.nor=1; tick(1/60); const u=FH.u,mv=QQ_ST.move(FH.id); FH.mv=mv; if(act&&B.tel){ const a=B.tel.t(); if(a<(act==='g'?.10:.18)&&!FH.p){ FH.p=1; B.inp=act; } } return u.pw.m&&u.pw.m.n===mv.n&&u.busy?(mv.tc-u.pw.m.t):9; }",act)
                if q<.56: break
            t=-q; w0=t
            for d in DT:
                while t<d-1e-3:
                    q=await b.ev("(act)=>{ tick(1/60); const mv=FH.mv,u=FH.u; if(act&&B.tel){ const a=B.tel.t(); if(a<(act==='g'?.10:.18)&&!FH.p){ FH.p=1; B.inp=act; } } return u.pw.m&&u.pw.m.n===mv.n?(u.pw.m.t-mv.tc):99; }",act)
                    t=q if q<50 and q<.12 else t+1/60
                info=await b.ev("()=>{ const a=E.pw.boy.pelvis(),c=FH.u.pw.pelvis(),m=[(a[0]+c[0])/2,QQ.groundH(a[0],a[2]),(a[2]+c[2])/2],dx=c[0]-a[0],dz=c[2]-a[2],l=Math.hypot(dx,dz)||1,V=G.view; G.view=()=>({p:[m[0]+dz/l*3.4,m[1]+1.15,m[2]-dx/l*3.4],t:[m[0],m[1]+.9,m[2]],f:40}); const k=G.vo,cs=G.camS; G.vo={k:0}; G.camS=null; E.nor=0; tick(1/2000); E.nor=1; G.view=V; G.vo=k; G.camS=cs; return ''; }")
                await b.p.wait_for_timeout(40); im=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=86))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im).text((4,4),f'{sp} {d:+.2f}',fill=(255,255,0)); L.append(im)
            print(sp,b.err[-1:],flush=True); await b.ev("()=>{ FH.u.pw.show(false); }")
    row(L,out,len(DT))
asyncio.run(main())
