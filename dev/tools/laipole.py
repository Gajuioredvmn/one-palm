"""老賴扛著扁擔跟著走：量扁擔有沒有掃過主角（亂走 N 秒），掃到就拍下來"""
import os,sys; os.environ.setdefault("WEB","/home/claude/wx/web3"); from shot import *
from play import AUTOJS
async def main():
    st=sys.argv[2]; N=int(sys.argv[3]); L=[]
    async with B(f"game.html?test=1&st={st}&nat=1&pr=1.3",w=360,h=650) as b:
        await b.ev(AUTOJS)
        await b.ev("""()=>{ E.stepSay=0; window.RW=0; window.rs=5; const rr=()=>{ rs=(rs*16807)%2147483647; return rs/2147483647; }; const r0=E.autoRoam; E.autoRoam=p=>{ if(!RW){ r0(p); return; } E.wantAct=0; window.rt_=(window.rt_||0)-1/30; if(rt_<=0){ rt_=.5+rr()*2.2; window.ra_=rr()*6.283; window.rm_=rr()<.18?0:1; } const c=p.pelvis(), hz=c[2]>RW+6?Math.PI:c[2]<RW-6?0:null; const a=hz===null?ra_:hz, r=(G.cy/57.3-a); G.joy=[Math.sin(r)*rm_,Math.cos(r)*rm_]; }; window.PEN=()=>{ const l=E.pw.lai,h=E.pw.boy,w=l.w; if(!w||!w.p||!l.on||!h.on) return 0; let m=-9; const S=[[h.pelvis(),h.bone('head'),.14],[h.bone('head'),h.bone('head').map((v,i)=>i===1?v+.12:v),.11]]; for(const s of 'LR') S.push([h.bone('uarm'+s),h.bone('larm'+s),.05],[h.bone('larm'+s),h.bone('hand'+s),.04],[h.bone('thigh'+s),h.bone('shin'+s),.075]); for(let i=-12;i<=12;i++){ const q=[0,1,2].map(k=>w.p[k]+w.ax[k]*i*.0775); for(const [A,C,R] of S){ const v=[0,1,2].map(k=>C[k]-A[k]),vv=v[0]*v[0]+v[1]*v[1]+v[2]*v[2]||1e-6; let t=((q[0]-A[0])*v[0]+(q[1]-A[1])*v[1]+(q[2]-A[2])*v[2])/vv; t=Math.max(0,Math.min(1,t)); m=Math.max(m,R+.02-Math.hypot(q[0]-A[0]-v[0]*t,q[1]-A[1]-v[1]*t,q[2]-A[2]-v[2]*t)); } } return m; }; }""")
        r=await b.ev("async()=>{ E.nor=1; for(let i=0;i<3600;i++){ tick(1/30); if(S_().lai.in&&document.body.dataset.m==='roam'&&E.pw.lai.on) break; if(i%6===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack); } window.RW=E.pw.boy.pelvis()[2]; return [RW,document.body.dataset.m]; }"); print(r)
        tot=0; hit=0; worst=0; pl=0
        for k in range(N):
            q=await b.ev("async()=>{ let n=0,w=-9,sh=0,p=0,u=0; for(let i=0;i<30;i++){ tick(1/30); if(document.body.dataset.m!=='roam') continue; u++; const e=PEN(); if(E.pw.lai.w&&E.pw.lai.w.mode==='plant') p++; if(e>w) w=e; if(e>.005){ n++; if(!sh&&e>.015){ sh=1; E.nor=0; tick(1/480); E.nor=1; return [u,n,w,p,1]; } } if(i%6===0) await new Promise(r=>setTimeout(r,0)); } return [u,n,w,p,0]; }")
            tot+=q[0]; hit+=q[1]; worst=max(worst,q[2]); pl+=q[3]
            if (q[4] and len(L)<12) or (k%8==0 and len(L)<20):
                await b.ev("()=>{ E.nor=0; tick(1/480); E.nor=1; }"); await b.p.wait_for_timeout(40); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
        print('格',tot,'碰到',hit,'最深%.1fcm'%(worst*100),'立著拿',pl); row(L,sys.argv[1],8); print(b.err[-2:])
asyncio.run(main())
