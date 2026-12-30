"""開場大當家的右手：每 1/15 秒，手腕彎幾度、扭幾度、刀跟身體距離，外加手部近照。python3 f3hand.py out [dist] [t0 t1 step]"""
import sys,os; from shot import *
import shot
from play import AUTOJS
if len(sys.argv)>2 and sys.argv[2]=='dist': _s=shot.serve; shot.serve=lambda port,d=None:_s(port,'/home/claude/wx/dist')
PG='index.html' if len(sys.argv)>2 and sys.argv[2]=='dist' else 'game.html'
async def main():
    out=sys.argv[1]; t0,t1,ds=(float(x) for x in (sys.argv[3:6] or (3,16,.5))); L=[]
    async with B(f'{PG}?test=1&st=0&pr=1',w=420,h=520) as b:
        await b.ev(AUTOJS)
        r=await b.ev("""async([t0,t1,ds])=>{ const o=[]; let next=t0; window.SH=[]; E.nor=1; const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],nm=a=>{const l=Math.hypot(...a);return a.map(v=>v/l)},sb=(a,b)=>a.map((v,i)=>v-b[i]),cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]; let pq=null;
          for(let i=0;i<60*t1;i++){ const f=E.pw.f3; if(f&&f.on&&f.bone('handR')&&G.rt>=next){ next+=ds; const H=f.bone('handR'),EL=f.bone('larmR'),S=f.bone('uarmR'),M=f.bone('f31R'),I=f.bone('f21R')||f.bone('f11R'),P=f.bone('f51R')||f.bone('f41R'); const fa=nm(sb(H,EL)),ha=nm(sb(M,H)),ac=nm(sb(I,P)); const bend=Math.acos(Math.max(-1,Math.min(1,dot(fa,ha))))*57.3; const tp=f.tipE?f.tipE():f.tip(1),gp=f.tip(0),bl=nm(sb(tp,gp)); const up=nm(cr(fa,nm(sb(S,EL)))); const tw=Math.atan2(dot(cr(up,ac),fa),dot(up,ac))*57.3; o.push([G.rt.toFixed(2),(f.m?f.m.n:'走')+(f.m?f.m.t.toFixed(2):''),'彎'+bend.toFixed(0),'扭'+tw.toFixed(0),'刀',bl.map(v=>v.toFixed(2)).join(','),'尖高',(tp[1]-QQ.surfH(tp[0],tp[2])).toFixed(2),'drag'+(f.w?.drag||0).toFixed(2)].join(' '));
             const v0=G.view,vo=G.vo; const y=(f.bodyYaw()-40)*Math.PI/180; G.view=()=>({p:[H[0]+Math.sin(y)*1.5,H[1]+.35,H[2]+Math.cos(y)*1.5],t:[H[0],H[1]+.1,H[2]],f:46,dof:0,see:null}); G.vo={k:0}; const cs=G.camS,ct=G.cutT,bk=G.black,fd=G.fade,ft=G.fadeT; G.camS=null; G.black=0; G.fade=G.fadeT=0; E.nor=0; const ps=G.pause; G.pause=1; tick(1e-5); SH.push(document.querySelector('#c').toDataURL('image/jpeg',.8)); G.pause=ps; E.nor=1; G.view=v0; G.vo=vo; G.camS=cs; G.cutT=ct; G.black=bk; G.fade=fd; G.fadeT=ft; }
            tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack); if(S_().st>0||E.pw.kid&&E.pw.kid.on) break; } return o; }""",[t0,t1,ds])
        print(r if isinstance(r,str) else '\n'.join(r)); S=await b.ev("()=>SH"); print(len(S)); L=[Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB') for u in S]; L=[x.resize((x.width*380//x.height,380)) for x in L]; row(L,out,8)
asyncio.run(main())
