"""近看某人：python3 cu.py out st 秒 'who:角度:距離:高:看高' …"""
import os; os.environ.setdefault("WEB","/home/claude/wx/web3"); from shot import *
from play import AUTOJS
async def main():
    out,st,t=sys.argv[1],sys.argv[2],float(sys.argv[3]); V=[a.split(':') for a in sys.argv[4:]]; L=[]
    async with B(f"game.html?test=1&st={st}&nat=1&pr=1.9",w=420,h=560) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ E.stepSay=1; const s=S_(); s.fl.cutB=1; s.fl.day=+("+os.environ.get('DAY','0')+"); E.autoRoam=p=>{ G.joy=[0,0]; E.wantAct=0; }; }")
        await b.ev("async(t)=>{ E.nor=1; for(let i=0;i<t*30;i++){ if(E.onSay) E.next=1; tick(1/30); if(i%9===0) await new Promise(r=>setTimeout(r,0)); } document.querySelector('#ui').style.display='none'; }",t)
        for v_ in V:
            w,a,d,h,y=v_[:5]; bn=v_[5] if len(v_)>5 else ''
            for k in range(int(os.environ.get('N','2'))):
                await b.ev("async([w,a,d,h,y,bn])=>{ const g0=G.view; window.vv||=g0; const p=E.pw[w]; if(w!=='boy'){ const q=p.pelvis(),B_=E.pw.boy; B_.put([q[0]+1.6,0,q[2]+1.2],220); G.view=vv; G.vo={k:0}; G.camS=null; } for(let i=0;i<24;i++) tick(1/30); G.view=()=>{ if(bn){ const k=p.bone(bn),an=(p.bodyYaw()+a)*Math.PI/180; return {p:[k[0]+Math.sin(an)*d,k[1]+h,k[2]+Math.cos(an)*d],t:[k[0],k[1]+y,k[2]],f:26,foc:k,dof:0}; } const q=p.pelvis(),an=(p.bodyYaw()+a)*Math.PI/180,g=QQ.surfH(q[0],q[2]); return {p:[q[0]+Math.sin(an)*d,g+h,q[2]+Math.cos(an)*d],t:[q[0],g+y,q[2]],f:30,foc:q,dof:0}; }; G.vo={k:0}; G.camS=null; E.nor=0; tick(1/60); tick(1/60); E.nor=1; }",[w,float(a),float(d),float(h),float(y),bn]); await b.p.wait_for_timeout(50); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'))
        if os.environ.get('EVAL'): print(await b.ev(os.environ['EVAL']))
        row(L,out,int(os.environ.get('COLS','6'))); print(out,len(L),b.err[-2:])
asyncio.run(main())
