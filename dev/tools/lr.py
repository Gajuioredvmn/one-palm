"""python3 lr.py：推搖桿右／左／上／下，看人在畫面上往哪移"""
import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=1&pr=1',w=390,h=720) as b:
        r=await b.ev("""async()=>{ E.auto=()=>{}; go(1); E.nor=1; for(let i=0;i<260;i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } const p=E.pw.boy, out=[document.body.dataset.m]; const q0=[...p.p]; for(const j of [[1,0],[-1,0],[0,1],[0,-1]]){ p.put(q0,G.cy); for(let i=0;i<30;i++) tick(1/60); const V=()=>{ const f=new THREE.Vector3(); E.cam.getWorldDirection(f); const r=new THREE.Vector3().crossVectors(f,new THREE.Vector3(0,1,0)).normalize(); return [r,f]; }; const [r,f]=V(), a=[...p.pelvis()], c0=G.cy; G.joy=j; for(let i=0;i<40;i++) tick(1/60); const e=p.pelvis(); G.joy=[0,0]; out.push([j.join(), '畫面右 '+((e[0]-a[0])*r.x+(e[2]-a[2])*r.z).toFixed(2), '往前 '+((e[0]-a[0])*f.x+(e[2]-a[2])*f.z).toFixed(2), '鏡頭轉 '+(G.cy-c0).toFixed(1)]); for(let i=0;i<40;i++) tick(1/60); } return JSON.stringify(out); }""")
        print(r,b.err[-3:])
asyncio.run(main())
