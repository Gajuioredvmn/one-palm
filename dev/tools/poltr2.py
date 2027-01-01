"""扁擔跑到背後前後 40 格的狀態"""
import sys,os,json; from shot import *
from play import AUTOJS
async def main():
    async with B(f"game.html?test=1&st={os.environ.get('ST','8')}&pr=.3",w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev('()=>{E.skill=.7;}')
        r=await b.ev("""async()=>{ E.nor=1; const H=[],O=[]; let cd=0; for(let i=0;i<60*220;i++){ tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); const p=E.pw.lai; if(!p||!p.on||!p.m||!B.on||!p.w||p.w.mode!=='two'||!p.w.p||!p.r.pole) continue; const pv=p.pelvis(),ch=p.bone('spine3'),q=p.r.Q[p.r.ix.pelvis],fx=2*(q[0]*q[2]+q[3]*q[1]),fz=1-2*(q[0]*q[0]+q[1]*q[1]),l=Math.hypot(fx,fz),f=[fx/l,fz/l],fr=q=>(q[0]-pv[0])*f[0]+(q[2]-pv[2])*f[1],rt=q=>(q[0]-pv[0])*f[1]-(q[2]-pv[2])*f[0]; const a=p.tip(-1),c=p.tip(1); let bx=9,bf=0; for(let j=0;j<=40;j++){ const q=[0,1,2].map(k=>a[k]+(c[k]-a[k])*j/40); if(q[1]<pv[1]-.35||q[1]>ch[1]-.05) continue; const x=Math.abs(rt(q)); if(x<bx){bx=x;bf=fr(q);} } const L=p.bone('handL'),R=p.bone('handR'); H.push([p.m.n,+p.m.t.toFixed(2),p.bl?(p.bl.u??p.bl.t??1):0,+bf.toFixed(2),+bx.toFixed(2),'L',+rt(L).toFixed(2),+fr(L).toFixed(2),'R',+rt(R).toFixed(2),+fr(R).toFixed(2),p.wo?p.wo.map(x=>+x.toFixed(2)).join():'',p.w.fx?1:0,Math.round(p.bodyYaw()),Math.round(p.O.yaw),+(p.w.sl||0).toFixed(2),+(p.pd||0).toFixed(2)]); if(H.length>45) H.shift(); if(cd>0) cd--; if(p.m.n!=='l_smash'&&!cd&&((fr(R)<-.08&&Math.abs(rt(R))<.18)||(fr(L)<-.08&&Math.abs(rt(L))<.18))){ O.push(H.slice(-(45))); cd=120; if(O.length>=2) break; } } return [O,(()=>{const p=E.pw.lai; return Object.keys(p.bl||{});})()]; }""")
        for o in r[0]: [print(json.dumps(x)) for x in o]; print('---')
        print(r[1],b.err[-2:])
asyncio.run(main())
