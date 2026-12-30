"""身形比例：python3 prop.py 誰 誰…（站直，量骨頭高度占身高幾成；真人：髖關節約 51%、膝 27.5%、頭高 1/7.3）"""
import sys; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=1&pr=.5',w=300,h=400) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{G.joy=[0,0];}; E.nor=1; let k=0; for(let i=0;i<30000&&k<90;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } }")
        for w in sys.argv[1:]:
            print(w,await b.ev("""async(w)=>{ if(!E.pw[w]) await QQ.mkFoe(w,w); const p=E.pw[w]; p.show(true); p.put([ST_.cx(20),0,20],0); for(let i=0;i<60;i++) tick(1/60); const g=QQ.groundH(p.p[0],p.p[2]), y=k=>p.bone(k)[1]-g; const top=(p.C.top||0); const r=p.r||p.C.r; const d=(a,b)=>{a=p.bone(a);b=p.bone(b);return Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);}; const o={pelvis:y('pelvis'),hip:y('thighL'),knee:y('shinL'),ank:y('footL'),spine3:y('spine3'),neck:y('neck'),head:y('head'),sh:y('uarmL'),thigh:d('thighL','shinL'),shin:d('shinL','footL'),uarm:d('uarmL','larmL'),larm:d('larmL','handL'),shw:d('uarmL','uarmR'),s:p.s||p.C.s}; return Object.entries(o).map(([k,v])=>k+' '+(+v).toFixed(3)).join('  ')+' '+(p.C.H||''); }""",w))
asyncio.run(main())
