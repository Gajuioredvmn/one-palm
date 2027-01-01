"""拳頭近看：python3 fistv.py out [誰=boy] [手=L] [st] [大小]"""
import sys
from shot import *
from play import AUTOJS
async def main():
    out=sys.argv[1]; k=sys.argv[2] if len(sys.argv)>2 else 'boy'; s=sys.argv[3] if len(sys.argv)>3 else 'L'; st=sys.argv[4] if len(sys.argv)>4 else '10'
    async with B(f"game.html?test=1&st={st}&nat=1&pr=1.6",w=300,h=300) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; E.autoRoam=p=>{ G.joy=[0,0]; E.wantAct=0; }; document.querySelector('#ui').style.display='none'; }"); S=[]
        await b.ev("([k,s])=>{ const p=E.pw[k]; window.P_K=p; p.ovr=null; E.keepL=()=>{ p.lb=1; p.lbT=1; }; }",[k,s])
        for a in (0,45,90,135,180,225,270,315):
            await b.ev("""([k,s,a])=>{ const p=E.pw[k]; G.view=()=>{ const h=p.bone('hand'+s), m=p.bone('f31'+s)||h, c=h.map((v,i)=>(v+m[i])/2), y=p.yaw*Math.PI/180+a*Math.PI/180; return {p:[c[0]+Math.sin(y)*1.1,c[1]+.25,c[2]+Math.cos(y)*1.1],t:c,f:15}; }; G.vo={k:0}; G.camS=null; E.nor=1; for(let i=0;i<30;i++){ p.lb=1; p.lbT=1; tick(1/60); } E.nor=0; p.lb=p.lbT=1; tick(1/480); E.nor=1; }""",[k,s,a]); S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=92))).convert('RGB'))
        row(S,out,4); print(b.err[:3])
asyncio.run(main())
